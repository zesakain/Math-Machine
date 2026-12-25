# Bab 12.1 A — Variansi dan batas ekor

## RDI12.01 — Ketaksamaan Markov, shift dan ketajaman

Pada Bab 11, kita mempelajari nilai harapan. Kini kita ingin mengetahui apa yang bisa disimpulkan dari rata-rata saja.

Misalkan waktu respons X tidak negatif dan memiliki rata-rata 4 satuan. Tanpa mengetahui seluruh distribusinya, dapatkah kita membatasi peluang waktu mencapai 20 satuan?

Ketaksamaan Markov, dinamai dari Andrey Markov, menjawab pertanyaan ini. Untuk X nonnegatif, E[X] berhingga, dan a positif,

```math
P(X\geq a)\leq \frac{E[X]}a.
```

**Ekor** distribusi adalah peluang di luar ambang tertentu. Markov memberi batas atas ekor, bukan nilai peluang eksak.

Untuk pembuktian, gunakan indikator. Pada setiap hasil,

```math
X\geq aI_{\{X\geq a\}}.
```

Jika X mencapai a, ruas kanan a; jika tidak, ruas kanan nol dan X nonnegatif. Ambil ekspektasi kedua ruas. Maka $E[X]\geq aP(X\geq a)$, lalu bagi dengan a.

Pada contoh, peluang mencapai 20 paling banyak 4/20=0.2. Mungkin jauh lebih kecil. Misalnya X selalu bernilai 4: peluangnya nol.

Batas ini **tajam** apabila dapat dicapai oleh suatu distribusi dengan syarat sama. Untuk $0\leq\mu\leq a$, ambil X=a dengan peluang $\mu/a$ dan X=0 dengan peluang $1-\mu/a$. Ekspektasi $\mu$ dan peluang ekor tepat $\mu/a$.

Jika $\mu\gt a$, batas alami 1 lebih baik daripada rasio yang melampaui 1. Untuk $c\gt0$ dan $E[X]>0$, mengambil ambang $a=cE[X]$ menghasilkan $P(X\geq cE[X])\leq1/c$. Jika E[X]=0, X=0 hampir pasti dan kejadian $X\geq cE[X]$ mempunyai peluang 1. Jadi bentuk ambang kelipatan mean tidak boleh digunakan untuk mean nol.

Jika X tidak nonnegatif tetapi $X\geq L$ untuk konstanta L, gunakan **shift** (pergeseran) $Y=X-L\geq0$:

```math
P(X\geq a)\leq\frac{E[X]-L}{a-L},
\quad a\gt L.
```

Untuk batas bawah, jika $X\leq U$, gunakan U−X yang nonnegatif. Maka bagi $b\lt U$, $P(X\leq b)\leq(U-E[X])/(U-b)$. Kedua rumus hanya memberi batas; gunakan juga batas 1 jika rasio lebih besar.

## RDI12.02 — Simpangan baku, Chebyshev dan Cantelli

Rata-rata tidak menggambarkan seberapa jauh nilai hasil menyebar. Ambil dua sistem: X selalu 5, Y bernilai 0 atau 10 dengan massa sama. Keduanya memiliki mean 5, tetapi penyebaran berbeda.

Definisikan mean $\mu=E[X]$, **variansi** (*variance*) sebagai

```math
\operatorname{Var}(X)=E[(X-\mu)^2],
```

dengan asumsi momen kedua berhingga. Variansi merupakan rata-rata kuadrat selisih dari mean. Istilah variansi berasal dari Latin *varius*, beragam.

**Simpangan baku**, disingkat $\sigma$, adalah akar kuadrat variansi. Satuannya sama dengan satuan X; variansi memiliki satuan kuadrat.

Pada X konstan, variansi nol. Pada Y di atas, kedua simpangan adalah −5 dan 5; kuadratnya masing-masing 25. Maka variansi Y adalah 25 dan simpangan bakunya 5.

Ketaksamaan Chebyshev (Pafnuty Chebyshev) mengikuti Markov yang diterapkan pada $(X-\mu)^2$. Untuk t positif,

```math
P(\lvert X-\mu\rvert\geq t)\leq
\frac{\sigma^2}{t^2}.
```

Alasannya, kejadian nilai absolut mencapai t sama dengan kejadian kuadrat mencapai $t^2$; kuadrat nonnegatif.

