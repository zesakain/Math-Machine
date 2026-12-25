# Bab 12.1 C — Evaluasi konvergensi seragam

Konvergensi pada setiap titik tidak cukup untuk menjaga seluruh sifat fungsi. Pada bab ini kita telah membedakan dua urutan kuantifier dan belajar mengapa estimasi uniform memungkinkan pertukaran limit dengan operasi tertentu.

## 1. Petunjuk

Empat kelompok, masing-masing lima soal. Untuk soal limit fungsi, sebutkan domain. Untuk uniform convergence, periksa apakah satu indeks ambang dapat bekerja untuk semua titik. Pada pertukaran integral/turunan, nyatakan teorema lengkap yang digunakan.

## 2. Soal utama

### A — Pointwise dan uniform

**A1.** Tentukan pointwise limit $f_n(x)=x^n$ pada $[0,1]$. Apakah uniform?

**A2.** Tentukan apakah $f_n(x)=x^n$ uniform pada $[0,r]$ dengan $0\lt r\lt 1$.

**A3.** Untuk $f_n(x)=\sin(nx)/n$ pada seluruh real, buktikan uniform convergence.

**A4.** Untuk $f_n(x)=nx/(1+nx)$ pada $[0,1]$, temukan pointwise limit dan buktikan bukan uniform.

**A5.** Tuliskan negasi definisi uniform convergence $f_n\to f$ dan jelaskan bedanya dengan negasi pointwise convergence.

### B — Kontinuitas, integral dan derivative

**B1.** Buktikan uniform limit dari fungsi kontinu pada domain $D\subseteq\mathbb R$ kontinu relatif domain.

**B2.** Jika $f_n$ Riemann-integrable pada $[a,b]$ dan uniform converge ke $f$, buktikan $\int_a^b f_n\to\int_a^b f$, termasuk alasan $f$ integrable.

**B3.** Berikan barisan fungsi kontinu pada $[0,1]$, pointwise menuju nol, tetapi integral setiap suku sama dengan satu (atau suatu konstanta nonnol).

**B4.** Jika $f_n(x)=\sin(nx)/n$, jelaskan mengapa uniform convergence tidak menjamin derivative converge ke derivative limit.

**B5.** Nyatakan kondisi derivative uniform plus convergence di satu titik yang menjamin fungsi limit differentiable; berikan outline bukti.

### C — Cauchy, M-test dan Dini

**C1.** Buktikan uniform Cauchy criterion untuk sequence fungsi real bounded pada domain tetap $D$.

**C2.** Gunakan M-test untuk $\sum_{n=1}^\infty\frac{\cos(nx)}{n^2}$ pada seluruh real.

**C3.** Apakah M-test berlaku langsung untuk $\sum_{n=1}^\infty x^n$ pada $[0,1)$? Bagaimana pada $[0,r]$ dengan $r\lt 1$?

**C4.** Nyatakan dan buktikan Dini's theorem untuk sequence fungsi kontinu monoton menurun pointwise menuju fungsi kontinu pada interval kompak.

**C5.** Mengapa Dini tidak dapat diterapkan pada $x^n$ di $[0,1]$ walaupun sequence menurun pointwise?

### D — Aproksimasi dan batas teorema

**D1.** Berikan contoh step function yang mendekati fungsi kontinu $f(x)=x^2$ secara uniform pada $[0,1]$, dan bound error.

**D2.** Apakah limit uniform fungsi step harus continuous? Berikan counterexample.

**D3.** Fungsi $f_n(x)=\sqrt{x^2+1/n}$ pada $[-1,1]$. Buktikan uniform convergence ke $|x|$. Mengapa limit tidak differentiable di nol walaupun setiap $f_n$ differentiable?

**D4.** Jelaskan bagaimana staircase polygon dapat converge secara uniform ke diagonal, tetapi panjang-panjangnya tidak converge ke panjang diagonal.

**D5.** Jika $f=\sum f_n$ merupakan series fungsi kontinu yang satisfy M-test, mengapa $f$ kontinu? Apakah ini menjamin $f$ differentiable di setiap titik?

## 3. Tantangan opsional

**T1.** Buktikan uniform convergence dan continuity dari $F(x)=\sum_{n=0}^\infty2^{-n}\cos(3^n x)$, kemudian jelaskan mengapa derivative series tidak boleh dipertukarkan semata-mata karena convergence fungsi. Anda tidak perlu membuktikan nowhere differentiability pada contoh ini.

