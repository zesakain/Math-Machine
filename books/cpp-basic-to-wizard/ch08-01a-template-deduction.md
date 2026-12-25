# Bab 8.1 A — Template fungsi, kelas dan deduksi

C++ memungkinkan satu definisi ditulis dengan tipe atau nilai yang belum ditentukan. Saat kode menggunakan definisi tersebut, aturan bahasa membentuk atau memilih spesialisasi yang sesuai. Ini berbeda dari menjalankan interpreter yang memeriksa tipe setiap panggilan.

Sumber normatif pembelajaran bab ini adalah working draft C++23 N4950, tag n4950, commit 4e4de1df8ee941255b653b61d0a62050b34cf8c9. Contoh executable memakai subset C++20, bukan klaim bahwa semua fitur C++23 tersedia di semua compiler.

## CPW08.01 — Function template

Template (pola) mengacu pada deskripsi yang menerima parameter. Function template adalah keluarga fungsi yang diparameterkan, misalnya:

```cpp
template<class T>
T clamp_low(T x, T lower) {
    return x < lower ? lower : x;
}
```

Panggilan `clamp_low(3, 5)` memakai T=int. Panggilan `clamp_low(2.0, 1.0)` memakai T=double. Untuk tiap tipe, operator, konversi, dan return harus valid.

Template bukan macro substitusi teks. Tipe, scope, overload resolution, dan aturan kehidupan objek tetap berlaku. Template juga bukan jaminan bahwa operator < memberi urutan matematis total: double dapat melibatkan NaN, tipe pengguna dapat memberi semantik berbeda. Jika fungsi dijanjikan sebagai batas bawah, kontrak ordering harus ditentukan.

Istilah generic (dari Latin genus, jenis) berarti berlaku untuk keluarga jenis. Kekuatan template adalah menyatakan operasi yang sama terhadap tipe yang memenuhi persyaratan, bukan menyamarkan setiap hal sebagai tipe tak diketahui.

## CPW08.02 — Class template

Class template mendefinisikan keluarga tipe kelas. Misalnya wadah dua nilai bertipe sama:

```cpp
template<class T>
struct Duo {
    T first;
    T second;
};
```

`Duo<int>` dan `Duo<double>` adalah tipe berbeda. Masing-masing mempunyai field dengan tipe yang sesuai. `Duo<int>` bukan kelas dasar bagi `Duo<double>`.

Anggota static dari class template dapat memiliki satu state per spesialisasi. Jika `Counter<int>` dan `Counter<char>` mempunyai anggota static, kedua anggota tersebut bukan otomatis satu variabel bersama. Jangan menyamakan parameter T dengan nilai data yang dibawa semua instance.

Dalam template type parameter, kata class dan typename mempunyai semantik yang sama (N4950 [temp.param]). Namun typename juga dipakai pada konteks dependent type dengan aturan lain.

## CPW08.03 — Deduksi argumen template

*Deduction* berasal dari Latin deducere, menarik keluar kesimpulan. Compiler membandingkan pola tipe parameter fungsi P dengan tipe argumen A sesuai aturan deduction. Ia tidak melakukan pencarian semua kemungkinan konversi hingga menemukan tipe bersama.

```cpp
template<class T>
T choose(T a, T b) { return a; }
```

Untuk `choose(2, 3)` kedua argumen memberi int. Untuk `choose(2, 3.5)`, argumen pertama memberi int, kedua double. Deduksi konflik. Menyebut `choose<double>(2, 3.5)` menetapkan T eksplisit; konversi argumen pertama kini diperiksa untuk parameter double.

Jika fungsi menerima T by value, cv top-level dan referensi tidak dipertahankan seperti parameter referensi; array dan fungsi dapat mengalami penyesuaian pointer. Parameter `T&` berbeda: referensi memungkinkan deduction tipe array lengkap dan const pada pointee/objek yang dituju.

