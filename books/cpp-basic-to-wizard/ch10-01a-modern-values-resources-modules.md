# Bab 10.1 A — Nilai majemuk, kegagalan, resource dan modul

C++ modern menyediakan tipe library yang membuat sebagian pilihan desain menjadi eksplisit. Kita dapat menyatakan ada/tidaknya nilai, satu dari beberapa alternatif, atau hasil sukses/gagal, tanpa menggunakan sentinels yang mudah ambigu.

## CPW10.01 — Pair, tuple dan structured binding

Pair adalah pasangan dua komponen. Tuple menggeneralisasi pasangan ke urutan elemen berjumlah tetap dan bertipe mungkin berbeda. Dalam matematika, produk tipe menyatakan semua kombinasi nilai dari tiap komponen.

```cpp
std::pair<int, bool> flag{4, true};
std::tuple<int, std::string, double> entry{3, "sensor", 2.5};
```

std::get<0>(entry) mengakses int, std::get<1>(entry) mengakses string. Indeks dimulai dari nol dan merupakan argumen template. get<T> hanya berlaku jika T muncul tepat satu kali pada tuple yang relevan.

Structured binding (C++17) memberikan nama untuk komponen: `auto [index,name,value] = entry;`. Pada contoh lvalue entry ini, objek tersembunyi dibuat sebagai salinan, kemudian nama komponen terkait objek tersebut. `auto& [index,name,value] = entry;` mengikat pada komponen entry, sehingga perubahan dapat memengaruhi entry. Nama-nama structured binding memiliki aturan decltype khusus; jangan menyederhanakan semuanya menjadi assignment dari get.

Structured binding juga bekerja pada array dan kelas dengan struktur yang memenuhi syarat [dcl.struct.bind]; tuple-like protocol bukan satu-satunya cara. std::tie membuat tuple referensi lvalue dan bukan pemilik nilai independen. Jaga lifetime objek rujukan. Untuk entitas dengan identitas domain yang jelas, struct bernama field sering lebih informatif daripada posisi tuple.

## CPW10.02 — Optional

Optional berasal dari optional, sesuatu yang dapat ada atau tidak. std::optional<T> menyimpan objek T atau keadaan disengaged. Ia cocok bila ketiadaan merupakan hasil yang sah dan tidak memerlukan penjelasan penyebab.

Contoh pencarian sensor: nomor sensor 0 adalah nilai valid. Jika API mengembalikan 0 untuk "tidak ditemukan", pemakai tidak dapat membedakan nomor 0 asli. optional<int> menyatakan kedua keadaan secara terpisah.

`if (result)` dan has_value() menguji keberadaan, bukan kebenaran nilai T. optional<bool>{false} tetap engaged. Operator * dan -> memiliki prasyarat nilai tersedia. value() melakukan pemeriksaan dan melempar bad_optional_access jika kosong. value_or(fallback) memberi nilai cadangan (argumennya tetap dievaluasi ketika memanggil fungsi).

Optional tidak menjamin bebas dari alokasi dinamis dalam T. Pembungkus menyimpan nilai di dalam objek optional, sedangkan T mungkin memiliki alokasi sendiri. Jangan menyimpan referensi langsung lewat optional<T&> pada C++23; gunakan representasi yang sah seperti pointer non-owning atau reference_wrapper, dengan lifetime jelas.

## CPW10.03 — Variant dan visitation

Variant merepresentasikan satu alternatif dari himpunan tipe yang diketahui compile time. Misalnya variant<int, std::string> dapat menyimpan sebuah int atau string. Ini mirip tipe sum yang telah dipelajari.

`std::visit` menjalankan visitor dengan alternatif aktif. Visitor harus valid untuk seluruh alternatif (atau seluruh kombinasi jika banyak variant) sesuai ketentuan value category dan tipe hasil overload visit. Pada kasus return type deduksi biasa, hasil alternatif harus memiliki tipe dan value category sama. Overload dengan return R eksplisit memakai aturan INVOKE<R>.

