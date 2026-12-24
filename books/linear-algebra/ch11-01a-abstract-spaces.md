# Bab 11.1 A — Ruang vektor abstrak dan operator linear

**Prasyarat:** basis, dimensi, inti dan citra dari bab terdahulu; turunan dan integral tentu dari Kalkulus I.

## 1. Aksioma ruang vektor atas suatu lapangan

Vektor tidak selalu berbentuk daftar bilangan atau anak panah. Pertimbangkan dua polinomial $p(t)=2+3t$ dan $q(t)=1-t$. Kita dapat menjumlahkannya menjadi $3+2t$ atau mengalikan $p$ dengan skalar $4$. Hasilnya masih polinomial.

Pertanyaan pokoknya bukan bentuk luar objek tersebut, melainkan operasi apa yang dapat dilakukan dan aturan apa yang dipatuhi.

### Istilah dan dasar pengetahuan

*Vektor* berasal dari Latin *vector*, pembawa. Dalam geometri, vektor membawa perpindahan. Dalam aljabar linear, pengertian tersebut diperluas.

*Abstrak* berasal dari Latin *abstrahere*, menarik atau memisahkan. Kita memisahkan aturan dari objek konkret. *Aksioma* berasal dari Yunani *axiōma*, sesuatu yang dianggap layak diterima. Aksioma merupakan titik awal penalaran, tidak sama dengan teorema yang diturunkan darinya.

*Lapangan* (*field*) adalah sistem skalar yang memiliki aturan aritmetika tertentu, termasuk invers perkalian bagi setiap skalar tak nol. Bilangan real $\mathbb R$, rasional $\mathbb Q$ dan kompleks $\mathbb C$ merupakan lapangan. Bilangan bulat $\mathbb Z$ bukan lapangan karena, misalnya, invers perkalian $2$ bukan bilangan bulat.

### Definisi

Misalkan $\mathbb F$ suatu lapangan. Ruang vektor $V$ atas $\mathbb F$ memiliki dua operasi:

```math
+\colon V\times V\to V,\qquad
\cdot\colon\mathbb F\times V\to V.
```

Operasi pertama menerima dua vektor. Operasi kedua menerima skalar dan vektor. Kedua hasil harus berada dalam $V$. Ini disebut sifat tertutup.

Untuk setiap $u,v,w\in V$ dan $\alpha,\beta\in\mathbb F$, berlaku delapan aksioma:

| Aksioma | Pernyataan |
|---|---|
| Penjumlahan komutatif | $u+v=v+u$ |
| Penjumlahan asosiatif | $(u+v)+w=u+(v+w)$ |
| Identitas aditif | Ada $0_V$ dengan $u+0_V=u$ |
| Invers aditif | Ada $-u$ dengan $u+(-u)=0_V$ |
| Identitas skalar | $1u=u$ |
| Asosiativitas skalar | $(\alpha\beta)u=\alpha(\beta u)$ |
| Distributif penjumlahan vektor | $\alpha(u+v)=\alpha u+\alpha v$ |
| Distributif penjumlahan skalar | $(\alpha+\beta)u=\alpha u+\beta u$ |

Skalar nol $0_{\mathbb F}$ berbeda jenis dari vektor nol $0_V$. Vektor nol bisa berupa matriks nol, fungsi nol, polinomial nol atau objek lain. Definisi tidak mengharuskan adanya panjang, sudut, urutan besar-kecil atau perkalian dua vektor. Struktur itu membutuhkan definisi tambahan.

### Ketunggalan identitas, pembatalan dan invers

Andaikan $z,z'$ sama-sama identitas penjumlahan. Karena $z'$ identitas, $z+z'=z$. Karena $z$ identitas dan penjumlahan komutatif, $z+z'=z'$. Maka $z=z'$.

Aksioma mengasumsikan keberadaan identitas. Ketunggalannya merupakan akibat yang kita buktikan.

Jika $u+v=u+w$, tambahkan invers aditif $-u$:

```math
(-u)+(u+v)=(-u)+(u+w).
```

Asosiativitas memungkinkan kita menggabungkan $-u$ dan $u$. Kedua sisi menjadi $v=w$. Inilah hukum pembatalan.

Jika $v,w$ invers aditif bagi $u$, maka $u+v=0_V=u+w$. Pembatalan membuktikan $v=w$.

### Tiga identitas penting

Pertama, skalar nol kali vektor adalah vektor nol. Distributivitas memberi

```math
0_{\mathbb F}u=(0_{\mathbb F}+0_{\mathbb F})u
=0_{\mathbb F}u+0_{\mathbb F}u.
```

Sisi kiri sama dengan $0_{\mathbb F}u+0_V$. Pembatalan memberi $0_{\mathbb F}u=0_V$.

Kedua, skalar sembarang kali vektor nol menghasilkan vektor nol.

```math
\alpha0_V=\alpha(0_V+0_V)=\alpha0_V+\alpha0_V.
```

Pembatalan kembali memberi $\alpha0_V=0_V$.

Ketiga, mengalikan dengan negatif satu memberi invers aditif.

```math
u+(-1)u=1u+(-1)u=(1-1)u=0_V.
```

Ketunggalan invers memberi $(-1)u=-u$.

Jika $\alpha u=0_V$ dan $\alpha\ne0_{\mathbb F}$, invers perkalian tersedia:

```math
u=(\alpha^{-1}\alpha)u
=\alpha^{-1}(\alpha u)=\alpha^{-1}0_V=0_V.
```

Jadi $\alpha u=0_V$ hanya mungkin jika skalar nol atau vektor nol. Langkah ini menggunakan sifat lapangan, bukan asumsi bahwa pembagian selalu boleh dilakukan.

### Contoh, bukan contoh dan uji subruang