**T2.** Buktikan teorema derivative uniform secara penuh: $f_n\in C^1[a,b]$, $f_n(x_0)$ converge di suatu titik, $f_n'$ uniform converge ke $g$. Tentukan limit $f$ dan derivative.

**T3.** Buktikan limit uniform Riemann-integrable functions integrable menggunakan Darboux upper/lower sums, kemudian bound integral error.

**T4.** Buktikan Dini untuk interval kompak dengan argumen subsequence contradiction alternatif terhadap finite open cover. Jelaskan mengapa compactness esensial dengan contoh pada interval terbuka.

## 4. Pembahasan A

**A1.** Jika $0\le x\lt 1$, $x^n\to0$; pada $x=1$, nilainya selalu satu. Jadi limit $f$ nol di $[0,1)$ dan satu di ujung. Uniform convergence gagal karena $\sup_{x\in[0,1]}|f_n(x)-f(x)|=1$ (supremum didekati dari kiri, tidak perlu attained). Juga karena uniform limit fungsi kontinu harus kontinu, sedangkan $f$ jump di satu.

**A2.** Untuk $0\le x\le r$, $0\le x^n\le r^n\to0$. Satu bound bekerja pada seluruh interval. Maka uniform.

**A3.** $|\sin(nx)/n|\le1/n$ untuk semua real $x$. Pilih $N\gt 1/\epsilon$, sehingga error di seluruh domain kurang dari $\epsilon$ ketika $n\ge N$. Uniform limit nol.

**A4.** Di $x=0$, $f_n(0)=0$. Untuk $x\gt 0$, $f_n(x)\to1$. Ambil $x_n=1/n$; $f_n(x_n)=1/2$ tetapi limit function pada titik itu satu. Maka error minimal $1/2$ untuk setiap $n$, bukan uniform. Titik saksi boleh bergantung pada $n$.

**A5.** Uniform convergence: untuk setiap $\epsilon\gt 0$ ada $N$ sehingga semua $n\ge N$ dan semua $x\in D$ memenuhi $|f_n(x)-f(x)|\lt \epsilon$. Negasi: ada $\epsilon_0\gt 0$ sehingga untuk setiap $N$ terdapat $n\ge N$ dan $x\in D$ dengan error paling sedikit $\epsilon_0$. Pada pointwise convergence, $N$ boleh bergantung pada $x$; kegagalannya membutuhkan satu titik tetap tempat convergence gagal. Nonuniformity bisa terjadi walaupun tidak ada titik tetap yang gagal converge.

## 5. Pembahasan B

**B1.** Untuk $x_0\in D$ dan $\epsilon\gt 0$, pilih satu indeks besar $N$ sehingga seluruh error $|f_N(x)-f(x)|\lt \epsilon/3$. Karena $f_N$ kontinu di $x_0$, ada $\delta\gt 0$ dengan $|f_N(x)-f_N(x_0)|\lt \epsilon/3$ bagi $x\in D$ dekat $x_0$. Ketaksamaan segitiga tiga suku memberi

```math
|f(x)-f(x_0)|\le |f(x)-f_N(x)|+|f_N(x)-f_N(x_0)|+|f_N(x_0)-f(x_0)|\lt \epsilon.
```

Jadi $f$ kontinu relatif domain.

**B2.** Pilih satu $N$ dengan supremum error $\eta$ kecil. Pada setiap subinterval, oscillation $f$ paling tinggi oscillation $f_N$ ditambah $2\eta$. Karena $f_N$ integrable, pilih partisi dengan Darboux gap kecil. Maka gap $f$ dapat dibuat sekecil yang diinginkan, yang membuktikan integrable. Selanjutnya

```math
\left|\int_a^bf_n-\int_a^bf\right|
\le(b-a)\sup_{x\in[a,b]}|f_n(x)-f(x)|\to0.
```

**B3.** Untuk $n\ge2$, ambil fungsi triangular berbentuk

```math
f_n(x)=n\max\{1-|nx-1|,0\},\qquad 0\le x\le1.
```

Support $[0,2/n]$, tinggi $n$, luas $\frac12(2/n)n=1$. Pada $x=0$ nilainya nol, dan setiap fixed $x\gt 0$ akhirnya keluar dari support. Jadi pointwise menuju nol tetapi integrals tetap satu. Bukan uniform.

**B4.** $f_n$ uniform menuju nol (A3), derivative limit function adalah nol. Namun $f_n'(x)=\cos(nx)$; di nol nilainya satu untuk semua $n$. Jadi tidak converge ke derivative limit bahkan di titik itu. Syarat uniform convergence derivative belum dipenuhi.

