# Bab 6.1 A — Polimorfisme, hierarki dan komposisi objek

Kita mempelajari bagaimana suatu tipe menjaga invariant dan bagaimana beberapa tipe dapat memenuhi kontrak operasi yang sama. Hierarki bukan tujuan. Ia hanya salah satu sarana untuk menyatakan desain.

## CPW06.01 — Enkapsulasi dan representasi

*Encapsulation* berarti membungkus. Dalam class, kita dapat memisahkan antarmuka luar dari representasi internal.

Misalkan tipe Battery menyimpan jumlah energi integer antara 0 dan 100. Invariant-nya:

```math
0\leq\mathrm{charge}\leq100.
```

Jika field bebas ditulis oleh semua kode, sulit mempertahankan invariant. Dengan private field, constructor dapat memastikan nilai awal valid dan metode dapat membatasi pembaruan.

Private bukan mekanisme keamanan terhadap semua akses memori. Ia merupakan aturan akses nama dalam bahasa; member dan friend tertentu memiliki akses. Mengekspos referensi mutable terhadap field dapat merusak tujuan enkapsulasi.

Class yang memiliki invariant harus menjelaskan kapan ia berlaku. Destruksi atau fase sementara dapat mempunyai keadaan khusus yang tidak dapat digunakan sebagai objek lengkap.

C++ `struct` dan `class` mempunyai mekanisme class yang sama; perbedaan default utamanya adalah akses member dan base class: public untuk struct, private untuk class. Pilih berdasarkan antarmuka yang memang ingin diungkapkan.

## CPW06.02 — Virtual dispatch dan tipe dinamis

*Polymorphism* berasal dari Yunani *poly* (banyak) dan *morphe* (bentuk).

Dalam polimorfisme runtime, antarmuka yang sama dapat mengarah ke implementasi berbeda berdasarkan objek aktual.

Jika `Device& d` merujuk suatu objek `Sensor`, tipe statis ekspresi d adalah Device. Tipe objek aktual yang lengkap adalah Sensor. Pada pemanggilan virtual yang tidak dikualifikasi secara eksplisit dan di luar fase khusus konstruksi/destruksi, pemilihan final overrider mengikuti tipe dinamis.

Contoh potongan deklarasi:

```cpp
struct Device {
    virtual int read() const = 0;
    virtual ~Device() = default;
};
struct Sensor : Device {
    int read() const override { return 28; }
};
```

Melalui referensi Device yang menunjuk Sensor, `d.read()` menghasilkan 28.

Vtable dan vptr adalah teknik implementasi umum. Standar menentukan perilaku virtual, tidak menentukan ukuran tabel, letak vptr, atau representasi ABI universal.

Pemanggilan nonvirtual dipilih menurut aturan resolusi nama dan overload, bukan virtual dispatch. Bahkan saat fungsi virtual, argumen default dipilih dari deklarasi yang terlihat pada tipe statis. Hindari argumen default yang berbeda untuk override.

## CPW06.03 — Antarmuka abstrak

*Abstract* berarti menarik keluar detail yang tidak diperlukan. Sebuah abstract class memiliki paling sedikit satu virtual function yang final overrider-nya pure. Notasi pure virtual adalah `= 0` pada deklarasi.

Base abstrak tidak dapat dibuat sebagai objek lengkap. Ia tetap dapat muncul sebagai subobjek dalam tipe turunan konkret ketika semua kewajiban pure virtual telah terpenuhi.

Antarmuka abstrak kecil memisahkan apa yang dijanjikan dari bagaimana implementasi bekerja.

Misalnya pengukur memiliki `measure() const` yang mengembalikan nilai pada satuan yang telah ditetapkan. Kita dapat memiliki pengukur nyata dan pengukur uji yang mengembalikan data deterministik.

Nama metode dan jenis return tidak cukup menjadi kontrak. Dokumentasikan domain, satuan, efek, kondisi gagal, dan umur objek.

Pure virtual tidak selalu berarti fungsi tidak boleh memiliki definisi. Definisi di luar class dapat tersedia untuk kasus yang diperbolehkan, misalnya pemanggilan berkualifikasi. Pure virtual destructor yang dinyatakan pure tetap memerlukan definisi apabila dibutuhkan untuk penghancuran objek turunan.

