# Bab 10.1 C — Luas antara kurva, log sebagai integral, trig dan invers

Teorema fundamental kalkulus menghubungkan dua pekerjaan yang semula terlihat berbeda: menghitung akumulasi dari jumlah kecil dan mencari fungsi yang turunannya diketahui. Kita sekarang menggunakan hubungan itu untuk membuktikan rumus geometri serta membangun kembali logaritma dan trigonometri melalui integral.

Bagian ini sengaja menunjukkan beberapa jalan menuju hasil yang sama. Alasan matematika tidak boleh bergantung pada hasil yang diam-diam diasumsikan sebelum dibuktikan.

## 10.1 C.1 — Luas antara kurva

Misalkan fungsi $f,g$ kontinu pada $[a,b]$ dan $f(x)\ge g(x)$ untuk setiap masukan dalam interval tersebut. Tinggi irisan vertikal daerah antara grafik adalah $f(x)-g(x)$, sehingga

```math
A=\int_a^b[f(x)-g(x)]\,dx.
```

Ruas kanan merupakan bilangan tidak negatif. Ini mengikuti definisi integral melalui tinggi irisan; pada setiap subinterval, batas luas dari bawah dan atas berjarak sekecil yang kita inginkan ketika partisi diperhalus.

Jika kurva berganti posisi atas dan bawah, tinggi harus berupa nilai mutlak. Maka

```math
A=\int_a^b|f(x)-g(x)|\,dx.
```

Dengan perpotongan berhingga yang memisahkan interval tanda, kita dapat menghitung integral nilai mutlak sebagai jumlah beberapa integral bertanda.

### Contoh dua kurva dengan satu perpotongan di tengah

Cari luas antara $y=x^2$ dan $y=2x+3$ pada $[-2,4]$.

Titik perpotongan memenuhi

```math
x^2=2x+3
\quad\Longleftrightarrow\quad
(x-3)(x+1)=0.
```

Jadi titik potong di $x=-1$ dan $x=3$, keduanya dalam domain. Selisih $x^2-(2x+3)$ positif di luar interval $[-1,3]$ dan negatif di interiornya.

Luas adalah

```math
\begin{aligned}
A={}&\int_{-2}^{-1}(x^2-2x-3)\,dx\\
&+\int_{-1}^{3}(-x^2+2x+3)\,dx\\
&+\int_{3}^{4}(x^2-2x-3)\,dx.
\end{aligned}
```

Antiturunan dari selisih pertama $F(x)=x^3/3-x^2-3x$. Nilai $F(-2)=-2/3$, $F(-1)=5/3$, $F(3)=-9$, $F(4)=-20/3$. Maka tiga luas berturut-turut

```math
\frac73,\quad \frac{32}3,\quad \frac73.
```

Jumlah $46/3$ satuan persegi. Bila langsung menghitung selisih bertanda sekali pada seluruh interval, bagian positif dan negatif saling meniadakan; itu bukan luas.

### Irisan horizontal

Irisan tidak harus vertikal. Jika batas kiri $x=u(y)$ dan batas kanan $x=v(y)$, luas pada $y\in[c,d]$ adalah

```math
A=\int_c^d[v(y)-u(y)]\,dy.
```

Contoh: cari luas antara $x=y^2$ dan $x=2y$ untuk $0\le y\le2$. Di interval ini $2y\ge y^2$, sehingga

```math
A=\int_0^2(2y-y^2)\,dy
=\left[y^2-\frac{y^3}3\right]_0^2
=\frac43.
```

Pemilihan arah irisan bergantung pada bentuk persamaan; kadang memecahkan $y$ sebagai fungsi $x$ menghasilkan dua cabang dan membutuhkan pemisahan.

### Membagi area lewat kurva

Berikut contoh yang menggabungkan irisan vertikal dan horizontal. Pada kuadran pertama, ambil tiga kurva $y=x^2$, $y=3x^2$, dan $y=kx^2$ dengan $k\gt 3$.

Untuk setiap titik $(X,3X^2)$ di kurva tengah, definisikan daerah pertama di antara kurva bawah dan tengah dari $x=0$ sampai $X$. Daerah kedua di antara kurva tengah dan kurva teratas dari $y=0$ sampai $3X^2$, dibatasi secara horizontal.

Luas pertama:

```math
A_1=\int_0^X(3x^2-x^2)\,dx=\frac23X^3.
```

Untuk tinggi $y$, posisi horizontal kurva tengah $x=\sqrt{y/3}$ dan kurva teratas $x=\sqrt{y/k}$. Karena $k\gt 3$, kurva teratas berada lebih ke kiri pada tinggi sama. Luas kedua:

```math
\begin{aligned}
A_2&=\int_0^{3X^2}
\left(\sqrt{y/3}-\sqrt{y/k}\right)dy\\
&=\frac23(3X^2)^{3/2}
\left(\frac1{\sqrt3}-\frac1{\sqrt k}\right)\\
&=2X^3\left(1-\sqrt{3/k}\right).
\end{aligned}
```

