# Bab 14.1 A — Bukti irasionalitas dan transendensi

Kalkulus tidak hanya membantu menghitung luas atau laju perubahan. Dengan menggabungkan integral, polinomial, dan aritmetika bilangan bulat, kita dapat membuktikan sifat mendasar beberapa konstanta matematika.

Kita akan membuktikan bahwa $\pi^2$ irasional dan bahwa $e$ transendental. Kedua pembuktian menggunakan strategi serupa: andaikan suatu hubungan aritmetis yang tidak mungkin, kemudian bangun suatu bilangan bulat yang harus berada terlalu dekat dengan nol.

## 1. Polinomial dengan turunan bernilai bulat dan dominasi faktorial

### Mengapa nilai bulat penting?

Jika suatu bilangan $I$ adalah bilangan bulat dan memenuhi $0\lt I\lt 1$, ada kontradiksi. Tidak ada bilangan bulat di antara nol dan satu.

Demikian pula, bila $I$ adalah bilangan bulat bukan nol, maka $|I|\ge1$. Jika kita membuktikan $|I|\lt 1$, asumsi yang telah digunakan harus salah.

Kata *kontradiksi* berasal dari Latin *contradicere*, mengatakan sesuatu yang bertentangan. Dalam pembuktian kontradiksi, kita mengandaikan negasi dari tujuan dan menunjukkan akibat yang mustahil.

### Polinomial pembantu

Untuk bilangan bulat positif $n$, definisikan

```math
f_n(x)=\frac{x^n(1-x)^n}{n!}.
```

Pada $0\lt x\lt 1$, kedua faktor positif dan lebih kecil dari satu, sehingga $0\lt f_n(x)\lt 1/n!$.

Sekilas pembagi $n!$ tampak membuat turunan fungsi menjadi pecahan. Tetapi pada titik ujung tertentu justru terjadi pembatalan.

Gunakan teorema binomial:

```math
f_n(x)=\frac1{n!}\sum_{j=0}^n(-1)^j\binom nj x^{n+j}.
```

Semua koefisien sebelum pembagian $n!$ adalah bilangan bulat.

Jika $0\le k\lt n$, setiap suku turunan orde $k$ masih memiliki faktor $x$; jadi $f_n^{(k)}(0)=0$.

Jika $n\le k\le2n$, hanya suku dengan pangkat awal tepat $k$ yang tidak hilang atau bernilai nol pada $x=0$. Oleh karena itu,

```math
f_n^{(k)}(0)=\frac{k!}{n!}(-1)^{k-n}\binom n{k-n}.
```

Karena $k\ge n$, rasio $k!/n!=(n+1)(n+2)\cdots k$ adalah bilangan bulat. Untuk $k\gt 2n$, turunan nol karena derajat polinomial $2n$.

Maka $f_n^{(k)}(0)$ bilangan bulat untuk semua $k\ge0$.

Selain itu, $f_n(1-x)=f_n(x)$. Diferensiasi orde $k$ memberi $(-1)^k f_n^{(k)}(1-x)=f_n^{(k)}(x)$. Substitusi $x=0$ menghasilkan

```math
f_n^{(k)}(1)=(-1)^k f_n^{(k)}(0).
```

Jadi semua turunan di ujung kanan juga bilangan bulat.

Contoh: untuk $n=2$, $f_2(x)=(x^2-2x^3+x^4)/2$. Nilai turunan kedua, ketiga, dan keempat di nol adalah $1,-6,12$. Di satu, tanda turunan ketiga berbalik; yang lain tetap.

### Faktorial mengalahkan pangkat dengan basis tetap

Untuk setiap konstanta $A\gt 0$,

```math
\lim_{n\to\infty}\frac{A^n}{n!}=0.
```

Buktinya: rasio suku berikut terhadap suku sekarang adalah $A/(n+1)$. Pilih indeks $N$ cukup besar sehingga $A/(n+1)\le1/2$ untuk seluruh $n\ge N$. Maka dengan pengulangan,

```math
0\le\frac{A^{N+j}}{(N+j)!}
\le\frac{A^N}{N!}\left(\frac12\right)^j.
```

Ruas kanan menuju nol. Bilangan tetap di depan, misalnya $B\gt 0$, tidak mengubah kesimpulan.

Kita juga sering membutuhkan $A^n/(n-1)!$. Rasio suku berurutan adalah $A/n$ dan bukti yang sama berlaku.

Peringatan: basis $A$ harus tetap saat $n$ meningkat. Pernyataan tidak boleh diterapkan langsung pada $n^n/n!$ karena basis berubah bersama indeks.

Kata *faktorial*, terkait kata *faktor*, menunjuk pada perkalian bilangan bulat berurutan $n!=1\cdot2\cdots n$. Pertumbuhan inilah yang akan memungkinkan integral positif menjadi kurang dari satu.

## 2. Pembuktian bahwa π² irasional

### Persiapan

Bilangan rasional adalah hasil bagi dua bilangan bulat dengan penyebut bukan nol. Untuk membuktikan $\pi^2$ bukan bilangan rasional, andaikan sebaliknya:

```math
\pi^2=\frac ab,\qquad a,b\in\mathbb N,\quad a,b\gt 0.
```

Perhatikan bahwa membuktikan $\pi^2$ irasional juga membuktikan $\pi$ irasional. Jika $\pi$ rasional, kuadratnya pasti rasional.

Gunakan polinomial $f_n(x)$ dari bagian sebelumnya. Tujuan kita adalah membangun integral positif yang nilainya harus bulat karena asumsi rasionalitas.

### Bentuk polinomial G

Definisikan

```math
G(x)=b^n\sum_{k=0}^n(-1)^k\pi^{2n-2k}f_n^{(2k)}(x).
```

Ini jumlah berhingga. Dari asumsi $\pi^2=a/b$,

```math
b^n\pi^{2n-2k}=b^n(a/b)^{n-k}=a^{n-k}b^k.
```

Semua faktor ini bulat. Semua turunan $f_n^{(2k)}$ di titik 0 dan 1 juga bulat. Dengan demikian $G(0)$ dan $G(1)$ adalah bilangan bulat.

Mengapa memilih jumlah turunan berselang-seling? Karena turunan kedua menggeser indeks dan memungkinkan pembatalan.

Diferensiasi dua kali, lalu kalikan bentuk awal dengan $\pi^2$:

```math
G''(x)=b^n\sum_{k=0}^n(-1)^k\pi^{2n-2k}f_n^{(2k+2)}(x),
```

