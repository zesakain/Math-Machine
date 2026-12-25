# Bab 11.1 B — Mengukur komputasi paralel

Kita telah membedakan pilihan nondeterministik dan acak dari pelaksanaan paralel. Sekarang kita memberi pelaksanaan paralel suatu model biaya yang dapat dibuktikan.

Pada satu mesin, pekerjaan mungkin selesai secara berurutan. Jika ada beberapa pelaksana, sebagian pekerjaan dapat dikerjakan pada waktu yang sama. Namun, pekerjaan yang membutuhkan hasil pekerjaan sebelumnya tetap harus menunggu. Model ini membantu kita memisahkan kapasitas pelaksana dan ketergantungan matematis.

## PCO11.05 — Graf dependensi, work dan span paralel

### Satuan kerja dan graf berarah

Istilah *dependensi* berasal dari kata Latin *dependere*, bergantung. Suatu operasi bergantung pada operasi lain jika ia belum dapat dimulai sebelum hasil yang dibutuhkan tersedia.

Representasikan komputasi berhingga sebagai DAG, singkatan dari *directed acyclic graph* (graf berarah tanpa siklus). Setiap simpul adalah operasi berbiaya satu satuan waktu pada model ideal. Busur $u\to v$ berarti operasi $u$ harus selesai sebelum $v$ mulai.

Contoh:

- A dan B menghitung dua hasil yang tidak saling membutuhkan.
- C menjumlahkan hasil A dan B.
- D memakai hasil C.

Busur adalah $A\to C$, $B\to C$, dan $C\to D$. Tidak ada busur antara A dan B, karena keduanya mandiri. DAG tidak memutuskan sendiri bagaimana data direpresentasikan; biaya satu simpul merupakan asumsi model, bukan biaya operasi arbitrer.

Siklus $u\to v\to u$ tidak memberi jadwal yang memenuhi ketergantungan ketat. Jika kita memodelkan proses iteratif, buka siklus waktu menjadi simpul berbeda per iterasi, misalnya $x_0\to x_1\to x_2$. Graf untuk jumlah iterasi berhingga ini dapat menjadi DAG.

### Kerja dan rentang kritis

*Work* (kerja), dilambangkan $W$, adalah jumlah seluruh operasi unit dalam DAG. Pada satu prosesor yang tidak sengaja menganggur, waktu eksekusi sama dengan $W$.

*Span* (rentang kritis), dilambangkan $S$, adalah banyak simpul pada lintasan berarah terpanjang. Kita menghitung simpul, bukan busur. Jika graf kosong, ambil $W=S=0$.

Pada contoh tadi, $W=4$ dan $S=3$ karena lintasan $A\to C\to D$ mempunyai tiga simpul. Jika memakai dua prosesor, A dan B dapat dijalankan bersamaan pada putaran pertama; C pada putaran kedua; D pada putaran ketiga.

Sebuah cara menghitung span adalah memberi tingkat pada setiap simpul:

```math
\ell(v)=1+\max_{u\to v}\ell(u).
```

Untuk simpul tanpa pendahulu, ambil $\max\varnothing=0$, sehingga tingkatnya satu. Hitung dalam urutan topologis. Induksi membuktikan $\ell(v)$ adalah panjang lintasan terpanjang yang berakhir pada $v$: setiap lintasan menuju $v$ harus datang dari salah satu pendahulu, dan lintasan yang terpanjang menuju pendahulu dapat diperpanjang satu simpul.

Maka

```math
S=\max_{v\in V}\ell(v).
```

Dengan prosesor sebanyak yang diperlukan, jalankan semua simpul tingkat $i$ pada putaran $i$. Setiap busur menuju tingkat lebih tinggi, sehingga jadwal sah. Waktunya tepat $S$. Tidak berarti prosesor tak terbatas adalah sumber daya yang tersedia dalam mesin nyata; ini batas ideal.

### Dua batas bawah

Misalkan $p\ge1$ adalah jumlah prosesor, dan setiap prosesor menjalankan paling banyak satu simpul unit per putaran. Tulis $T_p$ untuk waktu jadwal dalam putaran.

Batas kerja: dalam $T_p$ putaran hanya dapat menyelesaikan paling banyak $p T_p$ operasi. Karena semua $W$ operasi harus selesai,

```math
T_p\ge\left\lceil\frac Wp\right\rceil.
```

Batas span: lintasan dengan $S$ simpul harus dijalankan berurutan mengikuti busur. Tambahan prosesor tidak memperpendeknya, maka $T_p\ge S$.

Keduanya berlaku bersama:

```math
T_p\ge\max\left(\left\lceil W/p\right\rceil,S\right).
```

Contoh, $W=100,S=20,p=8$. Batas kerja memberi 13 putaran, batas span 20. Tidak mungkin menyelesaikan DAG tersebut dalam 12 putaran, bahkan jika delapan prosesor dapat selalu bekerja.

### Jadwal rakus (*greedy*) dan batas Brent

Jadwal disebut rakus jika, pada awal setiap putaran, ia menjalankan sebanyak mungkin simpul siap hingga kapasitas $p$. Siap berarti semua pendahulu sudah selesai pada putaran sebelumnya. Ia tidak menjalankan simpul yang belum siap pada putaran sama walaupun pendahulunya mulai pada putaran itu.

Pisahkan setiap putaran menjadi dua tipe.

- Putaran penuh: menjalankan tepat $p$ simpul.
- Putaran tidak penuh: ada kurang dari $p$ simpul siap, sehingga semuanya dijalankan.

