# Bab 5.1 A — Sistem tipe statis dan jaminan semantik

Sebuah bahasa tidak hanya membutuhkan aturan yang menjelaskan bagaimana menghitung. Kita juga dapat mendefinisikan aturan untuk memeriksa apakah bagian-bagian program dapat digunakan bersama secara sah.

Bab ini membangun aturan tipe sederhana dari nol. Setelah aturan jelas, barulah kita membuat type checker dan membahas apa yang dapat dibuktikannya.

## PLD05.01 — Tipe dan nilai

*Tipe* berasal dari Yunani *typos*, cetakan atau bentuk. Di sini tipe adalah kategori formal yang memungkinkan kita meninjau operasi yang diperbolehkan terhadap ekspresi.

Nilai 12 dan 24 berbeda, tetapi keduanya dapat mempunyai tipe Int. Nilai true mempunyai tipe Bool. Fungsi yang mengubah Bool menjadi Int mempunyai tipe sendiri, bukan Int, walaupun hasil pemanggilan fungsi itu dapat berupa bilangan.

Kita pilih bahasa kecil dengan bilangan bulat matematika, Boolean, penjumlahan, kondisional, variabel, fungsi beranotasi, dan aplikasi fungsi.

```text
T ::= Int | Bool | Arrow(T,T)

e ::= integer | true | false | variable
    | add(e,e) | if(e,e,e) | lambda(variable,T,e)
    | app(e,e)
```

Tipe Int di sini adalah bilangan bulat tanpa batas besar tetap. Kita tidak memodelkan overflow mesin. Tipe Bool hanya mempunyai dua nilai.

Notasi panah untuk tipe fungsi:

```math
T\to U.
```

Ini berarti fungsi menerima argumen bertipe T dan menghasilkan nilai bertipe U apabila selesai dengan nilai.

Kita tidak memasukkan mutasi atau exception bab sebelumnya ke kalkulus pembuktian ini. Pembatasan tersebut diperlukan agar aturan dapat ditinjau sampai tuntas.

## PLD05.02 — Typing judgment

*Judgment* berarti penetapan berdasarkan aturan. Dalam matematika, simbol $\vdash$ dibaca sebagai "menurunkan" atau "membuktikan menurut aturan".

```math
\Gamma\vdash e:T.
```

Baca: dengan asumsi tipe nama yang tercatat di konteks $\Gamma$, ekspresi $e$ memiliki tipe $T$ menurut sistem ini.

Kita menggunakan konteks kosong $\varnothing$ bila tidak ada asumsi nama bebas.

```math
\varnothing\vdash 31:\mathrm{Int}.
```

Ini bukan hasil eksekusi 31. Ini adalah pernyataan tentang kategori formal ekspresi.

Sebaliknya:

```math
\varnothing\vdash 19+7:\mathrm{Int}.
```

Kita dapat mengetahui tipe Int tanpa menghitung bahwa hasilnya 26.

### Derivasi

Sebuah derivasi menunjukkan mengapa judgment berlaku. Ia adalah pohon berhingga yang daunnya berupa aksioma yang sah. Aksioma adalah aturan tanpa premis.

Tidak berhasil membangun derivasi belum tentu karena nilai salah saat runtime. Sistem tipe ini melakukan pembatasan yang lebih sederhana daripada mengeksekusi semua kemungkinan masukan.

## PLD05.03 — Aturan tipe dan derivasi

Aturan literal:

```math
\frac{}{\Gamma\vdash n:\mathrm{Int}}
\qquad(n\in\mathbb Z).
```

```math
\frac{}{\Gamma\vdash b:\mathrm{Bool}}
\qquad(b\in\{\mathrm{true},\mathrm{false}\}).
```

Aturan penjumlahan:

```math
\frac{\Gamma\vdash e_1:\mathrm{Int}\qquad
      \Gamma\vdash e_2:\mathrm{Int}}
     {\Gamma\vdash e_1+e_2:\mathrm{Int}}.
```

Untuk $3+(8+5)$, pertama turunkan tipe literal 8 dan 5. Aturan penjumlahan memberi tipe Int kepada $8+5$. Gabungkan dengan tipe literal 3. Hasilnya Int untuk seluruh ekspresi.

Aturan kondisional:

```math
\frac{\Gamma\vdash c:\mathrm{Bool}\qquad
      \Gamma\vdash a:T\qquad
      \Gamma\vdash b:T}
     {\Gamma\vdash\mathrm{if}(c,a,b):T}.
```

Dua cabang harus bertipe sama dalam bahasa ini. Ini keputusan desain, bukan hukum yang harus berlaku untuk semua bahasa. Bahasa lain dapat memiliki union type atau aturan konversi.

