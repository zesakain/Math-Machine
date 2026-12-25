# Bab 12.1 B — Atomics, happens-before, lifetime dan pengujian concurrent

Mutex memberi aturan kepemilikan yang mudah dibuktikan. Tetapi beberapa kebutuhan sederhana, seperti counter statistik, dapat memakai operasi atomik tanpa menyimpan mutex di setiap objek. Kita akan membedakan operasi indivisibel, urutan pengamatan, dan lifetime resource.

Contoh memakai subset C17 dari stdatomic.h dan pthread POSIX. N3096 adalah working draft C23, bukan final standar C17; pembahasan mengambil konsep yang sudah ada pada C17. Jangan menebak aturan memory model berdasarkan satu arsitektur CPU.

## CSP12.06 — Atomic object, RMW dan data-race freedom

*Atomic* berasal dari gagasan tidak terbagi. Objek atomik memiliki operasi yang ditentukan oleh model memori C. Seluruh modifikasi pada objek atomik tertentu memiliki modification order, yaitu urutan total sesuai kendala standar. Objek atomik berbeda belum tentu memiliki satu urutan total bersama untuk semua operasinya.

C menyediakan tipe _Atomic dan typedef di stdatomic.h. Deklarasikan atomic object dan inisialisasi sebelum thread lain mengakses. Jangan menggunakan cast pointer untuk menjadikan objek biasa sebagai atomic object. Jangan mengasumsikan ukuran/alignment atomik sama dengan tipe biasa pada semua implementasi.

RMW (*read-modify-write*) adalah operasi yang membaca nilai lama dan melakukan update atomik. atomic_fetch_add menambah nilai dan mengembalikan nilai lama. atomic_exchange menukar nilai dan mengembalikan nilai lama. Compare-and-exchange (CAS) mengubah nilai jika nilai aktual cocok dengan expected, dan saat gagal mengisi expected dengan nilai aktual yang dibaca. Varian weak dapat gagal secara spurious, sehingga algoritme biasanya retry dengan aturan yang benar.

Dua thread melakukan fetch_add 1 pada counter awal 4. Modification order memilih salah satu dulu; yang pertama menerima 4 dan yang kedua 5. Nilai akhir 6 jika kedua operasi sukses dan tidak ada wrap/reset. Tidak perlu mengetahui thread mana lebih dulu untuk membuktikan jumlah akhir.

Atomik tidak berarti semua pasangan tindakan otomatis indivisibel. Misal satu counter atomik menyimpan 1 slot. A dan B sama-sama load 1, lalu masing-masing store 0. Keduanya dapat menganggap telah mengambil slot. Perlu CAS/RMW yang memeriksa dan mengubah dalam satu operasi, atau mutex yang melindungi invariant.

Atomic tidak berarti lock-free. atomic_is_lock_free dan macro ATOMIC_*_LOCK_FREE memberi informasi implementasi untuk tipe/objek. Lock-free adalah sifat progress algoritme tertentu; satu primitive lock-free belum membuktikan seluruh algoritme wait-free. Wait-free berarti tiap operasi selesai dalam jumlah langkah terikat menurut model asumsi. Pengertian liveness memerlukan analisis lebih dari flag pustaka.

Test berikut empat worker meningkatkan counter atomik 1000 kali, lalu memeriksa CAS success dan failure setelah join.

