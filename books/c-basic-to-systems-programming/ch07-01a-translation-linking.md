# Bab 7.1 A — Dari source C menuju executable

Kode C yang dapat dianalisis compiler belum tentu dapat dilink atau dijalankan. Bab ini mengikuti perubahan bentuk program melewati source, object, library dan build.

Baseline latihan adalah ISO C17. WG14 N3096 merupakan draft April 2023 menuju C23; konsep yang digunakan di sini juga berlaku pada C17. Perintah toolchain merupakan resep reproduksi Linux ELF, belum log hasil eksekusi.

## CSP07.01 — Translation unit, preprocessing dan token

*Translate* berasal dari Latin *transferre*, membawa melintasi. Unit translasi merupakan hasil pengolahan satu source dan header yang disertakan beserta kondisi preprocessing yang berlaku. main.c dan calc.c masing-masing memiliki unit sendiri meskipun menyertakan calc.h yang sama.

Token adalah satuan simbol yang dianalisis. Dalam unsigned n = 12u + 3u; terdapat keyword unsigned, identifier n, punctuator =, konstanta 12u, operator +, konstanta 3u dan punctuator ;.

Preprocessing berarti pemrosesan sebelum analisis utama C. Standar menetapkan fase konseptual, bukan kewajiban menyediakan delapan program terpisah:

1. Pemetaan karakter dan akhir baris.
2. Penggabungan baris ketika backslash diikuti newline.
3. Pemisahan preprocessing token dan white-space; komentar diganti spasi.
4. Eksekusi directive, macro expansion dan inclusion.
5. Penanganan karakter/literal sesuai versi bahasa.
6. Penggabungan string literal bersebelahan.
7. Analisis token, sintaks, semantik dan translasi unit.
8. Penyelesaian referensi eksternal dan pembentukan program.

Macro bukan fungsi yang menerima nilai. Definisi SCALE(x) sebagai ((x)*3) memperluas token sehingga SCALE(2+4) menjadi 18. Tanpa tanda kurung bisa menjadi 14. Macro yang memakai operand berulang masih dapat mengulang evaluasi ekspresi, meskipun tanda kurung sudah benar. Jangan memakai i++ pada macro yang menggandakan operand.

Berikut pengujian standalone C17. Exit 0 diharapkan bila assert aktif; compiler gate akan memeriksa kode.

<!-- c17-test: csp07-translation -->
```c
#include <assert.h>
#define SCALE(x) ((x) * 3)
int count;
int count;
static int local_count;
int main(void) {
    const char word[] = "ab" "cd";
    assert(SCALE(2+4) == 18);
    assert(sizeof word == 5);
    assert(word[3] == 'd' && word[4] == '\0');
    assert(count == 0 && local_count == 0);
    count = 9;
    assert(count == 9);
    return 0;
}
```

Epistemologi: preprocessor output menunjukkan konfigurasi konkret. Ia bukan bukti konfigurasi macro lainnya valid.

## CSP07.02 — Object file, symbol dan relocation

Object file menyimpan hasil translasi dalam format biner yang biasanya belum lengkap untuk dijalankan. *Symbol* melalui Yunani *symbolon* berarti tanda pengenal. ELF relocatable lazim mempunyai section .text (kode), .data (data terinisialisasi), .bss (penyimpanan zero-initialized), tabel simbol dan relocation. C tidak mewajibkan format ELF.

*Relocation* berarti menempatkan ulang referensi alamat. Bila suatu fungsi belum diketahui lokasinya ketika main.o dibuat, relocation memberi informasi kepada linker untuk memperbaiki referensi setelah layout diputuskan.

Contoh perhitungan abstrak relocation PC-relative: simbol S di alamat 1200, tempat patch P=1000, addend A=-4.

```math
D=S+A-P=1200-4-1000=196.
```

