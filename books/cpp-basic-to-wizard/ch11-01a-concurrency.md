# Bab 11.1 A — Konkurensi C++ dan protokol penghentian

## CPW11.01 — Execution thread dan task

Konkurensi berarti beberapa pekerjaan dapat sedang berlangsung dalam rentang waktu yang saling tumpang tindih. Paralelisme berarti pekerjaan benar-benar berjalan bersamaan. Konkurensi tetap mungkin pada satu inti yang bergantian menjalankan pekerjaan.

Thread adalah jalur eksekusi. Task adalah unit pekerjaan logis, misalnya menghitung hasil satu file yang telah berada di memori. Satu thread dapat menjalankan banyak task secara berurutan; runtime juga dapat membagi task ke beberapa thread.

Objek std::thread mengelola representasi sebuah thread, bukan seluruh data yang digunakan pekerjaan. Jika pekerja memperoleh referensi ke variabel lokal, pemiliknya harus memastikan variabel bertahan sampai penggunaan terakhir. Join berhasil menunggu penyelesaian dan memberi sinkronisasi dari akhir pekerja ke pemanggil join. Detach tidak memberikan jaminan tersebut.

## CPW11.02 — std::jthread dan stop_token

jthread dari C++20 memiliki mekanisme penghentian kooperatif dan destructor yang, bila masih joinable, meminta stop lalu join. Stop token adalah pandangan ke keadaan stop bersama, bukan sakelar yang paksa membunuh thread.

Pekerja dapat memeriksa stop_requested, memakai callback yang sesuai atau memakai wait yang mendukung token. Permintaan stop tidak dapat ditarik kembali. Jika pekerjaan mengabaikannya atau terblokir pada operasi tanpa mekanisme pembatalan, destructor masih dapat menunggu.

Urutan deklarasi penting: sumber daya yang dipinjam pekerja harus dibuat sebelum objek jthread, sehingga jthread hancur dahulu pada keluar scope. Jangan mengunci mutex yang dibutuhkan pekerja sambil melakukan join.

std::thread yang masih joinable ketika destructor dipanggil menyebabkan terminate. Ini tidak sama dengan jthread.

## CPW11.03 — Mutex, lock dan RAII

Mutex berasal dari mutual exclusion: pengeluaran bersama, hanya satu pemilik eksklusif pada saat yang sama untuk mutex biasa. Critical section adalah bagian yang memerlukan perlindungan terhadap akses bersamaan yang berkonflik.

RAII (*Resource Acquisition Is Initialization*) mengikat masa kepemilikan resource pada masa hidup objek. std::lock_guard mengunci mutex saat dibuat dan membuka saat dihancurkan. std::unique_lock dapat membuka dan mengunci kembali, sehingga cocok untuk condition variable.

Jika data saldo dan jumlah transaksi saling berkaitan, lindungi keduanya dengan protokol mutex yang sama. Atomic terpisah pada tiap field tidak otomatis menjaga invarian gabungan.

Untuk dua mutex, urutan penguncian yang bertentangan dapat membentuk deadlock. std::scoped_lock dapat mengambil banyak mutex dengan algoritme penguncian yang menghindari deadlock dalam pemakaian tersebut. Itu bukan jaminan menghapus semua deadlock aplikasi. Hindari callback tak dikenal di bawah kunci.

## CPW11.04 — Condition variable dan predicate

Condition variable memungkinkan thread menunggu sampai keadaan bersama memenuhi syarat. Predicate berarti pernyataan Boolean tentang keadaan, misalnya antrean tidak kosong.

wait dengan unique_lock melepas mutex dan menunggu secara atomik dalam kontrak operasi tersebut; sebelum kembali ia mengunci mutex lagi. Wakeup dapat terjadi walaupun syarat belum terpenuhi. Karena itu bentuk wait(lock,predicate) menilai ulang syarat.

Notifikasi sendiri bukan elemen antrean dan tidak menyimpan jumlah kejadian seperti counter. Jika produsen mengisi antrean sebelum konsumen mulai menunggu, konsumen harus melihat predicate benar dan tidak tidur.

Untuk shutdown, predicate sering berbentuk closed atau ada data. Setelah bangun, konsumen membedakan data yang tersedia dari antrean kosong yang sudah ditutup.

## CPW11.05 — Data race dan happens-before

Pada model C++, dua aksi berpotensi bersamaan berkonflik jika salah satunya menulis atau memulai/mengakhiri lifetime lokasi memori dan aksi lain membaca/menulis atau menyentuh lifetime penyimpanan yang konflik. Detail lengkap ada pada [intro.multithread].

Data race terjadi bila terdapat aksi berkonflik tersebut, setidaknya satu bukan atomic, dan tiada hubungan happens-before yang diperlukan. Data race menyebabkan undefined behavior. Ini bukan sekadar kemungkinan angka salah.

