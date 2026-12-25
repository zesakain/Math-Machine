# Bab 6.1 C — Integral khusus: Frullani, Wallis dan perubahan parameter

Sebuah integral tak wajar bukan integral biasa dengan simbol tak hingga yang ditambahkan.

Nilainya didefinisikan oleh limit integral pada interval berhingga. Oleh karena itu, setiap penggantian variabel, integrasi parsial, atau perubahan parameter harus menghormati limit tersebut.

## 9. Integral Frullani

### Mengapa selisih dua fungsi dapat lebih mudah diintegralkan?

Perhatikan

```math
I=\int_0^\infty\frac{e^{-2x}-e^{-7x}}x\,dx.
```

Masing-masing suku memiliki singularitas di nol. Misalnya $e^{-2x}/x$ berperilaku seperti $1/x$ saat $x\to0^+$.

Namun selisih pembilang mendekati nol. Dari turunan eksponensial, kita mengetahui bahwa

```math
\lim_{x\to0^+}\frac{e^{-2x}-e^{-7x}}x=5.
```

Ini memberi harapan bahwa integral gabungan konvergen. Kita belum boleh menyimpulkan bahwa hasilnya adalah selisih dari dua integral tak wajar yang masing-masing divergen.

Integral semacam ini disebut integral Frullani, menurut matematikawan Giuliano Frullani. Nama tersebut merupakan eponim, yaitu nama yang berasal dari seseorang.

### Teorema dan hipotesis

Misalkan $f(x)/x$ dapat diintegralkan pada setiap interval $[c,d]$ dengan $0\lt c\lt d\lt \infty$. Andaikan limit berhingga

```math
\lim_{x\to0^+}f(x)=A,\qquad
\lim_{x\to\infty}f(x)=B
```

ada. Untuk setiap $a,b\gt 0$ berlaku

```math
\boxed{
\int_0^\infty\frac{f(ax)-f(bx)}x\,dx
=(A-B)\ln\frac ba.
}
```

Kita akan membuktikan bukan sekadar identitas formal, melainkan konvergensi di kedua ujung secara terpisah.

### Bukti melalui batas potong berhingga

Ambil $0\lt \varepsilon\lt R$. Pada interval tersebut kedua integral biasa terdefinisi. Gunakan $u=ax$ pada suku pertama dan $u=bx$ pada suku kedua.

```math
\begin{aligned}
I_{\varepsilon,R}
&=\int_{a\varepsilon}^{aR}\frac{f(u)}u\,du
-\int_{b\varepsilon}^{bR}\frac{f(u)}u\,du\\
&=\int_{a\varepsilon}^{b\varepsilon}\frac{f(u)}u\,du
-\int_{aR}^{bR}\frac{f(u)}u\,du.
\end{aligned}
```

Persamaan terakhir mengikuti aditivitas integral berorientasi; benar sekalipun $b\lt a$.

Pada awalnya, anggap $b\gt a$. Ubah suku pertama menjadi nilai konstan dan galat:

```math
\int_{a\varepsilon}^{b\varepsilon}\frac{f(u)}u\,du
=A\ln\frac ba+
\int_{a\varepsilon}^{b\varepsilon}\frac{f(u)-A}u\,du.
```

Untuk setiap $\eta\gt 0$ terdapat $\delta\gt 0$ sehingga $\lvert f(u)-A\rvert\lt \eta$ ketika $0\lt u\lt \delta$. Jika $b\varepsilon\lt \delta$, maka besar galat tidak melampaui

```math
\eta\int_{a\varepsilon}^{b\varepsilon}\frac{du}u
=\eta\ln\frac ba.
```

Karena $\eta$ dapat dibuat sekecil apa pun, limit suku awal adalah $A\ln(b/a)$.

Pada suku akhir, gunakan limit $f(u)\to B$ dan ambil $aR$ lebih besar daripada batas yang diperlukan. Galatnya juga dibatasi oleh $\eta\ln(b/a)$. Limit suku akhir adalah $B\ln(b/a)$.

Untuk memastikan kedua ujung konvergen terpisah, tetapkan salah satu batas potong pada $1$, dan biarkan batas lain menuju ujung masing-masing. Perhitungan yang sama menunjukkan limit keduanya ada.

Jika $a=b$, integran nol. Jika $b\lt a$, tukarkan kedua parameter; tanda integral dan tanda logaritma berbalik. Selesai.

### Contoh nontrivial

Ambil $f(u)=e^{-u^2}$. Limit awalnya $1$ dan limit akhirnya $0$. Meskipun fungsi $e^{-u^2}$ tidak mempunyai primitif elementer, teorema memberi

```math
\int_0^\infty\frac{e^{-4x^2}-e^{-25x^2}}x\,dx=\ln\frac52.
```

