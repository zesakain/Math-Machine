# Bab 9.1 B — Struktur data dan algoritma graf

## CSP09.06 — Linked list, stack dan queue

**Linked list** menyimpan node dengan data dan pointer ke node berikutnya. Node tidak harus bersebelahan di memori. Sebuah singly linked list mempunyai head yang menunjuk node pertama atau NULL bila kosong.

Sisipkan node baru di depan: alokasikan node, isi data, set new.next=head lama, lalu ubah head. Biaya operasi link O(1), dengan asumsi biaya allocator dipisahkan. Jika alokasi gagal, head dan struktur lama harus tidak berubah.

Hapus node depan: simpan nilai, simpan pointer ke node berikutnya, pindahkan head, kemudian free node lama. Jangan membaca next setelah free. Pada list kosong, pop harus mengembalikan status gagal tanpa dereference NULL.

Akses ke indeks i memerlukan traversal dari head, O(i+1); tidak ada random access seperti array. Sisip/hapus setelah node yang sudah diketahui dapat O(1), tetapi mencari node itu sendiri bisa O(n). Jika list menyimpan tail, append dapat O(1); deleting tail pada singly linked list masih dapat membutuhkan predecessor. Doubly linked list menambah pointer prev, mengurangi biaya unlink node yang sudah diketahui tetapi memerlukan invariant dua arah.

**Stack** adalah ADT LIFO (last in first out): push, pop dan peek pada satu ujung. **Queue** adalah ADT FIFO (first in first out): enqueue di belakang, dequeue di depan. Keduanya dapat diimplementasikan dengan list atau array.

Queue array melingkar menggunakan buffer cap, head dan len. Posisi tail logis $(head+len)\bmod cap$ bila cap positif. Dalam C perlu mencegah overflow pada penjumlahan sebelum modulo untuk ukuran ekstrem; dapat memecah operasi berdasarkan sisa ruang atau menggunakan invariant batas yang memastikan penjumlahan representabel. Saat kosong len=0; saat penuh len=cap. Head==tail saja tidak dapat membedakan keduanya tanpa metadata tambahan.

Invariant linked queue: kosong jika dan hanya jika head dan tail NULL; tail.next NULL; traversal dari head mencapai tail. Saat dequeue satu-satunya node, set head dan tail NULL. Jika lupa tail, append berikutnya dapat dereference pointer yang sudah dibebaskan.

## CSP09.07 — Hash table, collision dan load factor

Hash table memetakan key ke indeks bucket memakai fungsi hash. **Collision** terjadi jika key berbeda memiliki indeks sama. Bila domain key lebih besar dari banyak bucket, pigeonhole menjamin collision mungkin.

Dalam **separate chaining**, setiap bucket merupakan kumpulan node. Lookup menghitung indeks, lalu membandingkan key aktual sepanjang chain. Kesamaan hash tidak berarti key sama. **Load factor** $\alpha=n/m$ adalah banyak key dibandingkan jumlah bucket.

Jika setiap pasangan key berbeda bertabrakan dengan probabilitas paling banyak 1/m di bawah pemilihan hash acak universal, ekspektasi banyak key lain yang bertabrakan dengan key tetap paling banyak $(n-1)/m$ melalui linearitas indikator. Panjang chain yang diharapkan paling banyak $1+(n-1)/m$. Dengan load factor dibatasi konstan, lookup expected O(1) pada model pembandingan key konstan. Worst-case tetap O(n), misalnya semua key masuk bucket sama.

Pada **open addressing**, seluruh key disimpan dalam slot table. Linear probing memeriksa slot h(k), (h(k)+1) mod m, dan seterusnya. Untuk terminasi, batasi paling banyak m probe, bahkan ketika table penuh. Bila ditemukan slot yang belum pernah dipakai, pencarian boleh berhenti karena key tidak berada lebih jauh dalam probe chain yang sah.

Penghapusan membutuhkan tombstone, yaitu penanda slot pernah ditempati tetapi dihapus. Jika langsung dijadikan never-used, pencarian key yang dulu mengalami collision dapat berhenti prematur. Lookup melewati tombstone; insert dapat mengingat tombstone pertama tetapi harus meneruskan pengecekan duplikat sampai ditemukan key sama, slot never-used, atau satu putaran selesai.