**B5.** Misalkan $f_n\in C^1[a,b]$, $f_n(x_0)$ converge ke $c$, dan $f_n'$ uniform converge ke $g$. Uniform limit $g$ kontinu. Dari FTC, $f_n(x)=f_n(x_0)+\int_{x_0}^x f_n'(t)dt$. Bound integral uniform memberi $f_n\to f$ secara uniform dengan $f(x)=c+\int_{x_0}^xg$. FTC kemudian memberi $f'=g$. Lihat T2 untuk bound lengkap.

## 6. Pembahasan C

**C1.** Jika $f_n\to f$ uniform, ketaksamaan segitiga memberi $\sup|f_m-f_n|\le\sup|f_m-f|+\sup|f_n-f|\to0$ untuk $m,n$ besar. Sebaliknya, uniform Cauchy memberi untuk setiap fixed $x$, sequence $f_n(x)$ Cauchy dalam real dan punya limit $f(x)$. Untuk setiap $\epsilon\gt 0$, pilih $N$ supaya seluruh pasangan indeks $m,n\ge N$ dan seluruh titik memiliki $|f_m(x)-f_n(x)|\lt \epsilon/2$. Ambil $m\to\infty$ pada setiap titik: $|f(x)-f_n(x)|\le\epsilon/2\lt \epsilon$ untuk semua $x$. Maka uniform.

**C2.** $|\cos(nx)/n^2|\le1/n^2$ bagi semua $x$. Deret pembanding converge. M-test memberi absolute pointwise convergence dan uniform convergence pada seluruh real. Tidak menyatakan derivative series uniform.

**C3.** Pada $[0,1)$, $\sup x^n=1$, sehingga M-test menggunakan supremum memberi $\sum1$ diverge dan tidak membuktikan uniformity. Bahkan geometric sum $1/(1-x)$ tidak dapat memiliki remainder uniform kecil saat $x\to1^-$. Pada $[0,r]$, bound $r^n$ summable, sehingga M-test berlaku.

**C4.** Jika $f_n$ kontinu dan menurun pointwise ke $f$ kontinu pada $[a,b]$, maka $g_n=f_n-f\ge0$ kontinu dan menurun menuju nol. Untuk fixed $\epsilon\gt 0$, himpunan $U_n=\{x:g_n(x)\lt \epsilon\}$ relatif terbuka, meningkat terhadap $n$, dan union mencakup interval dari pointwise convergence. Compactness memberi finite subcover. Karena $U_n$ nested, satu $U_N$ dengan indeks terbesar mencakup seluruh interval. Maka $g_n(x)\lt \epsilon$ untuk semua $x$ dan $n\ge N$, yaitu uniform. Untuk sequence increasing, gunakan $-f_n$.

**C5.** Pointwise limit $x^n$ di $[0,1]$ tidak kontinu di satu. Hipotesis Dini tentang kontinuitas limit gagal. Monotonicity saja tidak cukup.

## 7. Pembahasan D

**D1.** Bagi $[0,1]$ menjadi $n$ subinterval sama. Definisikan $s_n(x)=(k/n)^2$ untuk $k/n\le x\lt (k+1)/n$; beri $s_n(1)=1$. Karena $|x^2-(k/n)^2|=|x-k/n||x+k/n|\le2/n$, supremum error menuju nol.

**D2.** Tidak. Ambil sequence konstan $s_n=s$ dengan $s$ step function yang memiliki jump, misalnya $s(x)=0$ untuk $x\lt 1/2$, satu untuk $x\ge1/2$. Uniform converge ke dirinya, yang tidak kontinu. Teorema uniform limit continuous mensyaratkan semua approximants kontinu, bukan step function.

**D3.** Gunakan

```math
0\le\sqrt{x^2+1/n}-|x|
=\frac{1/n}{\sqrt{x^2+1/n}+|x|}
\le\frac1{\sqrt n}.
```

Maka uniform. Setiap $f_n$ smooth karena denominator derivative tidak nol. Limit $|x|$ mempunyai left derivative minus satu dan right derivative satu di nol, jadi tidak differentiable. Uniform function convergence saja tidak menjaga derivative.

**D4.** Tangga pada unit square dapat diparameterisasi sehingga posisinya berjarak paling tinggi $O(1/n)$ dari diagonal pada setiap parameter; maka posisi converge uniform ke diagonal. Setiap staircase mempunyai total horizontal length satu dan vertical length satu, sehingga panjang dua. Diagonal panjang $\sqrt2$. Fungsi length tidak continuous terhadap uniform convergence posisi saja; perubahan arah/velocity memerlukan kontrol tambahan.

