# Bab 9.1 B — Limit atas, iterasi, skala pertumbuhan dan pengambilan sampel

Sekarang kita mempunyai definisi limit barisan dan kriteria Cauchy. Kita akan menangani barisan yang tidak memiliki satu limit, membangun iterasi yang benar-benar converge, membandingkan pertumbuhan, dan melihat mengapa pengambilan sampel dapat menghasilkan integral.

## 5. Limit superior dan limit inferior (CII09.05)

### Mengukur perilaku ekor

Jika barisan $x_n$ terbatas, definisikan

```math
u_n=\sup\{x_k:k\ge n\},\qquad
\ell_n=\inf\{x_k:k\ge n\}.
```

Istilah *superior* berarti lebih atas; *inferior* berarti lebih bawah. Yang kita ukur bukan hanya nilai maksimum/minimum terbaru, tetapi seluruh ekor barisan.

Saat $n$ meningkat, himpunan ekor mengecil, sehingga $u_n$ tidak naik dan $\ell_n$ tidak turun. Keduanya bounded karena barisan bounded. Teorema monotone convergence memberikan limit real:

```math
\limsup_{n\to\infty}x_n=\lim_{n\to\infty}u_n,\qquad
\liminf_{n\to\infty}x_n=\lim_{n\to\infty}\ell_n.
```

Selalu $\ell_n\le x_n\le u_n$. Maka jika kedua limit ekor sama dengan $L$, teorema apit memberi $x_n\to L$. Sebaliknya, jika $x_n\to L$, untuk setiap $\epsilon\gt 0$ seluruh ekor berada di $(L-\epsilon,L+\epsilon)$, sehingga kedua limit ekor sama $L$.

### Limit subsequence terbesar dan terkecil

Ambil $U=\limsup x_n$ berhingga. Untuk setiap $j$, pilih indeks $n_j$ yang lebih besar dari indeks $k_{j-1}$ sebelumnya dan cukup besar sehingga $u_n\lt U+1/j$. Oleh sifat supremum, pilih $k_j\ge n_j$ dengan $x_{k_j}\gt u_{n_j}-1/j$. Karena $u_{n_j}\ge U$,

```math
U-\frac1j\lt x_{k_j}\lt U+\frac1j.
```

Dengan demikian ada subsequence menuju $U$. Bukti analog untuk $\liminf$. Setiap limit subsequence lain berada di antara keduanya, karena setelah indeks cukup besar seluruh suku dikurung oleh tail infimum dan supremum.

**Contoh.** Bila $x_n=(-1)^n(3-1/n)$, subsequence genap menuju tiga dan ganjil menuju minus tiga. Maka limsup tiga, liminf minus tiga. Barisan tidak converge.

Pada extended real, definisi tail sup/inf juga boleh bernilai takhingga. Misalnya $x_n=n(-1)^n$ mempunyai tail unbounded atas dan bawah, sehingga limsup $+\infty$, liminf $-\infty$. Kedua nilai ini bukan limit real.

### Limit point sebuah himpunan

Sebuah titik $x$ adalah titik akumulasi (limit point) dari himpunan $A\subset\mathbb R$ jika setiap lingkungan $x$ memuat anggota $A$ yang berbeda dari $x$. Secara ekuivalen setiap lingkungan memuat takhingga banyak anggota $A$: jika hanya berhingga, dapat dipilih radius lebih kecil daripada jarak positif dari $x$ ke anggota lain.

Jika $x$ titik akumulasi, pilih anggota berbeda $a_n\in A$ dengan $0\lt |a_n-x|\lt 1/n$, sehingga $a_n\to x$. Sebaliknya, deret titik berbeda yang converge ke $x$ menyatakan sifat lingkungan tersebut.

Apabila barisan $x_n$ bounded dan seluruh suku berbeda, himpunan limit subsequence tepat himpunan titik akumulasi dari $\{x_n:n\in\mathbb N\}$. Untuk satu arah, subsequence berbeda memberi titik akumulasi. Untuk arah lain, pilih indeks makin besar dari lingkungan yang menyempit; setiap lingkungan mempunyai takhingga titik, sehingga prefiks berhingga tidak menghalangi.

Maka $\limsup x_n$ ialah titik akumulasi terbesar dan $\liminf x_n$ yang terkecil. Jika suku tidak harus berbeda, kesimpulan untuk himpunan titik akumulasi tidak selalu benar: barisan konstan satu memiliki limsup satu, tetapi himpunan $\{1\}$ tidak mempunyai titik akumulasi.

**Contoh.** Himpunan $A=\{1/n:n\ge1\}$ hanya memiliki titik akumulasi nol. Himpunan bilangan bulat tidak mempunyai titik akumulasi real, karena setiap titik dapat dikelilingi lingkungan yang memuat paling banyak satu bilangan bulat. Himpunan rasional mempunyai semua bilangan real sebagai titik akumulasi karena kerapatan.

## 6. Iterasi titik tetap, Newton dan barisan bersarang (CII09.06)

### Iterasi titik tetap

