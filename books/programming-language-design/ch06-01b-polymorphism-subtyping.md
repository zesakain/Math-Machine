# Bab 6.1 B — Polimorfisme, subtipe dan batas abstraksi

Inferensi monomorfik menghasilkan sebuah tipe yang dapat memiliki variabel belum terpecahkan. Kita sekarang memisahkan dua cara membuat program fleksibel: mengizinkan beragam instans dari satu skema tipe dan mengizinkan nilai bertipe lebih khusus pada konteks yang lebih umum.

## PLD06.05 — Polimorfisme parametrik

*Polymorphism* berasal dari Yunani *polys* (banyak) dan *morphē* (bentuk). Polimorfisme parametrik berarti suatu definisi dapat dinyatakan terhadap parameter tipe yang abstrak.

Skema berikut mengkuantifikasi tipe yang belum dikenal secara universal:

```math
\forall\alpha.\ \alpha\to(\alpha\times\alpha)
```

Artinya definisi dapat didayagunakan untuk tipe konkret apa pun yang diizinkan sistem ini. Dalam model murni, fungsi pengganda pasangan tidak perlu membedakan apakah inputnya Bool atau Int.

Bandingkan tiga bentuk.

- Parametrik: fungsi yang sama menerima nilai bertipe abstrak.
- Ad hoc: operasi bernama sama memilih implementasi sesuai tipe (overloading).
- Subtipe: konteks menerima tipe yang lebih khusus menurut relasi substitusi.

Tidak semua fungsi yang berlaku pada beberapa tipe bersifat parametrik. Fungsi yang meneliti tag tipe dan menjalankan cabang berbeda tidak otomatis memiliki sifat uniform dari kalkulus polimorfik murni.

## PLD06.06 — Generalisasi let dan value restriction

Jika variabel tipe hanyalah tanda tipe yang belum diketahui, satu variabel tidak boleh berganti dari Int ke Bool sekehendaknya. Skema tipe adalah informasi tambahan yang mengizinkan instansiasi baru.

Dalam Hindley–Milner murni, untuk `let x = e in b`:

1. Inferensi tipe ekspresi e sekaligus menyelesaikan kendalanya.
2. Terapkan substitusi hasil pada tipe dan lingkungan $\Gamma$.
3. Hitung variabel tipe bebas dalam tipe yang tidak bebas pada lingkungan tersebut.
4. Kuantifikasi tepat himpunan ini.
5. Saat nama x digunakan, instansiasi variabel terkuantifikasi dengan simbol segar.

```math
\operatorname{Gen}(\Gamma,\tau)
=\forall(\operatorname{FTV}(\tau)\setminus\operatorname{FTV}(\Gamma)).\ \tau
```

FTV adalah himpunan *free type variables*, variabel tipe yang tidak berada di bawah kuantifikasi pengikatnya.

Contoh `let dup = fun x -> (x,x) in (dup 8, dup false)`. Definisinya memiliki tipe $\alpha\to(\alpha\times\alpha)$ dan lingkungan kosong. Kita kuantifikasi $\alpha$, sehingga tiap penggunaan dapat menggantinya dengan Int dan Bool secara terpisah.

```math
(\mathrm{Int}\times\mathrm{Int})\times
(\mathrm{Bool}\times\mathrm{Bool})
```

Variabel bebas lingkungan tidak boleh ikut dikuantifikasi. Misalnya saat menginferensi `fun a -> let wrap = fun b -> (a,b) in wrap`, tipe a adalah variabel bebas lingkungan. Skema untuk wrap hanya mengkuantifikasi tipe b. Dua pemanggilan wrap dapat mempunyai argumen berbeda, tetapi keduanya tetap menggunakan tipe a yang sama.

### Mengapa mutasi mengubah aturan?

Bayangkan tipe referensi $\operatorname{Ref}(T)$, sel yang dapat dibaca dan ditulis. Jika sel menyimpan fungsi dengan skema universal yang salah, tindakan berikut akan diterima:

```text
let cell = ref (fun x -> (x,x))
cell := (fun n -> (n + 1, n + 2))
(!cell)(false)
```

Langkah kedua memperlakukan sel sebagai referensi fungsi atas Int. Langkah ketiga seakan-akan sel yang sama berisi fungsi atas Bool. Tetapi lokasi penyimpanan tidak berlipat ganda saat skema diinstansiasi.