Happens-before adalah hubungan formal pengurutan, bukan tebakan urutan jam dinding. Dalam thread, sequenced-before memberi bagian pengurutan. Synchronizes-with, misalnya unlock terhadap lock berikutnya yang memperoleh mutex sama, menghubungkan thread. Transitivitas memungkinkan kesimpulan lintas langkah.

Jangan jalankan contoh balapan sengaja untuk membuktikannya. Analisis kontrak dan uji hanya program terdefinisi.

## CPW11.06 — Atomic dan read-modify-write

Atomic menamai operasi yang tidak dapat terbelah relatif terhadap operasi atomic relevan pada objek yang sama. RMW (*read-modify-write*) membaca nilai lama dan menulis nilai baru sebagai satu operasi atomic.

Misalkan counter 0 dan dua pekerja masing-masing melakukan fetch_add(1) sebanyak 100 kali. Tanpa reset atau overflow, nilai akhir setelah join adalah 200.

Bandingkan dua operasi atomic terpisah: load lalu store hasil penambahan. Dua thread bisa sama-sama memuat 0 lalu sama-sama menyimpan 1. Tiada data race pada objek atomic itu, tetapi protokol kehilangan increment. RMW menyelesaikan masalah khusus tersebut.

compare_exchange_weak dapat gagal spuriously; pola loop perlu menghitung ulang desired memakai expected yang diperbarui saat gagal. Atomic tidak menjamin lock-free untuk semua tipe atau platform; periksa is_lock_free dan is_always_lock_free sesuai kebutuhan.

## CPW11.07 — Memory order dan acquire-release

Setiap objek atomic memiliki modification order. Memory order juga menentukan jaminan pengurutan terhadap operasi lain.

- relaxed menjaga atomicity objek tanpa memberi hubungan pengurutan memori lain.
- release pada publikasi dapat menghubungkan pekerjaan sebelumnya dengan acquire yang membaca nilai dari rilis tersebut (atau release sequence yang sesuai).
- acquire mencegah pembacaan setelahnya kehilangan jaminan yang diberikan sinkronisasi tersebut.
- acq_rel dipakai pada operasi yang mempunyai bagian baca dan tulis, misalnya RMW yang cocok.
- seq_cst menambah aturan total order untuk operasi seq_cst sesuai model, bukan jaminan semua operasi non-SC masuk urutan yang sama.

C++23 juga memiliki consume; preferensi praktis acquire harus dibedakan dari semantik formal consume. Jangan memakai release pada load atau acquire pada store yang tidak mendukung order tersebut.

## CPW11.08 — Relaxed counter dan publikasi

Angka statistik yang berdiri sendiri dapat memakai fetch_add(relaxed) bila tidak dipakai untuk menerbitkan data lain. Setelah join, pembacaan dapat mengamati jumlah akhir karena semua thread telah selesai dengan sinkronisasi yang sesuai.

Untuk publikasi sekali pakai, produsen menulis payload non-atomic lalu menyimpan ready=true dengan release. Konsumen menunggu ready dengan acquire yang mengamati publikasi itu, baru membaca payload. Ini aman jika payload tidak ditulis ulang tanpa protokol tambahan.

Diagram hubungan:

```text
Write payload → Store release flag
                       |
               synchronizes-with
                       v
              Load acquire flag → Read payload
```

Mengubah flag menjadi relaxed sambil tetap mengandalkan sinkronisasi payload tidak cukup. Sukses pada satu mesin tidak membuktikan portabilitas. volatile bukan mekanisme sinkronisasi C++.

## CPW11.09 — Future, promise dan kebijakan async

Future ialah handle untuk memperoleh hasil yang mungkin belum tersedia. Promise ialah sisi yang menetapkan nilai atau exception ke shared state.

future.get menunggu bila perlu, lalu mengambil hasil atau melempar exception yang tersimpan. future biasa dikonsumsi oleh get; shared_future melayani beberapa pembaca sesuai kontrak.

std::async dengan kebijakan launch::async menjalankan fungsi secara as-if pada thread baru. launch::deferred menunda eksekusi sampai permintaan tunggu non-timed yang memenuhi syarat. Kebijakan default mengizinkan pilihan keduanya. Jadi std::async bukan otomatis pool pekerjaan ataupun jaminan paralelisme tertentu. Penghancuran future terkait async bisa menunggu dalam kondisi tertentu.

## CPW11.10 — Bounded queue, protokol dan teardown

Antrean berbatas memiliki kapasitas positif. Produsen menunggu bila penuh; konsumen menunggu bila kosong. Saat closed, produsen gagal menambah; konsumen masih menguras data. Setelah kosong dan closed, pop mengembalikan status selesai.