Jika $g:I\to I$, kita membentuk barisan $x_{n+1}=g(x_n)$. Titik tetap $L$ ialah solusi $g(L)=L$. Bila $x_n\to L$ dan $g$ kontinu di $L$, memang $g(L)=L$. Namun keberadaan titik tetap saja tidak menjamin iterasi converge.

Misalnya $g(x)=1-x$ pada $[0,1]$ memiliki titik tetap $1/2$, tetapi dari nol menghasilkan pergantian nol dan satu.

Ada kondisi kuat yang menjamin keberadaan dan convergence.

**Teorema kontraksi.** Jika interval $I$ tertutup dan nonkosong (boleh tidak terbatas), dan $g:I\to I$ memenuhi

```math
|g(x)-g(y)|\le q|x-y|,\qquad 0\le q\lt 1,
```

maka terdapat titik tetap unik, dan setiap iterasi converge ke titik itu.

Bukti: pilih $x_0\in I$. Jika $d=|x_1-x_0|$, maka jarak berurutan memenuhi $|x_{k+1}-x_k|\le q^k d$. Untuk $m\gt n$,

```math
|x_m-x_n|\le d\sum_{k=n}^{m-1}q^k
\le\frac{d q^n}{1-q}.
```

Karena ruas kanan menuju nol, barisan Cauchy. Kelengkapan real memberi limit $L$ dan tertutupnya interval memastikan $L\in I$. Pemetaan Lipschitz kontinu, sehingga $g(L)=L$. Jika dua titik tetap, selisihnya memenuhi $|L_1-L_2|\le q|L_1-L_2|$, memaksa sama.

Kita juga mendapat bound

```math
|x_n-L|\le\frac{q^n}{1-q}|x_1-x_0|.
```

Jika ingin cek saat iterasi berlangsung,

```math
|x_n-L|\le\frac{q}{1-q}|x_n-x_{n-1}|,\qquad n\ge1.
```

Bound kedua diperoleh dengan memulai penjumlahan jarak dari indeks $n$.

Jika $g$ differentiable pada interval dan $|g'|\le q\lt 1$, MVT memberi contraction. Tetapi $|g'|\lt 1$ di tiap titik pada interval takkompak tidak selalu berarti ada satu $q\lt 1$ untuk semua titik. Pada seluruh real, $g(x)=x+\frac1{1+e^x}$ mempunyai $0\lt g'(x)\lt 1$ tetapi tidak memiliki titik tetap, sebab suku tambahan selalu positif. Strict derivative bound pointwise cukup untuk **at most one** fixed point melalui MVT, bukan keberadaan global.

### Dua barisan bersarang

Misalkan $0\lt a_0\lt b_0$. Definisikan

```math
a_{n+1}=\sqrt{a_nb_n},\qquad b_{n+1}=\frac{a_n+b_n}{2}.
```

AM–GM memberi $a_n\le a_{n+1}\le b_{n+1}\le b_n$. Jadi barisan pertama naik dan kedua turun; masing-masing converge. Jika limit $A,B\gt 0$, $B=(A+B)/2$ memberi $A=B$. Ini contoh arithmetic-geometric mean. Kita tidak membutuhkan bentuk tertutup limit untuk membuktikan keberadaannya.

Sebagai strategi umum, jika dua barisan bersarang memenuhi $a_n\le a_{n+1}\le b_{n+1}\le b_n$ dan $b_n-a_n\to0$, keduanya converge ke nilai sama. Tanpa selisih menuju nol, dua limit dapat berbeda.

### Continued fraction dan iterasi

Untuk $a,b\gt 0$ tetap, pertimbangkan $T(x)=a+b/(a+x)$ pada $x\ge a$. Titik tetap positif memenuhi $(x-a)(x+a)=b$, jadi $x_*=\sqrt{a^2+b}$. Untuk $T$ membawa $[a,a+b/(2a)]$ ke dirinya. Bila bound contraction langsung $b/(4a^2)$ kurang dari satu, iterasinya converge melalui fitted interval theorem. Untuk $b$ lebih besar, bukti alternating bounds bekerja tanpa asumsi contraction tersebut.

Tulis $x_{n+1}=T(x_n)$, $x_0=a$. Karena $T$ menurun, subsequence genap naik, ganjil turun dan mengurung fixed point. Limit keduanya $L,U$ memenuhi $L=T(U)$, $U=T(L)$. Kurangkan:

```math
U-L=\frac{b(U-L)}{(a+L)(a+U)}.
```

Namun $U-a=b/(a+L)$, sehingga $b/((a+L)(a+U))=(U-a)/(U+a)\lt 1$. Jadi $U-L=0$. Ini membuktikan continued fraction berulang $a+b/(2a+b/(2a+\cdots))$ menuju $\sqrt{a^2+b}$, bukan sekadar manipulasi formal tulisan takhingga.

### Newton: tangent sebagai iterasi

Untuk mencari akar $f(c)=0$, tangent pada $x_n$ memotong sumbu di

```math
x_{n+1}=N(x_n)=x_n-\frac{f(x_n)}{f'(x_n)}.
```

Perlu $f'(x_n)\ne0$. Ini formula lokal, tidak jamin convergence global. Misalnya $f(x)=x^3-2x+2$ mempunyai iterasi Newton dari $0$ ke $1$, lalu kembali nol; tidak converge.