std::get<T>(v) membutuhkan T unik dan melempar bad_variant_access jika alternatif aktif berbeda. std::get_if<T>(&v) dapat mengembalikan pointer jika cocok atau null jika tidak. index() memberi posisi alternatif aktif.

variant bisa valueless_by_exception dalam kondisi tertentu, misalnya exception saat perpindahan alternatif. Tidak setiap exception memicu keadaan ini dan program tidak boleh bergantung pada kemunculannya untuk semua jenis assignment. std::visit melempar bad_variant_access bila input valueless. std::monostate dapat dipakai sebagai alternatif kosong normal, berbeda dari keadaan valueless akibat exception.

## CPW10.04 — Expected C++23

std::expected<T,E> adalah abstraksi nilai sukses T atau galat E. Tidak seperti optional, ia menyatakan penyebab kegagalan. Tidak seperti variant yang hanya memuat alternatif umum, expected memiliki makna sukses/gagal dan operasi observasi/komposisi khusus.

Contoh pembagian integer yang valid jika penyebut positif dan pembilang nonnegatif. Kegagalan dapat berjenis invalid_numerator atau invalid_denominator. API memeriksa syarat sebelum melakukan pembagian, sehingga penyebut nol tidak dievaluasi.

`has_value()` atau konversi bool menguji sukses. Operator * mensyaratkan sukses. error() mensyaratkan keadaan gagal. value() pada gagal melempar bad_expected_access<E> dengan ketentuan tipe E yang berlaku. expected<void,E> mewakili operasi sukses tanpa payload atau gagal dengan E.

Expected menjamin keadaan sukses atau gagal tanpa ketiga valueless. Namun operasi pembentukan atau akses masih bisa melempar berdasarkan jenis yang dipakai. Expected bukan pengganti seluruh exception dan tidak otomatis menangkap exception dari operasi pemakai.

Operasi monadic C++23 and_then menerapkan fungsi yang mengembalikan expected dengan tipe error yang sama jika sukses, atau meneruskan error. Transform mengubah payload ketika sukses; or_else menangani kegagalan dan transform_error memetakan error sesuai kontraknya. Dukungan library bisa berbeda antara basic expected dan monadic operations; periksa feature-test macro dan kompilasi aktual, bukan hanya flag -std=c++23.

<!-- cxx23-test: cpw10-expected-result -->
```cpp
#include <cassert>
#include <expected>
enum class Err { numerator, denominator };
std::expected<int,Err> divide_nonnegative(int x, int y) {
    if (x < 0) return std::unexpected(Err::numerator);
    if (y <= 0) return std::unexpected(Err::denominator);
    return x/y;
}
int main() {
    auto good = divide_nonnegative(7,3);
    auto zero = divide_nonnegative(0,3);
    auto bad = divide_nonnegative(7,0);
    auto negative = divide_nonnegative(-2,3);
    assert(good && *good == 2);
    assert(zero && *zero == 0);
    assert(!bad && bad.error() == Err::denominator);
    assert(!negative && negative.error() == Err::numerator);
    try { (void)bad.value(); }
    catch (std::bad_expected_access<Err> const& e) {
        assert(e.error() == Err::denominator);
        return 0;
    }
    return 1;
}
```

Fixture hanya memakai expected dasar; belum menguji operasi monadic. Ia memerlukan standard library yang benar-benar menyediakan header dan API expected (C++23). Run harus digolongkan unsupported jika toolchain yang dipakai belum mendukung fitur, bukan dianggap lulus. Versi compiler saja tidak menentukan library yang dipakai.

## CPW10.05 — Error code

std::error_code memuat nilai integer dan error_category. Kesamaan dua kode ditentukan dari nilai dan kategori, bukan angka mentah. Kode dari API yang berbeda dapat mempunyai angka sama dengan arti berbeda.