Open addressing membatasi live key di bawah kapasitas dan performanya memburuk jika α atau tombstone mendekati penuh. Rehash membuat table baru, menginsert ulang key aktif berdasarkan kapasitas baru; tidak cukup menyalin bucket mentah. Jika rehash gagal alokasi, table lama harus tetap benar.

Untuk signed integer k, operator remainder C dapat negatif. Gunakan desain hash yang menyatakan bagaimana bilangan negative dipetakan (misalnya konversi unsigned yang terdefinisi lalu modulo m); jangan menggunakan hasil remainder negatif sebagai indeks. Modulo m memerlukan m>0.

## CSP09.08 — Binary search tree, heap dan priority queue

**Tree** berakar memuat node dengan hubungan induk dan anak tanpa siklus. Pada binary tree, setiap node mempunyai maksimal dua anak. **Binary search tree** (BST) tambahan invariant: semua key subtree kiri lebih kecil dari node, dan semua key subtree kanan lebih besar, untuk model key unik.

Pencarian membandingkan target dengan node; turun kiri atau kanan sesuai urutan. Waktu O(h+1) untuk tinggi h dihitung dalam edge. Traversal inorder (kiri, node, kanan) memberi urutan key naik melalui induksi atas subtree.

Insert mencari posisi NULL yang tepat, alokasikan node sebelum mengubah link. Delete memiliki tiga kasus: daun, satu anak, atau dua anak. Jika dua anak, ambil successor (minimum subtree kanan), salin atau pindahkan key/payload sesuai kontrak, lalu hapus node successor yang memiliki paling banyak satu anak. Jika pointer terhadap identitas node diberikan ke luar struktur, menukar key bukan otomatis sah; kontrak identitas harus dipertimbangkan.

BST tanpa balancing dapat merosot menjadi rantai bila key dimasukkan terurut. O(h)=O(n), bukan selalu O(log n). AVL tree menjaga perbedaan tinggi anak maksimal satu melalui rotasi sambil mempertahankan inorder. Detail kode balancing bukan prasyarat contoh BST sederhana di sini, namun jaminan kompleksitas membutuhkan invariant tambahan.

**Priority queue** melayani elemen menurut prioritas, bukan FIFO. Heap biner adalah implementasi efisien. Min-heap menjaga $A[parent]\leq A[child]$ dalam pohon lengkap. Susun pohon dalam array zero-based:

```math
\text{parent}(i)=\left\lfloor\frac{i-1}{2}\right\rfloor\quad(i>0),\quad
\text{left}(i)=2i+1,\quad
\text{right}(i)=2i+2.
```

Hitung anak hanya jika indeks dapat direpresentasikan dan lebih kecil dari len. Untuk sift-down kita dapat memakai kondisi i<len/2 agar anak kiri pasti ada dan perkalian 2i+1 aman dalam size_t.

Insert di akhir, sift-up selama parent lebih besar. Hapus minimum: ambil root, pindahkan elemen akhir ke root, kurangi len, sift-down dengan anak lebih kecil sampai invariant pulih. Akses minimum O(1) dengan heap tak kosong; insert/delete min O(log n) di luar biaya realokasi. Build heap bottom-up dari node internal terakhir ke root memerlukan O(n): biaya per node dibatasi tingginya, dan banyak node tinggi h turun geometrik. Heap tidak merupakan array terurut penuh.

## CSP09.09 — Graph representation, BFS dan DFS

Graf G=(V,E) berisi simpul dan sisi; graf berarah membedakan asal/tujuan sisi. **Adjacency matrix** memakai tabel |V|×|V|. Uji keberadaan sisi O(1), tetapi menyimpan O(V²) dan memindai tetangga satu simpul O(V). **Adjacency list** menyimpan daftar tetangga; total O(V+E) untuk graf berarah, atau dua entri per edge tak berarah biasa.

**BFS** (breadth-first search) menjelajah per lapisan jarak jumlah edge dari sumber. Gunakan queue; tandai saat enqueue, bukan baru saat dequeue agar vertex tidak dimasukkan berkali-kali. Mula-mula jarak sumber nol, vertex lain unknown. Ketika mengeluarkan u, setiap v belum terlihat menerima distance[u]+1 dan parent u.

