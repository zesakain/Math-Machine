# Bab 6.1 A — Inferensi tipe dan unifikasi

Kita sudah memiliki aturan yang menentukan apakah suatu ekspresi bertipe. Kini kita membalik pertanyaan: jika anotasinya tidak ditulis, bagaimana menemukan tipe yang memenuhi aturan itu?

Kita bekerja pada bahasa kecil dengan fungsi satu argumen, bilangan bulat, Boolean, pasangan, dan binding leksikal. Tipe berhingga, tidak ada subtyping atau overloading dalam bagian inferensi ini. Efek mutasi akan diperkenalkan kemudian untuk melihat mengapa pembatasan diperlukan.

## PLD06.01 — Variabel tipe

Variabel tipe adalah simbol yang menyatakan suatu tipe, bukan nilai program. Kata *variable* berasal dari Latin *variabilis*, berarti dapat berubah; di sini yang dapat dipilih ialah tipe dalam model.

Tulis $\alpha$ untuk tipe yang belum diketahui. Jika lingkungan menyatakan $x:\alpha$, semua penggunaan binding monomorfik yang sama harus konsisten dengan tipe tersebut. Nama $x$ sendiri bukan tipe, dan nilai aktualnya bukan variabel tipe.

Misalnya, dalam fungsi anonim berikut, parameter belum diberi anotasi.

```text
fun item -> (item, item)
```

Kita buat $\alpha$ untuk parameter. Kedua posisi pasangan mengambil binding yang sama. Maka tipe fungsi:

```math
\alpha\to(\alpha\times\alpha)
```

Tanda kali menandakan tipe pasangan, bukan perkalian numerik. Tidak perlu menyimpulkan bahwa $\alpha$ adalah bilangan.

Nama yang sama bisa mengacu pada binding berbeda akibat shadowing. Untuk `fun x -> (fun x -> x)`, gunakan dua variabel tipe berbeda, misalnya $\alpha,\beta$. Tipe luarnya $\alpha\to(\beta\to\beta)$, bukan $\alpha\to\alpha$.

**Dasar pengetahuan.** Ini adalah objek sintaks dalam sistem tipe. Algoritme dapat mengganti simbol tipe dengan tipe lain; perubahan itu bukan perubahan nilai program ketika dieksekusi. Sumber: Krishnamurthi, PLAI v3.2.5 (2025), hlm. 146–149, khususnya Unique Variable Names; Cornell CS3110 Fall 2016, Type Inference.

## PLD06.02 — Kendala tipe

Kendala (*constraint*, dari Latin *constringere*, mengikat bersama) adalah persyaratan yang harus dipenuhi oleh solusi. Kita tidak menebak semua tipe sekaligus. Kita mengumpulkan persamaan dari aturan lokal.

Untuk aplikasi `f x`, bila tipe sementara fungsi $\tau_f$, argumen $\tau_x$, dan hasil $\rho$, aturannya menghasilkan:

```math
\tau_f=\tau_x\to\rho
```

Untuk `if c then t else e` dalam bahasa ini, kondisinya Bool dan kedua cabangnya memiliki tipe yang sama. Tipe hasil sama dengan tipe cabang.

Ambil contoh orisinal `fun g -> fun p -> if p then g 4 else 9`. Beri parameter $g:\alpha$ dan $p:\beta$. Tetapkan $\gamma$ sebagai hasil `g 4`.

1. Kondisi memberi $\beta=\mathrm{Bool}$.
2. Aplikasi memberi $\alpha=\mathrm{Int}\to\gamma$.
3. Cabang kedua bertipe Int, sehingga $\gamma=\mathrm{Int}$.
4. Hasil fungsi dalam bertipe $\mathrm{Bool}\to\mathrm{Int}$.

```math
(\mathrm{Int}\to\mathrm{Int})\to(\mathrm{Bool}\to\mathrm{Int})
```

Jika ekspresinya `fun p -> if p then p + 2 else 0`, kondisi mengharuskan Bool dan operasi tambah mengharuskan Int. Tidak terdapat tipe parameter yang memenuhi keduanya dalam model kita.

