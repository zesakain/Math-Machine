# Bab 12.1 B — Dinamika diskret, rekurensi, dan matriks Markov

## Dari satu langkah menuju banyak langkah

Pemetaan linear $x\mapsto Ax$ mengubah suatu vektor menjadi vektor lain. Sekarang kita akan mengulangi pemetaan yang sama: hasil langkah pertama menjadi masukan langkah kedua, hasilnya menjadi masukan langkah ketiga, dan seterusnya.

Matriks yang sama dapat menghasilkan perilaku jangka panjang yang sangat berbeda. Ada keadaan awal yang menuju nol, ada yang berosilasi, ada yang menuju suatu distribusi tetap, dan ada pula yang menjadi tak terbatas. Kita akan memahami kondisi-kondisi tersebut menggunakan pangkat matriks, nilai eigen, dan bentuk Jordan.

Seluruh pembahasan memakai waktu diskret dengan indeks bilangan bulat, bukan persamaan diferensial dalam waktu kontinu.

## 1. Rekurensi linear dan pangkat matriks (LA12.05)

**Rekurensi** (*recurrence*, dari Latin *recurrere*, kembali berulang) adalah aturan yang menentukan suatu suku dari suku sebelumnya. **Diskret** (*discrete*, dari Latin *discretus*, terpisah) berarti indeks langkah mengambil nilai terpisah, dalam bab ini bilangan bulat tak negatif.

Misalkan $A$ matriks real persegi berukuran $m\times m$, dan $x_0\in\mathbb R^m$ telah ditentukan. Kita mempelajari rekurensi

```math
x_{k+1}=Ax_k,\qquad k=0,1,2,\ldots.
```

Simbol $x_k$ adalah vektor pada langkah ke-$k$. Simbol $x_0$ disebut keadaan awal (*initial state*). Matriks $A$ disebut matriks transisi karena mengatur perpindahan dari satu keadaan ke keadaan berikutnya.

Hitung tiga langkah pertama:

```math
x_1=Ax_0,\qquad x_2=A^2x_0,\qquad x_3=A^3x_0.
```

Pola umumnya

```math
\boxed{x_k=A^kx_0}.
```

Buktikan dengan induksi, bukan hanya mengamati tiga langkah. Pada $k=0$, $A^0=I$, sehingga $A^0x_0=x_0$. Andaikan formula benar pada $k$. Maka

```math
x_{k+1}=Ax_k=A(A^kx_0)=A^{k+1}x_0.
```

Dengan demikian formula benar untuk semua $k\ge0$. Rekurensi juga menentukan solusi unik karena setiap langkah dihitung langsung dari langkah sebelumnya. Tidak perlu matriks $A$ invertibel agar urutan maju terdefinisi.

### Contoh: dua komponen berkembang berbeda

Ambil

```math
A=\begin{pmatrix}2&0\\0&-1/2\end{pmatrix},
\quad x_0=\begin{pmatrix}3\\4\end{pmatrix}.
```

Maka

```math
x_k=\begin{pmatrix}3\cdot2^k\\4(-1/2)^k\end{pmatrix}.
```

Komponen pertama tumbuh, sedangkan komponen kedua berganti tanda dan menuju nol. Jadi mengatakan bahwa matriks tersebut mempunyai arah yang menyusut tidak berarti semua keadaan awal menuju nol.

Jika keadaan awal diganti menjadi $(0,4)^T$, komponen tumbuh tidak pernah muncul. Ini menunjukkan bahwa perilaku satu keadaan awal berbeda dari sifat stabilitas sistem untuk **semua** keadaan awal.

### Diagonalisasi dan pemisahan modus

Misalkan $A$ diagonalizable atas $\mathbb C$:

```math
A=PDP^{-1},\qquad D=\operatorname{diag}(\lambda_1,\ldots,\lambda_m).
```

Karena faktor $P^{-1}P$ bertetangga saling membatalkan, kita peroleh

```math
A^k=PD^kP^{-1}.
```

Jika kolom $P$ adalah vektor eigen $v_i$ dan $x_0=\sum_i c_i v_i$, maka

```math
x_k=\sum_{i=1}^{m}c_i\lambda_i^kv_i.
```

Masing-masing suku disebut **modus** (*mode*, dari Latin *modus*, cara atau ukuran). Satu modus berkembang dengan faktor $\lambda_i$ setiap langkah. Kata ini hanya membantu menyatakan komponen dari dekomposisi spektral, bukan asumsi baru.

Jika $|\lambda_i|\lt 1$, faktor $\lambda_i^k$ menuju nol. Bila $\lambda_i=-1$, faktor berganti tanda tanpa menyusut. Bila $\lambda_i=e^{i\theta}$, faktor berputar pada lingkaran kompleks dengan modulus satu. Bila $|\lambda_i|\gt 1$, modulus faktornya tumbuh tanpa batas.

Untuk matriks real dengan nilai eigen kompleks, dekomposisi dapat memakai vektor kompleks. Karena keadaan awal real, hasil keseluruhan tetap real. Pasangan modus konjugat memberikan komponen real ketika digabungkan.

### Contoh matriks tidak diagonal

Ambil

```math
A=\begin{pmatrix}3&-2\\2&-2\end{pmatrix}.
```

Nilai eigen diperoleh dari $\det(A-\lambda I)=\lambda^2-\lambda-2$, sehingga $\lambda=2,-1$. Vektor eigen untuk 2 adalah $(2,1)^T$ dan untuk $-1$ adalah $(1,2)^T$.

Jika $x_0=(5,4)^T$, selesaikan

```math
(5,4)^T=2(2,1)^T+1(1,2)^T.
```

Maka

```math
x_k=2\cdot2^k(2,1)^T+(-1)^k(1,2)^T.
```

Suku pertama tumbuh, suku kedua berosilasi. Rumus ini berlaku untuk semua langkah tanpa perlu melakukan perkalian matriks satu per satu.

### Pangkat matriks dan urutan komposisi

Jika dua langkah memakai matriks berbeda, misalnya $x_1=A_1x_0$, $x_2=A_2x_1$, maka $x_2=A_2A_1x_0$, bukan $A_1A_2x_0$. Formula $A^kx_0$ mensyaratkan matriks transisi yang sama pada setiap langkah. Kita tidak boleh memperluasnya ke sistem berubah waktu tanpa memperhatikan urutan produk.

**Dasar pengetahuan.** Formula pangkat matriks diperoleh lewat induksi. Dekomposisi modal berasal dari basis eigen jika basis lengkap tersedia. Apabila tidak lengkap, kita harus memakai bentuk Jordan, yang akan dibahas berikut.

## 2. Stabilitas spektral dan batas unit modulus (LA12.05, lanjutan)

Dalam bahasa sehari-hari, kata stabil dapat berarti banyak hal. Di sini kita membedakan definisi matematika secara eksplisit untuk sistem homogen $x_{k+1}=Ax_k$.

- **Stabil asimtotik menuju nol:** $A^kx_0\to0$ untuk setiap $x_0$.
- **Stabil dalam arti terbatas:** untuk setiap $x_0$, urutan $\{A^kx_0\}_{k\ge0}$ terbatas.
- **Tidak stabil:** ada keadaan awal yang lintasannya tidak terbatas.

Dalam sistem linear berdimensi hingga, keterbatasan untuk semua $x_0$ juga setara dengan adanya konstanta $M$ sehingga $\|A^kx\|\le M\|x\|$ bagi semua $k,x$. Untuk melihat arah yang mungkin tidak langsung, cukup pakai basis standar: jika setiap kolom $A^ke_i$ terbatas secara seragam terhadap $k$, maka setiap kombinasi kolom dibatasi oleh jumlah koefisien dikali batas kolom terbesar.

Kata asimtotik (*asymptotic*, dari Yunani *asymptōtos*, tidak bertemu) menekankan perilaku jangka panjang. Stabil asimtotik merupakan kondisi lebih kuat daripada sekadar lintasan terbatas.

### Radius spektral

**Spektrum** matriks adalah himpunan nilai eigennya. **Radius spektral** (*spectral radius*) adalah modulus terbesar di antara nilai eigen:

```math
\rho(A)=\max_{\lambda\in\sigma(A)}|\lambda|.
```

Kita menghitung nilai eigen atas $\mathbb C$ bahkan jika matriks real, supaya semua akar karakteristik dipertimbangkan.

Untuk matriks diagonalizable, kita sudah melihat bahwa $\rho(A)\lt 1$ menjamin semua modus menyusut. Tetapi bagaimana untuk matriks yang memiliki blok Jordan lebih besar dari satu?

### Pangkat blok Jordan

Misalkan satu blok Jordan berukuran $s$ ditulis $J=\lambda I+N$, dengan $N^s=0$. Karena $\lambda I$ dan $N$ berkomutasi, aturan binomial sah:

```math
J^k=\sum_{j=0}^{\min(k,s-1)}
\binom{k}{j}\lambda^{k-j}N^j.
```

Jika $\lambda=0$, maka $J=N$ nilpoten. Pangkat $J^k$ menjadi nol untuk $k\ge s$. Tidak perlu membaca formula dengan pembagian oleh $\lambda$.

Jika $\lambda\ne0$, untuk setiap $j$ tetap, $\binom{k}{j}$ berorde polinomial paling tinggi $k^j$. Ketika $0\lt |\lambda|\lt 1$, suku $k^j|\lambda|^{k-j}$ menuju nol. Kita dapat membuktikan ini tanpa kalkulus kontinu: untuk $r=|\lambda|\lt 1$, rasio berurutan dari $k^jr^k$ adalah $r(1+1/k)^j$ yang menuju $r$. Pilih bilangan $q$ dengan $r\lt q\lt 1$. Untuk semua $k$ cukup besar, rasio paling besar $q$; akibatnya suku-suku dibatasi oleh deret geometri yang menuju nol.