Bukti: queue memproses vertex dalam urutan jarak nonmenurun. Ketika v pertama dilihat dari u, lintasan itu mempunyai satu edge tambahan. Jika ada lintasan lebih pendek, predecessor pada lintasan tersebut sudah diproses terlebih dahulu, kontradiksi. BFS memberi shortest path untuk graf tak berbobot atau semua edge berbiaya sama positif, bukan bobot arbitrer.

**DFS** (depth-first search) mengikuti satu cabang sampai habis, kemudian kembali. Bisa rekursif atau stack eksplisit. Tandai visited sebelum menuruni tetangga agar cycle tidak menyebabkan rekursi tak berhingga. DFS memberi reachability dan informasi struktur; jalur DFS pertama tidak otomatis terpendek.

Pada adjacency list, kedua traversal O(V+E) dengan enumerasi setiap vertex dan edge relevan; pada matrix, O(V²) pada graf yang seluruh vertex tercapai. Rekursi DFS dapat memakai stack O(V) dan stack fisik terbatas, maka untuk graf besar pertimbangkan stack eksplisit.

## CSP09.10 — Shortest path, topological sort dan complexity

**Topological sort** adalah pengurutan vertex graf berarah acyclic (DAG) supaya setiap edge u→v menempatkan u sebelum v.

Kahn's algorithm menghitung indegree (jumlah edge masuk), enqueue semua vertex indegree nol, lalu berulang mengeluarkan satu vertex dan menghapus secara logis edge keluar dengan menurunkan indegree tetangga. Invariant: indegree tersisa menghitung edge dari vertex belum dihapus. Ketika indegree v menjadi nol, v aman diproses. Jika output kurang dari |V| setelah queue habis, terdapat cycle dalam subgraf tersisa: setiap simpul tersisa memiliki pendahulu tersisa, mengikuti pendahulu berulang pasti menemui simpul yang sama. O(V+E) dengan adjacency list. DFS alternatif memakai tiga warna white/gray/black, mendeteksi back edge ke gray dan membalik urutan selesai jika tidak ada cycle.

Shortest path berbobot memakai **relaxation**: d[v] diganti d[u]+w(u,v) jika usulan lebih kecil dan d[u] terdefinisi. Invariant: setiap d finite adalah panjang lintasan nyata, sehingga tidak kurang dari optimum. Jangan menambahkan INF sentinel dengan bobot; cek reachable dan overflow sebelum operasi penjumlahan.

- Pada DAG, proses topological order, relax setiap edge satu kali. Edge negatif boleh: semua pendahulu vertex sudah final, O(V+E).
- Dijkstra untuk bobot nonnegatif: pilih vertex belum final dengan d terkecil, tetapkan final, relax edge keluar. Mengapa benar? Bila lintasan lebih pendek ke u ada, simpul pertama yang belum final pada lintasan mempunyai estimasi paling banyak panjang prefix lintasan itu karena predecessor sudah final. Bobot nonnegatif membuat prefix tidak melebihi total; u yang dipilih minimal tidak bisa lebih besar dari jarak sebenarnya. Invariant relaxation memberi batas lawan, jadi sama. Dengan matrix atau array min scan, O(V²) untuk graf sederhana. Dengan adjacency list dan indexed binary min-heap, O((V+E)log V).
- Bellman–Ford menerima bobot negatif: lakukan hingga |V|−1 ronde relaxation. Bila memakai salinan d ronde sebelumnya, setelah k ronde d adalah lintasan optimal dengan paling banyak k edge (induksi). Tanpa cycle negatif yang dapat mencapai v, lintasan terpendek finite memiliki versi sederhana, maksimal |V|−1 edge. Jika masih ada penurunan pada ronde |V|, ada cycle negatif yang reachable dari sumber dan dapat memengaruhi vertex terkait; vertex lain yang tidak reachable dari cycle masih bisa memiliki jarak finite. O(VE+V) untuk implementasi edge-list in-place lazim (inisialisasi termasuk). Jangan menyebut semua jarak −∞ hanya karena ada cycle negatif di komponen lain.