Agar $A_1=A_2$ bagi setiap $X\gt 0$, sederhanakan $2/3=2(1-\sqrt{3/k})$. Maka $\sqrt{3/k}=2/3$ dan $k=27/4$. Nilai ini memenuhi $k\gt 3$. Satu konstanta memenuhi kesetaraan untuk semua titik, bukan hanya satu contoh numerik.

## 10.1 C.2 — Logaritma melalui integral

Pada Precalculus, kita membangun eksponensial real dan logaritma sebagai inversnya. Pada CI06, turunan logaritma dan eksponensial diperoleh dari limit majemuk. Sekarang kita dapat memilih fondasi alternatif yang langsung memakai integral.

Untuk $x\gt 0$, definisikan

```math
L(x)=\int_1^x\frac{dt}{t}.
```

Integran kontinu pada setiap interval tertutup positif antara $1$ dan $x$. Bila $x\lt 1$, integral berorientasi negatif. Jadi definisi sah untuk seluruh real positif tanpa membutuhkan integral tak wajar.

Teorema Fundamental I memberi

```math
L'(x)=\frac1x,\qquad L(1)=0.
```

Karena $1/x\gt 0$, MVT menunjukkan $L$ naik ketat. Ia juga kontinu oleh teorema fundamental.

### Sifat perkalian menjadi penjumlahan

Untuk $a\gt 0$ tetap, definisikan

```math
G(x)=L(ax)-L(x)-L(a)
```

pada $x\gt 0$. Dengan aturan rantai,

```math
G'(x)=\frac{a}{ax}-\frac1x=0.
```

MVT memberi $G$ konstan pada interval positif. Karena $G(1)=0$, kita memperoleh

```math
\boxed{L(ax)=L(a)+L(x)}.
```

Ini membuktikan hukum log dari integral, bukan mengasumsikan hukum log untuk membuktikan bahwa $L$ adalah logaritma.

Akibatnya $L(1/x)=-L(x)$, dan melalui induksi, $L(x^n)=nL(x)$ untuk bilangan bulat $n$.

### Citra seluruh real dan konstanta e

Karena $L(2)\gt 0$, hukum produk memberi $L(2^n)=nL(2)\to+\infty$. Sebaliknya $L(2^{-n})=-nL(2)\to-\infty$.

Kontinuitas dan IVT menunjukkan $L$ memetakan $(0,\infty)$ ke seluruh real. Karena juga naik ketat, ada tepat satu bilangan $e_*\gt 0$ dengan $L(e_*)=1$.

Definisikan invers $E=L^{-1}$ pada real. Teorema turunan invers berlaku karena $L'(x)=1/x$ tidak nol. Maka

```math
E'(u)=\frac1{L'(E(u))}=E(u).
```

Juga $E(0)=1$ dan $E(1)=e_*$. Hukum penjumlahan log memberi hukum produk eksponensial:

```math
E(u+v)=E(u)E(v).
```

Bukti: $L(E(u)E(v))=u+v=L(E(u+v))$, dan $L$ injektif.

### Mengapa sama dengan log dan exp yang sudah kita miliki?

Tuliskan $\ln$ untuk logaritma yang berasal dari Precalculus/CI06. Kita sudah memperoleh $(\ln x)'=1/x$ dan $\ln1=0$ melalui jalur limit majemuk, sebelum memakai integral.

Dengan demikian fungsi $H(x)=L(x)-\ln x$ memiliki turunan nol pada interval positif serta $H(1)=0$. MVT menunjukkan $H=0$. Jadi $L=\ln$ pada domainnya, $e_*=e$, dan $E(u)=e^u$.

Pembuktian ini menunjukkan kesetaraan dua konstruksi, bukan definisi sirkular. Kita boleh menggunakan jalur integral sebagai definisi mandiri, lalu memperoleh eksponensial melalui invers, atau membangun eksponensial terlebih dahulu dan memperoleh logaritma melalui limit.

### Nilai dan batas log dari luas

Integral juga memberi ketaksamaan. Untuk $x\gt 1$ dan $t\in[1,x]$, berlaku $1/x\le1/t\le1$. Maka

```math
\frac{x-1}x\le\ln x\le x-1.
```

Jika $x\ne1$ dan $x\gt 1$, ketaksamaan ketat karena integran kontinu dan tidak konstan. Versi $\ln x\le x-1$ untuk $0\lt x\lt 1$ mengikuti integral dengan orientasi terbalik: karena $1/t\gt 1$ pada $(x,1)$, $\ln x=-\int_x^1 1/t\,dt\lt -(1-x)=x-1$.

Ketaksamaan ini memberi pengapitan $\ln(1+h)/h\to1$ ketika $h\to0$ (dengan $1+h\gt 0$). Ini jalan alternatif untuk limit yang sudah dipakai dalam CI06.

### Jensen integral: batas tambahan untuk fungsi positif

Kekonkavan $\ln$ dari CI07 memberi ketaksamaan tangen

```math
\ln x\le\ln m+\frac{x-m}{m}
\qquad(x,m\gt 0).
```

Ini juga diperoleh langsung dari $\ln z\le z-1$ dengan $z=x/m$.

Misalkan $f$ kontinu dan **positif** pada interval tertutup $[a,b]$, $a\lt b$. Maka menurut EVT, ia punya minimum positif; $\ln f$ kontinu dan terintegral. Tetapkan rata-rata

