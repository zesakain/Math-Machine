# Bab 10.1 B — Scheduling, ABI, object dan validasi backend

Sebuah sequence instruksi yang menerapkan operasi IR dengan benar masih perlu diurutkan, disesuaikan dengan ABI, lalu dikodekan menjadi object atau assembly. Kita akan memisahkan kontrak perilaku, perkiraan biaya dan bukti pengujian.

## CTE10.06 — Instruction scheduling, dependence dan latency model

*Scheduling* berarti penjadwalan. Compiler menentukan urutan instruksi yang legal sehingga sumber daya mesin dapat dimanfaatkan dengan lebih baik. Dependence berarti suatu tindakan bergantung pada tindakan lain.

Tiga dependensi data klasik:

- RAW, read after write: pembaca membutuhkan nilai hasil penulis. Dependensi ini sejati.
- WAR, write after read: penulis baru tidak boleh menghancurkan nilai sebelum pembaca lama memakai. Dapat muncul akibat reuse register.
- WAW, write after write: urutan dua write ke lokasi sama dapat memengaruhi hasil akhir.

Register renaming dapat menghilangkan sebagian WAR/WAW jika sumber daya dan semantik memungkinkan. RAW masih harus dihormati. Untuk memory operation, alias analysis menentukan apakah alamat mungkin bertumpang tindih; jika tidak dapat membuktikan independensi, scheduler perlu menjaga urutan yang relevan. Atomik, volatile, barrier, exception yang observable dan call mempunyai aturan tambahan.

Misal DAG dengan latensi instruksi hasil:

| Instruksi | Pred | Latensi hasil (siklus) |
| --- | --- | --- |
| L | tidak ada | 3 |
| P | tidak ada | 1 |
| Q | P | 1 |
| U | L | 1 |
| V | Q,U | 1 |

Model satu issue per siklus, hasil instruksi tersedia pada waktu issue+latensi. Setiap dep u→v mensyaratkan:

```math
t_v\ge t_u+L_u
```

Jadwal legal: L pada 0, P pada 1, Q pada 2, U pada 3, V pada 4. Hasil terakhir pada 5. Jika memilih P pada 0, Q pada 1, L baru pada 2, maka U paling cepat 5 dan V paling cepat 6. Hasil selesai 7. Kedua urutan menghasilkan nilai sama pada model, tetapi perkiraan waktu berbeda.

Latency adalah jarak waktu sampai hasil tersedia. Throughput adalah laju memulai/menyelesaikan banyak operasi. Unit pipeline bisa memiliki latency 4 tetapi initiation interval 1. Jadi jangan mengasumsikan latensi sama dengan okupansi resource.

List scheduling memelihara daftar node siap. Node siap ketika semua predecessor selesai menurut constraint latency, dan sumber daya tersedia. Prioritas dapat memakai jalur kritis ke output, register pressure, atau model target. Critical path adalah rantai dependensi berbobot yang membatasi waktu penyelesaian.

Dengan latensi positif, batas bawah waktu selesai adalah maksimum panjang jalur dan batas resource. Untuk satu issue per siklus dengan instruksi n, penyelesaian tidak lebih cepat dari n siklus jika latensi setiap instruksi paling sedikit satu. Ini bukan jaminan jadwal yang mencapai batas.

Contoh Python menghitung jalur kritis, memilih node siap dengan prioritas jalur kritis dan memverifikasi jadwal. Oracle mencoba semua permutasi instruksi yang topologis pada graph kecil; tiap urutan dijadwalkan sedini mungkin. Model hanya satu issue tanpa constraint resource lain.

<!-- python-test: cte10-scheduling -->
```python
from itertools import permutations
from functools import lru_cache

pred = {"L": (), "P": (), "Q": ("P",),
        "U": ("L",), "V": ("Q","U")}
lat = {"L":3,"P":1,"Q":1,"U":1,"V":1}
succ = {v: tuple(w for w in pred if v in pred[w]) for v in pred}

@lru_cache(None)
def priority(v):
    return lat[v] + max((priority(w) for w in succ[v]), default=0)

def schedule_greedy():
    issue = {}
    t = 0
    while len(issue) != len(pred):
        ready = [v for v in pred if v not in issue and
                 all(p in issue and issue[p]+lat[p]<=t for p in pred[v])]
        if ready:
            chosen = min(ready, key=lambda v:(-priority(v),v))
            issue[chosen] = t
        t += 1
    return issue

def schedule_order(order):
    issue = {}
    t = 0
    for v in order:
        if any(p not in issue for p in pred[v]):
            return None
        t = max([t] + [issue[p]+lat[p] for p in pred[v]])
        issue[v] = t
        t += 1
    return issue

def verify(issue):
    assert set(issue) == set(pred)
    assert len(set(issue.values())) == len(issue)
    for v in pred:
        for p in pred[v]:
            assert issue[v] >= issue[p] + lat[p]

def finish(issue):
    return max(issue[v] + lat[v] for v in issue)

g = schedule_greedy()
verify(g)
assert g == {"L":0,"P":1,"Q":2,"U":3,"V":4}
oracle = []
for order in permutations(pred):
    s = schedule_order(order)
    if s is not None:
        verify(s)
        oracle.append(finish(s))
assert finish(g) == min(oracle) == 5
assert finish(schedule_order(("P","Q","L","U","V"))) == 7
```