## CPW06.04 — Override, final dan penghancuran polimorfik

Gunakan `override` ketika suatu member benar-benar dimaksudkan menggantikan virtual function base. Jika tanda tangan tidak cocok, program ill-formed.

Misalkan base mendeklarasikan `int read() const` virtual. Turunan yang memiliki `int read()` tanpa const tidak menggantikan deklarasi tersebut. Dengan override, compiler dapat menunjukkan kesalahan.

`final` pada fungsi virtual melarang penggantian lebih lanjut. Pada class, final melarang derivasi dari class tersebut. Ini bukan jaminan optimasi tertentu, tetapi bagian dari kontrak program.

Nama fungsi yang sama juga dapat menyembunyikan overload base; hiding berbeda dari override. `using Base::f;` dapat memperkenalkan overload base ke kumpulan fungsi yang dicari, bila sesuai desain.

### Destruktor

Jika API memungkinkan delete melalui pointer base ke objek turunan dengan mekanisme penghancuran biasa, gunakan destruktor virtual public. Tanpanya, penghapusan melalui base dapat menjadi UB; jangan memodelkan UB itu sebagai sekadar "destruktor turunan tidak dipanggil".

Alternatif untuk base yang tidak boleh dihapus melalui pointer base adalah destruktor protected nonvirtual. Ini membuat tindakan tersebut tidak tersedia bagi pemanggil biasa.

Ada mekanisme khusus dalam standar seperti destroying delete yang memiliki ketentuan tersendiri; bukan pendekatan yang kita gunakan.

Virtual call pada constructor/destructor memilih perilaku sesuai class yang sedang dibangun atau dihancurkan, bukan melompat ke override class yang belum siap atau sudah dihancurkan. Jangan menggunakan constructor base sebagai tempat memanggil fungsi virtual yang membutuhkan keadaan turunan.

## CPW06.05 — Object slicing

*Slicing* berarti mengiris. Saat objek turunan disalin sebagai objek base konkret by value, bagian turunan tidak ikut menjadi bagian dari objek hasil.

```cpp
struct Base { int id = 1; virtual int kind() const { return 1; }
              virtual ~Base() = default; };
struct Derived : Base { int detail = 9;
                       int kind() const override { return 2; } };
```

Jika `Derived d; Base b=d;`, b merupakan objek Base tersendiri. b.kind() menghasilkan 1; d.kind() menghasilkan 2.

Melewatkan Derived ke fungsi `use(Base b)` juga dapat menyebabkan slicing.

Jika tujuannya mempertahankan identitas dan perilaku objek yang sama, gunakan referensi atau pointer dengan kontrak umur. Untuk kontainer heterogen yang memiliki objek, `std::vector<std::unique_ptr<Base>>` lazim bila base sesuai untuk penghancuran polimorfik.

Untuk penyalinan polimorfik yang benar-benar dimaksudkan, desain operasi clone dengan kontrak kepemilikan jelas. Penyalinan melalui base biasa tidak berubah menjadi clone otomatis.

## CPW06.06 — Multiple inheritance dan diamond

Multiple inheritance berarti satu class mempunyai lebih dari satu direct base.

Kasus diamond dibentuk ketika L dan R masing-masing mewarisi A, kemudian D mewarisi L dan R.

```text
     A
    / \
   L   R
    \ /
     D
```

Dengan inheritance nonvirtual, D mengandung dua A subobject. Konversi D ke A secara langsung menjadi ambigu; memilih jalur L atau R membedakan subobjek yang dimaksud.

Dengan `struct L : virtual A` dan `struct R : virtual A`, sebuah D mempunyai satu subobjek A virtual bersama. Konstruktor most-derived D bertanggung jawab menginisialisasi virtual base tersebut.

Virtual inheritance berbeda dari virtual function meskipun memakai keyword sama.

Multiple inheritance juga dapat menghasilkan konflik final overrider apabila dua jalur memberi implementasi berbeda atas virtual function yang sama dalam virtual base. Turunan harus menyelesaikan konflik sesuai aturan; bukan memilih secara acak.

