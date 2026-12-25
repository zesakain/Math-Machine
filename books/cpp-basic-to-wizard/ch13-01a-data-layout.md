# Bab 13.1 A — Data layout, locality dan biaya pemindahan nilai

Performa C++ tidak berasal dari satu keyword. Program harus terlebih dahulu benar, kemudian kita mengukur di mana waktu dan memori digunakan. Bab ini memperkenalkan model tata letak data dan biaya akses, dengan contoh yang menguji hasil semantik, bukan mengklaim angka benchmark nyata.

Rujukan standar adalah working draft C++23 N4950 (tag n4950, commit 4e4de1df8ee941255b653b61d0a62050b34cf8c9). Contoh yang ditandai C++20 menghindari fitur C++23 yang belum tentu tersedia pada setiap toolchain.

## CPW13.01 — Array of Structures dan Structure of Arrays

*Array of Structures* (AoS) berarti daftar record, setiap record memuat seluruh field. *Structure of Arrays* (SoA) berarti kumpulan array field yang indeksnya berkaitan. Keduanya bisa merepresentasikan entitas yang sama dengan penempatan data berbeda.

Misal partikel memiliki tiga koordinat x,y,z dan massa. AoS menyusun x0,y0,z0,m0 lalu x1,y1,z1,m1. SoA menyusun seluruh x terlebih dahulu, seluruh y, seluruh z dan seluruh massa dalam array terpisah.

Jika satu sistem hanya menjumlahkan x, SoA memberi urutan x yang berdekatan. Pada AoS, jarak x berikutnya adalah stride record. *Stride* berarti jarak antara dua elemen yang diakses berturut-turut dalam pola tertentu.

Model hipotetis: tiap field 4 byte, record 16 byte tanpa padding, cache line 64 byte, array dimulai pada batas line. Untuk N=1024:

```math
B_{\mathrm{AoS}}=1024\cdot16=16384\text{ byte}
```

Bagian record x yang benar-benar digunakan 4096 byte. Jika setiap line AoS yang disentuh dimuat sekali, lintasan dapat menyentuh 256 line. Untuk SoA, x saja menempati 4096 byte atau 64 line. Jumlah line pada model berbeda empat kali, tetapi itu bukan jaminan latency empat kali; hardware prefetch, bandwidth, cache state dan compiler memengaruhi.

Jika setiap operasi memerlukan seluruh x,y,z,m dari satu record, AoS mungkin lebih nyaman karena semua field berdekatan. SoA membutuhkan invariant tambahan: empat array mempunyai jumlah dan pemetaan indeks konsisten. Jika satu array dipindahkan tanpa array lainnya, entitas menjadi tidak sinkron.

Kode berikut membandingkan hasil dua layout secara fungsional. Perhitungan integer kecil menghindari perbedaan rounding.

<!-- cxx20-test: cpw13-aos-soa -->
```cpp
#include <array>
#include <cassert>
#include <cstddef>
#include <cstdint>

struct Particle {
    std::uint32_t x, y, z, mass;
};

int main() {
    constexpr std::size_t n = 32;
    std::array<Particle,n> aos{};
    std::array<std::uint32_t,n> xs{}, ys{}, zs{}, masses{};
    for (std::size_t i=0; i<n; ++i) {
        const auto v=static_cast<std::uint32_t>(i);
        aos[i]={v,2u*v,3u*v,1u};
        xs[i]=v; ys[i]=2u*v; zs[i]=3u*v; masses[i]=1u;
    }
    std::uint64_t a=0,b=0, all_a=0,all_b=0;
    for (std::size_t i=0; i<n; ++i) {
        a+=aos[i].x; b+=xs[i];
        all_a+=aos[i].x+aos[i].y+aos[i].z+aos[i].mass;
        all_b+=xs[i]+ys[i]+zs[i]+masses[i];
    }
    assert(a==496 && a==b);
    assert(all_a==3008 && all_a==all_b);
}
```

Jumlah x adalah 0+1+...+31=496. Jumlah semua field adalah 6×496+32=3008. Test memverifikasi ekuivalensi hasil pada data ini, bukan throughput, jarak cache aktual atau vectorization.

**Landasan pengetahuan.** Tata letak adalah hipotesis terhadap pola akses. Ukur workload nyata sebelum memilih; hindari mengubah interface publik semata demi tebakan cache.