*Value restriction* membatasi generalisasi ekspresi yang mungkin menghasilkan efek penyimpanan seperti alokasi referensi. Satu rancangan konservatif hanya menggeneralisasi bentuk nilai non-ekspansif, seperti lambda. Variabel yang belum digeneralisasi tetap monomorfik dan kelak diselesaikan menjadi tipe tertentu.

Ini rancangan konservatif, bukan uraian lengkap relaxed value restriction OCaml, yang juga memperhitungkan varians. Sel dengan lokasi bersama harus menjaga satu tipe konsisten. Membungkus alokasi dalam fungsi dapat menghasilkan sel baru setiap panggilan, tetapi tidak membuat satu sel lama aman untuk segala tipe.

Sumber teori: Cornell CS3110 *Functional Programming in OCaml*, §10.5.4 (2021), Type schemes, Instantiation and generalization, Mutability; pembahasan ini membedakan generalisasi skema dari mutasi fisik.

## PLD06.07 — Subtipe dan varians

Subtipe, dengan notasi $S<:T$, berarti nilai S dapat diterima pada konteks yang mengharapkan T menurut aturan sistem. Sistem nominal mendasarkan hubungan pada deklarasi bernama, sedangkan sistem struktural menilai bentuk yang tersedia.

Dalam model record immutable:

```math
\{u:\mathrm{Int},v:\mathrm{Bool}\}<:\{u:\mathrm{Int}\}
```

Penerima membutuhkan u saja; keberadaan v tidak merusak operasi. Hubungan disebut *width subtyping* karena record dengan lebih banyak anggota justru lebih khusus. Untuk anggota yang hanya dibaca, tipe nilai anggota boleh lebih khusus (*depth*).

*Variance* berkaitan dengan arah hubungan subtipe ketika konstruktor tipe dipakai. Kovarian mempertahankan arah, kontravarian membalik arah, dan invarian tidak memberikan kebebasan substitusi tersebut.

Untuk fungsi:

```math
\frac{T_1<:S_1\qquad S_2<:T_2}
{S_1\to S_2<:T_1\to T_2}
```

Mengapa arah input terbalik? Konteks mengirim nilai T1. Fungsi pengganti menerima semua S1. Jika T1 merupakan subtipe S1, semua nilai yang dikirim konteks dapat diterima.

Mengapa arah output tetap? Fungsi menghasilkan nilai S2, sedangkan konteks membutuhkan T2. Jika S2 subtipe T2, keluaran cocok.

Tetapkan Sparrow <: Bird. Fungsi Bird → Sparrow dapat menggantikan fungsi Sparrow → Bird. Kebalikannya tidak aman: fungsi yang hanya menerima Sparrow mungkin tidak menerima jenis Bird lain.

### Sel mutable

Jika Ref(Sparrow) dianggap subtipe Ref(Bird), pemakai Ref(Bird) boleh menulis seekor Penguin ke dalamnya. Pemilik asli kemudian membaca lokasi yang semestinya hanya berisi Sparrow. Kontradiksi.

Model referensi baca-tulis umumnya invarian. Antarmuka baca saja dapat kovarian; antarmuka tulis saja kontravarian. Bahasa tertentu menyediakan pemeriksaan runtime atau aturan khusus; jangan menerapkan tabel varians tanpa memeriksa semantik konstruktor.

## PLD06.08 — Koersi dan subsumsi

*Coercion* berasal dari Latin *coercere*, menahan atau mengarahkan. Dalam bahasa pemrograman, koersi adalah konversi implisit yang ditentukan bahasa, misalnya bilangan bulat menuju representasi floating-point. Konversi dapat mengubah representasi, kehilangan presisi pada batas tertentu atau memerlukan operasi runtime.

*Subsumption* berarti memasukkan satu kasus ke kategori lebih umum. Aturan dalam kalkulus subtipe:

```math
\frac{\Gamma\vdash e:S\qquad S<:T}{\Gamma\vdash e:T}
```

Aturan ini tidak perlu mengubah nilai dalam semantik kalkulus yang kita pakai. Kita hanya mengizinkan konteks mengetahui lebih sedikit tentang e. Implementasi nyata mungkin memerlukan penyesuaian referensi atau pembuatan wrapper, bergantung ABI.

Contoh record `{x=3, color=true}` diterima oleh pemakai yang menuntut `{x:Int}`. Warna tidak berubah menjadi representasi lain; hanya tidak diketahui oleh tipe penerima.