Eksekusi kondisional hanya memilih satu cabang. Pemeriksaan tipe aturan ini memeriksa keduanya.

Misalkan `if(true,18,false)`. Evaluator yang tidak memeriksa tipe statis dapat menghasilkan 18. Aturan kita menolak ekspresi itu, sebab satu cabang Int dan satu cabang Bool.

Type checker tidak harus menjalankan semua kode untuk membuktikan tipe. Penolakan ini sesuai kontrak bahasa yang kita tetapkan.

## PLD05.04 — Konteks, variabel dan scope

Konteks $\Gamma$ adalah fungsi parsial dari nama ke tipe. Ini berbeda dari environment runtime yang menghubungkan nama dengan nilai.

Misal:

```math
\Gamma=\{a:\mathrm{Int},\ p:\mathrm{Bool}\}.
```

Aturan variabel:

```math
\frac{\Gamma(x)=T}{\Gamma\vdash x:T}.
```

Dengan konteks di atas, tipe $a+7$ adalah Int, dan p dapat digunakan sebagai kondisi. Nama z tidak ada dalam konteks, sehingga tidak mempunyai derivasi tipe variabel.

### Lingkup leksikal dan shadowing

Tambahkan parameter q yang bertipe Int ketika memeriksa suatu fungsi. Kita menulis $\Gamma[q\mapsto\mathrm{Int}]$.

Perpanjangan konteks ini berlaku pada tubuh fungsi, tidak mengubah konteks luar.

Jika konteks awal telah berisi $q:\mathrm{Bool}$, binding parameter yang baru menyembunyikan binding lama selama pemeriksaan tubuh. Ketika keluar dari tubuh, asumsi Bool di konteks awal tetap ada.

*Shadowing* berasal dari kata bayangan; pengikatan yang lebih dekat menutup pengikatan nama yang sama.

Contoh berikut telah menggunakan sintaks lambda:

```text
lambda(q: Bool,
    app(lambda(q: Int, add(q, 2)), 9))
```

Di tubuh lambda bagian dalam, q bertipe Int. Parameter q bagian luar bertipe Bool tidak menentukan tipe q yang muncul dalam penjumlahan.

## PLD05.05 — Type checking sebagai algoritma

Sistem tipe adalah hubungan formal. Type checker adalah prosedur yang berusaha menghasilkan tipe yang diizinkan hubungan tersebut atau melaporkan kegagalan.

Pada bahasa beranotasi kita, struktur AST dan aturan dapat menentukan prosedur rekursif sederhana.

Untuk node penjumlahan:

1. Jalankan checker pada anak kiri.
2. Jalankan checker pada anak kanan.
3. Jika keduanya Int, hasil checker adalah Int.
4. Jika tidak, laporkan pelanggaran kontrak tipe.

Mengembalikan sekadar true dari pemeriksaan anak tidak cukup. Anak kiri dan kanan masing-masing mungkin well-typed namun tidak dapat dijumlahkan, misalnya true dan false.

Checker mengembalikan kategori tipe, bukan nilai hasil ekspresi. Dengan demikian tipe program dapat diperiksa tanpa mengetahui nilai parameter yang baru akan tersedia ketika pemanggilan berlangsung.

### Hubungan dengan aturan

Untuk model ini, setiap node memiliki bentuk sintaks yang menentukan aturan terakhir. Premis aturan sesuai pemeriksaan rekursif.

Dua sifat yang ingin kita buktikan tentang algoritma:

- Jika checker berhasil dengan tipe T, aturan memberi derivasi $\Gamma\vdash e:T$.
- Jika ada derivasi $\Gamma\vdash e:T$, checker berhasil dan menghasilkan T.

Dengan induksi terhadap AST, sifat pertama mengikuti karena setiap keberhasilan pada node dibangun dari keberhasilan anak dan syarat aturan yang sesuai. Sifat kedua mengikuti dengan melihat aturan terakhir derivasi, lalu menerapkan hipotesis induksi pada premisnya. Untuk fungsi, anotasi parameter menyediakan jenis konteks yang diperpanjang.

Ini merupakan soundness dan completeness algoritma terhadap hubungan tipe yang telah ditentukan. **Beda** dari soundness sistem tipe terhadap evaluasi, yang dibuktikan kemudian.

## PLD05.06 — Tipe fungsi, abstraksi dan aplikasi

Aturan abstraksi:

```math
\frac{\Gamma[x\mapsto A]\vdash e:B}
     {\Gamma\vdash(\lambda x:A.e):A\to B}.
```

Nama x bukan ekspresi yang harus dievaluasi oleh checker. Ia memperkenalkan binding. Anotasi A merupakan asumsi bagi tubuh e.