**D5.** M-test memberi uniform convergence dari partial sums kontinu. B1 memberi limit kontinu. Differentiability memerlukan kontrol derivative atau argumen khusus; continuous nowhere differentiable functions dapat muncul dari series kontinu yang converge uniform. Tidak bisa menurunkan termwise derivative hanya karena M-test berlaku untuk fungsi itu sendiri.

## 8. Pembahasan tantangan

**T1.** Karena $|2^{-n}\cos(3^nx)|\le2^{-n}$, deret pembanding geometric converge. M-test memberi uniform convergence di seluruh real. Setiap partial sum kontinu, sehingga limit kontinu. Derivative term adalah $-(3/2)^n\sin(3^nx)$, yang tidak mempunyai bound summable sederhana dan bahkan magnitudenya dapat tumbuh. Maka teorema pertukaran derivative tidak dapat diterapkan dari proof function convergence tadi. Keberadaan derivative limit function adalah pertanyaan terpisah; tidak dibuktikan di sini.

**T2.** Ambil $c=\lim f_n(x_0)$, $g=\lim f_n'$ uniform. Karena $f_n'$ kontinu, $g$ kontinu. FTC:

```math
f_n(x)=f_n(x_0)+\int_{x_0}^x f_n'(t)dt.
```

Definisikan $f(x)=c+\int_{x_0}^xg(t)dt$. Maka

```math
|f_n(x)-f(x)|\le|f_n(x_0)-c|+
(b-a)\sup_{t\in[a,b]}|f_n'(t)-g(t)|.
```

Ruas kanan menuju nol dan independen dari $x$. Jadi uniform convergence, serta $f'=g$ oleh FTC. Kondisi convergence di satu titik penting: sequence constant functions $f_n(x)=n$ memiliki derivative uniform nol tetapi fungsi tidak converge.

**T3.** Untuk $\epsilon\gt 0$, pilih $f_N$ dengan $\sup|f-f_N|\lt \epsilon/(4(b-a))$ (jika $b\gt a$). Fungsi $f$ bounded karena $f_N$ bounded. Untuk suatu subinterval, $\sup f\le\sup f_N+\eta$, $\inf f\ge\inf f_N-\eta$. Jadi Darboux gap dari $f$ pada partisi $P$ tidak lebih dari gap $f_N$ ditambah $2\eta(b-a)\lt \epsilon/2$. Pilih partisi yang membuat gap $f_N\lt \epsilon/2$. Maka gap $f\lt \epsilon$ dan $f$ Riemann-integrable. Jika $a=b$, integrals nol. Selanjutnya inequality integral error seperti B2 membuktikan convergence.

**T4.** Misalkan $f_n\downarrow f$ pointwise dan semua kontinu, dengan compact domain $[a,b]$. Jika convergence tidak uniform, ada $\epsilon_0\gt 0$, indeks makin besar $n_j$ dan titik $x_j$ dengan $f_{n_j}(x_j)-f(x_j)\ge\epsilon_0$. BW memberi subsequence $x_j\to x\in[a,b]$. Untuk setiap fixed $m$, jika $n_j\ge m$, monotonicity memberi $f_m(x_j)-f(x_j)\ge\epsilon_0$. Ambil limit subsequence, kontinuitas $f_m,f$ memberi $f_m(x)-f(x)\ge\epsilon_0$ untuk setiap $m$. Bertentangan dengan pointwise convergence di $x$.

Tanpa compactness, ambil $f_n(x)=x^n$ pada $(0,1)$, turun pointwise ke nol yang kontinu pada domain terbuka. Supremum error satu, tidak uniform. Titik yang mendekati satu berada di luar domain limit point yang diperlukan.

## 9. Gerbang penguasaan dan sumber

Target 64/80 dan 14/20 tiap kelompok. Jika gagal membedakan pointwise dan uniform, tulis ulang kuantifier tanpa formula terlebih dahulu. Jika ingin memindahkan derivative, tunjukkan hipotesis derivative convergence atau bukti lain.

Kredit utama R4 Michael Spivak Ch24 pp499–525 actual source, dengan fondasi CI uniform continuity dan R4 Ch22 sequential completeness yang telah dipelajari. Semua latihan dan solusi orisinal, termasuk counterexamples atas batas theorem. Deret pangkat akan memakai uniform convergence pada compact subinterval, bukan otomatis boundary.
