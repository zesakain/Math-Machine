# Bab 8.1 B — Locality, optimisasi aman dan pengukuran

Tujuan optimisasi bukan membuat source terlihat rumit. Tujuan kita ialah memperbaiki ukuran biaya yang benar-benar penting sambil mempertahankan hasil dan batas keselamatan.

## CSP08.05 — Cache locality, loop stride dan data layout

Locality adalah pola penggunaan kembali data atau alamat berdekatan. *Local* berasal dari Latin *locus*, tempat.

Temporal locality: data yang dipakai sekarang cenderung dipakai lagi. Spatial locality: data dekat dengan alamat terbaru cenderung segera dipakai. Cache memanfaatkan pola tersebut melalui line yang memuat beberapa byte.

Asumsikan line 64 byte, elemen empat byte, array selaras terhadap batas line. Satu line memuat:

```math
64/4=16\ \text{elemen}.
```

Jika membaca 256 elemen berturut-turut, jumlah line berbeda minimal 16 pada asumsi ini. Jika hanya membaca indeks 0,16,32,...,240, 16 elemen pun menyentuh 16 line: spatial reuse dalam operasi itu berbeda.

*Stride* adalah jarak antarakses berurutan. C menyimpan array dua dimensi dengan subarray baris contiguous. Pada array a[8][16], akses a[i][j] mempunyai offset elemen:

```math
16i+j.
```

Loop i di luar, j di dalam berjalan dengan stride satu. Loop j di luar, i di dalam memiliki stride 16 antarbaris. Ini tidak menjamin urutan kedua selalu lambat: working set kecil mungkin muat cache; prefetching, TLB, cache associativity dan mikroarsitektur memengaruhi hasil. Ukur.

Array of Structures (AoS) menyimpan setiap record bersama seluruh member; Structure of Arrays (SoA) menyimpan field dalam array terpisah. Jika algoritme hanya memproses satu field, SoA dapat mengurangi byte yang harus dibawa. Jika algoritme selalu membaca semua field record, AoS dapat cocok. Padding, ukuran field, vectorization dan biaya transformasi data harus ikut dianalisis.

Contoh correctness test C17 dua urutan traversal. Hasil sama untuk sum integer kecil yang representable; ini bukan benchmark.

<!-- c17-test: csp08-locality-equivalence -->
```c
#include <assert.h>
#include <stddef.h>
enum { ROWS=8, COLS=16 };
static unsigned row_sum(unsigned a[ROWS][COLS]) {
    unsigned result=0;
    for(size_t i=0;i<ROWS;++i)
        for(size_t j=0;j<COLS;++j) result+=a[i][j];
    return result;
}
static unsigned col_sum(unsigned a[ROWS][COLS]) {
    unsigned result=0;
    for(size_t j=0;j<COLS;++j)
        for(size_t i=0;i<ROWS;++i) result+=a[i][j];
    return result;
}
int main(void) {
    unsigned a[ROWS][COLS];
    for(size_t i=0;i<ROWS;++i)
        for(size_t j=0;j<COLS;++j)
            a[i][j]=(unsigned)(COLS*i+j);
    assert(row_sum(a)==8128);
    assert(col_sum(a)==8128);
    return 0;
}
```

## CSP08.06 — Optimization, aliasing, inlining dan LTO

Optimization berarti perubahan program untuk mengurangi biaya sambil mempertahankan semantik yang disyaratkan. Kita mengukur biaya: waktu, memori, bandwidth, ukuran biner atau energi.

Aliasing terjadi ketika lebih dari satu jalur akses dapat menunjuk objek sama. Kode yang menulis melalui pointer dapat memengaruhi pembacaan pointer lain. Compiler hanya boleh memindah atau menghapus operasi berdasarkan asumsi yang sah.