Kita dapat menggunakan beberapa antarmuka kecil tanpa data bersama ketika memang membutuhkan beberapa peran. Jangan menggunakan diamond hanya untuk menghindari sedikit kode yang dapat disusun dengan komposisi.

## CPW06.07 — Polimorfisme statis

Polimorfisme statis bergantung pada resolusi saat compile, misalnya function template yang menerima tipe berbeda selama operasi yang diminta valid.

```cpp
template<class T>
int sample(const T& t) {
    return t.read();
}
```

Template dapat digunakan dengan berbagai tipe yang menyediakan operasi read yang cocok, tanpa mewajibkan base class sama.

C++20 concept dapat memperjelas persyaratan secara eksplisit. Misalnya, requires-expression menguji bahwa ekspresi read tersedia dengan tipe hasil sesuai kontrak.

Ini berbeda dari virtual dispatch runtime. Template biasanya diinstansiasi untuk tipe tertentu, dapat mendukung optimasi langsung, tetapi dapat menambah jumlah instansiasi dan biaya kompilasi. Standar tidak menjamin bahwa template selalu lebih cepat daripada virtual.

CRTP (*curiously recurring template pattern*) adalah salah satu teknik static dispatch yang memakai tipe turunan sebagai parameter template base. Ia bukan pengganti wajib virtual interface. Pilih berdasarkan kebutuhan kontrak dan perubahan tipe pada runtime.

## CPW06.08 — Komposisi dan substitusi Liskov

Komposisi berarti menyusun objek yang memiliki atau menggunakan objek lain. Sebuah Dashboard dapat memiliki Sensor; Dashboard bukan Sensor.

Gunakan inheritance public jika tipe turunan memang memenuhi kontrak base. Prinsip substitusi Liskov (LSP) menuntut agar pemakai base dapat menggunakan turunan tanpa kehilangan jaminan yang diandalkannya.

Misalnya antarmuka penyimpanan menjanjikan mampu menerima setiap item valid dan mengembalikan jumlah item sesudah penyimpanan. Turunan yang selalu menolak item valid hanya karena alasan yang tidak diizinkan kontrak bukan pengganti yang kompatibel.

Jenis return yang sama dan tanda tangan override yang benar belum membuktikan LSP. Compiler dapat memeriksa tanda tangan, tetapi kontrak perilaku memerlukan argumen dan uji.

Jika kebijakan operasi berubah, komposisi sering memungkinkan penggantian kebijakan tanpa mengubah hubungan jenis.

### Fixture: satu desain dan beberapa mekanisme

Program berikut menguji static dan dynamic dispatch, lifecycle base, slicing yang disengaja dengan tipe konkret, diamond virtual dan invariant enkapsulasi. Tidak mengeksekusi contoh delete tidak aman atau konversi ambigu.

<!-- cxx20-test: cpw06-dispatch-substitution -->
```cpp
#include <cassert>
#include <concepts>
#include <memory>
#include <stdexcept>
#include <vector>

class Battery {
    int charge_;
public:
    explicit Battery(int n) : charge_(n) {
        if (n < 0 || n > 100) throw std::invalid_argument("charge");
    }
    int read() const { return charge_; }
    bool consume(int n) {
        if (n < 0 || n > charge_) return false;
        charge_ -= n;
        return true;
    }
};

struct Meter {
    virtual int read() const = 0;
    virtual ~Meter() = default;
};
struct Fixed final : Meter {
    int* destroyed;
    explicit Fixed(int& n) : destroyed(&n) {}
    int read() const override { return 28; }
    ~Fixed() override { ++*destroyed; }
};
struct Plain {
    int read() const { return 14; }
};

template<class T>
concept Readable = requires(const T& t) {
    { t.read() } -> std::same_as<int>;
};
template<Readable T>
int sample(const T& t) { return t.read(); }

struct Base {
    virtual int kind() const { return 1; }
    virtual ~Base() = default;
};
struct Derived : Base {
    int detail = 9;
    int kind() const override { return 2; }
};

struct Common {
    int n;
    explicit Common(int v) : n(v) {}
};
struct Left : virtual Common { Left() : Common(1) {} };
struct Right : virtual Common { Right() : Common(2) {} };
struct Diamond : Left, Right { Diamond() : Common(3) {} };

int main() {
    Battery b(50);
    assert(!b.consume(80) && b.read() == 50);
    assert(b.consume(12) && sample(b) == 38);
    assert(!b.consume(-2) && b.read() == 38);
    assert(sample(Plain{}) == 14);

    int destroyed = 0;
    {
        std::vector<std::unique_ptr<Meter>> meters;
        meters.push_back(std::make_unique<Fixed>(destroyed));
        assert(meters.front()->read() == 28);
        assert(sample(*meters.front()) == 28);
    }
    assert(destroyed == 1);

    Derived d;
    Base& ref = d;
    Base sliced = d; // intentionally demonstrate value slicing
    assert(ref.kind() == 2 && sliced.kind() == 1 && d.detail == 9);

    Diamond dia;
    Common* via_left = static_cast<Left*>(&dia);
    Common* via_right = static_cast<Right*>(&dia);
    assert(via_left == via_right && via_left->n == 3);
}
```