Aturan aplikasi:

```math
\frac{\Gamma\vdash f:A\to B\qquad
      \Gamma\vdash a:A}
     {\Gamma\vdash f(a):B}.
```

Jadi, untuk fungsi $f=\lambda x:\mathrm{Int}.(x+3)$, tipe f adalah $\mathrm{Int}\to\mathrm{Int}$.

Aplikasi $f(8)$ mempunyai tipe Int. Aplikasi $f(\mathrm{true})$ ditolak karena argumen bukan Int. Pada tahap ini tidak ada konversi otomatis.

### Fungsi bertingkat

Tanda kurung penting. Tipe $A\to B\to C$ biasanya berasosiasi ke kanan, yaitu $A\to(B\to C)$.

Sebuah fungsi yang menerima bilangan lalu mengembalikan fungsi Boolean-ke-bilangan dapat bertipe:

```math
\mathrm{Int}\to(\mathrm{Bool}\to\mathrm{Int}).
```

Berikut contoh:

```math
f=\lambda n:\mathrm{Int}.\lambda d:\mathrm{Bool}.
\mathrm{if}(d,n,0).
```

Dalam konteks yang memuat n:Int dan d:Bool, kondisi benar bertipe Bool, kedua cabang Int. Tubuh terdalam bertipe Int.

Abstraksi terhadap d menghasilkan Bool menuju Int. Abstraksi terhadap n menghasilkan Int menuju tipe fungsi tersebut.

Aplikasi $f(9)$ bertipe $\mathrm{Bool}\to\mathrm{Int}$. Aplikasi $f(9)(\mathrm{true})$ bertipe Int dan menghasilkan 9 dalam evaluasi model.

### Checker dan evaluator

Fixture berikut mengimplementasikan aturan tipe dan small-step call-by-value untuk ekspresi tertutup. Aplikasi mengevaluasi fungsi terlebih dahulu, lalu argumen sebelum substitusi. Lambda tidak dievaluasi bagian tubuhnya hingga aplikasi.

Substitusi di sini hanya mengganti dengan ekspresi tertutup. Ini kondisi yang penting untuk menghindari variable capture tanpa algoritma penggantian nama yang lebih rumit.

<!-- python-test: pld05-stlc-type-safety -->
```python
I, B = "Int", "Bool"

def arrow(a, b):
    return ("->", a, b)

def tc(e, ctx):
    tag, *a = e
    if tag == "int":
        if type(a[0]) is not int:
            raise TypeError("not a modeled integer")
        return I
    if tag == "bool":
        if type(a[0]) is not bool:
            raise TypeError("not a modeled boolean")
        return B
    if tag == "var":
        if a[0] not in ctx:
            raise TypeError("unbound variable")
        return ctx[a[0]]
    if tag == "add":
        if tc(a[0], ctx) != I or tc(a[1], ctx) != I:
            raise TypeError("add expects integers")
        return I
    if tag == "if":
        if tc(a[0], ctx) != B:
            raise TypeError("if expects Bool")
        t, u = tc(a[1], ctx), tc(a[2], ctx)
        if t != u:
            raise TypeError("branch mismatch")
        return t
    if tag == "lam":
        x, t, body = a
        return arrow(t, tc(body, {**ctx, x: t}))
    if tag == "app":
        f, arg = tc(a[0], ctx), tc(a[1], ctx)
        if not isinstance(f, tuple) or f[0] != "->" or f[1] != arg:
            raise TypeError("application mismatch")
        return f[2]
    raise TypeError("unknown syntax")

def value(e):
    return e[0] in ("int", "bool", "lam")

def substitute(e, x, v):
    tag, *a = e
    if tag == "var":
        return v if a[0] == x else e
    if tag in ("int", "bool"):
        return e
    if tag == "lam":
        y, t, body = a
        return e if y == x else ("lam", y, t, substitute(body, x, v))
    return (tag, *(substitute(child, x, v) for child in a))

def step(e):
    tag, *a = e
    if tag == "add":
        l, r = a
        if not value(l):
            return ("add", step(l), r)
        if not value(r):
            return ("add", l, step(r))
        assert l[0] == r[0] == "int"
        return ("int", l[1] + r[1])
    if tag == "if":
        c, t, f = a
        if not value(c):
            return ("if", step(c), t, f)
        assert c[0] == "bool"
        return t if c[1] else f
    if tag == "app":
        f, arg = a
        if not value(f):
            return ("app", step(f), arg)
        if not value(arg):
            return ("app", f, step(arg))
        assert f[0] == "lam"
        return substitute(f[3], f[1], arg)
    raise AssertionError("no step")

fun = ("lam", "n", I, ("lam", "d", B,
       ("if", ("var", "d"), ("var", "n"), ("int", 0))))
assert tc(fun, {}) == arrow(I, arrow(B, I))
for flag, expected in [(True, 9), (False, 0)]:
    e = ("app", ("app", fun, ("int", 9)), ("bool", flag))
    t = tc(e, {})
    for _ in range(20):
        assert tc(e, {}) == t
        if value(e):
            break
        e = step(e)
    assert e == ("int", expected)

shadow = ("app", ("lam", "x", B,
          ("app", ("lam", "x", I, ("add", ("var", "x"), ("int", 2))),
           ("int", 9))), ("bool", True))
assert tc(shadow, {}) == I
while not value(shadow):
    shadow = step(shadow)
    assert tc(shadow, {}) == I
assert shadow == ("int", 11)

bad = [("add", ("int", 1), ("bool", False)),
       ("if", ("bool", True), ("int", 2), ("bool", False)),
       ("app", fun, ("bool", True)),
       ("var", "missing")]
for e in bad:
    try:
        tc(e, {})
    except TypeError:
        pass
    else:
        raise AssertionError("invalid program accepted")
```