Contoh koersi berbeda: jika bahasa mengubah 16,777,217 dari bilangan bulat ke binary32 IEEE 754 dengan pembulatan ke terdekat ties-to-even, hasilnya 16,777,216. Ini bukan sekadar menyembunyikan anggota.

Sumber: Software Foundations, Programming Language Foundations, Subtyping, bagian Subsumption Rule, Arrow dan Records; PLAI v3.2.5 hlm. 166–171, Nominal Types, Structural Types, and Subtyping. Pada Java, aturan pemilihan tipe ekspresi bersyarat lebih rinci daripada model least upper bound sederhana. Jangan menyimpulkan bahwa pengambilan field selalu dynamic dispatch.

## PLD06.09 — Batas abstraksi

*Abstraction* dari Latin *abstrahere*, menarik keluar atau menjauhkan; kita mempertahankan informasi yang diperlukan dan menyembunyikan detail lain. Sistem tipe abstrak hanya membuktikan sifat yang dapat dinyatakan oleh tipe dan aturannya.

Dalam kalkulus murni total tanpa pemeriksaan tipe atau konstanta khusus atas $\alpha$, fungsi bertipe $\forall\alpha.\alpha\to\alpha$ harus mengembalikan argumen secara ekstensional. Ia tak punya cara membuat nilai $\alpha$ lain.

Batas premis penting. Bila bahasa memungkinkan nonterminasi, fungsi bertipe sama boleh tidak selesai. Bila efek pencetakan tersedia, dua fungsi yang mengembalikan argumen dapat dibedakan melalui efek. Bila ada refleksi tipe, cast tak aman, exception, atau akses memori tak terkontrol, argumen uniformitas tadi tidak berlaku begitu saja.

Kesesuaian tanda tangan juga tidak menjamin perilaku yang dimaksud. Sebuah fungsi Int→Int untuk menghitung biaya dapat mengembalikan nilai negatif walau matematika biaya menuntut hasil nonnegatif. Tipe saja tidak mengungkap kontrak tambahan tersebut.

### Praktikum: generalisasi dan subtyping

Model Python ini memeriksa skema dari tipe yang sudah terselesaikan, bukan inferensi lengkap. Ia juga memeriksa subtyping struktural terbatas pada tipe atom nominal Bird/Sparrow/Penguin, fungsi, record immutable dan referensi invarian.

<!-- python-test: pld06-schemes-subtyping -->
```python
def ftv(t):
    if isinstance(t, str):
        return {t} if t.startswith("?") else set()
    return set().union(*(ftv(x) for x in t[1:]))

def gen(t, env, is_value=True):
    bound = set().union(*(ftv(u) for u in env))
    return (tuple(sorted(ftv(t)-bound)) if is_value else (), t)

def subst(t, s):
    if isinstance(t, str):
        return s.get(t, t)
    return (t[0], *(subst(x, s) for x in t[1:]))

def inst(scheme, serial):
    names, t = scheme
    # This fixture reserves ?new... names, distinct across serials.
    return subst(t, {a: "?new" + str(serial) + "_" + str(i)
                     for i, a in enumerate(names)})

def sub(s, t):
    if s == t or t == "Top":
        return True
    if isinstance(s, str) and isinstance(t, str):
        return (s, t) in {("Sparrow", "Bird"), ("Penguin", "Bird")}
    if not isinstance(s, tuple) or not isinstance(t, tuple):
        return False
    if s[0] != t[0]:
        return False
    if s[0] == "arr":
        return sub(t[1], s[1]) and sub(s[2], t[2])
    if s[0] == "record":
        ds = dict(s[1:])
        return all(k in ds and sub(ds[k], v) for k, v in t[1:])
    # Ref: equality already checked above.
    return False

scheme = gen(("arr", "?a", ("pair", "?a", "?b")), ["?b"])
assert scheme[0] == ("?a",)
x, y = inst(scheme, 1), inst(scheme, 2)
assert x[1] != y[1] and x[1] == x[2][1]
assert x[2][2] == y[2][2] == "?b"
assert gen(("ref", "?a"), [], False)[0] == ()
assert sub(("arr", "Bird", "Sparrow"), ("arr", "Sparrow", "Bird"))
assert not sub(("arr", "Sparrow", "Bird"), ("arr", "Bird", "Sparrow"))
assert sub(("record", ("x", "Sparrow"), ("y", "Int")),
           ("record", ("x", "Bird")))
assert not sub(("ref", "Sparrow"), ("ref", "Bird"))
```

