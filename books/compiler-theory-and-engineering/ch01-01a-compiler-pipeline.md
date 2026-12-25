# Bab 1.1 A — Apa yang dilakukan compiler

Kita telah belajar cara program C diterjemahkan dan dijalankan. Selanjutnya kita masuk ke bagian dalam penerjemah: bagaimana teks program diubah menjadi representasi yang dapat dipahami, diperiksa dan dieksekusi oleh mesin.

Tujuan akhir bukan sekadar berhasil menjalankan perintah clang. Kita ingin mampu menelusuri suatu perubahan compiler, menulis test yang menguji kontrak, dan memahami ketika suatu optimisasi salah.

## CTE01.01 — Bahasa sumber, bahasa target dan compiler

Kata compiler berasal dari gagasan menghimpun atau menyusun. Dalam ilmu komputer, compiler adalah alat yang mentransformasikan program dari satu representasi ke representasi lain dengan kontrak semantik.

Bahasa sumber adalah representasi yang diterima. Bahasa target adalah representasi yang dihasilkan. Contoh: sumber C dapat diterjemahkan menjadi LLVM IR, kemudian instruksi mesin RISC-V atau x86-64. Tidak semua compiler langsung menghasilkan kode mesin.

Definisikan secara abstrak compiler parsial C sebagai fungsi dari program sumber ke program target, atau diagnosis jika sumber tidak diterima. Kita tidak mengasumsikan bahwa setiap teks acak merupakan program sah.

Semantik program menyatakan kemungkinan hasil dari eksekusi dengan input tertentu. Untuk model deterministik murni, jika program P menghasilkan nilai v untuk input x, compiler yang benar harus menghasilkan Q yang menghasilkan v dengan input bersesuaian.

```math
\operatorname{Eval}_S(P,x)=\operatorname{Eval}_T(C(P),x).
```

S dan T menunjukkan semantik bahasa sumber dan target. Persamaan ini belum lengkap untuk efek I/O, exception, concurrency, kondisi tak terdefinisi atau program yang tidak berhenti. Kita akan memperluasnya.

### Translator tidak selalu satu arah

Assembler menerjemahkan representasi assembly ke kode objek untuk arsitektur tertentu. Transpiler menerjemahkan program tingkat sumber ke bahasa sumber lain. Compiler memiliki makna lebih luas daripada sekadar "membuat executable".

Bahasa dan cara implementasi tidak sama. Banyak bahasa dapat mempunyai interpreter sekaligus compiler. LLVM IR dapat dipakai sebagai target frontend maupun input optimizer/backend.

**Epistemologi.** Untuk menentukan kebenaran compiler, perlu spesifikasi program sumber dan bahasa target yang dipin. Tes output saja tidak dapat membuktikan semua translasi benar, tetapi bisa mendeteksi kontradiksi konkret.

## CTE01.02 — Interpreter, AOT, JIT dan trade-off

Interpreter menjalankan representasi program dengan proses evaluasi pada saat eksekusi. Interpreter tidak harus selalu membaca teks mentah; dapat mengeksekusi AST, bytecode atau bentuk lain.

AOT berarti *ahead of time*: translasi ke representasi eksekusi dilakukan sebelum menjalankan workload. JIT (*just in time*) melakukan sebagian translasi selama eksekusi atau ketika dibutuhkan.

Kita tidak akan menyatakan compiler selalu lebih cepat daripada interpreter. Interpreter dapat mempunyai biaya setup rendah. JIT dapat memanfaatkan informasi runtime. AOT dapat menghasilkan code yang mudah dipaketkan dan memiliki biaya setup berbeda.

Gunakan model:
- waktu menjalankan sekali dengan interpreter = I,
- biaya compile sekali = C,
- waktu menjalankan sekali sesudah kompilasi = R.

Untuk N eksekusi:

```math
T_{\mathrm{interp}}=NI,\qquad T_{\mathrm{compiled}}=C+NR.
```

Jika I>R, compiled lebih cepat pada total model ketika:

```math
N>\frac{C}{I-R}.
```

Jika I≤R dan C≥0, penghematan yang diasumsikan tidak terjadi.

**Contoh.** Biaya compile 120 ms, interpreter 8 ms per tugas, compiled 2 ms per tugas. Titik seri $120/(8-2)=20$. Pada 20 tugas, kedua total 160 ms. Mulai tugas ke-21, model compiled unggul. Angka ini hipotesis, bukan pengukuran LLVM atau interpreter nyata.

