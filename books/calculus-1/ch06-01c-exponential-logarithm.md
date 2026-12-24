# Bab 6.1 C — Eksponensial alamiah, logaritma, dan fungsi hiperbolik

## 6.1 C.1 Definisi yang telah kita miliki

Precalculus membangun pangkat real dengan basis positif, eksponensial kontinu dan logaritma sebagai inversnya. Kita telah membuktikan keberadaan bilangan $e$ sebagai batas atas terkecil jumlah parsial faktorial, serta kesetaraan dengan limit barisan majemuk:

```math
e=\sup_{m\ge0}\sum_{k=0}^m\frac1{k!}
=\lim_{n\to\infty}\left(1+\frac1n\right)^n.
```


Sebagai pengingat bukti barisan bulat yang diperlukan, binomial memberi

```math
B_n=2+\sum_{j=2}^n\frac1{j!}\prod_{i=0}^{j-1}\left(1-\frac in\right).
```

Untuk setiap $j$ tetap dengan $j\le n$, seluruh faktor nonnegatif dan tidak berkurang saat $n$ bertambah satu. Selain itu muncul suku positif tambahan pada $B_{n+1}$. Jadi $B_n$ meningkat ketat. Faktor produk paling besar 1, dan $j!\ge2^{j-1}$ untuk $j\ge1$. Maka $B_n\le\sum_{j=0}^n1/j!\lt 3$ melalui jumlah geometri berhingga. Kelengkapan real menjamin limit supremumnya. Identitas dengan supremum jumlah faktorial mengikuti karena untuk setiap indeks akhir tetap $m$, $B_n$ lebih besar atau sama dengan jumlah $m+1$ suku pertamanya yang pada $n\to\infty$ menuju $\sum_{j=0}^m1/j!$. Oleh sebab itu limit $B_n$ merupakan batas atas semua jumlah parsial, sedangkan $B_n\le e$ dari ketaksamaan pertama; kedua batas memaksa limit sama dengan e.

Kita akan menggunakan hasil tersebut dan sifat pangkat real yang telah dibangun, **bukan** mengasumsikan bahwa turunan eksponensial adalah eksponensial. Batas $2\lt e\lt 3$ dan estimasi faktorial telah dibuktikan dalam PC 6.1 C. Nilai sekitar 2,71828 hanya pendekatan.

Spivak memilih konstruksi logaritma dari integral $\int_1^x dt/t$ terlebih dahulu. Karena integral baru disusun dalam CI09–10, kita mengambil jalur klasik dari problem 32 Chapter 18, yang memakai limit majemuk. Sesudah teorema fundamental kalkulus dibuktikan, kita akan menghubungkan kedua konstruksi. Ini menjaga urutan logis.

Kata *exponent* berkaitan dengan Latin *exponere*, menempatkan keluar atau menerangkan. Kata *logarithm* berasal dari unsur Yunani *logos* (rasio/perhitungan) dan *arithmos* (bilangan). Nama tersebut merupakan konteks sejarah; definisinya berasal dari invers pangkat. John Napier mengembangkan logaritma untuk membantu perhitungan perkalian melalui penjumlahan. Logaritma alamiah modern tidak identik dengan normalisasi historis Napier.

## 6.1 C.2 Memperluas limit majemuk dari indeks bulat ke real

Limit barisan $B_n=(1+1/n)^n\to e$ belum langsung membuktikan limit fungsi real $(1+1/t)^t$ saat $t\to+\infty$. Bila $t$ real besar, ambil $n=\lfloor t\rfloor$, sehingga $n\le t\lt n+1$. Semua basis di bawah lebih besar dari 1.

```math
\left(1+\frac1{n+1}\right)^n
\le \left(1+\frac1t\right)^t
\le \left(1+\frac1n\right)^{n+1}.
```

Pembatas kiri sama dengan $B_{n+1}/(1+1/(n+1))$, menuju $e$. Pembatas kanan sama dengan $B_n(1+1/n)$, juga menuju $e$. Teorema apit menyelesaikan limit positif.

Dengan substitusi $h=1/t$, diperoleh limit dari kanan:

```math
\lim_{h\to0^+}(1+h)^{1/h}=e.
```

Untuk arah kiri, tulis $h=-u$ dengan $0\lt u\lt 1$, dan $v=u/(1-u)\gt 0$. Karena $1/(1-u)=1+v$ dan $1/u=1/v+1$,

```math
(1-u)^{-1/u}=(1+v)^{1/v}(1+v).
```

Ketika $u\to0^+$, $v\to0^+$, sehingga produknya menuju $e\cdot1=e$. Jadi

```math
\boxed{\lim_{h\to0}(1+h)^{1/h}=e.}
```

Domain $1+h\gt 0$ terpenuhi untuk semua $h$ cukup dekat nol, tetapi $h=0$ sendiri tidak digunakan. Dengan $h=1/t$, kita juga memperoleh limit $(1+1/t)^t=e$ saat $t\to-\infty$.

