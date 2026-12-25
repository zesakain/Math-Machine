# Bab 13.1 B — Allocation, vectorization, representasi byte dan benchmark

Bagian ini menutup dasar optimisasi C++ dengan pemisahan penting: kode berdasarkan kontrak bahasa, hipotesis hardware, dan pengukuran. Kita tidak memanfaatkan undefined behavior atau menghapus bagian yang diperlukan hanya agar benchmark tampak cepat.

## CPW13.06 — Allocation, polymorphic memory resource dan profiling

*Allocation* berarti memperoleh storage; construction membentuk objek di storage yang sesuai. Deallocation melepaskan storage; destruction mengakhiri lifetime objek class menurut aturan. Keduanya berkaitan tetapi tidak identik.

Banyak container melakukan alokasi ketika kapasitas perlu bertambah. std::vector::reserve dapat membantu bila jumlah elemen diperkirakan. reserve mengubah kapasitas bila perlu, bukan size. Akses element lewat operator[] di luar size tetap tidak sah meskipun kapasitas mencukupi.

Polymorphic memory resource (PMR) adalah abstraksi allocator runtime di namespace std::pmr. std::pmr::memory_resource menyediakan antarmuka allocate/deallocate dengan jumlah byte dan alignment; polymorphic_allocator memilih resource melalui pointer. Dua pmr::vector dengan tipe statis sama dapat memakai resource berbeda.

Pilihan resource seperti monotonic_buffer_resource berguna untuk pola alokasi sekumpulan objek dan pelepasan storage bersama. Individual deallocate pada monotonic resource tidak mengembalikan ruang seperti allocator umum; release atau destruction resource dapat melepaskan seluruh storage yang diperoleh dari upstream.

Resource lifetime harus melampaui semua container/objek yang masih menggunakannya. Jangan release arena ketika vector masih memiliki elemen/storage di arena. Pelepasan storage tidak menjalankan destructor setiap objek secara otomatis; destruction yang diperlukan tetap harus dilakukan.

Allocation profiling mengukur aktivitas allocator: jumlah permintaan, byte yang diminta, ukuran blok, live high-water mark, dan durasi bila diukur. Requested bytes bukan resident memory; allocator overhead, page mapping, fragmentation, cache dan kapasitas upstream dapat berbeda.

Model: 1000 record × 24 byte membutuhkan payload 24.000 byte. Jika allocator membuat overhead model 16 byte tiap request dan setiap record dialokasikan terpisah, overhead 16.000 byte. Jika satu request kontigu, overhead model 16 byte. Ini bukan angka allocator nyata; contoh menunjukkan mengapa batching bisa mengurangi overhead.

Kode berikut CountingResource mengukur jumlah permintaan dan byte outstanding pada boundary resource. Ia meneruskan permintaan ke new_delete_resource; tidak mengganti operator new global. Test menguji balance deallocation tanpa mengasumsikan strategi pertumbuhan vector atau jumlah allocation spesifik.

<!-- cxx20-test: cpw13-pmr-counter -->
```cpp
#include <cassert>
#include <cstddef>
#include <memory_resource>
#include <vector>

class CountingResource final : public std::pmr::memory_resource {
    std::pmr::memory_resource* upstream_ = std::pmr::new_delete_resource();
public:
    std::size_t calls=0, frees=0, outstanding=0;
private:
    void* do_allocate(std::size_t bytes, std::size_t align) override {
        void* p=upstream_->allocate(bytes,align);
        ++calls;
        outstanding+=bytes;
        return p;
    }
    void do_deallocate(void* p, std::size_t bytes, std::size_t align) override {
        assert(outstanding>=bytes);
        upstream_->deallocate(p,bytes,align);
        ++frees;
        outstanding-=bytes;
    }
    bool do_is_equal(const std::pmr::memory_resource& other) const noexcept override {
        return this==&other;
    }
};

int main() {
    CountingResource counted;
    {
        std::pmr::vector<int> values(&counted);
        values.reserve(64);
        assert(values.capacity()>=64 && values.empty());
        for (int i=0;i<64;++i) values.push_back(i);
        assert(values.size()==64 && values.back()==63);
        assert(counted.calls>0 && counted.outstanding>=64*sizeof(int));
    }
    assert(counted.outstanding==0 && counted.calls==counted.frees);

    alignas(std::max_align_t) std::byte arena_storage[256]{};
    std::pmr::monotonic_buffer_resource arena(
        arena_storage,sizeof(arena_storage),std::pmr::null_memory_resource());
    {
        std::pmr::vector<int> small(&arena);
        small.push_back(7);
        assert(small.front()==7);
    }
    arena.release();
}
```