## CPW13.02 — Alignment, padding dan object layout

*Alignment* berarti syarat keselarasan alamat penyimpanan objek. *Padding* adalah ruang tambahan yang dapat dipakai implementasi untuk memenuhi alignment atau layout. Layout adalah penempatan subobjek dalam representasi objek.

Dalam C++, sizeof(T) memberi ukuran objek lengkap tipe T dalam satuan byte C++. Byte C++ tidak secara universal delapan bit; CHAR_BIT memberi banyak bit per byte. alignof(T) memberi kebutuhan alignment untuk objek lengkap. Array T memiliki elemen berurutan, stride sizeof(T), sehingga padding antar-elemen tercakup dalam ukuran objek T.

Model ABI hipotetis dengan char ukuran/alignment 1, int32 ukuran/alignment 4, int16 ukuran/alignment 2. Pertimbangkan record char c, int32 x, int16 y.

Langkah layout pendekatan biasa:

1. c di offset 0, ukuran 1.
2. x perlu offset kelipatan 4, jadi mulai 4; ada 3 byte padding.
3. y di offset 8, ukuran 2.
4. Ukuran akhir dibulatkan ke alignment record 4; total 12, tail padding 2.

Jika urutan x,y,c, offset 0,4,6, lalu total dibulatkan menjadi 8. Payload tetap 7 byte, padding 1. Ini perhitungan model ABI, bukan ketentuan universal setiap compiler dan tipe.

Gunakan fungsi pembulatan ke kelipatan a untuk model placement:

```math
\operatorname{alignup}(x,a)=a\left\lceil\frac{x}{a}\right\rceil
```

Untuk x=10,a=4, hasil 12. Jangan memakai formula yang menyebabkan unsigned overflow pada nilai mesin yang sangat besar tanpa pemeriksaan.

C++23 N4950 memberi aturan member layout untuk non-variant non-static data members dengan ukuran nonzero: anggota yang dideklarasikan lebih kemudian mempunyai alamat lebih tinggi dalam class object; tetapi alignment, inheritance, virtual function, bit-field, no_unique_address, dan ABI dapat menambah detail. Jangan memperluas aturan ini menjadi jaminan offset tertentu untuk semua class atau semua edisi C++.

Standard-layout dan trivially copyable adalah properti berbeda. Standard-layout membantu penalaran tertentu tentang kompatibilitas layout dan offsetof; trivially copyable terkait aturan menyalin representasi byte untuk tipe tertentu. Keduanya tidak berarti bentuk file portabel lintas platform.

alignas meminta alignment tertentu bila sah dan didukung. alignas tidak boleh melemahkan alignment natural objek. Padding ekstra meningkatkan memory footprint; sering bermanfaat atau merugikan tergantung pola akses.

Fixture berikut memeriksa properti standar pada compiler yang menjalankan test, tanpa mengunci offset hipotetis di atas. offsetof hanya digunakan pada tipe standard-layout.

<!-- cxx20-test: cpw13-layout-inspection -->
```cpp
#include <cassert>
#include <cstddef>
#include <cstdint>
#include <type_traits>

struct A {
    char c;
    std::uint32_t x;
    std::uint16_t y;
};
struct B {
    std::uint32_t x;
    std::uint16_t y;
    char c;
};
struct alignas(16) Aligned {
    int value;
};

int main() {
    static_assert(std::is_standard_layout_v<A>);
    static_assert(std::is_trivially_copyable_v<A>);
    static_assert(std::is_standard_layout_v<B>);
    static_assert(offsetof(A,c)==0);
    static_assert(offsetof(A,x)>offsetof(A,c));
    static_assert(offsetof(A,y)>offsetof(A,x));
    static_assert(sizeof(A)>=sizeof(char)+sizeof(std::uint32_t)+sizeof(std::uint16_t));
    static_assert(sizeof(A)%alignof(A)==0);
    static_assert(sizeof(B)%alignof(B)==0);
    static_assert(alignof(Aligned)>=16);
    static_assert(sizeof(Aligned)%alignof(Aligned)==0);
    A a{'q',42u,7u};
    assert(a.c=='q' && a.x==42u && a.y==7u);
}
```

Pada Linux CI, tipe uint32_t/uint16_t dan alignment 16 tersedia pada target yang ditentukan. Test tidak mengasumsikan ukuran persis A/B, dan tidak menyatakan B selalu lebih kecil. Hasil sizeof aktual harus diobservasi pada target.

