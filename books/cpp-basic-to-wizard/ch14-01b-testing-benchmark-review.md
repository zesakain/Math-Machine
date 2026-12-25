# Bab 14.1 B — Sanitizer, pengujian, reproduksi dan review

Tujuan pengujian bukan mempercantik angka laporan. Tujuannya menemukan apakah program melakukan hal yang dijanjikan dan menyediakan bukti bila seseorang perlu memeriksanya kembali.

## CPW14.06 — Sanitizer scope

*Sanitize* berkaitan dengan membuat sesuatu lebih bersih; dalam toolchain, sanitizer adalah instrumentasi yang membantu mendeteksi kelas kesalahan runtime tertentu. Ia bukan proses yang otomatis memperbaiki semua kesalahan.

Tiga kelompok penting:

- AddressSanitizer (ASan) mendeteksi sejumlah akses memori tidak sah, misalnya heap out-of-bounds dan use-after-free.
- UndefinedBehaviorSanitizer (UBSan) mendeteksi kategori UB tertentu, misalnya signed integer overflow, shift yang tidak valid, dan beberapa akses pointer bermasalah.
- ThreadSanitizer (TSan) mendeteksi data race pada eksekusi yang dianalisisnya.

Setiap alat mempunyai batas. Misalnya, UBSan tidak mencakup setiap kategori UB, dan TSan tidak membuktikan bahwa algoritme lock-free bebas starvation. ASan dapat melewatkan kesalahan yang tidak terjangkau run atau pelanggaran semantik yang tidak tampak sebagai akses memori invalid. Build sanitizer juga membawa overhead dan dapat mengubah timing.

Perintah ilustratif Clang untuk file aman demo.cpp:

```text
clang++ -std=c++20 -g -O1 -fsanitize=address -fno-omit-frame-pointer demo.cpp -o asan-demo
clang++ -std=c++20 -g -O1 -fsanitize=undefined -fno-sanitize-recover=undefined demo.cpp -o ubsan-demo
clang++ -std=c++20 -g -O1 -fsanitize=thread -pthread demo.cpp -o tsan-demo
```

Jalankan executable secara terpisah pada platform runtime sanitizer terkait. Jangan mengasumsikan ASan dan TSan dapat digabung dalam satu executable. Flag dan dukungan harus diperiksa untuk versi dan platform. Perintah ini belum dijalankan sebagai tiga campaign sanitizer.

Salah satu pola aman ialah memeriksa domain sebelum menghitung:

<!-- cxx20-test: cpw14-checked-division -->
```cpp
#include <cassert>
#include <limits>
#include <optional>
std::optional<int> divide_checked(int a, int b) {
    if (b == 0) return std::nullopt;
    if (a == (std::numeric_limits<int>::min)() && b == -1)
        return std::nullopt;
    return a / b;
}
int main() {
    assert(divide_checked(12, 3).value() == 4);
    assert(divide_checked(-7, 3).value() == -2);
    assert(!divide_checked(1, 0));
    assert(!divide_checked((std::numeric_limits<int>::min)(), -1));
}
```

Kondisi kedua mencegah pembagian signed minimum dengan -1 pada domain C++20. Kita tidak mengeksekusi UB untuk membuktikan alat dapat menangkapnya.

Proses diagnosis:

1. Simpan input reproduksi, versi binary dan perintah.
2. Baca kategori diagnosis serta stack trace.
3. Periksa kontrak dan source yang terkait.
4. Perbaiki penyebab.
5. Ulangi reproduksi dan pengujian sekitar batas.

**Landasan pengetahuan.** Sanitizer memberikan bukti dari instrumentasi dan run yang dilakukan. Tidak adanya laporan bukan bukti matematis bahwa semua eksekusi benar.

## CPW14.07 — Unit test, property test dan fuzz test

*Unit* adalah satuan yang dipilih untuk diuji. Unit test memeriksa kontrak fungsi atau komponen yang terbatas. Integration test memeriksa interaksi komponen. End-to-end test menilai jalur pengguna atau sistem yang lebih lengkap.