Garis $W=\{(2s,-s):s\in\mathbb R\}$ melalui asal merupakan ruang vektor dengan operasi koordinat biasa. Penjumlahan menggabungkan parameternya dan perkalian skalar mengalikan parameternya. Garis $y=2x+1$ tidak mempunyai vektor nol sehingga bukan subruang.

Semua fungsi real pada domain tetap $X$ merupakan ruang vektor real dengan operasi titik demi titik.

```math
(f+g)(t)=f(t)+g(t),\qquad
(\alpha f)(t)=\alpha f(t).
```

Setiap aksioma berlaku karena aturan bilangan real berlaku pada setiap titik. Fungsi kontinu pada interval tetap merupakan subruang, demikian pula fungsi terdiferensialkan. Kedua sifat dipertahankan oleh kombinasi linear. Fungsi tak negatif bukan subruang: $f(t)=1$ berada di dalamnya, tetapi $(-1)f$ tidak.

Jika $W$ merupakan bagian dari ruang vektor $V$ dengan operasi yang diwarisi, kita tidak perlu membuktikan ulang setiap aksioma. Cukup buktikan $W$ tak kosong dan

```math
u,v\in W,\quad \alpha,\beta\in\mathbb F
\quad\Longrightarrow\quad \alpha u+\beta v\in W.
```

Ambil salah satu unsur $w$ dan kalikan dengan nol untuk mendapat vektor nol. Pilihan $\alpha=\beta=1$ memberikan penutupan penjumlahan. Pilihan $\alpha=-1,\beta=0$ memberi invers.

Himpunan kosong gagal karena tidak mempunyai vektor nol, meskipun syarat untuk setiap pasangan anggotanya benar secara kosong.

### Operasi bisa berbeda dari operasi biasa

Pada himpunan bilangan real, definisikan operasi baru:

```math
u\oplus v=u+v-3,\qquad
\alpha\odot u=3+\alpha(u-3).
```

Operasi sisi kanan adalah aritmetika biasa. Pemetaan $\phi(u)=u-3$ bijektif dan memenuhi

```math
\phi(u\oplus v)=\phi(u)+\phi(v),\qquad
\phi(\alpha\odot u)=\alpha\phi(u).
```

Karena $\phi$ bijektif dan mempertahankan kedua operasi, semua aksioma dipindahkan dari ruang real biasa. Identitas aditif barunya $3$ sebab $u\oplus3=u$, dan invers aditif bagi $u$ ialah $6-u$.

Artinya, menyebut himpunan saja belum menentukan ruang. Lapangan skalar dan kedua operasi juga perlu dinyatakan.

## 2. Ruang matriks, ruang polinomial dan basis

Kombinasi linear, rentang, kebebasan linear dan basis dapat didefinisikan hanya dengan aksioma di atas.

Daftar berurutan $B=(b_1,\dots,b_n)$ menjadi basis jika merentang $V$ dan bebas linear. Setiap $v$ dapat ditulis

```math
v=c_1b_1+\cdots+c_nb_n.
```

Koefisiennya unik: kurangkan dua penulisan, lalu kebebasan linear memaksa setiap selisih koefisien menjadi nol.

```math
[v]_B=\begin{bmatrix}c_1\\\vdots\\c_n\end{bmatrix}.
```

Vektor $v$ tidak bergantung pada basis. Kolom koordinat $[v]_B$ bergantung pada pilihan dan urutannya.

*Basis* berasal dari Yunani *basis*, langkah atau landasan. *Dimensi* berasal dari Latin *dimensio*, pengukuran. Di ruang berdimensi hingga, dimensi ialah jumlah unsur dalam sembarang basis. Ketunggalan jumlah mengikuti teorema pertukaran basis, yang hanya memakai kombinasi linear.

### Ruang matriks

$M_{m\times n}(\mathbb F)$ adalah semua matriks berukuran $m\times n$ dengan entri di $\mathbb F$. Penjumlahan dan perkalian skalar dilakukan per entri. Semua aksioma mengikuti aturan pada setiap entri. Vektor nolnya matriks semua entri nol.

Perkalian dua matriks tidak diperlukan. Bahkan bila ukuran bukan persegi, perkalian dua matriks berukuran sama mungkin tidak terdefinisi.

Definisikan $E_{ij}$ sebagai matriks yang bernilai $1$ pada posisi $(i,j)$ dan nol di tempat lain. Contoh:

```math
E_{11}=\begin{bmatrix}1&0\\0&0\end{bmatrix},
\quad E_{12}=\begin{bmatrix}0&1\\0&0\end{bmatrix},
```

```math
E_{21}=\begin{bmatrix}0&0\\1&0\end{bmatrix},
\quad E_{22}=\begin{bmatrix}0&0\\0&1\end{bmatrix}.
```

Setiap matriks dapat ditulis

```math
A=\sum_{i=1}^m\sum_{j=1}^na_{ij}E_{ij}.
```

Ini membuktikan perentangan. Jika kombinasi $E_{ij}$ adalah nol, lihat entri $(i,j)$. Hanya satu matriks basis menyumbang pada posisi tersebut, sehingga koefisiennya harus nol. Berlaku untuk setiap posisi.

```math
\dim M_{m\times n}(\mathbb F)=mn.
```

Untuk $A=\begin{bmatrix}3&-1&4\\2&0&5\end{bmatrix}$, basis urutan baris $(E_{11},E_{12},E_{13},E_{21},E_{22},E_{23})$ memberikan koordinat $(3,-1,4,2,0,5)^T$. Urutan kolom memberikan $(3,2,-1,0,4,5)^T$. Objek aslinya sama.

### Basis matriks tidak standar

Di $M_{2\times2}(\mathbb R)$, ambil

```math
F_1=E_{11}+E_{22},\quad F_2=E_{12},
\quad F_3=E_{21},\quad F_4=E_{22}.
```

