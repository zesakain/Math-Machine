# Bab 14.1 A — Build, ABI, diagnostics dan debugging

Program yang benar dalam satu file belum tentu tetap benar ketika dibuat menjadi library. Kita perlu mengenali tahap build, batas antarmuka, dan bukti yang tersedia ketika masalah terjadi.

## CPW14.01 — Separate compilation, header, module dan ODR

*Compile* berasal dari bahasa Latin compilare, dalam pemakaian modern berarti mengolah sumber menjadi bentuk yang dapat digunakan. *Translation unit* (TU) adalah satu unit sumber yang diterjemahkan setelah pengolahan preprocessing yang relevan. Header yang disertakan melalui include menjadi bagian TU pemakainya.

Perhatikan tiga file kecil berikut. Ini contoh proyek manual, bukan fixture multi-TU yang sudah dijalankan.

```text
// scale.hpp
#ifndef SCALE_HPP
#define SCALE_HPP
int scale(int x);
#endif

// scale.cpp
#include "scale.hpp"
int scale(int x) { return 3 * x; }

// main.cpp
#include "scale.hpp"
#include <cassert>
int main() { assert(scale(7) == 21); }
```

Langkah pemisahan kerja:

1. Header memberi deklarasi: nama, tipe parameter dan tipe hasil.
2. Compiler menerjemahkan scale.cpp menjadi object file.
3. Compiler menerjemahkan main.cpp menjadi object file.
4. Linker menghubungkan referensi scale dari main dengan definisi library.

Perintah ilustratif untuk GCC pada lingkungan POSIX:

```text
g++ -std=c++20 -c scale.cpp -o scale.o
g++ -std=c++20 -c main.cpp -o main.o
g++ main.o scale.o -o scale-demo
./scale-demo
```

Domain scale contoh dibatasi agar perkalian tidak melebihi rentang int. Untuk API nyata, kontrak itu perlu ditegaskan atau operasi perlu dicek.

Jika object scale.o hilang, deklarasi tetap memberi compiler informasi tipe, tetapi linker umumnya tidak menemukan implementasi. Jika header dan implementasi mendeklarasikan signature yang tidak cocok, kita dapat memiliki dua fungsi berbeda atau kesalahan diagnosis. Karena itu implementation file memasukkan header miliknya sendiri.

*One Definition Rule* (ODR) adalah aturan C++ mengenai jumlah dan kesetaraan definisi. Dalam satu TU, suatu item yang dapat didefinisikan tidak boleh didefinisikan dua kali. Beberapa entitas seperti inline function dan class dapat memiliki definisi di beberapa TU apabila seluruh syarat ODR berlaku, termasuk kesetaraan token dan lookup yang relevan. Definisi yang melekat pada named module memiliki aturan tersendiri.

Include guard mencegah pengulangan header dalam TU yang sama, bukan pelanggaran ODR antar-TU. Menaruh definisi fungsi biasa dengan external linkage pada header yang dipakai dua TU dapat melanggar ODR. Tidak semua pelanggaran ODR wajib didiagnosis; lolos linker tidak membuktikan program sah.

<!-- cxx20-test: cpw14-inline-header-semantics -->
```cpp
#include <cassert>

inline constexpr int rate = 3;
inline constexpr int scale_small(int value) {
    return value * rate;
}
static_assert(scale_small(7) == 21);
int main() {
    assert(scale_small(-4) == -12);
}
```

Fixture ini memeriksa nilai fungsi inline dalam satu TU. Ia bukan pengujian ODR lintas TU.

*C++ module* adalah organisasi deklarasi berdasarkan unit modul dan impor; bukan sekadar header dengan nama baru. Contoh interface named module:

```text
export module scale;
export constexpr int triple(int x) { return 3 * x; }
```

Pemakai menggunakan import scale; setelah interface disiapkan oleh toolchain. Build graph harus mengetahui dependency modul. Format artefak modul, scanning dependency, dan dukungan compiler tidak seragam. Contoh sintaks di atas belum dibangun sebagai proyek modul.

**Landasan pengetahuan.** ODR adalah aturan bahasa. Berhasil link adalah observasi toolchain, bukan pembuktian ODR. Pisahkan fakta normatif dari hasil eksperimen.

## CPW14.02 — CMake target interface