Jika $\sigma\gt0$, maka peluang berada setidaknya k simpangan baku dari mean paling banyak $1/k^2$. Khusus k=3, peluang di luar jarak ketat kurang dari tiga simpangan baku paling banyak 1/9. Jangan menyatakan hasil ini sebagai aturan pasti 95 persen atau 99 persen; distribusi tidak harus normal.

Untuk $\sigma=0$, X=μ hampir pasti. Pada ambang t positif, peluang ekor nol. Bentuk ambang kσ menjadi nol sehingga harus diperiksa terpisah.

**Cantelli** (Francesco Cantelli) adalah batas satu sisi. Misalkan W=X−μ dengan mean nol dan variansi $\sigma^2$. Untuk t positif dan s nonnegatif, pada kejadian $W\geq t$ berlaku $(W+s)^2\geq(t+s)^2$.

```math
P(W\geq t)\leq \frac{\sigma^2+s^2}{(t+s)^2}.
```

Pilih $s=\sigma^2/t$. Substitusi memberi

```math
P(W\geq t)\leq\frac{\sigma^2}{\sigma^2+t^2}.
```

Rumus juga sah saat $\sigma=0$. Untuk sisi bawah, terapkan pada −W. Batas satu sisi ini lebih tajam dari Chebyshev pada satu ekor bila variansi positif.

Contoh mean 10, simpangan baku 2, ambang atas 14. Chebyshev memberi 4/16=1/4, Cantelli 4/20=1/5.

Ketajaman Cantelli untuk $\sigma\gt0$ dapat dilihat dari W bernilai t dengan peluang $\sigma^2/(\sigma^2+t^2)$ dan bernilai $-\sigma^2/t$ pada sisa peluang. Periksa mean nol dan momen kedua $\sigma^2$ menggunakan dua massa. Batas Chebyshev dua sisi mencapai kesetaraan jika $t\geq\sigma$ melalui massa $\sigma^2/(2t^2)$ masing-masing pada ±t dan sisa massa pada 0.

## RDI12.03 — Variansi, kovariansi dan korelasi

Perluas kuadrat definisi. Karena E[X]=μ,

```math
\begin{aligned}
\operatorname{Var}(X)
&=E[X^2-2\mu X+\mu^2]\\
&=E[X^2]-2\mu^2+\mu^2\\
&=E[X^2]-\mu^2.
\end{aligned}
```

Rumus memerlukan momen kedua berhingga. Jangan mengurangkan dua nilai tak hingga.

Jika Y=aX+b, mean berubah menjadi aμ+b. Maka simpangan dari mean barunya adalah a(X−μ), sehingga $\operatorname{Var}(Y)=a^2\operatorname{Var}(X)$. Penambahan konstanta tidak mengubah variansi.

Rata-rata simpangan absolut juga tidak melampaui simpangan baku. Dari Cauchy–Schwarz dengan variabel bernilai tetap 1,

```math
E[\lvert X-\mu\rvert]\leq \sqrt{E[(X-\mu)^2]}=\sigma.
```

Kita ingin mengukur apakah dua variabel cenderung menyimpang ke arah yang sama. **Kovariansi** menggabungkan awalan *co-* (bersama) dan variansi.

```math
\operatorname{Cov}(X,Y)=E[(X-E[X])(Y-E[Y])].
```

Bila kedua momen kedua berhingga, Cauchy–Schwarz menjamin ekspektasi produk absolut berhingga. Perluasan memberi $\operatorname{Cov}(X,Y)=E[XY]-E[X]E[Y]$.

Dari kuadrat jumlah simpangan:

```math
\operatorname{Var}(X+Y)=\operatorname{Var}(X)+
\operatorname{Var}(Y)+2\operatorname{Cov}(X,Y).
```

Secara umum, untuk jumlah hingga:

```math
\operatorname{Var}\left(\sum_i a_iX_i\right)
=\sum_i a_i^2\operatorname{Var}(X_i)
+2\sum_{i\lt j}a_ia_j\operatorname{Cov}(X_i,X_j).
```

Independensi pasangan menyiratkan kovariansi nol tiap pasangan. Ini cukup agar variansi jumlah adalah jumlah variansi; independensi bersama tidak diperlukan untuk formula tersebut.

Kovariansi nol tidak membuktikan independensi. X uniform pada −1,0,1 dan Y=X² adalah contoh. E[X]=E[XY]=0, sehingga kovariansi nol. Namun dari X kita mengetahui Y dengan pasti.

