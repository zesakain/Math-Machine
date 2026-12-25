# Bab 12.1 B — Konvergensi seragam, pendekatan bertangga dan kurva tak mulus

Limit titik demi titik memberi tahu kita perilaku fungsi pada setiap titik secara terpisah. Limit seragam memberi kontrol untuk seluruh domain sekaligus. Setelah mempelajari kriteria dasarnya, kita akan melihat kapan kontrol ini diperoleh secara otomatis, bagaimana ia membangun konsep integral, dan mengapa ia belum menjamin panjang kurva ataupun turunan.

## 6. Teorema Dini dan peran kekompakan

### Pernyataan teorema

Misalkan $K$ adalah himpunan kompak tak kosong, misalnya interval tertutup terbatas $[a,b]$. Untuk setiap $n$, fungsi $f_n$ kontinu pada $K$.

Andaikan $f_n$ konvergen titik demi titik menuju fungsi kontinu $f$, dan barisan fungsi monoton terhadap indeks: untuk setiap $x\in K$,

```math
f_{n+1}(x)\le f_n(x)\quad\text{untuk semua }n,
```

atau ketaksamaan selalu berlawanan arah untuk seluruh $x$.

Maka $f_n$ konvergen seragam menuju $f$ pada $K$. Ini teorema Dini, dinamai menurut matematikawan Ulisse Dini.

Monoton di sini berarti nilai fungsi pada **titik yang sama** terurut ketika indeks berubah. Bukan berarti setiap grafik harus monoton terhadap $x$.

### Bukti melalui penutup berhingga

Untuk kasus menurun, definisikan $g_n=f_n-f$. Karena limitnya $f$, diperoleh $g_n\ge0$, $g_{n+1}\le g_n$, dan $g_n(x)\to0$ untuk setiap $x$.

Tetapkan toleransi $\varepsilon\gt 0$. Untuk setiap $n$, bentuk himpunan

```math
U_n=\{x\in K:g_n(x)\lt \varepsilon\}.
```

Karena $g_n$ kontinu, $U_n$ relatif terbuka di $K$. Karena $g_n$ menurun, $U_n\subseteq U_{n+1}$. Karena konvergensi titik demi titik, setiap $x\in K$ berada di salah satu $U_n$.

Jadi $U_1,U_2,\ldots$ merupakan penutup terbuka dari $K$.

Kekompakan menjamin terdapat penutup bagian berhingga $U_{n_1},\ldots,U_{n_k}$. Ambil $N=\max(n_1,\ldots,n_k)$. Karena himpunannya bersarang, semua himpunan terpilih berada di dalam $U_N$. Akibatnya $U_N=K$.

Untuk setiap $n\ge N$ dan setiap $x\in K$,

```math
0\le g_n(x)\le g_N(x)\lt \varepsilon.
```

Inilah konvergensi seragam. Kasus meningkat dibuktikan dengan memilih $g_n=f-f_n$.

### Bukti alternatif melalui barisan titik

Untuk interval kompak $[a,b]$, kita dapat memakai teorema Bolzano–Weierstrass.

Andaikan konvergensi tidak seragam. Maka ada $\varepsilon_0\gt 0$, indeks meningkat $n_j$, dan titik $x_j\in[a,b]$ sehingga $g_{n_j}(x_j)\ge\varepsilon_0$.

Ambil subbarisan $x_{j_\ell}\to x_*\in[a,b]$. Untuk setiap indeks tetap $m$, ketika $\ell$ cukup besar, $n_{j_\ell}\ge m$. Monotonitas memberi

```math
g_m(x_{j_\ell})\ge g_{n_{j_\ell}}(x_{j_\ell})\ge\varepsilon_0.
```

Ambil limit $\ell\to\infty$. Kontinuitas $g_m$ menghasilkan $g_m(x_*)\ge\varepsilon_0$ untuk setiap $m$. Ini bertentangan dengan $g_m(x_*)\to0$.

Perhatikan susunan kuantornya: $m$ ditetapkan terlebih dahulu, kemudian limit subbarisan diambil. Kita tidak menyimpulkan kontinuitas seragam dari barisan fungsi tanpa bukti.

### Contoh dan kegagalan hipotesis

Pada $K=[-2,2]$, fungsi

```math
f_n(x)=\frac{x^2+1}{n+x^2+1}
```

kontinu dan menurun ke nol. Dini menjamin konvergensi seragam. Dalam contoh ini kita juga bisa menghitung langsung $\|f_n\|_\infty=5/(n+5)\to0$.

Jika domain tidak kompak, kesimpulan dapat gagal. Pada $(0,1)$, fungsi $f_n(x)=x^n$ menurun ke nol yang kontinu, tetapi supremum galat selalu $1$.

Jika fungsi limit tidak kontinu, kesimpulan juga gagal. Pada $[0,1]$, $x^n$ menuju nol untuk $x\lt 1$ dan menuju satu pada $x=1$. Limit tidak kontinu dan konvergensi tidak seragam.

Jika monotonitas dihilangkan, kesimpulan belum tentu benar. Pada $[0,1]$, definisikan

```math
f_n(x)=\max(1-n|x-1/n|,0).
```

Setiap fungsi kontinu. Di nol nilainya nol, dan pada setiap $x\gt 0$ tetap, nilainya akhirnya nol karena dukungan menyusut ke nol. Namun $f_n(1/n)=1$ untuk semua $n$, sehingga konvergensi ke nol tidak seragam.

### Uji melalui titik yang bergerak

Jika $f_n\to f$ seragam dan $f$ kontinu, maka untuk setiap $x_n\to x$ pada domain,

```math
|f_n(x_n)-f(x)|
\le\|f_n-f\|_\infty+|f(x_n)-f(x)|\to0.
```

Sebaliknya, pada interval kompak, jika $f$ kontinu dan sifat $f_n(x_n)\to f(x)$ berlaku untuk setiap barisan $x_n\to x$, maka konvergensi seragam.

Buktinya: seandainya tidak seragam, pilih indeks meningkat $n_j$ dan titik $y_j$ dengan galat minimal $\varepsilon_0\gt 0$. Kekompakan memberi subbarisan $y_{j_\ell}\to x_*$. Bentuk barisan lengkap $x_n$ yang bernilai $y_{j_\ell}$ pada indeks $n_{j_\ell}$ dan bernilai $x_*$ pada semua indeks lain. Barisan lengkap menuju $x_*$.

Hipotesis memberi $f_{n_{j_\ell}}(y_{j_\ell})\to f(x_*)$, sementara kontinuitas memberi $f(y_{j_\ell})\to f(x_*)$. Jadi galat pada subbarisan menuju nol, kontradiksi.