**Diagnosis.** Simpan lokasi sumber bersama setiap kendala. Ketika dua penggunaan bertentangan, tampilkan keduanya. Tanpa anotasi, inferensi tidak tahu penggunaan mana yang sesungguhnya dimaksudkan programmer.

Sumber: PLAI hlm. 147–150; Cornell CS3110 Fall 2016, Type Inference, bagian pembentukan kendala.

## PLD06.03 — Unifikasi dan occurs check

*Unification* berarti penyatuan; algoritme ini mencari substitusi agar dua ekspresi tipe menjadi identik. Substitusi adalah pemetaan variabel tipe ke tipe. Misalnya $S=\{\alpha\mapsto\mathrm{Bool}\}$.

Terapkan substitusi ke seluruh struktur, termasuk tipe di dalam panah. Untuk persamaan:

```math
\alpha\to\mathrm{Int}
=
\mathrm{Bool}\to\beta
```

Pisahkan kedua sisi berdasarkan konstruktor fungsi. Maka $\alpha=\mathrm{Bool}$ dan $\beta=\mathrm{Int}$.

Aturan kerja:

1. Hapus persamaan identik.
2. Jika salah satu sisi variabel, coba ikat ke sisi lainnya.
3. Jika kedua sisi memiliki konstruktor dan aritas yang sama, uraikan komponennya.
4. Jika konstruktor berbeda, tidak ada solusi.
5. Sebelum mengikat variabel, lakukan *occurs check*: pastikan variabel tidak muncul di dalam tipe penggantinya, setelah substitusi terdahulu diterapkan.

Contoh penolakan:

```math
\alpha=\alpha\to\mathrm{Int}
```

Andaikan kedua sisi pohon tipe berhingga sama. Sisi kanan memiliki setidaknya satu simpul panah tambahan dibanding sisi kiri. Ukuran keduanya tidak mungkin sama. Jadi tidak ada pohon tipe berhingga yang memuaskan persamaan tersebut.

Ini bukan larangan universal terhadap tipe rekursif yang didefinisikan secara eksplisit. Model kita memang tidak memasukkannya.

### Substitusi majemuk

Jika kendala menyatakan $\alpha=\beta$ dan $\beta=\mathrm{Int}$, terapkan ikatan kedua juga saat mencari tipe $\alpha$. Jawaban keduanya Int. Mengganti hanya satu langkah dapat meninggalkan simbol yang seharusnya sudah diketahui.

*Most general unifier* (MGU) adalah penyatu paling umum: setiap penyatu lain dapat diperoleh dengan komposisi MGU dan substitusi tambahan. Contoh $\alpha=\beta$ tidak mengharuskan salah satu menjadi Int. Mengikat keduanya ke Int memenuhi kendala, tetapi lebih spesifik daripada menyamakan kedua variabel.

**Dasar pengetahuan.** Kebenaran algoritme diperoleh dengan menunjukkan bahwa tiap transformasi menjaga himpunan solusi (dengan ikatan tercatat). Terminasi dapat ditunjukkan menggunakan ukuran leksikografis: jumlah variabel belum tereliminasi, lalu ukuran struktur kendala. Eliminasi mengurangi variabel; dekomposisi mengurangi struktur jika jumlah variabel tidak berkurang. Uji program bukan pengganti argumen tersebut.

Sumber: Cornell CS3110 Fall 2016, Type Inference, Solving constraints: Algorithm; Cornell CS4120 Spring 2022, Type Inference, bagian unification.

## PLD06.04 — Algoritme inferensi

*Inference* berasal dari Latin *inferre*, membawa kesimpulan dari premis. Tipe tidak diambil dari nama fungsi atau hasil contoh eksekusi. Ia diturunkan dari aturan bahasa.

Pada fragmen monomorfik, prosedurnya:

