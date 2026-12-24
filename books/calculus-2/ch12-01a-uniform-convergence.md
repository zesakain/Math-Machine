# Bab 12.1 A — Konvergensi seragam dan limit fungsi

Pada bab sebelumnya, setiap suku barisan atau deret merupakan bilangan. Sekarang kita mempertimbangkan barisan yang setiap anggotanya adalah **fungsi**.

Misalnya, untuk setiap bilangan asli $n$, kita mempunyai fungsi

```math
f_n(x)=x^n,\qquad 0\le x\le1.
```

Pada setiap nilai $x$ tertentu, kita memperoleh sebuah barisan bilangan. Jika semua barisan bilangan tersebut mempunyai limit, kita dapat mendefinisikan fungsi baru.

Tetapi ada pertanyaan yang jauh lebih sulit: apakah seluruh grafik fungsi mendekati grafik limit secara serempak?

Pertanyaan ini penting ketika kita ingin menukar limit dengan operasi seperti integral dan turunan.

## Konvergensi titik demi titik dan seragam (CII12.01)

Kata *uniform* berasal dari Latin *uniformis*, satu bentuk atau satu pola. Dalam konteks ini, pola yang sama berarti satu ambang indeks yang berlaku untuk semua titik domain sekaligus.

Misalkan $A$ merupakan himpunan tak kosong, dan $f_n:A\to\mathbb R$ sebuah barisan fungsi.

### Konvergensi titik demi titik

Kita mengatakan $f_n$ **konvergen titik demi titik** (*pointwise convergence*) menuju $f$ pada $A$ jika

```math
\forall x\in A,\quad \forall\varepsilon>0,\quad
\exists N\in\mathbb N:\quad
\forall n\ge N,\quad |f_n(x)-f(x)|<\varepsilon.
```

Di sini $x$ dipilih sebelum $N$. Artinya, ambang $N$ boleh bergantung pada $x$ dan $\varepsilon$.

Misalkan $f_n(x)=x^n$ pada $[0,1]$.

- Jika $0\le x<1$, pangkat $x^n$ menuju nol.
- Jika $x=1$, $x^n=1$ untuk semua $n$.

Jadi limit titik demi titiknya

```math
f(x)=\begin{cases}
0,&0\le x<1,\\
1,&x=1.
\end{cases}
```

Untuk $x=1/2$, suku $x^n$ cepat menjadi kecil. Untuk $x=0{,}999$, diperlukan indeks jauh lebih besar agar pangkatnya kecil.

Tidak ada jaminan satu indeks dapat menyelesaikan persoalan keduanya, apalagi seluruh titik pada $[0,1]$ sekaligus.

### Konvergensi seragam

Kita mengatakan $f_n$ **konvergen seragam** menuju $f$ pada $A$ jika

```math
\forall\varepsilon>0,\quad
\exists N\in\mathbb N:\quad
\forall x\in A,\quad\forall n\ge N,\quad
|f_n(x)-f(x)|<\varepsilon.
```

Sekarang ambang $N$ ditentukan sebelum $x$. Artinya, setelah memilih toleransi $\varepsilon$, kita mesti menemukan satu ambang yang bekerja untuk seluruh domain.

Konvergensi seragam mengimplikasikan konvergensi titik demi titik. Tetapi sebaliknya tidak berlaku.

### Negasi definisi seragam

Negasi benar bukan sekadar ada sebuah titik tempat konvergensi gagal.

Negasi konvergensi seragam adalah

```math
\exists\varepsilon_0>0,\quad
\forall N\in\mathbb N,\quad
\exists n\ge N,\quad\exists x\in A:
\quad |f_n(x)-f(x)|\ge\varepsilon_0.
```

Untuk setiap ambang yang diajukan, kita boleh memilih titik yang berbeda dan indeks lebih besar untuk menghasilkan pelanggaran toleransi.

Karena itulah sebuah barisan titik $x_n$ yang bergantung pada $n$ sangat berguna dalam mencari bukti kegagalan seragam.

Misalnya untuk $f_n(x)=x^n$ dan limit di atas, pilih $x_n=(1/2)^{1/n}<1$.

Maka $f(x_n)=0$, sementara

```math
f_n(x_n)=\left((1/2)^{1/n}\right)^n=\frac12.
```

Jadi galat setidaknya $1/2$ untuk setiap $n$. Barisan tidak konvergen seragam pada $[0,1]$, maupun pada $[0,1)$.

Tetapi pada $[0,r]$ dengan $0\le r<1$,

```math
|f_n(x)|\le r^n\to0.
```

Di setiap interval yang berhenti sebelum 1, konvergensinya seragam. Pelajaran pertama: **domain merupakan bagian dari kesimpulan konvergensi seragam**.

### Ukuran galat maksimum: norma supremum

Untuk fungsi terbatas $g:A\to\mathbb R$, definisikan

```math
\|g\|_\infty=\sup_{x\in A}|g(x)|.
```

Kata supremum berarti batas atas terkecil. Nilainya tidak harus dicapai pada titik domain.

Jika galat $f_n-f$ tidak terbatas, kita dapat menganggap supremumnya $+\infty$ dalam pengertian real diperluas. Jika supremum galat berhingga, kriteria seragam dapat ditulis

```math
\|f_n-f\|_\infty\to0.
```

Ini ekuivalen dengan definisi epsilon: jika galat setiap titik kurang dari $\varepsilon/2$, supremumnya paling besar $\varepsilon/2<\varepsilon$; sebaliknya, jika supremum kurang dari $\varepsilon$, setiap galat titik juga kurang dari $\varepsilon$.

Untuk $g_n(x)=x^n$ pada $[0,1)$, supremum galat terhadap nol adalah 1 untuk setiap $n$, tetapi maksimum tidak tercapai karena $x=1$ tidak berada di domain.

Mengira supremum harus dicapai dapat membuat kita salah mengklasifikasikan konvergensi.

### Contoh 1: limit yang tetap kontinu namun tidak seragam

Ambil

```math
g_n(x)=x^{2n}(1-x^{2n}),\qquad 0\le x\le1.
```

Untuk setiap $x<1$, $x^{2n}\to0$, sehingga $g_n(x)\to0$. Di $x=1$ nilainya juga nol. Limitnya adalah fungsi nol yang kontinu.

Namun untuk $x_n=(1/2)^{1/(2n)}$ kita mempunyai $x_n^{2n}=1/2$, sehingga

```math
g_n(x_n)=\frac14.
```

Karena untuk $0\le y\le1$, $y(1-y)\le1/4$, kita bahkan mengetahui norma supremum persis $1/4$.

Konvergensi titik demi titik menuju fungsi kontinu belum menjamin konvergensi seragam.

### Contoh 2: domain tak terbatas

Ambil $f_n(x)=x/(n+x)$ pada $[0,\infty)$.

Untuk setiap $x$ tetap, $f_n(x)\to0$.

Pada $[0,M]$ dengan $M$ tetap, $f_n(x)\le M/n$ sehingga konvergen seragam.

Tetapi pada seluruh $[0,\infty)$, pilih $x_n=n$. Maka $f_n(n)=1/2$ untuk setiap $n$. Tidak seragam. Bahkan supremum galat pada domain itu adalah 1.

### Contoh 3: rasionalisasi sebagai alat estimasi

Tentukan apakah $f_n(x)=\sqrt{x^2+1/n}-|x|$ menuju nol secara seragam pada $\mathbb R$.

Untuk bilangan $u,v\ge0$, berlaku $\sqrt{u+v}\le\sqrt u+\sqrt v$. Ini dapat diperiksa dengan menguadratkan kedua sisi.

Maka

```math
0\le\sqrt{x^2+1/n}-|x|\le\frac1{\sqrt n}.
```

Batas kanan tidak bergantung pada $x$, sehingga konvergen seragam pada seluruh $\mathbb R$.

Jika kita hanya melakukan rasionalisasi dan membagi oleh $|x|$, kita dapat memperoleh batas yang tidak berguna di nol. Ketaksamaan akar mengatasi persoalan tersebut tanpa membuang titik domain.

## Limit seragam dan kontinuitas (CII12.02)

Jika $f_n$ kontinu dan $f_n\to f$ titik demi titik, fungsi limit tidak harus kontinu.

Contoh $x^n$ pada $[0,1]$ telah menunjukkan ini: semua $f_n$ adalah polinomial, tetapi limitnya meloncat di 1.

Teorema yang benar menggunakan konvergensi seragam.

### Teorema limit seragam

Misalkan setiap $f_n$ kontinu pada $A\subset\mathbb R$, dan $f_n$ konvergen seragam menuju $f$ pada $A$. Maka $f$ kontinu pada $A$, dengan kontinuitas relatif pada domain tersebut.

Tidak perlu mengasumsikan bahwa $A$ merupakan interval tertutup atau kompak.

**Bukti.** Tetapkan titik $x_0\in A$ dan toleransi $\varepsilon>0$.

Karena konvergensi seragam, pilih satu $N$ sehingga untuk semua $x\in A$,

```math
|f_N(x)-f(x)|<\frac{\varepsilon}{3}.
```

Fungsi $f_N$ kontinu di $x_0$. Maka terdapat $\delta>0$ sehingga $|x-x_0|<\delta$ dengan $x\in A$ mengakibatkan

```math
|f_N(x)-f_N(x_0)|<\frac{\varepsilon}{3}.
```

Sekarang tambahkan dan kurangi dua nilai fungsi yang sama.