Jika fungsi limit tidak kontinu, sifat pertama tidak otomatis berlaku. Ambil semua $f_n=f$ dengan $f(0)=0$ dan $f(x)=1$ untuk $x\gt 0$ pada $[0,1]$. Konvergensinya seragam (galat nol), tetapi untuk $x_n=1/n\to0$, $f_n(x_n)=1$ tidak menuju $f(0)=0$.

### Beberapa akibat dan batas konvergensi

Jika setiap $f_n$ terbatas dan konvergen seragam menuju $f$, maka $f$ terbatas. Pilih satu indeks $N$ dengan $\|f_N-f\|_\infty\lt 1$; karena $f_N$ terbatas, $|f(x)|\le|f_N(x)|+1$.

Konvergensi titik demi titik saja tidak menjamin itu. Fungsi kontinu $f_n(x)=x/(x^2+1/n)$ pada $[0,1]$ menuju $1/x$ untuk $x\gt 0$ dan nol pada $x=0$. Fungsi limit tak terbatas.

Jika $f$ terdiferensialkan di seluruh garis real, setiap fungsi beda hingga $g_n(x)=n(f(x+1/n)-f(x))$ kontinu. Limit titik demi titiknya adalah $f'(x)$. Karena ada turunan yang tidak kontinu, ini memberikan cara lain menghasilkan limit titik demi titik dari fungsi kontinu yang tidak kontinu.

Untuk contoh seragam pada domain tak terbatas, deret berselang-seling

```math
\sum_{n=1}^\infty \frac{(-1)^n}{x+n},\qquad x\ge0,
```

memiliki galat setelah $N$ suku paling banyak $1/(x+N+1)\le1/(N+1)$. Jadi konvergen seragam pada $[0,\infty)$ walau domain tidak kompak. Kekompakan adalah syarat cukup dalam Dini, bukan syarat perlu untuk setiap konvergensi seragam.

## 7. Fungsi bertangga, fungsi regulated dan integral

### Fungsi bertangga dan integralnya

Sebuah fungsi bertangga (*step function*) pada interval $[a,b]$ adalah fungsi yang konstan pada setiap interval terbuka dari sebuah partisi berhingga

```math
a=t_0\lt t_1\lt \cdots\lt t_m=b.
```

Katakan nilainya $s_i$ pada $(t_{i-1},t_i)$. Nilai pada titik partisi boleh berbeda dari kedua tetangganya.

Definisikan integral bertangga

```math
I(s)=\sum_{i=1}^m s_i(t_i-t_{i-1}).
```

Definisi ini tidak bergantung pada pilihan partisi. Jika interval konstan dipecah menjadi beberapa interval lebih kecil, jumlah lebar interval baru sama dengan lebar awal, sehingga kontribusinya tidak berubah. Untuk dua partisi yang mewakili fungsi sama, ambil penghalusan gabungan; kedua jumlah sama pada penghalusan tersebut.

Nilai pada sejumlah berhingga titik partisi tidak memengaruhi rumus.

Dengan partisi gabungan, linearitas langsung diperoleh:

```math
I(\alpha s+\beta t)=\alpha I(s)+\beta I(t).
```

Selain itu,

```math
|I(s)-I(t)|\le(b-a)\|s-t\|_\infty.
```

Ketaksamaan ini berasal dari jumlah bobot nonnegatif berupa lebar interval.

### Memperluas definisi melalui limit seragam

Fungsi $f$ disebut *regulated* pada $[a,b]$ jika ada barisan fungsi bertangga $s_n$ yang konvergen seragam ke $f$.

Istilah *regulated* berasal dari gagasan bahwa perilaku kiri dan kanan fungsi dapat dikontrol oleh pendekatan bertangga, bukan bahwa nilainya harus memenuhi aturan monoton tertentu.

Karena $s_n\to f$ seragam, barisan itu Cauchy terhadap norma supremum. Jadi

```math
|I(s_n)-I(s_m)|\le(b-a)\|s_n-s_m\|_\infty\to0.
```

Kelengkapan bilangan real menjamin $\lim I(s_n)$ ada.

Jika ada barisan bertangga lain $t_n\to f$ seragam,

```math
|I(s_n)-I(t_n)|
\le(b-a)(\|s_n-f\|_\infty+\|t_n-f\|_\infty)\to0.
```

Maka limit integral tidak bergantung pilihan pendekatan. Kita dapat mendefinisikan $I(f)=\lim I(s_n)$. Ini membangun integral untuk fungsi regulated dengan hanya menggunakan jumlah berhingga dan kelengkapan real.

Linearitas serta batas $|I(f)-I(g)|\le(b-a)\|f-g\|_\infty$ berlanjut ke fungsi regulated dengan menerapkan identitas pada pendekatan bertangga dan mengambil limit.

Jika $f_n$ regulated dan menuju $f$ seragam, $f$ juga regulated: untuk setiap $n$ pilih fungsi bertangga $s_n$ dengan $\|s_n-f_n\|_\infty\lt 1/n$. Maka $\|s_n-f\|_\infty\to0$.

Ini juga membuktikan pertukaran limit seragam dan integral regulated.

### Mengapa fungsi kontinu regulated?

Fungsi kontinu pada interval kompak seragam kontinu. Untuk setiap $\varepsilon\gt 0$ terdapat $\delta\gt 0$ sehingga perubahan nilai fungsi kurang dari $\varepsilon$ pada titik-titik yang berjarak kurang dari $\delta$.

Pilih partisi mesh kurang dari $\delta$. Pada interval terbuka ke-$i$, definisikan $s(x)=f(\xi_i)$ dengan $\xi_i$ titik di interval itu. Pada titik partisi, definisikan $s(t_i)=f(t_i)$.

Maka $\|s-f\|_\infty\le\varepsilon$. Pilih $\varepsilon=1/n$ untuk mendapatkan barisan pendekatan bertangga.

Fungsi monoton pada interval tertutup juga regulated. Setiap limit satu sisi di interior ada dan berhingga (dari supremum atau infimum).

### Karakterisasi melalui limit satu sisi

Suatu fungsi real pada $[a,b]$ regulated jika dan hanya jika limit satu sisi kiri dan kanan yang relevan ada dan berhingga pada setiap titik, termasuk limit kanan di $a$ dan limit kiri di $b$.

**Arah pertama.** Ambil $f$ regulated dan $c$ titik interior. Untuk toleransi $\varepsilon\gt 0$, pilih fungsi bertangga $s$ dengan $\|s-f\|_\infty\lt \varepsilon/3$. Tepat di sebelah kanan $c$ ada interval pendek tanpa titik partisi lain; $s$ konstan di interval tersebut.

Untuk dua titik $x,y$ dalam interval itu,

```math
|f(x)-f(y)|\le|f(x)-s(x)|+|s(x)-s(y)|+|s(y)-f(y)|\lt 2\varepsilon/3.
```

