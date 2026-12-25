# Bab 3.1 A — Fungsi, reference dan kontrak antarmuka

Fungsi bukan hanya potongan kode yang dapat dipanggil. Setiap fungsi memiliki kontrak: apa yang boleh diberikan, apa yang dikembalikan, apakah ia memodifikasi objek, dan siapa menjaga hasil tetap hidup. Di sini kita merancang API kecil yang dapat dipahami oleh pemanggil tanpa membaca seluruh implementasi.

## CPW03.01 — Signature dan overload fungsi

Signature berasal dari signare, menandai. Dalam C++, istilah signature mempunyai definisi khusus yang berbeda menurut jenis fungsi/template/member. Untuk fungsi non-template namespace biasa, nama, parameter-type-list dan namespace relevan. Return type dan nama parameter bukan pembeda overload biasa.

Deklarasi int scale(int value); menyatakan kontrak tipe dan nama, definisi menyediakan tubuh. Deklarasi int scale(int n); merujuk fungsi yang sama, karena nama parameter tidak mempengaruhi tipe fungsi. Deklarasi double scale(int); tidak dapat menjadi overload baru berdasar return type saja.

Top-level const pada parameter by value diabaikan dalam function type. void set(int) dan void set(const int) bukan dua overload berbeda. Tetapi void read(int&) dan void read(const int&) dibedakan karena referent const berubah.

Default argument ditentukan pada deklarasi yang tersedia pada call site. Default bukan bagian tipe fungsi dan tidak membuat overload baru. Jika dua kandidat sama-sama viable karena default, panggilan dapat ambigu. Hindari kombinasi default dan overload yang tidak jelas.

Overload resolution dari bab sebelumnya memilih kandidat berdasarkan jenis argumen. Untuk member function, cv/ref qualifier juga dapat membatasi object argument. C++23 menambah explicit object parameter; bab ini menggunakan member function tradisional C++20 agar baseline luas.

## CPW03.02 — Pass by value, reference dan const reference

By value membuat parameter objek tersendiri dari argument initializer. Mengubah parameter int tidak mengubah int asli. Untuk class, inisialisasi parameter dapat melibatkan copy, move atau konstruksi langsung; pemindahan tergantung ekspresi dan tipe.

By reference menggunakan alias. Parameter T& dapat mengubah objek caller jika kontraknya mengizinkan. Parameter const T& memungkinkan pembacaan tanpa membuat salinan objek semata-mata karena passing; tetapi referent harus valid dan mungkin diubah oleh alias lain.

Pilih by value untuk tipe murah disalin atau jika fungsi memerlukan nilai miliknya sendiri; gunakan const reference untuk objek besar yang dibaca, serta nonconst reference ketika memang memodifikasi caller. "Murah" merupakan pertimbangan biaya nyata, bukan rumus universal.

Contoh:
```cpp
int incremented(int v) { return v + 1; }
void increment(int& v) { ++v; }
```
Cuplikan ini hanya mendemonstrasikan pilihan parameter, bukan kontrak arithmetic tanpa batas; caller harus memastikan nilai representabel.

Untuk pointer, pointer sendiri juga bisa dilewatkan by value; ia masih memungkinkan perubahan pointee. Reference bukan mekanisme ownership, dan const reference bukan jaminan pure function (fungsi masih bisa berinteraksi dengan state lain).

## CPW03.03 — Forwarding dan rvalue reference

Forwarding berarti meneruskan. Bedakan parameter T&& dalam non-template dengan forwarding reference yang terjadi ketika T deduced adalah cv-unqualified template type parameter sesuai aturan. T&& yang tidak memenuhi kondisi itu hanyalah rvalue reference.

Di dalam fungsi, parameter bernama x adalah lvalue expression, bahkan ketika tipe deklarasinya T&&. std::move(x) mengubah kategori menjadi xvalue sesuai tipe. `std::forward<T>`(x) mempertahankan kategori yang diwakili deduction T.

Untuk template wrapper(T&& q):
- Argumen int lvalue: T deduced int&, T&& collapse ke int&.
- Argumen const int lvalue: T deduced const int&, collapse ke const int&.
- Argumen prvalue int: T deduced int, parameter int&&; `std::forward<T>`(q) menjadi xvalue.

Reference collapsing: ketika reference-to-reference muncul melalui alias/template deduction, jika salah satu adalah &, hasil &; hanya && dengan && menghasilkan &&.

