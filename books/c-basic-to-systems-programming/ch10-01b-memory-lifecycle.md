# Bab 10.1 B — Virtual memory dan siklus hidup resource

## CSP10.06 — Virtual memory, address space dan protection

Setiap proses melihat ruang alamatnya sendiri. Dua proses dapat menggunakan alamat virtual yang bernilai sama tetapi menunjuk frame fisik berbeda. OS dan hardware bekerja sama membuat abstraksi ini sekaligus membatasi akses.

**Virtual memory** bukan sekadar swap. Ia mencakup pengaturan address space, translasi dari alamat virtual ke fisik, izin akses, dan kebijakan keberadaan data di RAM/penyimpanan. Kata virtual terkait Latin *virtus*; di sini merujuk abstraksi yang terlihat oleh program walaupun direalisasi dengan mekanisme fisik berbeda.

**Address space** adalah himpunan alamat virtual yang digunakan dalam konteks proses. Ruang alamat teoritis lebih luas dari rentang yang saat ini boleh diakses. Ada wilayah belum dipetakan, guard region dan wilayah khusus OS. Contoh wilayah logis termasuk code, static data, heap, stack, dan mapping lain. Letak dan arah pertumbuhan aktual bergantung ABI, OS dan mitigasi seperti address-space randomization; jangan mengandalkan gambar tipikal sebagai kontrak layout C.

**MMU** (memory management unit) menerjemahkan alamat dan memeriksa syarat proteksi. OS menyiapkan struktur pemetaan, bukan menghitung setiap alamat program satu per satu melalui handler.

Model dasar menggunakan base dan bounds. Misal rentang virtual [0,L) ditranslasikan ke fisik [B,B+L). Untuk alamat virtual v dengan ukuran akses s positif:

```math
v\lt L,\quad s\leq L-v,\qquad p=B+v.
```

Kedua syarat memastikan seluruh akses berada di rentang. Dalam implementasi integer, validasi B+v dan batas fisik juga harus tidak overflow. Pemakaian syarat s≤L−v setelah `v<L` menghindari pembentukan v+s yang dapat wrap.

Contoh base=1000, limit=128. Akses satu byte virtual127 memiliki fisik1127. Akses dua byte virtual127 ditolak karena byte kedua di luar rentang. OS mengganti base/limit secara privileged saat konteks berganti.

Proteksi tidak hanya batas angka: read, write dan execute bisa memiliki izin berbeda. Halaman code dapat read/execute tanpa write. Hak baca tidak berarti hak menulis. Sebuah pointer C juga perlu memenuhi aturan objek/lifetime/alignment bahasa meskipun alamatnya dapat dibaca oleh MMU; UB tidak otomatis menjadi page fault.

## CSP10.07 — Segmentation, paging dan TLB model

**Segmentation** membagi ruang alamat ke wilayah logis ukuran variabel. Alih-alih satu base/limit seluruh address space, tiap segmen mempunyai base, bounds dan izin. Segmen code dapat read/execute, data read/write. Contoh segmen ID0 base2000 length100 dan ID1 base5000 length60. Alamat logis (1,20) menunjuk5020 jika izin cocok; (1,60) tidak sah.

Segmentasi dapat menghindari alokasi fisik untuk hole besar antara wilayah virtual, tetapi pengalokasian blok fisik variabel menyebabkan **external fragmentation**: ruang kosong total cukup, namun tidak ada blok kontigu cukup besar.

**Paging** membagi address space virtual menjadi page berukuran tetap, memori fisik menjadi frame dengan ukuran yang sesuai. Dengan page size B, untuk alamat byte a:

```math
VPN=\lfloor a/B\rfloor,\quad offset=a\bmod B.
```

Jika page table mempunyai mapping VPN→PFN valid dan izin cocok,

```math
PA=PFN\cdot B+offset.
```

Contoh B=4096, alamat virtual 0x2345 mempunyai VPN=2 dan offset0x345. Bila VPN2→PFN9, PA=0x9345. Halaman virtual berdampingan tidak harus berada pada frame fisik berdampingan.