1. Baca AST dan buat simbol baru pada parameter yang belum beranotasi.
2. Cari tipe binding dari lingkungan.
3. Kumpulkan kendala menurut aturan konsep sebelumnya.
4. Selesaikan dengan unifikasi.
5. Terapkan substitusi akhir pada tipe hasil.

Contoh `fun h -> fun z -> h (h z)`.

- Parameter $h:\alpha$, $z:\beta$.
- Aplikasi dalam menghasilkan $\gamma$, sehingga $\alpha=\beta\to\gamma$.
- Aplikasi luar menghasilkan $\delta$, sehingga $\alpha=\gamma\to\delta$.
- Menyamakan kedua panah memberi $\beta=\gamma=\delta$.
- Maka hasil paling umum adalah $(\beta\to\beta)\to(\beta\to\beta)$.

Bila kita memilih $\beta=\mathrm{Int}$, kita memperoleh satu instans valid, tetapi bukan satu-satunya.

### Praktikum: inferensi monomorfik

Kode Python berikut adalah model orisinal. Tipe variabel berupa string yang dimulai dengan tanda tanya. Tipe fungsi berupa tuple dengan label "arrow". AST menggunakan tuple juga, tetapi kedua jenis struktur diproses oleh fungsi berbeda.

Algoritme menangani literal, variabel, lambda, aplikasi, pasangan dan kondisi. Ia belum menangani let-polymorphism, anotasi, overload, atau tipe rekursif. Setiap objek Infer baru menyimpan substitusi dan nomor variabel untuk satu pemeriksaan.

<!-- python-test: pld06-unify-infer -->
```python
class Infer:
    def __init__(self):
        self.n = 0
        self.s = {}

    def fresh(self):
        self.n += 1
        return "?" + str(self.n)

    @staticmethod
    def var(t):
        return isinstance(t, str) and t.startswith("?")

    def norm(self, t):
        if self.var(t) and t in self.s:
            return self.norm(self.s[t])
        if isinstance(t, tuple):
            return (t[0], *(self.norm(x) for x in t[1:]))
        return t

    def occurs(self, a, t):
        t = self.norm(t)
        return a == t or (isinstance(t, tuple) and
                          any(self.occurs(a, x) for x in t[1:]))

    def unify(self, a, b):
        a, b = self.norm(a), self.norm(b)
        if a == b:
            return
        if self.var(a):
            if self.occurs(a, b):
                raise TypeError("occurs check")
            self.s[a] = b
        elif self.var(b):
            self.unify(b, a)
        elif (isinstance(a, tuple) and isinstance(b, tuple)
              and a[0] == b[0] and len(a) == len(b)):
            for x, y in zip(a[1:], b[1:]):
                self.unify(x, y)
        else:
            raise TypeError("incompatible types")

    def infer(self, e, env):
        tag = e[0]
        if tag == "int":
            return "Int"
        if tag == "bool":
            return "Bool"
        if tag == "name":
            return env[e[1]]
        if tag == "lambda":
            a = self.fresh()
            b = self.infer(e[2], {**env, e[1]: a})
            return ("arrow", a, b)
        if tag == "call":
            f = self.infer(e[1], env)
            a = self.infer(e[2], env)
            b = self.fresh()
            self.unify(f, ("arrow", a, b))
            return b
        if tag == "pair":
            return ("pair", self.infer(e[1], env), self.infer(e[2], env))
        if tag == "if":
            self.unify(self.infer(e[1], env), "Bool")
            a, b = self.infer(e[2], env), self.infer(e[3], env)
            self.unify(a, b)
            return a
        raise ValueError(tag)

    def check(self, e):
        return self.norm(self.infer(e, {}))

n = lambda x: ("name", x)
call = lambda f, x: ("call", f, x)
lam = lambda x, b: ("lambda", x, b)
i = Infer()
t = i.check(lam("g", lam("p", ("if", n("p"),
                                call(n("g"), ("int", 4)), ("int", 9)))))
assert t == ("arrow", ("arrow", "Int", "Int"), ("arrow", "Bool", "Int"))
t = Infer().check(lam("x", lam("x", n("x"))))
assert t[2][1] == t[2][2] and t[1] != t[2][1]
for invalid in (lam("x", call(n("x"), n("x"))),
                ("if", ("int", 1), ("bool", True), ("bool", False)),
                ("if", ("bool", True), ("bool", True), ("int", 0))):
    try:
        Infer().check(invalid)
    except TypeError:
        pass
    else:
        raise AssertionError("invalid accepted")
i = Infer()
a, b = i.fresh(), i.fresh()
i.unify(a, b)
i.unify(b, "Int")
assert i.norm(a) == i.norm(b) == "Int"
```

