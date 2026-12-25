# Bab 1.1 B — Kebenaran translasi, optimisasi dan pengujian

Sebuah compiler dapat menghasilkan kode yang berjalan. Tetapi bagaimana kita mengetahui kode tersebut sesuai program sumber? Kita membutuhkan arti "sama" yang jelas, serta cara menunjukkan batas suatu pembuktian.

## CTE01.05 — Observational equivalence dan correctness relation

*Observation* adalah hal yang dapat diamati dari program menurut model. *Equivalence* berarti kesetaraan berdasarkan kriteria tertentu.

Pada program murni yang selalu berhenti, hasil return dapat menjadi seluruh observasi. Pada program dengan I/O, return saja tidak cukup. Dua program sama-sama mengembalikan nol namun salah satunya mencetak pesan berbeda, berarti tidak setara jika output merupakan bagian kontrak.

Misalkan observasi model terdiri atas hasil dan jejak event:

```math
\operatorname{obs}(P,x)=(r,[e_1,\ldots,e_k]).
```

Compiler yang memelihara observasi harus memenuhi:

```math
\operatorname{obs}_S(P,x)=\operatorname{obs}_T(C(P),x).
```

Jika model memiliki error dan divergence, perlu memasukkan jenis outcome dan aturan termination. Dengan nondeterminisme, program mungkin memiliki himpunan jejak yang diizinkan. Compiler correctness dapat dinyatakan sebagai refinement, yakni target tidak memperkenalkan observasi yang dilarang oleh kontrak sumber, dengan asumsi input dan semantik yang tepat.

Jangan menyamakan refinement sederhana ini dengan keseluruhan definisi correctness untuk setiap bahasa concurrent. Pada C, undefined behavior dan unspecified behavior harus dibedakan. Pada LLVM IR, poison dan undef mempunyai aturan berbeda yang akan dipelajari.

**Contoh.** Bahasa aritmetika integer modulo 256. Ekspresi x+0 selalu sama dengan x karena hasil modulo tetap x. Transformasi tersebut sah pada model.

Namun bila ekspresi pengganti membuang pemanggilan yang memiliki efek I/O, kesetaraan nilai bukan keseluruhan observasi. Misalnya (emit(x),x) tidak dapat diganti hanya x apabila emit menghasilkan event wajib.

## CTE01.06 — Soundness, completeness dan batas analisis

*Soundness* menyatakan bahwa klaim positif oleh metode analisis benar sesuai spesifikasi. Contoh: analisis "pasti konstanta" tidak boleh memberi nilai 3 jika program sebenarnya bisa menghasilkan 7.

*Completeness* menyatakan bahwa metode mampu mengenali semua kasus yang memenuhi properti yang dimaksud. Analisis konservatif dapat sound tetapi tidak complete: ia boleh menjawab tidak tahu pada kasus yang sebenarnya konstanta.

Buat contoh CFG dengan satu percabangan input:
- bila kondisi benar: a=5,
- bila salah: a=5,
- setelah keduanya bergabung: gunakan a.

Analisis konstanta yang menggabung nilai dua jalur menyimpulkan a pasti 5.

Ubah cabang salah menjadi a=6. Analisis yang masih menyimpulkan 5 tidak sound. Analisis yang mengembalikan unknown untuk kedua contoh sound terhadap klaim konstanta (tidak membuat klaim palsu), tetapi tidak complete karena gagal menemukan 5 pada contoh pertama.

Dalam compiler, informasi konservatif penting karena transformasi ilegal dapat mengubah hasil program. Oleh karena itu biaya analisis, ketepatan dan batas pembuktian diseimbangkan. Kita masih dapat memakai informasi "unknown" untuk memilih codegen aman tanpa optimisasi tersebut.

Pada domain PCO, kita telah belajar batas computability. Hal itu tidak membuat seluruh analisis program mustahil, tetapi menunjukkan mengapa tidak ada analisis umum yang bisa selalu memutuskan semua properti nontrivial. Algoritma dataflow memanfaatkan representasi terbatas untuk menjamin terminasi analisis dengan ketepatan tertentu.

## CTE01.07 — Pass, invariant, verifier dan regression test

*Pass* adalah satu tahap analisis atau transformasi pada representasi program. Suatu pass dapat memeriksa fakta tanpa mengubah IR atau mengganti IR sesuai aturan.

*Invariant* adalah properti yang harus dipertahankan; misalnya setiap pemakaian nilai SSA didominasi definisinya dalam struktur yang sesuai.

*Verifier* memeriksa well-formedness representasi. Lolos verifier bukan jaminan bahwa optimisasi memelihara makna sumber. Contoh transformasi mengganti add menjadi sub mungkin masih memiliki IR yang sintaks dan tipe sah, tetapi hasil berbeda.