Perhatikan parameter skala: $a=2$ dan $b=5$, bukan $4$ dan $25$.

Contoh kedua, $f(u)=u/(1+u)$. Limit awal $0$, limit akhir $1$. Maka

```math
\int_0^\infty\left(\frac3{1+3x}-\frac8{1+8x}\right)\,dx
=-\ln\frac83.
```

Kita dapat memverifikasi secara elementer pada potongan hingga:

```math
\left[\ln(1+3x)-\ln(1+8x)\right]_0^R
\longrightarrow\ln(3/8).
```

### Varian tanpa limit di tak hingga

Ada varian penting. Pertahankan limit berhingga $f(0^+)=A$ dan integrabilitas lokal. Ganti syarat $f(\infty)=B$ dengan syarat bahwa $\int_c^\infty f(u)/u\,du$ konvergen untuk suatu $c\gt 0$.

Berdasarkan integrabilitas lokal, konvergensi ini berlaku juga untuk semua $c\gt 0$. Kriteria Cauchy untuk integral tak wajar memberi

```math
\lim_{R\to\infty}\int_{aR}^{bR}\frac{f(u)}u\,du=0.
```

Maka integral Frullani tersebut bernilai $A\ln(b/a)$.

Sebagai contoh, $f(u)=\cos u$ tidak mempunyai limit di tak hingga. Tetapi $\int_c^\infty \cos u/u\,du$ konvergen: integrasi parsial menggunakan primitif $\sin u$ menghasilkan suku batas yang menuju nol dan integral dengan penyebut $u^2$ yang konvergen absolut. Akibatnya

```math
\int_0^\infty\frac{\cos(2x)-\cos(9x)}x\,dx=\ln\frac92.
```

Jangan menerapkan teorema bila salah satu paket syarat belum terpenuhi. Ambil $f(u)=u$. Untuk $a\ne b$, integran Frullani menjadi konstanta $a-b$ dan divergen di tak hingga.

Tidak semua hasil Frullani harus konvergen absolut. Teorema di atas menjamin konvergensi biasa, bukan jaminan integral nilai mutlak.

## 10. Integrasi pangkat sinus dan produk Wallis

### Integral yang menghasilkan perkalian rasional

Definisikan, untuk bilangan bulat $m\ge0$,

```math
J_m=\int_0^{\pi/2}\sin^m x\,dx.
```

Dua nilai awal mudah dihitung:

```math
J_0=\frac\pi2,\qquad J_1=1.
```

Untuk $m\ge2$, ambil $u=\sin^{m-1}x$, $dv=\sin x\,dx$. Maka $du=(m-1)\sin^{m-2}x\cos x\,dx$ dan $v=-\cos x$.

Suku batas nol pada kedua ujung. Karena $\cos^2x=1-\sin^2x$,

```math
J_m=(m-1)(J_{m-2}-J_m).
```

Pindahkan suku terakhir:

```math
\boxed{J_m=\frac{m-1}{m}J_{m-2}.}
```

Persamaan yang mengaitkan suku indeks sekarang dengan indeks sebelumnya disebut *relasi rekurensi*. Kata rekurensi berasal dari Latin *recurrere*, kembali atau berulang.

Untuk indeks genap dan ganjil diperoleh

```math
\begin{aligned}
J_{2n}&=\frac{1\cdot3\cdots(2n-1)}{2\cdot4\cdots2n}\frac\pi2,\\
J_{2n+1}&=\frac{2\cdot4\cdots2n}{3\cdot5\cdots(2n+1)}.
\end{aligned}
```

Perkalian kosong untuk $n=0$ diartikan sebagai $1$.

### Mengapa perbandingan mendekati satu?

Karena $0\le\sin x\le1$ pada interval integrasi, menambah pangkat tidak dapat memperbesar integran.

```math
0\lt J_{2n+1}\le J_{2n}\le J_{2n-1}.
```

Rekurensi memberi $J_{2n-1}=(2n+1)J_{2n+1}/(2n)$, untuk $n\ge1$. Jadi

```math
1\le\frac{J_{2n}}{J_{2n+1}}\le1+\frac1{2n}.
```

Kedua batas menuju $1$. Teorema apit membuktikan rasio integral menuju $1$.

### Dari rasio ke produk Wallis

Definisikan produk berhingga

```math
W_n=\prod_{k=1}^{n}\frac{(2k)^2}{(2k-1)(2k+1)}.
```

Dari rumus integral genap dan ganjil,

```math
\frac{J_{2n}}{J_{2n+1}}=\frac{\pi}{2W_n}.
```

Dengan demikian

```math
W_n\le\frac\pi2\le\left(1+\frac1{2n}\right)W_n.
```

Produk Wallis (dinamai untuk John Wallis) adalah limit berikut:

```math
\boxed{
\frac\pi2=\lim_{n\to\infty}W_n
=\prod_{k=1}^\infty\frac{(2k)^2}{(2k-1)(2k+1)}.
}
```

Simbol produk tak hingga di sini didefinisikan sebagai limit produk berhingga. Tidak ada operasi mengalikan bilangan yang tak terbatas secara seketika.

Kita juga memiliki galat eksplisit:

```math
0\le\frac\pi2-W_n
\le\frac{W_n}{2n}\le\frac{\pi}{4n}.
```

Batas ini dapat digunakan tanpa mengetahui nilai integral secara numerik. Sebagai contoh, $W_2=64/45$ memberi

```math
\frac{128}{45}\le\pi\le\frac{32}{9}.
```

Batas ini belum sempit, tetapi sudah sahih. Kita dapat memperbesar $n$ untuk memperbaikinya. Faktor baru $4k^2/(4k^2-1)\gt 1$, sehingga $W_n$ meningkat.

### Normalisasi faktorial

Tuliskan

```math
A_n=\frac{2\cdot4\cdots2n}{1\cdot3\cdots(2n-1)}
=\frac{4^n(n!)^2}{(2n)!}.
```

Pembilang barisan genap adalah $2^n n!$, sedangkan perkalian ganjil adalah $(2n)!/(2^n n!)$. Inilah asal bentuk faktorial tersebut.

Dari produk Wallis,

```math
W_n=\frac{A_n^2}{2n+1}.
```

Maka, dengan mengambil akar positif setelah limit,

```math
\lim_{n\to\infty}\frac{A_n}{\sqrt n}=\sqrt\pi.
```

Hasil ekuivalen untuk koefisien binomial pusat ialah

```math
\lim_{n\to\infty}\frac{\sqrt n}{4^n}\binom{2n}{n}
=\frac1{\sqrt\pi}.
```

Ini merupakan bahan penting untuk normalisasi rumus asimtotik faktorial. Kita belum membuktikan rumus Stirling penuh.

### Dua keluarga integral terkait

Substitusi $x=\sin\theta$ pada interval $[0,1]$ memberi

```math
\int_0^1(1-x^2)^n\,dx
=\int_0^{\pi/2}\cos^{2n+1}\theta\,d\theta
=J_{2n+1}.
```

Kesamaan terakhir berasal dari refleksi $\theta\mapsto\pi/2-\theta$.

Substitusi $x=\tan\theta$ pada batas hingga, lalu mengambil limit, memberi untuk $n\ge1$

```math
\int_0^\infty\frac{dx}{(1+x^2)^n}
=\int_0^{\pi/2}\cos^{2n-2}\theta\,d\theta
=J_{2n-2}.
```

Kedua hubungan menghubungkan integral polinomial, integral tak wajar rasional, dan produk Wallis. Integrasi Gaussian akan dibuktikan melalui integral ganda pada bab selanjutnya; tidak diperlukan untuk membuktikan Wallis.

## 11. Integrasi parsial tak wajar, substitusi dan perubahan parameter

### Integrasi parsial harus dilakukan sebelum limit

Misalkan $u$ dan $v$ terdiferensialkan kontinu pada setiap potongan $[a,R]$, dengan $a$ tetap dan $R$ berhingga. Identitas yang benar adalah

```math
\int_a^R uv'\,dx=u(R)v(R)-u(a)v(a)-\int_a^R u'v\,dx.
```

Jika limit suku batas dan integral terakhir berhingga, integral kiri juga konvergen dan kita boleh mengambil limit.

Sebaliknya, bila dua suku kanan divergen dengan arah yang sama, pengurangan keduanya tidak dapat langsung ditafsirkan sebagai bilangan.

Contoh:

```math
\begin{aligned}
\int_1^R\frac{\ln x}{x^2}\,dx
&=-\frac{\ln R}R+\int_1^R\frac{dx}{x^2}\\
&=-\frac{\ln R}R+1-\frac1R.
\end{aligned}
```

Ketika $R\to\infty$, suku $\ln R/R$ menuju nol, misalnya dengan aturan L'Hôpital. Integral bernilai $1$.

Untuk singularitas nol, prosedurnya sama dengan batas bawah $\varepsilon\gt 0$. Sebagai contoh,

```math
\int_0^1\ln x\,dx
=\lim_{\varepsilon\to0^+}[x\ln x-x]_\varepsilon^1=-1.
```

Di sini $\varepsilon\ln\varepsilon\to0$. Fungsi log tidak terdefinisi di nol; limit suku bataslah yang ada.

### Integral osilatif dan konvergensi bersyarat

Pertimbangkan

```math
D=\int_0^\infty\frac{\sin x}{x}\,dx.
```

Dekat nol, integran mempunyai limit $1$, sehingga bagian awal konvergen. Di tak hingga integrasi parsial memberi