Tidak semua template perlu forwarding. Jika fungsi hanya membaca data, const reference biasanya cukup. Jika fungsi mengonsumsi kepemilikan, T&& non-template atau by value dapat lebih jelas. Jangan memanggil std::forward pada parameter berkali-kali untuk secara logis memindahkan sumber yang sama.

## CPW03.04 — Return dan lifetime reference

Return value biasa memberi hasil objek yang diinisialisasi menurut aturan C++ dan lifetime tersendiri. Return reference memberi alias ke objek yang sudah ada. Ia tidak memperpanjang lifetime objek secara otomatis.

Contoh aman: fungsi const int& first(const int (&a)[2]) yang mengembalikan a[0] hanya selama array caller masih hidup. Contoh tidak aman: mengembalikan reference ke local automatic variable. Setelah fungsi selesai, local itu telah berakhir lifetime-nya; dereference reference tersebut berbahaya.

Returning object value adalah pilihan default yang baik ketika hasil dimiliki caller, terutama karena C++17 prvalue initialization dapat membangun hasil langsung dalam storage tujuan. Jangan mengembalikan std::string_view ke string local. View adalah pinjaman, bukan pemilik karakter.

Lifetime extension punya aturan terbatas. const T& r = T{}; dapat memperpanjang temporary terkait sampai lifetime reference lokal. Tetapi const T& bad() { return T{}; } tidak memperpanjang temporary sampai caller; pada baseline C++20/23 return reference itu dangling. Jangan jalankan kode tersebut.

Jika fungsi memang mengembalikan reference, dokumentasikan pemilik, durasi valid, serta operasi yang menginvalidasi reference. Misalnya reference vector element dapat invalid ketika reallocation.

## CPW03.05 — Lambda capture

Lambda berasal dari huruf Yunani λ, digunakan dalam kalkulus lambda untuk abstraksi fungsi. Dalam C++, lambda expression membuat closure object dari tipe class unik yang tidak bernama langsung.

Capture by value [x] menyimpan salinan (atau copy dari referent untuk capture variabel reference sesuai aturan tipe). Capture by reference [&x] merujuk objek asal, dan lifetime objek asal tetap harus dijaga. [=] dan [&] adalah capture default, bukan jaminan tanpa masalah ownership.

Contoh int n=2; auto snapshot=[n]{return n;}; auto live=[&n]{return n;}; n=5; snapshot() menghasilkan 2, live() menghasilkan 5. Jika live keluar dari cakupan n, jangan panggil closure itu.

Lambda mutable memungkinkan mengubah state capture by value dalam closure; bukan mengubah objek asal. Init-capture [v=std::move(obj)] dapat mengambil ownership dengan memindahkan objek (jika tipe mendukung). Capture this menyimpan pointer; tidak menyalin seluruh objek. Capture *this (C++17) menyalin object subject to applicable copy semantics.

Periksa lifetime saat lambda disimpan atau diserahkan ke thread. C++ tidak otomatis memperpanjang semua referent capture seperti bahasa dengan garbage collection.

## CPW03.06 — Function object

Function object atau functor ialah objek yang dapat dipanggil, misalnya class dengan operator(). Ia dapat membawa keadaan dan overload. Lambda adalah bentuk closure object yang memenuhi pola callable.

Contoh struct Offset { int amount; int operator()(int x) const { return x+amount; } }; objek Offset{3} bila dipanggil dengan 7 menghasilkan 10, selama perhitungan representabel.

Generic algorithm dapat menerima callable sebagai template parameter tanpa type erasure. `std::function<R(Args...)>` adalah wrapper type-erased untuk menyimpan target yang memenuhi kontrak (termasuk CopyConstructible target yang relevan); empty std::function ketika dipanggil melempar std::bad_function_call. Type erasure menyembunyikan tipe konkrit, bukan selalu alokasi heap atau jaminan zero-overhead.

C++23 std::move_only_function mendukung callable move-only dengan kontrak berbeda, termasuk precondition target valid saat dipanggil. Jangan menganggap aturan empty call sama dengan std::function. Pilih wrapper sesuai ownership, copyability dan interface.

## CPW03.07 — Optional dan expected

Optional berarti opsional, ada atau tidak ada nilai. `std::optional<T>` sejak C++17 memuat nilai T atau keadaan disengaged. Ia cocok ketika absensi memiliki satu makna yang normal, misalnya pencarian tidak menemukan item.

Expected berarti hasil yang diharapkan. `std::expected<T,E>` sejak C++23 memuat nilai T atau error E. Gunakan ketika caller membutuhkan alasan gagal, misalnya format input salah vs angka di luar range.

