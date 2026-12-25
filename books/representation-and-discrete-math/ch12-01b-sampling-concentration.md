# Bab 12.1 B — Sampling, keyakinan dan konsentrasi

## RDI12.05 — Estimator sampling dan ukuran sampel

Sebagai contoh, suatu proses menghasilkan komponen dengan atribut biner yang tidak diketahui peluangnya. Kita menarik n hasil independen dan mengamati $X_1,\ldots,X_n$, dengan masing-masing $X_i=1$ jika atribut ada.

**Estimator** adalah fungsi data yang digunakan untuk menaksir parameter. Istilah ini terkait Latin *aestimare*, menilai. Nilai estimator sendiri bergantung pada sampel, sehingga merupakan variabel acak.

Untuk parameter tetap p, estimator **rerata sampel** adalah

```math
\widehat p=\frac1n\sum_{i=1}^nX_i.
```

Dengan linearitas, $E[\widehat p]=p$. Estimator disebut **tak bias** jika ekspektasinya sama dengan parameter yang hendak ditaksir. Tak bias tidak berarti hasilnya selalu dekat.

Karena independensi pasangan cukup untuk penjumlahan variansi,

```math
\operatorname{Var}(\widehat p)=\frac{p(1-p)}n
\leq\frac1{4n}.
```

Untuk variabel real identik mean dan variansi $\sigma^2$ serta independen pasangan, estimator mean sampel analog memiliki variansi $\sigma^2/n$. Kita tidak memerlukan distribusi normal.

Chebyshev memberikan

```math
P(\lvert\widehat p-p\rvert\geq\varepsilon)
\leq\frac1{4n\varepsilon^2}.
```

Jika kita ingin batas peluang gagal paling banyak δ, pilih integer

```math
n\geq\left\lceil\frac1{4\delta\varepsilon^2}\right\rceil.
```

Syarat $0\lt\varepsilon$ dan $0\lt\delta\lt1$ diperlukan. Contoh, galat 0.05 dan peluang gagal paling banyak 0.1:

```math
n\geq\frac1{4(0.1)(0.05)^2}=1000.
```

Angka ini cukup berdasarkan Chebyshev konservatif, bukan ukuran sampel minimum praktis. Jika distribusi atau parameter diketahui lebih rinci, batas lain dapat lebih tajam.

Pada populasi hingga N dengan M tanda 1, sampling tanpa pengembalian menyebabkan ketergantungan. Rerata tetap tak bias dengan p=M/N. Untuk dua posisi sampel berbeda, peluang keduanya 1 adalah $M(M-1)/(N(N-1))$ jika N>1. Kurangi $p^2$ sehingga

```math
\operatorname{Cov}(X_i,X_j)=-\frac{p(1-p)}{N-1}.
```

Jadi untuk $1\leq n\leq N$, N>1,

```math
\operatorname{Var}(\widehat p)=
\frac{p(1-p)}n\frac{N-n}{N-1}.
```

Faktor $\frac{N-n}{N-1}$ adalah koreksi populasi hingga. Ketika seluruh populasi diambil, variansi nol. Ketika n=1, faktor satu. N=1 ditangani langsung sebagai populasi konstan.

## RDI12.06 — Confidence dan posterior: batas interpretasi

**Confidence** (tingkat keyakinan dalam prosedur statistik frekuentis) berkaitan dengan cakupan jika metode diulang. Kata confidence berakar dari Latin *confidere*, mempercayai.

Misalkan dari n sampel independen Bernoulli, kita melaporkan interval

```math
C(\widehat p)=[\widehat p-\varepsilon,\widehat p+\varepsilon]
\cap[0,1].
```

Parameter p tetap tetapi intervalnya acak. Jika n memenuhi batas sebelumnya, dengan peluang sekurang-kurangnya $1-\delta$ interval tersebut mencakup p:

```math
P_p(p\in C(\widehat p))\geq1-\delta.
```

Subskrip p menunjukkan distribusi data ketika parameter p tetap. Kita tidak boleh mengubah "sekurang-kurangnya 95 persen cakupan" menjadi "tepat 95 persen".

