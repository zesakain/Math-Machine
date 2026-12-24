# Bab 2.1 A — Strategi antiturunan dan substitusi

**Prasyarat:** aturan rantai, turunan fungsi dasar, Teorema Dasar Kalkulus (FTC), domain fungsi dan identitas trigonometri.

**Tujuan:** bukan menghafalkan daftar jawaban, melainkan membaca struktur integran, menentukan kapan substitusi sah, lalu membuktikan hasilnya melalui turunan.

## 1. Keluarga primitif, domain dan strategi penulisan ulang

Misalkan kita mengetahui $F'(x)=f(x)$ pada suatu interval $I$. Kita menyebut $F$ sebagai primitif atau antiturunan bagi $f$.

Istilah *primitif* berakar dari Latin *primitivus*, yang pertama. Antiturunan adalah operasi yang mencari fungsi asal dari suatu turunan. Istilah *integran* menunjuk fungsi yang diintegralkan; kata integral berakar pada Latin *integer*, utuh. Arti modernnya tidak sekadar luas geometris, melainkan akumulasi yang didefinisikan melalui limit jumlah.

Jika $F$ dan $G$ sama-sama primitif bagi $f$ pada suatu interval, maka $(F-G)'=0$. Teorema nilai rata-rata menjamin $F-G$ konstan. Karena itu semua primitif pada interval tersebut berbentuk

```math
\int f(x)\,dx=F(x)+C.
```

Tanda integral tak tentu adalah notasi untuk keluarga fungsi. Ia bukan bilangan, tidak sama dengan integral tentu dan bukan definisi awal integral Riemann.

Jika domain terputus, setiap komponen interval memiliki konstanta sendiri. Misalkan $f(x)=1/x$. Pada domain $x\ne0$, dua keluarga berikut boleh dipilih secara independen:

```math
F(x)=
\begin{cases}
\ln x+C_+, & x\gt 0,\\
\ln(-x)+C_-, & x\lt 0.
\end{cases}
```

Penyingkatan $\ln|x|+C$ lazim pada satu interval yang tidak memotong nol. Jangan menganggap satu konstanta memadai untuk seluruh domain terputus.

### Peta keluarga antiturunan

Kita sudah menurunkan identitas turunan dasar pada Kalkulus I. Di sini kita menggunakannya terbalik. Semua baris tabel harus dipahami pada interval di mana integran dan hasilnya terdefinisi; konstanta $C$ tetap ada.

| Integran | Salah satu primitif | Syarat penting |
|---|---|---|
| $0$ | $0$ | konstanta bebas |
| $1$ | $x$ | seluruh real |
| $x^p$ | $x^{p+1}/(p+1)$ | $p\ne-1$, $x\gt 0$ untuk pangkat real umum |
| $1/x$ | $\ln\lvert x\rvert$ | $x\ne0$ |
| $e^x$ | $e^x$ | seluruh real |
| $a^x$ | $a^x/\ln a$ | $a\gt 0,\ a\ne1$ |
| $\cos x$ | $\sin x$ | seluruh real |
| $\sin x$ | $-\cos x$ | seluruh real |
| $\sec^2x$ | $\tan x$ | $\cos x\ne0$ |
| $\csc^2x$ | $-\cot x$ | $\sin x\ne0$ |
| $\sec x\tan x$ | $\sec x$ | $\cos x\ne0$ |
| $\csc x\cot x$ | $-\csc x$ | $\sin x\ne0$ |
| $1/\sqrt{1-x^2}$ | $\arcsin x$ | $-1\lt x\lt 1$ |
| $-1/\sqrt{1-x^2}$ | $\arccos x$ | $-1\lt x\lt 1$ |
| $1/(1+x^2)$ | $\arctan x$ | seluruh real |
| $-1/(1+x^2)$ | $\operatorname{arccot}x$ | cabang $(0,\pi)$ |
| $1/(\lvert x\rvert\sqrt{x^2-1})$ | $\operatorname{arcsec}x$ | $\lvert x\rvert\gt 1$, cabang standar |
| $-1/(\lvert x\rvert\sqrt{x^2-1})$ | $\operatorname{arccsc}x$ | $\lvert x\rvert\gt 1$, cabang standar |

Untuk fungsi arcsec, gunakan invers secant pada $[0,\pi]$ tanpa $\pi/2$. Untuk arccsc, gunakan invers cosecant pada $[-\pi/2,\pi/2]$ tanpa nol. Turunannya pada interior domain memakai $|x|$, bukan $x$ saja.

Pangkat bulat nonnegatif berlaku di seluruh real. Pangkat rasional dengan penyebut ganjil juga dapat memiliki domain negatif, tetapi turunan harus diperiksa pada titik nol. Untuk $a=1$, integran $1^x=1$, sehingga primitifnya $x$, bukan rumus pembagian oleh $\ln1$.

### Mengapa pangkat minus satu berbeda?

Jika $p\ne-1$, aturan pangkat memberi

```math
\frac{d}{dx}\left(\frac{x^{p+1}}{p+1}\right)=x^p
```

pada domain yang sesuai. Untuk $p=-1$ penyebut menjadi nol, jadi rumus tersebut tidak bermakna. Sebagai gantinya, turunan $\ln|x|$ ialah $1/x$ pada kedua sisi nol.

### Linearitas dan strategi menulis ulang