Resource counting tidak thread-safe karena hanya dipakai satu thread pada contoh. Penghitung dibatasi oleh ukuran data kecil dan tidak wrap. null_memory_resource sebagai upstream pada arena menyebabkan kegagalan bila ruang awal tidak mencukupi. Test arena pada implementasi CI yang dapat memenuhi request kecil tersebut; tidak menjamin semua capacity growth policy muat dalam arena 256 byte.

Profiling sendiri menambah overhead. Jangan menyimpulkan std::pmr lebih cepat hanya karena kode di atas memakai resource khusus. Bandingkan alokasi yang sama, pola lifetime, peak memory dan workload.

**Landasan pengetahuan.** Allocation count adalah bukti pada boundary yang diinstrumentasi. Jumlah malloc seluruh program, waktu allocator dan memory resident memerlukan pengukuran tersendiri.

## CPW13.07 — SIMD, autovectorization dan optimization report

SIMD (*single instruction, multiple data*) adalah cara operasi instruksi memproses beberapa lane data sekaligus. Autovectorization berarti compiler mengubah loop scalar menjadi bentuk vektor jika legality dan profitability terpenuhi.

Misalkan loop mengisi out[i]=a[i]+b[i]. Bila array tidak overlap secara mengganggu dan setiap iterasi independen, compiler dapat memproses beberapa elemen sekaligus. Jika out bertumpang tindih dengan input pada offset tertentu, store iterasi sebelumnya mungkin mengubah load iterasi berikutnya; reorder/vectors bisa salah tanpa analisis atau runtime check.

Lane width bukan jaminan kecepatan. Jika vector 128 bit memproses int32, model memuat 4 lane. Untuk 10 elemen, ada dua kelompok penuh dan tail 2 elemen. Compiler dapat memakai scalar tail, masking atau strategi lain yang sah. Jika bottleneck memory bandwidth, peningkatan lebar vektor belum tentu meningkatkan throughput sebanding.

Floating-point sum punya pertanyaan tambahan. Penjumlahan floating-point berurutan dapat menghasilkan rounding yang berbeda dari reduction tree. Jangan mengaktifkan asumsi yang mengubah semantik float tanpa memahami kontrak numerical, NaN, signed zero, exception dan flags.

Kode berikut memakai unsigned arithmetic dengan nilai kecil, menguji hasil pada ukuran bukan kelipatan lane. Tidak ada intrinsic platform atau klaim assembly mengandung SIMD.

<!-- cxx20-test: cpw13-vectorizable-loop -->
```cpp
#include <array>
#include <cassert>
#include <cstddef>
#include <cstdint>
#include <span>

void add_arrays(std::span<const std::uint32_t> a,
                std::span<const std::uint32_t> b,
                std::span<std::uint32_t> out) {
    assert(a.size()==b.size() && a.size()==out.size());
    for (std::size_t i=0;i<out.size();++i)
        out[i]=a[i]+b[i];
}

int main() {
    std::array<std::uint32_t,10> a{},b{},out{};
    for (std::size_t i=0;i<a.size();++i) {
        const auto x=static_cast<std::uint32_t>(i);
        a[i]=x; b[i]=3u*x;
    }
    add_arrays(a,b,out);
    for (std::size_t i=0;i<out.size();++i)
        assert(out[i]==4u*static_cast<std::uint32_t>(i));
    std::array<std::uint32_t,0> empty{};
    add_arrays(empty,empty,empty);
}
```

Contoh tidak memaksa asumsi noalias yang tidak sah. Jika caller ingin hasil dari input snapshot yang tidak berubah sepanjang loop, ia perlu menetapkan/disiplin non-overlap atau membuat copy sesuai kontrak. Contoh test memakai tiga array disjoint.

Optimization report adalah pesan compiler tentang keputusan transformasi. Contoh perintah manual pada file loop.cpp, dengan toolchain yang mendukung option:

```text
clang++ -std=c++20 -O3 -Rpass=loop-vectorize -Rpass-missed=loop-vectorize -Rpass-analysis=loop-vectorize -c loop.cpp
g++ -std=c++20 -O3 -fopt-info-vec-optimized -fopt-info-vec-missed -c loop.cpp
```

Clang Rpass melaporkan transformasi, Rpass-missed peluang terlewat dan Rpass-analysis alasan analisis bila pass mendukung. GCC fopt-info-vec-* melaporkan optimizer vectorization pada kelompok yang tersedia. Nama pass, detail pesan dan pilihan default berubah antar-versi; cek dokumentasi dan --version.

Kedua command tidak dijalankan oleh naskah ini. CI menguji correctness fixture di O0/O2/UBSan, bukan vectorization report atau actual SIMD. Untuk memeriksa assembly, gunakan -S atau disassembler object, target/ISA flags yang jelas, lalu temukan function terkait dan bukti instruksi. Jangan mengaktifkan ISA fitur yang host target tidak dukung untuk menjalankan executable.

**Landasan pengetahuan.** Compiler report dapat membantu menjelaskan keputusan; actual executable dan pengukuran terpisah diperlukan untuk klaim speedup. Loop yang dapat divectorize secara teori belum tentu di-vectorize.

## CPW13.08 — Undefined behavior, aliasing dan representasi objek C++

*Undefined behavior* (UB) berarti standar tidak menetapkan perilaku pada keadaan tertentu. *Aliasing* berarti beberapa pointer/reference dapat merujuk storage/objek yang sama. Compiler menggunakan aturan akses tipe, lifetime dan alias untuk melakukan optimisasi yang mempertahankan perilaku terdefinisi.

Dalam C ada istilah effective type untuk aturan akses objek tertentu. C++ memiliki model object lifetime, dynamic type dan type accessibility; jangan sekadar menyalin aturan effective type C ke C++. Alokasi storage, reinterpret_cast pointer, dan awal lifetime objek T merupakan persoalan yang berbeda.

Pointer yang berhasil dikonversi tidak membuktikan akses melalui pointer baru sah. Jika sebuah objek int ada dalam storage, membaca dengan glvalue float yang tidak memenuhi aturan type-accessibility/lifetime umumnya UB, bahkan jika sizeof kedua tipe kebetulan sama. Compiler dapat berasumsi akses tak sah tidak terjadi.

N4950 [basic.lval] menjelaskan akses melalui tipe yang mirip dengan dynamic type atau signed/unsigned yang bersesuaian, serta char, unsigned char atau std::byte untuk representasi. Signed char tidak secara otomatis termasuk pengecualian byte yang sama. Aturan akses class dan subobjek memiliki rincian tambahan.

Object representation adalah seluruh byte dari objek; value representation adalah bit yang berpartisipasi dalam nilai. Padding bukan field semantik yang harus sama untuk dua nilai identik. Oleh karena itu memcmp dua struct bukan equality nilai universal.

Untuk tipe trivially copyable yang memenuhi kondisi, std::memcpy dapat menyalin representasi antara objek sejenis yang hidup atau mengambil snapshot ke array byte dan mengembalikan isi. std::bit_cast (C++20) membuat nilai To dari representasi From bila syarat ukuran dan trivially copyable terpenuhi; tidak mengubah pointer ke objek lain. Representasi yang tidak memiliki nilai sah pada tipe tujuan atau bit indeterminate membutuhkan perhatian sesuai standar. Jangan bit_cast byte sembarang ke type yang mempunyai representasi tidak sah.

Fixture berikut melakukan copy representasi uint32_t yang telah diinisialisasi, lalu memeriksa roundtrip; uint32_t tersedia pada CI dan mempunyai lebar 32 tanpa padding. Tidak mengasumsikan orde byte atau format file.

<!-- cxx20-test: cpw13-object-bytes -->
```cpp
#include <array>
#include <bit>
#include <cassert>
#include <cstddef>
#include <cstdint>
#include <cstring>
#include <type_traits>

int main() {
    const std::uint32_t original=0x1234ABCDu;
    static_assert(std::is_trivially_copyable_v<std::uint32_t>);
    using Bytes=std::array<std::byte,sizeof(std::uint32_t)>;
    static_assert(sizeof(Bytes)==sizeof(std::uint32_t));
    Bytes bits=std::bit_cast<Bytes>(original);
    auto recovered=std::bit_cast<std::uint32_t>(bits);
    assert(recovered==original);
    std::uint32_t other=0;
    std::memcpy(&other,&original,sizeof other);
    assert(other==original);
    std::uint32_t restored=0;
    std::memcpy(&restored,bits.data(),sizeof restored);
    assert(restored==original);
}
```