std::error_condition memberi representasi kondisi portabel; perbandingan code terhadap condition memakai mekanisme equivalence kategori. std::errc menyatakan kondisi umum seperti invalid_argument. Gunakan make_error_code atau make_error_condition sesuai jenis yang diinginkan.

Konversi bool error_code menguji code.value()!=0; default constructed error_code mempunyai nilai nol. Ini bukan sama dengan bool expected: expected true berarti sukses, error_code true berarti galat nonzero. Tulis kontrak pengecekan dengan jelas.

Jika kategori custom digunakan, objek error_category harus mempunyai lifetime mencukupi seluruh error_code yang merujuknya. Jangan menafsirkan tekstual message sebagai API stabil atau angka errno tertentu lintas OS. Untuk error handling tanpa exception, pastikan resource tetap dilepas, galat diteruskan, dan tidak diabaikan.

## CPW10.06 — Allocation dan polymorphic memory resources

*Resource* adalah sumber daya yang diperlukan program, termasuk penyimpanan. Allocator memediasi perolehan/pelepasan storage menurut kontraknya. C++17 menyediakan std::pmr::memory_resource, antarmuka runtime untuk alokasi/dealokasi.

Container std::pmr::vector<int> dapat memakai polymorphic_allocator terkait resource tertentu. Strategi resource dapat diubah saat konstruksi container tanpa mengubah tipe container PMR. Ini berbeda dari memilih tipe allocator via class template biasa.

Monotonic buffer resource dapat memakai buffer awal lalu resource upstream. Dealokasi individual tidak melepaskan alokasi seperti heap biasa; release() atau destructor resource mengembalikan storage upstream dan mereset resource sesuai kontrak. Objek yang menggunakan storage harus dihancurkan atau tidak lagi digunakan sebelum resource dilepas; resource bukan pemilik lifetime seluruh objek C++ yang ditempatkan di storage tersebut.

Contoh buffer lokal memerlukan urutan: buffer dibuat, resource dibuat, vector dibuat. Destructor berjalan terbalik: vector, resource, buffer. Bila resource berakhir sebelum vector, allocator dapat menunjuk resource tidak hidup. Jangan mengembalikan container yang merujuk resource lokal dari fungsi itu.

Upstream null_memory_resource dapat menolak alokasi ketika buffer habis. Ukuran yang dibutuhkan termasuk alignment dan overhead; jangan menyimpulkan jumlah byte aktual dari ukuran buffer saja. Resource monotonic bukan jaminan thread safety atau nol latency; ukur sesuai penggunaan.

## CPW10.07 — Type-erased function wrapper

std::function<R(Args...)> menyembunyikan tipe callable di balik call signature. Pemakai dapat menyimpan fungsi bebas, lambda yang menangkap state, atau function object yang memenuhi persyaratan.

std::function adalah wrapper copyable; callable target yang disimpan harus memenuhi syarat konstruksi termasuk copy. Lambda dengan unique_ptr hasil move-capture biasanya move-only dan tidak bisa disimpan langsung ke std::function. C++23 menyediakan std::move_only_function untuk target yang dapat dipindahkan, dengan variasi cv/ref/noexcept pada signature. Periksa dukungan library sebelum menggunakannya.

std::function kosong menghasilkan bad_function_call jika dipanggil. Jangan memakai aturan itu untuk move_only_function: invocation kosong melanggar prasyaratnya. Uji `if (f)` terlebih dahulu.

Wrapper dapat memiliki callable yang memegang pointer atau reference ke objek lain. Menyalin wrapper tidak otomatis memperpanjang umur objek yang dirujuk. Lambda capture by reference tetap dapat dangling. Gunakan capture by value atau ownership yang sesuai kebutuhan.

### Praktikum: abstraksi nilai dan resource