<!-- posix-test: csp12-atomic-rmw -->
```c
#define _POSIX_C_SOURCE 200809L
#include <assert.h>
#include <stdbool.h>
#include <pthread.h>
#include <stdatomic.h>

enum { WORKERS = 4, N = 1000 };
static atomic_uint total = 0u;

static void *worker(void *arg) {
    (void)arg;
    for (unsigned i = 0; i < N; i++)
        (void)atomic_fetch_add_explicit(&total, 1u, memory_order_relaxed);
    return NULL;
}

int main(void) {
    pthread_t ts[WORKERS];
    for (int k=0;k<WORKERS;k++)
        assert(pthread_create(&ts[k],NULL,worker,NULL)==0);
    for (int k=0;k<WORKERS;k++)
        assert(pthread_join(ts[k],NULL)==0);
    assert(atomic_load_explicit(&total,memory_order_relaxed)==WORKERS*N);
    unsigned expected = 0u;
    bool ok = atomic_compare_exchange_strong(&total,&expected,11u);
    assert(!ok && expected==WORKERS*N);
    ok = atomic_compare_exchange_strong(&total,&expected,11u);
    assert(ok && atomic_load(&total)==11u);
    return 0;
}
```

Counter tidak membagikan payload lain. Akhir worker disinkronkan oleh join. Oleh sebab itu relaxed cukup untuk operasi statistik ini. Kita tidak menyimpulkan relaxed cukup untuk semua publication.

## CSP12.07 — Memory ordering relaxed/acquire/release/seq_cst

Memory ordering mengatur bagaimana tindakan memori saling berhubungan dan hasil apa yang diizinkan untuk diamati. Compiler dan prosesor bebas mengimplementasikan program selama memenuhi aturan abstrak. C memory model berbeda dari instruksi hardware tertentu.

- memory_order_relaxed: operasi atomik dengan aturan objek atomik, tetapi tidak menciptakan sinkronisasi release/acquire untuk objek lain dengan sendirinya.
- memory_order_release: digunakan untuk mempublikasikan efek sebelumnya melalui operasi atomik yang memenuhi pasangan sinkronisasi.
- memory_order_acquire: penerima memperoleh hubungan sinkronisasi ketika membaca release atau release sequence yang sesuai.
- memory_order_acq_rel: menggabungkan acquire dan release pada operasi yang mengizinkannya, seperti RMW.
- memory_order_seq_cst: kendala tambahan berupa satu urutan total untuk operasi seq_cst sesuai aturan standar, selain efek acquire/release yang relevan.

Memory_order_consume memiliki aturan dependency ordering dalam draft yang dibaca; tidak digunakan pada contoh. Pemilihan order bukan tingkatan angka cepat/lambat universal.

Store atomik biasa tidak menerima acquire atau acq_rel; load biasa tidak menerima release atau acq_rel. CAS memiliki order sukses dan gagal; failure tidak boleh release/acq_rel, serta aturan lain versi standar harus dipenuhi. Gunakan default seq_cst atau kombinasi yang dipahami sampai pembuktian kebutuhan pengurutan jelas.

*Publication* adalah penerbitan state ke thread lain. Jika produser menyiapkan objek payload nonatomik, kemudian store flag true dengan release, consumer load flag dengan acquire yang benar-benar membaca nilai release itu, maka write payload terjadi sebelum read payload melalui rantai sinkronisasi.

Salah satu model:

```text
Producer:  write payload -> release store ready=true
                                      |
                                      | synchronizes-with jika dibaca
                                      v
Consumer:                    acquire load ready=true -> read payload
```

Jika consumer hanya membaca flag dengan relaxed, tidak ada hubungan release/acquire dari flag tersebut. Mengakses payload nonatomik tanpa proteksi lain dapat menimbulkan data race. Jika payload juga atomik, data race dapat hilang, tetapi hubungan nilai flag/payload masih mungkin salah secara logis.

C tidak mendefinisikan volatile sebagai pengganti atomic atau mutex. volatile berkaitan dengan akses objek sesuai aturan bahasa; ia bukan protokol sinkronisasi antar-thread.

**Landasan pengetahuan.** Gunakan order minimal hanya jika dapat menyatakan hubungan happens-before dan invariant yang dibutuhkan. Optimasi dengan mengganti semua operasi menjadi relaxed bukan alasan yang sah tanpa pembuktian dan pengukuran.

## CSP12.08 — Happens-before, publication dan litmus model

