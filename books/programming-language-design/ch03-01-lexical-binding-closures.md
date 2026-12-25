# Bab 3.1 A — Pengikatan nama, cakupan leksikal dan closure

Kita sudah menentukan arti ekspresi dan kontrol. Sekarang satu nama dapat memiliki beberapa deklarasi. Tujuan bab ini adalah mengetahui deklarasi mana yang dipakai, bagaimana sebuah fungsi membawa lingkungannya, dan mengapa rekursi dapat bekerja tanpa mengubah aturan cakupan.

## PLD03.01 — Binding

Binding adalah ikatan antara nama dan entitas. Kata bind berarti mengikat. Entitas bisa berupa nilai, lokasi penyimpanan, tipe, fungsi, atau deklarasi. Bab ini membahas binding variabel nilai.

Deklarasi memperkenalkan nama, inisialisasi memberi nilai awal, assignment mengubah nilai yang sudah memiliki binding. Tidak semua bahasa menyatukan ketiganya.

Rasa-lex memperluas Rasa. Let x=2 in e memperkenalkan x dengan nilai 2 selama e; initializer dievaluasi di lingkungan lama. Assignment hanya boleh mengubah binding yang ada. Kita memakai bentuk ekspresi let untuk memperjelas batas cakupan. Let merupakan pilihan baru bab ini, bukan aturan set sederhana dari bab sebelumnya.

Contoh let x=4 in (x+3) menghasilkan 7. Nama x bukan angka 4; setiap eksekusi let dapat menghasilkan lokasi penyimpanan baru. Bila x kemudian diberi 9, binding tetap sama, isi lokasi berubah.

Perbedaan penting: binding occurrence memperkenalkan nama; use occurrence menggunakan nama. Pada let n=3 in n*n, ada satu pengenalan n dan dua penggunaan yang merujuknya.

## PLD03.02 — Cakupan leksikal

Scope berarti cakupan atau jangkauan. Leksikal berasal dari Yunani lexis, kata atau ungkapan. Cakupan leksikal ditentukan oleh struktur teks, bukan urutan fungsi dipanggil saat runtime.

Dalam let x=2 in (let y=x+4 in x+y), x di initializer y merujuk let x. Hasil y=6, hasil tubuh 8.

Dalam let x=2 in (let f=fun(y) x+y in (let x=40 in f(3))), fungsi f dibuat dalam cakupan x pertama. Pada panggilan, x di tubuh f tetap menunjuk binding yang berisi 2. Hasil 5, bukan 43.

Jika fungsi memperoleh lingkungan pemanggil untuk mencari nama nonlokal, contoh itu menghasilkan 43. Strategi ini merupakan dynamic scope. Ada bahasa yang sengaja menyediakan dynamic binding; masalahnya adalah tanpa sengaja mengimplementasikannya ketika spesifikasi menjanjikan lexical scope.

Epistemologi: sebelum memilih representasi hash map, pastikan dahulu aturan pemetaan setiap occurrence ke deklarasi. Kita dapat menunjuk binding dalam AST dan menguji hasil di bawah perubahan lingkungan pemanggil.

## PLD03.03 — Shadowing

Shadowing, dari shadow (bayangan), berarti binding yang lebih dalam menutupi nama yang sama dari cakupan luar. Shadowing tidak berarti menghapus lokasi yang luar.

Evaluasi let x=10 in (let x=x+1 in x*2). Initializer let dalam memakai x lama, menghasilkan 11, lalu tubuh memakai x baru. Hasil 22. Kebijakan ini disebut initializer-outside; bahasa lain dapat memilih error jika pembacaan nama terjadi sebelum inisialisasi binding baru.

Contoh lain: let x=5 in seq(let x=8 in set x=9, x) menghasilkan 5. Assignment mengubah binding dalam, lalu scope dalam ditinggalkan.

Untuk deklarasi berurutan, bahasa harus menjelaskan apakah nama berlaku sejak awal blok, sejak deklarasi, atau aturan hoisting lain. Rasa-lex menggunakan deklarasi yang berlaku hanya dalam tubuh let; dua deklarasi bersarang memberi dua binding berbeda. Ini bukan klaim aturan semua bahasa.

