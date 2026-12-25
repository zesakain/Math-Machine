# Bab 3.1 — Logika diskret, graf transisi dan bukti kebenaran mesin

Satu jejak yang benar tidak membuktikan semua jejak benar. Komputasi yang akan dipakai untuk persoalan umum harus diperiksa terhadap seluruh domain masukan sah. Kita akan mengubah pertanyaan tersebut menjadi logika, relasi, graf, dan pembuktian.

Prasyaratnya ialah himpunan, fungsi, logika dasar dan induksi dari lima domain matematika. Kita tidak mengulang seluruh matematika diskret. Fokus sekarang ialah menyatakan dan membuktikan sifat komputasi; teori graf, penghitung kombinatorial dan aritmetika diskret yang lebih luas disimpan untuk domain selanjutnya.

## PCO03.01 — Proposisi, predikat dan kondisi transisi

**Proposisi** adalah pernyataan yang dapat bernilai benar atau salah. Contoh pada mesin penghitung: $P$ menyatakan keadaan sekarang adalah nol. Nilai $P$ dapat berubah ketika keadaan berubah, tetapi pada satu keadaan tertentu nilai kebenarannya tertentu.

**Predikat**, dari Latin *praedicatum* (sesuatu yang dinyatakan tentang subjek), adalah pernyataan dengan parameter, misalnya $P(q)$ berarti keadaan $q$ bernilai genap. Setelah parameter diberikan, kita memperoleh proposisi.

Gunakan nilai logis 1 untuk benar, 0 untuk salah. Operator utama:

| P | Q | AND | OR inklusif | XOR | P menyiratkan Q |
|---:|---:|---:|---:|---:|---:|
| 0 | 0 | 0 | 0 | 0 | 1 |
| 0 | 1 | 0 | 1 | 1 | 1 |
| 1 | 0 | 0 | 1 | 1 | 0 |
| 1 | 1 | 1 | 1 | 0 | 1 |

NOT menukar dua nilai. AND meminta kedua kondisi, OR inklusif meminta sedikitnya satu, dan XOR meminta tepat satu. Implikasi $P\Rightarrow Q$ hanya salah jika P benar tetapi Q salah. Ini sesuai peran implikasi sebagai kondisi yang harus dipenuhi saat premis benar; premis salah tidak memberi klaim baru tentang Q.

Contoh: sebuah aturan hanya boleh mengubah data jika masukan sah dan mesin sedang siap. Tetapkan predikat $S$ dan $V$. Kondisi izin $S\land V$ bernilai satu hanya pada baris keduanya bernilai satu.

Suatu formula **valid** adalah benar pada semua penugasan variabel. **Satisfiable** berarti mempunyai sekurangnya satu penugasan yang membuat formula benar. Formula $P\land\neg P$ tidak dapat dipenuhi. Formula $P\lor\neg P$ valid dalam logika klasik. Formula $P\land Q$ dapat dipenuhi tetapi tidak valid.

Dua formula ekuivalen jika tabel kebenarannya sama untuk semua masukan. Dapat dibuktikan bahwa

```math
P\Rightarrow Q\ \equiv\ \neg P\lor Q.
```

Periksa empat baris: keduanya salah hanya pada pasangan $(1,0)$. Implikasi terbalik $Q\Rightarrow P$ tidak selalu ekuivalen; pasangan $(0,1)$ menjadi penyangkal.

### Disjungsi dan konjungsi normal

Setiap fungsi Boolean dengan $n$ variabel memiliki tabel berhingga $2^n$ baris. Kita dapat membangun formula dengan menggabungkan setiap baris bernilai benar menggunakan OR. Untuk setiap baris, bentuk AND yang menyatakan seluruh nilai variabel pada baris tersebut. Formula itu benar tepat pada penugasan itu.

Contoh fungsi XOR untuk dua variabel mempunyai baris benar $(0,1)$ dan $(1,0)$. Bentuk normal disjungtif atau DNF:

```math
(\neg P\land Q)\lor(P\land\neg Q).
```

Sebaliknya, setiap baris salah dapat dilarang dengan OR yang salah tepat pada baris tersebut; gabungkan menggunakan AND. Untuk XOR baris salah adalah $(0,0)$ dan $(1,1)$, maka CNF:

```math
(P\lor Q)\land(\neg P\lor\neg Q).
```