Python bool memiliki hubungan implementasi dengan int yang berbeda dari semantik bahasa kita. Karena itu fixture memeriksa tipe literal dengan tepat, bukan mengandalkan semua koersi Python.

Fixture hanya menguji AST khusus dan tidak menjadi pemeriksa parser, anotasi tipe sewenang-wenang, atau pembukti Rocq.

## PLD05.07 — Type soundness: progress dan preservation

*Soundness* berarti kekokohan jaminan terhadap aturan yang dijanjikan. Untuk model ini, kita membuktikan bahwa ekspresi tertutup well-typed tidak dapat mencapai keadaan stuck.

Stuck berarti bukan nilai dan tidak tersedia langkah evaluasi. Istilah ini berbeda dari program yang masih terus mengambil langkah untuk selamanya.

Kita pakai $e\longrightarrow e'$ untuk satu langkah. Nilai adalah literal Int, literal Bool, dan lambda. Aturan langkah sesuai fixture: operasi aritmetika dan kondisional bekerja pada bentuk nilai yang sesuai; aplikasi menggunakan substitusi argumen bernilai, dengan urutan kiri-ke-kanan; tidak ada langkah dalam lambda.

### Bentuk kanonik

Jika nilai tertutup mempunyai tipe Int, bentuknya literal bilangan. Jika ia bertipe Bool, bentuknya literal true atau false. Jika bertipe $A\to B$, bentuknya lambda.

Alasannya sederhana: dari seluruh aksioma dan aturan yang menghasilkan nilai, hanya literal dan lambda dapat menjadi bentuk nilai, dan masing-masing memperoleh tipe sesuai konstruksinya.

### Progress

Teorema: jika $\varnothing\vdash e:T$, maka e adalah nilai, atau ada $e'$ dengan $e\longrightarrow e'$.

Bukti menggunakan induksi pada derivasi tipe.

- Literal dan lambda sudah merupakan nilai.
- Variabel bebas tidak dapat bertipe dalam konteks kosong.
- Penjumlahan: jika anak kiri dapat melangkah, lanjutkan di kiri. Jika kiri sudah nilai, lakukan hal serupa di kanan. Jika keduanya nilai, bentuk kanonik Int menjamin penjumlahan tersedia.
- Kondisional: kondisi melangkah atau menjadi nilai Bool. Pada kasus kedua, aturan pemilihan cabang tersedia.
- Aplikasi: fungsi melangkah terlebih dahulu; jika sudah nilai, argumen melangkah. Jika keduanya nilai, bentuk kanonik tipe panah menjamin fungsi berbentuk lambda. Substitusi merupakan langkah berikut.

Semua bentuk ekspresi tercakup.

### Substitusi yang menjaga tipe

Sebelum preservation, kita membutuhkan lemma:

```math
\Gamma[x\mapsto A]\vdash e:B,\quad
\varnothing\vdash v:A
\quad\Longrightarrow\quad
\Gamma\vdash e[x:=v]:B.
```

Syarat v tertutup penting: penggantian tidak memperkenalkan variabel bebas yang tanpa sengaja terikat oleh lambda di dalam e.

Bukti ringkas: jika ekspresi tertutup bertipe dalam konteks kosong, ia bertipe sama dalam konteks lain. Ini mengikuti induksi aturan tipe, karena asumsi nama bebas yang dibutuhkan tidak berubah. Pada kasus lambda, konteks untuk tubuh diperpanjang dengan tipe parameter yang sama.