Kriteria Cauchy satu sisi dan kelengkapan real memberi limit kanan berhingga. Argumentasi kiri identik.

**Arah kedua.** Andaikan semua limit satu sisi yang relevan ada. Untuk $\varepsilon\gt 0$, di sebelah kanan atau kiri setiap titik terdapat interval pendek dengan osilasi nilai kurang dari $\varepsilon$.

Kita akan membangun partisi berhingga, bukan memilih tak hingga banyak interval tanpa jaminan.

Definisikan $E$ sebagai himpunan $y\in[a,b]$ yang memungkinkan partisi berhingga dari $[a,y]$ dengan osilasi $f$ kurang dari $\varepsilon$ pada setiap interval terbuka. Titik $a$ sendiri boleh memakai partisi kosong. Limit kanan di $a$ menjamin $E$ memuat suatu $y\gt a$ jika $a\lt b$.

Ambil $c=\sup E$. Limit kiri di $c$ memberi interval $(c-\delta,c)$ dengan osilasi kecil. Pilih $y\in E$ dengan $c-\delta\lt y\le c$. Bila $y\lt c$, tambahkan satu interval $(y,c)$ ke partisi yang sudah ada. Maka $c\in E$.

Jika $c\lt b$, limit kanan di $c$ memungkinkan menambahkan interval pendek $(c,d)$ dengan $d\gt c$ dan osilasi kecil. Ini bertentangan dengan sifat supremum. Jadi $c=b$.

Pilih nilai fungsi pada satu titik di setiap interval sebagai nilai bertangga, dan nilai titik partisi disalin persis. Galat supremum paling banyak $\varepsilon$. Dengan toleransi menuju nol, $f$ regulated.

Karakterisasi ini tidak membutuhkan kontinuitas atau kesamaan nilai fungsi dengan limit satu sisi. Fungsi dapat memiliki lompatan dan nilai khusus pada titik terisolasi.

### Hubungan dengan integral Riemann

Kita sebelumnya sudah mendefinisikan integral Riemann pada fungsi yang dapat diintegralkan. Integral bertangga di sini cocok dengan integral Riemann: penghalusan untuk mengurung titik-titik partisi dalam interval sempit membuat selisih jumlah atas dan bawah sekecil apa pun. Di luar titik tersebut, interval masing-masing konstan.

Fungsi regulated adalah limit seragam fungsi Riemann-integrabel, sehingga Riemann-integrabel. Kita juga dapat melihatnya melalui Darboux: jika $\|f-s\|_\infty\lt \varepsilon$, maka osilasi $f$ pada interval tidak melampaui osilasi $s$ ditambah $2\varepsilon$, dan selisih jumlah atas-bawah dapat ditekan.

Namun tidak semua fungsi Riemann-integrabel regulated. Ambil $f(0)=0$ dan $f(x)=\sin(1/x)$ pada $0\lt x\le1$. Fungsi ini terbatas. Pada $[\delta,1]$ kontinu, sehingga integrabel. Kontribusi selisih jumlah atas-bawah dari $[0,\delta]$ tidak melebihi $2\delta$, dan dapat dibuat kecil. Jadi fungsi Riemann-integrabel.

Limit kanan di nol tidak ada (pilih dua barisan menuju nol dengan nilai sinus masing-masing $1$ dan $-1$). Berdasarkan karakterisasi tadi, fungsi tidak regulated.

### Dua contoh pertukaran integral yang gagal dan berhasil

Enumerasikan semua bilangan rasional dalam $[0,1]$ sebagai $q_1,q_2,\ldots$. Definisikan $f_n(x)=1$ jika $x$ salah satu dari $q_1,\ldots,q_n$, dan nol jika bukan.

Setiap $f_n$ merupakan fungsi bertangga dengan sejumlah berhingga nilai khusus pada titik partisi, dan integralnya nol. Tetapi limit titik demi titiknya bernilai satu di semua rasional dan nol di semua irasional. Setiap interval mengandung keduanya. Jumlah atas selalu satu dan bawah selalu nol, sehingga limit tidak Riemann-integrabel.

Tidak ada kontradiksi dengan teorema limit seragam: supremum galat tetap satu.

Sekarang misalkan $f_n\to f$ seragam pada $[0,1]$ dan semua fungsi integrabel. Untuk batas integrasi yang bergerak, misalnya $b_n=1-1/n$,

```math
\left|\int_0^{b_n}f_n(x)\,dx-\int_0^1 f(x)\,dx\right|
\le\|f_n-f\|_\infty+(1-b_n)\|f\|_\infty\to0.
```

Kekeliruan yang umum ialah memakai konvergensi titik demi titik pada persamaan ini. Ambil segitiga kontinu $f_n$ dengan dukungan $[0,1/n]$, nilai puncak $2n$ pada $1/(2n)$ dan nol pada kedua ujung. Integral selalu satu, tetapi limit titik demi titik nol. Untuk $n\ge2$, interval $[0,1-1/n]$ sudah memuat seluruh segitiga, sehingga limit integral tetap satu, bukan nol.

### Panjang kurva tidak mengikuti limit seragam

Untuk tiap $n$, pada setiap interval $[k/n,(k+1)/n]$, bentuk grafik segitiga dengan nilai nol pada ujung dan nilai $1/(2n)$ pada titik tengah.

Grafik ini kontinu dan konvergen seragam ke fungsi nol karena tingginya $1/(2n)$. Setiap naik dan turun memiliki perubahan vertikal sama besar dengan perubahan horizontal, yakni $1/(2n)$. Panjang tiap ruas $\sqrt2/(2n)$.

Terdapat $2n$ ruas. Panjang total grafik selalu $\sqrt2$, sementara panjang grafik limit (ruas garis horizontal pada $[0,1]$) adalah $1$.

Bahkan jika seluruh pendekatan terdiri atas kurva kontinu, panjang bukan besaran yang otomatis kontinu terhadap norma supremum.

Contoh geometris lain: dekati seperempat lingkaran berjari-jari $r$ di kuadran pertama dengan lintasan tangga yang berurutan menghubungkan titik-titik partisi lingkaran melalui satu ruas mendatar dan satu ruas tegak. Pada setiap potongan, kedua koordinat monoton. Panjang setiap lintasan tangga totalnya $r+r=2r$, sedangkan panjang busur lingkaran $\pi r/2$.

Kita dapat memparameterisasi tiap langkah secara kontinu pada interval parameter kecil yang sama dengan potongan busur. Semua posisi dalam langkah berada dalam persegi panjang kedua ujung busur. Diameter maksimum persegi panjang tersebut menuju nol ketika mesh parameter menuju nol, sehingga pendekatan seragam.

