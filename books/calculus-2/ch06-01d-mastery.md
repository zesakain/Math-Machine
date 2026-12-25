# Bab 6.1 D — Evaluasi integral tak wajar dan integral khusus

Pada integral tentu biasa, FTC memberikan cara hitung. Pada integral tak wajar, kita harus terlebih dahulu memeriksa limit pada titik yang hilang atau batas takhingga. Antiturunan yang benar tidak cukup untuk menyatakan integral konvergen.

## 1. Petunjuk

Empat kelompok, masing-masing enam soal. Pada setiap soal improper, tulis limit yang sesuai. Jika ada dua titik singular, jangan satukan limit sebelum memeriksa keduanya. Penilaian empat poin per soal: definisi limit/domain, metode, hasil, dan pengecekan convergence.

## 2. Soal utama

### A — Definisi dan p-test

**A1.** Tentukan keberadaan dan nilai $\int_2^\infty x^{-3}dx$.

**A2.** Tentukan keberadaan dan nilai $\int_0^2 x^{-1/2}dx$.

**A3.** Tentukan keberadaan $\int_0^1 x^{-3/2}dx$.

**A4.** Tentukan keberadaan dan nilai $\int_{-\infty}^\infty \frac{dx}{1+x^2}$, dengan pemisahan kedua ekor.

**A5.** Apakah $\int_{-2}^2x^{-3}dx$ konvergen? Apa arti principal value jika memakai pemotongan simetris?

**A6.** Hitung $\int_0^3 \frac{dx}{|x-1|^{2/3}}$, bila konvergen.

### B — Perbandingan dan pembatalan osilasi

**B1.** Buktikan $\int_1^\infty dx/(x^2+3)$ konvergen tanpa menghitung antiturunan.

**B2.** Tentukan keberadaan $\int_1^\infty\frac{x^2}{x^3+1}dx$ dengan limit comparison.

**B3.** Buktikan $\int_0^1 \frac{e^{-x}}{\sqrt x}dx$ konvergen melalui perbandingan.

**B4.** Buktikan $\int_1^\infty \cos x/x\,dx$ konvergen melalui parts, termasuk limit suku batas.

**B5.** Buktikan $\int_1^\infty |\cos x|/x\,dx$ divergen dengan subinterval yang nilai mutlak cosine dibatasi dari bawah.

**B6.** Jika integral $\int_1^\infty |f(x)|dx$ konvergen, mengapa $\int_1^\infty f(x)dx$ juga konvergen? Jelaskan dengan Cauchy criterion.

### C — Weighted estimates, Gamma dan simetri

**C1.** Untuk $f(x)=x$ pada $[0,1]$ dan bobot positif $w(x)=2x+1$, hitung $\int_0^1wf/\int_0^1w$. Periksa berada di antara min dan max $f$.

**C2.** Buktikan formula finite summation by parts:

```math
\sum_{k=1}^n a_k b_k
=A_n b_n+\sum_{k=1}^{n-1}A_k(b_k-b_{k+1}),
\qquad A_k=\sum_{j=1}^ka_j.
```

**C3.** Definisikan $K_\epsilon(x)=1/(2\epsilon)$ pada $|x|\lt \epsilon$ dan nol selainnya. Buktikan $\int_\mathbb R K_\epsilon=1$ serta untuk $f$ kontinu di nol, $\int K_\epsilon(x)f(x)dx\to f(0)$.

**C4.** Buktikan bahwa $J=\int_0^{\pi/2}\ln(\sin x)dx$ konvergen, dengan perkiraan dekat nol dan kontinuitas di ujung lain.

**C5.** Gunakan substitusi $x\mapsto\pi/2-x$, identitas $2\sin x\cos x=\sin2x$ dan simetri untuk menemukan nilai $J$.

**C6.** Buktikan $\Gamma(s+1)=s\Gamma(s)$ untuk $s\gt 0$, dengan $\Gamma(s)=\int_0^\infty t^{s-1}e^{-t}dt$. Hitung $\Gamma(5)$.

