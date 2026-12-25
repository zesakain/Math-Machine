# Bab 11.1 A — Membaca source LLVM dan membangun reproduksi kecil

Tujuan belajar LLVM bukan sekadar mengetahui nama tools. Kamu perlu bisa menemukan implementasi, mengikat percobaan pada revisi, mengenali representasi yang sedang diproses, dan menjelaskan batas suatu perubahan. Kita mulai dari praktik lokal yang tidak membuat kontribusi publik.

Versi rujukan teknis adalah tag llvmorg-21.1.8, commit 2078da43e25a4623cab2d0d60decddf709aaea28. Kebijakan kontribusi upstream dapat berubah dan dibahas secara terpisah menurut dokumen resmi yang berlaku.

## CTE11.01 — Struktur repository LLVM dan commit pin

LLVM adalah kumpulan proyek compiler/toolchain. Proyek upstream memakai monorepo llvm/llvm-project. Monorepo berarti beberapa komponen terkait disimpan dalam satu repositori dengan sejarah commit bersama. Ini berbeda dari anggapan semua kode adalah satu executable.

| Bagian | Tanggung jawab umum |
| --- | --- |
| llvm/include/llvm/IR dan llvm/lib/IR | API serta implementasi IR inti |
| llvm/lib/Analysis | Analisis IR |
| llvm/lib/Transforms | Transformasi/optimisasi |
| llvm/lib/CodeGen | Infrastruktur code generation |
| llvm/lib/Target | Backend target |
| llvm/tools | Berbagai program command line |
| llvm/test | Regression test LLVM |
| llvm/unittests | Unit test LLVM |
| clang | Frontend C-family, driver, diagnostic |
| lld | Linker |
| mlir | Infrastruktur IR modular |
| compiler-rt | Runtime library dan komponen pendukung compiler |

Nama folder adalah petunjuk awal, bukan jaminan sebuah bug hanya berada pada satu komponen. Misalnya pesan diagnosis dari Clang mungkin berkaitan dengan parser, Sema (semantic analysis), driver, lexer, diagnostic metadata atau target. Sebelum mengedit, reproduksi dan ikuti call path yang relevan.

Commit pin adalah pengaitan eksperimen dengan identitas commit persis. Tag memberi nama release, branch dapat bergerak, commit hash memberi identitas snapshot. Untuk reproduksi, simpan commit, konfigurasi, compiler/pustaka host, target, flag dan input.

Langkah contoh untuk repositori lokal baru. Perintah berikut ditujukan latihan di folder milikmu sendiri, bukan tindakan yang dilakukan bab ini.

```text
git clone --branch llvmorg-21.1.8 --depth 1 https://github.com/llvm/llvm-project.git llvm-study
cd llvm-study
git rev-parse HEAD
git describe --tags --exact-match
git status --short
```

Periksa SHA 2078da43e25a4623cab2d0d60decddf709aaea28. Shallow clone dapat menghemat unduhan sejarah, tetapi kurang cocok untuk bisect jauh ke commit lama. Jangan menghapus atau menimpa checkout yang sudah berisi pekerjaan sendiri. Jika ingin kontribusi upstream, gunakan clone/fork kerja terpisah dan ikuti kebijakan saat itu.

Cari sumber dengan git grep atau rg jika tersedia. Sebelum mengikuti path sumber, pastikan git rev-parse HEAD menunjukkan revisi yang dokumentasinya dibaca. Baca test yang berkaitan, komentar invariant, dan commit terdahulu (bila sejarah tersedia).

**Landasan pengetahuan.** Versi tool, source checkout, dan hasil build adalah identitas berbeda. Executable bernama opt di PATH bisa berasal dari instalasi lama meskipun source checkout baru. Catat path executable dan output --version saat menguji.

## CTE11.02 — LLVMContext, Module, Value dan IRBuilder concepts

LLVMContext adalah konteks penyimpanan internal LLVM untuk struktur seperti tipe dan konstanta yang dimiliki konteks tertentu. Module adalah kumpulan entity IR seperti fungsi dan global, bersama informasi target. Value adalah abstraksi nilai IR bertipe yang diproduksi atau digunakan oleh operasi.

