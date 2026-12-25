# Bab 9.1 A — Metaprogramming dan pemilihan kode

Metaprogramming adalah penulisan program yang bekerja terhadap representasi atau pembentukan program. Di C++, beberapa teknik memindahkan perhitungan atau pilihan tipe ke compile time. Tidak setiap teknik memerlukan template; fungsi constexpr sering lebih sederhana.

## CPW09.01 — Constexpr, consteval dan constinit

Ketiganya berkaitan dengan evaluasi konstan, tetapi menjamin hal berbeda.

- constexpr pada fungsi mengizinkan pemanggilan menjadi bagian constant expression apabila syarat terpenuhi. Fungsi tetap dapat dipanggil pada runtime.
- constexpr pada variabel mewajibkan initializer konstan yang sesuai dan objek const.
- consteval mendeklarasikan immediate function. Immediate invocation harus memenuhi aturan constant expression; pemanggilan di konteks immediate function mempunyai aturan tersendiri.
- constinit menjamin variabel static atau thread storage duration tidak memerlukan dynamic initialization. Ia tidak menjadikan variabel const.

Misalkan `constexpr int square(int n){return n*n;}` dapat digunakan untuk `static_assert(square(3)==9);` atau dipanggil dengan nilai runtime. Overflow signed tetap tidak diperbolehkan dalam constant expression: constexpr bukan aritmetika tak terbatas.

`consteval int offset(int n){return n+1;}` menuntut komputasi konstan pada pemanggilan biasa. Fungsi ini tepat untuk menghasilkan konfigurasi yang harus valid compile time. `constinit int current=offset(3);` menciptakan variabel bernilai awal 4 yang boleh diubah.

Epistemologi: compiler menolak ketika bahasa mewajibkan constant expression dan syarat gagal; ini bukan prediksi performa. Optimization as-if dapat menghilangkan operasi runtime tanpa membuat kode sumber menjadi constant expression yang sah.

## CPW09.02 — Type traits

Trait berarti sifat yang digunakan untuk menggolongkan atau mengubah tipe. Header type_traits menyediakan template predikat seperti is_integral, is_same, dan transformasi seperti remove_reference serta remove_cvref.

Langkah contoh:

1. T = const int&.
2. remove_reference_t<T> menghasilkan const int.
3. remove_cvref_t<T> menghasilkan int.
4. is_integral_v<T> false, karena T adalah tipe referensi.
5. is_integral_v<remove_cvref_t<T>> true.

Decay lebih luas daripada remove_cvref, karena array dapat berubah menjadi pointer dan fungsi menjadi pointer fungsi. Untuk int(&)[4], remove_cvref_t menghasilkan int[4], decay_t menghasilkan int*.

Trait bukan introspeksi nilai runtime. Tipe Int tidak menjamin nilai positif, dan is_trivially_copyable tidak secara otomatis membuktikan bahwa byte serialization portabel antar-ABI. Beberapa trait punya syarat kelengkapan tipe dan batas spesialisasi pengguna; baca kontraknya.

## CPW09.03 — If constexpr

If constexpr memilih satu statement berdasarkan constant expression Bool. Dalam instansiasi templated entity, cabang yang discarded tidak diinstansiasi setelah kondisi tidak dependent lagi. Ini memungkinkan cabang berbeda memakai operasi yang tidak valid untuk semua tipe.

```cpp
template<class T>
std::size_t footprint(T const& x) {
    if constexpr (std::is_integral_v<T>)
        return sizeof(T);
    else
        return x.size();
}
```

Untuk int, x.size() tidak diinstansiasi. Untuk string, cabang else memanggil size. Nama nondependent yang invalid atau sintaks salah masih dapat ditolak; if constexpr bukan pengganti preprocessor untuk menyembunyikan sembarang kode rusak. Di luar template, cabang discarded tetap diperiksa secara semantik.

Return type auto yang dideduksi tidak mempertimbangkan return di discarded statement pada instansiasi terkait. Pilihan compile time ini berbeda dari if biasa, yang membutuhkan kedua cabang sah dan memilih ketika dieksekusi.

