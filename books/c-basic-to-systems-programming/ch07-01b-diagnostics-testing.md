# Bab 7.1 B — Diagnostik, debugger dan pengujian

Membangun executable bukan akhir pekerjaan. Kita harus membuktikan program memenuhi kontrak. Pada tahap ini, bedakan kesalahan yang terdeteksi compiler, analyzer, runtime, dan hasil pengujian.

## CSP07.06 — Compiler diagnostics, standard modes dan feature detection

*Diagnostic* berasal dari Yunani *diagnostikos*, membedakan atau mengenali. Diagnostic compiler memberi lokasi atau alasan untuk kondisi yang terdeteksi. C mensyaratkan setidaknya satu diagnostic untuk pelanggaran syntax rule atau constraint pada unit translasi; compiler tidak wajib menemukan setiap undefined behavior (UB).

Contoh: sebuah fungsi yang menerima int dipanggil tanpa deklarasi pada C17. Program membutuhkan diagnostic. Sebaliknya, indeks array out-of-bounds yang baru diketahui saat runtime mungkin tidak terdeteksi pada saat compile.

Mulai build dengan:

```sh
gcc -std=c17 -Wall -Wextra -Wpedantic -g -O0 example.c -o example
clang -std=c17 -Wall -Wextra -Wpedantic -g -O0 example.c -o example
```

Ini perintah ilustratif, bukan log. -Wall tidak berarti semua warning yang tersedia. -Werror menjadikan warning sebagai error; berguna untuk CI proyek dengan baseline bersih, tetapi versi compiler baru dapat mengubah kategori warning. Jangan langsung menyembunyikan warning yang tidak dipahami.

GCC membedakan -std=c17 dari -std=gnu17. Mode GNU mengizinkan ekstensi tambahan. Mode ISO sendiri tidak menjamin semua extension ditolak; gunakan pedantic diagnostic sesuai kebutuhan.

Feature detection berbeda dari menebak versi. Macro standar __STDC_VERSION__ pada C17 bernilai 201710L. Ini menyatakan mode bahasa, tidak membuktikan library tertentu lengkap atau semua fasilitas opsional tersedia.

Khusus compiler, Clang menyediakan macro seperti __has_feature dan __has_builtin yang dapat digunakan dengan guard. Jangan mengandalkan macro extension itu pada implementasi lain tanpa memeriksa ketersediaan. C23 menambahkan sejumlah fasilitas baru; ketersediaannya perlu dicek sesuai toolchain/library.

Contoh defensif C17:

```c
#if !defined(__STDC_VERSION__) || __STDC_VERSION__ < 201710L
#error "This example needs C17 or later"
#endif
```

Tipe data dan library juga punya feature check, misalnya UINT32_MAX hanya tersedia jika tipe uint32_t tersedia pada implementasi. Compile probe dan link probe dapat memastikan kemampuan aktual yang dibutuhkan.

Epistemologi: compiler success hanya menunjukkan bahwa translator menerima satu input di bawah flags tertentu. Peringatan merupakan petunjuk, bukan bukti otomatis bahwa seluruh semantik benar.

## CSP07.07 — Debug info, debugger dan stack trace

*Debug* berarti mencari dan memperbaiki kesalahan. Debug information memetakan lokasi kode biner ke informasi source, tipe dan variabel. ELF biasanya memakai DWARF, tetapi format berbeda pada platform lain.

Flag -g meminta informasi debug. Ia dapat digabung dengan optimisasi. Dengan -O2, debugger mungkin tidak dapat melihat variabel yang dihapus, urutan baris berubah, fungsi ter-inline, atau stack frame tidak tampak seperti source. -g -Og sering membantu investigasi.

*Stack trace* adalah urutan frame pemanggilan yang berhasil direkonstruksi. Unwinder memakai metadata atau aturan platform. Ini tidak dijamin oleh ISO C, dapat dipengaruhi tail call, kerusakan stack dan compiler flags.

Simpan contoh standalone pada debug_example.c. Ia sengaja tidak memiliki UB:

<!-- c17-test: csp07-debug-contract -->
```c
#include <assert.h>
static int square_small(int x) {
    assert(x >= -100 && x <= 100);
    return x * x;
}
static int score(int x) {
    return square_small(x) + 2;
}
int main(void) {
    assert(score(4) == 18);
    assert(score(-3) == 11);
    return 0;
}
```

Perintah demonstrasi untuk GCC/GDB Linux, belum dieksekusi dalam penyusunan naskah:

```sh
gcc -std=c17 -g -O0 -Wall -Wextra debug_example.c -o demo
gdb ./demo
```

Dalam GDB:

```text
break score
run
print x
step
bt
finish
continue
quit
```

Ekspektasi breakpoint pertama score(4), print menunjukkan 4, setelah step menuju square_small frame tambahan terlihat. Nama frame/offset bergantung implementasi. Jika breakpoint tidak tercapai, pastikan binary yang dipakai berasal dari source dan flags terbaru, dan assert tidak dinonaktifkan.

Debugger memperlambat atau mengubah eksekusi. Race yang menghilang di bawah debugger belum tentu diperbaiki. Catat input yang menyebabkan masalah, ulangi, temukan perubahan pertama yang salah; jangan hanya memperbaiki gejala terakhir.

## CSP07.08 — Sanitizer, static analysis dan differential testing

*Sanitizer* adalah alat yang menambah pemeriksaan runtime atau pelacakan pada program; kata *sanitary* melalui Latin *sanitas* berhubungan dengan kesehatan. ASan menggunakan compiler instrumentation dan runtime untuk mendeteksi banyak error memori, antara lain out-of-bounds dan use-after-free. UBSan mendeteksi jenis UB tertentu, misalnya signed overflow, shift invalid atau dereference misaligned. TSan mendeteksi data race yang dilalui eksekusinya.

Pemakaian Clang 18.1.8 pada platform yang menyediakan runtime:

```sh
clang -std=c17 -g -O1 -fsanitize=address,undefined \
  -fno-omit-frame-pointer example.c -o example-asan
./example-asan
clang -std=c17 -g -O1 -fsanitize=thread example.c -o example-tsan
./example-tsan
```

ASan dan TSan dijalankan dalam build terpisah. Jangan menggabungkan semuanya dalam satu executable tanpa memeriksa dukungan. Untuk UBSan, sebagian error dapat dilaporkan dan eksekusi berlanjut; CI perlu menentukan kebijakan recover/trap/exit. Flag -fno-sanitize-recover=undefined berguna untuk membuat error pada grup tersebut menggagalkan proses.

Sanitizer tidak membuktikan keamanan memori seluruh program. Ia hanya memeriksa operasi terinstrumentasi pada jalur yang dijalankan; hasil negatif tidak menjamin bug tidak ada. Overhead-nya juga membuat angka benchmark sanitizer bukan angka produksi.

Static analysis menganalisis source/representasi intermediate tanpa harus menjalankan program pada input tertentu. GCC -fanalyzer atau Clang Static Analyzer dapat memeriksa berbagai jalur simbolik. Tetapi analyzer memiliki batas model, false positive dan false negative. Temuan harus direproduksi atau dijelaskan; jangan menyebut seluruh laporan sebagai confirmed bug.

Differential testing membandingkan dua implementasi atau oracle independen. Jika keduanya punya kesalahan semantik sama, hasil cocok masih tidak membuktikan kebenaran. Untuk memperbaiki kualitas oracle, gunakan definisi matematis atau cara hitung berbeda, dan uji batas input.

Contoh soal: fungsi abs berkontrak menerima int representable kecuali INT_MIN. Oracle dapat menghitung magnitude dengan tipe yang dapat menampung rentang yang relevan, bukan mengulang ekspresi yang sama. Jangan menjalankan abs(INT_MIN) hanya untuk memperoleh nilai yang diasumsikan portable.

## CSP07.09 — Unit/integration test, assert dan contract

Unit test mengecek bagian kecil dengan input terkendali. Integration test mengecek beberapa bagian yang terhubung. Misal unit triple(7)=21; integration membangun kedua object, link dan menjalankan app. Keduanya menjawab pertanyaan berbeda.

