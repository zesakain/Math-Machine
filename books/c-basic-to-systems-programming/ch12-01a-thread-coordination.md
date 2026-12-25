# Bab 12.1 A — Thread, mutex, condition variable dan koordinasi

Komputer modern dapat menjalankan beberapa alur pekerjaan. Tetapi menjalankan beberapa pekerjaan bersamaan tidak berarti semua urutan akses data menjadi sah. Kita akan membangun aturan koordinasi secara bertahap.

Contoh program menggunakan pthread POSIX pada Linux dengan C17 dan opsi -pthread, assertion aktif. Semua thread contoh di-join sebelum objek bersama dihancurkan. Kode yang salah dijelaskan sebagai model peristiwa, bukan program C dengan undefined behavior yang dijalankan.

## CSP12.01 — Thread, shared memory dan race

*Thread* berarti benang: satu alur pelaksanaan instruksi. Thread dalam satu proses berbagi ruang alamat (misalnya heap dan data global), tetapi memiliki register, PC, dan stack pelaksanaan tersendiri. Stack bukan proteksi memori antar-thread; pointer yang dibagikan dapat merujuk objek di stack thread lain jika lifetime dan sinkronisasi benar.

Concurrency (konkurensi) berarti beberapa aktivitas bisa tumpang tindih secara logis. Parallelism (paralelisme) berarti pekerjaan benar-benar berlangsung bersamaan secara fisik. Satu core dapat menangani konkurensi melalui scheduling; beberapa core memungkinkan paralelisme.

*Race condition* berarti hasil bergantung pada urutan kejadian yang tidak diatur. *Data race* dalam model bahasa C lebih spesifik: dua tindakan bertentangan pada lokasi memori sama, pada thread berbeda, setidaknya satu nonatomik, dan tanpa hubungan happens-before yang diperlukan. Data race adalah undefined behavior, bukan sekadar jawaban salah yang dapat diprediksi.

Perhatikan model baca-hitung-tulis counter awal 0.

| Waktu | Thread A | Thread B |
| --- | --- | --- |
| 1 | Baca 0 | |
| 2 | | Baca 0 |
| 3 | Hitung 1 | Hitung 1 |
| 4 | Tulis 1 | |
| 5 | | Tulis 1 |

Dalam model langkah ini, peningkatan hilang: hasil 1 bukan 2. Tetapi dalam program C nonatomik yang tidak disinkronkan, kita tidak boleh menyimpulkan hanya 1 atau 2 mungkin terjadi; program mempunyai data race dan semantik C tidak menetapkan hasil.

Bahkan operasi atomik terpisah dapat menimbulkan race condition logis. Dua thread dapat sama-sama load counter atomik 0 dan store 1. Tidak ada data race pada counter atomik, tetapi algoritme kehilangan satu increment karena load+store tidak merupakan satu RMW.

Cakupan data bersama harus didokumentasikan: siapa pemiliknya, kapan dipublikasikan, dan operasi apa yang diizinkan. Jika setiap thread hanya mengubah data miliknya, kemudian main membaca hasil setelah join, konkurensi bisa aman tanpa mutex pada objek itu selama lifetime benar.

**Landasan pengetahuan.** Urutan print atau hasil satu run tidak menetapkan urutan antar-thread yang dijamin. Kita membutuhkan relasi sinkronisasi yang dijelaskan standar bahasa dan pustaka.

## CSP12.02 — Mutex, critical section dan invariant

Mutex berasal dari *mutual exclusion*, pengecualian bersama. Hanya satu thread boleh memegang mutex yang sama pada suatu waktu. Critical section adalah bagian kode yang perlu perlindungan agar invariant data tidak rusak oleh interleaving.

Invariant adalah pernyataan yang harus tetap benar pada batas transaksi yang ditentukan. Perhatikan inventaris awal 100 unit. Dua pekerjaan memindahkan stok dari A ke B. Invariant:

```math
A+B=100
```

Jika sebuah thread mengurangi A lalu menaikkan B di dalam satu critical section, invariant mungkin sesaat tidak benar selama mutex dipegang. Thread pengamat yang menggunakan mutex sama baru boleh membaca setelah update lengkap.

Mengunci hanya store A dan store B secara terpisah tidak cukup; thread lain dapat mengamati kondisi antara. Mutex harus melindungi invariant, bukan hanya variabel yang kebetulan sama.

Pada POSIX, pthread_mutex_lock/unlock memiliki nilai balik error number langsung, bukan konvensi umum -1 dan errno seperti read. Periksa nilai balik. Mutex perlu inisialisasi sebelum dipakai dan destroy setelah tidak ada pengguna.

Program berikut menjalankan empat thread, masing-masing 1000 transaksi memindahkan satu unit dari salah satu penghitung ke yang lain. Seluruh perubahan dilakukan di bawah satu mutex. Assertion final memeriksa semua pekerjaan selesai.

<!-- posix-test: csp12-mutex-invariant -->
```c
#define _POSIX_C_SOURCE 200809L
#include <assert.h>
#include <pthread.h>

enum { WORKERS = 4, ITERATIONS = 1000 };
static pthread_mutex_t lock = PTHREAD_MUTEX_INITIALIZER;
static int left = WORKERS * ITERATIONS;
static int right = 0;

static void *worker(void *arg) {
    (void)arg;
    for (int i = 0; i < ITERATIONS; i++) {
        assert(pthread_mutex_lock(&lock) == 0);
        assert(left > 0);
        left--;
        right++;
        assert(left + right == WORKERS * ITERATIONS);
        assert(pthread_mutex_unlock(&lock) == 0);
    }
    return NULL;
}

int main(void) {
    pthread_t th[WORKERS];
    for (int i = 0; i < WORKERS; i++)
        assert(pthread_create(&th[i], NULL, worker, NULL) == 0);
    for (int i = 0; i < WORKERS; i++)
        assert(pthread_join(th[i], NULL) == 0);
    assert(left == 0 && right == WORKERS * ITERATIONS);
    assert(pthread_mutex_destroy(&lock) == 0);
    return 0;
}
```

Kompilasi dengan -std=c17 -Wall -Wextra -pthread. Assertion harus aktif, karena kode pengujian menggunakan assertion untuk melakukan operasi yang diperiksa. Pada kode produksi hindari side effect yang hanya muncul dalam assert jika build release menonaktifkannya.

Join memastikan main menunggu terminasi semua worker sebelum membaca hasil dan menghancurkan mutex. Tidak ada klaim urutan thread tertentu.

Kelemahan mutex meliputi contention (perebutan lock), overhead dan kemungkinan deadlock jika protokol salah. Mutex tidak menjamin fairness (giliran adil) kecuali kontrak khusus menentukannya. Menggunakan mutex yang berbeda untuk data yang sama tidak memberikan mutual exclusion yang dibutuhkan.

## CSP12.03 — Condition variable, predicate dan spurious wakeup

Condition variable adalah objek sinkronisasi untuk menunggu perubahan kondisi, bukan objek yang menyimpan data kondisi itu sendiri. *Predicate* adalah proposisi benar/salah, misalnya jumlah item > 0 atau done == true.

Untuk menunggu kondisi secara aman, thread memegang mutex yang melindungi state. Ia memeriksa predicate. Jika false, pthread_cond_wait melepaskan mutex dan menunggu dengan mekanisme atomik sesuai kontrak. Sebelum kembali, ia memperoleh mutex lagi. Ini mencegah celah antara memeriksa kondisi dan tertidur yang dapat kehilangan notification.

Saat wait kembali, periksa predicate kembali. *Spurious wakeup* adalah kembalinya wait tanpa jaminan predicate sudah true. Bahkan jika notification sah, thread lain mungkin mengonsumsi item dahulu. Karena itu pola yang benar adalah while (!predicate) wait, bukan if.