Jumlah putaran penuh paling banyak $W/p$. Untuk putaran tidak penuh, perhatikan DAG tersisa. Setiap lintasan terpanjang dalam graf tersisa dapat dipilih mulai pada simpul tanpa pendahulu tersisa; bahkan setiap lintasan panjang maksimum harus memiliki sifat itu, sebab jika ada pendahulu dapat diperpanjang. Semua simpul tanpa pendahulu adalah siap. Karena putaran tidak penuh menjalankan semua yang siap, ia menghapus simpul pertama dari setiap lintasan maksimum. Jadi span graf tersisa turun setidaknya satu. Span tidak dapat bertambah pada putaran mana pun, sehingga jumlah putaran tidak penuh paling banyak $S$.

Akibatnya

```math
T_p\le \frac Wp+S.
```

Untuk batas sedikit lebih tajam, misalkan $f$ putaran penuh dan $u$ tidak penuh pada graf tak kosong. Setiap putaran tidak penuh sebelum selesai mengerjakan minimal satu simpul. Maka $W\ge pf+u$ dan $u\le S$.

```math
T_p=f+u
\le W/p+(1-1/p)u
\le W/p+(1-1/p)S.
```

Keduanya dikenal dalam pembahasan penjadwalan work-span dan batas jenis Brent. Jadwal rakus tidak harus memiliki waktu paling kecil bagi DAG tertentu; ia memberi jaminan universal model ideal. Dari batas pertama dan dua batas bawah, waktunya paling banyak dua kali batas bawah $\max(W/p,S)$.

Contoh $W=100,S=20,p=8$: jadwal rakus dijamin $T_p\le12{,}5+17{,}5=30$. Waktu optimal mungkin 20, 21, atau nilai lebih besar sampai batas. Tanpa graf lengkap kita tidak mengetahui waktu tepat.

### Jadwal rakus belum tentu optimal

DAG berikut mempunyai tiga simpul independen $a,b,c$ dan rantai $r_1\to r_2\to r_3$. Tersedia dua prosesor. Pada putaran pertama, jadwal rakus memilih $a,b$. Putaran kedua memilih $c,r_1$. Putaran ketiga hanya $r_2$ siap, putaran keempat $r_3$. Waktu empat.

Jadwal lain memilih $(a,r_1)$, lalu $(b,r_2)$, lalu $(c,r_3)$, selesai tiga putaran. Keduanya rakus ketika operasi siap diambil maksimal, tetapi kebijakan memilih simpul menentukan waktu aktual.

Batas bawah $W/p=3$ dan $S=3$ menunjukkan jadwal kedua optimal. Jadi memahami DAG dan memilih pekerjaan kritis tetap berguna.

### Percepatan dan efisiensi

Percepatan (*speedup*) terhadap waktu serial DAG yang sama adalah $W/T_p$. Efisiensi prosesor ialah speedup dibagi $p$. Pada model unit stabil,

```math
\operatorname{Speedup}(p)\le
\min(p,W/S)
```

jika $W>0$. Rasio $W/S$ disebut paralelisme rata-rata yang tersedia. Ia memberikan batas percepatan, bukan jumlah pekerja yang pasti dapat selalu bekerja.

Jika $p$ jauh lebih besar daripada $W/S$, batas waktu $S$ mendominasi. Menambahkan lebih banyak prosesor tak dapat menghapus rantai ketergantungan.

Contoh $W=256,S=16$. Paralelisme rata-rata 16. Dengan 64 prosesor, speedup tetap paling besar 16, sehingga efisiensi paling besar $16/64=1/4$.

Di perangkat nyata terdapat biaya komunikasi, sinkronisasi, pemindahan data, ketimpangan durasi dan latensi antrean. Model unit DAG tidak menanggung biaya tersebut kecuali kita menambah simpul/busur yang relevan. Jaminan Brent tidak otomatis menjadi jaminan waktu detik di mesin tertentu.

### Penjumlahan berimbang dan scan awalan

Untuk menjumlahkan delapan bilangan dengan penambahan biner asosiatif, cara serial mempunyai tujuh operasi dan rentang tujuh. Pohon berimbang mempunyai empat penambahan pada tingkat pertama, dua pada tingkat kedua, satu pada tingkat ketiga. Kerja tetap tujuh; span tiga.

Untuk $n=2^k$, jumlah operasi penambahan pohon adalah

```math
n/2+n/4+\cdots+1=n-1,
```

span $\log_2n$. Untuk $n$ bukan pangkat dua kita dapat melengkapi dengan identitas nol (atau pohon tak sempurna) dengan kerja $O(n)$ dan span $O(\log n)$. Kita mengasumsikan biaya penambahan satu operasi pada domain yang tepat. Jika bilangan bertambah panjang bitnya, biaya harus disesuaikan. Penjumlahan floating-point juga tidak selalu asosiatif sebagai operasi mesin; urutan pohon dapat mengubah pembulatan.

Scan awalan (*prefix scan*) menghasilkan semua

```math
s_i=a_1\oplus\cdots\oplus a_i,\quad 1\le i\le n,
```

untuk operasi asosiatif $\oplus$ dengan identitas $e$. Asosiatif memungkinkan perubahan kurung, bukan perubahan urutan. Tidak perlu komutatif.

Cara naif menghitung tiap awalan sendiri memberi kerja $\Theta(n^2)$ walaupun banyak penambahan dilakukan paralel. Kita bisa memperoleh kerja $O(n)$ dan span $O(\log n)$ melalui dua sapuan pohon.

**Sapuan naik.** Pada tiap simpul internal, simpan agregat $A=A_L\oplus A_R$. Bila daun adalah $a_i$, agregat akar adalah hasil seluruh urutan.

