# Bab 7.1 B — Rekurensi diskret dan pertumbuhan

Fungsi pembangkit memungkinkan kita mengubah hubungan antara suku-suku barisan menjadi persamaan aljabar. Pada bagian ini kita juga mempelajari teknik penyelesaian langsung, akar karakteristik, pemaksa nonhomogen, dan rekurensi yang membagi ukuran masalah.

Batas pertumbuhan akan digunakan sebagai dasar analisis algoritma di domain DSA, namun bab ini membahas struktur matematis, bukan implementasi program.

## RDI07.05 — Rekurensi diskret, ekspansi dan pembuktian induktif

### Definisi rekurensi dan syarat awal

Kata *recurrence* berasal dari Latin *recurrere*, berulang atau kembali. Dalam matematika, rekurensi menyatakan nilai suatu barisan melalui nilai sebelumnya (atau nilai submasalah yang lebih kecil).

Contoh:

```math
a_0=2,\qquad a_n=3a_{n-1}+1\quad(n\ge1).
```

Syarat awal $a_0=2$ diperlukan. Jika kita hanya menulis hubungan $a_n=3a_{n-1}+1$, ada banyak barisan yang memenuhinya.

Dengan syarat awal dan setiap langkah mendefinisikan suku dari nilai yang telah diketahui, barisan terdefinisi unik untuk seluruh indeks nonnegatif. Bukti: basis menentukan satu nilai awal; jika semua nilai terdahulu telah unik, hubungan rekurensi menentukan nilai berikut secara tunggal.

Sebagai contoh nilai awal di atas:

| n | $a_n$ |
|---:|---:|
| 0 | 2 |
| 1 | 7 |
| 2 | 22 |
| 3 | 67 |
| 4 | 202 |

Daftar kecil berguna untuk memahami pola dan memeriksa kesalahan. Namun tidak membuktikan formula bagi semua n.

### Ekspansi berulang

Mulai dari

```math
a_n=3a_{n-1}+1.
```

Gantikan ruas kanan:

```math
\begin{aligned}
a_n&=3(3a_{n-2}+1)+1\\
&=3^2a_{n-2}+3+1\\
&=3^3a_{n-3}+3^2+3+1.
\end{aligned}
```

Setelah k langkah, diduga bentuk

```math
a_n=3^k a_{n-k}+\sum_{i=0}^{k-1}3^i,
\qquad 0\le k\le n.
```

Buktikan bentuk pola dengan induksi pada k: basis k=0 memberi identitas $a_n=a_n+0$. Untuk k<n, ganti $a_{n-k}$ dengan $3a_{n-k-1}+1$, sehingga koefisien suku berikut menjadi $3^{k+1}$ dan jumlah memperoleh tambahan $3^k$. Pola terbukti.

Ambil k=n:

```math
\begin{aligned}
a_n&=3^na_0+\frac{3^n-1}{3-1}\\
&=2\cdot3^n+\frac{3^n-1}{2}
=\frac{5\cdot3^n-1}{2}.
\end{aligned}
```

Pada n=3, hasil $(135-1)/2=67$, sesuai tabel.

Prosedur ini disebut metode ekspansi (*unrolling*), karena kita membuka definisi rekurensi secara bertahap. K6 §21.1 menyebut teknik serupa *plug and chug*. Penting untuk membuktikan ekspresi antara, bukan langsung mengasumsikan bahwa pola yang terlihat berlanjut.

### Rumus orde satu dengan pemaksa variabel

Secara umum,

```math
a_n=r a_{n-1}+g_n,\quad n\ge1,
```

dengan konstanta r dan nilai $a_0$ diberikan. Ekspansi memberi

```math
a_n=r^na_0+\sum_{j=1}^n r^{n-j}g_j.
```

Bukti induksi pada n: basis benar karena jumlah kosong. Untuk n+1, gunakan definisi, kalikan ekspresi untuk $a_n$ dengan r dan tambahkan $g_{n+1}$. Suku terbaru memiliki faktor $r^0=1$ dan seluruh bobot suku terdahulu naik satu pangkat. Hasil formula pada n+1.

Ketika $g_j=c$ tetap dan $r\ne1$,

```math
a_n=r^na_0+c\frac{r^n-1}{r-1}.
```

Ketika r=1, jangan membagi dengan nol; formula menjadi $a_n=a_0+nc$. Jika r=0, rekurensi memberi $a_n=g_n$ untuk n≥1. Formula jumlah tetap sesuai dengan konvensi $r^0=1$ sebagai faktor kosong.

Contoh $a_0=1$, $a_n=2a_{n-1}+n$. Ekspansi memberi $a_n=2^n+\sum_{j=1}^n2^{n-j}j$. Kita akan mendapatkan bentuk sederhana $a_n=3\cdot2^n-n-2$ melalui metode particular solution di 07.07, dan dapat memverifikasi langsung.

### Menentukan rumus melalui induksi

Cara lain adalah menebak formula, lalu menunjukkan formula memenuhi syarat awal dan rekurensi. Karena keunikan, bukti tersebut cukup.

Misalkan $a_0=0$, $a_n=a_{n-1}+2n-1$. Dari jumlah bilangan ganjil, kita menduga $a_n=n^2$.

Basis $a_0=0^2$ benar. Induksi:

```math
a_n=a_{n-1}+2n-1=(n-1)^2+2n-1=n^2.
```

Ini bukti lengkap. Tebakan awal bisa berasal dari tabel, tetapi kebenaran bergantung pada pembuktian untuk semua indeks.

### Kegagalan induksi batas atas yang terlalu lemah

Ambil $T_0=0$ dan $T_n=2T_{n-1}+1$. Kita ingin membuktikan $T_n\le2^n$.

Jika hanya menggunakan hipotesis $T_{n-1}\le2^{n-1}$, diperoleh

```math
T_n\le2^n+1,
```

yang tidak cukup untuk menyimpulkan $T_n\le2^n$. Bukti ini gagal, walaupun klaim benar.

Perkuat hipotesis menjadi $T_n\le2^n-1$. Basis benar. Langkah:

```math
T_n=2T_{n-1}+1
\le2(2^{n-1}-1)+1
=2^n-1.
```

Inilah pentingnya menguji apakah hipotesis induktif menyediakan cadangan yang dibutuhkan. Kita tidak boleh menyimpulkan pertidaksamaan yang lebih kuat dari yang diperoleh.

### Rekurensi dari masalah penghitungan berbeda

Contoh klasik yang dibahas K6 adalah menara Hanoi. Dalam teka-teki dengan n cakram berbeda dan tiga tiang, untuk memindahkan tumpukan tanpa menaruh cakram besar di atas yang lebih kecil, terlebih dahulu pindahkan n−1 cakram kecil, kemudian cakram terbesar, lalu n−1 cakram kecil ke atasnya.

Strategi tersebut mencapai $2T_{n-1}+1$ langkah. Mengapa menjadi minimum? Pada setiap pemindahan pertama cakram terbesar menuju target atau tiang lain, semua cakram kecil harus berada pada tiang ketiga; setelah langkah terakhir cakram terbesar yang mengantar ke target, semua cakram kecil harus dipindahkan ke atasnya. Setiap bagian memerlukan setidaknya $T_{n-1}$ langkah, dan sedikitnya satu langkah terbesar. Maka optimum memenuhi $T_n=2T_{n-1}+1$ dengan $T_0=0$; hasil $2^n-1$.

Ini contoh rekurensi yang menghitung biaya optimum, bukan hanya satu strategi. Sebuah rekurensi yang ditulis dari algoritma tertentu tidak otomatis memberi optimum semua algoritma. Perlu bukti batas bawah juga, seperti di atas.

Contoh lain, jumlah string panjang n tanpa dua digit 1 bertetangga. String yang dimulai dengan 0 menyisakan string bebas syarat yang sama panjang n−1; string yang dimulai dengan 1 harus diikuti 0 (untuk n≥2) dan menyisakan panjang n−2. Kasus terpisah memberi

```math
s_n=s_{n-1}+s_{n-2},\quad s_0=1,\ s_1=2.
```

Syarat awal berasal dari objek sebenarnya (string kosong, satu digit), bukan tebakan. Inilah rekurensi orde dua yang kita pelajari berikutnya.

## RDI07.06 — Rekurensi linear homogen dan akar karakteristik

### Bentuk linear homogen

Rekurensi linear koefisien konstan orde d adalah hubungan

```math
a_n=c_1a_{n-1}+\cdots+c_da_{n-d},
\quad n\ge d.
```

Istilah linear berarti setiap suku terdahulu dikalikan suatu skalar dan dijumlahkan, tanpa perkalian antarsuku atau pangkat nonlinier. Homogen berarti tidak ada pemaksa tambahan yang berdiri sendiri pada ruas kanan.

Kita mulai dari koefisien dalam bilangan kompleks, dengan $c_d\ne0$. Asumsi terakhir memastikan orde d memang diperlukan untuk bentuk ini dan tidak menghasilkan akar karakteristik nol. Untuk koefisien nyata, solusi nyata diperoleh dengan syarat awal nyata.