Pemberitahuan signal atau broadcast bukan penyimpanan event permanen. Jika belum ada waiter, signal bisa berlalu, tetapi predicate yang sudah true di bawah mutex dapat tetap diamati oleh waiter yang datang kemudian.

Contoh producer satu kali mengisi struktur kecil dan mengubah ready. Consumer menunggu predicate. Tidak ada sleep atau asumsi bahwa thread tertentu dimulai lebih dahulu.

<!-- posix-test: csp12-condition-predicate -->
```c
#define _POSIX_C_SOURCE 200809L
#include <assert.h>
#include <pthread.h>
#include <stdbool.h>

static pthread_mutex_t m = PTHREAD_MUTEX_INITIALIZER;
static pthread_cond_t cv = PTHREAD_COND_INITIALIZER;
static bool ready = false;
static int value = 0;

static void *produce(void *ignored) {
    (void)ignored;
    assert(pthread_mutex_lock(&m) == 0);
    value = 73;
    ready = true;
    assert(pthread_cond_signal(&cv) == 0);
    assert(pthread_mutex_unlock(&m) == 0);
    return NULL;
}

static void *consume(void *ignored) {
    (void)ignored;
    assert(pthread_mutex_lock(&m) == 0);
    while (!ready)
        assert(pthread_cond_wait(&cv, &m) == 0);
    assert(value == 73);
    assert(pthread_mutex_unlock(&m) == 0);
    return NULL;
}

int main(void) {
    pthread_t p, c;
    assert(pthread_create(&p, NULL, produce, NULL) == 0);
    assert(pthread_create(&c, NULL, consume, NULL) == 0);
    assert(pthread_join(c, NULL) == 0);
    assert(pthread_join(p, NULL) == 0);
    assert(pthread_cond_destroy(&cv) == 0);
    assert(pthread_mutex_destroy(&m) == 0);
    return 0;
}
```

Jika producer selesai sebelum consumer mulai, ready tetap true dan consumer tidak menunggu. Jika consumer lebih dulu, ia menunggu hingga predicate terpenuhi. Jika wait kembali sebelum siap, loop menjaga akses value.

Signal dapat membangunkan setidaknya satu waiter sesuai kontrak; broadcast membangunkan seluruh waiter yang relevan. Setelah bangun, thread masih harus memperoleh mutex dan mengecek predicate masing-masing. Pemilihan signal/broadcast bergantung apakah satu perubahan dapat memungkinkan satu atau beberapa waiter, serta apakah mereka menunggu predicate berbeda.

**Landasan pengetahuan.** Kebenaran bukan berasal dari berapa kali signal dipanggil. Ia berasal dari perubahan state di bawah mutex dan pemeriksaan predicate pada setiap kesempatan.

## CSP12.04 — Semaphore, bounded buffer dan producer-consumer

*Semaphore* berasal dari gagasan sinyal atau tanda koordinasi. Pada POSIX sem_t dapat menyimpan sejumlah izin (permit) yang diambil menggunakan sem_wait dan dikembalikan/ditambah melalui sem_post. sem_wait blocking menunggu ketika izin tidak tersedia. sem_wait dapat gagal EINTR, sehingga retry perlu memeriksa errno. sem_post dapat gagal bila melebihi batas.

Mutex memiliki konsep kepemilikan; semaphore penghitung tidak otomatis menetapkan bahwa thread yang menambah izin sama dengan thread yang mengambil izin. Keduanya bukan substitusi sembarang.

Bounded buffer adalah buffer kapasitas terbatas. Untuk producer-consumer, satu semaphore empty menghitung slot yang tersedia, satu full menghitung item tersedia. Mutex melindungi indeks dan isi buffer. Urutan operasi penting:

- Producer menunggu izin empty **sebelum** mengambil mutex. Lalu menulis ke slot, melepaskan mutex, menambah full.
- Consumer menunggu izin full sebelum mengambil mutex. Lalu membaca slot, melepaskan mutex, menambah empty.

Menunggu slot sambil memegang mutex dapat memblokir consumer yang dibutuhkan untuk mengosongkan slot.

Pada saat tidak ada operasi tengah jalan, empty+full=C. Selama operasi berlangsung, suatu permit dapat sudah diambil tetapi item/slot belum dipublikasikan. Maka jangan memeriksa penjumlahan dua sem_getvalue sebagai snapshot invariant global. Invariant yang lebih tepat: setiap slot dimiliki oleh salah satu fase bebas, reserved producer, tersedia untuk consumer, atau reserved consumer. Jumlah seluruh fase adalah kapasitas.

Kode berikut satu producer, satu consumer, ring kapasitas 3. Banyak item 80. Setiap item ditulis sekali dan dibaca kembali dalam urutan yang sama; indeks wrap modulo kapasitas. Count dan isi diperiksa di bawah mutex.

<!-- posix-test: csp12-semaphore-ring -->
```c
#define _POSIX_C_SOURCE 200809L
#include <assert.h>
#include <errno.h>
#include <pthread.h>
#include <semaphore.h>

enum { CAP = 3, N = 80 };
static int data[CAP];
static unsigned head = 0, tail = 0, count = 0;
static pthread_mutex_t m = PTHREAD_MUTEX_INITIALIZER;
static sem_t empty_slots, full_slots;

static void wait_permit(sem_t *s) {
    int r;
    do { r = sem_wait(s); } while (r == -1 && errno == EINTR);
    assert(r == 0);
}

static void *producer(void *ignored) {
    (void)ignored;
    for (int i = 0; i < N; i++) {
        wait_permit(&empty_slots);
        assert(pthread_mutex_lock(&m) == 0);
        assert(count < CAP);
        data[tail] = i;
        tail = (tail + 1u) % CAP;
        count++;
        assert(pthread_mutex_unlock(&m) == 0);
        assert(sem_post(&full_slots) == 0);
    }
    return NULL;
}

static void *consumer(void *ignored) {
    (void)ignored;
    for (int i = 0; i < N; i++) {
        wait_permit(&full_slots);
        assert(pthread_mutex_lock(&m) == 0);
        assert(count > 0 && count <= CAP);
        int v = data[head];
        head = (head + 1u) % CAP;
        count--;
        assert(pthread_mutex_unlock(&m) == 0);
        assert(sem_post(&empty_slots) == 0);
        assert(v == i);
    }
    return NULL;
}

int main(void) {
    assert(sem_init(&empty_slots, 0, CAP) == 0);
    assert(sem_init(&full_slots, 0, 0) == 0);
    pthread_t p, c;
    assert(pthread_create(&p, NULL, producer, NULL) == 0);
    assert(pthread_create(&c, NULL, consumer, NULL) == 0);
    assert(pthread_join(p, NULL) == 0);
    assert(pthread_join(c, NULL) == 0);
    assert(count == 0 && head == tail);
    assert(sem_destroy(&empty_slots) == 0);
    assert(sem_destroy(&full_slots) == 0);
    assert(pthread_mutex_destroy(&m) == 0);
    return 0;
}
```

Kapasitas 3 dan N=80 berarti indeks producer akhir 80 mod 3 = 2, dan consumer sama. Batas hitungan tidak berarti producer selalu lebih cepat atau consumer selalu mendapat giliran segera. Program mendemonstrasikan koordinasi jumlah tetap, belum menyediakan protokol penutupan untuk producer jumlah pesan tak diketahui.

Untuk jumlah dinamis, definisikan state close, tanda akhir atau mekanisme wake yang cocok; jangan sekadar membebaskan semaphore sementara waiter masih hidup.