**Landasan pengetahuan.** Standar menentukan constraint, ABI menentukan banyak detail, compiler aktual menghasilkan layout. Gunakan sizeof/alignof/offsetof dengan syarat yang tepat dan dokumentasikan target. Jangan serialisasi raw struct memakai asumsi padding.

## CPW13.03 — Locality, cache dan pengukuran

*Locality* berarti kecenderungan akses data yang berdekatan waktu atau tempat. Temporal locality: data yang baru digunakan mungkin segera dipakai lagi. Spatial locality: alamat dekat mungkin segera diakses.

Array kontigu membantu spatial locality pada traversal sekuensial. Linked structure dapat tersebar di heap, meningkatkan indirection dan cache/TLB miss. Namun linked structure mungkin cocok untuk operasi tertentu yang membutuhkan identitas/node stability. Pilihan container harus mempertimbangkan kompleksitas, lifetime dan pola akses, bukan hanya satu loop.

Model matriks row-major 16×16 dengan elemen 4 byte. Satu baris memerlukan 64 byte. Jika cache line 64 byte dan matriks ter-align dengan batas line, traversal per baris memanfaatkan seluruh 16 elemen dalam line. Traversal per kolom mengakses stride 64 byte; satu kolom menyentuh 16 line. Jika cache cukup menahan seluruh matriks, kolom berikutnya dapat reuse line, sehingga model tidak boleh menghitung semua line sebagai miss baru tanpa asumsi kapasitas.

Cache hit/miss counter dari performance monitoring unit bukan identik dengan semua operasi memori program. Event yang tersedia dan definisinya tergantung CPU/OS. Event cache-misses pada alat tertentu mungkin tidak mewakili semua level cache, dan sampling memiliki bias. Periksa dokumentasi target.

Misalkan lintasan membaca N=1.000.000 nilai uint32 pada platform 8-bit byte. Payload minimal 4.000.000 byte. Jika durasi terukur 2 ms, throughput payload nominal:

```math
\frac{4\cdot10^6}{0.002}=2\cdot10^9\text{ byte/s}
```

Angka ini bukan bandwidth DRAM yang wajib terjadi. Data bisa sudah di cache, hardware dapat membaca tambahan line, dan operasi lain ikut memengaruhi waktu. Jika payload hanya bagian record, traffic actual dapat lebih besar atau lebih kecil dari model tergantung reuse.

Cara menguji locality secara bertanggung jawab:

1. Pastikan dua algoritme memproduksi hasil yang sama.
2. Tentukan ukuran data yang melintasi beberapa kapasitas cache (jika diketahui), pola traversal dan state awal.
3. Pisahkan setup/allocation dari waktu akses jika itu pertanyaan yang diukur.
4. Ulangi, simpan metrik distribusi serta konfigurasi.
5. Jika tersedia, kumpulkan counter dengan definisi event yang sesuai; jangan menganggap semua counter dapat dibandingkan antar-CPU.

**Landasan pengetahuan.** C++ tidak menjanjikan latency cache. Model menjelaskan hipotesis; pengukuran dengan lingkungan tertentu memberi bukti performa. Jangan menganggap kode yang tampak sekuensial pasti di-vectorize atau memory-bound.

## CPW13.04 — False sharing dan partitioning kerja

*False sharing* berarti thread berbeda memodifikasi data berbeda yang kebetulan berada pada unit koherensi/cache line yang sama, sehingga hardware dapat memindahkan kepemilikan line bolak-balik. Ini bisa terjadi meski program bebas data race.

Misal dua counter atomik masing-masing 8 byte, line model 64 byte. Bila counter A berada offset 0 dan B offset 8 dari line yang sama, setiap thread mengubah counter sendiri. Lokasi bahasa berbeda, tetapi protokol koherensi hardware mungkin bekerja pada line yang sama. Mengubah keduanya menjadi nonatomik tanpa protokol bukan solusi.

Salah satu strategi ialah partitioning (pembagian) data: tiap worker mengelola block/array sendiri, lalu menggabungkan hasil sekali. Pada kasus counter yang independen, padding/alignment sesuai platform mungkin memisahkan counter. Namun ukuran line berbeda, padding memperbesar working set, dan tidak otomatis mengatasi true sharing (dua thread memang membutuhkan lokasi sama).