### Laju majemuk umum

Untuk konstanta real $a$, jika $a\ne0$, tulis $u=a/n$. Bagi $n$ cukup besar, $1+a/n\gt 0$, dan

```math
\left(1+\frac an\right)^n=\left[(1+u)^{1/u}\right]^a\longrightarrow e^a.
```

Jika $a=0$, hasil selalu 1. Kontinuitas pangkat real sebagai fungsi basis positif membenarkan limit di ruas kanan. Argumen sama berlaku jika $n$ diganti variabel real $t\to+\infty$ atau $t\to-\infty$ dengan basis akhirnya positif.

Contoh: $(1-3/n)^n\to e^{-3}$, meskipun untuk indeks kecil basis dapat negatif atau nol; limit hanya membutuhkan ekor yang sah.

Sumber menyajikan bentuk limit sebagai model pertumbuhan proporsional. Perlu dicatat bahwa $\lim$ bukan “langkah dengan $n=\infty$”. Tidak ada satu operasi pembagian berhingga yang sama dengan pembagian oleh bilangan tak hingga.

## 6.1 C.3 Turunan logaritma tanpa menggunakan turunan eksponensial

Untuk basis $b\gt 0$, $b\ne1$, definisikan $\log_b$ sebagai invers $x\mapsto b^x$. Kita telah memiliki kontinuitas dan hukum $\log_b(uv)=\log_bu+\log_bv$ dari Precalculus, bukan dari turunan.

Definisikan $\ln x=\log_e x$ pada $x\gt 0$. Karena kontinuitas logaritma di $e$ dan teorema majemuk,

```math
\lim_{h\to0}\frac{\ln(1+h)}h
=\lim_{h\to0}\ln\big((1+h)^{1/h}\big)
=\ln e=1.
```

Kita belum menurunkan $\ln$ atau $\exp$ untuk mendapatkan hasil ini. Inilah alasan pembuktiannya tidak melingkar.

Untuk titik tetap $a\gt 0$ dan $h\ne0$ cukup kecil,

```math
\begin{aligned}
\frac{\ln(a+h)-\ln a}h
&=\frac{\ln(1+h/a)}h\\
&=\frac1a\frac{\ln(1+h/a)}{h/a}.
\end{aligned}
```

Substitusi $u=h/a\to0$ memberi

```math
\boxed{(\ln x)'=\frac1x\quad(x\gt 0).}
```

Jika $b\gt 0,\ b\ne1$, perubahan basis $\log_b x=\ln x/\ln b$ menghasilkan

```math
(\log_b x)'=\frac1{x\ln b}.
```

Untuk $b\lt 1$, $\ln b\lt 0$, sehingga turunan basis tersebut negatif. Log basis 1 tidak ada karena fungsi $1^x$ konstan, tidak injektif.

### Mengapa e adalah basis alamiah?

Jika kita memakai basis lain, turunan logaritmanya memiliki faktor $1/\ln b$. Tepat satu basis $b$ menghasilkan turunan $1/x$ untuk semua $x\gt 0$: harus $\ln b=1$; injektivitas $\ln$ memberi $b=e$. Ini arti tidak arbitrernya pilihan basis alamiah.

Pada konstruksi integral Spivak, keunikan $e$ muncul sebagai solusi $\int_1^e dt/t=1$. Kelak kita akan membuktikan bahwa integral tersebut sama dengan $\ln e$ melalui FTC; saat ini tidak menggunakan fakta yang belum dibuktikan.

## 6.1 C.4 Turunan eksponensial dan pangkat real

Fungsi $\exp(x)=e^x$ adalah invers $\ln$. Domain $\ln$ adalah $(0,\infty)$, citranya seluruh real, dan turunannya $1/x\ne0$. Teorema turunan invers yang sudah dibuktikan secara non-sirkular kini berlaku.

```math
\exp'(x)=\frac1{\ln'(\exp(x))}
=\exp(x).
```

Dengan demikian $\exp(0)=1$ dan $\exp'=\exp$ merupakan **kesimpulan** dari konstruksi ini, bukan premisnya. Kita juga memperoleh keunikan basis yang turunannya sama dengan fungsinya: untuk basis $b\gt 0$, $b^x=\exp(x\ln b)$, sehingga

```math
(b^x)'=(\ln b)b^x.
```

Jika ini sama dengan $b^x$ pada satu titik, bagi dengan $b^x\gt 0$ memperoleh $\ln b=1$, jadi $b=e$. Kasus $b=1$ memiliki turunan 0.

Identitas pangkat real dapat dituliskan ulang dengan $\exp$ dan $\ln$:

```math
b^{x+y}=b^xb^y,\qquad
(b^x)^y=b^{xy},\qquad
(ab)^x=a^xb^x\quad(a,b\gt 0).
```

Masing-masing mengikuti hukum tambah eksponensial atau tambah logaritma, yang telah dibangun melalui perpangkatan real. Basis negatif tidak termasuk konstruksi ini; sebagian pangkat rasional basis negatif telah memiliki definisi tersendiri.