Pengujian ini mengecek hasil struktural, shadowing, substitusi transitif, penolakan siklus, serta kondisi dan cabang yang salah. Ia tidak membuktikan kelengkapan model seluruh bahasa. Dalam pemeriksa produksi, kesalahan perlu lokasi sumber, dan state inferensi parsial harus dibuang atau di-rollback jika ingin meneruskan setelah kegagalan.

Sumber: Cornell CS3110 Fall 2016, Type Inference; PLAI hlm. 146–150 (edisi ini merujuk pembaca ke edisi sebelumnya untuk rincian algoritme Hindley–Milner; kode di atas bukan salinan implementasi buku).


## Latihan bertahap

**L1.** Apakah α mewakili nilai 4?

**L2.** Tipe sementara parameter asing?

**L3.** Dua penggunaan satu binding monomorfik memiliki tipe bagaimana?

**L4.** Tipe `fun a -> a`?

**L5.** Tipe `fun a -> fun b -> b`?

**L6.** Tipe `fun a -> (a, a)`?

**L7.** Tipe `fun a -> fun a -> a`?

**L8.** Apakah mengganti nama α menjadi β yang masih segar mengubah makna?

**L9.** Tipe `fun a -> 5`?

**L10.** Tipe `fun a -> true`?

**L11.** Aplikasi dengan f:α, argumen Bool dan hasil β?

**L12.** Aplikasi f bertipe Int → Bool pada argumen α?

**L13.** Kondisi bertipe α harus bagaimana?

**L14.** Cabang bertipe β dan Int?

**L15.** Cabang Bool dan Int pada model ini?

**L16.** Tipe `fun p -> if p then 6 else 8`?

**L17.** Tipe `fun p -> if p then true else p`?

**L18.** Tipe `fun h -> h false`?

**L19.** Tipe `fun k -> k 7`?

**L20.** Tipe `fun p -> if p then p else 3`?

**L21.** Satukan α=Int.

**L22.** Satukan α=β, β=Bool.

**L23.** Satukan α → Int = Bool → β.

**L24.** Satukan α → β = Int → Bool.

**L25.** Satukan α × Bool = Int × β.

**L26.** Satukan Int → Int dan Int × Int.

**L27.** Satukan α=α.

**L28.** Satukan α=α × Int.

**L29.** Satukan α=β dan β=α → Bool.

**L30.** Apakah α=β paling umum diselesaikan dengan keduanya Bool?

**L31.** Tipe `fun f -> f 2`?

**L32.** Tipe `fun f -> fun x -> f x`?

**L33.** Tipe `fun x -> x x`?

**L34.** Tipe `fun f -> (f 3, f 5)`?

**L35.** Tipe `fun f -> (f 3, f false)`?

**L36.** Tipe `fun a -> fun b -> (b,a)`?

**L37.** Tipe `fun h -> if h 1 then 4 else 9`?

**L38.** Tipe `fun x -> if true then x else x`?

**L39.** Apakah pemeriksaan lima contoh membuktikan kelengkapan inferensi?

**L40.** Mengapa lokasi sumber kendala perlu disimpan?

## Evaluasi mandiri

**E1.** Turunkan tipe `fun f -> fun q -> if q then f 8 else f 9`.

**E2.** Turunkan tipe `fun f -> fun x -> f (f (f x))`.

**E3.** Satukan (α × β) → γ = (Int × Bool) → (β × α).