Definisi place dan addend bergantung tipe relocation, bukan satu rumus universal. Arsip resmi CS:APP3e Ch7 main-relo.d memperlihatkan object x86-64 dengan referensi sum yang belum didefinisikan serta relocation untuk pemanggilan dan alamat array. Kita membuat contoh berbeda.

Simpan source berikut sebagai tiga berkas. calc.h:

```c
#ifndef EXAMPLE_CALC_H
#define EXAMPLE_CALC_H
int triple(int x);
#endif
```

calc.c:

```c
#include "calc.h"
int triple(int x) { return x * 3; }
```

main.c:

```c
#include "calc.h"
#include <assert.h>
int main(void) {
    assert(triple(7) == 21);
    return 0;
}
```

Reproduksi GCC/Linux ELF, dengan GNU binutils:

```sh
gcc -std=c17 -E main.c -o main.i
gcc -std=c17 -S main.i -o main.s
gcc -std=c17 -c main.c -o main.o
gcc -std=c17 -c calc.c -o calc.o
nm main.o
nm calc.o
readelf -s main.o
readelf -r main.o
objdump -dr main.o
gcc main.o calc.o -o app
./app
```

Ekspektasi, bukan output yang telah diukur: main.o mempunyai simbol eksternal belum terselesaikan triple; calc.o memiliki definisinya. Linker menyelesaikan referensi, app keluar 0. Bentuk assembly dan jenis relocation bergantung target, PIE/PIC dan versi compiler.

## CSP07.03 — Linkage, tentative definition dan separate compilation

Linkage menentukan apakah beberapa deklarasi nama merujuk entitas sama. Scope menentukan wilayah nama terlihat. Storage duration menentukan durasi penyimpanan objek. Tiga konsep ini berbeda.

| Bentuk C | Linkage pada contoh |
| --- | --- |
| int total = 3; file scope | external |
| static int total = 3; file scope | internal |
| int f(void); file scope tanpa deklarasi terdahulu | external |
| variabel otomatis lokal | none |
| static int cache; di fungsi | none; storage duration static |

Extern yang mengikuti deklarasi terlihat dengan internal linkage dapat mempertahankan internal linkage. Extern tidak otomatis membuat nama external dalam setiap konteks.

Tentative definition adalah definisi sementara unit translasi. File scope int total; tanpa initializer atau extern adalah contoh. Jika tak ada definisi lengkap pada unit, ia berperilaku seperti definisi zero-initialized pada akhir translasi.

Dua tentative definition kompatibel dalam unit yang sama tidak menciptakan dua objek. Namun memasukkan int total; di header yang disertakan beberapa unit menimbulkan beberapa definisi. Linker lama dengan common symbol mungkin menerimanya, tetapi ini bukan desain C portabel.

Pola benar: extern int total; pada header dan tepat satu int total = 0; pada implementation file. Extern dengan initializer pada file scope juga merupakan definisi.

Separate compilation adalah penerjemahan unit secara terpisah sebelum digabung. Sertakan header juga pada source implementasi supaya compiler memeriksa kesesuaian deklarasi. Berhasil link tidak membuktikan kompatibilitas semua tipe C lintas unit; simbol sering tidak membawa informasi tipe lengkap yang diperiksa linker.

## CSP07.04 — Static library, shared library dan loader

Static library lazim berupa archive .a pada ELF. Anggota archive adalah object file yang dipilih linker sesuai penyelesaian simbol.

```sh
ar rcs libcalc.a calc.o
gcc main.o -L. -lcalc -o app-static-part
```

Nama app-static-part tidak mengatakan keseluruhan program static: libc masih bisa terhubung dinamis. Opsi -static berbeda dan memerlukan library sistem tersedia.

Urutan archive relatif terhadap object yang memerlukan simbol penting pada GNU linker; untuk kasus sederhana, main.o sebelum -lcalc. Aturan library group berbeda.

Shared library ELF lazim .so. Mach-O dan PE/COFF memiliki format dan jalur loader lain.

