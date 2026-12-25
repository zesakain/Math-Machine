# Bab 9.1 A — Algoritma pencarian, pengurutan dan array dinamis

## CSP09.01 — Algorithm, invariant dan complexity by operation

Di bab ini kita tidak berhenti pada program yang menghasilkan jawaban benar pada sebuah input. Kita ingin memastikan program benar untuk seluruh input yang sah, memahami biaya operasinya dan menanganinya secara aman dalam C17.

Istilah **algoritma** berasal dari bentuk Latin nama al-Khwārizmī. Algoritma adalah prosedur berlangkah terbatas untuk menyelesaikan masalah yang terdefinisi. Misalnya mencari posisi pertama suatu integer dalam array. Masalah menentukan input, output dan syarat yang harus dipenuhi; algoritma menentukan cara.

**Invariant** berasal dari Latin *invarians*, tidak berubah. Invariant loop adalah proposisi yang benar sebelum setiap iterasi, walaupun variabel loop berubah. Misalnya pada pencarian linear sebelum posisi i, semua posisi kurang dari i sudah diperiksa dan tidak memuat target.

Bukti loop terdiri dari tiga langkah:

1. Inisialisasi: invariant benar sebelum iterasi pertama.
2. Pemeliharaan: satu iterasi yang legal mempertahankannya.
3. Terminasi: ketika loop berhenti, invariant dan kondisi keluar menghasilkan postcondition.

Terminasi perlu alasan sendiri. Sebagai contoh, banyak elemen yang belum diperiksa adalah integer nonnegatif yang turun setiap iterasi.

**Complexity** mengukur pertumbuhan biaya terhadap ukuran input di bawah model operasi. Pada word-RAM yang dibahas di PCO, membaca array satu elemen berlebar word dan membandingkan dua word dihitung sebagai satuan abstrak. Operasi terhadap integer arbitrer sangat besar atau perpindahan memori nyata tidak otomatis memiliki biaya sama.

Untuk loop yang membandingkan semua n elemen, biaya worst-case $\Theta(n)$; untuk dua loop bersarang yang masing-masing n, biaya $\Theta(n^2)$ jika operasinya konstan. Big-O adalah batas atas; $\Theta$ adalah batas atas dan bawah seorde. "Worst-case O(n)" tidak menyatakan bahwa setiap input memerlukan n langkah.

Pada program nyata biaya dapat berubah karena cache, compiler, allocator dan data, sebagaimana domain arsitektur sebelumnya. Penghitungan operasi bukan benchmark.

**ADT** (abstract data type) adalah kontrak operasi, bukan struktur penyimpanan tertentu. Sebuah sequence dapat diimplementasikan sebagai array atau linked list. Pertanyaan yang benar bukan "struktur mana tercepat?", tetapi "untuk operasi mana dan pola input apa?".

## CSP09.02 — Linear/binary search dan ordered range

Linear search untuk menemukan indeks pertama target k:

```text
untuk i dari 0 sampai n−1:
    jika A[i] = k: kembalikan i
kembalikan n
```

Kembalikan n sebagai sentinel karena indeks legal hanya 0..n−1. Pada array kosong n=0, tidak pernah ada akses elemen. Invariant: semua indeks sebelum i tidak mengandung k. Jika ditemukan, i pertama yang sesuai; jika tidak, seluruh array telah diperiksa. Worst-case n perbandingan, best-case satu pada array tidak kosong.

Binary search memerlukan array **terurut** nonmenurun. Kita terlebih dahulu mempelajari lower bound, yakni indeks pertama dengan nilai ≥k (atau n jika semua lebih kecil). Gunakan interval setengah terbuka [lo,hi), mula-mula [0,n). Invariant:

- Untuk semua `i<lo`, `A[i]<k`.
- Untuk semua i≥hi, A[i]≥k.
- $0\leq lo\leq hi\leq n$.

Saat lo<hi, pilih midpoint $m=lo+\lfloor(hi-lo)/2\rfloor$. Jika A[m]<k, geser lo=m+1. Jika tidak, geser hi=m. Karena terurut, invariant tetap benar. Panjang interval turun, sehingga berhenti ketika lo=hi; posisi itu lower bound.