*Contract* adalah kesepakatan. Precondition menyatakan syarat input; postcondition menyatakan hasil atau perubahan; invariant menyatakan kondisi yang selalu terjaga. Nama berasal dari Latin prae (sebelum), post (sesudah), dan in- plus varians (tidak berubah).

Assert adalah cara diagnostik kondisi program. Bila NDEBUG didefinisikan saat `<assert.h>` disertakan, ekspresi assert tidak dievaluasi. Bila aktif dan kondisi salah, assert melaporkan kondisi dan memanggil abort. Jangan memakai assert untuk validasi penting yang harus bekerja di release.

Contoh buruk (ilustrasi jangan digunakan): assert(read_input(&n) == 0);. Pada NDEBUG, read_input tidak dipanggil. Perbaiki dengan memanggil dulu, menyimpan status, kemudian menangani error secara eksplisit. Assert dapat memeriksa properti internal setelahnya.

Boundary test mencakup nilai pertama valid, terakhir valid, dan pertama tidak valid. Untuk fungsi lookup dengan array empat elemen, indeks 0 dan 3 valid, 4 invalid; jangan membaca array saat menguji indeks 4. Kegagalan harus meninggalkan output tetap bila kontrak menjanjikannya.

Contoh standalone differential + outcome regression, dengan fungsi penjagaan indeks:

<!-- c17-test: csp07-outcome-regression -->
```c
#include <assert.h>
#include <stdbool.h>
#include <stddef.h>
static bool lookup(const int *a, size_t n, size_t i, int *out) {
    if (a == NULL || out == NULL || i >= n) return false;
    *out = a[i];
    return true;
}
int main(void) {
    const int a[] = {4,8,-2,11};
    for (size_t i=0; i<6; ++i) {
        int actual = 999;
        bool ok = lookup(a,4,i,&actual);
        int expected = 999;
        bool valid = false;
        for (size_t j=0; j<4; ++j) {
            if (j == i) {
                expected = a[j];
                valid = true;
            }
        }
        assert(ok == valid && actual == expected);
    }
    int out = 999;
    bool ok = lookup(NULL,4,0,&out);
    assert(!ok && out == 999);
    ok = lookup(a,4,0,NULL);
    assert(!ok);
    return 0;
}
```

Pengujian assert aktif pada CI C17; hasil yang diharapkan exit sukses. Fungsi lookup tetap memiliki precondition bahwa a menunjuk array yang cukup panjang dan out menunjuk objek int yang dapat ditulis. Null check tidak membuktikan validitas pointer lainnya.

Regression test menyimpan kasus bug yang sudah diperbaiki agar tidak muncul kembali. Jangan hanya menguji bahwa fungsi dipanggil; cek hasil, perubahan state yang diharapkan dan state yang seharusnya tidak berubah. Untuk branch coverage, jalur yang tak dijalankan perlu ditandai; coverage tinggi bukan jaminan oracle benar.


## Latihan bertingkat

**L1.** Apakah compiler wajib menemukan semua UB?

**L2.** Apa beda warning dan error?

**L3.** Apakah -Wall menyalakan semua warning?

**L4.** Apa pengaruh -Werror?

**L5.** Apa beda c17 dan gnu17?

**L6.** Apakah -std=c17 berarti setiap ekstensi langsung ditolak?

**L7.** Nilai macro __STDC_VERSION__ untuk C17?

**L8.** Apakah macro mode bahasa membuktikan semua library opsional?

**L9.** Mengapa feature probe lebih baik daripada menebak dari nama compiler?

**L10.** Apa fungsi #error?

**L11.** Apa fungsi -g?

**L12.** Apakah -g selalu mematikan optimisasi?

**L13.** Mengapa variabel hilang saat debug -O2?

**L14.** Apa arti stack trace?

**L15.** Apakah ISO C mewajibkan format DWARF?

**L16.** GDB break score lalu run. Prediksi berhenti pertama?

**L17.** Apa fungsi GDB bt?

**L18.** Apa akibat tail-call terhadap trace?

**L19.** Bug hilang ketika debugger aktif. Bukti perbaikan?

**L20.** Mengapa pastikan binary cocok source?