Ini bukan konversi endian. Untuk penyimpanan file/protokol, definisikan byte urutan eksplisit dengan shift/mask atau fasilitas endian yang benar, bukan menyalin layout native. Jangan gunakan union type punning tanpa memahami aturan active member dan pengecualian common initial sequence yang sangat terbatas.

Optimizer dapat menghapus code yang hanya berguna dalam jalur UB; output "kelihatannya benar" pada O0 bukan bukti legal. UBSan mendeteksi sebagian UB pada jalur yang dijalankan, bukan seluruh aturan alias/lifetime.

**Landasan pengetahuan.** Asumsi legality harus berasal dari model objek standar, bukan hasil compiler yang kebetulan bekerja. Bila model tidak menjamin akses tipe tertentu, ubah representasi melalui operasi yang sah.

## CPW13.09 — Benchmark design dan efek optimizer

*Benchmark* adalah eksperimen pengukuran biaya performa workload tertentu. Minimum yang perlu dicatat: input, operasi yang diukur, hasil oracle, compiler dan flags, hardware/OS, thread/affinity jika relevan, warmup, jumlah run dan distribusi.

C++ memakai abstract machine dan as-if rule: implementasi dapat menghilangkan perhitungan yang tidak memengaruhi perilaku observable sesuai kontrak. Loop yang hanya menambah nilai lokal lalu membuang hasil dapat hilang pada O2. Bahkan bila nilai dipakai, input konstan dapat memungkinkan compiler menghitung hasil sekali atau mengganti algoritme dengan bentuk yang lebih sederhana.

Jangan mematikan optimizer semata supaya loop terlihat pada assembly bila tujuan mengukur build produksi. Pilih input yang bermakna, konsumsi hasil, periksa generated code bila dibutuhkan, dan gunakan harness yang membatasi elimination secara sesuai. Menulis volatile pada semua data bukan benchmark solution umum; ia mengubah semantics akses dan biaya.

Contoh model pengukuran: 1000 operasi dalam total 200 mikrodetik memberi rata-rata 0,2 mikrodetik per operasi. Jika 50 mikrodetik adalah setup yang sengaja dikeluarkan, waktu kernel 150 mikrodetik atau 0,15 mikrodetik/op. Kedua angka menjawab pertanyaan berbeda; jangan memilih yang lebih kecil tanpa menjelaskan scope.

Metrik rata-rata tidak sama dengan percentile. Misal lima durasi mikrodetik [9,10,10,11,60]. Median 10, maximum 60, mean 20. Dengan nearest-rank P90, posisi ceil(0,9×5)=5 memberi 60. Sampel kecil tidak boleh dipakai untuk klaim tail latency kuat.

Fixture C++20 di bawah menghitung statistik data contoh deterministik. Ia tidak menjalankan timer, tidak mengukur performa atau memalsukan hasil real.

<!-- cxx20-test: cpw13-benchmark-stat-model -->
```cpp
#include <algorithm>
#include <array>
#include <cassert>
#include <cstddef>
#include <numeric>

int main() {
    std::array<unsigned,5> us{60u,10u,9u,11u,10u};
    std::sort(us.begin(),us.end());
    const auto total=std::accumulate(us.begin(),us.end(),0u);
    const auto median=us[us.size()/2];
    const std::size_t p90_rank=(90u*us.size()+99u)/100u;
    assert(total==100u && median==10u);
    assert(us[p90_rank-1]==60u && us.back()==60u);
    assert(total/us.size()==20u);
}
```

Untuk timing manual, std::chrono::steady_clock menyediakan clock monotonik yang sesuai interval; resolusi dan biaya now bergantung platform. Ukur kerja cukup besar relatif overhead timer, ulangi run dan laporkan distribusi. Contoh naskah tidak menganggap satu timer call memberi akurasi hardware tak terbatas.