Diperlukan d nilai awal $a_0,\ldots,a_{d-1}$. Masing-masing dapat dipilih bebas. Setiap pilihan menentukan solusi unik melalui rekurensi.

Ruang solusi homogen berdimensi d: peta solusi ke tuple d nilai awal adalah linear dan bijektif. Linear karena operasi penjumlahan solusi dan pengalian skalar mempertahankan rekurensi. Bijektif karena ada tepat satu solusi untuk setiap tuple awal.

Ini memberikan target: jika kita menemukan d solusi bebas linear, kombinasi linearnya harus memberi semua solusi.

### Akar karakteristik

Coba barisan $a_n=r^n$ dengan r nonnol. Substitusi:

```math
r^n=c_1r^{n-1}+\cdots+c_dr^{n-d}.
```

Bagi dengan $r^{n-d}$, sah karena r≠0. Kita memperoleh polinom karakteristik

```math
P(r)=r^d-c_1r^{d-1}-\cdots-c_d=0.
```

Ini persamaan pada basis eksponensial r, bukan persamaan tentang indeks n. K6 ringkasan p882 menampilkan pangkat n dalam karakteristik; pangkat puncak seharusnya d, orde rekurensi.

Contoh

```math
a_n=5a_{n-1}-6a_{n-2},
\quad a_0=3,\ a_1=8.
```

Karakteristik $r^2-5r+6=(r-2)(r-3)$. Solusi homogen yang langsung diperoleh adalah $2^n$ dan $3^n$.

Jika $a_n=A2^n+B3^n$, syarat awal memberi

```math
A+B=3,\quad 2A+3B=8.
```

Maka B=2, A=1. Jadi $a_n=2^n+2\cdot3^n$. Cek n=2: $4+18=22$, dan rekurensi $5\cdot8-6\cdot3=22$.

Untuk d akar berbeda, matriks nilai awal dari barisan $r_j^n$ adalah matriks Vandermonde. Karena determinannya produk selisih akar yang berbeda, tidak nol. Jadi barisan akar berbeda bebas linear dan membentuk basis solusi. Ini menghubungkan hasil Aljabar Linear ke rekurensi.

### Akar berulang: mengapa muncul faktor n?

Misalnya

```math
a_n=4a_{n-1}-4a_{n-2}.
```

Karakteristik $(r-2)^2$, sehingga akar 2 berulang dua. Satu barisan $2^n$ tidak cukup untuk dua syarat awal. Kita memperoleh solusi tambahan $n2^n$.

Bukti langsung:

```math
4(n-1)2^{n-1}-4(n-2)2^{n-2}
=\bigl(2(n-1)-(n-2)\bigr)2^n=n2^n.
```

Mengapa formula ini umum? Gunakan OGF $A(x)=\sum a_nx^n$. Dengan mengalikan rekurensi oleh $x^n$ dan menjumlahkan koefisien n≥d, kita memperoleh

```math
Q(x)A(x)=P_0(x),\qquad
Q(x)=1-c_1x-\cdots-c_dx^d,\quad \deg P_0<d.
```

Ruas $P_0$ adalah kumpulan koefisien awal saat indeks-rujukan belum lengkap, dihitung dengan $p_j=a_j-\sum_{i=1}^j c_i a_{j-i}$ bagi $0\le j<d$. Pemetaan nilai awal ke $p_j$ segitiga dengan diagonal 1; ia invertibel.

Karena $Q(x)=x^dP(1/x)$, akar karakteristik r memberi faktor $(1-rx)$ dalam Q dengan multiplicity yang sama. Karena $c_d\ne0$, semua r nonnol dan Q berderajat d.

Di atas bilangan kompleks Q dapat difaktorkan sempurna. Hasil pecahan parsial untuk pembilang proper membagi A menjadi kombinasi $(1-rx)^{-j}$ dengan j=1 sampai k, untuk setiap akar r yang multiplicity-nya k.

Koefisiennya

```math
[x^n](1-rx)^{-j}
=\binom{n+j-1}{j-1}r^n.
```

Polinom $\binom{n+j-1}{j-1}$ untuk j=1,..,k masing-masing memiliki derajat j−1 dan koefisien utama tidak nol. Mereka membentuk basis ruang polinom berderajat kurang dari k. Jadi kontribusi akar itu dapat ditulis $(C_0+C_1n+\cdots+C_{k-1}n^{k-1})r^n$.

Keunikan dekomposisi pecahan parsial serta bijeksi nilai awal ke pembilang P_0 membuktikan keluarga ini mencakup semua solusi, bukan sekadar beberapa tebakan. Jumlah multiplicity semua akar d; jumlah parameter bebas juga d.

Jika pada rekurensi contoh berulang di atas $a_0=1,a_1=5$, tulis $(A+Bn)2^n$. Dari n=0, A=1; n=1, $2(1+B)=5$, sehingga B=3/2.

### Akar nol dan orde nominal yang berlebihan

Asumsi $c_d\ne0$ penting. Misalnya seseorang menulis

```math
a_n=2a_{n-1}+0a_{n-2},\qquad n\ge2.
```

Polinom orde dua nominal $r(r-2)$ mempunyai akar nol. Namun rekurensi yang benar-benar berlaku untuk n≥2 hanya memaksa pertumbuhan mulai a1; a0 tidak memengaruhi suku selanjutnya. Solusi berbentuk $a_0$ bebas dan $a_n=2^{n-1}a_1$ untuk n≥1.

Kita tidak boleh membagi oleh pangkat r ketika r nol, atau berharap rangkaian $n^j0^n$ memberikan basis bebas untuk akar nol berulang. Jika $Q$ derajat lebih rendah daripada orde nominal d, pembilang awal mungkin berderajat lebih besar atau sama dengan Q; pembagian polinom memberi bagian awal berhingga yang ditentukan oleh kondisi awal serta bagian rasional proper untuk sisa barisan.

Contoh $a_n=a_{n-2}$ untuk n≥3 dengan tiga nilai awal $a_0,a_1,a_2$ tidak sama dengan menerapkan hubungan dari n=2. Suku $a_2$ pada model pertama boleh bebas. Indeks mulai rekurensi adalah syarat penting.

### Akar kompleks dan solusi berosilasi

Untuk

```math
a_n=2a_{n-1}-2a_{n-2},\quad n\ge2,
```

akar karakteristik $1+i,1-i$. Keduanya dapat ditulis $\sqrt2 e^{\pm i\pi/4}$.

Dengan syarat awal nyata, pasangan koefisien kompleks merupakan konjugat. Solusi nyata dapat ditulis

```math
a_n=(\sqrt2)^n\left(
A\cos(n\pi/4)+B\sin(n\pi/4)\right).
```

Ini berasal dari rumus Euler yang sudah dipelajari. Bila $a_0=1,a_1=1$, maka A=1 dan $1=A+B$, sehingga B=0. Barisan dimulai 1,1,0,−2,−4,−4,0,8. Bentuk osilasi penting saat menginterpretasi batas pertumbuhan; ia tidak positif di setiap indeks.

### Pertumbuhan dan pembatalan suku dominan

Fibonacci klasik dapat didefinisikan $F_0=0,F_1=1$, $F_n=F_{n-1}+F_{n-2}$. Akar $\phi=(1+\sqrt5)/2$, $\psi=(1-\sqrt5)/2$ dengan $|\psi|<1$. Syarat awal memberi

```math
F_n=\frac{\phi^n-\psi^n}{\sqrt5}.
```

K6 p875 berpindah antara $f(0)=1,f(1)=1$ dan $f(0)=0,f(1)=1$ dalam pembahasan yang sama. Kita membedakan keduanya: versi awal 1,1 adalah $F_{n+1}$; gunakan syarat awal yang konsisten pada seluruh perhitungan.

Pada versi F, suku $-\psi^n/\sqrt5$ menuju nol. Jadi untuk n besar $F_n$ mendekati $\phi^n/\sqrt5$ dengan galat absolut semakin kecil. Selain itu rasio $F_{n+1}/F_n$ menuju φ untuk n≥1.

Namun akar terbesar tidak selalu menentukan pertumbuhan akhir. Contoh rekurensi $a_n=5a_{n-1}-6a_{n-2}$, dengan akar 2 dan 3. Jika $a_0=1,a_1=2$, kondisi awal memberi a_n=$2^n$, sehingga kontribusi $3^n$ batal.

Lebih jauh, jika akar dominan bernilai negatif atau kompleks, tanda/oscillation dapat membuat nilai berulang kali nol. Tidak selalu tepat menyatakan $a_n=\Theta(R^n)$ sebagai fungsi positif. Misalnya $(1+(-1)^n)2^n$ bernilai nol pada n ganjil. Kita boleh memberi batas atas nilai mutlak $O(2^n)$, tetapi batas bawah positif untuk setiap n besar gagal.

## RDI07.07 — Rekurensi nonhomogen dan deret pembangkit

### Pemaksa dan solusi khusus

Rekurensi nonhomogen menambah pemaksa $g_n$ yang tidak bergantung pada nilai terlarang (suku masa depan).

```math
a_n=c_1a_{n-1}+\cdots+c_da_{n-d}+g_n.
```

Definisikan operator linear

