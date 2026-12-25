# Bab 7.1 B — Pewarisan, dispatch dan substitusi perilaku

Saat beberapa tipe objek memiliki operasi serupa, kita ingin menggunakan kembali fungsi atau kontraknya. Pewarisan, delegasi dan komposisi menawarkan cara berbeda untuk melakukan hal ini. Kesamaan nama metode belum cukup untuk membuktikan bahwa objek dapat saling menggantikan.

## PLD07.05 — Delegasi dan pewarisan

*Delegation* dari Latin *delegare*, menugaskan kepada pihak lain. Delegasi berarti objek menyerahkan sebagian pekerjaan atau pencarian anggota kepada entitas lain. Pewarisan (*inheritance*) memakai definisi induk sebagai sumber anggota yang dapat digunakan oleh definisi turunan.

Dalam model kelas tunggal, lookup metode dimulai dari kelas receiver dan naik melalui superclass hingga nama ditemukan. Kelas turunan dapat mempunyai metode baru atau menggantikan metode dengan nama yang sama (*override*).

Model prototipe dapat mencari anggota pada objek induk langsung. Jika dua objek memakai prototype mutable yang sama, perubahan pada prototype dapat teramati pada keduanya. Pada model kelas, implementasi metode dapat dibagi, tetapi data instance biasanya dibentuk secara independen oleh konstruktor.

### Receiver asli atau objek delegate?

Bedakan dua cara meneruskan pesan:

- Forwarding: panggil metode pada objek target dan gunakan target sebagai receiver.
- Delegasi dengan receiver asli: cari implementasi lewat target tetapi pertahankan receiver asal.

Pilihan ini dapat memengaruhi metode yang memanggil self. Contoh metode induk `report()` memanggil self.label(). Jika receiver turunan membentuk label baru, report harus menggunakan label turunan ketika semantik menghendaki *open recursion*, yaitu rekursi yang dapat dijangkau oleh override. Jika forwarding ke objek induk terpisah, hasil bisa menjadi label induk.

### Multiple inheritance

Jika A mewarisi B dan C, sedangkan B dan C sama-sama mewarisi D, terbentuk diamond. Bahasa mesti menentukan apakah keadaan D satu atau terpisah dan urutan pencarian anggota. Tanpa aturan itu, nama metode yang sama mungkin ambigu.

Mixin dapat dimodelkan sebagai transformasi kelas yang dapat diterapkan pada beberapa kelas dasar. Trait merupakan cara menggabungkan potongan perilaku; desain trait perlu aturan resolusi konflik. Detail keduanya berbeda antarbahasa.

Sumber: PLAI v3.2.5 hlm. 97–107, Extending Classes, Extending Prototypes, Multiple Inheritance, Class Extensions. Model desugaring buku memisahkan objek parent dan child; jangan menyimpulkan bahwa Java mengalokasikan objek induk terpisah untuk setiap new. JLS SE21 §12.5 menjelaskan satu instance dengan ruang untuk field deklarasi kelas dan superclass, termasuk field tersembunyi; §15.11.1 menjelaskan akses field statis menurut tipe ekspresi.

## PLD07.06 — Dynamic dispatch

*Dispatch* adalah pengiriman atau pemilihan penangan. Dynamic dispatch memilih implementasi pada runtime berdasarkan receiver (dan pada multiple dispatch, berdasarkan kombinasi argumen menurut aturan bahasa).

Model kita memakai single dispatch, satu superclass, metode bernama unik dalam tiap kelas, tanpa overloading. Pencarian untuk `shape.area()` berawal dari kelas runtime shape. Jika kelas Square mendefinisikan area, implementasi itu menang. Jika tidak, naik ke induk. Bila tidak ditemukan, laporkan kesalahan.