Pada sample yang menerima Meter&, template instantiation tetap dapat memanggil virtual method milik Meter; static generic programming dan dynamic dispatch tidak harus saling eksklusif.

Uji destructor hanya mengamati lifecycle pada konstruksi yang diuji. Ia bukan bukti kompatibilitas ABI atau universal performance.

## Latihan bertahap

1. Apa itu invariant class?
2. Apa invariant Battery pada contoh?
3. Apakah private berarti seluruh data aman dari semua akses mesin?
4. Mengapa mengembalikan referensi mutable ke field pribadi dapat bermasalah?
5. Apa default akses member struct?
6. Apa default akses member class?
7. Apa arti tipe statis referensi Meter&?
8. Jika referensi itu menunjuk Fixed, apa tipe dinamis objek lengkap?
9. Berapa hasil read virtual Fixed pada contoh?
10. Apakah ukuran vtable ditentukan universal oleh standar?
11. Apa arti pure virtual?
12. Apakah base abstrak dapat dibuat sebagai objek lengkap?
13. Apakah semua abstract class harus tanpa data member?
14. Apa yang membuat turunan konkret?
15. Apa tujuan override?
16. Apakah read() mengoverride read() const pada contoh?
17. Apa fungsi final pada class?
18. Apa fungsi final pada virtual function?
19. Apakah default argument selalu dipilih menurut tipe dinamis?
20. Kapan base destructor sebaiknya virtual public?
21. Mengapa protected nonvirtual dapat menjadi alternatif?
22. Apakah memanggil virtual dari constructor base pasti mencapai override turunan?
23. Apa arti slicing?
24. Pada Derived d; Base b=d;, apa tipe objek b?
25. Pada Base& r=d;, apakah d teriris?
26. Pada contoh, berapa hasil r.kind()?
27. Kontainer owning heterogen base dapat menggunakan tipe elemen apa?
28. Apakah penyalinan base otomatis melakukan clone seluruh turunan?
29. Apa struktur diamond?
30. Berapa subobjek A dalam diamond nonvirtual sederhana?
31. Berapa subobjek A dalam diamond virtual yang dijelaskan?
32. Siapa yang menginisialisasi virtual base pada D?
33. Apakah virtual inheritance sama dengan virtual dispatch?
34. Apa yang terjadi jika dua final overrider bertentangan dan tidak diselesaikan?
35. Apa arti static polymorphism?
36. Apa kegunaan concept Readable?
37. Apakah template dijamin lebih cepat?
38. Apa beda composition "has-a" dengan inheritance public "is-a"?
39. Apa yang dituntut LSP?
40. Apakah tanda tangan override yang benar membuktikan LSP?

## Pembahasan latihan

