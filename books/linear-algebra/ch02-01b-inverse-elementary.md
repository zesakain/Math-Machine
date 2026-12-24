# Bab 2.1 B — Invers dan matriks elementer

Perkalian matriks dapat mengubah suatu vektor menjadi vektor lain. Sekarang kita mencari operasi yang membatalkan perubahan tersebut, tanpa membagi dengan matriks seperti membagi bilangan.

**Rujukan utama:** R5a, Philip Korman, *Lectures on Linear Algebra and its Applications*, revisi 15 Agustus 2023, §2.2 halaman cetak 46–55 dan bagian invers dalam §2.3 halaman 55–62 (PDF 52–68). Bagian LU dalam sumber akan dibahas pada bagian berikutnya. Seluruh halaman dan keluarga latihan yang relevan dengan invers telah diperiksa. Contoh dan latihan di sini disusun mandiri.

## LA02.07 — Invers dua sisi, keunikan, dan sistem persamaan

### Apa arti membatalkan operasi?

Untuk sebuah bilangan real $a\ne0$, perkalian dengan $1/a$ membatalkan perkalian dengan $a$. Kita memerlukan gagasan serupa untuk matriks.

Misalkan $A$ matriks bujur sangkar berukuran $n\times n$. Matriks $C$ dengan ukuran sama disebut invers dari $A$ jika

```math
CA=I_n,\qquad AC=I_n.
```
Kita menulis $C=A^{-1}$. Kata **invers** berasal dari Latin *invertere*, membalik. **Identitas** berasal dari Latin *idem*, yang sama. Identitas $I_n$ melakukan perkalian tanpa mengubah matriks atau vektor yang ukurannya sesuai.

Kita meminta kedua persamaan karena perkalian matriks tidak selalu komutatif. Nanti kita membuktikan bahwa pada matriks bujur sangkar, satu sisi saja cukup. Sebelum bukti itu, jangan menganggapnya benar.

Tidak setiap matriks memiliki invers. Matriks bujur sangkar yang tidak memiliki invers disebut **singular**, dari Latin *singularis*, khusus atau tunggal. Istilah aljabar linear ini muncul karena tidak semua perubahan dapat dibatalkan.

### Invers adalah tunggal

Andaikan $C$ dan $D$ keduanya invers dari $A$. Karena $CA=I_n$ dan $AD=I_n$,

```math
C=CI_n=C(AD)=(CA)D=I_nD=D.
```
Keunikan ini tidak mengandalkan komutativitas. Kita memakai asosiativitas dan identitas.

Karena invers unik, simbol $A^{-1}$ merujuk pada satu matriks, bukan kumpulan kemungkinan.

### Contoh dan lawan contoh

Ambil

```math
A=\begin{bmatrix}3&1\\2&1\end{bmatrix},\qquad
C=\begin{bmatrix}1&-1\\-2&3\end{bmatrix}.
```
Periksa dua urutan perkalian:

```math
AC=\begin{bmatrix}3-2&-3+3\\2-2&-2+3\end{bmatrix}=I_2.
```
```math
CA=\begin{bmatrix}3-2&1-1\\-6+6&-2+3\end{bmatrix}=I_2.
```
Jadi $C=A^{-1}$.

Sebaliknya, untuk $B=\begin{bmatrix}1&0\\0&0\end{bmatrix}$, baris kedua $BC$ selalu nol untuk setiap matriks $C$ berukuran $2\times2$. Baris kedua $I_2$ tidak nol. Maka $BC=I_2$ mustahil dan $B$ singular.

### Solusi sistem jika invers ada

Untuk sistem $Ax=b$, kalikan kedua ruas **dari kiri** dengan $A^{-1}$.

```math
A^{-1}Ax=A^{-1}b,\qquad x=A^{-1}b.
```
Apa yang baru saja kita buktikan ialah setiap solusi, jika ada, harus sama dengan $A^{-1}b$. Kita masih harus menunjukkan keberadaan.

Dengan $x=A^{-1}b$,

```math
Ax=AA^{-1}b=b.
```
Maka solusinya benar-benar ada dan unik. Semua ruas kanan $b\in\mathbb R^n$ dapat dicapai oleh tepat satu masukan.

Contoh matriks $A$ sebelumnya, dengan $b=(7,5)^T$:

```math
x=\begin{bmatrix}1&-1\\-2&3\end{bmatrix}
\begin{bmatrix}7\\5\end{bmatrix}
=\begin{bmatrix}2\\1\end{bmatrix}.
```
Periksa pada sistem awal: $3(2)+1=7$ dan $2(2)+1=5$.

Jika $b=0_n$, solusi adalah $x=0_n$. Tidak ada solusi homogen nontrivial untuk matriks invertibel.

## LA02.08 — Tiga jenis matriks elementer

### Membentuk matriks dari operasi baris

Kata **elementer** berasal dari Latin *elementum*, bagian dasar. Matriks elementer diperoleh dengan melakukan satu operasi baris elementer pada matriks identitas, sehingga operasi itu kemudian dapat dilakukan melalui perkalian dari kiri.

Untuk matriks dengan $m$ baris, matriks elementer yang digunakan berukuran $m\times m$. Matriks yang dioperasikan tidak harus bujur sangkar.

Gunakan notasi $e_i$ untuk kolom identitas ke-$i$.

### Jenis 1: mengalikan baris

Operasi $R_i\leftarrow cR_i$ dengan $c\ne0$ menghasilkan matriks $D_i(c)$: sama dengan $I_m$, kecuali entri diagonal ke-$i$ menjadi $c$.

Sebagai contoh,

```math
D_2(-2)=\begin{bmatrix}1&0&0\\0&-2&0\\0&0&1\end{bmatrix}.
```
Bila dikalikan dari kiri dengan $A$, baris kedua $A$ dikalikan $-2$. Baris lain tetap.

Inversnya adalah $D_i(1/c)$ karena mengembalikan setiap baris ke keadaan awal.

Mengalikan baris dengan nol tidak termasuk operasi baris elementer yang sah. Informasi baris dapat hilang dan tidak bisa dipulihkan.