Jangan campuradukkan dengan overload resolution. Bahasa seperti Java dapat memilih tanda tangan metode saat compile time dan kemudian memilih override instance pada runtime. Field yang disembunyikan bukan override metode. Pada Java SE21, tipe statis ekspresi menentukan field mana yang diakses, bukan kelas runtime referensi (JLS §15.11.1).

### Super dan konteks leksikal

Pada model kita, A mendefinisikan label menjadi "A"; B merupakan subclass A dan mendefinisikannya menjadi "B". B mempunyai report yang meminta metode label mulai dari superclass B. C adalah subclass B.

Ketika C.report() dipanggil, report berasal dari B. Receiver tetap objek C. Tetapi pencarian label untuk super dimulai dari induk B, yakni A, bukan induk C. Jadi hasil "A".

Jika report biasa memanggil self.label(), pencarian dimulai dari kelas C dan dapat menemukan override C atau B. Semantik super dan self tidak identik.

Sumber K44 Nystrom, *Crafting Interpreters*, Ch13 Inheritance, Inheriting Methods, Calling Superclass Methods (Semantics), Invalid uses of super, sumber penulis https://github.com/munificent/craftinginterpreters/blob/master/book/inheritance.md; PLAI hlm. 94–96 dan 103–104; JLS SE21 §15.12.1 dan §15.12.4.4. Lox mendeteksi super yang digunakan di luar kelas turunan dan superclass tidak valid sesuai aturannya. Kelas kita berbeda; hanya konsep pencarian yang dimodelkan.

## PLD07.07 — Antarmuka

*Interface* berakar dari gagasan permukaan antara dua entitas. Antarmuka mendefinisikan operasi yang dapat diandalkan oleh pemakai, tanpa harus mengenal representasi atau kelas pembuatnya.

Misalnya kontrak sebuah sumber daya hanya menuntut dua operasi:

```text
available() -> Int
consume(Int) -> Bool
```

Kelas Reservoir dengan kapasitas air dan kelas EnergyBank dengan isi energi dapat mengimplementasikan kontrak yang sama. Pemakai cukup meminta available dan consume; tidak perlu tahu penyimpanan aktual.

Dalam sistem nominal, hubungan implementasi dapat dinyatakan melalui deklarasi interface. Dalam sistem struktural, pemeriksa dapat membandingkan anggota yang diperlukan. Duck typing dinamis biasanya mencoba operasi pada runtime; jangan menyamakannya begitu saja dengan bukti static structural typing.

Tanda tangan menerangkan tipe argumen dan hasil. Antarmuka semantik yang lebih kuat juga perlu:

- Precondition, syarat pemanggilan sah.
- Postcondition, sifat hasil dan perubahan keadaan.
- Invariant, keadaan yang wajib tetap sah.
- Efek dan kegagalan yang bisa diamati.

Semua ini membentuk contract. Tipe tertentu bisa mengekspresikan sebagian kontrak; pemeriksa biasa belum tentu membuktikan keseluruhannya.

## PLD07.08 — Komposisi dan substitusi perilaku

*Composition* berasal dari Latin *componere*, menyusun bersama. Komposisi menyimpan komponen dan memakai operasinya, tanpa harus mengklaim bahwa objek luar adalah subtipe komponen.

Sebuah pemindai dokumen bisa berisi encoder dan penyimpanan. Mengganti encoder tidak membutuhkan hirarki pemindai untuk setiap format. Sebaliknya, pewarisan dapat sesuai jika objek turunan memang harus memenuhi kontrak kelas dasar dan berbagi perilaku dengan perluasan yang disengaja.

*Behavioral substitutability* berkaitan dengan prinsip substitusi Liskov: pengganti harus mempertahankan jaminan yang diandalkan klien. Jangan menyempitkan precondition dan jangan melemahkan postcondition dasar; jaga invariant serta aturan efek yang relevan.

Misalkan antarmuka consume(n) menerima semua n nonnegatif. Jika n tidak melebihi isi, ia sukses dan mengurangi isi sebesar n. Bila n terlalu besar, ia menolak tanpa mutasi.