## CSP12.05 — Deadlock, livelock dan lock order

*Deadlock* berarti pekerjaan tidak dapat maju karena saling menunggu. *Livelock* berarti pekerjaan tetap aktif tetapi perubahan yang dilakukan tidak menghasilkan kemajuan. Starvation berarti satu pekerjaan terus tertunda walaupun pekerjaan lain maju.

Deadlock klasik pada mutex memerlukan empat kondisi secara bersamaan: mutual exclusion, hold and wait (memegang resource sambil menunggu resource lain), no preemption (resource tidak diambil paksa), dan circular wait. Menghilangkan salah satu kondisi yang relevan merupakan strategi preventif.

Contoh:

- Thread A memegang lock X, ingin Y.
- Thread B memegang lock Y, ingin X.

Keduanya tidak bisa melepaskan lock jika alur hanya melepas setelah memperoleh lock kedua.

Jika semua thread memperoleh X sebelum Y, siklus ini tidak bisa terjadi. Secara umum beri peringkat total pada lock dan izinkan akuisisi bersarang hanya dengan rank naik. Bila ada siklus, rantai rank harus semakin besar lalu kembali ke rank awal, kontradiksi. Ini membuktikan tidak ada circular wait yang melibatkan hanya lock dengan protokol tersebut; tidak membuktikan seluruh sistem bebas deadlock yang melibatkan join, condition variable, callback atau resource lain.

Livelock dapat terjadi jika kedua thread terus melepas lock setelah gagal lalu kembali mencoba bersamaan. Mereka tidak terblokir permanen, tetapi tidak menyelesaikan transaksi. Menambah retry tanpa batas bukan perbaikan umum; gunakan protokol akuisisi yang jelas dan tangani kegagalan sesuai syarat liveness.

Jangan menahan mutex saat memanggil callback tak dikenal yang mungkin masuk kembali ke objek yang sama. Hindari join worker sambil memegang mutex yang worker perlukan untuk selesai. Pisahkan resource ownership dan sinkronisasi.

*Safety* berarti hal buruk tidak terjadi, seperti tidak ada dua thread mengubah invariant tanpa proteksi. *Liveness* berarti suatu kemajuan yang diinginkan akhirnya terjadi, dengan asumsi scheduling dan lingkungan yang sudah ditetapkan. Program dapat memenuhi safety tetapi gagal liveness karena deadlock.

**Landasan pengetahuan.** Tes cepat tanpa deadlock bukan bukti absennya deadlock. Buat graph tunggu, cek urutan resource, dan uji interleaving yang berbeda. Batas waktu test membantu mendeteksi hang, tetapi tidak membuktikan fairness atau liveness universal.


## Latihan (40 soal)