```math
\begin{aligned}
|f(x)-f(x_0)|
&\le|f(x)-f_N(x)|
+|f_N(x)-f_N(x_0)|\\
&\quad+|f_N(x_0)-f(x_0)|\\
&<\varepsilon.
\end{aligned}
```

Ini membuktikan kontinuitas $f$ di $x_0$. Teknik ini sering disebut argumen epsilon per tiga.

Mengapa konvergensi titik demi titik tidak cukup? Jika hanya memiliki konvergensi titik demi titik, pilihan $N$ yang cocok untuk $x_0$ mungkin tidak cocok untuk semua $x$ dekat $x_0$. Kita telah kehilangan kontrol atas suku pertama dalam ketaksamaan.

### Konvergensi seragam berbeda dari kontinuitas seragam

Keduanya memakai kata *seragam*, tetapi mengatur hal berbeda.

- Konvergensi seragam mengatur kapan $f_n(x)$ mendekati $f(x)$ untuk semua $x$.
- Kontinuitas seragam mengatur seberapa dekat dua input harus dipilih agar nilai dari satu fungsi tertentu berdekatan, dengan satu $\delta$ untuk semua lokasi.

Fungsi $f(x)=x^2$ tidak kontinu seragam pada $\mathbb R$. Namun barisan konstan $f_n=f$ jelas konvergen seragam menuju $f$ karena galatnya nol.

Ada teorema tambahan: jika setiap $f_n$ kontinu seragam pada $A$ dan $f_n\to f$ seragam, maka $f$ juga kontinu seragam.

Buktinya sama dengan argumen tiga suku, tetapi untuk pasangan sembarang $x,y\in A$. Setelah memilih $N$ berdasarkan $\varepsilon$, gunakan kontinuitas seragam $f_N$ untuk memilih satu $\delta$ yang berlaku bagi semua pasangan dengan $|x-y|<\delta$.

Pada interval tertutup berhingga, setiap fungsi kontinu sudah kontinu seragam (Heine–Cantor). Pada domain tak terbatas atau terbuka, kita tidak dapat menganggap hal tersebut.

### Limit seragam fungsi terbatas

Jika setiap $f_n$ terbatas dan $f_n\to f$ secara seragam pada $A$, maka $f$ terbatas.

Pilih $N$ sehingga $|f_N(x)-f(x)|\le1$ untuk semua $x$. Misalkan $|f_N|\le B$. Maka $|f(x)|\le B+1$ di seluruh domain.

Keterbatasan limit titik demi titik tidak dijamin. Sebagai contoh, definisikan fungsi kontinu pada $[0,1]$:

```math
f_n(x)=\begin{cases}
n^2x,&0\le x\le1/n,\\
1/x,&1/n\le x\le1.
\end{cases}
```

Kedua rumus bernilai $n$ di titik sambungan, jadi fungsi kontinu dan terbatas untuk tiap $n$.

Limitnya bernilai $1/x$ untuk $x>0$ dan nol di $x=0$. Fungsi limit tidak terbatas.

### Teorema Dini: kapan titik demi titik cukup?

Ada kondisi tambahan yang membuat konvergensi titik demi titik menjadi seragam.

Misalkan $f_n,f$ kontinu pada interval kompak $[a,b]$, $f_n\to f$ titik demi titik, dan untuk setiap $x$ barisan $f_n(x)$ tidak meningkat terhadap $n$.

Maka konvergensinya seragam. Ini disebut **Teorema Dini**.

Ambil $g_n=f_n-f$. Maka $g_n\ge0$ dan $g_n$ menurun ke nol titik demi titik.

Andaikan tidak seragam. Terdapat $\varepsilon_0>0$, indeks $n_j\to\infty$ dan titik $x_j$ dengan $g_{n_j}(x_j)\ge\varepsilon_0$. Kekompakan interval memungkinkan subsekuens $x_j\to x_*$ tanpa keluar dari interval.

Tetapkan indeks $m$. Untuk $j$ besar, $n_j\ge m$, sehingga

```math
g_m(x_j)\ge g_{n_j}(x_j)\ge\varepsilon_0.
```

Karena $g_m$ kontinu, ambil limit subsekuens: $g_m(x_*)\ge\varepsilon_0$.

Tetapi ini berlaku untuk setiap $m$. Akibatnya $g_m(x_*)$ tidak menuju nol, bertentangan dengan konvergensi titik demi titik.

Jika $f_n$ tidak menurun terhadap indeks, terapkan hasil pada $-f_n$.

Kekompakan dan kontinuitas limit penting. Contoh $x^n$ menurun terhadap $n$ pada $[0,1]$ tetapi limit tidak kontinu, sehingga tidak seragam. Pada $[0,1)$ limitnya kontinu nol, tetapi domain tidak kompak, dan lagi-lagi tidak seragam.

### Nilai fungsi pada titik yang bergerak

Jika $f_n\to f$ seragam dan $f$ kontinu, maka untuk setiap barisan $x_n\in A$ dengan $x_n\to x\in A$,

```math
f_n(x_n)\to f(x).
```

Buktinya adalah ketaksamaan

```math
|f_n(x_n)-f(x)|
\le\|f_n-f\|_\infty+|f(x_n)-f(x)|.
```

Kedua suku menuju nol.

Jika kita tidak mengasumsikan kontinuitas $f$, pernyataan ini dapat gagal meskipun konvergensi seragam: ambil barisan konstan yang sama dengan fungsi loncat dan pilih titik yang mendekati titik loncat dari sisi lain.

Pada interval kompak, terdapat implikasi balik. Asumsikan $f$ kontinu dan untuk setiap barisan konvergen $x_n\to x$ dalam interval kita mempunyai $f_n(x_n)\to f(x)$. Jika konvergensi tidak seragam, pilih indeks $n_j$ dan titik $x_j$ yang melanggar batas galat. Pilih subsekuens $x_j\to x_*$, lalu bentuk barisan penuh $y_n$ dengan $y_{n_j}=x_j$ dan $y_n=x_*$ untuk indeks lain. Maka $y_n\to x_*$. Hipotesis memberi $f_{n_j}(x_j)\to f(x_*)$, dan kontinuitas memberi $f(x_j)\to f(x_*)$. Selisih menuju nol, kontradiksi. Jadi konvergensinya seragam.

## Integral limit fungsi (CII12.03)

Kita sekarang membahas **pertukaran limit dan integral**. Pertukaran berarti mengubah urutan dua operasi:

```math
\lim_{n\to\infty}\int_a^b f_n(x)dx
\quad \text{dan}\quad
\int_a^b\lim_{n\to\infty} f_n(x)dx.
```

Kedua ekspresi tidak selalu sama.

### Limit seragam fungsi Riemann-integrabel

Jika setiap $f_n$ Riemann-integrabel pada interval tertutup berhingga $[a,b]$ dan $f_n\to f$ seragam pada interval itu, maka $f$ Riemann-integrabel dan

```math
\lim_{n\to\infty}\int_a^b f_n(x)dx
=\int_a^b f(x)dx.
```

Mari kita buktikan dua klaim tersebut terpisah.

**Pertama: keterintegralan limit.**

Jika $a=b$, semua integral bernilai nol dan pernyataan jelas. Asumsikan $a<b$.

Dari teorema keterbatasan sebelumnya, $f$ terbatas.

Ambil $\varepsilon>0$. Pilih $N$ sehingga

```math
\|f-f_N\|_\infty<\frac{\varepsilon}{4(b-a)}.
```

Karena $f_N$ Riemann-integrabel, terdapat partisi $P$ sehingga

```math
U(f_N,P)-L(f_N,P)<\frac{\varepsilon}{2}.
```

Di setiap potongan, supremum $f$ tidak lebih besar daripada supremum $f_N$ ditambah toleransi, dan infimumnya tidak lebih kecil daripada infimum $f_N$ dikurangi toleransi.

Maka

```math
\begin{aligned}
U(f,P)-L(f,P)
&\le U(f_N,P)-L(f_N,P)\\
&\quad+2(b-a)\|f-f_N\|_\infty\\
&<\varepsilon.
\end{aligned}
```

Ini kriteria Darboux untuk keterintegralan Riemann. Jadi $f$ terintegralkan.

**Kedua: pertukaran integral.**

Karena semua fungsi yang terlibat terintegralkan,

```math
\begin{aligned}
\left|\int_a^b f_n-\int_a^b f\right|
&\le\int_a^b|f_n(x)-f(x)|dx\\
&\le(b-a)\|f_n-f\|_\infty.
\end{aligned}
```

Ruas kanan menuju nol.

Bukti memberikan batas galat kuantitatif, bukan sekadar keberadaan limit.

### Contoh 4: galat yang dapat dihitung

Ambil $f_n(x)=x^2+\sin(nx)/n$ pada $[-1,2]$.

Limitnya $f(x)=x^2$, dan norma galat paling besar $1/n$.

Jadi

```math
\left|\int_{-1}^{2}f_n(x)dx
-\int_{-1}^{2}x^2dx\right|
\le\frac3n.
```

Integral $x^2$ pada interval tersebut sama dengan 3. Tidak perlu mengintegralkan fungsi berfrekuensi tinggi satu per satu untuk membuktikan limitnya.

### Konvergensi titik demi titik tetapi integral tidak ikut

Buat segitiga tipis pada $[0,1]$. Untuk $n\ge2$, definisikan