Rename semua penggunaan terikat bersama binder dengan nama baru yang segar (alpha-renaming) menjaga makna. Jangan rename sembarang teks: jika nama baru sudah digunakan bebas di dalam tubuh, terjadi capture dan makna dapat berubah.

## PLD03.04 — Rantai lingkungan

Environment adalah pemetaan yang memberi arti kepada nama. Dalam semantik murni, ia dapat memetakan nama ke nilai. Untuk bahasa mutable, lebih jelas memisahkan pemetaan nama ke lokasi dan store (penyimpanan) yang memetakan lokasi ke nilai.

```math
\rho:\mathrm{Name}\rightharpoonup\mathrm{Loc},
\qquad
\sigma:\mathrm{Loc}\rightharpoonup\mathrm{Value}
```

Panah parsial berarti tidak setiap nama atau lokasi harus terdefinisi. Lookup nama x mencari lokasi ℓ=ρ(x), lalu membaca σ(ℓ). Assignment mengubah σ(ℓ), bukan mengganti makna nama x ke lokasi baru. Let memperluas ρ dengan lokasi baru.

Bayangkan lingkungan E2 punya y→loc3, parent E1 punya x→loc2, parent E0 punya x→loc1. Lookup x dari E2 memilih loc2. Assignment x juga memilih loc2. loc1 tidak ikut berubah.

Implementasi sederhana memakai frame berisi satu atau lebih binding dan pointer parent. Lookup mengikuti chain sampai menemukan nama atau mencapai ujung (error). Untuk d frame dan pencarian dalam frame biaya konstan rata-rata, lookup terburuk O(d). Resolusi slot/distance dapat mengurangi pencarian hash, tetapi berjalan d link masih O(d).

Lingkungan persisten adalah struktur yang tetap sama ketika binding baru dibuat: buat frame baru dan sambungkan ke yang lama. Ini tidak berarti nilai di lokasi tak dapat dimutasi. Rasa-lex memilih frame binding persisten dan cell mutable.

## PLD03.05 — Variabel bebas

Free variable adalah nama yang muncul dalam ekspresi tetapi tidak diikat oleh binder di dalam ekspresi itu. Bebas sifat relatif terhadap subekspresi; nama tersebut mungkin diikat pada cakupan yang mengelilinginya.

Untuk AST dengan variabel, literal, tambah, fungsi dan let, aturan himpunan:

```math
\begin{aligned}
FV(x)&=\{x\},\\
FV(n)&=\varnothing,\\
FV(e_1+e_2)&=FV(e_1)\cup FV(e_2),\\
FV(\operatorname{fun}(x).e)&=FV(e)\setminus\{x\},\\
FV(\operatorname{let}\ x=e_1\ \operatorname{in}\ e_2)
&=FV(e_1)\cup(FV(e_2)\setminus\{x\}).
\end{aligned}
```

Pada fun(y) x+y, variabel bebas adalah x. Pada let x=3 in fun(y) x+y, himpunan bebas keseluruhan kosong.

Perhatikan initializer. FV(let x=x+1 in x) = {x}, sebab x pada initializer berada di luar cakupan binder baru. Jika substitusi mengganti variabel bebas dengan ekspresi yang memiliki nama bebas sama dengan binder tubuh, perlu rename binder dengan nama segar agar tidak menangkap variabel itu.

Untuk assignment set x=e, FV mencakup x dan FV(e), karena target membutuhkan lokasi yang telah diikat. Untuk fungsi atau letrec dua nama yang saling merujuk, seluruh binder rekursif berlaku di seluruh definisi kelompok; formula harus menyingkirkan semua nama yang diperkenalkan kelompok dari free set terkait.

## PLD03.06 — Closure capture

Closure berarti penutupan atau penggenapan. Pada fungsi terbuka, beberapa nama bebas membutuhkan lingkungan tambahan. Closure menutup kebutuhan tersebut dengan menyimpan konteks definisi.

Closure dapat dimodelkan sebagai pasangan (parameter, body, lingkungan definisi). Ketika dipanggil, argumen dievaluasi dalam lingkungan caller, lalu parameter mendapat lokasi baru di frame yang parent-nya adalah lingkungan definisi. Bukan lingkungan caller.