```sh
gcc -std=c17 -fPIC -shared calc.c -o libcalc.so
gcc main.o -L. -lcalc -Wl,-rpath,'$ORIGIN' -o app
readelf -d app
./app
```

PIC adalah position-independent code. Token ELF `$ORIGIN` membantu runtime loader mencari shared library di direktori aplikasi pada resep lokal ini. Gunakan direktori terpercaya. Bila kedua .a dan .so tersedia, GCC/Linux pada konfigurasi biasa memilih shared kecuali opsi mengubahnya.

*Loader* memetakan program, menyiapkan startup dan, bila dibutuhkan, dynamic linker menyelesaikan rujukan. Ia bukan compiler.

Jika program link berhasil tetapi shared library tidak ditemukan pada runtime, periksa dependency dan pencarian loader, bukan sekadar include path.

## CSP07.05 — Build dependency, Make/CMake dan reproducibility

Dependency berarti ketergantungan. Misal main.o berasal dari main.c dan calc.h; perubahan header harus membangun ulang object.

```text
main.c, calc.h -> main.o
calc.c, calc.h -> calc.o
main.o, calc.o -> app
```

GNU Make menggunakan target, prerequisite dan recipe. Recipe diawali tab pada Makefile biasa.

```make
CC = gcc
CFLAGS = -std=c17 -Wall -Wextra -Wpedantic
app: main.o calc.o
	$(CC) main.o calc.o -o app
main.o: main.c calc.h
	$(CC) $(CFLAGS) -c main.c -o main.o
calc.o: calc.c calc.h
	$(CC) $(CFLAGS) -c calc.c -o calc.o
.PHONY: clean
clean:
	rm -f main.o calc.o app
```

Setelah build sukses, make berikutnya tidak mengulang recipe bila dependency timestamp tidak berubah. Ubah calc.h, dan kedua object perlu dibuat ulang. Ini prediksi model dependency, bukan log pengujian. GCC -MMD -MP dapat menghasilkan dependency .d; perubahan flags perlu dependency konfigurasi atau clean build.

CMake menghasilkan build system untuk generator tertentu, bukan compiler. Contoh CMake 3.30:

```cmake
cmake_minimum_required(VERSION 3.20)
project(Example LANGUAGES C)
add_library(calc STATIC calc.c)
add_executable(app main.c)
target_link_libraries(app PRIVATE calc)
set_target_properties(calc app PROPERTIES
    C_STANDARD 17
    C_STANDARD_REQUIRED YES
    C_EXTENSIONS NO)
enable_testing()
add_test(NAME example COMMAND app)
```

```sh
cmake -S . -B build
cmake --build build
ctest --test-dir build --output-on-failure
```

Reproducibility berarti dapat memproduksi kembali artefak atau hasil dengan input ditetapkan. Build sukses bukan bukti bit-identical.

Catat commit, compiler, linker, target, standard mode, flags, dependencies, generated source, lingkungan. Clean build di dua direktori lalu bandingkan hash; bila berbeda periksa timestamp, debug paths, archive order, metadata. Jangan langsung membuang debug info tanpa mendiagnosis penyebab.


## Latihan bertingkat

**L1.** Apa beda source file dan unit translasi?

**L2.** Dua .c menyertakan satu .h. Berapa unit?

**L3.** Apa token dalam n=7;?

**L4.** Apa yang terjadi pada komentar dalam fase preprocessing?

**L5.** Apa urutan logis -E, -S, -c, linking?

**L6.** Macro #define F(x) x*3, F(2+4) menjadi?

**L7.** Mengapa macro yang menggandakan x berbahaya untuk i++?

**L8.** Berapa sizeof "ab" "cd"?

**L9.** Apa kegunaan include guard?

**L10.** Apakah include guard mengatasi definisi global di dua unit?

**L11.** Apa fungsi object relocatable?

**L12.** Apakah C mewajibkan ELF?

**L13.** Simbol U di nm GNU biasanya apa?

