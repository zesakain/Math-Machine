# Bab 10.1 A — Sistem operasi, proses dan penjadwalan

## CSP10.01 — OS, kernel, user mode dan system call

Pada domain arsitektur sebelumnya kita melihat CPU menjalankan instruksi. Namun komputer yang dipakai sehari-hari harus melayani banyak program sekaligus, berbagi perangkat dan menjaga agar program satu tidak merusak program lain.

**Operating system** (OS, sistem operasi) mengelola sumber daya dan menyediakan abstraksi untuk menjalankan program, menyimpan data, berkomunikasi dan mengakses perangkat. **Kernel** adalah inti OS yang mempunyai akses khusus terhadap mekanisme hardware tertentu. Kata kernel berasal dari bahasa Inggris Lama yang berarti inti/biji. Kernel bukan seluruh aplikasi, shell, desktop atau toolkit.

**User mode** adalah tingkat privilege dengan pembatasan operasi tertentu. **Kernel mode** adalah sebutan umum untuk tingkat yang dapat mengelola mekanisme terproteksi. Arsitektur nyata dapat mempunyai lebih dari dua mode, misalnya mode supervisor dan machine terpisah; model ini menyederhanakan untuk belajar.

Program user dapat menjalankan banyak instruksi biasa secara langsung. OS tidak menafsirkan setiap instruksi program satu per satu. **Limited direct execution** berarti program berjalan langsung tetapi dalam batas privilege, dan hardware menyediakan cara untuk kembali ke kernel.

**System call** adalah permintaan layanan OS melalui antarmuka terlindungi. Alur konseptual:

1. Program menyiapkan argumen sesuai ABI sistem.
2. Instruksi/service mechanism memasuki trap yang sah.
3. Hardware menyimpan keadaan yang diperlukan dan mengalihkan kontrol ke handler yang telah disepakati.
4. Kernel memvalidasi nomor layanan, argumen dan izin.
5. Layanan berjalan atau menolak; kernel mengembalikan hasil sesuai kontrak.
6. Proses dapat berlanjut, atau scheduler memilih pekerjaan lain jika perlu.

Panggilan fungsi C biasa tidak otomatis merupakan system call. Fungsi malloc sering mengelola buffer melalui pustaka tanpa masuk kernel pada setiap panggilan. Fungsi printf dapat membuffer keluaran. Keduanya dapat memicu system call dalam kondisi tertentu, tetapi API library dan syscall berbeda.

Trap ke kernel juga tidak selalu context switch ke proses lain. Kernel dapat menangani layanan dan kembali ke proses yang sama. Interrupt timer memberi OS kesempatan merebut kontrol walaupun program user tidak secara sukarela melakukan syscall. Pilihan proses berikut adalah kebijakan scheduler, sedangkan mekanisme menyimpan register adalah implementasinya.

## CSP10.02 — Process, state dan context switch

**Proses** (*process*, dari Latin *procedere*, bergerak maju) adalah instance program yang berjalan beserta konteks dan sumber daya yang dikelolanya. Program di disk adalah artefak; dua peluncuran executable yang sama dapat menghasilkan dua proses berbeda.

Konteks meliputi register, PC, stack, address space, metadata proses, file descriptor dan informasi penyelenggaraan lain. Thread dalam satu proses dapat berbagi address space namun masing-masing memiliki konteks eksekusi; pembahasan thread akan diperluas pada bab concurrency.

Model state sederhana:

- **Ready/runnable**: dapat berjalan jika CPU diberikan.
- **Running**: sedang mendapat waktu CPU.
- **Blocked/waiting**: sedang menunggu kejadian atau sumber daya.
- **Terminated**: tidak menjalankan instruksi lagi, meskipun metadata status dapat tersisa.

Proses running yang meminta operasi I/O belum selesai bisa blocked. Ketika operasi I/O selesai, OS dapat membuatnya ready; ia belum tentu langsung running. Timer dapat memindahkan running ke ready jika jatahnya habis. Scheduler memilih ready menjadi running.

**Context switch** adalah penyimpanan konteks pekerjaan saat ini dan pemulihan konteks pekerjaan berikut. Di sistem nyata, sebagian state disimpan oleh mekanisme trap hardware, sebagian oleh software kernel. Perubahan pemetaan alamat, stack kernel atau metadata lain mungkin dibutuhkan sesuai arsitektur.