```math
m=\frac1{b-a}\int_a^b f(x)\,dx\gt 0.
```

Terapkan tangen ke setiap $f(x)$, lalu integralkan:

```math
\begin{aligned}
\frac1{b-a}\int_a^b\ln f(x)\,dx
&\le \ln m+\frac1{(b-a)m}\int_a^b(f(x)-m)\,dx\\
&=\ln m.
\end{aligned}
```

Karena integral sisa terakhir nol, diperoleh ketaksamaan antara logaritma rata-rata dan rata-rata log. Ini bentuk Jensen untuk log dengan hipotesis yang jelas. Jika $f$ kontinu, kesamaan tepat saat $f$ konstan: pada titik yang menyimpang dari $m$, gap tangen positif dan kontinu memberi integral positif pada suatu lingkungan.

**Peringatan:** fungsi Riemann-integrabel positif tidak selalu membuat $\ln f$ Riemann-integrabel biasa. Contoh $f(x)=x$ pada $(0,1]$, $f(0)=1$. Fungsi $f$ positif dan Riemann-integrabel pada $[0,1]$, tetapi $\ln f$ tidak terbatas di dekat nol. Kita tidak boleh memakai integral Darboux biasa untuk $\ln f$ pada interval tersebut. Hipotesis tambahan seperti batas bawah positif menjaga integrabilitas komposisi; integral tak wajar ditangani pada Calculus II.

## 10.1 C.3 — Trigonometri melalui luas sektor

Kita telah mempelajari fungsi sinus dan kosinus melalui geometri unit circle dan limit geometris. Kita sekarang membangun ulang fungsi tersebut menggunakan integral, tanpa memakai turunan trig sebagai premis.

Definisikan bilangan $\pi_*$ sebagai luas lingkaran unit:

```math
\pi_*=2\int_{-1}^1\sqrt{1-t^2}\,dt.
```

Faktor dua menggandakan luas setengah lingkaran atas. Dengan definisi luas melalui integral, ini adalah luas lingkaran berjari-jari satu. Kita telah mengenal dari geometri bahwa luas lingkaran satuan adalah $\pi$, sehingga $\pi_*=\pi$; tanda bintang dipakai sejenak untuk menegaskan cara konstruksi.

Untuk $u\in[-1,1]$, titik pada setengah lingkaran atas adalah $(u,\sqrt{1-u^2})$. Tentukan luas sektor dari sumbu horizontal positif hingga arah titik tersebut:

```math
A(u)=\frac12u\sqrt{1-u^2}+\int_u^1\sqrt{1-t^2}\,dt.
```

Jika $u$ positif, suku pertama adalah luas segitiga dari asal dan garis vertikal di $u$, suku kedua luas di bawah lengkung dari $u$ sampai 1. Jika $u$ negatif, suku pertama negatif: segitiga harus dikurangkan dari daerah di bawah lengkung. Formula yang sama berlaku di kedua sisi nol. Semua integran terbatas dan kontinu pada interval ini.

### Menurunkan luas sektor

Untuk $-1\lt u\lt 1$, aturan hasil kali, rantai, dan FTC memberi

```math
\begin{aligned}
A'(u)
&=\frac12\left(\sqrt{1-u^2}
-\frac{u^2}{\sqrt{1-u^2}}\right)-\sqrt{1-u^2}\\
&=-\frac1{2\sqrt{1-u^2}}.
\end{aligned}
```

Turunan negatif pada interior, sehingga $A$ turun ketat. Ia kontinu sampai ujung, dengan $A(1)=0$, $A(-1)=\pi/2$.

Definisikan $B(u)=2A(u)$. Maka $B$ memetakan $[-1,1]$ turun ketat ke $[0,\pi]$, dan mempunyai invers kontinu $C$ dari $[0,\pi]$ ke $[-1,1]$.

Tetapkan

```math
C(\theta)=B^{-1}(\theta),\qquad
S(\theta)=\sqrt{1-C(\theta)^2}
\quad(0\le\theta\le\pi).
```

Parameter $\theta$ adalah dua kali luas sektor unit. Dalam geometri lingkaran, luas sektor dengan ukuran sudut $\theta$ radian adalah $\theta/2$. Hubungan proporsi ini dapat diperoleh dari partisi sudut-sudut yang sama oleh rotasi: sektor dengan sudut pecahan rasional dari putaran memiliki pecahan luas yang sama; kontinuitas ukuran ketika batas sektor bergerak memperluasnya ke sudut real. Jadi parameter tersebut cocok dengan ukuran radian yang kita gunakan pada Precalculus, tanpa memerlukan rumus turunan trig.

Dengan demikian $C=\cos$, $S=\sin$ pada setengah putaran atas.

### Turunan sinus dan kosinus dari invers

Karena $B'(u)=-1/\sqrt{1-u^2}$ taknol pada interior, teorema invers memberi

```math
C'(\theta)=\frac1{B'(C(\theta))}
=-\sqrt{1-C(\theta)^2}
=-S(\theta).
```

Untuk $0\lt \theta\lt \pi$, $S(\theta)\gt 0$, sehingga aturan rantai memberi

