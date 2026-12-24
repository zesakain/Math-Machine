# CII 9.1 C — Evaluasi barisan dan kelengkapan

Deret takhingga akan dipelajari berikutnya. Sebelum itu, kita harus dapat membicarakan limit barisan secara ketat: kapan suatu barisan menuju bilangan tertentu, kapan suatu subsequence membantu, dan mengapa Cauchy criterion sah dalam bilangan real.

## 1. Petunjuk

Empat kelompok utama, lima soal masing-masing. Untuk bukti limit, tuliskan kuantifier atau teorema yang benar. Untuk contoh counterexample, periksa bahwa semua hipotesis yang ingin dipertahankan memang berlaku.

## 2. Soal utama

### A — Limit dan subsequence

**A1.** Buktikan dengan definisi epsilon–N bahwa $a_n=3+2/n$ menuju tiga.

**A2.** Buktikan $a_n=n/(n+2)$ menuju satu dengan estimasi eksplisit.

**A3.** Barisan $a_n=(-1)^n+1/n$. Tentukan dua limit subsequence dan simpulkan convergence.

**A4.** Jika $a_n\to a$, $b_n\to b\ne0$, buktikan bahwa $a_n/b_n\to a/b$; jelaskan mengapa keberadaan pembagi harus diperiksa hanya untuk indeks cukup besar.

**A5.** Gunakan kriteria sequential limit untuk menyangkal keberadaan $\lim_{x\to0}\sin(1/x)$.

### B — Monotone convergence dan kelengkapan

**B1.** Buktikan barisan $a_1=1$, $a_{n+1}=(a_n+3)/2$ meningkat dan dibatasi atas. Tentukan limit.

**B2.** Barisan $b_1=1$, $b_{n+1}=\sqrt{2+b_n}$. Buktikan monotone bounded, lalu tentukan limit.

**B3.** Nyatakan dan buktikan Bolzano–Weierstrass untuk barisan real terbatas dengan interval bersarang dan indeks meningkat.

**B4.** Buktikan jika setiap subsequence dari $a_n$ mempunyai subsequence lanjutan yang menuju $a$, maka $a_n\to a$.

**B5.** Buktikan bahwa barisan real Cauchy terbatas, lalu gunakan Bolzano–Weierstrass untuk membuktikan convergence.

### C — limsup, liminf dan estimasi

**C1.** Hitung $\limsup a_n$ dan $\liminf a_n$ untuk $a_n=(-1)^n(2+1/n)$.

**C2.** Hitung limsup dan liminf dalam extended real untuk $a_n=(-1)^n n$.

**C3.** Buktikan jika limsup dan liminf suatu barisan bounded berhingga sama dengan $L$, maka barisan converge ke $L$.

**C4.** Buktikan $n^3/2^n\to0$ memakai rasio berurutan dan estimasi geometri.

**C5.** Buktikan $\ln(n!)/(n\ln n)\to1$ untuk $n\ge2$ melalui integral comparison. Jangan mengasumsikan strong Stirling formula.

### D — Iterasi dan penerapan

**D1.** Untuk $x_{n+1}=\frac12x_n+4$, temukan fixed point, rumus error, dan jumlah iterasi cukup untuk error kurang dari $10^{-3}$ bila $x_0=0$.

**D2.** Jika $g:[a,b]\to[a,b]$ dengan $|g(x)-g(y)|\le q|x-y|$ untuk $0\le q\lt 1$, buktikan existence uniqueness fixed point melalui Cauchy.

**D3.** Berikan contoh pemetaan interval ke dirinya yang mempunyai fixed point tetapi iterasi dari suatu titik tidak converge. Jelaskan hipotesis contraction yang gagal.

**D4.** Gunakan jumlah Riemann untuk menentukan $\lim_{n\to\infty}\frac1n\sum_{k=1}^n(k/n)^2$.

**D5.** Untuk $a\gt 0$ dan $x\gt 0$, definisikan $N(x)=\frac12(x+a/x)$. Buktikan $N(x)\ge\sqrt a$. Mengapa Newton ini setelah satu iterasi dapat dipakai untuk menghasilkan barisan menurun menuju $\sqrt a$?

## 3. Tantangan opsional

**T1.** Buktikan setiap barisan real mempunyai subsequence monoton (tidak harus strict), dengan mengelompokkan indeks yang menjadi peak dari semua suku sesudahnya.