### Jenis 2: menukar baris

Operasi $R_i\leftrightarrow R_j$ dengan $i\ne j$ menghasilkan $P_{ij}$, yaitu identitas dengan kedua baris ditukar.

```math
P_{12}=\begin{bmatrix}0&1&0\\1&0&0\\0&0&1\end{bmatrix}.
```
Perkalian dari kiri memilih baris kedua $A$ sebagai baris pertama hasil dan baris pertama sebagai baris kedua. Menukar kembali kedua baris mengembalikan keadaan awal.

```math
P_{ij}^{-1}=P_{ij}.
```
### Jenis 3: menambah kelipatan baris lain

Untuk menghindari ambiguitas urutan indeks, gunakan $T_{ji}(c)$ untuk operasi

```math
R_j\leftarrow R_j+cR_i,\qquad i\ne j.
```
Indeks pertama dalam notasi ini adalah baris tujuan. R5a memakai notasi $E_{ij}(c)$ dengan indeks sumber dahulu, kemudian tujuan. Keduanya menyatakan operasi yang sama bila dipakai konsisten.

Bentuk matriksnya

```math
T_{ji}(c)=I_m+ce_je_i^T.
```
Entri tambahan berada pada baris $j$, kolom $i$. Misalnya,

```math
T_{31}(4)=\begin{bmatrix}1&0&0\\0&1&0\\4&0&1\end{bmatrix}.
```
Perkalian dengan $A$ menghasilkan baris ketiga lama ditambah empat kali baris pertama. Baris sumber tidak berubah.

Inversnya adalah $T_{ji}(-c)$, sebab pengurangan kelipatan yang sama membatalkan perubahan. Secara aljabar, $e_i^Te_j=0$ untuk $i\ne j$, sehingga

```math
(I_m-ce_je_i^T)(I_m+ce_je_i^T)=I_m.
```
Urutan sebaliknya juga menghasilkan identitas.

Syarat $i\ne j$ penting. Jika tujuan dan sumber sama, operasi berubah menjadi penskalaan baris dengan faktor $1+c$, yang bahkan dapat bernilai nol.

### Mengapa perkalian kiri melakukan operasi baris?

Misalkan $E$ diperoleh dari $I_m$ dengan operasi baris. Baris ke-$i$ dari $EA$ merupakan kombinasi baris-baris $A$ dengan koefisien dari baris ke-$i$ matriks $E$.

Baris identitas hanya memilih satu baris. Baris yang diskalakan mengalikan baris pilihan; baris identitas yang ditukar memilih baris lain; baris dengan dua entri nonnol mengambil kombinasi dua baris.

Pernyataan itu merupakan akibat langsung definisi perkalian matriks, bukan aturan tambahan.

Di sebelah kanan berlaku interpretasi kolom, bukan baris. Perkalian $AE$ hanya didefinisikan jika ukuran sesuai dan biasanya menghasilkan operasi berbeda dari $EA$.

### Urutan beberapa operasi

Jika pertama kali memakai $E_1$, lalu $E_2$, lalu $E_3$, hasilnya

```math
E_3E_2E_1A.
```
Operasi pertama berada paling dekat dengan $A$.

Contoh: pertama $R_2\leftarrow R_2-3R_1$, lalu $R_1\leftrightarrow R_2$ pada $I_2$.

```math
P_{12}T_{21}(-3)=\begin{bmatrix}-3&1\\1&0\end{bmatrix}.
```
Jika urutan dibalik, hasilnya

```math
T_{21}(-3)P_{12}=\begin{bmatrix}0&1\\1&-3\end{bmatrix}.
```
Inilah contoh konkret mengapa urutan perkalian harus diperhatikan.

## LA02.09 — Pivot penuh dan invers

### Dari eliminasi ke bukti

Ingat bahwa matriks $n\times n$ memiliki paling banyak $n$ pivot. Jika semua $n$ kolom merupakan kolom pivot, eliminasi lengkap membawa matriks menjadi $I_n$.

Teorema:

```math
A\text{ invertibel}\quad\Longleftrightarrow\quad A\text{ memiliki }n\text{ pivot}.
```
**Arah pertama.** Jika $A^{-1}$ ada, sistem homogen $Ax=0_n$ hanya memiliki solusi nol. Dari konstruksi variabel bebas, tidak adanya solusi tak nol berarti tidak ada variabel bebas. Maka setiap kolom adalah kolom pivot.

**Arah kedua.** Jika $A$ memiliki $n$ pivot, lakukan eliminasi dengan matriks-matriks elementer. Tulis

```math
F A=I_n,\qquad F=E_k\cdots E_1.
```
Setiap $E_i$ mempunyai invers yang sudah dibuktikan di LA02.08. Maka $F$ dapat dibalik dengan produk invers dalam urutan terbalik; pembuktian langsung dari pencoretan pasangan secara berturutan memberi

```math
F^{-1}=E_1^{-1}\cdots E_k^{-1}.
```
Kalikan $FA=I_n$ dari kiri dengan $F^{-1}$. Kita memperoleh $A=F^{-1}$, sehingga $AF=I_n$. Kedua identitas $FA=I_n$ dan $AF=I_n$ berlaku.

Jadi $A^{-1}=F$.

Perhatikan urutan logika: kita tidak mengasumsikan $A$ invertibel untuk membuktikan bahwa $A$ invertibel. Yang dibalik terlebih dahulu adalah produk matriks elementer, yang masing-masing sudah terbukti dapat dibalik.

### Konsekuensi tentang kolom, baris, dan singularitas

Kolom $A$ independen linear tepat ketika $Ax=0_n$ tidak mempunyai solusi nontrivial. Ini ekuivalen dengan $n$ pivot, sehingga

```math
A\text{ invertibel}\quad\Longleftrightarrow\quad
\text{kolom-kolom }A\text{ independen}.
```
Kelak dengan sifat transpose kita juga memperoleh syarat ekuivalen untuk baris.