PTE (page table entry) memuat mapping dan flag sesuai arsitektur, misalnya informasi valid/present, proteksi, accessed dan dirty. Makna bit valid vs present tidak universal. Pada model kita, flag valid berarti alamat mempunyai mapping logis yang diizinkan, present berarti page resident di RAM. Mapping valid tetapi tidak present dapat memerlukan demand fault.

Paging mengurangi fragmentasi eksternal untuk alokasi frame tetap, tetapi tetap dapat menghasilkan **internal fragmentation** pada page terakhir yang tidak terpakai seluruhnya. Contoh kebutuhan 9000 byte dengan page4096 memerlukan tiga page (12288 byte) jika wilayah itu berdiri sendiri dan semuanya dialokasikan; 3288 byte ruang page terakhir tidak diperlukan oleh objek. OS/allocator dapat berbagi halaman antar objek, jadi ini bukan klaim overhead aktual malloc tertentu.

Page table flat dapat besar. Untuk VA32 bit, page4 KiB, PTE4 byte, terdapat $2^{20}$ virtual page dan table penuh membutuhkan 4 MiB per konteks. Table bertingkat memungkinkan tidak mengalokasikan sebagian subtree yang tidak dipakai, tetapi meningkatkan jumlah kemungkinan lookup saat page walk.

**TLB** menyimpan terjemahan VPN→PFN serta informasi izin untuk mempercepat translasi. Hit menggunakan mapping yang tersimpan setelah pemeriksaan izin; miss mencari page table melalui hardware/software menurut model platform. TLB miss tidak berarti page fault; PTE mungkin valid dan resident.

Pada context switch, gunakan ASID/context identifier atau invalidasi mapping yang sesuai. Ketika page table berubah, entry TLB lama harus tidak lagi dipakai. Detail mekanisme fence translasi dan shootdown antar core bergantung ISA. Fence ordering memori biasa tidak otomatis sama dengan invalidasi translasi.

## CSP10.08 — Demand paging, replacement dan swapping

**Demand paging** membawa atau membuat page resident saat pertama dibutuhkan, bukan selalu memuat semua bagian image di awal. Jika akses tidak dapat diterjemahkan karena page tidak resident, terjadi fault yang harus diperiksa kernel.

Alur model untuk mapping sah tetapi belum resident:

1. Hardware mendeteksi fault dan masuk handler dengan informasi alamat/jenis akses.
2. Kernel memeriksa bahwa akses sesuai mapping serta izin. Jika ilegal, pilih aksi kegagalan yang sesuai.
3. Cari frame kosong atau pilih victim. Jika korban dirty dan harus dipertahankan, tulis/pertahankan datanya terlebih dahulu.
4. Muat data dari backing object/swap atau buat page zero-filled sesuai mapping.
5. Perbarui PTE dan invalidasi terjemahan stale yang diperlukan.
6. Lanjutkan/retry instruksi sesuai kontrak arsitektural.

Page fault tidak selalu berarti kesalahan fatal. Misalnya demand-zero allocation dan copy-on-write memakai fault yang diharapkan dan dapat dipulihkan. Sebaliknya akses tanpa izin tidak menjadi sah hanya karena OS mampu membuat page baru.

**Swap** menyediakan backing storage untuk sebagian data page yang tidak resident. File-backed page bersih dapat dibuang dan dibaca ulang dari file, sehingga tidak semua eviksi harus ditulis ke swap. Swap bukan RAM tambahan yang identik: biaya fault dan storage berbeda, dan kapasitas backing/aturan commit terbatas.

**Replacement policy** memilih page korban. Pada model frame uniform:

- FIFO mengganti page paling lama masuk.
- LRU mengganti page paling lama diakses.
- OPT mengganti page yang penggunaan berikutnya paling jauh, memerlukan pengetahuan masa depan; dipakai baseline analisis, bukan kebijakan kausal aktual.
- Clock/second-chance memakai bit accessed/referenced; memberi kesempatan kedua dengan menghapus tanda dan melanjutkan pencarian.

Contoh dua frame, trace page 1,2,1,3,1. FIFO miss pada1,2,3,1 terakhir (4 miss), LRU miss pada1,2,3 (3 miss). Peningkatan kapasitas tidak selalu mengurangi miss untuk FIFO. Trace terkenal dari analisis replacement berikut dalam bentuk angka sederhana:

```text
1 2 3 4 1 2 5 1 2 3 4 5
```

FIFO tiga frame menghasilkan sembilan fault model, empat frame sepuluh. Ini Belady anomaly, dinamai dari László Bélády. Exact LRU mempunyai stack property untuk frame identik: isi cache k frame merupakan subset isi k+1 pada trace sama, maka tidak mengalami anomali ini. Kebijakan aproksimasi LRU belum otomatis memiliki sifat tersebut.

**Thrashing** terjadi ketika sistem menghabiskan porsi besar waktu memindahkan page karena working set aktif melebihi frame yang tersedia. Menambah proses aktif bisa memperburuk keadaan. Prinsip locality, batas working set dan pengendalian tekanan memori membantu; strategi aktual tergantung OS.

Model waktu akses serial: jika waktu akses normal h, peluang fault f, biaya tambahan fault P, rata-rata $h+fP$. Dengan h=100 ns, f=0.001, P=1 ms=1 juta ns, maka 1100 ns. Angka ini hanya ilustrasi: biaya storage dan fault fisik tidak konstan, dan sebagian fault tidak membutuhkan I/O.

## CSP10.09 — mmap/munmap, copy-on-write dan allocator boundary

Dalam POSIX/Linux, mmap membuat sebuah mapping pada virtual address space. Ukuran length harus positif, argumen prot menentukan izin, flags menentukan sifat mapping. Mapping file dan anonymous mapping bukan konsep identik.

**MAP_PRIVATE** memberi efek write pribadi yang tidak disebarkan ke mapping proses lain atau file sebagai perubahan shared. **MAP_SHARED** mengizinkan perubahan terlihat pada mapping peer sesuai sharing dan sinkronisasi yang tepat. Untuk file-backed mapping, visibility dan persistence (durabilitas) berbeda; msync atau mekanisme lain mungkin diperlukan sesuai kontrak. Jangan menganggap mmap otomatis menyimpan semua byte secara permanen saat program mati.

Alamat NULL pada mmap membolehkan kernel memilih lokasi; periksa hasil terhadap MAP_FAILED, bukan NULL. Anonymous mapping Linux memakai MAP_ANONYMOUS dan tidak memerlukan descriptor file (fd=−1, offset0 lazim). munmap melepas mapping yang bersangkutan. Setelah unmap, pointer lama tidak boleh dipakai. Ukuran dan alignment mengikuti aturan platform.

**Copy-on-write** (COW) menunda penyalinan sampai perubahan diperlukan. Pada fork, private writable page dapat mula-mula memakai frame yang sama dengan proteksi/metadata COW. Saat satu proses menulis, kernel mengenali fault COW dan membuat salinan privat jika diperlukan; proses lain tetap membaca nilai awal. Jika pemilik tunggal telah tersisa, implementasi dapat mengoptimalkan tanpa menyalin. COW menjelaskan efisiensi, tidak mengubah kontrak private memory.

**Allocator boundary**: malloc/free mengelola objek C, sedangkan mmap/munmap mengelola mapping OS. Allocator dapat memperoleh wilayah besar kemudian membagi menjadi blok kecil tanpa syscall per objek; free tidak wajib segera mengembalikan page ke OS. Sebaliknya pointer dari mmap harus dipasangkan dengan munmap sesuai API, bukan free.

Tidak boleh mencampur keluarga pembebasan. Banyak bug karena double free, use-after-free, atau akses keluar objek, walaupun page masih resident dan MMU memperbolehkannya. Alokasi virtual yang berhasil juga tidak berarti seluruh page fisik sudah ditempatkan; kebijakan overcommit bisa memengaruhi kondisi gagal saat akses aktual di beberapa OS.

## CSP10.10 — Signals, process lifecycle dan resource cleanup

**Signal** pada POSIX adalah pemberitahuan asinkron atau akibat kejadian tertentu yang dikirimkan ke proses/thread. Ia bukan panggilan fungsi biasa pada posisi kode yang sengaja dipilih program. Signal mempunyai disposition: aksi default, ignore, atau handler jika diizinkan.

