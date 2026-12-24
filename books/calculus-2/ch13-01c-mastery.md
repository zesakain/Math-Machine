# CII 13.1 C — Evaluasi deret pangkat dan representasi analitik

Deret pangkat dapat dipandang sebagai polinomial takhingga hanya setelah memahami konvergensi. Untuk menggunakan derivative, integral, perkalian atau perluasan titik pusat, kita harus tahu di mana operasi sah.

## 1. Petunjuk

Empat kelompok, enam soal tiap kelompok. Jika soal meminta interval konvergensi, periksa kedua ujung terpisah. Simpan kondisi radius pada hasil operasi. Saat menyatakan fungsi sama dengan deret, sebutkan pembuktian atau identitas yang membuat kesamaan sah.

## 2. Soal utama

### A — Radius dan endpoint

**A1.** Tentukan radius dan interval convergence dari $\sum_{n=1}^\infty x^n/n$.

**A2.** Tentukan radius dan interval convergence dari $\sum_{n=1}^\infty (x-2)^n/(n^2 3^n)$.

**A3.** Tentukan radius dari $\sum_{n=0}^\infty n!x^n$; gunakan konvensi $0!=1$.

**A4.** Tentukan radius dari $\sum_{n=0}^\infty x^{n^2}$ (perlakukan sebagai deret pangkat dengan koefisien nol pada indeks lain).

**A5.** Tentukan radius dari $\sum_{n=1}^\infty x^n/n!$.

**A6.** Berikan tiga deret pangkat dengan radius satu, masing-masing converge di kedua endpoint, hanya satu endpoint, dan tidak di kedua endpoint.

### B — Operasi dan konvergensi seragam

**B1.** Untuk $\sum_{n=0}^\infty x^n=1/(1-x)$ pada $|x|\lt 1$, derive deret $\sum_{n=1}^\infty n x^{n-1}$ dengan derivative.

**B2.** Integralkan geometric series dari nol ke $x$ untuk $|x|\lt 1$ dan tulis fungsi hasilnya.

**B3.** Tentukan koefisien $x^n$ pada $(\sum_{n=0}^\infty x^n)^2$ untuk $|x|\lt 1$.

**B4.** Jika $\sum a_n(x-a)^n$ converge pada radius $R\gt 0$, buktikan uniform convergence pada $|x-a|\le r\lt R$.

**B5.** Mengapa derivative dan original power series memiliki radius sama (untuk series nontrivial), meskipun perilaku endpoint dapat berbeda?

**B6.** Beri contoh original power series yang converge di $x=1$, tetapi derivative series diverge di sana.

### C — Fungsi elementer dan binomial

**C1.** Buktikan $\sin x=\sum_{n=0}^\infty(-1)^n x^{2n+1}/(2n+1)!$ menggunakan Taylor remainder.

**C2.** Gunakan geometric series untuk menurunkan expansion $\arctan x$ pada $|x|\lt 1$.

**C3.** Gunakan deret untuk memperkirakan $\ln(1+1/2)$ melalui tiga suku pertama dan bound alternating remainder.

**C4.** Turunkan recurrence koefisien generalized binomial $c_{n+1}=(\alpha-n)c_n/(n+1)$ dari persamaan $(1+x)y'=\alpha y$.

**C5.** Tuliskan empat koefisien pertama untuk $(1+x)^{-1/2}$, yaitu orde nol sampai tiga.

**C6.** Tentukan radius generalized binomial series ketika $\alpha=4$, dan ketika $\alpha=1/2$. Jelaskan mengapa kasus polynomial berbeda.

### D — Abel, identity dan produk

**D1.** Jika $f(x)=\sum_{n=0}^\infty a_nx^n$ analytically represented dekat nol, bagaimana mendapatkan $a_n$ dari derivative?

**D2.** Untuk $f(x)=1/(1+x^2)$, cari power series real sekitar nol. Tentukan radius, walaupun fungsi terdefinisi seluruh real.