Sekarang induksi pada bentuk e. Literal tidak berubah. Untuk variabel x, ekspresi pengganti v bertipe A di konteks $\Gamma$ sesuai sifat sebelumnya. Untuk nama lain, lookup tetap sama.

Pada lambda dengan parameter x sendiri, substitusi berhenti di binder itu; binding parameter menutupi binding yang akan diganti. Jika parameter y berbeda, lanjutkan substitusi ke tubuh: pembaruan konteks untuk x dan y dapat dipertukarkan karena namanya berbeda. v tertutup sehingga tidak terjadi capture.

Pada penjumlahan, if, dan aplikasi, terapkan hipotesis induksi kepada anak-anak, kemudian gunakan lagi aturan semula. Tipe keseluruhan tidak berubah.

### Preservation

Teorema:

```math
\varnothing\vdash e:T,\quad e\longrightarrow e'
\quad\Longrightarrow\quad
\varnothing\vdash e':T.
```

Bukti: induksi pada derivasi dan tinjau aturan langkah. Jika penjumlahan melangkah pada salah satu operand, hipotesis induksi mempertahankan tipe Int; jika menjumlahkan literal, hasil literal Int. Jika kondisi melangkah, Bool tetap Bool; jika memilih cabang, cabang tersebut telah bertipe T.

Pada aplikasi, langkah fungsi atau argumen mempertahankan tipe masing-masing sehingga aturan aplikasi tetap berlaku. Pada pengurangan beta, lambda bertipe $A\to B$ berarti tubuhnya bertipe B di bawah asumsi parameter A, dan argumen merupakan nilai tertutup bertipe A. Lemma substitusi menjamin hasil substitusi bertipe B. Tidak ada kasus langkah bagi nilai atau variabel tertutup.

### Kesimpulan

Untuk sejumlah berhingga langkah, preservation mempertahankan tipe semula melalui induksi pada panjang rangkaian langkah. Di setiap tahap, progress memastikan nilai atau langkah berikutnya. Jadi tidak tercapai stuck.

Teorema ini bukan bukti bahwa semua bahasa bertipe statis aman terhadap seluruh kegagalan. Ia berlaku bagi kalkulus yang tepat dan definisi stuck yang tepat.

Progress dan preservation saja tidak membuktikan terminasi. STLC murni mempunyai teorema normalisasi kuat tersendiri; kita tidak membuktikannya di sini. Menambahkan rekursi umum dapat mengizinkan nonterminasi tanpa melanggar jaminan no-stuck.

Bahkan preservation tidak menjamin kebalikannya: ekspresi `if(true,4,false)` dapat melangkah menjadi 4 walau ditolak checker. Derivasi dari hasil akhir tidak selalu membenarkan program asal.

## PLD05.08 — Batas tipe dinamis dan statis

Pemeriksaan statis berlangsung berdasarkan representasi program sebelum eksekusi yang diperiksa. Pemeriksaan dinamis bergantung pada nilai yang hadir saat eksekusi.

Pada evaluator dinamis dengan kontrak ketat, operasi add dapat melihat kedua nilai dan menolak jika salah satunya Bool. Checker statis dalam model kita menolak add dengan operand Bool sebelum evaluator dipanggil.

Bahasa dinamis bukan bahasa tanpa tipe. Nilai dapat mempunyai kategori dan implementasi memeriksa kategori saat operasi dijalankan. Bahasa statis juga tidak selalu menghapus semua pemeriksaan runtime.

Misalnya bahasa yang mempunyai tipe bilangan dan pembagian mungkin masih harus memeriksa pembagi nol. Tipe Int tidak berarti Int bukan nol. Agar jaminan lebih kuat, diperlukan aturan tambahan, tipe yang lebih rinci, atau pemeriksaan runtime terdefinisi.

Sistem tipe yang konservatif mungkin menolak program yang akan berhasil pada masukan tertentu. Hal ini dapat merupakan konsekuensi desain, bukan bug.

### Perluasan ke state

Bab sebelumnya mempunyai alokasi dan mutasi. Untuk memperluas bukti ke store tersebut, kita perlu menyatakan tipe lokasi: misalnya $\Sigma(\ell)=T$.

Tipe referensi terhadap lokasi itu adalah $\mathrm{Ref}(T)$. Store yang sesuai $\Sigma$ harus tetap memuat nilai bertipe T pada $\ell$.

Alokasi memperluas typing store dengan lokasi baru. Mutasi harus mempertahankan tipe isi. Jika lokasi Int ditulis Bool, referensi alias yang mengharapkan Int tidak lagi aman.