Di C, ekspresi midpoint lo+(hi−lo)/2 aman dari overflow penjumlahan lo+hi jika invariant terpenuhi menggunakan size_t. Hindari mid−1 pada size_t ketika mid=0.

Upper bound adalah indeks pertama dengan nilai >k, dengan kondisi pemindahan lo memakai A[m]≤k. Semua kemunculan k berada pada [lower,upper). Contoh A=[1,3,3,3,6], lower(3)=1 dan upper(3)=4; ada tiga kecocokan. Lower(4)=upper(4)=4; tidak ada kecocokan.

Binary search memerlukan $\Theta(\log(n+1))$ perbandingan worst-case dalam model half-open, jarak indeks berkurang sekitar setengah. Untuk array tidak terurut, prosedur tidak memenuhi kontrak. Jika hanya satu query pada data awal tak terurut, linear search dapat lebih cocok daripada mengurutkan dahulu. Untuk banyak query pada data tetap, pengurutan awal dapat menghemat waktu.

C17 juga memiliki bsearch dari stdlib.h. Jika ada beberapa elemen ekuivalen, fungsi tidak menjamin elemen pertama; jangan menjadikannya lower_bound tanpa kontrak tambahan.

## CSP09.03 — Selection, insertion dan merge sort

Output pengurutan harus memenuhi dua sifat: nonmenurun dan merupakan permutasi input (termasuk jumlah duplikasi). Sekadar menguji bahwa semuanya terurut tidak membuktikan permutasi jika program bisa kehilangan elemen.

**Selection sort** memilih minimum dari suffix [i,n), lalu menukarnya ke posisi i. Invariant: prefix [0,i) berisi i nilai terkecil dalam urutan benar. Ada $\sum_{i=0}^{n-1}(n-i-1)=n(n-1)/2$ perbandingan, terlepas dari urutan input. Versi iteratif biasa memakai ruang tambahan konstan; pertukaran jauh dapat mengubah urutan record berkunci sama, sehingga tidak stabil secara umum.

**Insertion sort** mempertahankan prefix terurut dan menyisipkan nilai berikutnya ke tempat benar dengan menggeser elemen yang lebih besar. Jika hanya menggunakan perbandingan ketat > ketika menggeser, urutan record setara tetap dipertahankan. Ini **stabilitas**: untuk dua record dengan key sama, urutan relatif awal tidak berubah.

Contoh [5,2,4,2]. Setelah menyisipkan 2: [2,5,4,2]. Berikutnya [2,4,5,2]. Terakhir [2,2,4,5]. Banyak shift sama dengan jumlah inversi awal (pasangan indeks `i<j` dengan `A[i]>A[j]`) pada implementasi shift standar. Best-case $\Theta(n)$ untuk terurut; worst-case $\Theta(n^2)$ terbalik. Ruang tambahan konstan.

**Merge sort** membagi array menjadi dua bagian, mengurutkan masing-masing, lalu merge. Merge membandingkan dua elemen depan yang belum dipakai, menyalin yang lebih kecil ke buffer, lalu memajukan indeksnya. Invariant: prefix buffer berisi semua elemen terkecil yang sudah diambil, dalam urutan benar; elemen belum dipakai tetap terurut dalam masing-masing bagian.

Jika key setara, ambil dari bagian kiri agar stabil. Satu merge berbiaya linear terhadap panjang total. Rekurensi

```math
T(n)=T(\lfloor n/2\rfloor)+T(\lceil n/2\rceil)+\Theta(n)
```

memberikan $\Theta(n\log n)$ karena total kerja per level linear dan kedalaman logaritmik. Implementasi klasik memiliki buffer tambahan n elemen dan stack rekursi O(log n), bukan ruang tambahan konstan.

C17 qsort memiliki kontrak pengurutan, tidak menjamin algoritma quicksort, stabilitas atau kompleksitas tertentu. Comparator int harus mengembalikan tanda negatif, nol atau positif sesuai urutan konsisten. Jangan mengembalikan x-y untuk integer sembarang karena signed overflow dapat terjadi; gunakan ekspresi (x>y)-(x<y).

## CSP09.04 — Quicksort partition dan worst-case

Quicksort membagi array di sekitar pivot, mengurutkan bagian-bagian, lalu gabungan sudah terurut. Kata partition berasal dari Latin *partitio*, pembagian.