```math
L(a)_n=a_n-\sum_{j=1}^d c_j a_{n-j}.
```

Rekurensi homogen adalah $L(h)=0$; nonhomogen adalah $L(a)=g$.

Jika p merupakan satu solusi khusus dari $L(p)=g$, maka semua solusi berbentuk $p+h$ dengan h homogen. Bukti: $L(p+h)=g+0=g$. Sebaliknya untuk setiap solusi a, $L(a-p)=g-g=0$. Jadi selisihnya homogen.

Solusi khusus tidak perlu memenuhi nilai awal. Sesudah menambahkan solusi homogen umum, kita sesuaikan semua nilai awal.

Contoh $a_n=2a_{n-1}+n$, $a_0=1$. Bagian homogen $C2^n$. Tebak p_n=an+b (di sini a,b konstanta; pilih notasi p supaya tidak membingungkan dengan barisan asli). Substitusi:

```math
an+b=2(a(n-1)+b)+n.
```

Bandingkan koefisien n dan konstanta:

```math
a=2a+1,\qquad b=-2a+2b.
```

Maka a=−1, b=−2. Solusi umum $C2^n-n-2$. Dari kondisi awal 1=C−2, C=3. Jadi

```math
a_n=3\cdot2^n-n-2.
```

Cek n=1: 6−1−2=3, cocok dengan 2(1)+1.

### Pemaksa resonan

Resonansi berarti bentuk tebakan pemaksa sudah menjadi bagian solusi homogen. Misalkan $a_n=2a_{n-1}+2^n$.

Jika mencoba p_n=A2^n, operator $L(p)_n=p_n-2p_{n-1}$ selalu nol untuk semua A. Tidak bisa sama dengan $2^n$.

Kita coba p_n=B n2^n. Maka

```math
Bn2^n-2B(n-1)2^{n-1}=B2^n.
```

B=1. Solusi umum $(C+n)2^n$. Dengan $a_0=3$, hasil $(3+n)2^n$.

Jika akar pemaksa muncul dengan multiplicity lebih dari satu dalam karakteristik, perlu faktor n dengan pangkat sesuai multiplicity. Secara umum, untuk pemaksa berbentuk polinom derajat m dikali $\lambda^n$ dengan $\lambda\ne0$, jika λ adalah akar karakteristik multiplicity s (s=0 bila bukan akar), suatu particular solution dapat diambil berbentuk

```math
p_n=n^s\lambda^n Q(n),\qquad \deg Q\le m.
```

Mari buktikan alasan s. Gunakan operator maju E dengan $(Ea)_n=a_{n+1}$, dan tulis rekurensi untuk indeks n+d sehingga operatornya polinom karakteristik P(E). Pada barisan $\lambda^n q(n)$,

```math
(E-\lambda)(\lambda^nq(n))
=\lambda^{n+1}(q(n+1)-q(n)).
```

Selisih maju polinom berderajat k≥1 menurunkan derajat satu, dengan koefisien utama dikali k; polinom konstan diset nol. Faktor $(E-\lambda)^s$ mengurangi derajat s. Untuk faktor lain $(E-\mu)$ dengan $\mu\ne\lambda$,

```math
(E-\mu)(\lambda^nq(n))
=\lambda^n\left(\lambda q(n+1)-\mu q(n)\right).
```

Derajat q dipertahankan karena koefisien utama dikali λ−μ, nonnol. Di lapangan karakteristik nol (nyata atau kompleks), pada ruang polinom dengan basis $n^s,\ldots,n^{s+m}$, operator P(E) (setelah mengeluarkan faktor $\lambda^n$) memetakan ke polinom derajat ≤m. Citra basis berturut-turut mempunyai derajat 0 sampai m dengan koefisien utama nonnol, sehingga membentuk basis ruang target. Pemaksa $g_{n+d}=\lambda^{n+d}P_g(n+d)$ berada pada ruang target tersebut (dengan $P_g$ polinom pemaksa). Maka ada Q yang cocok. Ini membuktikan aturan tebakan sistematis, bukan sekadar anjuran menaikkan derajat sampai berhasil.

Contoh: $a_n=2a_{n-1}-a_{n-2}+6$ dengan $a_0=0,a_1=1$. Karakteristik $(r-1)^2$, pemaksa λ=1 dengan m=0,s=2. Tebak p_n=B n². Selisih kedua $p_n-2p_{n-1}+p_{n-2}=2B$, sehingga B=3. Solusi $A+Cn+3n^2$. Nilai awal A=0, C+3=1, C=−2. Maka $a_n=3n^2-2n$.

Untuk pemaksa sebarang yang bukan jumlah polinom-eksponensial, formula tebakan ini tidak otomatis berlaku. Deret pembangkit atau ekspansi tertentu dapat lebih cocok.

### Menurunkan persamaan fungsi pembangkit lengkap

Diberikan rekurensi orde d untuk $n\ge d$,

```math
a_n-\sum_{j=1}^d c_j a_{n-j}=g_n.
```

Definisikan $A(x)=\sum_{n\ge0}a_nx^n$ dan pemaksa yang sudah dipotong $G(x)=\sum_{n\ge d}g_nx^n$.

Jika $Q(x)=1-\sum_{j=1}^dc_jx^j$, maka bagi n≥d, koefisien $x^n$ pada QA tepat g_n. Untuk indeks awal $0\le n<d$, koefisiennya

```math
p_n=a_n-\sum_{j=1}^{n}c_j a_{n-j}.
```

Jadi dengan polinom awal $P_0(x)=\sum_{n=0}^{d-1}p_nx^n$,

```math
Q(x)A(x)=P_0(x)+G(x),
\qquad
A(x)=\frac{P_0(x)+G(x)}{Q(x)}.
```

Pembagian sah karena $Q(0)=1$, unit di deret formal.

Jika pemaksa memiliki OGF lengkap yang mulai pada n=0, jangan langsung memasukkannya sebagai G; terlebih dahulu buang koefisien yang tidak termasuk bagian rekurensi n≥d. Subtraksi awalan penting.

Contoh $a_n=3a_{n-1}+2^n$, $a_0=2$.

```math
G=\sum_{n\ge1}2^nx^n=\frac{2x}{1-2x},\qquad
(1-3x)A=2+\frac{2x}{1-2x}.
```

Maka

```math
A=\frac{2-2x}{(1-3x)(1-2x)}
=\frac4{1-3x}-\frac2{1-2x}.
```

Koefisien $4\cdot3^n-2\cdot2^n$ memenuhi kondisi awal 2. Cek n=1: 12−4=8, cocok dengan 3·2+2.

### Sumber multiplicity yang bertambah

Jika pemaksa rasional $G=R/S$, maka

```math
A=\frac{P_0S+R}{QS}.
```

Penyebut dapat mempunyai faktor dari Q maupun S, dan keduanya bisa memiliki akar yang sama. Sesudah pembatalan faktor persekutuan, multiplicity pole menentukan derajat polinom n dalam solusi.

Contoh rekurensi orde satu $a_n=a_{n-1}+n^2$, $a_0=0$. Kita tahu $G=x(1+x)/(1-x)^3$. Karena $Q=1-x$,

```math
A=\frac{x(1+x)}{(1-x)^4}.
```

Jadi koefisiennya adalah $n(n+1)(2n+1)/6$, polinom derajat 3, walaupun orde rekurensi d=1.

Ini kontra-contoh terhadap klaim umum K6 p643 bahwa bentuk $n^k\alpha^n$ untuk pemaksa rasional mempunyai $k\le d$. Multiplicity aktual pole di sini 4, sehingga derajat maksimum 3. Pada rekurensi homogen dengan $c_d\ne0$, batas d−1 benar untuk faktor pangkat polinom; pada nonhomogen perlu memasukkan pemaksa.

Jika G bukan pecahan rasional, A masih ada sebagai deret formal, tetapi tidak menjamin bentuk tertutup polinom-eksponensial melalui pecahan parsial.

### Pertumbuhan eksak vs batas

Solusi eksak menentukan setiap suku. Batas asimtotik hanya menjelaskan pertumbuhan jangka panjang dan tidak memberi nilai tepat.

Untuk membedakan, definisikan bagi fungsi positif g pada n cukup besar:

- $f=O(g)$ jika ada C>0 dengan $|f(n)|\le Cg(n)$ untuk semua n cukup besar.
- $f=\Omega(g)$ untuk f nonnegatif akhirnya, jika ada c>0 dengan $f(n)\ge cg(n)$ untuk semua n cukup besar.
- $f=\Theta(g)$ jika kedua batas berlaku.
- $f=o(g)$ bila $f(n)/g(n)\to0$; dan $f\sim g$ bila rasio menuju 1.

Ini bukan ukuran detik aktual pada suatu komputer. Sebuah rekurensi matematis memodelkan biaya yang sudah didefinisikan, misalnya banyak perbandingan atau panggilan. Pemodelan menentukan arti f; batas asimtotik tidak dengan sendirinya menggambarkan realisasi fisik.

## RDI07.08 — Rekurensi divide-and-conquer dan batas pertumbuhan

### Masalah menyusut berdasarkan rasio