*Happens-before* adalah relasi yang digunakan model memori untuk menentukan pengurutan yang bermakna. Dalam contoh release/acquire tanpa consume, kita dapat menggunakan rantai sequenced-before dalam thread serta synchronizes-with yang sesuai antar-thread, dan transisinya.

Producer menulis dua field biasa, lalu mempublikasikan flag. Consumer membaca flag dengan acquire hingga true; sesudah itu ia memeriksa dua field. Producer tidak menulis ulang field setelah publikasi. Objek hidup sampai kedua thread selesai. Dengan aturan ini, pembacaan payload aman karena store release dibaca oleh acquire.

<!-- posix-test: csp12-release-acquire-publication -->
```c
#define _POSIX_C_SOURCE 200809L
#include <assert.h>
#include <stdbool.h>
#include <pthread.h>
#include <sched.h>
#include <stdatomic.h>

struct payload {
    int x;
    int y;
};
static struct payload message;
static atomic_bool ready = false;

static void *producer(void *unused) {
    (void)unused;
    message.x = 19;
    message.y = 23;
    atomic_store_explicit(&ready,true,memory_order_release);
    return NULL;
}
static void *consumer(void *unused) {
    (void)unused;
    while (!atomic_load_explicit(&ready,memory_order_acquire))
        (void)sched_yield();
    assert(message.x == 19 && message.y == 23);
    assert(message.x + message.y == 42);
    return NULL;
}
int main(void) {
    pthread_t p,c;
    assert(pthread_create(&c,NULL,consumer,NULL)==0);
    assert(pthread_create(&p,NULL,producer,NULL)==0);
    assert(pthread_join(p,NULL)==0);
    assert(pthread_join(c,NULL)==0);
    return 0;
}
```

sched_yield bukan sinkronisasi data, dan tidak menjamin fairness atau batas waktu. Loop cocok sebagai demonstrasi publikasi satu kali pada test kecil; untuk produksi yang mungkin menunggu lama, condition variable atau mekanisme blocking yang tepat sering lebih baik. Tidak ada reset flag selama consumer membaca.

Litmus test adalah contoh kecil untuk membedakan perilaku memory model. Pertimbangkan dua atomik x,y awal 0:

Thread A: store x=1; load y menjadi rA.

Thread B: store y=1; load x menjadi rB.

Jika semuanya seq_cst, hasil rA=rB=0 tidak sah dalam model ini. Buktinya: rA=0 memerlukan load y sebelum store y di urutan SC; rB=0 memerlukan load x sebelum store x. Tetapi urutan masing-masing thread juga harus store sebelum load. Keempat kendala membentuk siklus:

```text
store x < load y < store y < load x < store x
```

Urutan total tidak memiliki siklus. Untuk relaxed, relasi SC total ini tidak diwajibkan sehingga hasil 0,0 bisa diizinkan. Ini bukan jaminan hasil itu muncul pada perangkat tertentu. Ketiadaan pengamatan hasil 0,0 bukan bukti bahwa hasil itu dilarang standar.

Program C17 di bawah mengenumerasi model sequential consistency untuk empat event tadi. Ia bukan percobaan menjalankan weak-memory hardware dan tidak menciptakan thread.

<!-- c17-test: csp12-sc-litmus-model -->
```c
#include <assert.h>

enum { SX, LY, SY, LX };
static unsigned observed[2][2];

static void walk(unsigned a, unsigned b, int x, int y, int ra, int rb) {
    if (a == 2 && b == 2) {
        assert(ra >= 0 && ra <= 1 && rb >= 0 && rb <= 1);
        observed[ra][rb]++;
        return;
    }
    if (a == 0) walk(1,b,1,y,ra,rb);       /* SX */
    else if (a == 1) walk(2,b,x,y,y,rb);   /* LY */
    if (b == 0) walk(a,1,x,1,ra,rb);      /* SY */
    else if (b == 1) walk(a,2,x,y,ra,x);  /* LX */
}

int main(void) {
    walk(0,0,0,0,-1,-1);
    assert(observed[0][0]==0);
    assert(observed[0][1]==1);
    assert(observed[1][0]==1);
    assert(observed[1][1]==4);
    return 0;
}
```