*Target* adalah sasaran build seperti executable atau library. *Interface* di sini berarti syarat yang harus diketahui pemakai target. CMake menghasilkan sistem build; Ninja atau Make dapat menjalankan build tersebut. CMake bukan compiler.

Kita dapat mengatur proyek scale tadi dengan struktur:

```text
CMakeLists.txt
include/scale.hpp
src/scale.cpp
src/main.cpp
```

Contoh CMake 3.30, disediakan untuk pembelajaran manual, belum dijalankan:

```text
cmake_minimum_required(VERSION 3.30)
project(ScaleStudy LANGUAGES CXX)
add_library(scale STATIC src/scale.cpp)
target_include_directories(scale PUBLIC include)
target_compile_features(scale PUBLIC cxx_std_20)
add_executable(scale_demo src/main.cpp)
target_link_libraries(scale_demo PRIVATE scale)
enable_testing()
add_test(NAME scale_demo COMMAND scale_demo)
```

PRIVATE memberi properti build target itu saja. PUBLIC memberi properti build target dan usage requirement kepada pemakainya. INTERFACE menyatakan usage requirement saja. Ketiganya berlaku pada properti yang dibangun oleh perintah target terkait; perilaku link static library dapat tetap membutuhkan link dependency transitif meskipun detail compile-nya PRIVATE.

Mengapa include path scale PUBLIC? Pemakai termasuk scale_demo membaca header scale. Mengapa link dari executable PRIVATE? Kita tidak merancang executable ini sebagai interface library bagi target lainnya.

Contoh pemisahan:

- Header membutuhkan C++20: letakkan compile feature pada PUBLIC atau INTERFACE sesuai target.
- Warning lint internal library: PRIVATE agar tidak memaksakan warning policy pada customer.
- Dependency yang muncul pada signature public: deklarasikan syarat pemakai secara tepat, bukan menyembunyikannya dalam set global.

Perintah ilustratif:

```text
cmake -S . -B build -G Ninja -DCMAKE_BUILD_TYPE=Debug
cmake --build build
ctest --test-dir build --output-on-failure
```

Ninja harus tersedia. Build type di atas cocok dengan generator konfigurasi tunggal; generator multi-config memerlukan pemilihan konfigurasi. Build tree dapat memiliki cache; gunakan build directory terpisah saat membandingkan compiler atau flags.

**Landasan pengetahuan.** Diagram dependency dan properti target membantu memeriksa alasan build. Sekadar berhasil pada mesin penulis tidak menjamin paket dapat dikonsumsi dari environment bersih.

## CPW14.03 — ABI, library visibility dan versioning

API adalah *application programming interface*: kontrak sumber yang dipakai programmer. ABI adalah *application binary interface*: aturan interaksi object code, termasuk representasi data, calling convention, simbol, dan pengelolaan exception yang relevan.

Dua library dapat menyediakan API dengan nama sama tetapi tidak binary compatible. Misalnya, perubahan anggota struct yang diekspos dapat mengubah offset field yang sudah dikompilasi ke program client.

Sebuah ABI platform menentukan aspek yang tidak dipatok universal oleh standar C++. Dokumen Itanium C++ ABI mendeskripsikan layout, virtual table, mangling dan convention bagi platform yang mengadopsinya. Jangan menyamakan semua platform dengan ABI tersebut.

*Name mangling* mengubah nama sumber menjadi bentuk simbol yang dapat membedakan karakteristik fungsi dan tipe. Language linkage extern "C" berguna untuk antarmuka C sesuai implementasi, tetapi tidak membuat tipe C++ seperti std::string langsung cocok sebagai kontrak lintas compiler.

Pilih antarmuka lintas binary dengan perhatian pada:

1. Tipe dan ukuran yang disepakati.
2. Calling convention dan export symbol.
3. Siapa mengalokasikan dan siapa melepaskan objek.
4. Bagaimana kegagalan disampaikan.
5. Versi yang dapat diterima caller.

Visibility mengatur simbol yang terlihat di luar unit/library pada toolchain tertentu. GCC menyediakan pengaturan seperti -fvisibility; atribut export/import berbeda antarplatform. Menyembunyikan simbol internal tidak memperbaiki kontrak lifetime yang keliru. Versioning pun perlu kebijakan: perubahan API dan ABI harus dibedakan, serta kompatibilitas lama diuji dengan konsumen lama, bukan diasumsikan.

