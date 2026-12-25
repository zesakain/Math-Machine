# Bab 11.1 B — Regression test, diagnosis compiler dan kontribusi yang bertanggung jawab

Setelah mengenal alat dan struktur source LLVM, kamu perlu melatih cara menyempitkan masalah. Tujuan kontribusi bukan sekadar memperoleh status merged. Tujuannya adalah memahami perubahan, membuktikan masalah dan memperbaikinya dengan biaya review yang wajar.

Kita akan memakai contoh original yang tidak menyentuh issue atau PR upstream.

## CTE11.06 — lit/FileCheck, regression test dan verifier

*Regression* adalah kemunculan kembali masalah yang seharusnya tidak terjadi. Regression test mendokumentasikan properti atau kasus gagal agar perubahan mendatang tidak mengulangnya.

LLVM Testing Infrastructure Guide membedakan beberapa level: unit test terutama untuk library/data structure, regression test kecil yang didorong lit, dan whole-program tests untuk hasil eksekusi/performa. Lit berarti LLVM Integrated Tester, menjalankan test menurut konfigurasi dan memberi status. FileCheck mencocokkan output terhadap pola yang ditulis dalam file test.

Pada LLVM test berbasis shell, komentar RUN menentukan command. %s merujuk file test, %t jalur output sementara, dan substitusi tool seperti %clang ditentukan konfigurasi suite. Jangan mengasumsikan substitution yang tersedia sama di setiap folder/toolchain.

FileCheck dapat memakai CHECK-LABEL untuk menandai awal fungsi/kelompok, CHECK untuk mencari pola berikutnya, CHECK-NEXT untuk mengharuskan baris berikutnya, CHECK-NOT untuk melarang pola dalam wilayah yang ditentukan, dan CHECK-DAG untuk kelompok pola yang dapat muncul tidak berurutan menurut aturan. CHECK-NOT bukan larangan global yang otomatis berlaku di semua bagian output; pahami wilayah pencocokan.

Berikut contoh regresi pedagogis: identitas integer x+0 pada IR tanpa flag khusus. Ini bukan klaim bug LLVM nyata, hanya latihan expected property. Test bertanda juga memuat main agar dapat dijalankan sebagai program IR untuk mengecek contoh semantik. RUN/FileCheck sendiri membutuhkan tools dan konfigurasi lit; klaim jalannya harus dipisahkan dari hasil kompilasi/eksekusi IR.

<!-- llvm-ir-test: cte11-regression-identity -->
```llvm
; RUN: opt -passes=instcombine -S < %s | FileCheck %s

define i32 @identity(i32 %x) {
entry:
; CHECK-LABEL: define i32 @identity(
; CHECK-NOT: add i32
; CHECK: ret i32 %x
  %v = add i32 %x, 0
  ret i32 %v
}

define i32 @main() {
entry:
  %r = call i32 @identity(i32 71)
  %ok = icmp eq i32 %r, 71
  %exit = select i1 %ok, i32 0, i32 1
  ret i32 %exit
}
```

CHECK-LABEL mencari fungsi identity, CHECK-NOT menolak kemunculan add i32 antara label dan CHECK berikut (ret). Ini memeriksa sifat spesifik yang diharapkan dari instcombine pada versi rujukan. Run native main memeriksa hasil satu input, bukan membuktikan instcombine telah menghapus add.

Perubahan nyata perlu test sebelum dan sesudah. Bila bug masih muncul pada baseline, regression check yang benar seharusnya gagal karena alasan yang sesuai. Setelah perbaikan, test harus lulus. Jika test sudah lulus sebelumnya, ia tidak membuktikan perubahan memperbaiki bug tersebut, walaupun dapat menjadi coverage tambahan.

Untuk diagnostics Clang, test suite dapat memakai expected-error/expected-warning dengan -verify untuk mencocokkan diagnosis tertentu. Gunakan test path dan format suite yang sudah ada. Jangan menambahkan output clang lengkap yang berubah akibat path lokal atau warna terminal tanpa kebutuhan.

Verifier LLVM memeriksa struktur legal IR, misalnya tipe dan dominasi pada pola yang diwajibkan. Verifier tidak membuktikan optimisasi semantik benar. Perintah latihan jika tool tersedia:

```text
opt -passes=verify -disable-output test.ll
opt -passes=instcombine -verify-each -S test.ll -o result.ll
```