JIT memiliki komponen biaya lain seperti profiling, warm-up, optimisasi ulang, deoptimisasi dan code cache. Kita belum merinci strategi runtime ini; domain Programming Language Design mengembangkan VM dan GC.

## CTE01.03 — Frontend, middle-end, backend dan toolchain boundaries

Frontend memahami struktur serta makna sumber. Lazimnya terdiri atas:
- lexical analysis: mengubah karakter menjadi token;
- syntax analysis: membangun struktur grammar;
- semantic analysis: resolusi nama, pemeriksaan tipe dan aturan bahasa;
- lowering: mengubah representasi ke IR yang sesuai.

Middle-end menganalisis dan memodifikasi IR. Tujuannya bisa correctness, canonical form, pengurangan instruksi, memori, ukuran atau performa. Tidak setiap pass adalah optimisasi.

Backend memilih instruksi target, mengelola register, stack frame, ABI, jadwal instruksi dan pembentukan kode mesin/objek.

Gambarkan batas model:

```text
source text
    -> tokens
    -> parsed AST
    -> checked / typed AST
    -> IR
    -> verified + transformed IR
    -> target machine representation
    -> object code
    -> executable (linker)
```

LLVM memiliki komponen di beberapa tahap ini, sedangkan Clang adalah frontend C/C++/Objective-C beserta tooling terkait. LLD adalah linker dalam proyek LLVM. Tidak semua aspek compiler ada dalam satu executable atau library.

DataLayout dan target triple menunjukkan bahwa "IR machine-independent" bukan berarti setiap IR otomatis portable tanpa memperhatikan target. Layout objek, ABI, semantik sumber dan intrinsic target dapat membuat IR bergantung platform.

## CTE01.04 — Syntax, static semantics dan dynamic semantics

Syntax menentukan bentuk program. Sebuah grammar kecil dapat menerima ekspresi integer dan operator plus. Namun bentuk yang sah belum menjamin program bermakna sesuai aturan tipe.

Contoh bahasa pengajaran:
- literal integer berisi bilangan.
- literal bool berisi true atau false.
- plus hanya menerima dua integer dan menghasilkan integer.

Ekspresi 3+4 sah secara syntax dan static semantics. Ekspresi true+4 bisa sah secara syntax apabila grammar menerima semua literal pada posisi operand, tetapi melanggar static semantics bahasa kecil ini.

Dynamic semantics menentukan hasil ketika program benar-benar dievaluasi. Contohnya 3+4 menghasilkan 7.

Perhatikan C memiliki aturan yang berbeda untuk bool dan integer; contoh bahasa kecil tidak harus meniru C.

Static semantic check tidak membuktikan seluruh program akan berjalan benar. Hal seperti pembagian nol dapat tergantung input runtime, dan memutuskan semua properti program umum memiliki batas computability. Kita mengembangkan checker sesuai aturan bahasa, bukan alat ramal sempurna.

### Model yang dapat diuji

Kode Python berikut merupakan contoh lexical/syntax/semantic separation yang sangat kecil. Ia menerima tepat tiga token dalam bentuk "literal + literal", bukan parser umum.

<!-- python-test: cte-phase-contract -->
```python
def lex(source):
    out = []
    for token in source.split():
        if token == "+":
            out.append(("plus", None))
        elif token in ("true", "false"):
            out.append(("bool", token == "true"))
        elif token.isascii() and token.isdecimal():
            out.append(("int", int(token)))
        else:
            raise ValueError("lex")
    return out

def parse(tokens):
    if len(tokens) != 3 or tokens[1][0] != "plus":
        raise ValueError("syntax")
    return ("add", tokens[0], tokens[2])

def check_and_eval(tree):
    op, left, right = tree
    if op != "add" or left[0] != "int" or right[0] != "int":
        raise ValueError("type")
    return left[1] + right[1]

def run(source):
    return check_and_eval(parse(lex(source)))

assert run("3 + 4") == 7
assert run("0 + 20") == 20
for source, category in [
    ("3 # 4", "lex"),
    ("3 +", "syntax"),
    ("true + 4", "type"),
]:
    try:
        run(source)
    except ValueError as e:
        assert str(e) == category
    else:
        raise AssertionError("expected rejection")
```