Jadi semua suku dalam pangkat blok menuju nol jika $|\lambda|\lt 1$, termasuk jika bloknya tidak diagonalizable.

Jika $|\lambda|=1$, blok berukuran satu memiliki pangkat terbatas. Namun untuk blok berukuran setidaknya dua, ambil vektor kedua dalam rantai Jordan, sehingga $N e_2=e_1$, $N^2e_2=0$. Maka

```math
J^ke_2=\lambda^ke_2+k\lambda^{k-1}e_1.
```

Komponen pertama memiliki modulus $k$. Jadi urutan tidak terbatas. Ini menunjukkan secara tegas bahwa modulus satu saja belum menjamin stabilitas.

### Teorema klasifikasi stabilitas

Dengan bentuk Jordan $A=PJP^{-1}$, perubahan basis invertibel tidak mengubah apakah suatu lintasan menuju nol atau terbatas. Alasannya: perkalian oleh matriks tetap merupakan pemetaan linear kontinu dengan batas norma; menggunakan $P^{-1}$ memberikan arah kebalikannya.

Dari analisis setiap blok diperoleh:

```math
A^k\longrightarrow0
\quad\Longleftrightarrow\quad\rho(A)\lt 1.
```

Bukti arah cukup: semua blok dengan modulus kurang dari satu menuju nol, maka $P J^kP^{-1}\to0$. Bukti arah perlu: jika ada nilai eigen $\lambda$ dengan $|\lambda|\ge1$, vektor eigen $v\ne0$ mempunyai $A^kv=\lambda^kv$, yang tidak menuju nol.

Lebih umum:

```math
\{A^k\}_{k\ge0}\text{ terbatas}
\Longleftrightarrow
\begin{cases}
\rho(A)\le1,\\
\text{setiap blok Jordan pada }|\lambda|=1\text{ berukuran }1.
\end{cases}
```

Nilai eigen yang seluruh blok Jordannya berukuran satu disebut **semisederhana** (*semisimple*). Nilai eigen boleh berulang; yang tidak boleh pada batas unit ialah rantai Jordan dengan panjang lebih dari satu.

Arah cukup mengikuti karena blok dengan modulus kurang dari satu menyusut, dan blok satuan berukuran satu memiliki modulus pangkat tetap satu. Arah perlu mengikuti karena nilai eigen di luar lingkaran satuan menimbulkan modus tak terbatas, dan rantai panjang pada lingkaran satuan menimbulkan faktor polinomial tak terbatas.

Jika contoh vektor yang dipakai kompleks sementara $A$ real, tulis vektor itu sebagai $u+iv$ dengan $u,v$ real. Apabila kedua lintasan real $A^ku,A^kv$ terbatas (atau keduanya menuju nol), lintasan kompleksnya juga demikian. Kontradiksi terhadap perilaku yang telah ditunjukkan. Jadi kesimpulan berlaku untuk keadaan awal real.

### Tiga contoh pembanding

**Contoh A: blok Jordan interior.**

```math
J=\begin{pmatrix}1/2&1\\0&1/2\end{pmatrix},
\qquad
J^k=\begin{pmatrix}2^{-k}&k2^{-(k-1)}\\0&2^{-k}\end{pmatrix}
\quad(k\ge1).
```

Walau memuat faktor $k$, semua entri menuju nol. Sistem stabil asimtotik.

**Contoh B: modulus satu semisederhana.**

```math
A=\operatorname{diag}(1,-1).
```

Lintasan $(u,(-1)^kv)^T$ terbatas untuk semua keadaan awal, tetapi umumnya tidak menuju nol.

**Contoh C: blok cacat pada batas unit.**

```math
A=\begin{pmatrix}1&1\\0&1\end{pmatrix}.
```

Pangkatnya $\begin{pmatrix}1&k\\0&1\end{pmatrix}$. Untuk $x_0=e_2$, lintasan $(k,1)^T$ tidak terbatas. Kedua nilai eigen adalah 1, tetapi tidak semisederhana.

### Keterbatasan tidak sama dengan konvergensi

Mungkin kita ingin mengetahui apakah $A^k$ sendiri mempunyai limit, bukan hanya terbatas. Analisis blok Jordan juga memberi kondisi:

- Semua nilai eigen mempunyai modulus paling besar satu.
- Jika modulus tepat satu, nilai eigennya harus $1$ dan seluruh bloknya berukuran satu.

Jika kondisi ini terpenuhi, blok interior menuju nol dan blok $\lambda=1$ berukuran satu tetap identitas. Maka $A^k$ konvergen.

Sebaliknya, apabila $A^k$ konvergen, ia pasti terbatas, sehingga tidak ada blok yang tumbuh. Nilai eigen batas $\lambda\ne1$ tidak dapat ada: untuk vektor eigen, $\lambda^k$ mempunyai modulus satu; jika limitnya $L$, maka $L=\lambda L$, dan $|L|=1$ sehingga $\lambda=1$.

Jika limitnya $L$, hasil tersebut memetakan ke ruang tetap $N(A-I)$, dan $L^2=L$ karena dalam basis Jordan limit terdiri dari diagonal nol dan satu. Ia proyektor aljabar (tidak selalu ortogonal terhadap produk dalam Euclidean). Ini memberikan gambaran bagaimana keadaan awal terurai menjadi bagian yang menetap dan yang hilang.

**Dasar pengetahuan.** Stabilitas jangka panjang adalah teorema spektral yang dibuktikan melalui struktur blok Jordan. Ia bukan teorema tentang satu lintasan terpilih atau sekadar besar entri matriks. Batas unit memerlukan pemeriksaan ukuran blok atau semisederhana, bukan hanya modulus nilai eigen.

## 3. Rekurensi skalar, matriks pendamping, dan Fibonacci (LA12.06)

Banyak rekurensi skalar tidak hanya bergantung pada suku terakhir, tetapi juga suku-suku sebelumnya. Kita dapat menuliskannya sebagai persamaan matriks orde pertama dengan menambahkan komponen keadaan.

### Matriks pendamping untuk orde dua

Misalkan suatu barisan $u_k$ memenuhi

```math
u_{k+1}=a u_k+b u_{k-1},\qquad k\ge1,
```

dengan $u_0,u_1$ diketahui. Jika $b\ne0$, rekurensi ini mempunyai orde dua; jika $b=0$, suku sebelumnya tidak berpengaruh sehingga perilaku efektif orde satu.

Bentuk vektor keadaan

```math
X_k=(u_k,u_{k-1})^T,\qquad k\ge1.
```

Maka

```math
X_{k+1}=
\begin{pmatrix}a&b\\1&0\end{pmatrix}X_k.
```

Matriks ini disebut **matriks pendamping** (*companion matrix*), karena ia menyimpan koefisien rekurensi bersama pergeseran komponen agar persamaan berorde lebih tinggi menjadi sistem matriks berorde satu.

Polinomial karakteristiknya

```math
\det\begin{pmatrix}\lambda-a&-b\\-1&\lambda\end{pmatrix}
=\lambda^2-a\lambda-b.
```

Maka bentuk pangkat rekurensi skalar berasal dari nilai eigen matriks pendamping. Jika akar karakteristik berbeda $\lambda_1,\lambda_2$, matriks dapat didiagonalkan di $\mathbb C$ dan solusi skalar berbentuk $u_k=c_1\lambda_1^k+c_2\lambda_2^k$.

Jika akar berulang $\lambda\ne0$, bentuk Jordan atau substitusi langsung memberi solusi $u_k=(c_1+c_2k)\lambda^k$. Koefisien ditentukan oleh dua kondisi awal. Jika akar berulang nol, maka $a=b=0$ dan $u_{k+1}=0$ bagi $k\ge1$: suku awal $u_0,u_1$ dapat dipilih bebas, sementara semua suku mulai $u_2$ nol. Jangan memaksa ekspresi dengan $\lambda^{-1}$ atau pembagian oleh nol pada kasus tersebut.

Untuk akar nol sederhana, formula diagonal dapat digunakan dengan konvensi pangkat nol pada langkah 0: $0^0$ di dalam ekspresi $\lambda^0$ berarti faktor matriks pangkat nol adalah satu. Untuk mencegah ambiguitas dalam latihan, kita juga dapat menangani suku awal secara langsung.

### Contoh rekurensi dengan dua akar berbeda

Ambil

```math
u_{k+1}=4u_k-3u_{k-1},\quad u_0=2,\quad u_1=4.
```

Polinomial karakteristik $\lambda^2-4\lambda+3=(\lambda-1)(\lambda-3)$. Maka

```math
u_k=c_1+c_2 3^k.
```

Kondisi awal memberi $c_1+c_2=2$ serta $c_1+3c_2=4$, sehingga $c_1=c_2=1$. Hasilnya $u_k=1+3^k$.

Periksa $u_2=1+9=10$, juga $4(4)-3(2)=10$. Formula umum memenuhi rekurensi karena $1,3$ merupakan akar polinomial karakteristik.

### Contoh akar berulang

Ambil $u_{k+1}=2u_k-u_{k-1}$, dengan $u_0=3,u_1=5$. Polinomial karakteristik $(\lambda-1)^2$ memiliki akar berulang 1. Maka $u_k=c_1+c_2k$. Kondisi awal memberi $c_1=3,c_2=2$ sehingga $u_k=3+2k$.

Ini merupakan contoh pertumbuhan polinomial meskipun nilai eigen bermodulus satu. Matriks pendamping $\begin{pmatrix}2&-1\\1&0\end{pmatrix}$ mempunyai nilai eigen 1 berulang dan tidak diagonalizable, sesuai teori stabilitas sebelumnya.

### Barisan Fibonacci dan rumus Binet

Gunakan konvensi

```math
F_0=0,\qquad F_1=1,\qquad
F_{k+1}=F_k+F_{k-1}\quad(k\ge1).
```

Barisan Fibonacci dinamai menurut Leonardo dari Pisa (Fibonacci). Matriks pendampingnya

