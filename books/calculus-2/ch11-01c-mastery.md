# CII 11.1 C — Evaluasi Taylor dan galat aproksimasi

Taylor polynomial adalah pendekatan lokal yang mencocokkan derivative pada sebuah titik. Ada tiga pertanyaan yang terpisah: koefisien polinomial mana yang benar, seberapa besar remainder pada interval tertentu, dan apakah limit polinomial Taylor benar-benar merepresentasikan fungsi.

## 1. Petunjuk

Empat kelompok, enam soal tiap kelompok. Nyatakan titik pusat, degree, domain, dan bound remainder. Jangan menyatakan “Taylor series converge” sebagai bukti bahwa ia sama dengan fungsi asal.

## 2. Soal utama

### A — Koefisien dan order of contact

**A1.** Cari Taylor polynomial degree tiga untuk $f(x)=e^{2x}$ berpusat di nol.

**A2.** Cari Taylor polynomial degree empat untuk $\cos x$ berpusat di nol.

**A3.** Cari Taylor polynomial degree dua untuk $\ln x$ berpusat di satu.

**A4.** Cari Taylor polynomial degree tiga untuk $f(x)=1/(1+x)$ berpusat di nol.

**A5.** Buktikan bahwa jika dua polinomial degree paling tinggi $n$ memiliki derivative orde $0,1,\ldots,n$ yang sama di $a$, keduanya identik.

**A6.** Jika $f(x)=x^4+x^5$, klasifikasikan titik nol menggunakan derivative pertama yang nonnol. Apa yang gagal jika hanya memakai second derivative test?

### B — Remainder dan toleransi

**B1.** Nyatakan Taylor formula dengan integral remainder untuk degree $n$ dan syarat $C^{n+1}$.

**B2.** Dengan polynomial degree dua untuk $e^x$ berpusat di nol, beri bound galat pada $|x|\le0.1$, gunakan $e^{0.1}\lt 2$.

**B3.** Gunakan Taylor polynomial degree tiga $\sin x$ untuk memperkirakan $\sin(0.2)$ dan beri bound Lagrange.

**B4.** Perkirakan $\cos(0.3)$ menggunakan polynomial degree empat, pilih bound menggunakan derivative orde lima paling tinggi satu.

**B5.** Tentukan degree $n$ yang cukup untuk Taylor $e^x$ di $0$ pada $|x|\le1/2$ agar galat absolut di bawah $10^{-4}$, dengan bound $e^{1/2}\lt 2$.

**B6.** Untuk $\ln(1+x)$ pada $|x|\le1/4$, beri bound Lagrange polynomial degree dua sekitar nol dengan menggunakan maksimum derivative orde tiga pada interval.

### C — Finite series dan limit

**C1.** Buktikan finite geometric formula untuk $1/(1+x)$ dan remainder eksaknya.

**C2.** Gunakan finite geometric identity untuk menurunkan pendekatan $\arctan x=x-x^3/3+x^5/5+\text{remainder}$, dan bound remainder untuk $|x|\le1$.

**C3.** Berapa banyak suku pertama alternating series $\arctan1$ yang cukup agar bound galat $\pi=4\arctan1$ kurang dari $1/100$?

**C4.** Hitung $\lim_{x\to0}\frac{e^x-1-x}{x^2}$ dengan Taylor remainder.

**C5.** Hitung $\lim_{x\to0}\frac{\sin x-x}{x^3}$.

**C6.** Cari expansion degree tiga dari $e^x\cos x$ sekitar nol, dengan perkalian truncations yang sah.

### D — Approximation versus representation

**D1.** Contoh $f(x)=e^{-1/x^2}$ untuk $x\ne0$, $f(0)=0$. Buktikan bahwa $f$ kontinu di nol dan $f'(0)=0$.

**D2.** Jelaskan mengapa seluruh derivative $f^{(n)}(0)$ dari fungsi D1 nol, walaupun fungsi tidak identik nol di lingkungan mana pun.

**D3.** Buktikan bahwa Taylor series $e^x$ sama dengan $e^x$ untuk setiap real $x$ menggunakan remainder.

**D4.** Buktikan Taylor representation $\sin x$ pada seluruh real dengan argumentasi Lagrange.

**D5.** Berikan contoh pendekatan Taylor yang degree-nya ditambah tetapi galat aktual tidak menjadi lebih kecil pada suatu titik.

**D6.** Nyatakan perbedaan antara bound remainder uniform di interval dan bound pada satu titik. Mengapa hal ini berguna dalam pertukaran limit pada bab berikutnya?

## 3. Tantangan opsional