Class template argument deduction (CTAD) C++17 dapat menentukan parameter kelas dari initializer lewat aturan deduction guide. Misalnya kelas `Sample(T)` dapat membentuk `Sample<int>` dari nilai 4. Guide juga dapat dideklarasikan eksplisit bila perlu. Tidak semua constructor otomatis memberi deduction yang diinginkan; aturan untuk aggregate, initializer-list dan context tetap berlaku.

*Non-deduced context* tidak menyumbang informasi untuk menebak parameter. Contohnya tipe nested `typename Box<T>::value_type` dapat membutuhkan T diketahui dari parameter lain atau diberikan eksplisit.

## CPW08.04 — Specialization

Specialization berarti salah satu anggota keluarga template. *Explicit specialization* memberikan definisi khusus untuk argumen template tertentu. *Partial specialization* menjelaskan pola alternatif bagi sebagian argumen, bukan satu set argumen penuh.

Class dan variable template dapat mempunyai partial specialization. Function template tidak memiliki partial specialization; gunakan overload atau mekanisme dispatch lain.

Contoh kelas klasifikasi:

```cpp
template<class T> struct Kind { static constexpr int id = 0; };
template<class T> struct Kind<T*> { static constexpr int id = 1; };
template<> struct Kind<bool> { static constexpr int id = 2; };
```

Kind<int> memakai primary (0), Kind<int*> memakai partial (1), Kind<bool> memakai explicit (2). Jika beberapa partial cocok, aturan partial ordering menentukan apakah ada yang paling khusus; bila tidak, diagnosis ambiguous pada kasus biasa.

Function specialization bukan overload independen yang berlomba langsung dengan semua fungsi. Overload resolution memilih fungsi/template sesuai aturan, lalu spesialisasi template terpilih berperan. Karena itu, overload terbatasi lebih mudah dipahami daripada menumpuk explicit specialization fungsi.

Explicit specialization harus dapat dijangkau sebelum penggunaan yang akan menginstansiasi definisi primary untuk spesialisasi itu, sesuai [temp.expl.spec]. Jangan membuat definisi khusus belakangan dan mengharapkan compiler mengganti hasil sebelumnya.

## CPW08.05 — Non-type template parameter

Parameter template tidak harus tipe. Nilai template non-type (NTTP) dapat berupa nilai konstan yang memenuhi syarat jenis dan kategori parameter. Contoh ukuran array:

```cpp
template<class T, std::size_t N>
struct Buffer {
    std::array<T, N> slots{};
};
```

Buffer<int, 4> dan Buffer<int, 8> berbeda tipe, sebab N bagian dari identitas spesialisasi. Ukuran bukan input runtime yang dapat diubah pada satu objek Buffer.

C++20 memperluas jenis yang diizinkan, termasuk tipe structural class yang memenuhi aturan [temp.param]. Tidak sembarang objek mutable atau string literal dapat langsung menjadi template argument. Untuk pemula gunakan integral constant dan enum terlebih dahulu; pointer/reference NTTP memiliki batas tambahan.

Nilai dari input pengguna biasa bukan constant expression. Untuk kapasitas dinamis, pilih vector atau alokasi yang sesuai. Jangan membuat ribuan spesialisasi bila masalah tidak menuntutnya; compile time, ukuran kode, dan biaya distribusi perlu diukur.

### Praktikum

```cpp
// Potongan yang sengaja tidak valid (jangan dieksekusi):
// int n = read_input();
// Buffer<int, n> dynamic; // n bukan constant expression.
```