```math
C=\begin{pmatrix}1&1\\1&0\end{pmatrix},
\qquad (F_{k+1},F_k)^T=C^k(1,0)^T.
```

Identitas ini benar pada $k=0$, lalu induksi menggunakan rekurensi.

Polinomial karakteristiknya $r^2-r-1=0$, dengan akar

```math
\varphi=\frac{1+\sqrt5}{2},\qquad
\psi=\frac{1-\sqrt5}{2}.
```

Bilangan $\varphi$ dikenal sebagai rasio emas (*golden ratio*). Kedua akar berbeda, bukan nol, dan $\varphi-\psi=\sqrt5$. Vektor $(r,1)^T$ merupakan vektor eigen dari $C$ apabila $r^2=r+1$, karena

```math
C(r,1)^T=(r+1,r)^T=(r^2,r)^T=r(r,1)^T.
```

Vektor eigen untuk $\varphi$ dan $\psi$ bebas linear. Jadi $F_k=c_1\varphi^k+c_2\psi^k$. Kondisi $F_0=0$ memberi $c_1+c_2=0$, sedangkan $F_1=1$ memberi $c_1\varphi+c_2\psi=1$. Maka

```math
c_1=\frac1{\sqrt5},\qquad c_2=-\frac1{\sqrt5}.
```

Hasilnya adalah rumus Binet, dinamai menurut Jacques Philippe Marie Binet:

```math
\boxed{F_k=\frac{\varphi^k-\psi^k}{\sqrt5}}.
```

Bukti tidak bergantung pada dugaan bahwa suku-suku awal cocok saja; kedua modus memenuhi rekurensi dan kondisi awal menentukan barisan unik.

### Rasio dua suku berurutan dan pola paritas

Karena $|\psi|\lt 1\lt \varphi$, maka $\psi/\varphi$ memiliki modulus kurang dari satu. Untuk $k\ge1$, $F_k\gt 0$. Dari rumus Binet,

```math
\frac{F_{k+1}}{F_k}
=\varphi\frac{1-(\psi/\varphi)^{k+1}}{1-(\psi/\varphi)^k}
\longrightarrow\varphi.
```

Ini adalah limit eksak; tidak perlu membulatkan sejumlah suku untuk menebak rasio emas.

Sifat paritas: ambil seluruh rekurensi modulo 2. Mulai dari $(F_0,F_1)\equiv(0,1)$, pasangan berikutnya adalah $(1,1)$, $(1,0)$, lalu kembali $(0,1)$. Karena rekurensi menentukan pasangan langkah berikutnya secara unik, siklus tiga langkah berulang. Jadi $F_k$ genap tepat ketika $k$ kelipatan tiga (termasuk $F_0$).

### Rekurensi dari determinan tridiagonal

Rekurensi tidak hanya muncul dari barisan yang didefinisikan dengan penjumlahan suku sebelumnya. Ekspansi determinan kadang juga memberikan rekurensi.

Sebagai contoh, ambil matriks tridiagonal ukuran $n$ dengan diagonal utama 2, diagonal tepat di atasnya $-1$, dan diagonal tepat di bawahnya 1, semua entri lain nol. Tulis determinannya sebagai $D_n$ dan gunakan $D_0=1$.

Ekspansi kofaktor baris pertama memberi

```math
D_n=2D_{n-1}+D_{n-2},\qquad n\ge2.
```

Alasannya: suku dari entri 2 menghasilkan $2D_{n-1}$. Untuk suku entri $-1$, tanda kofaktor kedua $-1$, sehingga koefisien totalnya 1. Minor yang tersisa memiliki kolom pertama dengan entri pertama 1 dan entri lain nol. Ekspansi lagi pada kolom ini menghasilkan $D_{n-2}$.

Kondisi awal $D_0=1$, $D_1=2$, sehingga $D_2=5$, $D_3=12$, $D_4=29$. Matriks pendampingnya $\begin{pmatrix}2&1\\1&0\end{pmatrix}$ dengan akar $1\pm\sqrt2$. Bentuk tertutup dapat diturunkan dengan metode yang sama seperti Fibonacci.

**Dasar pengetahuan.** Matriks pendamping adalah representasi eksak rekurensi skalar. Rumus tertutup diperoleh dari spektrum dan kondisi awal; limit rasio serta pola paritas mempunyai bukti analitis yang berbeda. Kasus akar nol dan berulang tidak boleh ditukar tanpa memeriksa kondisi awal.

## 4. Matriks Markov, pelestarian massa, dan Perron–Frobenius (LA12.07–08)

Suatu vektor dapat menyatakan distribusi proporsi pada beberapa kategori. Misalnya, $(0.2,0.5,0.3)^T$ menyatakan proporsi yang jumlahnya satu. Kita ingin sebuah matriks transisi yang mempertahankan nonnegativitas serta jumlah total.

**Markov** merujuk pada Andrey Markov. Di sini kita memakai konvensi **stokastik kolom** (*column-stochastic*): matriks persegi $P=(p_{ij})_{i,j=1}^{m}$ memenuhi

```math
p_{ij}\ge0,\qquad \sum_{i=1}^{m}p_{ij}=1
\quad\text{untuk setiap kolom }j.
```

Istilah *stokastik* berasal dari Yunani *stokhastikos*, mampu menduga atau memperkirakan. Dalam model ini, $p_{ij}$ adalah bagian dari kategori asal $j$ yang dipindahkan ke kategori tujuan $i$ dalam satu langkah.

Kita memakai vektor kolom dan $x_{k+1}=Px_k$. Konvensi vektor baris dalam buku lain menggunakan jumlah baris satu; jangan mencampurkan keduanya.

### Pelestarian massa

Misalkan $\mathbf 1=(1,\ldots,1)^T$. Aturan jumlah kolom dapat diringkas menjadi

```math
\mathbf 1^TP=\mathbf 1^T.
```

Maka untuk setiap vektor $x$,

```math
\mathbf 1^T(Px)=\mathbf 1^Tx.
```

Jumlah semua komponen dipertahankan oleh setiap langkah, dan dengan induksi dipertahankan oleh seluruh lintasan $P^kx_0$.

Jika $x\ge0$ (semua komponennya nonnegatif), maka $Px\ge0$ karena semua entri matriks nonnegatif. Jadi simpleks distribusi

```math
\Delta_m=\{x\in\mathbb R^m:x_i\ge0,\ \mathbf 1^Tx=1\}
```

dipetakan kembali ke dirinya sendiri. Simpleks di sini adalah himpunan proporsi nonnegatif dengan jumlah satu (geometri: versi berdimensi umum dari ruas garis, segitiga, atau tetrahedron).

Matriks stokastik kolom tidak wajib mempunyai jumlah baris satu. Jika ia juga mempunyai jumlah baris satu, ia disebut **stokastik ganda** (*doubly stochastic*). Dalam kasus itu distribusi seragam $\mathbf 1/m$ adalah stasioner.

### Nilai eigen matriks stokastik

Karena $\mathbf 1^TP=\mathbf 1^T$, maka $P^T\mathbf 1=\mathbf 1$. Jadi 1 adalah nilai eigen dari $P^T$. Matriks $P$ dan $P^T$ mempunyai polinomial karakteristik sama, sehingga 1 juga nilai eigen $P$.

Ini tidak berarti vektor $\mathbf 1$ otomatis merupakan vektor eigen kanan $P$. Untuk itu kita perlu jumlah baris satu. Vektor kiri dan kanan harus dibedakan.

Definisikan norma-1 bagi vektor real atau kompleks:

```math
\|z\|_1=\sum_i|z_i|.
```

Dengan ketaksamaan segitiga dan nonnegativitas $p_{ij}$,

```math
\begin{aligned}
\|Pz\|_1
&=\sum_i\left|\sum_jp_{ij}z_j\right|\\
&\le\sum_i\sum_jp_{ij}|z_j|\\
&=\sum_j\left(\sum_i p_{ij}\right)|z_j|\\
&=\|z\|_1.
\end{aligned}
```

Maka $\|P^kz\|_1\le\|z\|_1$ untuk setiap $k$. Jika $Pz=\lambda z$ dengan $z\ne0$, maka $|\lambda|\|z\|_1=\|Pz\|_1\le\|z\|_1$. Jadi

```math
|\lambda|\le1.
```

Karena 1 sudah diketahui sebagai nilai eigen, $\rho(P)=1$. Selain itu semua pangkat $P^k$ terbatas dalam norma-1. Dari klasifikasi stabilitas pada bagian 2, setiap nilai eigen dengan modulus satu harus semisederhana. Ini berlaku untuk semua matriks stokastik kolom, bahkan yang memiliki nol pada beberapa posisi.

### Distribusi stasioner dan contoh dua kategori

**Stasioner** (*stationary*, dari Latin *stationarius*, tetap pada posisi) berarti suatu keadaan tidak berubah oleh langkah transisi. Distribusi stasioner adalah $\pi\in\Delta_m$ yang memenuhi $P\pi=\pi$.

Ambil

```math
P=\begin{pmatrix}3/4&1/2\\1/4&1/2\end{pmatrix}.
```

Setiap kolom berjumlah satu dan semua entri positif. Jika kategori pertama memiliki proporsi $s_k$ dan kedua $1-s_k$, maka

```math
s_{k+1}=\frac34 s_k+\frac12(1-s_k)
=\frac14 s_k+\frac12.
```

Titik tetap memenuhi $s_*=\frac14s_*+\frac12$ sehingga $s_*=2/3$. Maka $\pi=(2/3,1/3)^T$.

Kurangkan persamaan titik tetap:

```math
s_{k+1}-\frac23=\frac14\left(s_k-\frac23\right).
```

Jadi

```math
s_k=\frac23+4^{-k}\left(s_0-\frac23\right).
```

Untuk setiap distribusi awal, proporsi pertama menuju $2/3$ dan kedua menuju $1/3$. Hasil limit tidak bergantung pada distribusi awal, tetapi laju pendekatannya dipengaruhi keadaan awal.