Perhatikan hubungan konseptual (module menggunakan context dan memiliki entity IR; context bukan dengan sendirinya pemilik lifetime setiap module):

```text
LLVMContext
  └─ Module
      ├─ GlobalVariable
      └─ Function
          ├─ Argument
          └─ BasicBlock
              └─ Instruction
```

Tidak semua Value merupakan Instruction. Konstanta, argument, global/function dan instruction tertentu adalah contoh. Tidak semua instruction menghasilkan nilai yang bisa dipakai (misalnya store/terminator void), walaupun Instruction berada dalam hierarki Value. User adalah Value yang menggunakan operand Value lain. Use menghubungkan operand dengan nilai sumber; mengganti operand bisa memengaruhi def-use graph.

IRBuilder adalah helper untuk membuat IR pada insertion point. Ia membantu memilih tipe dan membuat instruction, tetapi bukan jaminan program well-formed atau benar secara semantik. Sebagian operasi IRBuilder mungkin mengembalikan konstanta karena constant folding, sehingga hasilnya Value*, tidak harus Instruction*.

Contoh IR original:

<!-- llvm-ir-test: cte11-basic-ir -->
```llvm
define i32 @twice_plus(i32 %x, i32 %y) {
entry:
  %a = add i32 %x, %x
  %b = add i32 %a, %y
  ret i32 %b
}

define i32 @main() {
entry:
  %r = call i32 @twice_plus(i32 9, i32 5)
  %ok = icmp eq i32 %r, 23
  %exit = select i1 %ok, i32 0, i32 1
  ret i32 %exit
}
```

IR ini memiliki module dengan dua function. %x dan %y arguments, %a dan %b instruction results, i32 dan i1 tipe, ret adalah terminator. Tidak ada nsw/nuw; add i32 mengikuti aritmetika modulo 2 pangkat 32. Input 9 dan 5 menghasilkan 23, main exit 0 bila benar.

Jika memakai IRBuilder C++ dalam versi LLVM yang sama, langkah konseptualnya: siapkan context, buat module, buat FunctionType, tambahkan Function, buat BasicBlock, atur insertion point, gunakan CreateAdd untuk membentuk nilai, gunakan CreateRet, lalu verifyModule/verifyFunction. Periksa ownership dan lifetime; jangan mengembalikan pointer ke entity yang telah dihapus dari module.

Opaque pointer IR memakai ptr, dengan tipe akses pada load/store/GEP dan konteks semantik terkait. Jangan mencampur tutorial era typed pointer tanpa mengecek versi. Contoh bab ini sengaja tidak membutuhkan pointer.

**Landasan pengetahuan.** IR verifier memberi pemeriksaan struktur yang disyaratkan; ia tidak selalu bisa membuktikan bahwa IR merepresentasikan maksud source. API membuat IR; bukti correctness tetap berasal dari aturan semantik dan oracle.

## CTE11.03 — Analysis/pass manager, preserved analyses dan invalidation

*Analysis* adalah perhitungan fakta tentang IR tanpa tujuan utama mengubah IR, misalnya dominator tree dan loop information. *Transform pass* adalah operasi yang mengubah IR. Pass manager mengatur eksekusi pass dan akses hasil analisis.

New Pass Manager (NPM) LLVM memiliki hierarchy unit IR: Module, CGSCC (strongly connected component pada call graph yang digunakan pipeline), Function, dan Loop. Analysis manager yang sesuai menyimpan atau membangun analisis berdasarkan unit tersebut. Adaptor membantu menjalankan pass unit lebih kecil dari manager unit lebih besar.

Analisis dapat di-cache agar tidak dihitung ulang. Tetapi hasil menjadi tidak sah bila fakta yang digunakan berubah. *Invalidation* berarti menyatakan hasil cache tidak lagi dapat dipakai setelah perubahan. PreservedAnalyses adalah mekanisme menyatakan analisis mana yang masih berlaku. Pass tidak boleh mengembalikan all jika perubahan merusak analisis yang masih di-cache.