```math
\pi^2G(x)=b^n\sum_{k=0}^n(-1)^k\pi^{2n-2k+2}f_n^{(2k)}(x).
```

Geser indeks pada $G''$. Setiap suku dengan turunan orde $2,4,\ldots,2n$ muncul dengan tanda berlawanan pada kedua jumlah dan saling menghapus. Turunan terakhir orde $2n+2$ adalah nol. Maka hanya suku awal orde nol yang tersisa:

```math
G''+\pi^2G=b^n\pi^{2n+2}f_n=\pi^2a^nf_n.
```

### Membentuk turunan yang dapat diintegralkan

Fungsi sinus memenuhi $(\sin \pi x)'=\pi\cos\pi x$ dan $(\cos\pi x)'=-\pi\sin\pi x$.

Definisikan

```math
H(x)=G'(x)\sin(\pi x)-\pi G(x)\cos(\pi x).
```

Diferensiasi dengan aturan hasil kali:

```math
\begin{aligned}
H'(x)&=G''(x)\sin(\pi x)+\pi G'(x)\cos(\pi x)\\
&\quad-\pi G'(x)\cos(\pi x)+\pi^2G(x)\sin(\pi x)\\
&=\pi^2a^nf_n(x)\sin(\pi x).
\end{aligned}
```

Sekali lagi suku yang tidak dibutuhkan saling menghapus.

Teorema dasar kalkulus memberi

```math
\pi^2a^n\int_0^1f_n(x)\sin(\pi x)\,dx=H(1)-H(0).
```

Karena $\sin0=\sin\pi=0$, $\cos0=1$, dan $\cos\pi=-1$,

```math
H(1)-H(0)=\pi G(1)+\pi G(0).
```

Bagi dengan $\pi\gt 0$. Kita telah menghasilkan bilangan bulat

```math
I_n=\pi a^n\int_0^1f_n(x)\sin(\pi x)\,dx=G(1)+G(0)\in\mathbb Z.
```

### Integral itu positif tetapi kurang dari satu

Pada $0\lt x\lt 1$, berlaku $f_n(x)\gt 0$ dan $\sin(\pi x)\gt 0$. Keduanya kontinu. Maka $I_n\gt 0$.

Dari batas $f_n(x)\lt 1/n!$ dan $\sin(\pi x)\le1$,

```math
0\lt I_n\lt \frac{\pi a^n}{n!}.
```

Di sini $a$ adalah bilangan bulat tetap dari andaian rasionalitas. Dominasi faktorial menjamin terdapat $n$ cukup besar sehingga $\pi a^n/n!\lt 1$.

Kita memperoleh $0\lt I_n\lt 1$ untuk bilangan bulat $I_n$. Kontradiksi.

```math
\boxed{\pi^2\notin\mathbb Q\quad\Longrightarrow\quad \pi\notin\mathbb Q.}
```

Pembuktian ini tidak memberi aproksimasi desimal $\pi$. Ia membuktikan bahwa tidak ada pecahan bilangan bulat yang tepat sama dengan $\pi^2$.

Yang digunakan dari $\pi$ adalah hubungannya dengan fungsi trigonometri, terutama tanda sinus dan nilai pada nol serta $\pi$. Identitas diferensial $\sin''x=-\sin x$ memainkan peran utama dalam pembatalan.

## 3. Aproksimasi luas lingkaran dan produk Viète

### Poligon beraturan pada lingkaran satuan

Ambil poligon beraturan dengan $m\ge4$ sisi yang titik-titik sudutnya berada pada lingkaran satuan. Luasnya $A_m$.

Bagi poligon menjadi $m$ segitiga dari pusat lingkaran. Setiap segitiga memiliki dua sisi panjang satu dan sudut pusat $2\pi/m$.

```math
A_m=\frac m2\sin\frac{2\pi}{m}.
```

Ketika jumlah sisi digandakan, luas baru adalah

```math
A_{2m}=m\sin\frac\pi m.
```

Kita dapat menghitungnya dari $A_m$ tanpa mengevaluasi fungsi trigonometri langsung.

Untuk $m\ge4$, sudut $2\pi/m$ berada dalam $(0,\pi/2]$, sehingga kosinusnya tidak negatif. Gunakan

```math
\cos\frac{2\pi}{m}=
\sqrt{1-\left(\frac{2A_m}{m}\right)^2}.
```

Identitas setengah sudut memberi

```math
\boxed{
A_{2m}=m\sqrt{
\frac{1-\sqrt{1-(2A_m/m)^2}}2
}.
}
```

Tanda akar positif dipilih karena sudut $\pi/m$ berada dalam kuadran pertama.

Mulai dari persegi yang memiliki $A_4=2$. Rumus menghasilkan $A_8=2\sqrt2$, dan kemudian

```math
A_{16}=4\sqrt{2-\sqrt2}.
```

Hasil ini mendekati $\pi$ dari bawah ketika jumlah sisi bertambah.

### Luas sebagai limit dan batas eksplisit

Poligon luar beraturan yang masing-masing sisinya menyinggung lingkaran memiliki luas $B_m=m\tan(\pi/m)$. Poligon dalam berada di dalam lingkaran, poligon luar memuat lingkaran.

```math
A_m\le\pi\le B_m.
```

Selisih luar-dalam adalah

```math
B_m-A_m=m\left(\tan\frac\pi m-\sin\frac\pi m\cos\frac\pi m\right)
=\frac{m\sin^3(\pi/m)}{\cos(\pi/m)}.
```

Karena $\sin u\le u$ untuk $u\ge0$ dan $\cos(\pi/m)\ge\sqrt2/2$ untuk $m\ge4$,

```math
0\le B_m-A_m\le\frac{\sqrt2\pi^3}{m^2}\to0.
```

Dengan demikian $A_m\to\pi$, $B_m\to\pi$.

Kita juga dapat membuat batas galat dari besaran poligon yang dihitung. Dari rumus luas,

```math
B_m=\frac{A_m}{\cos^2(\pi/m)},\qquad
\cos^2\frac\pi m=\frac{1+\sqrt{1-(2A_m/m)^2}}2.
```

Maka $A_m$ dan $B_m$ keduanya dapat dihitung dengan akar bertingkat. Pemilihan jumlah sisi yang lebih banyak memperkecil selisih batas bawah dan atas. Rumus galat tersebut tidak memerlukan penggunaan desimal $\pi$ terlebih dahulu.

### Produk Viète