Jika $F'=f$ dan $G'=g$ pada interval sama, maka $(\alpha F+\beta G)'=\alpha f+\beta g$. Oleh karena itu kita dapat mengintegralkan jumlah dan kelipatan skalar secara terpisah.

Contoh:

```math
\int\left(6x^2-\frac3x+2e^x\right)dx
=2x^3-3\ln|x|+2e^x+C.
```

Konstanta dari masing-masing suku dapat digabung karena jumlah konstanta adalah konstanta. Kasus skalar nol tetap menghasilkan keluarga semua konstanta sebagai primitif fungsi nol.

Kadang kesulitan hanya berasal dari cara integran ditulis. Misalkan $x\gt 0$.

```math
\int\frac{(x^2+1)(x-2)}{\sqrt x}\,dx.
```

Perluas pembilang terlebih dahulu: $x^3-2x^2+x-2$. Bagi setiap suku dengan $\sqrt x$.

```math
\int(x^{5/2}-2x^{3/2}+x^{1/2}-2x^{-1/2})\,dx.
```

Setiap pangkat dapat diintegralkan langsung.

```math
\frac27x^{7/2}-\frac45x^{5/2}
+\frac23x^{3/2}-4\sqrt x+C.
```

Perhatikan bahwa $x=0$ semula tidak termasuk domain. Penulisan ulang tidak boleh menghapus syarat itu.

Contoh lain:

```math
\int \frac{\sin x\,\tan x}{\sec^2x}\,dx.
```

Pada interval dengan $\cos x\ne0$, integran sama dengan $\sin^2x\cos x$. Ini belum langsung masuk tabel, tetapi membuka jalan ke substitusi $u=\sin x$.

Jika suatu penyederhanaan memperluas domain, hasil hanya diklaim bagi integran asal pada domain asal. Misalnya $\sec x\cos x=1$ ketika $\cos x\ne0$. Primitif di setiap interval ialah $x+C$, bukan alasan untuk mengisi sendiri titik yang dikeluarkan.

### Primitif dan keterintegralan berbeda

Fungsi kontinu pada interval tertutup mempunyai integral Riemann. Fungsi kontinu juga mempunyai primitif pada interval melalui fungsi akumulasi FTC. Namun primitif itu belum tentu dapat ditulis sebagai kombinasi fungsi elementer.

Contoh $e^{-x^2}$ kontinu dan primitifnya dapat didefinisikan oleh $\int_0^x e^{-t^2}\,dt$. Fakta bahwa primitif elementer tidak ada merupakan teorema yang lebih lanjut, bukan bukti bahwa integralnya tidak ada. Jika metode kita gagal, itu juga belum membuktikan tidak ada bentuk elementer.

Fungsi diskontinu yang terbatas pada interval tertutup bisa Riemann-integrabel. Sebagai contoh, fungsi tangga dengan satu lompatan mempunyai integral tetapi tidak mempunyai primitif pada lingkungan lompatan: turunan memiliki sifat nilai antara. Pemisahan konsep ini menghindari klaim keliru bahwa semua integran mempunyai antiturunan.

## 2. Teorema substitusi sebagai aturan rantai terbalik

*Substitusi* berasal dari Latin *substituere*, menempatkan sesuatu sebagai pengganti. Di dalam integral kita mengganti ekspresi dengan variabel baru untuk menampakkan suatu aturan turunan.

Misalkan $F'=f$ pada interval $J$, dan fungsi $g:I\to J$ terdiferensialkan. Dengan aturan rantai,

```math
(F\circ g)'(x)=F'(g(x))g'(x)=f(g(x))g'(x).
```

Karena itu, pada setiap interval yang sesuai,

```math
\int f(g(x))g'(x)\,dx=F(g(x))+C.
```

Inilah teorema substitusi dalam bentuk primitif. Dengan $u=g(x)$ dan $du=g'(x)dx$, kita biasa menulis

```math
\int f(g(x))g'(x)\,dx=\left.\int f(u)\,du\right|_{u=g(x)}.
```

Tanda di kanan adalah petunjuk melakukan dua tahap: pilih primitif terhadap $u$, kemudian komposisikan kembali dengan $g$. Ini bukan persamaan antara dua fungsi yang memiliki variabel bebas berbeda.

### Bukti integral tentu

Jika $g$ kontinu dan memiliki turunan kontinu pada $[a,b]$, serta $f$ kontinu pada interval $J$ yang memuat citra $g$, maka FTC memberikan

```math
\int_a^b f(g(x))g'(x)\,dx
=F(g(b))-F(g(a)).
```

FTC untuk $f$ juga memberi

```math
F(g(b))-F(g(a))=\int_{g(a)}^{g(b)}f(u)\,du.
```

Kedua persamaan membuktikan substitusi integral tentu. Syarat-syarat ini cukup dan nyaman; ada generalisasi lain, tetapi jangan mengabaikannya saat menggunakan teorema.

### Fungsi pengganti tidak harus monoton

Pada substitusi pullback di atas, $g$ tidak perlu mempunyai invers dan $g'$ boleh nol. Contoh $g(x)=x^2$ pada $[-2,2]$.

```math
\int_{-2}^{2} 2x e^{x^2}\,dx
=\int_{4}^{4}e^u\,du=0.
```

Alasannya bukan karena setiap $u$ muncul sekali. Saat $x$ bergerak dari $-2$ ke nol, $u$ turun dari 4 ke 0. Saat $x$ bergerak dari nol ke 2, $u$ naik kembali. Faktor $g'=2x$ membawa tanda orientasi. Akumulasi signed saling meniadakan.