**L21.** Apa kategori ASan?

**L22.** Apa kategori UBSan?

**L23.** Apa kategori TSan?

**L24.** Apakah ASan + TSan harus digabung?

**L25.** Apakah UBSan selalu langsung berhenti?

**L26.** Mengapa benchmark ASan tidak dibandingkan langsung dengan produksi?

**L27.** Sanitizer bersih pada satu input. Apa batas bukti?

**L28.** Apa beda static analyzer dengan sanitizer?

**L29.** Apa arti false positive?

**L30.** Apa arti false negative?

**L31.** Apa tujuan oracle independen?

**L32.** Apakah dua implementasi yang memberi hasil sama pasti benar?

**L33.** Apa definisi unit test?

**L34.** Apa definisi integration test?

**L35.** Apa makna precondition?

**L36.** Apa makna postcondition?

**L37.** Apa makna invariant?

**L38.** Apa efek NDEBUG pada assert?

**L39.** Array empat elemen: indeks batas valid dan pertama invalid?

**L40.** Apakah coverage 100% membuktikan oracle benar?

## Evaluasi mandiri

Setiap soal 4 poin. Target 32/40. Jelaskan batas bukti tiap alat, jangan hanya menyebut namanya.

**E1.** Compiler menerima indeks yang keliru saat runtime. Strategi investigasi?

**E2.** Tuliskan perintah ASan/UBSan untuk file test.c dengan no-recover UBSan.

**E3.** Sebuah -O2 binary mempunyai trace yang kehilangan satu frame. Mengapa bukan otomatis salah?

**E4.** Perbaiki assert(load(&x)==0) agar tetap memanggil load ketika NDEBUG.

**E5.** lookup(a,4,4,&out) saat out=999. Prediksi hasil dan perubahan.

**E6.** lookup(NULL,4,0,&out). Prediksi.

**E7.** Rancang differential test abs dengan rentang terbatas −100..100.

**E8.** Uji integrasi link yang berbeda dari unit test triple.

**E9.** Apa regression test yang baik untuk out-of-bounds yang pernah mengubah output?

**E10.** Susun urutan validasi release sederhana.

## Kunci dan pembahasan

**L1.** Tidak; diagnostic diwajibkan bila unit melanggar syntax rule/constraint, bukan seluruh UB.

**L2.** Keduanya diagnostic; error mencegah penerjemahan normal pada tool tertentu, warning biasanya tidak kecuali kebijakan.

**L3.** Tidak.

**L4.** Mengangkat warning menjadi error.

**L5.** Mode ISO baseline versus dialek GNU dengan ekstensi tambahan.

**L6.** Tidak; gunakan pedantic diagnostic dan verifikasi.

**L7.** 201710L.

**L8.** Tidak.

**L9.** Probe langsung memeriksa fasilitas yang diperlukan.

**L10.** Menghasilkan diagnostic preprocessing dalam kondisi tertentu.

**L11.** Meminta debug information.

**L12.** Tidak.

**L13.** Optimizer mungkin tidak mematerialisasi variabel atau menyingkirkan komputasi.

**L14.** Frame pemanggilan yang berhasil direkonstruksi pada suatu titik.

**L15.** Tidak.

**L16.** score dipanggil dengan x=4 jika assert aktif.

**L17.** Menampilkan backtrace.

**L18.** Frame caller bisa tidak tampil secara biasa.

**L19.** Tidak; timing dan scheduling dapat berubah.

**L20.** Debug info dan alamat bisa berasal dari build lain.

**L21.** Banyak kesalahan akses memori saat runtime, seperti use-after-free dan out-of-bounds.

**L22.** Jenis UB tertentu, misalnya overflow signed dan shift invalid.

**L23.** Data race yang terdeteksi melalui instrumentasi runtime.

**L24.** Tidak, gunakan build terpisah sesuai dukungan.

**L25.** Tidak; recovery dan trap bergantung flag dan jenis check.

**L26.** Instrumentasi menambah overhead dan dapat mengubah perilaku timing.

**L27.** Hanya jalur yang dieksekusi dan check terinstrumentasi.