Untuk menjalankan regression test melalui lit, gunakan executable llvm-lit dari build yang sudah dikonfigurasi, path test terkait atau suite. Contoh:

```text
llvm-build-study/bin/llvm-lit -v llvm-build-study/test/Transforms/InstCombine
```

Path test di build tree biasanya terkait konfigurasi test source; periksa layout build sebenarnya. REQUIRES atau UNSUPPORTED dapat membuat test tidak dijalankan pada konfigurasi tertentu; jangan menghitung skipped sebagai pass. XFAIL menyatakan expected failure, XPASS kejadian tidak sesuai harapan yang perlu ditinjau. PASS berarti test yang didefinisikan oleh harness lulus, bukan semua aspek LLVM aman.

**Landasan pengetahuan.** Test yang baik memiliki oracle yang berhubungan dengan bug, bukan sekadar memeriksa program tidak crash. Uji hasil dan bentuk bila keduanya penting; jaga pernyataan sesuai lapisan yang diuji.

## CTE11.07 — Bug reproduction, minimalization dan differential diagnosis

*Reproduction* berarti menunjukkan masalah dapat dipicu dengan input dan konfigurasi yang dicatat. *Minimalization* berarti mengurangi kasus sampai fokus pada bagian yang perlu, sambil menjaga predicate bug (kondisi yang membuktikan masalah masih muncul). Differential diagnosis mencari tahap pertama yang menyimpang dari expected behavior.

Mulai dari gejala:

- Crash compiler: tool berhenti secara tidak sah/assertion; catat stack/exit code dan command.
- Miscompilation: compiler menghasilkan executable, tetapi perilaku untuk input terdefinisi tidak sesuai semantik.
- Diagnostic issue: compiler menerima/menolak atau menampilkan diagnosis yang keliru menurut aturan bahasa/tool.
- Performance regression: waktu compile atau runtime berubah pada beban terukur; ini tidak sama dengan miscompilation.

Pastikan sumber yang diuji tidak bergantung pada undefined behavior. Jika overflow signed, out-of-bounds, uninitialized value, data race atau poison membuat perilaku tidak terdefinisi, jangan memakai hasil reference sebagai expected hasil wajib.

Untuk mengisolasi tahap, gunakan frontend-only (misalnya clang -fsyntax-only), IR emission, pipeline opt terisolasi, llc, object/link, lalu runtime sesuai kasus. Catat di mana masalah mulai terjadi. Untuk transform IR, minimalkan pass pipeline; untuk codegen perlu mempertahankan target triple, datalayout, CPU/features yang penting.

LLVM menyediakan llvm-reduce untuk mengurangi testcase. Ia memanggil script test dan mempertahankan hasil yang menurut script masih interesting. Script perlu mendefinisikan kegagalan spesifik, bukan menerima sembarang exit nonzero. Contoh, compiler crash dengan pesan khusus tidak sama dengan script gagal karena file tidak ada.

Simpan original testcase, bekerja pada copy dan tulis output baru. Hindari opsi in-place bila tidak bermaksud mengganti source. Periksa versi dan bantuan tool untuk sintaks. Pada pinned docs, test program dapat diberikan melalui --test dan argumen melalui opsi terkait.

Berikut model reducer Python original. Program toy berisi add/mul modulo 16. Interpreter reference benar; implementasi sengaja salah memperlakukan mul 0 sebagai identitas. Predicate mencari minimal satu input dengan hasil berbeda. Reducer menghapus satu instruction jika perbedaan tetap ada; bukan llvm-reduce.

<!-- python-test: cte11-reducer-model -->
```python
def execute(program, initial, faulty):
    x = initial
    for op, k in program:
        if op == "add":
            x = (x+k) % 16
        elif op == "mul":
            if not (faulty and k==0):
                x = (x*k) % 16
        else:
            raise ValueError("unknown op")
    return x

def interesting(program):
    return any(execute(program,x,False)!=execute(program,x,True)
               for x in range(16))

def reduce_one(program):
    items = list(program)
    assert interesting(items)
    changed = True
    while changed:
        changed = False
        for i in range(len(items)):
            candidate = items[:i] + items[i+1:]
            if interesting(candidate):
                items = candidate
                changed = True
                break
    return items

original = [("add",3),("mul",0),("add",2),("mul",1)]
reduced = reduce_one(original)
assert reduced == [("mul",0)]
assert interesting(reduced)
assert not interesting([])
for i in range(len(reduced)):
    assert not interesting(reduced[:i]+reduced[i+1:])
assert execute(reduced,7,False)==0
assert execute(reduced,7,True)==7
```