### Teorema untuk matriks stokastik yang strikt positif

Apa yang menjamin konvergensi ke satu distribusi tetap tanpa memeriksa semua nilai eigen satu per satu? Jika semua entri $P$ **strikt positif**, berarti $p_{ij}\gt 0$ untuk setiap pasangan $i,j$, kita dapat membuktikannya lewat kontraksi.

**Kontraksi** (*contraction*, dari Latin *contrahere*, menarik bersama) berarti suatu pemetaan memperkecil jarak dengan faktor tetap yang kurang dari satu.

Ambil $\varepsilon=\min_{i,j}p_{ij}\gt 0$ dan $\alpha=m\varepsilon$. Karena jumlah setiap kolom satu, $0\lt \alpha\le1$. Definisikan matriks seragam $J=\mathbf 1\mathbf 1^T/m$.

Jika $\alpha=1$, semua entri di setiap kolom paling sedikit $1/m$, dan jumlahnya satu, sehingga semuanya tepat $1/m$. Maka $P=J$; dalam satu langkah setiap distribusi menjadi seragam.

Jika $\alpha\lt 1$, tulis

```math
P=\alpha J+(1-\alpha)M,\qquad
M=\frac{P-\alpha J}{1-\alpha}.
```

Semua entri $M$ nonnegatif karena $\alpha J$ memiliki entri $\varepsilon$. Jumlah kolom $M$ sama dengan satu, karena jumlah kolom $P-\alpha J$ adalah $1-\alpha$. Jadi $M$ juga stokastik kolom.

Jika $z$ mempunyai jumlah komponen nol, yakni $\mathbf 1^Tz=0$, maka $Jz=0$. Oleh sebab itu,

```math
\|Pz\|_1=(1-\alpha)\|Mz\|_1
\le(1-\alpha)\|z\|_1.
```

Untuk dua distribusi $x,y\in\Delta_m$, selisihnya berjumlah nol. Akibatnya

```math
\|Px-Py\|_1\le q\|x-y\|_1,\qquad q=1-\alpha\lt 1.
```

Kita telah memperoleh kontraksi dengan faktor $q$. Argumen ini juga berlaku untuk vektor kompleks berjumlah nol, karena ketaksamaan norma-1 sebelumnya sah pada vektor kompleks.

### Keberadaan, ketunggalan, dan konvergensi

Pilih distribusi awal $x_0$. Karena $P$ menjaga $\Delta_m$, seluruh $x_k=P^kx_0$ tetap merupakan distribusi. Kontraksi memberi

```math
\|x_{k+1}-x_k\|_1\le q^k\|x_1-x_0\|_1.
```

Untuk $r\gt s$, jumlahkan selisih berurutan dan pakai deret geometri berhingga:

```math
\|x_r-x_s\|_1
\le\sum_{k=s}^{r-1}q^k\|x_1-x_0\|_1
\le\frac{q^s}{1-q}\|x_1-x_0\|_1.
```

Batas ini menuju nol ketika $s\to\infty$. Maka urutan Cauchy. Karena $\mathbb R^m$ lengkap, limit $\pi$ ada. Nonnegativitas dan jumlah satu bertahan pada limit, jadi $\pi\in\Delta_m$. Kontinuitas pemetaan linear memberi $P\pi=\pi$.

Jika $\pi,\widetilde\pi$ dua distribusi stasioner, kontraksi memberi

```math
\|\pi-\widetilde\pi\|_1
=\|P\pi-P\widetilde\pi\|_1
\le q\|\pi-\widetilde\pi\|_1.
```

Karena $q\lt 1$, ini memaksa $\pi=\widetilde\pi$. Ketunggalan terbukti.

Selain itu,

```math
\|P^kx_0-\pi\|_1\le q^k\|x_0-\pi\|_1.
```

Terakhir, setiap komponen $\pi_i=(P\pi)_i=\sum_jp_{ij}\pi_j$ positif; bahkan $\pi_i\ge\varepsilon\sum_j\pi_j=\varepsilon\gt 0$. Jadi distribusi stasioner memiliki semua komponen positif.

Untuk vektor awal real sembarang $x_0$, tidak harus nonnegatif, definisikan $\beta=\mathbf 1^Tx_0$. Tulis $x_0=\beta\pi+z$, dengan $\mathbf 1^Tz=0$. Maka

```math
P^kx_0=\beta\pi+P^kz\longrightarrow\beta\pi.
```

Ini juga membuktikan limit matriks

```math
P^k\longrightarrow\pi\mathbf 1^T.
```

Karena limit tersebut berlaku pada setiap vektor basis standar, setiap kolom matriks pangkat menuju $\pi$.

### Nilai eigen selain satu dan kesederhanaannya

Jika $Pv=\lambda v$ dan $\lambda\ne1$, kalikan dengan $\mathbf 1^T$:

```math
\mathbf 1^Tv=\mathbf 1^TPv=\lambda\mathbf 1^Tv.
```

Maka $\mathbf 1^Tv=0$. Kontraksi pada subruang tersebut memberi $|\lambda|\le q\lt 1$.

Jika $Pv=v$, tulis $v=\beta\pi+z$ dengan $\mathbf 1^Tz=0$ (argumen berlaku juga untuk vektor kompleks). Maka $Pz=z$ dan kontraksi memaksa $z=0$. Ruang eigen 1 hanya berdimensi satu.

Karena pangkat $P$ terbatas, tidak ada blok Jordan dengan ukuran lebih besar dari satu pada nilai eigen 1. Dengan demikian nilai eigen 1 sederhana secara aljabar, bukan sekadar memiliki satu ruang arah eigen. Ini penting: dimensi ruang eigen satu saja tidak selalu membuktikan bahwa nilai eigen sederhana.

Kesimpulan ini merupakan kasus matriks stokastik positif dari teorema Perron–Frobenius.

### Perron–Frobenius untuk matriks strikt positif umum

Korman juga mengangkat matriks positif yang belum tentu stokastik. Kita dapat menurunkannya secara elementer dari kasus stokastik di atas tanpa mengasumsikan bahwa semua matriks positif sudah mempunyai jumlah kolom satu.

Misalkan $M$ matriks real persegi dengan semua entri positif. Kita ingin membuktikan adanya nilai eigen $\lambda_*\gt 0$ yang mempunyai vektor eigen positif.

Pertimbangkan himpunan semua bilangan $t\ge0$ yang memenuhi kondisi $Mx\ge tx$ untuk suatu $x\in\Delta_m$. Ketaksamaan dibaca per komponen.

Himpunan ini tidak kosong karena $t=0$ sah. Ia memiliki batas atas: jika $Mx\ge tx$, jumlahkan komponen untuk memperoleh

```math
t\le\mathbf 1^TMx
\le\max_j\sum_i M_{ij}.
```

Ambil pasangan $(t,x)$ yang memaksimalkan $t$ pada himpunan layak tersebut. Keberadaan maksimum mengikuti kekompakan: interval $t$ dapat dibatasi oleh maksimum jumlah kolom, simpleks $\Delta_m$ tertutup dan terbatas, dan syarat $Mx-tx\ge0$ tertutup karena kontinu. Jadi himpunan layak gabungan kompak dan fungsi koordinat $t$ mencapai maksimum.

Namai nilai maksimum $\lambda_*$, dan pilih vektor $x_*$ yang mencapainya. Jika residual $r=Mx_*-\lambda_*x_*\ge0$ bukan nol, maka $Mr\gt 0$ secara komponen karena semua entri $M$ positif dan setidaknya satu komponen $r$ positif.

Definisikan $y=Mx_*$. Semua komponen $y$ positif. Hitung

```math
My-\lambda_*y=M(Mx_*-\lambda_*x_*)=Mr\gt 0.
```

Maka ada $\delta\gt 0$ sehingga $My\ge(\lambda_*+\delta)y$: cukup pilih

```math
0\lt \delta\le\min_i\frac{(Mr)_i}{y_i}.
```

Normalisasikan $y$ dengan jumlah komponennya agar berada dalam $\Delta_m$. Ketaksamaan masih berlaku setelah pembagian oleh skalar positif. Ini menghasilkan nilai layak lebih besar dari $\lambda_*$, bertentangan dengan definisi maksimum.

Jadi $r=0$ dan $Mx_*=\lambda_*x_*$. Karena $Mx_*\gt 0$, maka $\lambda_*\gt 0$ serta semua komponen $x_*$ positif.

Terapkan argumen yang sama pada $M^T$ untuk menemukan $\ell\gt 0$ dengan $M^T\ell=\mu\ell$. Dari

```math
\ell^TMx_*=\lambda_*\ell^Tx_*=\mu\ell^Tx_*
```

dan $\ell^Tx_*\gt 0$, diperoleh $\mu=\lambda_*$. Kita punya vektor eigen kiri serta kanan yang positif.

Definisikan matriks diagonal $D=\operatorname{diag}(\ell_1,\ldots,\ell_m)$, lalu

```math
P=\frac1{\lambda_*}DMD^{-1}.
```

Entri-entrinya positif. Jumlah kolom $j$ adalah

```math
\sum_i P_{ij}
=\frac{\sum_i\ell_i M_{ij}}{\lambda_*\ell_j}
=\frac{(M^T\ell)_j}{\lambda_*\ell_j}
=1.
```

Jadi $P$ stokastik kolom positif, dan $M$ serupa dengan $\lambda_*P$. Dari hasil kontraksi sebelumnya, $P$ mempunyai nilai eigen 1 yang sederhana dan semua nilai eigen lainnya bermodulus kurang dari satu. Maka $M$ mempunyai nilai eigen positif sederhana $\lambda_*=\rho(M)$ dan semua nilai eigen lainnya bermodulus kurang dari $\lambda_*$. Vektor eigen kanan yang bersesuaian dapat dipilih strikt positif.