Misalkan $c_m=\cos(\pi/m)$, yaitu apotema poligon dalam (jarak pusat ke sisi) pada lingkaran satuan.

Identitas sudut ganda memberi

```math
A_m=A_{2m}c_m.
```

Untuk $m=4,8,\ldots,2^{N+1}$, pengulangan menghasilkan

```math
\prod_{j=0}^{N-1}\cos\frac{\pi}{4\cdot2^j}
=\frac{A_4}{A_{4\cdot2^N}}.
```

Dengan $N\to\infty$, pembilang tetap 2 dan penyebut menuju $\pi$. Jadi

```math
\boxed{\frac2\pi=\prod_{j=0}^\infty \cos\frac{\pi}{4\cdot2^j}.}
```

Produk ini dinamai menurut François Viète. Ia menjadi ekspresi $\pi$ melalui produk faktor yang dapat dihitung sebagai akar bertingkat:

```math
c_4=\frac{\sqrt2}{2},\qquad
c_8=\sqrt{\frac{1+c_4}{2}},\qquad
c_{16}=\sqrt{\frac{1+c_8}{2}},\quad\ldots
```

Dengan demikian produk awal, misalnya $c_4c_8$, sama dengan $2/A_{16}$, dan bukan langsung sebuah aproksimasi $\pi$ tanpa mengambil kebalikannya.

Konvergensi produk telah dibuktikan melalui limit produk berhingga yang tepat. Kita tidak sekadar mengalikan rangkaian akar tanpa mendefinisikan makna produk tak hingga.

## 4. Bilangan aljabar, irasionalitas e dan pembuktian transendensi

### Arti bilangan aljabar dan transendental

Bilangan real $\alpha$ disebut aljabar jika ia adalah akar sebuah polinomial tidak nol dengan koefisien bilangan bulat. Artinya terdapat $m\ge1$ serta bilangan bulat $a_0,\ldots,a_m$, $a_m\ne0$, dengan

```math
a_0+a_1\alpha+\cdots+a_m\alpha^m=0.
```

Setiap rasional $p/q$ adalah aljabar, karena memenuhi $qx-p=0$. Bilangan $\sqrt3$ aljabar karena memenuhi $x^2-3=0$, walaupun bukan rasional.

Bilangan yang bukan aljabar disebut transendental. Kata *transendental* berasal dari Latin *transcendere*, melampaui; maksud matematisnya di sini adalah melampaui semua solusi persamaan polinomial bilangan bulat, bukan melampaui matematika itu sendiri.

Setiap transendental irasional. Tetapi tidak setiap irasional transendental.

### Bukti sederhana bahwa e irasional

Dari deret eksponensial yang pembuktiannya berasal dari sisa Taylor,

```math
e=\sum_{k=0}^\infty\frac1{k!}.
```

Andaikan $e=a/b$ dengan bilangan bulat positif $a,b$. Pilih $n\ge\max(b,2)$. Maka $n!e$ bilangan bulat karena $b$ membagi $n!$. Demikian pula $n!\sum_{k=0}^n 1/k!$ bilangan bulat.

Selisih keduanya adalah

```math
T_n=n!\sum_{k=n+1}^\infty\frac1{k!}.
```

Ini positif dan, dengan menulis $k=n+j$,

```math
T_n=\sum_{j=1}^\infty
\frac1{(n+1)(n+2)\cdots(n+j)}
\le\sum_{j=1}^\infty\frac1{(n+1)^j}
=\frac1n\lt 1.
```

Bilangan bulat positif kurang dari satu mustahil. Jadi $e$ irasional.

Untuk membuktikan bahwa $e$ transendental, kita harus menyingkirkan persamaan setiap derajat, bukan hanya derajat satu. Kita menggunakan integral khusus dan kongruensi modulo prima.

### Strategi Hermite–Hilbert

Pembuktian transendensi $e$ pertama diketahui melalui Charles Hermite (1873). Bentuk yang kita bahas adalah penyederhanaan David Hilbert sebagaimana digunakan dalam sumber R4.

Andaikan $e$ aljabar, sehingga

```math
a_0+a_1e+\cdots+a_de^d=0
```

untuk bilangan bulat $a_k$ yang tidak semuanya nol, dengan $a_d\ne0$.

Kita boleh mengasumsikan $a_0\ne0$. Jika suku awal nol, bagi persamaan dengan pangkat $e$ terkecil yang muncul; karena $e\gt 0$, pembagian sah dan menghasilkan hubungan baru dengan konstanta bukan nol. Derajat $d$ positif karena persamaan konstanta bukan nol tidak mungkin memiliki akar.

Kita akan membangun bilangan bulat $M,M_1,\ldots,M_d$ dan galat $E_1,\ldots,E_d$ sehingga

```math
e^k M=M_k+E_k,\qquad k=1,\ldots,d.
```

Tujuan kita:

- $M$ tidak habis dibagi suatu prima $p$.
- Semua $M_k$ habis dibagi $p$.
- $a_0$ tidak habis dibagi $p$.
- Jumlah galat berbobot $\sum_{k=1}^d a_k E_k$ memiliki besar kurang dari satu.

Maka perkalian hubungan awal dengan $M$ akan menghasilkan bilangan bulat bukan nol ditambah galat yang terlalu kecil untuk membatalkannya.

### Langkah 1: pilih polinomial pembantu

Ambil prima $p\gt \max(d,|a_0|)$. Kita akan memilihnya cukup besar pada langkah akhir. Karena ada tak hingga banyak bilangan prima, pilihan dapat dilakukan setinggi yang diperlukan.

Definisikan

```math
Q_p(x)=x^{p-1}\prod_{j=1}^d(x-j)^p,\qquad
P_p(x)=\frac{Q_p(x)}{(p-1)!}.
```

Polinomial $Q_p$ memiliki koefisien bilangan bulat. Ia memiliki akar bermultiplikitas $p-1$ di nol dan akar bermultiplikitas $p$ di setiap bilangan bulat $1,\ldots,d$.

Multiplikitas berarti banyaknya faktor akar yang berulang dalam polinomial. Perbedaan satu antara multiplikitas di nol dan di titik lain adalah kunci aritmetis pembuktian.

### Langkah 2: definisikan integral

Gunakan identitas Gamma pada bilangan bulat nonnegatif, yang telah dibuktikan melalui integrasi parsial:

```math
\int_0^\infty x^m e^{-x}\,dx=m!,\qquad m=0,1,2,\ldots.
```