```math
f_n(x)=\begin{cases}
n^2x,&0\le x\le1/n,\\
2n-n^2x,&1/n\le x\le2/n,\\
0,&2/n\le x\le1.
\end{cases}
```

Fungsinya kontinu, tak negatif, memiliki lebar alas $2/n$ dan tinggi $n$.

Untuk setiap $x>0$, pada $n$ cukup besar berlaku $x>2/n$, sehingga $f_n(x)=0$. Di nol juga selalu nol. Limit titik demi titik adalah fungsi nol.

Tetapi luas segitiga selalu

```math
\int_0^1f_n(x)dx=\frac12\frac2n n=1.
```

Sementara integral fungsi limit nol.

Jadi kedua ekspresi limit integral tidak sama. Fungsi semakin sempit namun semakin tinggi; massa integral tidak menghilang.

Perhatikan bahwa teorema untuk limit seragam tidak diterapkan, sebab norma supremum $f_n$ malah sama dengan $n$.

### Limit titik demi titik dapat kehilangan keterintegralan

Enumerasikan bilangan rasional dalam $[0,1]$ menjadi $r_1,r_2,\ldots$; ini mungkin karena rasional terhitung.

Definisikan $g_n$ bernilai 1 pada titik $r_1,\dots,r_n$ dan nol di titik lain.

Setiap $g_n$ Riemann-integrabel dengan integral nol, karena finit banyak nilai titik tunggal tidak memengaruhi integral.

Limit titik demi titiknya adalah fungsi yang bernilai 1 pada semua rasional dan nol pada semua irasional.

Pada setiap potongan interval tak degenerat, terdapat rasional dan irasional. Supremumnya 1 dan infimumnya 0. Jadi selisih jumlah atas dan bawah selalu 1 pada $[0,1]$. Fungsi limit tidak Riemann-integrabel.

Ini memperjelas mengapa bukti keterintegralan limit dalam teorema sebelumnya penting.

### Interval yang panjangnya tak hingga

Bahkan konvergensi seragam pada $[0,\infty)$ saja tidak cukup untuk menukar integral tak wajar.

Ambil $f_n(x)=1/n$ pada $[n,2n]$ dan nol di luar interval tersebut.

Norma supremumnya $1/n$, sehingga $f_n\to0$ seragam pada $[0,\infty)$.

Namun

```math
\int_0^\infty f_n(x)dx=\frac1n(2n-n)=1.
```

Massa bergeser semakin jauh ke kanan, bukan menghilang.

Untuk pertukaran limit pada domain tak terbatas, kita membutuhkan pengendalian ekor tambahan atau teorema konvergensi integral yang cocok.

### Batas integral yang ikut bergerak

Misalkan $f_n\to f$ seragam pada $[0,1]$ dan semua terintegralkan.

Untuk batas atas $b_n\in[0,1]$ dengan $b_n\to b$, kita memiliki

```math
\int_0^{b_n}f_n(x)dx\to\int_0^b f(x)dx.
```

Buktinya: tambahkan dan kurangi $\int_0^{b_n}f$. Selisih pertama dibatasi $\|f_n-f\|_\infty$ (panjang interval kurang dari satu). Selisih kedua dibatasi $B|b_n-b|$ jika $|f|\le B$. Kedua batas menuju nol.

### Perspektif tambahan: integrasi fungsi teregulasi

Fungsi **teregulasi** adalah fungsi yang merupakan limit seragam fungsi-fungsi tangga pada interval tertutup.

Untuk fungsi tangga $s$, kita dapat mendefinisikan integral langsung sebagai jumlah nilai konstan pada tiap interval dikali panjang interval. Nilai di titik partisi tidak berpengaruh.

Jika partisinya diperhalus, integral tidak berubah karena panjang interval terpecah menjadi jumlah panjang. Dua partisi memiliki perhalusan bersama, sehingga definisi itu tidak bergantung pada pilihan partisi.

Jika $s_n\to f$ seragam, maka $s_n$ merupakan barisan Cauchy seragam, dan

```math
\left|\int_a^b s_n-\int_a^b s_m\right|
\le(b-a)\|s_n-s_m\|_\infty\to0.
```

Karena bilangan real lengkap, integral fungsi tangga memiliki limit.

Jika $t_n$ juga fungsi tangga yang mendekati $f$ seragam, maka

```math
\|s_n-t_n\|_\infty
\le\|s_n-f\|_\infty+\|t_n-f\|_\infty\to0.
```

Jadi kedua limit integral sama. Ini memberi cara alternatif mendefinisikan integral untuk fungsi teregulasi.

Fungsi kontinu pada interval kompak selalu teregulasi karena kontinuitas seragam memungkinkan pendekatan tangga dengan partisi halus.

Fungsi teregulasi memiliki limit satu sisi pada setiap titik yang relevan. Alasannya: ambil fungsi tangga $s_n$ yang mendekati $f$ seragam. Di dekat suatu titik tetap dari satu sisi, $s_n$ akhirnya konstan; selisih nilai $f$ pada dua titik cukup dekat dibatasi dua galat seragam. Kriteria Cauchy untuk limit satu sisi berlaku.

Implikasi balik juga berlaku: jika suatu fungsi mempunyai limit kanan yang berhingga di setiap titik selain ujung kanan, dan limit kiri yang berhingga di setiap titik selain ujung kiri, maka fungsi tersebut teregulasi. Untuk melihat ini, tetapkan $\varepsilon>0$ dan cari suatu partisi berhingga yang membuat osilasi fungsi pada setiap interval terbuka potongan kurang dari $\varepsilon$.

Batas satu sisi menjamin adanya interval pendek dengan osilasi kurang dari $\varepsilon$ di sebelah kanan atau kiri setiap titik. Misalkan $c$ adalah supremum titik-titik yang dapat dicapai dari $a$ dengan partisi berhingga semacam itu. Limit kanan di $a$ memberi kemajuan awal. Jika $c>a$, pilih lingkungan kiri $c$ dengan osilasi kecil, lalu ambil titik yang sudah dapat dicapai di dalam lingkungan itu dan sambungkan satu interval sampai $c$. Ini membuktikan $c$ sendiri dapat dicapai. Jika $c<b$, gunakan lingkungan kanan $c$ untuk maju lagi, bertentangan dengan sifat supremum. Jadi $c=b$.

Pada tiap interval terbuka hasil partisi, ambil satu nilai fungsi yang mewakili interval sebagai tinggi fungsi tangga. Pada titik-titik partisi, tetapkan nilai tangga persis sama dengan nilai fungsi asli. Galat seragam kurang dari $\varepsilon$. Lakukan untuk $\varepsilon=1/n$; konstruksi memberikan barisan tangga yang mendekat seragam.

Sebaliknya, fungsi Riemann-integrabel tidak harus teregulasi. Misalnya $f(x)=\sin(1/x)$ untuk $x>0$, $f(0)=0$ pada $[0,1]$. Fungsi terbatas dan kontinu pada $[\delta,1]$ untuk setiap $\delta>0$, sehingga selisih jumlah Darboux pada bagian $[0,\delta]$ dapat dibatasi $2\delta$. Maka fungsi Riemann-integrabel. Tetapi ia tidak memiliki limit kanan di nol, sehingga bukan fungsi teregulasi.

Ini memperlihatkan satu cara yang berguna membangun teori integral, sekaligus batas cakupannya.

## Limit turunan: syarat yang lebih kuat (CII12.04)

Bisakah kita menulis

```math
\frac d{dx}\left(\lim_{n\to\infty}f_n(x)\right)
=\lim_{n\to\infty}f_n'(x)?
```

Tidak selalu, bahkan jika $f_n\to f$ seragam.

### Kontra-contoh: limit tidak terdiferensialkan

Ambil

```math
f_n(x)=\sqrt{x^2+1/n},\qquad x\in\mathbb R.
```

Setiap $f_n$ mulus, tetapi kita sudah menunjukkan bahwa $f_n\to |x|$ seragam. Fungsi limit tidak terdiferensialkan di nol.

Jadi sifat terdiferensialkan tidak dipertahankan oleh konvergensi seragam fungsi saja.

### Kontra-contoh: osilasi kecil tetapi turunan besar

Ambil $f_n(x)=\sin(n^2x)/n$.

Karena $|f_n|\le1/n$, fungsi-fungsi tersebut menuju nol secara seragam pada $\mathbb R$.

Tetapi

```math
f_n'(x)=n\cos(n^2x).
```

Di $x=0$, turunan bernilai $n$, yang tidak memiliki limit berhingga. Turunan fungsi limit adalah nol, tetapi limit turunan bahkan tidak ada.

Amplitudo kecil tidak berarti kemiringan kecil.

Ada juga kegagalan yang lebih halus: definisikan $f_n(x)=x/(1+n^2x^2)$ pada $\mathbb R$.

Dengan $t=nx$ dan $|t|/(1+t^2)\le1/2$, kita memperoleh norma supremum $f_n$ tidak lebih dari $1/(2n)$, sehingga konvergen seragam menuju nol.

Turunannya

```math
f_n'(x)=\frac{1-n^2x^2}{(1+n^2x^2)^2}.
```

Untuk setiap $x\ne0$, nilai ini menuju nol; di nol selalu 1. Jadi limit turunan ada di setiap titik, tetapi berbeda dari turunan limit di nol. Konvergensi titik demi titik turunan pun tidak cukup.

### Teorema limit turunan dan satu nilai awal

Misalkan pada interval tertutup berhingga $[a,b]$, setiap $f_n$ terdiferensialkan dengan turunan Riemann-integrabel. Asumsikan:

1. Turunan $f_n'$ konvergen seragam pada $[a,b]$ ke fungsi kontinu $g$.
2. Untuk suatu titik $x_0\in[a,b]$, barisan bilangan $f_n(x_0)$ konvergen ke $c$.

Maka $f_n$ konvergen seragam menuju fungsi

```math
f(x)=c+\int_{x_0}^x g(t)dt.
```

Fungsi tersebut terdiferensialkan, dan $f'(x)=g(x)$ (di ujung, pahami turunan satu sisi).

Jika $f_n'\in C([a,b])$, kontinuitas $g$ sudah mengikuti teorema limit seragam fungsi kontinu. Tetapi jika turunan $f_n'$ hanya terintegralkan, hipotesis kontinuitas $g$ perlu disebutkan dalam bukti berbasis Teorema Dasar Kalkulus ini.

### Bukti dengan integral

Teorema Dasar Kalkulus untuk turunan yang integrabel memberikan

```math
f_n(x)=f_n(x_0)+\int_{x_0}^{x}f_n'(t)dt.
```

Evaluasi selisih dengan calon limit:

```math
\begin{aligned}
|f_n(x)-f(x)|
&\le |f_n(x_0)-c|
+\left|\int_{x_0}^x(f_n'-g)\right|\\
&\le |f_n(x_0)-c|+(b-a)\|f_n'-g\|_\infty.
\end{aligned}
```

Kedua suku di ruas kanan menuju nol, tanpa bergantung pada $x$. Jadi konvergensi seragam.

Karena $g$ kontinu, Teorema Dasar Kalkulus memberi turunan $f'=g$.

Nilai pada satu titik diperlukan agar konstanta integrasi tidak berubah tanpa kendali. Misalnya $f_n(x)=n$ mempunyai turunan nol untuk semua $n$, tetapi fungsi itu tidak mendekati fungsi real berhingga di titik mana pun.

### Bentuk lebih umum dengan Teorema Nilai Rata-rata

Sebenarnya terdapat bentuk teorema yang tidak memerlukan kontinuitas $g$ secara eksplisit, jika setiap $f_n$ terdiferensialkan dan turunan-turunannya konvergen seragam.

Dengan Teorema Nilai Rata-rata pada $f_n-f_m$,

```math
|f_n(x)-f_m(x)|
\le |f_n(x_0)-f_m(x_0)|
+(b-a)\|f_n'-f_m'\|_\infty.
```

Kondisi satu nilai awal dan konvergensi seragam turunan membuktikan barisan fungsi Cauchy seragam, sehingga mempunyai limit seragam $f$.

Untuk titik interior $x$ dan $h\ne0$ cukup kecil, terapkan Teorema Nilai Rata-rata pada $f_m-f_n$:

```math
\left|
\frac{f_m(x+h)-f_m(x)}h
-\frac{f_n(x+h)-f_n(x)}h
\right|
\le\|f_m'-f_n'\|_\infty.
```

Tahan $n$ tetap, lalu ambil $m\to\infty$. Sisi kiri menuju selisih hasil bagi dari $f$ dan $f_n$; sisi kanan dibatasi pada limit oleh $\|g-f_n'\|_\infty$.

Pilih $n$ agar dua galat turunan $f_n'-g$ kecil, lalu pilih $h$ kecil agar hasil bagi dari $f_n$ mendekati $f_n'(x)$. Argumen tiga suku menunjukkan hasil bagi dari $f$ mendekati $g(x)$.

Jadi $f'=g$ walaupun kita tidak mengasumsikan $g$ kontinu. Bentuk ini berguna ketika turunan sendiri tidak harus kontinu. Namun pada aplikasi deret fungsi mulus, bentuk pertama sering lebih sederhana.

### Contoh 5: membuat turunan mendekat dari satu titik

Misalkan $f_n(x)=c_n+\int_0^x(3t^2+\sin(nt)/n)dt$ pada $[0,1]$ dan $c_n\to2$.

Maka

```math
f_n'(x)=3x^2+\frac{\sin(nx)}n
\quad\longrightarrow\quad g(x)=3x^2
```

secara seragam. Satu nilai awal $f_n(0)=c_n\to2$.

Teorema memberi $f_n\to2+x^3$ seragam, dan turunan limit $3x^2$.

### Panjang kurva tidak otomatis mengikuti limit seragam

Kita sudah belajar bahwa panjang grafik bergantung pada turunan.

Definisikan $f_n(x)=\operatorname{dist}(nx,\mathbb Z)/n$ untuk $0\le x\le1$. Fungsi jarak ke bilangan bulat membentuk gelombang segitiga: setiap selang panjang $1/n$ terdiri dari dua ruas dengan kemiringan $+1$ dan $-1$.

Karena tinggi maksimum $1/(2n)$, fungsi menuju nol seragam.

Namun panjang setiap grafik adalah $\sqrt2$: setiap ruas memiliki panjang $\sqrt2$ kali perpindahan horizontal dan seluruh perpindahan horizontal berjumlah 1.

Grafik fungsi limit panjangnya 1, bukan $\sqrt2$.

Ini menunjukkan bahwa kontrol galat posisi saja tidak menjamin kontrol besaran yang bergantung pada turunan atau variasi sepanjang lintasan.

## Cauchy seragam dan uji-M Weierstrass (CII12.05)

Kita sudah mengenal kriteria Cauchy untuk barisan bilangan. Sekarang terapkan gagasan tersebut pada barisan fungsi.

### Kriteria Cauchy seragam

Barisan fungsi $f_n:A\to\mathbb R$ disebut Cauchy seragam jika

```math
\forall\varepsilon>0,\ \exists N:
\ \forall m,n\ge N,\ \forall x\in A,\quad
|f_n(x)-f_m(x)|<\varepsilon.
```

Barisan tersebut konvergen seragam ke suatu fungsi real pada $A$ jika dan hanya jika ia Cauchy seragam.

Jika $f_n\to f$ seragam, ketaksamaan segitiga langsung menghasilkan syarat Cauchy seragam.

Sebaliknya, jika barisan Cauchy seragam, pada setiap $x$ tetap barisan bilangan $f_n(x)$ merupakan barisan Cauchy. Kelengkapan real memberi limit $f(x)$.

Ambil $\varepsilon>0$ dan pilih indeks $N$ sehingga selisih $|f_n(x)-f_m(x)|<\varepsilon/2$ untuk semua $m,n\ge N$ dan semua $x$.

Tetapkan $n\ge N$ lalu biarkan $m\to\infty$ pada setiap $x$. Hasilnya

```math
|f_n(x)-f(x)|\le\frac{\varepsilon}{2}<\varepsilon
```

untuk semua $x$. Karena $N$ sama, konvergensinya seragam.

Kriteria ini berguna jika fungsi limit belum diketahui.

### Deret fungsi

Deret fungsi

```math
\sum_{n=1}^{\infty}u_n(x)
```

didefinisikan melalui barisan jumlah parsial

```math
S_N(x)=\sum_{n=1}^N u_n(x).
```

Deret konvergen seragam jika $S_N$ konvergen seragam. Perhatikan bahwa konvergensi seragam suku $u_n\to0$ sendiri tidak cukup.

Misalnya $u_n(x)=1/n$ untuk semua $x$, jelas menuju nol secara seragam, tetapi deret harmonik divergen.

Sesuai kriteria Cauchy, deret fungsi konvergen seragam tepat jika untuk setiap $\varepsilon>0$ ada $N$ sehingga

```math
\left|\sum_{k=n+1}^m u_k(x)\right|<\varepsilon
```

untuk semua $m>n\ge N$ dan semua $x$.

### Uji-M Weierstrass

Misalkan ada deret bilangan nonnegatif $\sum M_n$ yang konvergen dan

```math
|u_n(x)|\le M_n
\quad\text{untuk semua }x\in A.
```

Maka $\sum u_n(x)$ konvergen mutlak pada setiap $x$, dan konvergen seragam pada $A$.

**Bukti.** Pada setiap $x$ tetap, $\sum|u_n(x)|\le\sum M_n$ sebagai perbandingan deret nonnegatif; maka konvergen mutlak.

Untuk seragam, gunakan ekor:

```math
\sup_{x\in A}\left|\sum_{k=n+1}^{\infty}u_k(x)\right|
\le\sum_{k=n+1}^{\infty}M_k.
```

Sisi kanan tidak bergantung pada $x$ dan menuju nol. Jadi konvergen seragam.

M pada nama uji mengingatkan kita pada sebuah *majoran*, yaitu batas atas magnitudo suku. Uji ini merupakan syarat cukup, bukan syarat perlu.

### Contoh 6: deret trigonometri dengan peluruhan geometri

```math
F(x)=\sum_{n=1}^{\infty}\frac{\sin(3nx)}{4^n}.
```

Untuk seluruh real, tetapkan $M_n=4^{-n}$. Deret majoran geometri konvergen. Maka $F$ kontinu (limit seragam jumlah parsial yang kontinu), dan pada interval berhingga kita dapat mengintegralkan suku demi suku.

Galat setelah memakai $N$ suku dibatasi

```math
\sum_{n=N+1}^{\infty}4^{-n}=\frac{4^{-N}}3.
```

Kita mendapat jaminan galat grafik di seluruh domain.

### Contoh 7: uji pada deret turunan

Ambil

```math
F(x)=\sum_{n=1}^{\infty}\frac{\sin(nx)}{n^3}.
```