**E4.** Tentukan jika α=β→Int, β=α memiliki solusi berhingga.

**E5.** Buktikan mengapa Int=Bool tak dapat disatukan.

**E6.** Tipe `fun a -> (fun a -> a, a)`?

**E7.** Apakah penyatu α↦Int, β↦Int untuk α=β merupakan MGU? Beri penyatu lain.

**E8.** Mengapa inferensi `fun f -> (f true, f 1)` gagal meski ada bahasa berpolimorfisme lebih lanjut?

**E9.** Nyatakan batas terminasi occurs check.

**E10.** Jika inferensi gagal setelah sebuah ikatan disimpan, bolehkah objek yang sama dipakai untuk ekspresi independen?

## Solusi latihan

**L1.** Tidak; ia menyatakan tipe yang belum dipilih.

**L2.** Buat satu variabel tipe baru per binding.

**L3.** Sama, karena keduanya membaca tipe dari lingkungan.

**L4.** α → α.

**L5.** α → (β → β).

**L6.** α → (α × α).

**L7.** α → (β → β), karena binding dalam membayangi luar.

**L8.** Tidak, jika konsisten dan tanpa capture.

**L9.** α → Int.

**L10.** α → Bool.

**L11.** α = Bool → β.

**L12.** α = Int; hasil Bool.

**L13.** α = Bool.

**L14.** β = Int.

**L15.** Ditolak; aturan memerlukan tipe sama.

**L16.** Bool → Int.

**L17.** Bool → Bool.

**L18.** (Bool → α) → α.

**L19.** (Int → α) → α.

**L20.** Ditolak; p Bool, tetapi cabang harus Int.

**L21.** Ikat α ke Int.

**L22.** Kedua variabel akhirnya Bool.

**L23.** α=Bool; β=Int.

**L24.** α=Int; β=Bool.

**L25.** α=Int; β=Bool.

**L26.** Gagal; konstruktor berbeda.

**L27.** Sederhanakan tanpa ikatan.

**L28.** Tolak melalui occurs check.

**L29.** Setelah normalisasi timbul β=β → Bool; gagal.

**L30.** Tidak; α↦β saja sudah menyatukan, tanpa memaksa tipe konkret.

**L31.** (Int → α) → α.

**L32.** (α → β) → (α → β).

**L33.** Gagal; α = α → β.

**L34.** (Int → α) → (α × α).

**L35.** Gagal pada binding monomorfik: argumen harus Int dan Bool.

**L36.** α → (β → (β × α)).

**L37.** (Int → Bool) → Int.

**L38.** α → α.

**L39.** Tidak. Perlu bukti kesesuaian algoritme dan aturan.

**L40.** Agar konflik dapat dilacak ke penggunaan yang memaksakan persamaan bertentangan.

## Solusi evaluasi

**E1.** q Bool; kedua aplikasi memaksa f:Int→α, hasil sama. Tipe (Int→α)→(Bool→α).

**E2.** Tiga aplikasi satu f: α→β, β→γ, γ→δ; α=β=γ=δ. Hasil (α→α)→(α→α).

**E3.** α=Int, β=Bool, γ=Bool×Int.

**E4.** Substitusi kedua memberi β=β→Int. Occurs check menolak.

**E5.** Substitusi hanya mengganti variabel; kedua konstanta tipe tidak berubah.

**E6.** α→((β→β)×α), dua binding berbeda.

**E7.** Bukan. α↦Bool, β↦Bool tidak dapat diperoleh melalui substitusi tambahan pada konstanta Int.

**E8.** Parameter model monomorfik; domain f harus Bool dan Int. Bahasa lain mungkin mendukung tipe argumen polimorfik eksplisit.

**E9.** Pemeriksaan berjalan pada pohon berhingga yang sudah dinormalisasi terhadap substitusi asiklik; tipe rekursif eksplisit memerlukan model lain.

**E10.** Tidak tanpa reset atau rollback; state parsial bisa memengaruhi inferensi berikutnya.