Untuk menangani duplikasi, kita gunakan three-way partition. Pilih pivot p dari salah satu elemen, simpan nilainya sebelum swap. Gunakan indeks lt,i,gt dan invariant:

- [lo,lt) berisi nilai `<p`.
- [lt,i) berisi nilai =p.
- [i,gt) belum diproses.
- [gt,hi) berisi nilai >p.

Jika A[i]<p, tukar A[i] dengan A[lt], majukan lt,i. Jika A[i]>p, turunkan gt, tukar A[i] dengan A[gt], jangan majukan i karena nilai yang datang belum diperiksa. Jika sama, naikkan i. Interval belum diperiksa menyusut satu, sehingga berhenti. Lalu urutkan [lo,lt) dan [gt,hi), tanpa mengurutkan ulang blok setara.

Contoh A=[4,1,4,6,2], pivot4. Hasil partition boleh [1,2,4,4,6] atau permutasi lain dengan kelompok benar. Jika seluruh elemen sama, partition selesai linear dan kedua rekursi kosong.

Dengan pivot minimum/maksimum terus-menerus pada n elemen berbeda, satu submasalah berukuran n−1 dan lainnya kosong. Maka $T(n)=T(n-1)+\Theta(n)=\Theta(n^2)$. Jika pembagian seimbang, $\Theta(n\log n)$. Pivot acak uniform independen tiap rekursi memberi expected $\Theta(n\log n)$ untuk input berbeda pada model biasa; worst-case tetap kuadrat. Ekspektasi atas pilihan pivot bukan jaminan setiap eksekusi.

Quicksort in-place biasa tidak stabil karena pertukaran jauh. Stack rekursi dapat tumbuh linear pada pembagian buruk; memilih rekursi pada bagian lebih kecil dan mengulang bagian lebih besar dapat membatasi stack logaritmik, tetapi tidak menghilangkan worst-case waktu kuadrat. Contoh kode berikut hanya untuk input terbatas; ia bukan quicksort produksi dengan bounded stack.

## CSP09.05 — Dynamic array, amortized growth dan allocation

Dynamic array adalah sequence dengan buffer berkapasitas lebih besar atau sama dengan panjang logis. Invariant:

```math
0\leq \text{len}\leq\text{cap}.
```

Jika len<cap, append menulis satu elemen, menaikkan len. Jika penuh, tumbuhkan kapasitas, salin/pertahankan elemen lama dan baru menulis. Pertumbuhan geometrik, misalnya penggandaan 1,2,4,8,..., memberi biaya amortisasi konstan untuk append.

**Amortisasi** mengalokasikan biaya operasi mahal ke rangkaian operasi, bukan rata-rata probabilistik. Dengan kapasitas awal satu, sebelum N append, total elemen lama yang perlu disalin dalam realokasi yang memindah semua elemen paling banyak 1+2+4+...<2N. Ditambah N penulisan baru, total O(N). Satu append tetap bisa O(N) jika tepat terjadi growth; jangan mengklaim batas latency setiap append konstan.

Dalam C, gunakan size_t untuk hitungan. Sebelum mengalikan kapasitas dengan sizeof elemen, cek terhadap SIZE_MAX/sizeof elemen. Sebelum menggandakan, cek cap terhadap SIZE_MAX/2. Jangan meminta realloc dengan ukuran nol sebagai pengganti free; kontraknya berbeda lintas versi C.

Jika realloc buffer nonnol gagal, pointer lama dan datanya tetap sah. Simpan hasil realloc dalam pointer sementara, baru commit pointer/cap jika berhasil. Jika sukses, pointer/alias lama ke storage tidak boleh dipakai lagi, meskipun alamat tampak sama. Elemen di luar len yang belum ditulis tidak boleh dibaca sebagai data terinisialisasi.

Pop di belakang dapat O(1) jika tidak langsung menyusutkan buffer. Untuk mengurangi ruang, shrink saat len jauh lebih kecil dari cap (misalnya len≤cap/4, kemudian cap dibagi dua), bukan saat baru ada satu ruang kosong. Ambang terpisah mencegah append-pop bergantian selalu memicu realokasi.

### Program verifikasi C17