Suku asal dibatasi $1/n^3$. Turunannya $n\cos(nx)/n^3=\cos(nx)/n^2$, juga mempunyai majoran yang konvergen.

Kedua deret konvergen seragam, dan jumlah parsial di titik 0 selalu nol.

Teorema turunan memberi

```math
F'(x)=\sum_{n=1}^{\infty}\frac{\cos(nx)}{n^2}.
```

Sekarang bukan manipulasi simbolis. Kita telah membuktikan syarat teorema yang mengizinkannya.

Namun kita belum otomatis boleh menurunkan lagi: deret magnitudo suku turunan kedua hanya memiliki batas $1/n$, yang divergen. Kegagalan uji-M itu sendiri tidak membuktikan bahwa turunan kedua tidak ada; ia hanya berarti bukti ini tidak cukup.

### Uji-M bukan syarat perlu

Definisikan $u_n$ pada $[0,1]$ sebagai fungsi segitiga dengan penyangga interval $[1/(n+1),1/n]$, tinggi $1/n$, dan nilai nol pada kedua ujung serta di luar interval itu.

Penyangga bagian yang tidak nol saling lepas. Untuk setiap titik $x$, paling banyak satu suku tidak nol.

Setelah $N$ suku, sisa seluruh deret pada setiap titik paling besar $1/(N+1)$. Jadi deret konvergen seragam.

Tetapi $\sup|u_n|=1/n$. Tidak ada majoran $M_n$ dengan $\sum M_n$ konvergen yang memenuhi syarat uji-M, karena harus $M_n\ge1/n$.

Maka konvergensi seragam tidak mengimplikasikan bahwa deret norma supremum sukunya konvergen.

### Uji Leibniz versi seragam

Ambil $u_n(x)=(-1)^{n+1}b_n(x)$, dengan $b_n(x)\ge0$ dan tidak meningkat terhadap $n$ untuk setiap $x$.

Jika $b_n(x)\to0$ seragam pada $A$, maka untuk setiap $x$ teorema Leibniz berlaku. Galat suku setelah $N$ memenuhi

```math
|S(x)-S_N(x)|\le b_{N+1}(x).
```

Ambil supremum: galat menuju nol seragam.

Contoh $\sum_{n=1}^\infty(-1)^n/(n+x)$ pada $x\ge0$, mempunyai $b_n(x)\le1/n$, dan $b_{n+1}(x)\le b_n(x)$.

Batas galat seragam $1/(N+1)$. Deret konvergen seragam walaupun deret majoran harmonik divergen, dan deret magnitudo divergen untuk setiap $x$ tetap.

### Fungsi kontinu yang tidak terdiferensialkan di mana pun

Uji-M dapat membantu membangun objek yang tidak langsung tampak dari gambar.

Definisikan $d(t)=\operatorname{dist}(t,\mathbb Z)$, jarak ke bilangan bulat terdekat. Fungsi kontinu ini berbentuk segitiga berulang dan bernilai dalam $[0,1/2]$.

Bentuk deret fungsi

```math
F(x)=\sum_{n=0}^{\infty}2^{-n}d(2^nx).
```

Setiap suku dibatasi $2^{-n}/2$. Uji-M menunjukkan konvergensi seragam, sehingga $F$ kontinu pada seluruh real.

Tetapi $F$ tidak terdiferensialkan di titik mana pun. Kita akan membuktikannya dengan interval diadik, yaitu interval antara dua bilangan berpenyebut pangkat dua yang berturutan.

Tetapkan $x\in\mathbb R$. Untuk setiap $m\ge1$, pilih interval $[a_m,b_m]$ dengan $a_m=k/2^m$, $b_m=(k+1)/2^m$ yang memuat $x$. Jika $x$ tepat di batas, boleh memilih interval kanan.

Pada kedua ujung, semua suku dengan $n\ge m$ bernilai nol, karena $2^n a_m$ dan $2^n b_m$ adalah bilangan bulat.

Untuk $n<m$, fungsi segitiga $2^{-n}d(2^nx)$ adalah linear dengan kemiringan $+1$ atau $-1$ pada interior interval tersebut. Alasannya, setiap titik beloknya berada pada kelipatan $1/2^{n+1}$, yang juga berada pada kisi $1/2^m$. Maka tidak ada titik belok di bagian dalam interval diadik ke-$m$.

Akibatnya kemiringan sekan

```math
\frac{F(b_m)-F(a_m)}{b_m-a_m}
```

merupakan jumlah $m$ bilangan masing-masing $+1$ atau $-1$. Ia adalah bilangan bulat dengan paritas sama seperti $m$ (genap jika $m$ genap, ganjil jika $m$ ganjil).

Jika $F$ mempunyai turunan di $x$, kemiringan sekan ini harus mendekati $F'(x)$ ketika interval menyusut.

Untuk melihat alasannya, definisi turunan memungkinkan kita menulis

```math
F(y)=F(x)+F'(x)(y-x)+E(y),
\qquad |E(y)|\le\varepsilon|y-x|
```

untuk $y$ cukup dekat dengan $x$.

Gunakan pada kedua ujung. Karena $a_m\le x\le b_m$, selisih kemiringan sekan dengan $F'(x)$ paling besar

```math
\varepsilon
\frac{|b_m-x|+|x-a_m|}{b_m-a_m}
=\varepsilon.
```

Namun barisan bilangan bulat dengan paritas berganti tidak mungkin konvergen menuju bilangan real berhingga: dua suku berturutan selalu berbeda setidaknya 1.

Kontradiksi. Jadi fungsi kontinu $F$ tidak terdiferensialkan di mana pun.

Ini adalah contoh jenis fungsi Takagi. Ia menunjukkan mengapa sifat grafik yang tampaknya mulus tidak dapat disimpulkan hanya dari limit seragam fungsi kontinu.

Konvergensi seragam melindungi kontinuitas, tetapi tidak otomatis melindungi diferensiabilitas.

## Latihan bertingkat

Untuk setiap soal, sebutkan domain dan jenis konvergensi. Jika konvergensi seragam gagal, cari toleransi tetap serta titik yang boleh bergantung pada indeks. Jika seragam berlaku, tunjukkan batas galat yang tidak bergantung pada titik.

### A. Konvergensi titik demi titik dan seragam (1–13)

1. Tentukan limit $f_n(x)=x/(n+1)$ pada $[0,2]$. Buktikan apakah seragam.
2. Kerjakan soal 1 pada $\mathbb R$.
3. Tentukan limit $(x/2)^n$ pada $[0,2]$ dan pada $[0,1]$; bandingkan konvergensinya.
4. Tentukan limit $e^{-nx}$ pada $[0,1]$. Apakah seragam?
5. Tentukan limit $e^{-nx}$ pada $[1,\infty)$. Apakah seragam?
6. Tentukan limit $x/(1+nx)$ pada $x\ge0$. Berikan batas galat seragam.
7. Tentukan limit $nx/(1+n+x)$ pada $[0,\infty)$ dan pada $[0,2]$.
8. Tentukan limit $\sqrt{x^2+4/n}-|x|$ pada $\mathbb R$.
9. Tentukan limit $n(\sqrt{x+1/n}-\sqrt x)$ pada $[1,\infty)$. Gunakan rasionalisasi untuk memeriksa seragam.
10. Kerjakan soal 9 pada $[0,\infty)$; apakah limit real berhingga ada di setiap titik?
11. Tentukan limit $x^n(1-x^n)$ pada $[0,1]$ dan supremum galatnya.
12. Untuk $f_n(x)=1/(1+nx^2)$, tentukan limit titik demi titik pada $\mathbb R$ dan periksa seragam.
13. Tuliskan negasi konvergensi seragam. Gunakan definisi atau negasinya untuk membuktikan bahwa $\sin(nx)/n$ menuju nol seragam, tetapi $x/(n+x)$ tidak seragam menuju nol pada $x\ge0$.

### B. Kontinuitas dan Dini (14–22)

14. Buktikan bahwa fungsi limit seragam dari fungsi kontinu adalah kontinu. Gunakan tiga suku epsilon.
15. Apakah limit seragam dari fungsi kontinu pada $(0,1)$ harus kontinu di 0? Jelaskan domain dan beri contoh.
16. Berikan bukti $f_n(x)=\sqrt{x^2+1/n}\to|x|$ seragam pada $\mathbb R$; jelaskan mengapa ini tidak menyangkal teorema kontinuitas.
17. Berikan contoh fungsi yang kontinu tidak seragam pada $\mathbb R$ namun merupakan limit seragam suatu barisan fungsi kontinu.
18. Buktikan bahwa limit seragam fungsi-fungsi kontinu seragam juga kontinu seragam.
19. Gunakan Teorema Dini pada $f_n(x)=1/(1+n+x)$ di $[0,2]$.
20. Mengapa Teorema Dini tidak dapat digunakan untuk $f_n(x)=x^n$ pada $[0,1]$?
21. Misalkan $f_n\to f$ seragam pada $[0,2]$, $f$ kontinu, dan $x_n=1+1/n$. Buktikan $f_n(x_n)\to f(1)$.
22. Temukan barisan fungsi kontinu yang menuju fungsi tak terbatas secara titik demi titik pada $[0,1]$, tetapi setiap fungsi anggota terbatas.

### C. Integral limit (23–33)