Salah satu kondisi yang cukup: $f$ $C^2$ pada $[c,b]$, $f(c)=0$, $f'\gt 0$, $f''\ge0$. Mulai $x_0\in[c,b]$. Karena $f$ meningkat, $f(x_n)\ge0$, sehingga $x_{n+1}\le x_n$. Convexity menyatakan $f(c)\ge f(x_n)+f'(x_n)(c-x_n)$; dari ini diperoleh $x_{n+1}\ge c$. Maka barisan menurun bounded bawah dan converge ke titik tetap, yang harus akar $c$.

Untuk $m=\min f'\gt 0$ dan $M=\max|f''|$, Taylor dari $x_n$ ke $c$ memberi

```math
0=f(x_n)+f'(x_n)(c-x_n)+\frac12 f''(\xi_n)(c-x_n)^2.
```

Maka

```math
|x_{n+1}-c|\le\frac M{2m}|x_n-c|^2.
```

Ini **quadratic error bound**, bukan berarti galat tepat dikuadratkan tanpa faktor.

**Contoh.** $f(x)=x^2-5$, Newton menghasilkan $x_{n+1}=(x_n+5/x_n)/2$ bagi $x_n\gt 0$. Melalui AM–GM, setelah satu langkah $x_n\ge\sqrt5$, lalu menurun menuju $\sqrt5$. Jika ingin mengukur ketepatan tanpa mengetahui akar eksak, residual $|x_n^2-5|$ bersama bound derivative bawah memberi error estimate.

### Power tower: contoh yang menuntut syarat

Definisikan $x_1=a\gt 0$, $x_{n+1}=a^{x_n}$. Apakah ekspresi $a^{a^{a^{\cdot^{\cdot}}}}$ memiliki limit real?

Jika limit $L$ ada, harus positif dan memenuhi $L=a^L$, yaitu $a=L^{1/L}$. Fungsi $L^{1/L}$ pada $L\gt 0$ mempunyai maksimum $e^{1/e}$, karena turunan $\ln(L^{1/L})=(\ln L)/L$ bertanda $1-\ln L$. Jadi perlu $a\le e^{1/e}$.

Jika $a\gt 1$ dan $a\le e^{1/e}$, iterasi naik dan bounded atas oleh $e$ sebab $a^e\le e$. Jadi converge. Untuk $a=1$, barisan konstan satu.

Jika $0\lt a\lt 1$, pemetaan $g(x)=a^x$ menurun. Jika iterasi converge ke $L$, dan tidak pernah tepat sama dengan $L$, perlu $|g'(L)|\le1$. Mengapa? Jika $|g'(L)|\gt 1$, kontinuitas derivative menjamin $|g'|\gt 1+\eta$ pada lingkungan kecil $L$, sehingga melalui MVT error iterasi membesar dengan rasio setidaknya $1+\eta$, berlawanan dengan menuju nol. Karena $g'(L)=L\ln a=\ln L$, maka $\ln L\ge-1$ atau $L\ge e^{-1}$. Untuk $0\lt a\lt 1$, hubungan $a=L^{1/L}$ dan $L\in[e^{-1},1)$ memberi $a\ge e^{-e}$.

Deskripsi lengkap juga dapat dibuktikan pada endpoint $a=e^{-e}$, bukan sekadar melalui contraction strict. Ambil $e^{-e}\le a\lt 1$ dan fixed point unik $b\in(0,1)$ dari $a^b=b$. Keunikan mengikuti $a^x-x$ strict menurun dan berubah tanda antara nol dan satu. Selain itu $a\lt b$, karena $a^a\gt a$ jika $0\lt a\lt 1$.

Pada $x\in(0,1)$, fungsi

```math
h(x)=\frac{a^x}{\ln x}
```

strict menurun, sebab numerator derivative of quotient berfaktor $(\ln a)(\ln x)-1/x\le0$ dari $-\ln a\le e$ dan maksimum $-x\ln x=1/e$. Kesamaan saat kondisi batas pada satu titik tidak menghilangkan strict monotonicity pada interval.

Untuk $x\lt b$, $h(x)\gt h(b)=1/\ln a$. Dengan multiply signs yang tepat, ini memberi $a^{a^x}\gt x$. Selain itu $g^2$ meningkat dan $g^2(x)\lt g^2(b)=b$. Jadi subsequence ganjil yang mulai dari $a$ meningkat ke $l\le b$, dan $l=g^2(l)$. Ketaksamaan strict jika $l\lt b$ memaksa $l=b$. Subsequence genap converge ke $g(b)=b$. Maka power tower converge tepat untuk $e^{-e}\le a\le e^{1/e}$. Di luar rentang, klaim limit positif terhingga bertentangan dengan syarat yang telah dibuktikan (bila $a\lt 1$, iterasi tidak pernah tepat hit fixed point karena $g$ injective dan $a$ bukan fixed point). Ini contoh source problem yang dalam: local derivative test saja bukan pembuktian convergence di parameter batas.

## 7. Skala pertumbuhan, Euler constant dan factorial (CII09.07)

### Eksponensial terhadap polinomial

Untuk $a\gt 1$ dan integer $m\ge1$, ambil $b_n=n^m/a^n$. Rasio