Periksa primitif $e^{x^2}$ secara langsung: turunannya tepat integran. Tidak ada pembagian dengan $x$ pada titik nol.

Lain halnya jika kita hendak mengganti $dx$ dengan rumus yang memerlukan $x=g^{-1}(u)$. Ini memerlukan cabang invers yang sah; akan dibahas pada unit berikut.

### Domain komposisi

Contoh integran

```math
\frac{2x}{x^2-4}.
```

Dengan $u=x^2-4$, kita menggunakan primitif $\ln|u|$. Karena $u=0$ terjadi pada $x=\pm2$, domain terbagi menjadi tiga interval. Pada masing-masing interval,

```math
\int \frac{2x}{x^2-4}\,dx=\ln|x^2-4|+C.
```

Kita tidak boleh menggunakan FTC untuk menghitung integral dari $-3$ sampai $3$ melalui dua singularitas tersebut sebagai integral proper. Pembahasan integral improper memerlukan limit satu sisi terpisah.

### Apa sebenarnya arti du?

Jika $u=g(x)$, notasi $du=g'(x)dx$ merangkum hubungan diferensial. Dalam substitusi kita mencari produk yang sesuai $g'(x)dx$, lalu memindahkannya menjadi $du$.

Misalnya untuk $g(x)=x^3$, kita boleh mengganti $3x^2dx$ dengan $du$. Kita tidak perlu membagi dengan $x^2$. Jika kita menulis $dx=du/(3x^2)$, perlu menjelaskan bahwa bentuk tersebut hanya sah di tempat pembagi tak nol dan bagaimana $x$ diekspresikan dalam $u$.

Cara yang paling aman adalah membuktikan hasil melalui turunan. Notasi efisien bukan pengganti syarat teorema.

## 3. Substitusi afin dan pencocokan faktor tetap

Fungsi afin berbentuk $g(x)=ax+b$. Istilah *afin* berasal dari Latin *affinis*, berhubungan atau berdekatan. Jika $a\ne0$, aturan rantai memberi

```math
\frac{d}{dx}\left(\frac1aF(ax+b)\right)=f(ax+b).
```

Jadi

```math
\int f(ax+b)\,dx=\frac1aF(ax+b)+C.
```

Jika $a=0$, integran konstan $f(b)$ jika terdefinisi, dan primitif $f(b)x+C$. Rumus $1/a$ tidak boleh digunakan.

Contoh:

```math
\int \cos(3x-2)\,dx=\frac13\sin(3x-2)+C.
```

Jika faktor dalam negatif, tanda ikut berubah.

```math
\int e^{5-2x}\,dx=-\frac12e^{5-2x}+C.
```

Periksa dengan aturan rantai: $(-1/2)(-2)=1$.

Contoh inverse trig:

```math
\int\frac{dx}{1+(4x-1)^2}
=\frac14\arctan(4x-1)+C.
```

Contoh pangkat:

```math
\int\sqrt{3-5x}\,dx
=-\frac{2}{15}(3-5x)^{3/2}+C,
\qquad x\lt 3/5.
```

Untuk primitif interior, syarat $x\lt 3/5$ memberi akar positif dan turunan biasa. Nilai batas dapat diperiksa terpisah.

### Pencocokan faktor dalam suatu produk

Jika terdapat produk $g'(x)f(g(x))$, kita tidak perlu mencoba aturan integral produk umum (tidak ada rumus sederhana untuk produk primitif).

```math
\int 7\sin^4x\cos x\,dx
=\frac75\sin^5x+C.
```

Pilih $g(x)=\sin x$, karena turunannya $\cos x$. Fungsi luar $f(u)=u^4$. Kita dapat membuktikan hasil dengan mendiferensiasikan pangkat lima.

Tidak ada syarat bahwa primitif $g$ harus sudah diketahui. Misalnya jika $g(x)=e^{-x^2}$, kita tetap dapat mengintegralkan $g(x)g'(x)$ karena

```math
\left(\frac{g(x)^2}{2}\right)'=g(x)g'(x).
```

Ini mengenali pola aturan rantai, bukan menyelesaikan primitif $g$ sendiri.

### Jangan memilih hanya ekspresi terdalam

Perhatikan $\int e^{3x}\sin(e^{3x})\,dx$. Ekspresi terdalam adalah $3x$. Namun penggantian $u=e^{3x}$ lebih berguna, sebab $du=3e^{3x}dx$ cocok dengan faktor luar yang tersedia.

```math
\int e^{3x}\sin(e^{3x})\,dx
=\frac13\int\sin u\,du
=-\frac13\cos(e^{3x})+C.
```

Pemilihan yang baik mengurangi jumlah struktur bersarang pada integran setelah penggantian.

## 4. Substitusi nonlinear: akar, pangkat, trig, eksponensial dan log

### Akar dengan faktor turunan

Pertimbangkan

```math
\int x\sqrt{5+2x^2}\,dx.
```

Langkah pertama: identifikasi ekspresi di bawah akar. Pilih $u=5+2x^2$.

Langkah kedua: $du=4x\,dx$. Faktor $x\,dx$ sudah ada sehingga dapat diganti $du/4$.

Langkah ketiga: integralkan terhadap variabel baru.

```math
\frac14\int u^{1/2}\,du=\frac16u^{3/2}+C.
```

Langkah keempat: kembalikan $u$.

