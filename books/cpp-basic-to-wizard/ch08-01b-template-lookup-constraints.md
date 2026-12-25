# Bab 8.1 B — Pack, instansiasi dan constraints

## CPW08.06 — Parameter pack dan fold expression

Pack adalah urutan parameter template atau argumen fungsi berjumlah nol atau lebih. `template<class... Ts>` mendeklarasikan pack tipe. `Ts... values` membentuk parameter pack fungsi dan `sizeof...(Ts)` adalah banyaknya elemen.

Fold expression (C++17) mengurangi pack dengan suatu operator. Dengan argumen 1,2,3:

```cpp
template<class... Ts>
auto total(Ts... v) { return (0 + ... + v); }
```

Ini binary left fold, mengelompokkan ((0+1)+2)+3, menghasilkan 6. Jika pack kosong hasilnya 0, initializer. Binary right fold `(v + ... + 0)` mengelompokkan v1+(v2+(v3+0)). Untuk operasi non-asosiatif, hasil dapat berbeda. Dengan 10,3,2, left fold pengurangan dari 100 menghasilkan 85, sedangkan right fold `(v - ... - 100)` menghasilkan 10-(3-(2-100))=-91.

Fold menentukan pengelompokan operator, bukan otomatis urutan evaluasi untuk setiap operator. Untuk efek yang perlu berurutan, pilih operator comma built-in atau mekanisme urutan eksplisit; operator overloaded harus diperhatikan. Unary fold kosong hanya mempunyai identitas yang didefinisikan untuk && (true), || (false), comma (void()). Jangan menggunakan unary sum kosong tanpa kontrak.

## CPW08.07 — Dependent name dan two-phase lookup

Nama dependent bergantung pada parameter template. Nama nondependent umumnya dicari dan ditetapkan pada konteks definisi template. Nama dependent dicari menurut aturan ketika spesialisasi diketahui; sebagian dependent name juga diperiksa saat parsing untuk menentukan struktur sintaks.

Istilah two-phase lookup membantu mengingat dua konteks tersebut, tetapi tidak berarti compiler menunda seluruh parsing hingga instansiasi. Argument-dependent lookup (ADL) dapat menemukan fungsi dari namespace atau kelas yang terkait dengan tipe argumen. Ia tidak menjadikan semua deklarasi yang baru muncul sebagai kandidat bebas.

Untuk dependent nested type, gunakan typename pada konteks yang memerlukannya, agar parser mengetahui bahwa nama menandakan tipe. Untuk dependent member template, kata template membedakan token < dari operator perbandingan pada konteks yang memerlukannya.

```cpp
template<class Collection>
typename Collection::value_type head(Collection const& c) {
    return c.front();
}
```

Kata typename di return type tersebut valid. Beberapa konteks C++20 mengizinkan penghilangan typename karena tata bahasa sudah menentukan tipe; menuliskannya secara tepat tetap membantu belajar.

Contoh `obj.template read<int>()` bila obj mempunyai tipe dependent. Untuk dependent base class, anggota yang hendak dicari saat instansiasi sering dapat diakses via `this->member`. Jangan menganggap nama base selalu ditemukan melalui lookup tanpa kualifikasi.

## CPW08.08 — Instansiasi dan ODR

Instansiasi membentuk spesialisasi dari template ketika diperlukan oleh aturan. Class template specialization biasanya diinstansiasi saat tipe lengkap diperlukan atau kelengkapan memengaruhi semantik. Instansiasi kelas tidak otomatis berarti setiap body member function yang tidak digunakan ikut diinstansiasi.

Explicit instantiation definition dapat digunakan untuk menginstansiasi kombinasi tertentu di satu translation unit. Deklarasi `extern template` pada kondisi yang sesuai menekan instansiasi implisit, dengan kewajiban memberikan definisi yang dibutuhkan di tempat lain.

```cpp
// Ilustrasi multi-file (tidak dijalankan oleh fixture):
// scale.hpp:
template<class T> T scale(T x) { return x + x; }
extern template int scale<int>(int);

// scale.cpp (setelah include header):
// template int scale<int>(int);
```

ODR adalah One Definition Rule, seperangkat aturan jumlah dan kesesuaian definisi. Template biasanya membutuhkan definisi reachable pada penggunaan yang menginstansiasi. Banyak definisi template lintas translation unit dapat diizinkan jika syarat ODR dipenuhi: misalnya token sama dan lookup yang diwajibkan konsisten, serta batas modul. Bukan berarti semua definisi bebas diduplikasi. Pelanggaran tertentu tidak wajib didiagnosis.

Risiko nyata: macro berbeda ketika header yang sama di-include di dua translation unit dapat menghasilkan body berbeda meski nama sama. Jangan mengandalkan linker untuk menemukan seluruh pelanggaran ODR. Explicit specialization fungsi yang bukan inline juga tidak otomatis mendapat kelonggaran yang sama dengan primary template.

## CPW08.09 — SFINAE