Contoh kontrak data portabel memiliki versi dan encoding eksplisit. Fixture berikut menulis dua octet dalam urutan tinggi-rendah. Ia menguji format data dengan asumsi CHAR_BIT=8 dan keberadaan uint16_t, bukan binary ABI nyata.

<!-- cxx20-test: cpw14-versioned-wire-format -->
```cpp
#include <array>
#include <cassert>
#include <climits>
#include <cstdint>
#include <optional>
static_assert(CHAR_BIT == 8);

using Packet = std::array<unsigned char, 3>;
Packet encode(std::uint16_t n) {
    return {1, static_cast<unsigned char>(n >> 8),
            static_cast<unsigned char>(n & 0xffu)};
}
std::optional<std::uint16_t> decode(Packet p) {
    if (p[0] != 1) return std::nullopt;
    const auto hi = static_cast<unsigned>(p[1]);
    const auto lo = static_cast<unsigned>(p[2]);
    return static_cast<std::uint16_t>((hi << 8) | lo);
}
int main() {
    auto p = encode(0x1234u);
    assert(p[1] == 0x12u && p[2] == 0x34u);
    assert(decode(p).value() == 0x1234u);
    p[0] = 2;
    assert(!decode(p));
}
```

**Landasan pengetahuan.** Format eksplisit mengurangi asumsi tentang layout mesin. Kompatibilitas ABI tetap membutuhkan bukti binary target yang sesuai; satu roundtrip format tidak membuktikannya.

## CPW14.04 — Warnings dan static checks

*Diagnostic* berasal dari akar Yunani yang berkaitan dengan membedakan atau mengenali. Compiler diagnosis melaporkan kondisi yang ditemukan saat menerjemahkan program. Warning tidak selalu berarti program melanggar standar; ia dapat menunjukkan pola berisiko.

GCC dan Clang memiliki kelompok warning termasuk -Wall dan -Wextra. GCC -Wpedantic berguna memeriksa sebagian penyimpangan dari dialect standar. -Werror dapat mengubah warning menjadi error build. Flag tertentu memiliki arti, dukungan atau keluaran berbeda antarversi.

Contoh latihan manual:

```text
g++ -std=c++20 -Wall -Wextra -Wpedantic -O0 -g main.cpp
clang++ -std=c++20 -Wall -Wextra -Wpedantic -O0 -g main.cpp
```

Tidak ada klaim bahwa perintah di atas telah dijalankan untuk proyek manual. Pada proyek produksi, rekam compiler, versi, konfigurasi, dan diagnostic asli.

Static analysis memeriksa program tanpa harus menjalankan setiap input. Compiler warning, clang-tidy dan analyzer aliran data dapat memberi bukti berbeda. False positive berarti alat melaporkan dugaan yang ternyata bukan masalah dalam kontrak; false negative berarti masalah nyata tidak terdeteksi. Jangan menghilangkan warning tanpa menjelaskan alasan.

static_assert memeriksa kondisi konstan saat kompilasi. Atribut nodiscard mendorong diagnosis ketika hasil penting diabaikan; ia tidak otomatis mencegah semua salah pakai.

<!-- cxx20-test: cpw14-static-contract -->
```cpp
#include <cassert>
#include <optional>
#include <type_traits>
[[nodiscard]] constexpr std::optional<unsigned>
halve_even(unsigned n) {
    if (n % 2 != 0) return std::nullopt;
    return n / 2;
}
static_assert(halve_even(12).value() == 6);
static_assert(!halve_even(3));
static_assert(std::is_same_v<decltype(halve_even(0)),
                             std::optional<unsigned>>);
int main() {
    auto result = halve_even(24);
    assert(result && *result == 12);
}
```

Static assertion berlaku pada kondisi yang tertulis; runtime assertion menguji eksekusi yang benar-benar ditempuh. Program ini tidak membuktikan analyzer bebas false negative.

## CPW14.05 — Debugger dan lifetime bugs

*Debugging* adalah proses mencari dan memperbaiki penyebab cacat. Debugger dapat menghentikan eksekusi, memeriksa frame, dan melihat nilai yang tersedia. Breakpoint adalah titik penghentian yang dipilih. Backtrace menampilkan rantai frame aktif, sesuai informasi yang dapat dipulihkan debugger.

Prosedur manual untuk GDB:

```text
g++ -std=c++20 -g -O0 demo.cpp -o demo
gdb ./demo
break main
run
next
print variable_name
backtrace
quit
```