Aturan effective type C membatasi jenis lvalue yang dapat mengakses objek. Membaca unsigned char dari representasi objek berbeda dengan meng-cast pointer ke tipe arbitrary lalu dereference. Untuk menyalin representasi, gunakan memcpy jika syarat ukuran/tipe sesuai. Hati-hati: hasil representasi tidak otomatis merupakan nilai valid dari tipe tujuan.

Restrict adalah qualifier C yang memberi janji tentang hubungan akses melalui pointer. Penjelasan sederhana: ketika objek dimodifikasi melalui jalur restricted dalam blok, akses yang relevan harus menaati association berdasarkan pointer tersebut. Ia bukan pemeriksaan runtime dan bukan janji bahwa semua pointer di program tidak pernah beririsan.

Contoh:

```c
void add_vectors(size_t n, unsigned *restrict dst,
                 const unsigned *restrict src) {
    for(size_t i=0;i<n;++i) dst[i]+=src[i];
}
```

Untuk n>0, beri fungsi dua region non-overlap yang valid dan cukup panjang. Pemanggilan dengan dst==src melanggar kontrak akses restricted karena objek yang sama dimodifikasi dan dibaca melalui jalur lain. Tanpa restrict, operasi itu bisa valid bila semua syarat lain terpenuhi. Jangan menambahkan restrict hanya untuk memaksa vectorization.

Inlining berarti mengganti panggilan dengan tubuh operasi pada call site (secara konseptual). Keyword inline pada C bukan kewajiban optimizer; ia juga mempunyai aturan linkage/definisi. Untuk fungsi kecil header-only yang punya internal linkage, static inline lazim digunakan. Jangan menggunakan aturan inline C++ sebagai aturan C.

LTO (*link-time optimization*) membawa informasi antar-unit ke tahap optimisasi link. GCC 14.2 dapat menggunakan -flto ketika membuat object dan saat link. Ia membantu inlining antar-file atau analisis lintas unit, tetapi tidak menjamin percepatan dan dapat memperpanjang waktu build.

```sh
gcc -std=c17 -O2 -flto -c calc.c -o calc.o
gcc -std=c17 -O2 -flto -c main.c -o main.o
gcc -O2 -flto main.o calc.o -o app
```

Perintah ini adalah resep belum dieksekusi, bukan log. -O2, -O3, -Os mempunyai tujuan berbeda dan pass aktual tergantung target/versi. Pada GCC 14.2 strict aliasing diaktifkan pada -O2/-O3/-Os; kesalahan UB tidak menjadi legal hanya dengan mematikan optimizer.

## CSP08.07 — Profiling, timer, warmup dan measurement bias

Profiling berarti mengumpulkan gambaran biaya eksekusi untuk mengetahui bagian mana yang dominan. Jangan memulai dengan mengoptimisasi fungsi yang mungkin hanya memakai 1% waktu program.

Timer wall-clock mengukur waktu berlalu termasuk menunggu jadwal; CPU time mengukur perkiraan waktu prosesor yang digunakan program. Dalam C17, clock() menyediakan pendekatan CPU time, bukan jaminan monotonic wall-clock. Periksa hasil (clock_t)-1, konversi menggunakan CLOCKS_PER_SEC. Nilai ticks bukan otomatis cycle CPU.

```math
t=\frac{\Delta\mathrm{ticks}}{\mathrm{CLOCKS\_PER\_SEC}}.
```

C17 timespec_get dengan TIME_UTC mengakses calendar time jika berhasil, bukan jaminan clock monotonic. Untuk interval wall-time gunakan API monotonic yang terverifikasi pada OS ketika dibutuhkan; jangan menganggap TIME_MONOTONIC draft C23 tersedia pada baseline C17.

Warmup berarti menjalankan kerja awal sebelum sampel yang secara sengaja mengukur steady state. Jika targetnya cold start, warmup justru mengubah pertanyaan. Reset state sesuai kontrak benchmark, catat cold/warm dan jangan mencampur.