Jika ada sebuah kolom yang merupakan kombinasi kolom lain, koefisien kombinasi tersebut dapat dipindahkan ke satu ruas untuk menghasilkan kombinasi nol nontrivial. Jadi $A$ singular.

Matriks dengan baris nol atau kolom nol juga singular. Matriks nol memiliki nol pivot; bukan satu.

### Invers satu sisi pada matriks persegi

Sekarang kita dapat membuktikan sifat ini tanpa menggunakan determinan.

Jika $BA=I_n$ dan $Ax=0_n$, maka $x=BAx=0_n$. Berarti $A$ mempunyai pivot penuh menurut hasil sebelumnya, sehingga $A^{-1}$ ada.

Kalikan $BA=I_n$ dari kanan dengan $A^{-1}$. Diperoleh $B=A^{-1}$. Akibatnya juga $AB=I_n$.

Jika $AB=I_n$, gunakan hasil yang sama pada pasangan $B,A$: $B$ invertibel dan $A=B^{-1}$, sehingga $BA=I_n$.

Untuk persegi panjang, satu sisi tidak menjamin sisi lain. Misalnya,

```math
A=\begin{bmatrix}1&0\end{bmatrix},\qquad
B=\begin{bmatrix}1\\0\end{bmatrix}.
```
Di sini $AB=I_1$, tetapi $BA=\begin{bmatrix}1&0\\0&0\end{bmatrix}\ne I_2$.

### Setiap matriks invertibel adalah produk matriks elementer

Dari $E_k\cdots E_1A=I_n$ kita juga memperoleh

```math
A=E_1^{-1}\cdots E_k^{-1}.
```
Masing-masing faktor masih matriks elementer dengan jenis yang sama. Sebaliknya, setiap hasil kali matriks elementer dapat dibalik dengan prosedur urutan terbalik. Ini memberi karakterisasi lain tentang matriks invertibel, dan kelak membantu dekomposisi LU.

## LA02.10 — Menghitung invers

### Metode augmented

Mulai dengan $[A\mid I_n]$. Lakukan setiap operasi baris pada seluruh baris, termasuk sisi kanan.

Jika produk matriks elementer yang dipakai adalah $F$, hasilnya $[FA\mid FI_n]=[FA\mid F]$.

Ketika sisi kiri menjadi $I_n$, teorema sebelumnya menjamin $F=A^{-1}$. Jadi

```math
[A\mid I_n]\longrightarrow[I_n\mid A^{-1}].
```
Sisi kanan mencatat seluruh perubahan yang dilakukan pada sisi kiri. Jangan mereduksi kedua sisi secara independen.

Jika sisi kiri tidak dapat memiliki $n$ pivot, proses ini tidak akan menghasilkan $I_n$. Tidak ada invers untuk matriks tersebut.

### Contoh invers 3×3 (dengan pertukaran pivot)

Ambil

```math
A=\begin{bmatrix}0&1&2\\1&1&0\\2&0&1\end{bmatrix}.
```
Matriks awal:

```math
\left[\begin{array}{ccc|ccc}
0&1&2&1&0&0\\1&1&0&0&1&0\\2&0&1&0&0&1
\end{array}\right].
```
Pertukarkan baris pertama dan kedua, kemudian lakukan $R_3\leftarrow R_3-2R_1$.

```math
\left[\begin{array}{ccc|ccc}
1&1&0&0&1&0\\0&1&2&1&0&0\\0&-2&1&0&-2&1
\end{array}\right].
```
Lakukan $R_3\leftarrow R_3+2R_2$, lalu bagi baris ketiga dengan lima.

```math
\left[\begin{array}{ccc|ccc}
1&1&0&0&1&0\\0&1&2&1&0&0\\0&0&1&2/5&-2/5&1/5
\end{array}\right].
```
Lakukan $R_2\leftarrow R_2-2R_3$.

```math
\left[\begin{array}{ccc|ccc}
1&1&0&0&1&0\\0&1&0&1/5&4/5&-2/5\\0&0&1&2/5&-2/5&1/5
\end{array}\right].
```
Terakhir $R_1\leftarrow R_1-R_2$. Maka

```math
A^{-1}=\frac15
\begin{bmatrix}-1&1&2\\1&4&-2\\2&-2&1\end{bmatrix}.
```
Periksa dengan mengalikan matriks awal dengan pembilang. Baris pertama menghasilkan $(5,0,0)$, baris kedua $(0,5,0)$ dan baris ketiga $(0,0,5)$. Setelah dibagi lima, hasilnya identitas.

### Matriks singular

Untuk $B=\begin{bmatrix}1&2&0\\2&4&1\\3&6&4\end{bmatrix}$, kurangi baris kedua dengan dua kali baris pertama dan baris ketiga dengan tiga kali baris pertama.

Sisi kiri menjadi

```math
\begin{bmatrix}1&2&0\\0&0&1\\0&0&4\end{bmatrix}.
```
Baris ketiga dapat dibuat nol. Kolom kedua tidak memiliki pivot. Karena hanya ada dua pivot, matriks singular.

Sebagai pemeriksaan independen, kolom kedua dua kali kolom pertama. Vektor $(-2,1,0)^T$ bukan nol tetapi dikirim menjadi nol.

### Rumus khusus 2×2

Untuk

```math
A=\begin{bmatrix}a&b\\c&d\end{bmatrix},
```
perhatikan hasil kali dengan $C=\begin{bmatrix}d&-b\\-c&a\end{bmatrix}$.

```math
AC=CA=(ad-bc)I_2.
```
Jika $ad-bc\ne0$, kita dapat membagi setiap komponen $C$ dengan skalar tersebut:

```math
A^{-1}=\frac1{ad-bc}\begin{bmatrix}d&-b\\-c&a\end{bmatrix}.
```
Jika $ad-bc=0$, matriks singular. Buktinya: bila baris pertama tidak nol, vektor $(-b,a)^T$ bukan nol dan hasil perkaliannya adalah $(0,ad-bc)^T=0$. Jika baris pertama nol, pilih vektor tak nol yang ortogonal terhadap baris kedua, misalnya $(-d,c)^T$ jika baris itu tak nol. Jika kedua baris nol, setiap vektor merupakan solusi homogen. Dalam semua kasus terdapat solusi tak nol.