SIGTERM biasanya meminta penghentian, yang dapat ditangani program; SIGKILL dan SIGSTOP tidak dapat ditangkap atau diabaikan dengan sigaction. Jangan memakai sinyal terminasi tanpa memastikan target dan otorisasi. Dalam latihan hanya sinyal lokal SIGUSR1 yang dikirim pada proses tes sendiri melalui raise.

**Blocked signal** ditunda delivery sesuai mask; pending berarti sinyal telah dihasilkan tetapi belum disampaikan. Signal standar dapat digabung ketika pending; jangan mengandalkannya sebagai counter event tanpa protokol yang mendukung. Pada multithread, mask per thread memerlukan API sesuai model threading.

Handler berjalan pada saat yang oleh program biasa tidak dapat diasumsikan aman untuk seluruh operasi. Banyak fungsi seperti printf atau malloc tidak async-signal-safe. Handler minimal dapat mengatur flag volatile sig_atomic_t; main loop membaca flag pada titik yang sesuai. Volatile sig_atomic_t bukan mekanisme sinkronisasi thread umum dan tidak membuktikan operasi kompleks atomic. Jika sinyal dapat menyela syscall, periksa errno dan kebijakan restart; jangan ulangi operasi non-idempotent secara buta.

Sumber daya milik proses: memory allocation, mapping, file descriptor, stream, child dan resource aplikasi lainnya. Kernel melepaskan banyak resource proses saat terminasi, tetapi cleanup terencana masih penting selama proses hidup. Buffer stdio yang belum flush, data persistensi, lock eksternal atau child yang masih berjalan dapat memiliki kontrak lifecycle sendiri.

Untuk fungsi yang memiliki banyak alokasi, definisikan jalur cleanup yang konsisten dari akhir ke awal. Hanya free pointer yang dimiliki dan masih sah; close descriptor yang valid; munmap mapping yang berhasil; waitpid child yang berhasil dibuat. Jangan menimpa satu-satunya pointer allocation sebelum memeriksa sukses fungsi baru.

Perbedaan exit normal dan _exit telah dibahas. signal termination juga tidak menjamin handler pembersihan aplikasi berjalan (SIGKILL tidak dapat ditangkap). Sistem yang membutuhkan durabilitas harus merancang protokol penyimpanan sendiri dan tidak hanya mengandalkan atexit.

### Dua uji mandiri

Pertama model C17 murni untuk translasi dan replacement FIFO/LRU. Ia memeriksa bounds seluruh akses, proteksi, page tidak resident dan Belady anomaly. Ini bukan MMU fisik.

<!-- c17-test: csp10-vm-model -->
```c
#include <assert.h>
#include <stdbool.h>
#include <stddef.h>
#include <stdint.h>
#include <stdlib.h>
typedef enum {OK,UNMAPPED,NOT_PRESENT,DENIED} Result;
typedef struct {bool valid,present,writable;size_t frame;} Pte;
static Result translate(const Pte *t,size_t n,size_t va,bool write,
                        size_t page,size_t *pa) {
    if(page==0)return UNMAPPED;
    size_t vpn=va/page,off=va%page;
    if(vpn>=n||!t[vpn].valid)return UNMAPPED;
    if(write&&!t[vpn].writable)return DENIED;
    if(!t[vpn].present)return NOT_PRESENT;
    if(t[vpn].frame>(SIZE_MAX-off)/page)return UNMAPPED;
    *pa=t[vpn].frame*page+off;return OK;
}
static unsigned faults(const unsigned *trace,size_t n,size_t cap,bool lru){
    unsigned frame[4]={0},stamp[4]={0},total=0;
    bool valid[4]={false};
    assert(cap>0&&cap<=4&&n<100);
    for(size_t i=0;i<n;++i){
        size_t pos=cap;
        for(size_t j=0;j<cap;++j)
            if(valid[j]&&frame[j]==trace[i]){pos=j;break;}
        if(pos<cap){if(lru)stamp[pos]=(unsigned)i;continue;}
        ++total;size_t victim=cap;
        for(size_t j=0;j<cap;++j)
            if(!valid[j]){victim=j;break;}
        if(victim==cap){
            victim=0;
            for(size_t j=1;j<cap;++j)
                if(stamp[j]<stamp[victim])victim=j;
        }
        valid[victim]=true;frame[victim]=trace[i];
        stamp[victim]=(unsigned)i;
    }
    return total;
}
int main(void){
    Pte t[4]={{true,true,true,3},{true,true,false,7},
              {true,false,true,0},{false,false,false,0}};
    size_t pa=0;
    assert(translate(t,4,15,true,16,&pa)==OK&&pa==63);
    assert(translate(t,4,19,false,16,&pa)==OK&&pa==115);
    assert(translate(t,4,19,true,16,&pa)==DENIED);
    assert(translate(t,4,32,false,16,&pa)==NOT_PRESENT);
    assert(translate(t,4,48,false,16,&pa)==UNMAPPED);
    assert(translate(t,4,64,false,16,&pa)==UNMAPPED);
    unsigned tr[]={1,2,3,4,1,2,5,1,2,3,4,5};
    size_t n=sizeof tr/sizeof tr[0];
    assert(faults(tr,n,3,false)==9);
    assert(faults(tr,n,4,false)==10);
    assert(faults(tr,n,4,true)<=faults(tr,n,3,true));
    return EXIT_SUCCESS;
}
```