Tiga terakhir dan $F_1-F_4=E_{11}$ membentuk semua basis standar. Keempatnya merentang ruang dimensi empat, maka juga bebas linear.

```math
\begin{bmatrix}2&-3\\5&7\end{bmatrix}
=2F_1-3F_2+5F_3+5F_4.
```

Koefisien terakhir $5$, bukan $7$, sebab $2F_1$ sudah menyumbang $2$ ke entri kanan bawah.

Matriks simetris memenuhi $S^T=S$. Transpos linear, sehingga kombinasi linear matriks simetris tetap simetris. Basis untuk ukuran $2\times2$ ialah $E_{11},E_{22},E_{12}+E_{21}$.

Untuk ukuran $n\times n$, terdapat $n$ entri diagonal dan $n(n-1)/2$ pasangan di luar diagonal. Matriks antisimetri memenuhi $K^T=-K$, sehingga diagonalnya nol di atas $\mathbb R$. Basisnya $E_{ij}-E_{ji}$ untuk $i\lt j$.

```math
\dim\operatorname{Sym}_n=\frac{n(n+1)}2,
\qquad \dim\operatorname{Skew}_n=\frac{n(n-1)}2.
```

Setiap matriks persegi real terurai:

```math
A=\frac{A+A^T}2+\frac{A-A^T}2.
```

Suku pertama simetris, kedua antisimetri. Ketunggalan karena matriks yang sekaligus simetris dan antisimetri harus nol. Ini adalah contoh jumlah langsung subruang abstrak.

Matriks invertibel bukan subruang: nol tidak invertibel. Bahkan $A$ dan $-A$ invertibel tetapi jumlahnya nol.

### Ruang polinomial

Tuliskan $P_n(\mathbb F)$ untuk polinomial dengan derajat **paling tinggi** $n$, termasuk polinomial nol.

```math
p(t)=a_0+a_1t+\cdots+a_nt^n.
```

Polinomial derajat tepat $n$ bukan ruang: perkalian dengan nol menghasilkan polinomial nol, dan penjumlahan bisa menghapus suku tertinggi.

*Polinomial* terbentuk dari unsur Yunani *poly-* (banyak) dan Latin *nomen* (nama), melalui istilah matematika historis. Secara modern ia adalah jumlah hingga suku pangkat bulat tak negatif.

Basis standar:

```math
B=(1,t,t^2,\dots,t^n),\qquad\dim P_n=n+1.
```

Perentangan mengikuti definisi, kebebasan linear mengikuti ketunggalan koefisien. Pada real, kita dapat memandang polinomial sebagai fungsi pada interval panjang positif: jika dua polinomial sama pada interval, selisihnya memiliki tak berhingga akar, sehingga polinomial nol. Pada lapangan berhingga, polinomial formal dan fungsi pada semua anggota lapangan tidak selalu dapat diidentifikasi.

Contoh $p(t)=7-2t+3t^3$ di $P_3$ memiliki koordinat $(7,-2,0,3)^T$. Jangan menghilangkan nol pada koordinat ketiga.

### Basis polinomial tidak standar

Gunakan $C=(1,t-2,(t-2)^2)$ pada $P_2$. Jika kombinasi ketiganya nol, bandingkan koefisien $t^2$, kemudian $t$, kemudian konstanta. Semua koefisien kombinasi harus nol. Ada tiga unsur bebas di ruang dimensi tiga, maka basis.

Untuk $p(t)=t^2+3t+1$, letakkan $s=t-2$.

```math
p(t)=(s+2)^2+3(s+2)+1=s^2+7s+11.
```

Maka $[p]_C=(11,7,1)^T$.

Subruang $W=\{p\in P_3:p(2)=0\}$ tertutup terhadap kombinasi linear. Teorema faktor memberikan $p(t)=(t-2)q(t)$ untuk $q\in P_2$. Basisnya $(t-2,t(t-2),t^2(t-2))$. Kebebasan linear mengikuti karena perkalian dengan polinomial tak nol $t-2$ tidak menghasilkan nol kecuali faktor lain nol. Dimensi tiga.

Himpunan $\{p\in P_3:p(2)=1\}$ bukan subruang, karena tidak memuat nol.

### Dimensi tak hingga

Semua polinomial real $P$ membentuk ruang. Setiap daftar hingga polinomial mempunyai batas derajat maksimum $d$. Kombinasi linearnya tidak bisa menghasilkan $t^{d+1}$. Jadi tidak ada basis hingga.

Daftar $1,t,t^2,\dots$ adalah basis aljabar tak hingga: setiap polinomial hanya memakai sejumlah hingga unsur, bukan deret tak hingga. Ruang fungsi kontinu pada interval panjang positif juga tidak berdimensi hingga, sebab mengandung semua monomial yang bebas linear.

## 3. Transformasi linear antar ruang abstrak dan matriks dalam basis sebarang

Untuk dua ruang vektor $V,W$ di atas lapangan sama, peta $T:V\to W$ linear jika

```math
T(\alpha u+\beta v)=\alpha T(u)+\beta T(v)
```

untuk semua vektor dan skalar. Definisi ekuivalen dengan aditivitas dan homogenitas masing-masing.

*Transformasi* berakar pada Latin *transformare*, mengubah bentuk. *Linear* berasal dari Latin *linea*, garis. Pengertian modernnya adalah mempertahankan kombinasi linear, bukan sekadar menghasilkan garis.

Linearitas memaksa

```math
T(0_V)=T(0_{\mathbb F}v)=0_{\mathbb F}T(v)=0_W.
```

Jika $T(0_V)\ne0_W$, peta tidak linear. Namun syarat nol saja tidak cukup. Peta $T(p)=p^2$ pada semua polinomial memenuhi $T(0)=0$, tetapi $T(2p)=4p^2$ tidak sama dengan $2T(p)=2p^2$ jika $p=1$.