Hindari benchmark UB: jangan membaca data tak terinisialisasi, indexing di luar batas atau membuat data race agar akses nampak cepat. Performa kode salah tidak menjadi bukti desain lebih baik. Pisahkan benchmark release dari sanitizer run; sanitizer berguna menemukan masalah, tetapi mengubah overhead.

**Landasan pengetahuan.** Benchmark menguji sistem dalam kondisi yang dinyatakan. Kebenaran di luar workload atau klaim optimisasi universal memerlukan bukti lain. Pengukuran harus dapat dibantah dan diulang.



## Latihan (40 soal)

1. Bedakan allocation dan construction.
2. Apa akibat lupa destruction class yang mengelola file?
3. 100 objek 32 B, jumlah payload?
4. 50 allocation, overhead model 12 B tiap request?
5. Satu batch 50 objek dengan overhead 12 B model?
6. Kenapa reserve tidak menjamin jumlah byte persis?
7. Apa peran memory_resource?
8. Apakah resource boleh mati sebelum vector pengguna?
9. Apa arti upstream null resource?
10. Apakah monotonic resource mengembalikan masing-masing blok segera?
11. SIMD 256 bit, lane 32 bit, berapa lane?
12. 17 elemen dalam grup 8?
13. 19 elemen dengan 4 lane?
14. Mengapa dependency antar iterasi dapat menghambat vectorization?
15. Apa arti laporan missed vectorization?
16. Mengapa input/output overlap penting?
17. Apakah optimization report membuktikan percepatan?
18. Apakah ISA target selalu mendukung width 256 bit?
19. Apa arti tail handling?
20. Apa oracle bagi loop mengalikan nilai dengan 2?
21. Mengapa buffer byte bukan otomatis objek kelas?
22. Apa yang diizinkan saat inspeksi object representation memakai unsigned char?
23. Apakah signed char selalu termasuk pengecualian akses tipe?
24. Apa alasan bit_cast memerlukan ukuran sama?
25. Apakah bit_cast selalu sah untuk nilai bit sembarang?
26. Apakah reinterpret_cast pointer menciptakan lifetime objek pointee?
27. Kenapa memcpy sebaiknya untuk tipe trivially copyable saat roundtrip?
28. Apakah ukuran uint32_t pasti empat byte C++ pada semua target?
29. Bagaimana membedakan endian dari representasi byte?
30. Apakah sanitizers mendeteksi semua pelanggaran aliasing?
31. 1000 operasi, 300 µs: rata-rata?
32. Total 300 µs termasuk setup 100 µs; 1000 operasi kernel?
33. Data 3,4,5,8,20: median?
34. Data itu: mean?
35. Data itu: P80 nearest-rank?
36. Data itu: maximum?
37. Mengapa benchmark tanpa konsumsi hasil berisiko?
38. Apakah volatile pengganti harness profesional?
39. Apa arti steady_clock?
40. Apakah dua angka timing dari hardware berbeda langsung adil?

## Evaluasi (10 soal)

1. 64 objek 24 B, overhead 16 tiap permintaan: total model 64 requests dan satu batch?
2. Design resource lifetime untuk vector PMR dan storage eksternal.
3. 256-bit lane 64, 21 elemen, berapa grup dan sisa?
4. Loop input berpotensi overlap output. Langkah sebelum memberi klaim autovectorization?
5. Boleh membaca float lewat pointer int dengan ukuran sama?
6. Penyimpanan empat byte dikonversi menjadi nilai integer lintas mesin, apakah aman tanpa kontrak endian?
7. Data [4,9,10,12,25,40]: median dan P95?
8. 2.000 operasi, total 420 µs, setup 20 µs: dua metrik?
9. Mengapa membandingkan run UBSan vs release sebagai bukti optimizer keliru tidak valid?
10. Sebutkan batas klaim ketika fixture statistik dan vector loop lulus.

## Kunci latihan