Uji kedua memakai Linux/POSIX. Anonymous private mapping, child tunggal, signal lokal ke diri sendiri. Tidak membuka file eksternal atau mengirim sinyal ke proses lain. Handler hanya menetapkan flag sederhana.

<!-- posix-test: csp10-private-mapping-signal -->
```c
#define _DEFAULT_SOURCE
#define _POSIX_C_SOURCE 200809L
#include <assert.h>
#include <errno.h>
#include <signal.h>
#include <stdlib.h>
#include <sys/mman.h>
#include <sys/wait.h>
#include <unistd.h>
static volatile sig_atomic_t seen=0;
static void on_signal(int sig){if(sig==SIGUSR1)seen=1;}
int main(void){
    long sz=sysconf(_SC_PAGESIZE);
    if(sz<=0)return EXIT_FAILURE;
    size_t length=(size_t)sz;
    unsigned char *p=mmap(NULL,length,PROT_READ|PROT_WRITE,
                          MAP_PRIVATE|MAP_ANONYMOUS,-1,0);
    if(p==MAP_FAILED)return EXIT_FAILURE;
    p[0]=11;
    pid_t child=fork();
    if(child<0){munmap(p,length);return EXIT_FAILURE;}
    if(child==0){
        p[0]=22;
        int good=p[0]==22;
        if(munmap(p,length)!=0)_exit(2);
        _exit(good?0:1);
    }
    int st=0;pid_t r;
    do{r=waitpid(child,&st,0);}while(r<0&&errno==EINTR);
    if(r!=child||!WIFEXITED(st)||WEXITSTATUS(st)!=0||
       p[0]!=11){munmap(p,length);return EXIT_FAILURE;}
    if(munmap(p,length)!=0)return EXIT_FAILURE;
    struct sigaction sa={0},old;
    sa.sa_handler=on_signal;
    if(sigemptyset(&sa.sa_mask)!=0)return EXIT_FAILURE;
    if(sigaction(SIGUSR1,&sa,&old)!=0)return EXIT_FAILURE;
    sigset_t set,oldmask;
    if(sigemptyset(&set)!=0||sigaddset(&set,SIGUSR1)!=0)return EXIT_FAILURE;
    if(sigprocmask(SIG_UNBLOCK,&set,&oldmask)!=0)return EXIT_FAILURE;
    int ok=raise(SIGUSR1)==0 && seen==1;
    if(sigprocmask(SIG_SETMASK,&oldmask,NULL)!=0)return EXIT_FAILURE;
    if(sigaction(SIGUSR1,&old,NULL)!=0)return EXIT_FAILURE;
    return ok?EXIT_SUCCESS:EXIT_FAILURE;
}
```

Perbedaan nilai private parent dan child menunjukkan semantik mapping private; uji ini tidak membuktikan secara fisik bahwa kernel memilih strategi COW tertentu atau berapa jumlah page yang disalin. Linux dapat merealisasikan kontrak lewat strategi berbeda. Handler mengatur satu flag; tidak mengukur waktu delivery.