Ada enam cara menyisipkan dua event A dan dua event B yang masing-masing mempertahankan urutan internal. Hasil model: satu masing-masing 0,1 dan 1,0; empat 1,1; nol 0,0. Aritmetika kombinasi memberi:

```math
\binom42=6
```

Model ini hanya mencakup empat event atomik dan urutan SC; tidak mengenumerasi seluruh model C relaxed, tidak memodelkan cache, dan bukan alat formal conformance.

## CSP12.09 — Thread lifetime, cancellation dan ownership

*Lifetime* adalah interval ketika objek ada dan sah digunakan. *Ownership* adalah aturan siapa bertanggung jawab memelihara dan melepaskan objek. Dalam pthread, create memulai thread baru dengan pointer argumen. Pastikan objek argumen tetap hidup selama thread menggunakannya.

Jangan memulai thread dengan alamat variabel lokal yang akan keluar dari scope sebelum worker selesai. Jangan menggunakan alamat satu variabel loop yang terus diubah tanpa sinkronisasi untuk semua thread. Satu solusi: array argumen tetap hidup di main, setiap worker diberi &args[i], dan main join sebelum array habis lifetime.

Thread joinable memiliki resource yang harus diambil kembali melalui pthread_join atau pengaturan detach yang benar. Detach tidak berarti thread selesai; ia hanya mengubah pengelolaan resource. Jika thread detached masih memakai data main yang sudah dibebaskan, tetap terjadi use-after-free.

Program berikut memberi tiap worker satu objek masukan/keluaran sendiri. Main hanya membaca setelah join. Tidak ada shared counter yang harus disinkronkan antar-worker.

<!-- posix-test: csp12-thread-ownership -->
```c
#define _POSIX_C_SOURCE 200809L
#include <assert.h>
#include <pthread.h>
#include <stddef.h>

struct task {
    unsigned input;
    unsigned output;
};
static void *compute(void *arg) {
    struct task *t = arg;
    t->output = t->input * t->input;
    return NULL;
}
int main(void) {
    struct task args[] = {{2,0},{4,0},{7,0},{9,0}};
    pthread_t threads[sizeof args / sizeof args[0]];
    for (size_t i=0;i<sizeof args / sizeof args[0];i++)
        assert(pthread_create(&threads[i],NULL,compute,&args[i])==0);
    for (size_t i=0;i<sizeof args / sizeof args[0];i++)
        assert(pthread_join(threads[i],NULL)==0);
    assert(args[0].output==4 && args[1].output==16 &&
           args[2].output==49 && args[3].output==81);
    return 0;
}
```

Kita tidak mengembalikan alamat objek lokal milik stack worker. Output tersimpan dalam objek args yang hidup di main sampai join selesai.

*Cancellation* adalah permintaan membatalkan thread. POSIX pthread_cancel mengirim permintaan, bukan konfirmasi bahwa thread sudah selesai. Cancellation deferred terjadi pada cancellation point yang relevan. Asynchronous cancellation dapat menghentikan thread di banyak posisi dan sulit aman bila ada resource lock/heap.

Jika memakai cancellation, protokol cleanup harus mengembalikan resource dan lock sesuai ownership. pthread_cleanup_push/pop memiliki aturan pasangan/leksikal yang perlu dipatuhi. Untuk desain awal, lebih mudah memakai cooperative shutdown: set stop flag atau closed predicate yang disinkronkan, wake waiter, worker keluar pada batas kerja yang aman, join, lalu destroy/free. Ini bukan jaminan bahwa semua pekerjaan selesai jika worker sedang terjebak I/O yang tak dapat dibatalkan; perlu kontrak waktu dan pembatalan terpisah.