### D — Frullani, Wallis dan operasi improper

**D1.** Untuk $a,b\gt 0$, hitung $\int_0^\infty(e^{-ax}-e^{-bx})/x\,dx$ menggunakan formula Frullani atau limit parameter yang sah.

**D2.** Tunjukkan bahwa dalam D1, masing-masing integral $\int_0^\infty e^{-ax}/x\,dx$ divergen dekat nol; mengurangkan dua integral divergen tidak sah.

**D3.** Turunkan recurrence Wallis $W_n=\int_0^{\pi/2}\sin^n x\,dx$, untuk integer $n\ge2$.

**D4.** Hitung $W_2,W_3,W_4$, dan periksa urutannya.

**D5.** Hitung $\int_0^\infty x^2e^{-x}dx$ melalui Gamma atau parts dua kali, menyatakan limit batas.

**D6.** Hitung $\int_0^\infty \frac{2x}{(1+x^2)^2}dx$ melalui substitusi dengan limit hingga terlebih dahulu.

## 3. Tantangan opsional

**T1.** Buktikan p-test pada $\int_0^1 x^{-p}dx$ dan $\int_1^\infty x^{-p}dx$ untuk semua real $p$, termasuk $p=1$.

**T2.** Buktikan versi Dirichlet integral: jika $F(t)=\int_a^t f(x)dx$ terbatas dan $g$ positif menurun menuju nol serta $C^1$, maka $\int_a^\infty f(x)g(x)dx$ konvergen.

**T3.** Derivasikan Wallis product melalui recurrence $W_n$ dan squeeze. Jaga faktor dua pada base case.

**T4.** Buktikan Frullani untuk fungsi $f$ kontinu pada $(0,\infty)$ dengan limit real $f(0^+)$ dan $f(\infty)$, integral dipahami sebagai dua limit terpisah, serta $a,b\gt 0$. Gunakan pemotongan dan substitusi yang sah. Bedakan convergence of difference dari convergence masing-masing suku.

## 4. Pembahasan A

**A1.** Untuk $R\gt 2$,

```math
\int_2^R x^{-3}dx=\left[-\frac{1}{2x^2}\right]_2^R.
```

Saat $R\to\infty$, hasil $1/8$. Konvergen.

**A2.** Ambil $\epsilon\to0^+$. Integral $[2\sqrt x]_\epsilon^2\to2\sqrt2$. Konvergen.

**A3.** $\int_\epsilon^1 x^{-3/2}dx=2/\sqrt\epsilon-2$, menuju $+\infty$. Divergen.

**A4.** Integral dari nol ke $R$ ialah $\arctan R\to\pi/2$. Integral dari $-R$ ke nol juga menuju $\pi/2$. Dua limit ada secara independen, jadi jumlah $\pi$.

**A5.** $x^{-3}$ singular di nol. Pada $[-2,0)$, integral menuju $-\infty$; pada $(0,2]$, menuju $+\infty$. Tidak ada integral improper real. Jika memotong simetris di $\pm\epsilon$, kedua bagian saling membatalkan sehingga principal value nol; ini tidak sama dengan integral improper yang diminta.

**A6.** Pecah di satu. Pada kiri, substitusi $u=1-x$ memberi $\int_0^1u^{-2/3}du=3$. Pada kanan, $u=x-1$ memberi $\int_0^2u^{-2/3}du=3\sqrt[3]2$. Keduanya konvergen karena eksponen $2/3\lt 1$. Total $3+3\sqrt[3]2$.

## 5. Pembahasan B

**B1.** Untuk $x\ge1$, $0\lt 1/(x^2+3)\le1/x^2$. Integral pembanding konvergen, sehingga integral asli konvergen.

**B2.** Bandingkan dengan $1/x$. Rasionya