<!-- cxx20-test: cpw10-values-errors-pmr -->
```cpp
#include <array>
#include <cassert>
#include <cstddef>
#include <functional>
#include <memory_resource>
#include <optional>
#include <string>
#include <system_error>
#include <tuple>
#include <type_traits>
#include <utility>
#include <variant>
#include <vector>

std::optional<int> find_number(bool found) {
    if (found) return 0;
    return std::nullopt;
}

int main() {
    std::tuple<int,std::string,double> entry{3,"meter",2.5};
    auto [i,name,value] = entry;
    i = 8;
    assert(i==8 && std::get<0>(entry)==3 && name=="meter" && value==2.5);
    auto& [ri,rname,rv] = entry;
    ri=9; rname="probe"; rv=4.0;
    assert(std::get<0>(entry)==9 && std::get<1>(entry)=="probe");
    assert(std::get<2>(entry)==4.0);
    auto present = find_number(true);
    auto absent = find_number(false);
    assert(present && *present==0);
    assert(!absent && absent.value_or(-1)==-1);
    std::optional<bool> not_true{false};
    assert(not_true.has_value() && !*not_true);

    using Value = std::variant<int,std::string>;
    auto score = [](Value const& v) {
        return std::visit([](auto const& x) -> std::size_t {
            if constexpr (std::is_same_v<std::remove_cvref_t<decltype(x)>,int>)
                return x >= 0 ? static_cast<std::size_t>(x) : 0;
            else return x.size();
        }, v);
    };
    Value item = 5;
    assert(item.index()==0 && score(item)==5);
    item = std::string("xyz");
    assert(item.index()==1 && score(item)==3);
    assert(std::get_if<int>(&item)==nullptr);
    assert(std::get_if<std::string>(&item)!=nullptr);

    std::error_code ec = std::make_error_code(std::errc::invalid_argument);
    assert(ec && ec==std::errc::invalid_argument);
    assert(ec.category()==std::generic_category());
    std::error_code other(ec.value(), std::system_category());
    assert(ec!=other);
    ec.clear(); assert(!ec);

    alignas(std::max_align_t) std::array<std::byte,1024> storage{};
    std::pmr::monotonic_buffer_resource pool(
        storage.data(), storage.size(), std::pmr::null_memory_resource());
    {
        std::pmr::vector<int> data(&pool);
        // Small bounded allocation; the fixture checks success on CI hosts.
        data.reserve(8);
        for(int n=0;n<8;++n) data.push_back(n*n);
        assert(data.size()==8 && data.back()==49);
        assert(data.get_allocator().resource()==&pool);
    }
    pool.release();

    std::function<int(int)> f = [base=7](int x){return base+x;};
    auto copied=f;
    assert(copied(3)==10);
    f=nullptr; assert(!f && copied(3)==10);
    try { (void)f(3); }
    catch(std::bad_function_call const&) { return 0; }
    return 1;
}
```

Buffer 1024 menyediakan ruang cukup pada lingkungan yang diuji, bukan klaim standar tentang strategi alokasi vector. Program sengaja memakai null upstream agar alokasi yang melebihi kapasitas tidak tersembunyi; jika library mengambil strategi berbeda dan kehabisan buffer, fixture harus gagal atau disesuaikan dengan kontrak lingkungan. Release dilakukan setelah vector hancur.

## CPW10.08 — Modul, unit terjemahan dan dukungan build

Modul C++20 memisahkan deklarasi yang diekspor, implementation unit, dan hubungan import. Unit modul adalah translation unit yang mengandung module declaration. Named module dapat terdiri dari beberapa unit, termasuk satu primary interface unit dan partition yang sesuai aturan.

Ilustrasi tiga file berikut adalah kode sumber contoh, bukan fixture CI: tidak mengklaim build modul telah dilakukan.

```cpp
// geometry.cppm (interface)
export module geometry;
export int rectangle(int w, int h);

// geometry.cpp (implementation)
module geometry;
int rectangle(int w, int h) { return w*h; }

// main.cpp
import geometry;
int main() { return rectangle(3,4)==12 ? 0 : 1; }
```