23. Jika $\|f_n-f\|_\infty\le 2/n$ pada $[2,7]$, batasi galat integral.
24. Hitung $\lim_{n\to\infty}\int_0^2(3x+\cos(nx)/n)dx$ tanpa menghitung integral kosinus secara eksplisit.
25. Untuk $f_n(x)=x^n$ pada $[0,1]$, hitung limit integral dan integral limit. Apakah kesamaan tersebut membuktikan konvergensi seragam?
26. Buat fungsi segitiga tinggi $2n$ dan lebar alas $1/n$ dengan penyangga $[0,1/n]$. Tentukan limit titik demi titik dan nilai integral pada $[0,1]$.
27. Ambil $g_n=1/n^2$ pada $[0,n^2]$ dan nol di luar. Tentukan norma supremum dan integral dari 0 ke tak hingga.
28. Buktikan bahwa limit seragam fungsi Riemann-integrabel tetap Riemann-integrabel dengan kriteria Darboux.
29. Misalkan $f$ terintegralkan dan $|f|\le4$ pada $[0,1]$, $f_n\to f$ seragam, serta $b_n=1-1/n$. Berikan batas galat antara $\int_0^{b_n}f_n$ dan $\int_0^1f$.
30. Misalkan fungsi tangga $s_n\to f$ seragam pada $[a,b]$. Buktikan barisan integralnya merupakan barisan Cauchy bilangan real.
31. Berikan fungsi Riemann-integrabel yang tidak teregulasi pada $[0,1]$, dan jelaskan alasannya.
32. Buat barisan fungsi Riemann-integrabel yang limit titik demi titiknya bukan fungsi Riemann-integrabel.
33. Pada $[0,1]$, buat $s_n$ fungsi tangga yang pada potongan $[k/n,(k+1)/n)$ bernilai $k/n$. Tentukan limit seragam dan limit integral.

### D. Turunan (34–41)

34. Tentukan limit fungsi dan limit turunan $f_n(x)=\sin(nx)/n$ pada $x=0$. Apakah keduanya dapat ditukar?
35. Tentukan limit seragam $f_n(x)=\sqrt{x^2+1/n}$, lalu tunjukkan limitnya tidak terdiferensialkan di nol.
36. Ambil $f_n(x)=n+x^2$. Apakah turunan konvergen seragam pada $[0,1]$? Apakah fungsi konvergen titik demi titik?
37. Ambil $f_n(0)=1+1/n$, $f_n'(x)=2x+\cos(nx)/n$, pada $[0,2]$. Tentukan limit fungsi dan batas galat seragam.
38. Buktikan teorema limit turunan menggunakan satu nilai awal serta integrasi, dengan asumsi limit turunan kontinu.
39. Buktikan bahwa jika $f_n$ terdiferensialkan dan $f_n'$ konvergen seragam, maka satu nilai awal yang Cauchy menjamin $f_n$ Cauchy seragam. Gunakan Teorema Nilai Rata-rata.
40. Misalkan $f$ terdiferensialkan pada seluruh $\mathbb R$. Tunjukkan bahwa $f'$ adalah limit titik demi titik suatu barisan fungsi kontinu, meski $f'$ sendiri mungkin tidak kontinu.
41. Berikan contoh konvergensi seragam fungsi dengan panjang grafik yang tidak konvergen ke panjang grafik limit.

### E. Cauchy seragam dan deret fungsi (42–50)

42. Buktikan kriteria Cauchy seragam untuk barisan fungsi bernilai real.
43. Tentukan apakah $\sum_{n=1}^{\infty}\cos(2nx)/3^n$ konvergen seragam pada $\mathbb R$ dan beri batas sisa.
44. Tentukan apakah $\sum_{n=1}^{\infty}x^n/n^2$ konvergen seragam pada $[-1,1]$. Gunakan uji-M.
45. Tentukan apakah $\sum_{n=1}^{\infty}x^n/n$ konvergen seragam pada $[-1/2,1/2]$. Apakah kesimpulan yang sama langsung berlaku pada $[-1,1]$?
46. Buktikan bahwa $\sum_{n=1}^{\infty}\sin(nx)/n^4$ dapat diturunkan suku demi suku pada setiap interval tertutup berhingga, dan tulis turunannya.
47. Buktikan bahwa $\sum_{n=1}^{\infty}(-1)^{n+1}/(2n+x)$ konvergen seragam pada $[0,\infty)$, meskipun uji-M dengan batas supremum tidak berhasil.
48. Berikan contoh deret fungsi nonnegatif yang konvergen seragam tetapi $\sum\sup |u_n|$ divergen.
49. Jelaskan perbedaan konvergensi seragam suku $u_n\to0$ dan deret $\sum u_n$ konvergen seragam; berikan contoh penyangkal implikasi balik.
50. Untuk $F(x)=\sum_{n=0}^{\infty}3^{-n}d(3^nx)$ dengan $d(t)=\operatorname{dist}(t,\mathbb Z)$, tunjukkan konvergensi seragam dan kontinuitas. Apakah bukti paritas interval diadik langsung membuktikan fungsi ini tidak terdiferensialkan di mana pun?

## Pembahasan latihan

### A. Jenis limit

1. Limitnya nol. Norma supremum $2/(n+1)\to0$, jadi seragam.
2. Untuk setiap $x$ tetap, limitnya nol. Tetapi galat tak terbatas pada $\mathbb R$; pilih $x_n=n+1$ sehingga galat 1. Tidak seragam.
3. Pada $[0,2]$, limit nol jika $x<2$, dan satu di $x=2$. Pilih $x_n=2(1/2)^{1/n}$; galat $1/2$. Tidak seragam. Pada $[0,1]$, galat $\le2^{-n}$ sehingga seragam.
4. Limit satu di nol dan nol di $x>0$. Pilih $x_n=1/n$ yang positif; nilai $e^{-1}$ tetap, bukan nol. Tidak seragam.
5. Limit nol untuk semua titik domain. Karena $e^{-nx}\le e^{-n}$ jika $x\ge1$, konvergen seragam.
6. Untuk $x>0$, $0\le x/(1+nx)\le1/n$, dan di nol nilainya nol. Seragam ke nol pada seluruh domain.
7. Untuk $x$ tetap, limit $x$. Selisihnya $x-nx/(1+n+x)=x(1+x)/(1+n+x)$. Pada $[0,2]$ dibatasi $6/n$, sehingga seragam. Pada domain tak terbatas, pilih $x_n=n$, selisihnya $n(n+1)/(2n+1)$, tidak menuju nol. Tidak seragam.
8. Ketaksamaan akar memberi $0\le\sqrt{x^2+4/n}-|x|\le2/\sqrt n$. Limit nol seragam bahkan di nol.
9. Rasionalisasi menghasilkan $f_n(x)=1/(\sqrt{x+1/n}+\sqrt x)$, limit $1/(2\sqrt x)$ untuk $x\ge1$. Selisih mutlak

```math
\frac{\sqrt{x+1/n}-\sqrt x}
{2\sqrt x(\sqrt{x+1/n}+\sqrt x)}
=\frac{1/n}{2\sqrt x(\sqrt{x+1/n}+\sqrt x)^2}
\le\frac1{8n}.
```

Jadi seragam pada domain tersebut.

10. Pada nol, nilai $n\sqrt{1/n}=\sqrt n$ divergen, sehingga tidak ada limit fungsi bernilai real pada seluruh $[0,\infty)$. Pada $x>0$ tetap terdapat limit $1/(2\sqrt x)$.
11. Limit nol, termasuk di 1. Dengan $y=x^n$, fungsi $y(1-y)$ memiliki maksimum $1/4$ di $y=1/2$. Titik $x=(1/2)^{1/n}$ mencapai galat itu. Tidak seragam.
12. Limit bernilai 1 di nol, nol di tempat lain. Pilih $x_n=1/\sqrt n$, sehingga $f_n(x_n)=1/2$ sedangkan limit di titik itu nol. Tidak seragam.
13. Negasi: ada $\varepsilon_0>0$ sehingga untuk setiap $N$ terdapat $n\ge N,x\in A$ dengan galat paling sedikit $\varepsilon_0$. Untuk $\sin(nx)/n$, pilih $N>1/\varepsilon$; semua galat kurang dari $\varepsilon$, sehingga negasi tidak berlaku. Untuk $x/(n+x)$, pilih $x_n=n$ dan $\varepsilon_0=1/2$. Negasi berlaku.

### B. Kontinuitas dan Dini