1. Apa beda thread dan process?
2. Apakah stack thread tak dapat diakses thread lain?
3. Concurrency satu core mungkin?
4. Dua increment biasa membaca 0 dan menulis 1. Model hasil?
5. Dua load+store atomik terpisah dapat lost update?
6. Apa syarat konflik data race?
7. Mengapa sleep bukan sinkronisasi?
8. Main membaca hasil worker setelah join. Apa yang perlu dipastikan?
9. Mutex X dan Y melindungi objek sama tanpa protokol. Aman?
10. A+B=50; pindah 3 dari A=20 ke B=30. Hasil?
11. Mengapa dua store terkait perlu satu critical section?
12. 4×1000 increment aman dari 0. Hasil?
13. pthread_mutex_lock gagal, nilai balik?
14. Kapan mutex dihancurkan?
15. Apakah mutex menjamin FIFO fairness?
16. Apa yang dilindungi lock?
17. Apa beda condition variable dengan predicate?
18. Mengapa while, bukan if, pada cond_wait?
19. Apa kerja cond_wait dengan mutex?
20. Producer signal sebelum consumer mulai tetapi ready=true. Consumer?
21. Signal tanpa mengubah predicate menjadi true. Consumer boleh pakai data?
22. Dua waiter berebut satu item. Mengapa recheck?
23. Kapan broadcast berguna?
24. Apakah CV menyimpan jumlah notification seperti semaphore?
25. Buffer kapasitas 5 kosong. Empty dan full awal?
26. Producer sudah mengambil empty, belum menulis. Apakah empty+full harus sama 5 saat itu?
27. Mengapa tunggu empty sebelum lock?
28. Cap 4, tail=3, tambah satu. Tail baru?
29. Cap 3, 17 enqueue berhasil. Tail akhir dari nol?
30. sem_wait gagal EINTR. Apa tindakan?
31. Apakah mutex dan semaphore biner selalu identik semantik?
32. Bagaimana shutdown ring jumlah dinamis?
33. Sebutkan empat kondisi deadlock klasik.
34. A lock X→Y, B Y→X. Apa risiko?
35. Semua lock rank meningkat saat nesting. Apa yang dicegah?
36. Dua thread berulang melepas lalu mencoba bersamaan, tidak selesai. Istilah?
37. Satu thread selalu kalah mendapat lock sementara lain maju. Istilah?
38. Apakah test selesai sekali membuktikan deadlock freedom?
39. Mengapa join sambil pegang mutex worker berbahaya?
40. Bedakan safety dan liveness.

## Evaluasi (10 soal)

Masing-masing 4 poin: definisi 1, metode 2, batas 1. Target 32/40.

1. Jelaskan data race vs race condition secara formal dan beri counterexample atomik.
2. A+B=80, dua pekerja memindah 7 dan 9 A→B dari A=40. Hasil dan protokol.
3. Rancang predicate untuk shutdown queue: item ada atau closed. Apa loop tunggu?
4. Mengapa consumer harus recheck predicate saat cond_wait selesai?
5. CAP=6, awal empty=6 full=0. Producer mengambil empty 2 kali sebelum publish. Apa invariant fase?
6. Rancang urutan operasi producer/consumer dengan dua sem dan mutex.
7. Dua lock rank X=1,Y=2,Z=3. Pilih satu urutan sah dan satu tidak.
8. Buktikan penambahan rank tidak bisa membentuk siklus.
9. Sebuah test ring 80 item selesai. Apa bukti dan keterbatasan?
10. Protokol callback saat mutex dipegang dapat reenter lock sama. Apa solusi desain?

## Solusi latihan

1. Thread berbagi ruang alamat proses; proses memiliki konteks ruang alamat yang dapat berbeda.
2. Tidak otomatis; pointer bisa dibagikan jika lifetime/sinkronisasi benar.
3. Ya, alur dijadwalkan berselang.
4. Lost update 1; program C data race sendiri UB.
5. Ya, indivisibilitas pasangan tidak dijamin.
6. Akses lokasi sama, setidaknya penulisan/konflik, beda thread, paling sedikit satu nonatomik, tanpa happens-before.
7. Delay tidak membuat hubungan akses yang dijamin.
8. Join sukses, lifetime sah, worker tidak bertentangan dengan thread lain.
9. Tidak; mutual exclusion hanya untuk mutex yang sama.
10. 17 dan 33, jumlah 50.
11. Pembaca dapat melihat state antara jika kunci dilepas.
12. 4000.
13. Error number langsung; bukan selalu -1/errno.
14. Tidak ada pemegang/waiter atau pengguna tersisa.
15. Tidak secara umum.
16. Invariant/shared state menurut protokol, bukan hanya baris yang memanggil lock.
17. CV koordinasi tunggu; predicate adalah state benar/salah.
18. Bangun tidak menjamin predicate true.
19. Melepas mutex saat menunggu, memperoleh kembali sebelum return.
20. Tidak perlu menunggu, membaca predicate di bawah mutex.
21. Tidak.
22. Waiter lain dapat mengonsumsi item lebih dulu.
23. Perubahan state dapat memungkinkan banyak waiter/predicate; semua tetap recheck.
24. Tidak.
25. 5 dan 0.
26. Tidak, satu slot reserved.
27. Jika memegang mutex, consumer mungkin tidak dapat mengosongkan slot.
28. 0 modulo 4.
29. 17 mod 3=2.
30. Retry sesuai API, tanpa menganggap permit diperoleh.
31. Tidak; ownership dan aturan penggunaan berbeda.
32. Protokol close/akhir dan wake; jangan destroy dengan waiter hidup.
33. Mutual exclusion, hold and wait, no preemption, circular wait.
34. Siklus tunggu.
35. Circular wait di antara lock yang mengikuti protokol.
36. Livelock.
37. Starvation.
38. Tidak.
39. Worker menunggu mutex, main menunggu worker.
40. Safety mencegah keadaan buruk; liveness meminta kemajuan sesuai asumsi.