Satu core menjalankan pekerjaan secara bergantian. **Concurrency** menyatakan pekerjaan dapat berkembang dalam interval bertumpang tindih, sedangkan **parallelism** menyatakan eksekusi simultan yang sungguh terjadi pada sumber daya berbeda. Time-sharing dapat memberi concurrency pada satu core tanpa parallelism instruksi dua proses pada saat sama.

PCB (*process control block*) adalah nama konseptual struktur kernel yang menyimpan metadata proses. Bentuk field bukan ABI universal. PID adalah pengenal proses pada ruang PID tertentu; PID dapat dipakai ulang setelah hidup proses selesai dan tidak boleh diasumsikan identitas kekal.

Context switch memiliki overhead langsung dan efek locality karena cache/TLB. Tidak semua switch menghapus seluruh cache atau seluruh TLB, bergantung pada hardware dan OS. Model penjadwalan nanti mula-mula mengabaikan overhead agar kebijakan dapat dianalisis secara terpisah.

## CSP10.03 — fork, exec/wait dan exit status

Bagian ini memakai POSIX/Linux, bukan ISO C17 murni. Header unistd.h dan sys/wait.h menyediakan API di lingkungan POSIX. Windows memiliki API pembuatan proses berbeda; jangan mengganti namanya saja dan menganggap semantics sama.

**fork** membuat child process. Pada sukses, kedua proses kembali dari panggilan yang sama: parent menerima PID child positif, child menerima 0. Pada kegagalan, parent menerima −1 dan tidak ada child yang berhasil dibuat.

Child memiliki address space logis terpisah (kecuali pemetaan yang sengaja berbagi). Isi awal private memory sama, tetapi perubahan variabel biasa pada child tidak otomatis mengubah parent. Implementasi Linux umumnya memakai copy-on-write, sehingga tidak harus menyalin setiap byte secara langsung. Detail COW menyusul di bagian virtual memory.

File descriptor tertentu diwarisi. Descriptor parent dan child yang mengacu pada open file description sama dapat berbagi offset dan status file, meskipun tabel descriptor proses berbeda. Jangan menyimpulkan semua sumber daya terpisah hanya karena private memory terpisah.

**exec** (kata execution merujuk pelaksanaan) mengganti image program di proses yang memanggilnya. PID tidak otomatis berubah. Bila exec berhasil, program lama tidak kembali dari panggilan itu; bila gagal, fungsi dapat kembali dengan −1 sesuai kontrak. Keluarga ini mempunyai varian path eksplisit, pencarian PATH dan environment. Untuk menjalankan program dalam pembelajaran, pilih executable yang sudah diketahui dan argumen terpisah; jangan membangun perintah shell dari string input tanpa kontrak.

**wait/waitpid** memungkinkan parent menerima informasi perubahan status child. Untuk waitpid dengan pid child positif dan options 0 pada child biasa, kita menunggu terminasi child tersebut. Jika waitpid diinterupsi sinyal dan errno=EINTR, ulangi sesuai kebutuhan. Status keluaran bukan langsung exit code; cek WIFEXITED dahulu sebelum WEXITSTATUS, dan WIFSIGNALED sebelum WTERMSIG.

Process yang sudah selesai tetapi status belum dikumpulkan dapat menyisakan record zombie. Ia tidak menjalankan kode lagi. Reaping melalui wait yang sesuai memungkinkan kernel melepaskan metadata status. Zombie bukan sinonim proses blocked, orphan atau proses yang memakan CPU.

Dalam child setelah fork yang hendak gagal/berhenti sebelum exec, _exit dapat menghindari pemanggilan handler atexit dan flushing buffer stdio warisan. Ini penting karena output user-space yang belum di-flush sebelum fork dapat tersalin ke kedua proses. Di program multithread, antara fork dan exec ada pembatasan tambahan terhadap operasi yang aman; contoh kita hanya proses single-thread.

### Uji POSIX terbatas

Program berikut membuat tepat satu child, menguji perubahan private variable dan mengumpulkan exit status. Tidak menjalankan command eksternal, tidak mengakses jaringan. Pengurutan diperoleh dari waitpid, bukan asumsi siapa yang dijadwalkan dahulu.