Contoh:

```text
let make = fun(delta) fun(base) base + delta
in let add4 = make(4)
in add4(6)
```

Panggilan make(4) menciptakan frame delta=4. Fungsi dalam menangkap frame itu. Walau make telah selesai, closure add4 masih membutuhkan delta. add4(6) memberi 10.

Closure boleh menangkap nilai immutable atau lokasi mutable, berdasarkan aturan bahasa. Rasa-lex menangkap binding lokasi: pembaruan isi dapat terlihat oleh semua closure yang berbagi cell. Dua panggilan make yang berbeda memperoleh cell argumen berbeda. Menyalin seluruh lingkungan setiap kali membuat fungsi akan mengubah perilaku jika bahasa menjanjikan cell bersama.

Lebih halus: closure tidak boleh tiba-tiba mengubah deklarasi yang dirujuk ketika nama baru muncul sesudah definisinya. Contoh let x=7 in let f=fun(z) x+z in let x=90 in f(1) memberi 8. Snapshot binding persisten menjamin bahwa parent closure tetap frame x pertama; perubahan nilai x pertama masih dapat terlihat. Implementasi mutable map yang ditambahi nama baru dapat merusak lexical scope jika lookup dibiarkan dinamis.

## PLD03.07 — Rekursi

Recur berarti terjadi kembali. Rekursi fungsi menggunakan fungsi yang sama, langsung atau tidak langsung, sebagai bagian dari tubuhnya. Kehadirannya tidak menjamin terminasi.

Let biasa mengevaluasi initializer dalam konteks sebelumnya. Karena itu let f=fun(n) ... f ... in ... tidak otomatis membuat f terlihat di tubuh function. Desain letrec mengalokasikan lokasi f terlebih dahulu dengan penanda belum diinisialisasi, memperluas lingkungan, kemudian membuat closure yang menangkap konteks baru. Setelah itu isi cell f dengan closure.

Untuk factorial, tubuh jika n=0 maka 1, selain itu n*fact(n−1). Pembuktian terminasi membutuhkan n integer nonnegatif yang turun satu per panggilan. Untuk n negatif perlu menolak input atau spesifikasi lain.

Pada kelompok f,g yang saling rekursif, alokasikan kedua cell dahulu, buat kedua closure dengan lingkungan yang sama, isi kedua cell, baru eksekusi tubuh kelompok. Pembacaan cell sebelum siap harus terdeteksi. Rasa-lex membatasi initializer letrec ke node fun sehingga pembuatan closure tidak menjalankan isinya.

Setiap pemanggilan fungsi punya cell parameter sendiri. Rekursi tidak menyimpan parameter terbaru ke satu slot global. Jika semua panggilan fact memakai slot n yang sama, perkalian setelah panggilan dalam dapat membaca n yang salah.

## PLD03.08 — Resolusi nama

Name resolution adalah proses menentukan binding dari occurrence. Resolver statis mengunjungi AST, bukan menjalankan program. Pada if, ia memeriksa kedua cabang; pada while ia memeriksa satu struktur tubuh. Ia tidak mengeluarkan output atau menjalankan fungsi.

Contoh lingkungan statis [scope-outer, scope-inner] dengan x di scope outer dan y di scope inner. Occurrence y memperoleh distance 0, x distance 1. Sebuah scope stack dapat memeriksa deklarasi ganda di frame yang sama; shadowing pada frame berbeda sah.

Dalam let dengan initializer-outside, resolve initializer sebelum push nama baru, lalu resolve tubuh dalam scope baru. Pada fungsi, push parameter ke scope baru; body menggunakan chain definisi. Pada letrec, push semua nama sebelum resolve setiap initializer. Pada assignment, resolve target seperti variabel dan resolve ekspresi sumber.

Representasi terkompilasi bisa mengganti nama dengan pasangan (distance,slot), misalnya x dalam fun(y) yang merujuk let luar memiliki (1,0). Jika tidak ada deklarasi dan bahasa tidak menyediakan global dinamis, resolver mengeluarkan error. Lox mempunyai aturan khusus fallback global; Rasa-lex tidak mengadopsi fallback tersebut.