**T2.** Buktikan kriteria sequential limit $\lim_{x\to a}f(x)=L$ ekuivalen dengan setiap barisan $x_n\to a$ pada domain dengan $x_n\ne a$ memenuhi $f(x_n)\to L$. Asumsikan $a$ titik akumulasi domain.

**T3.** Jika $a_n$ Cauchy dan $b_n$ Cauchy di $\mathbb R$, buktikan $(a_n b_n)$ Cauchy tanpa menggunakan hasil bahwa keduanya konvergen.

**T4.** Buktikan bahwa untuk $a\gt 1$ dan integer $m\ge1$, $n^m/a^n\to0$, dan gunakan untuk menyimpulkan dominasi polinomial oleh eksponensial. Jelaskan kaitannya dengan estimasi factorial.

## 4. Pembahasan A

**A1.** Untuk setiap $\epsilon\gt 0$, pilih integer $N\gt 2/\epsilon$. Jika $n\ge N$, $|a_n-3|=2/n\le2/N\lt \epsilon$. Maka limit tiga.

**A2.** $|a_n-1|=2/(n+2)\le2/n$ untuk $n\ge1$. Pilih $N\gt 2/\epsilon$, sehingga definisi terpenuhi.

**A3.** Indeks genap: $a_{2k}=1+1/(2k)\to1$. Indeks ganjil: $a_{2k+1}=-1+1/(2k+1)\to-1$. Jika barisan konvergen, seluruh subsequence harus memiliki limit sama. Karena dua limit berbeda, barisan divergen.

**A4.** Karena $b_n\to b\ne0$, ada $N_0$ dengan $|b_n-b|\lt |b|/2$, sehingga $|b_n|\gt |b|/2$ untuk indeks besar. Hitung

```math
\left|\frac{a_n}{b_n}-\frac ab\right|
\le\frac{|a_n-a|}{|b_n|}
+\frac{|a|\,|b-b_n|}{|b|\,|b_n|}.
```

Dengan bound penyebut, kedua suku menuju nol. Jika beberapa $b_n$ awal nol, rasio bisa didefinisikan hanya pada ekor atau diisi nilai sebarang untuk indeks awal; limit tidak bergantung pada prefiks berhingga.

**A5.** Ambil $x_n=1/(2\pi n+\pi/2)$ dan $y_n=1/(2\pi n+3\pi/2)$. Keduanya menuju nol melalui positif. Akan tetapi $\sin(1/x_n)=1$, $\sin(1/y_n)=-1$. Kriteria sequential menolak limit dua sisi, bahkan limit kanan.

## 5. Pembahasan B

**B1.** Jika $a_n\lt 3$, maka $a_{n+1}=(a_n+3)/2\lt 3$ dan $a_{n+1}-a_n=(3-a_n)/2\gt 0$. Dari $a_1=1\lt 3$, induksi memberi meningkat dan upper bound tiga. Monotone convergence memberi limit $L$. Lewat continuity recurrence, $L=(L+3)/2$, sehingga $L=3$.

**B2.** Dari $b_1=1$, $b_2=\sqrt3\gt 1$. Fungsi $x\mapsto\sqrt{2+x}$ meningkat pada $[1,2]$ dan memetakan interval itu ke sendiri. Induksi memberi $b_{n+1}\ge b_n$ dan $b_n\le2$. Limit $L$ memenuhi $L=\sqrt{2+L}$. Maka $L^2-L-2=0$, akar dua atau minus satu. Karena $L\ge1$, limit dua.

**B3.** Suatu barisan bounded seluruhnya berada pada interval tertutup $[a,b]$. Belah interval menjadi dua sama panjang; sedikitnya satu bagian mengandung takhingga banyak suku. Pilih bagian itu sebagai $I_1$ lalu ulangi, menghasilkan interval tertutup nested $I_k$ dengan panjang $(b-a)/2^k$. Dengan kelengkapan (nested interval property), terdapat titik $L$ dalam semua interval. Pilih indeks $n_k\gt n_{k-1}$ dengan $a_{n_k}\in I_k$, mungkin karena tiap $I_k$ mempunyai takhingga banyak indeks. Maka $|a_{n_k}-L|\le |I_k|\to0$. Ini subsequence konvergen.