Bukti konstruksi mencakup semua baris. Jika tabel selalu salah, DNF kosong diperlakukan sebagai konstanta 0; jika selalu benar, CNF kosong sebagai 1. Ini konvensi identitas OR dan AND yang tepat.

Tabel kebenaran memberi prosedur keputusan berhingga bagi formula proposisional, tetapi biayanya tumbuh eksponensial dalam jumlah variabel. Fakta adanya prosedur belum menyatakan ia efisien. Bab kompleksitas akan membedakan kedua hal itu.

K6 Lehman–Leighton–Meyer, *Mathematics for Computer Science*, §3.3–3.4 hlm.49–53, memberi definisi ekuivalensi/validitas/pemenuhan dan konstruksi bentuk normal. Contoh perizinan dan XOR di sini ditulis sendiri.

## PCO03.02 — Relasi, kuantor dan komposisi

### Kondisi semua keadaan atau satu keadaan?

Kuantor universal $\forall q$ berarti untuk setiap $q$ pada domain, sedangkan kuantor eksistensial $\exists q$ berarti terdapat sekurangnya satu $q$. Ketika menguji mesin, satu contoh yang mencapai keadaan tertentu membuktikan kemungkinan. Untuk menyatakan semua jejak aman, satu contoh tidak cukup.

Misalkan terdapat dua keadaan sah A dan B dan dua input $x,y$. Klaim bahwa setiap keadaan memiliki sedikitnya satu input yang mempertahankan keadaan ditulis

```math
\forall q\ \exists a:\ \delta(q,a)=q.
```

Klaim bahwa ada satu input yang mempertahankan semua keadaan ditulis

```math
\exists a\ \forall q:\ \delta(q,a)=q.
```

Kedua klaim berbeda. Jika x mempertahankan A dan menukar B ke A, sedangkan y mempertahankan B dan menukar A ke B, klaim pertama benar dan kedua salah.

Negasi $\forall q\,P(q)$ adalah $\exists q\,\neg P(q)$. Negasi $\exists q\,P(q)$ adalah $\forall q\,\neg P(q)$. Maka untuk menyangkal klaim bahwa semua transisi memenuhi suatu kondisi, cukup satu pasangan keadaan dan input sah yang melanggar.

### Relasi dan fungsi

Relasi biner antara himpunan $X,Y$ adalah subset $R\subseteq X\times Y$. Kita menulis $xRy$ jika $(x,y)\in R$. Fungsi total merupakan relasi khusus yang memasangkan setiap unsur domain dengan tepat satu keluaran.

Transisi tidak selalu merupakan fungsi tunggal. Contoh relasi $R=\{(A,B),(A,C),(B,C)\}$. Dari A ada dua alternatif. Relasi ini tidak merupakan fungsi total dari $\{A,B,C\}$ karena A punya dua keluaran dan C tidak punya keluaran.

Relasi pada satu himpunan dapat memiliki beberapa sifat.

- Refleksif: $qRq$ untuk setiap q.
- Simetris: $qRr$ mengakibatkan $rRq$.
- Transitif: $qRr$ dan $rRs$ mengakibatkan $qRs$.

Relasi ekuivalensi memenuhi ketiganya. Sebagai contoh, dua bilangan memiliki sisa sama modulo 3 jika selisihnya kelipatan 3. Refleksivitas berasal dari selisih nol, simetri dari membalik tanda, dan transitivitas dari penjumlahan kelipatan tiga.

Kelas ekuivalensi mempartisi himpunan, karena setiap unsur berada pada kelasnya sendiri; jika dua kelas beririsan, simetri dan transitivitas membuat kedua kelas sama. Ini dasar formal pemetaan abstraksi banyak-ke-satu dari Bab 2.

### Komposisi

Untuk $R\subseteq X\times Y$ dan $S\subseteq Y\times Z$, komposisi $S\circ R$ didefinisikan oleh

```math
(x,z)\in S\circ R\quad\Longleftrightarrow\quad
\exists y\in Y:\ (x,y)\in R\land(y,z)\in S.
```

Jika $R$ mewakili satu langkah, $R\circ R$ mewakili dua langkah. Tidak harus kedua langkah memakai keadaan perantara sama untuk semua pasangan; definisinya mempunyai kuantor eksistensial.