Bias pengukuran berarti prosedur menggeser hasil secara sistematis. Misalnya satu implementasi selalu diuji pertama saat cache dingin, implementasi kedua selalu sesudahnya. Alternasikan urutan atau randomisasikan dengan seed tercatat; lakukan pengulangan.

Untuk Linux, perf stat dapat mengumpulkan cycles, instructions, cache-misses dan sebagainya jika counter tersedia dan izin memadai. Contoh ilustratif:

```sh
perf stat -r 10 -e cycles,instructions,cache-misses ./app
```

Counter availability dan definisi event bergantung CPU/kernel. Jangan menganggap cache-misses sama dengan L1 miss tanpa memeriksa event. Jika counter multiplexed, perhatikan scaling dan waktu aktif. Jangan mengubah izin kernel atau meminta root hanya untuk memaksa sebuah benchmark tanpa kebutuhan.

IPC (instructions per cycle) hanya rasio:

```math
\mathrm{IPC}=\frac{N_{\mathrm{instruksi}}}{N_{\mathrm{cycles}}}.
```

IPC meningkat belum tentu waktu berkurang bila jumlah instruksi, frekuensi, atau pekerjaan berubah.

Perhatikan mean, median dan sebaran. Data ilustratif 12, 13, 14, 100 mikrodetik memiliki median 13.5 dan mean 34.75 mikrodetik. Outlier penting bila kita peduli tail latency; jangan dihapus tanpa aturan yang ditetapkan sebelum pengukuran.

## CSP08.08 — Defensive arithmetic, bounds dan portable bit manipulation

Defensive arithmetic berarti memeriksa bahwa sebuah operasi aman sebelum mengeksekusinya. Pemeriksaan setelah signed overflow terlambat karena UB sudah terjadi.

Untuk a,b bertipe int, penjumlahan aman bila:

- Jika b>0, a tidak melampaui INT_MAX-b.
- Jika b<0, a tidak kurang dari INT_MIN-b.

Kedua pengurangan di atas representable pada kondisi yang disebut. Jangan menghitung -b untuk b==INT_MIN.

Alokasi n objek dengan ukuran k byte tidak boleh menghitung n*k sebelum memastikan:

```math
k=0\quad\text{atau}\quad n\le
\left\lfloor\frac{\mathrm{SIZE\_MAX}}{k}\right\rfloor.
```

Jika k=0, produk nol; perlakuan ukuran alokasi nol perlu kontrak terpisah. Jika k positif dan syarat gagal, jangan alokasikan buffer hasil wrap kecil.

Shift unsigned tetap perlu count valid. Untuk rotasi lebar 32, gunakan uint32_t bila tersedia, tetapi pertimbangkan integer promotion. Contoh memakai uintmax_t agar operand unsigned dengan lebar setidaknya 32. Handle count nol supaya tidak menghitung shift 32 pada lebar tepat 32.

<!-- c17-test: csp08-defensive-arithmetic -->
```c
#include <assert.h>
#include <stdbool.h>
#include <limits.h>
#include <stdint.h>
#include <stddef.h>
static bool add_int(int a,int b,int *out) {
    if(out==NULL) return false;
    if((b>0 && a>INT_MAX-b) ||
       (b<0 && a<INT_MIN-b)) return false;
    *out=a+b;
    return true;
}
static bool multiply_size(size_t n,size_t k,size_t *out) {
    if(out==NULL) return false;
    if(k!=0 && n>SIZE_MAX/k) return false;
    *out=n*k;
    return true;
}
#if defined(UINT32_MAX)
static uint32_t rotl32(uint32_t x,unsigned k) {
    k%=32u;
    if(k==0u) return x;
    uintmax_t w=x;
    return (uint32_t)(((w<<k)|(w>>(32u-k))) & UINT32_MAX);
}
#endif
int main(void) {
    int a=99;
    bool ok=add_int(INT_MAX,1,&a);
    assert(!ok && a==99);
    ok=add_int(INT_MIN,-1,&a);
    assert(!ok && a==99);
    ok=add_int(INT_MIN,1,&a);
    assert(ok && a==INT_MIN+1);
    size_t bytes=99;
    ok=multiply_size(SIZE_MAX,2,&bytes);
    assert(!ok && bytes==99);
    ok=multiply_size(7,4,&bytes);
    assert(ok && bytes==28);
    ok=multiply_size(SIZE_MAX,0,&bytes);
    assert(ok && bytes==0);
#if defined(UINT32_MAX)
    assert(rotl32(UINT32_C(0x80000001),1)==3);
    assert(rotl32(UINT32_C(0x12345678),32)==UINT32_C(0x12345678));
    assert(rotl32(UINT32_C(0x80000000),31)==UINT32_C(0x40000000));
#endif
    return 0;
}
```