Besaran $ad-bc$ merupakan determinan matriks $2\times2$. Teori determinan untuk ukuran umum akan dipelajari nanti; rumus invers di atas sudah dibuktikan tanpa teori tersebut.

### Diagonal, permutasi, dan blok diagonal

Untuk matriks diagonal $D=\operatorname{diag}(d_1,\ldots,d_n)$ dengan semua $d_i\ne0$,

```math
D^{-1}=\operatorname{diag}(1/d_1,\ldots,1/d_n).
```
Jika suatu $d_i=0$, maka $De_i=0$ sehingga tidak ada invers.

**Matriks permutasi** dibuat dengan mengatur ulang baris identitas. Permutasi, dari Latin *permutare*, berarti melakukan pertukaran atau penyusunan ulang. Setiap baris dan kolom memiliki tepat satu entri satu, selebihnya nol.

Sebagai contoh, matriks siklus

```math
P=\begin{bmatrix}0&1&0\\0&0&1\\1&0&0\end{bmatrix}
```
memetakan $(x_1,x_2,x_3)^T$ menjadi $(x_2,x_3,x_1)^T$. Inversnya memetakan kembali dengan urutan $(x_3,x_1,x_2)^T$.

```math
P^{-1}=P^T=P^2.
```
Secara umum $P^{-1}=P^T$, karena hasil kali baris identitas yang diatur ulang dengan kolom transpose menghasilkan satu bila posisi sama dan nol bila berbeda. Tidak setiap permutasi merupakan invers dirinya sendiri.

Jika matriks berbentuk blok diagonal

```math
M=\begin{bmatrix}A&0\\0&B\end{bmatrix},
```
dengan blok persegi invertibel, maka

```math
M^{-1}=\begin{bmatrix}A^{-1}&0\\0&B^{-1}\end{bmatrix}.
```
Perkalian blok memberi identitas pada kedua urutan. Jika salah satu blok memiliki vektor homogen tak nol, perluas vektor itu dengan nol pada blok lain; $M$ singular. Ini adalah kasus khusus. Perkalian blok umum dibahas kemudian.

### Pilihan metode praktis

Untuk sistem tunggal $Ax=b$, biasanya eliminasi langsung lebih sederhana daripada mencari seluruh invers. Metode $[A\mid I_n]$ pada dasarnya menyelesaikan $n$ sistem sekaligus dengan ruas kanan kolom identitas.

Invers adalah objek matematis penting, tetapi tidak selalu merupakan metode numerik terbaik untuk menyelesaikan sistem. Pembahasan stabilitas dan faktorisasi menyusul.

## LA02.11 — Aturan invers dan transportasi kesamaan

### Membalik urutan

Untuk $A,B$ invertibel dengan ukuran $n\times n$,

```math
(AB)^{-1}=B^{-1}A^{-1}.
```
Bukti: $B^{-1}A^{-1}AB=B^{-1}B=I_n$ dan $ABB^{-1}A^{-1}=AA^{-1}=I_n$.

Karena itu $(ABC)^{-1}=C^{-1}B^{-1}A^{-1}$. Untuk suatu produk panjang, balik setiap faktor dan sekaligus balik urutannya.

Misalnya, jika $A=P_{12}D_1(2)T_{21}(3)$, maka

```math
A^{-1}=T_{21}(-3)D_1(1/2)P_{12}.
```
### Invers dari invers, skalar, pangkat, dan transpose

Langsung dari definisi diperoleh $(A^{-1})^{-1}=A$.

Untuk skalar $c\ne0$,

```math
(cA)^{-1}=c^{-1}A^{-1}.
```
Periksa $(cA)(c^{-1}A^{-1})=I_n$ dan urutan balik.

Untuk bilangan bulat $k\ge1$, pembalikan produk memberi $(A^k)^{-1}=(A^{-1})^k$. Jika dibutuhkan, definisikan pangkat negatif sebagai pangkat invers.

Sifat transpose $(AB)^T=B^TA^T$ memberi

```math
(A^{-1}A)^T=A^T(A^{-1})^T=I_n
```
dan

```math
(AA^{-1})^T=(A^{-1})^TA^T=I_n.
```
Jadi $(A^T)^{-1}=(A^{-1})^T$.

Karena baris $A$ merupakan kolom $A^T$, matriks persegi $A$ invertibel jika dan hanya jika baris-barisnya independen linear.

### Transformasi kesamaan (similarity)

Untuk matriks invertibel $S$, definisikan $B=SAS^{-1}$, yang ekuivalen dengan $A=S^{-1}BS$. Matriks $A,B$ dikatakan serupa (*similar*) dalam pengertian aljabar linear. Ini berkaitan dengan representasi perubahan basis, yang akan dibahas pada bab berikutnya.

Jika $A$ invertibel, maka $B$ invertibel dan

```math
B^{-1}=SA^{-1}S^{-1}.
```
Bukti langsung: dengan pembalikan produk,

```math
(SAS^{-1})^{-1}=(S^{-1})^{-1}A^{-1}S^{-1}=SA^{-1}S^{-1}.
```
Sebaliknya jika $B$ invertibel, gunakan $A=S^{-1}BS$ untuk membuktikan $A$ invertibel. Keserupaan mempertahankan sifat invertibel, bukan berarti entri-entrinya harus sama.

### Identitas aljabar yang tidak boleh disalin mentah

Matriks tidak memenuhi hukum komutatif pada umumnya. Jika $A,B$ invertibel dan $(AB)^2=A^2B^2$, maka kita justru dapat membuktikan $AB=BA$.

Mulai dari $ABAB=AABB$. Kalikan kiri dengan $A^{-1}$ dan kanan dengan $B^{-1}$.

```math
BA=AB.
```
Kedua invers diperlukan untuk langkah pencoretan tersebut. Tanpa invers, kesimpulan tidak otomatis berlaku.