Ini adalah bentuk teorema Perron–Frobenius untuk matriks strikt positif, dengan bukti yang menggunakan kekompakan dan transformasi menuju stokastik kolom. Kita tidak mengklaim kondisi sama untuk setiap matriks nonnegatif yang mengandung nol.

### Mengapa nol pada matriks transisi dapat mengubah limit?

Ada dua masalah yang berbeda.

**Redusibilitas.** Suatu matriks transisi nonnegatif dapat memisahkan kategori sehingga sebagian keadaan tidak dapat mencapai sebagian lain. Secara graf, beri panah $j\to i$ jika $p_{ij}\gt 0$. Matriks disebut irreducible apabila setiap kategori dapat mencapai setiap kategori lain melalui lintasan panah; jika tidak, ia reducible.

Contoh $P=I_2$: setiap kategori tertutup sendiri, tidak ada perpindahan. Semua distribusi adalah stasioner; ketunggalan gagal.

**Periodisitas.** Suatu keadaan dapat kembali hanya pada langkah-langkah berkelipatan tertentu. Contoh

```math
P=\begin{pmatrix}0&1\\1&0\end{pmatrix}.
```

Dua kategori dapat saling mencapai (irreducible), tetapi dari kategori pertama kembali ke pertama hanya pada langkah genap. Distribusi stasioner tunggal $(1/2,1/2)^T$, tetapi lintasan dari $(1,0)^T$ berganti antara $(1,0)^T$ dan $(0,1)^T$. Nilai eigen lain adalah $-1$.

Jadi keberadaan satu distribusi stasioner tidak cukup untuk menjamin semua distribusi awal menuju distribusi tersebut.

Sebaliknya, nol pada beberapa entri juga tidak otomatis berarti konvergensi gagal. Misalnya

```math
P=\begin{pmatrix}1&1/2\\0&1/2\end{pmatrix}
```

memiliki nilai eigen 1 dan $1/2$. Dari setiap distribusi awal, proporsi kedua menyusut ke nol dan distribusi menuju $(1,0)^T$. Matriks ini tidak strikt positif dan reducible, tetapi limit tunggal masih tercapai dari semua distribusi. Matriks positif adalah kondisi cukup yang kuat, bukan kondisi perlu dalam semua model.

### Menentukan spektrum dari struktur dan jejak

Pertimbangkan matriks

```math
P=\begin{pmatrix}
1/2&1/4&3/8\\
1/4&1/2&3/8\\
1/4&1/4&1/4
\end{pmatrix}.
```

Kolom pertama ditambah kolom kedua sama dengan dua kali kolom ketiga. Maka $P(1,1,-2)^T=0$, sehingga nol nilai eigen. Kolom-kolom berjumlah satu, sehingga 1 juga nilai eigen.

Jejak matriks (jumlah entri diagonal) adalah $1/2+1/2+1/4=5/4$. Karena jumlah nilai eigen dengan multiplisitas sama dengan jejak, nilai eigen ketiga harus $1/4$. Tidak perlu menghitung seluruh polinomial karakteristik.

Ketiga nilai eigen berbeda, sehingga basis eigen lengkap ada. Tersisa hanya modus nilai eigen 1 dalam limit pangkat. Untuk mencari distribusi tetap kita dapat menyelesaikan $(P-I)\pi=0$ dengan $\mathbf 1^T\pi=1$. Teorema kontraksi menjamin distribusi itu unik serta positif.

**Dasar pengetahuan.** Pelestarian massa dan batas radius spektral berasal dari definisi stokastik kolom. Konvergensi ketat memakai kontraksi pada subruang jumlah nol. Positivitas umum direduksi ke kasus stokastik melalui vektor eigen kiri positif, bukan dengan membagi setiap kolom secara sembarang dan menganggap spektrum tidak berubah.

## 5. Rekurensi afin, titik tetap, dan konvergensi (LA12.09)

Sekarang kita tambahkan vektor tetap $b$ pada setiap langkah:

```math
x_{k+1}=Ax_k+b,\qquad k\ge0.
```

Pemetaan ini disebut **afin** karena merupakan gabungan pemetaan linear dan translasi. Jika $b\ne0$, ia bukan pemetaan linear terhadap $x$ saja. Akan tetapi, perilaku selisih dua lintasan masih diatur oleh bagian linear $A$.

### Formula solusi dan jumlah matriks geometri berhingga

Hitung beberapa langkah pertama:

```math
\begin{aligned}
x_1&=Ax_0+b,\\
x_2&=A^2x_0+Ab+b,\\
x_3&=A^3x_0+A^2b+Ab+b.
\end{aligned}
```

Dengan induksi,

```math
\boxed{x_k=A^kx_0+\left(\sum_{j=0}^{k-1}A^j\right)b}.
```

Untuk $k=0$, jumlah kosong didefinisikan nol. Bukti induksi: kalikan formula langkah $k$ oleh $A$, tambahkan $b$, dan satukan pangkat dari 0 sampai $k$.

Definisikan $S_k=I+A+\cdots+A^{k-1}$. Karena semua faktor merupakan polinomial dalam matriks yang sama, mereka berkomutasi. Perkalian telescoping memberi

```math
(I-A)S_k=S_k(I-A)=I-A^k.
```

Jika $I-A$ invertibel,

```math
S_k=(I-A)^{-1}(I-A^k).
```

Identitas ini berhingga dan tidak memerlukan teorema deret tak hingga. Ia tidak boleh digunakan dengan $(I-A)^{-1}$ ketika $I-A$ singular.

### Titik tetap dan error

**Titik tetap** (*fixed point*) $x_*$ memenuhi

```math
x_*=Ax_*+b.
```

Jadi $(I-A)x_*=b$. Jika $I-A$ invertibel, ada tepat satu titik tetap:

```math
x_*=(I-A)^{-1}b.
```

Kurangi rekurensi asli dengan persamaan titik tetap. Dengan $e_k=x_k-x_*$,

```math
e_{k+1}=Ae_k,\qquad
e_k=A^k(x_0-x_*).
```

Maka

```math
\boxed{x_k=x_*+A^k(x_0-x_*)}.
```

Formula ini juga benar jika titik tetap ada tetapi bukan unik: kita dapat memilih salah satu sebagai acuan dan menggunakan selisih terhadapnya.

### Konvergensi saat radius spektral kurang dari satu

Jika $\rho(A)\lt 1$, angka 1 bukan nilai eigen. Jadi $I-A$ invertibel dan titik tetap tunggal ada. Menurut teorema stabilitas, $A^k\to0$. Maka

```math
x_k\longrightarrow (I-A)^{-1}b
\quad\text{untuk setiap }x_0.
```

Sebaliknya, jika semua lintasan dari semua keadaan awal menuju titik tetap yang sama, selisih lintasan dari $x_0$ dengan lintasan dari titik tetap adalah $A^k(x_0-x_*)$. Karena selisih itu dapat mempunyai nilai awal apa pun, konvergensi dari semua keadaan awal ke titik tetap yang sama menuntut $A^k\to0$. Jadi $\rho(A)\lt 1$.

Kita dapat menyatakan ini sebagai ekuivalensi: **setiap** keadaan awal menuju **satu** titik tetap yang sama tepat ketika bagian linear memenuhi $\rho(A)\lt 1$. Syarat tersebut lebih kuat daripada hanya keberadaan titik tetap.

### Contoh titik tetap dan konvergensi

Ambil

```math
A=\begin{pmatrix}1/2&1/4\\0&1/4\end{pmatrix},
\qquad b=\begin{pmatrix}1\\3/2\end{pmatrix}.
```

Nilai eigen adalah $1/2,1/4$, sehingga $\rho(A)\lt 1$. Selesaikan persamaan titik tetap:

```math
(I-A)x_*=
\begin{pmatrix}1/2&-1/4\\0&3/4\end{pmatrix}x_*
=\begin{pmatrix}1\\3/2\end{pmatrix}.
```

Baris kedua memberi $(x_*)_2=2$. Baris pertama memberi $(1/2)(x_*)_1-1/2=1$, sehingga $(x_*)_1=3$. Titik tetap $(3,2)^T$.

Dari setiap $x_0$, rekurensi menuju $(3,2)^T$. Jika $x_0=(0,0)^T$, langkah pertama adalah $(1,3/2)^T$, langkah kedua $(15/8,15/8)^T$. Kita tidak perlu menyelesaikan semua langkah untuk membuktikan limit; teorema spektral memberikan bukti.

### Ketika titik tetap tunggal tetapi lintasan tidak konvergen

Untuk $A=2$ dan $b=3$ pada ruang satu dimensi, $I-A=-1$ invertibel sehingga $x_*=-3$ adalah titik tetap tunggal. Namun

```math
x_k=-3+2^k(x_0+3).
```

Jika $x_0\ne-3$, lintasan tidak terbatas. Jadi invertibilitas $I-A$ menjamin titik tetap tunggal, bukan stabilitas.

Contoh lain $A=-1$, $b=2$. Titik tetap $x_*=1$, tetapi $x_k=1+(-1)^k(x_0-1)$ umumnya berosilasi.

### Ketika titik tetap tidak tunggal atau tidak ada

Ambil $A=I$ dan $b\ne0$. Persamaan titik tetap menjadi $0=b$, tidak konsisten. Formula eksplisit memberi $x_k=x_0+kb$, yang tidak terbatas.

Jika $A=I$ dan $b=0$, setiap vektor adalah titik tetap; semua lintasan konstan tetapi limit bergantung pada keadaan awal.

Contoh yang lebih berstruktur:

```math
A=\operatorname{diag}(1,1/2),\qquad b=(0,1)^T.
```

Persamaan $(I-A)x_*=b$ menetapkan komponen kedua 2, tetapi komponen pertama bebas. Titik-titik tetap $(u,2)^T$ membentuk garis. Untuk $x_0=(a,c)^T$, seluruh lintasan adalah

```math
x_k=(a,\ 2+2^{-k}(c-2))^T.
```