Predicate asli mencakup 16 input (domain lengkap model). Reducer berhenti saat tidak ada penghapusan satu instruction yang masih menarik. Ini minimal terhadap langkah penghapusan tertentu, bukan bukti minimum global untuk semua representasi program. Bug model sengaja ditanam, bukan temuan upstream.

Bisect dapat membantu menemukan commit pertama yang mengubah perilaku apabila sejarah dan build tersedia, predicate stabil, dan tipologi sejarah cocok. Catat good/bad revisions, build config, skipped commits yang tidak bisa dibangun, dan hasil. Jangan menyimpulkan commit terakhir yang diuji adalah akar sebab jika predicate berubah atau ada skipped range.

**Landasan pengetahuan.** Reproduksi yang dapat diulang lebih kuat daripada gejala samar. Testcase yang kecil membantu reviewer memahami kontrak yang dilanggar. Namun tidak setiap perilaku berbeda adalah bug; periksa standar, flags, target, oracle dan UB.

## CTE11.08 — Contribution workflow, review, formatting dan AI disclosure

Contribution adalah pekerjaan yang diterima proyek bersama. PR (pull request) adalah permintaan agar perubahan di-review dan diintegrasikan. Reviewer menilai correctness, arsitektur, maintainability, test dan kesesuaian proyek. Persetujuan review tidak sama dengan izin merge dari siapa saja.

Untuk belajar kontribusi LLVM, gunakan urutan:

1. Pelajari area kecil yang benar-benar ingin dipahami. Cari issue/PR terkait dan diskusi agar tidak menduplikasi pekerjaan.
2. Reproduksi masalah pada revisi yang relevan, lalu verifikasi apakah masih terjadi pada upstream yang menjadi sasaran. Release yang dipin untuk buku tidak otomatis base branch kontribusi.
3. Baca source dan test yang terkait; siapkan perubahan kecil dan test yang membuktikan masalah.
4. Jalankan test yang ditargetkan, lalu suite yang relevan jika kemampuan lingkungan memungkinkan. Catat hasil yang tidak bisa diuji, jangan mengganti pending menjadi pass.
5. Review sendiri seluruh diff, pahami invariant yang berubah, pastikan hak lisensi kontribusi, dan mengikuti Coding Standards serta gaya file setempat.
6. Kamu sendiri menulis PR description, menjelaskan motivasi, implementasi, dampak, test dan batas yang tersisa dengan kata-katamu sendiri.
7. Jika kamu memutuskan mengirim PR, gunakan fork branch dan target upstream yang tepat, setelah memahami kebijakan yang berlaku. Tanggapi reviewer dengan pengetahuanmu sendiri.

Kebijakan resmi LLVM AI Tool Use Policy, dibaca pada saat penyusunan bab ini, memiliki syarat yang lebih ketat daripada sekadar menambahkan tulisan co-author. Ada manusia yang wajib memeriksa seluruh hasil AI dan bertanggung jawab. AI usage wajib diungkap dalam konteks kontribusi yang dibantu AI; untuk PR, di deskripsi PR. PR description harus ditulis manusia, bukan dibuat AI. Komunikasi tekstual lain yang substantially AI-assisted perlu diberi label jelas dan dipisahkan dari bagian manusia, dan pada RFC bagian AI tidak boleh menjadi inti yang diperlukan untuk memahami RFC.

Kebijakan juga melarang penggunaan AI untuk memperbaiki issue yang berlabel good first issue. Issue itu merupakan kesempatan belajar; lakukan perbaikan sendiri, jangan meminta agen menulis fix. Agen juga tidak boleh mengambil tindakan di ruang digital LLVM tanpa human approval, atau menerbitkan review otomatis tanpa peninjauan manusia. Bahkan bila pengguna telah belajar dari materi AI, tanggung jawab atas kontribusi dan pemahaman patch tetap pada manusia.

Kebijakan merupakan dokumen hidup. Sebelum membuat PR, baca versi resmi terbaru, jangan mengandalkan ringkasan buku atau versi release lama. Tidak ada PR, issue comment, fork push, atau merge upstream dilakukan dalam bab ini. Jangan menggunakan AI untuk menggantikan kemampuan menjawab reviewer.

