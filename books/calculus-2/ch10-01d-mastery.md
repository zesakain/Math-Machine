# CII 10.1 D — Evaluasi deret numerik

Ketika menghadapi deret, pertanyaan pertama bukan selalu “berapa jumlahnya?” Pertanyaan pertama adalah apakah jumlah parsial mempunyai limit real. Setelah mengetahui konvergensi, kita dapat memilih teknik pembuktian dan menilai sisa atau operasi yang sah.

## 1. Petunjuk

Empat kelompok utama masing-masing enam soal. Tulis nama uji beserta hipotesis yang membuatnya berlaku. Bila uji memberi hasil tidak konklusif, pilih uji lain. Nilai empat poin per soal: identifikasi sifat suku, hipotesis, bukti/perhitungan, serta kesimpulan.

## 2. Soal utama

### A — Definisi dan perbandingan

**A1.** Tentukan konvergensi dan jumlah $\sum_{n=0}^\infty 5(-2/3)^n$.

**A2.** Tentukan konvergensi $\sum_{n=1}^\infty\frac{2n+1}{3n+4}$.

**A3.** Hitung $\sum_{n=1}^\infty\frac1{(n+2)(n+3)}$ melalui telescoping.

**A4.** Buktikan harmonic series divergen dengan pengelompokan dyadic.

**A5.** Tentukan konvergensi $\sum_{n=1}^\infty \frac1{n^2+2n+5}$ melalui direct comparison.

**A6.** Tentukan konvergensi $\sum_{n=1}^\infty\frac{n^2+1}{n^3+5n}$ melalui limit comparison.

### B — Integral, ratio, root, alternating

**B1.** Buktikan convergence $\sum_{n=2}^\infty 1/[n(\ln n)^2]$ melalui integral test dan estimate tail setelah $N\ge2$.

**B2.** Gunakan ratio test untuk $\sum_{n=1}^\infty \frac{4^n}{n!}$.

**B3.** Gunakan root test untuk $\sum_{n=1}^\infty\left(\frac{2n+1}{5n}\right)^n$.

**B4.** Berikan dua deret positif dengan ratio limit satu, satu converge dan satu diverge.

**B5.** Tentukan apakah $\sum_{n=1}^\infty(-1)^{n-1}/\sqrt n$ converge absolut, kondisional, atau diverge.

**B6.** Banyak suku berapa yang cukup agar partial sum alternating harmonic $\sum_{n=1}^\infty(-1)^{n-1}/n$ mempunyai galat absolut kurang dari $1/100$ menurut alternating error bound?

### C — Operasi deret dan Dirichlet

**C1.** Mengapa $\sum (a_n+b_n)=\sum a_n+\sum b_n$ hanya aman sebagai kesamaan real jika kedua deret sisi kanan converge? Berikan contoh cancellation ketika tidak.

**C2.** Buktikan jika $\sum |a_n|$ converge, maka semua rearrangement converge ke jumlah $\sum a_n$.

**C3.** Jelaskan strategi Riemann rearrangement untuk membuat conditional alternating harmonic converge ke bilangan real tertentu $L$.

**C4.** Buktikan convergence $\sum_{n=1}^\infty\frac{\sin(n\pi/2)}n$ via Dirichlet, tanpa menganggap semua suku berganti tanda secara ketat.

**C5.** Hitung Cauchy product dari $\sum_{n=0}^\infty (1/2)^n$ dan $\sum_{n=0}^\infty (1/2)^n$, termasuk koefisien $c_n$.

**C6.** Hitung Cesàro means dari partial sums $1,0,1,0,\ldots$. Apakah convergence Cesàro ini membuktikan deret biasa converge?

### D — Infinite products, zeta dan audit

**D1.** Tentukan convergence product $\prod_{n=2}^\infty(1-1/n^2)$ dan hitung limit dengan telescoping.

**D2.** Tentukan apakah $\prod_{n=1}^\infty(1+1/n)$ mempunyai limit real terbatas.

**D3.** Buktikan jika $u_n\ge0$ dan $\sum u_n$ converge, maka $\prod(1+u_n)$ converge ke nilai real positif.

**D4.** Nyatakan identitas Euler product untuk $\zeta(s)$ saat $s\gt 1$ dan jelaskan peran finite prime products serta unique factorization.

**D5.** Tunjukkan $\sum_{n=1}^\infty\frac1{n(n+1)}$ converge dan jumlahnya satu; gunakan hasil ini untuk memeriksa klaim salah bahwa semua deret dengan $na_n\to0$ converge.