Program mandiri berikut menguji batas pencarian, tiga jenis pengurutan serta quicksort, konservasi multiset melalui pembanding referensi, dan append dynamic array. Comparator referensi menghindari pengurangan signed. Kode tidak mengakses jaringan atau file eksternal.

<!-- c17-test: csp09-search-sort-vector -->
```c
#include <assert.h>
#include <stdbool.h>
#include <stddef.h>
#include <stdint.h>
#include <stdlib.h>
#include <string.h>
#include <limits.h>

static size_t linear_first(const int *a,size_t n,int k) {
    for(size_t i=0;i<n;++i) if(a[i]==k) return i;
    return n;
}
static size_t bound(const int *a,size_t n,int k,bool upper) {
    size_t lo=0,hi=n;
    while(lo<hi) {
        size_t m=lo+(hi-lo)/2;
        if(a[m]<k || (upper && a[m]==k)) lo=m+1;
        else hi=m;
    }
    return lo;
}
static void swap(int *a,int *b){int t=*a;*a=*b;*b=t;}
static void select_sort(int *a,size_t n) {
    for(size_t i=0;i<n;++i) {
        size_t m=i;
        for(size_t j=i+1;j<n;++j) if(a[j]<a[m]) m=j;
        swap(&a[i],&a[m]);
    }
}
static void insertion(int *a,size_t n) {
    for(size_t i=1;i<n;++i) {
        int key=a[i];size_t j=i;
        while(j>0 && a[j-1]>key) {a[j]=a[j-1];--j;}
        a[j]=key;
    }
}
static void merge(int *a,int *work,size_t lo,size_t hi) {
    if(hi-lo<2) return;
    size_t mid=lo+(hi-lo)/2;
    merge(a,work,lo,mid);merge(a,work,mid,hi);
    size_t i=lo,j=mid,k=lo;
    while(i<mid && j<hi)
        work[k++]=a[i]<=a[j]?a[i++]:a[j++];
    while(i<mid) work[k++]=a[i++];
    while(j<hi) work[k++]=a[j++];
    for(k=lo;k<hi;++k) a[k]=work[k];
}
static void quick(int *a,size_t lo,size_t hi) {
    if(hi-lo<2) return;
    int pivot=a[lo+(hi-lo)/2];
    size_t lt=lo,i=lo,gt=hi;
    while(i<gt) {
        if(a[i]<pivot) {swap(&a[lt],&a[i]);++lt;++i;}
        else if(a[i]>pivot) {--gt;swap(&a[i],&a[gt]);}
        else ++i;
    }
    quick(a,lo,lt);quick(a,gt,hi);
}
static int cmp(const void *p,const void *q) {
    int a=*(const int *)p,b=*(const int *)q;
    return (a>b)-(a<b);
}
typedef struct {int *data;size_t len,cap;} Vec;
static bool push(Vec *v,int x) {
    if(v->len==v->cap) {
        if(v->cap>SIZE_MAX/2) return false;
        size_t c=v->cap?v->cap*2:1;
        if(c>SIZE_MAX/sizeof *v->data) return false;
        int *p=realloc(v->data,c*sizeof *v->data);
        if(!p) return false;
        v->data=p;v->cap=c;
    }
    v->data[v->len++]=x;
    return true;
}
int main(void) {
    int a[]={1,3,3,3,6};
    assert(linear_first(a,5,3)==1);
    assert(linear_first(NULL,0,3)==0);
    assert(bound(a,5,3,false)==1);
    assert(bound(a,5,3,true)==4);
    assert(bound(a,5,4,false)==4);
    assert(bound(a,5,9,false)==5);
    assert(bound(NULL,0,42,true)==0);
    for(unsigned code=0;code<243;++code) {
        int x[5],ref[5],w[5];
        unsigned z=code;
        for(size_t i=0;i<5;++i){x[i]=(int)(z%3)-1;z/=3;}
        memcpy(ref,x,sizeof ref);qsort(ref,5,sizeof(int),cmp);
        int s[5],t[5],u[5],v[5];
        memcpy(s,x,sizeof s);memcpy(t,x,sizeof t);
        memcpy(u,x,sizeof u);memcpy(v,x,sizeof v);
        select_sort(s,5);insertion(t,5);merge(u,w,0,5);quick(v,0,5);
        for(size_t i=0;i<5;++i)
            assert(s[i]==ref[i] && t[i]==ref[i] &&
                   u[i]==ref[i] && v[i]==ref[i]);
    }
    int edge[]={INT_MAX,0,INT_MIN,INT_MAX};
    quick(edge,0,4);
    assert(edge[0]==INT_MIN && edge[3]==INT_MAX);
    select_sort(NULL,0);insertion(NULL,0);
    merge(NULL,NULL,0,0);quick(NULL,0,0);
    Vec v={NULL,0,0};
    for(int i=0;i<100;++i) if(!push(&v,i)){free(v.data);return EXIT_FAILURE;}
    assert(v.len==100 && v.cap>=100);
    for(size_t i=0;i<v.len;++i) assert(v.data[i]==(int)i);
    free(v.data);
    return EXIT_SUCCESS;
}
```