LLVM backend aktual dapat menjadwalkan tahap sebelum atau sesudah alokasi. Sebelum alokasi, kebebasan virtual register lebih besar, tetapi jadwal bisa meningkatkan banyaknya live value. Sesudah alokasi, constraint alias dan WAR/WAW fisik bisa lebih kuat. Tidak semua scheduling memakai algoritme identik.

**Landasan pengetahuan.** Jadwal legal dibuktikan dari dependence dan resource model; manfaat performa harus diukur pada target nyata. llvm-mca dapat memberi estimasi model mikroarsitektur yang didukung, bukan angka benchmark universal.

## CTE10.07 — ABI lowering, stack frame dan calling convention

ABI (Application Binary Interface) adalah kontrak tingkat biner yang memungkinkan fungsi dan kode dari modul berbeda saling berkomunikasi. Calling convention adalah aturan pemanggilan: lokasi argumen dan hasil, register yang boleh diubah atau harus dipertahankan, alignment stack, serta aturan khusus seperti varargs dan agregat.

*Lowering* berarti menerjemahkan konstruk abstrak menjadi langkah representasi lebih rendah yang memenuhi kontrak. Pemanggilan fungsi IR harus dipetakan ke register, stack, call instruction dan pemindahan hasil sesuai ABI.

Sebagai contoh belajar, System V AMD64 biasa menempatkan enam argumen integer/pointer sederhana pada rdi,rsi,rdx,rcx,r8,r9. Hasil integer sederhana umumnya rax. Argumen tambahan dapat lewat stack. Ini bukan aturan lengkap agregat, vektor, varargs, Microsoft x64 atau target lain.

Register caller-saved boleh berubah selama call. Jika caller masih membutuhkan nilainya, caller harus menjaganya, misalnya memilih callee-saved atau menyimpan ke stack. Register callee-saved yang dipakai callee harus dikembalikan nilainya sesuai ABI. Jangan menggunakan perbedaan caller/callee-saved sebagai kesimpulan bahwa semua register selalu disimpan.

Stack frame adalah wilayah/struktur penyimpanan yang menyertai pemanggilan fungsi. Dapat memuat return address (atau disimpan di register link pada ISA lain), saved register, local object, spill slot, dan outgoing argument area. Prologue menyiapkan frame, epilogue melepas/memulihkan sesuai kontrak. Frame pointer tidak selalu perlu; compiler dapat mengakses frame relatif SP jika aturan mengizinkan.

Model frame sederhana: spill 12 byte, saved register 8 byte, lokal 5 byte. Dengan asumsi layout awal dapat dikemas tanpa padding antara bagian, raw 25 byte. Alignment total 16 byte memberi:

```math
F=16\left\lceil\frac{25}{16}\right\rceil=32
```

Tetapi perhitungan ini bukan layout System V nyata. Setiap objek punya alignment sendiri; return address, lokasi SP saat masuk, red zone dan aturan call dapat mengubah jumlah yang harus disisihkan. Compiler target memiliki frame lowering untuk menangani kondisi tersebut.

Pada AMD64 System V, call biasa harus memenuhi alignment stack sesuai ABI; masuk fungsi mengalami efek return address yang dipush. Jangan sekadar menambahkan 32 byte tanpa mempertimbangkan SP awal dan saved register. Unwind/debug info juga memerlukan deskripsi prologue/epilogue yang benar.

Dalam LLVM, IR dapat memiliki calling convention dan atribut argumen seperti byval atau sret. DataLayout menjelaskan aspek layout dan ukuran target, tetapi tidak cukup menggantikan aturan calling convention. Backend lowering dan frame lowering harus menggunakan ABI yang tepat.

**Landasan pengetahuan.** Fungsi yang menghasilkan nilai benar ketika diuji sendirian belum tentu interoperabel dengan caller lain. Uji panggilan lintas modul, live-across-call, alignment, register preservation dan bentuk hasil yang digunakan target.