```math
\int_1^R\frac{\sin x}x\,dx
=-\frac{\cos R}R+\cos1
-\int_1^R\frac{\cos x}{x^2}\,dx.
```

Suku batas menuju nol. Integral terakhir konvergen absolut karena $\lvert \cos x\rvert/x^2\le1/x^2$. Maka $D$ konvergen.

Namun integral nilai mutlak divergen. Untuk setiap bilangan bulat $k\ge1$, pada interval $[k\pi+\pi/6,k\pi+5\pi/6]$ berlaku $\lvert\sin x\rvert\ge1/2$. Karena $x\le(k+1)\pi$, luas pada interval itu paling sedikit

```math
\frac{2\pi/3}{2(k+1)\pi}=\frac1{3(k+1)}.
```

Jumlah batas bawah divergen seperti deret harmonik. Jadi $D$ konvergen bersyarat.

### Menghitung nilai melalui peredaman

Untuk $t\gt 0$, definisikan

```math
F(t)=\int_0^\infty e^{-tx}\frac{\sin x}{x}\,dx.
```

Faktor eksponensial menjamin konvergensi absolut di tak hingga. Kita ingin menentukan turunan terhadap $t$, tetapi pertukaran limit dan integral perlu dibuktikan.

Tetapkan $t_0\gt 0$. Untuk $\lvert h\rvert\lt t_0/2$, teorema nilai rata-rata memberi

```math
\left\lvert
\frac{e^{-(t_0+h)x}-e^{-t_0x}}h\frac{\sin x}{x}
\right\rvert\le e^{-t_0x/2}.
```

Batas tersebut mempunyai integral hingga. Pada setiap interval $[0,R]$ hasil bagi beda konvergen seragam ke $-e^{-t_0x}\sin x$ (turunan parameter kontinu pada persegi panjang kompak). Ekor dari $R$ ke tak hingga dibatasi oleh integral eksponensial yang dapat dibuat sekecil apa pun, seragam dalam $h$.

Inilah alasan kita dapat menukar limit dan integral tanpa mengandalkan kalkulus formal:

```math
F'(t)=-\int_0^\infty e^{-tx}\sin x\,dx
=-\frac1{1+t^2}.
```

Nilai integral eksponensial-sinus mengikuti dua kali integrasi parsial pada batas hingga dan suku batas eksponensial yang menuju nol.

Jadi $F(t)=-\arctan t+C$. Karena $\lvert\sin x\rvert\le x$, berlaku $\lvert F(t)\rvert\le1/t$; maka $F(t)\to0$ ketika $t\to\infty$. Akibatnya $C=\pi/2$.

Terakhir kita perlu membuktikan $F(t)\to D$ ketika $t\to0^+$, walaupun $D$ tidak konvergen absolut.

Untuk $t\ge0$, fungsi $g_t(x)=e^{-tx}/x$ positif, menurun, dan menuju nol. Integrasi parsial pada $[R,S]$ memberi

```math
\left\lvert\int_R^S g_t(x)\sin x\,dx\right\rvert
\le g_t(R)+g_t(S)+\int_R^S(-g_t'(x))\,dx
=2g_t(R)\le\frac2R.
```

Jadi ekor integral kecil secara seragam dalam $t$. Pada $[0,R]$, faktor $e^{-tx}\to1$ seragam, dan $\sin x/x$ memiliki ekstensi kontinu di nol.

Gabungkan kedua fakta ini:

```math
D=\lim_{t\to0^+}F(t)=\frac\pi2.
```

Sebagai aplikasi, integrasi parsial finite dengan batas bawah $\varepsilon$ menunjukkan

```math
\int_0^\infty\left(\frac{\sin x}{x}\right)^2\,dx
=\int_0^\infty\frac{\sin(2x)}x\,dx
=\frac\pi2.
```

Suku batas $-\sin^2x/x$ menuju nol pada kedua ujung; dekat nol gunakan $\lvert\sin x\rvert\le x$. Penggantian $u=2x$ dilakukan dahulu pada interval hingga.

### Substitusi dan batas yang berubah

Misalnya, untuk $p\gt 1$,

```math
\int_1^\infty x^{-p}\,dx
=\int_0^1 u^{p-2}\,du=\frac1{p-1},
```

dengan $u=1/x$. Pada langkah berhingga, batas bawah baru ialah $1/R$, bukan nol. Kondisi $p\gt 1$ memastikan bahwa limit tersebut sah.

Hal serupa berlaku untuk perubahan parameter. Contoh peringatan:

```math
f_t(x)=t e^{-tx},\qquad t\gt 0,\quad x\ge0.
```

Untuk setiap $x$ tetap, $f_t(x)\to0$ saat $t\to0^+$. Namun integralnya selalu $1$. Limit titik demi titik bukan jaminan bahwa limit dapat melewati integral pada interval tak hingga. Dalam contoh ini massa integral berpindah ke daerah yang semakin jauh.