## Latihan berjenjang

**1.** Bedakan virtual memory dengan swap.

**2.** Mengapa dua proses dapat mempunyai alamat virtual 0x1000 yang sama?

**3.** Apakah seluruh address space teoritis pasti dipetakan?

**4.** Base1000,limit100. Alamat virtual99 akses 1 byte. PA?

**5.** Pada 4, akses2 byte virtual99. Sah?

**6.** Base3000,limit200, virtual80 akses4 byte. PA awal?

**7.** Jika page dapat dibaca tetapi tidak ditulis, apakah load sah dan store sah?

**8.** Mengapa MMU tidak otomatis mendeteksi semua UB pointer C?

**9.** Segmen base500,length60. Offset59 akses1. PA?

**10.** Pada 9, offset60. Sah?

**11.** Apa external fragmentation?

**12.** Page16 byte, VA67. VPN dan offset?

**13.** Pada 12, VPN memetakan PFN6. PA?

**14.** Page4 KiB, VA0x1ABC. VPN dan offset?

**15.** Pada 14, PFN4. PA?

**16.** Wilayah independen panjang4097 byte, page4096. Berapa page dan unused byte terakhir?

**17.** VA32 bit, page4 KiB, PTE4 byte. Berapa byte page table flat?

**18.** Apakah page table bertingkat harus mengalokasikan semua bagian untuk address space sparse?

**19.** Apa yang di-cache dalam TLB?

**20.** Apakah TLB hit selalu berarti izin write terpenuhi?

**21.** Apakah TLB miss pasti page fault?

**22.** Mengapa ASID atau invalidasi TLB diperlukan saat context berubah?

**23.** Page valid tetapi belum resident. Apa yang dapat terjadi ketika diakses?

**24.** Apakah demand page fault selalu membunuh proses?

**25.** File-backed page bersih dievict, apakah selalu harus ditulis ke swap?

**26.** Apa beda FIFO dan LRU replacement?

**27.** Dua frame, trace1,2,1,3,1. Miss FIFO?

**28.** Pada 27, miss LRU?

**29.** Apa maksud Belady anomaly?

**30.** Hit memory100 ns, fault rate0.001, tambahan fault2 ms. AMAT serial model?

**31.** Apa yang dimaksud thrashing?

**32.** Apa yang dikembalikan mmap Linux bila gagal?

**33.** Apa perbedaan MAP_PRIVATE dan MAP_SHARED?

**34.** Apakah free wajib mengembalikan satu page ke OS setiap kali dipanggil?

**35.** Bagaimana membebaskan mapping yang diperoleh mmap?

**36.** Jelaskan COW pada fork.

**37.** Apakah handler signal aman memanggil semua fungsi libc?

**38.** Apakah SIGKILL dan SIGSTOP dapat ditangkap?

**39.** Bedakan pending dan blocked signal.

**40.** Mengapa cleanup normal tak boleh menjadi satu-satunya strategi durabilitas?

## Kunci latihan

**1.** Virtual memory mencakup address translation, protection, mapping dan residency. Swap hanya salah satu backing storage.

**2.** Konteks pemetaan terpisah dapat memetakan VPN sama ke PFN berbeda.

**3.** Tidak, terdapat hole atau wilayah tidak diizinkan.

**4.** 1099.

**5.** Tidak, byte kedua melampaui limit.

**6.** 3080.

**7.** Load dapat sah sesuai syarat lain; store ditolak karena izin write tidak ada.

**8.** MMU memeriksa granularitas pemetaan/proteksi hardware, sedangkan bahasa juga mensyaratkan lifetime, objek, alignment dan batas pointer.

**9.** 559.

**10.** Tidak, offset legal 0..59.

**11.** Ruang kosong total mencukupi tetapi tidak tersedia blok kontigu besar yang diperlukan.

**12.** VPN4, offset3.

**13.** $6(16)+3=99$.

**14.** VPN1, offset0xABC.

**15.** 0x4ABC.

**16.** Dua page, 8192 byte total; 4095 byte pada page terakhir tidak diperlukan wilayah.

**17.** $2^{20}\cdot4=2^{22}$ byte=4 MiB.

**18.** Tidak, sebagian subtree dapat tidak dialokasikan bila tidak dipakai.