Nama variable_name harus diganti dengan variabel yang berada dalam scope. Perintah ini adalah panduan; tidak ada sesi GDB aktual dalam fixture. Build optimized dapat menghapus variabel, menggabungkan instruksi atau melakukan inlining.

Kesalahan lifetime sulit dikenali bila angka alamat masih sama. Pointer, reference, iterator dan string_view bukan bukti bahwa objek yang dirujuk masih hidup. Vector reallocation dapat membatalkan pointer/reference ke elemen. Membaca pointer yang telah tidak valid bukan cara yang aman untuk menguji apakah masih dapat dipakai.

Kasus perbaikan: simpan salinan nilai sebelum operasi yang dapat mengubah storage. Bila identitas stabil dibutuhkan, pilih representation dengan kontrak identitas yang sesuai, bukan hanya indeks tanpa dokumentasi.

<!-- cxx20-test: cpw14-owning-snapshot -->
```cpp
#include <cassert>
#include <string>
#include <vector>

int main() {
    std::vector<std::string> names{"Lima"};
    const std::string snapshot = names.at(0);
    names.clear();
    names.push_back("Baru");
    assert(snapshot == "Lima");
    assert(names.at(0) == "Baru");
}
```

Salinan snapshot hidup secara independen dari elemen vector. Tidak ada invalid pointer yang dibuat atau dibaca dalam test ini.

**Cara diagnosis.** Pertama reproduksi masalah dengan input minimal. Lalu identifikasi operasi yang mengubah owner atau lifetime. Cari kontrak invalidation di dokumentasi. Perbaiki sumber ownership, bukan hanya mengubah alamat. Setelah itu tambahkan test yang mengecek hasil semantik. Satu breakpoint yang kebetulan tidak crash bukan bukti keberhasilan.


## Latihan (40 soal)

1. Apa TU?
2. Apa fungsi header deklarasi?
3. Apa yang menghubungkan referensi dengan definisi object?
4. Apakah include guard mencegah multiple definition antar-TU?
5. Apakah semua pelanggaran ODR wajib didiagnosis?
6. Mengapa src sendiri memasukkan header public?
7. Apa fungsi export module?
8. Apa batas fixture inline single TU?
9. Apa target CMake?
10. Apa PRIVATE pada compile options?
11. Apa PUBLIC?
12. Apa INTERFACE?
13. Header memakai feature C++20. Scope tepat bila library juga membutuhkannya?
14. Warning internal library?
15. Apa fungsi ctest?
16. Kenapa gunakan build directory terpisah?
17. Apa ABI?
18. Apa API?
19. Apakah C++ menjamin layout kelas sama pada semua platform?
20. Apa perubahan field public struct berpotensi lakukan?
21. Apa name mangling?
22. Apakah extern C membuat std::string menjadi data C portabel?
23. Kenapa version byte diperlukan dalam format contoh?
24. Byte 1 dan 2 adalah 0x01 dan 0x02. Nilai yang dipulihkan?
25. Apa warning compiler?
26. Apakah -Wall mengaktifkan semua warning?
27. Apa -Werror?
28. Apa static analysis?
29. Apa false positive?
30. Apa false negative?
31. halve_even(18) menghasilkan?
32. halve_even(19) menghasilkan?
33. Apa breakpoint?
34. Apa backtrace?
35. Apa arti optimized out?
36. Kapan vector reference dapat batal?
37. Apakah alamat sama membuktikan lifetime sama?
38. Mengapa string_view tidak menggantikan owner?
39. Kenapa snapshot string disalin sebelum clear?
40. Apa langkah setelah memperbaiki lifetime bug?

## Evaluasi (10 soal)

1. Dua TU memasukkan header yang berisi fungsi external linkage non-inline. Include guard ada. Apa risiko dan solusi?
2. Main dikompilasi tapi link gagal menemukan scale. Langkah pemeriksaan?
3. Library public header memakai C++20 dan internal warning-only flags. Pilih scope.
4. Kenapa PRIVATE static dependency masih dapat dibutuhkan pada link consumer?
5. Mengganti layout class yang melintasi DLL berarti customer source tetap compile. Apakah binary lama aman?
6. Packet {1,0xAB,0xCD}: nilai? Bila byte pertama 2?
7. Compile -Wall tanpa warning. Apakah program bebas bug?
8. Jelaskan static_assert vs assert runtime.
9. Debugger optimized menunjukkan nilai hilang. Apa tindakan?
10. Simpan pointer elemen vector sebelum clear lalu baca jika alamat tampak sama. Perbaikan?