## CPW09.04 — Tag dispatch

Tag adalah penanda tipe atau nilai yang membawa kategori ke proses pemilihan. Tag dispatch memilih overload dengan mengirim objek tag, misalnya `std::true_type{}` atau `std::false_type{}`. Teknik ini digunakan sebelum if constexpr dan masih berguna ketika beberapa fungsi khusus dipisahkan.

```cpp
template<class T>
int label_impl(T const&, std::true_type) { return 1; }
template<class T>
int label_impl(T const&, std::false_type) { return 2; }

template<class T>
int label(T const& t) {
    return label_impl(t, std::is_integral<T>{});
}
```

Tipe tag ditentukan compile time. Overload resolution memilih satu label_impl sesuai tipe tag. Tag sendiri bukan dispatch virtual atau pemeriksaan dinamis. Compiler dapat menghilangkan penyimpanan tag kosong, tetapi jangan menjanjikan layout tertentu atau waktu eksekusi nol tanpa melihat hasil.

## CPW09.05 — Perfect forwarding dan reference collapsing

*Forwarding* berarti meneruskan argumen. Perfect forwarding mempertahankan cv-qualification dan value category yang relevan agar fungsi tujuan dapat memilih overload sebagaimana pemanggilan langsung.

Untuk parameter template yang dideduksi `T&&` dengan T parameter tipe cv-unqualified dari fungsi itu, argumen lvalue membuat T dideduksi sebagai referensi lvalue. Ini disebut forwarding reference. Bentuk `const T&&` bukan forwarding reference; demikian pula T yang sudah dipilih oleh class template tidak otomatis forwarding reference pada member biasa.

Reference collapsing ketika substitusi membentuk referensi ke tipe referensi:

| Bentuk konsep | Hasil |
|---|---|
| T& lalu & | T& |
| T& lalu && | T& |
| T&& lalu & | T& |
| T&& lalu && | T&& |

Karena parameter bernama adalah lvalue expression walaupun tipe deklarasinya int&&, `sink(x)` tidak mempertahankan kategori rvalue asal. Gunakan `std::forward<T>(x)`, yang melakukan cast ke T&& sesuai collapse.

std::move tidak memindahkan objek dengan sendirinya; ia mengubah kategori ekspresi menjadi xvalue menurut tipe, sehingga operasi yang dipilih dapat melakukan move. std::forward juga cast, bukan jaminan tidak terjadi copy. Setelah argumen diteruskan ke operasi yang mengonsumsi objek, jangan memakai keadaan asal tanpa memeriksa kontraknya.

## CPW09.06 — Forwarding constructor dan hijacking

Constructor template dengan `U&&` dapat menang atas copy constructor `Widget(const Widget&)` pada lvalue Widget nonconst, karena deduction memberi Widget& dan tidak memerlukan konversi const.

Jika body forwarding constructor mencoba membentuk anggota string dari Widget, kompilasi gagal walaupun copy constructor tersedia. Solusinya batasi kandidat agar tidak menerima tipe kelas sendiri, serta syaratkan anggota memang constructible dari argumen.

```cpp
template<class U>
    requires (!std::same_as<std::remove_cvref_t<U>, Widget> &&
              std::constructible_from<std::string, U&&>)
explicit Widget(U&& u) : name(std::forward<U>(u)) {}
```

Suatu kelas yang menghendaki derived types diproses oleh copy dari base mungkin perlu pembatasan lebih ketat daripada mengecualikan tipe sendiri. Desain ini tidak menyelesaikan semua overload API; tambahkan tes untuk const, lvalue, rvalue, dan tipe turunan yang relevan.

## CPW09.07 — Constrained overload dan partial ordering

Overload resolution tidak sekadar memilih fungsi yang punya paling banyak requires. Kandidat harus viable; conversion sequence comparison dan aturan pemilihan best candidate berlaku. Pada template dengan bentuk parameter setara, constraint dapat menentukan yang lebih khusus melalui subsumption.