Jejak matriks $A\mapsto\operatorname{tr}(A)$ linear karena penjumlahan diagonal mematuhi kedua hukum. Peta $A\mapsto A+I$ tidak linear karena nol dikirim ke $I$.

### Inti dan citra

```math
\ker T=\{v\in V:T(v)=0_W\},\qquad
\operatorname{im}T=\{T(v):v\in V\}.
```

Keduanya subruang pada ruang masing-masing. Misalkan $u,v\in\ker T$. Maka $T(\alpha u+\beta v)=0_W$. Untuk citra, $\alpha T(u)+\beta T(v)=T(\alpha u+\beta v)$ masih anggota citra.

Jika domain berdimensi hingga, rank-nullity berlaku:

```math
\dim V=\dim\ker T+\dim\operatorname{im}T.
```

Buktinya: perluas basis inti menjadi basis domain. Citra unsur tambahan merentang citra; kombinasi nol dari citra unsur tambahan berarti kombinasi tersebut anggota inti. Kebebasan basis domain memaksa semua koefisiennya nol. Jadi citra unsur tambahan merupakan basis citra.

Peta injektif tepat jika inti nol; surjektif tepat jika citra sama dengan kodomain.

### Matriks transformasi

Misalkan basis terurut domain $B=(b_1,\dots,b_n)$ dan kodomain $C=(c_1,\dots,c_m)$. Tuliskan masukan $v=\sum_jx_jb_j$. Linearitas memberi

```math
T(v)=\sum_{j=1}^nx_jT(b_j).
```

Pemetaan koordinat juga linear karena representasi terhadap basis unik. Jadi

```math
[T(v)]_C=\sum_{j=1}^nx_j[T(b_j)]_C.
```

Bentuk matriks $m\times n$ dengan koordinat citra setiap unsur basis domain sebagai kolom.

```math
[T]_{C\leftarrow B}=
\begin{bmatrix}[T(b_1)]_C&\cdots &[T(b_n)]_C\end{bmatrix}.
```

```math
[T(v)]_C=[T]_{C\leftarrow B}[v]_B.
```

Panah pada indeks mengingatkan bahwa masukan menggunakan $B$ dan keluaran menggunakan $C$. Jangan mengganti $b_j$ dengan basis standar jika $B$ berbeda.

### Contoh operator matriks

Misalkan

```math
T\left(\begin{bmatrix}a&b\\c&d\end{bmatrix}\right)
=\begin{bmatrix}b&-a\\d&-c\end{bmatrix}.
```

Operator linear karena komponen keluarannya kombinasi linear dari entri masukan. Terhadap basis standar urutan baris, citra unsur basis:

```math
T(E_{11})=-E_{12},\ T(E_{12})=E_{11},
\ T(E_{21})=-E_{22},\ T(E_{22})=E_{21}.
```

```math
[T]=\begin{bmatrix}
0&1&0&0\\-1&0&0&0\\0&0&0&1\\0&0&-1&0
\end{bmatrix}.
```

Koordinat masukan $(2,3,4,5)^T$ dipetakan menjadi $(3,-2,5,-4)^T$. Susun kembali matriksnya, atau bandingkan dengan definisi langsung.

### Turunan sebagai operator linear

Untuk $n\ge1$, definisikan $D:P_n\to P_{n-1}$ dengan $D(p)=p'$. Hukum turunan penjumlahan dan perkalian skalar membuktikan linearitas.

Pada $P_3$ dan $P_2$ dengan basis pangkat menaik:

| Masukan | Citra | Koordinat keluaran |
|---|---|---|
| $1$ | $0$ | $(0,0,0)^T$ |
| $t$ | $1$ | $(1,0,0)^T$ |
| $t^2$ | $2t$ | $(0,2,0)^T$ |
| $t^3$ | $3t^2$ | $(0,0,3)^T$ |

```math
[D]=\begin{bmatrix}
0&1&0&0\\0&0&2&0\\0&0&0&3
\end{bmatrix}.
```

Untuk $p(t)=3+t-2t^2+4t^3$:

```math
[D]\begin{bmatrix}3\\1\\-2\\4\end{bmatrix}
=\begin{bmatrix}1\\-4\\12\end{bmatrix}.
```

Hasilnya $p'(t)=1-4t+12t^2$.

Inti $D$ adalah polinomial konstan, dimensi satu. Citra $D$ ialah seluruh $P_{n-1}$, karena setiap $t^k$ memiliki prapeta $t^{k+1}/(k+1)$ untuk $0\le k\le n-1$. Jadi surjektif tetapi tidak injektif.

### Integral dengan titik pangkal tetap

Definisikan $J_a:P_n\to P_{n+1}$:

```math
(J_ap)(t)=\int_a^t p(s)\,ds.
```

Titik pangkal menentukan konstanta. Hukum linearitas integral membuktikan peta ini linear. Untuk $a=0$ dan $n=2$, citra basis $1,t,t^2$ adalah $t,t^2/2,t^3/3$.

```math
[J_0]=\begin{bmatrix}
0&0&0\\1&0&0\\0&1/2&0\\0&0&1/3
\end{bmatrix}.
```

Menambah konstanta tetap $K\ne0$ kepada setiap hasil akan menjadikan peta tidak linear: nol dikirim ke $K$. Integral tak tentu memberikan keluarga antiturunan, bukan satu fungsi unik. Memilih titik pangkal tetap menentukan fungsi yang unik.

Untuk $a$ sebarang:

```math
J_a(t^k)=\frac{t^{k+1}-a^{k+1}}{k+1}.
```

Dari teorema dasar kalkulus, $DJ_ap=p$ sehingga inti $J_a$ nol. Citranya tepat subruang fungsi $q\in P_{n+1}$ dengan $q(a)=0$: syarat perlu karena integral dari $a$ sampai $a$ nol. Jika $q(a)=0$, maka $J_aDq=q-q(a)=q$, membuktikan syarat cukup.