```math
\frac16(5+2x^2)^{3/2}+C.
```

Turunan hasil ialah $(1/6)(3/2)(4x)\sqrt{5+2x^2}=x\sqrt{5+2x^2}$. Pembuktian berlaku pada seluruh real; turunan $g$ yang nol saat $x=0$ tidak menghalangi.

### Pecahan dengan turunan penyebut

```math
\int\frac{6x-2}{(3x^2-2x+7)^3}\,dx.
```

Pilih $u=3x^2-2x+7$. Turunan $6x-2$ tepat pembilang. Diskriminan kuadrat negatif dan koefisien utama positif, sehingga $u\gt 0$ pada semua real.

```math
\int u^{-3}\,du=-\frac1{2u^2}+C.
```

Jadi primitifnya $-1/[2(3x^2-2x+7)^2]+C$.

Pangkat minus satu menghasilkan log:

```math
\int\frac{g'(x)}{g(x)}\,dx=\ln|g(x)|+C
```

di setiap interval tempat $g\ne0$.

Contoh:

```math
\int\frac{\cos x}{2+\sin x}\,dx
=\ln(2+\sin x)+C.
```

Karena $2+\sin x\ge1$, nilai mutlak sebenarnya boleh dilepas.

### Fungsi trig bersarang

```math
\int\sec^2x\, e^{\tan x}\,dx.
```

Turunan $\tan x$ ialah $\sec^2x$. Maka pilihan $u=\tan x$ memberikan $\int e^u\,du=e^u+C$, sehingga hasil $e^{\tan x}+C$ pada setiap interval bebas singularitas tangent.

Contoh arah sebaliknya:

```math
\int \csc^2x\cos(\cot x)\,dx
=-\int\cos u\,du=-\sin(\cot x)+C.
```

Tanda negatif berasal dari $u=\cot x$, $du=-\csc^2x\,dx$.

### Log bersarang

```math
\int\frac{\ln(\ln x)}{x\ln x}\,dx,\qquad x\gt 1.
```

Pilihan $u=\ln(\ln x)$ membuat $du=dx/(x\ln x)$. Maka integran menjadi $u\,du$.

```math
\frac12[\ln(\ln x)]^2+C.
```

Syarat $x\gt 1$ menjamin $\ln x\gt 0$. Jika integran semula $\ln|\ln x|/(x\ln x)$, ada pula interval $0\lt x\lt 1$, dengan konstanta independen.

### Bentuk turunan inverse trig

```math
\int\frac{2x}{\sqrt{1-x^4}}\,dx.
```

Pilih $u=x^2$. Pada $-1\lt x\lt 1$, $\sqrt{1-x^4}\gt 0$. Maka

```math
\int\frac{du}{\sqrt{1-u^2}}=\arcsin u+C
=\arcsin(x^2)+C.
```

Meskipun $g$ tidak monoton pada seluruh interval, aturan rantai mengesahkan hasil.

## 5. Faktor yang belum tersedia dan pemilihan strategi

Tidak semua faktor yang kita inginkan sudah terlihat. Kadang kita dapat menguraikan pembilang, mengalikan dengan satu, atau mengganti bentuk aljabar sebelum substitusi.

### Memunculkan turunan menggunakan faktorisasi

```math
\int\frac{3x^2+6x}{x^3+3x^2+4}\,dx.
```

Turunan penyebut memang pembilang: $3x^2+6x$. Maka hasil $\ln|x^3+3x^2+4|+C$ pada interval tanpa akar penyebut.

Jika pembilang $x^2+2x$ saja, faktor $3$ kurang. Kita cukup keluarkan $1/3$:

```math
\int\frac{x^2+2x}{x^3+3x^2+4}\,dx
=\frac13\ln|x^3+3x^2+4|+C.
```

Ini tidak memerlukan pembagian oleh $x(x+2)$; kita hanya memakai identitas faktor konstan.

### Memecah pembilang menjadi bagian turunan dan sisa

```math
\int\frac{4x+7}{x^2+3x+5}\,dx.
```

Turunan penyebut $2x+3$. Tulis $4x+7=2(2x+3)+1$.

```math
=2\int\frac{2x+3}{x^2+3x+5}\,dx+
\int\frac{dx}{x^2+3x+5}.
```

Integral pertama $2\ln(x^2+3x+5)$ karena penyebut positif. Untuk integral kedua, lengkapkan kuadrat.

```math
x^2+3x+5=(x+3/2)^2+11/4.
```

Substitusi afin $u=(2x+3)/\sqrt{11}$, dengan $du=2dx/\sqrt{11}$, menghasilkan

```math
\int\frac{dx}{x^2+3x+5}
=\frac{2}{\sqrt{11}}\arctan\frac{2x+3}{\sqrt{11}}+C.
```

Gabungkan kedua primitif. Metode ini merupakan salah satu jembatan ke teknik pecahan parsial tanpa mengklaim semua kasusnya selesai sekarang.

### Menulis ulang agar faktor muncul

```math
\int\frac{dx}{e^x+e^{-x}}.
```

Faktor $e^x dx$ tidak tampak pada pembilang. Kalikan pembilang dan penyebut dengan $e^x$, sah karena positif.

```math
\int\frac{e^x\,dx}{e^{2x}+1}.
```

Sekarang pilih $u=e^x$, menghasilkan $\arctan(e^x)+C$.

Contoh rasionalisasi:

```math
\int\frac{dx}{\sqrt x+1},\qquad x\gt 0.
```