1. Syarat keadaan yang harus dipertahankan menurut kontrak tipe.
2. Charge ada pada rentang 0 sampai 100.
3. Tidak; aturan akses nama bukan sandbox memori.
4. Pemanggil bisa menulis keadaan yang melanggar invariant.
5. Public.
6. Private.
7. Tipe yang diketahui compiler untuk penggunaan referensi, yakni Meter.
8. Fixed.
9. 28.
10. Tidak.
11. Virtual function yang dinyatakan dengan pure specifier.
12. Tidak; dapat menjadi subobjek base.
13. Tidak; antarmuka murni merupakan keputusan desain yang lebih sempit.
14. Tidak lagi memiliki final overrider pure yang membuat class abstrak.
15. Memastikan deklarasi benar-benar mengganti virtual function base.
16. Tidak, kualifikasi const berbeda.
17. Melarang class dijadikan base.
18. Melarang fungsi virtual di-override lebih lanjut.
19. Tidak. Default argument berasal dari deklarasi yang terlihat secara statis.
20. Saat API memperbolehkan penghancuran biasa melalui pointer base ke derived.
21. Ia melarang delete tersebut dari pemanggil biasa, sambil membolehkan destructor derived menghancurkan base.
22. Tidak; fase konstruksi memiliki aturan dispatch khusus.
23. Menyalin bagian base sehingga objek baru tidak membawa bagian derived.
24. Base.
25. Tidak. Referensi merujuk objek asli.
26. 2.
27. Misalnya unique_ptr<Base>, dengan base yang dapat dihancurkan benar.
28. Tidak.
29. Dua jalur turunan bertemu kembali pada satu tipe base A.
30. Dua.
31. Satu.
32. Most-derived D.
33. Tidak.
34. Program ill-formed bila tidak memiliki final overrider unik yang diperlukan.
35. Operasi generik dipilih berdasarkan tipe saat compile.
36. Membatasi tipe yang dapat digunakan melalui persyaratan ekspresi read.
37. Tidak, perlu pengukuran dalam konteks.
38. Composition memiliki komponen; inheritance public menyatakan pengganti subtype yang seharusnya sesuai kontrak.
39. Subtipe memelihara jaminan yang dapat diandalkan melalui antarmuka base.
40. Tidak; semantik juga harus diuji dan dipertanggungjawabkan.

## Evaluasi mandiri

1. Desain class Clock dengan invariant menit 0 sampai 59. Apa masalah mengekspos int& minute(), dan bagaimana alternatifnya?
2. Base menyediakan virtual int f() const. Derived mendeklarasikan int f() override. Jelaskan hasil kompilasi dan perbaikannya.
3. Mengapa abstract base berguna untuk pengukuran uji dan produksi? Nyatakan kontrak yang tidak tertangkap tipe int saja.
4. Jelaskan risiko delete melalui pointer base biasa jika destruktor base public nonvirtual dan objek sesungguhnya derived. Apa desain perbaikannya?
5. Dari contoh Base dan Derived, bandingkan parameter by-value Base dengan const Base& ketika menerima Derived yang method kind-nya const.
6. Untuk diamond A-L/R-D nonvirtual, jelaskan identitas subobjek A dan konversi yang ambigu. Ubah desain agar A dibagi.
7. Dalam diamond virtual, L memanggil constructor A(1), R memakai A(2), D memakai A(3). Berapa nilai A jika objek lengkapnya D? Jelaskan.
8. Usulkan bentuk template yang meminta read() const dengan hasil int. Apa yang dapat diketahui compiler, dan apa yang belum diketahui?
9. Sebuah interface menjanjikan read tidak gagal untuk semua keadaan valid, namun turunan selalu melempar pada keadaan valid. Apakah override ini substitutable?
10. Dashboard membutuhkan pengukur yang bisa diganti saat runtime. Desain komposisi owning dan sebutkan kontrak umur serta destructor.

## Pembahasan evaluasi

**1.** Referensi mutable membuka akses untuk menulis nilai 99 atau -1 tanpa validasi. Simpan field private, berikan getter by value dan setter yang memeriksa rentang atau operasi perubahan yang menjaga invariant. Konstruktor juga harus memastikan keadaan valid.

**2.** Program ill-formed karena mengabaikan const pada fungsi anggota, sehingga tidak mengoverride deklarasi base. Ubah menjadi int f() const override dengan tanda tangan yang sesuai.