**D3.** Tentukan radius yang pasti dijamin setelah menggeser pusat series beradius $R$ dari $a$ ke $b$ dengan $|b-a|\lt R$. Jelaskan mengapa radius actual bisa lebih besar.

**D4.** Gunakan Abel endpoint theorem untuk menjelaskan $\sum_{n=1}^\infty(-1)^{n-1}/n=\ln2$ setelah identitas interior terbukti.

**D5.** Dari Euler sine product yang dinyatakan di sumber, deduksikan Wallis product pada $x=1/2$. Apa yang tidak boleh diasumsikan tentang sembarang fungsi entire dengan zeros sama?

**D6.** Jelaskan perbedaan formal power series dan convergent power series. Berikan contoh operasi koefisien yang sah secara formal tetapi tidak langsung menafsirkan nilai fungsi di $x\ne0$.

## 3. Tantangan opsional

**T1.** Buktikan radius Cauchy–Hadamard, $R=1/\limsup |a_n|^{1/n}$, dengan konvensi $1/0=\infty$ dan $1/\infty=0$, menggunakan root test.

**T2.** Buktikan derivative series memiliki radius sama dengan original menggunakan limsup koefisien atau perbandingan interior, dan jelaskan syarat termwise differentiation.

**T3.** Buktikan generalized binomial series mewakili $(1+x)^\alpha$ untuk $-1\lt x\lt 1$ menggunakan recurrence dan ODE, tanpa mengasumsikan formula binomial real sebelumnya.

**T4.** Buktikan Abel endpoint theorem untuk power series berpusat nol dengan $\sum a_n$ converge: $\lim_{r\to1^-}\sum a_nr^n=\sum a_n$. Gunakan partial sums atau Abel summation serta pemisahan prefiks/ekor.

## 4. Pembahasan A

**A1.** Untuk $|x|\lt 1$, absolute convergence lewat geometric comparison. Untuk $|x|\gt 1$, terms $x^n/n$ tidak menuju nol. Pada satu, harmonic diverge; pada minus satu, alternating harmonic converge kondisional. Radius satu, interval $[-1,1)$.

**A2.** Root magnitude memberi rasio eksponensial $|x-2|/3$ (karena $n^{2/n}\to1$). Radius tiga. Pada $x=5$, suku $1/n^2$, converge. Pada $x=-1$, $(-1)^n/n^2$, converge absolut. Interval $[-1,5]$.

**A3.** Ratio absolute $|(n+1)!x^{n+1}/(n!x^n)|=(n+1)|x|$ menuju infinity jika $x\ne0$. Maka radius nol; hanya titik pusat yang converge. Pada $x=0$, suku orde nol satu dan sisanya nol.

**A4.** Koefisien $a_m=1$ jika $m$ kuadrat sempurna, nol jika tidak. Limsup $|a_m|^{1/m}=1$, sehingga radius satu. Alternatif: untuk $|x|\lt 1$, $|x|^{n^2}\le|x|^n$ bagi $n\ge1$; untuk $|x|\gt 1$, terms tumbuh. Pada $|x|=1$, terms tidak menuju nol. Tidak perlu menghitung ratio consecutive koefisien yang sering nol.

**A5.** Ratio $|x|/(n+1)\to0$ bagi setiap $x$ tetap. Radius infinity.

**A6.** Radius satu dan kedua endpoint converge: $\sum x^n/n^2$ dari $n=1$. Hanya satu: A1. Tidak keduanya: geometric $\sum_{n=0}^\infty x^n$, karena pada $x=\pm1$ terms tidak menuju nol. Radius saja tidak menentukan boundary.

## 5. Pembahasan B

**B1.** Pada setiap compact interior $[-r,r]$ dengan $r\lt 1$, theorem termwise derivative berlaku. Diferensiasi geometric identity:

```math
\sum_{n=1}^\infty n x^{n-1}=\frac1{(1-x)^2},
\qquad |x|\lt 1.
```

**B2.** Integrasi termwise dari nol ke $x$ dalam radius:

```math
\sum_{n=0}^\infty\frac{x^{n+1}}{n+1}
=\int_0^x\frac{dt}{1-t}=-\ln(1-x),
\qquad |x|\lt 1.
```