<!-- cxx20-test: cpw08-template-basics -->
```cpp
#include <array>
#include <cassert>
#include <cstddef>
#include <type_traits>

template<class T>
T pick(T a, T b) { return a < b ? b : a; }

template<class T> struct Kind {
    static constexpr int id = 0;
};
template<class T> struct Kind<T*> {
    static constexpr int id = 1;
};
template<> struct Kind<bool> {
    static constexpr int id = 2;
};

template<class T, std::size_t N>
struct Buffer {
    std::array<T,N> slots{};
};

template<class T> struct Sample {
    T val;
    explicit Sample(T x) : val(x) {}
};

template<class T, std::size_t N>
constexpr std::size_t extent(T (&)[N]) { return N; }

int main() {
    static_assert(Kind<int>::id == 0);
    static_assert(Kind<int*>::id == 1);
    static_assert(Kind<bool>::id == 2);
    static_assert(Kind<bool*>::id == 1);
    static_assert(!std::is_same_v<Buffer<int, 4>, Buffer<int, 8>>);
    static_assert(std::is_same_v<decltype(Sample{3}), Sample<int>>);
    int local[7]{};
    assert(extent(local) == 7);
    assert(pick(3, 8) == 8);
    assert(pick<double>(2, 3.5) == 3.5);
    Buffer<int, 4> b;
    assert(b.slots.size() == 4 && b.slots[2] == 0);
}
```

Uji expected hasil berdasarkan tipe dan nilai dari definisi, bukan berdasarkan dugaan ukuran generated code. Dynamic profiling tidak dilakukan oleh fixture ini.

Sumber: K49 draft [temp.param], [temp.arg.nontype], [temp.class], [temp.deduct.guide], [temp.deduct.call], [temp.deduct.type], [temp.spec.partial.general], [temp.spec.partial.match], [temp.expl.spec], [temp.fct] pada https://github.com/cplusplus/draft/blob/n4950/source/templates.tex. K50 Core Guidelines T.1, T.10–T.11 dan T.47, saran desain bukan aturan bahasa.


## Latihan bertahap

**L1.** Apa template?

**L2.** Apakah template substitusi teks macro?

**L3.** T pada pick(2,5)?

**L4.** T pada pick(2.0,5.0)?

**L5.** Apakah operator < selalu total order?

**L6.** Apa syarat operasi yang dipakai template?

**L7.** Duo<int> dan Duo<double> satu tipe?

**L8.** Apakah class dan typename sebagai type parameter beda?

**L9.** Anggota static Counter<int> dan Counter<char> satu variabel?

**L10.** Apa kegunaan class template?

**L11.** Deduksi pick(2,3.0)?

**L12.** pick<double>(2,3.0)?

**L13.** Apa P dan A dalam deduction?

**L14.** T pada fungsi by-value menerima const int lvalue?

**L15.** T pada fungsi T& menerima const int lvalue?

**L16.** T pada fungsi by-value dari array int[7]?

**L17.** T dan N pada extent(local) untuk int[7]?

**L18.** Apa CTAD?

**L19.** Tipe Sample{3}?

**L20.** Apakah setiap initializer list dapat dideduksi oleh template T?

**L21.** Apa non-deduced context?

**L22.** Bagaimana memberi T eksplisit?

**L23.** Apa primary template?

**L24.** Kind<int>::id?

**L25.** Kind<int*>::id?

**L26.** Kind<bool>::id?

**L27.** Kind<bool*>::id?

**L28.** Function template dapat partial specialization?

**L29.** Alternatif partial fungsi?

**L30.** Class partial cocok dua pola tanpa pemenang?

**L31.** Kapan explicit specialization harus dideklarasikan?

**L32.** Apa NTTP?

**L33.** Buffer<int,4> vs Buffer<int,8>?

**L34.** N dapat dibaca dari stdin lalu langsung dipakai?

**L35.** Apakah semua tipe class memenuhi NTTP C++20?

**L36.** Pilihan bila kapasitas ditentukan runtime?

**L37.** Apakah deduksi menggunakan return type secara umum untuk call biasa?

**L38.** Ukuran slots Buffer<int,4>?

**L39.** Apakah template menjamin kinerja tertentu?

**L40.** Apa sifat static_assert dalam fixture?