## CTE10.08 — Assembly, MC layer, object format dan relocation

Assembly adalah representasi tekstual instruksi dan directive untuk assembler. Assembler mengubahnya menjadi representasi mesin/object. Object file berisi section, symbol, data/instruction bytes dan informasi relocation yang dibutuhkan linker.

MC (Machine Code) layer LLVM merepresentasikan konstruksi rendah seperti MCInst, MCSymbol, MCSection, assembler, emitter dan streamer. Pada tingkat MC, konsep MachineInstr seperti virtual register, constant pool tingkat MachineFunction atau jump table abstrak tidak lagi sama bentuknya. MC layer mendukung emisi object/assembly serta alat assembler/disassembler.

Relocation berarti menyesuaikan field alamat ketika alamat akhir belum diketahui. Misal sebuah program mereferensikan symbol S pada section lain. Assembler mungkin belum mengetahui posisi akhir S. Object menyimpan jenis relocation yang memberi aturan linker untuk menyelesaikan field.

Model relocation hipotetis:

```math
R=S+A-P
```

S adalah alamat symbol, A addend, dan P alamat field relocation menurut kontrak. Misal S=0x1040, P=0x1000, A=-4. Maka:

```math
R=64-4=60=\mathrm{3C}_{16}
```

Jika field signed 8-bit, rentang representasi adalah −128..127. Nilai 60 muat. Nilai 128 tidak muat; linker tidak boleh sekadar memotong bila relocation menuntut range tertentu. Model ini menyerupai bentuk relocation PC-relative, tetapi semantik A/P, scale dan encoding bit sebenarnya harus diambil dari relocation target/object yang tepat.

ELF, COFF dan Mach-O adalah format object berbeda. Target triple memberi konteks arsitektur, vendor dan environment/system; format object serta ABI tidak boleh ditentukan hanya dari nama CPU. Simbol dan section mempunyai aturan visibility/alignment/linkage spesifik.

Perhatikan beda absolute dan PC-relative. Absolute dapat menghitung S+A; PC-relative menghitung terhadap P. Jika suatu relocation scale 4 (contoh branch word-aligned), selisih harus memenuhi alignment sebelum dibagi. Tidak semua relocation memakai rumus yang sama, dan pasangan relocation tertentu memecah bit alamat secara khusus.

Kode model berikut menguji field signed PC-relative. Mengodekan hasil menjadi byte rendah sesuai target hipotetis 8-bit; decoder menafsirkan tanda dan menghitung alamat kembali. Ini bukan linker ELF.

<!-- python-test: cte10-relocation-model -->
```python
def reloc(symbol, addend, place):
    r = symbol + addend - place
    if not -128 <= r <= 127:
        raise ValueError("relocation out of range")
    return r % 256

def recover(encoded, addend, place):
    assert 0 <= encoded < 256
    signed = encoded if encoded < 128 else encoded - 256
    return signed + place - addend

assert reloc(0x1040,-4,0x1000) == 0x3c
for place in (0,0x1000,0x2000):
    for addend in (-4,0,4):
        for r in range(-128,128):
            symbol = place + r - addend
            assert recover(reloc(symbol,addend,place),addend,place)==symbol
        for r in (-129,128):
            try:
                reloc(place+r-addend,addend,place)
            except ValueError:
                pass
            else:
                raise AssertionError("overflow accepted")
```

**Landasan pengetahuan.** Disassembly yang tampak benar bukan bukti object mempunyai relocation/linkage benar. Periksa object dan symbol/relocation serta uji link sesuai target. Jangan mengasumsikan object target asing dapat dijalankan pada host.

## CTE10.09 — Target backend testing dan correctness boundary

Backend mengubah program dengan semantik IR menjadi instruksi target. Correctness berarti perilaku yang dijanjikan untuk input terdefinisi tetap dipenuhi. Instruksi yang tampak cepat dapat salah untuk satu subtarget, constraint register, alias, relocation atau ABI.

Pisahkan jenis bukti:

- IR verifier: memeriksa aturan well-formedness tertentu, bukan kesetaraan semantik tiap transformasi.
- Machine verifier: memeriksa invariant representasi machine code pada konfigurasi yang sesuai.
- Codegen regression: periksa pola output assembly/MIR yang relevan bagi bug, dengan target dan feature eksplisit.
- Object/link check: periksa symbol, relocation, section, alignment dan link pada target.
- Execution test: jalankan hasil pada hardware target atau emulator yang sesuai, bandingkan oracle.
- Performance: ukur workload, versi, target/feature dan lingkungan. Ini terpisah dari correctness.