Kita membedakan tiga pengujian:
1. Verifier struktural: representation well-formed.
2. Test unit/analisis: hasil fakta atau transformasi tepat pada contoh.
3. Differential test: program asli dan program hasil transformasi dibandingkan melalui oracle yang sesuai.

### Model pass dan differential checking

Gunakan ekspresi pohon yang terdiri atas integer modulo 256, variabel x, add dan mul. Pass menyederhanakan identitas add 0, mul 1 dan constant folding.

<!-- python-test: cte-modular-optimization -->
```python
import itertools

M = 256

def evaluate(expr, x):
    op = expr[0]
    if op == "int":
        return expr[1] % M
    if op == "var":
        return x % M
    a = evaluate(expr[1], x)
    b = evaluate(expr[2], x)
    if op == "add":
        return (a + b) % M
    if op == "mul":
        return (a * b) % M
    raise AssertionError("unknown op")

def simplify(expr):
    op = expr[0]
    if op in ("int", "var"):
        return expr
    a, b = simplify(expr[1]), simplify(expr[2])
    if a[0] == b[0] == "int":
        return ("int", evaluate((op, a, b), 0))
    if op == "add":
        if b == ("int", 0):
            return a
        if a == ("int", 0):
            return b
    if op == "mul":
        if b == ("int", 1):
            return a
        if a == ("int", 1):
            return b
    return (op, a, b)

leaves = [("var",), ("int", 0), ("int", 1), ("int", 255)]
trees = [(op, a, b) for op, a, b
         in itertools.product(("add", "mul"), leaves, leaves)]
for tree in trees:
    new = simplify(tree)
    for value in range(M):
        assert evaluate(tree, value) == evaluate(new, value)
assert simplify(("add", ("var",), ("int", 0))) == ("var",)
```

Test ini mencakup 32 pohon dua operand ×256 input =8192 perbandingan hasil. Kita juga dapat membuktikan aturan dengan aljabar modular dan induksi struktur. Karena grammar model berisi pohon lebih besar daripada dua operand, test terhingga bukan bukti semua pohon.

Model ini tidak mempunyai efek samping, memory, poison atau flags. Transformasi pada LLVM dengan efek tambahan harus mengikuti aturan LangRef. Jangan memindahkan identitas secara membabi buta dari model integer murni ke semua ekspresi C/LLVM.

## CTE01.08 — LLVM ecosystem, versi pin dan evidence

LLVM bukan satu bahasa sumber baru. Proyek ini menyediakan infrastruktur IR, analisis, transformasi, target codegen dan tool, serta frontend/runtime/linker pada subproyek.

LLVM LangRef adalah referensi semantik IR. Naskah ini mematok tag llvmorg-21.1.8, commit:

```text
2078da43e25a4623cab2d0d60decddf709aaea28
```

Tag yang merujuk pada commit tersebut diverifikasi melalui signed tag GitHub. Halaman HTML release 21.1.8 tidak dapat diakses oleh alat penelitian; kita menggunakan file resmi Git pada commit tepat. Ini tidak berarti branch main LLVM saat ini identik.

IR tersedia sebagai representasi dalam memori, bitcode dan bentuk teks. LangRef membedakan syntax yang diterima parser dengan program yang well-formed menurut verifier.

Contoh berikut menunjukkan fungsi integer yang menambah dua. Instruksi add tidak diberi flags tambahan. Program main mengecek hasil sederhana dan mengembalikan status 0 ketika benar.

<!-- llvm-ir-test: cte-first-ir -->
```llvm
define i32 @plus_two(i32 %x) {
entry:
  %result = add i32 %x, 2
  ret i32 %result
}

define i32 @main() {
entry:
  %r = call i32 @plus_two(i32 5)
  %ok = icmp eq i32 %r, 7
  %status = select i1 %ok, i32 0, i32 1
  ret i32 %status
}
```

%r adalah nama lokal nilai SSA; @plus_two simbol fungsi global. Kita akan memahami instruksi dan tipe tersebut secara rinci di Bab 6–7. Untuk sekarang, periksa arti dan oracle: plus_two(5) = 7, main return 0. Gate CI Clang menjalankan file IR lengkap ini dengan mode optimisasi yang tercatat. Ia bukan bukti semua backend LLVM atau API C++ pass telah dieksekusi.

Jika ingin menyelidiki LLVM upstream, mulailah dari source revision yang jelas, reproduksi masalah, test gagal yang minimal, perbaiki hanya bagian relevan, dan tunjukkan test lulus. Pengiriman PR membutuhkan peninjauan dan pemahaman pemilik akun, bukan sekadar output AI. Bab 11 menguraikan panduan upstream aktual.