Algoritma secara struktural: scope yang dikunjungi oleh resolver harus sesuai frame yang dibuat evaluator. Bukti induksi pada AST menunjukkan lookup nama dan lookup alamat memberi cell yang sama: kasus variabel memakai jarak binding terdekat, let/fun menambah frame dengan urutan sama, kasus komposit mengikuti hipotesis induksi. Letrec menambah satu frame bersama. Syarat: tidak mengubah bentuk frame setelah alamat ditentukan, serta resolver dan evaluator menyepakati aturan shadowing dan initializer.

### Fixture Python

Interpreter kecil ini sengaja memilih AST ekspresi, satu parameter per fungsi, lexical scope, closure cell, letrec untuk fungsi, serta resolver yang menghasilkan jarak. Frame merupakan record berisi nama, cell dan referensi parent. Kita menguji evaluator nama dan evaluator alamat terhadap expected values yang ditentukan mandiri.

<!-- python-test: rasa-lexical-closures -->
```python
from dataclasses import dataclass

class LangError(Exception):
    pass

UNINIT = object()

@dataclass
class Cell:
    value: object

@dataclass
class Frame:
    name: str
    cell: Cell
    parent: object

@dataclass
class Closure:
    param: str
    body: tuple
    env: object

def find(env, name):
    while env is not None:
        if env.name == name:
            return env.cell
        env = env.parent
    raise LangError("unbound " + name)

def at(env, distance):
    for _ in range(distance):
        if env is None:
            raise LangError("bad address")
        env = env.parent
    if env is None:
        raise LangError("bad address")
    return env.cell

def address(name, names):
    try:
        return names.index(name)
    except ValueError:
        raise LangError("unbound " + name) from None

def resolve(e, names=()):
    tag, *a = e
    if tag == "lit":
        return e
    if tag == "var":
        return ("ref", address(a[0], names))
    if tag == "set":
        return ("put", address(a[0], names), resolve(a[1], names))
    if tag == "let":
        return ("let", a[0], resolve(a[1], names),
                resolve(a[2], (a[0],) + names))
    if tag == "fun":
        return ("fun", a[0], resolve(a[1], (a[0],) + names))
    if tag == "letrec":
        if a[1][0] != "fun":
            raise LangError("letrec requires function")
        ext = (a[0],) + names
        return ("letrec", a[0], resolve(a[1], ext), resolve(a[2], ext))
    if tag in ("add", "sub", "mul", "eq", "if", "seq", "call"):
        return (tag, *(resolve(child, names) for child in a))
    raise LangError("unknown node")

def read(cell):
    if cell.value is UNINIT:
        raise LangError("uninitialized")
    return cell.value

def run(e, env=None):
    tag, *a = e
    if tag == "lit":
        return a[0]
    if tag == "var":
        return read(find(env, a[0]))
    if tag == "ref":
        return read(at(env, a[0]))
    if tag in ("set", "put"):
        cell = find(env, a[0]) if tag == "set" else at(env, a[0])
        v = run(a[1], env)
        cell.value = v
        return v
    if tag == "let":
        v = run(a[1], env)
        return run(a[2], Frame(a[0], Cell(v), env))
    if tag == "fun":
        return Closure(a[0], a[1], env)
    if tag == "letrec":
        if a[1][0] != "fun":
            raise LangError("letrec requires function")
        cell = Cell(UNINIT)
        ext = Frame(a[0], cell, env)
        cell.value = run(a[1], ext)
        return run(a[2], ext)
    if tag == "call":
        f = run(a[0], env)
        v = run(a[1], env)
        if not isinstance(f, Closure):
            raise LangError("not callable")
        return run(f.body, Frame(f.param, Cell(v), f.env))
    if tag == "if":
        v = run(a[0], env)
        return run(a[1] if v is not None and v is not False else a[2], env)
    if tag == "seq":
        v = None
        for child in a:
            v = run(child, env)
        return v
    l, r = run(a[0], env), run(a[1], env)
    if tag == "eq":
        # Only scalar equality in this subset.
        if isinstance(l, Closure) or isinstance(r, Closure):
            raise LangError("function equality not supported")
        return type(l) is type(r) and l == r
    if type(l) is not int or type(r) is not int:
        raise LangError("integer operands")
    if tag == "add":
        return l + r
    if tag == "sub":
        return l - r
    if tag == "mul":
        return l * r
    raise LangError("unknown operator")

def L(v): return ("lit", v)
def V(n): return ("var", n)
def let(n, v, body): return ("let", n, v, body)
def fun(n, body): return ("fun", n, body)
def call(f, x): return ("call", f, x)

def both(e, expected):
    assert run(e) == expected
    assert run(resolve(e)) == expected

both(let("x", L(2), let("f", fun("y", ("add", V("x"), V("y"))),
                        let("x", L(40), call(V("f"), L(3))))), 5)
both(let("x", L(10), let("x", ("add", V("x"), L(1)),
                         ("mul", V("x"), L(2)))), 22)
both(let("x", L(7), let("f", fun("z", ("add", V("x"), V("z"))),
                        let("x", L(90), call(V("f"), L(1))))), 8)
maker = fun("start", fun("step", ("set", "start",
                                 ("add", V("start"), V("step")))))
both(let("make", maker,
         let("a", call(V("make"), L(10)),
             let("b", call(V("make"), L(100)),
                 ("seq", call(V("a"), L(3)), call(V("b"), L(7)),
                  call(V("a"), L(2)))))), 15)
both(let("x", L(7), let("a", fun("ignored", ("set", "x", L(12))),
         let("b", fun("ignored", V("x")),
             ("seq", call(V("a"), L(0)), call(V("b"), L(0)))))), 12)
fact = fun("n", ("if", ("eq", V("n"), L(0)), L(1),
                 ("mul", V("n"), call(V("f"), ("sub", V("n"), L(1))))))
for n, expected in enumerate([1, 1, 2, 6, 24, 120, 720]):
    both(("letrec", "f", fact, call(V("f"), L(n))), expected)

assert resolve(let("x", L(3), fun("y", V("x")))) == (
    "let", "x", L(3), ("fun", "y", ("ref", 1)))

def reject(thunk, message):
    try:
        thunk()
    except LangError as e:
        assert str(e) == message
    else:
        raise AssertionError("expected failure")

reject(lambda: resolve(("if", L(True), L(1), V("unknown"))), "unbound unknown")
reject(lambda: run(V("missing")), "unbound missing")
reject(lambda: run(call(L(4), L(1))), "not callable")
reject(lambda: resolve(("letrec", "r", V("r"), V("r"))),
       "letrec requires function")
reject(lambda: read(Cell(UNINIT)), "uninitialized")
```