```math
S'(\theta)=\frac{-C(\theta)C'(\theta)}{\sqrt{1-C(\theta)^2}}
=C(\theta).
```

Tidak ada pembagian oleh nol pada dalil interior. Nilai di ujung: $C(0)=1,S(0)=0,C(\pi)=-1,S(\pi)=0$. Karena $A(0)=\pi/4$, $B(0)=\pi/2$, sehingga $C(\pi/2)=0,S(\pi/2)=1$.

### Memperluas fungsi ke seluruh real

Pada $[\pi,2\pi]$ definisikan

```math
C(\theta)=C(2\pi-\theta),\qquad
S(\theta)=-S(2\pi-\theta)
```

dengan ruas kanan menggunakan fungsi setengah putaran atas yang sudah didefinisikan. Kemudian perpanjang periodik dengan periode $2\pi$.

Pada interior interval, aturan rantai memeriksa $C'=-S$, $S'=C$ tetap berlaku. Di titik sambungan, kontinuitas kedua fungsi sudah ada dan limit turunan dari kedua sisi sama (misalnya $C'\to0,S'\to1$ dekat 0). Teorema perluasan turunan dari CI07 membuktikan turunan juga ada pada titik sambungan, dengan nilai tersebut.

Maka seluruh real memenuhi

```math
(\cos\theta)'=-\sin\theta,\qquad
(\sin\theta)'=\cos\theta.
```

Jadi hasil yang dulu dibuktikan lewat limit geometris dapat pula diperoleh dari integral luas.

### Identitas penjumlahan sebagai hasil diferensial

Ada jalan pemeriksaan tambahan. Tetapkan $\beta$ dan definisikan

```math
U(x)=C(x+\beta),\qquad
V(x)=C(x)C(\beta)-S(x)S(\beta).
```

Dari hukum turunan yang baru diperoleh, keduanya memenuhi $y''+y=0$ dan memiliki nilai awal serta turunan awal yang sama: $C(\beta)$ dan $-S(\beta)$. Keunikan solusi harmonik (CI06/08), dibuktikan melalui energi selisih, memberi $U=V$.

Identitas untuk sinus diperoleh dengan cara sama atau dengan menurunkan identitas kosinus. Jadi konstruksi integral tidak menghasilkan fungsi yang berbeda dari trig biasa.

### Arctan sebagai integral dan identitas pi

Karena turunan arctan $1/(1+t^2)$ dan $\arctan0=0$, FTC II memberi

```math
\int_0^x\frac{dt}{1+t^2}=\arctan x.
```

Pada $x=1$, cabang utama arctan memberi $\pi/4$. Maka

```math
\pi=4\int_0^1\frac{dt}{1+t^2}.
```

Rumus ini memberikan representasi $\pi$ yang berbeda dari luas lingkaran. Cara menghitung pendekatan $\pi$ melalui deret Leibniz dan batas galat khusus akan dilakukan dalam Calculus II. Kita tidak perlu mengasumsikan deret itu untuk membuktikan identitas integral.

## 10.1 C.4 — Antiturunan invers dan identitas luas

Misalkan $f$ kontinu dan naik ketat pada interval $[a,b]$. Fungsi $g=f^{-1}$ kontinu dan naik ketat pada $[f(a),f(b)]$. Ada identitas luas yang menghubungkan integral dari keduanya:

```math
\boxed{\int_a^b f(x)\,dx+
\int_{f(a)}^{f(b)}g(y)\,dy
=bf(b)-af(a).}
```

### Bukti dengan partisi, tidak memerlukan turunan invers

Ambil partisi $a=x_0\lt \cdots\lt x_n=b$ dan $y_i=f(x_i)$. Karena $f$ naik ketat, daftar $y_i$ membentuk partisi citra.

Jumlah bawah untuk $f$ pada partisi $x$ memakai nilai $y_{i-1}$; jumlah atas untuk $g$ pada partisi $y$ memakai nilai $x_i$.

Suku ke-$i$ dari kedua jumlah tersebut jika digabung ialah

```math
\begin{aligned}
y_{i-1}(x_i-x_{i-1})+x_i(y_i-y_{i-1})
&=x_iy_i-x_{i-1}y_{i-1}.
\end{aligned}
```

Penjumlahan semua suku berteleskop, jadi jumlah bawah dan atas gabungan tepat

```math
x_ny_n-x_0y_0=bf(b)-af(a).
```

Ketika mesh partisi $x$ menuju nol, mesh partisi $y$ juga menuju nol karena $f$ kontinu seragam pada interval tertutup. Kontinuitas $f,g$ memastikan jumlah Darboux masing-masing menuju integral. Ambil limit; identitas terbukti.

Bukti ini penting karena tidak mengasumsikan $f'$ atau $g'$ ada. Misalnya invers akar kubik dapat mempunyai arah vertikal di nol dan identitas luas masih berlaku.

### Contoh

Untuk $f(x)=x^3$ pada $[0,2]$, invers $g(y)=\sqrt[3]y$ pada $[0,8]$. Identitas memberi

```math
\int_0^8\sqrt[3]y\,dy
=2\cdot8-\int_0^2x^3\,dx
=16-4=12.
```