**D6.** Deret $\sum_{n=1}^\infty a_n$ mempunyai $a_n=0$ kecuali saat $n=k^2$, ketika $a_{k^2}=2^{-k^2}$. Hitung limsup $|a_n|^{1/n}$ dan simpulkan convergence. Mengapa ratio test biasa tidak langsung berlaku?

## 3. Tantangan opsional

**T1.** Buktikan integral test dengan remainder estimate bagi $f$ positif kontinu dan decreasing eventual; tulis dua ketaksamaan yang membatasi $\sum_{n=N+1}^\infty f(n)$.

**T2.** Buktikan Dirichlet test diskret menggunakan summation by parts untuk $A_n=\sum_{k=1}^na_k$ bounded dan $b_n$ monoton turun menuju nol.

**T3.** Buktikan bahwa produk dua deret absolutely convergent memiliki Cauchy product absolutely convergent dan jumlah merupakan hasil kali jumlah.

**T4.** Gunakan unique factorization dan geometric series untuk membuktikan Euler product bagi $s\gt 1$ secara ketat; kemudian tunjukkan bahwa anggapan hanya berhingga banyak prima bertentangan dengan divergence harmonic.

## 4. Pembahasan A

**A1.** Geometric dengan $a=5,r=-2/3$, $|r|\lt 1$. Jumlah $a/(1-r)=5/(5/3)=3$.

**A2.** Suku menuju $2/3\ne0$. Karena term-to-zero necessary untuk convergence, deret divergen.

**A3.** Dekomposisi $\frac1{n+2}-\frac1{n+3}$. Partial sum hingga $N$ ialah $1/3-1/(N+3)$, menuju $1/3$.

**A4.** Grup indeks $2^k,\ldots,2^{k+1}-1$ berisi $2^k$ suku, masing-masing minimal $1/2^{k+1}$, sehingga kontribusi grup paling sedikit $1/2$. Jumlah grup bertambah takhingga, maka partial sums harmonic divergen ke positif infinity.

**A5.** Untuk $n\ge1$, $0\lt 1/(n^2+2n+5)\le1/n^2$. Deret pembanding converge, sehingga yang asli converge.

**A6.** Bandingkan $1/n$. Rasionya

```math
\frac{n(n^2+1)}{n^3+5n}=\frac{n^2+1}{n^2+5}\longrightarrow1.
```

Kedua suku positif eventual, sehingga divergence harmonic menular melalui limit comparison.

## 5. Pembahasan B

**B1.** Fungsi $f(x)=1/[x(\ln x)^2]$ positif kontinu dan menurun untuk $x\gt 1$. Integral

```math
\int_2^\infty f(x)dx
=\left[-\frac1{\ln x}\right]_2^\infty=\frac1{\ln2}.
```

Maka deret converge. Estimate tail $0\lt R_N\le\int_N^\infty f(x)dx=1/\ln N$; lower bound $1/\ln(N+1)$ juga tersedia.

**B2.** Rasio $a_{n+1}/a_n=4/(n+1)\to0\lt 1$. Deret converge absolut.

**B3.** Akar ke-$n$ dari suku adalah $(2n+1)/(5n)\to2/5\lt 1$. Maka converge absolut.

**B4.** $\sum1/n^2$ converge, tetapi ratio consecutive $(n/(n+1))^2\to1$. $\sum1/n$ diverge, ratio $n/(n+1)\to1$. Uji rasio tidak memberikan kesimpulan jika limit satu.

**B5.** Besaran $1/\sqrt n$ menurun menuju nol, sehingga alternating test memberi convergence. Deret mutlak $\sum n^{-1/2}$ adalah p-series dengan $p=1/2\le1$, diverge. Maka conditional convergence.

**B6.** Alternating remainder bound $|R_N|\le1/(N+1)$. Untuk menjamin **kurang** dari $1/100$, perlu $N+1\gt 100$, jadi $N=100$ cukup. Bound dengan $N=99$ hanya menjamin paling tinggi $1/100$; galat aktual mungkin lebih kecil, tetapi bound tersebut saja belum memberi strict inequality.

## 6. Pembahasan C

**C1.** Untuk setiap $N$, linearity jumlah berhingga selalu benar. Kesetaraan jumlah takhingga memerlukan kedua limit real agar limit law berlaku. Ambil $a_n=1$, $b_n=-1$. Deret masing-masing diverge, tetapi $\sum(a_n+b_n)=\sum0=0$. Tidak boleh menulis $\infty-\infty=0$.