*Divide and conquer* berarti membagi masalah ke bagian lebih kecil kemudian menggabungkan hasilnya. Berbeda dari hubungan $a_n$ dengan $a_{n-1}$, rekurensi ini bisa bergantung pada $T(n/2)$.

Contoh matematis: sebuah proses membagi ukuran n menjadi dua bagian sama besar, memproses keduanya, lalu menggabungkan dengan biaya n−1. Untuk $n=2^h$ dan basis T(1)=0,

```math
T(n)=2T(n/2)+n-1.
```

Dalam analisis Merge Sort, penggabungan dua daftar terurut panjang total n memerlukan paling banyak n−1 perbandingan. Jika input berbeda dapat diatur agar dua daftar hasil subproses saling berselang sampai akhir, batas itu tercapai. Untuk mencapai kasus terburuk pada submasalah juga, kita dapat memilih pola peringkat relatif di setiap setengah secara rekursif sambil mengalokasikan peringkat global berselang. Jadi rekurensi ini benar untuk maksimum dalam model perbandingan yang dinyatakan (implementasi detail lain tidak dihitung).

Kita tidak harus mempelajari kode Merge Sort sekarang untuk menganalisis rumus tersebut.

### Ekspansi untuk ukuran pangkat

Susun beberapa tingkat:

```math
\begin{aligned}
T(n)&=2T(n/2)+n-1,\\
&=4T(n/4)+2(n/2-1)+n-1\\
&=4T(n/4)+2n-3.
\end{aligned}
```

Setelah k tingkat:

```math
T(n)=2^kT(n/2^k)+kn-(2^k-1).
```

Bukti dengan induksi pada k: basis k=0 memberi T(n). Pada langkah berikut, ganti T(n/2^k) dengan 2 T(n/2^{k+1})+n/2^k−1. Setelah dikali 2^k, suku baru menambah n−2^k, sehingga bentuk menjadi k+1.

Ambil $k=\log_2 n$ karena n pangkat dua. Maka $2^k=n$, $n/2^k=1$, dan

```math
T(n)=n\log_2 n-n+1.
```

Pada n=8 hasil 24−8+1=17. Ini jumlah eksak dalam model. Asimtotik $\Theta(n\log n)$.

### Pohon rekurensi umum untuk ukuran berpangkat seragam

Misalkan $n=b^h$ untuk bilangan bulat b>1, $a\ge1$ bilangan bulat, T(1)=t_0>0, dan

```math
T(n)=aT(n/b)+g(n).
```

Pada tingkat i ada $a^i$ submasalah, masing-masing ukuran $n/b^i$. Biaya total tanpa rekursi pada tingkat i adalah $a^i g(n/b^i)$. Pada daun (tingkat h), total basis $a^h t_0$.

Maka

```math
T(n)=a^h t_0+\sum_{i=0}^{h-1}a^ig(n/b^i).
```

Misalkan g(n)=$\Theta(n^d)$ untuk d≥0 (nilai tetap $n>1$ kecil dapat dimasukkan dengan memperbesar konstanta, dengan syarat bawah positif untuk biaya yang diperlukan, atau abaikan berhingga tingkat terakhir jika biaya tersebut nol). Definisikan p=$\log_b a$ sehingga $a^h=n^p$. Tiap tingkat kira-kira $n^d(a/b^d)^i$.

- Jika $a/b^d<1$ atau p<d, jumlah geometri didominasi tingkat atas, sehingga $\Theta(n^d)$.
- Jika $a/b^d=1$ atau p=d, setiap tingkat setara dan ada h tingkat, sehingga $\Theta(n^d\log n)$.
- Jika $a/b^d>1$ atau p>d, jumlah geometri didominasi tingkat bawah, sehingga $\Theta(n^p)$.

Bukti untuk kasus terakhir: jumlah sampai h−1 berorde $(a/b^d)^h$, setelah dikali $n^d$ memberi $n^p$. Basis $t_0>0$ sudah menghasilkan batas bawah $n^p$.

Contoh:

| Rekurensi | p | d | Pertumbuhan |
|---|---:|---:|---|
| $T(n)=2T(n/2)+n^2$ | 1 | 2 | $\Theta(n^2)$ |
| $T(n)=4T(n/2)+n^2$ | 2 | 2 | $\Theta(n^2\log n)$ |
| $T(n)=8T(n/2)+n^2$ | 3 | 2 | $\Theta(n^3)$ |

Kesamaan p dan d menghasilkan faktor log tambahan, bukan karena log muncul di rumus asli, melainkan karena jumlah lapisan biaya setara.

### Master theorem dan pembuktian kasus umum terbatas

Pernyataan yang lazim digunakan (K6 Theorem 21.4.2 p887) untuk $T(n)=aT(n/b)+g(n)$, a≥1, b>1, biaya g nonnegatif, dan basis $\Theta(1)$ positif, adalah:

1. Jika $g(n)=O(n^{p-\epsilon})$ untuk $\epsilon>0$, maka $T(n)=\Theta(n^p)$.
2. Jika $g(n)=\Theta(n^p(\log n)^k)$ dengan k≥0 konstan, maka $T(n)=\Theta(n^p(\log n)^{k+1})$.
3. Jika $g(n)=\Omega(n^{p+\epsilon})$ dan terdapat konstanta $0<c<1$ dengan $ag(n/b)\le c g(n)$ untuk n cukup besar, maka $T(n)=\Theta(g(n))$.

Pada n=b^h, kasus 1 dibuktikan menggunakan jumlah tingkat dengan rasio $b^\epsilon>1$ (batas atas berorde $n^p$ dan daun memberi batas bawah). Pada kasus 2, tingkat i mempunyai biaya sebanding dengan $n^p(h-i)^k$ karena $\log(n/b^i)$ sebanding dengan h−i. Jumlah $1^k+\cdots+h^k=\Theta(h^{k+1})$ melalui pembatas integral polinom atau membagi h/2 suku besar; maka faktor log tambahan benar.

Kasus 3: dari regularity, biaya tingkat i selama n/b^i masih besar paling banyak $c^i g(n)$. Jumlahnya $O(g(n))$; sejumlah tingkat dasar terakhir dan daun berorde $O(n^p)$, yang ditelan oleh $g(n)=\Omega(n^{p+\epsilon})$. Batas bawah diberikan langsung oleh g(n). Jadi teorema terbukti untuk ukuran pangkat dengan asumsi tersebut.

Untuk n bukan pangkat, penanganan pembulatan dan basis harus dibenarkan oleh argumen atau teorema yang sesuai. Kita tidak menyatakan semua pembulatan selalu tidak berpengaruh pada rekurensi sebarang.

### Akra–Bazzi untuk rasio berbeda

Teorema Akra–Bazzi memungkinkan rasio kecil yang berbeda pada suku rekursif. Kita nyatakan teorema dalam bentuk dengan asumsi cukup yang eksplisit, bukan membuktikan pembuktian analisis lengkapnya.

Misalkan untuk x>x_0,

```math
T(x)=\sum_{i=1}^k a_iT(b_ix+h_i(x))+g(x),
```

