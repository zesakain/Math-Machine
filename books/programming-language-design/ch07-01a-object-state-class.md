# Bab 7.1 A — Objek, receiver, keadaan dan kelas

Setelah belajar tipe, kita akan membangun satu cara mengorganisasikan data serta operasi. Objek bukan sekadar sintaks titik, dan kelas bukan satu-satunya cara untuk memperoleh objek.

## PLD07.01 — Record dan identitas objek

Record adalah kumpulan pasangan label dengan nilai. Pada model record immutable, dua record yang berisi nilai sama dapat dianggap sama secara struktural. Namun objek yang memiliki identitas dan keadaan mutable dapat dibedakan walau semua field saat ini sama.

Istilah *identity* berasal dari Latin *idem*, sama. Identitas objek berarti hubungan bahwa dua referensi merujuk pada objek yang sama, bukan sekadar bahwa isinya sekarang identik.

Bayangkan dua pengukur temperatur dengan nilai awal 20. Pengukur A dan B mungkin punya keadaan identik tetapi merupakan dua objek. Jika A diperbarui ke 25, B tidak harus berubah. Sebaliknya, nama C yang merujuk A adalah alias A; pembaruan lewat C akan tampak lewat A.

Di model heap, misalkan referensi $a$ dan $c$ berisi alamat abstrak $\ell_1$, sedangkan $b$ berisi $\ell_2$.

```math
H(\ell_1)=\{temp:20\},\quad H(\ell_2)=\{temp:20\}
```

Setelah data pada $\ell_1$ berubah menjadi 25, pembacaan a dan c menghasilkan 25, b tetap 20.

Alamat abstrak bukan janji tentang alamat fisik; garbage collector boleh memindahkan representasi selama identitas yang dapat diamati tetap dipertahankan. Tidak semua bahasa mendefinisikan identitas untuk seluruh nilai, misalnya immutable value types dapat memiliki aturan tersendiri.

**Dasar pengetahuan.** Kesamaan struktural, kesamaan referensi dan kesamaan observasional adalah tiga konsep berbeda. Desain bahasa menentukan operasi mana yang tersedia dan bagaimana hasilnya.

## PLD07.02 — Metode dan receiver

*Method* berasal dari Yunani *methodos*, jalan penyelidikan atau cara. Metode adalah operasi yang dikaitkan dengan objek atau tipe. *Receiver* adalah objek penerima pemanggilan.

Dalam model sederhana, `g.adjust(3)` dapat dipahami sebagai pencarian metode adjust lalu aplikasi fungsi tersebut terhadap g dan angka 3. Kita tidak mengganti urutan evaluasi asli secara sembarangan: receiver dievaluasi satu kali, argumen dievaluasi sesuai aturan bahasa.

Receiver dapat ditulis sebagai parameter self eksplisit pada representasi internal. Bahasa permukaan bisa menyediakan `this` atau `self`. Metode yang diambil lalu disimpan dapat menjadi *bound method*, sebuah fungsi yang mengingat receiver. Contoh dalam model kita:

```text
f = g.adjust
f(3)
```

Ini memiliki perilaku yang sama seperti memanggil adjust pada g, selama lookup dan binding mengikuti kontrak model tersebut. Jangan menggeneralisasikannya ke semua bahasa; ada aturan binding berbeda, terutama pada objek berbasis prototype.

Jika metode memanggil receiver untuk metode lain, pemanggilan kedua harus tetap mengikuti aturan dispatch. Menyimpan method implementations dalam satu tabel dan memberi receiver sebagai argumen memperbolehkan banyak instance menggunakan kode yang sama.

## PLD07.03 — Enkapsulasi dan invariant

*Encapsulation* berasal dari *capsula*, kotak kecil dalam Latin. Kita membuat batas agar pengguna objek tidak perlu memanipulasi seluruh representasi internal. *Invariant* berarti sifat yang tetap benar sepanjang titik observasi yang ditentukan.

Misalkan objek penakar menyimpan isi $n$ dan kapasitas $k$, keduanya bilangan bulat nonnegatif.