Komposisi asosiatif. Untuk tiga relasi, baik $(T\circ S)\circ R$ maupun $T\circ(S\circ R)$ berarti terdapat dua keadaan perantara yang menghubungkan seluruh tiga langkah. Kedua ekspansi memiliki syarat identik.

K6 §3.6 hlm.58–60 mengenai kuantor serta §9.4, khususnya definisi komposisi relasi hlm.326–327, dan §9.10 hlm.341–343 mendasari pembahasan ini. Kita menggunakan relasi untuk transisi dan memperkenalkan sifatnya tanpa mengklaim seluruh teori relasi di sini selesai.

## PCO03.03 — Graf berarah, jalur dan keterjangkauan

**Graf** dalam konteks diskret bukan grafik fungsi numerik. Ia terdiri dari simpul dan sisi. Graf berarah, atau *digraph*, mempunyai sisi berurutan $(u,v)$ yang bermakna arah dari u ke v. Istilah terkait berasal dari Yunani *graphein*, menulis/menggambar; makna formalnya ditentukan struktur simpul dan sisi.

Tulis $G=(V,E)$, $E\subseteq V\times V$. Untuk model mesin, V adalah keadaan dan E adalah transisi yang diizinkan (dengan label input jika diperlukan).

Ambil simpul A,B,C,D dengan sisi A→B, A→C, B→C, C→B, C→D. Dari A kita dapat mencapai D melalui A→C→D; dari D tidak ada transisi keluar.

Sebuah *walk* adalah urutan simpul yang setiap pasangan bertetangga mengikuti sisi berarah. Panjangnya jumlah sisi, bukan jumlah simpul. *Path* sederhana adalah walk tanpa simpul berulang. A→B→C→B→C→D adalah walk tetapi bukan path sederhana. Satu simpul sendiri adalah jalur panjang nol.

Siklus adalah walk tertutup positif yang tidak mengulang simpul lain selain awal/akhir. C→B→C adalah siklus panjang dua. Simpul dengan sisi ke dirinya sendiri mempunyai siklus panjang satu.

### Jalan terpendek

Jika v dapat dicapai dari u, ada walk dengan panjang minimum karena panjang merupakan bilangan bulat nonnegatif. Jika walk terpendek mengulang simpul, hapus bagian antara dua kunjungan pada simpul sama; bagian sebelum dan sesudah tetap dapat digabung. Walk lebih pendek tetap sah, kontradiksi.

Jadi untuk graf berhingga dengan $N$ simpul, bila v dapat dicapai dari u, ada path sederhana panjang paling besar $N-1$ (kasus u=v panjang nol). Ini tidak berarti semua eksekusi berhenti setelah $N-1$ langkah; sebuah mesin dapat mengulang siklus arbitrer.

### Representasi matriks

Urutan A,B,C,D memberi matriks ketetanggaan

```math
M=\begin{pmatrix}
0&1&1&0\\
0&0&1&0\\
0&1&0&1\\
0&0&0&0
\end{pmatrix}.
```

Entri $(M^k)_{ij}$ menghitung jumlah walk panjang tepat k dari simpul i ke simpul j. Bukti induksi: k=1 langsung dari definisi. Untuk k+1, setiap walk mempunyai satu simpul sebelum langkah terakhir; jumlahkan jumlah walk panjang k yang tiba pada simpul perantara dikalikan kemungkinan sisi terakhir. Itu tepat perkalian matriks.

Untuk k=0, $M^0=I$ mewakili satu walk kosong dari setiap simpul ke dirinya sendiri. Jangan menyamakan jumlah walk dengan jumlah path sederhana; pengulangan simpul boleh terjadi.

K6 §9.2–9.4 hlm.320–327 memberikan konsep walk, path, penghapusan siklus pada minimum, matriks ketetanggaan dan relasi. Graf di atas serta semua jejak dibuat baru.

## PCO03.04 — Pencarian keadaan yang dapat dijangkau

### Menjaga himpunan yang telah ditemukan

Untuk graf berhingga, mulai dari keadaan $q_0$. Definisikan $S_0=\{q_0\}$. Untuk tiap tahap,

```math
S_{k+1}=S_k\cup\{r:\exists q\in S_k,\ (q,r)\in E\}.
```

Setiap tahap menambahkan simpul yang dapat ditempuh satu langkah lagi. Dengan induksi, $S_k$ adalah tepat himpunan keadaan yang mempunyai walk panjang paling banyak k dari $q_0$.