Jangan gabungkan ketiga blok tersebut dalam satu file; komentar menandai unit terpisah. Antarmuka harus diproses sebelum importer. Compiler/build system lazimnya menghasilkan binary module interface atau artefak sejenis; representasi file dan opsi tidak ditentukan standar C++. File object juga tetap perlu link.

Import bukan substitusi tekstual header biasa. Pemisahan nama exported dan reachable memiliki aturan khusus; modul juga bukan ABI distribusi universal. Perubahan definisi interface atau compiler/flag dapat menuntut rebuild artefak dependency. Header unit dan C++23 import std adalah fitur berbeda dengan kompatibilitas toolchain tersendiri. Cek dukungan compiler, standard library dan build system yang benar-benar dipakai sebelum migrasi.

Sumber K49 N4950 [dcl.struct.bind], [pair.astuple], [tuple], [tuple.elem], [tuple.creation], [optional.general], [optional.observe], [variant.general], [variant.status], [variant.get], [variant.visit], [expected.general], [expected.object.obs], [expected.object.monadic], [expected.void], [syserr.errcode], [syserr.errcondition], [syserr.errcat], [syserr.compare], [mem.res.class], [mem.poly.allocator.mem], [mem.res.monotonic.buffer], [func.wrap.func], [func.wrap.func.inv], [func.wrap.move.class], [module.unit], [module.interface], [module.import], [module.reach]. Pinned source files utilities.tex, declarations.tex, diagnostics.tex, memory.tex, modules.tex. K50 E.27 mengingatkan pemakaian error code yang sistematis, T.49 memberi pertimbangan type erasure. Contoh, kontrak dan latihan adalah orisinal.


## Latihan bertahap

**L1.** Pair berapa komponen?

**L2.** Tuple dapat menyimpan tipe berbeda?

**L3.** Indeks get pertama?

**L4.** get<T> pada tuple<int,int> valid?

**L5.** Structured binding auto dari lvalue tuple mengubah sumber jika nama diubah?

**L6.** Structured binding auto&?

**L7.** std::tie menyimpan apa?

**L8.** Mengapa struct bernama kadang lebih baik?

**L9.** Optional<int>{0} engaged?

**L10.** Optional<bool>{false} dalam if optional?

**L11.** Akses *optional kosong?

**L12.** value() pada optional kosong?

**L13.** value_or(-1) untuk empty optional<int>?

**L14.** Apakah optional menyimpan error reason terpisah?

**L15.** Optional<T&> valid C++23?

**L16.** Variant<int,string> menyimpan berapa alternatif normal?

**L17.** index() untuk string pada variant<int,string>?

**L18.** get_if<int> saat string aktif?

**L19.** get<int> saat string aktif?

**L20.** std::visit visitor harus valid pada alternatif apa?

**L21.** valueless_by_exception sama dengan monostate?

**L22.** Expected bool true berarti apa?

**L23.** Expected<int,Err> dengan nilai 0 sukses?

**L24.** divide_nonnegative(7,3)?

**L25.** divide_nonnegative(7,0)?

**L26.** divide_nonnegative(-2,3)?

**L27.** error() ketika expected sukses?

**L28.** Expected<void,E> berguna kapan?

**L29.** Apa and_then expected?

**L30.** Error_code bool true berarti apa?

**L31.** Dua error_code dengan angka sama dan kategori berbeda sama?

**L32.** Error_condition memberi apa?

**L33.** Resource PMR memediasi apa?

**L34.** Monotonic deallocate individual melepas storage langsung?

**L35.** Urutan kehancuran buffer, pool dan vector?

**L36.** Resource lokal boleh berakhir sebelum container yang menggunakannya?

**L37.** std::function kosong dipanggil?

**L38.** move_only_function kosong dipanggil?

**L39.** Capture reference memperpanjang lifetime?

**L40.** Apakah file modul BMI portabel antar compiler?