Konstanta ditetapkan oleh nilai nol di pusat.

**B3.** Cauchy product dari kedua series absolute convergent pada $|x|\lt 1$. Koefisien $c_n=\sum_{k=0}^n 1\cdot1=n+1$. Hasil $\sum(n+1)x^n=1/(1-x)^2$.

**B4.** Pilih $\rho$ dengan $r\lt \rho\lt R$. Karena deret converge pada $x=a+\rho$, suku $a_n\rho^n$ bounded, misalnya oleh $M$. Untuk $|x-a|\le r$,

```math
|a_n(x-a)^n|\le M(r/\rho)^n.
```

Geometric pembanding summable. M-test memberi uniform convergence pada compact interior.

**B5.** Gunakan formula radius dari limsup akar. Koefisien derivative ialah $(n+1)a_{n+1}$. Faktor $(n+1)^{1/n}\to1$, dan shifting indeks tidak mengubah limsup akar (secara rigor T2). Alternatif perbandingan interior: original convergence pada radius $R$ memberi derivative converge setiap $r\lt R$ karena $\sum n q^{n-1}$ converge untuk $q\lt 1$; derivative convergence pada radius $S$ memberi original converge pada setiap $r\lt S$ melalui pembagian koefisien $n+1$. Maka $R=S$. Boundary harus diuji sendiri.

**B6.** $\sum_{n=1}^\infty x^n/n^2$ converge pada satu. Derivative series $\sum_{n=1}^\infty x^{n-1}/n$, pada satu menjadi harmonic diverge. Radius sama satu; endpoint berbeda.

## 6. Pembahasan C

**C1.** Semua derivative sin/cos magnitude paling tinggi satu. Remainder Lagrange dari Taylor degree $N$ dibatasi $|x|^{N+1}/(N+1)!\to0$ untuk tiap fixed real $x$. Koefisien genap nol, koefisien odd bergantian. Jadi representation yang diminta sah di semua real.

**C2.** Untuk $|t|\lt 1$, $1/(1+t^2)=\sum_{n=0}^\infty(-1)^nt^{2n}$. Uniform convergence pada compact interior memungkinkan integral dari nol ke $x$:

```math
\arctan x=\sum_{n=0}^\infty\frac{(-1)^n x^{2n+1}}{2n+1},\qquad |x|\lt 1.
```

Endpoint tidak terbukti oleh operasi interior saja; gunakan Abel atau finite remainder.

**C3.** Dari $\ln(1+x)=x-x^2/2+x^3/3-\cdots$ untuk $|x|\lt 1$, tiga suku pertama pada $x=1/2$ ialah $1/2-1/8+1/24=5/12$. Galat absolut paling tinggi $(1/2)^4/4=1/64$ dari alternating bound.

**C4.** Andaikan $y=\sum c_nx^n$ dan $c_0=1$. Pada interior radius, termwise derivative:

```math
(1+x)\sum_{n=0}^\infty(n+1)c_{n+1}x^n
=\alpha\sum_{n=0}^\infty c_nx^n.
```

Koefisien $x^n$ di kiri $(n+1)c_{n+1}+nc_n$ (untuk $n=0$, suku kedua nol). Maka $(n+1)c_{n+1}=(\alpha-n)c_n$. Bukti bahwa deret ini sama fungsi target membutuhkan convergence dan solusi ODE, seperti T3.

**C5.** Mulai $c_0=1$, dengan $\alpha=-1/2$.

```math
c_1=-\frac12,\qquad c_2=\frac38,\qquad c_3=-\frac5{16}.
```

Jadi $1-x/2+3x^2/8-5x^3/16+\cdots$.

**C6.** Jika $\alpha=4$, $c_5=0$ dan semua berikutnya nol, jadi polynomial finite beradius infinity. Jika $\alpha=1/2$, tidak ada koefisien nol dari recurrence dan ratio absolute mencapai satu per $|x|$. Radius satu. Endpoint perlu pemeriksaan terpisah; tidak boleh menganggap radius infinity hanya karena fungsi halus dekat nol.