Bukti: untuk k=0 hanya keadaan awal. Untuk langkah induksi, anggota lama mempunyai walk panjang paling banyak k, anggota baru dicapai dengan menambah satu sisi sehingga panjang paling banyak k+1. Sebaliknya, suatu walk panjang maksimal k+1 sudah berada di $S_k$ jika panjangnya paling banyak k, atau ujung langkah terakhir sebelumnya berada di $S_k$.

Karena $S_k\subseteq S_{k+1}$ dan V berhingga, jika tidak ada tambahan baru, seluruh keadaan terjangkau telah ditemukan. Jika selalu ada tambahan, paling banyak $N-1$ tahap perlu memperbesar himpunan sejak keadaan awal. Posisi tak terdaftar tidak dapat dicapai.

### Contoh jejak

Gunakan graf di bagian 3.3.

| Tahap | Himpunan ditemukan |
|---:|---|
| 0 | A |
| 1 | A, B, C |
| 2 | A, B, C, D |
| 3 | A, B, C, D |

Dari D, tidak ada tambahan dari awal, sehingga hanya D dapat dicapai. Dari B terdapat B,C,D, tetapi bukan A. Graf berarah tidak otomatis simetris.

Metode ini ialah bentuk sederhana **pencarian melebar** (breadth-first search, BFS) jika disusun menggunakan antrean dan menandai simpul saat ditemukan. Antrean memastikan lapisan yang lebih dekat diproses dahulu. Untuk graf tanpa bobot, lapisan pertama di mana simpul ditemukan memberi panjang walk terpendek. Bukti dari identitas $S_k$ di atas, bukan sekadar dari nama algoritma.

Pada graf tak berhingga, prosedur dapat tidak selesai meski setiap tahap menghasilkan himpunan berhingga. Misalnya keadaan bilangan asli dengan sisi $n\to n+1$. Dari 0 setiap bilangan dapat dicapai, tetapi tidak ada satu tahap berhingga yang memuat seluruh bilangan. Jadi argumen berhenti membutuhkan keberhinggaan atau syarat tambahan.

K6 §5.4 dan §9.2 mendasari definisi keterjangkauan dan path minimum. Algoritma penutupan di sini diturunkan sendiri; pembandingan biaya BFS akan diperluas kemudian.

## PCO03.05 — Invarian dan bukti keselamatan

**Invarian**, dari unsur *in-* yang meniadakan dan *variant* (berubah), adalah sifat yang dipertahankan. Dalam bukti mesin, kita membedakan kondisi yang benar pada setiap keadaan terjangkau dari kondisi yang terbukti terpelihara oleh seluruh transisi pada domain relevan.

Prinsip invarian:

Jika predikat $I(q_0)$ benar pada keadaan awal, dan untuk setiap transisi sah $q\to r$ berlaku $I(q)\Rightarrow I(r)$, maka $I$ benar pada setiap keadaan yang dapat dicapai.

Bukti dengan induksi panjang eksekusi. Kasus nol: keadaan awal. Bila suatu keadaan dicapai setelah k+1 langkah, ia berasal dari keadaan setelah k langkah. Hipotesis induksi memberi $I$ pada keadaan sebelumnya, dan syarat ketertutupan memberi $I$ pada keadaan baru.

### Contoh asli: dua kotak

Terdapat dua kotak dengan jumlah kelereng awal (6,4). Operasi sah memindahkan dua kelereng dari satu kotak ke kotak lainnya, hanya jika asal memiliki sedikitnya dua. Keadaan $(x,y)$ dengan $x,y$ nonnegatif. Transisi mungkin $(x-2,y+2)$ atau $(x+2,y-2)$ selama syarat cukup kelereng.

Dua invarian:

```math
x+y=10,\qquad x\equiv0\pmod2.
```

Pada awal keduanya benar. Setiap transisi mempertahankan jumlah dan mengubah x dengan ±2. Maka semua keadaan terjangkau memenuhi keduanya.

Keadaan (3,7) mustahil dicapai karena x ganjil. Namun kondisi x genap dan jumlah 10 saja bukan bukti setiap keadaan yang memenuhi itu terjangkau untuk semua sistem lain. Untuk model ini dapat kita konstruksi jejak: memindah dua dari kotak pertama berulang kali memberi (4,6),(2,8),(0,10); memindah dari kotak kedua memberi (8,2),(10,0). Semua pasangan genap yang memenuhi domain memang tercapai.