```cpp
template<class T> concept Whole = std::integral<T>;
template<class T> concept SignedWhole = Whole<T> && std::is_signed_v<T>;

template<Whole T> int route(T) { return 1; }
template<SignedWhole T> int route(T) { return 2; }
```

SignedWhole menyertakan atomic constraint dari Whole lewat normalisasi konsep. Untuk int, keduanya terpenuhi, tetapi versi SignedWhole lebih constrained pada parameter yang sama. Untuk unsigned, versi Whole berlaku.

Jangan menyamakan C++ subsumption dengan theorem prover atas semua fungsi boolean. Dua ekspresi trait yang ditulis ulang di lokasi berbeda dapat membentuk atomic constraint berbeda. Gunakan konsep bernama yang reusable.

Partial ordering template juga membandingkan bentuk parameter: overload `f(T*)` lebih khusus daripada `f(T)` dalam situasi yang sesuai. Ini bukan bentuk partial specialization fungsi; keduanya overload.

## CPW09.08 — CRTP, policy dan type erasure

CRTP (Curiously Recurring Template Pattern) adalah teknik kelas dasar berparameter dengan tipe turunan sendiri, misalnya `struct Meter : Base<Meter>`. Base dapat memanggil operasi pada Derived melalui static_cast pada receiver yang benar.

Prasyarat sangat penting: ketika cast dan penggunaan terjadi, objek harus benar-benar bagian dari Derived yang sesuai. Jangan memakai base terpisah atau cast ke derived lain. CRTP tidak menyediakan heterogenitas runtime melalui satu Base<T> yang sama.

*Policy* adalah strategi yang ditetapkan sebagai parameter. Misalnya kelas Reporter<Policy> memakai operasi Policy::format tanpa memerlukan inheritance. Policy dipilih saat pembentukan tipe; state policy bisa juga disimpan sebagai member.

Type erasure menyembunyikan tipe implementasi konkret di balik antarmuka seragam, misalnya std::function<int(int)>. Ia dapat menyimpan berbagai callable yang memenuhi tanda tangan. Implementasi dapat memakai indirect call dan storage dinamis atau optimisasi lain. Jangan menjanjikan bahwa template selalu inline atau type erasure selalu mengalokasi.

### Praktikum

<!-- cxx20-test: cpw09-compiletime-forwarding -->
```cpp
#include <cassert>
#include <concepts>
#include <functional>
#include <string>
#include <type_traits>
#include <utility>

constexpr int square(int n) { return n*n; }
consteval int offset(int n) { return n+1; }
constinit int current = offset(3);

template<class T> int category(T const& v) {
    if constexpr (std::is_integral_v<T>) return v != 0;
    else return static_cast<int>(v.size());
}
template<class T> int tag_impl(T const&, std::true_type) { return 1; }
template<class T> int tag_impl(T const&, std::false_type) { return 2; }
template<class T> int tag(T const& x) {
    return tag_impl(x, std::is_integral<T>{});
}
int sink(int&) { return 1; }
int sink(int const&) { return 2; }
int sink(int&&) { return 3; }
template<class T> int send(T&& x) { return sink(std::forward<T>(x)); }

struct Widget {
    std::string name;
    Widget(Widget const&) = default;
    Widget(Widget&&) = default;
    template<class U>
        requires (!std::same_as<std::remove_cvref_t<U>, Widget> &&
                  std::constructible_from<std::string, U&&>)
    explicit Widget(U&& u) : name(std::forward<U>(u)) {}
};

template<class T> concept Whole = std::integral<T>;
template<class T> concept SignedWhole = Whole<T> && std::is_signed_v<T>;
template<Whole T> int route(T) { return 1; }
template<SignedWhole T> int route(T) { return 2; }

template<class D> struct Base {
    int run() const { return static_cast<D const&>(*this).value(); }
};
struct Meter : Base<Meter> {
    int value() const { return 21; }
};
struct Twice { static int run(int n) { return n*2; } };
template<class P> int execute(int n) { return P::run(n); }

int main() {
    static_assert(square(3) == 9);
    static_assert(std::is_same_v<std::remove_cvref_t<const int&>,int>);
    static_assert(std::is_same_v<std::remove_cvref_t<int(&)[4]>,int[4]>);
    static_assert(std::is_same_v<std::decay_t<int(&)[4]>,int*>);
    static_assert(!std::is_integral_v<int&>);
    assert(current == 4);
    ++current;
    assert(square(current) == 25);
    assert(category(7) == 1 && category(std::string("abc")) == 3);
    assert(tag(3) == 1 && tag(3.0) == 2);
    int a = 0; const int b = 0;
    assert(send(a) == 1 && send(b) == 2 && send(2) == 3);
    Widget w("meter");
    Widget copy(w);
    Widget moved(std::move(copy));
    assert(w.name == "meter" && moved.name == "meter");
    assert(route(3) == 2 && route(3u) == 1);
    assert(Meter{}.run() == 21 && execute<Twice>(4) == 8);
    std::function<int(int)> erased = [](int n){return n+3;};
    assert(erased(4) == 7);
}
```