```math
\frac{x^2/(x^3+1)}{1/x}=\frac{x^3}{x^3+1}\longrightarrow1.
```

Kedua fungsi positif untuk $x\ge1$. Integral harmonic $\int_1^\infty dx/x$ divergen, sehingga yang asli juga.

**B3.** Pada $0\lt x\le1$, $0\lt e^{-x}\le1$, jadi integrand $\le x^{-1/2}$. Integral pembanding konvergen di nol.

**B4.** Untuk $R\gt 1$,

```math
\int_1^R\frac{\cos x}{x}dx
=\left[\frac{\sin x}{x}\right]_1^R+\int_1^R\frac{\sin x}{x^2}dx.
```

Suku batas di $R$ menuju nol. Integral sisa konvergen absolut karena $|\sin x|/x^2\le1/x^2$. Maka integral awal konvergen.

**B5.** Untuk setiap integer $n\ge1$, pada interval $[2\pi n-\pi/3,2\pi n+\pi/3]$, $|\cos x|\ge1/2$. Interval saling terpisah dan berada di atas satu. Kontribusi integral pada tiap interval paling sedikit

```math
\frac{\pi/3}{2\pi n+\pi/3}=\frac1{6n+1}.
```

Jumlah lower bounds divergen seperti harmonic. Maka integral mutlak divergen. Bersama B4, integral cosine over x konvergen kondisional.

**B6.** Untuk $R\lt S$ yang cukup besar, convergence absolut memastikan $\int_R^S|f|\lt \epsilon$. Ketaksamaan integral memberi $|\int_R^S f|\le\int_R^S|f|\lt \epsilon$. Maka partial integral $\int_1^Rf$ memenuhi kriteria Cauchy dalam real dan memiliki limit terbatas. Hipotesis integrabilitas pada tiap interval hingga diperlukan.

## 6. Pembahasan C

**C1.** Pembilang $\int_0^1(2x^2+x)dx=2/3+1/2=7/6$. Penyebut $\int_0^1(2x+1)dx=2$. Hasil $7/12$, berada antara nol dan satu. Ini rata-rata berbobot positif.

**C2.** Gunakan $a_k=A_k-A_{k-1}$ dengan $A_0=0$. Maka

```math
\sum_{k=1}^n a_kb_k=\sum_{k=1}^nA_kb_k-\sum_{k=1}^nA_{k-1}b_k.
```

Geser indeks pada jumlah kedua menjadi $\sum_{k=0}^{n-1}A_kb_{k+1}$. Pisahkan suku akhir $A_nb_n$; hasil identitas soal.

**C3.** Integral kernel adalah tinggi $1/(2\epsilon)$ kali panjang $2\epsilon$, sehingga satu. Selisih terhadap $f(0)$ dibatasi

```math
\left|\int K_\epsilon(x)f(x)dx-f(0)\right|
\le\sup_{|x|\le\epsilon}|f(x)-f(0)|\int K_\epsilon(x)dx.
```

Kekontinuan membuat supremum menuju nol. Kernel mempunyai support kompak yang menyusut; kasus kernel noncompact memerlukan kontrol ekor tambahan.

**C4.** Pada $(0,\pi/2]$, $\ln(\sin x)$ kontinu. Dekat nol, $\sin x$ sebanding dengan $x$; misalnya untuk $0\lt x\le\pi/2$, $(2/\pi)x\le\sin x\le x$. Sehingga $\ln x+\ln(2/\pi)\le\ln(\sin x)\le\ln x$. Integral $\ln x$ dekat nol konvergen karena $x\ln x-x\to0$. Maka perbandingan menjamin convergence (bahkan integral absolut, karena $\ln\sin x\le0$).

**C5.** Substitusi simetri memberi $\int_0^{\pi/2}\ln(\cos x)dx=J$. Maka

```math
2J=\int_0^{\pi/2}\ln(\sin x\cos x)dx
=-\frac{\pi}{2}\ln2+\int_0^{\pi/2}\ln(\sin2x)dx.
```