C23 menyediakan checked arithmetic dan bit utilities baru, seperti stdckdint.h dan stdbit.h yang dibahas situs penulis Modern C edisi ketiga. Baseline C17 menggunakan cara di atas; jangan menambahkan header C23 tanpa feature gate.

## CSP08.09 — Performance investigation dan reproducible benchmark

Benchmark adalah eksperimen, bukan slogan. Nyatakan pertanyaan terlebih dahulu: apakah perubahan mengurangi latency commit, throughput per elemen, total waktu program atau penggunaan memori?

Untuk contoh locality, bandingkan sum yang sama pada dua urutan traversal. Pastikan hasil cocok sebelum mencatat waktu. Uji ukuran yang memuat berbagai working set, bukan satu ukuran saja. Untuk mencegah optimizer menghilangkan pekerjaan, gunakan kernel dalam unit terpisah tanpa LTO dan konsumsi hasilnya. Periksa assembly aktual; jangan menganggap volatile pada seluruh data adalah cara netral karena mengubah akses.

Berikut resep eksperimen yang dapat dijalankan pembaca. Kode standalone tes sebelumnya dipakai untuk verifikasi hasil; kode berikut sengaja dua file dan belum diuji eksekusi waktunya.

kernel.c:

```c
#include <stddef.h>
unsigned long row_kernel(const unsigned *a,size_t n) {
    unsigned long sum=0;
    for(size_t i=0;i<n;++i)
        for(size_t j=0;j<n;++j) sum+=a[i*n+j];
    return sum;
}
unsigned long col_kernel(const unsigned *a,size_t n) {
    unsigned long sum=0;
    for(size_t j=0;j<n;++j)
        for(size_t i=0;i<n;++i) sum+=a[i*n+j];
    return sum;
}
```

Kontrak dua kernel: n*n representable dalam size_t, a menunjuk setidaknya n*n objek valid. Driver tetap n=256, data dibatasi 0..31.

bench.c:

```c
#include <time.h>
#include <stddef.h>
#include <stdio.h>
#include <stdlib.h>
enum { SIDE=256, REPS=100 };
static unsigned data[(size_t)SIDE*SIDE];
unsigned long row_kernel(const unsigned *,size_t);
unsigned long col_kernel(const unsigned *,size_t);
typedef unsigned long (*kernel)(const unsigned *,size_t);
static int run(const char *name,kernel k,unsigned long target) {
    unsigned long sum=0;
    clock_t begin=clock();
    if(begin==(clock_t)-1) return 0;
    for(int i=0;i<REPS;++i) sum+=k(data,SIDE);
    clock_t end=clock();
    if(end==(clock_t)-1 || end<begin) return 0;
    if(sum!=(unsigned long)REPS*target) return 0;
    printf("%s CPU seconds %.9f checksum %lu\n",name,
           ((double)end-(double)begin)/CLOCKS_PER_SEC,sum);
    return 1;
}
int main(int argc,char **argv) {
    (void)argv;
    for(size_t i=0;i<(size_t)SIDE*SIDE;++i) data[i]=(unsigned)(i%32);
    unsigned long a=row_kernel(data,SIDE), b=col_kernel(data,SIDE);
    if(a!=1015808ul || b!=a) return EXIT_FAILURE;
    if(argc>1)
        return run("column",col_kernel,a)&&run("row",row_kernel,a)
               ? EXIT_SUCCESS:EXIT_FAILURE;
    return run("row",row_kernel,a)&&run("column",col_kernel,a)
           ? EXIT_SUCCESS:EXIT_FAILURE;
}
```