**19.** Translasi virtual page ke physical frame dan metadata proteksi/context.

**20.** Tidak, check izin write tetap diperlukan.

**21.** Tidak, page walk dapat berhasil menemukan mapping valid resident.

**22.** VPN sama bisa mewakili page fisik berbeda pada konteks berbeda; entry lama tidak boleh dipakai salah konteks.

**23.** Demand fault; kernel memuat atau membuat page resident bila akses sah.

**24.** Tidak, demand-zero/COW dapat dipulihkan.

**25.** Tidak, dapat dibuang dan dibaca ulang dari backing file jika syarat bersih/kontrak terpenuhi.

**26.** FIFO mengganti yang paling lama masuk; LRU yang paling lama digunakan.

**27.** Empat.

**28.** Tiga.

**29.** Pada sebagian trace/policy seperti FIFO, menambah frame justru dapat menambah fault.

**30.** $100+0.001(2000000)=2100$ ns.

**31.** Proporsi besar waktu habis untuk pergantian/page fault akibat working set tidak muat.

**32.** MAP_FAILED, bukan sekadar NULL.

**33.** Private write tidak diteruskan sebagai perubahan shared; shared mengizinkan perubahan terlihat oleh pemetaan peer sesuai kontrak.

**34.** Tidak, allocator dapat menyimpan buffer untuk reuse.

**35.** munmap dengan alamat/length yang sesuai, bukan free.

**36.** Share frame privat awal secara logis terlindungi; write memicu pembuatan salinan privat bila diperlukan; parent/child mempertahankan isi masing-masing.

**37.** Tidak, gunakan hanya operasi async-signal-safe yang sesuai; flag sig_atomic_t sederhana adalah pola umum.

**38.** Tidak.

**39.** Blocked berarti mask menunda delivery; pending berarti sinyal dihasilkan tetapi belum disampaikan.

**40.** Program dapat mati tanpa handler/flush normal. Durabilitas membutuhkan protokol yang benar dan semantik storage yang diperiksa.

## Evaluasi mandiri

**E1.** Base4096, limit256. Uji akses virtual252 ukuran4 dan virtual253 ukuran4. Jelaskan pemeriksaan aman sebelum penjumlahan.

**E2.** Page64 byte, VA197. VPN3 memetakan frame10 dan read-only. Cari PA untuk load dan hasil store.

**E3.** VA24 bit, page1 KiB, PTE8 byte. Berapa entry table flat dan ukuran byte?

**E4.** Jelaskan perbedaan TLB miss, fault page valid tapi nonresident, dan protection fault.

**E5.** Trace1,2,3,4,1,2,5,1,2,3,4,5, FIFO dengan 3 frame dan 4 frame. Lacak fault dan jelaskan anomali.

**E6.** Hit memory80 ns, fault probability0.0002, tambahan fault 5 ms. Cari model rata-rata.

**E7.** Jelaskan beda mmap anonymous private, mmap file shared, malloc, free dan munmap berdasarkan tipe resource serta pasangannya.

**E8.** Parent mempunyai private mapping isi byte7, fork child mengubah ke11 lalu exit, parent wait. Nilai parent yang sah? Apakah tes ini membuktikan jumlah frame fisik yang disalin?

**E9.** Buat model handler signal minimal yang memberi tahu main loop tanpa malloc/printf. Mengapa volatile sig_atomic_t bukan mekanisme sinkronisasi thread umum?

**E10.** Fungsi memperoleh buffer malloc, mapping mmap, lalu gagal membuat child. Jelaskan jalur cleanup yang mematuhi ownership; bedakan ketika proses mati oleh SIGKILL.

## Pembahasan evaluasi

**E1.** v252<L256, s4≤256−252=4; seluruh akses sah dari PA4348 hingga4351. v253 memiliki s4>3, tolak sebelum membentuk alamat akhir. Periksa base+offset dan batas fisik agar tidak overflow.

**E2.** VPN=floor(197/64)=3, offset5. PA=$10(64)+5=645$. Load sah jika izin baca ada; store ditolak karena read-only.

**E3.** Page size $2^{10}$, VPN14 bit, entry $2^{14}=16384$. Ukuran $16384(8)=131072$ byte=128 KiB.