dengan $a_i>0$, $0<b_i<1$, semua subargumen sah, nonnegatif dan akhirnya lebih kecil dari x, T pada wilayah dasar dibatasi atas dan bawah oleh konstanta positif, g nonnegatif dengan pertumbuhan/regularitas yang sesuai (misalnya dapat diturunkan dan $|g'(x)|$ dibatasi oleh suatu polinom pada x cukup besar), serta

```math
|h_i(x)|=O\left(\frac{x}{(\log x)^2}\right).
```

Dalam kondisi tersebut teorema memberi

```math
T(x)=\Theta\left(
x^p\left(1+\int_1^x\frac{g(u)}{u^{p+1}}\,du\right)
\right),
\qquad
\sum_{i=1}^k a_ib_i^p=1.
```

Kita juga memerlukan g terintegrasi pada rentang integral awal; mengganti batas bawah 1 dengan konstanta dasar positif yang sesuai tidak mengubah kesimpulan jika tambahan integral awal berhingga dan kondisi positif tetap terpenuhi.

Nilai p unik: fungsi $f(p)=\sum a_ib_i^p$ kontinu, turun ketat karena $0<b_i<1$, menuju tak hingga saat p→−∞, dan menuju nol saat p→∞. Teorema nilai antara dan sifat monoton menjamin tepat satu akar f(p)=1.

K6 p885–886 menyatakan teorema dengan 'T nonnegatif dan bounded' pada wilayah dasar. Itu tidak cukup untuk kesimpulan $\Theta$ bila seluruh basis serta pemaksa nol: $T(x)=2T(x/2)$ dengan T dasar nol mempunyai solusi identik 0, bukan $\Theta(x)$. Kita sengaja menambahkan batas bawah basis positif sebagai syarat aman pada bentuk teorema yang digunakan. Ini juga konsisten dengan contoh pengecualian yang disebut K6 pada p885.

Bukti lengkap teorema Akra–Bazzi melibatkan analisis perturbasi dan induksi yang lebih panjang; K6 sendiri tidak memberikannya. Kita gunakan sebagai teorema yang dinyatakan dengan syarat, sementara kasus pohon seragam tadi sudah kita buktikan langsung.

### Contoh hitung integral dengan rasio berbeda

Ambil

```math
T(x)=T(x/3)+T(2x/3)+x,
```

dengan basis positif konstan di wilayah dasar. Akar p=1 karena $1/3+2/3=1$. Pemaksa x memenuhi regularitas polinomial. Maka integralnya $\int_1^x u/u^2\,du=\ln x$, sehingga $T(x)=\Theta(x\log x)$.

Jika pemaksa diganti $x^2$, p tetap 1. Integral $\int_1^x u^2/u^2\,du=x-1$, sehingga $\Theta(x(1+x-1))=\Theta(x^2)$.

Jika pemaksa 1, integral $\int_1^xu^{-2}\,du=1-1/x$ dibatasi, sehingga $\Theta(x)$.

Tiga hasil berbeda dengan struktur submasalah yang sama. Jadi pemaksa masih dapat menentukan pertumbuhan; tidak selalu terkalahkan oleh struktur pembagian.

Contoh lain $T(x)=2T(x/4)+T(x/2)+x$. Persamaan p: $2\cdot4^{-p}+2^{-p}=1$. P=1 memberi $2/4+1/2=1$; unik. Biaya x menghasilkan $\Theta(x\log x)$. Jika g(x)=x log x, integral $\int_1^x (\log u)/u\,du$ memberi $\frac12(\ln x)^2$ (bila log natural; basis lain skalar tetap), sehingga $\Theta(x(\log x)^2)$.

### Pembulatan ukuran dan basis

Untuk n bulat, dua bagian n/2 umumnya tidak bulat. Model yang benar bisa berupa

```math
T(n)=T(\lfloor n/2\rfloor)+T(\lceil n/2\rceil)+n
,\quad n\ge2,
```

dengan T(1)=1. Hasilnya $\Theta(n\log n)$.

Dengan Akra–Bazzi, ambil b_i=1/2 dan perturbasi pembulatan $h_i$ yang nilai mutlaknya paling besar 1. Batas ini memenuhi $O(x/\log^2x)$ untuk x besar. Basis positif serta pemaksa linear memenuhi syarat.

Kita juga dapat membuktikannya langsung melalui pohon: setiap tingkat selama seluruh cabang belum mencapai 1 membagi n objek menjadi bagian-bagian yang jumlahnya n. Ketinggian pohon berada antara $\lfloor\log_2 n\rfloor$ dan $\lceil\log_2 n\rceil$, karena pembagian mendekati setengah. Maka total biaya tingkat penuh memberi batas bawah $\Omega(n\log n)$, dan pada setiap tingkat total ukuran masalah aktif paling banyak n, memberi batas atas $O(n\log n)$; daun menambah n biaya basis. Ini membuktikan kasus pembulatan tersebut tanpa mengeneralisasi secara salah ke semua rekurensi.

Untuk konteks Merge Sort dengan basis nol dan pemaksa n−1, syarat positif basis teorema versi aman dapat dipenuhi melalui transformasi. Definisikan S(n)=T(n)+1. Maka

```math
S(n)=S(\lfloor n/2\rfloor)+S(\lceil n/2\rceil)+n-2,
\qquad S(1)=1.
```

Untuk n≥2 pemaksa nonnegatif, asimtotik tetap $\Theta(n)$; oleh teorema atau analisis pohon, S dan T mempunyai batas yang sama $\Theta(n\log n)$. Transformasi membuat syarat basis jelas tanpa mengubah jumlah perbandingan yang sebenarnya.

### Kapan tidak menggunakan Master atau Akra–Bazzi?

Perhatikan:

- $T(n)=2T(n-1)+n$ bukan penyusutan rasio tetap; ia rekurensi orde satu.
- $T(n)=T(n-1)+1$ pertumbuhannya linear, bukan eksponensial. Perkataan 'linear recurrences biasanya eksponensial' adalah heuristik, bukan teorema semua kasus.
- $T(n)=T(n/2)+2^n$ mempunyai pemaksa yang tumbuh eksponensial, tidak memenuhi regularitas polinomial Akra–Bazzi yang dipakai. Untuk pangkat dua, ekspansi menghasilkan
$T(n)=T(1)+2^n+2^{n/2}+\cdots+2^2$. Batas bawah $2^n$, dan jumlah suku setelah yang pertama paling besar $(\log_2 n)2^{n/2}=o(2^n)$. Jadi $\Theta(2^n)$ melalui argumen langsung.
- $T(n)=2T(\lceil n/2\rceil)$ tanpa syarat basis yang menentukan T(1) dapat gagal mendefinisikan barisan. Jika basis T(1)=0, hasil nol; jika T(1)>0, pertumbuhan orde n. Batas basis positif perlu diperiksa.

Rumus asimtotik bukan mesin yang menerima semua rekurensi tanpa syarat. Pembuktian solusi tertutup dan analisis pertumbuhan perlu mengamati jenis hubungan, domain, indeks awal, pertumbuhan pemaksa, dan kemungkinan pembatalan.

## Latihan bertingkat

Tuliskan domain indeks dan kondisi awal sebelum mencari formula. Pada analisis asimtotik, bedakan bentuk eksak dan batas.

### Tingkat A — Ekspansi dan induksi

**1.** Hitung lima suku awal $a_0=1$, $a_n=2a_{n-1}+3$.

**2.** Turunkan bentuk tertutup untuk soal 1 melalui ekspansi.

**3.** Jika $a_0=4$, $a_n=a_{n-1}+5$, cari formula.

**4.** Untuk $a_0=2$, $a_n=0a_{n-1}+n^2$, hitung a0,a1,a3 dan jelaskan kasus r=0.

**5.** Jika $a_0=0$, $a_n=a_{n-1}+n$, buktikan formula $a_n=n(n+1)/2$ dengan induksi.

**6.** Di dalam rekurensi $a_n=4a_{n-1}+2$, buktikan ekspansi k langkah untuk $0\le k\le n$.

**7.** Hitung jumlah minimum langkah Hanoi untuk 6 cakram.

**8.** Dengan $T_0=0$, $T_n=3T_{n-1}+2$, buktikan $T_n\le3^n-1$. Mengapa hipotesis $T_{n-1}\le3^{n-1}$ tidak cukup dalam langkah biasa?

**9.** Untuk string biner tanpa dua 1 bersebelahan, hitung jumlah untuk n=0,1,2,3,4,5. Nyatakan rekurensinya.

**10.** Buktikan keunikan barisan orde satu jika kondisi awal diberikan.

**11.** Cek bahwa $(2^n-1)$ memenuhi $T_n=2T_{n-1}+1,T_0=0$ dan jelaskan mengapa cek tersebut merupakan bukti semua n, bukan hanya data kecil.

### Tingkat B — Linear homogen

**12.** Cari karakteristik dan solusi $a_n=3a_{n-1}-2a_{n-2}$ dengan $a_0=1,a_1=3$.

**13.** Cari solusi $a_n=6a_{n-1}-9a_{n-2}$ dengan $a_0=2,a_1=9$.

**14.** Buktikan $n3^n$ memenuhi rekurensi homogen soal 13.

**15.** Tuliskan basis solusi untuk rekurensi dengan polinom karakteristik $(r-1)^3(r+2)$.

**16.** Pada $a_n=4a_{n-1}-3a_{n-2}$, $a_0=1,a_1=1$, akar mana yang memiliki koefisien nol? Berapa pertumbuhan?

**17.** Selesaikan $a_n=-a_{n-2}$ dengan $a_0=2,a_1=3$. Tuliskan empat nilai pertama dan periodenya.

**18.** Untuk $a_n=2a_{n-1}-2a_{n-2}$, $a_0=0,a_1=1$, nyatakan solusi dalam sin dan cos.

**19.** Nyatakan bentuk solusi homogen untuk orde d dengan akar nonnol berbeda dan berulang. Mengapa jumlah parameter d?

**20.** Berikan kontra-contoh bagi klaim bahwa akar karakteristik terbesar selalu menentukan nilai $\Theta$ positif barisan.

**21.** Rekurensi $a_n=3a_{n-1}$ hanya berlaku untuk n≥3, dan nilai awal berturut 7,8,9. Tuliskan formula bagi n≥2. Mengapa a0,a1 tidak menentukan a2 pada model ini?

**22.** Deduksikan Q dan pembilang awal bagi rekurensi $a_n=3a_{n-1}-a_{n-2}$, $a_0=2,a_1=5$.

### Tingkat C — Nonhomogen dan OGF

**23.** Selesaikan $a_n=4a_{n-1}+6$ dengan $a_0=0$ melalui solusi khusus konstan.

**24.** Selesaikan $a_n=a_{n-1}+4$ dengan $a_0=2$. Mengapa tebakan konstan tidak berhasil?

**25.** Selesaikan $a_n=3a_{n-1}+3^n$ dengan $a_0=1$ melalui resonansi.

**26.** Selesaikan $a_n=2a_{n-1}+3^n$ dengan $a_0=0$.

**27.** Tentukan particular solution bagi $a_n=2a_{n-1}-a_{n-2}+4$, n≥2.

**28.** Untuk soal 27, tambahkan kondisi $a_0=1,a_1=3$ dan cari solusi umum yang sesuai.

**29.** Untuk pemaksa $g_n=n^2 4^n$ dan akar 4 ber-multiplicity 2, tulis bentuk tebakan particular solution yang dijamin metode operator.

**30.** Tunjukkan bahwa selisih dua solusi nonhomogen yang mempunyai pemaksa sama memenuhi rekurensi homogen.

**31.** Dari $a_0=3$, $a_n=2a_{n-1}+1$, tulis persamaan OGF dan selesaikan.

**32.** Dari $f_0=0,f_1=1$, $f_n=f_{n-1}+f_{n-2}$, turunkan OGF Fibonacci.

**33.** Untuk rekurensi $a_n=a_{n-1}+n$, $a_0=0$, tuliskan OGF dan koefisien n.

**34.** Untuk rekurensi orde 2 dengan pemaksa $g_n=3^n$ yang hanya berlaku n≥2, tulis OGF pemaksa G. Mengapa tidak memakai seluruh $(1-3x)^{-1}$?

**35.** Dari $a_n=a_{n-1}+n^2$, $a_0=0$, jelaskan mengapa solusi berderajat tiga tidak bertentangan dengan teori multiplicity.

**36.** Untuk $a_0=0$, $a_n=2a_{n-1}+2^n$, tulis OGF dan lakukan ekstraksi koefisien untuk memeriksa resonansi.

### Tingkat D — Pertumbuhan dan rekurensi pembagian

Untuk soal yang memakai Master theorem pada pangkat, basis positif kecuali disebutkan lain, pemaksa nonnegatif, dan n berlari pada pangkat b.

**37.** Pada $T(n)=2T(n/2)+n-1$, T(1)=0, hitung T(16).

**38.** Selesaikan eksak $T(n)=3T(n/3)+n$, T(1)=1 pada pangkat tiga.

**39.** Cari $\Theta$ dari $T(n)=2T(n/2)+n^3$.

**40.** Cari $\Theta$ dari $T(n)=9T(n/3)+n^2$.

**41.** Cari $\Theta$ dari $T(n)=4T(n/2)+n$.

**42.** Cari $\Theta$ dari $T(n)=4T(n/2)+n^2\log n$.

**43.** Cari $\Theta$ dari $T(n)=3T(n/2)+n^2$; periksa kondisi regularity.

**44.** Terapkan Akra–Bazzi pada $T(x)=T(x/4)+T(3x/4)+x^2$, dengan basis positif konstan. Tunjukkan p dan integral.

**45.** Terapkan Akra–Bazzi pada $T(x)=T(x/4)+T(x/4)+T(x/2)+1$ dengan basis positif; cari p dan batas.

**46.** Untuk $T(x)=2T(x/4)+T(x/2)+x\ln x$, cari batas.

**47.** Jelaskan mengapa $T(n)=2T(n/2)$ dapat menghasilkan nol atau orde n bergantung pada basis. Hitung dua solusi dengan $T(1)=0$ dan T(1)=2 untuk n pangkat dua.

**48.** Pada $T(n)=T(n/2)+2^n$, bukankah kedua metode umum langsung berlaku? Jelaskan syarat yang gagal dan buktikan batas langsung.

**49.** Untuk $T(n)=T(\lfloor n/2\rfloor)+T(\lceil n/2\rceil)+n$, T(1)=1, mengapa pembulatan tidak mengubah orde pertumbuhan? Nyatakan analisis pohon atau syarat perturbasi teorema dengan jelas.

**50.** Bandingkan $A_n=2A_{n-1}+1,A_0=0$ dan $B(n)=2B(n/2)+1,B(1)=0$ pada domain masing-masing. Temukan bentuk eksak dan jelaskan perbedaan.

## Evaluasi bab

Setiap butir 4 poin: 1 model dan syarat, 2 metode/bukti, 1 kesimpulan. Target 32/40 dan minimal 3 poin pada E3, E5, E7, E9, E10.

**E1.** Selesaikan $a_0=5$, $a_n=3a_{n-1}-2$ melalui ekspansi. Lakukan pembuktian induktif.

**E2.** Untuk $a_n=7a_{n-1}-10a_{n-2}$, dengan $a_0=2,a_1=7$, cari karakteristik, syarat awal, solusi dan cek n=2.

**E3.** Buktikan bentuk solusi bagi akar karakteristik berulang r nonnol dengan multiplicity k, menggunakan OGF dan pecahan parsial. Jelaskan bagaimana bukti berubah jika orde nominal mempunyai koefisien terakhir nol.

**E4.** Selesaikan $a_n=6a_{n-1}-9a_{n-2}$, $a_0=1,a_1=6$. Jelaskan asal faktor n dan cek n=2.

**E5.** Selesaikan $a_n=2a_{n-1}+n2^n$, $a_0=0$, dengan metode pemaksa resonan. Buktikan kesesuaian formula.

**E6.** Untuk $a_n=a_{n-1}+2^n$, $a_0=0$, turunkan fungsi pembangkit dari indeks awal yang benar. Dekomposisikan dan dapatkan koefisien.

**E7.** Turunkan formula umum $Q(x)A(x)=P_0(x)+G(x)$ untuk rekurensi nonhomogen orde d. Buat contoh yang menunjukkan bahwa pole pemaksa dapat menambah multiplicity melampaui orde d.

**E8.** Selesaikan eksak $T(n)=4T(n/2)+n^2$, T(1)=2, untuk pangkat dua. Buktikan bentuk tingkat dan simpulkan batas.

**E9.** Nyatakan tiga kasus Master theorem dengan syarat. Buktikan kasus tengah untuk $g(n)=\Theta(n^p\log^2 n)$ pada n=b^h. Terapkan ke $T(n)=4T(n/2)+n^2\log^2 n$.

**E10.** Terapkan Akra–Bazzi pada $T(x)=T(x/2)+2T(x/4)+x^2$, dengan basis positif dan perturbasi pembulatan masing-masing tidak lebih dari 1. Jelaskan keberadaan p unik, regularity, indeks integral, dan mengapa basis nol serta pemaksa nol tidak memenuhi bentuk teorema aman.

## Pembahasan latihan

### Tingkat A

**1.** Berturut-turut 1,5,13,29,61. Setiap suku dua kali sebelumnya ditambah tiga.

**2.** Ekspansi memberi $2^na_0+3(2^n-1)$. Dengan $a_0=1$, hasil $4\cdot2^n-3$.

**3.** Faktor r=1: penjumlahan lima setiap langkah memberi $a_n=4+5n$.

**4.** a0=2, a1=1, a3=9. Karena r=0, suku sebelumnya tidak berpengaruh untuk n≥1.

**5.** Basis n=0 benar. Jika $a_{n-1}=(n-1)n/2$, maka

```math
a_n=\frac{(n-1)n}{2}+n=\frac{n(n+1)}2.
```

Semua indeks nonnegatif terbukti.

**6.** Pola $a_n=4^ka_{n-k}+2\sum_{i=0}^{k-1}4^i$. Basis k=0 identitas. Bila benar untuk k<n, ganti $a_{n-k}=4a_{n-k-1}+2$. Ini menambah suku $2\cdot4^k$ pada jumlah dan mengganti faktor menjadi $4^{k+1}$. Jadi benar untuk k+1.

**7.** $2^6-1=63$.

**8.** Basis 0 memenuhi $0\le1-1=0$. Jika $T_{n-1}\le3^{n-1}-1$, maka $T_n\le3(3^{n-1}-1)+2=3^n-1$. Hipotesis lemah hanya memberi $T_n\le3^n+2$, tidak menyiratkan klaim yang lebih ketat.

**9.** $s_0=1,s_1=2$, untuk n≥2 gunakan $s_n=s_{n-1}+s_{n-2}$. Nilai 1,2,3,5,8,13.

**10.** Andaikan dua solusi memenuhi syarat awal sama. Dengan induksi, dasar a0=b0. Jika $a_{n-1}=b_{n-1}$, kedua ruas kanan rekurensi sama, jadi $a_n=b_n$. Semua nilai sama, sehingga solusi unik.

**11.** Pada n=0, $2^0-1=0$. Untuk setiap n≥1, $2(2^{n-1}-1)+1=2^n-1$. Formula memenuhi syarat awal dan hubungan untuk setiap indeks, sehingga keunikan memastikan formula merupakan solusi. Ini bukti aljabar untuk n arbitrer, bukan pemeriksaan beberapa titik saja.

### Tingkat B

**12.** Karakteristik $r^2-3r+2=(r-1)(r-2)$. Solusi $A+B2^n$. Dari $A+B=1$, $A+2B=3$, diperoleh B=2, A=−1. Hasil $2^{n+1}-1$.

**13.** Karakteristik $(r-3)^2$. Solusi $(A+Bn)3^n$. A=2, $3(2+B)=9$ sehingga B=1. Hasil $(2+n)3^n$.

**14.** Ruas kanan $6(n-1)3^{n-1}-9(n-2)3^{n-2}=[2(n-1)-(n-2)]3^n=n3^n$. Jadi benar.

**15.** Basis $1,n,n^2,(-2)^n$. Akar 1 multiplicity tiga dan −2 multiplicity satu; terdapat empat parameter.

**16.** Akar 1 dan 3. Solusi $A+B3^n$, dari $A+B=1$ dan $A+3B=1$ diperoleh B=0, A=1. Barisan konstan 1; pertumbuhan $\Theta(1)$, bukan $\Theta(3^n)$.

**17.** Akar $i,-i$. Dalam bentuk nyata $a_n=2\cos(n\pi/2)+3\sin(n\pi/2)$. Empat suku awal 2,3,−2,−3. Karena $a_{n+2}=-a_n$, periode empat.

**18.** Akar $1\pm i$; bentuk $(\sqrt2)^n(A\cos(n\pi/4)+B\sin(n\pi/4))$. Kondisi awal a0=0 memberi A=0; a1=B=1. Hasil $(\sqrt2)^n\sin(n\pi/4)$.

**19.** Untuk setiap akar r nonnol dengan multiplicity k, kontribusinya $r^n\sum_{j=0}^{k-1}C_j n^j$. Pemetaan nilai awal ke pembilang OGF bijektif dan pecahan parsial unik. Jumlah k dari semua akar sama dengan d, sehingga tepat d parameter bebas.

**20.** Contoh soal 16, akar terbesar 3 tetapi koefisiennya nol. Contoh lain $a_n=(1+(-1)^n)2^n$ memiliki nilai 0 di indeks ganjil; tidak ada batas bawah positif terhadap $2^n$ untuk seluruh n cukup besar. Koefisien awal dan osilasi harus diperiksa.

**21.** a2=9 bebas, karena hubungan hanya berlaku mulai n=3. Maka $a_n=9\cdot3^{n-2}$ untuk n≥2. a0=7 dan a1=8 adalah bagian awal yang tidak memengaruhi suku dari a2. Jika rekurensi mulai n=1, artinya berbeda.

**22.** $Q=1-3x+x^2$. Konstanta pembilang p0=a0=2, p1=a1−3a0=5−6=−1. Maka $(1-3x+x^2)A=2-x$.

### Tingkat C

**23.** Homogen $C4^n$. Particular konstan p memenuhi p=4p+6 sehingga p=−2. Solusi $C4^n-2$; dari a0=0, C=2. Hasil $2\cdot4^n-2$.

**24.** Particular konstan memberi p=p+4, mustahil. Karena akar homogen 1 dan pemaksa 4 konstanta, gunakan p_n=4n. Tambahkan konstanta dari kondisi awal, hasil $2+4n$.

**25.** Karena 3 akar homogen, gunakan p_n=$Bn3^n$. Selisih p_n−3p_{n-1}=$B3^n$, sehingga B=1. Solusi $(C+n)3^n$, dari a0=1, C=1. Hasil $(n+1)3^n$.

**26.** Tebak p_n=$C3^n$ (akar homogen 2, tidak resonan). Selisih $C3^n-2C3^{n-1}=(C/3)3^n$. C=3. Solusi $D2^n+3\cdot3^n$; a0=0 memberi D=−3. Hasil $3(3^n-2^n)$.

**27.** Akar 1 berulang dua kali dan pemaksa konstan, jadi p_n=$Bn^2$. Selisih kedua $2B=4$, B=2. Particular $2n^2$.

**28.** Solusi umum $A+Bn+2n^2$. a0=1 memberi A=1; a1=3 memberi $1+B+2=3$, B=0. Hasil $1+2n^2$.

**29.** Pemaksa memiliki basis λ=4 dan derajat polinom 2; multiplicity s=2. Tebak $n^2 4^n(C_0+C_1n+C_2n^2)$, sehingga derajat keseluruhan polinom 4. Aturan operator menjamin adanya koefisien yang cocok untuk bentuk pemaksa ini.

**30.** Jika L(a)=g dan L(b)=g, linearitas memberi L(a−b)=L(a)−L(b)=g−g=0. Selisih homogen.

**31.** $G=x/(1-x)$, maka $(1-2x)A=3+x/(1-x)$. Hasil $A=(3-2x)/((1-x)(1-2x))=4/(1-2x)-1/(1-x)$. Koefisien $a_n=4\cdot2^n-1$.

**32.** $Q=1-x-x^2$, pembilang awal $f_0+(f_1-f_0)x=x$. Maka $F=x/(1-x-x^2)$.

**33.** $G=x/(1-x)^2$, Q=1−x, pembilang awal nol. Jadi $A=x/(1-x)^3$. Koefisien n≥1 $\binom{n+1}2=n(n+1)/2$, dan n=0 nol.

**34.** Karena hanya n≥2 yang berlaku, $G=\sum_{n\ge2}3^nx^n=9x^2/(1-3x)$. Menggunakan geometri lengkap akan memasukkan koefisien tambahan n=0 dan n=1 yang bukan pemaksa rekurensi, sehingga mengubah persamaan awal.

**35.** $Q=1-x$, $G=x(1+x)/(1-x)^3$. Maka A=$x(1+x)/(1-x)^4$, pole pada x=1 multiplicity empat (pembilang tidak nol di x=1). Derajat polinom koefisien tiga, meski orde rekurensi satu, karena pemaksa menambahkan tiga faktor penyebut.

**36.** $G=2x/(1-2x)$ dan Q=1−2x. A=$2x/(1-2x)^2$. Untuk n≥1, koefisien $2 n\,2^{n-1}=n2^n$; n=0 nol. Ini sesuai particular resonan.

### Tingkat D

**37.** $T(16)=16\log_2 16-16+1=64-16+1=49$.

**38.** Untuk n=$3^h$, pada setiap tingkat ada $3^i$ submasalah ukuran n/$3^i$, sehingga biaya tingkat n. Ada h tingkat dan n daun dengan basis satu. Jadi $T(n)=n(h+1)=n(1+\log_3 n)$.

**39.** p=$\log_2 2=1$, d=3>p. Rasio tingkat $2/2^3=1/4<1$, jumlah tingkat didominasi akar. $\Theta(n^3)$.

**40.** p=$\log_3 9=2=d$. Ada $\log_3 n$ tingkat biaya sebanding n². $\Theta(n^2\log n)$.

**41.** p=$\log_2 4=2>d=1$. Kasus daun dominan. $\Theta(n^2)$.

**42.** p=2, biaya $n^p\log n$. Kasus 2 Master memberi $\Theta(n^2(\log n)^2)$.

**43.** p=$\log_2 3<2$, jadi pemaksa tumbuh polinomial lebih cepat. Periksa $3g(n/2)=3(n/2)^2=(3/4)g(n)$; c=3/4<1. Master kasus 3, $\Theta(n^2)$.

**44.** p=1 memenuhi $(1/4)^1+(3/4)^1=1$. Integral $\int_1^x u^2/u^2\,du=x-1$. Maka $T=\Theta(x(1+x-1))=\Theta(x^2)$.

**45.** Persamaan $2(1/4)^p+(1/2)^p=1$. p=1 memenuhi 2/4+1/2=1. Integral $\int_1^xu^{-2}\,du=1-1/x$, sehingga $\Theta(x)$.

**46.** p=1 dari persamaan yang sama. Integral $\int_1^x(\ln u)/u\,du=(\ln x)^2/2$. Hasil $\Theta(x(\ln x)^2)$.

**47.** Pada n=$2^h$, ekspansi memberi $T(n)=2^h T(1)=nT(1)$. Basis nol menghasilkan nol; basis 2 menghasilkan 2n. Basis memengaruhi apakah kontribusi dominan ada.

**48.** Kasus pohon seragam dengan asumsi $g(n)=\Theta(n^d)$ tidak mencakup eksponensial. Akra–Bazzi versi di bab ini tidak langsung berlaku karena turunan $g'(x)=(\ln2)2^x$ tidak dibatasi polinom. Namun Master kasus 3 dengan hipotesis yang dinyatakan dapat berlaku; kita periksa di akhir. Analisis langsung: $T(n)=T(1)+2^n+2^{n/2}+\cdots+2^2$. Suku pertama memberi batas bawah $2^n$. Sisa suku paling banyak $\log_2 n$ buah, masing-masing ≤$2^{n/2}$; rasio sisa terhadap $2^n$ menuju nol. Jadi $\Theta(2^n)$. Dengan Master yang menyertakan kondisi regularity, a=1 dan $g(n/2)/g(n)=2^{-n/2}$ memang memenuhi c<1 akhirnya dan memberi hasil yang sama; tidak perlu melarang penerapan teorema yang hipotesisnya terpenuhi.

**49.** Pada n≥2, pembagian floor/ceil menjaga jumlah anak n, dan bagian terbesar menyusut mendekati separuh. Tinggi antara floor dan ceil log₂ n. Biaya tingkat penuh n memberi batas bawah $n\lfloor\log_2 n\rfloor$; total ukuran anak aktif tiap tingkat paling banyak n, memberi batas atas $n\lceil\log_2n\rceil$ plus n daun. Jadi $\Theta(n\log n)$. Alternatif: perturbasi floor/ceil berjarak paling besar satu dari n/2, memenuhi syarat $O(n/\log^2n)$ Akra–Bazzi dan basis positif.

**50.** A_n=$2^n-1$. B untuk n=$2^h$: pohon biner penuh n daun, basis nol, setiap simpul internal biaya 1. Ada n−1 simpul internal, sehingga B(n)=n−1. Rekurensi A menurunkan argumen secara aditif dan bercabang dua, tinggi n; B membagi ukuran, tinggi $\log_2 n$. Bentuk eksponensial vs linear timbul dari struktur ini.

## Pembahasan evaluasi

**E1.** Ekspansi $a_n=3^na_0-2\sum_{j=0}^{n-1}3^j=5\cdot3^n-(3^n-1)=4\cdot3^n+1$. Basis n=0 memberi 5. Jika benar n−1, ruas kanan $3(4\cdot3^{n-1}+1)-2=4\cdot3^n+1$. Terbukti.

**E2.** Polinom $r^2-7r+10=(r-2)(r-5)$. Bentuk $A2^n+B5^n$. Kondisi awal $A+B=2$, $2A+5B=7$ memberi B=1 dan A=1. Hasil $2^n+5^n$. Pada n=2, 4+25=29; rekurensi $7\cdot7-10\cdot2=29$.

**E3.** Untuk rekurensi orde d dengan $c_d\ne0$, Q=$1-\sum c_jx^j=x^dP(1/x)$. OGF $A=P_0/Q$, dengan pembilang awal berderajat kurang dari d. Faktor karakteristik $(r-\rho)^k$ memberi $(1-\rho x)^k$ pada Q, $\rho\ne0$. Pecahan parsial blok itu terdiri dari $(1-\rho x)^{-j}$, j=1..k, dengan koefisien $\binom{n+j-1}{j-1}\rho^n$. Polinom binomial tersebut mempunyai derajat 0..k−1, jadi membentuk basis ruang polinom derajat kurang k. Keunikan pembilang dan dekomposisi menunjukkan seluruh solusi tercakup. Jika koefisien terakhir nol, Q derajat lebih rendah, pembilang awal mungkin improper, sehingga perlu bagian polinom yang mewakili awal berhingga. Tidak sah membagi dengan r pangkat tertentu jika akar nol; urutan kondisi awal harus dinyatakan ulang.

**E4.** Karakteristik berulang $(r-3)^2$. Karena pole $(1-3x)^2$ berkoefisien $(n+1)3^n$, bersama geometri $3^n$ kita memperoleh $(A+Bn)3^n$. Dari a0=1, A=1; a1=6 memberi $3(1+B)=6$, B=1. Hasil $(n+1)3^n$. Cek n=2: 27, rekurensi $6\cdot6-9\cdot1=27$.

**E5.** Pemaksa $n2^n$ berderajat m=1 dan basis 2 akar karakteristik sederhana (s=1). Tebak $p_n=n2^n(An+B)$. Hitung

```math
p_n-2p_{n-1}
=2^n\bigl(A(n^2-(n-1)^2)+B(n-(n-1))\bigr)
=2^n(2An-A+B).
```

Koefisien n harus 1, sehingga $A=1/2$; konstanta harus nol sehingga B=A=1/2. Maka p_n=$n(n+1)2^n/2$. Solusi umum ditambah $C2^n$; a0=0 memberi C=0. Persamaan selisih yang dihitung membuktikan rekurensi, termasuk semua n≥1.

**E6.** $G=2x/(1-2x)$ karena pemaksa mulai indeks 1. $Q=1-x$, kondisi awal nol. A=$2x/((1-x)(1-2x))=2/(1-2x)-2/(1-x)$. Koefisien $2^{n+1}-2$, termasuk n=0 nol.

**E7.** Ambil $A=\sum a_nx^n$. Koefisien QA pada n≥d adalah $a_n-\sum_{j=1}^d c_j a_{n-j}=g_n$. Koefisien untuk 0≤n<d adalah $a_n-\sum_{j=1}^{n}c_ja_{n-j}$; rangkum ke P0. Potong pembangkit pemaksa agar mulai indeks d, yaitu G. Kesamaan koefisien semua indeks memberi QA=P0+G. Q berkonstanta satu, sehingga invertibel. Contoh $a_n=a_{n-1}+n^2,a_0=0$ memberi A=$x(1+x)/(1-x)^4$, pole empat dan koefisien polinom derajat tiga, walaupun d=1.

**E8.** Pada tingkat i ada $4^i$ submasalah ukuran n/$2^i$. Biaya tingkat $4^i(n/2^i)^2=n^2$. Ada h=$\log_2n$ tingkat internal, dan $4^h=n^2$ daun berbiaya 2. Maka $T(n)=n^2h+2n^2=n^2(\log_2n+2)$. Tingkat-tingkat dapat dibuktikan dengan induksi dari satu akar. Pertumbuhan $\Theta(n^2\log n)$.

**E9.** Untuk $T=aT(n/b)+g(n)$ pada ukuran pangkat dan basis positif $\Theta(1)$, definisikan p=$\log_ba$. Kasus 1: g=$O(n^{p-\epsilon})$ memberi $\Theta(n^p)$, ε>0. Kasus 2: g=$\Theta(n^p\log^k n)$ dengan k≥0 memberi $\Theta(n^p\log^{k+1}n)$. Kasus 3: g=$\Omega(n^{p+\epsilon})$ dan $a g(n/b)\le c g(n)$ untuk c<1 akhirnya memberi $\Theta(g(n))$. Pada kasus tengah k=2, tingkat i memberi $\Theta(n^p(h-i)^2)$ untuk i<h, sehingga jumlah sebanding dengan $n^p\sum_{j=1}^h j^2=\Theta(n^ph^3)$. Basis $\Theta(n^p)$ lebih kecil atau sama dibanding kontribusi tersebut. Pada contoh a=4,b=2, p=2, maka hasil $\Theta(n^2(\log n)^3)$.

**E10.** Akar p unik dari $f(p)=(1/2)^p+2(1/4)^p=1$: f kontinu turun ketat dari tak hingga ke nol. p=1 memenuhi $1/2+2/4=1$. Pemaksa $g(x)=x^2$ nonnegatif dengan turunan 2x dibatasi polinom. Perturbasi dibatasi 1 sehingga $O(x/\log^2x)$; untuk x cukup besar semua argumen lebih kecil dari x. Basis dibatasi positif. Integral $\int_1^x g(u)u^{-p-1}du=\int_1^x1\,du=x-1$, sehingga $T(x)=\Theta(x^2)$. Jika basis dan pemaksa sama-sama nol, barisan T identik 0 memenuhi bentuk rekurensi tetapi bukan $\Theta(x^p)$. Itulah sebabnya teorema versi aman memerlukan kondisi dasar positif.

## Sumber, koreksi, dan batas pembuktian

- [K6] Eric Lehman, F. Thomson Leighton dan Albert R. Meyer, [*Mathematics for Computer Science*](https://ocw.mit.edu/courses/6-042j-mathematics-for-computer-science-spring-2015/mit6_042js15_textbook.pdf), revisi 18 Mei 2015, Ch15 §15.4 pp638–643 (rumus pembangkit rekurensi Fibonacci, Hanoi dan rekurensi umum), keluarga latihan §15.4 pp653–660; Ch21 §§21.1–21.5 pp867–889 dan latihan pp889–893 (ekspansi, jebakan batas atas induksi, rekurensi homogen/nonhomogen, pemaksa polinomial/eksponensial, akar berbeda/berulang, penyusutan ukuran, pembulatan, Master, Akra–Bazzi). Halaman aktual dibaca dan contoh/soal orisinal disusun.
- K6 p875 mencampur nilai awal Fibonacci 1,1 dengan 0,1; naskah memisahkan kedua urutan. K6 p882 memberi pangkat n pada persamaan karakteristik, semestinya orde d. Bentuk akar berulang pada p878 memerlukan akar nonnol atau penanganan bagian awal bagi akar nol. K6 p643 memberikan batas umum pangkat k≤d yang perlu diperbaiki pada rekurensi nonhomogen; faktor pemaksa dapat menambah multiplicity. K6 p885–886 syarat basis sekadar nonnegatif perlu kondisi positif yang cukup untuk kesimpulan $\Theta$ yang dinyatakan (kontra-contoh basis nol dan pemaksa nol).
- Master theorem untuk ukuran pangkat dengan kondisi yang dinyatakan dibuktikan melalui pohon tingkat. Akra–Bazzi dinyatakan sebagai teorema bersyarat sebagaimana sumber, tidak diklaim dibuktikan lengkap. Pembulatan dan kasus yang menyimpang dilengkapi analisis langsung atau contoh kontra.
- Bagian ini memberi fondasi matematika rekurensi, bukan audit algoritma implementasi atau jaminan latency. Materi analisis struktur data dan algoritma nanti memperluas model biaya, teknik algoritmik, serta implementasi dan pengujian.

**Checklist:** Saya bisa membangun rekurensi dengan indeks dasar, memecahkan dan membuktikan solusi, menganalisis akar karakteristik dan multiplicity, menemukan pemaksa resonan, memakai OGF dengan koreksi awalan, dan membedakan penyusutan aditif dari proporsional beserta syarat analisis pertumbuhan.