Uji kategori value melalui overload berbeda, bukan asumsi tentang jumlah copy dari assembly. Fixture tidak menyimpan referensi ke temporary atau menguji constructor yang gagal kompilasi.

Sumber K49 N4950 [dcl.constexpr], [dcl.constinit], [dcl.ref], [expr.const], [stmt.if], [meta.unary.cat], [meta.trans.ref], [meta.trans.other], [forward], [temp.deduct.call], [temp.func.order], [temp.constr.order] serta [func.wrap.func], dari source/declarations.tex, expressions.tex, statements.tex, meta.tex, utilities.tex, templates.tex pada pin n4950. K50 F.19 (forwarding), T.10, T.20, T.49 dan T.120 (konsep, type erasure dan pembatasan metaprogramming). CRTP dan policy adalah pola desain yang dijelaskan dengan contoh orisinal, bukan keyword bahasa.


## Latihan bertahap

**L1.** constexpr fungsi selalu dieksekusi compile time?

**L2.** consteval biasa dengan argumen runtime?

**L3.** constinit membuat variabel immutable?

**L4.** Constinit berlaku untuk storage duration apa?

**L5.** Overflow signed dalam constant expression dapat diterima?

**L6.** remove_reference_t<const int&>?

**L7.** remove_cvref_t<const int&>?

**L8.** is_integral_v<int&>?

**L9.** decay_t<int(&)[4]>?

**L10.** remove_cvref_t<int(&)[4]>?

**L11.** Trait membuktikan nilai aktual positif?

**L12.** If constexpr condition perlu apa?

**L13.** Cabang discarded instansiasi template?

**L14.** If constexpr dapat menyembunyikan semua sintaks invalid?

**L15.** Auto return deduction mempertimbangkan discarded return?

**L16.** Apa tag dispatch?

**L17.** label(3) menggunakan tag apa?

**L18.** label(3.0) menggunakan tag apa?

**L19.** Apakah tag dispatch virtual dispatch?

**L20.** T deduksi saat send(a) untuk int lvalue?

**L21.** T deduksi saat send(2)?

**L22.** T deduksi saat send(b) untuk const int lvalue?

**L23.** int& && collapse?

**L24.** int&& && collapse?

**L25.** int&& & collapse?

**L26.** Parameter bernama int&& adalah ekspresi apa?

**L27.** std::move memindahkan objek?

**L28.** std::forward<T>(x) mempertahankan apa?

**L29.** const T&& forwarding reference?

**L30.** Mengapa generic constructor dapat mengalahkan const copy constructor?

**L31.** Apa fungsi remove_cvref dalam constraint Widget?

**L32.** Mengapa konstruktibilitas string juga diperiksa?

**L33.** route(3)?

**L34.** route(3u)?

**L35.** Apakah banyak requires selalu menang?

**L36.** Apa fungsi subsumption dalam contoh?

**L37.** CRTP adalah apa?

**L38.** Policy template dipilih kapan?

**L39.** Apa type erasure?