Untuk eksponen real tetap $r$, pada basis $x\gt 0$ definisikan $x^r=\exp(r\ln x)$. Aturan rantai memberi

```math
(x^r)'=\exp(r\ln x)\frac r x=rx^{r-1}.
```

Ini melengkapi aturan pangkat real yang belum kita gunakan sebelumnya. Pada titik $x=0$ atau basis negatif, formula tidak otomatis berlaku karena definisi logaritma positif tidak berlaku; gunakan definisi pangkat rasional/ekstensi serta periksa titik khusus.

### Limit akar dan perubahan basis

Dari turunan $\exp$ di nol, kita memiliki

```math
\lim_{u\to0}\frac{e^u-1}{u}=1.
```

Untuk $b\gt 0$, tulis

```math
n(b^{1/n}-1)
=(\ln b)\frac{e^{(\ln b)/n}-1}{(\ln b)/n}.
```

Jika $b\ne1$, hasil menuju $\ln b$; bila $b=1$, ruas kiri nol. Ini adalah limit penting dari akar ke-n, bukan sekadar pernyataan $b^{1/n}\to1$.

Juga $\lim_{x\to+\infty}x\ln(1+c/x)=c$ dengan substitusi $u=c/x$ untuk $c\ne0$; kasus nol langsung.

Untuk perubahan eksponensial bertipe pangkat tak tentu, ubah ke $\exp$. Contoh:

```math
(1+2h)^{3/h}
=\exp\left(6\frac{\ln(1+2h)}{2h}\right)\longrightarrow e^6.
```

Tidak perlu aturan L'Hôpital atau teori deret Taylor untuk contoh ini.

## 6.1 C.5 Grafis, pertumbuhan, dan hubungan logaritma

Pada Precalculus kita menunjukkan $\exp$ meningkat ketat, bernilai positif, mendekati nol saat $x\to-\infty$, dan membesar saat $x\to+\infty$. Sebagai pengingat, $e^n\ge1+n(e-1)\to+\infty$ melalui Bernoulli untuk bilangan bulat $n$, lalu gunakan monotonicitas untuk real. Hubungan $e^{-x}=1/e^x$ memberi sisi negatif. Maka logaritma, sebagai invers, tidak terbatas ke atas ketika argumen menuju $+\infty$, dan tidak terbatas ke bawah ketika argumen menuju $0^+$.

Garis $y=0$ adalah asimtot mendatar $\exp$ di arah negatif; garis $x=0$ adalah asimtot tegak $\ln$ dari kanan. Grafis $\ln$ dan $\exp$ saling cermin terhadap garis $y=x$ pada skala sumbu setara.

Hukum $\ln(ab)=\ln a+\ln b$ juga mempunyai pembuktian menggunakan turunan (sesudah kita membuktikan teorema turunan nol pada interval, di Bab 6.1 D). Tetapkan $b\gt 0$ dan $F(x)=\ln(bx)-\ln x$. Turunannya $b/(bx)-1/x=0$ pada interval positif. Maka $F(x)$ konstan; evaluasi di $x=1$ memberi konstanta $\ln b$. Pembuktian ini independen terhadap hukum log yang sebelumnya diperoleh dari perpangkatan.

Perubahan basis berguna untuk komputasi tangan:
$\log_{10}x=(\ln x)/(\ln10)$, dengan $\ln10\approx2,302585$.
Jangan menggunakan perkiraan 2,302585 sebagai persamaan tepat.

Contoh asal-usul historis: dalam model Napier, jika jarak tersisa dari suatu titik akhir adalah $s(t)\gt 0$ dan berubah menurut $s'=-s$, maka $s(t)=L e^{-t}$ (akan dibuktikan dengan persamaan diferensial). Sebuah ukuran perjalanan lain yang bergerak dengan laju tetap $L$ mempunyai nilai $Lt=L\ln(L/s)$. Rumus ini memiliki tanda dan skala berbeda dari $\ln s$ modern.

Logaritma dapat irasional. Misalnya jika $\log_{10}2=p/q$ rasional dengan bilangan bulat $p,q\gt 0$, maka $10^p=2^q$. Tetapi ruas kiri mengandung faktor prima 5, sedangkan ruas kanan tidak. Ini bertentangan dengan faktorisasi prima unik; jadi $\log_{10}2$ irasional.


### Pengayaan: eksponensial konveks dan logaritma konkaf

Ketaksamaan $e^t\ge1+t$ untuk setiap real $t$ dapat diperoleh dari Bernoulli pada basis $1+t/n\gt 0$ saat $n$ besar. Karena $(1+t/n)^n\ge1+t$ dan ruas kiri menuju $e^t$, hasilnya terbukti. Ketaksamaan ketat untuk $t\ne0$: jika $t\le-1$, jelas $e^t\gt 0\ge1+t$; jika $t\gt -1$ dan $t\ne0$, gunakan $(1+t/(2n))^n\ge1+t/2\gt 0$, lalu kuadratkan dan ambil limit. Hasil $e^t\ge(1+t/2)^2=1+t+t^2/4\gt 1+t$.