Demikian pula, invers tidak mendistribusi terhadap penjumlahan.

Ambil $A=I_2$, $B=2I_2$. Maka $(A+B)^{-1}=\frac13I_2$, sedangkan $A^{-1}+B^{-1}=\frac32I_2$.

Bahkan jika $A$ dan $B$ masing-masing invertibel, $A+B$ mungkin singular: ambil $B=-A$.

## LA02.12 — Nilpoten dan identitas jumlah invers

### Matriks nilpoten

Kata **nilpoten** menggabungkan *nil*, nihil, dengan kata Latin *potens*, berdaya. Dalam aljabar, matriks $N$ disebut nilpoten jika ada bilangan bulat positif $k$ sehingga

```math
N^k=O,
```
dengan $O$ matriks nol berukuran sama.

Contoh,

```math
N=\begin{bmatrix}0&2&0\\0&0&3\\0&0&0\end{bmatrix},\quad
N^2=\begin{bmatrix}0&0&6\\0&0&0\\0&0&0\end{bmatrix},\quad
N^3=O.
```
Matriks $I-N$ dapat dibalik walaupun $N$ sendiri singular.

Definisikan

```math
G=I+N+N^2+\cdots+N^{k-1}.
```
Perkalian menghasilkan teleskop:

```math
(I-N)G=I-N^k=I.
```
Karena semua suku $G$ adalah pangkat dari matriks yang sama, $G(I-N)=I-N^k=I$ juga. Maka

```math
(I-N)^{-1}=I+N+\cdots+N^{k-1}.
```
Ini jumlah berhingga; tidak diperlukan deret tak berhingga atau pembahasan konvergensi.

Untuk contoh $N$ di atas,

```math
(I-N)^{-1}=\begin{bmatrix}1&2&6\\0&1&3\\0&0&1\end{bmatrix}.
```
Dengan mengganti $N$ oleh $-N$ kita juga memperoleh invers $I+N$, dengan tanda berselang-seling.

### Invers dari jumlah invers

Andaikan $A,B,A+B$ semuanya invertibel dan berukuran $n\times n$. Kita ingin membuktikan

```math
(A^{-1}+B^{-1})^{-1}
=A(A+B)^{-1}B.
```
Pertama buktikan bahwa jumlah di kiri memang invertibel. Gunakan faktorisasi

```math
B^{-1}(A+B)A^{-1}
=B^{-1}AA^{-1}+B^{-1}BA^{-1}
=B^{-1}+A^{-1}.
```
Semua faktor invertibel menurut hipotesis. Jadi jumlah invers invertibel.

Balik produk tersebut:

```math
[B^{-1}(A+B)A^{-1}]^{-1}=A(A+B)^{-1}B.
```
Faktorisasi alternatif $A^{-1}(A+B)B^{-1}$ juga sama dengan jumlah invers. Karena invers unik, kita memperoleh identitas tambahan:

```math
A(A+B)^{-1}B=B(A+B)^{-1}A.
```
Ini bukan dalil bahwa $A$ dan $B$ komutatif. Kesamaan tersebut terjadi karena kedua hasil merupakan invers dari matriks yang sama.

Contoh skalar dalam bentuk identitas, $A=2I_2$ dan $B=3I_2$.

```math
A^{-1}+B^{-1}=\frac56I_2,\qquad
A(A+B)^{-1}B=\frac65I_2.
```
Kedua sisi saling terbalik. Jika $A+B$ singular, ruas kanan tidak didefinisikan; faktorisasi di atas turut menunjukkan bahwa jumlah invers tidak dapat dibalik dalam kasus itu.

**Dasar pengetahuan:** bukti invers bergantung pada definisi, ukuran yang sesuai, asosiativitas, dan faktor yang sungguh dapat dibalik. R5a p49 menyajikan hubungan produk eliminasi dan invers; agar arah kecukupan tidak melingkar kita membuktikan invers elementer terlebih dahulu dan memperoleh $AF=FA=I$. R5a p47 menyebut satu atau dua pivot pada matriks singular $3\times3$, tetapi matriks nol memiliki nol pivot. Matriks penambahan baris hanya segitiga bawah bila baris tujuan memiliki indeks lebih besar dari baris sumber (p57 perlu pembatasan tersebut).

## Latihan bertingkat

### A — Definisi dan pivot

1. Tentukan invers $[5]$.
2. Verifikasi bahwa $\begin{bmatrix}2&1\\1&1\end{bmatrix}$ dan $\begin{bmatrix}1&-1\\-1&2\end{bmatrix}$ saling invers.
3. Jelaskan mengapa $\begin{bmatrix}0&2\\0&-1\end{bmatrix}$ singular menggunakan kolom.
4. Matriks persegi $6\times6$ mempunyai lima pivot. Apakah invers ada?
5. Matriks $4\times4$ mempunyai empat pivot. Berapa jumlah solusi $Ax=b$ untuk setiap $b\in\mathbb R^4$?
6. Berikan contoh matriks $3\times3$ singular tanpa pivot.
7. Jika kolom ketiga sama dengan dua kali kolom pertama dikurangi kolom kedua, berikan vektor tak nol di ruang nol.
8. Selesaikan $Ax=(5,3)^T$ untuk $A=\begin{bmatrix}2&1\\1&1\end{bmatrix}$ dengan invers latihan 2.
9. Jika $CD=I_n$ untuk matriks persegi, buktikan $DC=I_n$.
10. Berikan contoh $AB=I_1$ tetapi $BA\ne I_2$ dengan entri yang berbeda dari contoh materi.

### B — Matriks elementer

