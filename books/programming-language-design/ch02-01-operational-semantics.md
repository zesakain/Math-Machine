# Bab 2.1 A — Semantik operasional dan evaluasi

Sebelum bab ini, parser sudah menghasilkan AST. Namun pohon belum menjelaskan akibat menjalankan program. Bab ini menentukan arti program melalui aturan yang dapat diikuti dengan tangan, lalu membandingkannya dengan interpreter. Kita memakai bahasa kecil Rasa, bukan Lox, Python, atau C.

## PLD02.01 — Nilai dan representasi

Nilai adalah hasil yang dapat dipakai operasi bahasa. Bedakan teks "17", node literal integer 17, dan nilai bilangan 17. Ketiganya berkaitan tetapi bukan benda yang sama.

Semantik berasal dari bahasa Yunani semantikos, berkaitan dengan makna. Ketika merancang bahasa, pertanyaannya bukan hanya apakah suatu kalimat benar secara tata bahasa, tetapi apa yang dijamin ketika kalimat itu dijalankan.

Rasa memiliki integer tak berbatas secara matematis (implementasi terbatas memori), Boolean, teks, dan nil. Nil berbeda dari teks kosong, bilangan nol, serta Boolean false. Operator tambah menerima dua integer atau dua teks; kombinasi lain gagal. Integer negatif sah sebagai nilai, walaupun sintaks literal boleh memerlukan operasi negasi.

Interpreter di Python tidak boleh begitu saja menggunakan semua aturan host. Python memperlakukan bool sebagai subkelas int; Rasa tidak. Python dapat menggabungkan daftar menggunakan tambah; Rasa belum memiliki daftar. Representasi yang dipilih boleh menggunakan object Python, tetapi kontrak bahasa berasal dari spesifikasi Rasa.

Nilai adalah domain keluaran. AST adalah domain masukan. Suatu ekspresi yang benar secara sintaks dapat gagal ketika dievaluasi; tidak semua pemetaan dari AST ke nilai total.

## PLD02.02 — Aturan evaluasi

Notasi e ⇓ v berarti ekspresi e selesai dengan nilai v. Ini adalah semantik operasional big-step: kita menghubungkan ekspresi awal dengan hasil akhir, tanpa memuat semua langkah mesin satu per satu.

Untuk literalisme dan tambah integer:

```math
\frac{}{n\Downarrow n}
\qquad
\frac{e_1\Downarrow n_1\quad e_2\Downarrow n_2}
{e_1+e_2\Downarrow n_1+n_2}
```

Garis horizontal memisahkan premis (yang harus terbukti) dari kesimpulan. Aturan tambah di sini hanya untuk operand integer; teks memiliki aturan lain. Premis tidak berarti parser menambahkan dua AST. Evaluasi masing-masing AST terlebih dahulu.

Contoh pohon (3+4)*2 mempunyai hasil 14: 3 ⇓ 3, 4 ⇓ 4, jumlah ⇓ 7, 2 ⇓ 2, lalu perkalian ⇓ 14.

Secara small-step, operasi mengganti subekspresi yang siap dengan nilainya. Dengan urutan kiri dahulu:

```math
(3+4)\cdot2\longrightarrow7\cdot2\longrightarrow14
```

Big-step nyaman untuk hasil, small-step nyaman untuk jejak, divergensi dan interleaving. Dalam bahasa deterministik, setiap konfigurasi nonfinal mempunyai paling banyak satu langkah sah. Tidak adanya derivasi big-step tidak membedakan divergensi dari kegagalan kecuali kegagalan diberi aturan hasil sendiri.

Epistemologi: bukti hasil menggunakan aturan, bukan kesan bahwa kode "kelihatannya" menghitung angka. Implementasi diuji melawan aturan itu.

## PLD02.03 — Urutan evaluasi

Urutan evaluasi berbeda dari precedence. Precedence menentukan struktur AST. Urutan menentukan anak mana yang dikerjakan dahulu.

Rasa menambahkan operasi pengamatan tap(label,e): evaluasi e, catat label dan hasil, kembalikan nilai. Ini bukan bagian dari aritmetika murni.

Ekspresi tap(A,3)+tap(B,4) memiliki hasil 7 dan jejak A:3, B:4. Jika evaluasi kanan lebih dahulu, hasil numerik tetap 7 tetapi observasi berbeda. Karena Rasa menetapkan kiri-ke-kanan, interpreter kedua salah.

Untuk jejak t, notasi e ⇓ (v,t) memisahkan hasil dengan observasi:

```math
\frac{e_1\Downarrow(n_1,t_1)\quad e_2\Downarrow(n_2,t_2)}
{e_1+e_2\Downarrow(n_1+n_2,t_1\mathbin{+\!\!+}t_2)}
```

Operator gabung jejak di sini berarti konkatenasi, bukan tambah bilangan. Evaluasi kiri harus selesai sebelum awal kanan. Jika kiri gagal, kanan tidak berjalan. Jika kanan gagal, efek kiri tidak diputar balik secara otomatis.

Transformasi 0*e menjadi 0 tidak sah secara umum: e dapat mencatat jejak atau gagal. Untuk bahasa total dan murni, transformasi itu sah. Syarat optimasi berasal dari arti, bukan dari pola aljabar saja.

## PLD02.04 — Short-circuit

Short-circuit berarti jalur evaluasi dipendekkan ketika hasil sudah diketahui. Dalam Rasa, and/or mengembalikan nilai operand, bukan selalu bool.

Untuk a and b, evaluasi a sekali. Jika nil atau false, kembalikan a; jika tidak, evaluasi dan kembalikan b. Untuk a or b, jika a truthy kembalikan a, jika tidak evaluasi b.

Contoh false and fail("boom") menghasilkan false, tanpa menjalankan fail. Sebaliknya true and fail("boom") gagal. Kedua program masih perlu lolos parsing sebelum runtime.

Aturan ini tidak identik dengan evaluasi eager dua operand diikuti penggabungan. Evaluasi eager menghasilkan error pada contoh pertama yang seharusnya berhasil.

Jika operator logika ingin selalu Boolean, bahasa bisa menentukan konversi hasil eksplisit. Kita tidak boleh secara diam-diam mengubah desain tersebut.

## PLD02.05 — Truthiness

Truthiness adalah kebijakan menentukan apakah nilai dianggap benar dalam konteks kondisi. Istilah ini menggabungkan truth dan akhiran -iness, sifat dianggap benar. Pada Rasa, hanya nil dan false yang falsy. Nol, teks kosong, dan bilangan negatif truthy. Kebijakan ini menyerupai Lox, bukan Python.

Truthiness bukan kesetaraan dengan true: 0 truthy tetapi 0 tidak sama dengan true. Rasa memilih kesetaraan jenis-nilai ketat: nilai atom berjenis berbeda tidak sama; dua nil sama; integer dibandingkan integer dan seterusnya.

Desainer juga bisa memilih kondisi Boolean saja. Aturan itu mengurangi konversi implisit tetapi menuntut ekspresi kondisi yang menghasilkan Boolean. Tidak ada kewajiban universal untuk memakai truthiness.

Pada Rasa, not e selalu mengembalikan Boolean kebalikan dari truthiness e. Maka not 0 menghasilkan false; not nil menghasilkan true. Ini berbeda dari konversi angka ke Boolean di Python.

## PLD02.06 — Kesalahan dinamis

Dynamic berasal dari Yunani dynamis, kekuatan atau kemampuan; dalam konteks bahasa, keputusan dinamis dibuat saat program berjalan. Error dinamis terjadi ketika operasi tertentu benar secara sintaks tetapi operand/kondisinya tidak memenuhi kontrak.

Contoh: tambah integer dengan Boolean ditolak, pembagian nol ditolak, dan fail mempunyai error eksplisit. Rasa menggunakan pembagian integer yang dibulatkan menuju negatif tak hingga, bukan menuju nol; kebijakan ini harus ditulis karena bahasa lain memilih berbeda.

Divisi −7/3 menghasilkan −3, bukan −2. Karena Rasa membatasi bilangan pada integer, operasi ini berbeda dari pembagian rasional matematika.

Error memiliki kategori dan lokasi atau konteks. Parser melaporkan struktur tak sah; evaluator melaporkan operasi runtime tak sah. Implementasi tidak boleh menyamakan semua error dengan nil, sebab nil merupakan nilai sah.

Divergensi seperti loop tanpa akhir bukan error pembagian. Interpreter pendidikan memakai batas langkah; laporan budget exhausted adalah pengamatan keterbatasan alat, bukan bukti program tidak pernah selesai.

## PLD02.07 — Pernyataan dan kontrol

Statement berasal dari statement, tindakan menyatakan sesuatu. Dalam Rasa, ekspresi mengembalikan nilai, sedangkan statement mengubah state atau observasi. Bahasa lain bisa memilih seluruh konstruksi sebagai ekspresi.

Keadaan terdiri dari pemetaan nama ke nilai dan jejak output. Assignment pada model bab ini menulis nama (deklarasi formal dibahas bab berikutnya). emit mengevaluasi ekspresi lalu menambahkan nilainya ke output. Seq menjalankan statement dari awal sampai akhir, kecuali ada error.