**E4.** TLB miss hanya cache translasi tidak memiliki entry; page walk dapat sukses. Page logis sah tapi nonresident dapat dihadirkan melalui demand fault. Protection fault menunjukkan izin akses tidak cocok; penanganannya menurut OS/ISA, tidak otomatis menambahkan izin.

**E5.** FIFO tiga frame memiliki fault saat indeks akses dari1: 1,2,3,4,5,6,7,10,11 (sembilan). Empat frame: 1,2,3,4,7,8,9,10,11,12 (sepuluh). Lebih banyak frame meningkatkan fault pada trace/policy ini; Belady anomaly menunjukkan kapasitas saja tidak menjamin monotonic pada FIFO.

**E6.** 5 ms=5 juta ns. $80+0.0002(5000000)=1080$ ns pada model penalti serial tanpa overlap.

**E7.** Anonymous private mmap menyediakan mapping tanpa file backing eksplisit dan write pribadi. File shared mmap menghubungkan mapping ke objek file dengan semantics sharing. Malloc memberi objek allocator; free membebaskannya kembali ke allocator. Mmap dipasangkan dengan munmap, bukan free. Visibilitas shared dan persistensi file bukan hal yang sama.

**E8.** Parent tetap7 karena mapping private. Tidak; observasi membuktikan isolasi logis pada tes itu, bukan strategi COW fisik atau jumlah page disalin.

**E9.** Handler sederhana mengatur flag volatile sig_atomic_t menjadi1, lalu main loop memproses pekerjaan berat pada konteks aman. Handler tidak mengalokasikan atau mencetak. Tipe/qualifier ini mendukung komunikasi signal sederhana yang dimaksud, tidak menyediakan semua ordering dan atomic operations yang diperlukan thread bersamaan.

**E10.** Karena child gagal dibuat, tidak ada PID child sah untuk wait. Munmap hanya mapping yang sukses, free hanya buffer milik fungsi, reset status ownership jika perlu, dan kembalikan kegagalan. Jika mati SIGKILL, handler/cleanup user tidak dijamin berjalan; kernel melepaskan banyak resource proses tetapi durabilitas data/operasi luar perlu protokol tersendiri.

## Sumber

K34 OSTEP v1.10, actual [Ch13 Address Spaces](https://pages.cs.wisc.edu/~remzi/OSTEP/vm-intro.pdf) §§13.1–13.4, [Ch15 Address Translation](https://pages.cs.wisc.edu/~remzi/OSTEP/vm-mechanism.pdf), [Ch16 Segmentation](https://pages.cs.wisc.edu/~remzi/OSTEP/vm-segmentation.pdf), [Ch18 Paging](https://pages.cs.wisc.edu/~remzi/OSTEP/vm-paging.pdf), [Ch19 TLBs](https://pages.cs.wisc.edu/~remzi/OSTEP/vm-tlbs.pdf), [Ch21 Beyond Physical Memory: Mechanisms](https://pages.cs.wisc.edu/~remzi/OSTEP/vm-beyondphys.pdf), [Ch22 Policies](https://pages.cs.wisc.edu/~remzi/OSTEP/vm-beyondphys-policy.pdf), termasuk mapping, protection, demand fault, replacement dan Belady anomaly. Konfigurasi/latency di sini model, bukan ukuran hardware aktual.

Linux man-pages proyek aktual [mmap/munmap(2)](https://man7.org/linux/man-pages/man2/mmap.2.html), [sigaction(2)](https://man7.org/linux/man-pages/man2/sigaction.2.html), [sigprocmask(2)](https://man7.org/linux/man-pages/man2/sigprocmask.2.html), [fork(2)](https://man7.org/linux/man-pages/man2/fork.2.html), [wait(2)](https://man7.org/linux/man-pages/man2/waitpid.2.html). Model C17 murni terpisah dari tes POSIX/Linux. Kode asli hanya mapping anonymous private lokal, child tunggal, sinyal pada diri sendiri dan resource cleanup. Compiler/run di CI merupakan gerbang terpisah dari bukti konseptual; tidak mengklaim eksekusi hardware atau mengukur COW.