Marker ini berarti program lengkap ditargetkan untuk gate Python; hasil aktual ditunjukkan CI. Model memiliki batas yang disengaja: token harus terpisah spasi, tak ada unary minus, hanya satu operasi, bilangan Python berbeda dari integer fixed-width bahasa mesin. Jangan menilai program ini sebagai lexer lengkap.

## Latihan berjenjang

1. Compile 100 ms, interpreter 10 ms/eksekusi, compiled 5 ms. Berapa N integer terkecil sehingga compiled unggul pada total?
2. Compile 120 ms, interpreter 8 ms/eksekusi, compiled 2 ms. Berapa N integer terkecil sehingga compiled unggul pada total?
3. Compile 75 ms, interpreter 7 ms/eksekusi, compiled 2 ms. Berapa N integer terkecil sehingga compiled unggul pada total?
4. Compile 300 ms, interpreter 12 ms/eksekusi, compiled 3 ms. Berapa N integer terkecil sehingga compiled unggul pada total?
5. Compile 50 ms, interpreter 6 ms/eksekusi, compiled 4 ms. Berapa N integer terkecil sehingga compiled unggul pada total?
6. Compile 90 ms, interpreter 10 ms/eksekusi, compiled 1 ms. Berapa N integer terkecil sehingga compiled unggul pada total?
7. Compile 40 ms, interpreter 5 ms/eksekusi, compiled 3 ms. Berapa N integer terkecil sehingga compiled unggul pada total?
8. Compile 200 ms, interpreter 20 ms/eksekusi, compiled 4 ms. Berapa N integer terkecil sehingga compiled unggul pada total?
9. Compile 99 ms, interpreter 9 ms/eksekusi, compiled 6 ms. Berapa N integer terkecil sehingga compiled unggul pada total?
10. Compile 18 ms, interpreter 6 ms/eksekusi, compiled 4 ms. Berapa N integer terkecil sehingga compiled unggul pada total?
11. Model run menerima "1 + 2". Beri hasil.
12. Model run menerima "7 + 8". Beri hasil.
13. Model run menerima "0 + 9". Beri hasil.
14. Model run menerima "5 + 3". Beri hasil.
15. Model run menerima "18 + 1". Beri hasil.
16. Model run menerima "20 + 30". Beri hasil.
17. Model run menerima "10 + 10". Beri hasil.
18. Model run menerima "14 + 7". Beri hasil.
19. Model run menerima "2 + 17". Beri hasil.
20. Model run menerima "19 + 0". Beri hasil.
21. Apa definisi compiler?
22. Apakah target harus kode mesin?
23. Apa beda interpreter dan compiler?
24. Apakah bahasa tertentu hanya dapat diinterpretasi?
25. Apa itu AOT?
26. Apa itu JIT?
27. Apakah compiled otomatis lebih cepat pada satu eksekusi?
28. Apa tugas lexer?
29. Apa tugas parser?
30. Apa tugas semantic checker?
31. Apa itu IR?
32. Apa tugas middle-end?
33. Apa tugas backend?
34. Apa perbedaan assembler dengan linker?
35. Apakah IR sama portabel untuk semua target?
36. Model 'true + 4' salah di tahap mana?
37. Model '3 #' salah di tahap mana?
38. Model '3 +' salah di tahap mana?
39. Apakah static checker menjamin semua input aman?
40. Mengapa source span penting?

## Pembahasan latihan