**T1.** Turunkan Taylor integral remainder via integrasi parsial induktif, untuk $x$ di kedua sisi $a$.

**T2.** Buktikan Taylor Lagrange remainder melalui Rolle berulang, dengan menyatakan hipotesis dan tempat $\xi$.

**T3.** Jika $f(x)-P_n(x)=o(|x-a|^n)$ dan $P_n$ berderajat paling tinggi $n$, buktikan uniqueness dari polynomial dengan properti tersebut. Jelaskan hubungan dengan Taylor polynomial ketika $f$ memenuhi regularitas yang cukup.

**T4.** Temukan pendekatan degree empat untuk $\sqrt{1+x}$ sekitar nol dan bound galat pada $|x|\le1/4$. Gunakan derivative kelima secara eksplisit.

## 4. Pembahasan A

**A1.** $f^{(k)}(0)=2^k$. Taylor degree tiga:

```math
P_3(x)=1+2x+2x^2+\frac43x^3.
```

Koefisien $2^k/k!$.

**A2.** Derivative odd di nol nol, derivative orde dua minus satu dan empat satu. Hasil $1-x^2/2+x^4/24$.

**A3.** $f(1)=0$, $f'(1)=1$, $f''(1)=-1$. Maka

```math
P_2(x)=(x-1)-\frac12(x-1)^2.
```

Domain fungsi $x\gt 0$; approximation dibaca dekat satu.

**A4.** $f^{(k)}(x)=(-1)^k k!/(1+x)^{k+1}$. Maka $P_3=1-x+x^2-x^3$. Domain asli $x\ne-1$.

**A5.** Selisih dua polynomial mempunyai Taylor coefficients di $a$ semua nol sampai orde $n$. Setiap polynomial degree paling tinggi $n$ sama persis dengan ekspansinya di basis $1,(x-a),\ldots,(x-a)^n$. Jadi selisih identik nol.

**A6.** Derivative pertama nonnol pada orde empat; koefisien $x^4$ positif. Untuk $|x|\lt 1$, $f(x)=x^4(1+x)\ge0$, equality hanya nol. Jadi minimum lokal ketat. Second derivative di nol nol, sehingga test orde dua inconclusive; tidak boleh menyimpulkan bahwa tidak ada extremum.

## 5. Pembahasan B

**B1.** Jika $f\in C^{n+1}$ pada interval yang memuat $a,x$, formula

```math
f(x)=\sum_{k=0}^n\frac{f^{(k)}(a)}{k!}(x-a)^k+
\frac1{n!}\int_a^x f^{(n+1)}(t)(x-t)^n\,dt.
```

Integral berorientasi, sehingga juga berlaku jika $x\lt a$.

**B2.** $P_2=1+x+x^2/2$. Lagrange remainder $|R_2(x)|\le M_3|x|^3/3!$ dengan $M_3\le e^{0.1}\lt 2$. Maka bound $2(0.1)^3/6=1/3000$.

**B3.** $P_3(x)=x-x^3/6$. Pada $x=0.2=1/5$, nilai $1/5-1/750=149/750$. Derivative orde empat sin, magnitude paling tinggi satu, sehingga bound $|x|^4/24=1/15000$. Suku orde lima bisa memberi bound lebih tajam karena polynomial degree empat sama, tetapi bound ini cukup.

**B4.** $P_4(0.3)=1-0.09/2+0.0081/24=0.9553375$. Karena derivative orde lima magnitude paling tinggi satu, bound $0.3^5/120=0.00002025$. Dapat lebih tajam dengan orde enam, tetapi soal meminta orde lima.

**B5.** Bound $2(1/2)^{n+1}/(n+1)!$. Untuk $n=4$, bound $2/(32\cdot120)=1/1920$ masih lebih besar dari $10^{-4}$. Untuk $n=5$, bound $2/(64\cdot720)=1/23040\lt 10^{-4}$. Jadi degree lima cukup menurut bound yang dipilih.