Untuk kurva kontinu, panjang didefinisikan sebagai supremum panjang poligon inskripsi. Konvergensi seragam memastikan bahwa untuk setiap partisi **tetap**, panjang poligon pendekatan menuju panjang poligon limit. Ini memberi ketaksamaan

```math
L(f)\le\liminf_{n\to\infty}L(f_n).
```

Alasannya, setiap panjang poligon limit tidak lebih dari liminf panjang kurva pendekatan; ambil supremum atas partisi limit. Tetapi tidak memberikan ketaksamaan terbalik. Kedua contoh di atas menunjukkan mengapa pertukaran limit dan supremum panjang dapat gagal.

## 8. Fungsi kontinu yang tidak memiliki turunan di mana pun

Diferensiabilitas mengharuskan limit hasil bagi beda yang terdefinisi berhingga. Apakah fungsi kontinu pada setiap titik mesti memiliki turunan di sekurang-kurangnya satu titik?

Jawabannya tidak. Kita akan membangun contoh dari fungsi Lipschitz sederhana yang berbentuk segitiga, ditambahkan pada semakin banyak skala.

### Fungsi gigi gergaji segitiga

Definisikan

```math
\phi(x)=\min_{k\in\mathbb Z}|x-k|.
```

Jadi $\phi(x)$ adalah jarak dari $x$ ke bilangan bulat terdekat. Fungsi periodik dengan periode satu, kontinu, dan memenuhi $0\le\phi\le1/2$.

Untuk tiap bilangan bulat $k$, $\phi(x)=x-k$ jika $k\le x\le k+1/2$, dan $\phi(x)=k+1-x$ jika $k+1/2\le x\le k+1$. Pada kedua potongan, kemiringan berurutan $+1$ dan $-1$.

### Superposisi berbagai skala

Definisikan fungsi Takagi

```math
F(x)=\sum_{j=0}^\infty 2^{-j}\phi(2^j x).
```

Nama ini merujuk pada matematikawan Teiji Takagi. Ini konstruksi alternatif terhadap contoh segitiga basis desimal yang juga digunakan dalam sumber R4.

Setiap suku kontinu. Batas mutlaknya $2^{-j}/2$. Karena $\sum_{j=0}^\infty 2^{-j}/2=1$, uji M Weierstrass memberi konvergensi seragam pada seluruh $\mathbb R$.

Maka $F$ kontinu di seluruh garis real. Selain itu $0\le F(x)\le1$, $F(x+1)=F(x)$ dan $F(k)=0$ pada setiap bilangan bulat.

### Lereng poligon pada interval dyadik

Interval dyadik tingkat $n$ berbentuk

```math
I_{n,k}=[k/2^n,(k+1)/2^n].
```

Untuk $j\lt n$, titik sudut fungsi $2^{-j}\phi(2^j x)$ adalah kelipatan $2^{-j-1}$, yang juga merupakan titik kisi dyadik tingkat $n$.

Karena itu, pada interior setiap interval dyadik tingkat $n$, setiap suku dengan $j\lt n$ linear dan mempunyai kemiringan tepat $+1$ atau $-1$. Faktor $2^{-j}$ di depan dan faktor $2^j$ pada argumen saling membatalkan dalam kemiringan.

Untuk $j\ge n$, kedua ujung interval adalah kelipatan $2^{-j}$, sehingga $2^j x$ bilangan bulat pada ujung. Suku tersebut bernilai nol pada kedua ujung.

Artinya, selisih nilai fungsi penuh $F$ di kedua ujung interval hanya berasal dari $n$ suku pertama. Lereng sekannya adalah

```math
D_{n,k}= \frac{F((k+1)/2^n)-F(k/2^n)}{2^{-n}}
=\sum_{j=0}^{n-1}\sigma_{j,n,k},\qquad \sigma_{j,n,k}\in\{-1,1\}.
```

Lereng ini bilangan bulat, dan paritasnya sama dengan $n$: genap bila $n$ genap, ganjil bila $n$ ganjil.

### Bukti tidak ada turunan berhingga

Tetapkan sebarang titik real $x$. Untuk setiap $n$, pilih interval dyadik tingkat $n$ yang memuat $x$. Jika $x$ tepat pada sebuah ujung, pilih interval di sebelah kanan. Tuliskan ujung-ujungnya sebagai $\ell_n,r_n$.

Keduanya menuju $x$ dan $\ell_n\le x\le r_n$.

Andaikan $F$ mempunyai turunan berhingga $L$ di $x$. Dari definisi turunan, untuk setiap $\varepsilon\gt 0$ dan $y$ cukup dekat $x$, kita memiliki

```math
|F(y)-F(x)-L(y-x)|\le \varepsilon|y-x|.
```

Bila $y=x$, ketaksamaan ini juga benar karena kedua sisi nol.

Pakai pada $y=r_n$ dan $y=\ell_n$. Kurangkan kedua ekspansi. Karena $x$ berada di antara ujung,

```math
\begin{aligned}
|F(r_n)-F(\ell_n)-L(r_n-\ell_n)|
&\le\varepsilon(|r_n-x|+|\ell_n-x|)\\
&=\varepsilon(r_n-\ell_n).
\end{aligned}
```

Setelah dibagi lebar positif, kita memperoleh $|D_{n,k_n}-L|\le\varepsilon$. Jadi lereng sekan pada interval dyadik harus menuju $L$.

Namun lereng tersebut bilangan bulat dengan paritas bergantian antara genap dan ganjil. Barisan demikian tidak mungkin mempunyai limit berhingga: bila barisan bilangan bulat konvergen, pada akhirnya seluruh suku mesti sama, karena dua bilangan bulat berbeda terpisah minimal satu. Paritas bergantian menolak kemungkinan itu.

Kontradiksi. Karena $x$ sebarang, $F$ kontinu di seluruh real tetapi tidak memiliki turunan biasa berhingga di titik mana pun.

Bukti ini tidak menyatakan bahwa hasil bagi beda pada setiap barisan harus tumbuh menuju tak hingga; yang dibuktikan adalah tidak adanya satu limit berhingga yang konsisten. Ia juga tidak menyatakan bahwa semua fungsi kontinu tidak terdiferensialkan. Fungsi polinomial, misalnya, kontinu dan terdiferensialkan di seluruh real.

### Makna bagi kalkulus

Bentuk grafik halus yang biasa kita gambar adalah situasi dengan hipotesis regularitas. Limit seragam mempertahankan kontinuitas, tetapi dapat menghasilkan fungsi yang jauh lebih kasar daripada pendekatannya. Pada contoh Takagi, setiap jumlah parsial adalah poligon kontinu yang dapat didiferensiasikan kecuali titik sudut berhingga per periode, sementara limitnya tidak memiliki turunan berhingga di mana pun.