## Kunci latihan

1. Unit yang diterjemahkan setelah preprocessing yang relevan.
2. Memberi tipe/nama yang dibutuhkan pengguna.
3. Linker.
4. Tidak.
5. Tidak.
6. Agar deklarasi dan implementasi dapat diperiksa konsistensinya.
7. Menetapkan unit interface modul bernama.
8. Tidak membuktikan konsistensi antar-TU.
9. Sasaran build logis seperti library atau executable.
10. Properti build target sendiri.
11. Build specification dan usage requirement.
12. Usage requirement pemakai.
13. PUBLIC.
14. PRIVATE.
15. Menjalankan test yang terdaftar dalam build tree.
16. Mengurangi campuran cache, compiler dan konfigurasi.
17. Kontrak object code dan runtime mengenai komunikasi binary.
18. Kontrak penggunaan antarmuka pada level sumber.
19. Tidak.
20. Mengubah layout yang diasumsikan client binary.
21. Pembentukan nama simbol berdasarkan karakteristik deklarasi sesuai ABI.
22. Tidak.
23. Agar format tak dikenal bisa ditolak.
24. 0x0102 = 258.
25. Diagnosis pola yang berisiko atau perlu perhatian.
26. Tidak.
27. Kebijakan mengubah warning terpilih/umum menjadi error menurut opsi.
28. Analisis program tanpa harus mengeksekusi semua input.
29. Dugaan masalah yang tidak berlaku dalam kasus ditinjau.
30. Masalah nyata yang tidak terdeteksi.
31. Optional berisi 9.
32. Optional kosong.
33. Titik hentikan eksekusi yang dipilih.
34. Rantai frame aktif yang dapat dipulihkan.
35. Debugger tidak memiliki nilai yang dapat ditampilkan dari build teroptimasi.
36. Misalnya reallocation atau operasi erase/clear yang menghapus elemen terkait.
37. Tidak.
38. Ia hanya merujuk data, tidak memperpanjang lifetime owner secara umum.
39. Agar data salinan hidup independen.
40. Test hasil semantik, jalankan konfigurasi relevan dan dokumentasikan batas.

## Kunci evaluasi

1. ODR antar-TU; pisahkan deklarasi/definisi ke header/source atau gunakan inline jika sesuai syarat ODR.
2. Periksa definisi, signature dan object/library yang di-link, bukan mengubah tipe acak.
3. PUBLIC compile feature, PRIVATE warning.
4. Object library static dapat memuat referensi yang perlu diselesaikan saat final link; compile interface dan link closure berbeda.
5. Belum tentu; perlu ABI/versioning evidence, termasuk konsumen lama.
6. 0xABCD=43981; versi 2 ditolak.
7. Tidak; tambah static checks, runtime tests dan review.
8. static_assert memeriksa konstanta saat kompilasi; assert runtime mengecek kondisi saat dieksekusi bila tidak dinonaktifkan.
9. Gunakan simbol/build debug untuk observasi relevan, atau analisis state lain; tetap uji build produksi.
10. Jangan baca pointer invalid. Ambil nilai owning sebelumnya atau revisi lifetime/identity contract.

## Kredit dan batas sumber

- K49: [N4950 pinned](https://github.com/cplusplus/draft/tree/4e4de1df8ee941255b653b61d0a62050b34cf8c9/source), [basic.def.odr], [basic.life], [module.unit], [module.interface], [module.import], [basic.link].
- K52: [CMake 3.30.9 buildsystem](https://cmake.org/cmake/help/v3.30/manual/cmake-buildsystem.7.html), Build Specification and Usage Requirements; [Itanium C++ ABI](https://itanium-cxx-abi.github.io/cxx-abi/abi.html), Chapters 1–3 and 5; [GCC Warning Options](https://gcc.gnu.org/onlinedocs/gcc/Warning-Options.html); [GDB Backtrace](https://sourceware.org/gdb/current/onlinedocs/gdb.html/Backtrace.html). 
- Semua proyek, pertanyaan dan fixture adalah konstruksi asli. Contoh multi-file, CMake, modul, ABI dan GDB adalah prosedur pembelajaran yang tidak diklaim telah dijalankan. Fixture single-TU dapat dijalankan dalam gate C++20.