1. Allocation memperoleh storage; construction memulai pembentukan objek.
2. Cleanup file mungkin tidak dijalankan; melepas storage saja bukan pengganti destruction.
3. 3200 B.
4. 600 B.
5. 12 B.
6. Capacity, alignment dan implementasi allocator berpengaruh.
7. Antarmuka memperoleh/melepas storage dengan size dan alignment.
8. Tidak; vector dan allocator masih memerlukan resource selama operasi/destruction.
9. Permintaan fallback allocation gagal, bukan otomatis memakai heap.
10. Tidak harus; storage dilepas bersama saat release/destruction.
11. 8.
12. 2 grup penuh dan tail 1.
13. 4 grup penuh dan tail 3.
14. Iterasi berikutnya mungkin memerlukan hasil sebelumnya.
15. Compiler tidak memilih transformasi tersebut pada loop/konfigurasi tertentu.
16. Akses pada iterasi berbeda dapat saling memengaruhi.
17. Tidak; ukur kinerja aktual dengan workload dan kondisi dinyatakan.
18. Tidak; tergantung target dan fasilitas eksekusi.
19. Menangani elemen sisa yang tidak mengisi satu grup penuh.
20. Periksa tiap keluaran sama dengan hasil scalar untuk input dan domain yang sah.
21. Lifetime, alignment dan aturan type access harus terpenuhi.
22. Membaca representasi byte objek hidup sesuai batas.
23. Tidak menurut daftar tipe akses C++ yang dibahas.
24. Ia membentuk representasi destination dari bit representasi source sesuai kontrak.
25. Tidak; destination harus memiliki representasi yang sah dan memenuhi aturan terkait.
26. Tidak dengan sendirinya.
27. Aturan tipe tersebut mendukung penyalinan representasi dan pemulihan nilai sesuai kondisi.
28. Tidak jika CHAR_BIT tidak 8; uint32_t berjumlah 32 bit jika tersedia.
29. Endian mengatur urutan byte dalam representasi multibyte, bukan nilai matematis.
30. Tidak.
31. 0,3 µs/op.
32. 0,2 µs/op.
33. 5.
34. 8.
35. 8.
36. 20.
37. Optimizer dapat menghapus kerja yang tak observable.
38. Tidak; mengubah kontrak akses dan overhead.
39. Clock yang nilainya tidak mundur menurut kontrak.
40. Tidak; kondisi, workload dan konfigurasi harus dibandingkan dan dicatat.

## Kunci evaluasi

1. Payload 1536 B; total 2560 B dan 1552 B. Ini model, bukan allocator asli.
2. Storage hidup paling luar, resource berikutnya, vector paling dalam; destruction urutan balik.
3. 4 lane, 5 grup, tail 1.
4. Tentukan aliasing yang sah, dependency, oracle scalar, periksa report dan generated code, kemudian ukur.
5. Tidak otomatis; ukuran sama bukan izin type accessibility. Gunakan teknik representasi yang sesuai.
6. Tidak; encoding harus menentukan urutan byte, panjang dan validasi.
7. Median (10+12)/2=11; nearest-rank P95=40.
8. End-to-end 0,21 µs/op; kernel 0,2 µs/op.
9. Instrumentasi mengubah kerja; kontrak yang diukur berbeda.
10. Hanya oracle fungsi deterministik pada kasus uji; tidak membuktikan vectorization, latency hardware, atau UB-free universal.

## Kredit dan batas sumber

- K49: ISO C++ working draft N4950, pinned [source](https://github.com/cplusplus/draft/tree/4e4de1df8ee941255b653b61d0a62050b34cf8c9/source): [mem.res.class], [mem.res.monotonic.buffer], [mem.poly.allocator.class], [basic.life], [basic.align], [basic.types.general], [basic.lval], [expr.reinterpret.cast], [bit.cast], [intro.abstract]. Ini draft bahasa, bukan pengukuran mesin.
- K50: [C++ Core Guidelines](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines), Per.1–7 dan Per.14–19, C.61, C.64–66; prinsip pengukuran, locality dan biaya salin. Guidelines bukan norma bahasa.
- K52: [Clang optimization reports](https://clang.llvm.org/docs/UsersManual.html#options-to-emit-optimization-reports), [GCC Developer Options](https://gcc.gnu.org/onlinedocs/gcc/Developer-Options.html) dan [Optimize Options](https://gcc.gnu.org/onlinedocs/gcc/Optimize-Options.html); opsi target dan laporan, bukan hasil run aktual. Semua contoh angka, latihan dan fixture adalah konstruksi baru. Fixture ditujukan untuk CI deterministik; benchmark hardware, inspection assembly serta laporan optimizer belum dilakukan di naskah ini.