Contoh, pilih n=2000, ε=0.05. Chebyshev memberi peluang gagal paling banyak 0.05, sehingga cakupan sekurang-kurangnya 95 persen. Jika pengamatan memberikan $\widehat p=0.4$, interval teramati adalah [0.35,0.45].

Setelah interval teramati, pernyataan frekuentis tidak memberikan probabilitas 95 persen kepada p yang tetap. Interval tertentu memang mencakup p atau tidak. Yang memiliki jaminan probabilitas adalah prosedur sebelum data diamati.

Dalam pendekatan Bayesian, p sendiri dapat dimodelkan sebagai variabel acak dengan prior. Sebagai contoh sederhana, p hanya mungkin 1/4 atau 3/4, prior masing-masing 1/2. Setelah satu sukses, likelihood adalah 1/4 dan 3/4, sehingga posterior untuk p=3/4 adalah 3/4.

Posterior tersebut adalah pernyataan bersyarat pada model prior dan likelihood. Mengganti prior dapat mengganti jawabannya. Sebuah interval kredibel Bayesian dan interval confidence frekuentis menjawab pertanyaan berbeda walaupun terkadang ujung intervalnya sama.

Batas yang terbukti hanya mencakup variasi sampling yang dimodelkan. Jika pengambilan data tidak representatif, pengukuran bias, atau hasil berkorelasi, menambah n saja tidak memperbaiki semua kesalahan.

## RDI12.07 — Chernoff dan kejadian independen nol

Batas Chebyshev menurun secara kuadrat terhadap ambang simpangan. Jika kita mengetahui independensi lebih kuat dan batas nilai tiap variabel, kita dapat memperoleh batas eksponensial.

Ketaksamaan **Chernoff**, dinamai dari Herman Chernoff, berikut berlaku untuk variabel independen bersama $X_1,\ldots,X_n$ dengan $0\leq X_i\leq1$. Tetapkan $S=\sum_iX_i$ dan $\mu=E[S]$.

Untuk $c\gt1$,

```math
P(S\geq c\mu)\leq
\exp[-\mu(c\ln c-c+1)].
```

Buktikan dengan transformasi eksponensial. Fungsi $c^x$ konveks untuk c positif; pada interval [0,1], grafiknya berada di bawah tali busur yang menghubungkan nilai pada 0 dan 1. Maka

```math
c^x\leq1+(c-1)x,\qquad 0\leq x\leq1.
```

Ambil ekspektasi dan gunakan $1+u\leq e^u$:

```math
E[c^{X_i}]\leq 1+(c-1)E[X_i]\leq
\exp((c-1)E[X_i]).
```

Karena variabel independen bersama, ekspektasi produk terfaktorisasi:

```math
E[c^S]=\prod_i E[c^{X_i}]\leq e^{(c-1)\mu}.
```

Untuk c>1, kejadian $S\geq c\mu$ menyiratkan $c^S\geq c^{c\mu}$. Markov memberikan

```math
P(S\geq c\mu)\leq
\frac{e^{(c-1)\mu}}{c^{c\mu}}
=e^{-\mu(c\ln c-c+1)}.
```

Untuk $0\lt c\lt1$, fungsi $c^x$ menurun. Kejadian $S\leq c\mu$ menyiratkan $c^S\geq c^{c\mu}$. Pembuktian lain sama; kita mendapat bentuk batas yang sama untuk ekor bawah.

Fungsi $g(c)=c\ln c-c+1$ bernilai nol di c=1, positif untuk c positif lain karena turun sampai 1 lalu naik. Jika μ=0, S=0 hampir pasti; bentuk batas eksponensial hanya menyatakan peluang paling banyak satu. Kasus ambang nol c=0 ditangani dengan limit atau argumen langsung.

### Kejadian tidak muncul sama sekali

Misalkan $X_i$ indikator independen bersama, peluang masing-masing p_i. Peluang tidak ada satu pun muncul adalah

```math
P(S=0)=\prod_i(1-p_i)\leq
\exp\left(-\sum_i p_i\right)=e^{-\mu}.
```

Ini sering disebut intuisi "semakin banyak kesempatan, semakin mungkin setidaknya satu kejadian muncul"; tetapi independensi penting. Jika semua indikator identik dengan peluang 0.01, peluang nol tetap 0.99 betapapun banyak indikator, meskipun μ tumbuh.