Input kosong menerima pointer NULL hanya untuk fungsi buatan kita yang tidak mengakses elemen. Jangan menganggap aturan itu otomatis berlaku untuk setiap fungsi pustaka C. Program ini menguji semua 243 urutan panjang lima dengan elemen −1,0,1, sehingga duplikasi dan urutan terbalik tercakup; menguji ekstrem integer dan pertumbuhan buffer. Alasan invariant dan kompleksitas tetap diperlukan melampaui enumerasi terbatas.

## Latihan berjenjang

**1.** Bedakan spesifikasi masalah dan algoritma.

**2.** Apa invariant pencarian linear pertama?

**3.** Apa kondisi terminasi pencarian linear?

**4.** Loop memeriksa setiap elemen n satu kali. Worst-case kompleksitas?

**5.** Dua loop bersarang masing-masing n, kerja tetap di dalam. Kompleksitas?

**6.** Apakah Big-O(n²) selalu berarti tepat n² operasi?

**7.** Contoh struktur berbeda dengan ADT sequence sama?

**8.** Linear first untuk [4,2,4], target4. Hasil?

**9.** Untuk array sama, target9. Hasil sentinel?

**10.** Linear first array kosong. Indeks keluaran?

**11.** A=[1,2,2,5], lower(2) dan upper(2)?

**12.** Pada 11, lower(3) dan upper(3)?

**13.** Pada 11, lower(0) dan upper(9)?

**14.** Mengapa binary search perlu array terurut?

**15.** lo=6,hi=13. Midpoint dengan formula aman?

**16.** Apakah bsearch C17 menjamin kecocokan pertama?

**17.** Selection sort n=6, jumlah perbandingan?

**18.** Selection sort [3,1,2] setelah iterasi pertama?

**19.** Apakah selection swap biasa stabil?

**20.** Insertion sort [4,1,3] setelah menyisipkan 1 dan 3?

**21.** Berapa inversi [3,2,1]?

**22.** Pada 21, berapa shift insertion?

**23.** Worst dan best-case insertion sort?

**24.** Merge [1,4,7] dan [2,4,8] dengan tie kiri dahulu. Hasil?

**25.** Mengapa merge tie kiri menjaga stabilitas?

**26.** Kompleksitas waktu merge sort biasa?

**27.** Ruang buffer merge sort klasik?

**28.** Apa dua syarat keluaran pengurutan benar?

**29.** Apakah qsort wajib memakai quicksort?

**30.** Mengapa comparator x-y berbahaya?

**31.** Three-way partition pivot4 pada [4,2,6,4,1]. Sebutkan kelompok.

**32.** Mengapa indeks i tidak naik ketika menukar elemen >pivot ke suffix belum diproses?

**33.** Jika semua elemen sama, apakah three-way partition harus rekursi pada blok sama?

**34.** Worst-case quicksort pivot min tiap langkah?

**35.** Expected O(n log n) pivot acak berarti setiap eksekusi pasti log-linear?

**36.** Vector len=3,cap=4, append sekali. Len/cap akhir?

**37.** Pada 36 setelah append kedua dengan doubling. Len/cap?

**38.** Growth 1,2,4,8, hingga cap8. Berapa total elemen lama yang tersalin pada growth sebelum cap8?

**39.** Jika realloc gagal, apa akibat pada pointer lama dan data?

**40.** Mengapa alias lama tidak boleh dipakai setelah realloc sukses?