<!-- posix-test: csp10-fork-wait -->
```c
#define _POSIX_C_SOURCE 200809L
#include <assert.h>
#include <errno.h>
#include <stdlib.h>
#include <unistd.h>
#include <sys/wait.h>
int main(void) {
    int own = 17;
    pid_t p = fork();
    if (p < 0) return EXIT_FAILURE;
    if (p == 0) {
        own = 99;
        _exit(own == 99 ? 42 : 43);
    }
    int status = 0;
    pid_t got;
    do { got = waitpid(p, &status, 0); }
    while (got == -1 && errno == EINTR);
    if (got != p) return EXIT_FAILURE;
    assert(own == 17);
    assert(WIFEXITED(status));
    assert(WEXITSTATUS(status) == 42);
    return EXIT_SUCCESS;
}
```

Perubahan child tidak mengubah integer private parent. Status42 dipakai sebagai sinyal terencana dalam tes, bukan definisi sukses universal; main parent menerjemahkan hasil tes benar menjadi EXIT_SUCCESS.

## CSP10.04 — Scheduling FIFO, SJF, STCF dan round robin

**Scheduling** adalah kebijakan memilih pekerjaan yang berjalan pada CPU. Untuk memisahkan mekanisme dan kebijakan, tetapkan model satu CPU, job dengan waktu arrival a dan service burst b>0, tanpa I/O maupun overhead switch kecuali disebutkan.

Metrik:

```math
T_{\rm turnaround}=T_{\rm finish}-T_{\rm arrival},\qquad
T_{\rm response}=T_{\rm first-run}-T_{\rm arrival}.
```

Waiting time dalam model CPU-only ini adalah turnaround dikurangi service burst. Pada model yang juga memiliki waktu blocked I/O, rumus itu tidak otomatis menyatakan hanya waktu ready menunggu.

**FIFO** atau FCFS menjalankan job menurut kedatangan tanpa preemption. Jika A,B,C tiba 0 dengan burst 6,3,1 dan urutan A,B,C, jadwal A[0,6), B[6,9), C[9,10). Turnaround rata-rata (6+9+10)/3=25/3. Job pendek menunggu job panjang; convoy effect.

**SJF** (shortest job first) memilih burst terkecil dari job siap, tanpa memotong job yang sudah berjalan. Pada contoh, C[0,1),B[1,4),A[4,10), rata-rata (1+4+10)/3=5.

Jika seluruh job tiba bersamaan dan durasi diketahui, SJF meminimalkan jumlah completion dalam model nonpreemptive. Buktinya, dua job bertetangga berdurasi p>q, mulai t: urutan p,q menyumbang completion (t+p)+(t+p+q); urutan q,p menyumbang (t+q)+(t+q+p). Selisih p−q positif. Menghilangkan inversi tidak mengubah waktu job lain dan mengurangi jumlah completion.

**STCF** (shortest time-to-completion first, juga SRTF) bersifat preemptive: pilih job ready dengan waktu tersisa paling sedikit. Contoh A tiba0 burst6, B tiba2 burst2. Pada t=2, A tersisa4, B2, maka jadwal A[0,2),B[2,4),A[4,8). Turnaround A8,B2, rata-rata5. FIFO/SJF nonpreemptive dalam kasus ini A[0,6),B[6,8), turnaround 6 dan6, rata-rata6.

STCF optimal untuk rata-rata turnaround pada model satu CPU yang memperbolehkan preemption, job independen, durasi diketahui, tanpa biaya switch dan dengan release time yang dinyatakan. Tidak berarti scheduler dunia nyata tahu durasi job atau selalu memilih STCF.

**Round robin** adalah pembagian jatah waktu (*quantum*) bagi antrean ready bergiliran. Untuk A,B,C tiba0 dengan burst 6,3,1 dan q=2, urutan awal A,B,C:

```text
A[0,2), B[2,4), C[4,5), A[5,7),
B[7,8), A[8,10)
```

Turnaround A10,B8,C5; response A0,B2,C4. RR memperbaiki response bagi banyak job dibanding FCFS, tetapi dapat menaikkan turnaround rata-rata dibanding SJF.

Quantum besar mendekati FIFO bila semua burst muat; quantum kecil meningkatkan frekuensi pergantian. Jika satu quantum q diikuti overhead switch c untuk konvensi steady-state itu, proporsi overhead c/(q+c). Pada jadwal terbatas, hitung switch yang sungguh terjadi, jangan menagih switch setelah selesai bila model tidak melakukannya.