LLVM GitHub Guide meminta perubahan self-contained, umumnya satu commit awal. Selama review, tambahan fixup commit dapat menjaga konteks komentar, daripada force-push sembarang. Periksa kebijakan rebase/squash saat landing dan siapa yang berwenang merge. Jangan mengubah unrelated formatting massal; gunakan gaya sekitar, lalu format bagian yang memang berubah. clang-format dapat membantu, tetapi hasil harus direview.

Untuk mahasiswa yang baru mulai, ukuran perubahan terbaik sering sangat kecil tetapi dapat diterangkan dari invariant source sampai oracle. Kamu harus mampu menjawab mengapa test gagal sebelum patch dan lulus setelahnya, serta mengapa patch tidak mematahkan kasus tetangga.

**Landasan pengetahuan dan etika.** Review meminta waktu orang lain. Kebenaran dan ownership kontribusi adalah tanggung jawabmu, bukan sebuah label otomatis. Hasil yang dibantu AI harus dipahami dan ditinjau oleh penulis manusia, dan kebijakan upstream harus dihormati.

## CTE11.09 — Cross-target, codegen test dan reproducible CI

Cross-target berarti menghasilkan kode untuk target berbeda dari mesin host tempat compiler berjalan. CPU host bisa X86 dan target AArch64, misalnya. Compiler yang dibangun dengan backend target dapat menghasilkan object asing tanpa otomatis bisa menjalankannya.

Uji cross-target harus membedakan konfigurasi target triple, CPU, ISA feature dan ABI. Jika test bertujuan legalize instruksi tertentu, buat input yang mempertahankan kondisi tersebut. Jika test mengharapkan relocation jenis tertentu, periksa object, bukan hanya assembly.

LLVM FileCheck sering memakai beberapa prefix untuk pemeriksaan target/feature berbeda pada file input yang sama. Contoh konseptual:

```text
; RUN: llc -mtriple=x86_64-unknown-linux-gnu < %s | FileCheck %s --check-prefix=X64
; RUN: llc -mtriple=aarch64-unknown-linux-gnu < %s | FileCheck %s --check-prefix=A64
```

Ini hanya ilustrasi run line, tanpa pola target spesifik dan tanpa klaim executable target kedua tersedia. Jangan memasukkan RUN tersebut ke suite sebagai test lengkap tanpa CHECK serta target requirement yang tepat.

CI (continuous integration) berarti test otomatis yang dijalankan terhadap revisi tertentu. Reproducible CI menyimpan identity commit, target/toolchain version, konfigurasi, input test, command, exit status dan log. Jangan mengambil log lama dari SHA lain untuk menyatakan versi baru lulus.

Contoh matriks validasi:

| Gate | Konfigurasi | Bukti yang diharapkan |
| --- | --- | --- |
| IR verifier | pinned opt | exit 0 untuk input valid |
| Regression | test suite dan target terkait | PASS pada baseline yang dibetulkan dan bukti negative sebelumnya |
| Target codegen | X86 atau AArch64 yang dibangun | assembly/object dengan properti yang ditentukan |
| Runtime | target execution/emulator yang sesuai | output oracle |
| Perf | konfigurasi mesin/workload diketahui | metrik dan statistik yang benar |

Label status secara jelas: PASS, FAIL, SKIP, BLOCKED, NOT RUN. Bila target backend tidak dibangun, test AArch64 bisa blocked atau unsupported sesuai harness; bukan pass. Bila compiler terpasang tetapi runtime target tidak tersedia, hanya codegen dapat diperiksa. Bila unit test lulus pada compiler host, hasil itu tidak membuktikan target lain.

Contoh schema sederhana untuk test manifest: commit, tool version, test name, target, expected status, actual status, log identifier. Simpan source testcase exact, jangan mengubah input sesudah test tanpa mencatat revisi. Reproduksi membutuhkan tidak hanya nama tag, tetapi juga konfigurasi aktual.

Untuk menguji PR LLVM yang sungguh, gunakan scope yang relevan dan ikuti instruksi maintainer. Jika hasil CI gagal, periksa konfigurasi dan reproduksi error; jangan menutupi error dengan menghapus assertion atau test. Tambah test yang menunjukkan perbaikan, bukan test yang bergantung kebetulan schedule/output.

**Epistemologi.** Bukti tidak dapat dipindahkan bebas antar-target atau antar-revisi. Klaim harus mengikat perubahan, lingkungan, input, alat dan apa yang benar-benar diuji. Bab ini tidak mengklaim build penuh LLVM, eksekusi cross-target, hasil benchmark, atau kontribusi upstream.