*Property* berarti sifat. Property test memeriksa hubungan umum, misalnya decode(encode(n)) menghasilkan n dalam domain encoding. Hubungan itu harus dilengkapi oracle independen, karena encoder dan decoder yang sama-sama salah dapat tetap lolos roundtrip.

*Fuzzing* adalah pengujian dengan input yang dibentuk atau dimutasi secara otomatis. Coverage-guided fuzzing memakai informasi coverage untuk mencari input yang menjangkau jalur baru. LibFuzzer adalah contoh mesin fuzzing yang bekerja dengan fungsi target tertentu; ia tidak otomatis membuktikan parser benar.

Berikut kontrak parser toy: byte pertama adalah panjang payload, maksimum 8. Input sah harus berukuran tepat panjang + 1. Hasil fungsi merupakan jumlah payload, bukan panjang. Input malformed ditolak tanpa membaca di luar batas.

<!-- cxx20-test: cpw14-parser-properties -->
```cpp
#include <cassert>
#include <cstddef>
#include <optional>
#include <span>
#include <vector>
std::optional<unsigned> sum_packet(std::span<const unsigned char> bytes) {
    if (bytes.empty()) return std::nullopt;
    const auto n = static_cast<std::size_t>(bytes[0]);
    if (n > 8 || bytes.size() - 1 != n) return std::nullopt;
    unsigned total = 0;
    for (auto b : bytes.subspan(1)) total += b;
    return total;
}
int main() {
    const std::vector<unsigned char> fixed{3, 9, 2, 7};
    assert(sum_packet(fixed) == 18u);
    assert(!sum_packet(std::span<const unsigned char>{}));
    for (unsigned n = 0; n <= 8; ++n) {
        for (unsigned value = 0; value <= 255; ++value) {
            std::vector<unsigned char> p(n+1,
                static_cast<unsigned char>(value));
            p[0] = static_cast<unsigned char>(n);
            assert(sum_packet(p) == n * value);
            p.push_back(0);
            assert(!sum_packet(p));
            p.pop_back();
            if (n != 0) {
                p.pop_back();
                assert(!sum_packet(p));
            }
        }
    }
    const std::vector<unsigned char> too_long{9,0,0,0,0,0,0,0,0,0};
    assert(!sum_packet(too_long));
}
```

Bukti terbatas:

- Satu input beragam dengan oracle jumlah 18.
- 9 × 256 = 2304 kasus nilai payload seragam, dengan hasil perkalian independen.
- Mutasi tambahan byte, truncation untuk input nonkosong, dan panjang terlalu besar.

Loop tidak menjalankan setiap kemungkinan payload campuran. Kita tidak mengklaim coverage-guided fuzzing telah dilakukan.

Target fuzz manual harus menerima panjang apa pun sesuai batas yang dipilih, memanggil parser tanpa akses berbahaya, menyimpan reproducer ketika terjadi kegagalan, dan bila mungkin memeriksa property. Corpus awal sebaiknya mencakup input sah, kosong, truncated dan batas maksimum. Untuk coverage, gunakan alat sesuai compiler dan rekam seed, corpus, durasi, versi dan konfigurasi.

Unit test tidak boleh hanya memeriksa bahwa fungsi dipanggil. Tanyakan apakah state akhir benar, apakah error tidak menyebabkan efek samping tak diinginkan, dan apakah boundary teruji.

## CPW14.08 — Reproducible benchmark

*Reproduce* berarti menghasilkan kembali hasil dengan prosedur yang diketahui. Reproducibility tidak selalu berarti semua angka waktu akan identik, tetapi orang lain dapat menjalankan pekerjaan dan menilai variasinya.

Tentukan terlebih dahulu pertanyaan. Misalnya: "berapa waktu untuk menjumlahkan N nilai yang sudah tersedia?" berbeda dari "berapa waktu sejak membaca data sampai hasil muncul?" Jangan mencampur biaya initialization, I/O, allocation, atau synchronization bila pertanyaannya berbeda.

Checklist catatan:

1. Commit sumber dan dependency pin.
2. Compiler, versi, flags dan link configuration.
3. OS, CPU, RAM, target ISA dan pengaturan relevan.
4. Dataset, seed, ukuran, jumlah operasi dan expected outcome.
5. Warmup, repetitions, timer, serta cara memilih sampel.
6. Hasil seluruh run, ringkasan statistik, dan aturan outlier.
7. Perubahan yang diuji, perbandingan kontrol dan batas generalisasi.

Contoh sintetis berikut bukan pengukuran hardware. Model mempunyai sampel 8, 12, 16, 20, 44 mikrodetik. Mean 20, median 16, maximum 44. P80 nearest-rank 20. Total 100 mikrodetik untuk lima sampel.

<!-- cxx20-test: cpw14-benchmark-report-model -->
```cpp
#include <algorithm>
#include <array>
#include <cassert>
#include <numeric>
#include <cstddef>
int main() {
    std::array<unsigned,5> us{44,8,20,12,16};
    std::sort(us.begin(), us.end());
    auto sum = std::accumulate(us.begin(),us.end(),0u);
    const std::size_t rank80 = (80u*us.size()+99u)/100u;
    assert(sum == 100u);
    assert(sum/us.size() == 20u);
    assert(us[us.size()/2] == 16u);
    assert(us[rank80-1] == 20u && us.back() == 44u);
}
```

Unit waktu harus jelas. Jika satu batch berisi 500 operasi dan membutuhkan 150 mikrodetik, rata-rata batch per operasi 0,3 mikrodetik. Itu tidak berarti latency setiap operasi 0,3 mikrodetik, terutama jika ada overlap. Throughput dan latency tidak identik.

Jangan mengejar percentiles besar dari sampel terlalu kecil. P99 pada lima sampel nearest-rank akan menjadi maximum. Laporkan definisi percentile agar dua harness dapat dibandingkan.

**Landasan pengetahuan.** Statistik merupakan inferensi dari data yang dikumpulkan. Klaim bahwa perubahan mempercepat suatu workload memerlukan perbandingan yang sejajar, outcome yang sama, dan variasi yang cukup untuk membedakan signal dari noise.

## CPW14.09 — Code review dan API contracts

*Contract* berasal dari gagasan kesepakatan. Kontrak API mencakup precondition (yang harus benar sebelum operasi), postcondition (yang benar setelah hasil), invariant (yang harus tetap benar sepanjang keadaan sah), dan aturan ownership serta error.

Tidak semua fungsi memiliki precondition yang sama. Parser yang menghadapi input publik sebaiknya mampu menolak data invalid; tidak berguna menganggap data publik selalu benar lalu memanggil operasi di luar domain.

Contoh objek saldo toy dengan invariant saldo berada antara 0 dan 100 unit. Deposit gagal bila saldo baru melewati batas. Withdraw gagal bila dana kurang. Kedua kegagalan harus menjaga saldo.

<!-- cxx20-test: cpw14-transactional-balance -->
```cpp
#include <cassert>
class Balance {
    unsigned value_ = 0;
public:
    static constexpr unsigned cap = 100;
    [[nodiscard]] unsigned value() const noexcept { return value_; }
    [[nodiscard]] bool deposit(unsigned n) noexcept {
        if (n > cap - value_) return false;
        value_ += n;
        return true;
    }
    [[nodiscard]] bool withdraw(unsigned n) noexcept {
        if (n > value_) return false;
        value_ -= n;
        return true;
    }
};
int main() {
    for (unsigned initial=0; initial<=Balance::cap; ++initial) {
        for (unsigned n=0; n<=Balance::cap+1; ++n) {
            Balance a;
            assert(a.deposit(initial));
            const bool d = a.deposit(n);
            assert(d == (initial+n<=Balance::cap));
            assert(a.value() == (d ? initial+n : initial));
            Balance b;
            assert(b.deposit(initial));
            const bool w = b.withdraw(n);
            assert(w == (n<=initial));
            assert(b.value() == (w ? initial-n : initial));
        }
    }
}
```