Dengan menulis $t=\ln z$ untuk $z\gt 0$, kita memperoleh $\ln z\le z-1$, dengan kesamaan hanya $z=1$.

Misalkan $z_1,\ldots,z_n\gt 0$, bobot $p_i\gt 0$ dan $\sum p_i=1$. Definisikan rata-rata aritmetika berbobot $A=\sum p_i z_i\gt 0$. Menggunakan ketaksamaan log pada masing-masing rasio $z_i/A$,

```math
\sum_i p_i\ln(z_i/A)\le\sum_i p_i(z_i/A-1)=0.
```

Sifat log memberi $\sum_i p_i\ln z_i\le\ln A$. Ambil eksponensial pada kedua sisi untuk memperoleh rata-rata geometri berbobot:

```math
\prod_i z_i^{p_i}\le\sum_i p_i z_i.
```

Kesamaan memerlukan seluruh $z_i=A$, karena semua bobot positif. Jika $p_i=1/n$, kita mendapatkan kembali ketaksamaan AM-GM biasa. Ini juga merupakan bentuk ketaksamaan konkavitas log: log dari rata-rata tidak lebih kecil dari rata-rata log.

Untuk melihat konveksitas eksponensial, ambil bilangan real $t_i$, bobot sama seperti di atas, dan $B=\sum_i p_i t_i$. Ketaksamaan $e^{t_i-B}\ge1+t_i-B$ memberikan

```math
\sum_i p_i e^{t_i}\ge e^B[1+\sum_i p_i(t_i-B)]=e^B.
```

Khusus dua bobot ini adalah ketaksamaan konveksitas. Kata *convex* berasal dari Latin *convexus* (melengkung keluar) dan *concave* dari *concavus* (berongga). Definisi umum dan hubungan dengan turunan diperdalam pada CI07. Versi integral ketaksamaan Jensen memerlukan bahwa fungsi dan logaritmanya terintegralkan dengan tepat; kita tidak mengklaim bukti versi integral dari hasil berhingga ini saja.

## 6.1 C.6 Diferensiasi logaritmik

Bila $F(x)\gt 0$ pada suatu lingkungan titik dan terdiferensialkan, aturan rantai memberikan

```math
(\ln F(x))'=\frac{F'(x)}{F(x)}.
```

Kuosien ini dinamai turunan logaritmik. Mengalikan kembali dengan $F(x)$ memperoleh turunan biasa. Metode ini bermanfaat ketika fungsi positif berbentuk hasil kali, hasil bagi, atau pangkat yang sulit dikembangkan.

Contoh pada $x\gt 0$:

```math
Y(x)=\frac{(x+1)^3\sqrt{x^2+4}}{x^2}.
```

Semua faktor positif. Ambil logaritma:

```math
\ln Y=3\ln(x+1)+\tfrac12\ln(x^2+4)-2\ln x.
```

Turunkan kedua sisi:

```math
\frac{Y'}Y=\frac3{x+1}+\frac{x}{x^2+4}-\frac2x.
```

Maka

```math
Y'=Y\left(\frac3{x+1}+\frac{x}{x^2+4}-\frac2x\right).
```

Domain asli sesungguhnya lebih luas dari $x\gt 0$; untuk mendeskripsikan seluruh domain perlu menilai tanda $Y$ dan menangani titik nol secara terpisah.

### Logaritma nilai mutlak

Untuk $x\ne0$, $\ln|x|$ didefinisikan. Jika $x\gt 0$ turunannya $1/x$; jika $x\lt 0$, tulis $\ln(-x)$, turunkan dengan rantai sehingga $(-1)/(-x)=1/x$.

Lebih umum, jika $f$ terdiferensialkan di $a$ dan $f(a)\ne0$, kontinuitas memastikan tanda $f$ tetap pada lingkungan kecil. Maka

```math
(\ln|f|)'(a)=\frac{f'(a)}{f(a)}.
```

Ini memungkinkan diferensiasi logaritmik pada interval tempat fungsi asal negatif maupun positif, asalkan tidak nol. Jika $f(a)=0$, metode tidak sah di $a$. Fungsi asal masih mungkin terdiferensialkan; periksa langsung atau gunakan aturan biasa.

Contoh: $G(x)=(x-3)^2/(x+1)$ untuk $x\ne-1$. Jika $x\ne3,-1$,

```math
\ln|G|=2\ln|x-3|-\ln|x+1|,
\qquad G'=G\left(\frac2{x-3}-\frac1{x+1}\right).
```

Di $x=3$, logaritma gagal tetapi fungsi asal terdiferensialkan. Aturan hasil bagi memberi $G'(3)=0$. Setelah menyederhanakan, rumus turunan biasa menjadi $(x-3)(x+5)/(x+1)^2$ pada seluruh domain asli $x\ne-1$.