**Sapuan turun.** Kirim nilai awalan awal $e$ ke akar. Jika suatu simpul menerima nilai $p$ yang berarti agregat semua daun sebelum subpohonnya, kirim $p$ ke anak kiri dan $p\oplus A_L$ ke anak kanan. Invarian makna awalan tetap benar. Pada daun $i$, nilai yang diterima adalah awalan eksklusif sebelum $a_i$. Gabungkan dengan $a_i$ untuk hasil inklusif $s_i$.

Contoh $[3,1,4,2]$ dengan penjumlahan: agregat kiri 4, kanan 6, akar 10. Awalan awal daun berturut-turut $0,3,4,8$, hasil inklusif $3,4,8,10$.

Jumlah simpul dua sapuan $O(n)$; kedalaman naik dan turun masing-masing $O(\log n)$. Jika operasi $\oplus$ berupa penggabungan string dengan biaya salin panjang string, analisis unit-cost tidak langsung berlaku. Untuk contoh aljabar yang memegang biaya satu (misal penjumlahan pada medan tetap), batas tepat model ini sah.

## PCO11.06 — Kelas NC dan batas paralelisasi

### Rangkaian Boolean sebagai DAG

Rangkaian adalah graf tanpa siklus yang menerima beberapa bit dan menghasilkan bit keluaran melalui gerbang Boolean. Kita dapat membahas ukuran (jumlah gerbang) dan kedalaman (jumlah gerbang terbesar sepanjang lintasan dari input ke output). Fan-in, jumlah kawat masuk pada satu gerbang, memengaruhi model biaya.

Jika semua gerbang punya fan-in paling banyak dua, satu gerbang AND hanya menggabungkan dua input. Untuk AND dari $n$ bit, kita butuh pohon penggabungan berukuran $O(n)$ dan kedalaman $O(\log n)$. Gerbang AND fan-in tak terbatas secara formal dapat menerima $n$ input sekaligus dan dihitung sebagai satu gerbang dalam model berbeda; itu bukan klaim bahwa perangkat ukuran tetap dapat menerima tak terbatas masukan pada biaya konstan fisik.

Kedalaman memberi batas bawah sederhana untuk fan-in dua. Pada gerbang kedalaman nol (input), keluaran bergantung pada paling banyak satu bit masukan. Pada kedalaman $d$, paling banyak $2^d$ bit masukan dapat memengaruhi satu keluaran: induksi memakai dua anak dengan paling banyak $2^{d-1}$ input masing-masing.

Fungsi OR semua $n$ bit bergantung pada setiap bit (ubah satu bit sementara sisanya nol). Maka rangkaian fan-in dua yang menghitung OR harus berkedalaman

```math
d\ge\lceil\log_2n\rceil.
```

Pohon OR berimbang mencapai batas tersebut. Ini batas bawah model tertentu, bukan pada rangkaian fan-in tak terbatas.

### Keluarga rangkaian dan uniformitas

Satu rangkaian berhingga hanya menerima panjang input yang tetap. Bahasa keputusan meliputi panjang input arbitrer. Untuk panjang $n$, ambil rangkaian $C_n$, sehingga kita memiliki keluarga $\{C_n:n\ge1\}$.

Jika tidak ada tuntutan agar deskripsi $C_n$ dapat dihitung, keluarga itu bisa menyimpan jawaban secara nonuniform. Misalnya untuk suatu himpunan bilangan $A\subseteq\mathbb N$ yang tidak dapat diputus, definisikan bahasa semua string dengan panjang $n\in A$. Untuk setiap $n$ terdapat rangkaian konstan satu atau nol yang benar. Ukuran konstan tidak memberi algoritme umum, karena mengetahui konstanta yang benar memerlukan keanggotaan $n$ dalam $A$.

Uniformitas mengatasi kelemahan ini. Untuk NC/AC kita memakai konvensi *logspace-uniform*: ada mesin deterministik dengan ruang kerja $O(\log n)$ yang, diberi $1^n$, menghasilkan deskripsi rangkaian $C_n$ yang eksplisit. Pita keluaran hanya tulis dan tidak dibaca; ruang kerja tidak termasuk panjang keluaran. Konvensi ini memastikan rangkaian tidak memuat solusi nonkomputabel secara tersembunyi. Definisi hubungan lokal gerbang yang lebih ketat juga dipakai dalam literatur; kita menyatakan konvensi yang digunakan.

Pada mesin deterministik yang selalu berhenti dan memakai ruang logaritmik dengan input baca-saja dan keluaran append-only yang tidak memengaruhi transisi, jumlah konfigurasi kerja polinomial: isi ruang kerja $O(\log n)$ bit, posisi kepala masukan paling banyak $n+2$, serta keadaan dan posisi kerja. Jika konfigurasi kerja terulang, proses tidak berhenti, bahkan jika ia terus menulis. Maka pembuat rangkaian berjalan dalam waktu polinomial. Pembuktian ini membutuhkan model write-only yang jelas.

### NC dan AC

NC adalah singkatan historis *Nick's Class*, dinamai untuk Nicholas Pippenger. Untuk bilangan bulat tetap $i\ge1$, $\mathrm{NC}^i$ terdiri atas bahasa yang diputus oleh keluarga rangkaian Boolean seragam berukuran polinomial dan kedalaman $O(\log^i n)$ dengan fan-in dibatasi konstanta (misalnya dua). Definisi umum

```math
NC=\bigcup_{i\ge1}NC^i.
```