Metrik fairness dan throughput berbeda: fairness mengukur distribusi layanan menurut aturan, throughput jumlah job selesai per waktu. Tidak ada satu metrik yang otomatis mengoptimalkan seluruh tujuan.

## CSP10.05 — MLFQ, priority, starvation dan fairness

**MLFQ** (multi-level feedback queue) mengatur beberapa queue prioritas dan mengubah prioritas job berdasarkan perilaku yang telah diamati. Tujuannya mendekati responsiveness interaktif dan turnaround baik tanpa mengetahui panjang job tepat sebelumnya.

Aturan model:

1. Pilih job dari queue ready berprioritas tertinggi; jika setara, round robin dengan quantum level tersebut.
2. Job baru masuk level tertinggi.
3. Ketika akumulasi waktu CPU pada level mencapai allotment, turunkan satu level jika ada. Yield atau block sebelum quantum habis tidak otomatis mereset akumulasi.
4. Secara berkala lakukan **priority boost** (menaikkan kembali prioritas) agar job lama mendapat kesempatan dan perubahan perilaku dapat diakomodasi.

Allotment adalah total jatah CPU di level, yang bisa terdiri atas beberapa quantum. Contoh Q2 tertinggi q=2, allotment4; Q1 q=4, allotment8; Q0 terendah q=8. Job yang memakai 2+2 unit CPU pada Q2 diturunkan ke Q1. Node yang memakai 1 unit lalu memblokir I/O, lalu 1+2 unit setelah bangun, juga telah memakai total4, sehingga turun. Ini berbeda dari aturan awal yang mereset jatah setiap yield.

**Starvation** adalah penundaan layanan yang dapat berlangsung tanpa batas karena job lain terus diprioritaskan. Strict priority tanpa boost atau aging bisa menyebabkan starvation bagi queue rendah. Boost periodik plus layanan adil pada level yang sama dapat mengurangi atau, dengan asumsi jumlah job/aturan antrean tertentu, mencegah starvation. Jangan menjanjikan batas waktu universal tanpa model kedatangan, kapasitas dan boost yang jelas.

**Fairness** mengacu pada pembagian layanan sesuai kebijakan, misalnya kesempatan CPU dalam jangka waktu tertentu. Tidak berarti semua job selesai serentak. Proses blocked tidak membutuhkan CPU saat blocked; membaginya sama dengan proses ready bukan otomatis definisi adil yang tepat.

Model MLFQ adalah satu keluarga desain, bukan klaim bahwa semua kernel aktual memakai parameter identik. Kebijakan real-time, bobot prioritas, multicore dan workload interaktif memperumit desain.

### Uji C17 model scheduler

Kode berikut menyimulasikan job CPU-only integer dengan arrival dan burst, satu unit langkah, tanpa overhead dan tanpa I/O. FIFO/SJF memilih nonpreemptive; STCF memilih setiap unit. Tes memeriksa completion dan fairness tidak diklaim dari model ini.

<!-- c17-test: csp10-scheduler-model -->
```c
#include <assert.h>
#include <stdbool.h>
#include <stdlib.h>
enum {N=3};
typedef struct {int arrival,burst,remaining,first,finish;} Job;
typedef enum {FIFO,SJF,STCF} Policy;
static void run(Job jobs[N],Policy policy) {
    int done=0,t=0,current=-1;
    for(int i=0;i<N;++i){
        assert(jobs[i].arrival>=0 && jobs[i].burst>0);
        jobs[i].remaining=jobs[i].burst;
        jobs[i].first=jobs[i].finish=-1;
    }
    while(done<N){
        if(current<0||policy==STCF){
            int chosen=-1;
            for(int i=0;i<N;++i){
                if(jobs[i].arrival>t||jobs[i].remaining==0)continue;
                if(chosen<0){chosen=i;continue;}
                int x=policy==FIFO?jobs[i].arrival:
                    policy==SJF?jobs[i].burst:jobs[i].remaining;
                int y=policy==FIFO?jobs[chosen].arrival:
                    policy==SJF?jobs[chosen].burst:jobs[chosen].remaining;
                if(x<y)chosen=i;
            }
            current=chosen;
        }
        if(current<0){++t;continue;}
        Job *p=&jobs[current];
        if(p->first<0)p->first=t;
        --p->remaining;++t;
        if(p->remaining==0){p->finish=t;++done;current=-1;}
    }
}
static void base(Job a[N],bool staggered) {
    a[0]=(Job){0,6,0,0,0};
    a[1]=(Job){staggered?2:0,3,0,0,0};
    a[2]=(Job){staggered?3:0,1,0,0,0};
}
int main(void){
    Job a[N];
    base(a,false);run(a,FIFO);
    assert(a[0].finish==6&&a[1].finish==9&&a[2].finish==10);
    base(a,false);run(a,SJF);
    assert(a[2].finish==1&&a[1].finish==4&&a[0].finish==10);
    base(a,true);run(a,STCF);
    assert(a[0].first==0 && a[1].first==2 && a[2].first==3);
    assert(a[2].finish==4 && a[1].finish==6 && a[0].finish==10);
    for(int i=0;i<N;++i) assert(a[i].remaining==0);
    return EXIT_SUCCESS;
}
```