Invarian: ukuran selalu antara 0 dan kapasitas. Semua perubahan antrean dan flag closed memakai mutex sama. Notifikasi setelah perubahan memungkinkan pihak lain menilai predicate.

Shutdown dilakukan dengan close dan notify_all, lalu join semua pekerja sebelum antrean dan condition variable dihancurkan. Menggunakan stop saja tidak otomatis membangunkan semua API wait biasa.

### Laboratorium terdefinisi

<!-- cxx20-test: cpw11-concurrency-contract -->
```cpp
#include <atomic>
#include <cassert>
#include <condition_variable>
#include <deque>
#include <future>
#include <mutex>
#include <optional>
#include <stdexcept>
#include <thread>
#include <vector>

class Queue {
    std::mutex m;
    std::condition_variable cv;
    std::deque<int> data;
    const std::size_t cap;
    bool closed=false;
public:
    explicit Queue(std::size_t n):cap(n) {
        if (!n) throw std::invalid_argument("capacity");
    }
    bool push(int v) {
        std::unique_lock lk(m);
        cv.wait(lk,[&]{return closed || data.size()<cap;});
        if (closed) return false;
        data.push_back(v);
        lk.unlock();
        cv.notify_all();
        return true;
    }
    std::optional<int> pop() {
        std::unique_lock lk(m);
        cv.wait(lk,[&]{return closed || !data.empty();});
        if (data.empty()) return std::nullopt;
        int v=data.front(); data.pop_front();
        lk.unlock();
        cv.notify_all();
        return v;
    }
    void close() {
        { std::lock_guard lk(m); closed=true; }
        cv.notify_all();
    }
};

int main() {
    std::atomic<unsigned> count{0};
    {
        std::jthread a([&]{for(int i=0;i<100;++i) count.fetch_add(1,std::memory_order_relaxed);});
        std::jthread b([&]{for(int i=0;i<100;++i) count.fetch_add(1,std::memory_order_relaxed);});
    }
    assert(count.load(std::memory_order_relaxed)==200);
    int payload=0;
    std::atomic<bool> ready{false};
    {
        std::jthread writer([&]{
            payload=37;
            ready.store(true,std::memory_order_release);
            ready.notify_one();
        });
        std::jthread reader([&]{
            ready.wait(false,std::memory_order_acquire);
            assert(payload==37);
        });
    }
    Queue q(2);
    std::vector<int> out;
    {
        std::jthread consumer([&]{while(auto x=q.pop()) out.push_back(*x);});
        for(int i=0;i<10;++i) assert(q.push(i));
        q.close();
        assert(!q.push(10));
    }
    assert(out.size()==10);
    for(int i=0;i<10;++i) assert(out[i]==i);
    assert(!q.pop());
    std::promise<int> p;
    auto f=p.get_future();
    { std::jthread worker([&]{p.set_value(9);}); }
    assert(f.get()==9);
    auto lazy=std::async(std::launch::deferred,[]{return 11;});
    assert(lazy.get()==11);
    std::atomic<bool> observed{false};
    {
        std::jthread worker([&](std::stop_token stop){
            while(!stop.stop_requested()) std::this_thread::yield();
            observed.store(true,std::memory_order_relaxed);
        });
        worker.request_stop();
    }
    assert(observed.load(std::memory_order_relaxed));
}
```

Test ini menguji hasil dan teardown pada kasus tertentu. Tidak mengklaim bebas semua data race, wait-free atau lock-free. UBSan bukan TSan. Dalam CI, assert harus aktif; jangan tempatkan efek esensial program produksi dalam assert.

### Sumber