Jadi $J_a$ injektif, tidak surjektif ke seluruh $P_{n+1}$.

Dua komposisi berbeda:

```math
DJ_ap=p,\qquad J_aDq=q-q(a).
```

Peta $Q=J_aD$ pada $P_{n+1}$ idempoten, sebab $Q^2q=Q(q-q(a))=q-q(a)=Qq$. Citra adalah polinomial yang nol di $a$, inti adalah konstanta. Ini proyeksi aljabar, belum tentu proyeksi ortogonal: konsep ortogonal membutuhkan hasil kali dalam yang akan dipelajari di bab berikut.

### Contoh basis tidak standar pada turunan

Ambil $D:P_2\to P_1$ dengan $B=(1,t-1,(t-1)^2)$ dan $C=(1,2(t-1))$. Kedua daftar merupakan basis, sebagaimana dapat diperiksa dengan membandingkan koefisien.

```math
D(1)=0,\qquad D(t-1)=1,\qquad D((t-1)^2)=2(t-1).
```

```math
[D]_{C\leftarrow B}=\begin{bmatrix}0&1&0\\0&0&1\end{bmatrix}.
```

Entri $2$ pada turunan kuadrat sudah terkandung dalam vektor basis kodomain kedua. Untuk $p=3+4(t-1)+5(t-1)^2$, koordinat masuk $(3,4,5)^T$ menjadi $(4,5)^T$. Kembali ke polinomial menghasilkan $4+10(t-1)$.

### Perubahan basis dan komposisi

Jika $B'$ basis domain baru, $C'$ basis keluaran baru, tetapkan $S=[\operatorname{id}_V]_{B\leftarrow B'}$ dan $R=[\operatorname{id}_W]_{C\leftarrow C'}$. Keduanya invertibel sebagai perubahan koordinat.

```math
[T]_{C'\leftarrow B'}=R^{-1}[T]_{C\leftarrow B}S.
```

Ikuti perjalanan koordinat: dari $B'$ ke $B$, terapkan $T$, lalu dari $C$ ke $C'$. Jika domain dan kodomain sama serta perubahan basisnya sama, rumus menjadi similarity.

```math
[U\circ T]_{E\leftarrow B}=
[U]_{E\leftarrow C}[T]_{C\leftarrow B}.
```

Basis keluaran $T$ harus cocok dengan basis masukan $U$ agar perkalian tersebut mewakili komposisi yang dimaksud.

## Ringkasan pemahaman

Ruang vektor ditentukan oleh lapangan skalar, kedua operasi dan aksiomanya. Koordinat adalah representasi terhadap basis, bukan objek asli. Linearitas memungkinkan matriks menggambarkan operator antar ruang abstrak berdimensi hingga. Turunan dan integral dengan titik pangkal tetap memenuhi aturan linearitas, sehingga dapat dipelajari lewat inti, citra, komposisi dan representasi matriks.

## Latihan bertahap

Kerjakan dahulu tanpa membaca jawaban. Untuk pertanyaan ruang vektor, nyatakan operasi dan lapangan yang digunakan. Untuk matriks representasi, tulis basis secara terurut.

### A. Struktur dan aksioma

1. Buktikan $-0_V=0_V$.
2. Buktikan $-(-u)=u$.
3. Buktikan $-(u+v)=(-u)+(-v)$.
4. Buktikan $(-\alpha)u=-(\alpha u)$.
5. Jika $3u=3v$ di atas $\mathbb R$, buktikan $u=v$.
6. Apakah $\mathbb Z$ dengan operasi biasa merupakan ruang vektor atas $\mathbb Q$?
7. Apakah $\mathbb Q$ dengan operasi biasa merupakan ruang vektor atas $\mathbb Q$?
8. Buktikan garis $\{(s,4s):s\in\mathbb R\}$ subruang.
9. Apakah garis $\{(s,4s+2):s\in\mathbb R\}$ subruang?
10. Apakah himpunan $\{(x,y):xy=0\}$ merupakan subruang real dari $\mathbb R^2$?
11. Buktikan himpunan fungsi real genap pada $\mathbb R$ adalah subruang dari semua fungsi real.
12. Apakah fungsi kontinu dengan $f(0)=2$ membentuk subruang?
13. Untuk operasi geser $u\oplus v=u+v+4$ dan $\alpha\odot u=-4+\alpha(u+4)$, cari identitas aditif dan invers dari $7$.
14. Buktikan operasi geser pada nomor 13 memenuhi aksioma ruang vektor melalui suatu bijeksi.
15. Berapa dimensi $\mathbb C$ sebagai ruang atas $\mathbb R$, dan sebagai ruang atas $\mathbb C$? Jelaskan.

### B. Matriks dan polinomial

16. Berapa dimensi $M_{3\times4}(\mathbb R)$?
17. Tuliskan basis standar $M_{1\times3}(\mathbb R)$.
18. Cari koordinat $\begin{bmatrix}1&7\\-2&4\\0&5\end{bmatrix}$ terhadap basis standar urutan baris.
19. Cari koordinat matriks nomor 18 jika urutannya menurut kolom.
20. Buktikan $E_{11}+E_{12},E_{12},E_{22}$ bebas linear.
21. Apakah matriks nomor 20 merentang $M_{2\times2}$? Tambahkan satu unsur sehingga menjadi basis.
22. Dengan tambahan $E_{21}$ sebagai unsur keempat, cari koordinat $\begin{bmatrix}2&-1\\6&4\end{bmatrix}$ terhadap basis nomor 21.
23. Cari basis subruang matriks $2\times2$ dengan jejak nol.
24. Berapa dimensi matriks segitiga atas berukuran $4\times4$?
25. Tentukan basis matriks simetris berukuran $3\times3$.
26. Uraikan $\begin{bmatrix}2&6\\-2&4\end{bmatrix}$ menjadi bagian simetris dan antisimetri.
27. Apakah matriks $2\times2$ dengan determinan nol selalu membentuk subruang?
28. Cari koordinat $4-3t^2+6t^4$ di $P_4$ terhadap basis standar.
29. Buktikan himpunan polinomial berderajat tepat $3$ tidak tertutup terhadap penjumlahan.
30. Cari koordinat $t^2+5t+2$ terhadap $(1,t+1,(t+1)^2)$.
31. Buktikan $(1,t+1,t^2+2)$ adalah basis $P_2$.
32. Cari koordinat $3t^2+2t+1$ terhadap basis nomor 31.
33. Cari basis dan dimensi $\{p\in P_3:p(0)=p(1)=0\}$.
34. Cari basis subruang polinomial genap di $P_5$.
35. Buktikan ruang semua polinomial real tidak dapat direntang oleh empat polinomial sembarang.