```math
\frac{b_{n+1}}{b_n}=\frac1a(1+1/n)^m\to\frac1a\lt1.
```

Pilih $q$ di antara $1/a$ dan satu. Pada ekor rasio paling tinggi $q$, sehingga $0\le b_n\le Cq^n\to0$. Untuk pangkat real, argumen serupa berlaku karena $(1+1/n)^m\to1$ selama $m$ tetap.

Factorial mengalahkan eksponensial: rasio suku $b_n=a^n/n!$ ialah $a/(n+1)\to0$ untuk $a\gt 0$. Karena itu $a^n/n!\to0$. Ini penting untuk bound Taylor dan bukti irrationality/transcendence kemudian.

### Akar ke-n dan Bernoulli tanpa log

Jika $a\gt 1$, tulis $a^{1/n}=1+h_n$ dengan $h_n\gt 0$. Binomial atau Bernoulli memberi $a=(1+h_n)^n\ge1+nh_n$. Maka $0\le h_n\le(a-1)/n\to0$, jadi $a^{1/n}\to1$. Kasus $0\lt a\lt 1$ mengikuti reciprocal.

Untuk $n^{1/n}=1+h_n$ dengan $n\ge2$, gunakan suku kuadrat binomial:

```math
n=(1+h_n)^n\ge\frac{n(n-1)}2 h_n^2.
```

Jadi $0\le h_n\le\sqrt{2/(n-1)}\to0$, sehingga $n^{1/n}\to1$. Kita tidak membutuhkan logarithm untuk proof ini.

### Euler–Mascheroni constant

Tulis $H_n=\sum_{k=1}^n1/k$. Dari fungsi $1/x$ menurun,

```math
\frac1{n+1}\lt\ln(n+1)-\ln n\lt\frac1n.
```

Maka $a_n=H_n-\ln n$ memiliki

```math
a_{n+1}-a_n=\frac1{n+1}-\ln(n+1)+\ln n\lt0.
```

Selain itu $H_n\gt \int_1^{n+1}dx/x=\ln(n+1)\gt \ln n$, sehingga $a_n\gt 0$. Monotone convergence memberi limit yang dikenal sebagai Euler–Mascheroni constant $\gamma$. Jangan menyebutnya sama dengan bilangan $e$. Di sini kita membuktikan eksistensi, bukan menentukan sifat aritmetika rational/irrational.

### Log factorial dan akar factorial

Untuk $n\ge2$, $\ln x$ meningkat, sehingga

```math
\int_1^n\ln x\,dx\le\ln(n!)\le\int_1^n\ln x\,dx+\ln n.
```

Integral $n\ln n-n+1$. Jadi

```math
\ln n-1+\frac1n
\le\frac1n\ln(n!)
\le\ln n-1+\frac{1+\ln n}{n}.
```

Kurangkan $\ln n$ lalu gunakan continuity of exp:

```math
\lim_{n\to\infty}\frac{(n!)^{1/n}}n=\frac1e.
```

Juga $\ln(n!)/(n\ln n)\to1$. Ini tidak membuktikan $n!\sim(n/e)^n$. Mengambil akar ke-$n$ dapat menyembunyikan faktor yang menuju infinity secara subeksponensial. Strong Stirling formula dengan faktor $\sqrt{2\pi n}$ akan dibuktikan pada bab asimtotik kompleks; jangan melompat.

## 8. Riemann-sum limits, perluasan eksponen dan distribusi seragam (CII09.08)

### Riemann sums tersembunyi

Jika ekspresi berbentuk $\frac1n\sum_{k=1}^nf(k/n)$, ia dapat dibaca sebagai right-endpoint Riemann sum dari $f$ pada $[0,1]$ bila $f$ Riemann-integrable.

**Contoh.**

```math
\sum_{k=1}^n\frac{n}{(n+k)^2}
=\frac1n\sum_{k=1}^n\frac1{(1+k/n)^2}
\longrightarrow\int_0^1\frac{dx}{(1+x)^2}=\frac12.
```

Ekspresi dengan faktor skala berbeda tidak otomatis mempunyai limit ini. Selalu tulis faktor $1/n$ secara eksplisit sebelum menafsirkan sebagai integral.

### Meluaskan fungsi dari bilangan rasional

Misalkan $f$ terdefinisi pada bilangan rasional dalam interval $I$ dan uniformly continuous pada domain tersebut. Untuk setiap $x\in I$, pilih barisan rasional $q_n\to x$. Sequence $q_n$ Cauchy; uniform continuity membuat $f(q_n)$ Cauchy dan karenanya converge.

Define $F(x)=\lim f(q_n)$. Ini independen dari pilihan barisan: jika $r_n\to x$, maka $|q_n-r_n|\to0$, sehingga $|f(q_n)-f(r_n)|\to0$. Pada $x$ rasional, barisan konstan menunjukkan $F(x)=f(x)$. Uniform continuity $F$ diwarisi: untuk $x,y$ cukup dekat, pilih rasional $q_n,r_n$ dekat keduanya dan lewatkan limit pada ketaksamaan $\epsilon$. Jadi extension kontinu unik oleh kerapatan Q.