### Pangkat dengan basis dan eksponen berubah

Misal $u(x)\gt 0$ dan $v(x)$ terdiferensialkan. Definisikan $Y=u^v=\exp(v\ln u)$. Turunkan bagian dalam dengan aturan hasil kali, lalu luar dengan aturan eksponensial:

```math
Y'=u^v\left(v'\ln u+v\frac{u'}u\right).
```

Rumus ini mencakup basis tetap maupun eksponen tetap sebagai kasus khusus. Untuk basis negatif berubah, logaritma real tidak tersedia; tidak ada perluasan buta rumus ini.

Contoh $Y=x^x$, $x\gt 0$:

```math
\ln Y=x\ln x,\qquad Y'=x^x(\ln x+1).
```

Fungsi asli punya kandidat minimum di $x=e^{-1}$, karena tanda $\ln x+1$ berubah dari negatif ke positif; pembuktian umum hubungan tanda turunan dan monotonitas akan disusun dalam CI07. Di sini hasil tanda merupakan persiapan grafik.

Contoh lain $Z=(2+x^2)^{\sin x}$ pada seluruh real:

```math
Z'=Z\left[\cos x\ln(2+x^2)+\frac{2x\sin x}{2+x^2}\right].
```

Jika $Z=(\sin x)^{\cos x}$, domain real menurut konstruksi log ialah $\sin x\gt 0$. Pengecualian tidak hilang hanya karena pada beberapa titik eksponen kebetulan bilangan bulat.

### Komposisi log dan eksponensial bertingkat

Untuk $F(x)=e^{e^{x^2}}$, turunkan lapisan luar, tengah, dan dalam:

```math
F'(x)=e^{e^{x^2}}\,e^{x^2}\,2x.
```

Untuk $G(x)=\ln(1+\ln(1+e^x))$, semua argumen log positif. Hasil

```math
G'(x)=\frac{e^x}{(1+e^x)[1+\ln(1+e^x)]}.
```

Untuk $(\ln x)^{\ln x}$, domain konstruksi tersebut $x\gt 1$ sebab basis $\ln x$ harus positif. Ambil logaritma sekali lagi: $\ln Y=\ln x\,\ln(\ln x)$. Turunannya $Y'=\frac Yx[\ln(\ln x)+1]$.

Contoh $\ln(\cos x)$ hanya berlaku ketika $\cos x\gt 0$. Turunannya $-\tan x$ di domain itu. Fungsi $\ln|\cos x|$ memiliki turunan yang sama pada domain lebih luas yaitu $\cos x\ne0$. Domain kedua fungsi berbeda walaupun rumus turunannya sama pada bagian yang bersesuaian.

## 6.1 C.7 Fungsi hiperbolik

Istilah *hyperbola* berakar pada Yunani *hyperbolē*, melampaui. Fungsi hiperbolik diberi nama karena $\cosh^2x-\sinh^2x=1$, yaitu hubungan titik-titik pada hiperbola satuan $X^2-Y^2=1$, bukan lingkaran $X^2+Y^2=1$.

Definisi:

```math
\sinh x=\frac{e^x-e^{-x}}2,\qquad
\cosh x=\frac{e^x+e^{-x}}2,
\qquad\tanh x=\frac{\sinh x}{\cosh x}.
```

Semua terdefinisi pada seluruh real, karena $\cosh x\gt 0$. Faktanya $\cosh x\ge1$ dengan kesamaan hanya ketika $x=0$, dari $u+1/u\ge2$ untuk $u\gt 0$.

Hitung identitas utama dengan mengembangkan kuadrat:

```math
\cosh^2x-\sinh^2x
=\frac{(e^x+e^{-x})^2-(e^x-e^{-x})^2}4=1.
```

Membagi dengan $\cosh^2x$ menghasilkan $1-\tanh^2x=1/\cosh^2x$. Sudut hiperbolik ini bukan sudut lingkaran biasa. Interpretasi luas hiperbolik $x/2$ seperti gambar sumber memerlukan integral; kita tunda sampai pembahasan integral yang sah.

Hukum tambah mengikuti $e^{x+y}=e^xe^y$:

```math
\begin{aligned}
\sinh(x+y)&=\sinh x\cosh y+\cosh x\sinh y,\\
\cosh(x+y)&=\cosh x\cosh y+\sinh x\sinh y .
\end{aligned}
```

Untuk memeriksa tanda kedua, kalikan masing-masing bentuk eksponensial: suku silang $e^{x-y}$ dan $e^{y-x}$ terhapus saat dua hasil kali dijumlahkan. Yang tersisa adalah $(e^{x+y}+e^{-(x+y)})/2$.

Dengan turunan $e^x$ dan $e^{-x}$:

```math
(\sinh x)'=\cosh x,\quad
(\cosh x)'=\sinh x,\quad
(\tanh x)'=\frac1{\cosh^2x}.
```

Turunan tangen hiperbolik diperoleh dari hasil bagi: pembilang turunan adalah $\cosh^2 x-\sinh^2x=1$, penyebut $\cosh^2x$.