Pangkat logaritma tetap; ia tidak boleh bertambah dengan input. Ideanya ialah pekerjaan total polinomial dan kedalaman polilogaritmik, bukan sekadar bahwa rangkaian dapat dievaluasi.

Untuk $\mathrm{AC}^i$, ukuran polinomial, kedalaman $O(\log^i n)$, tetapi gerbang AND/OR boleh memiliki fan-in tak terbatas; NOT tetap satu input. $\mathrm{AC}^0$ biasanya berarti kedalaman konstan; NC juga mempunyai varian indeks nol, tetapi pembahasan ini memakai $i\ge1$.

Karena rangkaian fan-in dua adalah kasus khusus,

```math
NC^i\subseteq AC^i.
```

Sebaliknya, setiap gerbang AND/OR fan-in $r$ dapat diganti pohon fan-in dua dengan ukuran $O(r)$ dan kedalaman $O(\log r)$. Pada rangkaian polinomial yang dideskripsikan eksplisit, jumlah kawat dan fan-in dapat dibatasi polinomial (jika pengulangan input sejenis pada AND/OR ada, ia dapat dihapus). Maka $\log r=O(\log n)$.

Mengganti setiap tingkat dapat menambah faktor $O(\log n)$ pada kedalaman, tetap berukuran polinomial. Uniformitas logspace dipertahankan karena simpul dan kawat bisa dinomori dengan indeks polinomial, dan pembuat rangkaian pohon dapat melakukan enumerasi indeks dan menghitung hubungan anak-induk memakai ruang logaritmik. Jadi

```math
NC^i\subseteq AC^i\subseteq NC^{i+1}.
```

Contoh, OR semua bit dapat dihitung dengan satu gerbang AC berfan-in $n$ dan pohon NC berkedalaman $\lceil\log_2n\rceil$. Contoh lain paritas, yaitu XOR semua bit: pohon XOR fan-in dua mempunyai ukuran $O(n)$ dan kedalaman $O(\log n)$. XOR dua bit dapat dibuat dari sejumlah konstan gerbang AND, OR dan NOT, sehingga paritas berada di $NC^1$. Hasil yang lebih dalam tentang paritas di luar $AC^0$ tidak kita buktikan di sini.

### NC berada di P

Jika keluarga rangkaian uniform berukuran polinomial, mesin deterministik dapat membangun $C_n$ dalam waktu polinomial, lalu mengevaluasinya menurut urutan topologis dalam waktu polinomial pada deskripsi eksplisit.

Dengan demikian

```math
NC\subseteq P.
```

Apakah semua masalah waktu polinomial memiliki rangkaian uniform ukuran polinomial dan kedalaman polilogaritmik? Pertanyaan $P=NC$ belum diketahui.

Hati-hati dengan implikasi praktis: rangkaian berukuran $n^{20}$ dan kedalaman $\log^{10}n$ termasuk NC, tetapi jumlah gerbangnya mungkin sangat besar. Kedalaman polilogaritmik adalah ukuran struktural, bukan jaminan hemat energi atau waktu nyata cepat.

### P-completeness dan arah reduksi

Masalah CIRCUIT-EVAL (juga dikenal sebagai Circuit Value Problem) menerima deskripsi rangkaian Boolean berhingga, nilai input, dan gerbang yang ditunjuk sebagai keluaran. Ia bertanya apakah keluaran itu bernilai satu.

Evaluasi topologis menunjukkan CIRCUIT-EVAL ada di P. Namun kelas P-complete memakai reduksi yang lebih lemah daripada waktu polinomial, biasanya reduksi many-one ruang logaritmik. Tujuannya adalah menilai kesulitan paralelisasi tanpa membolehkan reduksi melakukan seluruh kerja P sendiri.

CIRCUIT-EVAL adalah P-complete dengan reduksi tersebut. Sketsa pembuktian kesulitan: dari pemutus deterministik waktu $n^k$, bentuk rangkaian yang menuliskan konfigurasi awal, kemudian menghitung setiap konfigurasi berikutnya dari konfigurasi sebelumnya hingga batas waktu. Gunakan bit penanda keadaan, posisi kepala, dan isi pita. Untuk mesin tetap, setiap bit tahap baru dapat ditentukan dari relasi lokal atau rangkaian polinomial eksplisit yang memeriksa lokasi kepala. Seluruh rangkaian mempunyai ukuran polinomial. Deskripsi gerbang per waktu dan posisi dapat ditulis melalui penghitung $O(\log n)$ bit, sebab waktu, posisi dan indeks gerbang semuanya polinomial. Penerimaan pada batas waktu menjadi gerbang output; mesin dapat dibuat menetap pada keadaan akhir agar penerimaan lebih dini tetap tercatat. Penerimaan tepat bila pemutus menerima. Ini garis besar konstruksi, bukan daftar gerbang universal yang lengkap.

Mengapa kelas NC tertutup terhadap reduksi logspace? Hasil standar $\mathrm{L}\subseteq NC^2$ diperoleh melalui graf konfigurasi logspace yang berukuran polinomial; keterjangkauan polinomial dapat dihitung dengan pengkuadratan matriks Boolean berulang, kedalaman $O(\log^2 n)$, dengan rangkaian seragam. Untuk transduser logspace, bit keluaran dapat dihitung dengan simulasi logspace menggunakan penghitung posisi output; rangkaian paralel dapat menghasilkan seluruh bit keluaran dengan ukuran tetap polinomial. Komposisikan dengan rangkaian NC untuk masalah tujuan. Jika panjang keluaran bervariasi, paketkan/pilih rangkaian tujuan untuk setiap panjang yang mungkin (jumlah polinomial) dan aktifkan yang sesuai, atau gunakan pengodean padding yang sah. Dengan hasil itu, jika satu masalah P-complete terdapat di NC, maka $P\subseteq NC$, dan karena inklusi balik sudah terbukti, $P=NC$.