11. Tuliskan matriks $3\times3$ untuk $R_2\leftarrow-4R_2$ dan inversnya.
12. Tuliskan matriks $4\times4$ untuk menukar baris pertama dan ketiga; tentukan inversnya.
13. Tuliskan matriks $3\times3$ untuk $R_1\leftarrow R_1+5R_3$ dan inversnya.
14. Identifikasi operasi pada $E=\begin{bmatrix}1&0&0\\-6&1&0\\0&0&1\end{bmatrix}$.
15. Hitung $T_{21}(2)A$ untuk $A=\begin{bmatrix}1&3&-1\\2&0&4\end{bmatrix}$.
16. Hitung $P_{12}D_2(3)$ dan $D_2(3)P_{12}$ dalam ukuran dua.
17. Tulis invers dari $T_{31}(2)D_2(-5)P_{12}$ sebagai produk elementer dengan ukuran tiga.
18. Hitung $T_{21}(3)T_{32}(-2)T_{31}(1)$ dalam ukuran tiga.
19. Jelaskan mengapa penskalaan baris dengan faktor nol tidak dapat dibalik.
20. Apakah semua matriks $T_{ji}(c)$ merupakan matriks segitiga bawah? Berikan contoh.

### C — Mencari invers

21. Gunakan rumus $2\times2$ untuk mencari invers $\begin{bmatrix}4&1\\3&1\end{bmatrix}$.
22. Uji singularitas $\begin{bmatrix}2&-3\\-4&6\end{bmatrix}$ dengan vektor tak nol.
23. Temukan invers $\operatorname{diag}(2,-3,5)$.
24. Jelaskan singularitas $\operatorname{diag}(3,0,1)$.
25. Cari invers $\begin{bmatrix}1&2\\3&7\end{bmatrix}$ melalui augmented.
26. Cari invers $\begin{bmatrix}0&1\\2&3\end{bmatrix}$ melalui augmented.
27. Cari invers $\begin{bmatrix}1&1&0\\0&1&2\\0&0&1\end{bmatrix}$ melalui augmented.
28. Cari invers $\begin{bmatrix}0&1&0\\0&0&2\\3&0&0\end{bmatrix}$, lalu periksa.
29. Apakah $\begin{bmatrix}1&2&1\\2&4&2\\1&0&1\end{bmatrix}$ invertibel? Gunakan pivot atau solusi homogen.
30. Tentukan invers permutasi siklus $P=\begin{bmatrix}0&0&1\\1&0&0\\0&1&0\end{bmatrix}$; apakah $P=P^{-1}$?
31. Cari invers blok diagonal dengan blok pertama $\begin{bmatrix}1&2\\0&1\end{bmatrix}$ dan blok kedua $[-4]$.
32. Cari semua nilai real $t$ sehingga $\begin{bmatrix}t&2\\3&t\end{bmatrix}$ invertibel.
33. Cari invers $\begin{bmatrix}0&0&1\\0&1&1\\1&2&1\end{bmatrix}$ dengan pertukaran baris.

### D — Hukum invers

34. Untuk $A,B$ invertibel, sederhanakan $B(AB)^{-1}A$.
35. Sederhanakan $(5A)^{-1}A^2$.
36. Sederhanakan $[2(AB)^{-1}A]^{-1}$.
37. Buktikan $(A^4)^{-1}=(A^{-1})^4$.
38. Jika baris keempat suatu matriks $5\times5$ sama dengan jumlah baris pertama dan kedua, apakah ia invertibel?
39. Jika $B=SAS^{-1}$ dengan $S,A$ invertibel, tunjukkan secara langsung $B(SA^{-1}S^{-1})=I$.
40. Gunakan matriks diagonal untuk menunjukkan bahwa invers tidak distributif terhadap jumlah.
41. Untuk $A,B$ invertibel, buktikan $(AB)^2=A^2B^2$ jika dan hanya jika $AB=BA$.
42. Apakah $A$ dan $B$ invertibel menjamin $A+B$ invertibel?

### E — Nilpoten dan jumlah

43. Hitung $N^2$ dan invers $I-N$ untuk $N=\begin{bmatrix}0&4\\0&0\end{bmatrix}$.
44. Hitung invers $I+N$ untuk $N=\begin{bmatrix}0&1&0\\0&0&2\\0&0&0\end{bmatrix}$.
45. Berikan bukti bahwa matriks nilpoten ukuran $n\ge1$ tidak invertibel.
46. Untuk $A=4I_3$ dan $B=I_3$, hitung kedua sisi identitas jumlah invers.
47. Dengan $A,B$ invertibel, buktikan jika $A+B$ singular maka $A^{-1}+B^{-1}$ singular.
48. Ambil $A=\begin{bmatrix}1&1\\0&1\end{bmatrix}$ dan $B=2I_2$. Hitung $(A^{-1}+B^{-1})^{-1}$ dan periksa dengan rumus.

## Evaluasi mandiri

E1. Buktikan keunikan invers dua sisi tanpa menggunakan determinan.

E2. Buat matriks elementer $4\times4$ untuk $R_4\leftarrow R_4-2R_2$ dan inversnya. Sebutkan posisi entri tambahan.

E3. Jika $A$ memiliki $n$ pivot dan $E_k\cdots E_1A=I_n$, buktikan invers ada tanpa mengasumsikan sebelumnya.

E4. Gunakan augmented untuk mencari invers $\begin{bmatrix}1&2&0\\1&3&1\\0&1&2\end{bmatrix}$.

E5. Untuk $A=\begin{bmatrix}2&4&1\\1&2&3\\0&0&1\end{bmatrix}$, tentukan apakah invertibel. Cari vektor homogen jika singular.

E6. Tuliskan invers hasil kali $D_3(2)T_{21}(-4)P_{13}$, dan jelaskan urutannya.

E7. Buktikan invers matriks permutasi sama dengan transpose tanpa mengasumsikan permutasi merupakan pertukaran tunggal.

E8. Untuk $S=\begin{bmatrix}1&1\\0&1\end{bmatrix}$, $A=\operatorname{diag}(2,3)$, hitung $B=SAS^{-1}$ dan $B^{-1}$.

E9. Jika $N^4=O$, buktikan invers $I-2N$ dengan jumlah berhingga.

E10. Buktikan identitas $(A^{-1}+B^{-1})^{-1}=A(A+B)^{-1}B$ dengan ukuran dan hipotesis lengkap.