If mengevaluasi kondisi sekali dan memilih tepat satu cabang. While mengevaluasi kondisi sebelum setiap iterasi; bila falsy, selesai. Jika kondisi mula-mula falsy, badan berjalan nol kali.

Contoh state x=3, total=0:
- Selama x lebih besar dari 0, tambahkan x ke total.
- Kurangi x dengan 1.
- Saat x=0, emit total.

Jejak state: (3,0), (2,3), (1,5), (0,6). Invariant jumlah total dan penjumlahan integer 1 sampai x selalu 6. Varian x menurun menuju nol, sehingga terminasi terbukti untuk x awal nonnegatif.

Desugaring for menjadi inisialisasi; while kondisi { badan; update } sah dalam subset tanpa break/continue/return dan dengan scope yang sesuai. Jika continue melewatkan update pada terjemahan, makna berbeda. Sintaks sugar tidak memberi izin menghapus perilaku.

## PLD02.08 — Pengujian semantik

Cara mengetahui interpreter benar pada contoh: simpan kontrak, pilih observasi, tulis expected value secara mandiri, lalu jalankan implementasi. Jangan menggunakan interpreter itu sendiri untuk menghasilkan expected value.

Fixture Python berikut menggunakan AST tuple buatan tangan. Tidak ada parser, file, jaringan, atau eval host. Tag tuple adalah konstruksi bahasa; tap menyimpan jejak; assignment dan loop memiliki state lokal. Budget dihitung pada setiap pemanggilan evaluator/pelaksana statement untuk menghindari loop tak terbatas pada fixture.

<!-- python-test: rasa-evaluation-observations -->
```python
class RasaError(Exception):
    pass

def truth(v):
    return v is not None and v is not False

def atom(v):
    return v is None or type(v) in (int, bool, str)

class Machine:
    def __init__(self, budget=300):
        self.env = {}
        self.trace = []
        self.out = []
        self.budget = budget

    def tick(self):
        self.budget -= 1
        if self.budget < 0:
            raise RasaError("budget")

    def ev(self, e):
        self.tick()
        tag, *args = e
        if tag == "lit":
            if not atom(args[0]):
                raise RasaError("invalid literal")
            return args[0]
        if tag == "var":
            if args[0] not in self.env:
                raise RasaError("unbound")
            return self.env[args[0]]
        if tag == "fail":
            raise RasaError(args[0])
        if tag == "tap":
            v = self.ev(args[1])
            self.trace.append((args[0], v))
            return v
        if tag == "not":
            return not truth(self.ev(args[0]))
        a = self.ev(args[0])
        if tag == "and":
            return self.ev(args[1]) if truth(a) else a
        if tag == "or":
            return a if truth(a) else self.ev(args[1])
        b = self.ev(args[1])
        if tag == "eq":
            return type(a) is type(b) and a == b
        if tag == "add":
            if type(a) is type(b) and type(a) in (int, str):
                return a + b
            raise RasaError("add types")
        if type(a) is not int or type(b) is not int:
            raise RasaError("integer operands")
        if tag == "sub":
            return a - b
        if tag == "mul":
            return a * b
        if tag == "div":
            if b == 0:
                raise RasaError("division zero")
            return a // b
        if tag == "gt":
            return a > b
        raise RasaError("unknown binary operator")

    def run(self, s):
        self.tick()
        tag, *args = s
        if tag == "set":
            self.env[args[0]] = self.ev(args[1])
        elif tag == "emit":
            self.out.append(self.ev(args[0]))
        elif tag == "seq":
            for child in args:
                self.run(child)
        elif tag == "if":
            self.run(args[1] if truth(self.ev(args[0])) else args[2])
        elif tag == "while":
            while truth(self.ev(args[0])):
                self.run(args[1])
        else:
            raise RasaError("unknown statement")

def L(v):
    return ("lit", v)

def V(name):
    return ("var", name)

def reject(action, message):
    try:
        action()
    except RasaError as exc:
        assert str(exc) == message
    else:
        raise AssertionError("expected failure")

m = Machine()
assert m.ev(("add", ("tap", "left", L(3)), ("tap", "right", L(4)))) == 7
assert m.trace == [("left", 3), ("right", 4)]
assert m.ev(("and", L(False), ("fail", "unreachable"))) is False
assert m.ev(("or", L(0), ("fail", "unreachable"))) == 0
assert m.ev(("not", L(""))) is False
assert m.ev(("eq", L(True), L(1))) is False
assert m.ev(("div", L(-7), L(3))) == -3
assert m.ev(("add", L("a"), L("b"))) == "ab"
reject(lambda: m.ev(("add", L(1), L(True))), "add types")
reject(lambda: m.ev(("div", L(1), L(0))), "division zero")
reject(lambda: m.ev(("add", ("fail", "first"), ("tap", "bad", L(9)))), "first")
assert m.trace == [("left", 3), ("right", 4)]
reject(lambda: m.ev(("add", ("tap", "before-error", L(9)), ("fail", "second"))), "second")
assert m.trace[-1] == ("before-error", 9)
m.run(("seq", ("set", "x", L(3)), ("set", "sum", L(0)),
       ("while", ("gt", V("x"), L(0)),
        ("seq", ("set", "sum", ("add", V("sum"), V("x"))),
         ("set", "x", ("sub", V("x"), L(1))))),
       ("emit", V("sum"))))
assert m.out == [6] and m.env == {"x": 0, "sum": 6}
m.run(("if", L(None), ("emit", ("fail", "bad")), ("emit", L("ok"))))
assert m.out == [6, "ok"]
limited = Machine(12)
reject(lambda: limited.run(("while", L(True), ("seq",))), "budget")
```