Kita dapat mengenali bahwa turunan $\sqrt x$ adalah $1/(2\sqrt x)$, tetapi faktor tersebut belum tersedia. Kalikan dengan satu dalam bentuk $2\sqrt x/(2\sqrt x)$.

```math
\int\frac{2\sqrt x}{\sqrt x+1}\frac{dx}{2\sqrt x}.
```

Dengan $u=\sqrt x$, hasilnya

```math
\int \frac{2u}{u+1}\,du
=2\int\left(1-\frac1{u+1}\right)du.
```

Jadi $2\sqrt x-2\ln(\sqrt x+1)+C$. Ini dibuktikan pada $x\gt 0$, dan bukan pembagian dengan nol pada titik batas.

### Pencocokan dapat gagal

Misalkan $\int x\cos x\,dx$. Mengambil $u=x$ hanya mengganti nama variabel. Mengambil $u=\cos x$ menghasilkan faktor $du=-\sin x dx$ yang tidak tersedia. Metode bagian tidak otomatis menyelesaikan semua produk, tetapi integral ini memiliki struktur yang tepat untuk integrasi parsial (bab berikut).

Sebaliknya $\int x\cos(x^2)\,dx$ cocok langsung dengan $u=x^2$. Hasil $\frac12\sin(x^2)+C$.

Untuk $\int e^{x^2}\,dx$, mengambil $u=x^2$ tidak langsung membuat integran $e^u\,du$; faktor $2x$ hilang. Jangan menulis jawaban $e^{x^2}/(2x)$: turunan hasil itu mempunyai suku tambahan dan tidak sama dengan integran. Integralnya dapat dinyatakan melalui fungsi akumulasi; tidak semua integral elementer memiliki primitif elementer.

### Urutan keputusan

1. Tentukan domain dan titik yang dikecualikan.
2. Cari primitif langsung dalam tabel.
3. Perluas atau sederhanakan aljabar, tetapi pertahankan domain asal.
4. Cari fungsi dalam $g$ yang turunannya tampak, mungkin berbeda skalar.
5. Jika perlu, uraikan pembilang atau kalikan dengan satu yang sah untuk memunculkan faktor.
6. Jika faktor tetap tidak cocok, jangan memaksakan substitusi. Pertimbangkan bagian, identitas trig, pecahan parsial atau metode lanjut sesuai struktur.
7. Turunkan hasil dan periksa kembali domain.

Tidak ada daftar yang menjamin kita selalu menemukan primitif elementer. Strategi membantu memilih langkah yang produktif, bukan algoritma universal untuk semua fungsi.

## Latihan bertahap

Untuk setiap integral tak tentu, sebutkan domain atau interval yang digunakan. Gunakan $C$ pada jawaban; periksa dengan mendiferensiasikan kembali.

### A. Primitif dasar dan penulisan ulang

1. Cari semua primitif fungsi nol pada $(0,1)$.
2. Integralkan $5x^4-2x+7$.
3. Integralkan $3/x^2-4/x$.
4. Integralkan $x^{1/3}+x^{-2/3}$ pada $x\gt 0$.
5. Integralkan $4^x+2e^x$.
6. Integralkan $\sin x-4\cos x$.
7. Integralkan $3\sec^2x+4\csc x\cot x$.
8. Integralkan $1/\sqrt{1-x^2}-2/(1+x^2)$.
9. Integralkan $-1/(|x|\sqrt{x^2-1})$ pada $x\lt -1$.
10. Jelaskan mengapa $x^p/(p)$ bukan primitif $x^p$ pada umumnya.
11. Tulis semua primitif $1/x$ pada $\mathbb R\setminus\{0\}$.
12. Integralkan $(x^2-1)(x+3)/x^2$.
13. Integralkan $(2x^2+3x-1)/\sqrt x$ pada $x\gt 0$.
14. Integralkan $\cos^2x\,\sec x$ dengan domain asal.
15. Integralkan $\sin x\,\csc x+\cos x\,\sec x$ dengan domain asal.

### B. Teorema substitusi

16. Jika $F'=f$, buktikan $(F(g(x)))'=f(g(x))g'(x)$ dan jelaskan arti $+C$.
17. Hitung $\int_{-1}^{1}2x\cos(x^2)\,dx$ memakai substitusi, lalu jelaskan mengapa monotonisitas tidak diperlukan.
18. Hitung $\int_1^2 (-1)e^{3-x}\,dx$ menggunakan batas $u$.
19. Apakah rumus substitusi pullback untuk $f(g(x))g'(x)$ tetap sah ketika $g'(x)=0$ di satu titik? Berikan contoh.
20. Temukan kesalahan dalam klaim $\int_{-2}^2 2x/(x^2-1)\,dx=\int_3^3du/u=0$.
21. Jelaskan mengapa primitif dari $\cos(x^2)$ tidak dapat diperoleh sekadar mengganti $u=x^2$ dan menghapus $dx$.
22. Cari $\int (g(x))^2g'(x)\,dx$ untuk fungsi $g$ terdiferensialkan.

### C. Afin dan faktor konstan

23. Integralkan $\sin(7x+2)$.
24. Integralkan $e^{4-3x}$.
25. Integralkan $(6x-5)^4$.
26. Integralkan $1/(2x+7)$.
27. Integralkan $\sec^2(1-5x)$.
28. Integralkan $1/[1+(3x+2)^2]$.
29. Integralkan $1/\sqrt{1-(2x-1)^2}$.
30. Integralkan $\sqrt{8-2x}$ pada interior domain.
31. Integralkan $\cos(0x+2)$; mengapa shortcut $1/a$ gagal?
32. Integralkan $7\tan(4x)\sec^2(4x)$.
33. Integralkan $e^{2x}\cos(e^{2x})$.