Contoh S adalah jumlah 100 indikator independen masing-masing bermassa sukses 0.1. μ=10, variansi 9. Pertanyaan: peluang S≥20.

- Markov memberi 1/2.
- Chebyshev memberi 9/100=0.09.
- Chernoff memberi $e^{-10(2\ln 2-1)}$, sekitar 0.0210.
- Nilai eksak jika S binomial dapat diperoleh dari penjumlahan massa untuk k≥20.

Mereka adalah batas atas, bukan tiga perkiraan peluang eksak yang harus sama. Chernoff di sini paling kuat karena memakai independensi bersama serta batas [0,1]. Pada model lain, salah satu asumsi tersebut mungkin tidak berlaku.

## RDI12.08 — Ekor berat, ekspektasi tak hingga dan pengulangan

Distribusi dengan peluang yang menurun lambat terhadap nilai besar disebut memiliki **ekor berat** dalam pengertian umum. Ada berbagai definisi formal istilah ini; pada bab ini kita fokus pada akibat terhadap momen.

Ambil variabel integer N≥1 dengan massa $p_n=C/n^3$ dengan $C=(\sum_{n\geq1}1/n^3)^{-1}$. Deret penyebut konvergen, sehingga C positif dan normalisasi benar.

Ekspektasi N adalah $C\sum_n1/n^2$, berhingga. Tetapi momen kedua $C\sum_n1/n$ tak hingga. Variansi juga tak hingga: untuk n≥2μ, $(n-\mu)^2\geq n^2/4$, sehingga deret ekor kuadrat tetap divergen.

Konsekuensinya Chebyshev dengan simpangan baku berhingga tidak dapat dipakai. Markov masih dapat digunakan pada N karena mean berhingga. Klaim "semua proses acak dengan rata-rata berhingga memiliki simpangan baku berhingga" salah.

### Menunggu rekor baru

Bayangkan kita mengambil nilai integer positif independen dengan distribusi

```math
P(X=n)=\frac1{n(n+1)}.
```

Setelah membaca nilai awal X, kita terus mengambil pembacaan baru sampai mendapatkan nilai yang lebih besar dari X. Definisikan T sebagai jumlah percobaan tambahan termasuk percobaan sukses.