Integral konvergen absolut karena eksponensial mengalahkan setiap pangkat tetap.

Definisikan

```math
\begin{aligned}
M&=\int_0^\infty P_p(x)e^{-x}\,dx,\\
M_k&=e^k\int_k^\infty P_p(x)e^{-x}\,dx,\\
E_k&=e^k\int_0^k P_p(x)e^{-x}\,dx
\quad(1\le k\le d).
\end{aligned}
```

Semua integral terdefinisi: untuk setiap prima tetap, $P_p$ merupakan polinomial berderajat hingga.

Dengan aditivitas integral pada batas potong hingga dan kemudian limit ke tak hingga,

```math
e^k M=M_k+E_k.
```

Tidak perlu membagi oleh $M$ untuk langkah selanjutnya.

### Langkah 3: M bulat dan tidak habis dibagi p

Perluas bagian dalam produk:

```math
\prod_{j=1}^d(x-j)^p=\sum_{\ell=0}^{dp}C_\ell x^\ell,
\qquad C_\ell\in\mathbb Z.
```

Suku konstantanya

```math
C_0=\prod_{j=1}^d(-j)^p=(-1)^{dp}(d!)^p.
```

Maka, menggunakan identitas Gamma pada jumlah berhingga,

```math
M=\sum_{\ell=0}^{dp}C_\ell\frac{(p-1+\ell)!}{(p-1)!}.
```

Suku $\ell=0$ tepat $C_0$. Karena $p\gt d$, tidak ada faktor $d!$ yang habis dibagi prima $p$. Maka $C_0$ tidak habis dibagi $p$.

Untuk setiap $\ell\ge1$, rasio faktorial

```math
\frac{(p-1+\ell)!}{(p-1)!}=p(p+1)\cdots(p-1+\ell)
```

merupakan bilangan bulat kelipatan $p$.

Jadi $M$ bulat dan $M\equiv C_0\pmod p$, dengan $C_0\not\equiv0\pmod p$. Ini membuktikan $M$ bukan nol.

### Langkah 4: M_k bulat dan habis dibagi p

Substitusi $u=x-k$ pada integral untuk $M_k$:

```math
M_k=\int_0^\infty
\frac{(u+k)^{p-1}\prod_{j=1}^d(u+k-j)^p}{(p-1)!}
e^{-u}\,du.
```

Salah satu faktor pada produk adalah $(u+k-k)^p=u^p$. Karena seluruh faktor merupakan polinomial berkoefisien bulat, pembilang dapat diperluas sebagai jumlah berhingga $\sum_{m=p}^{(d+1)p-1}D_m u^m$ dengan $D_m\in\mathbb Z$.

Tidak ada suku dengan pangkat kurang dari $p$.

Oleh identitas Gamma,

```math
M_k=\sum_{m=p}^{(d+1)p-1}D_m\frac{m!}{(p-1)!}.
```

Untuk $m\ge p$, setiap rasio faktorial mengandung faktor $p$ dan merupakan bilangan bulat. Maka setiap $M_k$ bulat dan habis dibagi $p$.

Langkah ini menjelaskan mengapa multiplikitas akar $p$ pada titik $k$ penting. Seandainya pangkat terkecil setelah translasi hanya $p-1$, suku pertama bisa tidak habis dibagi $p$.

### Langkah 5: bilangan bulat gabungan bukan nol

Karena $p\gt |a_0|$ dan $a_0\ne0$, $p$ tidak membagi $a_0$. Prima memiliki sifat jika membagi hasil kali dua bilangan bulat, ia harus membagi sekurang-kurangnya salah satunya.

Definisikan

```math
J=a_0M+\sum_{k=1}^d a_kM_k.
```

Semua suku adalah bilangan bulat. Semua suku yang melibatkan $M_k$ habis dibagi $p$, tetapi $a_0M$ tidak. Oleh karena itu $J\not\equiv0\pmod p$, sehingga $J$ adalah bilangan bulat bukan nol dan $|J|\ge1$.

### Langkah 6: galat mendekati nol secara seragam atas indeks k

Tetapkan

```math
A=\max_{x\in[0,d]}\left|\prod_{j=1}^d(x-j)\right|.
```

Konstanta $A$ ada karena fungsi kontinu pada interval kompak. Ia tetap ketika $p$ berubah, karena derajat $d$ dari persamaan asumsi tetap.

Pada $0\le x\le d$, berlaku $x^{p-1}\le d^{p-1}$ dan $\left|\prod_{j=1}^d(x-j)^p\right|\le A^p$. Untuk $1\le k\le d$, juga $e^k\le e^d$ dan $e^{-x}\le1$. Maka

```math
\begin{aligned}
|E_k|&\le e^d\int_0^k
\frac{d^{p-1}A^p}{(p-1)!}\,dx\\
&\le \frac{e^d(dA)^p}{(p-1)!}.
\end{aligned}
```

Batas ini berlaku **untuk setiap** $k=1,\ldots,d$, dengan konstanta yang sama. Karena $dA$ tetap, dominasi faktorial menjamin batas menuju nol saat $p\to\infty$.

Ambil $C=\sum_{k=1}^d |a_k|\gt 0$. Pilih prima $p$ cukup besar sehingga selain syarat $p\gt \max(d,|a_0|)$, kita juga mempunyai

```math
C\frac{e^d(dA)^p}{(p-1)!}\lt 1.
```

Keberadaan prima tersebut dijamin oleh ketakterbatasan prima dan limit faktorial.

Akibatnya

```math
\left|\sum_{k=1}^d a_kE_k\right|\lt 1.
```

### Langkah 7: kontradiksi

Kalikan persamaan polinomial yang diasumsikan dengan $M$:

```math
\begin{aligned}
0&=a_0M+\sum_{k=1}^d a_ke^kM\\
&=a_0M+\sum_{k=1}^d a_k(M_k+E_k)\\
&=J+\sum_{k=1}^d a_kE_k.
\end{aligned}
```

Maka $|J|=\left|\sum a_kE_k\right|\lt 1$. Namun $J$ bilangan bulat bukan nol, sehingga $|J|\ge1$.

Kontradiksi. Oleh karena itu tidak ada polinomial bilangan bulat bukan nol yang memiliki akar $e$.

```math
\boxed{e\text{ adalah bilangan transendental}.}
```

Bukti ini lebih kuat dari bukti irasionalitas: ia menyingkirkan semua kemungkinan hubungan polinomial berhingga, tidak hanya hubungan linear.