Maka preservation pada bahasa mutable umumnya melibatkan term dan store yang sesuai, serta kemungkinan perluasan typing store untuk alokasi.

Kita belum membuktikan sistem extended itu di sini. Bukti STLC murni tidak otomatis berlaku pada pengecualian, operasi referensi, konversi, I/O, FFI, atau konkurensi.


## Latihan bertahap

Gunakan kalkulus beranotasi dan aturan tipe bab ini.

1. Apa perbedaan nilai 5 dan tipe Int?
2. Apa tipe true?
3. Apakah fungsi berjenis Int hanya karena hasil aplikasinya Int?
4. Sebutkan dua tipe dasar.
5. Apa perbedaan tipe Int dan model integer mesin 8-bit?
6. Baca $\Gamma\vdash x:\mathrm{Int}$ dengan kata-kata.
7. Apa makna konteks kosong?
8. Apakah judgment $3+4:\mathrm{Int}$ menghitung nilai 7?
9. Apa yang harus terbukti pada daun derivasi?
10. Apakah aturan tipe merupakan aturan substitusi saat evaluasi?
11. Tentukan tipe $5+6$.
12. Tentukan tipe $4+(7+8)$.
13. Apakah true + 1 bertipe menurut model?
14. Tentukan tipe if(false,7,9).
15. Tentukan tipe if(true,false,true).
16. Apakah if(true,7,false) diterima?
17. Apakah checker perlu mengetahui cabang yang benar-benar dijalankan untuk soal 16?
18. Jika $\Gamma=\{a:\mathrm{Int}\}$, berapa tipe a+2?
19. Apakah b dapat ditentukan tipenya dari konteks soal 18?
20. Jika b ditambahkan sebagai Bool pada konteks, apa tipe b?
21. Jika konteks luar a:Bool dan parameter dalam a:Int, apa tipe a di dalam?
22. Sesudah keluar dari parameter soal 21, apa tipe a di konteks luar?
23. Mengapa checker seharusnya menghasilkan tipe, bukan hanya ya/tidak untuk setiap anak?
24. Untuk tipe fungsi $\mathrm{Int}\to\mathrm{Bool}$, tipe hasil apabila dipanggil dengan 4?
25. Apakah fungsi soal 24 dapat dipanggil dengan false?
26. Tentukan tipe $\lambda x:\mathrm{Int}.(x+2)$.
27. Tentukan tipe $\lambda x:\mathrm{Bool}.x$.
28. Tentukan tipe $\lambda x:\mathrm{Int}.\lambda y:\mathrm{Bool}.x$.
29. Berapa tipe hasil aplikasi fungsi soal 28 pada 6?
30. Berapa nilai dan tipe hasil apabila fungsi hasil soal 29 diaplikasi pada true?
31. Apa bentuk kanonik nilai Bool?
32. Apa bentuk kanonik nilai dengan tipe panah?
33. Apa pernyataan progress?
34. Apa pernyataan preservation?
35. Apakah progress sendiri memberi tipe hasil setelah satu langkah?
36. Mengapa substitusi pada fungsi memerlukan perhatian terhadap binder?
37. Apakah dua teorema no-stuck membuktikan bahwa setiap program berhenti?
38. Mengapa pembagian dengan pembagi nol dapat masih memerlukan pemeriksaan runtime dalam bahasa bertipe statis?
39. Apakah bahasa dinamis tidak mempunyai tipe sama sekali?
40. Dalam perluasan state, mengapa store typing perlu dipertahankan sesudah write?

## Pembahasan latihan