Dari sudut epistemologi, yaitu kajian dasar pengetahuan dan cara pembuktian, hal ini menunjukkan mengapa tidak cukup menggunakan intuisi visual untuk menyimpulkan bahwa kurva kontinu punya tangen. Definisi turunan menuntut limit hasil bagi beda; pembuktian lewat interval dyadik memeriksa tuntutan itu secara langsung.

## Latihan bertahap

Tuliskan domain yang tepat pada setiap klaim konvergensi seragam. Ketika membuktikan limit satu sisi atau integral regulated, gunakan kontrol seragam, bukan nilai titik demi titik saja.


1. Tentukan limit titik demi titik $f_n(x)=x^n$ pada $[0,1/2]$ dan buktikan seragam.
2. Apakah Dini berlaku pada $f_n(x)=x^n$ dengan domain $[0,1/2]$? Sebutkan semua syarat.
3. Tentukan limit $f_n(x)=1/(n+x)$ pada $[0,2]$ dan gunakan Dini.
4. Tentukan supremum galat pada soal 3.
5. Untuk $f_n(x)=n/(n+x^2)$ pada $[-3,3]$, tentukan monotonitas indeks dan limit seragam.
6. Tentukan supremum galat pada soal 5.
7. Tunjukkan $f_n(x)=x^n$ pada $(0,1)$ tidak memenuhi satu hipotesis Dini dan tidak konvergen seragam.
8. Tunjukkan $f_n(x)=x^n$ pada $[0,1]$ mempunyai limit titik demi titik tidak kontinu.
9. Berikan contoh fungsi kontinu pada interval kompak yang konvergen titik demi titik menuju nol tetapi tidak seragam, dengan puncak bergerak.
10. Dalam pembuktian Dini, jelaskan mengapa $U_n\subseteq U_{n+1}$.
11. Jelaskan mengapa penutup berhingga pada bukti Dini dapat diganti satu himpunan $U_N$.
12. Dalam pembuktian Dini melalui subbarisan, mengapa indeks $m$ harus ditetapkan sebelum mengambil limit?
13. Jika $f_n$ seragam menuju fungsi kontinu $f$ dan $x_n\to x$, buktikan $f_n(x_n)\to f(x)$.
14. Tunjukkan untuk $f_n(x)=x^n$ pada $[0,1]$ bahwa $x_n=1-1/n^2$ menghasilkan limit $f_n(x_n)$ berbeda dari nilai limit titik demi titik pada $x_n$ dalam limit.
15. Berikan contoh limit seragam fungsi tidak kontinu yang gagal dalam uji titik bergerak.
16. Buktikan limit seragam fungsi terbatas adalah terbatas.
17. Untuk $f_n(x)=x/(x^2+1/n)$ pada $[0,1]$, hitung limit titik demi titik dan tentukan apakah terbatas.
18. Buktikan konvergensi seragam $\sum_{n=1}^\infty(-1)^n/(x+2n)$ pada $x\ge0$.
19. Hitung integral bertangga pada $[0,3]$ dengan nilai $2$ pada $(0,1)$, $-1$ pada $(1,2)$, dan $4$ pada $(2,3)$.
20. Ganti nilai fungsi soal 19 pada titik $1,2$ menjadi $100$. Apakah integral berubah?
21. Pecah interval $(2,3)$ pada soal 19 di titik $5/2$. Hitung ulang integral.
22. Dua fungsi bertangga pada $[0,4]$ mempunyai norma selisih supremum paling banyak $0.01$. Tentukan batas selisih integral.
23. Buktikan linearitas integral bertangga melalui partisi gabungan.
24. Berikan pendekatan bertangga untuk $f(x)=x$ pada $[0,1]$ dengan galat paling banyak $1/n$.
25. Hitung integral pendekatan pada soal 24 dengan memilih nilai ujung kiri tiap interval terbuka.
26. Ambil limit integral pada soal 25.
27. Jelaskan mengapa setiap fungsi kontinu pada interval kompak regulated.
28. Buktikan bahwa limit seragam fungsi regulated juga regulated.
29. Apakah fungsi dengan lompatan tunggal pada titik $1/2$ dan nilai khusus $7$ tepat di titik lompatan regulated? Jelaskan.
30. Tentukan limit satu sisi fungsi $f(x)=\lfloor3x\rfloor$ pada $x=1/3$ untuk $[0,1]$. Apakah fungsi regulated?
31. Jelaskan mengapa nilai aktual fungsi regulated pada suatu titik tidak perlu sama dengan limit satu sisinya.
32. Apakah $f(x)=\cos(1/x)$ pada $0\lt x\le1$ dan $f(0)=0$ regulated?
33. Buktikan fungsi soal 32 Riemann-integrabel.
34. Berikan pendekatan bertangga terhadap fungsi yang bernilai $1$ pada $[0,1/2)$ dan $3$ pada $(1/2,1]$ (nilai di tengah nol).
35. Jika $\|s_n-s_m\|_\infty\lt \varepsilon$ pada $[a,b]$, buktikan selisih integral bertangga kurang dari atau sama dengan $(b-a)\varepsilon$.
36. Jelaskan mengapa definisi limit integral regulated bebas dari pilihan barisan bertangga.
37. Untuk fungsi indikator dari $n$ titik rasional pertama di $[0,1]$, tentukan integral dan limit titik demi titik.
38. Mengapa limit pada soal 37 tidak Riemann-integrabel?
39. Buktikan jika $f_n\to f$ seragam pada $[0,1]$, maka $\int_0^{1-1/n}f_n\to\int_0^1 f$ dengan hipotesis integrabilitas yang diperlukan.
40. Buat contoh segitiga kontinu yang mempunyai integral konstan $2$ tetapi limit titik demi titik nol di $[0,1]$.
41. Pada $[0,1]$, setiap segitiga dari $n$ potongan mempunyai tinggi $1/n$ dan lebar dasar $1/n$. Hitung norma supremum dari grafik dan panjang totalnya.
42. Apakah panjang grafik pada soal 41 menuju panjang grafik limit? Jelaskan.
43. Hitung panjang lintasan tangga monoton yang menghubungkan $(r,0)$ ke $(0,r)$ melalui ruas mendatar dan tegak. Bandingkan panjang seperempat lingkaran.
44. Buktikan untuk partisi tetap, panjang poligon limit dari kurva konvergen seragam sama dengan limit panjang poligon pendekatan.
45. Untuk $\phi(x)=\min_{k\in\mathbb Z}|x-k|$, hitung $\phi(3/8),\phi(7/4),\phi(-1/3)$.
46. Buktikan $\phi$ memiliki periode satu dan nilai antara nol dan $1/2$.
47. Hitung jumlah batas mutlak suku Takagi mulai indeks $j=n$.
48. Hitung $F(1/2)$, $F(1/4)$, dan $F(3/4)$.
49. Hitung lereng sekan fungsi Takagi pada interval $[0,1/4]$ dan $[1/4,1/2]$.
50. Jelaskan mengapa semua suku Takagi dengan $j\ge n$ bernilai nol pada ujung interval dyadik tingkat $n$.
51. Buktikan lereng sekan interval dyadik tingkat $n$ memiliki paritas sama dengan $n$.
52. Mengapa barisan bilangan bulat dengan paritas bergantian tidak memiliki limit real berhingga?
53. Jika turunan $F'(x)$ ada dan $\ell_n\le x\le r_n$ menuju $x$, jelaskan mengapa lereng sekan harus menuju $F'(x)$.
54. Buktikan bahwa $F$ periodik dan kontinu, tetapi jelaskan mengapa kontinuitas saja bukan bukti adanya turunan.
55. Apakah bukti Takagi menunjukkan bahwa hasil bagi beda selalu divergen menuju tak hingga? Jelaskan secara tepat.