Ia menuju $(a,2)^T$; setiap lintasan konvergen, tetapi tidak ke titik yang sama untuk semua keadaan awal. Ini konsisten dengan nilai eigen satu yang semisederhana.

### Jembatan menuju iterasi penyelesaian sistem linear

Sistem $Mx=d$ dapat diubah menjadi suatu persamaan titik tetap bila kita menemukan matriks $A$ dan vektor $b$ sehingga $(I-A)x=b$ ekuivalen dengan sistem tersebut. Kita kemudian mencoba rekurensi $x_{k+1}=Ax_k+b$.

Namun pemilihan iterasi perlu memeriksa $\rho(A)\lt 1$. Jika syarat itu gagal, iterasi yang secara aljabar ekuivalen dengan sistem asli belum tentu menemukan solusinya dari sembarang awal.

Metode Jacobi dan batas spektral Gershgorin akan memberi cara khusus membangun dan menilai iterasi tersebut pada bagian berikutnya. Di sini kita sudah memiliki teorema konvergensinya; algoritma spesifik dan perkiraan galat memerlukan pembahasan tambahan.

**Dasar pengetahuan.** Keberadaan titik tetap merupakan persoalan konsistensi sistem linear $(I-A)x=b$. Konvergensi semua keadaan awal ke titik tetap tunggal memerlukan kondisi radius spektral. Keduanya tidak ekuivalen tanpa syarat tambahan.

## 6. Latihan bertingkat

### Pangkat dan stabilitas

1. Untuk $A=\operatorname{diag}(2,3)$ dan $x_0=(1,-1)^T$, berikan formula $x_k$.
2. Untuk $A=\operatorname{diag}(-1,1/2)$ dan $x_0=(2,4)^T$, hitung $x_1,x_2,x_3$.
3. Jika $A^2=0$ dan rekurensi homogen dimulai dari $x_0$, apa yang terjadi mulai langkah 2?
4. Jika $Av=3v$, $v\ne0$, buktikan $A^kv=3^kv$ untuk $k\ge0$.
5. Jika $A=PDP^{-1}$, buktikan $A^k=PD^kP^{-1}$.
6. Untuk $A=\operatorname{diag}(3/4,-1/3)$, tentukan radius spektral dan stabilitas.
7. Untuk $A=\operatorname{diag}(1,-1,1/2)$, apakah semua lintasan terbatas? Apakah $A^k$ konvergen?
8. Untuk $A=\begin{pmatrix}1&2\\0&1\end{pmatrix}$, hitung $A^k$ dan berikan lintasan tidak terbatas.
9. Untuk $A=\begin{pmatrix}1/3&1\\0&1/3\end{pmatrix}$, hitung pangkatnya bagi $k\ge1$ dan tunjukkan limit.
10. Jika nilai eigen $A$ adalah $0.5,0.5,0.2$ dan ada satu blok Jordan ukuran dua untuk 0.5, apakah sistem stabil asimtotik?
11. Jika matriks real mempunyai nilai eigen $i,-i$, keduanya sederhana, dan tidak memiliki nilai eigen lain, apakah sistem terbatas? Apakah pangkatnya konvergen?
12. Untuk $A=\operatorname{diag}(1,1/2,1/3)$, tentukan limit $A^k$.
13. Berikan contoh matriks dengan $\rho(A)\gt 1$ tetapi satu keadaan awal bukan nol menuju nol.
14. Mengapa nilai eigen modulus satu yang mempunyai blok Jordan panjang dua menyebabkan lintasan tak terbatas?
15. Buktikan jika $\rho(A)\lt 1$, maka $I-A$ invertibel.

### Rekurensi skalar

16. Tuliskan matriks pendamping untuk $u_{k+1}=2u_k+3u_{k-1}$.
17. Cari polinomial karakteristik matriks pendamping nomor 16.
18. Selesaikan $u_{k+1}=3u_k-2u_{k-1}$ dengan $u_0=1,u_1=3$.
19. Selesaikan $u_{k+1}=2u_k-u_{k-1}$ dengan $u_0=4,u_1=7$.
20. Selesaikan $u_{k+1}=u_{k-1}$ dengan $u_0=5,u_1=2$.
21. Apa urutan $u_{k+1}=0$ untuk $k\ge1$ jika $u_0=4,u_1=-2$?
22. Dengan konvensi $F_0=0,F_1=1$, hitung $F_2$ sampai $F_7$.
23. Verifikasi bahwa $C=(\begin{smallmatrix}1&1\\1&0\end{smallmatrix})$ mempunyai vektor eigen $(\varphi,1)^T$.
24. Gunakan rumus Binet untuk membuktikan limit rasio $F_{k+1}/F_k$.
25. Buktikan $F_k$ genap tepat ketika $k$ kelipatan tiga melalui pasangan modulo 2.
26. Untuk determinan tridiagonal pada bagian 3, hitung $D_5$ dan $D_6$ dari rekurensi.
27. Tentukan bentuk tertutup $D_n$ dengan akar $1\pm\sqrt2$, kondisi $D_0=1,D_1=2$.

### Matriks stokastik dan konvergensi

28. Periksa apakah $P=\begin{pmatrix}1/3&1/4\\2/3&3/4\end{pmatrix}$ stokastik kolom.
29. Apakah $P=\begin{pmatrix}1/2&1/2\\1/4&3/4\end{pmatrix}$ stokastik kolom? Apakah stokastik baris?
30. Untuk matriks nomor 28 dan $x=(3/5,2/5)^T$, hitung $Px$ dan periksa jumlah komponen.
31. Buktikan $\mathbf 1^TP^k=\mathbf 1^T$ untuk setiap $k\ge0$ jika $P$ stokastik kolom.
32. Buktikan bahwa 1 adalah nilai eigen setiap matriks stokastik kolom.
33. Buktikan $\|Pz\|_1\le\|z\|_1$ untuk setiap vektor kompleks $z$.
34. Jika $P$ stokastik kolom, apakah mungkin ada nilai eigen 1.2? Jelaskan.
35. Cari distribusi stasioner $P=\begin{pmatrix}2/3&1/4\\1/3&3/4\end{pmatrix}$.
36. Untuk matriks nomor 35, tentukan nilai eigen selain 1 dengan memakai jejak. Apakah distribusi awal konvergen ke distribusi stasioner?
37. Untuk $P=\begin{pmatrix}0&1\\1&0\end{pmatrix}$, hitung dua iterasi awal dari $e_1$, cari distribusi stasioner, dan jelaskan periodisitas.
38. Berikan contoh matriks stokastik reducible yang memiliki banyak distribusi stasioner.
39. Berikan contoh matriks stokastik dengan entri nol tetapi semua distribusi awal menuju distribusi tunggal.
40. Jika $P=\begin{pmatrix}4/5&1/5\\1/5&4/5\end{pmatrix}$, hitung $\varepsilon,\alpha,q$ pada bukti kontraksi dan cari distribusi stasioner.
41. Buktikan jika $P$ stokastik ganda, maka $\mathbf 1/m$ stasioner.
42. Jika $P$ positif stokastik dan $Pv=\lambda v$ dengan $\lambda\ne1$, buktikan $\mathbf 1^Tv=0$.
43. Mengapa dimensi ruang eigen 1 yang tepat satu belum cukup untuk menyimpulkan nilai eigen 1 sederhana secara aljabar? Apa sifat tambahan yang digunakan pada matriks stokastik?
44. Untuk matriks $P$ tiga kategori di akhir bagian 4, uji apakah $(1,1,2)^T$ merupakan vektor eigen bernilai 1. Kemudian cari distribusi stasioner dengan persamaan yang tepat.
45. Buktikan jika $M$ memiliki semua entri positif dan $Mx_*=r x_*$ dengan $x_*\gt 0$, maka $r\gt 0$.

### Rekurensi afin dan titik tetap

46. Tuliskan formula eksplisit rekurensi $x_{k+1}=Ax_k+b$ pada langkah $k$.
47. Selesaikan $x_{k+1}=\frac12x_k+3$, $x_0=0$, dan tentukan limitnya.
48. Untuk $A=\operatorname{diag}(1/3,1/2)$, $b=(2,3)^T$, cari titik tetap.
49. Untuk pasangan nomor 48, berikan rumus $x_k$ jika $x_0=(0,0)^T$, dan periksa limit.
50. Berikan rekurensi afin yang tidak memiliki titik tetap dan lintasannya tidak terbatas.
51. Berikan rekurensi afin yang mempunyai titik tetap tunggal tetapi lintasan selain titik itu tidak terbatas.
52. Untuk $A=\operatorname{diag}(1,0)$, $b=(0,4)^T$, cari himpunan titik tetap dan limit dari $x_0=(3,8)^T$.

## 7. Pembahasan latihan