**Korelasi** Pearson, dinamai dari Karl Pearson, menormalisasi kovariansi:

```math
\rho_{X,Y}=\frac{\operatorname{Cov}(X,Y)}{\sigma_X\sigma_Y},
```

bila kedua simpangan baku positif. Cauchy–Schwarz memberi $\lvert\rho_{X,Y}\rvert\leq1$. Kesetaraan absolut terjadi ketika dua variabel yang sudah dipusatkan merupakan kelipatan nonnol satu sama lain hampir pasti. Jika satu variabel konstan, korelasi tidak terdefinisi, bukan wajib nol.

Korelasi statistik tidak membuktikan sebab. Dua besaran dapat berkorelasi karena faktor bersama, seleksi atau hubungan struktural.

## RDI12.04 — Variansi Bernoulli, binomial dan geometrik

Untuk Bernoulli p, X hanya 0 atau 1. Karena $X^2=X$, kita memperoleh

```math
E[X^2]=p,\qquad\operatorname{Var}(X)=p-p^2=p(1-p).
```

Nilai ini maksimal 1/4 pada p=1/2; lihat identitas $p(1-p)=1/4-(p-1/2)^2$. Nilai nol pada kedua ujung parameter.

Jika S adalah jumlah n Bernoulli independen dengan p sama, variansi jumlah adalah

```math
\operatorname{Var}(S)=np(1-p).
```

Ini juga benar bila bit hanya independen pasangan dengan p sama, meskipun distribusinya belum tentu binomial.

Untuk geometrik T yang menghitung percobaan sampai sukses, tuliskan q=1−p. Kita sudah membuktikan $E[T]=1/p$. Untuk kuadrat, gunakan identitas jumlah bilangan ganjil:

```math
n^2=\sum_{j=0}^{n-1}(2j+1).
```

Maka

```math
E[T^2]=\sum_{j=0}^{\infty}(2j+1)P(T\gt j)
=\sum_{j=0}^{\infty}(2j+1)q^j.
```

Untuk $0\leq q\lt1$, deret geometri dan turunannya memberikan $\sum_jjq^j=q/(1-q)^2$. Karena itu

```math
E[T^2]=\frac{2q}{p^2}+\frac1p=\frac{2-p}{p^2}.
```

Kurangi kuadrat mean:

```math
\operatorname{Var}(T)=\frac{1-p}{p^2}.
```

Jika p=1, T konstan dan variansi nol. Jika p=0, waktu tunggu tidak bernilai real berhingga hampir pasti; rumus variansi berhingga tidak berlaku.

Variabel kegagalan F=T−1 mempunyai variansi yang sama karena pergeseran konstanta tidak mengubah variansi.

### Contoh aplikasi

Sepuluh sensor independen masing-masing aktif dengan peluang 0.2. Jumlah yang aktif S memiliki mean 2 dan variansi 1.6. Chebyshev memberi $P(\lvert S-2\rvert\geq2)\leq1.6/4=0.4$.

Ini batas distribusi, tidak perlu menghitung semua massa binomial. Jika sensor saling bergantung, variansi 1.6 harus ditinjau ulang menggunakan kovariansi.

## Latihan berjenjang

**1.** X nonnegatif dengan E[X]=3. Batas Markov untuk X≥12?

**2.** Pada 1, cari batas X≥1 setelah memotong di 1.

**3.** X≥−4 dengan mean 2. Batas X≥8?

**4.** X≤10 dengan mean 7. Batas X≤1?

**5.** X nonnegatif dengan mean nol. Cari P(X≥0) dan P(X≥1).

**6.** Buat distribusi dengan mean 2 dan P(X≥10)=1/5.

**7.** Apakah Markov menjamin bahwa P(X≥10) sama dengan mean dibagi 10?

**8.** X bernilai −1 dan 3 secara seragam. Cari mean.

**9.** Pada 8, cari variansi dan simpangan baku.

**10.** Jika variansi X=9, cari simpangan baku.

**11.** Mean 20, variansi 16. Batas Chebyshev untuk penyimpangan setidaknya 8.

**12.** Pada 11, batas satu sisi Cantelli untuk X≥28.

**13.** Pada 11, batas Cantelli untuk X≤12.

**14.** Mean 0, variansi 4. Batas Chebyshev untuk $\lvert X\rvert\geq6$.

**15.** Pada 14, batas Cantelli ekor atas.