## Latihan (40 soal)

1. Apa regression test?
2. Apa lit?
3. Apa FileCheck?
4. CHECK-LABEL memisahkan apa?
5. CHECK-NEXT berarti apa?
6. CHECK-NOT berlaku otomatis semua output?
7. Apakah run main exit0 membuktikan instcombine menghapus add?
8. Test sudah pass sebelum fix. Apakah reproduksi bug terbukti?
9. Apa XFAIL?
10. Verifier pass berarti semantik pasti benar?
11. Apa reproduction?
12. Miscompilation berbeda dari crash compiler bagaimana?
13. Apa risiko input UB dalam differential test?
14. Frontend-only command apa berguna?
15. Apa predicate interesting?
16. Mengapa sembarang exit nonzero bukan predicate baik?
17. Apa fungsi llvm-reduce?
18. Apa risiko --in-place?
19. Reducer toy mul0 untuk x=7: reference vs faulty?
20. Minimal penghapusan satu langkah berarti minimum global?
21. Apa PR?
22. Mengapa satu perubahan kecil lebih baik bagi reviewer?
23. Apakah tag release buku otomatis base upstream PR?
24. Apa yang dilakukan sebelum menulis patch?
25. Bolehkah AI memperbaiki good first issue LLVM?
26. Siapa menulis PR description LLVM?
27. AI membantu code patch, disclosure?
28. Bolehkah agen otomatis menerbitkan review tanpa manusia?
29. Mengapa tidak reformat seluruh file saat bug fix kecil?
30. Apakah kebijakan release lama cukup untuk PR hari ini?
31. Host X86, target AArch64. Apakah object target otomatis runnable host?
32. Apa target triple membantu tentukan?
33. FileCheck --check-prefix=A64 untuk apa?
34. Backend tidak dibangun. Status yang benar?
35. Object test lulus, runtime emulator tidak tersedia. Apa bukti?
36. Apa CI?
37. Apa yang direkam log CI?
38. Log SHA A boleh menyatakan SHA B lulus?
39. Apakah performance benchmark menutupi correctness failure?
40. Apa yang dilakukan jika CI gagal?

## Evaluasi (10 soal)

Tiap soal 4 poin, target 32/40. Hargai batas bukti dan ownership manusia.

1. Tuliskan urutan untuk membuat regression test semantik yang kuat.
2. CHECK-LABEL lalu CHECK-NOT add lalu CHECK ret. Apa properti dan batasnya?
3. Compiler optimized output berbeda dari reference pada C signed overflow. Kesimpulan?
4. Reducer model program [add3,mul0,add2] menarik. Candidate [mul0] menarik pada x=7?
5. Mengapa predicate llvm-reduce harus membedakan crash spesifik dan error harness?
6. Owner ingin saya AI memperbaiki issue good first issue dan membuka PR. Apa batas?
7. Patch dibantu AI sebagian. Apa yang perlu manusia lakukan sebelum meminta review?
8. X86 CodeGen pass dan AArch64 tidak dibangun. Rilis laporan bagaimana?
9. Buat lima field wajib manifest CI untuk reproduksi.
10. PR source SHA berubah setelah test. Apa langkah sebelum menyebut RC verified?

## Solusi latihan

1. Test yang menjaga properti/bug agar tidak kembali.
2. LLVM Integrated Tester, menjalankan suite dan melapor.
3. Pemeriksa pola output menurut directive.
4. Awal kelompok/fungsi yang relevan.
5. Pola pada baris berikut sesuai aturan.
6. Tidak, wilayah pencocokan tertentu.
7. Tidak, butuh check output.
8. Tidak.
9. Expected failure menurut harness.
10. Tidak.
11. Memicu masalah dengan input/konfigurasi tercatat.
12. Compiler menghasilkan code tapi perilaku salah untuk input defined; crash alat berhenti.
13. Output tidak menjadi expected wajib.
14. clang -fsyntax-only dengan flags yang relevan.
15. Syarat spesifik bahwa bug masih terpicu.
16. Error lain seperti file tak ada bisa dianggap bug.
17. Mengurangi testcase sambil mempertahankan predicate.
18. Mengganti file input.
19. 0 vs7.
20. Tidak.
21. Permintaan review/integrasi perubahan.
22. Scope dan test lebih mudah dipahami.
23. Tidak.
24. Reproduksi, periksa issue/PR terkait, baca source/test.
25. Tidak menurut kebijakan resmi aktual.
26. Kontributor manusia dalam kata sendiri.
27. Ungkapkan sesuai kebijakan, untuk PR dalam deskripsi PR; manusia review dan tanggung jawab.
28. Tidak.
29. Menambah noise review dan unrelated diff; ikuti gaya setempat.
30. Tidak; cek versi resmi terkini.
31. Tidak.
32. Arsitektur dan konteks sistem/environment target.
33. Memeriksa directive prefix khusus A64.
34. BLOCKED/SKIP/UNSUPPORTED sesuai harness, bukan pass.
35. Codegen/object tested; runtime not run.
36. Continuous integration, test otomatis pada revisi.
37. Commit, tools/versions, flags, target, input, status/log.
38. Tidak.
39. Tidak.
40. Reproduksi sebab, periksa lingkungan/test, perbaiki tanpa menyembunyikan kegagalan.