### C. Operator linear

36. Tentukan apakah $T:P_2\to\mathbb R$ dengan $T(p)=p(3)$ linear, kemudian cari matriksnya.
37. Cari inti transformasi nomor 36.
38. Tentukan apakah $T(p)=p(0)+1$ linear.
39. Tentukan apakah $T(p)=p(1)^2$ linear. Jangan hanya memeriksa nol.
40. Cari matriks transpos $T:M_{2\times2}\to M_{2\times2}$ dalam basis standar urutan baris.
41. Cari dimensi inti operator pada $M_{2\times2}$ yang mengambil bagian antisimetri.
42. Tuliskan matriks turunan $D:P_4\to P_3$ dalam basis standar.
43. Gunakan matriks nomor 42 untuk menurunkan $2-3t+4t^2-t^4$.
44. Cari matriks $D:P_2\to P_1$ terhadap basis $B=(1,t+2,(t+2)^2)$ dan $C=(1,t+2)$.
45. Cari matriks $J_0:P_1\to P_2$ terhadap basis standar.
46. Cari matriks $J_2:P_1\to P_2$ terhadap basis standar.
47. Berikan basis citra $J_2$ dari nomor 46.
48. Cari $J_2Dq$ untuk $q(t)=t^3-2t+7$. Apakah sama dengan $q$?
49. Cari $DJ_2p$ untuk $p(t)=3t^2-4$.
50. Cari matriks evaluasi $T(p)=(p(0),p(1))$ dari $P_2$ ke $\mathbb R^2$ dalam basis standar. Tentukan inti dan rank.
51. Cari matriks operator $T(A)=A^T-A$ pada $M_{2\times2}$ dengan basis standar urutan baris.
52. Peta $T:P_2\to P_2$ didefinisikan sebagai $Tp(t)=p(t+1)$. Cari matriks dalam basis standar, dan buktikan invertibel.

## Pembahasan latihan