C++17 memperkenalkan hardware_destructive_interference_size dan hardware_constructive_interference_size pada implementasi yang mendukungnya. Nilai pertama merupakan offset minimum yang direkomendasikan implementasi untuk menghindari destructive interference, bukan pengukuran pasti semua cache line/perangkat. Ketersediaan library dan konfigurasi compiler perlu dipastikan.

Model pembagian kerja: jumlah 1 sampai N. Dua worker memproses interval disjoint [0,500) dan [500,1000) pada indeks 0-based, masing-masing menjumlahkan i+1. Gabung setelah join.

```math
1+2+\cdots+1000=\frac{1000\cdot1001}{2}=500500
```

Kode menggunakan partial result berbeda per thread dan membaca setelah join. alignas(64) menunjukkan opsi layout pada target yang menerima alignment tersebut. Test ini tidak mengukur koherensi hardware, durasi atau false sharing.

<!-- cxx20-test: cpw13-partitioned-sum -->
```cpp
#include <array>
#include <cassert>
#include <cstdint>
#include <thread>

struct alignas(64) Partial {
    std::uint64_t sum = 0;
};

int main() {
    std::array<Partial,2> p{};
    auto work = [&](unsigned k, unsigned first, unsigned last) {
        std::uint64_t local=0;
        for (unsigned i=first;i<last;++i)
            local += i+1u;
        p[k].sum=local;
    };
    std::thread a(work,0u,0u,500u);
    std::thread b(work,1u,500u,1000u);
    a.join();
    b.join();
    assert(p[0].sum==125250u);
    assert(p[1].sum==375250u);
    assert(p[0].sum+p[1].sum==500500u);
}
```

Dua worker menulis objek partial berbeda, tidak ada akses konflik ke objek sama. Main membaca setelah join. Padding bukan penyebab program bebas data race; pemisahan ownership dan sinkronisasi yang membuatnya aman.

Untuk data array besar, pembagian block kontigu dapat mengurangi false sharing dibanding interleaved assignment seperti thread0 mengubah indeks genap dan thread1 ganjil. Tetapi jika chunk boundary jatuh pada line yang sama, konflik masih mungkin pada perbatasan. Ukur dengan data size dan target yang jelas; jangan memprediksi universal.

## CPW13.05 — Copy, move, biaya dan value semantics

*Copy* berarti membentuk nilai baru yang setara dengan sumber sesuai kontrak tipe. *Move* berarti memindahkan atau memanfaatkan keadaan sumber ketika sumber boleh berubah. Value semantics berarti objek berperilaku seperti nilai independen, tidak sekadar dua handle yang tanpa sengaja berbagi mutasi.

Untuk std::vector besar, copy dapat mengalokasikan dan menyalin elemen. Move constructor pada kondisi allocator yang sesuai dapat memindahkan storage secara efisien; move dengan allocator tertentu atau move assignment yang allocator-nya tidak kompatibel dapat memerlukan pemindahan per elemen. Untuk std::array<T,N>, move bekerja per elemen, bukan sekadar berpindah pointer ke heap.

std::move adalah cast yang menghasilkan xvalue, tidak otomatis melakukan pemindahan data. Overload resolution memilih operasi yang tersedia. Jika sumber const, move biasa yang membutuhkan non-const rvalue mungkin tidak dapat dipilih; copy mungkin terjadi.

Moved-from standard-library objects pada umumnya valid tetapi state tidak ditentukan kecuali aturan tipe memberi janji lebih kuat. Artinya dapat dihancurkan dan operasi yang memenuhi precondition masih sah; jangan menganggap semua objek moved-from kosong.

Return by value tidak selalu copy/move. C++17 ke atas memiliki guaranteed elision untuk bentuk prvalue tertentu. NRVO (named return value optimization) untuk named local tertentu boleh dilakukan tetapi bukan semua kondisi wajib. Menulis return std::move(local) dapat menghambat NRVO; jangan menambah move tanpa alasan.

Fixture berikut membedakan biaya konseptual dengan counter copy/move milik tipe belajar. Test menghindari elision ambigu dengan copy dari lvalue yang sudah ada dan move dari xvalue yang eksplisit.