## Pembahasan latihan

1. Limit nol; supremum galat $(1/2)^n\to0$.
2. Ya. Domain kompak, fungsi kontinu pada domain, barisan menurun karena $0\le x\le1/2$, limit nol kontinu.
3. Fungsi kontinu pada interval kompak, menurun terhadap $n$, limit nol kontinu. Dini memberi konvergensi seragam.
4. Nilai maksimal di $x=0$, yaitu $1/n$.
5. Untuk setiap $x$, tulis $n/(n+x^2)=1-x^2/(n+x^2)$, yang meningkat terhadap $n$ menuju satu. Fungsi dan limit kontinu pada interval kompak. Jadi seragam.
6. Galat $x^2/(n+x^2)$ mencapai maksimum pada $|x|=3$, sehingga $9/(n+9)\to0$.
7. Domain terbuka tidak kompak. Limit nol kontinu tetapi supremum $x^n$ pada domain tetap satu.
8. Limit nol untuk $x\lt 1$, satu pada $x=1$, sehingga diskontinu di ujung.
9. Ambil $f_n(x)=\max(1-n|x-1/n|,0)$. Pada setiap titik tetap akhirnya nol, tetapi puncak satu.
10. Jika $x\in U_n$, maka $g_n(x)\lt \varepsilon$; monotonitas memberi $g_{n+1}(x)\le g_n(x)\lt \varepsilon$.
11. Pilih indeks terbesar $N$ di antara indeks penutup berhingga; karena himpunan bersarang, semua anggota penutup termuat di $U_N$.
12. Kontinuitas yang tersedia adalah untuk setiap fungsi tetap $g_m$. Setelah $m$ ditetapkan, kita dapat mengambil limit $g_m(x_{j_\ell})\to g_m(x_*)$. Tidak sah mengganti $m$ dengan indeks yang bergerak tanpa alasan.
13. Galat dibatasi oleh $\|f_n-f\|_\infty+|f(x_n)-f(x)|$. Kedua suku menuju nol.
14. Untuk $n\ge2$, $x_n\lt 1$ dan $f(x_n)=0$. Ketaksamaan Bernoulli memberi $(1-1/n^2)^n\ge1-1/n$, sehingga $f_n(x_n)\to1$, tetapi $f(x_n)=0$. Ini menunjukkan galat bergerak tidak menuju nol. Nilai limit fungsi pada $x=1$ sendiri memang satu.
15. Semua $f_n=f$ dengan $f(0)=0,f(x)=1$ untuk $x\gt 0$. Konvergensi seragam, tetapi $f_n(1/n)=1\not\to f(0)$.
16. Ada satu $N$ dengan $\|f-f_N\|_\infty\lt 1$. Jika $|f_N|\le M$, maka $|f|\le M+1$.
17. Limit nol di $x=0$ dan $1/x$ di $x\gt 0$. Tak terbatas pada interval, sehingga konvergensi tidak seragam.
18. Untuk setiap $x\ge0$, bobot positif $1/(x+2n)$ menurun ke nol. Batas galat berselang-seling setelah $N$ suku tidak melebihi $1/(x+2N+2)\le1/(2N+2)$, independen dari $x$.
19. $2(1)-1(1)+4(1)=5$.
20. Tidak. Nilai pada titik partisi tidak masuk jumlah integral.
21. Kontribusi baru interval akhir $4(1/2)+4(1/2)=4$, total tetap $5$.
22. Paling banyak $4(0.01)=0.04$.
23. Ambil gabungan kedua partisi sehingga kedua fungsi konstan pada tiap interval terbuka. Jumlah untuk kombinasi linear menjadi kombinasi linear dari jumlah masing-masing.
24. Bagi interval menjadi $n$ bagian panjang $1/n$. Pilih $s_n(x)=k/n$ pada $(k/n,(k+1)/n)$, dan $s_n(k/n)=k/n$ pada titik partisi. Galat tidak melebihi $1/n$.
25. $I(s_n)=\sum_{k=0}^{n-1}(k/n)(1/n)=(n-1)/(2n)$.
26. Limit $1/2$, sehingga integral regulated fungsi $x$ pada $[0,1]$ adalah $1/2$.
27. Kontinuitas seragam pada domain kompak memberi mesh yang membuat osilasi fungsi pada setiap bagian kecil kurang dari toleransi. Pilih nilai representatif di interval dan salin nilai di titik partisi. Galat supremum dapat dibuat sekecil apa pun.
28. Pilih $s_n$ bertangga dengan $\|s_n-f_n\|_\infty\lt 1/n$. Maka $\|s_n-f\|_\infty\le1/n+\|f_n-f\|_\infty\to0$.
29. Ya. Fungsi itu sendiri bertangga: konstan pada kedua sisi titik lompatan, dengan nilai titik partisi bebas.
30. Limit kiri $0$, limit kanan $1$. Fungsi bertangga pada partisi $0,1/3,2/3,1$, sehingga regulated.
31. Karakterisasi hanya menuntut limit kiri dan kanan berhingga. Nilai pada titik dapat berbeda keduanya; misalnya fungsi nol kecuali nilai 7 pada titik interior merupakan fungsi bertangga.
32. Tidak. Limit kanan di nol gagal: pilih $x_k=1/(2\pi k)$ dan $y_k=1/((2k+1)\pi)$ yang memberi nilai 1 dan -1.
33. Fungsi terbatas oleh satu. Pada $[\delta,1]$ kontinu; pada $[0,\delta]$ selisih jumlah atas-bawah maksimal $2\delta$. Pilih $\delta$ kecil dan partisi halus bagian tersisa.
34. Fungsi tersebut sendiri merupakan pendekatan bertangga yang persis sama, dengan partisi $0,1/2,1$ dan nilai titik tengah nol.
35. Pada partisi gabungan, setiap selisih nilai konstan tidak melebihi $\varepsilon$. Jumlah besar selisih dikali lebar interval tidak lebih dari $\varepsilon\sum\Delta x=(b-a)\varepsilon$.
36. Bila $s_n,t_n\to f$ seragam, norma selisih keduanya menuju nol. Ketaksamaan integral membuat kedua limit sama.
37. Setiap indikator hanya berbeda dari nol pada sejumlah berhingga titik, sehingga integral nol. Limit bernilai satu pada rasional dan nol pada irasional.
38. Pada setiap interval terbuka positif panjang, terdapat rasional dan irasional. Maka supremum satu dan infimum nol, jumlah atas satu dan bawah nol pada setiap partisi.
39. Karena fungsi limit terintegralkan (misalnya dari teorema limit seragam fungsi Riemann-integrabel), dan terbatas, selisih dibatasi $\|f_n-f\|_\infty+\|f\|_\infty/n\to0$.
40. Pilih segitiga dengan dasar $[0,1/n]$, puncak $4n$ pada $1/(2n)$, dan nol di luar. Luasnya $(1/2)(1/n)(4n)=2$. Pada nol nilainya nol, untuk $x\gt 0$ tetap akhirnya nol.
41. Norma supremum $1/n$. Panjang setiap setengah segitiga $\sqrt{(1/(2n))^2+(1/n)^2}=\sqrt5/(2n)$. Terdapat $2n$ ruas; panjang total $\sqrt5$.
42. Grafik limit garis horizontal dengan panjang satu. Panjang pendekatan tetap $\sqrt5$ sehingga tidak menuju satu.
43. Total perubahan horizontal $r$, vertikal $r$, panjang tangga $2r$. Seperempat lingkaran memiliki panjang $\pi r/2$, lebih pendek.
44. Pada partisi tetap, setiap titik posisi pendekatan menuju titik posisi limit. Kontinuitas norma membuat setiap panjang ruas menuju panjang ruas limit. Karena jumlah ruas berhingga, jumlah panjang juga menuju jumlah limit.
45. $3/8,1/4,1/3$.
46. Menggeser argumen dengan satu setara menggeser semua bilangan bulat kandidat dengan satu, sehingga jarak minimum sama. Di antara dua bilangan bulat berurutan, jarak ke yang lebih dekat tidak lebih dari setengah.
47. $\sum_{j=n}^\infty2^{-j}/2=2^{-n}$.
48. Pada $1/2$, suku $j=0$ bernilai $1/2$, sisanya nol. Pada $1/4$, suku pertama $1/4$ dan kedua $(1/2)(1/2)=1/4$, sisanya nol. Simetri memberi nilai $1/2$ juga pada $3/4$.
49. $F(0)=0,F(1/4)=1/2,F(1/2)=1/2$. Lereng pertama $2$, kedua $0$.
50. Ujung berbentuk $k/2^n$; dikali $2^j$ untuk $j\ge n$ menjadi bilangan bulat. Fungsi jarak $\phi$ bernilai nol.
51. Pada interval tingkat $n$, hanya $n$ suku awal berkontribusi pada beda ujung; masing-masing memberi kemiringan $+1$ atau $-1$. Jumlah $n$ bilangan ganjil memiliki paritas yang sama dengan $n$.
52. Jika barisan bilangan bulat mempunyai limit real berhingga, untuk semua indeks cukup besar ia berada dalam interval panjang kurang dari satu di sekitar limit. Hanya satu bilangan bulat dapat termuat, sehingga barisan akhirnya konstan. Paritas bergantian menolak hal itu.
53. Dari definisi turunan, galat ekspansi linear pada masing-masing ujung dibatasi $\varepsilon$ dikali jaraknya ke $x$. Jumlah kedua jarak ialah $r_n-\ell_n$. Kurangkan ekspansi dan bagi lebar; galat lereng maksimal $\varepsilon$.
54. Karena setiap suku Takagi kontinu dan besarnya dibatasi oleh deret geometri yang jumlahnya hingga, limit seragam dan kontinu. Periode satu diwarisi semua suku. Namun tangen memerlukan limit hasil bagi beda, dan lereng kisi dyadik berganti paritas sehingga limit berhingga tidak mungkin ada.
55. Tidak. Buktinya hanya menyingkirkan keberadaan satu limit berhingga dari hasil bagi beda pada setiap titik. Lereng dapat memiliki subbarisan terbatas atau membesar; kita tidak membutuhkan klasifikasi semua perilaku tersebut.