Kelas BrokenBank memiliki metode sama tetapi hanya sukses ketika n genap. Klien yang meminta n=1 saat isi cukup akan gagal walau kontrak mewajibkan sukses. Tanda tangan cocok, perilaku tidak.

Kelas lain selalu sukses tetapi mengurangi isi dua kali n. Ini melanggar postcondition. Kompatibilitas tipe tidak cukup untuk keduanya.

Bila implementasi secara internal memakai satuan berbeda, misalnya menyimpan unit dua kali skala publik, ia tetap dapat memenuhi kontrak selama hasil dan perubahan yang diamati konsisten. Substitusi perilaku tidak mewajibkan representasi internal sama.

### Praktikum: model dispatch dan kontrak

Fixture memakai tabel metode dan rantai kelas sederhana. Setiap pencarian mengembalikan kelas pemilik serta metode. Untuk super, pemilik leksikal metode menentukan titik awal lookup; receiver tidak diganti.

<!-- python-test: pld07-dispatch-contract -->
```python
class Klass:
    def __init__(self, methods, parent=None):
        self.methods = dict(methods)
        self.parent = parent

def lookup(cls, name):
    visited = set()
    while cls is not None:
        if cls in visited:
            raise ValueError("cyclic superclass")
        visited.add(cls)
        if name in cls.methods:
            return cls, cls.methods[name]
        cls = cls.parent
    raise AttributeError(name)

class Obj:
    def __init__(self, cls, amount):
        self.cls, self.amount = cls, amount

def invoke(obj, name, *args, start=None):
    owner, method = lookup(obj.cls if start is None else start, name)
    return method(obj, owner, *args)

def super_invoke(obj, lexical_owner, name, *args):
    if lexical_owner.parent is None:
        raise AttributeError("no superclass")
    return invoke(obj, name, *args, start=lexical_owner.parent)

def consume(obj, owner, n):
    if n < 0 or n > obj.amount:
        return False
    obj.amount -= n
    return True

base = Klass({
    "label": lambda o, k: "base",
    "available": lambda o, k: o.amount,
    "consume": consume,
})
mid = Klass({
    "label": lambda o, k: "middle",
    "parent_label": lambda o, k: super_invoke(o, k, "label"),
    "self_label": lambda o, k: invoke(o, "label"),
}, base)
leaf = Klass({"label": lambda o, k: "leaf"}, mid)
o = Obj(leaf, 7)
assert invoke(o, "label") == "leaf"
assert invoke(o, "parent_label") == "base"
assert invoke(o, "self_label") == "leaf"
assert invoke(o, "consume", 3) and o.amount == 4
assert not invoke(o, "consume", 5) and o.amount == 4
def bad_consume(o, k, n):
    if n % 2:
        return False
    return consume(o, k, n)
bad = Klass({"consume": bad_consume}, base)

def contract(cls):
    for initial in range(8):
        for n in range(10):
            o = Obj(cls, initial)
            answer = invoke(o, "consume", n)
            expect = n <= initial
            if answer != expect:
                return False
            if invoke(o, "available") != (initial-n if expect else initial):
                return False
    return True
assert contract(base) and contract(leaf)
assert not contract(bad)
try:
    invoke(o, "unknown")
except AttributeError:
    pass
else:
    raise AssertionError("unknown accepted")
root = Klass({})
root.parent = root
try:
    lookup(root, "unknown")
except ValueError:
    pass
else:
    raise AssertionError("cycle accepted")
```

Pengujian kontrak membandingkan hasil dan keadaan 80 kombinasi untuk tiap kelas sah. Kelas bad harus ditolak oleh oracle. Pada kasus isi 1, n=1, kontrak menuntut True dan isi 0, tetapi bad mengembalikan False.