## Evaluasi mandiri

**E1.** Jelaskan perbedaan auto [x,y]=p dan auto& [x,y]=p pada pair lvalue.

**E2.** Rancang hasil pencarian dengan nomor 0 valid dan ketiadaan.

**E3.** Variant<int,string> menerima visitor hanya untuk int. Mengapa tidak cukup?

**E4.** Bedakan valueless_by_exception, monostate dan nullopt.

**E5.** Mengapa expected cocok untuk parsing dengan beberapa kategori error?

**E6.** Beri kesalahan penggunaan bool error_code vs bool expected.

**E7.** Jelaskan alasan resource lifetime harus lebih panjang daripada vector PMR.

**E8.** Cara menguji monotonic buffer tidak fallback ke heap?

**E9.** Lambda menangkap unique_ptr by move, perlu wrapper move-only. Apa pilihan?

**E10.** Apa dependency yang harus diproses untuk build geometry module?

## Solusi latihan

**L1.** Dua.

**L2.** Ya.

**L3.** 0.

**L4.** Tidak, T muncul dua kali.

**L5.** Tidak, mengacu pada salinan tersembunyi.

**L6.** Mengacu pada sumber.

**L7.** Referensi lvalue.

**L8.** Arti field jelas tanpa mengandalkan posisi.

**L9.** Ya.

**L10.** true, karena engaged.

**L11.** Melanggar prasyarat; periksa dulu.

**L12.** Melempar bad_optional_access.

**L13.** -1.

**L14.** Tidak.

**L15.** Tidak.

**L16.** Satu aktif.

**L17.** 1.

**L18.** nullptr.

**L19.** bad_variant_access.

**L20.** Semua kombinasi alternatif yang relevan.

**L21.** Tidak.

**L22.** Sukses/has_value.

**L23.** Ya.

**L24.** Sukses 2.

**L25.** Err::denominator.

**L26.** Err::numerator.

**L27.** Melanggar prasyarat.

**L28.** Operasi tanpa payload sukses namun dapat gagal.

**L29.** Komposisi fungsi expected pada keadaan sukses dengan error type sama.

**L30.** Nilai galat nonzero.

**L31.** Tidak.

**L32.** Representasi kondisi yang dapat dibandingkan lewat equivalence kategori.

**L33.** Alokasi dan dealokasi storage.

**L34.** Tidak.

**L35.** Vector, pool, buffer.

**L36.** Tidak jika container masih membutuhkan resource/storage.

**L37.** bad_function_call.

**L38.** Melanggar prasyarat target tersedia.

**L39.** Tidak otomatis.

**L40.** Tidak dijamin standar.

## Solusi evaluasi

**E1.** Auto membuat hidden object salinan, nama mengacu komponennya; auto& mengikat komponen asli.

**E2.** std::optional<int>: 0 engaged berarti nomor 0, nullopt berarti tidak ditemukan.

**E3.** std::visit mengharuskan ekspresi valid pada setiap alternatif yang mungkin aktif.

**E4.** Valueless adalah keadaan exceptional variant; monostate alternatif normal; nullopt disengaged optional.

**E5.** Payload sukses T terpisah dari E; penyebab tidak harus dikodekan ke sentinel T.

**E6.** if(ec) berarti ada kode nonzero, sedangkan if(expected) berarti sukses; membalik salah satunya menukar alur.

**E7.** Allocator merujuk resource, storage berasal darinya; destructor vector masih harus menghancurkan elemen dan memanggil allocator.

**E8.** Berikan null_memory_resource upstream; jika buffer kurang, alokasi gagal. Jangan mengklaim jumlah byte tepat tanpa ukur.

**E9.** std::move_only_function C++23 jika didukung, atau template/owner yang sesuai; std::function memerlukan copyable target.

**E10.** Primary interface dahulu, implementation dan importer sesuai dependency, lalu object code dilink. Format dan flag bergantung toolchain.