Jika kita mendefinisikan $\operatorname{sech}x=1/\cosh x$, $\operatorname{csch}x=1/\sinh x$, $\operatorname{coth}x=\cosh x/\sinh x$, aturan resiprokal dan hasil bagi memberi

```math
\begin{aligned}
(\operatorname{sech}x)'&=-\operatorname{sech}x\tanh x,\\
(\operatorname{csch}x)'&=-\operatorname{csch}x\operatorname{coth}x,\\
(\operatorname{coth}x)'&=-\operatorname{csch}^2x .
\end{aligned}
```

Dua fungsi terakhir memiliki domain $x\ne0$. $\operatorname{sech}$ terdefinisi pada seluruh real.

### Monoton dan invers hiperbolik

$\sinh$ meningkat ketat dari $-\infty$ ke $+\infty$: jika $x\lt y$, maka $e^x\lt e^y$ dan $-e^{-x}\lt -e^{-y}$, sehingga jumlah meningkat. $\tanh x=(e^{2x}-1)/(e^{2x}+1)$ juga meningkat ketat, karena transformasi $(u-1)/(u+1)$ meningkat untuk $u\gt 0$ melalui perbandingan silang; citranya $(-1,1)$. Untuk $\cosh$, simetri genap membuatnya tidak injektif pada seluruh real. Restriksi ke $[0,\infty)$ meningkat ketat: untuk $1\le u\lt v$, $(v+1/v)-(u+1/u)=(v-u)(1-1/(uv))\gt 0$; gunakan $u=e^x$.

Invers hiperbolik menggunakan nama $\operatorname{arsinh}$, $\operatorname{arcosh}$, $\operatorname{artanh}$ (juga ditulis $\sinh^{-1}$ dll., dengan arti fungsi invers bukan resiprokal). Domain masing-masing ialah $\mathbb R$, $[1,\infty)$, dan $(-1,1)$.

Untuk menyelesaikan $x=\sinh y$, ambil $u=e^y\gt 0$. Persamaan menjadi $u^2-2xu-1=0$. Dari dua akar, hanya $u=x+\sqrt{x^2+1}$ positif. Maka

```math
\operatorname{arsinh}x=\ln(x+\sqrt{x^2+1}).
```

Untuk $x=\cosh y$ dengan $y\ge0$, $u=e^y\ge1$, dan $u^2-2xu+1=0$. Pilih $u=x+\sqrt{x^2-1}$ (di $x=1$ kedua akar sama). Maka

```math
\operatorname{arcosh}x=\ln(x+\sqrt{x^2-1})\quad(x\ge1).
```

Untuk $x=\tanh y$, tulis $x=(e^{2y}-1)/(e^{2y}+1)$. Selesaikan $e^{2y}=(1+x)/(1-x)\gt 0$ pada $|x|\lt 1$. Jadi

```math
\operatorname{artanh}x=\frac12\ln\frac{1+x}{1-x}.
```

Dengan teorema turunan invers dan identitas hiperbolik, $\cosh(\operatorname{arsinh}x)=\sqrt{1+x^2}$ karena cosh positif; $\sinh(\operatorname{arcosh}x)=\sqrt{x^2-1}$ karena argumen arcosh nonnegatif. Maka

```math
\begin{aligned}
(\operatorname{arsinh}x)'&=\frac1{\sqrt{1+x^2}}\quad(x\in\mathbb R),\\
(\operatorname{arcosh}x)'&=\frac1{\sqrt{x^2-1}}\quad(x\gt 1),\\
(\operatorname{artanh}x)'&=\frac1{1-x^2}\quad(|x|\lt 1).
\end{aligned}
```

Mengapa arcosh tidak mempunyai turunan kanan berhingga di 1? Karena cosh'(0)=sinh 0=0. Untuk $h\gt 0$, ambil $k=\operatorname{arcosh}(1+h)\gt 0$ sehingga $k\to0^+$. Kuosien invers ialah $k/(\cosh k-1)$, kebalikan dari $(\cosh k-\cosh0)/k\to0^+$, jadi menuju $+\infty$.

Dekomposisi aljabar $\frac1{1-x^2}=\frac12(\frac1{1-x}+\frac1{1+x})$ dapat dipakai untuk memeriksa turunan artanh secara langsung dari formula log. Antiturunan dan integral tentu yang memanfaatkan ketiga invers di atas ditunda sampai CI10.

## 6.1 C.8 Latihan bertingkat