Contoh edge s→a bobot4, s→b bobot1, b→a bobot2, a→t bobot1, b→t bobot7. Dijkstra memfinalisasi s,b,a,t dengan jarak 0,1,3,4. BFS memilih s→a→t atau s→b→t sama-sama dua edge tetapi bobot 5 atau8, bukan jarak berbobot optimal.

## CSP09.11 — Algorithm selection, testing dan error contract

Pilihan algoritma mengikuti operasi dan data. Jika mayoritas lookup key dan tidak perlu urutan, hash table cocok pada asumsi distribusi dan kapasitas. Jika butuh range query, sorted array atau balanced BST menyediakan urutan. Jika sering menghapus minimum, heap sesuai. Jika graf dense berukuran cukup kecil, matrix dapat memberi akses edge sederhana; graf sparse biasanya adjacency list menghemat storage.

**Error contract** adalah aturan kegagalan: input tidak valid, kapasitas penuh, key tidak ada, allocation failure atau overflow. Bedakan sentinel yang tidak bertabrakan dengan nilai legal dari kode status terpisah. Misalnya pop boolean plus out parameter, agar semua int legal bisa dikembalikan tanpa reserved value.

Test yang bermakna memeriksa hasil dan invariant: kosong, satu elemen, duplikat, benturan hash, tombstone, kapasitas penuh, graf disconnected, cycle, bobot negatif (ditolak Dijkstra), dan jarak yang melampaui representasi. Test finite bukan bukti seluruh domain; kombinasi bukti invariant, validasi masukan dan pengujian membantu menemukan ketidaksesuaian implementasi.

### Program C17 verifikasi mandiri

Contoh memakai kapasitas tetap kecil agar seluruh batas eksplisit. Hash set open addressing mendukung key integer nonnegatif, tombstone dan duplicate rejection; queue melingkar, min-heap, BFS/Dijkstra matrix dan topological sort. Struktur tetap tidak menggunakan pengalokasian node produksi; contoh linked list dibahas melalui invariant sebelumnya.