Contoh sederhana: jumlah block fungsi. Pass menambahkan satu block. Jika analisis cached menyatakan count=2, setelah transform count=3. Mempertahankan hasil count lama dapat membuat keputusan salah. Sebaliknya pass yang hanya mengubah nilai konstanta mungkin mempertahankan jenis analisis CFG tertentu jika benar-benar tidak mengubah fakta yang diperlukan.

Pada NPM, API analysis manager dan preserved analysis memiliki dependency/invalidation semantics lebih kompleks. Pass dapat melakukan update analisis tertentu agar tetap valid. Analisis lintas level perlu proxy dan kehati-hatian; jangan meniru model cache Python sebagai implementasi NPM.

Kode Python berikut hanya model sempit. Cache menyimpan count_blocks serta count_ops. Transform pass mengembalikan set nama analisis yang aman dipertahankan. Buat oracle menghitung ulang state agar test mendeteksi cache stale.

<!-- python-test: cte11-analysis-invalidation -->
```python
def count_blocks(f):
    return len(f)

def count_ops(f):
    return sum(len(block) for block in f)

class Cache:
    def __init__(self):
        self.functions = {"blocks":count_blocks, "ops":count_ops}
        self.values = {}
    def get(self, name, f):
        if name not in self.values:
            self.values[name] = self.functions[name](f)
        return self.values[name]
    def invalidate(self, preserved):
        self.values = {key:value for key,value in self.values.items()
                       if key in preserved}

def append_op(f):
    f[0].append("add")
    return {"blocks"}

def append_block(f):
    f.append(["ret"])
    return set()

f = [["add"],["ret"]]
c = Cache()
assert c.get("blocks",f)==2 and c.get("ops",f)==2
c.invalidate(append_op(f))
assert c.get("blocks",f)==2 and c.get("ops",f)==3
c.invalidate(append_block(f))
assert c.get("blocks",f)==3 and c.get("ops",f)==4

bad_f = [["ret"]]
bad_c = Cache()
assert bad_c.get("blocks",bad_f)==1
append_block(bad_f)
bad_c.invalidate({"blocks","ops"})  # deliberately wrong model preservation
assert bad_c.get("blocks",bad_f) != count_blocks(bad_f)
```

Model cache ini hanya memuat satu fungsi per instance, bukan cache multientity. Test negatif secara sengaja menunjukkan ketidaksesuaian fakta, tanpa menjalankan IR invalid. Dalam compiler nyata, penghapusan Function/Loop juga memerlukan penangan lifetime dan cache key yang sesuai.

**Landasan pengetahuan.** Preserving a result berarti membuktikan bahwa hasil itu masih sah setelah transformasi, bukan sekadar memilih untuk tidak menghitung ulang. Untuk memperbaiki bug LLVM, lihat analisis apa yang tersedia, apa yang berubah, dan bagaimana pass menyatakan invalidation.

## CTE11.04 — Build LLVM, CMake/Ninja, target selection dan assertions

CMake adalah generator build system dan alat konfigurasi. Ninja adalah build executor yang membaca aturan hasil konfigurasi. Compiler menerjemahkan source C++ menjadi object; linker menggabungkannya menjadi executable/library. Build LLVM membutuhkan beberapa tools dan ruang yang cukup, bukan satu command ajaib.

Dokumentasi CMake pada revisi rujukan menyebut minimum CMake 3.20.0, tetapi persyaratan compiler/platform/subproject harus dibaca pada versi target. Contoh di bawah ditujukan shell Linux dengan source checkout llvm-study, compiler host C/C++, Python dan Ninja yang memenuhi syarat. Jangan menjalankan build baru bila masih ada proses build yang menggunakan folder sama.

```text
cmake -S llvm-study/llvm -B llvm-build-study -G Ninja \
  -DCMAKE_BUILD_TYPE=Release \
  -DLLVM_ENABLE_ASSERTIONS=ON \
  -DLLVM_ENABLE_PROJECTS=clang \
  -DLLVM_TARGETS_TO_BUILD=X86
cmake --build llvm-build-study --target opt llc llvm-as llvm-dis FileCheck clang -j 2
```