**B4.** Andaikan $a_n$ tidak menuju $a$. Maka ada $\epsilon\gt 0$ dan takhingga banyak indeks dengan $|a_n-a|\ge\epsilon$. Ambil subsequence seluruhnya dari indeks tersebut. Setiap subsequence lanjut tetap berjarak minimal $\epsilon$ dari $a$, sehingga tidak dapat menuju $a$. Kontradiksi hipotesis.

**B5.** Dari Cauchy criterion untuk $\epsilon=1$, pilih $N$ sehingga $|a_n-a_N|\lt 1$ bagi $n\ge N$. Ekor bounded; prefiks berhingga juga bounded, jadi seluruh barisan bounded. BW memberi subsequence $a_{n_k}\to L$. Untuk $\epsilon\gt 0$, pilih indeks ambang Cauchy sehingga $|a_m-a_n|\lt \epsilon/2$ bagi keduanya besar. Pilih $n_k$ melebihi ambang dengan $|a_{n_k}-L|\lt \epsilon/2$. Maka bagi setiap $n$ besar,

```math
|a_n-L|\le|a_n-a_{n_k}|+|a_{n_k}-L|\lt \epsilon.
```

Jadi barisan converge ke $L$.

## 6. Pembahasan C

**C1.** Subsequences genap menuju dua, ganjil menuju minus dua. Tidak ada limit cluster lain karena setiap indeks genap atau ganjil, dan kedua ekor berada makin dekat nilai itu. Maka $\limsup a_n=2$, $\liminf a_n=-2$.

**C2.** Suku genap tumbuh ke $+\infty$, ganjil ke $-\infty$. Setiap tail unbounded atas dan bawah, sehingga limsup $+\infty$, liminf $-\infty$.

**C3.** Definisikan $u_n=\sup_{k\ge n}a_k$, $\ell_n=\inf_{k\ge n}a_k$. Karena bounded, kedua angka real terdefinisi. Jika $\limsup a_n=\liminf a_n=L$, berarti $u_n\to L$ dan $\ell_n\to L$. Karena $\ell_n\le a_n\le u_n$, teorema apit memberi $a_n\to L$.

**C4.** Untuk $b_n=n^3/2^n\gt 0$, rasio

```math
\frac{b_{n+1}}{b_n}=\frac12(1+1/n)^3\to\frac12.
```

Ada $N$ sehingga rasio untuk $n\ge N$ paling tinggi $3/4$. Maka $0\le b_n\le b_N(3/4)^{n-N}\to0$.

**C5.** Karena $\ln x$ meningkat pada $[1,\infty)$,

```math
\int_1^n\ln x\,dx\le\sum_{k=1}^n\ln k
\le\int_1^n\ln x\,dx+\ln n.
```

Integral $n\ln n-n+1$. Bagi semuanya dengan $n\ln n\gt 0$. Kedua sisi menuju satu karena $1/\ln n\to0$ dan $\ln n/(n\ln n)=1/n\to0$. Ini asymptotic log factorial, bukan strong Stirling formula untuk factorial itu sendiri.

## 7. Pembahasan D

**D1.** Fixed point $x_*=8$. Error $e_n=x_n-8$ memenuhi $e_{n+1}=e_n/2$. Dari $x_0=0$, $|e_n|=8/2^n$. Agar kurang dari $10^{-3}$, perlu $2^n\gt 8000$. $2^{12}=4096$, $2^{13}=8192$, jadi $n=13$ cukup dan minimal.

**D2.** Pilih $x_0\in[a,b]$. Semua iterasi $x_{n+1}=g(x_n)$ tetap di interval. Jarak berurutan memenuhi

```math
|x_{n+1}-x_n|\le q^n|x_1-x_0|.
```

Untuk $m\gt n$, jumlah ekor geometri memberi $|x_m-x_n|\le q^n|x_1-x_0|/(1-q)\to0$. Barisan Cauchy dan real lengkap; limit $L$ tetap di interval tertutup. Pemetaan Lipschitz kontinu, sehingga $g(L)=L$. Jika ada fixed point $L_1,L_2$, $|L_1-L_2|\le q|L_1-L_2|$, memaksa kesamaan.

**D3.** $g(x)=1-x$ pada $[0,1]$, fixed point $1/2$. Dari $x_0=0$, iterasi bergantian $0,1,0,1,\ldots$. Lipschitz constant satu, tidak ada contraction constant kurang dari satu pada interval ini.