14. Pilih $N$ dengan $|f_N-f|<\varepsilon/3$ seragam, lalu pilih $\delta$ dari kontinuitas $f_N$ di titik sasaran. Tambahkan dan kurangi $f_N(x)$ dan $f_N(x_0)$. Tiga suku galat masing-masing kurang dari $\varepsilon/3$, sehingga hasil kurang dari $\varepsilon$.
15. Teorema hanya menjamin kontinuitas di titik domain $(0,1)$. Misalnya $f_n(x)=1/x$ untuk semua $n$; konvergensi seragam karena galat nol, tetapi tidak punya perluasan kontinu bernilai real di nol.
16. Ketaksamaan akar memberi $|\sqrt{x^2+1/n}-|x||\le1/\sqrt n$. Limit $|x|$ kontinu pada semua real, jadi sesuai teorema. Ia tidak terdiferensialkan di nol, yang merupakan sifat berbeda.
17. Ambil $f_n(x)=x^2+1/n$, limit $x^2$, dengan norma galat $1/n$. Fungsi limit tidak kontinu seragam di real: untuk $x=n$, $y=n+1/n$, jarak input $1/n$ menuju nol tetapi selisih nilai $2+1/n^2$ tidak.
18. Pilih $N$ agar $\|f_N-f\|_\infty<\varepsilon/3$. Karena $f_N$ kontinu seragam, satu $\delta$ berlaku untuk setiap pasangan $x,y$ dengan $|x-y|<\delta$. Ketaksamaan tiga suku membatasi $|f(x)-f(y)|<\varepsilon$, membuktikan kontinuitas seragam.
19. Semua fungsi dan limit nol kontinu, domain kompak, dan $f_{n+1}\le f_n$. Dini memberi seragam; pemeriksaan langsung $\|f_n\|_\infty=1/(1+n)\to0$.
20. Barisan $x^n$ menurun terhadap indeks dan setiap anggota kontinu, tetapi limit meloncat di 1. Hipotesis kontinuitas limit gagal.
21. Ketaksamaan $|f_n(x_n)-f(1)|\le\|f_n-f\|_\infty+|f(x_n)-f(1)|$. Kedua suku menuju nol.
22. Contoh lain dari uraian: definisikan $h_n(x)=n^2x$ untuk $0\le x\le1/n$, dan $1/x$ untuk $x\ge1/n$. Kontinu dan terbatas bagi tiap $n$. Limit nol di 0 dan $1/x$ untuk $x>0$, yang tidak terbatas. Tidak seragam.

### C. Integral limit

23. Panjang interval 5, sehingga galat paling besar $10/n$.
24. $f_n$ mendekati $3x$ seragam karena galat paling besar $1/n$. Jadi limit integral $[3x^2/2]_0^2=6$.
25. $\int_0^1 x^n dx=1/(n+1)\to0$. Limit fungsi bernilai 0 kecuali di 1, sehingga integral limit juga nol. Kesamaan integral tidak membuktikan seragam: contoh $x^n$ tidak seragam.
26. Definisikan $g_n(x)=4n^2x$ pada $[0,1/(2n)]$, $g_n(x)=4n-4n^2x$ pada $[1/(2n),1/n]$, dan nol di luar. Tinggi di tengah adalah $2n$. Limit titik demi titik nol. Luas adalah $(1/2)(1/n)(2n)=1$.
27. Norma supremum $1/n^2\to0$ sehingga seragam menuju nol pada seluruh domain. Tetapi integral $n^2/n^2=1$. Ekornya tidak dikendalikan seragam.
28. Pilih $N$ sehingga $\|f-f_N\|_\infty<\varepsilon/[4(b-a)]$. Pilih partisi $P$ dengan $U(f_N,P)-L(f_N,P)<\varepsilon/2$. Osilasi $f$ pada setiap potongan paling besar osilasi $f_N$ ditambah dua kali norma galat, sehingga selisih Darboux kurang dari $\varepsilon$. Jadi $f$ integrabel.
29. Tambahkan dan kurangi $\int_0^{b_n}f$. Galat dibatasi $\|f_n-f\|_\infty+4(1-b_n)=\|f_n-f\|_\infty+4/n$, menuju nol.
30. Karena $s_n\to f$ seragam, $\|s_n-s_m\|_\infty\to0$ saat kedua indeks besar. Selisih integral dibatasi $(b-a)$ kali norma tersebut, jadi Cauchy.
31. $\sin(1/x)$ pada $x>0$ dan nol di 0. Terbatas, kontinu jauh dari nol; potongan kecil dekat nol dapat memberi selisih Darboux sekecil mungkin. Tetapi dua barisan menuju nol menghasilkan nilai 1 dan -1. Tidak ada limit kanan; fungsi teregulasi selalu mempunyai limit satu sisi, sehingga contoh bukan teregulasi.
32. Enumerasikan rasional dalam $[0,1]$ dan ambil $g_n$ bernilai 1 pada finit banyak rasional pertama, nol di lain tempat. Tiap fungsi memiliki integral nol. Limit bernilai satu pada seluruh rasional dan nol pada irasional, sehingga selisih jumlah atas/bawah selalu 1.
33. Definisikan juga $s_n(1)=1$ agar galat di ujung nol. Pada setiap potongan $|s_n(x)-x|\le1/n$. Jadi seragam menuju $f(x)=x$. Integral $s_n$ adalah $\sum_{k=0}^{n-1}(k/n)(1/n)=(n-1)/(2n)\to1/2=\int_0^1x\,dx$.

### D. Limit turunan

34. $f_n\to0$ seragam, tetapi $f_n'(x)=\cos(nx)$ dan $f_n'(0)=1$. Limit turunan di nol adalah 1, sedangkan turunan fungsi limit nol. Pertukaran tidak sah.
35. Norma galat paling besar $1/\sqrt n$. Limit $|x|$ kontinu, tetapi kemiringan kiri di nol -1 dan kanan +1, sehingga tidak terdiferensialkan.
36. $f_n'=2x$, pasti konvergen seragam ke $2x$. Tetapi nilai awal $f_n(0)=n$ divergen; untuk tiap $x$ tetap, fungsi divergen ke tak hingga.
37. Turunan konvergen seragam ke $2x$ dengan galat $\le1/n$. Nilai awal menuju 1. Fungsi limit $1+x^2$. Batas galat seragam $\le|f_n(0)-1|+2\|f_n'-2x\|_\infty\le3/n$.
38. Dari Teorema Dasar Kalkulus, $f_n(x)=f_n(x_0)+\int_{x_0}^x f_n'$. Misal $c=\lim f_n(x_0)$ dan $g=\lim f_n'$. Calon limit $f=c+\int_{x_0}^x g$. Galat $\le|f_n(x_0)-c|+(b-a)\|f_n'-g\|_\infty\to0$. Karena $g$ kontinu, TDK memberi $f'=g$.
39. Terapkan Teorema Nilai Rata-rata pada $f_n-f_m$ antara $x_0$ dan $x$. Hasil $|f_n(x)-f_m(x)|\le |f_n(x_0)-f_m(x_0)|+(b-a)\|f_n'-f_m'\|_\infty$. Kedua galat kecil saat indeks cukup besar, sehingga Cauchy seragam.
40. Definisikan $g_n(x)=n[f(x+1/n)-f(x)]$. Karena $f$ terdiferensialkan, ia kontinu, sehingga setiap $g_n$ kontinu. Definisi turunan memberi $g_n(x)\to f'(x)$ untuk setiap $x$. Konvergensi tidak otomatis seragam.
41. Ambil $h_n(x)=\operatorname{dist}(nx,\mathbb Z)/n$. Tinggi paling besar $1/(2n)$, sehingga limit seragam nol. Grafik terdiri dari ruas berkemiringan $\pm1$, sehingga panjang total $\sqrt2$ pada $[0,1]$, tidak mendekati panjang grafik limit yaitu 1.

### E. Cauchy dan deret fungsi

42. Jika seragam ke $f$, ketaksamaan segitiga memberi selisih $f_n-f_m$ kecil secara seragam. Sebaliknya, Cauchy seragam menjamin setiap barisan nilai $f_n(x)$ Cauchy real dan memiliki limit $f(x)$. Tetapkan $n$ besar lalu ambil $m\to\infty$ dalam ketaksamaan seragam; hasil $|f_n-f|$ kecil dengan ambang $N$ yang sama. Jadi konvergen seragam.
43. Majoran $M_n=3^{-n}$, deret geometri konvergen. Batas sisa $\sum_{n>N}3^{-n}=3^{-N}/2$. Seragam pada seluruh real.
44. Pada $[-1,1]$, $|x^n/n^2|\le1/n^2$ dan deret-p konvergen. Uji-M memberi mutlak di setiap titik dan seragam.
45. Pada $[-1/2,1/2]$, $|x^n/n|\le2^{-n}/n\le2^{-n}$, jadi seragam. Pada $[-1,1]$, di $x=1$ deret harmonik divergen, sehingga tidak bisa seragam.
46. Majoran suku asal $1/n^4$ dan turunannya $1/n^3$ keduanya dapat dijumlahkan. Jumlah parsial di nol adalah nol. Teorema limit turunan berlaku pada tiap interval tertutup berhingga; hasil $F'(x)=\sum_{n=1}^{\infty}\cos(nx)/n^3$.
47. Untuk setiap $x\ge0$, magnitudo $1/(2n+x)$ menurun dan menuju nol. Batas galat Leibniz $\le1/(2(N+1)+x)\le1/(2(N+1))$ bebas dari $x$. Deret seragam. Supremum magnitudo tiap suku adalah $1/(2n)$; majoran terendah ini sendiri divergen.
48. Pakai fungsi segitiga dengan penyangga bagian nonnol saling lepas, misalnya pada $[1/(n+1),1/n]$ dengan tinggi $1/n$. Pada satu titik paling banyak satu suku aktif. Sisa supremum $\le1/(N+1)\to0$, tetapi jumlah supremum sama dengan harmonik dan divergen.
49. $u_n\to0$ seragam hanya mengontrol satu suku, sedangkan konvergensi seragam deret mengontrol semua jumlah ekor. Contoh $u_n(x)=1/(n+1)$ konstan terhadap $x$ dan menuju nol seragam, tetapi deret divergen.
50. Karena $0\le d(t)\le1/2$, suku dibatasi $3^{-n}/2$ yang dapat dijumlahkan. Uji-M memberi seragam, limit kontinu. Bukti paritas interval diadik khusus frekuensi $2^n$ dan kisi titik belok yang kompatibel dengan pangkat dua; tidak langsung berlaku untuk frekuensi tiga. Diperlukan argumen tambahan untuk klaim diferensiabilitas atau ketiadaannya.