CMAKE_BUILD_TYPE=Release mengaktifkan konfigurasi release pada generator single-config. LLVM_ENABLE_ASSERTIONS=ON mempertahankan assertion LLVM untuk menemukan banyak pelanggaran invariant internal. Assertion berbeda dari sanitizer, tidak membuktikan semua bug terdeteksi.

LLVM_TARGETS_TO_BUILD=X86 membatasi backend yang dibangun. Jika ingin AArch64, tambahkan target yang tepat (dengan quoting shell untuk daftar CMake); bukan berarti otomatis executable AArch64 dapat berjalan pada host X86. Target selection memengaruhi waktu/ruang build.

LLVM_ENABLE_PROJECTS=clang mengaktifkan subproject Clang. Tidak semua proyek dibangun otomatis. Jika hanya tertarik pass LLVM, build target opt mungkin cukup untuk eksperimen kecil; untuk reproduksi diagnostic Clang, clang diperlukan. Untuk test, target check-llvm atau check-clang membangun ketergantungan yang diperlukan dan menjalankan suite terkait.

Jumlah job -j 2 pada contoh adalah pilihan konservatif, bukan angka optimal universal. Build paralel membutuhkan RAM dan penyimpanan. Periksa kapasitas sistem, catat konfigurasi, gunakan build directory terpisah bila ingin membedakan versi/flag. Jangan mengganti global toolchain tanpa kebutuhan.

Pada Windows, generator dan compiler host dapat berbeda, misalnya Ninja pada Developer Command Prompt atau generator Visual Studio. Jangan menyalin command Linux beserta path atau continuation backslash tanpa menyesuaikan lingkungan.

Setelah konfigurasi/build sukses, periksa versi aktual:

```text
llvm-build-study/bin/opt --version
llvm-build-study/bin/llc --version
llvm-build-study/bin/clang --version
```

Perintah ini belum dijalankan dalam materi. Build yang gagal harus dilaporkan dengan error CMake/compile/link aktual. Jangan menyatakan check-llvm berhasil hanya karena executable opt berhasil dibuat.

## CTE11.05 — llvm-as/dis, opt, llc dan Clang diagnostics

Toolchain terdiri dari alat berbeda dengan kontrak berbeda. llvm-as membaca LLVM textual IR (.ll) dan menghasilkan bitcode (.bc). llvm-dis mengubah bitcode kembali menjadi IR tekstual. Bitcode bukan opcode native CPU.

opt menjalankan pass analisis/transformasi pada IR. llc menghasilkan assembly atau object machine code untuk target. Clang driver mengatur tahapan compile dan link, sekaligus frontend yang melakukan parsing dan semantic diagnostic untuk source C-family.

Contoh perintah latihan, dengan file cte11.ll berisi IR lengkap sebelumnya, pada folder temporer:

```text
llvm-as cte11.ll -o cte11.bc
llvm-dis cte11.bc -o roundtrip.ll
opt -passes=verify -disable-output roundtrip.ll
opt -passes=instcombine -S cte11.ll -o simplified.ll
llc -mtriple=x86_64-unknown-linux-gnu -filetype=asm simplified.ll -o example.s
llc -mtriple=x86_64-unknown-linux-gnu -filetype=obj simplified.ll -o example.o
```

Nama llvm-as, llvm-dis, opt, llc perlu diganti dengan path binary build yang dipin jika ada versi lain di PATH. -passes= menunjukkan pipeline NPM opt pada LLVM 21; -S mengeluarkan IR tekstual; -disable-output meminta tidak menghasilkan file output. llvm-dis bukan disassembler machine code; untuk object native gunakan alat seperti llvm-objdump sesuai target.

Clang diagnostic dapat diisolasi menggunakan clang -fsyntax-only agar tidak menjalankan tahap codegen/link. Untuk membuat IR dari source C, contoh clang -S -emit-llvm -O0 input.c -o input.ll. Untuk melihat invocation driver tanpa menjalankannya, Clang menyediakan -###. Periksa --version dan target.

Jika diagnostic muncul, catat command lengkap, source minimal, pesan, exit code, line/column, dan expected behavior yang bersumber standar/kontrak LLVM. Perbedaan diagnostic bukan otomatis bug jika invalid input tidak memiliki wording wajib atau flag yang berbeda. Test Clang sering memakai -verify dengan annotated expected diagnostic sesuai guide, bukan membandingkan seluruh output terminal secara brittle.