Kesimpulan tidak boleh dibalik menjadi "P-complete terbukti tak dapat diparalelkan". Yang diketahui adalah pernyataan bersyarat dan hubungan reduksi. Algoritme efektif untuk sebagian instance masih bisa ada.

### Contoh pengkuadratan keterjangkauan

Untuk graf eksplisit dengan matriks ketetanggaan Boolean $M$, ambil $B=I\lor M$. Definisikan perkalian Boolean

```math
(A\odot B)_{ij}=\bigvee_{k=1}^v(A_{ik}\land B_{kj}).
```

Identitas pada diagonal memungkinkan mengisi lintasan pendek dengan langkah diam. Maka $B^{\odot 2^j}$ menandai pasangan yang terhubung oleh lintasan panjang paling banyak $2^j$. Pembuktian induksi sama dengan membelah lintasan di titik tengah.

Setiap entri hasil perkalian dapat dihitung oleh $v$ AND dan satu pohon OR, ukuran $O(v)$, depth $O(\log v)$. Semua $v^2$ entri dapat dihitung paralel. Dengan $\lceil\log_2(\max(1,v-1))\rceil$ pengkuadratan, panjang lintasan cukup untuk setiap pasangan terjangkau, karena lintasan sederhana paling panjang $v-1$.

Ukuran total $O(v^3\log v)$ dan kedalaman $O(\log^2 v)$ untuk $v\ge 2$, dengan pengodean eksplisit. Ini contoh NC$^2$ bagi keterjangkauan, dan membantu menjelaskan alasan graf konfigurasi logspace bisa diselesaikan pada rangkaian berkedalaman polilogaritmik.

## Kredit sumber dan ruang lingkup