Model membedakan himpunan variabel yang akan dikuantifikasi dari variabel lingkungan. Daftar env berisi monotype dalam contoh ini; pemeriksa lengkap harus menghitung variabel bebas semua skema lingkungan. Uji subtyping tidak mendefinisikan tipe gabungan, recursive types atau constraint inequality.

Sumber teori tambahan: Robert Harper, *Practical Foundations for Programming Languages*, second edition (2016), halaman resmi dan catatan kuliah CMU tentang polymorphism; untuk langkah algoritmik eksplisit dipakai catatan Cornell dan SF yang dibaca langsung. Tidak mengklaim membaca buku Pierce penuh.


## Latihan bertahap

**L1.** Apa arti ∀α pada skema?

**L2.** Skema `fun x -> (x, false)`?

**L3.** Skema `fun x -> fun y -> x` dalam lingkungan kosong?

**L4.** Overload memilih fungsi berdasarkan tipe; apakah sama dengan parametrik?

**L5.** Jika τ = α→β dan FTV(Γ)={α}, apa yang dikuantifikasi?

**L6.** Jika tipe Int, berapa variabel terkuantifikasi?

**L7.** Jika τ=α×α dan lingkungan kosong?

**L8.** Instansiasi ∀α.α→α dua kali?

**L9.** Mengapa lingkungan ikut disubstitusi sebelum generalisasi?

**L10.** Tipe dua hasil dup untuk Int dan Bool?

**L11.** Apakah `let r = ref []` harus otomatis digeneralisasi?

**L12.** Apa efek alokasi referensi baru di dalam fungsi?

**L13.** Apa arti nilai non-ekspansif dalam pembatasan konservatif?

**L14.** Apakah value restriction berarti semua fungsi dilarang polimorfik?

**L15.** Apakah relaxed value restriction identik dengan aturan nilai sederhana?

**L16.** Sparrow <: Bird. Record immutable {bird:Sparrow} <: {bird:Bird}?

**L17.** Record {x:Int,y:Bool} <: {x:Int}?

**L18.** Record {x:Int} <: {x:Int,y:Bool}?

**L19.** Jika label record dipertukarkan posisinya?

**L20.** Jika Bird <: Top dan Sparrow <: Bird, Sparrow <: Top?

**L21.** Sparrow→Int <: Bird→Int?

**L22.** Bird→Int <: Sparrow→Int?

**L23.** Int→Sparrow <: Int→Bird?

**L24.** Bird→Sparrow <: Sparrow→Bird?

**L25.** Penguin→Bird <: Sparrow→Bird?

**L26.** Ref(Sparrow) <: Ref(Bird)?

**L27.** ReadOnly(Sparrow) <: ReadOnly(Bird)?

**L28.** WriteOnly(Bird) <: WriteOnly(Sparrow)?

**L29.** Nominal vs struktural: dua nama berbeda dengan anggota sama?

**L30.** Apakah subtyping otomatis akibat pewarisan kode?

**L31.** Konversi integer ke float selalu tepat?

**L32.** Subsumsi record memerlukan penghapusan field secara semantik?

**L33.** Apa perbedaan konversi dan cast tak aman?

**L34.** Apa makna premise Γ⊢e:S?

**L35.** Jika S <: T, bolehkah semua T menjadi S?

**L36.** Apakah ∀α.α→α menjamin fungsi selesai?

**L37.** Fungsi identitas bertipe sama tetapi mencetak log; setara observasional?

**L38.** Int→Int menjamin keluaran positif?

**L39.** Apa yang harus diuji selain tipe API?

**L40.** Apa batas fixture subtype?

## Evaluasi mandiri

**E1.** Generalisasi tipe α→(β×α) dalam FTV(Γ)={β}. Instansiasi dua kali.

**E2.** Tunjukkan konflik jika skema ∀α.Ref(α→α) diberikan pada sel mutable bersama.

**E3.** Berikan arah subtyping fungsi dari Bird→Sparrow dan Penguin→Bird.

**E4.** Mengapa kovariansi parameter fungsi salah?

**E5.** Record immutable {x:Sparrow,y:Int} dibanding {x:Bird}.

**E6.** Apa yang salah jika record dengan field mutable Sparrow dapat ditulis lewat tampilan Bird?

**E7.** Bedakan koersi Int ke Float dan subsumsi record dalam satu contoh.