<!-- c17-test: csp09-structures-graph -->
```c
#include <assert.h>
#include <stdbool.h>
#include <stddef.h>
#include <limits.h>
#include <stdlib.h>
enum { CAP=8, V=5, INF=INT_MAX };
typedef struct { int a[CAP]; size_t head,len; } Queue;
static bool enqueue(Queue *q,int x) {
    if(q->len==CAP) return false;
    q->a[(q->head+q->len)%CAP]=x;++q->len;return true;
}
static bool dequeue(Queue *q,int *out) {
    if(q->len==0) return false;
    *out=q->a[q->head];q->head=(q->head+1)%CAP;--q->len;return true;
}
typedef struct {int a[CAP];size_t n;} Heap;
static void swap_int(int *a,int *b){int t=*a;*a=*b;*b=t;}
static bool insert_heap(Heap *h,int x) {
    if(h->n==CAP)return false;
    size_t i=h->n++;h->a[i]=x;
    while(i>0){size_t p=(i-1)/2;if(h->a[p]<=h->a[i])break;
        swap_int(&h->a[p],&h->a[i]);i=p;}
    return true;
}
static bool min_pop(Heap *h,int *out) {
    if(h->n==0)return false;
    *out=h->a[0];--h->n;
    if(h->n==0)return true;
    h->a[0]=h->a[h->n];size_t i=0;
    while(i<h->n/2){
        size_t c=2*i+1;
        if(c+1<h->n && h->a[c+1]<h->a[c])++c;
        if(h->a[i]<=h->a[c])break;
        swap_int(&h->a[i],&h->a[c]);i=c;
    }
    return true;
}
typedef struct {int key[CAP];unsigned state[CAP];} Set;
static size_t get_index(const Set *s,int k) {
    if(k<0)return CAP;
    size_t h=(size_t)k%CAP;
    for(size_t j=0;j<CAP;++j){
        size_t i=(h+j)%CAP;
        if(s->state[i]==0)return CAP;
        if(s->state[i]==1 && s->key[i]==k)return i;
    } return CAP;
}
static bool insert_key(Set *s,int k) {
    if(k<0)return false;
    size_t h=(size_t)k%CAP,first=CAP;
    for(size_t j=0;j<CAP;++j){
        size_t i=(h+j)%CAP;
        if(s->state[i]==1 && s->key[i]==k)return false;
        if(s->state[i]!=1 && first==CAP)first=i;
        if(s->state[i]==0)break;
    }
    if(first==CAP)return false;
    s->key[first]=k;s->state[first]=1;return true;
}
static bool delete_key(Set *s,int k){
    size_t i=get_index(s,k);
    if(i==CAP)return false;
    s->state[i]=2;return true;
}
/* w[u][v] == -1 means no edge; weights otherwise nonnegative. */
static bool bfs(int w[V][V],int start,int d[V]) {
    if(start<0||start>=V)return false;
    Queue q={{0},0,0};
    for(int i=0;i<V;++i)d[i]=-1;
    d[start]=0;if(!enqueue(&q,start))return false;
    int u;
    while(dequeue(&q,&u)) for(int v=0;v<V;++v)
        if(w[u][v]>=0 && d[v]==-1){
            d[v]=d[u]+1;
            if(!enqueue(&q,v))return false;
        }
    return true;
}
static bool dijkstra(int w[V][V],int start,int d[V]) {
    if(start<0||start>=V)return false;
    for(int i=0;i<V;++i)for(int j=0;j<V;++j)
        if(w[i][j]<-1 || w[i][j]>INT_MAX/(V+1))return false;
    bool used[V]={false};
    for(int i=0;i<V;++i)d[i]=INF;
    d[start]=0;
    for(int round=0;round<V;++round){
        int u=-1;
        for(int v=0;v<V;++v)
            if(!used[v] && (u==-1||d[v]<d[u]))u=v;
        if(u==-1||d[u]==INF)break;
        used[u]=true;
        for(int v=0;v<V;++v)
            if(!used[v] && w[u][v]>=0 &&
                d[u]<=INT_MAX-w[u][v] && d[u]+w[u][v]<d[v])
                d[v]=d[u]+w[u][v];
    }
    return true;
}
static bool topo(int w[V][V],int order[V]){
    int deg[V]={0};Queue q={{0},0,0};
    for(int u=0;u<V;++u)for(int v=0;v<V;++v)
        if(w[u][v]>=0)++deg[v];
    for(int v=0;v<V;++v)if(deg[v]==0 && !enqueue(&q,v))return false;
    int n=0,u;
    while(dequeue(&q,&u)){
        order[n++]=u;
        for(int v=0;v<V;++v)
            if(w[u][v]>=0 && --deg[v]==0 && !enqueue(&q,v))return false;
    }
    return n==V;
}
int main(void){
    int x;
    Queue q={{0},0,0};
    assert(!dequeue(&q,&x));
    for(int i=0;i<CAP;++i)assert(enqueue(&q,i));
    assert(!enqueue(&q,99));
    for(int i=0;i<4;++i){assert(dequeue(&q,&x));assert(x==i);}
    for(int i=8;i<12;++i)assert(enqueue(&q,i));
    for(int i=4;i<12;++i){assert(dequeue(&q,&x));assert(x==i);}
    Heap h={{0},0};
    int input[]={5,1,9,1,-2,8,0,4};
    int expected[]={-2,0,1,1,4,5,8,9};
    for(size_t i=0;i<CAP;++i)assert(insert_heap(&h,input[i]));
    assert(!insert_heap(&h,42));
    for(size_t i=0;i<CAP;++i){assert(min_pop(&h,&x));assert(x==expected[i]);}
    assert(!min_pop(&h,&x));
    Set s={{0},{0}};
    assert(insert_key(&s,1)&&insert_key(&s,9)&&insert_key(&s,17));
    assert(delete_key(&s,1));assert(get_index(&s,17)!=CAP);
    assert(!insert_key(&s,17));assert(insert_key(&s,25));
    for(int k=2;k<7;++k)assert(insert_key(&s,k));
    assert(!insert_key(&s,99));assert(get_index(&s,99)==CAP);
    int w[V][V];for(int i=0;i<V;++i)for(int j=0;j<V;++j)w[i][j]=-1;
    w[0][1]=4;w[0][2]=1;w[2][1]=2;w[1][3]=1;w[2][3]=7;
    int d[V],order[V],pos[V];
    assert(bfs(w,0,d));assert(d[3]==2 && d[4]==-1);
    assert(dijkstra(w,0,d));assert(d[1]==3 && d[3]==4 && d[4]==INF);
    assert(topo(w,order));
    for(int i=0;i<V;++i)pos[order[i]]=i;
    for(int u=0;u<V;++u)for(int v=0;v<V;++v)
        if(w[u][v]>=0)assert(pos[u]<pos[v]);
    w[3][0]=1;assert(!topo(w,order));
    w[3][0]=-2;assert(!dijkstra(w,0,d));
    return EXIT_SUCCESS;
}
```