Hasil tersebut cocok dengan antiturunan $3y^{4/3}/4$.

### Bentuk antiturunan invers

Jika $F'=f$ pada interval, dan $g=f^{-1}$ diferensiabel pada domain citranya, definisikan

```math
G(y)=yg(y)-F(g(y)).
```

Aturan produk dan rantai memberi

```math
\begin{aligned}
G'(y)&=g(y)+yg'(y)-f(g(y))g'(y)\\
&=g(y)+yg'(y)-yg'(y)=g(y).
\end{aligned}
```

Jadi $G$ adalah antiturunan dari $g$. Rumus ini benar pada interval tempat syarat diferensiabilitas dan invers berlaku. Identitas luas sebelumnya mengizinkan hasil integral sekalipun invers tidak diferensiabel di beberapa titik.

Contoh: $f(x)=e^x$, $F(x)=e^x$, invers $g(y)=\ln y$, $y\gt 0$. Maka

```math
\int\ln y\,dy=y\ln y-y+C.
```

Periksa sendiri melalui turunan hasil. Metode integrasi parsial akan dibahas sistematis di Calculus II; contoh ini berasal dari identitas invers dan aturan produk.

### Ketaksamaan Young

William Henry Young adalah matematikawan yang namanya dipakai untuk ketaksamaan berikut. Untuk $f$ kontinu, naik ketat pada interval nonnegatif dari nol dan $f(0)=0$, misalkan $a\ge0$ berada dalam domain dan $b\ge0$ berada dalam citra. Jika $g=f^{-1}$, maka 

```math
\boxed{ab\le\int_0^a f(x)\,dx+\int_0^b g(y)\,dy}.
```

Kesamaan tepat ketika $b=f(a)$.

Bukti: letakkan $c=g(b)$, sehingga $f(c)=b$. Identitas luas pada $[0,c]$ memberi

```math
\int_0^c f+\int_0^b g=cb.
```

Maka selisih ruas kanan dan $ab$ ialah

```math
\int_c^a(f(x)-b)\,dx.
```

Jika $a\gt c$, integran positif pada $(c,a]$ dan integral positif. Jika $a\lt c$, integran negatif pada $[a,c)$ tetapi orientasi berbalik, sehingga integral juga positif. Jika $a=c$, integral nol. Kesamaan tepat ketika $a=c$, yaitu $b=f(a)$.

Untuk $f(x)=x^{p-1}$ pada $x\ge0$ dengan $p\gt 1$, invers $g(y)=y^{1/(p-1)}$. Tetapkan $q=p/(p-1)$, sehingga $1/p+1/q=1$. Perhitungan integral memberi

```math
ab\le\frac{a^p}{p}+\frac{b^q}{q}.
```

Ini adalah bentuk pangkat ketaksamaan Young; kesamaan saat $b=a^{p-1}$. Penggunaan lanjut pada norma dan Hölder integral akan ditempatkan sesuai prasyarat.

## Latihan bertingkat