1. $0_V+0_V=0_V$, sehingga $0_V$ invers aditif dirinya sendiri. Ketunggalan invers menyelesaikan pembuktian.
2. $(-u)+u=0_V$, jadi $u$ invers aditif $-u$.
3. Tambahkan $(-u)+(-v)$ ke $u+v$, susun ulang dengan komutativitas/asosiativitas, hasil nol. Ketunggalan invers memberi kesamaan.
4. $\alpha u+(-\alpha)u=(\alpha-\alpha)u=0_V$. Ketunggalan invers memberi hasil.
5. Kalikan kedua sisi dengan $1/3$ sehingga $u=v$.
6. Tidak. $1\in\mathbb Z$ tetapi $(1/2)1\notin\mathbb Z$.
7. Ya. Kedua operasi tertutup dan sifat aritmetika lapangan $\mathbb Q$ memberi semua aksioma.
8. Himpunan memuat nol. Kombinasi $\alpha(s,4s)+\beta(r,4r)$ sama dengan $(\alpha s+\beta r,4(\alpha s+\beta r))$, kembali di garis.
9. Tidak, karena $(0,0)$ tidak memenuhi persamaan.
10. Tidak. $(1,0)$ dan $(0,1)$ anggota tetapi jumlah $(1,1)$ bukan anggota.
11. Fungsi nol genap. Jika $f,g$ genap, $(\alpha f+\beta g)(-t)=\alpha f(t)+\beta g(t)$, sehingga kombinasi genap.
12. Tidak. Fungsi nol gagal memenuhi nilai $2$ di titik nol.
13. Identitas $-4$. Untuk $7\oplus v=-4$ diperoleh $7+v+4=-4$, jadi $v=-15$.
14. Gunakan $\phi(u)=u+4$. Peta bijektif, $\phi(u\oplus v)=u+v+8=\phi(u)+\phi(v)$ dan $\phi(\alpha\odot u)=\alpha\phi(u)$. Aksioma diwarisi.
15. Basis real $(1,i)$, sebab setiap kompleks berbentuk $a+bi$ secara unik; dimensi dua. Basis kompleks $(1)$, dimensi satu.
16. $3\cdot4=12$.
17. $(E_{11},E_{12},E_{13})$, yaitu tiga matriks baris dengan satu angka satu dan lainnya nol.
18. $(1,7,-2,4,0,5)^T$.
19. $(1,-2,0,7,4,5)^T$.
20. Jika $a(E_{11}+E_{12})+bE_{12}+cE_{22}=0$, entri kiri atas memberi $a=0$, kanan atas memberi $a+b=0$, kanan bawah $c=0$. Maka bebas.
21. Tidak, semua entri kiri bawah nol. Tambah $E_{21}$ sehingga semua $E_{ij}$ terentang.
22. Koefisien pertama $2$, kedua $-3$ karena $2-3=-1$, ketiga $4$, keempat $6$. Kolomnya $(2,-3,4,6)^T$.
23. Basis $(E_{11}-E_{22},E_{12},E_{21})$. Matriks memiliki bentuk $\begin{bmatrix}a&b\\c&-a\end{bmatrix}$ dengan koefisien unik.
24. $4+3+2+1=10$, sebanyak posisi di atas dan pada diagonal.
25. $(E_{11},E_{22},E_{33},E_{12}+E_{21},E_{13}+E_{31},E_{23}+E_{32})$; keenam entri bebas menentukan matriks.
26. Bagian simetris $\begin{bmatrix}2&2\\2&4\end{bmatrix}$, antisimetri $\begin{bmatrix}0&4\\-4&0\end{bmatrix}$; jumlah sama dengan masukan.
27. Tidak. $E_{11}$ dan $E_{22}$ singular, tetapi jumlahnya identitas, invertibel.
28. $(4,0,-3,0,6)^T$.
29. Ambil $t^3+t$ dan $-t^3$. Jumlahnya $t$, bukan derajat tiga.
30. Tulis $s=t+1$. Maka $t^2+5t+2=(s-1)^2+5(s-1)+2=s^2+3s-2$. Koordinat $(-2,3,1)^T$.
31. Kombinasi nol $a+b(t+1)+c(t^2+2)=0$ memberi $c=0$, kemudian $b=0$, kemudian $a=0$. Tiga vektor bebas di $P_2$ menjadi basis.
32. Koefisien kuadrat $3$, linear $2$. Konstanta tersumbang $2+6=8$, jadi koefisien pertama $-7$. Kolom $(-7,2,3)^T$.
33. Teorema faktor memberi $p=t(t-1)(a+bt)$. Basis $(t(t-1),t^2(t-1))$, dimensi dua.
34. Basis $(1,t^2,t^4)$ karena koefisien pangkat ganjil harus nol; dimensi tiga.
35. Ambil $d$ sebagai derajat tertinggi empat polinomial yang tak nol (jika semuanya nol hasilnya jelas). Kombinasi linear tidak merentang $t^{d+1}$.
36. Evaluasi pada titik tetap mempertahankan kombinasi linear. Matriksnya $\begin{bmatrix}1&3&9\end{bmatrix}$.
37. $\ker T=\{(t-3)(a+bt):a,b\in\mathbb R\}$, basis $(t-3,t(t-3))$.
38. Tidak; $T(0)=1$.
39. Tidak. Pada $p=1$, $T(2p)=4$ sedangkan $2T(p)=2$.
40. Transpos menukar koordinat kedua dan ketiga:
```math
[T]=\begin{bmatrix}1&0&0&0\\0&0&1&0\\0&1&0&0\\0&0&0&1\end{bmatrix}.
```
41. Inti adalah semua matriks simetris, dimensi tiga.
42. Citra monomial menghasilkan
```math
[D]=\begin{bmatrix}0&1&0&0&0\\0&0&2&0&0\\0&0&0&3&0\\0&0&0&0&4\end{bmatrix}.
```
43. Koordinat hasil $(-3,8,0,-4)^T$, yaitu $-3+8t-4t^3$.
44. Citra $0,1,2(t+2)$ memberi $\begin{bmatrix}0&1&0\\0&0&2\end{bmatrix}$.
45. Kolom $t,t^2/2$ memberi $\begin{bmatrix}0&0\\1&0\\0&1/2\end{bmatrix}$.
46. Kolom $t-2,(t^2-4)/2$ memberi $\begin{bmatrix}-2&-2\\1&0\\0&1/2\end{bmatrix}$.
47. $(t-2,t^2-4)$, karena kedua citra basis bebas dan faktor skalar tak nol tidak mengubah rentang.
48. $q(2)=8-4+7=11$, maka $J_2Dq=q-11=t^3-2t-4$, bukan $q$.
49. Integral dari $2$ ke $t$ ialah $t^3-4t$ (nilai pada $2$ nol). Turunannya $3t^2-4=p$.
50. Matriks $\begin{bmatrix}1&0&0\\1&1&1\end{bmatrix}$ mempunyai dua pivot. Inti polinomial nol di $0,1$, yaitu rentang $t(t-1)$. Rank dua.
51. Citra $E_{11},E_{22}$ nol, citra $E_{12}=E_{21}-E_{12}$ dan citra $E_{21}=E_{12}-E_{21}$:
```math
[T]=\begin{bmatrix}0&0&0&0\\0&-1&1&0\\0&1&-1&0\\0&0&0&0\end{bmatrix}.
```
52. Citra $1,t+1,t^2+2t+1$, jadi
```math
[T]=\begin{bmatrix}1&1&1\\0&1&2\\0&0&1\end{bmatrix}.
```
Determinan satu. Alternatif: inversnya adalah penggeseran $p(t-1)$.

## Evaluasi mandiri

Nilai setiap soal maksimum empat poin: satu untuk pemilihan definisi, dua untuk langkah, satu untuk kesimpulan. Target 32/40. Jika bagian aksioma belum dikuasai, kembali ke §1; jika gagal koordinat, ke §2; jika keliru citra basis atau domain, ke §3.