Oracle pengujian memakai jumlah initial dan n yang kecil, sehingga tidak overflow. Implementasi memeriksa n terhadap sisa kapasitas sebelum penjumlahan, sehingga juga menolak input unsigned sangat besar dengan aman. Invariant awal value_ = 0; setiap transition yang berhasil menjaga batas, dan kegagalan tidak mengubah state.

Ini bukan sistem uang nyata: tidak ada mata uang, autentikasi, persistence, thread safety, atau transaksi lintas objek. Nama objek hanya membantu memahami perubahan state atomik secara logis dalam satu thread.

Review yang bermanfaat:

1. Cocokkan kebutuhan dan kontrak.
2. Periksa tipe, range, signedness, lifetime dan ownership.
3. Cari perubahan state sebelum validation serta efek samping saat gagal.
4. Periksa kasus batas, errors dan concurrency jika relevan.
5. Tinjau test, bukan hanya coverage.
6. Tinjau performa hanya setelah correctness dipertahankan.
7. Beri komentar dengan contoh reproduksi atau alasan spesifik; hindari perubahan spekulatif yang tidak diperlukan.

Reviewer harus memisahkan temuan pasti, hipotesis, preference gaya, dan pertanyaan terbuka. Patch kecil dengan test reproduksi dapat lebih mudah ditinjau daripada refactor besar yang mengaburkan perubahan perilaku.

**Landasan pengetahuan.** Review menggabungkan bukti kontrak, penalaran atas implementasi dan hasil uji. Tidak ada satu alat yang menggantikan seluruh proses tersebut.


## Latihan (40 soal)

1. ASan menguji kategori apa?
2. UBSan menguji kategori apa?
3. TSan membantu mendeteksi apa?
4. Apakah TSan membuktikan bebas deadlock?
5. Apakah ASan lulus berarti semua input aman?
6. Kenapa pisahkan sanitizer build dari benchmark?
7. divide_checked(12,4)?
8. divide_checked(2,0)?
9. divide_checked(-5,2)?
10. Kenapa minimum signed / -1 ditolak?
11. Apa unit test?
12. Apa integration test?
13. Apa property test?
14. Apa corpus fuzz?
15. Apa coverage-guided fuzz?
16. sum_packet {2,5,6} menghasilkan?
17. sum_packet {3,5,6}?
18. sum_packet {0}?
19. sum_packet {0,0}?
20. Berapa kasus uniform untuk panjang 0–8 dan nilai 0–255?
21. Apa reproducibility?
22. Kenapa catat compiler?
23. 100 operasi dalam 50 µs: rata-rata batch/op?
24. Apakah angka itu selalu latency individu?
25. Data [1,3,5,7,9], mean?
26. Data itu median?
27. Data itu P80 nearest-rank?
28. Data itu maximum?
29. Kenapa simpan semua run?
30. Kenapa input/expected outcome sama?
31. Apa precondition?
32. Apa postcondition?
33. Apa invariant?
34. Saldo 30, deposit 20?
35. Saldo 90, deposit 11?
36. Saldo 20, withdraw 21?
37. Saldo 20, withdraw 20?
38. Saldo 100, deposit 0?
39. Apakah unit test saldo membuktikan thread safety?
40. Mengapa reviewer memisahkan hipotesis dan temuan pasti?

## Evaluasi (10 soal)

1. Tidak ada laporan ASan tetapi hasil parser salah ketika versi data tak dikenal. Apakah ASan gagal?
2. Bagaimana memeriksa dugaan data race tanpa klaim universal?
3. Mengapa mengecek b==0 saja tidak cukup untuk pembagian signed?
4. Payload {4,1,2,3,4} sah; dua mutasi agar ditolak?
5. Mengapa roundtrip saja tidak cukup sebagai oracle encoding?
6. Data 2,6,7,10,15,20: median, mean, P90?
7. 1000 operasi dalam 400 µs termasuk setup 100 µs. Metrik total dan kernel?
8. Saldo 98, deposit unsigned maksimum. Mengapa tidak overflow?
9. Berapakah jumlah pasangan initial,n untuk masing-masing operasi pada fixture?
10. Review patch optimisasi menghilangkan validasi agar lebih cepat. Apa putusan?