1. 5 adalah nilai tertentu; Int merupakan kategori tipe yang memuatnya.
2. Bool.
3. Tidak. Fungsinya mempunyai tipe panah dengan Int sebagai hasil.
4. Int dan Bool.
5. Int model tidak dibatasi lebar bit; model 8-bit mempunyai representasi dan batas yang harus diperhitungkan.
6. Di bawah asumsi tipe dalam $\Gamma$, x memiliki tipe Int.
7. Tidak ada binding untuk nama bebas yang diasumsikan.
8. Tidak. Ia menentukan tipe tanpa menjalankan operasi.
9. Aksioma yang diizinkan oleh sistem.
10. Tidak. Aturan tipe memeriksa klasifikasi; substitusi merupakan mekanisme lain.
11. Int.
12. Int.
13. Tidak, true bukan Int.
14. Int.
15. Bool.
16. Tidak, tipe cabangnya berbeda.
17. Tidak. Aturan kita memeriksa kedua cabang.
18. Int.
19. Tidak, b tidak terikat.
20. Bool.
21. Int.
22. Bool.
23. Penjumlahan menuntut kategori tertentu. Dua anak yang masing-masing well-typed dapat memiliki kategori yang tidak sesuai.
24. Bool.
25. Tidak, parameter menghendaki Int.
26. $\mathrm{Int}\to\mathrm{Int}$.
27. $\mathrm{Bool}\to\mathrm{Bool}$.
28. $\mathrm{Int}\to(\mathrm{Bool}\to\mathrm{Int})$.
29. $\mathrm{Bool}\to\mathrm{Int}$.
30. Nilai 6 dengan tipe Int.
31. Literal true atau false.
32. Lambda.
33. Ekspresi tertutup well-typed adalah nilai atau dapat mengambil satu langkah.
34. Satu langkah dari ekspresi tertutup well-typed menjaga tipe semula.
35. Tidak. Progress memberi keberadaan langkah, preservation yang menjaga tipe.
36. Nama yang terikat pada lambda tidak boleh diganti seolah-olah nama bebas. Penggantian dengan term terbuka juga dapat menyebabkan capture.
37. Tidak; no-stuck tidak sama dengan terminasi.
38. Tipe Int tidak menyingkirkan nol.
39. Tidak. Bahasa dinamis dapat mempunyai tipe nilai yang diperiksa ketika operasi berlangsung.
40. Alias yang mengharapkan isi bertipe tertentu harus tetap memperoleh nilai dengan tipe yang dijanjikan.

## Evaluasi mandiri

Setiap soal bernilai 4. Target 32/40 dengan perhatian khusus pada bukti.

1. Dalam konteks $\Gamma=\{m:\mathrm{Int},c:\mathrm{Bool}\}$, turunkan tipe if(c, m+5, 3). Tuliskan semua premis.
2. Apakah if(c,m,false) pada konteks soal 1 diterima? Jika c kebetulan true, mengapa keputusan checker tidak berubah?
3. Berikan tipe dan alasan untuk $\lambda m:\mathrm{Int}.\lambda c:\mathrm{Bool}.\mathrm{if}(c,m,10)$.
4. Aplikasikan fungsi soal 3 terhadap argumen 6 dan kemudian false. Berikan dua tipe setelah masing-masing aplikasi dan nilai akhir.
5. Dengan konteks luar x:Bool, periksa $\lambda x:\mathrm{Int}.(x+4)$. Apa tipe fungsi, tipe x dalam tubuh, dan tipe x setelah keluar?
6. Checker hanya menerima bit valid/tidak-valid dari anak dan mengizinkan add apabila keduanya valid. Berikan dua masukan pembeda dan usulkan perbaikan.
7. Untuk ekspresi $(\lambda x:\mathrm{Int}.x+4)(3+6)$, tulis seluruh langkah evaluasi kecil hingga nilai dan jelaskan tipe setiap tahap.
8. Pada langkah beta, mengapa lemma substitusi berperan dalam preservation? Terangkan kasus apabila tubuh mengandung lambda lain yang mengikat nama parameter lama.
9. Jelaskan kesalahan klaim: "Program yang well-typed pasti berhenti, memiliki hasil sesuai seluruh kebutuhan bisnis, dan tidak pernah membagi nol." Pisahkan jaminan yang diberikan dari yang tidak diberikan.
10. Suatu sel memiliki store typing Int. Dua referensi menunjuk sel itu, lalu sebuah write menyimpan false. Jelaskan bagaimana hal ini melanggar kontrak, dan nyatakan perubahan tambahan yang diperlukan ketika memperluas bukti ke store.

## Pembahasan evaluasi

**1.** Konteks memberi c:Bool dan m:Int. Literal 5 dan 3 bertipe Int. Aturan add memberi $m+5:\mathrm{Int}$. Ketiga premis aturan if terpenuhi:

```math
\frac{\Gamma\vdash c:\mathrm{Bool}\quad
\Gamma\vdash m+5:\mathrm{Int}\quad
\Gamma\vdash3:\mathrm{Int}}
{\Gamma\vdash\mathrm{if}(c,m+5,3):\mathrm{Int}}.
```

**2.** Tidak. Premis kondisional memerlukan kedua cabang memiliki T yang sama, sedangkan m Int dan false Bool. Tidak ada satu T yang memenuhi keduanya dalam sistem ini. Checker tidak menjalankan kondisional untuk memilih cabang berdasarkan masukan runtime.

**3.** Tubuh if mendapat Int sebab c:Bool, m:Int dan 10:Int. Lambda dalam bertipe $\mathrm{Bool}\to\mathrm{Int}$, sehingga lambda luar bertipe $\mathrm{Int}\to(\mathrm{Bool}\to\mathrm{Int})$.