Test backend unsigned add i32 dengan nilai batas perlu mencakup 0, 1, maksimum 32-bit dan carry. Jika IR memiliki nsw/nuw, interpretasi overflow berbeda: jangan memasukkan overflow sebagai kasus yang mengharapkan hasil defined padahal flag membuat poison. Test input harus memenuhi premis semantik.

Untuk pengujian CodeGen, llc dapat menerima target triple/CPU/feature. FileCheck memeriksa output menurut pola, sehingga lebih baik menargetkan properti yang ingin dijamin daripada semua whitespace atau urutan tidak penting. Namun pengecekan FileCheck tidak membuktikan output menjalankan program dengan benar.

Contoh rencana diagnosis diferensial: IR yang sama diterjemahkan dua konfigurasi (misal optimisasi default dan terisolasi). Bedakan first mismatch pada IR/MIR/object/runtime. Bila hasil berbeda, periksa semantik input, flag target, ABI, dan kemungkinan bug pada oracle atau harness. Jangan langsung menyimpulkan salah satu compiler salah hanya karena output assembly berbeda.

Pada LLVM, TestingGuide membedakan unit/regression/whole-program tests. Regression CodeGen kecil dapat tinggal dalam folder target terkait di llvm/test. Test MIR dapat menargetkan pass tingkat mesin bila setup dan invariant benar. Build penuh, target tertentu dan eksekusi memerlukan toolchain yang tersedia; bab ini tidak menjalankan LLVM build atau mengklaim dukungan target tertentu.

**Landasan pengetahuan.** Bukti dibatasi apa yang diobservasi. Model Python menguji algoritme pengajaran; verifier menguji bentuk; check pattern menguji properti output; execution oracle menguji perilaku contoh. Jangan menggabungkan semua sebagai satu label lulus universal.


## Latihan (40 soal)

1. Def x lalu use x. Dependensi apa?
2. Use x lalu def x. Dependensi apa?
3. Dua write x berurutan. Dependensi?
4. Producer issue 2, latensi 3. Consumer paling cepat?
5. Node X lat3→Y lat2. Jalur kritis?
6. Unit latency 4 dan initiation interval 1. Apakah issue harus setiap 4?
7. Mengapa alias memori menghambat reorder?
8. List scheduling pilih node sebelum pred siap?
9. Apa efek scheduling terlalu dini terhadap register pressure?
10. Apakah llvm-mca sama benchmark fisik?
11. Apa kepanjangan ABI?
12. Apa calling convention?
13. System V AMD64 integer sederhana argumen pertama di mana?
14. Hasil integer sederhana AMD64 SysV?
15. Nilai caller-saved masih diperlukan setelah call. Apa lakukan?
16. Callee mengubah callee-saved register. Kewajiban?
17. Frame raw 17 byte align 16. Model total?
18. Apakah frame pointer selalu diperlukan?
19. Apa peran prologue/epilogue?
20. Apakah DataLayout menetapkan semua calling convention?
21. Apa isi object file?
22. Apa beda assembly dan MCInst?
23. R=S+A−P, S=0x2000,A=0,P=0x1FF0. R?
24. S=100,A=−4,P=110. R?
25. Signed 8-bit nilai 127 legal?
26. Signed 8-bit nilai −129 legal?
27. R=−1 encoded modulo 256?
28. Relocation scale4, selisih 10. Sah pada asumsi wajib aligned?
29. Apakah ELF sama dengan COFF?
30. Mengapa object asing tidak otomatis berjalan host?
31. IR verifier lulus. Apakah semantik pasti benar?
32. Machine verifier memeriksa apa?
33. Kapan FileCheck tepat?
34. Mengapa output assembly berbeda tidak langsung bug?
35. Apa target triple membantu tentukan?
36. Apa beda codegen check dan execution test?
37. Fungsi add nsw overflow. Bolehkah mengharapkan wrap biasa?
38. Apa pentingnya feature target eksplisit?
39. Kapan klaim benchmark sah?
40. Apa unit test model Python membuktikan?

## Evaluasi (10 soal)

4 poin per soal, target 32/40; aturan 1, metode 2, hasil/batas 1.

1. Instruksi A latency 4 pada issue0, B depends A latency1, C independen latency1. Beri jadwal single issue tercepat sederhana.
2. L0 lat3, U bergantung L issue2. Mengapa tidak legal?
3. Scheduling load keluar dari branch yang mungkin tidak dieksekusi. Risiko?
4. Frame raw 35 byte align 16 dalam model tanpa internal padding. Total?
5. Caller memerlukan register temp setelah call, register clobbered. Sebutkan dua opsi.
6. Symbol 0x1F00, place 0x1F80, A=0. R signed8?
7. Symbol 0x1F00, place 0x1F81, A=0. R?
8. Mengapa relocation PC-relative tidak bisa dipotong buta?
9. Rancang test backend ABI yang lebih kuat dari satu fungsi mandiri.
10. Codegen output check lulus tetapi executable gagal. Bagaimana diagnosis?