Gunakan basis positif dalam pangkat real berubah. Jelaskan domain dan periksa titik yang dikeluarkan metode logaritmik. Tidak perlu menggunakan aturan L'Hôpital.
1. $\lim_{n\to\infty}(1+4/n)^n$.
2. $\lim_{n\to\infty}(1-2/n)^n$.
3. $\lim_{t\to-\infty}(1+5/t)^t$.
4. $\lim_{h\to0}(1-3h)^{2/h}$.
5. $\lim_{h\to0}\ln(1+7h)/h$.
6. $\lim_{n\to\infty}n(5^{1/n}-1)$.
7. $\lim_{n\to\infty}n((1/4)^{1/n}-1)$.
8. Jelaskan mengapa definisi e dari barisan saja belum cukup untuk limit real t.
9. Buktikan $(\ln x)'=1/x$ tanpa memakai turunan exp.
10. Turunkan $\log_3 x$ dan $\log_{1/2}x$.
11. Turunkan $e^{5x-2}$.
12. Turunkan $7^{x^2}$.
13. Turunkan $x^{\sqrt2}$ pada domain yang dibenarkan konstruksi real.
14. Turunkan $\ln(3-x^2)$.
15. Turunkan $\ln|3-x^2|$.
16. Turunkan $\ln(\sin(2x))$.
17. Turunkan $e^{\sqrt{1+x^2}}$.
18. Turunkan $\ln(2+\ln(1+e^{3x}))$.
19. Cari turunan $Y=(x+2)^4/(x^3)$ untuk x&gt;0 dengan logaritmik.
20. Cari turunan $Y=(x-1)^3/(x+2)$ pada domain asli.
21. Turunkan $Y=(1+x^2)^{3x}$.
22. Turunkan $x^{\sin x}$ pada x&gt;0.
23. Turunkan $(\cos x)^{\tan x}$ dengan syarat domain.
24. Turunkan $(\ln x)^3$ dan bedakan dari $(\ln x)^{\ln x}$.
25. Turunkan $\exp(\exp(2x))$.
26. Jika $\ln Y=2x-\ln(1+x^2)$, tentukan Y' untuk Y&gt;0.
27. Buktikan $\cosh x\ge1$ dengan aljabar.
28. Buktikan $\cosh^2x-\sinh^2x=1$ dari definisi.
29. Turunkan $\sinh(4x^2)$.
30. Turunkan $\ln(\cosh x)$.
31. Turunkan $\tanh(2x+1)$.
32. Turunkan $\operatorname{arsinh}(x^2)$ dan catat domain.
33. Turunkan $\operatorname{arcosh}(2x)$, dan tinjau ujung domain.
34. Turunkan $\operatorname{artanh}(3x)$ beserta domain.
35. Selesaikan $\sinh y=3$ untuk y real.
36. Selesaikan $\cosh y=5/3$ untuk y≥0.
37. Selesaikan $\tanh y=-1/2$.
38. Jelaskan mengapa $\log_{10}3$ irasional.

## 6.1 C.9. Solusi latihan

1. $e^4$ melalui limit majemuk dengan a=4.
2. $e^{-2}$; basis positif bagi n&gt;2.
3. $e^5$; substitusi u=5/t menuju nol dari kiri.
4. Tulis $\exp[-6\ln(1-3h)/(-3h)]\to e^{-6}$.
5. 7 dari limit log alamiah dan skala.
6. $\ln5$, dari turunan exp di nol.
7. $\ln(1/4)=-\ln4$.
8. Barisan bulat bukan semua t real. Apit dengan $n=\lfloor t\rfloor$: $B_{n+1}/(1+1/(n+1))\le(1+1/t)^t\le B_n(1+1/n)$, keduanya menuju e.
9. Limit $\ln(1+h)/h=\ln((1+h)^{1/h})\to1$, lalu kuosien di a&gt;0 ialah $a^{-1}\ln(1+h/a)/(h/a)$.
10. $1/(x\ln3)$ dan $1/(x\ln(1/2))$, x&gt;0.
11. $5e^{5x-2}$.
12. $2x(\ln7)7^{x^2}$.
13. $\sqrt2 x^{\sqrt2-1}$ pada x&gt;0.
14. $-2x/(3-x^2)$ untuk $|x|\lt \sqrt3$.
15. $-2x/(3-x^2)$ untuk $x\ne\pm\sqrt3$.
16. $2\cot(2x)$ hanya saat sin(2x)&gt;0.
17. $xe^{\sqrt{1+x^2}}/\sqrt{1+x^2}$, semua real.
18. $3e^{3x}/[(1+e^{3x})(2+\ln(1+e^{3x}))]$, semua real.
19. $Y'=Y[4/(x+2)-3/x]$.
20. Untuk x≠1,−2 gunakan $Y[3/(x-1)-1/(x+2)]$, menyederhana ke $(x-1)^2(2x+7)/(x+2)^2$. Di x=1 aturan hasil bagi memberi 0; domain lengkap x≠−2.
21. $Y'=Y[3\ln(1+x^2)+6x^2/(1+x^2)]$.
22. $x^{\sin x}(\cos x\ln x+\sin x/x)$.
23. Saat cos x&gt;0, turunan $Y[\sec^2x\ln(\cos x)-\tan^2x]$.
24. Pertama $3(\ln x)^2/x$ pada x&gt;0; kedua $Y[\ln(\ln x)+1]/x$ pada x&gt;1.
25. $2e^{2x}e^{e^{2x}}$.
26. $Y'=Y(2-2x/(1+x^2))$, dengan $Y=e^{2x}/(1+x^2)$.
27. Tulis u=e^x&gt;0. $(u-1)^2\ge0$ memberi $u+1/u\ge2$; kesamaan u=1, x=0.
28. Kurangi kuadrat: $(e^x+e^{-x})^2-(e^x-e^{-x})^2=4e^xe^{-x}=4$; bagi 4.
29. $8x\cosh(4x^2)$.
30. $\sinh x/\cosh x=\tanh x$, semua real.
31. $2/\cosh^2(2x+1)$.
32. $2x/\sqrt{1+x^4}$ pada semua real.
33. $2/\sqrt{4x^2-1}$ untuk x&gt;1/2. Domain asli x≥1/2, turunan kanan di 1/2 tidak berhingga.
34. $3/(1-9x^2)$ untuk $|x|\lt 1/3$.
35. $e^y=3+\sqrt{10}$, jadi $y=\ln(3+\sqrt{10})$.
36. $e^y=5/3+4/3=3$ sehingga y=ln3; cabang negatif juga −ln3 bila tanpa restriksi.
37. $e^{2y}=(1/2)/(3/2)=1/3$ sehingga $y=-\frac12\ln3$.
38. Jika $p/q$ rasional positif, $10^p=3^q$ bertentangan dengan faktorisasi prima.