**L28.** Analyzer memodelkan jalur tanpa eksekusi konkret; sanitizer memantau runtime.

**L29.** Laporan masalah ketika kondisi yang diklaim sebenarnya tidak terjadi.

**L30.** Masalah ada tetapi alat tidak melaporkan.

**L31.** Membandingkan hasil tanpa mengulang cara hitung yang sama.

**L32.** Tidak jika keduanya keliru dengan cara sama.

**L33.** Uji bagian kecil dalam lingkungan terkendali.

**L34.** Uji interaksi beberapa komponen.

**L35.** Syarat sebelum suatu operasi berlaku.

**L36.** Hasil/perubahan yang harus terpenuhi sesudah operasi.

**L37.** Kondisi yang harus selalu terjaga.

**L38.** Ekspresi tidak dievaluasi saat assert dinonaktifkan.

**L39.** 0,3 valid; 4 invalid.

**L40.** Tidak.

**E1.** Reproduksi input, build simbol debug, gunakan sanitizer/trace, periksa kontrak indeks.

**E2.** clang -std=c17 -g -O1 -fsanitize=address,undefined -fno-sanitize-recover=undefined test.c -o test; jalankan sesuai platform.

**E3.** Inlining atau tail call dapat mengubah frame terlihat; verifikasi provenance dan metadata.

**E4.** Panggil load sekali, simpan status, tangani status gagal dengan if/error return; assert tambahan boleh memeriksa invariant.

**E5.** false, out tetap 999; jangan akses a[4].

**E6.** false, out tetap; null check bukan validasi pointer arbitrary.

**E7.** Iterasi semua input, oracle magnitude dari rumus piecewise tanpa overflow, cek hasil, uji batas dan jangan memasukkan INT_MIN tanpa kontrak.

**E8.** Compile main+calc terpisah, link, jalankan executable dan cek status; unit hanya menguji triple.

**E9.** Input pertama invalid, assert status gagal dan snapshot output tak berubah; uji batas valid juga.

**E10.** Compile dengan warnings dua compiler, unit/negative/integration test, analyzer, sanitizer build terpisah, ulang build produksi dengan outcome checks; catat keterbatasan.

## Kredit sumber

- K23 [WG14 N3096 §5.1.1.3, §7.2.1.1 dan Annex M.3](https://www.open-std.org/jtc1/sc22/wg14/www/docs/n3096.pdf), printed pp11,194,672. Draft C23 mempunyai assert variadic; contoh naskah hanya memakai bentuk satu ekspresi C17.
- K36 GCC 14.2 [C Dialect Options](https://gcc.gnu.org/onlinedocs/gcc-14.2.0/gcc/C-Dialect-Options.html), [Warning Options](https://gcc.gnu.org/onlinedocs/gcc-14.2.0/gcc/Warning-Options.html), [Static Analyzer Options](https://gcc.gnu.org/onlinedocs/gcc-14.2.0/gcc/Static-Analyzer-Options.html), [Debugging Options](https://gcc.gnu.org/onlinedocs/gcc-14.2.0/gcc/Debugging-Options.html), [GDB Backtrace](https://sourceware.org/gdb/current/onlinedocs/gdb.html/Backtrace.html) dokumentasi hidup untuk konsep backtrace, tidak dipin versi GDB.
- K36 Clang 18.1.8 [Language Extensions](https://releases.llvm.org/18.1.8/tools/clang/docs/LanguageExtensions.html), [AddressSanitizer](https://releases.llvm.org/18.1.8/tools/clang/docs/AddressSanitizer.html), [UndefinedBehaviorSanitizer](https://releases.llvm.org/18.1.8/tools/clang/docs/UndefinedBehaviorSanitizer.html), [ThreadSanitizer](https://releases.llvm.org/18.1.8/tools/clang/docs/ThreadSanitizer.html), khusus cakupan dan usage. Tidak ada log runtime sanitizer buatan.
- K35 [CS:APP3e Ch5 vec.c](https://csapp.cs.cmu.edu/3e/ics3/code/opt/vec.c), contoh pemeriksaan indeks dan nilai status; implementasi lookup dan kasus latihan mandiri.