## Evaluasi mandiri

Setiap soal bernilai empat poin. Nyatakan secara eksplisit syarat yang memberikan kontrol seragam.

1. Gunakan teorema Dini untuk membuktikan bahwa $f_n(x)=n/(n+1+x)$ konvergen seragam pada $[0,4]$, dan hitung batas supremum galat.
2. Buktikan teorema Dini untuk barisan menurun melalui metode penutup terbuka berhingga.
3. Beri dua contoh kegagalan Dini: satu karena domain bukan kompak, satu karena limit tidak kontinu.
4. Buktikan bahwa jika $f$ kontinu pada $[a,b]$ dan $f_n(x_n)\to f(x)$ untuk semua $x_n\to x$, maka $f_n\to f$ seragam.
5. Definisikan integral fungsi bertangga dan buktikan bebas dari pilihan partisi. Lanjutkan definisi ke suatu fungsi regulated dan buktikan limit integral bebas dari pendekatan.
6. Buktikan fungsi regulated mempunyai limit kiri dan kanan yang berhingga pada titik interior.
7. Berikan contoh Riemann-integrabel yang tidak regulated, lengkap dengan alasan kedua sifat tersebut.
8. Bangun barisan grafik segitiga kontinu dengan limit seragam nol tetapi panjang grafik tetap berbeda dari satu.
9. Definisikan fungsi Takagi, buktikan konvergensi seragam, dan jelaskan mengapa beda nilai di ujung kisi dyadik tingkat $n$ hanya berasal dari $n$ suku awal.
10. Buktikan ketakmungkinan turunan berhingga Takagi di setiap titik melalui paritas lereng sekan.

## Pembahasan evaluasi

**1.** Untuk setiap $x$, $f_n(x)=1-(1+x)/(n+1+x)$ meningkat menuju satu. Setiap fungsi dan limit kontinu pada interval kompak. Dini berlaku.

Galat $(1+x)/(n+1+x)$ meningkat terhadap $x$ pada interval tersebut, sehingga

```math
\|f_n-1\|_\infty=\frac5{n+5}\to0.
```