### Mengapa integral membantu?

Integral terhadap bobot $e^{-x}$ mengubah setiap monomial $x^m$ menjadi bilangan bulat $m!$. Pembagian dengan $(p-1)!$ membedakan suku pangkat $p-1$ dari suku pangkat minimal $p$ melalui kongruensi modulo $p$.

Pada saat yang sama, integral galat dibatasi pada interval tetap $[0,d]$, sehingga faktorial pada penyebut mengontrol pertumbuhan pangkat pembilang. Bila ukuran interval atau derajat hubungan asumsi berubah bersama $p$, estimasi perlu diperiksa ulang.

Kita dapat mengganti integral momen monomial dengan faktorial langsung, tetapi integral memberi struktur yang lebih mudah dipahami. Dari sudut epistemologi, yaitu kajian dasar pengetahuan dan pembuktiannya, istilah *elementer* dalam pembuktian tidak selalu berarti mudah. Alat kalkulus dapat memperjelas hubungan aritmetika yang rumit.

Catatan batas: $\pi$ memang juga transendental (teorema Lindemann); pembuktian irasionalitas $\pi^2$ pada bab ini tidak membuktikan teorema yang lebih kuat tersebut. Bukti transendensi khusus $e$ di atas tidak dapat dipakai begitu saja pada $\pi$.

## Latihan bertahap

Gunakan bilangan bulat dan kongruensi secara eksak, dan jelaskan syarat ketetapan konstanta dalam perbandingan faktorial.


1. Hitung $f_1(x)=x(1-x)$ dan semua turunan tak nol di $x=0$.
2. Hitung $f_2^{(2)}(0)$ dan $f_2^{(3)}(0)$.
3. Gunakan simetri untuk menentukan $f_2^{(3)}(1)$.
4. Untuk $n=3$, tentukan $f_3^{(3)}(0), f_3^{(4)}(0), f_3^{(5)}(0),f_3^{(6)}(0)$.
5. Tentukan semua nilai pada soal 4 di titik $1$.
6. Buktikan $f_n^{(k)}(0)=0$ untuk $k\lt n$ dan $k\gt 2n$.
7. Mengapa $k!/n!$ bilangan bulat bila $k\ge n$?
8. Buktikan $0\lt f_n(x)\lt 1/n!$ untuk $0\lt x\lt 1$.
9. Buktikan simetri $f_n(1-x)=f_n(x)$ dan hubungan turunannya.
10. Tentukan rasio suku berurutan $5^n/n!$ dan indeks setelah rasio pasti tidak melebihi $1/2$.
11. Buktikan $7^n/(n-1)!\to0$.
12. Jelaskan mengapa $n^n/n!$ tidak dapat dianalisis sebagai basis tetap; berikan batas bawah.
13. Jika $\pi^2=a/b$, tunjukkan $b^n\pi^{2n-2k}$ bulat untuk $0\le k\le n$.
14. Untuk $n=1$, tulis $G(x)$ secara eksplisit dengan $a,b$.
15. Dalam soal 14, hitung $G''+\pi^2G$ dan periksa identitas.
16. Untuk $n=2$, tulis ketiga suku $G(x)$ sebelum mengganti faktor $\pi$ dengan $a,b$.
17. Jelaskan mengapa $G(0),G(1)$ bulat dalam andaian $\pi^2$ rasional.
18. Diferensiasikan $H=G'\sin(\pi x)-\pi G\cos(\pi x)$.
19. Hitung $H(1)-H(0)$.
20. Buktikan mengapa integral $I_n$ dari bagian 2 positif, tidak hanya nonnegatif.
21. Jelaskan bagaimana $I_n\lt \pi a^n/n!$ mengakhiri pembuktian.
22. Apakah irasionalitas $\pi$ sendiri membuktikan irasionalitas $\pi^2$? Berikan contoh penyangkal atas implikasi umum.
23. Hitung luas persegi beraturan dalam lingkaran satuan.
24. Hitung luas segi delapan beraturan dari rekursi.
25. Hitung luas poligon 16 sisi menggunakan rekursi.
26. Hitung $B_4$ dan $B_8$ sebagai luas poligon yang menyinggung lingkaran.
27. Buktikan $A_m/A_{2m}=\cos(\pi/m)$.
28. Buktikan $A_m\le\pi\le B_m$ melalui inklusi geometri.
29. Turunkan rumus $B_m/A_m=1/\cos^2(\pi/m)$.
30. Hitung $c_8$ dalam simbol akar bertingkat dari $c_4=\sqrt2/2$.
31. Tulis produk hingga $c_4c_8c_{16}$ sebagai rasio dua luas poligon.
32. Mengapa produk Viète memiliki limit positif yang bukan nol?
33. Tentukan polinomial berkoefisien bulat yang memiliki akar $7/11$.
34. Tentukan polinomial berkoefisien bulat yang memiliki akar $\sqrt5$.
35. Tentukan polinomial berkoefisien bulat yang memiliki akar $\sqrt[3]{2}$.
36. Jelaskan mengapa suatu bilangan transendental pasti irasional.
37. Berikan bilangan irasional yang tidak transendental beserta persamaannya.
38. Hitung $3!\sum_{k=0}^3 1/k!$.
39. Buktikan $n! \sum_{k=0}^n 1/k!$ bulat.
40. Hitung batas atas ekor $n!\sum_{k=n+1}^\infty1/k!$ untuk $n=4$.
41. Jika $e=a/b$, bagaimana memilih $n$ untuk menjamin $n!e$ bulat?
42. Jika persamaan polinomial $a_2 e^2+a_3e^3=0$ diasumsikan dengan $a_2\ne0$, bagaimana menghasilkan persamaan baru dengan konstanta tak nol?
43. Untuk $d=2$, $p=3$, tulis polinomial $Q_p(x)$ dalam bentuk faktor.
44. Untuk soal 43, hitung koefisien konstan dari $\prod_{j=1}^d(x-j)^p$ dan periksa kongruensinya modulo $3$.
45. Untuk $d=2$, $p=5$, hitung koefisien konstan tersebut dan kongruensinya modulo $5$.
46. Jelaskan mengapa $\prod_{j=1}^d(u+k-j)^p$ mengandung faktor $u^p$ jika $1\le k\le d$.
47. Mengapa $m!/(p-1)!$ habis dibagi $p$ jika $m\ge p$?
48. Hitung $\int_0^\infty x^4e^{-x}\,dx$.
49. Untuk $d=1,p=3$, hitung $M$ secara eksak melalui ekspansi $Q_p=x^2(x-1)^3$.
50. Pada soal 49, hitung $M_1$ melalui translasi $u=x-1$ dan periksa divisibilitas.
51. Buktikan bahwa jika $p\gt |a_0|$ dan $a_0\ne0$, maka $p$ tidak membagi $a_0$.
52. Jelaskan mengapa $a_0M+\sum_{k=1}^d a_kM_k$ bukan nol dalam bukti Hermite–Hilbert.
53. Untuk $d=2$, berikan batas kasar tetap bagi $|(x-1)(x-2)|$ pada $[0,2]$ untuk estimasi galat.
54. Tunjukkan bahwa $e^d(dA)^p/(p-1)!$ menuju nol ketika $d,A$ tetap.
55. Mengapa kita dapat memilih prima $p$ yang memenuhi syarat kongruensi dan syarat galat secara bersamaan?
56. Mengapa persamaan $e^kM=M_k+E_k$ tidak membutuhkan pembagian oleh $M$?
57. Jika kita menunjukkan $e$ irasional, apakah otomatis seluruh persamaan kuadrat berkoefisien bulat untuk $e$ mustahil? Jelaskan.
58. Jelaskan singkat perbedaan tujuan pembuktian $\pi^2$ irasional dengan $e$ transendental.