**Epistemologi.** Tool yang sukses membaca bitcode, verifier, optimization, native codegen dan runtime execution adalah tahap berbeda. Tidak ada klaim semua command manual di atas pernah dijalankan. Kode IR bertanda test dan model Python dipersiapkan untuk gate CI yang harus melaporkan hasil aktualnya.


## Latihan (40 soal)

1. Apa monorepo?
2. Folder backend target?
3. Folder regression test LLVM?
4. Folder frontend C-family?
5. Apa beda tag dan branch?
6. Apa fungsi git rev-parse HEAD?
7. Mengapa shallow clone terbatas untuk bisect?
8. Apakah source checkout baru membuktikan opt PATH baru?
9. LLVMContext berperan apa?
10. Module memuat apa?
11. Apakah argument termasuk Value?
12. Store menghasilkan nilai yang bisa dipakai?
13. Apa fungsi User?
14. Apa insertion point?
15. Mengapa CreateAdd bisa memberi Constant?
16. Untuk twice_plus(3,4), hasil?
17. Apa beda analysis dan transform pass?
18. Sebut hierarchy NPM ringkas.
19. Apa fungsi adaptor?
20. Count block cached 2, append block. Valid?
21. Apa invalidation?
22. Kapan preserve analysis benar?
23. Apakah all selalu aman?
24. Model Python append_op mengubah count_ops tetapi bukan count_blocks. Preserve?
25. Apa fungsi CMake?
26. Apa fungsi Ninja?
27. CMAKE_BUILD_TYPE=Release berarti apa?
28. Apa guna LLVM_ENABLE_ASSERTIONS?
29. LLVM_TARGETS_TO_BUILD=X86 membangun AArch64 juga?
30. LLVM_ENABLE_PROJECTS=clang mengaktifkan apa?
31. Apa arti -j2?
32. opt berhasil dibangun; check-llvm pasti lulus?
33. llvm-as input .ll menghasilkan apa?
34. llvm-dis input .bc menghasilkan apa?
35. opt -S memberi apa?
36. llc -filetype=obj memberi apa?
37. clang -fsyntax-only melewati codegen/link?
38. clang -S -emit-llvm menghasilkan bentuk apa?
39. Apa guna clang -###?
40. Apakah llvm-dis membaca object ELF native?

## Evaluasi (10 soal)

Target 32/40; setiap soal bernilai 4, konsep 1, metode 2, batas 1.

1. Rancang metadata minimal reproduksi LLVM.
2. Mengapa pin source dan executable penting ketika mereproduksi bug?
3. IR twice_plus(2147483648,1) dengan add i32 no flags menghasilkan pola berapa?
4. Apakah IRBuilder dan verifier menjamin maksud program source benar?
5. Cache dominator lama sesudah CFG berubah. Apa strategi?
6. NPM FunctionPass dimasukkan langsung ke ModulePassManager. Masalah?
7. Butuh opt dan llc X86, tidak membutuhkan Clang. Bagaimana batasi build?
8. Konfigurasi CMake sukses, link gagal. Bagaimana lapor?
9. Urutkan alat untuk .ll ke .bc lalu kembali ke IR dan menjalankan pass.
10. Diagnostic Clang bug yang diduga hanya frontend. Langkah awal?

## Solusi latihan