Prediksi checksum satu traversal:

```math
\frac{256^2}{32}\cdot\frac{31\cdot32}{2}
=1015808.
```

Untuk 100 traversal, checksum 101580800, representable unsigned long yang minimal 32 bit. Resep ini mengasumsikan target umum yang dapat menyimpan array tersebut; bukan target embedded minimal.

```sh
gcc -std=c17 -O2 -fno-lto -c kernel.c -o kernel.o
gcc -std=c17 -O2 -fno-lto -c bench.c -o bench.o
gcc kernel.o bench.o -o bench
./bench
./bench reverse
objdump -dr kernel.o
```

Jalankan order bergantian banyak kali dan simpan stdout+environment. CPU seconds adalah estimasi CPU time setelah warmup, bukan wall latency. Jika interval terlalu pendek atau tidak terwakili timer, tambah REPS yang masih memenuhi tipe/checksum, bukan mengarang angka.

Buat ledger hasil dengan commit, compiler/version/target, CPU/OS, flags, seed, ukuran, REPS, mode warm/cold, command, checksum, seluruh sampel, median, persentil bila sampel cukup, dan batas ekstrapolasi. Catat apakah kernel mengalami vectorization atau perubahan traversal oleh optimizer.

Jika perubahan mengurangi waktu suatu bagian sebesar 10%, dan bagian itu mencakup 20% total waktu, dampak end-to-end dibatasi: waktu awal dinormalisasi 1, bagian lain 0.8, bagian yang diperbaiki 0.2 menjadi 0.18 (pengurangan waktu 10%). Total 0.98, bukan 0.90. Speedup:

```math
1/0.98\approx 1.0204.
```

Ini model sederhana, bukan hasil benchmark. Gunakan profiling untuk memilih bagian dominan, perbaiki satu hipotesis per eksperimen, uji regresi hasil, kemudian ulangi pengukuran.


## Latihan bertingkat

**L1.** Apa temporal locality?

**L2.** Apa spatial locality?

**L3.** Line64 byte, elemen4 byte. Kapasitas?

**L4.** 256 elemen contiguous, selaras64, size4. Jumlah line?

**L5.** Akses indeks 0,16,...,240. Berapa elemen dan line?

**L6.** Offset a[2][3] untuk kolom16?

**L7.** Row-major: j inner. Stride?

**L8.** Row-major: i inner, kolom16. Stride?

**L9.** Apakah stride besar pasti lebih lambat?

**L10.** Kapan SoA layak dipertimbangkan?

**L11.** Apa aliasing?

**L12.** Mengapa compiler perlu informasi aliasing?

**L13.** Apakah cast pointer arbitrary lalu dereference cara portable membaca representasi?

**L14.** Apa cara membaca representasi byte objek yang sah?

**L15.** Apakah restrict melakukan pengecekan overlap runtime?

**L16.** dst==src untuk add_vectors restrict n>0. Sah?

**L17.** Apakah inline selalu menghasilkan inline machine code?

**L18.** Apa arti LTO?

**L19.** Apakah -O3 selalu lebih cepat dari -O2?

**L20.** Apakah -O0 membuat UB legal?

**L21.** Apa beda CPU time dan wall time?

**L22.** CLOCKS_PER_SEC=1000, delta ticks50. Waktu?

**L23.** Apa arti clock()=(clock_t)-1?

**L24.** Apakah TIME_UTC menjamin monotonic time?