Ini bukan pemeriksa tipe lengkap atau perlindungan terhadap modifikasi internal Python. Konstruksi class graph semestinya menolak siklus sejak deklarasi; fixture mendeteksinya saat traversal bila nama belum ditemukan. Tidak ada multiple dispatch, akses field, overloading atau resolusi default interface.

**Dasar pengetahuan.** Pengujian memberikan bukti contoh konkret; kontrak formal menuntut semua input dan riwayat yang relevan. Model mutasi serial ini tidak membuktikan thread safety, waktu operasi atau liveness. Sumber: K45 PLAI pp. 98–107; K46 Software Foundations PLF Sub, Concepts / Safe substitution principle, aturan subtyping struktural; K44 Crafting Interpreters Ch13. Pembatasan semantik kontrak adalah perluasan pedagogis orisinal dari prinsip, bukan klaim Lox memiliki interface statis.


## Latihan bertahap

**L1.** Apa delegasi?

**L2.** Apa pewarisan?

**L3.** Apa override?

**L4.** Lookup single inheritance mulai di mana?

**L5.** Jika metode tidak ditemukan di kelas lokal?

**L6.** Jika tidak ditemukan di semua kelas?

**L7.** Prototype bersama mutable diubah; apa dampaknya?

**L8.** Forwarding menggunakan receiver mana?

**L9.** Delegasi receiver asli menggunakan receiver mana?

**L10.** Apa open recursion?

**L11.** Apa diamond?

**L12.** Apa yang harus diputuskan pada diamond?

**L13.** Mixin dapat dimodelkan sebagai apa?

**L14.** Trait dengan konflik nama butuh apa?

**L15.** Apakah subclass Java selalu memiliki alokasi parent object independen?

**L16.** Apa dynamic dispatch?

**L17.** Apa perbedaan overload resolution dan override dispatch?

**L18.** Field disembunyikan pada Java dipilih berdasarkan apa?

**L19.** A memberi label A; B override B; C override C. C.label()?

**L20.** B mendefinisikan report sebagai super.label(). C.report()?

**L21.** B mendefinisikan report sebagai self.label(). C.report()?

**L22.** Receiver C berubah menjadi A saat super?

**L23.** Super pada kelas tanpa superclass?

**L24.** Apa interface?

**L25.** Apakah implementasi storage diketahui pemakai interface?

**L26.** Nominal interface memerlukan apa?

**L27.** Structural interface diperiksa bagaimana?

**L28.** Duck typing dinamis identik static structural typing?

**L29.** Precondition consume n?

**L30.** Jika n lebih besar dari isi, postcondition?

**L31.** Jika n=0 dan isi=0?

**L32.** Apa invariant sumber daya?

**L33.** Apa komposisi?

**L34.** Apakah memakai encoder otomatis membuat scanner subtipe encoder?

**L35.** Apa masalah implementasi consume hanya menerima n genap?

**L36.** Implementasi consume mengurangi dua kali n?

**L37.** Jika isi 4, consume(3) sukses, sisa?

**L38.** Jika isi 4, consume(5), sisa?

**L39.** Apakah tanda tangan sama membuktikan kontrak?

**L40.** Apakah tes 80 pasangan membuktikan seluruh integer?

## Evaluasi mandiri

**E1.** Buat trace kelas Base, Mid, Leaf untuk parent_label dan self_label pada fixture.

**E2.** Jelaskan perbedaan delegasi receiver asli dan forwarding dengan report yang memanggil label.

**E3.** Diamond E→B,C; B→A, C→A. Apa dua keputusan desain minimum?

**E4.** Mengapa field Java tidak dapat diajarkan sebagai virtual method?

**E5.** Rancang interface penyimpanan dokumen yang dapat diimplementasikan dua backend.

**E6.** Berikan contoh spesifik kontrak bad_consume gagal.

**E7.** Implementasi baru menyimpan isi internal sebagai 2×nilai publik. Kapan tetap substitutable?

**E8.** Mengapa callback dari metode superclass dapat memanggil override secara tidak terduga?