## Pembahasan latihan

1. $f_1(x)=x-x^2$. Di nol, $f'_1(0)=1$, $f''_1(0)=-2$; nilai fungsi dan turunan berikutnya nol.
2. $f_2=(x^2-2x^3+x^4)/2$. Nilai turunan kedua $1$, ketiga $-6$.
3. Untuk orde tiga, tanda berbalik, sehingga $f_2^{(3)}(1)=6$.
4. $f_3(x)=(x^3-3x^4+3x^5-x^6)/6$. Turunan di nol yang diminta $1,-12,60,-120$.
5. Kalikan masing-masing dengan $(-1)^k$. Hasil $-1,-12,-60,-120$.
6. Jika $k\lt n$, setiap turunan masih mengandung faktor $x$ karena pangkat terendah $n$. Jika $k\gt 2n$, orde turunan melebihi derajat.
7. Rasio itu sama dengan perkalian bilangan bulat $n+1$ hingga $k$ (perkalian kosong satu ketika $k=n$).
8. Pada interval terbuka tersebut, $0\lt x\lt 1$ dan $0\lt 1-x\lt 1$. Kedua pangkat positif kurang dari satu, sehingga hasil kali kurang dari satu.
9. Pergantian $x\mapsto1-x$ menukar dua faktor. Diferensiasi $k$ kali memunculkan faktor $(-1)^k$ pada ruas $f_n(1-x)$.
10. Rasio $5/(n+1)$. Untuk $n\ge9$ rasio tidak melebihi $1/2$.
11. Rasio suku berikut terhadap suku sekarang $7/n$. Mulai $n\ge14$ maksimal $1/2$, sehingga ekor dibatasi deret geometri menuju nol.
12. Basis $n$ berubah bersama indeks. Karena $n!=1\cdot2\cdots n\le n^n$, rasio paling sedikit satu, sehingga tidak menuju nol.
13. $b^n\pi^{2(n-k)}=b^n(a/b)^{n-k}=a^{n-k}b^k$.
14. Untuk $n=1$, $G=b(\pi^2f_1-f_1'')=a(x-x^2)+2b$.
15. $G''=-2a$ dan $\pi^2(2b)=2a$. Jumlahnya $\pi^2a(x-x^2)$, yaitu $\pi^2a f_1(x)$.
16. $G=b^2(\pi^4f_2-\pi^2f_2''+f_2^{(4)})$.
17. Koefisien setelah asumsi rasional adalah bilangan bulat dan semua turunan polinomial di kedua ujung juga bulat. Jumlah berhingga produk bilangan bulat tetap bulat.
18. Aturan hasil kali memberi $H'=(G''+\pi^2G)\sin(\pi x)$ setelah dua suku $\pi G'\cos(\pi x)$ saling menghapus.
19. Nilai sinus pada kedua ujung nol, nilai kosinus masing-masing $-1$ dan $1$. Hasil $\pi[G(1)+G(0)]$.
20. Integran kontinu dan positif pada setiap titik interior, dan faktor $\pi a^n\gt 0$. Maka integral mempunyai kontribusi positif dari setiap interval tertutup kecil di interior.
21. Faktorial mengalahkan pangkat $a^n$ yang basisnya tetap. Untuk $n$ besar, batas atas kurang dari satu, sehingga bilangan bulat $I_n$ harus positif tetapi kurang dari satu, mustahil.
22. Tidak. Misalnya $\sqrt2$ irasional tetapi kuadratnya $2$ rasional.
23. Empat segitiga dengan luas $1/2$ masing-masing, sehingga $A_4=2$.
24. $A_8=4\sqrt{(1-\sqrt{1-(2\cdot2/4)^2})/2}=2\sqrt2$.
25. $A_{16}=8\sqrt{(1-\sqrt{1-(2\cdot2\sqrt2/8)^2})/2}=4\sqrt{2-\sqrt2}$.
26. $B_4=4\tan(\pi/4)=4$. Untuk segi delapan, $\tan(\pi/8)=\sqrt2-1$, sehingga $B_8=8(\sqrt2-1)$.
27. $A_m=(m/2)\sin(2\pi/m)=m\sin(\pi/m)\cos(\pi/m)=A_{2m}\cos(\pi/m)$.
28. Daerah poligon dalam merupakan bagian cakram satuan, sementara cakram merupakan bagian dari poligon luar. Luas menghormati inklusi, sehingga batas berlaku.
29. $B_m=m\sin(\pi/m)/\cos(\pi/m)$ dan $A_m=m\sin(\pi/m)\cos(\pi/m)$. Ambil rasio kedua rumus.
30. $c_8=\sqrt{(1+\sqrt2/2)/2}=\sqrt{2+\sqrt2}/2$.
31. $c_4c_8c_{16}=(A_4/A_8)(A_8/A_{16})(A_{16}/A_{32})=2/A_{32}$.
32. Produk hingga $2/A_{4\cdot2^N}$; luas penyebut menuju $\pi\gt 0$, sehingga limit $2/\pi\gt 0$.
33. $11x-7$.
34. $x^2-5$.
35. $x^3-2$.
36. Semua rasional $a/b$ memenuhi polinomial linear bukan nol $bx-a$. Maka transendental (tidak memenuhi polinomial demikian) tidak rasional.
37. Misalnya $\sqrt2$, yang memenuhi $x^2-2=0$ dan terbukti irasional dengan pertimbangan paritas.
38. $6(1+1+1/2+1/6)=16$.
39. Setiap suku $n!/k!$ untuk $0\le k\le n$ adalah perkalian bilangan bulat (atau satu jika $k=n$). Jumlahnya bulat.
40. Batas paling banyak $1/n=1/4$.
41. Pilih $n\ge\max(b,2)$ agar $b$ membagi $n!$ dan batas ekor kurang dari satu.
42. Bagi dengan $e^2\ne0$; persamaan menjadi $a_2+a_3e=0$, dengan konstanta bukan nol.
43. $Q_p(x)=x^2(x-1)^3(x-2)^3$.
44. $C_0=(-1)^3(-2)^3=8$, kongruen $2$ modulo $3$.
45. $C_0=(-1)^5(-2)^5=32$, kongruen $2$ modulo $5$.
46. Pada faktor $j=k$, suku $u+k-j=u$; pangkat $p$ memberi faktor $u^p$. Faktor lain polinomial sehingga tidak menghapus pembagi tersebut.
47. Rasio sama dengan $p(p+1)\cdots m$, jelas mengandung faktor $p$.
48. Identitas Gamma memberi $4!=24$.
49. Dengan $(p-1)!=2$, $Q_p=x^5-3x^4+3x^3-x^2$. Maka $M=(5!-3\cdot4!+3\cdot3!-2!)/2=(120-72+18-2)/2=32$, tidak habis dibagi 3.
50. Translasi memberi $(u+1)^2u^3=u^5+2u^4+u^3$. Maka $M_1=(5!+2\cdot4!+3!)/2=(120+48+6)/2=87$, habis dibagi 3.
51. Jika prima $p$ membagi bilangan bulat bukan nol $a_0$, maka $|a_0|\ge p$. Hal itu bertentangan dengan pilihan $p\gt |a_0|$.
52. Semua $M_k$ habis dibagi $p$, tetapi $a_0M$ tidak karena prima $p$ tidak membagi kedua faktornya. Jumlah kongruen dengan $a_0M$ yang bukan nol modulo $p$.
53. Untuk $x\in[0,2]$, $|x-1|\le1$ dan $|x-2|\le2$, sehingga batas atas $2$. Konstanta ini tidak bergantung pada prima.
54. Jika $dA\gt 0$, rasio suku berikut terhadap suku saat ini (ketika indeks bulat bertambah satu) ialah $dA/p$, yang akhirnya paling banyak $1/2$. Jika $dA=0$, suku nol. Faktor $e^d$ tetap.
55. Limit galat memberi ambang ukuran indeks yang berlaku bagi semua bilangan bulat cukup besar. Bilangan prima tak terbatas, sehingga ada prima melebihi ambang itu dan melebihi $d,|a_0|$ sekaligus.
56. Persamaan berasal dari aditivitas integral dan perkalian $e^k$, tanpa membentuk hasil bagi sama sekali.
57. Tidak. Bilangan irasional seperti $\sqrt2$ memenuhi persamaan kuadrat berkoefisien bulat. Untuk menyingkirkan semua derajat diperlukan pembuktian transendensi.
58. Bukti $\pi^2$ menyingkirkan satu hubungan rasional (linear terhadap $\pi^2$); bukti $e$ menyingkirkan seluruh hubungan polinomial bukan nol dengan koefisien bulat, semua derajat.