<!-- cxx20-test: cpw13-copy-move-count -->
```cpp
#include <cassert>
#include <utility>
#include <vector>

struct Buffer {
    std::vector<int> data;
    inline static int copies=0;
    inline static int moves=0;
    explicit Buffer(int value):data{value, value+1} {}
    Buffer(const Buffer& other):data(other.data) { ++copies; }
    Buffer(Buffer&& other) noexcept:data(std::move(other.data)) { ++moves; }
};

int main() {
    Buffer a(4);
    Buffer b(a);
    assert(Buffer::copies==1 && Buffer::moves==0);
    b.data[0]=99;
    assert(a.data[0]==4);
    Buffer c(std::move(b));
    assert(Buffer::copies==1 && Buffer::moves==1);
    assert(c.data.size()==2 && c.data[0]==99 && c.data[1]==5);
    b.data.clear();
    assert(b.data.empty());
}
```

Kita memeriksa copy independence dan bahwa objek dipindah masih dapat dipakai sesuai operasi clear yang sah. Tidak memeriksa bahwa b.data kosong segera sesudah move. Counter menunjukkan jumlah constructor, tidak mengukur alokasi, byte traffic atau wall time.

Rule of Zero: gunakan tipe anggota yang sudah mengelola ownership/copy/move/destruction jika cukup, sehingga class tidak perlu manual special members. Tipe Buffer di atas sengaja menambah constructor untuk instrumentation; bukan desain yang selalu diperlukan pada produksi.

**Landasan pengetahuan.** Biaya copy/move tergantung tipe, allocator, value category, compiler dan kondisi runtime. Uji semantik dahulu, ukur biaya bila memang critical. Jangan mengorbankan ownership/lifetime untuk menghilangkan copy yang belum terbukti bermasalah.


## Latihan (40 soal)

Kerjakan delapan soal per unit. Pastikan membedakan angka model dan hasil pengukuran.

1. Apa AoS?
2. Apa SoA?
3. N=128 record 16B, total?
4. N=128 x 4B, SoA x saja?
5. Line64, awal aligned, data 512 byte. Jumlah line?
6. AoS 16B, jarak x antarrecord?
7. Mengapa SoA perlu index invariant?
8. Apakah SoA selalu lebih cepat?
9. Apa sizeof(T)?
10. Apa alignof(T)?
11. alignup(13,4)?
12. Model char1,int32align4. Offset int setelah char?
13. Record char1 int4, align4. Total model?
14. Apakah offsetof aman untuk semua class?
15. Apakah trivially copyable berarti standard-layout?
16. Apakah C++ byte selalu 8 bit?
17. Apa temporal locality?
18. Apa spatial locality?
19. Matriks row-major 8 kolom, elem4. Stride kolom?
20. N=2000 elemen 4B. Payload?
21. Payload 8000 byte/1 ms. Throughput?
22. Apakah throughput payload sama DRAM BW?
23. Mengapa mengukur warm/cold cache berbeda?
24. Apakah setiap cache counter bisa dibandingkan antar-CPU?
25. Apa false sharing?
26. Apakah false sharing sama data race?
27. Apa true sharing?
28. Dua worker menulis index berbeda lalu main baca setelah join. Apa manfaat join?
29. Jumlah1..100?
30. Mengapa padding tidak otomatis mempercepat?
31. Apa manfaat local reduction?
32. Apakah alignas64 membuktikan cache line64?
33. Apa std::move lakukan langsung?
34. Apakah move selalu O(1)?
35. Copy vector A ke B, ubah B. A harus ikut berubah?
36. Apakah moved-from vector pasti kosong?
37. Apa NRVO?
38. Mengapa return std::move(local) berisiko?
39. Apa rule of zero?
40. Counter constructor sama dengan waktu?

## Evaluasi (10 soal)

Target 32/40; tiap soal 4 poin: konsep 1, metode 2, hasil/batas 1.

1. N=256 record 32 byte, hanya field4 byte, line64 awal aligned. Hitung model line AoS/SoA.
2. Model field ukuran/alignment 1/1,8/8,2/2. Layout urutan tersebut dan total.
3. Reorder 8/8,2/2,1/1. Total model?
4. Matriks 32 kolom uint32 row-major. Stride per kolom?
5. Payload 12 MB selesai 4 ms. BW payload?
6. Thread A/B mengubah counter berbeda dalam line sama. Rancang mitigasi tanpa menghilangkan sinkronisasi.
7. Jumlah 1..400 dibagi1..200 dan201..400. Cek partial.
8. Copy constructor satu dan move constructor satu, apa yang belum diketahui?
9. Mengapa move dari const vector mungkin copy?
10. Rancang tes yang membedakan value correctness dari layout perf.