## Solusi evaluasi

1. Data race C konflik tak terurut antar-thread dengan akses nonatomik, UB. Dua atomic load lalu store dapat lost update walau tidak data race.
2. A=24 B=56; pegang mutex sama selama kedua update tiap transaksi; baca di bawah mutex.
3. while count==0 && !closed wait. Setelah bangun, jika count>0 konsumsi; jika kosong dan closed keluar.
4. Spurious wakeup dan consumer lain dapat mengambil item, sehingga bangun tidak sama dengan hak konsumsi.
5. Empty=4, full=0, producer reserved=2, total fase=6; ini model tanpa consumer aktif.
6. wait empty/full di luar mutex; lock, tulis/baca dan update, unlock; post full/empty. Periksa error.
7. Sah X→Y→Z; tidak Z→X. Rank meniadakan siklus jika semua mengikuti.
8. Rank strictly meningkat di tiap edge nesting; untuk kembali ke awal harus sama, kontradiksi.
9. Urutan dan kuantitas pada jadwal yang terjadi; bukan fairness atau shutdown dinamis, bukan semua jadwal.
10. Jangan panggil callback tak dikenal di dalam critical section; buat snapshot/ownership yang aman, lepaskan lock, baru callback sesuai kontrak.

## Kredit dan batas sumber

- K23 [WG14 N3096 §5.1.2.4 (multi-threaded executions and data races)](https://www.open-std.org/jtc1/sc22/wg14/www/docs/n3096.pdf), definisi data race dan sinkronisasi; kode memakai C17/POSIX.
- K34 OSTEP v1.10, [Ch26 Concurrency](https://pages.cs.wisc.edu/~remzi/OSTEP/threads-intro.pdf), [Ch28 Locks](https://pages.cs.wisc.edu/~remzi/OSTEP/threads-locks.pdf), [Ch30 Condition Variables](https://pages.cs.wisc.edu/~remzi/OSTEP/threads-cv.pdf), [Ch31 Semaphores](https://pages.cs.wisc.edu/~remzi/OSTEP/threads-sema.pdf), [Ch32 Common Concurrency Problems](https://pages.cs.wisc.edu/~remzi/OSTEP/threads-bugs.pdf), abstraksi, mutual exclusion, predicate, bounded buffer dan deadlock. Kode dan seluruh contoh/soal original.
- K38 antarmuka pthread/sem POSIX pada Linux; actual [pthread_create(3)](https://man7.org/linux/man-pages/man3/pthread_create.3.html), [sem_wait(3)](https://man7.org/linux/man-pages/man3/sem_wait.3.html). Halaman langsung POSIX.1-2024 Open Group tidak terbaca; tidak mengklaim kepatuhan lengkap standar.

Semua program merupakan test kecil, memakai assertion aktif. Tidak ada eksekusi program data race UB, tidak ada klaim fairness, TSan atau liveness universal dari run terbatas.