**L14.** Simbol T di nm GNU biasanya apa?

**L15.** Apa fungsi relocation?

**L16.** Relocation PC-relative ilustratif S=100,P=40,A=-4. D?

**L17.** Apakah object file selalu executable?

**L18.** Apa fungsi readelf -s?

**L19.** Apa fungsi readelf -r?

**L20.** Apa fungsi objdump -dr?

**L21.** Apa beda scope dengan linkage?

**L22.** Apa linkage static objek file-scope?

**L23.** Apa linkage static lokal?

**L24.** Apakah extern selalu external linkage?

**L25.** int x; dua kali di satu unit, tanpa initializer lain. Hasil?

**L26.** extern int x=5; pada file scope deklarasi saja?

**L27.** Header berisi int x; dimasukkan 2 unit. Risiko?

**L28.** Pola yang benar untuk global bersama?

**L29.** Mengapa implementasi menyertakan header miliknya sendiri?

**L30.** Apakah linker sukses membuktikan tipe kompatibel?

**L31.** Apa isi archive .a lazimnya?

**L32.** Untuk simbol triple, tempatkan -lcalc sebelum atau sesudah main.o pada resep GNU sederhana?

**L33.** Apakah static library berarti libc juga statis?

**L34.** Apa bentuk shared library ELF lazim?

**L35.** Apa kepanjangan PIC?

**L36.** Apa beda loader dan compiler?

**L37.** Make melihat header baru. Target mana berubah pada contoh?

**L38.** Apa tanda recipe Makefile biasa?

**L39.** Apakah CMake compiler?

**L40.** Dua build sukses berarti byte-identical?

## Evaluasi mandiri

Skor 4 per soal, metode 2 hasil 2. Target 32/40. Jangan menebak tipe relocation spesifik jika target belum ditetapkan.

**E1.** Rancang pemisahan file fungsi triple sehingga deklarasi konsisten.

**E2.** Jika -E sukses tapi -c gagal, apa kesimpulannya?

**E3.** Jika main.o U triple dan calc.o T triple tetapi link tanpa calc.o gagal, perbaikan?

**E4.** Relocation contoh S=0x1200,P=0x1000,A=-4. Hitung.

**E5.** Header memiliki static int x;. Dua unit menyertakan. Apakah x satu objek bersama?

**E6.** Mengapa keberhasilan linker common symbol lama tidak sah sebagai bukti portabilitas?

**E7.** Shared library ditemukan saat link tetapi tidak runtime. Investigasi?

**E8.** Apa risiko jika Makefile hanya mendaftarkan .c bukan .h?

**E9.** Mengubah -O0 ke -O2 tanpa source baru, Make tidak rebuild. Perbaikan?

**E10.** Tulis rencana audit reproducible build.

## Kunci dan pembahasan

**L1.** Unit mencakup hasil inclusion dan conditional preprocessing source.

**L2.** Dua bila dikompilasi sebagai dua source terpisah.

**L3.** Identifier n, =, integer constant 7, ;.

**L4.** Diganti spasi.

**L5.** Preprocess, compilation ke assembly, assembly ke object, link.

**L6.** 14 menurut precedence 2+4*3; beri kurung.

**L7.** Dapat menghasilkan evaluasi berganda dan bahkan UB bila tidak terurut.

**L8.** 5 termasuk null terminator.

**L9.** Menghindari pengolahan isi header berulang dalam satu unit.

**L10.** Tidak, ia tidak mengatur unit lain.

**L11.** Membawa kode/data/simbol/relocation sebelum layout lengkap.

**L12.** Tidak.

**L13.** Undefined; referensi yang belum didefinisikan pada object.

**L14.** Simbol dalam code/text section.

**L15.** Memberi informasi untuk menyesuaikan rujukan setelah lokasi ditentukan.

**L16.** 56.

**L17.** Tidak, relocatable object biasanya membutuhkan linking.

**L18.** Menampilkan tabel simbol.