Sentinel -1 pada matrix berarti tidak ada sisi; bobot negatif tidak merupakan input sah kode Dijkstra. Nilai bobot dibatasi INT_MAX/(V+1) sehingga lintasan sederhana valid dapat ditampung; guard penjumlahan tetap disertakan. Tes topology memeriksa setiap edge, bukan hanya satu urutan yang diharapkan, dan menolak cycle.

## Latihan berjenjang

**1.** Apa invariant head dan tail queue list kosong?

**2.** Mengapa tail perlu direset saat node terakhir dihapus?

**3.** Biaya membaca indeks i singly linked list?

**4.** Biaya unlink node yang diketahui bersama predecessor?

**5.** Jika alokasi node baru gagal, bagaimana kondisi list lama?

**6.** Stack push1,push2,pop,push3,pop. Nilai pop?

**7.** Queue enqueue1,enqueue2,dequeue,enqueue3,dequeue. Nilai keluar?

**8.** Circular queue cap8,head6,len3. Indeks tail berikutnya?

**9.** Mengapa head==tail tidak cukup membedakan penuh dan kosong?

**10.** Hash h(k)=k mod5, key7,12,22. Bucket mana?

**11.** Apa beda collision dan key equality?

**12.** Table chains m=10,n=25. Load factor?

**13.** Dengan universal hashing dan n=25,m=10, batas ekspektasi chain untuk key tetap?

**14.** Apakah expected O(1) lookup menyatakan worst-case O(1)?

**15.** Linear probing cap5, hash k mod5. Insert1,6,11. Slot mana?

**16.** Pada 15, delete1. Mengapa slot1 tidak boleh diubah menjadi never-used?

**17.** Apakah tombstone dapat langsung dianggap key yang cocok?

**18.** Mengapa maksimum m probe perlu ditetapkan?

**19.** Apa yang terjadi ketika rehash gagal alokasi?

**20.** BST key7,3,9,1,5 diinsert urut itu. Beri inorder traversal.

**21.** Pada 20, cari key5 melalui urutan node apa?

**22.** Pada 20, delete7 dengan successor. Key baru root?

**23.** Insert key1..n ke BST tanpa balancing. Tinggi edge?

**24.** Apakah BST selalu memberi O(log n) search?

**25.** Pada min-heap, apa syarat parent-child?

**26.** Parent dari index7, anak kiri dan kanan index2?

**27.** Min-heap [1,3,2,7,6]. Minimum?

**28.** Insert0 pada heap 27 melalui sift-up. Tampilkan array akhir.

**29.** Pada heap 27, delete min (pindahkan elemen akhir dan sift-down). Hasil?

**30.** Kompleksitas insert, min, pop min heap dengan kapasitas cukup?

**31.** Graf berarah V=100,E=120. Bandingkan orde ruang matrix dan list.

**32.** BFS source s, edge s→a,s→b,a→t,b→t. Jarak t?

**33.** Mengapa tandai visited pada enqueue BFS?

**34.** Apakah DFS memberi jalur terpendek tak berbobot selalu?

**35.** Jika cycle ada, bagaimana DFS mencegah rekursi tanpa akhir?

**36.** DAG edge A→B,A→C,C→D,B→D. Berikan topological order.

**37.** Jika tambahkan D→A, apakah topological order masih ada?

**38.** Mengapa Dijkstra membutuhkan bobot nonnegatif?

**39.** Algoritma shortest path untuk DAG dengan edge negatif?

**40.** Mengapa INF sentinel tidak langsung dijumlah dengan bobot?