- Carnegie Mellon University, 15-210, [Scheduling, §§1–4](https://www.cs.cmu.edu/~15210-s26/notes/scheduling.pdf), PDF pp. 1–7: DAG kerja/span, lower bounds, penjadwalan rakus.
- MIT OpenCourseWare, 6.854J Advanced Algorithms, Fall 2005, [Parallel Algorithms](https://ocw.mit.edu/courses/6-854j-advanced-algorithms-fall-2005/0a25a8f2b9f6724cebda6917a3f50c97_n32parallel.pdf), PDF pp. 3–5: Brent dan prefix.
- Sanjeev Arora dan Boaz Barak, [Computational Complexity: A Modern Approach, author draft](https://theory.cs.princeton.edu/complexity/book.pdf), §6.5 pp. 109–111: uniformitas, NC/AC dan kelengkapan P. Definisi $NC^i$ memakai pangkat tetap $i$ sesuai struktur hierarki; jangan membaca variabel derajat umum sebagai pengganti indeks kelas.
- Gualtiero Piccinini, *Physical Computation: A Mechanistic Account*, Oxford University Press, 2015, Ch. 13 §5 pp. 215–217: arti paralel berbeda dari digital/analog; pembahasan lanjut tentang beberapa pengertian fisik paralel akan disediakan tersendiri.

Semua contoh dan latihan dibuat mandiri. Model DAG unit dan rangkaian seragam merupakan abstraksi analisis; belum menyatakan detail perangkat keras, penjadwalan sistem operasi atau hasil benchmark.

## Latihan bertingkat

### DAG dan jadwal

1. Pada DAG $A\to B\to C$, tentukan $W,S$.
2. Pada DAG lima simpul tanpa busur, tentukan $W,S$.
3. Pada DAG $A\to C,\ B\to C,\ C\to D$, tentukan tingkat setiap simpul.
4. Pada graf soal 3, tentukan $T_1$ dan waktu optimal $T_2$.
5. Graf mempunyai busur $A\to B,B\to A$. Apakah ini DAG?
6. Berapa span DAG kosong?
7. Untuk $W=37,p=4$, hitung batas bawah kerja.
8. Jika pada soal 7 $S=15$, perkuat batas bawah waktu.
9. Untuk $W=96,S=12,p=8$, hitung batas bawah gabungan.
10. Untuk soal 9, hitung batas atas rakus $W/p+S$.
11. Ulangi dengan batas atas tajam $W/p+(1-1/p)S$ dan gunakan bahwa waktu bulat.
12. Buktikan bahwa lintasan maksimum graf tersisa dimulai pada simpul siap.
13. Jika putaran tidak penuh menjalankan semua simpul siap, apa akibat terhadap span tersisa?
14. Apakah penjadwal yang hanya menjalankan satu simpul walaupun punya empat simpul siap dan empat prosesor disebut rakus?
15. DAG terdiri atas rantai lima simpul dan empat simpul independen. Tentukan $W,S$.
16. Pada soal 15 dengan dua prosesor, beri jadwal optimal.
17. Dengan $W=120,S=10,p=24$, berapa batas atas speedup ideal?
18. Dari soal 17, berapa batas atas efisiensi?
19. Jika suatu jadwal memakai empat prosesor, $W=32,T_4=10$, hitung speedup dan efisiensi.
20. Untuk DAG rantai dengan $n$ simpul, jelaskan mengapa memperbanyak prosesor tidak membantu.

### Reduksi pohon dan scan

21. Untuk penjumlahan 16 elemen dengan operasi asosiatif, berapa banyak penambahan pada pohon berimbang?
22. Berapa span pohon soal 21?
23. Untuk penjumlahan serial 16 elemen, berapa span?
24. Berapa penambahan di tingkat pertama pohon 32 elemen?
25. Pada $n=10$, jika ditambah elemen identitas hingga pangkat dua berikutnya, berapa banyak daun dan tingkat internal?
26. Hitung scan inklusif penjumlahan $[2,5,-1,3]$.
27. Hitung scan eksklusif urutan soal 26 dengan identitas nol.
28. Hitung scan inklusif perkalian $[2,3,1,4]$.
29. Hitung scan eksklusif soal 28 dengan identitas satu.
30. Jika operasi adalah konkatenasi string $[a,b,c,d]$, apa agregat anak kiri, kanan, akar?
31. Apa scan eksklusif konkatenasi soal 30?
32. Apakah scan pohon mengharuskan $\oplus$ komutatif?
33. Mengapa penghitungan setiap awalan secara terpisah memerlukan $\Theta(n^2)$ penambahan?
34. Berapa laju kerja dan span dua-sapuan scan dalam model unit?

### Rangkaian dan kelas

35. Gerbang fan-in dua pada kedalaman lima bergantung paling banyak pada berapa input berbeda?
36. Berapa batas bawah kedalaman untuk menghitung OR 33 bit dengan fan-in dua?
37. Buat pohon gerbang OR untuk delapan masukan. Berapa gerbang dan kedalaman?
38. Pada AC dengan fan-in tak terbatas, berapa gerbang AND diperlukan untuk AND 50 bit pada model gerbang tunggal?
39. Apakah soal 38 membuktikan satu gerbang fisik selalu mampu membaca tak terbatas masukan pada biaya konstan?
40. Rangkaian mempunyai ukuran $n^3$, kedalaman $5(\log_2n)^2$ dan fan-in dua. Dengan uniformitas logspace, kelas mana terjamin?
41. Jika rangkaian $AC^2$ diganti pohon gerbang fan-in dua, berapa kelas NC yang dijamin?
42. Apakah $NC^1\subseteq AC^1$?
43. Mengapa keluarga rangkaian konstan per panjang tidak otomatis mendefinisikan algoritme?
44. Apakah $NC=P$ telah terbukti?
45. Jelaskan arah reduksi untuk membuktikan $D$ P-complete dari CIRCUIT-EVAL yang telah diketahui P-complete.
46. Apakah $D\in P$ juga diperlukan dalam soal 45?
47. Jika suatu masalah P-complete berada di NC, apa akibatnya dengan menggunakan penutupan terhadap reduksi logspace?
48. Apakah rangkaian P-uniform dengan kedalaman logaritmik otomatis memenuhi konvensi logspace-uniform NC yang kita gunakan?
49. Untuk graf dengan 9 simpul, berapa kali pengkuadratan matriks Boolean cukup jika mulai dari $B=I\lor M$?
50. Untuk graf dengan 6 simpul, berapa operasi AND diperlukan untuk satu entri perkalian Boolean penuh dan berapa gerbang OR fan-in dua?
51. Pada graf rantai $1\to2\to3\to4$, apakah $(I\lor M)^{\odot2}_{14}$ benar?
52. Apakah $(I\lor M)^{\odot4}_{14}$ benar?
53. Berikan alasan mengapa diagonal satu membantu lintasan yang lebih pendek daripada batas pangkat matriks.
54. Jika $v$ bertambah dua kali, apakah notasi $O(v^3\log v)$ berarti waktu nyata pasti delapan kali?
55. Apakah rangkaian berukuran $n^{100}$ dan kedalaman $(\log n)^2$ dijamin praktis hanya karena NC?

## Evaluasi mandiri

Target 32/40. Setiap soal bernilai empat poin; nyatakan model dan alasan, bukan hanya angka.

E1. DAG memiliki sumber $a,b,c$, busur $a\to d,b\to d,c\to e,d\to f,e\to f,f\to g$. Hitung $W,S$, beri jadwal dua prosesor optimal dan buktikan optimalitas.

E2. DAG mempunyai $W=157,S=23,p=7$. Beri batas bawah, batas atas jadwal rakus (tajam), speedup maksimum dan efisiensi maksimum. Tidak perlu menentukan jadwal tanpa graf lengkap.

E3. Buktikan batas Brent melalui putaran penuh dan tidak penuh dengan menyatakan mengapa span tersisa turun pada putaran tidak penuh.

E4. Buat contoh DAG enam simpul dan dua prosesor di mana jadwal rakus memerlukan empat putaran tetapi jadwal lain hanya tiga. Buktikan jadwal kedua optimal.

E5. Diberi enam bilangan $[4,1,2,7,3,1]$, lengkapi menjadi delapan dengan identitas nol. Tunjukkan agregat tingkat pertama, kedua, akar, lalu awalan eksklusif dan inklusif untuk enam data asal.

E6. Beri pembuktian invarian sapuan turun untuk operasi asosiatif yang tidak harus komutatif. Jelaskan kapan mengubah urutan operasi justru tidak sah.

E7. Suatu rangkaian menghitung AND 129 bit dengan fan-in dua. Buktikan batas bawah kedalaman dan jelaskan konstruksi yang mencapai batas tersebut.

E8. Suatu keluarga $AC^3$ logspace-uniform mempunyai ukuran polinomial dan kedalaman $O(\log^3 n)$. Turunkan transformasi menuju NC dan buktikan bahwa ukuran tetap polinomial. Nyatakan peran uniformitas.

E9. Graf memiliki empat simpul dengan busur $1\to2,2\to3,3\to4$. Tulis matriks $B=I\lor M$, matriks $B^{\odot2}$ dan $B^{\odot4}$. Jelaskan batas ukuran dan kedalaman untuk graf umum.

E10. Seseorang menyatakan "Karena P-complete berarti tidak paralel, NC berbeda dari P. Komputasi dengan 1.000 pekerja juga selalu 1.000 kali lebih cepat." Koreksi dua klaim dan nyatakan batas kerja/span serta syarat model.

## Kunci latihan

### DAG dan jadwal

1. $W=3,S=3$.
2. $W=5,S=1$; setiap lintasan hanya satu simpul.
3. $\ell(A)=\ell(B)=1,\ell(C)=2,\ell(D)=3$.
4. $T_1=4$. Dengan dua prosesor, jalankan A dan B, lalu C, lalu D; waktu tiga, optimal karena $S=3$.
5. Tidak, dua busur membentuk siklus.
6. Nol menurut konvensi.
7. $\lceil37/4\rceil=10$.
8. $\max(10,15)=15$.
9. $\max(96/8,12)=12$.
10. $12+12=24$ putaran.
11. $12+(7/8)12=22{,}5$, jadi waktu bulat paling banyak 22.
12. Jika lintasan panjang maksimum tidak mulai pada simpul tanpa pendahulu, tambahkan pendahulu di depan untuk memperoleh lintasan lebih panjang (DAG tidak memiliki siklus). Kontradiksi. Simpul tanpa pendahulu tersisa siap.
13. Span turun minimal satu karena semua awal lintasan maksimum dihapus.
14. Tidak; jadwal rakus harus menjalankan keempat simpul jika empat tersedia.
15. $W=9,S=5$.
16. Jalankan satu simpul rantai di setiap putaran. Pada empat putaran pertama, gunakan prosesor kedua untuk masing-masing simpul independen. Selesai lima putaran, sama dengan batas span.
17. $\min(24,120/10)=12$.
18. $12/24=1/2$.
19. Speedup $32/10=3{,}2$, efisiensi $3{,}2/4=0{,}8$.
20. Setiap operasi menunggu operasi sebelumnya. $W=S=n$, sehingga $T_p\ge n$ dan waktu serial $n$ sudah optimal.

### Reduksi pohon dan scan

21. $16-1=15$.
22. $\log_2 16=4$.
23. 15.
24. $32/2=16$.
25. 16 daun; empat tingkat internal.
26. $[2,7,6,9]$.
27. $[0,2,7,6]$.
28. $[2,6,6,24]$.
29. $[1,2,6,6]$.
30. Anak kiri $ab$, anak kanan $cd$, akar $abcd$.
31. $[\epsilon,a,ab,abc]$; $\epsilon$ string kosong.
32. Tidak, hanya asosiatif dengan identitas; urutan daun dipertahankan.
33. Untuk awalan panjang $i$, diperlukan $i-1$ penambahan. Jumlah $\sum_{i=1}^n(i-1)=n(n-1)/2$.
34. $O(n)$ kerja dan $O(\log n)$ span jika operasi satu unit.

### Rangkaian dan kelas

35. $2^5=32$.
36. $\lceil\log_2 33\rceil=6$.
37. Empat OR di tingkat pertama, dua di kedua, satu di ketiga. Tujuh gerbang, kedalaman tiga.
38. Satu gerbang AND fan-in 50 pada model AC.
39. Tidak. Ini asumsi model abstrak, bukan hasil perangkat.
40. $NC^2$, karena ukuran polinomial, kedalaman log kuadrat dan fan-in terbatas serta uniformitas.
41. $NC^3$.
42. Ya, gerbang terbatas adalah kasus khusus gerbang yang boleh fan-in tak terbatas.
43. Pemilihan konstanta per panjang mungkin membutuhkan bahasa tidak dapat diputus. Uniformitas menyatakan cara efektif membangun rangkaian.
44. Tidak, pertanyaan masih terbuka.
45. Tunjukkan $CIRCUIT\text{-}EVAL\le_{\log}D$, bukan reduksi balik.
46. Ya; harus berada di P dan P-hard melalui reduksi logspace.
47. Setiap anggota P mereduksi ke masalah itu dan NC tertutup terhadap reduksi tersebut. Jadi $P\subseteq NC$, sehingga $P=NC$.
48. Tidak otomatis. Pembuat rangkaian waktu polinomial mungkin memerlukan lebih dari ruang logaritmik. Konvensi uniformitas harus disebutkan.
49. Tiga, karena $2^3=8=v-1$.
50. Enam AND (satu untuk setiap indeks), dan lima OR dalam pohon fan-in dua.
51. Salah; lintasan dari 1 ke 4 perlu tiga busur.
52. Benar, tiga busur tidak melebihi empat.
53. Identitas memungkinkan menambah langkah diam di simpul yang sama, tanpa memerlukan busur asli baru. Karena itu panjang paling banyak dapat diwujudkan sebagai panjang tepat yang lebih besar pada graf yang diperluas.
54. Tidak; notasi orde hanya batas asimtotik, dan faktor $\log v$, konstanta, implementasi serta ukuran prosesor bisa berbeda.
55. Tidak. Derajat ukuran sangat besar dan biaya perangkat dapat membuat algoritme tidak praktis.

## Kunci evaluasi

E1. Tujuh simpul, $W=7$. Tingkat $a,b,c$ satu, $d,e$ dua, $f$ tiga, $g$ empat; span empat. Jadwal dua prosesor: putaran 1 $(a,b)$, putaran 2 $(c,d)$, putaran 3 hanya $e$ (f belum siap), putaran 4 $f$, putaran 5 $g$. Waktu lima. Dapatkah empat? Untuk menyelesaikan dalam empat, $f$ harus pada putaran tiga dan $g$ pada empat. $d,e$ harus selesai paling lambat putaran dua. Semua sumber $a,b,c$ harus selesai pada putaran satu agar kedua $d,e$ dapat selesai pada putaran dua. Tiga sumber tidak muat pada dua prosesor. Jadi lima optimal; batas umum $\max(\lceil7/2\rceil,4)=4$ tidak selalu tercapai.

E2. Batas bawah $\max(\lceil157/7\rceil,23)=23$. Batas atas rakus:

```math
157/7+(6/7)23=(157+138)/7=295/7.
```

Waktu bulat paling banyak 42. Speedup maksimum paling besar $\min(7,157/23)=157/23$ (sekitar 6,826). Efisiensi maksimum paling besar $157/(23\cdot7)=157/161$ (sekitar 0,975). Ini batas, bukan waktu tepat.

E3. Misalkan $f$ putaran penuh dan $u$ tidak penuh. Semua putaran penuh menghabiskan $p$ simpul; maka $f\le W/p$. Pada putaran tidak penuh, semua sumber DAG tersisa dikerjakan. Setiap lintasan terpanjang harus dimulai di sumber, sehingga setelah sumber dihapus, span berkurang setidaknya satu. Maka $u\le S$. Jadi $T_p=f+u\le W/p+S$. Bahkan $W\ge pf+u$, memberi batas tajam $W/p+(1-1/p)S$.

E4. Rantai $r_1\to r_2\to r_3$ dan tiga simpul independen $a,b,c$. Jadwal rakus: $(a,b),(c,r_1),(r_2),(r_3)$, empat putaran. Jadwal $(a,r_1),(b,r_2),(c,r_3)$ selesai tiga putaran. $W=6,S=3$, sehingga setiap jadwal paling sedikit $\max(6/2,3)=3$; jadwal kedua optimal.

E5. Daun $[4,1,2,7,3,1,0,0]$. Tingkat pertama $[5,9,4,0]$, kedua $[14,4]$, akar 18. Sapuan turun memberi awalan eksklusif enam daun pertama $[0,4,5,7,14,17]$. Awalan inklusif $[4,5,7,14,17,18]$. Dua daun tambahan tidak mengubah hasil awal.

E6. Saat simpul menerima $p$ sebagai agregat semua daun sebelumnya, anak kiri memiliki pendahulu sama sehingga menerima $p$. Anak kanan didahului semua daun sebelumnya lalu seluruh anak kiri, sehingga tepat menerima $p\oplus A_L$. Induksi dari akar $p=e$ membuktikan setiap daun memperoleh agregat semua pendahulunya dalam urutan asli. Asosiativitas mengubah kurung tanpa mengubah hasil; komutativitas tidak diasumsikan. Menukar anak kiri dan kanan tidak sah untuk konkatenasi, misalnya $ab\ne ba$.

E7. Gerbang fan-in dua kedalaman $d$ bergantung paling banyak $2^d$ bit (induksi pada kedalaman). AND 129 bit bergantung pada setiap bit, sehingga $2^d\ge129$ dan $d\ge8$. Pohon berimbang dengan identitas satu dapat dilengkapi hingga 256 daun, delapan tingkat; atau gunakan pohon tak sempurna. Batas tercapai.

E8. Setiap gerbang AND/OR besar diganti pohon fan-in dua. Jika ukuran deskripsi rangkaian polinomial, fan-in tiap gerbang polinomial dan jumlah kawat total polinomial; penggantian menambah ukuran $O(r)$ untuk gerbang fan-in $r$, sehingga ukuran keseluruhan tetap polinomial. Kedalaman tiap gerbang pengganti $O(\log n)$; kedalaman keseluruhan $O(\log^4n)$, yaitu $NC^4$. Pembuat logspace dapat menomori simpul internal dan menghitung busur pohon menggunakan indeks $O(\log n)$ bit, sehingga uniformitas tetap terjaga.

E9. Tiga matriks:

```math
B=\begin{pmatrix}
1&1&0&0\\
0&1&1&0\\
0&0&1&1\\
0&0&0&1
\end{pmatrix},
\quad
B^{\odot2}=\begin{pmatrix}
1&1&1&0\\
0&1&1&1\\
0&0&1&1\\
0&0&0&1
\end{pmatrix},
\quad
B^{\odot4}=\begin{pmatrix}
1&1&1&1\\
0&1&1&1\\
0&0&1&1\\
0&0&0&1
\end{pmatrix}.
```

Satu perkalian matriks Boolean membutuhkan $O(v^3)$ gerbang dan depth $O(\log v)$ karena setiap entri menghitung OR atas $v$ AND dan semua entri dihitung paralel. $O(\log v)$ pengkuadratan mencapai batas lintasan sederhana $v-1$. Ukuran total $O(v^3\log v)$ dan depth $O(\log^2 v)$.

E10. P-complete relatif terhadap reduksi logspace adalah status kesulitan bersyarat: jika masalah P-complete berada di NC, penutupan dan inklusi memberi $P=NC$; masalah itu belum terbukti berbeda. Untuk DAG dengan $p$ prosesor, $T_p\ge\max(W/p,S)$, sehingga speedup $W/T_p\le\min(p,W/S)$. Mencapai percepatan 1000 kali memerlukan cukup kerja mandiri dan kondisi model ideal, bukan sekadar adanya 1000 pekerja. Komunikasi, durasi operasi dan biaya jadwal nyata juga harus dihitung.