### D. Substitusi nonlinear

34. Integralkan $x(4+x^2)^5$.
35. Integralkan $x^3/\sqrt{3+x^4}$.
36. Integralkan $(4x+1)/(2x^2+x+3)^2$.
37. Integralkan $x/(x^2-9)$.
38. Integralkan $\sin^5x\cos x$.
39. Integralkan $\cos^4x\sin x$.
40. Integralkan $\csc^2x\,e^{2\cot x}$.
41. Integralkan $e^{\sin x}\cos x$.
42. Integralkan $e^{e^x}e^x$.
43. Integralkan $(\ln x)^4/x$.
44. Integralkan $1/[x\ln x]$ pada $0\lt x\lt 1$.
45. Integralkan $3x^2/(1+x^6)$.
46. Integralkan $2x/\sqrt{1-x^4}$.

### E. Menemukan strategi

47. Integralkan $(x+2)/(x^2+4x+8)$.
48. Integralkan $(6x+13)/(x^2+4x+8)$ dengan memisahkan pembilang.
49. Integralkan $1/(e^{2x}+e^{-2x})$.
50. Integralkan $1/(\sqrt x+2)$ pada $x\gt 0$.
51. Integralkan $(e^x+1)^2e^x$ dengan satu substitusi, tanpa ekspansi terhadap $x$.
52. Integralkan $(\tan x)^3\sec^2x$. Berikan pilihan $u$ yang efisien.
53. Apakah $\int x^2e^{x^3}\,dx$ dan $\int x^2e^x\,dx$ sama-sama cocok dengan substitusi $u=x^3$? Hitung yang cocok, jelaskan pilihan metode untuk yang lain.
54. Tunjukkan bahwa $F(x)=e^{x^2}/(2x)$ bukan primitif $e^{x^2}$ pada $x\gt 0$.
55. Mengapa $\int x\cos x\,dx$ sebaiknya tidak dipaksa menjadi substitusi $u=\cos x$? Bandingkan dengan $\int x\cos(x^2)\,dx$.
56. Integralkan $\frac{1+\sin x}{\cos x}$ pada interval dengan $\cos x\ne0$. Gunakan penulisan ulang dan identitas turunan log agar tidak perlu menghafal primitif secant terlebih dahulu.

## Pembahasan latihan

1. Semua fungsi konstan $C$ pada interval itu, karena turunan nol memaksa fungsi konstan.
2. $x^5-x^2+7x+C$ pada seluruh real.
3. $-3/x-4\ln|x|+C$, pada interval $x\ne0$.
4. $\frac34x^{4/3}+3x^{1/3}+C$, dengan $x\gt 0$.
5. $4^x/\ln4+2e^x+C$.
6. $-\cos x-4\sin x+C$.
7. $3\tan x-4\csc x+C$ pada interval dengan $\sin x,\cos x$ keduanya tak nol.
8. $\arcsin x-2\arctan x+C$ dengan $|x|\lt 1$.
9. $\operatorname{arccsc}x+C$ pada cabang yang ditetapkan di §1. Modulus pada penyebut penting.
10. Jika $p\ne0$, turunan $x^p/p$ adalah $x^{p-1}$, bukan $x^p$. Rumus benar menaikkan pangkat satu dan membagi dengan pangkat baru, kecuali $p=-1$.
11. Untuk $x\gt 0$ hasil $\ln x+C_+$; untuk $x\lt 0$ hasil $\ln(-x)+C_-$. Tiap konstanta bebas.
12. Integran menjadi $x+3-1/x-3/x^2$. Primitif $\frac12x^2+3x-\ln|x|+3/x+C$ pada interval $x\ne0$.
13. Integran menjadi $2x^{3/2}+3x^{1/2}-x^{-1/2}$. Hasil $\frac45x^{5/2}+2x^{3/2}-2\sqrt x+C$.
14. Pada $\cos x\ne0$ integran sama dengan $\cos x$, hasil $\sin x+C$ per interval.
15. Pada $\sin x\cos x\ne0$ integran sama dengan $2$, hasil $2x+C$ pada masing-masing interval.

16. Aturan rantai memberi turunan $F'(g(x))g'(x)=f(g(x))g'(x)$. Menambahkan konstanta tidak mengubah turunan. Sebaliknya dua primitif berbeda oleh konstanta pada interval terhubung.
17. $u=x^2$, $du=2x\,dx$; kedua batas menjadi $1$. Integral $\int_1^1\cos u\,du=0$. Pembuktian FTC memakai komposisi, bukan invertibilitas $g$.
18. $u=3-x$, batas $2$ ke $1$, hasil $\int_2^1e^u\,du=e-e^2$.
19. Ya. Pada $g=x^2$, $\int 2x e^{x^2}dx=e^{x^2}+C$ berlaku juga pada $x=0$, karena pembuktiannya aturan rantai.
20. Citra menyentuh $u=0$ pada $x=\pm1$; integran tidak kontinu di interval dan singularitas harus diperlakukan terpisah. FTC proper tidak dapat diterapkan.
21. Turunan $x^2$ ialah $2x$ yang tidak ada. Menghapus $dx$ dan menulis $\int\cos u\,du$ mengabaikan faktor rantai.
22. $g(x)^3/3+C$ pada interval tempat $g$ terdiferensialkan, karena turunannya $g^2g'$.