Dengan $u=2x$, integral terakhir $\frac12\int_0^\pi\ln(\sin u)du$. Simetri terhadap $\pi/2$ membuat itu sama $J$. Jadi

```math
J=-\frac{\pi}{2}\ln2.
```

Semua manipulasi sah karena integral yang digunakan konvergen; dua singularitas pada interval $[0,\pi]$ ditangani terpisah.

**C6.** $\Gamma(s+1)$ mempunyai integrand $t^s e^{-t}$. Untuk $s\gt 0$, dekat nol integrabel dan batas $t^s e^{-t}\to0$. Di infinity, eksponensial mengalahkan pangkat dan batas juga nol. Parts memberi

```math
\Gamma(s+1)=[-t^se^{-t}]_0^\infty+
s\int_0^\infty t^{s-1}e^{-t}dt=s\Gamma(s).
```

$\Gamma(1)=\int_0^\infty e^{-t}dt=1$, sehingga $\Gamma(5)=4!=24$.

## 7. Pembahasan D

**D1.** Untuk integrand selisih, Frullani dengan $f(t)=e^{-t}$, $f(0^+)=1$, $f(\infty)=0$ memberi

```math
\int_0^\infty\frac{e^{-ax}-e^{-bx}}{x}dx
=\ln(b/a).
```

Jika $b\gt a$, integrand nonnegatif dan hasil positif; jika $a=b$, nol. Bukti umum diberikan di T4.

**D2.** Karena $e^{-ax}\to1$ saat $x\to0^+$, ada $\delta\gt 0$ sehingga $e^{-ax}\ge1/2$ di $(0,\delta)$. Maka $e^{-ax}/x\ge1/(2x)$ dan integral divergen di nol. Hal yang sama untuk $b$. Selisih integrand dapat terintegral karena singularitas utama saling membatalkan sebelum limit; tidak boleh menulis $\infty-\infty$ sebagai bilangan.

**D3.** Tulis $\sin^n x=\sin^{n-1}x\sin x$. Parts dengan $u=\sin^{n-1}x$, $dv=\sin xdx$. Suku batas nol pada kedua ujung untuk $n\ge2$. Maka $W_n=(n-1)\int\sin^{n-2}x\cos^2x\,dx=(n-1)(W_{n-2}-W_n)$, sehingga $W_n=(n-1)W_{n-2}/n$.

**D4.** Dari $W_0=\pi/2,W_1=1$, diperoleh $W_2=\pi/4$, $W_3=2/3$, $W_4=3\pi/16$. Pada interval, $0\le\sin x\le1$, jadi $W_2\gt W_3\gt W_4$, sesuai antar nilai tersebut.

**D5.** Integral adalah $\Gamma(3)=2!=2$. Alternatif parts berulang dua kali menghasilkan suku batas $-x^2e^{-x}$ dan $-2xe^{-x}$, masing-masing nol pada kedua batas; integral sisanya $2\int_0^\infty e^{-x}dx=2$.

**D6.** Pada $[0,R]$, pilih $u=1+x^2$, batas $1\to1+R^2$. Maka

```math
\int_0^R\frac{2x}{(1+x^2)^2}dx
=\int_1^{1+R^2}u^{-2}du=1-\frac{1}{1+R^2}.
```

Ambil limit $R\to\infty$, hasil satu.

## 8. Pembahasan tantangan

**T1.** Untuk $p\ne1$, antiturunan $x^{1-p}/(1-p)$. Dekat nol, $x^{1-p}\to0$ jika $p\lt 1$, divergen jika $p\gt 1$. Jadi integral pada $(0,1]$ konvergen iff $p\lt 1$, dengan nilai $1/(1-p)$. Pada infinity, $R^{1-p}\to0$ jika $p\gt 1$, sedangkan jika $p\lt 1$ tumbuh. Integral di $[1,\infty)$ konvergen iff $p\gt 1$, bernilai $1/(p-1)$. Untuk $p=1$, log divergen di kedua ujung. Ini dua teorema dengan arah syarat berlawanan.