Fixture Rasa-lex berbeda dari subset statement sebelumnya: set hanya mengubah nama terikat; di sini set sekaligus mengembalikan nilai baru. Seq mengevaluasi kiri ke kanan dan mengembalikan nilai terakhir atau nil jika kosong. Untuk ringkas, fixture letrec hanya satu fungsi; generalisasi kelompok dijelaskan di atas, belum dieksekusi dalam fixture.

Evaluasi nama tanpa resolve dapat melewatkan cabang mati yang memuat nama tak dikenal; mode statis sengaja menolak seluruh AST sebelum eksekusi jika ada nama bebas tak sah. Kesetaraan kedua evaluator dinyatakan untuk AST ter-resolve sah, bukan semua input gagal. Fixture bukan parser, pengelola memori, atau mesin tahan rekursi ekstrem.

### Sumber dan batas

K44 — Robert Nystrom, Crafting Interpreters, Ch8 Environments, Assignment semantics, Scope; Ch10 Function Calls, Function Objects, Returning from calls, Local Functions and Closures; Ch11 Static Scope, Scopes and mutable environments, Persistent environments, Semantic Analysis, A Resolver Class, Interpreting Resolved Variables. Naskah resmi penulis: [Ch8](https://github.com/munificent/craftinginterpreters/blob/main/book/statements-and-state.md), [Ch10](https://github.com/munificent/craftinginterpreters/blob/main/book/functions.md), [Ch11](https://github.com/munificent/craftinginterpreters/blob/main/book/resolving-and-binding.md). Blob masing-masing 503b445511d67dea38986e9a581eb817c4ae1a0f, 6cfe769b333060b758abb51672d122bb55cf93e3, a663c38aad0796d0daa9841eb175d3d014c6dd4c. HTML resmi tidak tersedia dalam pemeriksaan, naskah sumber tersedia.

K45 — Shriram Krishnamurthi, PLAI edisi 2, [Ch6 §§6.1–6.5](https://cs.brown.edu/courses/cs173/2012/book/From_Substitution_to_Environments.html), [Ch7 §§7.1–7.5](https://cs.brown.edu/courses/cs173/2012/book/higher-order-functions.html), [Ch9 §§9.2–9.3](https://cs.brown.edu/courses/cs173/2012/book/recursion.html). Batas: kita menggunakan model binding-cell dan aturan yang dinyatakan sendiri, bukan port interpreter sumber. Top-level redefinition, type inference, garbage collection dan desain continuation dibahas terpisah. Semua contoh, kontrak dan soal asli.

## Latihan bertahap

1. Bedakan deklarasi dan assignment.
2. Sebutkan binding dan use occurrence pada let t=3 in t+2.
3. Apakah nilai 3 adalah nama t?
4. Nilai let x=3 in x+5.
5. Nilai let x=2 in let y=x*3 in y−x.
6. Berikan hasil let x=1 in let x=8 in x.
7. Berikan hasil let x=5 in let x=x+2 in x, dengan initializer-outside.
8. Mengapa shadowing bukan assignment?
9. Let x=4 in seq(let x=10 in set x=12, x). Hasil?
10. Kapan alpha-renaming aman?
11. Frame berisi x→loc5, parent x→loc2; lookup x menuju mana?
12. Frame y→loc7, parent x→loc2; set x=9 mengubah cell mana?
13. Jika lookup tidak menemukan nama, bagaimana konvensi Rasa-lex?
14. Apakah cell baru selalu diperlukan ketika set?
15. Biaya lookup chain dengan d frame satu binding?
16. Apa perbedaan frame persisten dan nilai immutable?
17. FV(x+3).
18. FV(fun(x) x+y).
19. FV(let y=7 in fun(x) x+y).
20. FV(let x=x in x).
21. FV(fun(a) fun(b) a+b+c).
22. FV(set x=y+2).
23. Mengapa substitution harus menghindari capture?
24. Apa isi closure?
25. Let a=2 in let f=fun(b) a+b in let a=10 in f(4). Hasil lexical?
26. Hasil pada aturan dynamic yang menggunakan caller sebagai parent?
27. Let make=fun(k) fun(x) k*x in make(3)(5). Hasil?
28. Dua closure menangkap cell sama; salah satu set cell=16. Apa yang dibaca lainnya?
29. Dua pemanggilan fungsi pembuat counter selalu berbagi parameter?
30. Mengapa closure masih memerlukan frame setelah return?
31. Bedakan let dan letrec.
32. Nilai fact(0) pada kontrak contoh.
33. Nilai fact(4), kontrak nonnegatif.
34. Apakah fact(−2) pasti terminasi?
35. Berikan alasan menolak pengamatan cell letrec sebelum inisialisasi.
36. Apakah resolver harus menjalankan kondisi if?
37. Scope [x,y,z] dari terdekat; distance z?
38. Dalam fun(y) di dalam let x, distance x?
39. Let x=x+2 in x tanpa outer x; bagaimana resolver?
40. Mengapa alamat statis dan runtime harus mempunyai bentuk frame sama?

## Evaluasi mandiri

1. Let k=7 in let f=fun(x) k*x in let k=4 in f(3). Berikan hasil lexical dan dynamic.
2. Tentukan FV dari let p=q+1 in fun(q) p+q+r.
3. Rename binder x menjadi y pada fun(x) x+y. Apakah aman? Perbaiki.
4. Let x=1 in let f=fun(n) x+n in seq(set x=8, f(2)). Hasil jika capture lokasi?
5. Pada soal 4, apa hasil jika capture salinan nilai saat definisi?
6. Buat contoh closure escaped yang menghasilkan faktor dua kali berbeda dan jelaskan cell terpisah.
7. Beri urutan proses untuk letrec f,g saling memanggil tanpa pembacaan belum siap.
8. Tentukan distance tiap occurrence pada let x=2 in fun(y) let z=x+y in z*x.
9. Mengapa resolver menolak if true then 7 else missing, sementara evaluator nama mungkin memberi 7?
10. Uraikan syarat induksi kesetaraan lookup nama dan alamat; beri satu cara melanggar syarat.

## Pembahasan latihan

1. Deklarasi memperkenalkan binding; assignment mengubah isi binding yang ada.
2. t pada let adalah binding occurrence; t sebelum tambah adalah use.
3. Tidak, t adalah nama yang menunjuk lokasi dengan isi 3.
4. 8.
5. 4, karena y=6 dan x=2.
6. 8, binding paling dalam.
7. 7, initializer membaca x luar.
8. Shadowing menyembunyikan binding lama melalui binding baru; assignment menjaga lokasi.
9. 4, cell dalam berubah sendiri.
10. Bila nama pengganti segar dan seluruh penggunaan yang terikat binder itu direnamakan, tanpa capture.
11. loc5.
12. loc2.
13. Error unbound.
14. Tidak; cell target sudah ada.
15. O(d).
16. Pemetaan frame tidak berubah, tetapi cell dapat memiliki isi mutable.
17. {x}.
18. {y}.
19. Himpunan kosong.
20. {x}, initializer di luar binder.
21. {c}.
22. {x,y}; target set harus terikat.
23. Agar nama bebas tidak berubah menjadi rujukan binder lain.
24. Parameter, tubuh fungsi, lingkungan definisi.
25. 6.
26. 14.
27. 15.
28. 16 jika benar-benar berbagi lokasi dan pembacaan setelah assignment.
29. Tidak, tiap call membuat frame parameter baru.
30. Closure dapat menggunakannya sesudah caller keluar; lifetime ditentukan kebutuhan runtime.
31. Let initializer di lokasi lama; letrec memberi lingkungan dengan nama rekursif sebelum closure dibentuk.
32. 1.
33. 24.
34. Tidak; n−1 menjauh dari 0.
35. Isi belum merupakan Value yang sah, sehingga perlu error eksplisit, bukan nil.
36. Tidak; ia mengunjungi kedua cabang secara sintaktis.
37. 2.
38. 1, jika frame function satu parameter dan let tepat di luar.
39. Menolak x dalam initializer karena outer tidak ada.
40. Alamat distance/slot hanya menunjuk lokasi benar jika chain runtime cocok dengan model statis.

## Pembahasan evaluasi

1. Lexical 21 (k definisi=7), dynamic 12 (k caller=4).
2. q bebas di initializer; p di tubuh function diikat let, q tubuh diikat parameter, r bebas. Hasil {q,r}.
3. Tidak; y bebas akan tertangkap. Pilih segar z: fun(z) z+y.
4. 10, x menunjuk cell berisi 8 ketika f dipanggil.
5. 3, jika benar-benar capture nilai 1 tanpa update bersama.
6. make(k)=fun(x) k*x. make(2) dan make(5) masing-masing menangkap frame panggilan berbeda; panggil dengan 3, hasil 6 dan 15. Cell k masing-masing terpisah.
7. Alokasikan cell f,g dengan penanda uninitialized, perluas environment; buat closure f,g tanpa menjalankan tubuh; isi kedua cell; baru panggil fungsi. Ini menghindari membaca placeholder sebagai nilai.
8. Pada initializer z di function: x distance1, y distance0. Pada tubuh let z: z distance0 dan x distance2.
9. Mode resolver menuntut semua nama sah sebelum runtime; pemeriksaan struktur memeriksa kedua cabang. Evaluator nama memilih cabang true dan tidak menyentuh missing.
10. Setiap binder memperluas static dan runtime chain dengan urutan dan frame yang sama; untuk variable, alamat jarak mencari binding yang sama dengan lookup. Komposit memakai hipotesis induksi. Jika runtime call memakai parent caller alih-alih definisi, alamat statis dapat menunjuk cell lain atau tidak ada.