## Solusi latihan

1. Array record, field satu entitas berdekatan.
2. Array terpisah per field, indeks berkaitan.
3. 2048 byte.
4. 512 byte.
5. 8.
6. 16 byte.
7. Field entitas harus tetap saling terkait.
8. Tidak.
9. Ukuran objek lengkap dalam byte C++.
10. Kebutuhan alignment objek lengkap tipe T.
11. 16.
12. 4.
13. 8.
14. Tidak, standard-layout portable; lain conditionally-supported.
15. Tidak.
16. Tidak, periksa CHAR_BIT.
17. Akses lokasi sama berdekatan waktu.
18. Akses alamat dekat.
19. 32 byte.
20. 8000 byte.
21. 8 MB/s desimal.
22. Tidak.
23. Keadaan awal cache memengaruhi hit/miss.
24. Tidak; event definition berbeda.
25. Thread mengubah objek berbeda dalam line koherensi sama.
26. Tidak.
27. Akses pada data/lokasi yang sama memang diperlukan.
28. Sinkronisasi selesai dan pembacaan hasil setelah worker.
29. 5050.
30. Working set membesar dan target berbeda.
31. Kurangi update shared line dan gabung sekali.
32. Tidak.
33. Cast kategori nilai xvalue.
34. Tidak.
35. Tidak untuk value semantics vector.
36. Tidak.
37. Optimisasi elisi copy/move untuk named return local yang memenuhi syarat.
38. Dapat menghambat NRVO.
39. Andalkan member yang sudah mengelola resource, hindari special member manual jika cukup.
40. Tidak.

## Solusi evaluasi

1. AoS 8192/64=128 line; SoA 1024/64=16 line. Bukan rasio latency.
2. Offset0,8,16; raw18, total24 alignment8.
3. Offset0,8,10; raw11, total16. ABI actual perlu ukur.
4. 128 byte, baris memuat 128 B; cache miss aktual tergantung reuse.
5. 3 GB/s desimal, bukan BW DRAM terukur.
6. Local accumulators, partition alignment berdasarkan platform, gabung setelah join; uji race-freedom dan ukur.
7. 20100 dan 60100; total80200.
8. Alokasi/bytes/time/traffic; hanya hitungan operasi instrumentasi.
9. Move constructor umum membutuhkan non-const rvalue; overload copy const& bisa dipilih.
10. Uji hasil identik AoS/SoA semua input penting, lalu benchmark terukur dengan lingkungan, ukuran, setup dan distribusi terpisah.

## Kredit dan batas sumber

- K49 WG21 N4950 commit 4e4de1df8ee941255b653b61d0a62050b34cf8c9: [source/basic.tex](https://github.com/cplusplus/draft/blob/4e4de1df8ee941255b653b61d0a62050b34cf8c9/source/basic.tex) [basic.align], [basic.types.general]; [source/classes.tex](https://github.com/cplusplus/draft/blob/4e4de1df8ee941255b653b61d0a62050b34cf8c9/source/classes.tex) [class.mem.general], [class.prop], [class.copy.ctor], [class.copy.elision]; [source/containers.tex](https://github.com/cplusplus/draft/blob/4e4de1df8ee941255b653b61d0a62050b34cf8c9/source/containers.tex) container layout/requirements, [source/lib-intro.tex](https://github.com/cplusplus/draft/blob/4e4de1df8ee941255b653b61d0a62050b34cf8c9/source/lib-intro.tex) moved-from library types. Working draft, contoh C++20 subset.
- K50 [C++ Core Guidelines](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines), Per.1–7 (performance evidence), Per.16–19 (compact/predictable data), C.61, C.64–66 (copy/move contract). Guidance bukan aturan ABI atau hasil pengukuran.

Model layout/cache/partition dan semua kode/soal original. C++20 fixtures menguji output dan invariant portabel pada compiler CI (dengan alignment/tipe target yang disebutkan). Tidak mengklaim benchmark, counter, cache line aktual, vectorization atau performa hardware.