## Kunci latihan

**1.** Head dan tail NULL jika dan hanya jika kosong.

**2.** Supaya pointer tail tidak menggantung ke memori node yang sudah dibebaskan.

**3.** O(i+1), worst O(n).

**4.** O(1) untuk update link, di luar pencarian node/allocator.

**5.** Tidak berubah.

**6.** 2 kemudian 3.

**7.** 1 kemudian 2.

**8.** $(6+3)\bmod8=1$.

**9.** Keduanya dapat memiliki head dan tail pada indeks sama. Perlu len, flag atau strategi slot cadangan.

**10.** Bucket2 untuk semuanya.

**11.** Collision berarti indeks/hash sama; key tetap bisa berbeda dan harus dibandingkan secara aktual.

**12.** 2.5.

**13.** $1+(25-1)/10=3.4$.

**14.** Tidak, seluruh key bisa berada chain sama.

**15.** Slot1,2,3.

**16.** Lookup6 atau11 yang mulai slot1 akan berhenti prematur. Tombstone menandakan probe harus diteruskan.

**17.** Tidak, tidak ada key aktif; bisa dianggap calon lokasi insert setelah memastikan tidak ada duplikat.

**18.** Probe melingkar dapat tidak menemukan slot baru; batas m memastikan terminasi.

**19.** Struktur lama harus tetap sah; jangan commit struktur baru yang gagal dibuat.

**20.** 1,3,5,7,9.

**21.** 7→3→5.

**22.** 9, minimum subtree kanan.

**23.** n−1 untuk n≥1.

**24.** Tidak; perlu invariant balancing.

**25.** Parent ≤ anak.

**26.** Parent3, anak index2 adalah5 dan6.

**27.** 1.

**28.** Append0: [1,3,2,7,6,0], swap dengan index2: [1,3,0,7,6,2], swap root: [0,3,1,7,6,2].

**29.** Root diganti6 lalu swap anak lebih kecil2, menghasilkan [2,3,6,7].

**30.** O(log n),O(1),O(log n).

**31.** O(V²) vs O(V+E). Dalam bentuk ini matrix 10000 entri; list sekitar 100 header simpul+120 entri sisi.

**32.** 2 edge.

**33.** Agar vertex yang ditemukan melalui beberapa tetangga tidak masuk queue berulang.

**34.** Tidak, ia dapat menuruni lintasan panjang sebelum mengecek lintasan pendek.

**35.** Tandai visited sebelum rekursi/menjelajahi tetangga.

**36.** A,B,C,D (atau A,C,B,D).

**37.** Tidak, cycle A→B→D→A.

**38.** Bobot nonnegatif menjamin prefix lintasan tidak melebihi total akhir; edge negatif dapat memperbaiki jarak vertex yang sudah dianggap final.

**39.** Relaxation menurut topological order.

**40.** Sentinel berarti tidak terjangkau, bukan bilangan biasa; penjumlahan dapat overflow atau menghasilkan distance palsu.

## Evaluasi mandiri

**E1.** Jelaskan operasi enqueue dan dequeue linked queue termasuk kasus satu node, kegagalan alokasi dan queue kosong.

**E2.** Table open addressing kapasitas7, hash k mod7, linear probing. Insert2,9,16; hapus9. Tunjukkan probe lookup16 dan mengapa tombstone diperlukan.

**E3.** Hash chaining dengan m=20,n=50 dan probabilitas collision antarkey ≤1/20. Derive batas expected panjang chain untuk key tetap.

**E4.** BST dari insert 8,4,12,2,6,10,14. Cari inorder, search10, dan successor untuk delete8.

**E5.** Min-heap array [2,5,4,8,9]. Lacak insert1 lalu pop min.

**E6.** Graf s→a,s→b,a→c,b→c,c→t. Jelaskan BFS layer dan distance t, serta kompleksitas dengan adjacency list.

**E7.** Graf berbobot s→a=4,s→b=1,b→a=2,a→t=1,b→t=7. Lacak Dijkstra distance final.

**E8.** Berikan counterexample kecil Dijkstra jika bobot negatif diizinkan, tanpa cycle negatif.