1. $x_k=(2^k,-3^k)^T$.
2. $x_1=(-2,2)^T$, $x_2=(2,1)^T$, $x_3=(-2,1/2)^T$.
3. $x_2=A^2x_0=0$. Semua langkah selanjutnya juga nol karena matriks memetakan nol ke nol.
4. Dasar $k=0$ benar. Jika $A^kv=3^kv$, maka $A^{k+1}v=3^kAv=3^{k+1}v$.
5. Pada perkalian berulang, setiap pasangan $P^{-1}P$ berurutan menjadi identitas. Induksi memberi formula untuk semua $k\ge0$.
6. Radius spektral $3/4\lt 1$, jadi stabil asimtotik menuju nol.
7. Ya, karena semua nilai eigen bermodulus paling besar satu dan matriks diagonal. Pangkat tidak konvergen karena komponen $(-1)^k$ berganti tanda.
8. $A=I+N$ dengan $N^2=0$ dan $N_{12}=2$. Maka $A^k=I+kN=\begin{pmatrix}1&2k\\0&1\end{pmatrix}$. Untuk $x_0=e_2$, lintasan $(2k,1)^T$ tak terbatas.
9. Pangkat $A^k=\begin{pmatrix}3^{-k}&k3^{-(k-1)}\\0&3^{-k}\end{pmatrix}$. Faktor eksponensial mengalahkan faktor $k$, sehingga semua entri menuju nol.
10. Ya. Semua nilai eigen di dalam lingkaran satuan; blok Jordan yang lebih panjang tetap menyusut karena faktor polinomial dikali faktor eksponensial.
11. Semua nilai eigen bermodulus satu dan sederhana, jadi pangkat terbatas. Pangkat tidak konvergen karena faktor $i^k$ dan $(-i)^k$ tidak memiliki limit.
12. $\lim A^k=\operatorname{diag}(1,0,0)$.
13. Misalnya $A=\operatorname{diag}(2,1/2)$ memiliki radius 2. Jika $x_0=e_2$, lintasan $2^{-k}e_2$ menuju nol.
14. Pada blok Jordan ukuran dua, $J^ke_2=\lambda^ke_2+k\lambda^{k-1}e_1$. Jika $|\lambda|=1$, modulus komponen pertama adalah $k$, sehingga tak terbatas.
15. Jika $I-A$ singular, maka ada $x\ne0$ dengan $Ax=x$; 1 nilai eigen, bertentangan dengan $\rho(A)\lt 1$.

16. $C=\begin{pmatrix}2&3\\1&0\end{pmatrix}$ untuk keadaan $(u_k,u_{k-1})^T$.
17. $\det(\lambda I-C)=\lambda^2-2\lambda-3=(\lambda-3)(\lambda+1)$.
18. Akar karakteristik 1 dan 2. Tulis $u_k=c_1+c_2 2^k$. Kondisi $c_1+c_2=1$, $c_1+2c_2=3$ memberi $c_2=2,c_1=-1$. Jadi $u_k=2^{k+1}-1$.
19. Akar berulang 1. Solusi berbentuk $c_1+c_2k$. Dengan kondisi awal, $u_k=4+3k$.
20. Akar $\pm1$. Barisan berganti $5,2,5,2,\ldots$. Rumus $u_k=7/2+(3/2)(-1)^k$.
21. $4, -2, 0, 0,\ldots$. Rekurensi mulai menentukan suku kedua dari langkah $k=1$.
22. $F_2=1,F_3=2,F_4=3,F_5=5,F_6=8,F_7=13$.
23. Karena $\varphi^2=\varphi+1$, $C(\varphi,1)^T=(\varphi+1,\varphi)^T=\varphi(\varphi,1)^T$.
24. Dari Binet, $F_{k+1}/F_k=\varphi[1-(\psi/\varphi)^{k+1}]/[1-(\psi/\varphi)^k]$. Karena modulus $\psi/\varphi\lt 1$, kedua pangkat menuju nol; hasil bagi menuju $\varphi$.
25. Pasangan modulo 2: $(0,1)\to(1,1)\to(1,0)\to(0,1)$. Karena aturan deterministik, siklus berulang. Komponen pertama nol tepat pada indeks kelipatan tiga.
26. $D_5=2(29)+12=70$, $D_6=2(70)+29=169$.
27. Tulis $D_n=c_+(1+\sqrt2)^n+c_-(1-\sqrt2)^n$. Kondisi awal memberi $c_++c_-=1$ dan $\sqrt2(c_+-c_-)=1$. Maka $c_\pm=(1\pm1/\sqrt2)/2$.

28. Ya. Jumlah kolom pertama $1/3+2/3=1$, kolom kedua $1/4+3/4=1$, dan semua entri nonnegatif.
29. Jumlah kolom $3/4$ dan $5/4$ tidak keduanya satu, jadi bukan stokastik kolom. Kedua baris jumlahnya satu, sehingga stokastik baris.
30. Komponen pertama $(1/3)(3/5)+(1/4)(2/5)=1/5+1/10=3/10$, komponen kedua $7/10$. Jumlahnya satu.
31. Dasar $k=0$ jelas. Jika $\mathbf 1^TP^k=\mathbf 1^T$, kalikan dengan $P$ di kanan: $\mathbf 1^TP^{k+1}=\mathbf 1^TP=\mathbf 1^T$.
32. Jumlah kolom memberi $P^T\mathbf 1=\mathbf 1$ dengan vektor $\mathbf 1\ne0$. Maka 1 nilai eigen $P^T$ dan, karena polinomial karakteristik sama, nilai eigen $P$.
33. Gunakan $\sum_i|\sum_j p_{ij}z_j|\le\sum_{i,j}p_{ij}|z_j|=\sum_j|z_j|$ dari jumlah kolom satu.
34. Tidak. Untuk vektor eigen bukan nol, $|\lambda|\|z\|_1=\|Pz\|_1\le\|z\|_1$, sehingga $|\lambda|\le1$.
35. Syarat distribusi $\pi=(s,1-s)^T$. Persamaan $s=\frac23s+\frac14(1-s)$ memberi $(7/12)s=1/4$. Maka $s=3/7$, distribusi $(3/7,4/7)^T$.
36. Jejak $2/3+3/4=17/12$. Karena nilai eigen pertama satu, yang lain $5/12$. Nilai kedua bermodulus kurang satu dan berbeda dari 1, sehingga distribusi awal menuju distribusi tetap; juga terjamin oleh positivitas matriks.
37. $Pe_1=e_2$, $P^2e_1=e_1$. Distribusi tetap $(1/2,1/2)^T$. Perulangan dua langkah membuat lintasan berperiode dua dan tidak konvergen dari $e_1$.
38. $P=I_2$ merupakan reducible; seluruh distribusi stasioner.
39. $P=\begin{pmatrix}1&1/2\\0&1/2\end{pmatrix}$ memberi distribusi limit $(1,0)^T$ karena komponen kedua menyusut secara geometri.
40. $\varepsilon=1/5$, $\alpha=2/5$, $q=3/5$. Matriks stokastik ganda, sehingga distribusi tetap seragam $(1/2,1/2)^T$, dan positivitas menjamin ketunggalan.
41. Jumlah baris satu berarti $P\mathbf 1=\mathbf 1$. Bagi dengan $m$ untuk mendapatkan $P(\mathbf 1/m)=\mathbf 1/m$.
42. $\mathbf 1^TPv=\mathbf 1^Tv=\lambda\mathbf 1^Tv$, sehingga $(\lambda-1)\mathbf 1^Tv=0$. Karena $\lambda\ne1$, jumlah komponen nol.
43. Sebuah blok Jordan ukuran dua dapat mempunyai ruang eigen satu dimensi namun multiplisitas aljabar dua. Matriks stokastik memiliki $\|P^kz\|_1\le\|z\|_1$, sehingga rantai Jordan pada nilai eigen 1 tidak boleh berukuran lebih dari satu; bersama dimensi ruang eigen satu, ini memberi kesederhanaan aljabar.
44. Vektor $(1,1,2)^T$ bukan vektor tetap, karena produk mempunyai komponen pertama $1/2+1/4+2(3/8)=3/2$, bukan 1. Persamaan tetap dari baris pertama dan kedua memberi $x=y$ (kurangkan kedua persamaan untuk memperoleh $x-y=(x-y)/4$). Baris ketiga memberi $z=(x+y+z)/4=1/4$. Karena $x+y=3/4$, diperoleh $\pi=(3/8,3/8,1/4)^T$.
45. Setiap komponen $Mx_*$ positif karena semua entri $M$ dan komponen $x_*$ positif. Dari $Mx_*=r x_*$, pembagian komponen positif menunjukkan $r\gt 0$.

46. $x_k=A^kx_0+\sum_{j=0}^{k-1}A^jb$. Jumlah kosong nol pada langkah nol.
47. Titik tetap $x_*=6$. Selisih mematuhi $e_{k+1}=e_k/2$ dan $e_0=-6$. Maka $x_k=6-6\cdot2^{-k}\to6$.
48. Persamaan diagonal $(2/3)x_1=2$, $(1/2)x_2=3$ memberi titik tetap $(3,6)^T$.
49. Dengan $e_0=(-3,-6)^T$, formula $x_k=x_*+A^ke_0$ memberi $(3-3\cdot3^{-k},6-6\cdot2^{-k})^T$, menuju $(3,6)^T$.
50. $x_{k+1}=x_k+1$; persamaan tetap $x=x+1$ mustahil. Lintasan $x_0+k$ tidak terbatas.
51. $x_{k+1}=2x_k$ mempunyai satu titik tetap nol. Untuk setiap $x_0\ne0$, $x_k=2^kx_0$ tak terbatas.
52. Persamaan titik tetap menetapkan komponen kedua 4, komponen pertama bebas. Jadi titik tetap $(s,4)^T$. Dari $x_0=(3,8)^T$, langkah pertama sudah $(3,4)^T$, dan menjadi limit.

## 8. Evaluasi mandiri

E1. Untuk matriks $A=\begin{pmatrix}1/2&2\\0&1/2\end{pmatrix}$, hitung $A^k$ bagi $k\ge1$. Jelaskan apakah sistem stabil asimtotik dan mengapa adanya blok Jordan tidak menghalangi konvergensi pada contoh ini.

E2. Buktikan bahwa jika matriks mempunyai blok Jordan ukuran minimal dua dengan nilai eigen bermodulus satu, maka pangkat-pangkatnya tidak terbatas. Jelaskan juga kasus matriks real tetapi vektor rantainya kompleks.

E3. Untuk $A=\operatorname{diag}(1,1,-1,0)$, apakah semua lintasan terbatas? Apakah pangkat $A$ memiliki limit? Apakah sistem stabil asimtotik? Bedakan ketiga jawaban.

E4. Selesaikan rekurensi $u_{k+1}=5u_k-6u_{k-1}$ dengan $u_0=1,u_1=4$. Sebutkan matriks pendamping.