Fungsi eksponen real dapat dibangun dari eksponen rasional tanpa mengandalkan log sebagai definisi. Untuk $a\gt 0$, pada rasional sudah tersedia $f(q)=a^q$ lewat akar dan pangkat. Dari limit akar ke-$n$ di atas serta monotonicity, $a^q\to1$ saat rasional $q\to0$. Pada interval kompak, $a^q$ bounded. Identitas $a^p-a^q=a^q(a^{p-q}-1)$ memberi uniform continuity pada rasional dalam interval kompak.

Extension terhadap real dari tiap interval kompak konsisten oleh keunikan. Dengan pendekatan rasional,

```math
F(x+y)=F(x)F(y),\qquad F(0)=1.
```

Monotonicity non-strict diwarisi dengan mengambil rasional mendekati titik berbeda. Jika $a\gt 1$, pilih rasional $0\lt q\lt y-x$; dari sifat produk dan $F(y-x)\ge a^q\gt 1$, diperoleh strict increasing. Untuk $0\lt a\lt 1$, gunakan reciprocal terhadap base $1/a$. Untuk $a=1$, fungsi konstan. Ini salah satu konstruksi alternatif yang konsisten dengan teori eksponensial sebelumnya.

### Distribusi seragam dan integral

Barisan $a_n\in[0,1]$ disebut uniformly distributed jika untuk setiap $0\le u\lt v\le1$, fraksi indeks awal yang masuk $(u,v)$ menuju $v-u$.

Contoh konstruktif: tulis semua titik grid dalam blok. Blok ke-$m$ adalah $1/m,2/m,\ldots,(m-1)/m$, untuk $m=2,3,\ldots$; susun semua blok berturut-turut. Dalam setiap blok, banyak titik pada $(u,v)$ berbeda dari $(m-1)(v-u)$ paling tinggi konstanta independen $m$ (misalnya tiga). Setelah $M$ blok, total titik $\sum_{m=2}^M(m-1)=M(M-1)/2$ dan total error paling tinggi $3(M-1)$, sehingga fraksi menuju $v-u$. Untuk prefiks yang berhenti di tengah blok berikutnya, error tambahan paling tinggi panjang blok, yaitu $O(M)$, tetap hilang setelah dibagi total $O(M^2)$.

Jika $f$ step function dengan interval pembagi, rata-rata nilai $f(a_n)$ menuju integral step function karena proporsi tiap interval menuju panjangnya. Titik ujung tidak menyebabkan gangguan: proporsi titik yang sama dengan sebuah titik tetap dapat dibatasi oleh proporsi interval kecil yang mengelilinginya, sehingga limit atas nol. Untuk $f$ Riemann-integrable bounded, gunakan fungsi step bawah dan atas dari Darboux dengan perbedaan integral kecil. Terapkan squeeze pada rata-rata. Maka

```math
\lim_{n\to\infty}\frac1n\sum_{k=1}^n f(a_k)=\int_0^1 f(x)\,dx.
```

Ini pembuktian matematis sampling limit, tidak memerlukan prosedur komputasi.

### Dua keluarga problem kelengkapan tambahan

**Removable discontinuities.** Misalkan $f$ terdefinisi di $[0,1]$ dan memiliki punctured limit $L_x$ pada setiap titik, relatif domain. Untuk $\epsilon\gt 0$, himpunan $A_\epsilon=\{x:|f(x)-L_x|\gt \epsilon\}$ harus berhingga. Jika takhingga, BW versi himpunan memberi titik akumulasi $x$. Pilih titik $y\in A_\epsilon$, $y\ne x$, sangat dekat dengan $x$, sehingga $f(y)$ mendekati $L_x$. Pilih titik $z\ne y,x$ sangat dekat dengan $y$, maka $f(z)$ mendekati $L_y$ sekaligus $L_x$. Ketaksamaan segitiga membuat $|f(y)-L_y|\le |f(y)-L_x|+|L_x-f(z)|+|f(z)-L_y|\lt \epsilon$, kontradiksi. Himpunan semua removable discontinuities adalah union countable dari $A_{1/n}$, sehingga countable.

**BW dan global continuity.** Jika fungsi kontinu pada $[a,b]$ tidak bounded, pilih $x_n$ dengan $|f(x_n)|\gt n$. BW memberi subsequence $x_{n_k}\to x\in[a,b]$, sehingga kontinuitas mengharuskan $f(x_{n_k})\to f(x)$ terbatas, kontradiksi. Proof uniform continuity analog: jika gagal, pilih $x_n,y_n$ dengan $|x_n-y_n|\to0$ tetapi $|f(x_n)-f(y_n)|\ge\epsilon_0$; BW memberi subsequence berlimit sama bagi keduanya dan konflik dengan kontinuitas. Ini proof sequence alternatif terhadap teorema global CI.

## Latihan bertingkat

### A — limsup, liminf dan limit points

**A1.** Hitung limsup/liminf $(-1)^n+2/n$.

**A2.** Hitung limsup/liminf $n/(n+1)$.

**A3.** Hitung limsup/liminf $(-1)^n n^2$ (extended real).

**A4.** Barisan $a_{3k}=2$, $a_{3k+1}=-1$, $a_{3k+2}=5$. Hitung limit atas dan bawah.