## Kunci latihan

1. Akses memori tidak sah tertentu.
2. UB tertentu yang diinstrumentasi.
3. Data race dalam eksekusi yang dianalisis.
4. Tidak.
5. Tidak.
6. Instrumentasi mengubah overhead dan timing.
7. 3.
8. Optional kosong.
9. -2 karena truncation menuju nol.
10. Hasil melebihi rentang representabel.
11. Pengujian komponen dengan kontrak terbatas.
12. Pengujian interaksi komponen.
13. Uji hubungan umum antar input/output.
14. Kumpulan input awal atau yang dipertahankan untuk mutasi.
15. Pembangkitan/mutasi input dengan feedback coverage.
16. 11.
17. Ditolak karena panjang tidak cocok.
18. 0.
19. Ditolak karena trailing byte.
20. 9×256=2304.
21. Kemampuan mengulangi prosedur yang dicatat dan menilai hasil.
22. Generated code dan instrumentasi dapat berubah.
23. 0,5 µs.
24. Tidak.
25. 5.
26. 5.
27. 7.
28. 9.
29. Menghindari cherry-picking dan memungkinkan audit variasi.
30. Untuk membandingkan fungsi dan scope yang setara.
31. Syarat sebelum operasi.
32. Hasil yang dijanjikan setelah operasi.
33. Sifat yang tetap berlaku pada keadaan sah.
34. Berhasil, saldo 50.
35. Gagal, saldo tetap 90.
36. Gagal, saldo tetap 20.
37. Berhasil, saldo 0.
38. Berhasil, saldo tetap 100.
39. Tidak.
40. Agar prioritas perbaikan berdasarkan bukti yang tepat.

## Kunci evaluasi

1. Belum tentu; ini pelanggaran semantik di luar tujuan sanitizer. Tambah oracle rejection.
2. Audit synchronization, reproduksi dengan TSan sesuai target, tambah test outcome; nyatakan keterbatasan run.
3. Minimum int / -1 tidak dapat direpresentasikan.
4. Hapus elemen terakhir atau tambahkan byte; panjang jadi tidak cocok.
5. Encoder/decoder dapat memiliki error konsisten; gunakan known-answer atau model independen.
6. Median 8,5; mean 60/6=10; nearest-rank P90=20.
7. 0,4 dan 0,3 µs per operasi batch.
8. Periksa n > cap-value sebelum penjumlahan, gagal tanpa mutation.
9. 101×102=10302 pasangan; dua operasi masing-masing diperiksa.
10. Tolak jika kontrak berubah; cari perbaikan valid, ukur workload yang sama hanya setelah acceptance tests benar.

## Kredit dan batas sumber

- K49: [N4950 pinned](https://github.com/cplusplus/draft/tree/4e4de1df8ee941255b653b61d0a62050b34cf8c9/source), [expr.mul], [basic.life], [intro.races], [intro.abstract], [dcl.attr.nodiscard]. Kontrak normatif C++ berbeda dari bukti tool.
- K50: [C++ Core Guidelines](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines), I.5/I.8 dan Per.1–7, prinsip pre/postcondition dan pengukuran.
- K52: [Clang AddressSanitizer](https://clang.llvm.org/docs/AddressSanitizer.html), [UndefinedBehaviorSanitizer](https://clang.llvm.org/docs/UndefinedBehaviorSanitizer.html), [ThreadSanitizer](https://clang.llvm.org/docs/ThreadSanitizer.html), dan [LibFuzzer](https://llvm.org/docs/LibFuzzer.html), bagian introduction, usage, checks dan batas tool. Dokumentasi resmi bergerak; versi lokal harus dicatat ketika menjalankan.
- Seluruh contoh, fixture, pertanyaan, dan statistik merupakan hasil konstruksi asli. Tidak ada machine timing, fuzz campaign, ASan/TSan run atau kontribusi eksternal yang diklaim. Fixture deterministik ditujukan untuk gate C++20 dan sanitizer gate yang benar-benar tersedia.