```math
0\le n\le k
```

Konstruktor harus memastikan keadaan awal sah. Operasi tambah dengan jumlah d hanya sukses jika $d\ge0$ dan $n+d\le k$. Jika tidak sukses, keadaan tidak berubah.

Bukti operasi:

1. Asumsikan invariant benar sebelum panggilan.
2. Bila operasi ditolak, n tetap; invariant tetap benar.
3. Bila diterima, syarat memberi batas atas.
4. Karena n dan d nonnegatif, keadaan baru juga nonnegatif.

Dengan induksi atas jumlah panggilan, setiap rangkaian yang hanya memakai operasi sah menjaga invariant, selama tidak ada alias eksternal yang mengubah representasi dan tidak ada interleaving tak terdefinisi.

Privasi nama saja tidak cukup. Misalkan objek mengembalikan referensi langsung ke list internal. Pemakai dapat mengubah list lewat alias tanpa memanggil metode. Solusi bisa berupa pengembalian salinan, view yang benar-benar read-only, atau aturan ownership.

Tidak setiap kata kunci private memberikan jaminan keamanan keras. Refleksi, debug API, FFI atau kode host bisa memiliki kewenangan lain. Enkapsulasi pada model ini bertujuan melindungi kontrak desain.

## PLD07.04 — Kelas dan instance

*Class* berakar pada Latin *classis*, golongan. Kelas mengelompokkan struktur dan operasi umum untuk instance. *Instance* adalah kejadian konkret dari kelas dalam sistem objek berbasis kelas.

Konstruktor membuat atau menginisialisasi keadaan instance. Anggota instance terkait tiap objek; anggota static berkaitan kelas atau definisi bersama. Memanggil konstruktor dua kali dapat menghasilkan dua lokasi independen, meskipun kode metode berasal dari tabel bersama.

Objek dapat dibuat tanpa kelas eksplisit, misalnya dengan closure yang mengingat data lokal. Prototype dapat mendelegasikan lookup ke objek lain. Kelas merupakan salah satu pilihan desain, bukan definisi universal OOP.

### Praktikum: model objek penakar

Kode berikut mengenkapsulasi keadaan lewat closure. Factory menghasilkan setiap instance, sementara pencacah instances disimpan di lingkungan factory bersama. Fungsi dispatch menerima nama metode dan mengembalikan callable yang memegang state.

<!-- python-test: pld07-objects-encapsulation -->
```python
def factory():
    created = 0
    def create(capacity, initial=0):
        nonlocal created
        if not (0 <= initial <= capacity):
            raise ValueError("invalid initial state")
        created += 1
        amount = initial
        def status():
            return (amount, capacity)
        def fill(delta):
            nonlocal amount
            if delta < 0 or amount + delta > capacity:
                return False
            amount += delta
            return True
        def draw(delta):
            nonlocal amount
            if delta < 0 or delta > amount:
                return False
            amount -= delta
            return True
        def dispatch(name):
            return {"status": status, "fill": fill, "draw": draw}[name]
        return dispatch
    return create, lambda: created

new, count = factory()
a = new(9, 4)
b = new(9, 4)
c = a
assert a is c and a is not b
assert a("status")() == b("status")() == (4, 9)
f = a("fill")
assert f(5)
assert c("status")() == (9, 9)
assert b("status")() == (4, 9)
assert not f(1) and not a("draw")(-1)
assert a("status")() == (9, 9)
assert a("draw")(9) and a("status")() == (0, 9)
try:
    new(2, 3)
except ValueError:
    pass
else:
    raise AssertionError("bad initial state")
assert count() == 2
for cap in range(8):
    for start in range(cap + 1):
        for delta in range(-2, cap + 3):
            t = new(cap, start)
            ok = t("fill")(delta)
            expected = 0 <= delta <= cap - start
            assert ok == expected
            assert t("status")() == (start + delta if expected else start, cap)
            t = new(cap, start)
            ok = t("draw")(delta)
            expected = 0 <= delta <= start
            assert ok == expected
            assert t("status")() == (start - delta if expected else start, cap)
```