Tie-break memilih indeks pertama model. Kasus staggered STCF: A0–2, B2–3, C3–4, B4–6, A6–10. Program bukan penjadwal OS nyata; ia memastikan aljabar trace kebijakan yang ditetapkan.

## Latihan berjenjang

**1.** Bedakan kernel dan shell.

**2.** Mengapa user mode membatasi instruksi privileged?

**3.** Apakah setiap fungsi C merupakan syscall?

**4.** Bedakan trap ke kernel dan context switch.

**5.** Apa fungsi timer interrupt pada program tidak kooperatif?

**6.** Bedakan mekanisme dan kebijakan scheduler.

**7.** Bedakan program executable dan proses.

**8.** Berikan tiga bagian konteks proses.

**9.** Proses menunggu I/O. State model apa?

**10.** I/O selesai. Apakah proses langsung running?

**11.** Timer habis, proses masih memiliki kerja CPU. State selanjutnya?

**12.** Apakah concurrency pada satu CPU berarti parallelism dua proses simultan?

**13.** Mengapa PID bukan identitas kekal?

**14.** Apakah context switch selalu mengosongkan seluruh cache/TLB?

**15.** Nilai return fork di child?

**16.** Nilai return sukses di parent?

**17.** Jika fork mengembalikan −1, berapa child berhasil dibuat?

**18.** Child mengubah variabel private. Apakah parent otomatis berubah?

**19.** Apakah fork menjamin parent berjalan dahulu?

**20.** Apakah exec sukses kembali pada instruksi berikut di image lama?

**21.** Apakah exec membuat PID baru secara otomatis?

**22.** Untuk menafsirkan WEXITSTATUS, makro apa diuji dahulu?

**23.** Apa yang dilakukan bila waitpid gagal dengan EINTR dalam model tes?

**24.** Bedakan zombie dan proses blocked.

**25.** Mengapa child yang gagal sebelum exec dapat memakai _exit daripada exit biasa?

**26.** Job arrival3, first run5, finish12. Cari turnaround dan response.

**27.** Jika burst4 pada 26, model CPU-only. Waiting time?

**28.** A,B tiba0 burst5,2, FIFO A lalu B. Completion dan rata-rata turnaround?

**29.** Pada 28, SJF. Completion dan rata-rata?

**30.** A tiba0 burst5, B tiba1 burst1. FIFO. Turnaround A,B?

**31.** Pada 30, STCF. Jadwal dan turnaround?

**32.** A,B tiba0 burst3,2, RR q1 urutan A,B. Beri unit jadwal.

**33.** Pada 32, response A,B?

**34.** Pada 32, completion A,B?

**35.** Quantum9 dan biaya switch1 pada model steady-state. Fraksi overhead?

**36.** Apa beda SJF dan STCF?

**37.** Dalam MLFQ, dua job ready di tingkat sama. Aturan model untuk pilih?

**38.** Allotment4, job memakai 1,2,1 terpisah oleh I/O. Apakah turun prioritas sesudah itu?

**39.** Apa starvation?

**40.** Bagaimana priority boost membantu, dan apa batas klaimnya?

## Kunci latihan