## Evaluasi mandiri

Setiap soal bernilai empat poin. Untuk bukti integral yang mengarah ke kontradiksi, bedakan secara jelas langkah aritmetis dari langkah analitis.

1. Untuk polinomial $f_n(x)=x^n(1-x)^n/n!$, buktikan semua turunannya di nol dan satu adalah bilangan bulat.
2. Buktikan $C^n/n!\to0$ untuk setiap $C\gt 0$ dengan suatu batas geometri eksplisit.
3. Dengan andaian $\pi^2=a/b$, turunkan identitas $G''+\pi^2G=\pi^2a^nf_n$ menggunakan pembatalan suku berindeks.
4. Lanjutkan soal 3 hingga memperoleh bilangan bulat positif kurang dari satu melalui integral. Jelaskan mengapa hal ini membuktikan irasionalitas $\pi^2$.
5. Turunkan rumus rekursi $A_{2m}$ dari $A_m$, lalu buktikan produk Viète melalui rasio luas.
6. Buktikan e irasional dengan menggunakan jumlah deret eksponensial yang dipotong setelah orde $n$.
7. Dalam bukti transendensi $e$, jelaskan mengapa diasumsikan $a_0\ne0$ dan mengapa prima $p$ harus dipilih lebih besar dari $d$ dan $|a_0|$.
8. Buktikan bahwa integral $M$ bulat serta tidak habis dibagi $p$, sedangkan integral translasi $M_k$ bulat dan habis dibagi $p$.
9. Turunkan batas seragam atas $|E_k|$ yang menuju nol ketika prima $p$ meningkat.
10. Gabungkan hubungan polinomial yang diasumsikan dengan $M,M_k,E_k$ untuk mencapai kontradiksi, dan nyatakan secara tepat apa yang dibuktikan.

## Pembahasan evaluasi

**1.** Ekspansi binomial memberi $f_n(x)=\sum_{j=0}^n (-1)^j\binom nj x^{n+j}/n!$. Untuk $n\le k\le2n$, nilai turunan ke-$k$ di nol adalah $(-1)^{k-n}\binom n{k-n}k!/n!$, suatu bilangan bulat. Di luar rentang itu, nilai turunannya di nol nol. Simetri $f_n(1-x)=f_n(x)$ memberi $f_n^{(k)}(1)=(-1)^k f_n^{(k)}(0)$, sehingga seluruh nilai di satu juga bulat.

**2.** Pilih bilangan bulat $N$ sehingga $C/(n+1)\le1/2$ untuk $n\ge N$. Karena rasio suku $C^{n+1}/(n+1)!$ terhadap $C^n/n!$ adalah $C/(n+1)$, iterasi memberi

```math
0\le C^{N+j}/(N+j)!\le (C^N/N!)2^{-j}\to0.
```