Tipe parameter domain latihan adalah bilangan bulat; model belum memeriksa tipe host Python di batas API. Closure membatasi API biasa, bukan mekanisme keamanan terhadap introspeksi Python. Kode murni serial, tidak mengklaim keamanan concurrency.

**Pelacakan:** a dan b awal (4, 9); setelah f(5), a dan c menjadi (9, 9) tetapi b tetap (4, 9); dua operasi invalid tidak mengubah keadaan. Kunci expected pada loop diturunkan dari interval perubahan yang valid, bukan dari nilai hasil operasi.

Sumber: K45 Krishnamurthi, PLAI v3.2.5, hlm. 85–94 (object pattern, constructor, state, private dan static members, self-reference); K44 Nystrom, *Crafting Interpreters*, Ch12 Classes, OOP and Classes, Creating Instances, Properties on Instances, Methods on Classes, This, Constructors and Initializers, sumber penulis https://github.com/munificent/craftinginterpreters/blob/master/book/classes.md. Implementasi di atas orisinal dan bukan Lox.


## Latihan bertahap

**L1.** Apa itu record?

**L2.** Dua record berisi sama selalu objek sama?

**L3.** a dan b merujuk objek berbeda dengan temperatur sama. Ubah a; b?

**L4.** c=a; ubah c. Apa yang a amati?

**L5.** Apa alamat abstrak?

**L6.** GC memindahkan objek; apakah identitas semantik harus berubah?

**L7.** Apa bedanya equality struktural dan referensi?

**L8.** Apa yang dimaksud object identity?

**L9.** Apakah semua nilai immutable memiliki identitas teramati?

**L10.** Jika list dibagi dua variabel, salinan variabel adalah salinan list?

**L11.** Apa receiver pada `sensor.read()`?

**L12.** Apa method pada `sensor.read()`?

**L13.** Mengapa desugaring perlu mengevaluasi receiver sekali?

**L14.** Bound method menyimpan apa?

**L15.** Bila `f=a.fill`, lalu f(2), objek mana berubah di model?

**L16.** Apa fungsi self dalam representasi method?

**L17.** Apakah semua bahasa mengikat metode ketika akses field?

**L18.** Apa perbedaan kode metode dan keadaan instance?

**L19.** Metode memanggil metode lain pada self; apa yang perlu dijaga?

**L20.** Apakah pemanggilan method otomatis menjamin validasi argumen?

**L21.** Invariant penakar?

**L22.** Kapasitas 9, isi 4, fill(5)?

**L23.** Kapasitas 9, isi 4, fill(6)?

**L24.** Isi 4, draw(4)?

**L25.** Isi 4, draw(5)?

**L26.** Isi 4, fill(-2)?

**L27.** Kapasitas 0, isi 0, fill(0)?

**L28.** Kapasitas 2, initial=3?

**L29.** Apa masalah mengembalikan mutable list internal?

**L30.** Apakah private menjamin tidak ada alias?

**L31.** Mengapa bukti invariant menggunakan induksi?

**L32.** Apakah bukti serial otomatis berlaku pada thread paralel?

**L33.** Apa kelas?

**L34.** Apa instance?

**L35.** Apa tujuan konstruktor?

**L36.** Anggota static vs instance?

**L37.** Factory berhasil membuat a dan b. Count?

**L38.** Setelah pemanggilan konstruktor gagal, count di model?

**L39.** Apakah closure dapat membuat objek tanpa keyword class?

**L40.** Apakah kode di bab adalah implementasi Lox?

## Evaluasi mandiri

**E1.** Jelaskan trace a=new(7,2), b=new(7,2), c=a, c.fill(5), b.draw(1).

**E2.** Buktikan draw(d) menjaga invariant.

**E3.** Jika penakar mengembalikan list [n,k] internal yang mutable, buat pelanggaran.

**E4.** Mengapa return tuple status lebih aman dalam contoh?