**16.** Variansi nol. Peluang penyimpangan setidaknya 0.1?

**17.** Buat distribusi mean nol yang mencapai Chebyshev t=2, variansi 1.

**18.** Buat distribusi mean nol yang mencapai Cantelli t=2, variansi 1.

**19.** X uniform pada 1,2,3. Cari mean dan E[X²].

**20.** Pada 19, cari variansi.

**21.** Variansi X=4. Cari variansi 3X+8.

**22.** Variansi X=4. Cari simpangan baku −2X.

**23.** E[X²]=17,E[X]=3. Cari variansi.

**24.** Variansi X=1,Y=4, kovariansi 1. Cari variansi X+Y.

**25.** Pada 24, cari variansi X−Y.

**26.** Pada 24, cari korelasi.

**27.** X,Y independen, variansi 3 dan 7. Cari variansi X+Y.

**28.** Jika Y=−X dan variansi X=5, cari kovariansi.

**29.** Pada 28, cari variansi X+Y.

**30.** Jika Y konstan, apakah korelasi Pearson X,Y terdefinisi?

**31.** X uniform pada −1,0,1 dan Y=X². Hitung kovariansi.

**32.** Pada 31, apakah kovariansi nol membuktikan independensi?

**33.** Dua variabel memiliki simpangan baku 3 dan 4. Apakah kovariansi 15 mungkin?

**34.** Jika korelasi dua variabel sama −1, apa hubungan pusatnya?

**35.** Variansi X=9. Batas atas mean simpangan absolut?

**36.** Bernoulli p=0.2. Cari variansi.

**37.** Bernoulli p=0.5. Cari variansi.

**38.** Binomial n=20,p=0.1. Cari mean dan variansi.

**39.** Binomial n=6,p=1/2. Cari variansi.

**40.** Tiga bit adil selalu sama. Cari variansi jumlah.

**41.** Bandingkan 40 dengan jumlah tiga bit adil independen.

**42.** Tiga bit adil independen pasangan (X,Y,XOR). Cari variansi jumlah.

**43.** Apakah jumlah pada 42 binomial?

**44.** Geometrik p=1/4. Cari mean dan variansi T.

**45.** Pada 44, cari variansi kegagalan F.

**46.** Geometrik p=1/2. Cari E[T²].

**47.** Geometrik p=1. Cari variansi.

**48.** Jika p=0, mengapa rumus variansi geometrik tidak berlaku?

**49.** Binomial n=10,p=0.5. Batas Chebyshev penyimpangan setidaknya 5.

**50.** Pada 49, bandingkan dengan peluang eksak dua ujung.

## Kunci latihan

**1.** 1/4.

**2.** Minimum 1 dan 3 adalah 1.

**3.** Gunakan X+4; batas 6/12=1/2.

**4.** Gunakan 10−X; batas 3/9=1/3.

**5.** 1 dan 0.

**6.** Massa 1/5 pada 10, 4/5 pada 0.

**7.** Tidak, ia batas atas; X konstan 2 memberi peluang nol.

**8.** 1.

**9.** Variansi 4; simpangan baku 2.

**10.** 3.

**11.** 16/64=1/4.

**12.** 16/(16+64)=1/5.

**13.** 1/5.

**14.** 4/36=1/9.

**15.** 4/(4+36)=1/10.

**16.** Nol, karena X konstan hampir pasti.

**17.** Massa 1/8 tiap ±2, 3/4 pada 0; mean nol, momen kedua 1, ekor 1/4.

**18.** Massa 1/5 pada 2 dan 4/5 pada −1/2. Mean $2/5-2/5=0$, momen kedua $4/5+1/5=1$.

**19.** Mean 2; momen kedua 14/3.

**20.** $14/3-4=2/3$.

**21.** 36.

**22.** 4.

**23.** 8.

**24.** $1+4+2=7$.

**25.** $1+4-2=3$.

**26.** $1/(1\cdot2)=1/2$.

**27.** 10.

**28.** −5.

**29.** Nol.

**30.** Tidak, penyebut simpangan baku nol.

**31.** E[X]=0,E[XY]=E[X³]=0; kovariansi nol.

**32.** Tidak; Y=X² adalah fungsi X.

**33.** Tidak; nilai absolut paling banyak 12.

**34.** Y−E[Y] adalah kelipatan negatif dari X−E[X] hampir pasti.