## Solusi evaluasi

1. Reproduksi baseline, buat oracle, minimalisasi, pastikan gagal karena bug sebelum fix, lulus sesudah, uji input tetangga.
2. Tidak ada add pada wilayah antara label dan ret yang cocok; bukan jaminan semantik seluruh function/program.
3. Belum bukti bug; input bisa UB. Pilih input defined dan oracle sesuai standar.
4. Ya ref=0 faulty=7. Tidak perlu operasi lain pada model.
5. Agar hasil reduced tetap mereproduksi bug, bukan kegagalan lingkungan baru.
6. Jangan gunakan AI untuk memperbaiki issue itu; manusia belajar/mengerjakan sendiri. PR description wajib manusia, ikuti kebijakan resmi; tidak melakukan tindakan publik otomatis.
7. Baca/review seluruh output, pahami kontrak dan test, bertanggung jawab, disclose sesuai kebijakan, tulis deskripsi sendiri.
8. X86 codegen PASS pada revisi/config, AArch64 BLOCKED/NOT RUN; tidak klaim cross-target universal.
9. Contoh commit SHA, tool/version/path, target/feature, input/command, actual status+log; sertakan expected.
10. Ulangi gate terkait pada revisi baru, simpan atribusi hasil exact; jangan memakai log lama sebagai bukti baru.

## Kredit dan batas sumber

- K40 LLVM commit 2078da43e25a4623cab2d0d60decddf709aaea28: [TestingGuide.rst](https://github.com/llvm/llvm-project/blob/2078da43e25a4623cab2d0d60decddf709aaea28/llvm/docs/TestingGuide.rst), [CommandGuide/lit.rst](https://github.com/llvm/llvm-project/blob/2078da43e25a4623cab2d0d60decddf709aaea28/llvm/docs/CommandGuide/lit.rst), [FileCheck.rst](https://github.com/llvm/llvm-project/blob/2078da43e25a4623cab2d0d60decddf709aaea28/llvm/docs/CommandGuide/FileCheck.rst), [llvm-reduce.rst](https://github.com/llvm/llvm-project/blob/2078da43e25a4623cab2d0d60decddf709aaea28/llvm/docs/CommandGuide/llvm-reduce.rst), [HowToSubmitABug.rst](https://github.com/llvm/llvm-project/blob/2078da43e25a4623cab2d0d60decddf709aaea28/llvm/docs/HowToSubmitABug.rst), [CodingStandards.rst](https://github.com/llvm/llvm-project/blob/2078da43e25a4623cab2d0d60decddf709aaea28/llvm/docs/CodingStandards.rst). Fungsi alat, regression, reduction dan style dibaca pada snapshot tersebut.
- K43 [LLVM AI Tool Use Policy resmi](https://llvm.org/docs/AIToolPolicy.html), bagian Summary, General policy, Policy for textual communication, Details: sumber hidup dibaca pada audit, termasuk larangan AI untuk good first issue, PR description manusia dan disclosure. [LLVM GitHub User Guide resmi](https://llvm.org/docs/GitHub.html), Before your first PR, Pull Requests, Updating, Approvals dan Landing; cek ulang sebelum kontribusi nyata. Kebijakan terkini berbeda dari sebagian docs release lama.

Model reducer, IR dan contoh latihan original. Tidak melakukan kontribusi upstream, tidak mengklaim build/test suite LLVM atau cross-target execution; marked tests untuk gate CI yang melaporkan hasil aktual.