**T2.** Karena $F'=f$ dan $g$ $C^1$, parts pada $[a,R]$ memberi

```math
\int_a^Rfg=F(R)g(R)-\int_a^R F(t)g'(t)dt
```

karena $F(a)=0$. Jika $|F|\le M$, suku pertama menuju nol. Karena $g$ menurun, $g'\le0$ dan $\int_a^\infty |g'|=g(a)$ via FTC dan limit. Maka integral sisa konvergen absolut, dibatasi $M g(a)$. Jadi integral awal konvergen. Asumsikan $f$ kontinu atau cukup regular agar $F$ memiliki sifat yang dibutuhkan untuk parts.

**T3.** Dari recurrence,

```math
W_{2n}=\frac{(2n-1)!!}{(2n)!!}\frac{\pi}{2},
\qquad
W_{2n+1}=\frac{(2n)!!}{(2n+1)!!}.
```

Karena $W_{2n+1}\le W_{2n}\le W_{2n-1}$ dan $W_{2n+1}/W_{2n-1}=2n/(2n+1)$, diperoleh

```math
\frac{2n}{2n+1}\le\frac{W_{2n+1}}{W_{2n}}\le1.
```

Rasio menuju satu. Substitusi bentuk double factorial:

```math
\frac{W_{2n+1}}{W_{2n}}
=\frac{2}{\pi}\prod_{k=1}^n\frac{(2k)^2}{(2k-1)(2k+1)}.
```

Maka produk Wallis konvergen ke $\pi/2$. Tidak perlu menganggap produk takhingga terdefinisi sebelum limit partial product dibuktikan.

**T4.** Untuk $a,b\gt 0$, anggap dulu $a\lt b$. Pada batas hingga $0\lt \delta\lt R$,

```math
\int_\delta^R\frac{f(ax)-f(bx)}x dx
=\int_{a\delta}^{aR}\frac{f(t)}t dt-
\int_{b\delta}^{bR}\frac{f(t)}t dt
=\int_{a\delta}^{b\delta}\frac{f(t)}t dt-
\int_{aR}^{bR}\frac{f(t)}t dt.
```

Ketika $\delta\to0^+$, beda integral pertama dari $f(0^+)\ln(b/a)$ dibatasi $\sup_{a\delta\le t\le b\delta}|f(t)-f(0^+)|\ln(b/a)\to0$. Demikian juga saat $R\to\infty$, integral kedua mendekati $f(\infty)\ln(b/a)$. Kedua limit dapat diambil independen (misalnya pecah di satu terlebih dahulu). Maka integral selisih

```math
\big(f(0^+)-f(\infty)\big)\ln(b/a).
```

Kasus $b\lt a$ mengikuti pembalikan tanda dan $a=b$ nol. Tidak diperlukan konvergensi integral masing-masing $f(ax)/x$ dan $f(bx)/x$; yang diuji adalah integral dari selisih.

## 9. Gerbang penguasaan dan kredit

Target 77/96 poin dan minimal 17/24 setiap kelompok. Jika gagal A atau B, ulangi konsep limit, comparison dan absolute convergence sebelum memakai integral khusus. Untuk C dan D, pastikan syarat domain, keberadaan integral dan suku batas ditulis sebelum formula.

Kredit R6 Zegarelli Ch9 hlm.197–204; R4 Spivak Ch19 hlm.388–398 dan Ch23 hlm.471–498, Ch21 hlm.442–451 (factorial integral), R7 Courant–Robbins Supplement VIII §3 hlm.482 (Wallis). Semua soal dan pembahasan orisinal dan hipotesis dikoreksi. Integral Gaussian dan $\Gamma(1/2)$ akan diselesaikan pada integrasi berganda, bukan dianggap terbukti di sini.