Klaim mustahil didukung invarian. Klaim mungkin didukung jejak konkret. Sebuah invarian umumnya syarat perlu keterjangkauan; kebutuhan membuktikan kecukupan adalah tugas terpisah.

### Fungsi benda keselamatan

Sistem dapat memiliki kondisi keamanan abstrak $Safe(q)$. Kita ingin $\forall q$ terjangkau, $Safe(q)$. Kadang $Safe$ sendiri tidak tertutup di seluruh ruang keadaan karena transisi dari keadaan tak terjangkau. Maka cari predikat lebih kuat I dengan:

- I benar pada awal.
- I terpelihara oleh transisi.
- I mengimplikasikan Safe.

Contoh mesin keadaan A,B,C dengan A→B, B→A, C→D, keadaan D tidak aman. Predikat Safe benar pada A,B,C tetapi tidak tertutup karena C→D. Predikat I berupa q∈{A,B} benar pada awal A dan tertutup. Jadi keamanan seluruh keadaan terjangkau terbukti tanpa perlu menyatakan C aman untuk semua jejak dari keadaan C.

K6 §5.4.2–5.4.4 hlm.131–139 menyusun prinsip invarian dan contoh keterjangkauan. Model kelereng di sini orisinal dan sengaja tidak menyalin skenario sumber.

## PCO03.06 — Terminasi, variabel penurunan dan kebenaran total

### Terminasi adalah sifat berbeda

Terminasi berarti proses sampai pada keadaan yang ditetapkan berhenti. Kata tersebut berakar pada Latin *terminus*, batas atau akhir.

Mesin yang memenuhi invarian keamanan dapat berjalan selamanya. Contoh A→B→A tanpa keadaan berhenti: jika kedua keadaan aman, seluruh eksekusi aman tetapi tidak terminasi.

Untuk membuktikan terminasi, gunakan fungsi peringkat $V(q)$ yang nilainya bilangan bulat nonnegatif dan **turun ketat** pada setiap transisi yang belum berhenti. Jika mulai pada nilai $m$, setiap langkah mengurangi sedikitnya satu. Tidak mungkin ada lebih dari m langkah, sebab nilai akan negatif. Maka setiap eksekusi maksimum m langkah selama transisi yang dimodelkan memang memakai fungsi tersebut.