1. Hitung luas antara $x^2$ dan $4$ pada $[-2,2]$.
2. Hitung luas antara $x^2-1$ dan $x$ pada $[-1,2]$; pisahkan tanda melalui akar perpotongan.
3. Hitung luas antara $x^3$ dan $x$ pada $[-1,1]$.
4. Dengan irisan horizontal, hitung luas antara $x=y^2$ dan $x=3y$ untuk $0\le y\le3$.
5. Hitung luas daerah yang dibatasi $y=x^2$ dan $y=4-x^2$.
6. Dua kurva $y=x^2$ dan $y=2x^2$ pada kuadran pertama; cari $k\gt 2$ sehingga kurva $y=kx^2$ membagi dua area vertikal/horizontal melalui kurva tengah seperti bagian C.1.
7. Dari definisi $L(x)=\int_1^x dt/t$, hitung $L'(4)$.
8. Buktikan $L(1/x)=-L(x)$ dari hukum produk.
9. Buktikan $L(x^n)=nL(x)$ untuk bilangan bulat negatif, tanpa memakai eksponensial.
10. Buktikan fungsi $L$ surjektif ke real menggunakan $L(3)\gt 0$.
11. Jika $L(a)=1,L(b)=2$, hitung $L(ab)$ dan $L(a/b)$.
12. Buktikan $L(1/4)=-2L(2)$.
13. Gunakan batas integral $1/2\le1/t\le1$ pada $[1,2]$ untuk membatasi $\ln2$.
14. Buktikan $\ln x\le x-1$ untuk $0\lt x\lt 1$ menggunakan orientasi integral.
15. Buktikan bila $G'(x)=1/x$ pada $(0,\infty)$ dan $G(1)=0$, maka $G=L$.
16. Untuk $f(x)=2+x$ pada $[0,2]$, temukan nilai rata-rata $m$ dan batas rata-rata $\ln f$ dari Jensen integral.
17. Beri contoh fungsi positif Riemann-integrabel yang logaritmanya tidak terbatas.
18. Hitung nilai $A(0),A(1),A(-1)$ untuk luas sektor unit.
19. Turunkan $A'(u)$ memakai FTC dan aturan hasil kali, untuk $|u|\lt 1$.
20. Gunakan $B=2A$ dan identitas $B(C(\theta))=\theta$ untuk mengungkap turunan $C$ melalui teorema invers.
21. Dari $S=\sqrt{1-C^2}$, turunkan $S'$ pada interior.
22. Buktikan bahwa definisi periodik sektor memberi turunan yang sama pada $\theta=\pi$ dari kedua sisi.
23. Hitung $\int_0^{\sqrt3}dt/(1+t^2)$.
24. Hitung $\int_0^1\sqrt[3]x\,dx$ menggunakan identitas integral invers.
25. Hitung $\int_1^4\sqrt y\,dy$ melalui invers $x^2$ pada $[1,2]$.
26. Untuk $f(x)=2x+3$ pada $[0,2]$, verifikasi identitas integral invers.
27. Hitung antiturunan $\arctan y$ memakai invers $f(x)=\tan x$ pada $(-\pi/2,\pi/2)$ dan antiturunan $F(x)=-\ln\cos x$.
28. Buktikan identitas Young untuk $f(x)=x^2$ pada $x\ge0$, menghitung kedua integral secara eksplisit.
29. Pada soal 28, apakah $a=2,b=4$ mencapai kesamaan?
30. Gunakan Young dengan $p=2$ untuk memperoleh $2ab\le a^2+b^2$. Beri contoh kesamaan.
31. Buktikan Young dengan $p=3,q=3/2$ dan tentukan kondisi kesamaannya.
32. Misalkan $f$ kontinu naik ketat tetapi tidak diferensiabel di satu titik. Apakah identitas integral invers tetap berlaku? Jelaskan.
33. Hitung $\int_{1}^{e}\ln x\,dx$ memakai antiturunan invers.
34. Buktikan antiturunan invers dengan diferensiasi langsung dari $G(y)=yg(y)-F(g(y))$.
35. Jelaskan mengapa rumus antiturunan invers berbentuk diferensial tidak langsung dapat diturunkan di titik $g'$ tidak ada, walaupun identitas luas mungkin berlaku.
36. Buktikan luas antara dua kurva kontinu tidak negatif dan nol tepat jika kedua fungsi sama di seluruh interval (anggap $a\lt b$).
37. Jika $f(x)\ge 2$ kontinu pada $[1,3]$, buktikan rata-rata $\ln f\le\ln$ rata-rata $f$ dan jelaskan syarat kesamaan.
38. Beri contoh fungsi tak konstan yang integralnya nol pada interval, tetapi luas geometris positif; hitung keduanya.
39. Dengan definisi integral log, buktikan $\int_a^{ab}dt/t=\ln b$ untuk $a,b\gt 0$ dan jelaskan orientasi ketika $b\lt 1$.
40. Buktikan dari FTC bahwa $\int_0^1(1+t^2)^{-1}\,dt=\pi/4$. Mengapa ini bukan deret Leibniz?

## Pembahasan latihan

**1.** Kurva atas 4 dan bawah $x^2$. Integral $[4x-x^3/3]_{-2}^2=32/3$.

**2.** Selisih $x^2-x-1$ berakar $r_-=(1-\sqrt5)/2$, $r_+=(1+\sqrt5)/2$, keduanya dalam interval. Antiturunan $F=x^3/3-x^2/2-x$. Luas $F(r_-)-F(-1)+F(r_-)-F(r_+)+F(2)-F(r_+)$. Dengan $r^2=r+1,r^3=2r+1$, $F(r)=-5r/6-1/6$. Maka $2[F(r_-)-F(r_+)]+F(2)-F(-1)=5\sqrt5/3-3/2$, nilai positif.

**3.** Pada $(0,1)$, $x\gt x^3$; pada $(-1,0)$, $x^3\gt x$. Simetri memberi luas $2\int_0^1(x-x^3)\,dx=1/2$.

**4.** $[3y^2/2-y^3/3]_0^3=27/2-9=9/2$.

**5.** Perpotongan $x^2=4-x^2$ memberi $x=\pm\sqrt2$. Luas $\int_{-\sqrt2}^{\sqrt2}(4-2x^2)\,dx=16\sqrt2/3$.

**6.** Luas vertikal $X^3/3$. Luas horizontal dari 0 hingga $2X^2$ ialah $(4/3)X^3(1-\sqrt{2/k})$. Samakan: $1=4(1-\sqrt{2/k})$, sehingga $\sqrt{2/k}=3/4$ dan $k=32/9$.

**7.** FTC I memberi $L'(4)=1/4$.

**8.** $0=L(1)=L(x\cdot1/x)=L(x)+L(1/x)$.

**9.** Untuk $n=-m$ dengan $m\gt 0$, $L(x^{-m})=L(1/x^m)=-L(x^m)=-mL(x)=nL(x)$.

**10.** Karena $L(3)=\int_1^3dt/t\gt 0$, $L(3^n)=nL(3)\to+\infty$ dan $L(3^{-n})\to-\infty$. Kontinuitas dan IVT memberi setiap nilai real.

**11.** $L(ab)=3$ dan $L(a/b)=1-2=-1$.

**12.** $L(1/4)=-L(4)=-L(2^2)=-2L(2)$.