Dari sudut epistemologi, yaitu kajian tentang dasar pengetahuan yang sah, pembuktian batas seragam dan syarat konvergensi merupakan bagian dari pengetahuan matematis. Keberhasilan manipulasi simbol pada sebuah contoh tidak dapat menggantikannya.

## Latihan bertahap

Bila sebuah integral tak wajar muncul, tuliskan alasan konvergensinya terlebih dahulu. Pada produk Wallis, gunakan produk berhingga sebelum menyatakan limit.


1. Tentukan limit ujung $f(u)=e^{-3u}$.
2. Hitung $\int_0^\infty (e^{-3x}-e^{-11x})\,dx/x$.
3. Hitung $\int_0^\infty(e^{-16x^2}-e^{-x^2})\,dx/x$.
4. Hitung $\int_0^\infty(e^{-8x^3}-e^{-27x^3})\,dx/x$.
5. Hitung $\int_0^\infty[(1+2x)^{-1}-(1+5x)^{-1}]\,dx/x$.
6. Hitung $\int_0^\infty[(1+4x^2)^{-1}-(1+49x^2)^{-1}]\,dx/x$.
7. Gunakan $f(u)=1-e^{-u}$ untuk menghitung $\int_0^\infty(e^{-9x}-e^{-2x})\,dx/x$.
8. Tentukan integral Frullani untuk $f(u)=\arctan u$, $a=1$, $b=4$.
9. Tentukan integral Frullani jika $a=b=6$.
10. Jelaskan kesalahan memisahkan integral soal 2 menjadi dua integral tak wajar secara langsung.
11. Buktikan dengan integrasi parsial bahwa $\int_1^\infty\cos u/u\,du$ konvergen.
12. Hitung $\int_0^\infty[\cos(3x)-\cos(10x)]\,dx/x$.
13. Tentukan integral Frullani untuk $f(u)=u$ dan $a=2,b=3$, bila ada.
14. Tentukan apakah teorema Frullani pertama berlaku pada $f(u)=\sin u$. Apakah variannya berlaku?
15. Hitung $\int_0^\infty[\sin(2x)-\sin(5x)]\,dx/x$.
16. Bila $a=2,b=6$ dan $\lvert f(u)-A\rvert\le0.01$ untuk $u\le0.2$, tentukan syarat pada $\varepsilon$ agar galat suku awal tidak lebih dari $0.01\ln3$.
17. Hitung $J_2$.
18. Hitung $J_3$.
19. Hitung $J_4$.
20. Hitung $J_5$.
21. Hitung $J_6$.
22. Hitung $J_7$.
23. Verifikasi secara persis bahwa $J_5\le J_4\le J_3$ melalui perbandingan integran, bukan angka pendekatan.
24. Hitung $J_2/J_3$.
25. Hitung $W_1,W_2,W_3$.
26. Tentukan selang sah untuk $\pi$ dari $W_3$.
27. Buktikan $W_{n+1}\gt W_n$.
28. Tentukan $n$ yang menjamin galat $2W_n$ sebagai pendekatan $\pi$ paling banyak $0.001$, dengan batas $\pi\lt 4$.
29. Hitung $A_3$ melalui perkalian dan faktorial.
30. Jelaskan mengapa $A_n/\sqrt n$ menuju $\sqrt\pi$, bukan $\pi$.
31. Hitung $\int_0^1(1-x^2)^3\,dx$ melalui $J_m$.
32. Hitung $\int_0^\infty dx/(1+x^2)^3$.
33. Hitung $\int_0^\infty dx/(1+4x^2)^2$.
34. Hitung $\int_1^\infty(\ln x)/x^3\,dx$.
35. Hitung $\int_0^1x^2\ln x\,dx$.
36. Hitung $\int_0^1(\ln x)^2\,dx$.
37. Hitung $\int_0^\infty x e^{-4x}\,dx$.
38. Hitung $\int_0^\infty x^2 e^{-2x}\,dx$ dengan integrasi parsial berulang.
39. Buktikan $\int_2^\infty\sin x/x\,dx$ konvergen.
40. Berikan interval yang menunjukkan $\int_0^\infty\lvert\cos x\rvert/x\,dx$ divergen di tak hingga (abaikan singularitas nol).
41. Hitung $\int_0^\infty\sin(3x)/x\,dx$.
42. Hitung $\int_0^\infty\sin^2(5x)/x^2\,dx$ melalui penggantian skala.
43. Hitung $\int_0^\infty e^{-2x}\sin x\,dx$.
44. Hitung $\int_0^\infty e^{-3x}\sin x/x\,dx$.
45. Dengan $R=400$, tentukan batas atas absolut untuk ekor $\int_R^\infty e^{-tx}\sin x/x\,dx$ yang berlaku untuk semua $t\ge0$.
46. Hitung $\int_2^\infty x^{-3}\,dx$ memakai $u=1/x$.
47. Hitung $\int_0^1[\ln(x)]/ \sqrt x\,dx$ melalui $x=u^2$.
48. Untuk $f_t(x)=t e^{-tx}$, hitung integral pada $[0,R]$, lalu jelaskan mengapa ekor tidak kecil secara seragam untuk $t\gt 0$.
49. Misalkan $F(t)=\int_0^\infty e^{-tx}\sin x/x\,dx$. Mengapa membatasi hasil bagi beda hanya dengan $1$ tidak cukup untuk membuktikan pertukaran turunan parameter dan integral?
50. Berikan contoh identitas integrasi parsial pada interval hingga yang menghasilkan dua suku divergen ketika batas menuju tak hingga, walaupun integral awal berhingga.