**1.** Kernel inti OS yang menjalankan mekanisme privileged; shell adalah program user sebagai antarmuka perintah.

**2.** Supaya program user tidak bebas mengakses resource atau konfigurasi terproteksi tanpa validasi kernel.

**3.** Tidak, banyak fungsi pustaka bekerja di user-space atau membuffer sebelum syscall.

**4.** Trap mengganti mode/handler; context switch mengganti konteks pekerjaan. Trap dapat kembali ke proses sama.

**5.** Memberi kesempatan kernel mengambil kendali tanpa menunggu syscall sukarela.

**6.** Mekanisme menyimpan/pemulihan konteks; kebijakan memilih siapa mendapat CPU.

**7.** Executable artefak; proses instance eksekusi dan resource.

**8.** Misalnya PC, register, address space, stack, metadata descriptor.

**9.** Blocked/waiting.

**10.** Tidak otomatis; menjadi ready dan menunggu pemilihan.

**11.** Ready jika preempted dan masih runnable.

**12.** Tidak, concurrency dapat berupa interleaving.

**13.** PID dapat dipakai ulang.

**14.** Tidak; tergantung hardware dan OS, sebagian state bisa tetap.

**15.** Nol.

**16.** PID child positif.

**17.** Nol.

**18.** Tidak, private address space berbeda secara logis.

**19.** Tidak.

**20.** Tidak, program lama diganti.

**21.** Tidak, PID tetap.

**22.** WIFEXITED.

**23.** Ulangi waitpid untuk child yang sama sesuai kebutuhan.

**24.** Zombie sudah terminated namun metadata status belum direap; blocked masih hidup menunggu kejadian.

**25.** _exit tidak menjalankan handler atexit atau flush stdio warisan seperti exit biasa.

**26.** Turnaround9, response2.

**27.** $9-4=5$.

**28.** A5,B7; rata-rata6.

**29.** B2,A7; rata-rata4.5.

**30.** A5; B finish6, arrival1, turnaround5.

**31.** A[0,1),B[1,2),A[2,6). Turnaround A6,B1.

**32.** A,B,A,B,A.

**33.** A0,B1.

**34.** A5,B4.

**35.** $1/(9+1)=0.1$.

**36.** SJF memilih burst terkecil nonpreemptively; STCF memilih remaining paling kecil dengan preemption.

**37.** RR pada quantum level itu.

**38.** Ya, total waktu4 menghabiskan allotment; tidak direset oleh I/O.

**39.** Penundaan layanan berulang yang dapat berlangsung tanpa batas.

**40.** Boost menaikkan kembali prioritas job lama sehingga mendapat peluang; batas waktu pasti memerlukan asumsi jumlah job, kapasitas dan aturan antrean.

## Evaluasi mandiri

**E1.** Jelaskan alur user program meminta baca melalui syscall dan bedakan perpindahan mode dari context switch.

**E2.** Proses berjalan, memulai I/O, menunggu, I/O selesai, lalu timer preempt setelah ia kembali berjalan. Tulis urutan state.

**E3.** Parent membuat satu child dengan fork, child mengatur private x=5 dan _exit(37), parent sebelumnya x=1. Jelaskan hasil private x serta cara membaca status yang sah.

**E4.** Mengapa exec sukses tidak kembali, dan apa tindakan child jika exec gagal? Jelaskan kaitan dengan buffer stdio.

**E5.** A,B,C tiba0 burst7,2,4. Bandingkan FIFO urutan A,B,C dan SJF dengan completion serta rata-rata turnaround.

**E6.** A tiba0 burst7, B tiba2 burst2. STCF: tulis jadwal dan rata-rata turnaround. Bandingkan FIFO.

**E7.** A,B,C tiba0 burst4,3,1, RR q=2, urutan awal A,B,C. Hitung jadwal, completion dan rata-rata response.

**E8.** Bandingkan quantum2 dengan quantum20 jika biaya switch1 dalam model steady-state. Apa trade-off?

**E9.** MLFQ dengan level tinggi allotment6 q=2. Job memakai 2 unit, I/O, 1 unit, I/O, 3 unit CPU. Kapan turun? Mengapa reset setiap I/O salah?

**E10.** Bedakan fairness dan turnaround, beri contoh starvation pada strict priority, dan jelaskan asumsi model yang dibutuhkan sebelum mengklaim priority boost memberi batas waktu.