**13.** Integralkan kedua batas selama interval panjang satu: $1/2\le\ln2\le1$ (sebenarnya ketat).

**14.** Pada $(x,1)$, $1/t\gt 1$. Maka $\ln x=-\int_x^1dt/t\lt -(1-x)=x-1$.

**15.** Turunan $G-L$ nol pada interval positif; MVT memberi konstanta, dan nilai di 1 nol.

**16.** $m=(1/2)\int_0^2(2+x)\,dx=(1/2)(4+2)=3$. Rata-rata $\ln f\le\ln3$ (ketat karena $f$ tidak konstan).

**17.** $f(x)=x$ bila $0\lt x\le1$, $f(0)=1$. Ia positif dan perubahan satu titik tidak merusak Riemann integrability, tetapi $\ln f(x)\to-\infty$ dekat nol.

**18.** $A(0)=\int_0^1\sqrt{1-t^2}\,dt=\pi/4$; $A(1)=0$; $A(-1)=\int_{-1}^1\sqrt{1-t^2}\,dt=\pi/2$.

**19.** Dari aturan hasil kali, turunan suku segitiga $\tfrac12(\sqrt{1-u^2}-u^2/\sqrt{1-u^2})$. FTC memberi turunan integral $-\sqrt{1-u^2}$. Gabungan adalah $-1/(2\sqrt{1-u^2})$.

**20.** $B'(u)=-1/\sqrt{1-u^2}$ pada interior. Jika $0\lt \theta\lt \pi$, $C'(\theta)=1/B'(C(\theta))=-\sqrt{1-C(\theta)^2}=-S(\theta)$.

**21.** $S'=-CC'/\sqrt{1-C^2}$, dan $C'=-S$, sehingga $S'=C$ karena $S\gt 0$.

**22.** Di kiri $\pi$, $C'=-S\to0,S'=C\to-1$. Definisi pantulan kanan membuat limit yang sama: $C'(\theta)=-C'(2\pi-\theta)=-S(\theta)$, $S'(\theta)=S'(2\pi-\theta)=C(\theta)$. Fungsi kontinu pada sambungan, dan teorema perluasan turunan memberi $C'(\pi)=0,S'(\pi)=-1$.

**23.** $\arctan\sqrt3-\arctan0=\pi/3$.

**24.** Identitas dengan $f(x)=x^3$ pada $[0,1]$ memberi $\int_0^1\sqrt[3]x\,dx=1-\int_0^1 x^3\,dx=3/4$.

**25.** Identitas memberi $\int_1^4\sqrt y\,dy=2\cdot4-1\cdot1-\int_1^2 x^2\,dx=7-7/3=14/3$.

**26.** $\int_0^2(2x+3)\,dx=10$. Invers $g(y)=(y-3)/2$ pada $[3,7]$; integral $\int_3^7(y-3)/2\,dy=4$. Jumlah 14 sama dengan $2\cdot7-0\cdot3$.

**27.** $G(y)=y\arctan y+\ln\cos(\arctan y)$. Pada cabang utama, $\cos(\arctan y)=1/\sqrt{1+y^2}\gt 0$. Maka

```math
\int\arctan y\,dy=y\arctan y-\frac12\ln(1+y^2)+C.
```

**28.** Invers $\sqrt y$, jadi identitas Young berbentuk $ab\le a^3/3+2b^{3/2}/3$, untuk $a,b\ge0$. Kesamaan $b=a^2$.

**29.** Ya, $b=4=a^2$. Ruas kanan $8/3+2(8)/3=8$, sama dengan $ab$.

**30.** $p=q=2$, jadi $ab\le(a^2+b^2)/2$. Kalikan 2. Kesamaan ketika $a=b$ untuk $a,b\ge0$; versi real sembarang juga benar dari $(a-b)^2\ge0$.

**31.** Dengan $p=3$, $q=3/2$, hasilnya sama seperti soal 28: $ab\le a^3/3+(2/3)b^{3/2}$, kesamaan saat $b=a^2$.

**32.** Ya, karena bukti partisi hanya memerlukan kontinuitas dan naik ketat agar invers kontinu dan mesh citra menuju nol. Tidak ada turunan yang digunakan.

**33.** $[x\ln x-x]_1^e=(e-e)-(0-1)=1$.

**34.** $G'=g+yg'-F'(g)g'=g+yg'-f(g)g'=g$, sebab $f(g(y))=y$.

**35.** Pembuktian turunan menggunakan $g'$ melalui aturan rantai dan produk. Jika $g'$ tidak ada, pembuktian tidak terpenuhi. Namun identitas partisi tidak memakai turunan, sehingga masih berlaku untuk invers kontinu monoton.

**36.** Integral $|f-g|$ tidak negatif. Jika $f-g$ tidak nol di suatu titik, kontinuitas menjamin nilai mutlak sedikitnya konstanta positif pada suatu interval kecil yang memiliki panjang positif. Maka integral positif. Jika identik nol, integral nol.

**37.** Karena $f\ge2$ kontinu, $\ln f$ kontinu. Pilih $m=\int_1^3 f/2\gt 0$. Ketaksamaan tangen $\ln f\le\ln m+(f-m)/m$ dan integrasi memberi hasil. Kesamaan iff $f$ konstan pada interval karena gap tangen hanya nol saat $f=m$.