**B6.** $f'''(x)=2/(1+x)^3$. Pada $[-1/4,1/4]$, maksimum absolut $2/(3/4)^3=128/27$. $P_2=x-x^2/2$, Lagrange memberi

```math
|R_2(x)|\le\frac{128}{27}\frac{(1/4)^3}{6}=\frac1{81}.
```

## 6. Pembahasan C

**C1.** Untuk $x\ne-1$,

```math
\frac1{1+x}=\sum_{k=0}^n(-x)^k+\frac{(-x)^{n+1}}{1+x}.
```

Kalikan dengan $1+x$ dan telescoping membuktikan identitas. Remainder exact adalah suku terakhir, valid finite tanpa perlu $|x|\lt 1$ (kecuali pole), walaupun menuju nol hanya pada kondisi tertentu.

**C2.** Terapkan geometric identity pada $1/(1+t^2)$ hingga suku $t^4$:

```math
\frac1{1+t^2}=1-t^2+t^4-\frac{t^6}{1+t^2}.
```

Integralkan dari nol ke $x$. Remainder $-\int_0^x t^6/(1+t^2)dt$. Karena denominator paling sedikit satu, absolute bound $|x|^7/7$ pada seluruh real, khususnya $|x|\le1$. Tanda integral berubah untuk $x\lt 0$, tetapi absolute bound tetap.

**C3.** Ekspansi $\arctan1=\sum_{k=0}^{\infty}(-1)^k/(2k+1)$, remainder setelah $N$ suku paling tinggi $1/(2N+1)$. Galat estimasi $\pi$ paling tinggi $4/(2N+1)$. Agar kurang dari $1/100$, perlu $2N+1\gt 400$, jadi $N=200$ cukup.

**C4.** Taylor $e^x=1+x+x^2/2+O(|x|^3)$ dekat nol. Bagi numerator oleh $x^2$; remainder $O(|x|)$ menuju nol. Limit $1/2$.

**C5.** $\sin x=x-x^3/6+O(|x|^5)$ dekat nol. Bagi $x^3$, error $O(x^2)\to0$. Limit $-1/6$.

**C6.** Gunakan $e^x=1+x+x^2/2+x^3/6+O(x^4)$, $\cos x=1-x^2/2+O(x^4)$. Perkalian dan buang suku degree lebih dari tiga serta kumpulkan bound:

```math
e^x\cos x=1+x-\frac{x^3}{3}+O(x^4).
```

Suku degree dua saling batal.

## 7. Pembahasan D

**D1.** Karena $1/x^2\to+\infty$ saat $x\to0$, $e^{-1/x^2}\to0$, jadi kontinu. Derivative di nol ditentukan oleh

```math
\lim_{h\to0}\frac{e^{-1/h^2}}h=0.
```

Absolute value $\le (1/|h|)e^{-1/h^2}\to0$, karena dengan $t=1/h^2$, pangkat $\sqrt t$ dikalahkan eksponensial.

**D2.** Untuk $x\ne0$, setiap derivative berwujud polynomial dalam $1/x$ dikali $e^{-1/x^2}$. Ini dibuktikan induksi menggunakan aturan produk: turunan polynomial dalam $1/x$ tetap polynomial dalam $1/x$, dan derivative exponent menambah faktor $2/x^3$. Setiap bentuk tersebut, bahkan setelah dibagi $x$, menuju nol di nol karena eksponensial mengalahkan setiap pangkat. Induksi melalui definisi turunan di nol memberi seluruh derivative bernilai nol dan kontinu di sana. Semua Taylor polynomials nol, tetapi $f(x)\gt 0$ untuk $x\ne0$. Maka Taylor series converge ke nol, bukan merepresentasikan $f$ pada lingkungan nol.

**D3.** Untuk setiap fixed real $x$, Lagrange bound

```math
|R_n(x)|\le e^{|x|}\frac{|x|^{n+1}}{(n+1)!}.
```

Factorial mengalahkan pangkat eksponensial dengan base tetap $|x|$, sehingga remainder menuju nol. Ini membuktikan $e^x=\sum_{k=0}^\infty x^k/k!$ untuk semua real, tidak sekadar mendapatkan koefisien.

**D4.** Setiap derivative $\sin$ bernilai absolut paling tinggi satu di seluruh real. Maka $|R_n(x)|\le |x|^{n+1}/(n+1)!\to0$. Koefisien genap nol dan odd alternating, sehingga $\sin x=\sum_{k=0}^\infty(-1)^kx^{2k+1}/(2k+1)!$.

**D5.** Ambil $f(x)=1/(1+x)$ sekitar nol dan titik $x=2$. Polynomial degree nol $P_0=1$, galat $|1/3-1|=2/3$. Degree satu $P_1=1-x=-1$ di titik dua, galat $|1/3-(-1)|=4/3$, lebih besar. Titik dua berada di luar radius Taylor convergence; finite polynomial tetap terdefinisi, tetapi menambah degree tidak menjamin improvement. Bahkan pada interval convergence, tidak semua fungsi/degree mempunyai monotone error; klaim perlu bound atau proof spesifik.

**D6.** Bound satu titik dapat bergantung pada $x$ tanpa kontrol untuk titik lain. Uniform bound memberi satu $B_n$ yang berlaku bagi semua $x$ dalam interval/titik domain, dan $B_n\to0$ memastikan supremum error menuju nol. Ini penting untuk menukar limit dengan integral atau menjaga kontinuitas; bab selanjutnya membuktikan teorema uniform secara eksplisit.

## 8. Pembahasan tantangan

**T1.** Mulai dari integral remainder orde nol,

```math
f(x)=f(a)+\int_a^x f'(t)dt.
```

Untuk $n\ge1$, dari bentuk remainder sebelumnya $\frac1{(n-1)!}\int_a^x f^{(n)}(t)(x-t)^{n-1}dt$, lakukan parts dengan primitif kernel $-(x-t)^n/n$. Suku batas di $t=x$ nol; di $t=a$ muncul $f^{(n)}(a)(x-a)^n/n!$. Sisa integral $\frac1{n!}\int_a^x f^{(n+1)}(t)(x-t)^n dt$. Dengan induksi formula terbukti. FTC dan parts berlaku pada oriented definite integral, jadi tidak perlu mengasumsikan $x\gt a$.

**T2.** Bila $x\ne a$, definisikan $R=f(x)-P_n(x)$ dan fungsi bantu

```math
H(t)=f(t)-P_n(t)-R\frac{(t-a)^{n+1}}{(x-a)^{n+1}}.
```

$H(x)=0$, dan $H(a)=H'(a)=\cdots=H^{(n)}(a)=0$. Dengan $f$ $C^{n+1}$ pada interval yang memuat $a,x$ (cukup untuk Rolle), terapkan Rolle berulang dari nol berkelipatan di $a$ dan nol di $x$. Ada $\xi$ di antara keduanya dengan $H^{(n+1)}(\xi)=0$. Karena turunan degree $n$ polynomial nol di orde $n+1$,

```math
0=f^{(n+1)}(\xi)-R\frac{(n+1)!}{(x-a)^{n+1}}.
```

Maka $R=f^{(n+1)}(\xi)(x-a)^{n+1}/(n+1)!$. Jika $x=a$, remainder nol. Ini Lagrange remainder.

**T3.** Jika dua polynomial $P,Q$ degree paling tinggi $n$ keduanya memberikan error $o(|x-a|^n)$, selisih juga $o(|x-a|^n)$. Andaikan $P-Q$ memiliki suku nonnol terendah degree $j\le n$, koefisien $c\ne0$. Maka

```math
\frac{P(x)-Q(x)}{(x-a)^j}\longrightarrow c\ne0.
```

Tetapi little-o degree $n$ mengharuskan ruas itu menuju nol, bahkan jika $j=n$. Kontradiksi. Jadi unik. Jika $f\in C^n$ dekat $a$, Taylor Peano remainder $o(|x-a|^n)$ dapat diperoleh melalui continuity derivative orde $n$ dan integral remainder orde $n-1$ setelah mengurangkan suku orde $n$ (untuk $n=0$, continuity cukup). Maka polynomial yang unik ialah Taylor polynomial.

**T4.** Derivative berurutan dari $f(x)=(1+x)^{1/2}$ memberi coefficient

```math
P_4(x)=1+\frac x2-\frac{x^2}{8}+\frac{x^3}{16}-\frac{5x^4}{128}.
```

Derivative kelima $f^{(5)}(x)=105(1+x)^{-9/2}/32$ (produk $1/2,-1/2,-3/2,-5/2,-7/2$ memberi positif). Pada $|x|\le1/4$, maksimum absolute $\frac{105}{32}(4/3)^{9/2}$. Maka

```math
|R_4(x)|\le\frac{105}{32}\left(\frac43\right)^{9/2}
\frac{(1/4)^5}{120}.
```

Ini bound uniform, tidak mengasumsikan infinite binomial expansion untuk fungsi akar.

## 9. Gerbang penguasaan dan sumber

Target 77/96 poin dan 17/24 setiap kelompok. Jika salah pada remainder, jangan mengganti bukti dengan pernyataan bahwa “degree tinggi pasti lebih akurat”. Ulangi teorema dan interval tempat derivative bounded.

Kredit R4 Spivak Ch20 hlm.411–441, terutama formula Taylor dan remainder, serta Ch24 hlm.499–525 untuk batas representation; R6 Zegarelli Ch13 hlm.283–304; R7 Courant–Robbins VIII Supplement §3 hlm.472–482. Semua evaluasi dan pembahasan orisinal. Power series formal dan pertukaran limit akan ditangani sistematis setelah uniform convergence.