**D4.** Ekspresi adalah jumlah Riemann kanan fungsi $x^2$ pada $[0,1]$ dengan lebar $1/n$. Mesh menuju nol, sehingga limit integral $\int_0^1x^2dx=1/3$.

**D5.** Dari $(x-\sqrt a)^2\ge0$, $x+a/x\ge2\sqrt a$ setelah membagi $x\gt 0$. Jadi $N(x)\ge\sqrt a$. Jika $x\ge\sqrt a$, maka $a/x\le x$, sehingga $N(x)\le x$. Setelah iterasi pertama, barisan menurun bounded bawah $\sqrt a$, maka converge ke $L\ge\sqrt a$. Kontinuitas $N$ pada domain positif memberi $L=(L+a/L)/2$, sehingga $L^2=a$ dan $L=\sqrt a$.

## 8. Pembahasan tantangan

**T1.** Sebut indeks $n$ peak jika $a_n\ge a_m$ untuk semua $m\gt n$. Jika ada takhingga banyak peak, ambil indeks peak menaik. Nilai pada setiap peak berikutnya tidak lebih besar dari peak sebelumnya; subsequence nonincreasing. Jika peak berhingga, setelah peak terakhir setiap indeks memiliki suatu indeks lebih besar dengan nilai lebih besar. Pilih indeks pertama setelahnya, lalu berulang pilih indeks berikutnya yang bernilai lebih besar. Ini subsequence strict increasing. Kedua kasus memberi subsequence monoton.

**T2.** Jika limit fungsi $L$, untuk setiap $\epsilon\gt 0$ terdapat $\delta\gt 0$ sehingga $0\lt |x-a|\lt \delta$ pada domain mengimplikasikan $|f(x)-L|\lt \epsilon$. Barisan $x_n\to a$, $x_n\ne a$, akhirnya masuk lingkungan tersebut, jadi $f(x_n)\to L$.

Sebaliknya, andaikan limit fungsi gagal. Ada $\epsilon_0\gt 0$ sehingga untuk setiap $\delta\gt 0$ terdapat titik domain $x$ dengan $0\lt |x-a|\lt \delta$ tetapi $|f(x)-L|\ge\epsilon_0$. Pilih $\delta=1/n$ dan titik $x_n$ yang bersesuaian. Maka $x_n\to a$ dan $x_n\ne a$, tetapi $f(x_n)$ tidak menuju $L$, bertentangan dengan hipotesis. Asumsi titik akumulasi memastikan masalah limit tidak menjadi pernyataan kosong.

**T3.** Barisan Cauchy bounded, sehingga ada batas $A,B\gt 0$ untuk nilai absolut kedua barisan. Untuk $m,n$ besar,

```math
|a_nb_n-a_mb_m|
\le |a_n|\,|b_n-b_m|+|b_m|\,|a_n-a_m|.
```

Pilih ambang sehingga kedua selisih lebih kecil dari $\epsilon/(A+B)$, yang mungkin oleh Cauchy. Lalu ruas kanan kurang dari $\epsilon$. Ini membuktikan product Cauchy langsung.

**T4.** Untuk $b_n=n^m/a^n$,

```math
\frac{b_{n+1}}{b_n}=\frac1a(1+1/n)^m\to1/a\lt 1.
```

Pilih $q$ dengan $1/a\lt q\lt 1$. Untuk $n$ besar, rasio $\le q$, sehingga $b_n\le b_Nq^{n-N}\to0$. Prinsip sama untuk $a^n/n!$: rasio $a/(n+1)\to0$, jadi $a^n/n!\to0$ bagi setiap $a\gt 0$. Dominasi factorial atas exp tetap berbeda dari formula Stirling yang lebih presisi.

## 9. Gerbang penguasaan dan kredit

Target minimal 64/80 poin utama dan 14/20 tiap kelompok; tantangan memperdalam proof methodology. Jika Anda belum dapat memilih antara BW, monotone convergence dan Cauchy criterion, ulangi hipotesis dan buat contoh yang memenuhi salah satu tetapi tidak lainnya.

Kredit R6 Zegarelli Ch11 hlm.243–260; R4 Spivak Ch22 hlm.452–470; R7 Courant–Robbins Supplement VIII §2 hlm.469–472. Semua soal/solusi orisinal, memperdalam completeness yang digunakan di Calculus I tanpa mengulang unit lama. Strong Stirling, power series dan infinite products masih pada bab berikutnya.