**E5.** Desugar `make().adjust(2)` tanpa menggandakan make.

**E6.** Kapan dua method implementations dapat memakai state berbeda walau kodenya sama?

**E7.** Kapasitas 5 isi 3. Urutan draw(1), fill(4), fill(3), draw(5).

**E8.** Apa asumsi bukti invariant selain kondisi d?

**E9.** Mengapa count ditempatkan di luar create?

**E10.** Dua nama class berbeda tetapi metode dan field sama, apakah pasti interchangeable?

## Solusi latihan

**L1.** Pemetaan label ke nilai.

**L2.** Tidak, kesamaan isi bukan identitas.

**L3.** Tidak berubah jika keadaan independen.

**L4.** Keadaan objek yang sama ikut terlihat berubah.

**L5.** Identitas lokasi dalam model, tidak harus alamat fisik.

**L6.** Tidak; implementasi menjaga referensi yang dapat diamati.

**L7.** Yang pertama membandingkan isi menurut aturan, yang kedua objek yang dirujuk.

**L8.** Hubungan bahwa dua referensi merujuk objek yang sama.

**L9.** Tidak; bergantung desain bahasa.

**L10.** Tidak jika assignment menyalin referensi.

**L11.** sensor.

**L12.** read.

**L13.** Mengulang evaluasi dapat menggandakan efek atau memperoleh objek lain.

**L14.** Receiver bersama metode yang akan dipanggil.

**L15.** a.

**L16.** Menyediakan referensi ke receiver yang benar.

**L17.** Tidak; semantik tiap bahasa berbeda.

**L18.** Kode dapat dibagi bersama, state spesifik instance.

**L19.** Receiver tetap sama; lookup mengikuti aturan dispatch.

**L20.** Tidak; periksa kontrak implementasi.

**L21.** 0 ≤ isi ≤ kapasitas.

**L22.** Sukses, isi 9.

**L23.** Ditolak, isi tetap 4.

**L24.** Sukses, isi 0.

**L25.** Ditolak, isi tetap 4.

**L26.** Ditolak; delta harus nonnegatif.

**L27.** Sukses, isi 0.

**L28.** Konstruktor menolak.

**L29.** Alias luar dapat mengubah state tanpa validasi.

**L30.** Tidak.

**L31.** Konstruktor membentuk basis dan setiap operasi valid menjaga invariant.

**L32.** Tidak, interleaving dapat merusak pemeriksaan.

**L33.** Pengelompokan deskripsi dan operasi instance pada model berbasis kelas.

**L34.** Objek konkret yang dibuat dari kelas.

**L35.** Menginisialisasi keadaan sah atau membentuk objek baru menurut semantik.

**L36.** Static milik definisi bersama, instance terkait objek.

**L37.** 2.

**L38.** Tidak bertambah.

**L39.** Ya, closure dapat menyimpan state dan menyediakan operasi.

**L40.** Tidak; model Python orisinal.

## Solusi evaluasi

**E1.** a dan c isi 7; b isi 1; kapasitas ketiganya 7.

**E2.** Jika sukses 0≤d≤n, maka 0≤n-d≤n≤k. Jika ditolak n tetap.

**E3.** Pemakai menetapkan n=k+1 melalui alias; invariant gagal tanpa memanggil API.

**E4.** Tuple baru immutable berisi int; perubahan tidak dapat menulis ulang state penakar.

**E5.** Simpan hasil make() sekali sebagai r, cari dan bind adjust pada r, lalu panggil dengan 2.

**E6.** Saat receiver berbeda atau closure menangkap lokasi berbeda.

**E7.** 2; fill4 ditolak karena 6>5, tetap2; fill3 sukses5; draw5 sukses0.

**E8.** State awal sah, tidak ada modifikasi eksternal/alias dan operasi serial.

**E9.** Agar semua instance satu factory memperbarui satu state bersama.

**E10.** Tidak; nominal typing, kontrak perilaku dan invariant mungkin berbeda.