Bila X=n, setiap percobaan tambahan mempunyai peluang sukses $P(X'>n)=1/(n+1)$, dari deret teleskop. Maka $E[T\mid X=n]=n+1$ dan T berhingga hampir pasti bersyarat pada setiap n.

Namun ekspektasi tanpa syarat:

```math
E[T]=\sum_{n\geq1}\frac{n+1}{n(n+1)}
=\sum_{n\geq1}\frac1n=+\infty.
```

Proses berhenti hampir pasti: kumpulan keadaan awal n masing-masing mempunyai peluang berhenti 1; jumlah tertimbang peluang tersebut satu. Akan tetapi, rata-rata tidak berhingga.

Jika distribusi awal mempunyai nilai maksimum yang dapat muncul dengan massa positif, lalu kita menuntut ketat lebih besar, proses dapat gagal berhenti dengan peluang positif. Jadi klaim tentang rekor baru tidak berlaku untuk setiap distribusi tanpa syarat.

### Pengulangan kejadian

Jika kejadian independen $A_i$ memiliki peluang masing-masing $p_i$, peluang tidak ada kejadian pada blok i=m sampai n paling banyak $e^{-\sum_{i=m}^np_i}$. Apabila $\sum_i p_i$ divergen, untuk setiap m peluang tidak ada kejadian lagi setelah m adalah nol. Gabungan terhitung dari kejadian nol tetap nol; akibatnya kejadian muncul tak hingga sering hampir pasti.

Sebaliknya, jika $\sum_iP(A_i)$ konvergen, union bound memberi peluang setidaknya satu kejadian setelah m paling banyak ekor deret yang menuju nol. Maka kejadian muncul hanya hingga banyak kali hampir pasti, tanpa perlu independensi.

Inilah bentuk diskret lemma Borel–Cantelli pertama dan kedua (Émile Borel dan Francesco Paolo Cantelli), dengan independensi sebagai kondisi cukup untuk bagian kedua. Ia membedakan "banyak kesempatan" dari "kejadian pasti pada waktu berhingga tertentu".

## Latihan berjenjang

**1.** n=100 Bernoulli independen dengan p=0.3. Cari ekspektasi dan variansi rerata sampel.

**2.** Pada 1, batas Chebyshev untuk galat ≥0.1.

**3.** Jika p tidak diketahui, n=100, batas galat ≥0.1 dengan p(1−p)≤1/4?

**4.** Pilih n cukup untuk ε=0.1 dan δ=0.05.

**5.** Pilih n cukup untuk ε=0.02, δ=0.1.

**6.** Jika ε dibagi dua, dengan δ tetap, berapa faktor perubahan ukuran sampel sebelum pembulatan?

**7.** Sampel 50 bacaan independen, variansi individual 4. Cari variansi rerata.

**8.** Pada 7, simpangan baku rerata?

**9.** Apakah estimator tak bias selalu menghasilkan parameter tepat?

**10.** Sepuluh pengamatan semuanya merupakan salinan bit yang sama, marginal p=0.5. Cari variansi rerata.

**11.** Populasi 10, p=0.4, sampel tanpa pengembalian n=5. Cari variansi rerata.

**12.** Pada 11, cari kovariansi dua hasil berbeda.

**13.** Jika sampel mengambil seluruh populasi, cari variansi.

**14.** Satu objek diambil dari populasi, p=0.7. Berapa variansi estimator?

**15.** Jelaskan mengapa memperbesar sampel dari satu sumber yang bias tidak menghilangkan bias.

**16.** n=2500, ε=0.1. Cari batas peluang gagal Chebyshev konservatif.

**17.** Pada 16, beri tingkat cakupan minimum.

**18.** Jika sampel memberi $\widehat p=0.04$ dan ε=0.1, tulis interval terpotong.

**19.** Apakah cakupan minimum 95 persen membuktikan cakupan tepat 95 persen?

**20.** Mengapa parameter tetap tidak menerima probabilitas posterior tanpa model tambahan?

**21.** Dua hipotesis p=0.2 atau 0.8 prior sama. Satu sukses. Cari posterior p=0.8.

**22.** Pada 21, jika prior p=0.8 adalah 1/3, cari posterior setelah satu sukses.

**23.** Bedakan interval confidence dengan posterior.

**24.** Jika μ=10, c=2, tulis batas Chernoff eksak.

**25.** Pada 24, tulis batas Markov untuk S≥20.

**26.** Jika variansi S=6 pada 24, cari Chebyshev.

**27.** Jika μ=8,c=1.5, tulis batas Chernoff.

**28.** Jika μ=8,c=0.5, ambang bawah berapa?

**29.** Pada 28, tulis batas Chernoff ekor bawah.

**30.** Apakah independensi pasangan cukup untuk bukti Chernoff yang memakai produk seluruh n faktor?

**31.** Lima indikator independen p=0.2. Cari peluang semua nol eksak.

**32.** Pada 31, beri batas eksponensial.

**33.** Dua indikator independen p=0.3 dan 0.4. Peluang keduanya nol?

**34.** Pada 33, batas eksponensial?

**35.** Seratus indikator sepenuhnya identik dengan p=0.02. Cari P(S=0).

**36.** Pada 35, jelaskan mengapa batas $e^{-E[S]}$ tidak boleh diterapkan.

**37.** Buktikan $c^x\leq1+(c-1)x$ pada [0,1] untuk c positif.

**38.** Jika S=0 hampir pasti, apakah Chernoff memberikan ekor eksak untuk ambang cμ=0?

**39.** Distribusi $p_n=C/n^4$ pada n≥1. Apakah mean dan momen kedua berhingga?

**40.** Pada 39, apakah momen ketiga berhingga?

**41.** Distribusi $p_n=C/n^3$. Apakah mean berhingga?

**42.** Pada 41, apakah variansi berhingga?

**43.** Untuk distribusi $1/[n(n+1)]$, hitung peluang pembacaan lebih dari 7.

**44.** Pada 43, setelah pembacaan awal 7, rata-rata waktu menunggu nilai yang lebih tinggi.

**45.** Jika nilai maksimum distribusi bermassa 0.2, beri batas bawah peluang tidak pernah memperoleh nilai lebih besar dari hasil awal.

**46.** Jika T berhenti hampir pasti, apakah E[T] pasti berhingga?

**47.** Kejadian independen dengan $P(A_i)=1/(i+1)$. Apakah terjadi tak hingga kali hampir pasti?

**48.** Kejadian dengan $P(A_i)=1/(i+1)^2$, tanpa asumsi independensi. Apakah terjadi tak hingga kali hampir pasti?

**49.** Jelaskan kesalahan mengalikan peluang gagal seluruh pengulangan tanpa independensi.

**50.** Apakah peluang muncul tak hingga kali berarti muncul pada setiap waktu?

## Kunci latihan

**1.** Mean 0.3, variansi $0.21/100=0.0021$.

**2.** 0.0021/0.01=0.21.

**3.** $1/(4\cdot100\cdot0.01)=1/4$.

**4.** $1/(4\cdot0.05\cdot0.01)=500$.

**5.** $1/(4\cdot0.1\cdot0.0004)=6250$.

**6.** Empat kali.

**7.** 4/50=0.08.

**8.** $\sqrt{0.08}=\sqrt2/5$.

**9.** Tidak; hanya rata-rata distribusi estimator sama dengan parameter.

**10.** Rerata identik dengan satu bit, variansi 1/4.

**11.** $(0.24/5)(5/9)=2/75$.

**12.** $-0.24/9=-2/75$.

**13.** Nol.

**14.** $0.7(0.3)=0.21$.

**15.** Bila distribusi hasil tidak sesuai populasi target, rerata mendekati mean sumber bias itu, bukan otomatis target.

**16.** $1/(4\cdot2500\cdot0.01)=0.01$.

**17.** 99 persen.

**18.** [0,0.14].

**19.** Tidak; itu batas bawah, bisa lebih tinggi.

**20.** Frekuentis menetapkan parameter tetap dan data acak; posterior membutuhkan distribusi prior/likelihood yang menempatkan peluang pada hipotesis parameter.

**21.** 0.8.

**22.** $(0.8/3)/(0.8/3+0.2(2/3))=2/3$.

**23.** Confidence menyatakan cakupan prosedur pada data berulang; posterior menyatakan bobot bersyarat parameter di bawah model.

**24.** $e^{-10(2\ln2-1)}$.

**25.** 1/2.

**26.** $6/100=0.06$.

**27.** $e^{-8(1.5\ln1.5-0.5)}$.

**28.** S≤4.

**29.** $e^{-8(0.5\ln0.5+0.5)}$.

**30.** Tidak, faktorisasi seluruh produk menggunakan independensi bersama.

**31.** $0.8^5=0.32768$.

**32.** $e^{-1}$.

**33.** $0.7(0.6)=0.42$.

**34.** $e^{-0.7}$.

**35.** 0.98.

**36.** Indikator identik tidak independen; $e^{-2}$ lebih kecil dari massa nol yang benar.

**37.** Fungsi eksponensial c^x konveks karena turunan keduanya $(\ln c)^2c^x\geq0$. Tali busur 0 ke 1 adalah $1+(c-1)x$.

**38.** Batas bernilai 1 dan kejadian mencapai nol juga pasti. Ia tidak memberi batas bermakna untuk ambang positif yang berbeda.

**39.** Keduanya berhingga berdasarkan konvergensi deret pangkat 3 dan 2.

**40.** Tidak, deret pangkat 1 divergen.

**41.** Ya, deret pangkat 2.

**42.** Tidak; momen kedua deret harmonik.

**43.** 1/8.

**44.** 8 percobaan tambahan termasuk sukses.

**45.** Setidaknya 0.2, sebab hasil awal maksimum tidak mungkin dilampaui.

**46.** Tidak; distribusi waktu $1/[n(n+1)]$ adalah contoh.

**47.** Ya, deret divergen dan independensi bersama.

**48.** Tidak; deret peluang konvergen, bagian pertama Borel–Cantelli.

**49.** Kejadian gagal dapat terkait. Peluang irisan tidak selalu hasil kali marginal.

**50.** Tidak. Artinya ada tak hingga indeks tempat kejadian muncul; indeks bisa berselang atau jarang.

## Evaluasi mandiri

**E1.** Sampel n=400 indikator independen, p tidak diketahui. Beri batas peluang galat setidaknya 0.05.

**E2.** Tentukan n cukup untuk galat 0.03 dengan peluang gagal ≤0.05.

**E3.** Populasi N=20 dengan M=8 tanda, sampel n=10 tanpa pengembalian. Cari mean dan variansi rerata.

**E4.** Jelaskan makna tepat jaminan cakupan minimal 90 persen. Apakah ini menjadikan posterior p dari interval teramati minimal 90 persen?

**E5.** Dua hipotesis parameter p=1/4 dan 3/4 dengan prior 0.8 dan 0.2. Dua sukses independen bersyarat pada p. Cari posterior p=3/4.

**E6.** S jumlah 200 indikator independen dengan p=0.05. Berikan batas Markov, Chebyshev dan Chernoff untuk S≥20.

**E7.** Buktikan batas Chernoff ekor bawah untuk 0<c<1 dengan menunjukkan arah ketaksamaan yang tepat.

**E8.** Dua puluh indikator independen p=0.1. Cari peluang nol dan batas eksponensial.

**E9.** Untuk $p_n=C/n^3$, jelaskan secara rigor mengapa mean berhingga tetapi variansi tak hingga.

**E10.** Tunggu pembacaan yang melampaui pembacaan awal dari distribusi $1/[n(n+1)]$. Buktikan berhenti hampir pasti namun E[T] tak hingga.

## Pembahasan evaluasi

**E1.** $1/(4\cdot400\cdot0.0025)=1/4$.

**E2.** $\lceil1/(4\cdot0.05\cdot0.0009)\rceil=\lceil5555.555\ldots\rceil=5556$.

**E3.** Mean p=0.4. Variansi $(0.24/10)(10/19)=6/475$.

**E4.** Untuk setiap p dalam model, peluang bahwa interval acak yang dibuat dari data mencakup p setidaknya 0.9. Ini tidak memberi posterior interval teramati tanpa model prior.

**E5.** Massa hipotesis tinggi dan sukses dua kali adalah $0.2(3/4)^2=9/80$. Massa hipotesis rendah dan dua sukses $0.8(1/4)^2=1/20$. Rasio posterior $(9/80)/(13/80)=9/13$.

**E6.** μ=10, variansi 9.5. Markov 1/2; Chebyshev 9.5/100=0.095; Chernoff $e^{-10(2\ln2-1)}$.

**E7.** Untuk c antara 0 dan 1, eksponensial c^x menurun. S≤cμ menyiratkan $c^S\geq c^{c\mu}$. Markov dan batas ekspektasi dari konveksitas berlaku seperti ekor atas, sehingga batas $e^{-\mu(c\ln c-c+1)}$.

**E8.** Peluang eksak $0.9^{20}$; batas $e^{-2}$.

**E9.** E[N] adalah konstanta positif kali deret $1/n^2$, konvergen. Variansi mempunyai ekor $C(n-\mu)^2/n^3$. Untuk n≥2μ, ini paling sedikit $C/(4n)$, yang divergen.

**E10.** Dengan syarat awal n, peluang sukses percobaan tambahan $1/(n+1)>0$, sehingga proses geometrik berhenti hampir pasti dan rata-ratanya n+1. Campurkan atas n: peluang berhenti bernilai satu tetapi ekspektasi $\sum_n(n+1)/(n(n+1))=\sum_n1/n=+\infty$.

## Sumber

Eric Lehman, F. Thomson Leighton, Albert R. Meyer, *Mathematics for Computer Science*, revisi 18 Mei 2015, Bab 19 §§19.5–19.7, hlm. 803–817, keluarga masalah hlm. 818–837, termasuk ekor berat sekitar hlm. 835–836. [PDF resmi MIT OCW](https://ocw.mit.edu/courses/6-042j-mathematics-for-computer-science-spring-2015/mit6_042js15_textbook.pdf). Pernyataan cakupan pada hlm. 806 ditafsirkan sebagai batas bawah, bukan kesetaraan. Bukti konsentrasi menggunakan konveksitas, Markov, independensi bersama; ekor bawah, koreksi populasi hingga, contoh rekor dan latihan ditulis asli dengan syarat eksplisit.