## Evaluasi penguasaan

1. Tuliskan definisi titik demi titik, seragam dan negasi seragam. Jelaskan perbedaan urutan pemilihan $N$, $x$ dan $\varepsilon$.
2. Tentukan limit titik demi titik dan konvergensi seragam $f_n(x)=nx/(1+nx^2)$ pada $[1,2]$ dan pada $(0,\infty)$. Hati-hati: fungsi limit bukan nol.
3. Untuk $f_n(x)=\sqrt{x+1/n}-\sqrt x$ pada $[0,\infty)$, buktikan konvergensi seragam dengan batas eksplisit.
4. Buktikan bahwa limit seragam fungsi kontinu seragam pada $\mathbb R$ juga kontinu seragam, lalu jelaskan mengapa kekompakan tidak diperlukan.
5. Buat fungsi kontinu pada $[0,1]$ yang menuju 0 titik demi titik, tetapi integralnya konstan 2. Berikan definisi eksplisit.
6. Jika $f_n\to f$ seragam, semua $f_n$ Riemann-integrabel pada $[a,b]$, buktikan $f$ terintegralkan dan limit integral sama dengan integral limit.
7. Misalkan $f_n(1)=3-1/n$, $f_n'(x)=2x+\sin(nx)/n$ pada $[0,3]$. Tentukan limit fungsi, turunan limit, dan batas galat seragam.
8. Berikan contoh fungsi-fungsi terdiferensialkan yang menuju fungsi terdiferensialkan secara seragam, dengan limit titik demi titik turunan ada di semua titik, tetapi di satu titik tidak sama dengan turunan limit.
9. Untuk $F(x)=\sum_{n=1}^{\infty}x^n/2^n$ pada $[-1,1]$, buktikan konvergensi seragam fungsi dan deret turunan, beri batas sisa fungsi, lalu hitung $F'(x)$.
10. Jelaskan mengapa uji-M merupakan syarat cukup, bukan syarat perlu; berikan contoh deret mutlak di setiap titik dan seragam, tetapi tanpa majoran yang dapat dijumlahkan.

### Pembahasan evaluasi

1. Titik demi titik: $\forall x,\forall\varepsilon>0,\exists N(x,\varepsilon),\forall n\ge N$: galat kurang dari epsilon. Seragam: $\forall\varepsilon>0,\exists N(\varepsilon),\forall x,\forall n\ge N$: galat kurang dari epsilon. Negasi: $\exists\varepsilon_0>0,\forall N,\exists n\ge N,\exists x$: galat paling sedikit $\varepsilon_0$. Pembedanya ialah apakah ambang boleh bergantung pada titik.
2. Untuk $x>0$, tulis $nx/(1+nx^2)=(1/x)\,nx^2/(1+nx^2)\to1/x$. Galat absolut $1/[x(1+nx^2)]$. Pada $[1,2]$, galat $\le1/(n+1)$ sehingga seragam. Pada $(0,\infty)$, pilih $x_n=1/\sqrt n$, galat $\sqrt n/2$, tidak menuju nol; tidak seragam.
3. $0\le\sqrt{x+1/n}-\sqrt x\le1/\sqrt n$ untuk semua $x\ge0$. Batas tidak bergantung pada $x$, sehingga seragam menuju nol.
4. Untuk $\varepsilon>0$, pilih $N$ agar $\|f_N-f\|_\infty<\varepsilon/3$. Kontinuitas seragam $f_N$ menjamin $\delta$ yang sama untuk semua pasangan $x,y$ cukup dekat. Gabungkan tiga selisih $|f(x)-f_N(x)|$, $|f_N(x)-f_N(y)|$, $|f_N(y)-f(y)|$. Tidak digunakan kekompakan karena kontinuitas seragam anggota sudah diasumsikan.
5. Pilih segitiga lebar $1/n$ dan tinggi $4n$. Definisikan $g_n(x)=8n^2x$ pada $[0,1/(2n)]$, $g_n(x)=8n-8n^2x$ pada $[1/(2n),1/n]$, nol di luar. Tinggi tengah $4n$, luas $(1/2)(1/n)(4n)=2$. Setiap titik positif akhirnya di luar penyangga; di nol fungsi nol. Jadi limit nol.
6. Jika $a<b$, pilih $N$ dengan norma galat $<\varepsilon/[4(b-a)]$; pilih partisi dari keterintegralan $f_N$ dengan selisih Darboux $<\varepsilon/2$. Osilasi $f$ tidak melebihi osilasi $f_N$ ditambah dua kali galat. Selisih jumlah Darboux $f$ kurang dari $\varepsilon$, maka integrabel. Kemudian $|\int f_n-\int f|\le(b-a)\|f_n-f\|_\infty\to0$. Kasus $a=b$ langsung nol.
7. $f_n'(x)\to2x$ seragam karena galat $\le1/n$. Dari nilai awal $f(1)=3$, calon limit $f(x)=3+\int_1^x2t\,dt=x^2+2$. Turunannya $2x$. Galat $\le1/n+\max_{x\in[0,3]}|x-1|/n\le3/n$.
8. Contoh berbeda: $f_n(x)=\arctan(nx)/n$. Norma fungsi paling besar $\pi/(2n)$ sehingga menuju nol seragam. Turunan $f_n'(x)=1/(1+n^2x^2)$ menuju nol di setiap $x\ne0$ tetapi selalu 1 di nol. Turunan limit fungsi nol adalah nol di semua titik. Pertukaran gagal di nol.
9. Majoran fungsi $2^{-n}$ dan turunan $n2^{-n}$ keduanya konvergen. Jadi deret fungsi dan turunannya seragam. Sisa fungsi $\le\sum_{n>N}2^{-n}=2^{-N}$. Dari deret geometri $F(x)=(x/2)/(1-x/2)=x/(2-x)$ pada interval ini. Turunan $F'(x)=2/(2-x)^2$, sama dengan deret $\sum_{n=1}^\infty n x^{n-1}/2^n$ menurut teorema limit turunan.
10. Uji-M menggunakan majoran yang tidak bergantung titik dan memiliki jumlah berhingga, sehingga mengendalikan ekor secara seragam. Namun fungsi dengan penyangga nonnol saling lepas dapat memiliki jumlah di setiap titik yang hanya mengandung satu suku, meskipun jumlah puncak semua suku divergen. Ambil segitiga tinggi $1/n$ pada $[1/(n+1),1/n]$. Ekor supremum $\le1/(N+1)$, sehingga seragam dan mutlak di setiap titik, tetapi setiap majoran harus $\ge1/n$, tidak mungkin dapat dijumlahkan.

## Pemeriksaan diri

- Bisakah saya membaca pertukaran urutan kuantor tanpa menganggap keduanya setara?
- Dapatkah saya memilih titik $x_n$ untuk membuktikan kegagalan konvergensi seragam?
- Apakah saya membedakan konvergensi seragam dari kontinuitas seragam?
- Apakah saya dapat membuktikan keterintegralan limit seragam, bukan hanya pertukaran integral?
- Mengapa satu nilai awal diperlukan dalam teorema limit turunan?
- Bisakah saya menggunakan kriteria Cauchy seragam untuk deret yang fungsi limitnya belum diketahui?
- Dapatkah saya membedakan kegagalan uji-M dari bukti divergensi?

## Kredit sumber dan batas cakupan

- **R4, Michael Spivak, *Calculus*, edisi keempat, Bab 24 hlm. 499–510:** limit titik demi titik dan seragam, contoh loncatan dan segitiga, pertukaran integral, teorema kontinuitas epsilon per tiga, kegagalan pertukaran turunan, teorema turunan dengan limit seragam dan uji-M, contoh fungsi kontinu tanpa turunan di mana pun. Pembuktian contoh terakhir di sini memakai interval diadik pada deret jarak ke bilangan bulat sebagai alternatif terhadap konstruksi desimal sumber.
- **R4, Bab 24, latihan 1–2 hlm. 516–517, latihan 8–11 hlm. 519–520, latihan 23–31 hlm. 523–525:** pemeriksaan pada domain terbatas dan tak terbatas, keterbatasan limit, fungsi tidak terintegralkan sebagai limit titik demi titik, keterintegralan limit seragam (menajamkan hipotesis Teorema 1), teorema turunan dengan satu nilai awal (latihan 26(c)), Leibniz seragam, Dini, titik yang bergerak dalam limit seragam, fungsi teregulasi, dan contoh kegagalan konvergensi panjang. Latihan khusus deret pangkat, deret trigonometri melalui Abel/Dirichlet, serta perilaku pada batas radius akan diajarkan di bagian berikutnya.
- **R4, Bab 24 hlm. 505–506, 523:** sumber menggunakan limit turunan kontinu dan turunan anggota yang terintegralkan dalam Teorema 3. Di sini kedua versi (bukti melalui integral dengan kontinuitas limit, dan pembuktian lebih umum melalui Teorema Nilai Rata-rata) dibedakan secara eksplisit. Tidak ada asumsi terintegralkan untuk limit seragam dalam teorema integral: kriterianya dibuktikan. Untuk domain tak terbatas, kontrol seragam saja tidak cukup untuk pertukaran integral tak wajar.

Seluruh contoh, latihan dan evaluasi disusun mandiri. Bagian ini mencakup CII12.01–05.