23. $-\cos(7x+2)/7+C$.
24. $-e^{4-3x}/3+C$.
25. $(6x-5)^5/30+C$.
26. $\frac12\ln|2x+7|+C$, kecuali $x=-7/2$.
27. $-\tan(1-5x)/5+C$ pada interval bebas pole.
28. $\arctan(3x+2)/3+C$.
29. $\arcsin(2x-1)/2+C$ pada $0\lt x\lt 1$.
30. $-(8-2x)^{3/2}/3+C$ pada $x\lt 4$.
31. Integran konstan $\cos2$, primitif $x\cos2+C$. Koefisien dalam nol sehingga pembagian oleh nol tidak sah.
32. $u=\tan(4x)$, $du=4\sec^2(4x)dx$. Hasil $7u^2/8+C=7\tan^2(4x)/8+C$.
33. $u=e^{2x}$, $du=2e^{2x}dx$. Hasil $\frac12\sin(e^{2x})+C$.

34. $u=4+x^2$, $du=2x dx$. Hasil $(4+x^2)^6/12+C$.
35. $u=3+x^4$, $du=4x^3dx$. Hasil $\sqrt{3+x^4}/2+C$.
36. $u=2x^2+x+3\gt 0$, $du=(4x+1)dx$. Hasil $-1/(2x^2+x+3)+C$.
37. $u=x^2-9$, $du=2x dx$. Hasil $\frac12\ln|x^2-9|+C$ pada interval tanpa $\pm3$.
38. $u=\sin x$, $du=\cos x dx$. Hasil $\sin^6x/6+C$.
39. $u=\cos x$, $du=-\sin x dx$. Hasil $-\cos^5x/5+C$.
40. $u=2\cot x$, $du=-2\csc^2x dx$. Hasil $-e^{2\cot x}/2+C$ pada $\sin x\ne0$.
41. $u=\sin x$, $du=\cos x dx$. Hasil $e^{\sin x}+C$.
42. $u=e^x$, $du=e^x dx$. Hasil $e^{e^x}+C$.
43. $u=\ln x$, $du=dx/x$. Hasil $(\ln x)^5/5+C$, $x\gt 0$.
44. $u=\ln x\lt 0$, $du=dx/x$. Hasil $\ln|\ln x|+C$; tidak boleh menulis $\ln(\ln x)$ di interval ini.
45. $u=x^3$, $du=3x^2dx$. Hasil $\arctan(x^3)+C$.
46. $u=x^2$, $du=2x dx$. Hasil $\arcsin(x^2)+C$ di $|x|\lt 1$.

47. $u=x^2+4x+8$, $du=2(x+2)dx$. Hasil $\frac12\ln(x^2+4x+8)+C$.
48. $6x+13=3(2x+4)+1$. Bagian pertama $3\ln(x^2+4x+8)$. Penyebut $(x+2)^2+4$, bagian kedua $\frac12\arctan((x+2)/2)$. Jumlah ditambah $C$.
49. Kalikan pembilang dan penyebut dengan $e^{2x}$. Integran menjadi $e^{2x}/(1+e^{4x})$. $u=e^{2x}$, $du=2e^{2x}dx$. Hasil $\frac12\arctan(e^{2x})+C$.
50. Kalikan dengan $2\sqrt x/(2\sqrt x)$, lalu $u=\sqrt x$. Integral $\int 2u/(u+2)\,du=\int(2-4/(u+2))du$. Hasil $2\sqrt x-4\ln(\sqrt x+2)+C$.
51. $u=e^x+1$ dan $du=e^xdx$. Hasil $(e^x+1)^3/3+C$.
52. $u=\tan x$ dan $du=\sec^2x dx$. Hasil $\tan^4x/4+C$ pada interval bebas pole.
53. Integral pertama cocok karena $du=3x^2dx$, hasil $e^{x^3}/3+C$. Integral kedua bukan komposisi eksponensial terhadap $x^3$; metode integrasi parsial akan menurunkan faktor polinomial berulang hingga habis.
54. Aturan produk:
```math
F'(x)=e^{x^2}-\frac{e^{x^2}}{2x^2}\ne e^{x^2}.
```
55. $u=\cos x$ tidak mempunyai faktor $-\sin x dx$ pada integran. Bentuk $x\cos x$ cocok untuk integrasi parsial. Pada $x\cos(x^2)$, $u=x^2$, $du=2x dx$, memberi $\frac12\sin(x^2)+C$.
56. Pada domain asal, pembilang dapat dikalikan dengan $\cos x$ melalui pola
```math
\frac{1+\sin x}{\cos x}
=\frac{\cos x}{1-\sin x}.
```
Identitas ini sah karena $\cos x\ne0$ menjamin $\sin x\ne1$. Turunan $1-\sin x$ adalah $-\cos x$. Jadi hasil $-\ln|1-\sin x|+C$.

## Evaluasi mandiri

Masing-masing soal bernilai empat poin: satu untuk domain dan metode, dua untuk perhitungan atau pembuktian, satu untuk hasil/verifikasi. Target 32/40. Jika salah domain, ulangi §1–2; jika salah konstanta atau faktor rantai, ulangi §3–4; jika metode mandek, ulangi §5.