## 7. Pembahasan D

**D1.** Semua derivative termwise sah di interior radius. Evaluasi derivative orde $n$ pada nol hanya mempertahankan suku $a_n x^n$, nilainya $n!a_n$. Maka $a_n=f^{(n)}(0)/n!$. Ini coefficient uniqueness dengan hipotesis analitik. Fungsi smooth yang tidak analitik tidak otomatis sama dengan series koefisien derivative-nya.

**D2.** Geometric dengan rasio $-x^2$:

```math
\frac1{1+x^2}=\sum_{n=0}^\infty(-1)^n x^{2n},\qquad |x|\lt 1.
```

Radius satu karena limsup akar koefisien satu. Pada real tidak ada pole, tetapi di kompleks pole pada $\pm i$ berada berjarak satu dari pusat. Bahkan tanpa teori kompleks, radius sudah terbukti melalui koefisien.

**D3.** Jika $|b-a|\lt R$, daerah $|x-b|\lt R-|b-a|$ berada di dalam disk/interval asal karena triangle inequality. Absolute series permits expansion of $(x-a)^n=((x-b)+(b-a))^n$ dan rearrangement pada compact smaller radius, sehingga radius minimal yang dijamin $R-|b-a|$. Radius aktual bisa lebih besar. Misalnya $1/(1-x)$ dengan pusat nol radius satu, pindah ke $b=-1/2$: radius aktual jarak ke pole $1$ ialah $3/2$, sedangkan bound minimal $1/2$.

**D4.** Pada $0\le r\lt 1$, $\ln(1+r)=\sum_{n=1}^\infty(-1)^{n-1}r^n/n$. Series endpoint $\sum(-1)^{n-1}/n$ converge melalui Leibniz. Abel theorem menyatakan limit $r\to1^-$ dari power series itu sama dengan jumlah endpoint. Karena log kontinu, limit kiri $\ln2$. Maka jumlah endpoint $\ln2$.

**D5.** Source menyatakan Euler sine product

```math
\frac{\sin(\pi x)}{\pi x}=\prod_{n=1}^\infty\left(1-\frac{x^2}{n^2}\right)
```

dengan konteks convergence. Pada $x=1/2$, sisi kiri $2/\pi$. Maka invers dari produk memberi

```math
\frac{\pi}{2}=\prod_{n=1}^\infty\frac{4n^2}{4n^2-1},
```

yaitu Wallis product. Identitas sine product adalah theorem yang sumber nyatakan; proof Wallis independen telah dibangun pada CII06. Tidak boleh menganggap setiap entire function sepenuhnya ditentukan oleh zeros tanpa kondisi tambahan; perkalian oleh faktor $e^x$ tidak menambah zeros tetapi mengubah fungsi.

**D6.** Formal series adalah daftar koefisien dengan operasi algebra formal, tidak membutuhkan convergence. Misalnya $\sum_{n=0}^\infty n!x^n$ dapat dikalikan secara formal dengan series lain, karena setiap koefisien produk memakai jumlah berhingga. Namun radius convergence nol, jadi simbol itu tidak menyediakan fungsi bernilai finite pada $x\ne0$. Untuk operasi analitik, convergence dan absolute/uniform control harus diperiksa.

## 8. Pembahasan tantangan

**T1.** Letakkan $L=\limsup |a_n|^{1/n}$ dalam extended range $[0,\infty]$. Untuk $x\ne a$,

```math
\limsup |a_n(x-a)^n|^{1/n}=|x-a|L.
```

Jika $0\lt L\lt \infty$, root test memberi absolute convergence jika $|x-a|\lt 1/L$ dan divergence jika $|x-a|\gt 1/L$. Boundary tidak ditentukan. Jika $L=0$, hasil root limsup nol untuk setiap finite $|x-a|$, radius infinity. Jika $L=\infty$, untuk setiap $x\ne a$ root limsup takhingga, suku tidak menuju nol; radius nol. Di pusat, hanya koefisien $n=0$ bertahan. Ini formula Cauchy–Hadamard.