**L19.** Menampilkan relocation.

**L20.** Disassembly bersama relocation yang relevan.

**L21.** Scope visibilitas nama; linkage kesamaan entitas lintas deklarasi.

**L22.** Internal.

**L23.** None, walaupun storage duration static.

**L24.** Tidak jika mengikuti deklarasi terlihat ber-linkage internal.

**L25.** Satu objek tentative menjadi zero-initialized.

**L26.** Definisi, karena initializer.

**L27.** Beberapa definisi eksternal; tidak portabel.

**L28.** Header extern, satu source implementasi definisi.

**L29.** Compiler dapat memeriksa konsistensi deklarasi dan definisi.

**L30.** Tidak.

**L31.** Object files dan indeks simbol sesuai format.

**L32.** Sesudah main.o.

**L33.** Tidak.

**L34.** File .so.

**L35.** Position-independent code.

**L36.** Loader menyiapkan program untuk eksekusi; compiler menerjemahkan source.

**L37.** main.o dan calc.o, kemudian app.

**L38.** Tab pada awal baris.

**L39.** Tidak, generator/manajer build system.

**L40.** Tidak; perlu hash pembanding dan provenance.

**E1.** calc.h deklarasi+guard, calc.c include dan definisi, main.c include dan panggil; compile object terpisah dan link.

**E2.** Preprocessing belum membuktikan sintaks/semantik valid; periksa diagnostic compile.

**E3.** Sertakan calc.o atau library berisi definisi, sesuai urutan.

**E4.** 0x1fc (508). Tidak universal untuk semua relocation.

**E5.** Tidak; internal linkage masing-masing unit, dua objek terpisah.

**E6.** Ekstensi/konvensi dapat menerima program yang melanggar aturan satu definisi eksternal C.

**E7.** readelf -d app, dependency/runtime search path, ABI/versi dan lokasi library tepercaya.

**E8.** Perubahan header tidak memicu rebuild, sehingga object bisa stale.

**E9.** Catat flags sebagai dependency konfigurasi atau clean build sebelum membandingkan.

**E10.** Pin revisi/toolchain/flags/deps, clean build di dua direktori, simpan hash/log, selidiki perbedaan metadata/debug paths.

## Kredit sumber

- K23 [WG14 N3096 §5.1.1.2, §6.2.2, §6.9.2, §6.10](https://www.open-std.org/jtc1/sc22/wg14/www/docs/n3096.pdf), pp10–11,35–36,160–162, draft C23, bukan naskah ISO C17 final. Konsep baseline lama saja digunakan.
- K35 CS:APP3e, Ch7 actual [main-relo.d](https://csapp.cs.cmu.edu/3e/ics3/code/link/main-relo.d), [main.c](https://csapp.cs.cmu.edu/3e/ics3/code/link/main.c), source resmi penulis; contoh naskah berbeda.
- K36 [GCC 14.2 Overall Options](https://gcc.gnu.org/onlinedocs/gcc-14.2.0/gcc/Overall-Options.html), [Link Options](https://gcc.gnu.org/onlinedocs/gcc-14.2.0/gcc/Link-Options.html), [GNU binutils 2.44 §§nm/readelf/objdump](https://sourceware.org/binutils/docs-2.44/binutils.html), [GNU Make manual Ch2–4](https://www.gnu.org/software/make//manual/make.pdf), [CMake 3.30 tutorial langkah 2](https://cmake.org/cmake/help/v3.30/guide/tutorial/Adding%20a%20Library.html), [langkah 5](https://cmake.org/cmake/help/v3.30/guide/tutorial/Installing%20and%20Testing.html). Tool-command keluaran hanya prediksi/resep sampai CI atau pembaca membuktikannya.
- K33 [Modern C edisi 3, situs penulis](https://gustedt.gitlabpages.inria.fr/modern-c/), penekanan peralihan C23; tidak mengklaim membaca seluruh naskah edisi ketiga. Contoh tetap C17.