**C2.** Karena $\sum|a_n|$ converge, untuk $\epsilon\gt 0$ pilih $N$ dengan ekor absolut setelah $N$ kurang dari $\epsilon$. Dalam rearrangement melalui permutation, setelah cukup banyak suku seluruh indeks $1,\ldots,N$ telah tercakup. Setiap tambahan subset berasal dari ekor, sehingga selisih rearranged partial sum terhadap jumlah semua suku kurang dari $\epsilon$: bagian yang belum tercakup seluruhnya dari ekor absolut. Maka rearrangement converge ke jumlah asal.

**C3.** Pada conditional alternating harmonic, jumlah kelompok positif diverge ke $+\infty$ dan kelompok negatif ke $-\infty$, sementara setiap suku menuju nol. Ambil suku positif belum terpakai hingga partial sum melewati $L$, kemudian suku negatif belum terpakai hingga di bawah $L$. Ulangi. Tiap overshoot/undershoot dibatasi oleh besar suku terakhir yang dipakai, menuju nol. Karena proses menghabiskan semua suku dari kedua kelompok berurutan, menghasilkan permutation yang sah dan partial sums converge ke $L$. Bukan setiap rearrangement converge; prosedur ini khusus.

**C4.** Partial sums $A_n$ dari $\sin(n\pi/2)$ bounded, karena pola $1,0,-1,0$ berulang. $b_n=1/n$ monoton turun menuju nol. Dirichlet test memberi convergence tanpa perlu sign alternation ketat.

**C5.** Koefisien $c_n=\sum_{k=0}^n2^{-k}2^{-(n-k)}=(n+1)2^{-n}$. Kedua deret asli masing-masing jumlah dua dan absolutely convergent, jadi $\sum c_n=4$. Ini juga dapat diverifikasi dengan turunan geometric series nanti pada power series.

**C6.** Rata-rata dari partial sums pertama $N$ sama dengan $\lceil N/2\rceil/N$, menuju $1/2$. Ini Cesàro summability; partial sums asal tidak converge karena dua subsequences menuju nol dan satu. Deret ordinary divergen.

## 7. Pembahasan D

**D1.** Untuk $n\ge2$,

```math
1-\frac1{n^2}=\frac{n-1}{n}\frac{n+1}{n}.
```

Produk $n=2$ sampai $N$ menjadi $(1/N)((N+1)/2)=(N+1)/(2N)$, menuju $1/2$. Product converge nonnol.

**D2.** $1+1/n=(n+1)/n$. Partial product $n=1$ sampai $N$ telescopes menjadi $N+1$, menuju infinity, sehingga tidak mempunyai limit real terbatas.

**D3.** Semua partial product positif dan paling sedikit satu. Karena $0\le\ln(1+u_n)\le u_n$ (misalnya integral $1/(1+x)\le1$ untuk $x\ge0$), deret log converge ke $L$ real. Maka partial product $P_N=\exp\left(\sum_{n=1}^N\ln(1+u_n)\right)\to e^L\gt 0$. Tidak sekadar limit nol.

**D4.** Untuk $s\gt 1$,

```math
\zeta(s)=\sum_{n=1}^\infty n^{-s}
=\prod_{p\ \mathrm{prima}}(1-p^{-s})^{-1}.
```

Finite product pada himpunan prima berhingga berkembang sebagai jumlah bilangan yang faktor primanya hanya berasal dari himpunan tersebut. Unique factorization memastikan setiap bilangan dihitung sekali. Karena deret semua bilangan converge positif, perluasan himpunan prima memberi limit yang sama dengan $\zeta(s)$.

**D5.** Telescoping memberi $\sum_{n=1}^N (1/n-1/(n+1))=1-1/(N+1)\to1$. Deret itu contoh converge dengan $na_n\to0$, tetapi tidak membuktikan sufficient. Counterexample: $a_n=1/[n\ln n]$ untuk $n\ge2$. Maka $na_n=1/\ln n\to0$, tetapi integral test memakai $\int_2^\infty dx/(x\ln x)$ diverge, sehingga deret diverge.

**D6.** Pada indeks kuadrat sempurna, $|a_{k^2}|^{1/k^2}=1/2$; pada indeks lain nol. Limsup akar $1/2\lt 1$, maka converge absolut. Rasio $a_{n+1}/a_n$ tidak terdefinisi pada takhingga banyak indeks karena denominator nol; root test lebih cocok.