Jangan menunggu thread sambil memegang lock yang diperlukannya untuk keluar. Jangan membebaskan struktur antrean sebelum semua producer/consumer berhenti menggunakan. Keberhasilan pthread_cancel, signal, atau stop flag saja belum memenuhi ownership.

## CSP12.10 — Concurrent testing, TSan limitation dan liveness

ThreadSanitizer (TSan) adalah alat deteksi data race berbasis instrumentasi. Ia melacak kejadian tertentu pada eksekusi yang terinstrumentasi. TSan mendeteksi banyak data race, tetapi tidak membuktikan program bebas error pada semua interleaving, tidak menjamin kemajuan, dan tidak menggantikan pemeriksaan lifetime/protokol logis.

Pada Clang/GCC yang mendukung, contoh opsi kompilasi untuk program pthread C17:

```text
cc -std=c17 -g -O1 -fsanitize=thread -pthread file.c -o test
./test
```

Ini perintah reproduksi konseptual, bukan klaim TSan telah berjalan pada lingkungan ini. Dukungan sanitizer bergantung toolchain, OS dan arsitektur; catat versi aktual dan pesan error bila startup gagal. TSan bukan kombinasi yang otomatis dapat disatukan dengan semua sanitizer lain.

Untuk test concurrency yang berguna:

1. Nyatakan invariant dan kepemilikan data.
2. Uji state sebelum/selama/setelah operasi, termasuk shutdown.
3. Buat jadwal tertentu menggunakan primitive sinkronisasi, bukan hanya sleep.
4. Ulangi beberapa jadwal/konfigurasi yang relevan; gunakan timeout untuk mendeteksi hang secara praktis.
5. Jalankan alat deteksi race bila tersedia dan simpan log.
6. Jika menemukan bug, simpan kasus reproduksi minimal dan test regresi yang gagal sebelum perbaikan bila memungkinkan.

Race condition logis tidak harus memunculkan laporan TSan. Atomic load+store terpisah dapat kehilangan update tanpa data race; test harus memeriksa hasil domain, bukan hanya laporan sanitizer. Deadlock dapat terjadi dalam program data-race-free. Starvation mungkin tidak tampak pada stress test singkat.

Dalam concurrency, safety dan liveness tidak sama. Bukti mutex untuk invariant tidak memberi jaminan setiap waiter memperoleh mutex segera. Bukti bahwa queue tidak overflow tidak memberi jaminan semua pekerjaan diproses jika producer/consumer berhenti. Batasi kesimpulan pada asumsi scheduler, jumlah pekerjaan, dan shutdown yang diperiksa.

**Landasan pengetahuan.** Pengujian finite adalah bukti untuk jalur yang dijalankan. Pembuktian memory ordering membutuhkan aturan formal; pembuktian liveness membutuhkan asumsi scheduling dan progress. Laporan yang jujur menyebutkan keduanya.


## Latihan (40 soal)