**L25.** Kapan warmup salah untuk tujuan uji?

**L26.** Apa risiko selalu menjalankan A lalu B?

**L27.** IPC 600 instruksi, 300 cycle?

**L28.** IPC naik tetapi instruksi berlipat. Kesimpulan speedup?

**L29.** Median data 12,13,14,100 µs?

**L30.** Mean data sama?

**L31.** Apakah outlier otomatis harus dibuang?

**L32.** Mengapa cek overflow signed sebelum operasi?

**L33.** INT_MAX+1, hasil kontrak add_int?

**L34.** INT_MIN−1, hasil?

**L35.** SIZE_MAX×2, multiply_size?

**L36.** SIZE_MAX×0, multiply_size?

**L37.** Mengapa rotasi count0 ditangani terpisah?

**L38.** Apakah cache-misses perf selalu berarti L1 misses?

**L39.** Mengapa checksum benchmark penting?

**L40.** Mengapa benchmark perlu merekam compiler flags?

## Evaluasi mandiri

Skor 4 per soal, target 32/40. Jangan menggunakan angka ilustratif sebagai benchmark nyata. Jawaban yang memakai asumsi cache atau ABI harus menyatakan asumsi.

**E1.** Array 512×32, elemen 4 byte, alamat awal aligned64. Line berbeda satu traversal penuh?

**E2.** Offset elemen a[4][3] pada matriks dengan 32 kolom, byte offset bila size4?

**E3.** Dua pointer overlap hanya untuk pembacaan tanpa perubahan. Apakah restrict selalu melarang overlap itu?

**E4.** Rancang uji A/B -O2 vs -O3.

**E5.** clock ticks awal100, akhir155, CLOCKS_PER_SEC1000. CPU time dan µs?

**E6.** Rotasi 0x80000001 kiri1 bit?

**E7.** Rotasi 0x80000000 kiri31 bit?

**E8.** Hitung checksum satu traversal 256×256 dengan nilai i mod32, dan 100 traversal.

**E9.** Bagian 25% waktu dipercepat dengan mengurangi waktu bagiannya 40%. Total normalized dan speedup?

**E10.** Susun evidence ledger benchmark lengkap.

## Kunci dan pembahasan

**L1.** Penggunaan kembali data baru-baru ini.

**L2.** Penggunaan alamat dekat satu sama lain.

**L3.** 16 elemen bila selaras.

**L4.** 16 line.

**L5.** 16 elemen menyentuh 16 line pada asumsi.

**L6.** 2×16+3=35 elemen.

**L7.** Satu elemen.

**L8.** 16 elemen.

**L9.** Tidak; cache/working set/hardware menentukan.

**L10.** Ketika operasi sering memakai sebagian field, SIMD atau dense access field.

**L11.** Beberapa jalur akses dapat menunjuk objek yang sama.

**L12.** Write via satu pointer mungkin mengubah nilai yang dibaca pointer lain.

**L13.** Tidak; effective type dan alignment membatasi akses.

**L14.** Melalui unsigned char atau memcpy yang memenuhi syarat.

**L15.** Tidak; kontrak atas akses yang diasumsikan compiler.

**L16.** Tidak pada kontrak contoh.

**L17.** Tidak.

**L18.** Link-time optimization, optimisasi lintas unit saat link.

**L19.** Tidak, ukur workload.

**L20.** Tidak.

**L21.** CPU time aktif prosesor; wall time waktu berlalu termasuk menunggu.

**L22.** 0.05 s.

**L23.** Processor time tak tersedia.

**L24.** Tidak.

**L25.** Ketika targetnya cold-start.

**L26.** B memperoleh kondisi cache/thermal berbeda secara sistematis.

**L27.** 2.

**L28.** Belum pasti; hitung waktu/total cycles dan beban.

**L29.** (13+14)/2=13.5 µs.

**L30.** 139/4=34.75 µs.