**3.** Pemanggil bekerja terhadap antarmuka yang sama, sehingga implementasi deterministik dapat menggantikan perangkat saat pengujian. Nyatakan satuan, rentang valid, arti hasil gagal, efek yang diperbolehkan, dan apakah operasi const dapat mengubah keadaan eksternal.

**4.** Penghapusan biasa melalui base dengan tipe dinamis berbeda dan destructor nonvirtual dapat menjadi UB, bukan hanya kebocoran tertentu. Gunakan public virtual destructor jika delete melalui pointer base adalah bagian API. Alternatif protected nonvirtual bila penghancuran melalui base dilarang.

**5.** Parameter Base by value membuat objek base terpisah, sehingga kind() memilih Base. const Base& merujuk Derived asli; virtual call memilih override Derived dan detail objek tetap ada.

**6.** D mempunyai dua A subobject, masing-masing melalui L dan R. Konversi langsung tidak mengetahui jalur mana. Jika keduanya mewarisi A secara virtual, D mempunyai satu A virtual bersama. Konversi public yang tidak ambigu dapat mengacu ke A itu.

**7.** 3. D adalah most-derived class dan menginisialisasi virtual base A. Inisialisasi virtual base dari L/R diabaikan dalam konstruksi D.

**8.** Concept dengan requires(const T& t) dan syarat compound requirement untuk hasil std::same_as<int>, kemudian template<Readable T>. Compiler dapat mengetahui bentuk ekspresi dan tipe hasilnya. Ia tidak mengetahui apakah hasil selalu berada pada satuan atau rentang yang dijanjikan, maupun kinerja di perangkat nyata tanpa bukti lain.

**9.** Tidak, jika kontrak read tidak mengizinkan kegagalan itu. Tanda tangan dan override sah tidak cukup; turunan memperkenalkan syarat atau kegagalan yang melanggar jaminan base.

**10.** Dashboard dapat memiliki unique_ptr<Meter> sebagai komponen. Constructor menerima kepemilikan Meter yang valid, operasi Dashboard memanggil read melalui interface. Bila penggantian diperbolehkan, validasi pengganti sebelum commit. Destructor Meter harus virtual public agar unique_ptr dapat menghancurkan objek turunan dengan benar.

## Jejak sumber dan batas

- **K49** WG21 N4950 snapshot 4e4de1df8ee941255b653b61d0a62050b34cf8c9, [classes.tex](https://github.com/cplusplus/draft/blob/4e4de1df8ee941255b653b61d0a62050b34cf8c9/source/classes.tex), blob 8735ff7c11a218d4d579b56999c97e1b6954bd5f: [class.access], [class.derived], [class.mi], [class.virtual], [class.abstract], [class.dtor], [class.base.init], [class.cdtor]. [expressions.tex](https://github.com/cplusplus/draft/blob/4e4de1df8ee941255b653b61d0a62050b34cf8c9/source/expressions.tex), blob 8026d159678f85cbdc8dac00d2ac8c0af9e786ad, [expr.delete], [expr.prim.req]. [templates.tex](https://github.com/cplusplus/draft/blob/4e4de1df8ee941255b653b61d0a62050b34cf8c9/source/templates.tex), blob edac0e2650b935ff5c29a069682b26bc4027a8ff, [temp.constr.decl].
- **K50** [C++ Core Guidelines](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines), C.35–36 tentang destructor, bagian hierarchy C.120–C.130 tentang antarmuka dan pemisahan implementasi. Desain composition dan LSP disajikan sebagai penjelasan orisinal, bukan aturan ABI.
- **K51** Stroustrup, [A Tour of C++, ed. 3, Ch12](https://www.stroustrup.com/tour3-12-Cont.pdf), §12.2.1 pp160–161 tentang pemilihan kontainer bagi objek polimorfik. Hanya sample yang tersedia, bukan seluruh buku.

Contoh runtime tidak menggunakan dynamic cast yang gagal, delete tidak valid, atau konversi ambigu yang dijalankan. Ini bukan audit ABI, desain hierarchy produksi lengkap, atau jaminan performa virtual/template.