**E9.** Rancang komposisi scanner dengan encoder plug-in, tanpa subclass per format.

**E10.** Apa batas bukti fixture kontrak, dan bagaimana tingkatkan?

## Solusi latihan

**L1.** Menyerahkan pekerjaan atau lookup kepada objek lain.

**L2.** Memanfaatkan definisi induk dalam definisi turunan.

**L3.** Penyediaan metode turunan yang menggantikan implementasi induk menurut lookup.

**L4.** Kelas runtime receiver.

**L5.** Cari superclass menurut aturan model.

**L6.** Laporkan kesalahan.

**L7.** Objek yang mendelegasikan lookup padanya dapat mengamati perubahan.

**L8.** Target forwarding.

**L9.** Receiver asal walaupun implementasi ditemukan pada delegate.

**L10.** Panggilan melalui self tetap dapat memilih override yang lebih spesifik.

**L11.** Dua jalur pewarisan yang bertemu ancestor bersama.

**L12.** Pembagian state ancestor dan urutan atau konflik lookup.

**L13.** Transformasi kelas.

**L14.** Aturan resolusi konflik.

**L15.** Tidak; satu instance dengan field kelas dan superclass.

**L16.** Pemilihan implementasi ketika program berjalan menurut receiver/argumen yang ditentukan.

**L17.** Overload memilih tanda tangan sesuai aturan; dispatch memilih implementasi runtime.

**L18.** Tipe statis ekspresi, JLS §15.11.1.

**L19.** C.

**L20.** A, karena titik awal induk B.

**L21.** C.

**L22.** Tidak pada model ini.

**L23.** Ditolak.

**L24.** Kontrak anggota yang dapat digunakan klien.

**L25.** Tidak harus.

**L26.** Hubungan deklaratif menurut aturan bahasa.

**L27.** Bandingkan anggota dan tipe yang disyaratkan.

**L28.** Tidak; waktu dan dasar pemeriksaan berbeda.

**L29.** n nonnegatif pada kontrak yang dibahas.

**L30.** Penolakan dan isi tetap.

**L31.** Sukses, isi tetap 0.

**L32.** Isi tidak negatif, dengan batas lain bila didefinisikan.

**L33.** Objek menyusun komponen dan memakai operasinya.

**L34.** Tidak.

**L35.** Memperkuat precondition atau melanggar postcondition sukses.

**L36.** Melanggar postcondition.

**L37.** 1.

**L38.** 4 dan False.

**L39.** Tidak.

**L40.** Tidak; hanya domain sampel, bukti umum masih diperlukan.

## Solusi evaluasi

**E1.** parent_label ditemukan di Mid; super memulai Base, receiver Leaf, hasil base. self_label memanggil lookup dari Leaf, hasil leaf.

**E2.** Delegasi receiver asli dapat menemukan label override receiver; forwarding memakai target sebagai receiver sehingga mungkin menemukan label target.

**E3.** Satu/dua state A dan prioritas lookup atau konflik nama.

**E4.** JLS menentukan field dari tipe statis ekspresi; virtual instance method dapat memakai kelas runtime.

**E5.** Misalnya save(key,bytes)→Bool dan load(key)→optional bytes; kontrak keberhasilan/keadaan saat gagal harus dijelaskan.

**E6.** initial=1, n=1: expected True dan 0, actual False dan 1.

**E7.** Saat available mengembalikan setengahnya, consume n mengurangi 2n pada keberhasilan, dan seluruh jaminan lain dipertahankan.

**E8.** Open recursion: self mengacu receiver paling khusus; lookup ulang dari kelas runtime.

**E9.** Scanner memegang encoder yang memenuhi encode(data) dan storage yang memenuhi save; pilih komponen saat konstruksi.

**E10.** Domain 0–7 dan 0–9 serial; tambahkan bukti aljabar untuk semua nilai valid, state-machine trace, error dan concurrency sesuai kontrak.