## Latihan bertingkat

1. Dalam aritmetika modulo 256 hitung 255+1. Apakah menyederhanakan tambah 0 mengubah hasil?
2. Dalam aritmetika modulo 256 hitung 251+5. Apakah menyederhanakan tambah 0 mengubah hasil?
3. Dalam aritmetika modulo 256 hitung 200+100. Apakah menyederhanakan tambah 0 mengubah hasil?
4. Dalam aritmetika modulo 256 hitung 0+255. Apakah menyederhanakan tambah 0 mengubah hasil?
5. Dalam aritmetika modulo 256 hitung 128+128. Apakah menyederhanakan tambah 0 mengubah hasil?
6. Dalam aritmetika modulo 256 hitung 111+1. Apakah menyederhanakan tambah 0 mengubah hasil?
7. Dalam aritmetika modulo 256 hitung 17+99. Apakah menyederhanakan tambah 0 mengubah hasil?
8. Dalam aritmetika modulo 256 hitung 250+7. Apakah menyederhanakan tambah 0 mengubah hasil?
9. Dalam aritmetika modulo 256 hitung 15+241. Apakah menyederhanakan tambah 0 mengubah hasil?
10. Dalam aritmetika modulo 256 hitung 3+8. Apakah menyederhanakan tambah 0 mengubah hasil?
11. Di join, cabang satu memberi a=1, cabang lain a=2. Apakah analisis pasti konstanta boleh memberi satu nilai?
12. Di join, cabang satu memberi a=10, cabang lain a=10. Apakah analisis pasti konstanta boleh memberi satu nilai?
13. Di join, cabang satu memberi a=15, cabang lain a=15. Apakah analisis pasti konstanta boleh memberi satu nilai?
14. Di join, cabang satu memberi a=0, cabang lain a=1. Apakah analisis pasti konstanta boleh memberi satu nilai?
15. Di join, cabang satu memberi a=7, cabang lain a=7. Apakah analisis pasti konstanta boleh memberi satu nilai?
16. Di join, cabang satu memberi a=4, cabang lain a=9. Apakah analisis pasti konstanta boleh memberi satu nilai?
17. Di join, cabang satu memberi a=13, cabang lain a=13. Apakah analisis pasti konstanta boleh memberi satu nilai?
18. Di join, cabang satu memberi a=255, cabang lain a=0. Apakah analisis pasti konstanta boleh memberi satu nilai?
19. Di join, cabang satu memberi a=1, cabang lain a=1. Apakah analisis pasti konstanta boleh memberi satu nilai?
20. Di join, cabang satu memberi a=5, cabang lain a=4. Apakah analisis pasti konstanta boleh memberi satu nilai?
21. Apa yang dimaksud observational equivalence?
22. Beri contoh return sama namun observasi berbeda.
23. Apa arti soundness analisis?
24. Apa arti completeness?
25. Bisakah selalu unknown tetap sound?
26. Apa beda verifier dan equivalence test?
27. Apakah verifier lulus menjamin perubahan add→sub benar?
28. Apa arti pass?
29. Apa arti invariant SSA?
30. Apa dasar penyederhanaan x+0 modulo?
31. Apakah boleh menghapus operasi dengan I/O hanya karena nilai hasil tak dipakai?
32. Berapa pohon yang diuji model Python?
33. Berapa perbandingan hasil?
34. Apakah model membuktikan semua pohon bertingkat?
35. Apa perbedaan branch main LLVM dan release tag?
36. Apakah bitcode dan textual IR dua bahasa berbeda?
37. Apa fungsi @ pada IR contoh?
38. Apa fungsi % pada IR contoh?
39. Hasil main dari contoh plus_two(5)?
40. Mengapa upstream PR membutuhkan revisi dan test?

## Pembahasan latihan