Fixture sengaja tidak menilai seluruh grammar atau semua AST malformed. Kontrak masukannya AST sah. Pengujian terhadap semantik observasi membedakan urutan, short-circuit, jenis, state dan error. Hasil eksekusi aktual menjadi tanggung jawab CI; contoh dan expected values tidak mengklaim CI sudah lulus.

### Sumber dan batas

K44 — Robert Nystrom, Crafting Interpreters, bagian Representing Values, Evaluating Expressions, Runtime Errors (Ch7), Statements, Assignment (Ch8), Conditional Execution, Logical Operators, While Loops, For Loops (Ch9). HTML resmi tidak dapat dibuka dalam pemeriksaan ini; naskah resmi penulis dapat diakses sebagai [Ch7](https://github.com/munificent/craftinginterpreters/blob/main/book/evaluating-expressions.md), [Ch8](https://github.com/munificent/craftinginterpreters/blob/main/book/statements-and-state.md), [Ch9](https://github.com/munificent/craftinginterpreters/blob/main/book/control-flow.md); blob 5970150c08d94f8be9ee4bcd9ad96df44d8ea05a, 503b445511d67dea38986e9a581eb817c4ae1a0f, 53e829db7779c05b37cd2f94fa3400e78f34f92a.

K45 — Shriram Krishnamurthi, PLAI edisi 2, [§§3.1–3.4](https://cs.brown.edu/courses/cs173/2012/book/first-interp.html), pembentukan interpreter dari AST dan batas mengadopsi aturan host. Rasa, aturan formal, latihan, dan fixture adalah contoh asli, bukan implementasi Lox atau PLAI. Semantik formal di bab ini adalah pengayaan dari kontrak contoh; tidak mengklaim seluruh kedua buku tercakup.

## Latihan bertahap

1. Bedakan teks "0", AST literal 0, dan nilai 0.
2. Apakah nil sama dengan 0?
3. Apakah True Python boleh dipakai sebagai integer Rasa?
4. Tambah teks "la" dan "ut".
5. Tambah 4 dengan true.
6. Evaluasi (8−3)*2.
7. Berikan big-step derivasi 2+(3*4).
8. Berikan small-step (1+2)*(3+4).
9. Apakah semua AST sah punya nilai?
10. Apakah precedence menentukan efek kiri/kanan?
11. Evaluasi tap(A,5)+tap(B,2), sebutkan jejak.
12. Evaluasi tap(A,5)*fail(E), sebutkan jejak dan hasil.
13. Evaluasi fail(E)+tap(B,5).
14. Apakah mengganti 0*tap(A,7) dengan 0 aman?
15. Evaluasi false and tap(A,7).
16. Evaluasi nil or tap(A,7).
17. Evaluasi 0 or 9.
18. Evaluasi "" and "ada".
19. Evaluasi not nil.
20. Evaluasi not 0.
21. Evaluasi eq(true,1).
22. Evaluasi eq(nil,nil).
23. Evaluasi 8/3.
24. Evaluasi −8/3.
25. Evaluasi 0/0.
26. Evaluasi "2"*3.
27. Kategori kesalahan dari AST pembagian nol.
28. Kategori kesalahan tanda kurung hilang pada teks.
29. Apakah kehabisan budget membuktikan loop tak berhenti?
30. If nil memilih cabang mana?
31. If "" memilih cabang mana?
32. While false dengan emit 7 menghasilkan output apa?
33. Mulai x=2, while x>0 emit x, x=x−1. Berikan output.
34. Mulai x=3, total=0, tambah 2 setiap iterasi dan turunkan x. Berikan total akhir.
35. Apa varian untuk soal 34?
36. Jika update for melewatkan setelah continue, apa risiko terjemahan while?
37. Mengapa expected value tidak sebaiknya dihitung dengan evaluator yang diuji?
38. Susun uji yang membedakan truthiness Rasa dari Python.
39. Susun uji yang membedakan eager dan short-circuit.
40. Susun uji yang membedakan error dan nilai nil.

## Evaluasi mandiri

1. Turunkan aturan big-step kali untuk dua integer dan contoh 4*(3+2).
2. Langkah small-step dari (6−1)+(2*4) kiri dahulu.
3. Tentukan hasil dan jejak tap(A,2) or tap(B,3).
4. Tentukan hasil dan jejak (nil or tap(B,0)) and tap(C,9).
5. Tentukan hasil serta jejak tap(A,2)+fail(X).
6. Bandingkan Rasa dan kebijakan kondisi Boolean ketat pada if 0.
7. Buktikan terminasi loop x=4, total=0; while x>0: total+=x; x−=1, lalu berikan hasil.
8. Berikan counterexample pada optimasi e*0 menjadi 0 menggunakan error.
9. Tulis dua expected hasil untuk div −9/2 dan not false.
10. Jelaskan mengapa fixture belum membuktikan correctness universal.

## Pembahasan latihan

1. Teks adalah data karakter, AST adalah struktur sintaks, nilai integer adalah hasil evaluasi.
2. Tidak, jenis nil dan integer berbeda.
3. Tidak, type harus int tepat; bool berbeda.
4. "laut", dua teks disambungkan.
5. Error add types.
6. 10, kurangi dulu lalu kali.
7. 3 ⇓ 3 dan 4 ⇓ 4 maka 3*4 ⇓ 12; 2 ⇓ 2 lalu jumlah ⇓ 14.
8. (3)*(3+4) → 3*7 → 21.
9. Tidak; dapat error atau divergen.
10. Tidak; precedence memberi bentuk, aturan evaluasi memberi urutan.
11. 7, A:5 lalu B:2.
12. Error E, jejak A:5 tetap ada.
13. Error E, tanpa jejak.
14. Tidak, jejak A:7 hilang.
15. false, jejak kosong.
16. 7, jejak A:7.
17. 0, karena nol truthy.
18. "ada", teks kosong truthy.
19. true.
20. false.
21. false, jenis berbeda.
22. true.
23. 2.
24. −3, floor.
25. Error division zero.
26. Error integer operands.
27. Runtime, bukan syntax.
28. Syntax error.
29. Tidak; program bisa selesai setelah budget.
30. Else.
31. Then, teks kosong truthy.
32. Kosong, tubuh tidak berjalan.
33. [2,1], kemudian x=0.
34. 6, tiga kali tambah 2.
35. x, integer nonnegatif yang setiap iterasi turun 1.
36. Bisa berbeda hasil atau loop tidak selesai.
37. Kesalahan yang sama dapat muncul pada actual dan expected, sehingga tes keliru lulus.
38. not 0; Rasa false, truthiness Python menghasilkan true untuk not 0.
39. false and fail(E); Rasa false, eager error.
40. Evaluasi nil secara normal dan fail(E) secara terpisah; nilai pertama sah, kedua error.

## Pembahasan evaluasi

1. Premis e1 ⇓ n1 dan e2 ⇓ n2, keduanya integer; kesimpulan e1*e2 ⇓ n1*n2. 3+2 ⇓ 5, 4 ⇓ 4, kali menghasilkan 20.
2. 5+(2*4) → 5+8 → 13.
3. Hasil 2, jejak A:2 saja; kiri truthy.
4. Nil falsy, maka tap(B,0) berjalan; nol truthy sehingga tap(C,9) berjalan. Hasil 9, jejak B:0, C:9.
5. Error X, jejak A:2 tetap tersimpan.
6. Rasa menjalankan then. Kondisi Boolean ketat menolak nilai integer.
7. x nonnegatif turun satu per iterasi sampai nol. Invariant total+x(x+1)/2=10; akhir total=10. Hasil tidak bergantung pada kesan visual code.
8. fail(E)*0 menghasilkan error E, tetapi 0 menjadi nilai.
9. −5 dan true.
10. Fixture mencakup contoh terpilih, bukan seluruh AST tak terbatas; definisi formal, pembuktian struktural dan cakupan error perlu melengkapi pengujian.