**A5.** Jika $a_n\ge0$ dan $\limsup a_n=0$, buktikan convergence.

**A6.** Tentukan titik akumulasi $\{2+1/n:n\ge1\}$.

**A7.** Tentukan titik akumulasi $\{(-1)^n/n:n\ge1\}$.

**A8.** Tentukan titik akumulasi $\{1/n+1/m:n,m\ge1\}$, dengan pembuktian klasifikasi.

**A9.** Berikan barisan bounded dengan tiga limit subsequence berbeda.

**A10.** Berikan barisan yang limsup terhingga tetapi liminf $-\infty$.

### B — Iterasi dan Newton

**B1.** Temukan fixed point $g(x)=x/3+2$.

**B2.** Dari $x_0=0$, hitung error iterasi B1 pada langkah keempat.

**B3.** Untuk $x_{n+1}=\sqrt{5+x_n}$ dan $x_0=1$, buktikan convergence dan temukan limit.

**B4.** Tunjukkan $g(x)=\cos x$ contraction pada $[0,1]$ dan memetakan interval ke dirinya.

**B5.** Untuk $g(x)=x-1$ pada $\mathbb R$, apakah ada fixed point? Hipotesis contraction mana yang gagal?

**B6.** Arithmetic-geometric mean mulai $a_0=2,b_0=8$. Hitung satu langkah dan tunjukkan limit sama.

**B7.** Newton untuk $\sqrt{10}$ mulai $x_0=4$; hitung $x_1,x_2$ eksak.

**B8.** Newton untuk $f(x)=x^3-1$ dari $x_0=2$: hitung satu langkah dan beri kondisi convergence.

**B9.** Continued fraction iterasi $x_{n+1}=1+2/(1+x_n)$, $x_0=1$. Tentukan limit dan dua langkah pertama.

**B10.** Tentukan apakah power tower dengan base $a=2$ atau $a=1/2$ converge real terhingga.

### C — Pertumbuhan dan factorial

**C1.** Buktikan $n^4/3^n\to0$.

**C2.** Buktikan $5^n/n!\to0$ melalui rasio.

**C3.** Hitung limit $7^{1/n}$ via Bernoulli.

**C4.** Hitung $\lim_{n\to\infty}n^{1/n}$ melalui inequality kuadrat.

**C5.** Hitung $\lim (1/4)^{1/n}$.

**C6.** Hitung $\lim n(1/2)^n$.

**C7.** Buktikan $H_n-\ln n\gt 0$.

**C8.** Mengapa $H_n-\ln n$ menurun?

**C9.** Gunakan log estimate untuk menentukan $\lim \ln(n!)/(n\ln n)$.

**C10.** Apakah $(n!)^{1/n}/(n/e)\to1$ cukup untuk menyimpulkan $n!/(n/e)^n\to1$? Beri alasan.

### D — Sampling, perluasan dan integrasi

**D1.** Hitung $\lim\frac1n\sum_{k=1}^n(k/n)^3$.

**D2.** Hitung $\lim\sum_{k=1}^nn/(n+k)^2$.

**D3.** Hitung $\lim\frac1n\sum_{k=1}^ne^{k/n}$.

**D4.** Periksa apakah barisan konstan $a_n=1/2$ uniformly distributed pada $[0,1]$.

**D5.** Jika barisan uniformly distributed, tentukan limit $(1/n)\sum a_k$.

**D6.** Untuk barisan tersebut, tentukan limit rata-rata indikator interval $(1/4,3/4)$.

**D7.** Buktikan fungsi $f(q)=q^2$ uniformly continuous pada rasional di $[-2,2]$ dan extension real-nya.

**D8.** Jika $f$ continuous pada $[0,1]$, jelaskan mengapa barisan $f(x_n)$ bounded untuk $x_n\in[0,1]$ menggunakan BW.

**D9.** Fungsi dengan seluruh punctured limits tersedia pada kompak. Mengapa himpunan titik defect lebih besar dari $1/10$ berhingga?

**D10.** Jika $a_n\to a$ dan $f$ kontinu di $a$, buktikan $f(a_n)\to f(a)$.

## Pembahasan latihan

### A

**A1.** Genap menuju satu, ganjil menuju minus satu; limsup satu, liminf minus satu.

**A2.** Barisan menuju satu, sehingga kedua limit ekor satu.

**A3.** Genap tumbuh $+\infty$, ganjil ke $-\infty$; tail sup dan inf masing-masing takhingga.

**A4.** Ketiga nilai berulang tanpa henti, sehingga limsup lima dan liminf minus satu.

**A5.** Tail sup menuju nol. Karena $0\le a_n\le u_n\to0$, teorema apit memberi convergence ke nol.

**A6.** Titik dua, karena $2+1/n\to2$ dan setiap lingkungan titik lain akhirnya tidak memuat ekor; prefiks berhingga tidak memberi akumulasi lain.

**A7.** Nol. Kedua subsequence bertanda menuju nol.