## Kunci latihan

**1.** Spesifikasi menentukan hasil benar dan domain; algoritma menentukan langkah yang menghasilkan hasil itu.

**2.** Sebelum indeks i, semua indeks lebih kecil telah diperiksa dan tidak cocok.

**3.** Ketika ditemukan atau i mencapai n; jumlah elemen tersisa terus turun.

**4.** Θ(n).

**5.** Θ(n²).

**6.** Tidak, batas atas asimtotik, bukan jumlah operasi eksak.

**7.** Array dinamis dan linked list.

**8.** 0.

**9.** 3.

**10.** 0=n.

**11.** 1 dan3.

**12.** Keduanya3.

**13.** 0 dan4.

**14.** Perbandingan midpoint mengizinkan membuang setengah hanya jika urutannya dijamin.

**15.** $6+\lfloor(13-6)/2\rfloor=9$.

**16.** Tidak; kecocokan mana dari duplikat tidak ditentukan.

**17.** $6(5)/2=15$.

**18.** [1,3,2].

**19.** Tidak secara umum; swap jauh dapat membalik record key sama.

**20.** [1,4,3], kemudian [1,3,4].

**21.** 3.

**22.** 3.

**23.** Worst Θ(n²), best Θ(n).

**24.** [1,2,4,4,7,8].

**25.** Record setara di kiri semula mendahului record setara kanan dan dikeluarkan lebih dulu.

**26.** Θ(n log n).

**27.** O(n) buffer, ditambah O(log n) stack rekursi standar.

**28.** Terurut dan permutasi (multiset terpelihara).

**29.** Tidak; nama fungsi bukan kontrak algoritma.

**30.** Pengurangan signed dapat overflow. Gunakan perbandingan tanda tanpa pengurangan besar.

**31.** Kecil {2,1}; sama {4,4}; besar {6}. Urutan dalam kelompok tidak harus tetap.

**32.** Nilai yang baru datang dari suffix belum diperiksa; harus tetap di posisi i sampai diproses.

**33.** Tidak, kedua kelompok kecil/besar kosong.

**34.** Θ(n²).

**35.** Tidak, ekspektasi atas pilihan acak; realisasi buruk tetap mungkin.

**36.** len4,cap4.

**37.** len5,cap8.

**38.** $1+2+4=7$.

**39.** Untuk ukuran permintaan positif, pointer lama masih sah dan data dipertahankan; jangan menimpanya dengan NULL.

**40.** Objek lama berakhir masa hidup pada keberhasilan realloc; pointer storage baru harus dipakai, walaupun alamat numerik tampak sama.

## Evaluasi mandiri

**E1.** Untuk pencarian pertama k dalam array, beri invariant, postcondition jika ditemukan dan tidak ditemukan, serta alasan terminasi.

**E2.** A=[0,2,2,2,7,8], lacak interval lower(2), lalu hitung upper(2).

**E3.** Data unsorted panjang n, dilakukan q query equality; bandingkan biaya model pencarian linear seluruhnya vs sort merge di awal kemudian binary search.

**E4.** Selection sort [5,1,4,2] lacak setiap iterasi dan hitung perbandingan.

**E5.** Insertion sort [5,1,4,2] hitung jumlah shift melalui inversi.

**E6.** Mengapa merge sort membutuhkan permutasi dan stabilitas sebagai properti berbeda? Beri contoh.

**E7.** Jelaskan invariant dan penurunan interval yang belum diproses pada three-way partition.

**E8.** Quicksort dengan pivot maksimum setiap langkah pada n=5 key berbeda. Tulis ukuran submasalah, jumlah perbandingan terhadap pivot jika partition membandingkan tiap elemen lain sekali, dan orde umum.

**E9.** Vector mulai cap1, tambahkan sembilan elemen. Berapa cap akhir, total elemen lama yang dipindahkan saat growth, dan mengapa amortized O(1)?

**E10.** Susun kontrak push saat allocation failure, overflow ukuran, dan success. Jelaskan tes yang dapat membedakan kehilangan data vs urutan benar.

## Pembahasan evaluasi