Penurunan lemah tidak cukup: $V(q')\le V(q)$ membolehkan nilai tetap selamanya. Penurunan ketat pada bilangan real positif juga tidak cukup: barisan $1,1/2,1/4,\ldots$ turun ketat namun tidak pernah mencapai nol. Kita memerlukan himpunan terurut baik, misalnya bilangan asli, yang tidak memiliki barisan turun tak berhingga.

### Kebenaran parsial dan total

Kebenaran parsial suatu algoritma berarti: jika eksekusi dari masukan sah berhenti, hasilnya sesuai spesifikasi. Kebenaran total menggabungkan kebenaran parsial dengan bukti terminasi untuk seluruh masukan sah.

Contoh mesin penjumlahan dua register nonnegatif. Mulai $(a,b)=(0,n)$ dan selama $b>0$, lakukan $(a,b)\mapsto(a+1,b-1)$. Berhenti saat $b=0$.

Invarian $a+b=n$ dan $a,b\ge0$ terpelihara. Saat berhenti, $b=0$ sehingga $a=n$ (kebenaran parsial). Peringkat $V=b$ adalah bilangan asli yang berkurang satu tiap langkah; proses berhenti setelah tepat n langkah (terminasi). Kedua bukti bersama memberi kebenaran total.

Contoh lain pemangkatan cepat. Mulai $(x,y,z)=(a,1,b)$ dengan $b$ bilangan bulat nonnegatif. Untuk $z>0$, jika z genap gunakan $(x^2,y,z/2)$; jika ganjil gunakan $(x^2,xy,(z-1)/2)$. Semua ruas kanan menggunakan nilai lama.

Invarian $y x^z=a^b$ mengikuti hukum pangkat. Untuk z genap,

```math
y(x^2)^{z/2}=y x^z.
```

Untuk z ganjil,

```math
(xy)(x^2)^{(z-1)/2}=y x^z.
```

Peringkat z turun ketat karena z positif. Ketika z=0, $y=a^b$ dengan konvensi pangkat nol =1 pada model operasi ini. Untuk kasus $a=b=0$, jelaskan konvensi komputasi itu secara eksplisit alih-alih mengklaim seluruh analisis matematika memakai konvensi sama.

Bukti kebenaran tidak menjamin nilai register fisik dapat ditampung; ukuran intermediate dapat besar. Itu masalah domain representasi dan model biaya, bukan kesalahan induksi.

K6 §5.4.5–5.4.7 hlm.140–144 memberi pemangkatan cepat dan fungsi penurunan; penyajian di sini ditulis sendiri dengan syarat dan contoh penyangkal.

## Latihan bertingkat

**1.** Buat tabel kebenaran NOT P untuk P=0,1.

**2.** Hitung $(P\lor Q)\land\neg P$ pada semua empat baris.

**3.** Berikan penyangkal klaim $P\Rightarrow Q$ ekuivalen dengan $Q\Rightarrow P$.

**4.** Apakah $P\land\neg P$ satisfiable? Apakah valid?

**5.** Buat DNF untuk fungsi dua variabel yang bernilai benar hanya pada $(0,0)$ dan $(1,1)$.

**6.** Buat CNF untuk fungsi soal 5.

**7.** Negasikan pernyataan "setiap keadaan memiliki suatu input yang sah".

**8.** Bedakan $\forall x\exists y:x<y$ dengan $\exists y\forall x:x<y$ pada bilangan asli.

**9.** Relasi $\{(1,2),(2,3),(1,3)\}$ pada $\{1,2,3\}$: periksa transitivitas.

**10.** Apakah relasi soal 9 refleksif atau simetris?

**11.** Untuk relasi $R=\{(A,B),(B,C),(C,C)\}$, hitung $R\circ R$.

**12.** Tentukan kelas ekuivalensi modulo empat dari 0 sampai 11.

**13.** Pada graf contoh, sebutkan walk panjang tiga dari A ke B.

**14.** Beri path panjang dua dari A ke D.

**15.** Sebutkan satu siklus positif pada graf contoh.

**16.** Apakah D dapat mencapai A? Jelaskan.

**17.** Hitung entri $(M^2)_{AD}$ pada matriks graf contoh.

**18.** Hitung entri $(M^2)_{AC}$ dan jelaskan maknanya sebagai hitungan walk.

**19.** Untuk graf A→B, A→C, B→D, C→D, D→E, susun $S_0,S_1,S_2,S_3$ dari A.

**20.** Berapa jarak minimum A ke E pada soal 19?

**21.** Graf berarah dengan tujuh simpul: jika suatu target dapat dijangkau, berapa batas panjang path sederhana minimum?

**22.** Berikan contoh graf berhingga yang memiliki eksekusi lebih panjang daripada jumlah simpul karena siklus.

**23.** Mulai (8,2) dengan operasi pindah dua kelereng. Apakah (5,5) dapat dicapai?

**24.** Pada model soal 23, apakah (2,8) tercapai? Buat jejak.

**25.** Jika operasi pindah berubah menjadi satu kelereng, apakah paritas masih invarian?

**26.** Berikan predikat yang lebih kuat daripada jumlah total konstan untuk model pindah dua kelereng.

**27.** Mesin memiliki transisi A→B, B→A, C→D dan awal A. Apakah D terjangkau? Beri invarian.

**28.** Mengapa satu jejak yang aman tidak membuktikan seluruh jejak aman?

**29.** Buktikan mesin yang mengurangi register $n$ dua per langkah bila $n\ge2$, berhenti untuk semua $n\in\mathbb N$.

**30.** Dalam soal 29, apakah setiap nilai awal berakhir dengan 0? Jelaskan.

**31.** Beri contoh peringkat real positif turun ketat tetapi tidak menjamin terminasi.

**32.** Mesin $x\to x$ dengan $V(x)=1$ mempunyai peringkat tidak meningkat. Apakah terminasi terbukti?

**33.** Jalankan algoritma penjumlahan di bagian 3.6 dengan $n=4$.

**34.** Dalam soal 33, buktikan bahwa sesudah berhenti a=4.

**35.** Jalankan pemangkatan cepat untuk $a=2,b=5$. Tuliskan keadaan lengkap.

**36.** Jelaskan perbedaan kebenaran parsial dan total pada mesin yang mungkin loop.

## Pembahasan latihan

**1.** NOT 0=1, NOT 1=0.

**2.** Baris $(0,0),(0,1),(1,0),(1,1)$ menghasilkan 0,1,0,0.

**3.** Ambil P=0,Q=1. Implikasi pertama benar, kedua salah.

**4.** Tidak satisfiable karena selalu salah; maka tidak valid.

**5.** $(\neg P\land\neg Q)\lor(P\land Q)$.

**6.** $(P\lor\neg Q)\land(\neg P\lor Q)$.

**7.** "Terdapat keadaan yang tidak memiliki input sah": $\exists q\,\forall a\,\neg Sah(q,a)$.

**8.** Pertama benar karena pilih y=x+1. Kedua salah karena untuk calon y, pilihan x=y menyangkal.

**9.** Ya. Satu-satunya pasangan transisi beruntun 1→2→3 dan sisi 1→3 ada.

**10.** Tidak refleksif; tidak simetris, karena sisi 1→2 tanpa 2→1.

**11.** A→C, B→C, C→C.

**12.** $\{0,4,8\}$, $\{1,5,9\}$, $\{2,6,10\}$, $\{3,7,11\}$.

**13.** A→B→C→B. Tiga sisi.

**14.** A→C→D.

**15.** B→C→B.

**16.** Tidak. D tidak mempunyai sisi keluar.

**17.** Satu. Perantara C memungkinkan A→C→D; B tidak punya sisi ke D.

**18.** Satu, yaitu A→B→C.

**19.** $\{A\}$, $\{A,B,C\}$, $\{A,B,C,D\}$, $\{A,B,C,D,E\}$.

**20.** Tiga sisi: A→B→D→E atau A→C→D→E.

**21.** Paling banyak enam sisi, sebab path minimum tidak mengulang simpul.

**22.** A→B→A; dapat mengulang dua sisi sebanyak kali yang diinginkan.

**23.** Tidak. x awal genap dan tetap genap; 5 ganjil.

**24.** Ya. (8,2)→(6,4)→(4,6)→(2,8).

**25.** Tidak. Mengurangi atau menambah satu menukar paritas.

**26.** $x+y=10$ dan x genap. Keduanya terpelihara.

**27.** Tidak. Predikat $q\in\{A,B\}$ benar awal dan tertutup.

**28.** Ada kemungkinan pilihan input atau transisi lain menuju keadaan tidak aman; perlu bukti semua keadaan terjangkau.

**29.** Peringkat $V=n$ turun dua dan tidak negatif. Setelah paling banyak n langkah tidak tersedia transisi; secara lebih tepat jumlah langkah $\lfloor n/2\rfloor$.

**30.** Tidak; nilai akhir adalah sisa n modulo 2, 0 atau 1.

**31.** $x\to x/2$ untuk real x>0 tanpa keadaan berhenti. V(x)=x turun ketat selamanya.

**32.** Tidak. Nilai peringkat konstan, transisi dapat berulang.

**33.** (0,4)→(1,3)→(2,2)→(3,1)→(4,0).

**34.** Invarian a+b=4 benar awal dan terpelihara. Pada berhenti b=0, maka a=4.

**35.** $(2,1,5)\to(4,2,2)\to(16,2,1)\to(256,32,0)$. Hasil 32.

**36.** Parsial: jika berhenti, hasil benar. Total: juga membuktikan bahwa eksekusi dari seluruh masukan sah pasti berhenti. Loop dapat memenuhi kondisi parsial secara vakum tetapi gagal total.

## Evaluasi penguasaan

**E1.** Buktikan dengan tabel bahwa $\neg(P\land Q)\equiv\neg P\lor\neg Q$.

**E2.** Buat DNF dan CNF fungsi dua variabel yang bernilai salah hanya pada $(1,0)$.

**E3.** Untuk domain $\mathbb N$, negasikan "ada a sehingga untuk setiap b, a>b".

**E4.** Untuk relasi sisa sama modulo 5, buktikan tiga syarat ekuivalensi.

**E5.** Pada graf dengan simpul 0,1,2,3,4, sisi 0→1, 0→2, 1→3, 2→3, 3→2, 3→4, buat lapisan pencarian hingga konvergen dari 0.

**E6.** Buktikan bahwa walk minimum pada graf berhingga tidak mengulang simpul. Jelaskan batas panjangnya.

**E7.** Dua kotak mulai (3,9), boleh pindah tiga kelereng. Buktikan apakah (4,8) terjangkau, dan buat jejak ke (9,3).

**E8.** Rancang invarian untuk sistem dengan awal A, transisi A→B,B→C,C→A,D→E. E tidak aman.

**E9.** Beri contoh sistem aman yang tidak terminasi.

**E10.** Buktikan terminasi algoritma yang berulang kali mengurangi $n$ menjadi $\lfloor n/2\rfloor$ selama $n>0$.

**E11.** Jalankan pemangkatan cepat bagian 3.6 untuk $a=3,b=4$, dan nyatakan invarian pada setiap langkah.

**E12.** Sebuah algoritma hanya diverifikasi dari lima jejak. Apa yang diperlukan untuk membuktikan kebenaran total?

## Pembahasan evaluasi

**E1.** Pada baris 00,01,10,11, kedua ruas bernilai 1,1,1,0. Maka ekuivalen.

**E2.** DNF $(\neg P\land\neg Q)\lor(\neg P\land Q)\lor(P\land Q)$. CNF untuk baris salah 10 adalah $\neg P\lor Q$.

**E3.** $\forall a\in\mathbb N\ \exists b\in\mathbb N:\ a\le b$. Ambil b=a.

**E4.** Untuk relasi $aRb$ jika 5 membagi a−b: refleksif karena a−a=0; simetris karena negatif dari kelipatan tetap kelipatan; transitif karena $(a-b)+(b-c)=a-c$.

**E5.** $S_0=\{0\}$; $S_1=\{0,1,2\}$; $S_2=\{0,1,2,3\}$; $S_3=\{0,1,2,3,4\}$, stabil berikutnya.

**E6.** Jika simpul terulang, hapus bagian positif antara kedua kunjungan dan gabungkan pada simpul sama; walk lebih pendek, kontradiksi. Path sederhana maksimal N−1 sisi untuk N simpul.

**E7.** Jumlah 12 dan kelipatan tiga pada kedua kotak invarian; 4 bukan kelipatan tiga. Jejak (3,9)→(6,6)→(9,3).

**E8.** I(q) berarti q∈{A,B,C}. Benar awal dan semua transisi dari kelompok itu tetap di dalamnya. E tidak terjangkau.

**E9.** A→B→A, keduanya aman, tanpa keadaan berhenti dan dapat berulang tak hingga.

**E10.** Peringkat n bilangan asli dan $\lfloor n/2\rfloor<n$ untuk n>0, sehingga tidak ada rantai turun tak hingga. Berhenti pada nol.

**E11.** $(3,1,4)\to(9,1,2)\to(81,1,1)\to(6561,81,0)$. Setiap keadaan memenuhi $yx^z=81$; hasil 81.

**E12.** Spesifikasi domain dan kondisi hasil, invarian atau pembuktian yang mencakup setiap jejak sah, serta argumen terminasi. Pengujian lima jejak merupakan bukti kasus, bukan teorema penuh. Uji fisik diperlukan terpisah untuk memastikan implementasi menjalankan transisi yang dimodelkan.

Target 10/12; E6, E7, E10 dan E12 wajib dapat dipertanggungjawabkan. Bila bingung, kembali ke kuantor semua atau ada, dan pisahkan sifat keamanan dari bukti terminasi.

## Referensi yang dipakai langsung

- **K6** Eric Lehman, F. Thomson Leighton dan Albert R. Meyer, [*Mathematics for Computer Science*, revisi 18 Mei 2015, MIT OCW](https://ocw.mit.edu/courses/6-042j-mathematics-for-computer-science-spring-2015/mit6_042js15_textbook.pdf), §3.3–3.4 hlm.49–53, §3.6 hlm.58–60, §5.4 hlm.130–144, §9.2–9.4 hlm.320–327, §9.10 hlm.341–343. Bagian terkait telah diperiksa, bukan klaim seluruh buku diskret dibaca. Contoh, pembuktian, graf dan latihan orisinal; topik formula, graf, invarian dan terminasi dipakai sebagai alat untuk membuktikan mesin.

Berikutnya: mesin keadaan berhingga, bahasa reguler, dan batas model memori berhingga.