## Evaluasi mandiri

**E1.** Jelaskan pick(2,3.5) vs pick<double>(2,3.5).

**E2.** Tentukan tipe hasil Sample{4.0}.

**E3.** Mengapa Kind<bool*> tidak mendapat id=2?

**E4.** Tulis class template untuk dua nilai berbeda tipe.

**E5.** Jelaskan pengaruh const pada deduction by-value vs T&.

**E6.** Mengapa fungsi extent menerima referensi array?

**E7.** Apa yang terjadi bila dua partial specialization sama-sama cocok tetapi tidak dapat diurutkan?

**E8.** Rancang NTTP kapasitas tetap dan alternatif dinamis.

**E9.** Beri contoh semantik yang tidak dijamin oleh pemeriksaan operator <.

**E10.** Mengapa tidak membuat seluruh template unconstrained?

## Solusi latihan

**L1.** Definisi berparameter yang membentuk keluarga entitas.

**L2.** Tidak, aturan tipe dan lookup berlaku.

**L3.** int.

**L4.** double.

**L5.** Tidak, misalnya NaN.

**L6.** Valid untuk spesialisasi yang digunakan dan kontraknya terpenuhi.

**L7.** Tidak.

**L8.** Tidak.

**L9.** Tidak, masing-masing spesialisasi punya anggota sendiri.

**L10.** Membentuk tipe data generik.

**L11.** Konflik int dan double.

**L12.** Keduanya menjadi parameter double; 2 dikonversi.

**L13.** P pola tipe parameter, A tipe argumen.

**L14.** int, top-level const tidak dipertahankan.

**L15.** const int.

**L16.** int* setelah penyesuaian array.

**L17.** int dan 7.

**L18.** Deduksi argumen template kelas dari initializer.

**L19.** Sample<int>.

**L20.** Tidak; braced-init-list tanpa tipe deduksi yang sesuai gagal.

**L21.** Posisi tipe yang tidak menghasilkan informasi deduction.

**L22.** Misalnya pick<double>(2, 3.5).

**L23.** Definisi dasar keluarga.

**L24.** 0.

**L25.** 1.

**L26.** 2.

**L27.** 1.

**L28.** Tidak.

**L29.** Overload atau dispatch.

**L30.** Ambigu.

**L31.** Sebelum penggunaan yang akan menginstansiasi primary untuk spesialisasi tersebut.

**L32.** Parameter template berupa nilai yang memenuhi syarat.

**L33.** Tipe berbeda.

**L34.** Tidak, bukan constant expression.

**L35.** Tidak, harus structural dan memenuhi aturan lain.

**L36.** Vector atau penyimpanan dinamis.

**L37.** Tidak, return-only T perlu argumen eksplisit atau konteks deduction lain.

**L38.** 4 elemen.

**L39.** Tidak; harus diukur.

**L40.** Verifikasi kondisi pada compile time.

## Solusi evaluasi

**E1.** Deduksi pertama konflik; kedua T diketahui double dan 2 dikonversi.

**E2.** Sample<double> lewat CTAD dari constructor.

**E3.** Explicit Kind<bool> hanya bool; pola pointer parsial cocok bool*.

**E4.** Misalnya template<class A,class B> struct Duo2 { A a; B b; };

**E5.** By-value membuang top-level cv; T& mempertahankan const objek yang dirujuk.

**E6.** Agar N dan T tetap tersedia tanpa decay ke pointer.

**E7.** Instansiasi ambigu; ubah pola atau beri spesialisasi yang jelas.

**E8.** Buffer<T,N> untuk N konstan; std::vector<T> untuk ukuran runtime.

**E9.** NaN menyebabkan perbandingan floating tertentu false; operator pengguna dapat melanggar transitivitas.

**E10.** Kandidat dapat menang tanpa semantik tepat, diagnosis sulit, dan kontrak tidak jelas.