**4.** Setelah argumen 6, tipe fungsi yang tersisa Bool menuju Int. Setelah false, tipe Int. Cabang false memilih 10; hasil akhir 10.

**5.** Binding parameter menyembunyikan x luar. Dalam tubuh, x:Int, sehingga add bertipe Int. Fungsi bertipe $\mathrm{Int}\to\mathrm{Int}$. Konteks luar tetap x:Bool.

**6.** Contoh 2+3 dan true+false. Kedua literal di masing-masing ekspresi valid sebagai ekspresi mandiri, tetapi operasi kedua tidak sah. Checker anak perlu mengembalikan tipe yang tepat. Node add mengizinkan hanya dua kategori Int.

**7.** Fungsi sudah nilai. Argumen menjadi 9, kemudian substitusi:

```math
(\lambda x:\mathrm{Int}.x+4)(3+6)
\longrightarrow(\lambda x:\mathrm{Int}.x+4)(9)
\longrightarrow9+4
\longrightarrow13.
```

Seluruh ekspresi bertipe Int pada keempat tahap. Langkah pertama mempertahankan tipe argumen; langkah kedua menggunakan substitusi nilai Int bagi x:Int; langkah terakhir menghasilkan literal Int.

**8.** Sebelum aplikasi, tubuh diperiksa dengan asumsi parameter A. Sesudah beta, parameter itu diganti dengan nilai tertutup bertipe A. Lemma menjamin tipe tubuh semula tetap. Jika suatu lambda di dalam tubuh mengikat nama parameter yang sama, substitusi berhenti pada binder tersebut karena kemunculan di dalamnya milik binding yang lebih dekat.

**9.** Progress dan preservation membatasi stuck untuk kalkulus yang didefinisikan. Tidak sendirian membuktikan terminasi, dan tidak menyatakan kebutuhan bisnis. Pembagian bahkan belum masuk kalkulus kita. Bila ditambahkan, aturan baru harus menangani pembagi nol, misalnya melalui outcome exceptional eksplisit atau batas tipe yang lebih kuat.

**10.** Store kini memuat Bool di lokasi yang berjanji menyimpan Int. Referensi kedua masih mempunyai harapan Int, sehingga pembacaan dapat merusak kontrak. Definisikan typing store, hubungan store konkret dengan typing store, aturan read/write sesuai tipe, dan perluasan typing store pada alokasi. Bukti preservation harus mempertahankan hubungan baru tersebut, tidak hanya tipe term.

## Jejak sumber dan batas

- Shriram Krishnamurthi, [PLAI 3.2.5](https://www.plai.org/3/5/plai-v325.pdf), pp110–112 (checker menghasilkan tipe, bukan Boolean semata), 118–122 (derivasi dan kondisional), 123–126 (fungsi, konteks, aplikasi), 139–143 (pemeriksaan dinamis dan soundness). Bagian yang disebut merupakan bagian yang dibaca. Uraian soundness di p142 menyatakan kesesuaian hasil apabila evaluasi selesai; bab ini menambahkan rumusan progress untuk mencegah stuck, bukan mengasumsikan kesesuaian hasil saja cukup.
- *Software Foundations, Programming Language Foundations*, [The Simply Typed Lambda-Calculus](https://softwarefoundations.cis.upenn.edu/plf-current/Stlc.html), bagian Overview dan Typing, terutama Contexts dan Typing Relation; [Properties of STLC](https://softwarefoundations.cis.upenn.edu/plf-current/StlcProp.html), Canonical Forms, Progress, Preservation (Weakening, Substitution, Main Theorem), Type Soundness dan Context Invariance. Pembuktian bab ini disajikan ulang sebagai argumen orisinal dalam kalkulus dengan Int dan add, bukan menyalin kode Rocq sumber.
- [Typing Mutable References](https://softwarefoundations.cis.upenn.edu/plf-current/References.html), pembuka dan Syntax/Typing Preview, menjadi konteks perluasan store. Bukti lengkap store typing bukan bagian yang diklaim selesai di sini.
- Robert Nystrom, [Crafting Interpreters, Functions](https://www.craftinginterpreters.com/functions.html), awal §10.1, dipakai sebagai konteks aplikasi pada bahasa nyata. Model kita sengaja berbeda dari Lox yang memiliki tipe dinamis.

Semua contoh, fixture, soal dan solusi ditulis orisinal. Bukti berlaku untuk grammar, tipe dan small-step tertutup yang ditentukan di bab ini. Tidak ada klaim bahwa seluruh buku referensi telah diaudit, bahwa fixture Python merupakan pembuktian formal, atau bahwa bukti STLC sudah mencakup seluruh jenis bahasa nyata.
