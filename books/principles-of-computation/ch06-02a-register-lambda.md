# Bab 6.2 A — Mesin register dan kalkulus lambda

Mesin Turing mengubah simbol pada pita. Apakah komputasi harus selalu digambarkan seperti itu?

Tidak. Kita akan mempelajari dua model yang tampak sangat berbeda.

Model pertama mengubah bilangan asli dalam register. Model kedua mengubah ekspresi dengan aturan substitusi. Keduanya dapat menjalankan komputasi yang sama kuatnya dengan mesin Turing dalam pengertian fungsi yang dapat dihitung.

"Setara" tidak berarti waktu eksekusi, ukuran memori atau rancangan perangkatnya sama.

## PCO06.08 — Mesin register dan mesin penghitung abstrak

### 1. Kotak bilangan dengan tiga perintah

Dalam kegiatan sehari-hari, register dapat berarti catatan. Istilah ini berakar pada gagasan merekam atau mencatat. Register mesin abstrak adalah tempat menyimpan bilangan asli.

Bayangkan beberapa kotak, bukan memori elektronik yang sungguh-sungguh ada.

Setiap kotak dapat menyimpan bilangan asli sebesar apa pun, walaupun selalu berhingga pada setiap saat. Tidak ada batas 32 atau 64 bit dalam definisi model.

Kita memakai tiga bentuk perintah.

| Nama perintah | Dampak |
|---|---|
| INC(R,j) | Tambahkan 1 pada register R; lanjut ke label j |
| DECJZ(R,j,k) | Jika R positif, kurangi 1 dan menuju j; jika nol, biarkan nol dan menuju k |
| HALT | Berhenti |

DECJZ adalah singkatan pengurangan dengan cabang pemeriksaan nol. Operasi ini tidak menghasilkan bilangan negatif.

Label adalah nama suatu perintah. Program memiliki berhingga banyak register dan instruksi, serta setiap target cabang harus berupa label yang ada.

Register fisik biasanya memiliki lebar tetap. Mesin register dalam teori komputasi tidak memiliki pembatas itu. Kedua istilah serupa, tetapi asumsi mereka berbeda.

### 2. Konfigurasi dan jejak

Misalkan ada $r$ register dan program berhingga dengan label $0,\ldots,\ell$.

Konfigurasi terdiri dari label yang akan dikerjakan dan semua isi register.

```math
C=(i,a_0,a_1,\ldots,a_{r-1}).
```

Pada label INC(R_j,k), konfigurasi berubah menjadi:

```math
(i,a_0,\ldots,a_j,\ldots,a_{r-1})
\longrightarrow
(k,a_0,\ldots,a_j+1,\ldots,a_{r-1}).
```

Perintah DECJZ mempunyai dua kasus. Jika $a_j>0$, nilai itu dikurangi satu dan cabang positif diambil. Bila $a_j=0$, nilai tidak berubah dan cabang nol diambil.

Setiap konfigurasi nonakhir menentukan satu konfigurasi berikutnya. Oleh karena itu, program deterministik.

Registernya berhingga banyak, tetapi ruang keadaan tidak berhingga: satu register saja dapat menyimpan seluruh $\mathbb N$. Dengan demikian batas keterjangkauan untuk automata berhingga tidak langsung berlaku.

### 3. Program pertama: memindahkan dan menggandakan

Kita ingin memperoleh $2x$ dari register A yang berisi $x$, dengan B mula-mula nol.

| Label | Perintah |
|---:|---|
| 0 | DECJZ(A,1,3) |
| 1 | INC(B,2) |
| 2 | INC(B,0) |
| 3 | HALT |

Jejak untuk $x=2$:

| Label sebelum eksekusi | A | B |
|---:|---:|---:|
| 0 | 2 | 0 |
| 1 | 1 | 0 |
| 2 | 1 | 1 |
| 0 | 1 | 2 |
| 1 | 0 | 2 |
| 2 | 0 | 3 |
| 0 | 0 | 4 |
| 3 | 0 | 4 |

Perhatikan bahwa invarian hanya perlu dipertahankan pada titik masuk loop, bukan setelah setiap instruksi.

Pada label 0:

```math
2A+B=2x.
```

Satu putaran penuh mengurangi A satu dan menambah B dua, sehingga ruas kiri tidak berubah.

Setiap putaran menurunkan bilangan asli A. Setelah $x$ putaran, A mencapai nol dan label 3 dikunjungi. Dari invarian diperoleh:

```math
B=2x.
```

Jumlah transisi sampai konfigurasi HALT adalah $3x+1$. Kita tidak menghitung HALT sebagai transisi tambahan; konvensi biaya harus dinyatakan.

Program menghancurkan isi A. Ini dapat menjadi masalah apabila nilai awal A masih dibutuhkan.

### 4. Salinan tanpa menghancurkan sumber

Pada model ini, membaca seluruh isi register bukan perintah primitif. Kita dapat memindahkan satu unit berkali-kali, tetapi setelah itu sumber kosong.

Untuk menyalin A ke B dan mempertahankan A, pakai register sementara T. Anggap B dan T kosong.

| Label | Perintah |
|---:|---|
| 0 | DECJZ(A,1,3) |
| 1 | INC(B,2) |
| 2 | INC(T,0) |
| 3 | DECJZ(T,4,5) |
| 4 | INC(A,3) |
| 5 | HALT |

Sesudah tahap pertama, A nol, sedangkan B dan T masing-masing berisi $x$.

Setelah tahap kedua, T kosong dan A dikembalikan ke $x$.

Invarian tahap pertama pada label 0:

```math
A+B=x,\qquad B=T.
```

Invarian tahap pemulihan pada label 3:

```math
A+T=x,\qquad B=x.
```

Masing-masing loop berhenti karena register yang dikurangi menuju nol. Hasil akhirnya $(A,B,T)=(x,x,0)$.

Jika B belum kosong, kita perlu membersihkan B terlebih dahulu:

- DECJZ(B,k,k') dapat mengurangi B sambil kembali ke label k.
- Ketika B mencapai nol, lanjut ke program salin.

Jika T belum kosong, perlakukan T serupa. Tanpa prasyarat tersebut, program tidak memenuhi spesifikasinya.

### 5. Membuat blok operasi lebih besar

Blok adalah kelompok instruksi yang diperlakukan sebagai satu modul untuk kenyamanan. Blok bukan instruksi baru pada mesin teoritis; ia dapat diuraikan menjadi instruksi primitif.

Misalkan kita memiliki blok berikut:

- CLEAR(A): operasi DECJZ berulang hingga A nol.
- TRANSFER(A,B): pindahkan semua unit A ke B, sehingga B bertambah sebesar nilai awal A.
- COPY(A,B,T): salin A ke B dengan T sebagai register sementara kosong.
- TESTZERO(A): periksa DECJZ; pada cabang positif segera pulihkan satu dengan INC, sehingga A tidak berubah.

Dari blok kecil itu, kita dapat menyusun penjumlahan yang mempertahankan masukan.

Ambil masukan A=x, B=y, keluaran C=0, serta register sementara kosong. Salin A ke C. Kemudian salin B ke D dan pindahkan D ke C.

Hasilnya:

```math
A=x,\quad B=y,\quad C=x+y,\quad D=0.
```

Perkalian dapat dibentuk dengan pengulangan penjumlahan. Salin A ke U. Pada awal setiap putaran, jika U positif kurangi U satu. Salin B ke T, pindahkan T ke C. Gunakan register tambahan bagi blok COPY supaya tidak mengubah B.

Pada titik masuk loop:

```math
C=(x-U)y.
```

Ketika U nol, $C=xy$. Semua loop dalam selesai karena nilai awal register mereka berhingga, lalu loop luar menurunkan U. Hasilnya berlaku untuk semua bilangan asli, termasuk nol.

### 6. Pengurangan terpotong, bagi dan sisa

Pengurangan biasa pada bilangan asli bisa menghasilkan nilai di luar $\mathbb N$. Karena itu kita definisikan pengurangan terpotong:

```math
x\mathbin{\dotminus}y=\max(x-y,0).
```

Untuk menghitungnya, salin x dan y ke dua register sementara. Selama keduanya positif, kurangi keduanya satu. Jika salinan x nol terlebih dulu, hasil nol. Jika salinan y nol dulu, sisa salinan x adalah hasil.

Pengujian nol nondestruktif dapat dibuat dengan blok sebelumnya.

Pembagian integer untuk $y>0$ dapat dilakukan dengan pengurangan sebesar y berulang, selama sisa R memenuhi $R\ge y$. Simpan jumlah pengurangan dalam Q.

Pemeriksaan $R\ge y$ dilakukan pada salinan kedua register, agar pemeriksaan gagal tidak merusak sisa asli.

Invarian:

```math
x=Qy+R,\qquad R\ge0.
```

Jika satu pengurangan sah dilakukan, Q bertambah satu dan R berkurang y; invarian tetap berlaku.

Saat loop berhenti:

```math
x=Qy+R,\qquad 0\le R<y.
```

Ini membuktikan Q hasil bagi dan R sisa. Terminasi bergantung pada syarat $y>0$.

Untuk $y=0$, kita harus menentukan konvensi. Dalam aritmetika biasa, pembagian nol tidak didefinisikan. Sebuah model komputasi dapat memilih untuk masuk loop tanpa akhir, melaporkan kesalahan, atau memberikan nilai khusus. Pilihan tersebut harus menjadi bagian spesifikasi. Catatan K8 menggunakan nilai nol sebagai konvensi pembagian integer pada penyebut nol, bukan pernyataan bahwa pembagian matematika oleh nol sah.

### 7. Mengangkat operasi pangkat dan logaritma

Pangkat dua dapat dihitung dengan register C=1 dan register penghitung U=x. Pada setiap putaran, kurangi U dan gandakan C, menggunakan blok perkalian atau transfer unit dengan register sementara.

Invarian:

```math
C=2^{x-U}.
```

Pada U nol, C=$2^x$.

Untuk $x>0$, logaritma integer basis dua adalah $k$ yang memenuhi:

```math
2^k\le x<2^{k+1}.
```

Mulai dari P=1 dan k=0. Selama $2P\le x$, gandakan P dan naikkan k satu. Pengujian menggunakan salinan nilai agar tidak merusak P. Proses berhenti karena $2^k$ melebihi setiap bilangan asli tetap pada suatu k.

Jika $x=0$, tidak ada k yang memenuhi pertidaksamaan. Konvensi total seperti mengembalikan nol adalah pilihan definisi program, bukan nilai logaritma real.

### 8. Mesin register dan mesin Turing

Untuk menerjemahkan program register menjadi mesin Turing, gunakan satu blok unary untuk setiap register, dipisahkan tanda pemisah. Misalnya, konfigurasi tiga register $(2,0,3)$ memiliki pola:

```math
\#11\#\#111\#.
```

Setiap register menempati satu blok. Kosongnya blok berarti nol, bukan akhir pita. Beberapa simbol kosong setelah pembatas akhir adalah pita yang belum dipakai.

Label program disimpan dalam keadaan hingga.

INC mencari blok tujuan, menggeser bagian kanan satu sel ke kanan dengan pemindaian dari ujung, lalu menambahkan 1. DECJZ memeriksa apakah pembatas berurutan; jika tidak, hapus satu 1 lalu geser bagian kanan ke kiri. Mesin kembali ke pembatas awal dan memasuki keadaan yang mengodekan label baru.

Untuk mesin register tetap, jumlah blok dan label tetap. Tiap geseran bekerja pada kata berhingga dan berhenti. Invarian: setiap selesai satu modul, pita mengodekan tepat isi register setelah satu instruksi.

Arah sebaliknya: representasikan pita Turing dengan dua tumpukan (bagian kiri dan kanan kepala) dan satu simbol terkini. Pilih basis $b$ lebih besar dari jumlah simbol pita dan beri kode simbol $1,\ldots,b-1$, termasuk simbol blank. Tumpukan kosong dikodekan 0.

Jika tumpukan bernilai U, *push* digit d di puncak:

```math
U'=bU+d.
```

Jika U positif, *pop* memperoleh digit $U\bmod b$ dan sisanya $\lfloor U/b\rfloor$. Jika U nol, simbol default blank dikembalikan dan tumpukan tetap kosong.

Contoh b=5 dan puncak terdekat digit 3, kemudian 2, kemudian 1:

```math
U=3+2\cdot5+1\cdot25=38.
```

Pop memberi digit 3 dan nilai baru 7, yang mengodekan 2 kemudian 1.

Perkalian basis tetap, pembagian integer, sisa dan salin sudah dapat disusun dari instruksi register. Keadaan Turing dapat disimpan sebagai label program. Tabel transisi berhingga diuraikan menjadi cabang pemeriksaan.

Pada gerakan kepala ke kanan, simbol yang baru ditulis didorong ke tumpukan kiri, lalu kepala menerima hasil pop tumpukan kanan. Gerakan ke kiri melakukan kebalikannya. Bila kepala tidak bergerak, cukup ubah simbol terkini.

Dengan mempertahankan invarian kedua tumpukan dan simbol kini, satu langkah Turing dapat disimulasikan oleh sejumlah instruksi register yang berhingga. Perpanjangan pita ke daerah kosong ditangani oleh pop kosong.

Jadi kedua arah preservasi hasil dan terminasi dapat dibuktikan. Tidak ada klaim jumlah langkah sama; pengodean unary dan angka tumpukan dapat membuat simulasi lambat.

## PCO06.09 — Kalkulus lambda, substitusi dan reduksi beta

### 1. Dari instruksi menuju ekspresi

Mesin register menggunakan perubahan keadaan. Kalkulus lambda menggunakan perubahan ekspresi.

Kata *calculus* berasal dari Latin yang berkaitan dengan batu kecil penghitung. Nama lambda berasal dari huruf Yunani $\lambda$ yang dipakai dalam notasi Church.

Dalam kalkulus lambda murni tak bertipe, bentuk ekspresi dibangun dari tiga aturan saja:

```math
M ::= x \mid (\lambda x.M) \mid (M\,M).
```

Bentuk pertama adalah variabel. Bentuk kedua disebut abstraksi. Bentuk ketiga disebut aplikasi.

Abstraksi $\lambda x.M$ memiliki parameter x dan badan M. Aplikasi $(M\,N)$ mengajukan N sebagai argumen kepada M.

Huruf M dan N pada definisi di atas merupakan metanotasi: masing-masing mewakili suatu term. Kita tidak sedang menambahkan simbol M atau N sebagai operator tertentu ke bahasa.

Aplikasi dikelompokkan ke kiri:

```math
f\,a\,b=(f\,a)\,b.
```

Badan abstraksi meluas ke kanan sejauh mungkin, kecuali dibatasi tanda kurung. Bentuk $\lambda x\,y.M$ menyingkat $\lambda x.(\lambda y.M)$.

### 2. Variabel bebas dan terikat

Term berikut adalah identitas:

```math
I=\lambda x.x.
```

Kemunculan x di badan terikat oleh parameter x. Nama parameter dapat diubah menjadi t tanpa mengubah hubungan pengikatan.

Bandingkan dengan:

```math
\lambda x.x\,y.
```

x terikat tetapi y bebas. Kita tidak dapat sembarang mengubah y menjadi z karena y mungkin memiliki makna dari konteks luar.

Himpunan variabel bebas dihitung secara rekursif:

```math
\begin{aligned}
FV(x)&=\{x\},\\
FV(M\,N)&=FV(M)\cup FV(N),\\
FV(\lambda x.M)&=FV(M)\setminus\{x\}.
\end{aligned}
```

Bila $FV(M)=\varnothing$, term M tertutup.

Contoh:

```math
FV(\lambda x.(x\,z)(\lambda z.z))=\{z\}.
```

z di dalam abstraksi $\lambda z.z$ terikat, tetapi z pada subterm $x\,z$ bebas.

Nama yang sama dapat muncul dengan pengikat berbeda.

```math
\lambda x.(\lambda x.x)\,x.
```

x di badan abstraksi dalam diikat oleh parameter dalam. x sebagai argumen terakhir diikat oleh parameter luar. Kedua pengikat tidak boleh dicampur.

### 3. Ekuivalensi alfa

Huruf alfa adalah nama huruf Yunani pertama. *Konversi alfa* adalah penggantian nama pengikat tanpa mengubah apa yang diikat.

Contoh:

```math
\lambda x.\lambda y.x
=_{\alpha}
\lambda u.\lambda v.u.
```

Tidak benar bahwa semua nama variabel dapat diganti sekaligus.

```math
\lambda x.x\,y
\ne_{\alpha}
\lambda y.y\,y.
```

Pada term pertama y bebas. Pada term kedua tidak ada variabel bebas. Penggantian yang keliru menangkap y.

Penggantian aman menggunakan nama baru yang tidak muncul pada badan term atau argumen yang akan dimasukkan. Nama baru dapat dipilih karena tersedia tak berhingga banyak nama variabel dan setiap term berhingga.

### 4. Substitusi yang menghindari penangkapan

Notasi $M[N/x]$ berarti mengganti kemunculan bebas x dalam M dengan N.

Untuk variabel:

```math
x[N/x]=N,\qquad y[N/x]=y\quad(y\ne x).
```

Untuk aplikasi:

```math
(M_1M_2)[N/x]=(M_1[N/x])(M_2[N/x]).
```

Untuk abstraksi $\lambda y.M$, terdapat tiga kasus.

- Jika y=x, pengikat menghentikan substitusi. Jangan mengganti kemunculan x yang terikat.
- Jika y berbeda dan y tidak bebas dalam N, substitusi bisa masuk ke badan.
- Jika y berbeda tetapi y bebas dalam N, gunakan konversi alfa dengan nama segar terlebih dahulu.

Contoh penting:

```math
(\lambda y.x)[y/x].
```

Kita ingin memasukkan y bebas. Tetapi memasukkan langsung menghasilkan $\lambda y.y$, yang menjadikan y terikat.

Ubah dulu parameter:

```math
\lambda y.x=_{\alpha}\lambda v.x.
```

Lalu:

```math
(\lambda v.x)[y/x]=\lambda v.y.
```

Hasil memiliki y bebas seperti yang seharusnya.

### 5. Reduksi beta dan langkah komputasi

*Redex* adalah singkatan dari *reducible expression*, bagian term yang dapat direduksi. Redex beta merupakan aplikasi suatu abstraksi pada term lain.

Aturan reduksi beta:

```math
(\lambda x.M)\,N\longrightarrow_\beta M[N/x].
```

Pada contoh berikut, substitusi tidak mengandung konflik:

```math
(\lambda x.x\,x)\,a
\longrightarrow_\beta a\,a.
```

Aturan ini menyalin argumen pada dua kemunculan x. Jadi jumlah simbol justru dapat bertambah. "Reduksi" tidak selalu berarti mengecilkan panjang term.

Contoh lain:

```math
(\lambda x.\lambda y.x\,y)\,y
=_{\alpha}
(\lambda x.\lambda z.x\,z)\,y
\longrightarrow_\beta
\lambda z.y\,z.
```

Nama segar z mencegah y bebas ditangkap.

Satu langkah beta dapat dilakukan pada subterm, termasuk di badan abstraksi. Notasi $\longrightarrow_\beta^*$ berarti nol atau lebih langkah.

Konversi beta $=_\beta$ adalah relasi ekuivalensi yang membolehkan reduksi, ekspansi balik dan alfa. Ini lebih umum daripada menyatakan term pertama benar-benar sedang direduksi ke term kedua.

### 6. Bentuk normal dan urutan reduksi

Bentuk normal beta adalah term tanpa redex beta.

Term $\lambda x.x$ adalah bentuk normal. Term $\lambda x.(\lambda y.y)\,x$ bukan bentuk normal, karena di dalam badannya ada redex. Langkah beta menghasilkan identitas.

Pertimbangkan:

```math
\Omega=(\lambda x.x\,x)(\lambda x.x\,x).
```

Reduksi satu-satunya pada term itu menghasilkan $\Omega$ kembali. Jadi term tidak memiliki bentuk normal.

Namun term berikut memiliki bentuk normal a:

```math
(\lambda z.a)\,\Omega
\longrightarrow_\beta a.
```

Kita bisa juga memilih terus mereduksi argumen $\Omega$ dan tidak pernah mencapai a.

Inilah dua hal yang berbeda:

- Ada bentuk normal yang dapat dicapai.
- Semua urutan reduksi berakhir.

Sifat pertama tidak menyiratkan sifat kedua.

Teorema Church–Rosser dalam bentuk konfluensi mengatakan bahwa bila M dapat direduksi dalam banyak langkah menjadi A dan B, ada term C yang dapat dicapai dari kedua A dan B.

```math
M\to_\beta^* A,\quad M\to_\beta^* B
\Longrightarrow
\exists C:\ A\to_\beta^* C,\ B\to_\beta^* C.
```

Konfluensi yang tepat memakai banyak langkah, bukan selalu satu langkah. Ini memperbaiki formulasi informal pada K8 p.62; contoh dapat mempunyai banyak salinan redex setelah kontraksi.

Akibatnya, jika A dan B keduanya bentuk normal, maka keduanya alfa-ekuivalen. Sebab tidak ada redex bagi keduanya untuk bergerak menuju term lain kecuali mengganti nama pengikat.

Kita menggunakan teorema konfluensi sebagai hasil yang dibuktikan dalam teori kalkulus lambda. Pembuktian penuh biasanya menggunakan reduksi paralel; di sini yang kita buktikan adalah akibat keunikan bentuk normal.

Teorema normal-order menyatakan bahwa strategi redex paling luar dan paling kiri mencapai bentuk normal jika bentuk normal ada. Strategi itu dapat masuk ke badan abstraksi; jangan disamakan begitu saja dengan evaluasi *call-by-name* yang berhenti ketika mencapai fungsi.

### 7. Epistemologi model

Lambda term merupakan objek sintaktis. Aturan beta menentukan komputasinya secara formal.

Dalam suatu penerapan, term dapat merepresentasikan fungsi matematika. Tetapi tidak boleh langsung menganggap simbol $\lambda x.M$ sebagai fungsi himpunan tertentu sebelum menyatakan penafsiran yang dipakai.

Aplikasi diri seperti $I\,I$ sah dalam kalkulus lambda tak bertipe dan menghasilkan I. Hal itu bukan izin untuk menerapkan sembarang fungsi set-teoretis pada dirinya jika fungsi tersebut bukan anggota domainnya.

## PCO06.10 — Representasi lambda dan kesetaraan model komputasi

### 1. Bilangan sebagai pengulangan

Bilangan Church adalah representasi bilangan asli dengan fungsi pengulang.

```math
\overline n=\lambda f.\lambda x.f^n(x).
```

Di sini $f^n(x)$ berarti aplikasi f sebanyak n kali, bukan pangkat numerik. Definisi rekursifnya:

```math
f^0(x)=x,\qquad f^{n+1}(x)=f(f^n(x)).
```

Tiga contoh:

```math
\overline0=\lambda f.\lambda x.x,\quad
\overline1=\lambda f.\lambda x.f\,x,\quad
\overline2=\lambda f.\lambda x.f(f\,x).
```

Jika f dan x adalah term tertentu, penerapan $\overline2\,f\,x$ melakukan f dua kali.

### 2. Penerus, jumlah dan perkalian

Definisikan penerus:

```math
S=\lambda n.\lambda f.\lambda x.f(n\,f\,x).
```

Untuk bilangan Church n:

```math
S\,\overline n
\to_\beta^*
\lambda f.\lambda x.f(f^n(x))
=\overline{n+1}.
```

Penjumlahan:

```math
A=\lambda m.\lambda n.\lambda f.\lambda x.m\,f\,(n\,f\,x).
```

A menerapkan f sebanyak n kali, lalu m kali.

```math
A\,\overline m\,\overline n
\to_\beta^*
\lambda f.\lambda x.f^{m+n}(x)
=\overline{m+n}.
```

Perkalian:

```math
P=\lambda m.\lambda n.\lambda f.\lambda x.m\,(n\,f)\,x.
```

Term $n\,f$ merepresentasikan operasi menerapkan f sebanyak n kali. Mengulang operasi itu m kali memberikan $mn$ kali penerapan f.

Dengan demikian $P\,\overline m\,\overline n=_\beta\overline{mn}$. Ini merupakan bukti simbolis, tanpa mengasumsikan operator penjumlahan atau perkalian bawaan.

### 3. Nilai logis dan pasangan

Definisikan dua pemilih:

```math
T=\lambda a.\lambda b.a,\qquad
F=\lambda a.\lambda b.b.
```

T memilih argumen pertama, F memilih kedua. Istilah Boolean merujuk kepada George Boole; dalam model ini nilai logis direpresentasikan melalui tindakan memilih.

Pengujian nol:

```math
Z=\lambda n.n\,(\lambda u.F)\,T.
```

Jika n nol, fungsi $\lambda u.F$ tidak diterapkan dan hasil T. Jika n positif, minimal satu penerapan terjadi dan hasil F.

Pasangan dapat direpresentasikan oleh:

```math
\mathrm{Pair}=\lambda a.\lambda b.\lambda s.s\,a\,b.
```

Proyeksi:

```math
\mathrm{First}=\lambda p.p\,T,\qquad
\mathrm{Second}=\lambda p.p\,F.
```

Uji:

```math
\mathrm{Second}\,
(\mathrm{Pair}\,U\,V)
\to_\beta^*
F\,U\,V
\to_\beta^*
V.
```

Jangan menuliskan pasangan murni $(U\,V)$, sebab itu aplikasi, bukan struktur pasangan. Dengan representasi Pair, pemilih menentukan komponen yang kita minta.

F dan bilangan Church nol kebetulan alfa-ekuivalen. Itu tidak menimbulkan paradoks: interpretasi pasangan, boolean dan bilangan dibedakan berdasarkan konvensi penggunaan.

### 4. Pendahulu dan pengulangan keadaan

Penerus menambah satu aplikasi f. Bagaimana memperoleh pendahulu tanpa operator pengurangan bawaan?

Buat pasangan dua bilangan. Mulai dari:

```math
p_0=\mathrm{Pair}\,\overline0\,\overline0.
```

Definisikan:

```math
G=\lambda p.\mathrm{Pair}\,
(S(\mathrm{First}\,p))\,
(\mathrm{First}\,p).
```

Setiap langkah memindahkan komponen pertama ke posisi kedua dan menaikkan komponen pertama.

| Iterasi | Pasangan bilangan yang diwakili |
|---:|---|
| 0 | (0,0) |
| 1 | (1,0) |
| 2 | (2,1) |
| 3 | (3,2) |

Induksi menunjukkan pasangan setelah n pengulangan mengodekan $(n,\max(n-1,0))$.

Dengan memakai pengulangan Church:

```math
\mathrm{Pred}
=\lambda n.\mathrm{Second}\,(n\,G\,p_0).
```

Hasil pada 0 tetap 0; hasil pada n positif adalah n−1.

Kita memperoleh operasi pengurangan dari struktur pasangan dan pengulangan, bukan dari kemampuan aritmetika yang diselundupkan ke definisi.

### 5. Rekursi, titik tetap dan terminasi

Titik tetap transformasi adalah objek yang tidak berubah di bawah transformasi tersebut. Dalam kalkulus lambda, yang dipakai adalah kesetaraan beta, bukan kesamaan teks secara harfiah.

Kombinator Curry dikenal sebagai:

```math
Y=\lambda f.(\lambda x.f(x\,x))(\lambda x.f(x\,x)).
```

Untuk term tertutup M, ambil nama x yang segar. Definisikan $B=(\lambda x.M(x\,x))(\lambda x.M(x\,x))$.

Maka:

```math
Y\,M\to_\beta B\to_\beta M\,B.
```

Karena $Y\,M=_\beta B$, dengan kongruensi:

```math
Y\,M=_\beta M(Y\,M).
```

Ini adalah persamaan titik tetap. Jangan membacanya sebagai klaim setiap evaluasi berhenti. Y dapat menyebabkan ekspansi tanpa akhir jika strategi memaksa evaluasi argumen rekursif terlalu dini.

Contoh fungsi dengan aturan $h(0)=0$ dan $h(n+1)=h(n)+2$. Tentukan:

```math
J=\lambda r.\lambda n.
(Z\,n)\,\overline0\,
(S(S(r(\mathrm{Pred}\,n)))).
```

Ambil $H=Y\,J$. Dalam urutan normal, H pada nol memilih cabang nol, tanpa mengevaluasi cabang rekursif.

Untuk n positif, pred menghasilkan n−1 dan cabang rekursif terpilih. Induksi pada n membuktikan $H\,\overline n=_\beta\overline{2n}$.

Model ini memberi rekursi tanpa menambahkan nama fungsi yang secara semantik hanya dianggap tersedia. Tetapi titik tetap bukan alat memecahkan setiap masalah yang belum diketahui jawabannya.

### 6. Ketika masukan parsial harus tetap tak terdefinisi

Ambil U yang tidak terdefinisi pada semua argumen, direpresentasikan oleh:

```math
U=\lambda x.\Omega.
```

Ambil K yang selalu menghasilkan nol:

```math
K=\lambda x.\overline0.
```

Komposisi fungsi parsial yang ketat seharusnya tidak terdefinisi jika U tidak menghasilkan nilai. Akan tetapi, bentuk lambda naif:

```math
\lambda x.K(U\,x)
```

dapat menghasilkan nol dengan tidak mengevaluasi argumen U.

Jadi membentuk aplikasi bukan otomatis memelihara semantik fungsi parsial.

Untuk representasi bilangan Church, kita bisa memaksa hasil komputasi tertentu mencapai sebuah bilangan dengan strategi pemeriksaan. Satu konstruksi yang kuat adalah menggunakan bentuk normal sebagai kontrak hasil dalam penerjemah: jalankan reduksi sampai bentuk normal, pastikan bentuknya bilangan Church yang sah, kemudian teruskan. Jika suatu langkah tidak pernah selesai, komputasi terjemahan juga tidak selesai.

Dalam bukti lambda-definability murni, diperlukan konstruksi ketat untuk komposisi parsial atau normal form Kleene. Kita tidak mengklaim bahwa semua term nonnormal tak tentu tetap nonnormal setelah sembarang aplikasi. Contoh kontra:

```math
(\lambda x.x\,\Omega)(\lambda z.a)
\to_\beta^* a.
```

Term fungsi awal $\lambda x.x\,\Omega$ tidak mempunyai bentuk normal penuh karena $\Omega$ tetap berada di bawah binder, tetapi aplikasi ke pemilih yang mengabaikan argumen dapat menghapus masalah.

Ini adalah alasan penting membedakan kontrak fungsi parsial dari kemiripan sintaksis. K8 pp70–74 membahas masalah ini; pembuktian lengkap representasi fungsi parsial meminta kehati-hatian.

### 7. Kesetaraan formal

Untuk fungsi parsial $f:\mathbb N^k\rightharpoonup\mathbb N$, definisikan representasi lambda yang tepat: term tertutup R memenuhi

- Jika $f(x_1,\ldots,x_k)=y$, aplikasi R pada bilangan Church input mempunyai bentuk normal $\overline y$ hingga alfa.
- Jika fungsi tidak terdefinisi, aplikasi itu tidak mempunyai bentuk normal beta.

Teorema representasi menyatakan bahwa fungsi parsial yang dapat dihitung oleh mesin Turing tepat sama dengan fungsi parsial yang dapat didefinisikan oleh lambda dalam pengertian tersebut.

Kita dapat melihat arah lambda ke mesin: term adalah pohon sintaksis berhingga. Simpan pohon, label variabel, struktur binder, dan lakukan pencarian redex normal-order. Substitusi menghindari penangkapan dapat dihitung karena setiap pohon berhingga dan kita dapat memilih nama segar.

Penerjemah berhenti bila bentuk normal ditemukan, dan membaca bilangan Church hasilnya. Jika tidak ada bentuk normal, normal-order tidak dapat menyelesaikan reduksi. Dengan representasi yang memenuhi spesifikasi di atas, ini memberikan fungsi parsial yang sama.

Untuk arah sebaliknya, teori komputabilitas menyatakan bahwa primitive recursion dan minimisasi membangun kelas fungsi parsial rekursif; kelas ini sama dengan fungsi mesin Turing. Lambda dapat merepresentasikan fungsi dasar, komposisi ketat, rekursi dan pencarian. Bab lanjutan akan membahas kelas rekursif secara formal.

Model Church, Turing, dan register merupakan model matematika yang berbeda. Kesetaraan kelas fungsi adalah teorema antara definisi formal.

Tesis Church–Turing menyatakan bahwa gagasan informal prosedur efektif dicakup model formal tersebut. Karena sisi "efektif" adalah gagasan informal, tesis itu bukan teorema dalam arti persamaan antara dua kelas yang sudah didefinisikan formal. K8 menamai pernyataannya sebagai Theorem 17; kita mempertahankan perbedaan epistemik yang tepat.

Kesetaraan formal tidak membuktikan semua fenomena fisik dapat disimulasikan dengan efisiensi sama. Itu merupakan pertanyaan lain, yang akan dibahas pada Bab 11.

## Latihan berjenjang

### Mesin register

1. Apa beda register teori dengan register lebar tetap?
2. Jalankan program pengganda saat A=0, B=0.
3. Jalankan saat A=3, B=0; berapa transisi sampai HALT?
4. Jika B awal 4 dan A=2, berapa B akhir program pengganda?
5. Buat program CLEAR(X).
6. Buat program TRANSFER(X,Y) dengan dua instruksi nonakhir.
7. Bagaimana membuat pengujian X positif tanpa mengubah X?
8. Mengapa COPY memakai T yang harus kosong?
9. Tentukan konfigurasi akhir COPY untuk A=4, B=T=0.
10. Hitung penjumlahan 5+8 dengan invarian transfer salinan.
11. Pada perkalian 3 kali 4, tulis pasangan (U,C) di setiap titik masuk loop.
12. Hitung $2\dotminus5$ dan $8\dotminus3$.
13. Bagi 17 oleh 5, tulis jejak (Q,R).
14. Mengapa pemeriksaan komparasi perlu salinan?
15. Hitung pangkat dua dengan x=4.
16. Hitung logaritma integer basis dua dari 19.
17. Dekode tumpukan basis lima U=38.
18. Push digit 4 ke tumpukan U=7 basis lima.
19. Apakah nol selalu dapat digunakan sebagai digit asli dengan kode tumpukan tersebut?
20. Program label 0 INC(A,0). Apakah ia menghitung fungsi total?

### Kalkulus lambda

21. Kelompokkan a b c d.
22. Kelompokkan $\lambda x\,y.x\,y$ secara lengkap.
23. Tentukan $FV(\lambda x.(x\,z)(\lambda z.z))$.
24. Tentukan $FV((\lambda a.a\,b)(\lambda b.b))$.
25. Apakah $\lambda x.\lambda y.x$ dan $\lambda p.\lambda q.p$ alfa-ekuivalen?
26. Apakah $\lambda x.x\,a$ dan $\lambda a.a\,a$ alfa-ekuivalen?
27. Ganti pengikat luar dalam $\lambda x.(\lambda x.x)x$ menjadi z.
28. Hitung $(\lambda y.x)[y/x]$ secara aman.
29. Hitung $(\lambda x.x\,a)[b/x]$.
30. Reduksi $(\lambda x.x\,x)(\lambda z.z)$ sampai bentuk normal.
31. Reduksi $(\lambda x.\lambda y.x)y$ tanpa menangkap variabel.
32. Reduksi $(\lambda x.\lambda y.y)(a\,b)$.
33. Apakah $\lambda x.(\lambda y.y)x$ bentuk normal?
34. Tunjukkan satu langkah dari $\Omega$.
35. Jelaskan mengapa $(\lambda t.b)\Omega$ memiliki bentuk normal tetapi dapat direduksi tanpa henti.
36. Berikan contoh term dengan dua redex yang keduanya dapat berakhir pada bentuk normal sama.
37. Apa yang dapat disimpulkan tentang dua bentuk normal dari satu term?
38. Apakah satu langkah beta harus memperpendek term?
39. Apa perbedaan reduksi beta dan konversi beta?
40. Mengapa aplikasi diri tidak melanggar sintaks lambda tak bertipe?

### Representasi dan kesetaraan

41. Tulis bilangan Church 3.
42. Hitung $S\,\overline3$.
43. Hitung $A\,\overline2\,\overline4$.
44. Hitung $P\,\overline3\,\overline2$.
45. Hitung $Z\,\overline0$ dan $Z\,\overline2$.
46. Hitung $\mathrm{First}(\mathrm{Pair}\,X\,Y)$.
47. Temukan $\mathrm{Pred}\,\overline4$ menggunakan jejak pasangan.
48. Mengapa F dapat memiliki bentuk lambda yang sama dengan bilangan nol tanpa berarti kedua konsep identik?
49. Mengapa lambda komposisi K(U x) tidak selalu merepresentasikan komposisi parsial?
50. Dalam model Turing dan register yang setara, apakah batas waktu satu langkah harus sama?

## Evaluasi

E1. Buktikan program pengganda mencapai B=2x dan berhenti; hitung transisi.

E2. Buktikan blok COPY dengan dua invarian, dan sebutkan prasyaratnya.

E3. Buktikan bahwa hasil bagi/sisa 23 oleh 4 diperoleh oleh konstruksi loop, termasuk terminasi.

E4. Tunjukkan penyimpanan tumpukan basis lima untuk urutan puncak 4,1,3, lalu pop dan push 2. Jelaskan mengapa representasi blank harus konsisten.

E5. Hitung $FV((\lambda x.\lambda y.x\,z)(\lambda z.y\,z))$, lalu lakukan satu reduksi beta dengan nama segar.

E6. Tunjukkan konfluensi pada contoh $(\lambda x.x)((\lambda y.y)a)$ dengan dua urutan; mengapa contoh bukan bukti teorema umum?

E7. Dengan memakai definisi A dan P, buktikan untuk setiap m,n bahwa representasi hasil jumlah dan kali benar.

E8. Reduksi uji nol dan pendahulu bilangan Church 3; jelaskan kontrak pada nol.

E9. Buktikan $Y\,M=_\beta M(Y\,M)$ untuk term tertutup M. Apakah ini menjamin normalisasi?

E10. Jelaskan tiga pernyataan terpisah: kesetaraan mesin Turing dan register, kesetaraan lambda dan fungsi parsial, serta tesis Church–Turing. Berikan satu batas yang tidak dapat ditarik dari kesetaraan itu.

## Pembahasan latihan

1. Register teori tidak memiliki batas kapasitas tetap pada satu waktu; register fisik memiliki sejumlah bit.
2. Satu DECJZ mengambil cabang nol ke 3, A=B=0.
3. A habis dan B=6. Ada $3\cdot3+1=10$ transisi.
4. B bertambah 4 menjadi 8; invarian harus memasukkan B awal.
5. Label 0 DECJZ(X,0,1), label 1 HALT.
6. Label 0 DECJZ(X,1,2); label 1 INC(Y,0); label 2 HALT.
7. DECJZ memeriksa; pada cabang positif INC kembali ke nilai lama sebelum lanjut. Cabang nol langsung lanjut ke label lain.
8. T dipindahkan kembali ke A. Jika T semula bukan nol maka A akhir akan terlalu besar.
9. (4,4,0).
10. Salinan A menghasilkan C=5; salinan B=8 dipindahkan unit demi unit. Invarian C+D=13, akhir C=13.
11. (3,0),(2,4),(1,8),(0,12).
12. 0 dan 5.
13. (0,17),(1,12),(2,7),(3,2); akhir Q=3, R=2.
14. Membandingkan dengan pengurangan dapat mengosongkan satu atau kedua register. Salinan melindungi masukan asli jika perbandingan gagal.
15. C berturut turut 1,2,4,8,16; akhir 16.
16. $2^4=16\le19<32=2^5$; hasil 4.
17. Digit puncak 3, selanjutnya 2, terakhir 1.
18. $5\cdot7+4=39$.
19. Tidak dengan aturan ini, karena kode 0 dicadangkan untuk tumpukan kosong dan digit 0 terdepan dapat hilang dalam encoding. Gunakan kode 1 sampai b−1.
20. Tidak; selalu menuju label 0 dan bertambah terus. Tidak ada hasil halting.
21. $((a\,b)\,c)\,d$.
22. $\lambda x.(\lambda y.(x\,y))$.
23. $\{z\}$.
24. $\{b\}$; b bebas pada term kiri, terikat pada term kanan.
25. Ya, pola pengikatan sama.
26. Tidak: term pertama a bebas, kedua tertutup.
27. $\lambda z.(\lambda x.x)z$.
28. $\lambda v.y$ dengan v segar.
29. $\lambda x.x\,a$, sebab kemunculan x di badan terikat, bukan bebas.
30. $(\lambda z.z)(\lambda z.z)\to_\beta\lambda z.z$.
31. $\lambda v.y$, v segar setelah alfa.
32. $\lambda y.y$.
33. Tidak; redex dalam badan memberi $\lambda x.x$.
34. $\Omega\to_\beta\Omega$.
35. Redex luar memberi b; memilih terus redex dalam $\Omega$ akan mengulang term.
36. Contoh $(\lambda x.x)((\lambda z.z)b)$, kedua urutan mencapai b.
37. Keduanya alfa-ekuivalen oleh Church–Rosser; ini tidak menyatakan semua urutan mencapai bentuk normal.
38. Tidak; substitusi bisa menyalin argumen lebih dari sekali.
39. Reduksi adalah kontraksi ke depan, konversi merupakan ekuivalensi termasuk langkah balik dan alfa.
40. Sintaks membolehkan aplikasi antara dua term apa pun; tidak ada aturan tipe yang melarang.
41. $\lambda f.\lambda x.f(f(f\,x))$.
42. $\overline4$.
43. $\overline6$, karena f diterapkan 4 kemudian 2 kali.
44. $\overline6$, karena tiga kali pengulangan dua aplikasi.
45. T dan F.
46. X, setelah pemilih T memilih argumen pertama.
47. Pasangan (0,0),(1,0),(2,1),(3,2),(4,3); proyeksi kedua memberi $\overline3$.
48. Arti diberikan oleh konteks representasi dan operasi yang diharapkan, bukan bentuk simbol saja.
49. K dapat mengabaikan argumen sehingga K(U x) mengeluarkan nol meskipun U x tak terdefinisi sebagai fungsi parsial.
50. Tidak. Satu instruksi dapat memerlukan banyak langkah simulasi.

## Pembahasan evaluasi

E1. Pada label 0, $2A+B=2x$. Satu putaran mengurangi A satu dan menambah B dua, sehingga invariant dipertahankan. A bilangan asli menurun sampai nol, lalu cabang HALT. Dari invariant B=2x. Setiap putaran tiga transisi dan cabang nol satu, sehingga $3x+1$.

E2. B=T=0 dan A=x semula. Pada label 0, $A+B=x$ dan B=T; satu putaran menjaga dua kesamaan. Setelah A nol, B=T=x. Pada label 3, $A+T=x$, B=x; setiap putaran mengurangi T dan menambah A. T mencapai nol, sehingga A=B=x dan T=0. Register sumber, tujuan dan sementara berbeda. Jika B atau T tidak nol, bersihkan terlebih dahulu.

E3. Invarian $23=4Q+R$. Awal (0,23), lalu (1,19),(2,15),(3,11),(4,7),(5,3). R turun empat setiap putaran, jadi terminasi. R akhir 3 kurang dari 4; Q=5 dan R=3. Komparasi dilakukan pada salinan agar R tetap tepat.

E4. Nilai $4+1\cdot5+3\cdot25=84$. Pop menghasilkan 4 dan nilai 16, yang mengodekan (1,3). Push 2 menghasilkan $5\cdot16+2=82$. Jika tumpukan habis, pop mengembalikan kode blank tetapi nilai tumpukan tetap nol. Kode blank sendiri dapat disimpan sebagai digit nonnol dalam tumpukan.

E5. Pada aplikasi, FV gabungan. Term kiri memiliki z bebas; term kanan memiliki y bebas. Jadi FV adalah $\{y,z\}$. Nama y pada pengikat dalam term kiri diganti dengan v segar: $(\lambda x.\lambda v.x\,z)(\lambda z.y\,z)$. Reduksi luar memberi $\lambda v.(\lambda z.y\,z)\,z$. Kedua y dan z bebas tetap bebas pada hasil, sedangkan z di badan abstraksi dalam tetap terikat.

E6. Urutan luar: $(\lambda x.x)((\lambda y.y)a)\to_\beta(\lambda y.y)a\to_\beta a$. Urutan dalam: $(\lambda x.x)((\lambda y.y)a)\to_\beta(\lambda x.x)a\to_\beta a$. Hanya satu contoh; teorema Church–Rosser mengkuantifikasi semua term dan semua reduksi panjang yang mungkin. Contoh tidak membuktikan kuantor universal.

E7. Dengan definisi iterasi, $A\overline m\overline n$ sama beta dengan $\lambda f.\lambda x.f^m(f^n(x))$. Induksi pada m memberi $f^{m+n}(x)$. Untuk P, tiap aplikasi $n\,f$ mengulangi f n kali. Induksi pada m memberi total nm kali; basis m=0 memberi x. Jadi hasil tepat bilangan Church jumlah dan kali.

E8. Z pada nol tidak menerapkan fungsi konstan F, memberi T; pada 3 mengulang tiga kali, hasil F setelah pertama dan tetap F. Pred mengulang G tiga kali dari pasangan (0,0) menghasilkan (1,0),(2,1),(3,2). Proyeksi kedua memberi 2. Pada nol tidak ada pengulangan, proyeksi kedua 0.

E9. Dengan nama segar x, $Y M$ mereduksi ke B, dengan $B=(\lambda x.M(x\,x))(\lambda x.M(x\,x))$. Reduksi berikut memberi M B. Karena B beta-ekuivalen dengan YM, kongruensi memberi $Y M=_\beta M(Y M)$. Tidak menjamin adanya bentuk normal; contoh M=I membentuk ekspansi yang berulang, dan bila M mengembalikan $\Omega$, bentuk normal tidak ada.

E10. Pertama adalah teorema simulasi formal dua arah dengan kode konfigurasi dan invarian. Kedua adalah teorema bahwa fungsi parsial yang dapat dihitung tepat sama dengan yang lambda-definable dengan kontrak bentuk normal. Ketiga adalah tesis bahwa prosedur efektif informal dicakup model tersebut, bukan teorema antara dua kelas yang sama-sama didefinisikan matematis. Ketiganya tidak memberi jaminan biaya yang sama, perangkat tak terbatas fisik, atau adanya algoritma untuk setiap fungsi matematika.

## Rujukan dan batas cakupan

- K8 Andrew Pitts dan Tobias Kohn, [*Computation Theory*, 29 Desember 2020](https://www.cl.cam.ac.uk/teaching/2021/CompTheory/comt-notes.pdf), Ch2 pp17–22, Ch6 pp40–42, Ch9 pp55–66, Ch10 pp67–74 dibaca actual. Perintah register, fungsi parsial, simulasi dua arah, substitusi, konfluensi, normal-order, numerals Church, pasangan, Y, dan batas komposisi parsial. Formulasi informal konfluensi satu-langkah pada p62 dan label Theorem 17 untuk tesis disesuaikan; contoh naif komposisi parsial tidak digunakan sebagai bukti yang salah.
- Nama operasi standar INC, DECJZ, Church numerals, Church–Rosser dan Curry Y merupakan istilah matematika konvensional. Jejak, program pengganda, bukti invariant, basis tumpukan dan soal dibuat orisinal. Blok transfer/salin, pasangan, dan kombinator adalah konstruksi standar yang diberi atribusi sumber.
- Bukti lengkap Church–Rosser, standardisasi dan representasi fungsi parsial dinyatakan sebagai teorema, bukan diklaim dibuktikan penuh di sini. Konstruksi rekursi/minimisasi dipelajari lebih lanjut di Bab 6.2 B.