**E1.** Invariant: sebelum indeks i, semua posisi lebih kecil tidak cocok. Jika A[i]=k, i adalah indeks pertama. Ketika i=n, seluruh array telah diperiksa tanpa cocok; kembalikan n. Tiap iterasi tanpa return mengurangi n−i, yang nonnegatif.

**E2.** Awal [0,6), mid3 nilai2, hi3. [0,3), mid1 nilai2, hi1. [0,1), mid0 nilai0, lo1. Berhenti lower=1. Upper menggunakan kondisi ≤k: [0,6) mid3→lo4; [4,6) mid5 nilai8→hi5; [4,5) mid4 nilai7→hi4; selesai4. Tiga kecocokan.

**E3.** Linear biaya worst O(qn). Merge awal O(n log n), kemudian O(q log n), dengan biaya buffer tambahan. Untuk q kecil, sort awal bisa lebih mahal; jika urutan input harus dipertahankan perlu representasi tambahan.

**E4.** [1,5,4,2] lalu [1,2,4,5] dan tetap [1,2,4,5]. Perbandingan $3+2+1=6$.

**E5.** 5 menginversi 1,4,2; 4 menginversi 2. Total 4 shift. Trace [1,5,4,2]→[1,4,5,2]→[1,2,4,5].

**E6.** Permutasi menjaga semua record dan duplikat. Stabilitas memastikan urutan relatif record dengan key sama. [2a,2b,1]→[1,2b,2a] permutasi terurut, tetapi tidak stabil.

**E7.** Prefix <p, zona sama p, interval belum diproses, suffix >p. Setiap langkah memperpanjang kawasan yang diklasifikasi satu elemen dan mengurangi gt−i satu. Pertukaran menjaga multiset; setelah i=gt seluruh elemen diklasifikasi. Rekursi hanya untuk kelompok ketat kecil/besar.

**E8.** Ukuran sisi nonkosong 4,3,2,1,0. Perbandingan 4+3+2+1=10. Secara umum n(n−1)/2, Θ(n²). Ini model partition yang menghitung sekali tiap elemen selain pivot, tidak menyatakan kode three-way melakukan jumlah comparator yang sama.

**E9.** Growth 1→2→4→8→16. Total elemen lama $1+2+4+8=15$, cap16. Secara umum deret geometrik pemindahan <2N, ditambah N penulisan, total O(N), amortized O(1) per append.

**E10.** Pada overflow atau gagal alokasi, len,cap,pointer dan seluruh data lama tidak berubah. Pada sukses, len bertambah satu, data lama tetap berurutan, elemen baru di akhir, cap≥len. Uji pertumbuhan melintasi kapasitas, seluruh prefix dan elemen akhir; uji failure injection terpisah bila ingin menjamin jalur allocator gagal. Cek hanya bahwa hasil terurut tidak memverifikasi semua elemen lama dipertahankan.

## Sumber

K37 MIT 6.006 Spring 2020, actual [L1 pp1–4](https://www.ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/477c78e0af2df61fa205bcc6cb613ceb_MIT6_006S20_lec1.pdf), [L2 pp1–4](https://www.ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/79a07dc1cb47d76dae2ffedc701e3d2b_MIT6_006S20_lec2.pdf), [L3 pp1–5](https://www.ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/6d1ae5278d02bbecb5c4428928b24194_MIT6_006S20_lec3.pdf), untuk spesifikasi, Word-RAM, ADT, growth amortized dan sorting. Tambahan [MIT 6.046J Spring 2015 L6 pp3–6](https://ocw.mit.edu/courses/6-046j-design-and-analysis-of-algorithms-spring-2015/cb55cb123a557eed0738a1187a452c24_MIT6_046JS15_lec06.pdf) untuk partition tiga kelompok dan analisis pivot. Tidak mengklaim membaca CLRS lengkap.

K23 [WG14 N3096 working draft April 2023](https://www.open-std.org/jtc1/sc22/wg14/www/docs/n3096.pdf) §§7.24.3.6–7 dan 7.24.5.1–2, malloc/realloc dan bsearch/qsort. Ini draft C23, bukan teks normatif final C17; kode menggunakan subset C17 dan menghindari realloc ukuran nol yang berbeda lintas versi. Program, bukti loop, latihan dan kunci original. Pengujian compiler pada CI menjadi gerbang terpisah dari pembuktian dan rancangan test.