Keduanya bukan pointer mentah, dan optional tidak otomatis mengalokasikan T terpisah. Operator * memerlukan nilai tersedia. value() dapat melempar bila tidak ada, sesuai kontrak tipe. Untuk expected, error() memerlukan keadaan error; jangan mengaksesnya ketika sukses.

Contoh ilustratif C++23, tidak ditandai sebagai executable fixture:
```cpp
#include <expected>

enum class ParseCode { negative };
std::expected<unsigned, ParseCode> nonnegative(int x) {
    if (x < 0)
        return std::unexpected(ParseCode::negative);
    return static_cast<unsigned>(x);
}
```
Panggil fungsi, uji has_value terlebih dahulu, kemudian pilih value atau error. Ketersediaan header dan feature-test macro tergantung implementasi pustaka C++23, bukan hanya flag compiler.

Epistemologi API: apa yang ingin diketahui caller? Jika hanya "tidak ketemu" gunakan optional. Jika ada beberapa penyebab dan tindakan berbeda, gunakan expected. Exception bisa cocok untuk skenario lain; tidak ada satu kebijakan error yang optimal untuk semua API.

## CPW03.08 — Precondition, postcondition dan noexcept

Precondition adalah syarat sebelum fungsi dijalankan; postcondition adalah jaminan setelah keberhasilan. Invariant adalah sifat yang dipertahankan di titik yang telah ditentukan. Tiga istilah ini menyusun contract, dari gagasan perjanjian.

Contoh function get(index) pada array: precondition index valid. API publik yang menerima indeks tak terkontrol sebaiknya melakukan validasi terdefinisi atau mengembalikan error, bukan hanya assert yang bisa dinonaktifkan.

Noexcept merupakan exception specification non-throwing, bukan jaminan fungsi sukses, bukan keterangan UB-free, dan bukan berarti tidak pernah menggunakan try/throw. Jika exception keluar dari fungsi noexcept, std::terminate dipanggil. Fungsi boleh menangani exception internal dan selesai normal.

Deklarasi noexcept(condition) dapat mengikuti sifat operasi yang digunakan, misalnya template wrapper noexcept(noexcept(target(...))). Operator noexcept(e) menilai apakah ekspresi berpotensi melempar menurut aturan, tidak mengevaluasi e. Jangan memberi noexcept bila implementasi dapat melempar akibat alokasi, I/O atau kontrak error yang menjanjikan exception keluar.

### Fixture C++20

Fixture ini menguji overload kategori, alias, lambda, function object dan optional. Fungsi aritmetika memakai nilai kecil dalam kontrak yang dinyatakan; tidak ada contoh dangling yang dieksekusi.

<!-- cxx20-test: cpw-functions-reference-interfaces -->
```cpp
#include <array>
#include <cassert>
#include <cstddef>
#include <functional>
#include <memory>
#include <optional>
#include <type_traits>
#include <utility>

constexpr int category(int&) noexcept { return 1; }
constexpr int category(const int&) noexcept { return 2; }
constexpr int category(int&&) noexcept { return 3; }
template<class T>
constexpr int relay(T&& v) noexcept(noexcept(category(std::forward<T>(v)))) {
    return category(std::forward<T>(v));
}
int bumped(int v) { return v + 1; } // pre: v < INT_MAX
void bump(int& v) { ++v; } // same precondition
const int& first(const std::array<int, 2>& a) noexcept { return a[0]; }

std::optional<int> find_at(const std::array<int, 2>& a,
                           std::size_t i) noexcept {
    if (i >= a.size()) return std::nullopt;
    return a[i];
}

struct Offset {
    int amount;
    int operator()(int x) const { return x + amount; } // representable sum
};
auto make_reader() {
    int local = 21;
    return [local] { return local; }; // value capture
}

int main() {
    int n = 6;
    assert(bumped(n) == 7 && n == 6);
    bump(n);
    assert(n == 7);
    const int c = 8;
    assert(relay(n) == 1);
    assert(relay(c) == 2);
    assert(relay(9) == 3);
    static_assert(noexcept(relay(1)));

    std::array<int, 2> a{11, 22};
    const int& view = first(a);
    assert(view == 11);
    a[0] = 30;
    assert(view == 30);
    assert(find_at(a, 0).value() == 30);
    assert(!find_at(a, 2));

    auto snap = [n] { return n; };
    auto live = [&n] { return n; };
    auto private_counter = [n]() mutable { return ++n; };
    n = 10;
    assert(snap() == 7 && live() == 10);
    assert(private_counter() == 8 && n == 10);
    assert(make_reader()() == 21);
    auto owner = [p = std::make_unique<int>(13)] { return *p; };
    static_assert(!std::is_copy_constructible_v<decltype(owner)>);
    assert(owner() == 13);
    Offset shift{5};
    assert(shift(3) == 8);
    std::function<int(int)> erased = shift;
    assert(erased(4) == 9);
    std::function<int()> empty;
    assert(!empty);
    bool caught = false;
    try { empty(); } catch (const std::bad_function_call&) { caught = true; }
    assert(caught);
}
```