## Pembahasan evaluasi

**E1.** Argumen disiapkan menurut ABI, system call trap memindahkan kontrol ke handler kernel. Kernel memvalidasi permintaan dan melakukan layanan; jika segera siap, kembali ke konteks user yang sama. Jika proses menunggu I/O, scheduler dapat memilih proses lain dan context switch menyimpan/memulihkan register pekerjaan terkait. Trap tidak sendiri mengharuskan pergantian proses.

**E2.** Running → blocked → ready (saat I/O selesai) → running (saat dipilih) → ready (timer preemption).

**E3.** Parent tetap x=1 karena private memory terpisah. Tunggu PID child melalui waitpid, tangani EINTR jika relevan, periksa return sukses dan WIFEXITED(status) sebelum WEXITSTATUS(status), yang di sini 37.

**E4.** Exec sukses mengganti image sehingga instruksi lama berikutnya tidak dijalankan. Jika gagal, child dapat melaporkan kegagalan dan _exit dengan status yang disepakati, menghindari flushing buffer stdio duplikat/handler warisan. Program multithread mempunyai pembatasan tambahan setelah fork.

**E5.** FIFO A0–7,B7–9,C9–13; completion 7,9,13, rata-rata29/3. SJF B0–2,C2–6,A6–13; completion B2,C6,A13, rata-rata21/3=7.

**E6.** A0–2, B2–4, A4–9. Turnaround A9,B2, rata-rata5.5. FIFO A0–7,B7–9, turnaround A7,B7, rata-rata7.

**E7.** A0–2,B2–4,C4–5,A5–7,B7–8. Completion A7,B8,C5; response 0,2,4 rata-rata2.

**E8.** Overhead q2:1/3; q20:1/21. Quantum kecil dapat memberi kesempatan first-run lebih cepat tetapi biaya switch relatif lebih besar; quantum besar mengurangi overhead namun menunda respons.

**E9.** Akumulasi 2+1+3=6; turun setelah unit CPU terakhir mencapai allotment. Dalam model q=2, tiga unit CPU terakhir dapat terbagi 2+1 secara RR. Reset setiap I/O memungkinkan job terus berada di prioritas tinggi meski banyak memakai CPU.

**E10.** Turnaround mengukur waktu hingga selesai; fairness pembagian layanan. Jika job tinggi terus tiba, job rendah dapat tidak pernah dijadwalkan. Boost dan RR dapat mengurangi starvation, tetapi batas waktu membutuhkan jumlah/kepadatan kedatangan yang dibatasi, periode boost, jatah serta aturan tie yang jelas.

## Sumber

K34 Remzi dan Andrea Arpaci-Dusseau, *Operating Systems: Three Easy Pieces*, v1.10: [Ch4 Process](https://pages.cs.wisc.edu/~remzi/OSTEP/cpu-intro.pdf) §§4.1–4.5, [Ch5 Process API](https://pages.cs.wisc.edu/~remzi/OSTEP/cpu-api.pdf) §§5.1–5.4, [Ch6 Limited Direct Execution](https://pages.cs.wisc.edu/~remzi/OSTEP/cpu-mechanisms.pdf) §§6.1–6.3, [Ch7 Scheduling Introduction](https://pages.cs.wisc.edu/~remzi/OSTEP/cpu-sched.pdf) §§7.1–7.7, [Ch8 MLFQ](https://pages.cs.wisc.edu/~remzi/OSTEP/cpu-sched-mlfq.pdf) §§8.1–8.6. Materi ini model single CPU sederhana dan bukan klaim kebijakan kernel modern tertentu.

Sumber API Linux aktual: [fork(2)](https://man7.org/linux/man-pages/man2/fork.2.html), [execve(2)](https://man7.org/linux/man-pages/man2/execve.2.html), [wait(2)/waitpid](https://man7.org/linux/man-pages/man2/waitpid.2.html), [_exit(2)](https://man7.org/linux/man-pages/man2/_exit.2.html). Kontrak POSIX/Linux dibedakan dari kode C17 standar. Test C17 dan test POSIX mandiri, contoh numerik, latihan dan pembahasan ditulis asli. Keberhasilan compiler/run di CI merupakan gerbang terpisah; tidak ada klaim pengukuran scheduler fisik.