**38.** $f(x)=x$ pada $[-1,1]$. Integral bertanda nol karena fungsi ganjil; luas $\int_{-1}^1|x|\,dx=1$.

**39.** FTC/hukum log memberi $\ln(ab)-\ln a=\ln b$. Bila $b\lt 1$, $ab\lt a$ sehingga integral berorientasi negatif, sesuai $\ln b\lt 0$.

**40.** Antiturunan arctan, sehingga $\arctan1-\arctan0=\pi/4$. Ini evaluasi integral tertutup; deret Leibniz memerlukan representasi deret atau identitas geometri dengan kontrol sisa, yang belum digunakan.

## Evaluasi bagian C

1. Hitung luas antara $y=x^2$ dan $y=1-x^2$.
2. Buktikan fungsi $L$ dari integral memiliki hukum produk melalui MVT.
3. Buktikan $L$ sama dengan logaritma prior CI06.
4. Gunakan definisi integral sektor untuk menghitung $B'(u)$.
5. Buktikan turunan kosinus dari teorema invers sektor.
6. Hitung $\int_0^1x^{1/4}\,dx$ melalui identitas invers dengan $f(x)=x^4$.
7. Cari antiturunan $\ln x$ melalui rumus invers.
8. Untuk $f(x)=x^3$, gunakan Young untuk mendapatkan ketaksamaan $ab\le a^4/4+3b^{4/3}/4$.
9. Beri penyangkal bila seseorang mencoba memakai rata-rata log untuk fungsi positif integrabel tanpa memeriksa integrabilitas log.
10. Jelaskan secara singkat bagaimana konstruksi trig integral tidak menjadi lingkaran pembuktian.

## Kunci evaluasi

**1.** Perpotongan $\pm1/\sqrt2$, selisih $1-2x^2$ nonnegatif di antaranya. Integral $2[x-2x^3/3]_0^{1/\sqrt2}=2\sqrt2/3$.

**2.** $H(x)=L(ax)-L(x)-L(a)$ memiliki turunan $a/(ax)-1/x=0$ dan $H(1)=0$. Maka $H=0$ di interval positif.

**3.** Keduanya memiliki turunan $1/x$ dan nilai nol di 1. MVT menunjukkan selisihnya konstan nol, sehingga sama.

**4.** $A'(u)=-1/(2\sqrt{1-u^2})$ berdasarkan FTC, hasil kali, dan rantai. Karena $B=2A$, turunannya $-1/\sqrt{1-u^2}$ pada interior.

**5.** Kosinus adalah invers $B$ pada $[0,\pi]$. Di interior rumus invers memberi $C'=-\sqrt{1-C^2}=-S$. Tidak memakai turunan trig sebagai premis.

**6.** $\int_0^1 x^{1/4}\,dx=1-\int_0^1x^4\,dx=1-1/5=4/5$.

**7.** $f=e^x,F=e^x,g=\ln y$. Maka $yg(y)-F(g(y))=y\ln y-y$ pada $y\gt 0$.

**8.** Invers $y^{1/3}$, kedua integral $a^4/4$ dan $3b^{4/3}/4$. Ketaksamaan Young memberi hasil untuk $a,b\ge0$; sama ketika $b=a^3$.

**9.** Fungsi $f(x)=x$ untuk $0\lt x\le1$, $f(0)=1$ positif dan Riemann-integrabel, tetapi $\ln f$ tidak terbatas. Jadi integral biasa dari log belum tersedia.

**10.** Definisikan luas sektor melalui integral dari akar kuadrat saja, hitung turunannya dengan FTC, definisikan kosinus sebagai invers dan sinus sebagai koordinat atas. Teorema inverse derivative serta aturan rantai memberi turunan trig. Kesetaraan dengan konstruksi geometris mengikuti proporsi luas sektor dan arah; tidak memakai rumus turunan trig.

**Gerbang:** minimal 32/40, dan pahami hipotesis integral biasa serta bukti invers. Jangan memakai hasil Taylor, integrasi tak wajar, atau teknik lanjut sebelum domain berikutnya.

## Catatan sumber

- R4 Michael Spivak, *Calculus*, Ch13 problems pp273–281 khususnya P21–22 pp276–277 (inverse area dan Young), Ch14 problems pp295–302 khususnya P14–18 pp298–299 (antiturunan invers, area biseksi, FTC), Ch12 P21 p242; Ch15 pp303–315 (konstruksi luas sektor), Ch18 pp339–351 dan P35–36 pp359 (log integral dan Jensen). Bagian aktual dibaca, bukti dan latihan ditulis baru.
- R3 Thompson–Gardner, *Calculus Made Easy*, XIX pp210–226 (area melalui integral) aktual dibaca. R7 Courant–Robbins, VIII §§5–6 pp436–452 (primitive/FTC, arctan dan log integral), OCR aktual tim. Deret log/Leibniz, integral tak wajar, panjang lengkung, polar area serta volume lanjut tidak diklaim menyeluruh dalam bab ini.

[Kembali ke peta Calculus I](README.md).