**T2.** Misalkan original radius $R$. Untuk $r\lt R$, pilih $r\lt \rho\lt R$ dengan $|a_n|\rho^n\le M$. Derivative terms memenuhi

```math
|na_n(x-a)^{n-1}|
\le \frac M\rho n(r/\rho)^{n-1}.
```

Deret kanan converge (rasio limit $r/\rho\lt 1$), sehingga M-test memberi derivative series uniform pada compact interior. Original series converge di pusat, sehingga theorem derivative uniform dari CII12 memperbolehkan termwise differentiation. Jadi radius derivative paling sedikit $R$.

Sebaliknya, jika derivative series converge absolut untuk radius $S$, pada setiap $r\gt 0$ dengan $r\lt S$ berlaku $\sum_{n\ge1}n|a_n|r^{n-1}\lt \infty$. Maka $\sum_{n\ge1}|a_n|r^n\le r\sum_{n\ge1}n|a_n|r^{n-1}\lt \infty$. Original radius paling sedikit $S$. Jadi sama, termasuk radius nol atau infinity dengan interpretasi sesuai. Boundary tidak dijamin.

**T3.** Definisikan $c_0=1$, $c_{n+1}=(\alpha-n)c_n/(n+1)$. Bila $\alpha$ integer nonnegatif, deret terminate dan bukti langsung; jika tidak, ratio absolute pada $x$ menuju $|x|$, sehingga radius satu. Untuk $|x|\lt 1$, termwise derivative dibenarkan. Recurrence memberi $(1+x)y'=\alpha y$ dengan $y(0)=1$. Karena $1+x\gt 0$ di interval itu, definisikan

```math
z(x)=y(x)(1+x)^{-\alpha}.
```

Aturan produk memberi $z'=(1+x)^{-\alpha-1}[(1+x)y'-\alpha y]=0$. Jadi $z$ konstan dan $z(0)=1$, maka $y(x)=(1+x)^\alpha$. Ini membuktikan representation tanpa mengasumsikan generalized binomial theorem sebelumnya.

**T4.** Definisikan partial sums $s_n=\sum_{k=0}^n a_k$, dengan $s_n\to S$. Untuk $0\le r\lt 1$, summation by parts dan boundedness $s_n$ memberi

```math
\sum_{n=0}^\infty a_n r^n=(1-r)\sum_{n=0}^\infty s_n r^n.
```

Bukti partial sum: $a_n=s_n-s_{n-1}$ dengan $s_{-1}=0$, geser indeks; boundary $s_Nr^{N+1}$ menuju nol. Maka

```math
\sum_{n=0}^\infty a_nr^n-S
=(1-r)\sum_{n=0}^\infty(s_n-S)r^n.
```

Untuk $\epsilon\gt 0$ pilih $N$ sedemikian sehingga $|s_n-S|\lt \epsilon/2$ bagi $n\ge N$. Bagian ekor absolute dibatasi $\epsilon/2(1-r)\sum_{n=N}^\infty r^n\le\epsilon/2$. Prefiks hingga, dikali $(1-r)$, menuju nol saat $r\to1^-$. Maka limit $S$. Teorema tidak menyatakan converse bahwa setiap limit radial finite mengimplikasikan endpoint series ordinary converge.

## 9. Gerbang penguasaan dan sumber

Target 77/96 poin serta 17/24 setiap kelompok. Jika gagal, kembali ke convergence radius dan teorema uniform sebelum mengalikan atau mendiferensiasi deret.

Kredit R6 Zegarelli Bab 13 hlm.283–304; R4 Spivak Ch20 hlm.411–441, Ch23–24 hlm.471–525 dan Ch27 pengantar radius/series hlm.555–578; R7 Courant–Robbins Supplement VIII §3 hlm.472–482. Soal dan solusi orisinal, dengan pemisahan convergence, representation, interval, Abel theorem, formal identities dan product yang dinyatakan. Fungsi kompleks penuh dan asymptotic Bernoulli/Stirling dibangun pada bab mendatang.