**E9.** Jelaskan bukti Kahn: output kurang dari |V| saat queue kosong menyatakan terdapat cycle.

**E10.** Pilih struktur untuk fungsi lookup key unordered, range query terurut dinamis, dan repeatedly extract-min. Sertakan kompleksitas dan error contract yang relevan.

## Pembahasan evaluasi

**E1.** Enqueue mengalokasikan node, mengisi nilai dan next=NULL, baru menghubungkannya ke tail lama atau head jika kosong. Jika allocator gagal, tidak mengubah head/tail. Dequeue kosong mengembalikan gagal. Dequeue sukses menyimpan nilai dan next, mengubah head, menghapus node lama; jika baru kosong set tail=NULL. Invariant kedua pointer dan rantai dipelihara.

**E2.** Ketiga key hash 2. Slot2 menyimpan2,3 menyimpan9,4 menyimpan16. Hapus9 dengan tombstone slot3. Lookup16 memeriksa2 (key2),3 (tombstone, lanjut),4 (key16). Bila slot3 menjadi never-used, lookup berhenti salah sebelum slot4.

**E3.** Indikator collision antara key tetap dan tiap 49 key lain memiliki ekspektasi ≤1/20. Linearitas memberi expected panjang chain ≤$1+49/20=3.45$. Tidak memerlukan independensi semua collision.

**E4.** Inorder 2,4,6,8,10,12,14. Search10 melewati 8→12→10. Successor root8 adalah10, minimum subtree kanan.

**E5.** Append1: [2,5,4,8,9,1]; swap parent4 →[2,5,1,8,9,4]; swap root →[1,5,2,8,9,4]. Pop1, pindahkan4 ke root [4,5,2,8,9], swap dengan2 →[2,5,4,8,9]. Hasil kembali seperti awal.

**E6.** Lapisan0 {s},1 {a,b},2 {c},3 {t}. Distance t=3. Tandai ketika enqueue, setiap vertex sekali, setiap edge keluar diperiksa paling banyak sekali; O(V+E).

**E7.** Mulai d(s)=0, lain∞. Dari s d(a)=4,d(b)=1. Final b, perbaiki a=3,t=8. Final a, perbaiki t=4. Final t. Jarak 0,3,1,4 sesuai urutan s,a,b,t.

**E8.** s→a=1,s→b=3,b→a=−5. Dijkstra memfinalisasi a=1 sebelum b=3, tetapi lintasan s,b,a bernilai −2. Tidak ada cycle. Premis nonnegatif gagal, sehingga alasan finalisasi salah.

**E9.** Jika queue kosong dan masih ada vertex, tiap vertex tersisa indegree positif di subgraf tersisa. Pilih satu predecessor berulang. Himpunan tersisa hingga; sebuah vertex akhirnya diulang dan terbentuk cycle. Jadi DAG pasti menghapus semuanya.

**E10.** Hash table untuk lookup key unordered, expected O(1) dengan load dan hash model baik, worst O(n); tentukan duplicate policy/failure alokasi. Balanced BST untuk range query dinamis, lookup/update O(log n) dan melaporkan k hasil menambah O(k), butuh balancing serta kontrak iterator. Min-heap untuk extract-min O(log n), minimum O(1), define empty/failure kapasitas. Tidak ada satu ADT yang memenangkan semua operasi.

## Sumber

K37 MIT 6.006 Spring 2020 [L2 data structures](https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/resources/mit6_006s20_lec2/), pp1–4; [L4 hashing](https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/resources/mit6_006s20_lec4/), pp1–4; [L6 binary trees](https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/resources/mit6_006s20_lec6/), pp1–5; [L8 heaps](https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/resources/mit6_006s20_lec8/), pp1–6; [L9–13 lecture notes](https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/pages/lecture-notes/), DFS, BFS, DAG relaxation, Bellman–Ford, Dijkstra (lembar aktual masing-masing). Pembuktian dan kode C17 orisinal; sumber mengajar Python dan teori Word-RAM, bukan implementasi C. K23 WG14 N3096 §7.24.3 untuk alokasi dan lifetime, bukan standar C17 final. Tidak mengklaim CLRS lengkap atau benchmark. Kompilasi/run oleh CI adalah gerbang implementasi terpisah.