**A8.** Titik akumulasi adalah nol dan $1/n$ untuk semua $n\ge1$. Semua $1/n$ diperoleh dengan menahan $n$ tetap dan $m\to\infty$; nol dari keduanya menuju takhingga. Untuk arah sebaliknya, ambil urutan pasangan berbeda yang menghasilkan titik berbeda menuju $L$. Jika salah satu indeks bounded, terdapat subsequence dengan indeks itu tetap dan indeks lain menuju takhingga, sehingga limit salah satu $1/n$. Jika keduanya unbounded dan tidak ada subsequence indeks bounded, keduanya menuju takhingga dan limit nol.

**A9.** Ulangi pola $0,1,2$ tanpa henti.

**A10.** Pilih $a_{2n}=1$ dan $a_{2n-1}=-n$. Limsup satu, liminf $-\infty$.

### B

**B1.** $x=x/3+2$ memberi $x=3$. Contraction constant $1/3$.

**B2.** Error $x_n-3=3^{-n}(x_0-3)$, sehingga error magnitude langkah empat $3/81=1/27$.

**B3.** Fixed point positif $\ell=(1+\sqrt{21})/2$. Mulai satu, $x_1=\sqrt6\gt 1$ dan fungsi increasing, memetakan $[1,\ell]$ ke dirinya. Dengan induksi barisan meningkat bounded oleh $\ell$, sehingga converge dan fixed point tersebut.

**B4.** $\cos x\in[\cos1,1]\subset[0,1]$. Pada interval itu $|\sin x|\le\sin1\lt 1$. MVT memberi contraction. Teorema menjamin fixed point unik.

**B5.** Persamaan $x=x-1$ mustahil. Pemetaan Lipschitz constant satu, bukan kurang dari satu.

**B6.** $a_1=\sqrt{16}=4$, $b_1=5$. AM–GM memberi nesting monoton; limit sama karena limit $B=(A+B)/2$.

**B7.** $x_1=(4+10/4)/2=13/4$. Kemudian $x_2=(13/4+40/13)/2=329/104$. Keduanya di atas $\sqrt{10}$.

**B8.** $x_1=2-(8-1)/12=17/12$. Pada $[1,2]$ fungsi increasing convex dan derivative positif. Dengan kondisi Newton yang dibuktikan, barisan menuju satu.

**B9.** Fixed point $x=1+2/(1+x)$ memberi $x^2=3$, positif $\sqrt3$. Langkah pertama dua, kedua $1+2/3=5/3$. Teori alternating bounds tadi berlaku.

**B10.** $2\gt e^{1/e}$, jadi tidak converge ke real terbatas. $1/2$ berada di antara $e^{-e}$ dan satu, jadi converge ke fixed point positif unik dari $x=(1/2)^x$.

### C

**C1.** Rasio suku $(1+1/n)^4/3\to1/3\lt 1$. Ekor dibatasi barisan geometri yang menuju nol.

**C2.** Rasio $5/(n+1)\to0$, sehingga ekor menyusut paling tinggi rasio tetap kurang dari satu.

**C3.** Tulis $7^{1/n}=1+h_n$, $h_n\ge0$. Bernoulli memberi $7\ge1+nh_n$, jadi $h_n\le6/n\to0$.

**C4.** $n=(1+h_n)^n\ge n(n-1)h_n^2/2$, jadi $h_n\le\sqrt{2/(n-1)}\to0$.

**C5.** Reciprocal dari $4^{1/n}\to1$, sehingga limit satu.

**C6.** Rasio $((n+1)/n)/2\to1/2$, maka limit nol.

**C7.** $H_n$ lebih besar dari $\int_1^{n+1}dx/x=\ln(n+1)\gt \ln n$, melalui decreasing rectangle comparison.

**C8.** Selisih $1/(n+1)-\int_n^{n+1}dx/x\lt 0$.

**C9.** Gunakan bound $n\ln n-n+1\le\ln(n!)\le n\ln n-n+1+\ln n$, bagi dengan $n\ln n$; limit satu.

**C10.** Tidak. Jika $r_n=\sqrt n$, maka $r_n^{1/n}\to1$ tetapi $r_n\to\infty$. Mengambil akar ke-$n$ dapat menghilangkan faktor subeksponensial; strong Stirling membutuhkan kontrol lebih tajam.

### D

**D1.** Right Riemann sum $x^3$ pada $[0,1]$, limit $1/4$.

**D2.** Tulis $\frac1n\sum(1+k/n)^{-2}$, limit $\int_0^1(1+x)^{-2}dx=1/2$.

**D3.** Riemann sum $e^x$, limit $e-1$.

**D4.** Tidak. Untuk interval $(0,1/4)$, proporsi nol bukan $1/4$.

**D5.** Karena $f(x)=x$ kontinu, theorem sampling memberi $\int_0^1x dx=1/2$.

**D6.** Definisi distribusi seragam memberi panjang interval $1/2$.

**D7.** $|p^2-q^2|=|p-q||p+q|\le4|p-q|$. Jadi uniformly continuous pada domain rasional interval itu. Untuk $q_n\to x$, $q_n^2\to x^2$; extension $F(x)=x^2$.

**D8.** Jika tidak bounded, pilih indeks dengan nilai absolut meningkat tanpa batas. BW pada $x_n$ memberi convergent subsequence dalam interval kompak; kontinuitas memberi subsequence nilai dengan limit finite, kontradiksi.