## 6.1 C.10. Evaluasi penguasaan

1. Hitung $\lim_{h\to0}(1+5h)^{-2/h}$ dan jelaskan basis.
2. Dari limit majemuk dan teori invers, buktikan turunan exp di a tanpa mengasumsikan exp'=exp.
3. Hitung turunan $H(x)=\ln|x^2-9|$.
4. Hitung turunan $(x^2+3)^{x^2}$ dan tentukan domain.
5. Hitung turunan $\ln(1+e^{x^3})$.
6. Jika $F=(x-2)^2(x+1)$, gunakan logaritmik lalu tentukan F'(2), dengan mengingat domain metode.
7. Buktikan turunan tanh dari definisi eksponensial.
8. Selesaikan tanh y = 2/3 dan hitung turunan artanh di 2/3.

## 6.1 C.11. Kunci evaluasi

1. Basis positif saat h dekat 0. Log ekspresi $-2\ln(1+5h)/h\to-10$, hasil $e^{-10}$.
2. Log kontinuitas memberi $\ln(1+h)/h\to\ln e=1$. Kuosien log di b&gt;0 memberi ln'(b)=1/b. Invers exp pada ln'(exp(a))≠0 memberi exp'(a)=1/[1/exp(a)]=exp(a).
3. $2x/(x^2-9)$ pada x≠±3.
4. $Y'=Y[2x\ln(x^2+3)+2x^3/(x^2+3)]$; basis positif semua real.
5. $3x^2e^{x^3}/(1+e^{x^3})$.
6. Untuk x≠2,−1, F'=F[2/(x-2)+1/(x+1)]=$3x(x-2)$. Aturan produk memberi F'(2)=0 dan F'(-1)=9; fungsi polinom domain seluruh real.
7. Sinh'=cosh, cosh'=sinh, hasil bagi $(\cosh^2-\sinh^2)/\cosh^2=1/\cosh^2$.
8. $y=\frac12\ln5$. Turunan $1/(1-4/9)=9/5$.

Kerjakan kembali soal yang gagal beserta alasan syarat dan domain sebelum melanjutkan; target pribadi minimal 7 dari 8 evaluasi benar. Evaluasi lengkap CI06 akan disusun terpisah.

## 6.1 C.12 Kredit dan batas materi

- R4 Michael Spivak, *Calculus* edisi keempat (2008), Ch18 pp. 339–362 (dibaca langsung): pp.339–351 konstruksi exp/log, dan problem 1–20, 32–39,49 pp.351–362 sesuai topik. Jalur integral, masalah integral, L'Hôpital, Jensen/konveksitas serta deret Taylor belum digunakan sebagai dasar; ditempatkan di tahap terkait. Pembuktian jalur klasik dari problem 32 disusun ulang dari hasil PC6.1 C.
- R3 Silvanus P. Thompson, revisi Martin Gardner, *Calculus Made Easy* (1998), Ch XIV pp.150–174, Ch XV pp.175–183 (dibaca langsung). Notasi majemuk, turunan log, pangkat berubah, dan identitas hiperbolik ditulis dengan kontrol domain dan limit; contoh/latihan baru.
- R7 Courant–Robbins, revisi Stewart, *What Is Mathematics?* edisi kedua (1996), VIII §6 pp.443–452, berdasarkan audit halaman lengkap OCR tim penulis: log dan exp, hukum log, e, limit majemuk, turunan, logaritmik, hiperbolik. Jalur integral dan deret log ditunda hingga teorema fundamental dan Calc II. Rumus, narasi dan soal disusun secara orisinal.