1. Integralkan $(x^3+2x-4)/x^2$ dan tulis keluarga konstanta di seluruh domain asal.
2. Cari primitif $3/\sqrt{1-x^2}+2/(1+x^2)$ beserta intervalnya.
3. Buktikan substitusi tentu dengan hipotesis $g\in C^1[a,b]$, $f$ kontinu pada interval yang memuat citra $g$.
4. Hitung $\int_{-2}^2 3x^2e^{x^3}\,dx$ melalui batas baru.
5. Integralkan $\csc^2(4-3x)$.
6. Integralkan $2x\cos(1+x^2)$.
7. Integralkan $x^2/(5+x^3)$ dengan memperhatikan akar penyebut.
8. Integralkan $(8x-5)/(2x^2-x+4)$ dengan memecah pembilang.
9. Integralkan $1/(e^x+9e^{-x})$.
10. Jelaskan kegagalan rumus $\int f(g(x))dx=F(g(x))/g'(x)+C$ untuk $f(u)=e^u$, $g(x)=x^2$, kemudian nyatakan rumus substitusi yang benar.

## Pembahasan evaluasi

1. Integran $x+2/x-4/x^2$. Primitif
```math
\frac{x^2}{2}+2\ln|x|+\frac4x+C.
```
Pada interval negatif dan positif pilih masing-masing $C_-$ dan $C_+$.
2. $3\arcsin x+2\arctan x+C$, $-1\lt x\lt 1$. Turunkan kedua fungsi untuk verifikasi.
3. Pilih $F'=f$ melalui FTC pada interval yang memuat citra. Aturan rantai memberi $(F\circ g)'=f(g)g'$. FTC pada $[a,b]$ memberi $F(g(b))-F(g(a))=\int_{g(a)}^{g(b)}f(u)\,du$. Tidak diperlukan invers.
4. $u=x^3$, $du=3x^2dx$, batas $-8$ ke $8$. Hasil $e^8-e^{-8}$. Turunan $e^{x^3}$ memverifikasi.
5. $u=4-3x$ sehingga $du=-3dx$. Primitif $\cot(4-3x)/3+C$, pada interval $\sin(4-3x)\ne0$.
6. $u=1+x^2$, $du=2x dx$; hasil $\sin(1+x^2)+C$, seluruh real.
7. $u=5+x^3$, $du=3x^2dx$. Primitif $\frac13\ln|5+x^3|+C$ pada dua interval yang dipisahkan $x=-\sqrt[3]5$.
8. $8x-5=2(4x-1)-3$. Penyebut positif dan
```math
2x^2-x+4=\frac{(4x-1)^2+31}{8}.
```
Bagian pertama $2\ln(2x^2-x+4)$. Untuk bagian sisa, pilih $u=(4x-1)/\sqrt{31}$. Maka
```math
\int\frac{dx}{2x^2-x+4}=\frac{2}{\sqrt{31}}\arctan u+C.
```
Hasil gabungan $2\ln(2x^2-x+4)-\frac6{\sqrt{31}}\arctan((4x-1)/\sqrt{31})+C$.
9. Kalikan pembilang dan penyebut dengan $e^x$, menghasilkan $e^x/(e^{2x}+9)$. Pilih $u=e^x/3$ sehingga $du=e^x dx/3$. Hasil $\frac13\arctan(e^x/3)+C$.
10. Kandidat $e^{x^2}/(2x)$ tidak terdefinisi di nol dan turunannya $e^{x^2}-e^{x^2}/(2x^2)$, bukan $e^{x^2}$. Rumus yang benar adalah $\int f(g(x))g'(x)dx=F(g(x))+C$. Bila faktor rantai tidak tersedia, substitusi tersebut tidak otomatis menyelesaikan integral.

## Sumber dan batas cakupan

R6 Mark Zegarelli, *Calculus II for Dummies* (2008), Ch4 hlm. 105–116 dan Ch5 hlm. 117–134 (PDF +17), dibaca langsung: daftar primitif, linearitas, pangkat, penyederhanaan aljabar/trig, makna integrabilitas, substitusi afin dan nonlinear serta awal perubahan batas. R4 Michael Spivak, *Calculus*, edisi keempat (2008), Ch19 hlm. 363–375, 381–388 (PDF +19), dibaca langsung: primitif versus integral, teorema substitusi, faktor yang tidak tampak, notasi Leibniz, latihan manipulasi, dan batas primitif elementer. R3 Silvanus P. Thompson dan Martin Gardner, *Calculus Made Easy*, edisi 1998, Ch XX hlm. 227–234 (PDF +7): substitusi, reciprocal eksponensial, melengkapi kuadrat, rasionalisasi dan pemilihan teknik.

Koreksi penting: R6 hlm. 106–107 log perlu nilai mutlak, eksponensial perlu basis yang sah dan invers secant/cosecant perlu modulus; hlm. 115 diskontinuitas tidak selalu berarti gagal integrabilitas dan batas keterintegralan harus disebutkan; hlm. 129 tidak perlu mengetahui primitif fungsi dalam untuk pola $g'g$. Semua contoh dan latihan ditulis orisinal. Bukti substitusi diturunkan dari aturan rantai/FTC.

Perubahan variabel melalui invers/cabang, perubahan batas lanjut, dan substitusi berantai akan diperluas di bagian berikut. Integrasi parsial, substitusi trigonometri umum, reduksi dan pecahan parsial lengkap tetap pada bab yang sesuai.