1. N>100/(10-5)=20, jadi 21.
2. N>120/(8-2)=20, jadi 21.
3. N>75/(7-2)=15, jadi 16.
4. N>300/(12-3)=33.333333333333336, jadi 34.
5. N>50/(6-4)=25, jadi 26.
6. N>90/(10-1)=10, jadi 11.
7. N>40/(5-3)=20, jadi 21.
8. N>200/(20-4)=12.5, jadi 13.
9. N>99/(9-6)=33, jadi 34.
10. N>18/(6-4)=9, jadi 10.
11. 3, kedua operand bertipe int.
12. 15, kedua operand bertipe int.
13. 9, kedua operand bertipe int.
14. 8, kedua operand bertipe int.
15. 19, kedua operand bertipe int.
16. 50, kedua operand bertipe int.
17. 20, kedua operand bertipe int.
18. 21, kedua operand bertipe int.
19. 19, kedua operand bertipe int.
20. 19, kedua operand bertipe int.
21. Translator antar representasi program dengan kontrak semantik.
22. Tidak, dapat berupa IR, bytecode atau bahasa sumber lain.
23. Interpreter mengevaluasi pada eksekusi; compiler menerjemahkan representasi untuk dieksekusi kemudian.
24. Tidak selalu; strategi implementasi berbeda dari spesifikasi bahasa.
25. Ahead-of-time compilation.
26. Just-in-time compilation, sebagian translasi dilakukan saat runtime.
27. Tidak; biaya kompilasi dan runtime harus dihitung.
28. Mengenali token dari sumber.
29. Membangun struktur grammar dari token.
30. Memeriksa aturan makna seperti nama dan tipe.
31. Intermediate representation.
32. Analisis dan transformasi IR, termasuk optimisasi/canonicalization.
33. Lowering ke target instructions/register/ABI/object.
34. Assembler menghasilkan objek dari assembly; linker menyelesaikan simbol dan menyusun keluaran.
35. Tidak; data layout, target, intrinsic dan semantik sumber dapat bergantung target.
36. Static semantics checker, karena plus memerlukan int.
37. Lexer karena # tidak dikenali.
38. Parser karena pola token tidak lengkap.
39. Tidak, ada kondisi dynamic dan batas computability.
40. Untuk mengaitkan diagnosis dengan lokasi input asal.

## Evaluasi mandiri

1. Jelaskan kontrak compiler dalam model nilai deterministic.
2. C=90 ms, I=5 ms, R=2 ms. Bandingkan total 20 dan 40 eksekusi.
3. Beri kasus JIT dapat berbeda dari AOT.
4. Urutkan frontend, IR, middle-end, backend, linker.
5. Beda syntax tree dan type validity?
6. Untuk grammar yang menerima bool dan int, jelaskan true+4.
7. Mengapa lexical grammar tidak selalu langsung menentukan error '3x'?
8. Apakah mensyaratkan program hasil lebih cepat bagian dari semua compiler correctness?
9. Jelaskan batas model Python.
10. Bagaimana melakukan test negatif tiap fase?

## Pembahasan evaluasi

1. Untuk sumber valid P dan input x, semantik target C(P) pada x menghasilkan nilai sama dengan semantik sumber P.
2. N20: interp100, comp130; N40: interp200, comp170. Seri N30.
3. JIT bisa mengoptimasi berdasarkan tipe/nilai runtime dan melakukan deoptimisasi, dengan ketambahan warm-up; AOT mengkompilasi sebelumnya.
4. Frontend lex/parse/check/lower; IR; middle-end transforms; backend codegen; linker menyusun objek.
5. Tree membuktikan struktur grammar teridentifikasi; type validity memerlukan aturan tipe.
6. Bisa terparse, tetapi semantic check bahasa kecil menolak operand bool.
7. Aturan token tergantung bahasa. C preprocessing numbers dan lexer syntactic contexts berbeda; model toy harus menjelaskan aturan eksplisit.
8. Tidak, correctness semantik berbeda dari sasaran kinerja.
9. Tiga token terpisah spasi, int tanpa tanda, satu plus, integer Python, bukan produksi lexer/parser lengkap.
10. Teks token ilegal, urutan token salah, operand tipe salah, dan expected diagnosis fase; jangan hanya assert bahwa gagal.

Target 24/30. Tiga poin setiap soal: kontrak, derivasi, interpretasi. Jangan menganggap implementasi compiler atau interpreter ditentukan hanya oleh nama bahasa.

## Kredit sumber

- K39 Saman Amarasinghe/Martin Rinard, MIT6.035 S10 [Lecture 1 Introduction](https://ocw.mit.edu/courses/6-035-computer-language-engineering-spring-2010/8dc4035e5495150d4c45b150c9196c01_MIT6_035S10_lec01.pdf) actual pp4–39 (PDF indexes3–36) tentang tahap dan anatomy compiler; [K29 MIT6.004 L11](https://ocw.mit.edu/courses/6-004-computation-structures-spring-2017/pages/c11/c11s1/) actual interpreter/compile, templates dan CFG. Pernyataan umum lebih cepat/tipenya runtime tidak universal; contoh AOT/JIT dibatasi model.
- K40 LLVM 21.1.8 pinned tag signed commit 2078da43e25a4623cab2d0d60decddf709aaea28, dokumentasi resmi source GitHub sesuai locator pada bab berikutnya. Dragon Book, Cooper/Torczon dan Appel belum dibaca penuh; jangan menyamakan daftar pustaka kuliah dengan audit buku. Kode test Python dan semua soal original.