**35.** 3.

**36.** 0.16.

**37.** 1/4.

**38.** Mean 2; variansi 1.8.

**39.** 1.5.

**40.** Jumlah 3X, variansi 9/4.

**41.** Variansi 3/4 untuk independen.

**42.** 3/4 karena kovariansi pasangan nol.

**43.** Tidak. Jumlah hanya 0 atau 2, bukan dukungan lengkap binomial.

**44.** Mean 4; variansi $(3/4)/(1/16)=12$.

**45.** 12.

**46.** $(2-1/2)/(1/4)=6$.

**47.** Nol.

**48.** Waktu tunggu tidak berhingga dengan peluang satu; momen kedua berhingga tidak tersedia.

**49.** Mean 5, variansi 2.5; batas 2.5/25=0.1.

**50.** Hanya 0 dan 10, massa $2/1024=1/512$, jauh di bawah batas.

## Evaluasi mandiri

**E1.** Waktu respons X≥2 dengan mean 8. Batas X≥20?

**E2.** Buktikan ketaksamaan Markov dan berikan contoh kesetaraan untuk mean 3, ambang 9.

**E3.** X uniform pada −3,0,3. Cari mean, variansi, simpangan baku.

**E4.** Variansi X=25, mean 10. Berikan batas Chebyshev untuk jarak setidaknya 10, dan Cantelli untuk ekor X≥20.

**E5.** Variansi X=4,Y=9, kovariansi −2. Cari variansi 2X−Y dan korelasi.

**E6.** Tunjukkan bahwa kovariansi nol dari dua variabel tidak menyiratkan independensi dengan contoh konkret.

**E7.** Sepuluh Bernoulli independen p=0.3. Cari mean dan variansi jumlah.

**E8.** Geometrik p=1/5. Hitung E[T²], E[T], variansi T dan variansi T−1.

**E9.** Buktikan $\operatorname{Var}(aX+b)=a^2\operatorname{Var}(X)$.

**E10.** Tiga bit adil independen pasangan tetapi XOR terkait. Jelaskan mengapa mean dan variansi jumlah sama dengan binomial walaupun distribusinya berbeda.

## Pembahasan evaluasi

**E1.** Terapkan Markov pada X−2; batas $(8-2)/(20-2)=1/3$.

**E2.** Untuk X nonnegatif, $X\geq aI_{\{X\geq a\}}$; ambil ekspektasi dan bagi a. Massa 1/3 pada 9 dan 2/3 pada 0 memberi mean 3 dan ekor tepat 1/3.

**E3.** Mean nol, variansi $(9+0+9)/3=6$, simpangan baku $\sqrt6$.

**E4.** Chebyshev $25/100=1/4$; Cantelli $25/125=1/5$.

**E5.** Variansi $4(4)+9-4(-2)=33$; korelasi $-2/(2\cdot3)=-1/3$.

**E6.** X seragam pada −1,0,1; Y=X². E[X]=0,E[XY]=0, jadi kovariansi nol. Namun $P(Y=0\mid X=0)$=1 sedangkan marginal 1/3.

**E7.** Mean 3; variansi 2.1.

**E8.** E[T²]=$(2-1/5)/(1/25)=45$, mean 5, variansi 20; pergeseran tidak mengubahnya.

**E9.** Mean aX+b adalah aμ+b. Simpangannya a(X−μ), dan kuadratnya $a^2(X-\mu)^2$. Ekspektasi memberi hasil.

**E10.** Linearitas memberi mean 3/2. Kovariansi pasangan nol memberi variansi 3/4, seperti binomial n=3,p=1/2. Akan tetapi XOR memaksa jumlah genap, sehingga distribusi tidak sama.

## Sumber

Eric Lehman, F. Thomson Leighton, Albert R. Meyer, *Mathematics for Computer Science*, revisi 18 Mei 2015, Bab 19 §§19.1–19.4, hlm. 789–803, soal terkait hlm. 818–837, khususnya batas satu sisi pada soal sekitar hlm. 824. [PDF resmi MIT OCW](https://ocw.mit.edu/courses/6-042j-mathematics-for-computer-science-spring-2015/mit6_042js15_textbook.pdf). Koreksi syarat mean positif pada bentuk Markov dengan ambang kelipatan mean (hlm. 790) dicatat. Variansi geometrik, ketajaman batas, dan hubungan covariance/independensi dibuktikan dengan contoh asli.