**L31.** Tidak; tetapkan alasan/kebijakan dan pertahankan tail jika relevan.

**L32.** Setelah overflow, UB sudah terjadi.

**L33.** false, output tidak berubah.

**L34.** false, output tidak berubah.

**L35.** false, output tidak berubah.

**L36.** true, produk nol.

**L37.** Rumus umum akan shift selebar32 pada salah satu sisi, invalid jika width tepat32.

**L38.** Tidak, baca definisi event dan dukungan CPU.

**L39.** Mempertahankan outcome yang dibandingkan dan mendeteksi hasil salah.

**L40.** Flags dapat mengubah instruksi, optimisasi dan kontrak semantik yang diizinkan.

**E1.** 512×32×4/64=1024 line pada model.

**E2.** (4×32+3)×4=524 byte.

**E3.** Tidak; restrict mengatur association akses terutama objek yang dimodifikasi. Kontrak fungsi add_vectors sendiri berbeda.

**E4.** Pin source/input/target, build bersih dua flags, cek outcome, inspeksi assembly, order bergantian, ukur sampel dan sebaran.

**E5.** 0.055 s = 55000 µs.

**E6.** 0x00000003.

**E7.** 0x40000000.

**E8.** 2048×496=1015808; ×100=101580800.

**E9.** 0.75+0.25×0.6=0.90; speedup 1/0.9≈1.111.

**E10.** Revisi, target/CPU/OS/toolchain, flags, command, data/seed/dimensi, warm/cold, checksum, sampel mentah, statistik, batas dukungan counter dan ekstrapolasi.

## Kredit sumber dan batas

- K33 [Modern C edisi 3, Ch16 Performance, pengantar actual terbuka](https://livebook.manning.com/book/modern-c-third-edition/chapter-16) serta [situs penulis](https://gustedt.gitlabpages.inria.fr/modern-c/). Pengantar membahas prioritas keselamatan dan lingkup inline/restrict/measurement. Isi penuh §§16.1–16.4 tidak tersedia di preview; tidak diklaim dibaca. Standar/API pendukung di bawah dipakai untuk rincian teknis. Kode naskah C17 independen, tidak memakai fasilitas stdckdint.h/stdbit.h C23.
- K35 [CS:APP3e Ch6 mountain.c](https://csapp.cs.cmu.edu/3e/ics3/code/mem/mountain/mountain.c) actual source resmi penulis, pola variasi working set/stride, warmup dan pengukuran, bukan reproduction kode. [Ch5 vec.c](https://csapp.cs.cmu.edu/3e/ics3/code/opt/vec.c), batas indeks dan storage.
- K23 [WG14 N3096](https://www.open-std.org/jtc1/sc22/wg14/www/docs/n3096.pdf) §5.1.2.3, §6.3.1.1–3, §6.5/.7, §6.7.3.1 serta §7.29.2.1, draft C23 pp12–14,44–46,71,85,120–122,399. C17 clock() baseline dan checked arithmetic manual; jangan memakai fitur baru draft sebagai portabilitas C17.
- K36 [GCC 14.2 Optimize Options](https://gcc.gnu.org/onlinedocs/gcc-14.2.0/gcc/Optimize-Options.html), -O2/-O3/-Os, -fstrict-aliasing, -flto; [Linux kernel userspace debugging, perf section](https://docs.kernel.org/process/debugging/userspace_debugging_guide.html), counter support and measurement. Perintah benchmark adalah resep reproduksi yang belum dijalankan di lingkungan ini. Tidak ada angka performa aktual yang diklaim.

Audit perhitungan independen JavaScript: 131.461 kasus model (rotasi 32 bit, cek signed addition 8 bit dan perkalian ukuran 8 bit secara exhaustive, checksum dan statistik). Ini memeriksa matematika algoritme, bukan hasil kompilasi/runtime C. Gate C17 terpisah memeriksa contoh bertanda.