E5. Dengan matriks pendamping Fibonacci, diagonalikan $C$ menggunakan vektor eigen $(\varphi,1)^T$ dan $(\psi,1)^T$. Turunkan rumus $F_k$ dari keadaan awal $(1,0)^T$.

E6. Untuk $P=\begin{pmatrix}3/5&1/5\\2/5&4/5\end{pmatrix}$, periksa stokastik kolom, cari distribusi stasioner, tentukan nilai eigen lainnya dan faktor kontraksi dari bukti menggunakan entri minimum.

E7. Buktikan dengan dekomposisi $P=\alpha J+(1-\alpha)M$ bahwa untuk matriks stokastik positif dan dua distribusi $x,y$, berlaku $\|Px-Py\|_1\le(1-\alpha)\|x-y\|_1$. Apa yang terjadi jika $\alpha=1$?

E8. Berikan matriks stokastik dengan distribusi stasioner unik namun terdapat distribusi awal yang tidak menuju distribusi tersebut. Jelaskan melalui nilai eigen pada lingkaran satuan.

E9. Untuk matriks $A=\operatorname{diag}(1/2,-1/3)$ dan $b=(4,2)^T$, cari titik tetap dan formula lintasan untuk $x_0=(0,1)^T$.

E10. Buktikan bahwa semua keadaan awal dari rekurensi afin $x_{k+1}=Ax_k+b$ menuju titik tetap yang sama tepat ketika $\rho(A)\lt 1$. Jelaskan mengapa sekadar invertibilitas $I-A$ tidak cukup.

## 9. Pembahasan evaluasi

E1. Tulis $A=\lambda I+N$, $\lambda=1/2$ dan $N_{12}=2$, $N^2=0$. Maka

```math
A^k=\lambda^kI+k\lambda^{k-1}N
=\begin{pmatrix}2^{-k}&2k\,2^{-(k-1)}\\0&2^{-k}\end{pmatrix}.
```

Semua entri menuju nol karena $k2^{-k}\to0$. Nilai eigen berada di interior lingkaran satuan, sehingga faktor polinomial dari blok Jordan tidak mencegah penyusutan eksponensial.

E2. Dalam koordinat rantai Jordan, gunakan vektor kedua $e_2$. Untuk $J=\lambda I+N$, $Ne_2=e_1$ dan $N^2e_2=0$, sehingga $J^ke_2=\lambda^ke_2+k\lambda^{k-1}e_1$. Komponen pertama bermodulus $k$ jika $|\lambda|=1$, sehingga lintasan tak terbatas. Perubahan basis invertibel tidak mengubah keterbatasan. Bila vektor keadaan itu kompleks, tulis bagian real dan imajinernya; jika kedua lintasan real terbatas, lintasan kompleks ikut terbatas, bertentangan dengan hasil di atas.

E3. Karena $A^k=\operatorname{diag}(1,1,(-1)^k,0)$ untuk $k\ge1$, semua lintasan terbatas. Pangkat matriks tidak konvergen sebab komponen ketiga berganti tanda. Sistem tidak stabil asimtotik karena lintasan dari $e_1$ tetap $e_1$, bukan menuju nol.

E4. Matriks pendamping $C=\begin{pmatrix}5&-6\\1&0\end{pmatrix}$, polinomial karakteristik $(r-2)(r-3)$. Solusi $u_k=c_1 2^k+c_2 3^k$. Persamaan awal $c_1+c_2=1$, $2c_1+3c_2=4$ memberi $c_2=2$, $c_1=-1$. Maka $u_k=2\cdot3^k-2^k$.

E5. Karena $C(\varphi,1)^T=\varphi(\varphi,1)^T$ dan $C(\psi,1)^T=\psi(\psi,1)^T$, ambil

```math
V=\begin{pmatrix}\varphi&\psi\\1&1\end{pmatrix},
\qquad C=V\operatorname{diag}(\varphi,\psi)V^{-1}.
```

Dekomposisi keadaan awal $(1,0)^T$ adalah

```math
(1,0)^T=\frac1{\sqrt5}(\varphi,1)^T
-\frac1{\sqrt5}(\psi,1)^T.
```

Maka

```math
(F_{k+1},F_k)^T
=C^k(1,0)^T
=\frac{\varphi^k}{\sqrt5}(\varphi,1)^T
-\frac{\psi^k}{\sqrt5}(\psi,1)^T.
```

Komponen kedua memberikan rumus Binet $F_k=(\varphi^k-\psi^k)/\sqrt5$.

E6. Kedua kolom berjumlah satu, semua entri positif. Jika $\pi=(s,1-s)^T$, persamaan tetap adalah $s=\frac35s+\frac15(1-s)=\frac25s+\frac15$, sehingga $s=1/3$ dan $\pi=(1/3,2/3)^T$. Jejak $7/5$ dan nilai eigen pertama satu, maka nilai lainnya $2/5$. Entri minimum $\varepsilon=1/5$, sehingga $\alpha=2/5$ dan faktor kontraksi $q=3/5$ (batas yang sah, tidak harus sama dengan modulus nilai eigen kedua).

E7. Jika $z=x-y$, jumlah komponennya nol dan $Jz=0$. Dari dekomposisi, $Pz=(1-\alpha)Mz$. Karena $M$ stokastik kolom, $\|Mz\|_1\le\|z\|_1$. Jadi $\|Px-Py\|_1\le(1-\alpha)\|x-y\|_1$. Jika $\alpha=1$, semua entri $P$ sama dengan $1/m$ dan $P=J$, sehingga semua distribusi menjadi seragam dalam satu langkah.

E8. Gunakan matriks

```math
P=\begin{pmatrix}0&1\\1&0\end{pmatrix}.
```

Distribusi stasioner unik adalah $(1/2,1/2)^T$. Namun $e_1$ dan $e_2$ saling dipertukarkan pada setiap langkah. Nilai eigen $-1$ berada di lingkaran satuan, semisederhana, sehingga tidak membuat pertumbuhan tak terbatas tetapi mencegah konvergensi pada modus tersebut.

E9. Titik tetap memenuhi $(1/2)x_*=4$ pada komponen pertama dan $(4/3)y_*=2$ pada komponen kedua. Maka titik tetap $(8,3/2)^T$. Selisih awal $(-8,-1/2)^T$, jadi

```math
x_k=\begin{pmatrix}
8-8\cdot2^{-k}\\
3/2-(1/2)(-1/3)^k
\end{pmatrix}.
```

Limit $(8,3/2)^T$.

E10. Jika $\rho(A)\lt 1$, maka $1\notin\sigma(A)$ dan $I-A$ invertibel. Ada titik tetap unik $x_*=(I-A)^{-1}b$. Selisih memenuhi $x_k-x_*=A^k(x_0-x_*)$, yang menuju nol untuk setiap awal.

Sebaliknya, jika semua lintasan menuju satu titik tetap $x_*$, selisih terhadap lintasan konstan dari $x_*$ menuju nol untuk setiap keadaan awal. Karena $x_0-x_*$ dapat berupa vektor apa pun, $A^kv\to0$ bagi setiap $v$. Teorema klasifikasi stabilitas memberi $\rho(A)\lt 1$. Invertibilitas $I-A$ saja hanya memberi keberadaan dan ketunggalan titik tetap; misalnya $A=2,b=0$ memiliki titik tetap tunggal nol, tetapi lintasan selain nol tumbuh tanpa batas.

## 10. Gerbang penguasaan dan sumber

Sebelum melanjutkan, pastikan Anda mampu menjelaskan rumus pangkat matriks, stabilitas interior dan batas satuan, serta perbedaan antara keterbatasan dan konvergensi. Untuk rekurensi skalar, Anda perlu dapat menyusun matriks pendamping, menentukan akar karakteristik serta memakai kondisi awal.

Untuk matriks Markov, periksa konvensi kolom, pelestarian massa, distribusi stasioner, kontraksi pada subruang jumlah nol, dan perbedaan antara positivitas, reducibilitas, serta periodisitas. Akhirnya, pahami bahwa titik tetap rekurensi afin berasal dari persamaan linear, sementara konvergensi menuju titik tetap merupakan pernyataan spektral tersendiri.

**Kredit sumber.** Philip Korman, *Lectures on Linear Algebra and Its Applications*, manuskrip lengkap 20 Agustus 2023 (R5b), §6.6 hlm. cetak 244–253, [naskah resmi penulis](https://homepages.uc.edu/~kormanp/Text1.pdf), diperiksa lengkap. Naskah yang diunggah pengguna (R5a, 15 Agustus 2023) berakhir pada hlm. cetak 191; bab ini tidak diklaim telah dibaca dari berkas yang tidak memuatnya. Hlm. 244–245 mendasari rekurensi Fibonacci, pangkat matriks, dan klasifikasi spektral; hlm. 246–248 memberi matriks Markov stokastik kolom dan rekurensi afin; hlm. 251–253 memuat keluarga latihan Fibonacci, determinan tridiagonal, karakteristik Markov, Perron–Frobenius, konvergensi dan pelestarian massa. Hlm. 248–250 dan latihan terkait Gershgorin/Jacobi telah diperiksa tetapi pembuktian khusus keduanya diatur untuk bagian lanjutan. Latihan pemrograman di hlm. 252 tidak dikerjakan sebagai kode, karena domain ini terbatas pada matematika; bentuk rekurensi dan pembuktian matematis dipertahankan.

Klasifikasi netral di hlm. 245 dijelaskan kembali dengan syarat semisederhana pada modulus satu, termasuk noncontoh blok Jordan. Pembuktian hlm. 247 tentang modulus nilai eigen ditulis dengan perlakuan eksplisit terhadap vektor kompleks, dan diperluas menjadi kontraksi pada subruang jumlah nol. Teorema Perron–Frobenius untuk matriks positif, diminta pada latihan hlm. 252, dibuktikan secara matematis, bukan hanya dinyatakan. Materi tidak bergantung pada komputasi atau pengukuran numerik. Seluruh contoh dan latihan disusun ulang secara orisinal.