1. 0; tidak mengubah hasil pada model murni.
2. 0; tidak mengubah hasil pada model murni.
3. 44; tidak mengubah hasil pada model murni.
4. 255; tidak mengubah hasil pada model murni.
5. 0; tidak mengubah hasil pada model murni.
6. 112; tidak mengubah hasil pada model murni.
7. 116; tidak mengubah hasil pada model murni.
8. 1; tidak mengubah hasil pada model murni.
9. 0; tidak mengubah hasil pada model murni.
10. 11; tidak mengubah hasil pada model murni.
11. Tidak, unknown karena berbeda.
12. Ya, 10 bila kedua cabang adalah semua jalur.
13. Ya, 15 bila kedua cabang adalah semua jalur.
14. Tidak, unknown karena berbeda.
15. Ya, 7 bila kedua cabang adalah semua jalur.
16. Tidak, unknown karena berbeda.
17. Ya, 13 bila kedua cabang adalah semua jalur.
18. Tidak, unknown karena berbeda.
19. Ya, 1 bila kedua cabang adalah semua jalur.
20. Tidak, unknown karena berbeda.
21. Kesamaan observasi yang ditentukan model, bukan harus instruksi sama.
22. Dua fungsi return 0, salah satunya mencetak event berbeda.
23. Klaim fakta yang dihasilkan benar sesuai semantik.
24. Semua fakta yang berlaku menurut properti dapat ditemukan.
25. Ya untuk analisis yang hanya menyatakan fakta yang terbukti; tetapi tidak complete.
26. Verifier struktur/aturan IR; equivalence test membandingkan behavior.
27. Tidak, kedua instruksi bisa well-formed namun hasil berbeda.
28. Tahap analisis/transformasi pada IR.
29. Properti definisi/pemakaian dan dominance yang harus dijaga.
30. Identitas aditif modulo.
31. Tidak tanpa membuktikan efek tidak diperlukan.
32. 2 operator ×4×4 daun=32.
33. 32×256=8192.
34. Tidak; perlu pembuktian struktur atau test tambahan.
35. Main bergerak; tag mematok revisi tertentu.
36. Keduanya representasi IR yang bersesuaian dalam model LLVM.
37. Nama global seperti fungsi.
38. Nama lokal nilai/parameter/label sesuai sintaks.
39. 0 jika hasil add 7 dan comparison benar.
40. Agar perbaikan dapat diperiksa, direproduksi dan tidak memperkenalkan regresi.

## Evaluasi mandiri

1. Definisikan semantik observasional untuk bahasa dengan return dan emit.
2. Berikan contoh analisis sound tidak complete.
3. Mengapa compiler tidak harus mengenali semua optimisasi legal?
4. Buktikan identitas tambah nol modulo 256.
5. Buktikan folding pohon dua konstanta di model.
6. Apa risiko mereplikasi model ke LLVM IR flags?
7. Rancang mutation test untuk model simplify.
8. Apa perbedaan well-formed dan semantically equivalent?
9. Jelaskan mengapa satu test Clang IR bukan bukti LLVM seluruhnya benar.
10. Tulis minimal ledger regresi compiler.

## Pembahasan evaluasi

1. Pasangan return serta urutan event emit pada input tertentu; tambahkan failure/divergence jika bahasa memasukkannya.
2. Selalu unknown untuk fakta konstanta; tidak membuat klaim palsu tetapi melewatkan a=5 dari dua cabang sama.
3. Analisis konservatif dapat melewatkan kesempatan tanpa mengubah correctness; biaya dan batas decidability relevan.
4. (x+0) mod 256 = x mod256, jadi nilai sama untuk setiap integer.
5. Evaluate kedua konstanta, lakukan op lalu mod; mengganti dengan literal sisa mempertahankan nilai untuk seluruh x karena tidak bergantung x.
6. Flags dan poison mengubah semantik operasi; perlu peraturan LangRef untuk transformasi legal.
7. Ganti identitas add 0 dengan literal 0, lalu uji x nonnol; hasil berbeda sehingga oracle mendeteksi.
8. Well-formed memastikan aturan struktur/tipe; equivalence menjamin observasi yang sama.
9. Uji satu program/versi/target/flags dan oracle; tidak mencakup semua passes, backend, input.
10. Source revision, command, tool version/target, input IR, expected check, outcome sebelumnya dan sesudah; batas test.

Target 24/30. Pastikan memahami batas bukti verifier dan differential test sebelum membuat pass sendiri.

## Kredit sumber

- K39 MIT6.035 S10 [L1 actual](https://ocw.mit.edu/courses/6-035-computer-language-engineering-spring-2010/8dc4035e5495150d4c45b150c9196c01_MIT6_035S10_lec01.pdf), K29 L11 bagian actual CFG dan optimization passes; model observasi dan soundness/complete pengayaan formal orisinal.
- K40 official LLVM [LangRef.rst pada commit 2078da43](https://github.com/llvm/llvm-project/blob/2078da43e25a4623cab2d0d60decddf709aaea28/llvm/docs/LangRef.rst), lines1–140 actual Introduction/Well-Formedness/Identifiers. Signed tag llvmorg-21.1.8 dipin; tidak mengklaim versi main terkini. Contoh LLVM IR baru, bukan reproduksi contoh source. Contoh marked Python/IR diuji melalui CI kampanye ini; detail compiler dan hash disimpan oleh gate.