## Pembahasan latihan

1. $A=1$ dan $B=0$.
2. Gunakan $f(u)=e^{-u}$, $a=3,b=11$. Hasil $\ln(11/3)$.
3. $f(u)=e^{-u^2}$, $a=4,b=1$. Hasil $-\ln4$.
4. $f(u)=e^{-u^3}$, $a=2,b=3$. Hasil $\ln(3/2)$.
5. $f(u)=1/(1+u)$ memiliki limit $1,0$. Hasil $\ln(5/2)$.
6. Gunakan $f(u)=1/(1+u^2)$ dengan $a=2,b=7$. Hasil $\ln(7/2)$.
7. Limit $0,1$, dengan selisih $f(2x)-f(9x)$ sama dengan pembilang. Hasil $-\ln(9/2)$.
8. Limit $0,\pi/2$; hasil $-(\pi/2)\ln4$.
9. Integran nol; hasil nol.
10. Di dekat nol, masing-masing integran berperilaku seperti $1/x$, sehingga keduanya divergen. Selisih pada potongan hingga sah, tetapi selisih dua nilai tak hingga tidak didefinisikan.
11. $\int_1^R\cos u/u\,du=[\sin u/u]_1^R+\int_1^R\sin u/u^2\,du$. Suku batas memiliki limit; integral terakhir konvergen absolut.
12. Gunakan varian dengan $f(u)=\cos u$, $A=1$, ekor konvergen berdasarkan soal 11. Hasil $\ln(10/3)$.
13. Integran $-1$. Divergen menuju $-\infty$.
14. Limit $\sin u$ di tak hingga tidak ada, jadi versi pertama gagal. Varian berlaku karena ekor $\int_1^\infty\sin u/u\,du$ konvergen melalui parsial dan $A=0$.
15. Varian Frullani memberi $0\ln(5/2)=0$.
16. Agar $6\varepsilon\le0.2$, pilih $0\lt \varepsilon\le1/30$. Batas galat ialah $0.01\int_{2\varepsilon}^{6\varepsilon}du/u=0.01\ln3$.
17. $J_2=J_0/2=\pi/4$.
18. $J_3=(2/3)J_1=2/3$.
19. $J_4=(3/4)J_2=3\pi/16$.
20. $J_5=(4/5)J_3=8/15$.
21. $J_6=(5/6)J_4=5\pi/32$.
22. $J_7=(6/7)J_5=16/35$.
23. Karena $0\le\sin x\le1$, berlaku $\sin^5x\le\sin^4x\le\sin^3x$ pada seluruh interval. Integrasi mempertahankan ketaksamaan.
24. $(\pi/4)/(2/3)=3\pi/8$.
25. $W_1=4/3$, $W_2=64/45$, $W_3=(64/45)(36/35)=256/175$.
26. Dari $2W_3\le\pi\le 2(1+1/6)W_3$, hasil $512/175\le\pi\le1792/525$.
27. $W_{n+1}/W_n=4(n+1)^2/[4(n+1)^2-1]\gt 1$.
28. Galat paling banyak $\pi/(2n)\lt 2/n$. Pilih $n=2000$ untuk memperoleh galat kurang dari $0.001$.
29. $A_3=(2\cdot4\cdot6)/(1\cdot3\cdot5)=16/5$. Rumus $4^3(3!)^2/6!=16/5$.
30. $A_n^2/n=W_n(2+1/n)\to\pi$. Karena $A_n$ positif, mengambil akar memberi $\sqrt\pi$.
31. Substitusi sinus memberi $J_7=16/35$.
32. Substitusi tangent memberi $J_4=3\pi/16$.
33. Letakkan $u=2x$, sehingga integral adalah $J_2/2=\pi/8$.
34. Primitif $-\ln x/(2x^2)-1/(4x^2)$ memiliki limit nol di tak hingga. Nilai integral $1/4$.
35. Parsial pada $[\varepsilon,1]$ memberi primitif $x^3\ln x/3-x^3/9$. Limit suku batas bawah nol; hasil $-1/9$.
36. Parsial memberi $[x(\ln x)^2]_\varepsilon^1-2\int_\varepsilon^1\ln x\,dx$. Batas pertama menuju nol dan integral log menuju $-1$. Hasil $2$.
37. Parsial dengan $v=-e^{-4x}/4$ memberi suku batas nol dan $(1/4)\int_0^\infty e^{-4x}\,dx=1/16$.
38. Parsial dua kali memberi $2/2^3=1/4$. Semua suku batas polinomial dikali eksponensial menuju nol di tak hingga, dan kebutuhan konvergensi berakhir pada integral eksponensial.
39. Gunakan parsial dengan $v=-\cos x$. Suku batas $-\cos x/x$ menuju nol, dan integral $\cos x/x^2$ konvergen absolut.
40. Pada $[k\pi-\pi/3,k\pi+\pi/3]$ untuk $k\ge1$, nilai mutlak cosinus minimal $1/2$; penyebut paling besar $(k+1)\pi$. Tiap potongan memberi batas bawah $1/[3(k+1)]$, sehingga jumlah divergen.
41. Dengan $u=3x$ pada potongan hingga, limit menuju integral $D=\pi/2$.
42. $u=5x$ memberi faktor $5$ di luar integral $\sin^2u/u^2$. Hasil $5\pi/2$.
43. Dua kali parsial, atau diferensiasi primitif $e^{-2x}(-2\sin x-\cos x)/5$, memberi $1/5$.
44. Rumus peredaman memberi $\pi/2-\arctan3$.
45. Batas ekor $2/R=1/200=0.005$.
46. $\int_{1/R}^{1/2}u\,du\to1/8$.
47. Untuk $x=u^2$, integran-diferensial menjadi $4\ln u\,du$. Hasil $-4$ setelah limit bawah.
48. Integral potongan $1-e^{-tR}$, ekor $e^{-tR}$. Untuk setiap $R$ tetap, ekor dapat mendekati $1$ dengan memilih $t$ mendekati nol; tidak ada batas seragam menuju nol.
49. Integral dari fungsi pembatas konstan $1$ di garis setengah real divergen. Kita memerlukan kontrol ekor yang dapat dibuat kecil seragam; eksponensial dengan laju $t_0/2\gt 0$ menyediakan kontrol tersebut.
50. Ambil $u=e^x$, $v=1+e^{-2x}$ pada $[0,R]$: $uv'=-2e^{-x}$ dan integral kiri menuju $-2$. Sementara $uv=e^x+e^{-x}$ dan $\int u'v\,dx=\int(e^x+e^{-x})\,dx$ masing-masing divergen di tak hingga. Selisih pada batas hingga sah, tetapi limit tidak boleh dipisah.