K49 N4950, [threads.tex](https://github.com/cplusplus/draft/blob/4e4de1df8ee941255b653b61d0a62050b34cf8c9/source/threads.tex): thread.thread.member, thread.jthread.cons/mem/stop, thread.stoptoken.intro, thread.mutex.requirements, thread.condition.condvar, atomics.order, atomics.lockfree, atomics.wait, futures.promise, futures.async. [basic.tex](https://github.com/cplusplus/draft/blob/4e4de1df8ee941255b653b61d0a62050b34cf8c9/source/basic.tex), intro.multithread. K50 [C++ Core Guidelines](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines#S-concurrency), CP.2–4, CP.8, CP.20–26, CP.42–44, CP.50. Panduan bukan teks normatif ISO.

## Latihan

1. Konkurensi menjamin dua inti?
2. Task dan thread identik?
3. Apa efek join sukses?
4. Detach menjamin variabel lokal bertahan?
5. Destructor std::thread joinable?
6. Destructor jthread joinable?
7. Stop token memaksa pekerjaan berhenti?
8. Apa risiko worker mengabaikan stop?
9. Urutan deklarasi resource dan jthread pinjaman?
10. Mutex berasal dari?
11. Apa RAII lakukan pada exception?
12. unique_lock berbeda dari lock_guard?
13. Dua field atomic menjamin invarian gabungan?
14. scoped_lock menghapus semua deadlock program?
15. Predicate antrean konsumen?
16. Wakeup menjamin predicate true?
17. Notifikasi sebelum waiter selalu hilang secara semantik?
18. wait(lock,pred) mengunci ulang sebelum return?
19. Dua load non-atomic pada objek biasa konflik?
20. Dua write non-atomic tanpa HB pada lokasi sama?
21. Sleep merupakan synchronizes-with?
22. volatile sebagai sinkronisasi?
23. Dua increment fetch_add dari 3 dan nilai akhir?
24. Load lalu store terpisah dari 0 oleh dua pekerja. Bisa akhir 1?
25. compare_exchange_weak pasti berhasil jika nilai sama?
26. Atomic selalu lock-free?
27. Apa jaminan relaxed?
28. Acquire membaca release flag yang sesuai. Efek?
29. Boleh store memory_order_acquire?
30. seq_cst semua non-atomic otomatis bebas race?
31. Counter relaxed dapat menghitung jumlah setelah join?
32. Payload publikasi ditulis ulang bersamaan pembaca?
33. Promise dapat mengirim exception?
34. future get biasa mengonsumsi shared state?
35. async default pasti thread baru?
36. Kebijakan deferred mengeksekusi kapan?
37. Kapasitas 2, ukuran 2. Push menunggu sampai?
38. Antrean closed berisi 1 item. Pop?
39. Apa yang harus selesai sebelum destructor condition variable?
40. Apakah UBSan bukti tidak ada data race?

## Evaluasi

1. Tiga worker 70 fetch_add dari 5. Hasil?
2. Jelaskan lost update tanpa data race.
3. Tunjukkan urutan yang menjamin payload terbaca setelah publish.
4. Mengapa relaxed ready tidak cukup?
5. Buat predicate producer kapasitas C.
6. Buat predicate consumer.
7. Apa deadlock saat join di bawah mutex?
8. Bagaimana promise menyampaikan kegagalan?
9. Bedakan default async dengan async eksplisit.
10. Rancang teardown queue.

## Kunci latihan

1. Tidak.
2. Tidak, task pekerjaan logis, thread jalur eksekusi.
3. Menunggu selesai dan sinkronisasi dari akhir thread.
4. Tidak.
5. std::terminate.
6. Meminta stop lalu join.
7. Tidak, kooperatif.
8. Join/destructor bisa terus menunggu.
9. Resource dahulu agar jthread dihancurkan dahulu.
10. Mutual exclusion.
11. Destructor scope guard melepas lock.
12. Mendukung unlock/relock dan pemindahan sesuai kontrak.
13. Tidak.
14. Tidak.
15. closed atau tidak kosong.
16. Tidak, cek ulang.
17. Predicate yang persisten mencegah kehilangan keadaan.
18. Ya.
19. Tidak jika tidak ada konflik lifetime/write.
20. Data race dan UB.
21. Tidak secara umum.
22. Tidak.
23. 5.
24. Ya.
25. Tidak, boleh gagal spurious.
26. Tidak.
27. Atomicity dan aturan objek atomic sendiri, bukan publikasi data lain.
28. Sinkronisasi operasi sebelum release ke sesudah acquire.
29. Tidak untuk atomic store.
30. Tidak.
31. Ya bila protokol sesuai dan tidak overflow/reset.
32. Tidak aman tanpa protokol tambahan.
33. Ya.
34. Ya, future tidak valid lagi setelah get.
35. Tidak, dapat deferred.
36. Saat permintaan tunggu non-timed yang memenuhi syarat.
37. Ada slot atau closed.
38. Ambil item dahulu; berikutnya selesai.
39. Semua wait/protokol penggunaan usai; pekerja sudah join.
40. Tidak.

## Kunci evaluasi

1. 215.
2. Load dan store atomic terpisah dapat membaca nilai lama yang sama dan menulis hasil sama.
3. Write payload sequenced-before release; acquire membaca publikasi; read setelah acquire.
4. Tidak membentuk sinkronisasi yang menjaga payload non-atomic.
5. closed atau size<C.
6. closed atau !empty; pilih drain atau selesai.
7. Worker membutuhkan mutex untuk selesai, join menunggu worker sementara pemanggil memegang mutex.
8. set_exception menyimpan exception; get melempar kembali.
9. Default dapat memilih deferred/async; eksplisit async menjalankan sesuai kebijakan async.
10. Close di bawah lock, notify semua, pekerja keluar/drain, join, baru destroy resource.

Ketuntasan: 8/10 dan benar seluruh soal HB/teardown.