1. Apa modification order?
2. fetch_add 2 dari awal 7 mengembalikan apa dan state?
3. Dua fetch_add 1 dari 5. Nilai lama yang terdistribusi dan akhir?
4. CAS expected=2, aktual=4, desired=7, strong. Hasil?
5. Apakah weak CAS dapat gagal meski expected cocok?
6. Dapatkah pointer cast biasa mengubah objek menjadi atomic sah?
7. Apa beda atomicity dan lock-free?
8. Mengapa atomic load+store terpisah bukan pengganti fetch_add?
9. Relaxed cocok untuk counter statistik dengan join?
10. Apakah relaxed menciptakan synchronizes-with pada payload biasa?
11. Store biasa boleh memory_order_acquire?
12. Load biasa boleh memory_order_release?
13. RMW dapat acq_rel?
14. Mengapa volatile bukan pengganti atomic?
15. Apa tambahan seq_cst?
16. Apakah acquire mempublikasikan semua data global tanpa sumber release?
17. Producer write data lalu release ready. Consumer melihat ready lewat acquire yang sesuai. Apa relasi?
18. Consumer memakai relaxed pada flag, data biasa. Risiko?
19. Bolehkah producer reset payload saat consumer mungkin membacanya?
20. Pada litmus SC, berapa interleaving 2+2 event?
21. Apakah hasil rA=rB=0 di SC store-buffer model sah?
22. Apakah 0,0 yang tidak terlihat pada relaxed hardware berarti dilarang?
23. Apa peran sched_yield pada contoh?
24. Mengapa SC model empat event bukan conformance test lengkap?
25. Pointer ke objek stack main diberikan worker. Kapan aman?
26. Detached thread berarti sudah selesai?
27. Apa bahaya alamat variabel loop sama untuk semua worker?
28. Kapan membebaskan array argumen?
29. pthread_cancel sukses menjamin worker telah keluar?
30. Apa beda deferred dan asynchronous cancellation?
31. Bagaimana cooperative shutdown menjaga ownership?
32. Mengapa tidak mengembalikan pointer ke local worker?
33. Apa yang dideteksi TSan terutama?
34. Apakah TSan selalu mendeteksi lost update antarakses atomik?
35. Apakah timeout mengidentifikasi penyebab deadlock secara pasti?
36. Mengapa test harus memeriksa invariant output?
37. Apakah no-report TSan bukti semua jadwal aman?
38. Apa yang dicatat jika TSan tidak bisa startup?
39. Apa beda stress test dan jadwal terkontrol?
40. Mengapa safety tidak menjamin liveness?

## Evaluasi (10 soal)

Target 32/40; 1 konsep, 2 penalaran, 1 hasil/batas tiap soal.

1. Empat thread melakukan fetch_add 1000 pada unsigned awal 10 tanpa reset/wrap. Buktikan hasil.
2. Bandingkan CAS strong dan weak untuk memperoleh slot atomik.
3. Producer store payload nonatomik, release flag; consumer acquire flag membaca release. Gambarkan happens-before.
4. Mengapa mengubah acquire menjadi relaxed dapat merusak contoh?
5. Buktikan hasil 0,0 mustahil untuk litmus SC 4 event.
6. Enam interleaving SC menghasilkan 0,1 dan 1,0 masing-masing satu. Berapa 1,1 dan 0,0?
7. Desain ownership untuk tiga worker dengan tugas dari array main.
8. Shutdown worker menunggu queue CV. Bagaimana mencegah release prematur?
9. Race-free test counter atomic load+store menghasilkan 99 dari 100. Apa analisis dan perbaikan?
10. TSan lulus 1000 run tetapi suatu thread kelaparan di jadwal lain. Apa batas bukti?

## Solusi latihan