## Evaluasi mandiri

Setiap soal bernilai empat poin. Berikan penjelasan konvergensi dan hitung secara eksak.

1. Hitung $\int_0^\infty(e^{-9x^2}-e^{-64x^2})\,dx/x$ tanpa mencari primitif Gaussian.
2. Buktikan teorema Frullani untuk $a\gt b\gt 0$ melalui kasus $a\lt b$.
3. Evaluasi $\int_0^\infty[\cos(4x)-\cos(7x)]\,dx/x$ dan sebutkan mengapa varian diperlukan.
4. Turunkan relasi rekurensi $J_m$ tanpa menggunakan rumus hafalan.
5. Hitung $W_4$ dan berikan batas bawah serta atas untuk $\pi$ menggunakan ketaksamaan Wallis.
6. Nyatakan $\int_0^\infty dx/(1+9x^2)^4$ dalam bentuk $J_m$, lalu hitung.
7. Hitung $\int_0^1 x(\ln x)^2\,dx$.
8. Hitung $\int_0^\infty \sin^2(2x)/x^2\,dx$ dan jelaskan konvergensi pada kedua ujung.
9. Buktikan bahwa $\int_0^\infty e^{-t x}\sin x/x\,dx$ mendekati $D$ saat $t\to0^+$ menggunakan kontrol ekor.
10. Tunjukkan mengapa perubahan parameter yang konvergen titik demi titik tidak otomatis mengizinkan pertukaran limit dan integral. Beri contoh yang bukan dari latihan 48.

## Pembahasan evaluasi

**1.** Gunakan $f(u)=e^{-u^2}$, $a=3$, $b=8$. Kedua limit Frullani ada dan berhingga, integrabilitas lokal jelas. Hasil $\ln(8/3)$.

**2.** Untuk $a\gt b$, pertukarkan nama $a,b$. Integral bertukar tanda, dan $\ln(a/b)=-\ln(b/a)$. Konvergensi tidak berubah karena hanya terjadi perkalian dengan $-1$. Dengan demikian hasil tetap $(A-B)\ln(b/a)$.