## Pembahasan latihan

### A

1. $[1/5]$.
2. Perkalian pada kedua urutan menghasilkan $\begin{bmatrix}1&0\\0&1\end{bmatrix}$: pada urutan pertama, entri-entrinya $2-1,-2+2,1-1,-1+2$; pada urutan kedua, $2-1,1-1,-2+2,-1+2$.
3. Kolom pertama nol, sehingga $Ae_1=0$ untuk $e_1\ne0$.
4. Tidak, pivot kurang dari enam.
5. Tepat satu untuk setiap ruas kanan, karena invertibel.
6. Matriks nol $O_{3\times3}$.
7. $(-2,1,1)^T$, sebab $-2a_1+a_2+a_3=0$.
8. $x=(5-3,-5+6)^T=(2,1)^T$.
9. Jika $Dx=0$, maka $x=CDx=0$. Jadi $D$ pivot penuh dan invertibel; $C=D^{-1}$, sehingga $DC=I_n$.
10. $A=[0\ \ 2]$, $B=(0,1/2)^T$. $AB=[1]$ tetapi $BA=\operatorname{diag}(0,1)$.

### B

11. $D_2(-4)=\operatorname{diag}(1,-4,1)$, invers $\operatorname{diag}(1,-1/4,1)$.
12. $P_{13}=\begin{bmatrix}0&0&1&0\\0&1&0&0\\1&0&0&0\\0&0&0&1\end{bmatrix}$ dan $P_{13}^{-1}=P_{13}$.
13. $T_{13}(5)=I_3+5e_1e_3^T$. Invers $I_3-5e_1e_3^T$.
14. $R_2\leftarrow R_2-6R_1$; notasi $T_{21}(-6)$.
15. Baris kedua baru $(2,0,4)+2(1,3,-1)=(4,6,2)$. Baris pertama tetap.
16. $P_{12}D_2(3)=\begin{bmatrix}0&3\\1&0\end{bmatrix}$; $D_2(3)P_{12}=\begin{bmatrix}0&1\\3&0\end{bmatrix}$.
17. $P_{12}D_2(-1/5)T_{31}(-2)$, urutan terbalik.
18. Mulai dari $I_3$, tambahkan baris pertama ke ketiga, kurangi dua kali baris kedua dari ketiga, kemudian tambah tiga kali baris pertama ke kedua. Hasil $\begin{bmatrix}1&0&0\\3&1&0\\1&-2&1\end{bmatrix}$.
19. Baris asal tidak dapat dipulihkan dari baris nol; matriks yang bersesuaian juga mempunyai kolom nol dan singular.
20. Tidak. $T_{12}(3)=\begin{bmatrix}1&3\\0&1\end{bmatrix}$ merupakan segitiga atas, bukan bawah.

### C

21. $ad-bc=4-3=1$. Invers $\begin{bmatrix}1&-1\\-3&4\end{bmatrix}$.
22. Vektor $(3,2)^T$ menghasilkan $(6-6,-12+12)^T=0$, jadi singular.
23. $\operatorname{diag}(1/2,-1/3,1/5)$.
24. $De_2=0$ sedangkan $e_2$ tidak nol.
25. Dari $[A\mid I]$, $R_2\leftarrow R_2-3R_1$ memberi baris kedua $(0,1\mid-3,1)$. Kemudian $R_1\leftarrow R_1-2R_2$ memberi $(1,0\mid7,-2)$. Invers $\begin{bmatrix}7&-2\\-3&1\end{bmatrix}$.
26. Tukar baris menjadi $(2,3\mid0,1)$ dan $(0,1\mid1,0)$. Bagi baris pertama dengan dua, kurangi $3/2$ kali baris kedua. Invers $\begin{bmatrix}-3/2&1/2\\1&0\end{bmatrix}$.
27. Kurangi $2R_3$ dari $R_2$, lalu $R_2$ dari $R_1$. Invers $\begin{bmatrix}1&-1&2\\0&1&-2\\0&0&1\end{bmatrix}$.
28. Sistem $Ax=y$ memberi $x_2=y_1,x_3=y_2/2,x_1=y_3/3$. Jadi invers $\begin{bmatrix}0&0&1/3\\1&0&0\\0&1/2&0\end{bmatrix}$. Substitusi kembali menghasilkan $y$.
29. Singular: kolom pertama dan ketiga identik, sehingga $(1,0,-1)^T$ menghasilkan nol.
30. Invers $\begin{bmatrix}0&1&0\\0&0&1\\1&0&0\end{bmatrix}$, transpose $P$. Tidak sama dengan $P$.
31. Invers $\begin{bmatrix}1&-2&0\\0&1&0\\0&0&-1/4\end{bmatrix}$.
32. Syarat $t^2-6\ne0$, jadi $t\ne\pm\sqrt6$.
33. Tukar baris pertama dan ketiga, lalu kurangi baris ketiga dari baris kedua. Kurangi dua kali baris kedua dan satu kali baris ketiga dari baris pertama. Invers $\begin{bmatrix}1&-2&1\\-1&1&0\\1&0&0\end{bmatrix}$. Verifikasi: baris pertama matriks asal memilih baris ketiga invers, yaitu $(1,0,0)$; baris kedua menjumlah baris kedua dan ketiga menjadi $(0,1,0)$; baris ketiga memberi $(0,0,1)$.

### D

34. $BB^{-1}A^{-1}A=I_n$.
35. $(1/5)A^{-1}A^2=A/5$.
36. $(AB)^{-1}A=B^{-1}$, jadi invers $2B^{-1}$ adalah $B/2$.
37. Tulis $A^4=AAAA$. Balik keempat faktor dalam urutan sebaliknya, semuanya $A^{-1}$.
38. Tidak. Baris dependen sehingga transpose mempunyai kolom dependen; dengan sifat transpose, matriks asal singular.
39. $SAS^{-1}SA^{-1}S^{-1}=SAA^{-1}S^{-1}=I_n$. Karena persegi, sisi lain juga identitas.
40. $A=2I$, $B=4I$ memberi $(A+B)^{-1}=I/6$ tetapi $A^{-1}+B^{-1}=3I/4$.
41. Arah pertama: $ABAB=AABB$, kalikan kiri dengan $A^{-1}$ dan kanan dengan $B^{-1}$ untuk mendapat $BA=AB$. Sebaliknya, bila $BA=AB$, maka $ABAB=A(BA)B=A(AB)B=A^2B^2$.
42. Tidak, $B=-A$ memberi jumlah matriks nol.