**D9.** Jika takhingga, ada titik akumulasi $x$ dari himpunan itu. Punctured limit di $x$ memaksa fungsi dekat $x$ (kecuali $x$) hampir sama dengan $L_x$. Untuk anggota $y$ himpunan yang dekat $x$, nilai $f(y)$ dan punctured limit $L_y$ keduanya dekat $L_x$, sehingga defect kurang dari $1/10$, kontradiksi.

**D10.** Untuk setiap $\epsilon\gt 0$, kontinuitas memberi $\delta\gt 0$ sehingga $|x-a|\lt \delta$ implies $|f(x)-f(a)|\lt \epsilon$. Karena convergence, $a_n$ akhirnya berada dalam $\delta$ itu. Maka nilai fungsi converge.

## Evaluasi mandiri

**M1.** Hitung limsup/liminf $x_n=\sin(n\pi/2)$.

**M2.** Tentukan seluruh titik akumulasi $\{1/n^2:n\ge1\}$.

**M3.** Tunjukkan iterasi $g(x)=\frac14x+3$ converge dan peroleh fixed point.

**M4.** Untuk $a=3,b=4$, dua barisan $a_{n+1}=\sqrt{a_nb_n}$ dan $b_{n+1}=(a_n+b_n)/2$ converge; berikan bukti dan bound limit sejak langkah pertama.

**M5.** Newton untuk akar $x^2-7$ dari $x_0=3$: hitung satu iterasi.

**M6.** Kenapa $|g'(x)|\lt 1$ pada seluruh real belum tentu menjamin fixed point? Berikan contoh.

**M7.** Buktikan $n^5/4^n\to0$.

**M8.** Hitung $\lim((n!)^{1/n}/n)$ dengan log integral estimate.

**M9.** Buktikan fungsi rasional-domain $f(q)=3q+2$ uniformly continuous pada seluruh rasional, dan extension-nya.

**M10.** Jika $a_n$ uniformly distributed pada $[0,1]$, hitung $\lim(1/n)\sum a_k^2$.

## Pembahasan evaluasi

**M1.** Pola $1,0,-1,0$ berulang, limsup satu dan liminf minus satu.

**M2.** Satu-satunya titik akumulasi nol. Ekor menuju nol, prefiks berhingga tidak memberi akumulasi lain.

**M3.** Lipschitz constant $1/4\lt 1$ pada real lengkap. Fixed point dari $x=x/4+3$ ialah empat. Contraction theorem memberi convergence dari setiap real awal.

**M4.** AM–GM memastikan nesting $a_n\le a_{n+1}\le b_{n+1}\le b_n$. Keduanya converge, dan persamaan limit dari arithmetic mean memaksa sama. Langkah pertama memberi $a_1=\sqrt{12}$, $b_1=7/2$, sehingga nilai limit berada pada interval $[\sqrt{12},7/2]$.

**M5.** $x_1=\frac12(3+7/3)=8/3$.

**M6.** Contoh $g(x)=x+1/(1+e^x)$. Derivative $1-e^x/(1+e^x)^2$, yaitu antara $3/4$ dan satu, strict kurang dari satu. Namun $g(x)-x\gt 0$ sehingga tidak ada fixed point. Tidak ada uniform $q\lt 1$ pada seluruh real.

**M7.** Rasio $b_{n+1}/b_n=(1+1/n)^5/4\to1/4$. Ekor dibatasi geometri dengan rasio misalnya $1/2$, sehingga menuju nol.

**M8.** Bound log factorial memberi $\frac1n\ln(n!)-\ln n\to-1$. Eksponensial kedua sisi menghasilkan $1/e$.

**M9.** $|f(p)-f(q)|=3|p-q|$, sehingga pilih $\delta=\epsilon/3$. Extension kontinu $F(x)=3x+2$ karena untuk rasional $q_n\to x$, $3q_n+2\to3x+2$.

**M10.** Fungsi $x^2$ Riemann-integrable pada interval, sehingga rata-rata sampling converge ke $\int_0^1x^2dx=1/3$.

## Gerbang penguasaan dan sumber

Target minimal 8 dari 10 evaluasi dengan alasan. Anda harus mampu membedakan limsup dari maximum value actual, contraction pointwise dari uniform contraction, dan asymptotic akar factorial dari strong Stirling. Jika belum mampu, kembali ke proof yang menggunakan completeness/monotone convergence.

R4 Spivak *Calculus* Ch22 actual hlm.452–470, terutama masalah 5–10 hlm.461–463, 12–29 hlm.463–468, 30–33 hlm.469–470; R7 Courant–Robbins VIII Supplement §2 hlm.469–472. R6 Ch11 adalah pengantar barisan/deret; unit ini mendalami dengan sumber rigor. Semua latihan baru dan solusi orisinal. Source correction: contraction memerlukan satu bound &lt;1 untuk semua pasangan, bukan sekadar pointwise strict; asymptotic akar factorial tidak bisa dipangkatkan kembali tanpa kontrol; power tower endpoint memerlukan proof tersendiri. Distribusi seragam dibuktikan sebagai matematika, bukan implementasi.