1. Urutan total modifikasi pada satu atomic object sesuai aturan C.
2. 7, state 9.
3. 5 dan 6; akhir 7.
4. Gagal, objek tetap 4, expected menjadi 4.
5. Ya, spurious failure diperbolehkan.
6. Tidak.
7. Atomicity efek indivisibel; lock-free sifat implementasi/kemajuan tertentu.
8. Interleaving dapat menyebabkan lost update.
9. Ya bila hanya kuantitas counter, bukan publikasi payload lain.
10. Tidak dengan sendirinya.
11. Tidak.
12. Tidak.
13. Ya jika operasi/kontrak mengizinkan.
14. Tidak menentukan sinkronisasi antar-thread.
15. Urutan total operasi SC sesuai kendala model.
16. Tidak; butuh relasi sinkronisasi yang sesuai.
17. Write data happens-before read data sesudah acquire.
18. Tidak ada relasi publikasi yang diperlukan; dapat data race.
19. Tidak tanpa protokol ownership/sinkronisasi baru.
20. 6.
21. Tidak.
22. Tidak.
23. Memberi kesempatan scheduler; bukan sinkronisasi/fairness.
24. Hanya memodelkan interleaving khusus, bukan seluruh aturan C/hardware.
25. Objek hidup selama penggunaan dan akses disinkronkan/eksklusif.
26. Tidak.
27. Nilai dapat berubah saat dibaca, lifetime/race.
28. Sesudah semua pengguna tidak lagi mengakses, misalnya setelah join sukses.
29. Tidak, hanya request diterima.
30. Deferred ditangani pada cancellation point; asynchronous bisa terjadi di banyak posisi.
31. Set stop/closed, wake, worker keluar aman, join, lalu release.
32. Lifetime local berakhir setelah worker keluar.
33. Data race pada eksekusi terinstrumentasi.
34. Tidak, bisa race condition logis tanpa data race.
35. Tidak, hanya indikasi gagal maju pada batas waktu.
36. Jalur yang race-free masih bisa salah secara bisnis/logis.
37. Tidak.
38. Versi compiler, OS, error dan status belum diuji.
39. Stress mencoba banyak kejadian; jadwal terkontrol memaksa urutan tertentu dengan sinkronisasi.
40. Sistem dapat mencegah korupsi sambil tak pernah menyelesaikan kerja.

## Solusi evaluasi

1. Modification order memuat 4000 RMW; masing-masing menambah 1, hasil 4010.
2. Strong gagal jika mismatch (dengan aturan standar); weak dapat gagal spurious. Periksa bool, expected diperbarui, retry sesuai algoritme.
3. Write sequenced-before release; release synchronizes-with acquire yang membaca release; acquire sequenced-before read; transitif.
4. Rantai synchronizes-with hilang; read/write payload tanpa happens-before dapat data race.
5. Memerlukan SX<LY<SY<LX<SX, siklus pada urutan total.
6. 4 dan 0.
7. Tiap worker mendapat elemen unik, objek main hidup; tidak ada akses bersamaan pada elemen sama, main join sebelum baca/release.
8. Set closed/stop di bawah mutex, broadcast sesuai predicate, worker keluar setelah kontrak drain/cancel, join, destroy/free.
9. Race logis lost update, tidak harus terdeteksi TSan; gunakan fetch_add/mutex sesuai invariant; regresi periksa 100.
10. No-report hanya eksekusi teruji, data-race freedom bukan fairness/liveness. Analisis jadwal dan kontrak progress diperlukan.

## Kredit dan batas sumber

- K23 [WG14 N3096 §5.1.2.4, §§7.17.3–7](https://www.open-std.org/jtc1/sc22/wg14/www/docs/n3096.pdf): data race, modification order, synchronization, memory order, lock-free, atomic operations. Working draft C23, contoh C17 subset yang dipakai sejak C11; bukan cakupan semua aturan consume/fence/RMW.
- K34 [OSTEP Ch26](https://pages.cs.wisc.edu/~remzi/OSTEP/threads-intro.pdf), [Ch32](https://pages.cs.wisc.edu/~remzi/OSTEP/threads-bugs.pdf): thread, race dan concurrency bug.
- K38 Linux man-pages 6.20, [pthread_cancel(3)](https://man7.org/linux/man-pages/man3/pthread_cancel.3.html), [pthread_join(3)](https://man7.org/linux/man-pages/man3/pthread_join.3.html): lifecycle POSIX/Linux; Open Group POSIX.1-2024 langsung tidak terbaca dalam audit ini.
- Tambahan primer [Clang ThreadSanitizer documentation](https://clang.llvm.org/docs/ThreadSanitizer.html), usage dan limitations.

Kode, model SC, latihan dan solusi original. Test memakai assertion aktif, pthread -pthread pada Linux. Tidak menjalankan data race UB atau eksperimen live jaringan, tidak mengklaim hasil TSan maupun semua hasil weak-memory/liveness dari test finite.