**2.** Letakkan $g_n=f_n-f$ dan $U_n=\{x:g_n(x)\lt \varepsilon\}$. Kontinuitas memberi keterbukaan relatif; monotonitas memberi himpunan bersarang. Konvergensi titik demi titik membuat seluruh $K$ tertutup oleh gabungan $U_n$. Kekompakan memberi subpenutup berhingga. Ambil indeks maksimum $N$ dari penutup itu, sehingga $U_N=K$. Untuk $n\ge N$, $0\le g_n(x)\le g_N(x)\lt \varepsilon$ berlaku pada seluruh $K$. Ini definisi limit seragam.

**3.** Pada $(0,1)$, $x^n$ menurun menuju nol kontinu, tetapi supremum galat satu; domain tidak kompak. Pada $[0,1]$, $x^n$ menurun menuju fungsi yang nol di $x\lt 1$ dan satu di $x=1$. Limit diskontinu, maka tidak seragam.

**4.** Andaikan tidak seragam. Ada $\varepsilon_0\gt 0$, indeks meningkat $n_j$, dan $y_j\in[a,b]$ dengan $|f_{n_j}(y_j)-f(y_j)|\ge\varepsilon_0$. Pilih subbarisan $y_{j_\ell}\to x_*$ menggunakan kekompakan. Bentuk barisan lengkap $x_n$ dengan $x_{n_{j_\ell}}=y_{j_\ell}$ dan semua entri lain $x_*$. Maka $x_n\to x_*$. Hipotesis memberi $f_{n_{j_\ell}}(y_{j_\ell})\to f(x_*)$ dan kontinuitas memberi $f(y_{j_\ell})\to f(x_*)$. Galat menuju nol, kontradiksi.

**5.** Pada partisi dengan nilai konstan $s_i$ di tiap interval terbuka, definisikan $I(s)=\sum_i s_i(t_i-t_{i-1})$. Pemecahan interval konstan tidak mengubah jumlah. Gabungkan dua partisi untuk melihat independensi partisi.

Jika $s_n\to f$ seragam dan $s_n$ bertangga, maka

```math
|I(s_n)-I(s_m)|\le(b-a)\|s_n-s_m\|_\infty\to0.
```

Jadi integral membentuk barisan Cauchy real. Definisikan $I(f)$ sebagai limitnya. Untuk pendekatan lain $t_n\to f$, norma selisih $\|s_n-t_n\|_\infty\to0$ dan ketaksamaan integral yang sama memastikan kedua limit berimpit.

**6.** Pilih fungsi bertangga $s$ dengan norma galat kurang dari $\varepsilon/3$. Pada interval cukup kecil di kiri atau kanan titik interior, $s$ konstan karena partisinya berhingga. Maka untuk dua titik $x,y$ dalam interval satu sisi tersebut, $|f(x)-f(y)|\le|f(x)-s(x)|+|s(y)-f(y)|\lt 2\varepsilon/3$. Kriteria Cauchy satu sisi memberi limit sisi terkait berhingga. Lakukan pada kedua sisi.

**7.** Ambil $f(0)=0$ dan $f(x)=\sin(1/x)$ pada $0\lt x\le1$. Pada $[\delta,1]$ kontinu dan integrabel; di $[0,\delta]$ selisih jumlah atas-bawah maksimal $2\delta$. Maka Riemann-integrabel. Akan tetapi, nilai di $x=1/(\pi/2+2\pi k)$ selalu 1, dan di $x=1/(3\pi/2+2\pi k)$ selalu -1. Kedua barisan menuju nol, sehingga limit kanan tidak ada. Fungsi tidak regulated.

**8.** Bagi $[0,1]$ menjadi $n$ bagian panjang $1/n$. Setiap grafik berbentuk segitiga dengan tinggi $1/(2n)$ di tengah dan nol pada ujung. Norma supremum $1/(2n)\to0$. Tiap ruas panjang $\sqrt2/(2n)$, dan terdapat $2n$ ruas. Seluruh panjang tetap $\sqrt2$, bukan panjang grafik limit yaitu satu.

**9.** Definisikan $F=\sum_{j=0}^\infty2^{-j}\phi(2^j x)$, $\phi$ jarak ke bilangan bulat terdekat. Setiap suku kontinu dan nilai mutlaknya $\le2^{-j-1}$. Jumlah batas berhingga, sehingga uji M memberi limit seragam dan kontinu.

Pada ujung kisi $k/2^n$, untuk $j\ge n$ didapat $2^j(k/2^n)\in\mathbb Z$. Maka $\phi=0$. Selisih nilai ujung hanya berasal dari indeks $0$ sampai $n-1$.

**10.** Pada interval dyadik tingkat $n$, setiap suku awal $j\lt n$ linear dengan kemiringan $\pm1$, karena titik sudutnya berada pada kisi tingkat $n$ atau tingkat yang lebih kasar. Suku akhir bernilai nol di ujung. Maka lereng sekan $D_n$ adalah jumlah $n$ bilangan $\pm1$ dan memiliki paritas bergantian.

Pilih interval dyadik $[\ell_n,r_n]$ yang memuat titik $x$. Andaikan turunan berhingga $L$ ada. Ekspansi linear pada kedua ujung memberi

```math
|F(r_n)-F(\ell_n)-L(r_n-\ell_n)|
\le\varepsilon(r_n-\ell_n)
```

untuk semua $n$ cukup besar, karena $x$ berada di antara kedua ujung. Jadi $D_n\to L$. Ini mustahil: barisan bilangan bulat konvergen berhingga harus akhirnya konstan, tetapi paritas $D_n$ bergantian. Karena $x$ sebarang, turunan berhingga tidak ada di titik mana pun.

### Kriteria penguasaan

Target minimal $32/40$. Ulangi soal 1–4 jika hipotesis Dini atau kuantor keseragaman masih tertukar. Ulangi soal 5–7 bila hubungan antara limit bertangga dan integral belum jelas. Soal 8–10 menguji batas dari apa yang dapat diwarisi dari pendekatan seragam.

## Referensi dan audit cakupan

R4 Michael Spivak, *Calculus*, edisi keempat (2008), Bab 24 hlm. 499–525, terutama hlm. 508–510 (konstruksi fungsi segitiga kontinu tak terdiferensialkan menggunakan paritas), serta masalah hlm. 523–525 tentang limit seragam fungsi terbatas, integral, batas bergerak, Dini, titik bergerak, definisi integral regulated, limit satu sisi, dan contoh kegagalan limit panjang.

Konstruksi Takagi yang dikenal dalam analisis real disajikan sebagai alternatif pedagogis terhadap versi segitiga basis desimal dalam R4; bukti paritas diberikan lengkap, termasuk kasus titik di ujung kisi. Karakterisasi regulated dibuktikan dua arah, dan limit panjang dibedakan dari limit poligon pada partisi tetap. Semua contoh dan latihan disusun baru. Deret pangkat dan operasinya dibahas pada bagian selanjutnya.