**3.** Limit cosinus di tak hingga tidak ada. Tetapi ekor $\int_c^\infty\cos u/u\,du$ konvergen dengan parsial: suku batas $\sin u/u$ menuju nol dan integral $\sin u/u^2$ konvergen absolut. Karena $A=1$, varian memberi $\ln(7/4)$.

**4.** Ambil $u=\sin^{m-1}x$, $dv=\sin x\,dx$. Suku batas hilang untuk $m\ge2$. Kita memperoleh

```math
J_m=(m-1)\int_0^{\pi/2}\sin^{m-2}x\cos^2x\,dx
=(m-1)(J_{m-2}-J_m).
```

Selesaikan untuk $J_m$ sehingga $J_m=(m-1)J_{m-2}/m$.

**5.** $W_4=(256/175)(64/63)=16384/11025$. Ketaksamaan Wallis memberi

```math
\frac{32768}{11025}\le\pi\le\frac{4096}{1225}.
```

Kedua batas sah karena rasio $J_8/J_9$ berada di antara $1$ dan $9/8$.

**6.** Ambil $u=3x$, kemudian $u=\tan\theta$ dengan batas atas menuju $\pi/2$. Integral baru $J_6/3=5\pi/96$. Integran baru kontinu di ujung; konvergensi limit terjamin.

**7.** Parsial pada $[\varepsilon,1]$ memakai $u=(\ln x)^2$, $dv=x\,dx$. Suku batas bawah menuju nol. Integral menjadi $-\int_0^1 x\ln x\,dx$. Parsial kedua memberi $\int_0^1 x\ln x\,dx=-1/4$. Maka hasil $1/4$.

**8.** Dekat nol, integran tidak melebihi $4$ karena $\lvert\sin(2x)\rvert\le2x$. Di tak hingga integran tidak melebihi $1/x^2$. Jadi konvergen absolut. Penggantian $u=2x$ memberi $2\int_0^\infty\sin^2u/u^2\,du=\pi$.

**9.** Tetapkan $\eta\gt 0$. Pilih $R$ cukup besar agar $4/R\lt \eta/2$. Berkat integrasi parsial, ekor dari kedua integral masing-masing tidak lebih dari $2/R$. Pada $[0,R]$, konvergensi faktor $e^{-tx}\to1$ seragam, sehingga selisih integral terbatas kurang dari $\eta/2$ untuk $t$ cukup kecil. Jumlah dua galat kurang dari $\eta$. Dengan definisi limit, $F(t)\to D$.

**10.** Untuk $n$ bilangan bulat positif, ambil fungsi segitiga

```math
h_n(x)=\max\{1-\lvert x-n\rvert,0\},\qquad x\ge0.
```

Untuk setiap $x$ tetap, $h_n(x)=0$ ketika $n\gt x+1$, sehingga limitnya nol. Tetapi luas segitiga adalah $1$ pada setiap $n$. Maka integral fungsi limit nol, sedangkan limit integral sama dengan $1$. Massa integral berpindah ke kanan tanpa mengecil; kontrol ekor seragam gagal.

### Kriteria penguasaan

Target minimal $32/40$. Bila argumen konvergensi di soal 3, 8, atau 9 masih hilang, ulangi bagian batas potong. Jika perhitungan Wallis benar tetapi pembuktian limit tidak jelas, ulangi rasio $J_{2n}/J_{2n+1}$ sebelum melanjutkan.

## Referensi dan audit cakupan

R4 Michael Spivak, *Calculus*, edisi keempat (2008), Bab 19 hlm. 388–398, terutama soal tentang integral pangkat sinus dan produk Wallis hlm. 394–397, integral osilatif dan Frullani hlm. 397–398. R6 Mark Zegarelli, *Calculus II For Dummies* (2008), Bab 9 hlm. 197–204, untuk konvergensi dan batas potong. R7 Richard Courant, Herbert Robbins dan Ian Stewart, *What Is Mathematics?*, edisi kedua (1996), suplemen Bab VIII §3, hlm. 482, untuk produk Wallis dalam konteks produk tak hingga.

Bukti Wallis di sini memakai relasi rekurensi dan apitan; hasil tentang produk sinus Euler yang menjadi konteks R7 tidak diasumsikan maupun dibuktikan di sini. Bukti nilai integral sinc memakai peredaman eksponensial dengan estimasi ekor eksplisit, sebagai alternatif terhadap pendekatan deret trigonometri R4. Bentuk khusus Frullani dan varian ekor konvergen dipertahankan, bukan sekadar pernyataan formula. Semua contoh dan latihan baru. Evaluasi Gaussian dan normalisasi Stirling penuh disediakan pada bab berikutnya yang relevan.