**E8.** Apakah semua subtype memiliki least upper bound dalam semua sistem?

**E9.** Buat dua fungsi Int→Int yang memenuhi tipe tetapi berbeda kontrak biaya nonnegatif.

**E10.** Mengapa argumen parametrisitas identitas tidak berlaku otomatis pada bahasa reflektif dengan efek?

## Solusi latihan

**L1.** Kuantifikasi universal atas tipe yang diizinkan.

**L2.** ∀α. α→(α×Bool).

**L3.** ∀αβ. α→(β→α).

**L4.** Tidak; overload dapat memilih perilaku berbeda.

**L5.** β saja.

**L6.** Nol.

**L7.** Kuantifikasi α sekali.

**L8.** Dua simbol segar berbeda, masing-masing konsisten pada input dan output.

**L9.** Agar variabel yang sudah diselesaikan atau terikat oleh konteks tidak salah dikuantifikasi.

**L10.** (Int×Int)×(Bool×Bool).

**L11.** Tidak; referensi mutable bersama menuntut konsistensi tipe isi.

**L12.** Setiap pemanggilan dapat memperoleh lokasi terpisah; tidak otomatis mengamankan sel bersama.

**L13.** Bentuk sintaks yang memenuhi aturan nilai, misalnya lambda.

**L14.** Tidak.

**L15.** Tidak; ia menggunakan informasi varians lebih lanjut.

**L16.** Ya, aturan depth.

**L17.** Ya, aturan width.

**L18.** Tidak pada model ini.

**L19.** Tipe record berdasarkan label, sehingga permutasi diperbolehkan.

**L20.** Ya, transitivitas.

**L21.** Tidak; parameter kontravarian.

**L22.** Ya.

**L23.** Ya, keluaran kovarian.

**L24.** Ya, kedua syarat terpenuhi.

**L25.** Tidak, tidak tersedia hubungan Sparrow <: Penguin.

**L26.** Tidak untuk referensi baca-tulis invarian.

**L27.** Ya pada model antarmuka baca saja.

**L28.** Ya pada model antarmuka tulis saja.

**L29.** Nominal tidak otomatis menyamakan keduanya; struktural dapat menerima.

**L30.** Tidak. Aturan bahasa dan kontrak harus diperiksa.

**L31.** Tidak; contoh binary32 di luar representasi presisi berurutan.

**L32.** Tidak pada kalkulus ini.

**L33.** Konversi mengikuti operasi dan aturan bahasa; cast tak aman dapat membuat asumsi tipe tidak sah.

**L34.** e dapat diberi tipe S dalam lingkungan Γ.

**L35.** Tidak secara umum.

**L36.** Hanya pada model total; bahasa dengan divergensi tidak.

**L37.** Tidak jika pencetakan dapat diamati.

**L38.** Tidak.

**L39.** Kontrak perilaku, efek, error, dan invariant.

**L40.** Atom terbatas, fungsi, record immutable, referensi invarian; bukan solver subtyping lengkap.

## Solusi evaluasi

**E1.** Skema ∀α.α→(β×α). Instan α1→(β×α1) dan α2→(β×α2).

**E2.** Tulis fungsi Int→Int melalui instans Int, lalu baca melalui instans Bool dan terapkan ke true. Nilai di satu lokasi tidak berubah menjadi fungsi Bool.

**E3.** Bird→Sparrow <: Penguin→Bird karena Penguin <: Bird dan Sparrow <: Bird.

**E4.** Jika Sparrow→Int <: Bird→Int, konteks dapat mengirim Penguin pada fungsi yang hanya dirancang untuk Sparrow.

**E5.** Yang pertama subtipe yang kedua: width dan depth.

**E6.** Nilai Penguin dapat masuk, lalu pembaca awal mendapatkan nilai bukan Sparrow.

**E7.** Konversi 16.777.217 ke binary32 dapat dibulatkan; record dengan field ekstra diterima tanpa mengubah nilai pada model subsumsi.

**E8.** Tidak. Harus dibuktikan atau ditentukan oleh struktur tipe yang tersedia.

**E9.** f(n)=0 memenuhi nonnegatif; g(n)=-1 melanggar. Keduanya bertipe sama.

**E10.** Premis ketertutupan tipe dan ketidakmampuan mengamati/menciptakan nilai bertipe abstrak tidak dijamin; efek dapat membedakan perilaku.