SFINAE, *Substitution Failure Is Not An Error*, adalah aturan bahwa kegagalan substitusi tertentu pada immediate context deduksi menyebabkan kandidat fungsi template dibuang, bukan langsung membuat seluruh overload set tidak valid.

Contoh lama:

```cpp
template<class T>
std::enable_if_t<std::is_integral_v<T>, int>
code(T) { return 1; }
int code(...) { return 0; }
```

Jika T adalah double, enable_if_t<false,int> tidak memiliki tipe yang diminta. Kandidat template ini dibuang; fallback ellipsis dapat dipilih. Jika typo terjadi di dalam body fungsi template terpilih, itu bukan kegagalan immediate context dan dapat menjadi hard error.

Immediate context penting: evaluasi yang memicu instansiasi template lain sebagai efek samping dapat menghasilkan error di luar immediate context. SFINAE bukan mekanisme exception untuk compile error umum. Kode baru C++20 sering lebih jelas dengan requires atau konsep.

## CPW08.10 — Concepts dan requires

Concept adalah predikat bernama atas argumen template. Requires-clause membatasi kandidat: ia harus memenuhi constraint yang berasosiasi agar dapat dipilih. Requires-expression memeriksa keberadaan ekspresi, tipe atau kondisi tertentu dalam konteks yang tidak mengevaluasi ekspresi untuk efek runtime.

```cpp
template<class T>
concept HasCount = requires(T const& t) {
    { t.count() } -> std::same_as<int>;
};
```

Ini memeriksa bahwa count() valid pada const T& dan hasil ekspresinya sesuai dengan konsep same_as<int>. Ia tidak membuktikan bahwa count nonnegatif atau benar-benar menghitung jumlah elemen. Nama konsep harus cocok dengan kekuatan kontraknya.

Empat bentuk requirement: simple (ekspresi valid), type (nama tipe valid), compound (ekspresi dengan syarat noexcept atau tipe), nested (constraint yang harus terpenuhi). Constraint normalization memengaruhi subsumption, bukan sekadar kesetaraan logis dua rumus yang ditulis terpisah. Konsep bernama ulang membantu compiler mengenali atomic constraints yang identik.

**Praktikum.** Fixture menguji pack, ADL, constrained overload, SFINAE dan dependent type. Contoh dengan error sengaja tidak dimasukkan ke fixture.

<!-- cxx20-test: cpw08-pack-constraints -->
```cpp
#include <cassert>
#include <concepts>
#include <type_traits>
#include <vector>
template<class... V> constexpr int sum(V... v) { return (0 + ... + v); }
template<class... V> constexpr int left(V... v) { return (100 - ... - v); }
template<class... V> constexpr int right(V... v) { return (v - ... - 100); }
template<class... V> constexpr bool all(V... v) { return (v && ...); }

template<class C>
typename C::value_type read_front(C const& c) { return c.front(); }

namespace data { struct Key {}; }
template<class T> int via_adl(T x) { return measure(x); }
namespace data { int measure(Key) { return 31; } }

template<class T>
std::enable_if_t<std::is_integral_v<T>, int> old_code(T) { return 1; }
int old_code(...) { return 0; }

template<class T>
concept HasCount = requires(T const& t) {
    { t.count() } -> std::same_as<int>;
};
struct Good { int count() const { return 4; } };
struct Wrong { double count() const { return 4.0; } };
template<class T> int quote(T const&) { return -1; }
template<HasCount T> int quote(T const& t) { return t.count(); }

int main() {
    static_assert(sum() == 0 && sum(1,2,3) == 6);
    static_assert(left(10,3,2) == 85);
    static_assert(right(10,3,2) == -91);
    static_assert(all() && !all(true,false));
    static_assert(HasCount<Good> && !HasCount<Wrong>);
    assert(read_front(std::vector<int>{6,7}) == 6);
    assert(via_adl(data::Key{}) == 31);
    assert(old_code(2) == 1 && old_code(2.5) == 0);
    assert(quote(Good{}) == 4 && quote(Wrong{}) == -1);
}
```

Sumber K49 N4950 [temp.variadic], [temp.res.general], [temp.dep], [temp.dep.candidate], [temp.inst], [temp.explicit], [temp.deduct.general], [temp.constr], [temp.concept] (templates.tex), [expr.prim.fold], [expr.prim.req] (expressions.tex), [basic.def.odr] (basic.tex). K50 Core Guidelines T.10, T.20, T.47, T.48, T.60, T.120 memberikan pertimbangan desain.


## Latihan bertahap

**L1.** Pack boleh kosong?

**L2.** sizeof...(Ts) pada tiga tipe?

**L3.** sum() pada fixture?

**L4.** sum(2,4,6)?

**L5.** left(10,3,2)?

**L6.** right(10,3,2)?

**L7.** all() dengan unary &&?

**L8.** Unary sum kosong?

**L9.** Fold menentukan urutan evaluasi semua operator?

**L10.** Operator built-in comma digunakan untuk apa?

**L11.** Apa dependent name?

**L12.** Nama nondependent umumnya dicari kapan?

**L13.** ADL mencari di mana?