**L40.** std::function selalu mengalokasikan heap?

## Evaluasi mandiri

**E1.** Bedakan constexpr int n=square(3) dan int n=square(input).

**E2.** Mengapa consteval tidak sama dengan constinit?

**E3.** Tentukan remove_cvref_t<const double(&)[2]> dan decay_t referensi tersebut.

**E4.** Mengapa if constexpr untuk int mengabaikan x.size(), tetapi `bad_identifier()` nondependent dapat gagal?

**E5.** Uraikan send(const int lvalue) dan send(5).

**E6.** Mengapa forwarding constructor perlu mengecualikan Widget?

**E7.** Rancang constraint overload untuk integer dan signed integer.

**E8.** Apa beda CRTP dan virtual dispatch untuk koleksi heterogen?

**E9.** Pilih policy atau type erasure bila strategi baru dipilih dari konfigurasi runtime.

**E10.** Apa yang dibuktikan fixture dan apa yang tidak?

## Solusi latihan

**L1.** Tidak.

**L2.** Ditolak jika bukan constant expression.

**L3.** Tidak.

**L4.** Static atau thread.

**L5.** Tidak.

**L6.** const int.

**L7.** int.

**L8.** false.

**L9.** int*.

**L10.** int[4].

**L11.** Tidak.

**L12.** Constant expression setelah konversi Bool.

**L13.** Tidak diinstansiasi setelah kondisi tidak dependent.

**L14.** Tidak.

**L15.** Tidak pada instansiasi itu.

**L16.** Pemilihan overload berdasarkan tag tipe.

**L17.** std::true_type.

**L18.** std::false_type.

**L19.** Tidak.

**L20.** int&.

**L21.** int.

**L22.** const int&.

**L23.** int&.

**L24.** int&&.

**L25.** int&.

**L26.** Lvalue.

**L27.** Tidak sendiri, ia menghasilkan xvalue.

**L28.** Kategori nilai yang dikodekan dalam T serta cv yang relevan.

**L29.** Tidak.

**L30.** Deduksi lvalue nonconst memberi kecocokan referensi lebih baik.

**L31.** Mengenali tipe Widget tanpa variasi cv/reference.

**L32.** Agar kandidat hanya menerima argumen yang dapat menginisialisasi member.

**L33.** 2.

**L34.** 1.

**L35.** Tidak; viability, ranking dan ordering juga menentukan.

**L36.** SignedWhole menyertakan constraint Whole dan lebih khusus.

**L37.** Base<Derived> dengan Derived mewarisi instans base tersebut.

**L38.** Saat argumen template ditentukan.

**L39.** Menyembunyikan tipe konkret di balik interface seragam.

**L40.** Tidak; bergantung callable dan implementasi.

## Solusi evaluasi

**E1.** Pertama membutuhkan constant expression; kedua dapat berjalan runtime.

**E2.** Constexpr evaluation berlaku immediate function; constinit memastikan fase inisialisasi variabel static/thread, tidak const.

**E3.** double[2] (remove_cv pada array juga menghapus kualifikasi elemen const) dan const double*.

**E4.** Yang pertama dependent discarded; nama nondependent diperiksa menurut lookup sebelum instansiasi.

**E5.** T=const int&, collapse const int&, forward lvalue memilih sink const; T=int, forward int&& memilih overload rvalue.

**E6.** Candidate U=Widget& dapat menjadi kecocokan lebih baik daripada const copy, lalu body mencoba konstruksi string yang tidak sah.

**E7.** Konsep Whole = integral, SignedWhole = Whole && is_signed_v<T>; gunakan pada dua overload parameter sama.

**E8.** Spesialisasi CRTP berbeda tipe; virtual interface memungkinkan base pointer/reference seragam ketika kontrak dan lifetime sesuai.

**E9.** Type erasure atau interface runtime; policy template cocok bila pilihan diketahui saat pembentukan tipe.

**E10.** Static asserts dan outcome overload/kontrak contoh; tidak membuktikan inlining, biaya, atau seluruh overload set.