**3.** Definisikan $G=b^n\sum_{k=0}^n(-1)^k\pi^{2n-2k} f_n^{(2k)}$. Pada $G''$, indeks turunan meningkat dua. Setelah penyesuaian indeks, semua suku turunan orde 2 sampai $2n$ saling membatalkan dengan suku dari $\pi^2G$. Turunan orde $2n+2$ nol. Suku awal yang tersisa adalah $b^n\pi^{2n+2}f_n$, dan dengan $\pi^2=a/b$ nilainya $\pi^2a^nf_n$.

**4.** Definisikan $H=G'\sin(\pi x)-\pi G\cos(\pi x)$. Diferensiasi memberikan $H'=(G''+\pi^2G)\sin(\pi x)=\pi^2a^nf_n\sin(\pi x)$. Integrasi pada $[0,1]$ dan nilai trig di ujung memberi

```math
\pi a^n\int_0^1 f_n(x)\sin(\pi x)\,dx=G(1)+G(0).
```

Ruas kanan bulat karena semua koefisien $G$ setelah asumsi rasional adalah $a^{n-k}b^k$ dan nilai turunannya bulat. Ruas kiri positif karena integran positif di interior, dan kurang dari $\pi a^n/n!$, yang akhirnya kurang dari satu. Kontradiksi membuktikan $\pi^2$ tidak rasional.

**5.** $A_m=m\sin(2\pi/m)/2$. Untuk $m\ge4$, kosinus sudut pusat tidak negatif, sehingga $\cos(2\pi/m)=\sqrt{1-(2A_m/m)^2}$. Identitas setengah sudut memberi

```math
A_{2m}=m\sqrt{\frac{1-\sqrt{1-(2A_m/m)^2}}2}.
```

Selain itu $A_m=A_{2m}\cos(\pi/m)$. Produk berturut-turut dari $m=4$ sampai $m=4\cdot2^{N-1}$ memberikan $A_4/A_{4\cdot2^N}$. Limit luas poligon dalam adalah luas lingkaran $\pi$, dibuktikan dengan batas poligon luar. Jadi produk menuju $2/\pi$.

**6.** Andaikan $e=a/b$. Pilih $n\ge\max(b,2)$. Maka $n!e$ bulat dan $n!\sum_{k=0}^n1/k!$ bulat. Selisihnya $T_n=n!\sum_{k=n+1}^\infty1/k!$ positif, dan

```math
T_n\le\sum_{j=1}^\infty(n+1)^{-j}=1/n\lt 1.
```

Bilangan bulat positif kurang dari satu mustahil.

**7.** Jika konstanta nol, keluarkan faktor pangkat terendah $e^k$ yang bukan nol; $e\gt 0$ sehingga pembagian sah. Kini konstanta $a_0\ne0$. Prima $p\gt d$ menjamin $p$ tidak membagi $d!$. Prima $p\gt |a_0|$ menjamin $p$ tidak membagi $a_0$. Ketakterbatasan prima menjamin pilihan cukup besar untuk keduanya dan untuk galat.

**8.** Definisikan $P_p(x)=x^{p-1}\prod_{j=1}^d(x-j)^p/(p-1)!$. Ekspansi produk memberi koefisien konstan $C_0=(-1)^{dp}(d!)^p$, yang tidak habis dibagi $p$ karena $p\gt d$. Integrasi monomial dengan bobot eksponensial memberi $M=\sum_\ell C_\ell(p-1+\ell)!/(p-1)!$. Semua suku bulat, dan untuk $\ell\ge1$ rasio mengandung faktor $p$. Maka $M\equiv C_0\not\equiv0\pmod p$.

Untuk $M_k$, substitusi $u=x-k$ memberikan pembilang $(u+k)^{p-1}\prod_{j=1}^d(u+k-j)^p$, dengan faktor $u^p$. Semua monomial memiliki pangkat $m\ge p$. Integrasinya memberi rasio $m!/(p-1)!$ yang bulat dan habis dibagi $p$. Maka $M_k$ kelipatan $p$.

**9.** Tetapkan $A=\max_{[0,d]}|\prod_{j=1}^d(x-j)|$, yang tetap saat $p$ bervariasi. Pada interval itu, $x^{p-1}\le d^{p-1}$, besar produk pangkat tidak melebihi $A^p$, dan $e^{-x}\le1$. Karena $e^k\le e^d$ dan panjang interval integral $[0,k]$ tidak melebihi $d$, diperoleh

```math
|E_k|\le e^d(dA)^p/(p-1)!.
```

Batas seragam dalam $k$ ini menuju nol oleh dominasi faktorial.

**10.** Hubungan asumsi $a_0+\sum_{k=1}^d a_ke^k=0$, dikalikan $M$, menggunakan $e^kM=M_k+E_k$, memberi

```math
J+\sum_{k=1}^d a_kE_k=0,\qquad
J=a_0M+\sum_{k=1}^d a_kM_k.
```

Bilangan $J$ bulat dan bukan nol modulo $p$, sehingga $|J|\ge1$. Pilih prima cukup besar agar $\sum|a_k|e^d(dA)^p/(p-1)!\lt 1$. Maka $|J|=|\sum a_kE_k|\lt 1$, kontradiksi. Karena hubungan asumsi adalah polinomial bukan nol dengan derajat sebarang, kesimpulan bahwa $e$ transendental terbukti.

### Kriteria penguasaan

Target minimal $32/40$. Soal 1–4 menguji cara turunan polinomial menjadi bilangan bulat melalui batas integral. Soal 6–10 memeriksa pemilihan prima, translasi, serta kontrol galat yang diperlukan untuk transendensi. Ulangi bukti secara terpisah sebelum mencoba menghafal formulanya.

## Referensi dan audit cakupan

R4 Michael Spivak, *Calculus*, edisi keempat (2008), Bab 16 hlm. 324–329, untuk polinomial pembantu dan irasionalitas $\pi^2$, rekursi luas poligon dan produk Viète; Bab 21 hlm. 442–447 untuk pembuktian transendensi $e$ tipe Hermite–Hilbert dan konteks bilangan aljabar, irasional dan transendental.

Identitas Gamma telah dibangun pada bagian integral tak wajar sebelumnya (R4 Bab 19). Semua contoh dan latihan disusun baru. Estimasi galat diperjelas dengan batas interval tetap, pemakaian prima dan pembatalan turunan. Ketaksamaan Liouville, contoh bilangan transendental melalui pendekatan rasional ekstrem, serta ketakterhitungan himpunan bilangan akan dibahas pada bagian berikutnya.