### E

43. $N^2=O$. Invers $I-N$ adalah $I+N=\begin{bmatrix}1&4\\0&1\end{bmatrix}$.
44. $N^2=\begin{bmatrix}0&0&2\\0&0&0\\0&0&0\end{bmatrix}$, $N^3=O$. Invers $I-N+N^2=\begin{bmatrix}1&-1&2\\0&1&-2\\0&0&1\end{bmatrix}$.
45. Jika $N$ invertibel dan $N^k=O$, perkalian kiri dengan $(N^{-1})^k$ memberi $I_n=O$, mustahil untuk $n\ge1$.
46. Jumlah invers adalah $5I_3/4$. Inversnya $4I_3/5$. Ruas kanan $4I_3(I_3/5)I_3=4I_3/5$.
47. $A^{-1}+B^{-1}=B^{-1}(A+B)A^{-1}$. Andaikan jumlah invers invertibel. Mengalikan kiri dengan $B$ dan kanan dengan $A$ menunjukkan $A+B$ sebagai produk matriks invertibel, kontradiksi.
48. $A^{-1}=\begin{bmatrix}1&-1\\0&1\end{bmatrix}$, sehingga jumlah invers $\begin{bmatrix}3/2&-1\\0&3/2\end{bmatrix}$. Inversnya $\begin{bmatrix}2/3&4/9\\0&2/3\end{bmatrix}$. Sementara $A+B=\begin{bmatrix}3&1\\0&3\end{bmatrix}$ dan inversnya $\begin{bmatrix}1/3&-1/9\\0&1/3\end{bmatrix}$. Hasil kali $A(A+B)^{-1}B$ memberikan hasil sama.

## Pembahasan evaluasi

E1. Andaikan $C,D$ invers $A$. Maka $C=CI=C(AD)=(CA)D=D$.

E2. $E=I_4-2e_4e_2^T$, yaitu entri tambahan $-2$ pada baris empat, kolom dua. Invers $I_4+2e_4e_2^T$ dengan entri tambahan $+2$.

E3. Tetapkan $F=E_k\cdots E_1$. Tiap faktor mempunyai invers elementer. Produk $F$ invertibel dengan invers $E_1^{-1}\cdots E_k^{-1}$. Dari $FA=I_n$ diperoleh $A=F^{-1}$, sehingga $AF=I_n$. Jadi kedua syarat invers dipenuhi.

E4. Mulai $[A\mid I_3]$. Kurangi baris kedua dengan baris pertama. Baris kedua menjadi $(0,1,1\mid-1,1,0)$. Kurangi baris ketiga dengan baris kedua, sehingga $(0,0,1\mid1,-1,1)$. Kurangi baris kedua dengan baris ketiga, menghasilkan $(0,1,0\mid-2,2,-1)$. Kurangi dua kali baris kedua dari baris pertama.

```math
A^{-1}=\begin{bmatrix}5&-4&2\\-2&2&-1\\1&-1&1\end{bmatrix}.
```
Verifikasi baris: baris pertama $AA^{-1}$ adalah baris pertama invers ditambah dua kali baris kedua, yaitu $(1,0,0)$; baris kedua adalah jumlah dengan koefisien $1,3,1$, yaitu $(0,1,0)$; baris ketiga adalah baris kedua ditambah dua kali baris ketiga, yaitu $(0,0,1)$.

E5. Kolom kedua dua kali kolom pertama. Vektor $(-2,1,0)^T$ dikirim menjadi nol. Matriks singular.

E6. $P_{13}T_{21}(4)D_3(1/2)$. Faktor yang dilakukan terakhir harus dibatalkan terlebih dahulu, sehingga faktor invers ditulis dalam urutan terbalik.

E7. Setiap baris $P$ adalah baris identitas yang berbeda. Maka hasil kali baris ke-$i$ dengan baris ke-$j$ adalah satu jika $i=j$ dan nol jika tidak. Itu adalah entri ke-$(i,j)$ dari $PP^T$, sehingga $PP^T=I$. Karena $P$ persegi, $P^{-1}=P^T$.

E8. $S^{-1}=\begin{bmatrix}1&-1\\0&1\end{bmatrix}$. Perkalian memberi $B=\begin{bmatrix}2&1\\0&3\end{bmatrix}$. Invers $SA^{-1}S^{-1}=\begin{bmatrix}1/2&-1/6\\0&1/3\end{bmatrix}$.

E9. $(2N)^4=16N^4=O$. Maka $(I-2N)^{-1}=I+2N+4N^2+8N^3$. Perkalian dua sisi memberikan $I-16N^4=I$.

E10. Ambil $A,B$ persegi dengan ukuran sama, dan ketiganya $A,B,A+B$ invertibel. Faktorisasi $A^{-1}+B^{-1}=B^{-1}(A+B)A^{-1}$ menunjukkan jumlah invertibel. Membalik produk memberi $A(A+B)^{-1}B$.

## Cek penguasaan

Sebelum lanjut, jelaskan tiga invers operasi baris tanpa menghafal matriksnya. Buktikan bahwa eliminasi yang menghasilkan identitas benar-benar mencatat invers, bukan sekadar kandidat. Bedakan invers dua sisi persegi dari invers satu sisi untuk matriks persegi panjang.

Jika sering salah urutan, ulangi latihan 16–18 dan 34–37. Jika ragu apakah invers ada, ulangi latihan 3–7 dan 22–24. Jika terbiasa menganggap matriks seperti bilangan, ulangi latihan 40–42 dan E10.