## 8. Pembahasan tantangan

**T1.** Untuk $f$ positif kontinu dan menurun setelah $N$, pada $[n,n+1]$ berlaku $f(n+1)\le f(x)\le f(n)$. Jumlahkan ketaksamaan pada interval berurutan, lalu ambil limit atas:

```math
\int_{N+1}^\infty f(x)dx
\le\sum_{n=N+1}^\infty f(n)
\le\int_N^\infty f(x)dx.
```

Karena suku nonnegatif, partial sums dan partial integrals monoton; salah satu bounded jika dan hanya jika yang lain bounded. Ini integral test beserta remainder estimate bila converge. Tidak langsung berlaku untuk fungsi arbitrary oscillatory atau signed tanpa syarat tambahan.

**T2.** Jika $|A_n|\le M$, pakai Abel finite summation untuk tail:

```math
\sum_{k=m}^n a_kb_k
=A_nb_n-A_{m-1}b_m+\sum_{k=m}^{n-1}A_k(b_k-b_{k+1}).
```

Karena $b_k\ge0$ turun menuju nol, nilai absolut tail paling tinggi $Mb_n+Mb_m+M(b_m-b_n)=2Mb_m$. Saat $m\to\infty$ bound menuju nol, seragam terhadap $n\ge m$. Jadi deret Cauchy dan converge.

**T3.** Misalkan $A=\sum a_n$, $B=\sum b_n$ absolutely convergent. Koefisien $c_n=\sum_{k=0}^na_kb_{n-k}$. Partial jumlah nilai absolut dibatasi

```math
\sum_{n=0}^N|c_n|
\le\sum_{k+j\le N}|a_k||b_j|
\le\left(\sum_{k=0}^\infty|a_k|\right)
\left(\sum_{j=0}^\infty|b_j|\right).
```

Maka Cauchy product absolutely convergent. Untuk nilai jumlah, rectangular partial sums $\sum_{k=0}^m\sum_{j=0}^m a_kb_j$ menuju $AB$. Selisih dengan triangular partial sum $k+j\le N$ dapat dibatasi oleh bagian ekor absolut: jika $k+j\gt N$, setidaknya salah satu indeks $\gt N/2$. Total kontribusi itu dibatasi oleh jumlah ekor dari satu faktor dikalikan absolute sum faktor lain, menuju nol. Jadi jumlah triangular juga menuju $AB$.

**T4.** Untuk himpunan prima berhingga $P_m$ yang meningkat mencakup semua prima, finite product

```math
\prod_{p\in P_m}\left(\sum_{j=0}^\infty p^{-js}\right)
```

bernilai $\sum_{n:\,\mathrm{prime}(n)\subset P_m}n^{-s}$ karena unique factorization, dengan suku positif dan geometric factors finite. Nilainya tidak melebihi $\zeta(s)$, dan untuk setiap $N$, ketika $P_m$ sudah mencakup semua faktor prima dari $1,\ldots,N$, product paling sedikit $\sum_{n=1}^Nn^{-s}$. Biarkan $N\to\infty$, squeeze memberi identitas.

Untuk kontradiksi prima berhingga, misalkan seluruh prima $p_1,\ldots,p_m$. Pada $s=1$, finite product geometric $\prod(1-1/p_i)^{-1}$ terbatas. Karena setiap bilangan $n$ ditulis oleh faktor-faktor tersebut secara unik, jumlah $\sum_{n=1}^N1/n$ tidak melebihi finite product itu untuk setiap $N$. Ini bertentangan dengan harmonic divergence. Tidak menggunakan Euler product sebagai identitas finite-valued di $s=1$; hanya finite bound di bawah asumsi yang salah.

## 9. Gerbang penguasaan dan kredit

Target 77/96 poin dan minimal 17/24 pada tiap kelompok. Jika belum bisa memilih uji setelah ratio/root threshold satu, ulangi comparison atau integral test. Jika masih menggunakan cancellation infinity, kembali ke partial sums dan definisi convergence.

Kredit: R6 Zegarelli Ch11–12 hlm.243–282, R4 Spivak Ch23 hlm.471–498 dan R7 Courant–Robbins Supplement VIII §3 hlm.472–482. Semua soal dan solusi orisinal. Uji series hanya diterapkan dengan hipotesis, termasuk absolute/conditional dan finite product. Power series, Taylor representation dan heuristik PNT penuh tetap pada bab masing-masing.