Noexcept relay menggunakan kondisi operator noexcept pada expression yang benar-benar dipanggil. Fixture tidak membuktikan semua reference API aman; hanya kasus yang dikonstruksi dengan pemilik hidup dan batas input sesuai kontrak. C++23 expected diberikan sebagai ilustrasi, bukan klaim eksekusi aktual.

### Kredit dan batas sumber

K49 — N4950 C++23 pinned 4e4de1df8ee941255b653b61d0a62050b34cf8c9, [declarations.tex](https://github.com/cplusplus/draft/blob/n4950/source/declarations.tex) [dcl.fct], [dcl.fct.default], [dcl.ref], [dcl.init.ref]; [expressions.tex](https://github.com/cplusplus/draft/blob/n4950/source/expressions.tex) [expr.call], [expr.prim.lambda.closure], [expr.prim.lambda.capture]; [basic.tex](https://github.com/cplusplus/draft/blob/n4950/source/basic.tex) [basic.life], [class.temporary]; [utilities.tex](https://github.com/cplusplus/draft/blob/n4950/source/utilities.tex) [forward], [optional.observe], [expected.object.obs]; [exceptions.tex](https://github.com/cplusplus/draft/blob/n4950/source/exceptions.tex) [except.spec]. Rujukan template [temp.deduct.call] dan fungsi wrapper [func.wrap.func]/[func.wrap.move] diperiksa pada sumber terkait.

K50 — [CppCoreGuidelines](https://github.com/isocpp/CppCoreGuidelines/blob/master/CppCoreGuidelines.md), actual blob b4065b4d7ecb11d6e13b4e3738344452ccccc252, F.16, F.18, F.19, F.43, F.53, F.54. Pedoman desain, bukan syarat normatif. Contoh, soal dan fixture disusun mandiri. Bagian expected hanya C++23, dan K51 belum digunakan.

## Latihan bertahap

1. Apakah int f(int x) dan int f(int y) overload?
2. Apakah return type berbeda cukup untuk overload?
3. Apakah void f(int) dan void f(const int) berbeda?
4. Apakah void f(int&) dan void f(const int&) berbeda?
5. Apakah default argument bagian function type?
6. Parameter by value int diubah, apakah caller berubah?
7. Parameter int& diubah, apakah caller berubah?
8. Const reference ke vector berarti copy seluruh vector?
9. Apakah const reference memastikan pure function?
10. Apa pilihan umum untuk input int kecil?
11. Apa pilihan umum untuk vector besar yang hanya dibaca?
12. Apa syarat T&& menjadi forwarding reference?
13. Kategori ekspresi parameter bernama v bertipe int&&?
14. T deduced ketika template T&& menerima int lvalue?
15. Collapse int& &&?
16. Collapse int&& &&?
17. Apa efek langsung std::move(x)?
18. Mengapa `std::forward<T>`(v) diperlukan?
19. Apakah return reference memiliki objek baru?
20. Amankah return reference ke int local?
21. Apakah view ke string local aman?
22. const int& r=7; lifetime temporary ini bagaimana?
23. Apakah return const T& ke T{} memperpanjang ke caller?
24. Capture [x] setelah x luar berubah: mana nilai yang dibaca?
25. Capture [&x] setelah x luar berubah, x hidup?
26. Apa efek mutable pada value capture?
27. Apa yang disimpan capture this?
28. Apa risiko lambda reference yang disimpan melebihi lifetime objek?
29. Apa itu operator()?
30. Apakah std::function selalu mengalokasi?
31. Apa efek empty std::function dipanggil?
32. Apa baseline std::optional?
33. Apa baseline std::expected?
34. Kapan optional cocok?
35. Kapan expected cocok?
36. Bolehkah dereference optional disengaged?
37. Bolehkah expected.error() saat sukses?
38. Apakah noexcept menjamin fungsi selalu sukses?
39. Apa efek exception keluar dari noexcept?
40. Apakah noexcept(e) mengevaluasi e?

## Evaluasi mandiri

1. Jelaskan jenis overload F(int&), F(const int&), F(int&&) untuk mutable lvalue, const lvalue, literal int.
2. Mengapa relay tanpa std::forward memanggil overload yang tidak dimaksudkan?
3. Berikan kontrak lifetime aman untuk fungsi yang mengembalikan reference ke elemen array.
4. Jelaskan risiko return string_view ke string automatic local, berikan pengganti milik sendiri.
5. Nilai lambda snapshot, live, mutable_counter sebelum dan setelah perubahan n pada fixture.
6. Mengapa closure dengan unique_ptr tidak CopyConstructible?
7. Pilih tipe hasil untuk pencarian nama, dan parser dengan 3 error berbeda.
8. Mengapa noexcept tidak boleh digunakan pada fungsi alokasi tanpa menangani kemungkinan exception?
9. Rancang fungsi pengakses array yang menjamin tidak keluar batas, dengan representasi error.
10. Bedakan precondition, postcondition, invariant pada kontrak transfer dua nilai tanpa overflow/negatif.

## Pembahasan latihan

1. Tidak, nama parameter tidak membedakan.
2. Tidak.
3. Tidak, top-level const by value diabaikan pada function type.
4. Ya, tipe referent berbeda.
5. Tidak.
6. Tidak, parameter tersendiri.
7. Ya, melalui alias ke caller yang sah.
8. Tidak, passing reference sendiri tidak menyalin objek.
9. Tidak, fungsi masih bisa mengubah state lain.
10. By value.
11. Const reference, bila tidak perlu memiliki salinan.
12. Deduced cv-unqualified template type parameter dengan bentuk yang memenuhi aturan T&&.
13. Lvalue.
14. int&.
15. int&.
16. int&&.
17. Cast ke kategori rvalue yang sesuai; move actual terjadi bila operasi selanjutnya memindah.
18. Memulihkan kategori dan constness sesuai deduction.
19. Tidak, alias ke objek.
20. Tidak, local berakhir ketika fungsi selesai.
21. Tidak, view tidak memiliki data.
22. Temporary terikat langsung, dapat hidup selama reference lokal.
23. Tidak, baseline C++20/23 dangling.
24. Salinan saat capture.
25. Nilai baru referent.
26. Dapat mengubah field capture closure, bukan objek asal.
27. Pointer this, bukan salinan objek.
28. Dangling reference, tidak boleh dipakai.
29. Member callable operator.
30. Tidak; implementasi bisa memakai small-object storage.
31. Melempar bad_function_call.
32. C++17.
33. C++23.
34. Absensi biasa, tanpa kebutuhan rincian error.
35. Ketika penyebab error penting.
36. Tidak, precondition membutuhkan nilai.
37. Tidak, harus berada pada state error.
38. Tidak, hanya terkait exception yang keluar.
39. std::terminate.
40. Tidak, operand unevaluated.

## Pembahasan evaluasi

1. Mutable lvalue pilih int&; const lvalue pilih const int&; literal int pilih int&&.
2. Nama parameter sendiri lvalue. Tanpa forwarding, rvalue asli menjadi panggilan lvalue.
3. Caller array harus hidup sepanjang pemakaian reference; index berada dalam batas; tidak ada operasi yang mengakhiri lifetime elemen.
4. String local hancur pada return, view menunjuk storage tak lagi sah. Kembalikan std::string by value, atau dokumentasikan pinjaman dari pemilik yang dijaga caller.
5. n saat capture 7; kemudian n=10. Snapshot 7, live 10, private counter pertama 8 dan n tetap 10.
6. Closure berisi member unique_ptr yang tidak dapat disalin. Move dapat tersedia sesuai tipe closure dan member.
7. Optional untuk tidak ditemukan; `expected<Result,ErrorCode>` untuk membedakan tiga error.
8. Bila bad_alloc atau error lain keluar, noexcept memicu terminate. Gunakan kontrak potentially-throwing atau tangani exception sesuai janji API.
9. Terima array const& dan size_t i. Jika i di luar ukuran, return nullopt, selain itu return salinan nilai a[i].
10. Precondition saldo cukup dan semua perhitungan representabel, invariant saldo tidak negatif, postcondition sukses saldo asal berkurang dan tujuan bertambah dengan jumlah sama. Kegagalan harus mengikuti kontrak eksplisit, misalnya tidak mengubah saldo.