**L14.** Apakah ADL berarti fungsi lain yang baru dideklarasikan selalu tersedia?

**L15.** typename pada Collection::value_type menandakan apa?

**L16.** obj.template read<int>() membedakan apa?

**L17.** Bagaimana mencari dependent base member?

**L18.** Apa implikasi lookup pada fungsi virtual?

**L19.** Kapan class template diinstansiasi secara implisit?

**L20.** Apakah setiap unused member body ikut diinstansiasi?

**L21.** Apa explicit instantiation definition?

**L22.** Apa extern template?

**L23.** Apakah extern template sendiri menyediakan body?

**L24.** Apa ODR?

**L25.** Header yang dipengaruhi macro antar-TU berisiko apa?

**L26.** Apakah linker selalu mendeteksi ODR?

**L27.** Apa SFINAE?

**L28.** enable_if_t<false,int> menyediakan tipe?

**L29.** old_code(2.5)?

**L30.** old_code(2)?

**L31.** Apakah typo body terpilih biasa SFINAE?

**L32.** Apa concept?

**L33.** Requires-expression mengevaluasi count untuk efek runtime?

**L34.** HasCount<Good>?

**L35.** HasCount<Wrong>?

**L36.** quote(Good{})?

**L37.** quote(Wrong{})?

**L38.** Apakah HasCount menjamin hasil nonnegatif?

**L39.** Empat jenis requirement?

**L40.** Apakah dua constraint yang logis ekuivalen selalu dianggap atomic constraint identik?

## Evaluasi mandiri

**E1.** Hitung left(5,2) dan right(5,2).

**E2.** Mengapa tidak mengganti semua fold dengan loop runtime homogen?

**E3.** Bagaimana ADL pada via_adl(data::Key{}) menemukan measure?

**E4.** Uraikan penyebab error dependent nested name tanpa typename di konteks ambigu.

**E5.** Rancang distribusi template hanya untuk int dengan extern declaration.

**E6.** Kenapa definisi template yang bergantung macro bisa melanggar ODR?

**E7.** Bedakan SFINAE dan requires untuk tipe float pada fungsi integral-only.

**E8.** Beri kasus yang lolos HasCount tetapi melanggar kontrak jumlah.

**E9.** Apa yang harus diperiksa ketika dua constrained overload sama-sama cocok?

**E10.** Apa batas fixture ADL?

## Solusi latihan

**L1.** Ya.

**L2.** 3.

**L3.** 0, initializer.

**L4.** 12.

**L5.** 85.

**L6.** -91.

**L7.** true.

**L8.** Tidak memiliki identitas didefinisikan.

**L9.** Tidak; pengelompokan bukan sequencing universal.

**L10.** Sequencing kiri lalu kanan.

**L11.** Nama yang bergantung parameter template.

**L12.** Konteks definisi template.

**L13.** Entitas/namespace terkait tipe argumen menurut aturan ADL.

**L14.** Tidak.

**L15.** Nama tipe dependent.

**L16.** Template argument list dari operator <.

**L17.** Misalnya dengan this->member.

**L18.** Lookup nama dan dispatch runtime adalah mekanisme berbeda.

**L19.** Saat tipe lengkap diperlukan atau kelengkapan memengaruhi semantik.

**L20.** Tidak.

**L21.** Meminta instansiasi spesialisasi tertentu.

**L22.** Explicit instantiation declaration.

**L23.** Tidak.

**L24.** Aturan jumlah dan kesesuaian definisi.

**L25.** Definisi tidak ekuivalen dan pelanggaran ODR.

**L26.** Tidak.

**L27.** Kegagalan substitusi tertentu membuang kandidat.

**L28.** Tidak.

**L29.** Fallback 0.

**L30.** Kandidat integral, 1.

**L31.** Tidak, dapat menjadi hard error.

**L32.** Predikat bernama atas argumen template.

**L33.** Tidak.

**L34.** true.

**L35.** false, hasil double berbeda dari int.

**L36.** 4.

**L37.** -1.

**L38.** Tidak.

**L39.** Simple, type, compound, nested.

**L40.** Tidak.

## Solusi evaluasi

**E1.** (100-5)-2=93; 5-(2-100)=103.

**E2.** Pack dapat heterogen, operasi dan tipe dipilih compile time; loop memerlukan representasi homogen atau mekanisme lainnya.

**E3.** Key terkait namespace data; dependent call memakai ADL.

**E4.** Parser tidak wajib menafsirkan nama sebagai tipe; gunakan typename tepat.

**E5.** Header definisi dan extern template int scale<int>(int); TU implementasi explicit instantiation definition, klien link TU tersebut.

**E6.** Token hasil preprocessing atau lookup dapat berbeda antar TU, sehingga syarat banyak definisi gagal.

**E7.** SFINAE membuang kandidat saat immediate context gagal; requires menolak kandidat karena constraint false.

**E8.** struct X { int count() const { return -3; } };

**E9.** Conversion ranking, partial ordering dan subsumption constraint.

**E10.** Menguji satu kasus namespace terkait; bukan seluruh lookup, overload, modul dan ODR.