1. Beberapa komponen satu repo/sejarah commit.
2. llvm/lib/Target.
3. llvm/test.
4. clang.
5. Tag nama snapshot/release; branch referensi bergerak.
6. Menampilkan identitas commit checkout.
7. Sejarah lama mungkin tak tersedia.
8. Tidak.
9. Konteks struktur IR seperti tipe/konstanta.
10. Function, global, info target dan entity IR.
11. Ya.
12. Tidak, void.
13. Representasi Value yang mempunyai operand Value lain.
14. Lokasi IRBuilder memasukkan instruksi.
15. Constant folding.
16. 10.
17. Analysis menghitung fakta; transform mengubah IR.
18. Module, CGSCC (opsional dalam jalur tertentu), Function, Loop.
19. Menjalankan pass unit berbeda di hierarchy sesuai aturan.
20. Tidak, hasil baru3.
21. Menghilangkan/memperbarui fakta cache yang sudah tidak sah.
22. Jika fakta dipertahankan atau hasil di-update sah.
23. Tidak.
24. blocks saja.
25. Mengonfigurasi dan menghasilkan aturan build.
26. Menjalankan aturan build.
27. Konfigurasi release untuk generator single-config.
28. Mengaktifkan assertion internal LLVM.
29. Tidak pada konfigurasi tersebut.
30. Subproject Clang.
31. Batas job paralel 2 pada invocation.
32. Tidak.
33. .bc bitcode.
34. IR tekstual.
35. IR tekstual.
36. Object target.
37. Ya, fokus frontend.
38. LLVM IR tekstual.
39. Menampilkan invocation driver tanpa menjalankannya.
40. Tidak, membaca LLVM bitcode.

## Solusi evaluasi

1. Commit SHA, build/tool path dan --version, target/CPU/features, flag, input, output/expected, lingkungan.
2. Source baru belum tentu sesuai binary PATH; bukti harus mengikat executable ke versi/build.
3. (2×2147483648+1) mod2^32=1.
4. Tidak. Builder membantu membuat IR; verifier memeriksa struktur, bukan semua semantik.
5. Invalidate/recompute atau update analisis secara benar, jangan preserve tanpa bukti.
6. Unit tidak cocok; gunakan adaptor yang tepat.
7. Target X86, tidak mengaktifkan proyek clang, build executable opt/llc; sesuaikan dependensi nyata.
8. Sebut tahap configure lulus, link gagal, log/linker/version; jangan klaim LLVM build sukses.
9. llvm-as, llvm-dis, opt sesuai format/pipeline; verify terpisah.
10. Reproduksi -fsyntax-only dengan versi/target/flags dan source minimal; bandingkan expected sesuai aturan, simpan pesan/exit.

## Kredit dan batas sumber

- K40 LLVM commit 2078da43e25a4623cab2d0d60decddf709aaea28: [GettingStarted.rst](https://github.com/llvm/llvm-project/blob/2078da43e25a4623cab2d0d60decddf709aaea28/llvm/docs/GettingStarted.rst), [CMake.rst](https://github.com/llvm/llvm-project/blob/2078da43e25a4623cab2d0d60decddf709aaea28/llvm/docs/CMake.rst) (Quick Start, options); [ProgrammersManual.rst](https://github.com/llvm/llvm-project/blob/2078da43e25a4623cab2d0d60decddf709aaea28/llvm/docs/ProgrammersManual.rst), [Kaleidoscope Ch3](https://github.com/llvm/llvm-project/blob/2078da43e25a4623cab2d0d60decddf709aaea28/llvm/docs/tutorial/MyFirstLanguageFrontend/LangImpl03.rst), [NewPassManager.rst](https://github.com/llvm/llvm-project/blob/2078da43e25a4623cab2d0d60decddf709aaea28/llvm/docs/NewPassManager.rst) (IR unit hierarchy dan invalidation).
- K40 [CommandGuide/llvm-as](https://github.com/llvm/llvm-project/blob/2078da43e25a4623cab2d0d60decddf709aaea28/llvm/docs/CommandGuide/llvm-as.rst), [llvm-dis](https://github.com/llvm/llvm-project/blob/2078da43e25a4623cab2d0d60decddf709aaea28/llvm/docs/CommandGuide/llvm-dis.rst), [opt](https://github.com/llvm/llvm-project/blob/2078da43e25a4623cab2d0d60decddf709aaea28/llvm/docs/CommandGuide/opt.rst), [llc](https://github.com/llvm/llvm-project/blob/2078da43e25a4623cab2d0d60decddf709aaea28/llvm/docs/CommandGuide/llc.rst), fungsi tool dan output.

Contoh IR, model cache dan latihan asli. Perintah build/tool adalah panduan yang belum dijalankan dalam penulisan; test bertanda harus divalidasi oleh gate CI. Tidak mengklaim build LLVM lengkap, hasil target lain, atau kontribusi upstream.