## Solusi latihan

1. RAW.
2. WAR.
3. WAW.
4. 5.
5. 5 siklus.
6. Tidak, dapat mulai per siklus pada model.
7. Akses mungkin merujuk lokasi yang sama dan mengubah hasil.
8. Tidak, melanggar dependency.
9. Nilai dapat hidup lebih lama, memperbesar pressure.
10. Tidak, estimasi model.
11. Application Binary Interface.
12. Aturan lokasi argumen/hasil, preserved register, stack dan kontrak call.
13. rdi.
14. rax.
15. Simpan/pilih lokasi preserved sesuai kontrak.
16. Pulihkan sesuai ABI.
17. 32 byte.
18. Tidak.
19. Menyiapkan/memulihkan frame dan state sesuai ABI.
20. Tidak.
21. Section, bytes, symbols, relocation dan metadata terkait.
22. Assembly teks; MCInst representasi konstruk instruksi rendah.
23. 16.
24. −14.
25. Ya.
26. Tidak.
27. 255=FF.
28. Tidak, 10 bukan kelipatan 4.
29. Tidak.
30. ISA/ABI/format/runtime dapat berbeda.
31. Tidak.
32. Invariant machine representation sesuai pass/config.
33. Untuk sifat output yang relevan dan stabil bagi regresi.
34. Banyak instruksi dapat mewujudkan semantik sama.
35. Arsitektur/environment/format dan konteks target.
36. Satu periksa output, lain menjalankan dan membandingkan perilaku.
37. Tidak; overflow signed menghasilkan poison pada premis flag.
38. Instruksi yang tersedia dan legality dapat bergantung feature.
39. Ada pengukuran nyata, workload, versi, target dan lingkungan.
40. Model sempit dan input teruji, bukan LLVM backend nyata.

## Solusi evaluasi

1. A0,C1,B4, selesai5; B tidak boleh issue sebelum4.
2. Hasil L siap3; 2<3.
3. Load dapat fault/efek observable; perlu bukti legal speculation, bukan sekadar independence data.
4. 48 byte; actual ABI perlu alignment objek/SP masuk.
5. Spill/save value atau alokasikan register preserved dengan aturan callee/caller benar.
6. −128, legal, encode 80 hex.
7. −129, reject dengan model signed8.
8. Field range/scale/encoding menentukan legalitas; pemotongan dapat menunjuk lokasi lain.
9. Caller/callee terpisah, argumen/hasil nilai batas, register live-across-call, stack alignment/preserved, target execution oracle.
10. Cari pertama mismatch IR/MIR/assembly/object/link/run; verifikasi target/ABI, oracle dan premis UB; buat regresi yang mereproduksi.

## Kredit dan batas sumber

- K39 MIT6.035 S10 [Lecture 13 Instruction Scheduling](https://ocw.mit.edu/courses/6-035-computer-language-engineering-spring-2010/57e66cfc08c1211c4220eb322768f338_MIT6_035S10_lec13.pdf), slides 9–25 (dependence, latency, list scheduling, priority), Project5 untuk correctness/performance distinction.
- K41 Cornell CS4120 [Calling Conventions](https://www.cs.cornell.edu/courses/cs4120/2021sp/notes/callconv/) (System V contoh simplified, stack, caller/callee contract).
- K40 LLVM commit 2078da43e25a4623cab2d0d60decddf709aaea28, [CodeGenerator.rst](https://github.com/llvm/llvm-project/blob/2078da43e25a4623cab2d0d60decddf709aaea28/llvm/docs/CodeGenerator.rst) (Scheduling, Prologue/Epilogue, MC), [WritingAnLLVMBackend.rst](https://github.com/llvm/llvm-project/blob/2078da43e25a4623cab2d0d60decddf709aaea28/llvm/docs/WritingAnLLVMBackend.rst), [TestingGuide.rst](https://github.com/llvm/llvm-project/blob/2078da43e25a4623cab2d0d60decddf709aaea28/llvm/docs/TestingGuide.rst) (unit, regression, whole program).

Semua model, latihan dan kode Python original. Tidak menguji LLVM target nyata, linker, machine verifier, atau performa perangkat fisik; target dan versi diperlukan untuk klaim actual codegen.