1. Buktikan bahwa $\alpha u=\alpha v$ dengan $\alpha\ne0$ menghasilkan $u=v$. Jelaskan mengapa sifat lapangan penting.
2. Periksa apakah fungsi terdiferensialkan dengan syarat $f'(0)=0$ membentuk subruang. Apakah dengan syarat $f'(0)=1$ juga?
3. Jika operasi $u\oplus v=u+v-5$ dan $\alpha\odot u=5+\alpha(u-5)$, cari nol baru, invers aditif dari $9$, serta bijeksi yang menunjukkan ruang tersebut sah.
4. Cari basis dan dimensi subruang matriks simetris $2\times2$ dengan jejak nol.
5. Cari koordinat $2t^2-5t+4$ terhadap basis $(1,t-3,(t-3)^2)$.
6. Cari matriks $T:P_2\to P_1$ dengan $Tp(t)=p'(t)+p(0)$ dalam basis standar. Tentukan inti dan citra.
7. Cari matriks turunan $D:P_3\to P_2$ terhadap $B=(1,t,t^2,t^3)$ dan $C=(1,t,3t^2)$.
8. Untuk $J_{-1}:P_1\to P_2$, cari matriks basis standar dan buktikan citra tepat subruang $q(-1)=0$.
9. Untuk operator $T:P_2\to P_2$ dengan $T(p)=p-p(1)$, buktikan linear dan idempoten. Tentukan inti dan citra.
10. Cari matriks $T:M_{2\times2}\to\mathbb R^2$ yang mengambil jumlah setiap baris terhadap basis domain $(E_{11}+E_{12},E_{12},E_{21},E_{22})$ dan basis standar kodomain. Gunakan untuk menghitung citra $\begin{bmatrix}3&4\\-1&5\end{bmatrix}$.

## Pembahasan evaluasi

1. Karena $\alpha\ne0$, invers $\alpha^{-1}\in\mathbb F$ tersedia. Kalikan kedua sisi dengan $\alpha^{-1}$, gunakan asosiativitas skalar dan identitas satu untuk mendapatkan $u=v$. Tanpa invers dalam sistem skalar, langkah ini tidak otomatis sah.
2. Fungsi nol memenuhi $f'(0)=0$. Hukum linearitas turunan memastikan $(\alpha f+\beta g)'(0)=0$ untuk dua anggota. Jadi subruang. Syarat $1$ tidak memuat fungsi nol, sehingga bukan subruang.
3. Identitas $5$. Persamaan $9\oplus v=5$ memberi $9+v-5=5$ sehingga $v=1$. Peta $\phi(u)=u-5$ bijektif dan memindahkan kedua operasi ke aritmetika biasa.
4. Matriksnya $\begin{bmatrix}a&b\\b&-a\end{bmatrix}$. Basis $(E_{11}-E_{22},E_{12}+E_{21})$, dimensi dua, karena representasi tersebut unik.
5. Dengan $s=t-3$, $2(s+3)^2-5(s+3)+4=2s^2+7s+7$. Koordinat $(7,7,2)^T$.
6. Citra $1,t,t^2$ berturut-turut $1,1,2t$. Maka
```math
[T]=\begin{bmatrix}1&1&0\\0&0&2\end{bmatrix}.
```
Inti terdiri dari $a+bt+ct^2$ dengan $a+b=0,c=0$, yaitu rentang $t-1$. Citra $P_1$ karena kedua vektor $1$ dan $2t$ berada di citra dan merentangnya.
7. Citra $0,1,2t,3t^2$. Vektor terakhir sudah merupakan unsur basis keluaran ketiga. Jadi
```math
[D]=\begin{bmatrix}0&1&0&0\\0&0&2&0\\0&0&0&1\end{bmatrix}.
```
8. $J_{-1}(1)=t+1$, $J_{-1}(t)=(t^2-1)/2$. Maka
```math
[J_{-1}]=\begin{bmatrix}1&-1/2\\1&0\\0&1/2\end{bmatrix}.
```
Setiap keluaran nol di $-1$. Sebaliknya jika $q(-1)=0$, maka dengan $p=q'\in P_1$ berlaku $J_{-1}p=q-q(-1)=q$.
9. Pengurangan evaluasi titik tetap merupakan peta linear. $T(p)(1)=0$ sehingga $T^2p=Tp-Tp(1)=Tp$. Inti konstanta, citra semua polinomial nol di $1$; setiap polinomial dengan syarat itu dipetakan ke dirinya.
10. Citra basis pertama $(2,0)^T$, kedua $(1,0)^T$, ketiga dan keempat $(0,1)^T$. Jadi
```math
[T]=\begin{bmatrix}2&1&0&0\\0&0&1&1\end{bmatrix}.
```
Koordinat masukan terhadap basis tersebut $(3,1,-1,5)^T$, bukan $(3,4,-1,5)^T$. Perkalian menghasilkan $(7,4)^T$, sama dengan jumlah setiap baris.

## Sumber dan batas cakupan

Rujukan utama R5a: Philip Korman, *Lectures on Linear Algebra and its Applications*, versi 15 Agustus 2023, §5.7 hlm. 184–191 (halaman PDF 190–197). Bagian aksioma dan ruang matriks/polinomial dibaca pada hlm. 184–186; transformasi dan matriksnya pada hlm. 187–189; keluarga latihan matriks, koordinat, turunan, integral, serta contoh peta linear/nonlinear pada hlm. 190–191.

Penyajian, contoh dan soal di sini ditulis ulang secara orisinal. Bukti ketunggalan, pembatalan, dimensi tak hingga, operasi geser, subruang simetris dan proyeksi aljabar merupakan pendalaman pedagogis yang diturunkan dari aksioma, bukan kutipan contoh sumber.

Tiga ketelitian pada sumber: ruang $P_n$ harus mencakup derajat paling tinggi $n$; rumus kolom pada hlm. 188 harus memakai $b_j$ dari basis domain yang dipilih, bukan otomatis basis standar; pada hlm. 189 koordinat turunan $t^3$ memiliki angka $3$ di posisi untuk $t^2$ sebagaimana matriks akhir sumber. Pada hlm. 191 rumus antiturunan tertulis tanpa pembagi pangkat, sedangkan matriks jawabannya benar. Bab ini memakai $\int t^k\,dt=t^{k+1}/(k+1)+C$ dengan konstanta ditetapkan oleh titik pangkal.

Inner product fungsi, Gram–Schmidt polinomial, Legendre dan Rodrigues pada hlm. 186–187 serta 190–191 merupakan bagian tersendiri setelah dasar aljabar abstrak ini. Bab sekarang tidak mengklaim seluruh §5.7 selesai.
