# Bab 17.1 B — Perubahan koordinat, integral Gaussian dan pusat massa ruang

Integral banyak variabel memberi kita cara menjumlahkan besaran yang tersebar pada bidang atau ruang. Namun batas daerah dan bentuk fungsi kadang menjadi rumit dalam koordinat Kartesian.

Perubahan koordinat dapat menyederhanakan keduanya. Kita harus menyesuaikan unsur luas atau volume dengan determinan Jacobian; mengganti nama variabel saja tidak cukup.

## 6. Determinan Jacobian silindris dan sferis

### Faktor perubahan volume

Pada perubahan koordinat $C^1$ yang injektif dan memiliki invers mulus pada interior daerah yang sesuai, teorema perubahan variabel berbunyi

```math
\int_{T(D)} f(\mathbf x)\,d\mathbf x
=\int_D f(T(\mathbf u))|\det DT(\mathbf u)|\,d\mathbf u.
```

Kita memakai teorema ini untuk daerah reguler dan integran kontinu atau integrabel yang memenuhi kondisi perubahan variabel. Jika integran tidak terbatas, kita harus mengendalikan limit potongan yang diperlukan.

Nilai mutlak determinan penting. Determinan negatif menunjukkan pembalikan orientasi, sedangkan unsur volume adalah besaran nonnegatif.

Kata *Jacobian* merujuk pada Carl Gustav Jacob Jacobi. Matriks Jacobian merupakan turunan pemetaan perubahan koordinat; determinannya mengukur penskalaan volume lokal.

### Koordinat silindris

Gunakan

```math
x=r\cos\theta,\qquad y=r\sin\theta,\qquad z=z.
```

Matriks turunan terhadap urutan variabel $(r,\theta,z)$ adalah

```math
J=
\begin{pmatrix}
\cos\theta&-r\sin\theta&0\\
\sin\theta&r\cos\theta&0\\
0&0&1
\end{pmatrix}.
```

Determinannya

```math
\det J=r(\cos^2\theta+\sin^2\theta)=r.
```

Karena kita memilih $r\ge0$,

```math
\boxed{dV=r\,dr\,d\theta\,dz.}
```

Hal sama dapat dipahami secara geometri. Perubahan radial kecil memiliki panjang $dr$, perubahan sudut kecil memiliki panjang kira-kira $r\,d\theta$, dan perubahan tinggi memiliki panjang $dz$. Perkalian ketiganya menghasilkan faktor $r$.

Pada $r=0$, semua sudut menggambarkan sumbu yang sama, sehingga pemetaan tidak satu-ke-satu. Kita menerapkan perubahan variabel pada $r\gt 0$ dengan sebuah cabang sudut terbuka yang panjangnya tidak lebih dari $2\pi$. Untuk menghitung seluruh putaran, batas radial dan sambungan sudut dilengkapi melalui limit atau dengan menambahkan himpunan batas ber-volume nol. Ini sah bagi integran terbatas dan kontinu pada daerah yang dibahas.

### Contoh: volume di bawah paraboloid

Tentukan volume benda

```math
E=\{(x,y,z):0\le z\le9-x^2-y^2,\ x^2+y^2\le9\}.
```

Dalam koordinat silindris, $0\le r\le3$, $0\le\theta\le2\pi$, dan $0\le z\le9-r^2$.

```math
\begin{aligned}
V&=\int_0^{2\pi}\int_0^3\int_0^{9-r^2}r\,dz\,dr\,d\theta\\
&=2\pi\int_0^3 (9-r^2)r\,dr\\
&=\frac{81\pi}{2}.
\end{aligned}
```

Jika faktor $r$ dilupakan, hasil tidak lagi memiliki struktur penskalaan volume yang benar.

### Koordinat sferis

Gunakan konvensi yang sama seperti bab turunan:

```math
x=\rho\sin\varphi\cos\theta,\qquad
y=\rho\sin\varphi\sin\theta,\qquad z=\rho\cos\varphi.
```

Di sini $\rho\ge0$, azimut $\theta$ periodik modulo $2\pi$, dan $\varphi\in[0,\pi]$ adalah sudut dari sumbu $z$ positif.

Untuk urutan $(\rho,\varphi,\theta)$, tiga kolom Jacobian adalah

```math
\begin{aligned}
\mathbf v_\rho&=(\sin\varphi\cos\theta,\sin\varphi\sin\theta,\cos\varphi),\\
\mathbf v_\varphi&=\rho(\cos\varphi\cos\theta,\cos\varphi\sin\theta,-\sin\varphi),\\
\mathbf v_\theta&=\rho\sin\varphi(-\sin\theta,\cos\theta,0).
\end{aligned}
```

Ketiga kolom saling tegak lurus. Pada interior $\rho\gt 0$, $0\lt \varphi\lt \pi$, panjangnya berturut-turut $1,\rho,\rho\sin\varphi$.

Untuk tanda determinan, hasil kali silang arah satuan radial dengan arah kenaikan inklinasi memberi arah azimut positif. Jadi urutan $(\rho,\varphi,\theta)$ berorientasi positif dan

```math
\det J=\rho^2\sin\varphi.
```

Jika urutan dua sudut ditukar, tanda determinan menjadi negatif; faktor volume yang menggunakan nilai mutlak tetap sama.

```math
\boxed{dV=\rho^2\sin\varphi\,d\rho\,d\varphi\,d\theta,}
```

dengan makna bahwa kolom integrasi dan batas harus cocok dengan urutan integral iteratif yang digunakan.

Kepadatan koordinat menjadi nol pada $\rho=0$ atau pada kutub $\varphi=0,\pi$. Ini singularitas koordinat, bukan bukti bahwa sifat ruang fisik di kutub berubah. Sama seperti koordinat silindris, kita menggunakan interior chart dan kemudian melengkapi batas ber-volume nol.

### Contoh: volume bola dan bagian kerucut

Bola berjari-jari $R\gt 0$ memiliki batas $0\le\rho\le R$, $0\le\varphi\le\pi$, $0\le\theta\le2\pi$.

```math
V=\int_0^{2\pi}\int_0^\pi\int_0^R
\rho^2\sin\varphi\,d\rho\,d\varphi\,d\theta
=\frac{4\pi R^3}{3}.
```

Bila kita hanya mengambil bagian dalam kerucut dengan sudut puncak terhadap sumbu $z$ sebesar $\alpha$, $0\lt \alpha\le\pi$, batas $\varphi$ berubah menjadi $0\le\varphi\le\alpha$.

```math
V_{\rm bagian}=\frac{2\pi R^3}{3}(1-\cos\alpha).
```

Untuk $\alpha=\pi/2$ diperoleh volume setengah bola. Untuk $\alpha\to0$, volume menuju nol.

### Memilih koordinat berdasarkan daerah

Benda $x^2+y^2\le R^2$ dengan dua batas tinggi $z=g(r)$ dan $z=h(r)$ sering sederhana dalam silindris.

Benda antara dua bola berpusat sama, atau dibatasi oleh sudut terhadap sumbu, sering sederhana dalam sferis.

Namun sistem koordinat yang menyederhanakan permukaan belum tentu menyederhanakan semua batas. Sebuah kotak Kartesian biasanya lebih sulit dalam sferis. Mulailah dengan menggambarkan daerah dan menulis syarat setiap koordinat.

## 7. Transformasi linear, penskalaan volume dan ellipsoid

### Mengapa determinan konstan cukup?

Ambil matriks invertibel $A$ berukuran $n\times n$ dan transformasi affine

```math
T(\mathbf u)=A\mathbf u+\mathbf b.
```

Turunannya adalah $DT=A$. Translasi $\mathbf b$ tidak mengubah volume. Karena perubahan variabel memiliki faktor konstan,

```math
\operatorname{vol}(T(D))=|\det A|\operatorname{vol}(D).
```

Untuk transformasi linear, determinan dapat dihitung dari penskalaan volume paralelopiped. Teorema perubahan variabel memperluas hasil itu ke daerah yang lebih umum.

Syarat invertibel penting. Matriks singular mereduksi ruang ke subruang dengan dimensi lebih kecil; ia bukan perubahan koordinat berdimensi penuh.

### Ellipsoid

Ellipsoid dengan semisumbu $a,b,c\gt 0$ mempunyai persamaan

```math
\frac{x^2}{a^2}+\frac{y^2}{b^2}+\frac{z^2}{c^2}\le1.
```

Ambil $(x,y,z)=(au,bv,cw)$. Daerah baru adalah bola satuan $u^2+v^2+w^2\le1$. Matriks turunan diagonal dengan determinan $abc$.

```math
V=abc\frac{4\pi}{3}=\frac{4\pi abc}{3}.
```

Jika $b=c$, ini sama dengan hasil ellipsoid putar yang kita peroleh melalui irisan cakram. Tetapi bukti baru juga berlaku jika ketiga semisumbu berbeda.

### Silinder eliptik

Pertimbangkan benda

```math
E=\left\{(x,y,z):\frac{x^2}{a^2}+\frac{y^2}{b^2}\le1,
\ 0\le z\le h\right\}.
```

Dengan $x=au,y=bv,z=w$, determinan $ab$. Daerah baru silinder radius satu dan tinggi $h$. Maka $V=\pi abh$.

Bila integran juga bergantung pada posisi, ia harus diubah: misalnya $\int_E x^2\,dV$ menjadi $ab\int_{D} a^2u^2\,du\,dv\,dw$, bukan sekadar $ab$ dikali integral $u^2$.

### Contoh: jajaran genjang dengan batas miring

Daerah $D$ adalah citra persegi panjang $0\le u\le2,0\le v\le1$ di bawah transformasi

```math
x=u+2v,\qquad y=2u-v.
```

Determinan matriks $\begin{pmatrix}1&2\\2&-1\end{pmatrix}$ adalah $-5$. Maka luas $D$ adalah $5(2\cdot1)=10$.

Untuk menghitung $\iint_D (x+y)\,dA$, substitusi memberi $x+y=3u+v$ dan $dA=5\,du\,dv$.

```math
\iint_D(x+y)\,dA
=5\int_0^2\int_0^1(3u+v)\,dv\,du=35.
```

Tanda negatif determinan menunjukkan orientasi terbalik, bukan luas negatif.

### Transformasi yang melipat daerah

Sebuah contoh kegagalan injektivitas adalah pemetaan polar $T(r,\theta)=(r\cos\theta,r\sin\theta)$ dengan $0\lt r\lt R$ dan $0\lt \theta\lt 4\pi$. Hampir setiap titik cakram disapu dua kali.

Integral dari $r$ pada daerah parameter tersebut bernilai $2\pi R^2$, dua kali luas cakram. Ini bukan kesalahan Jacobian; kita salah memilih daerah parameter yang tidak satu-ke-satu.

Untuk luas geometris, batasi satu putaran. Bila dua bagian parameter menghasilkan permukaan atau daerah yang tumpang tindih, hitung gabungannya dengan benar atau pisahkan menjadi potongan yang tidak tumpang tindih.

## 8. Integral Gaussian melalui perubahan koordinat polar

### Masalah satu dimensi yang lebih mudah setelah digabungkan

Fungsi $e^{-x^2}$ tidak memiliki primitif elementer. Tetapi integral tak wajarnya pada garis real memiliki nilai eksak.

Definisikan integral berhingga

```math
I_R=\int_{-R}^{R}e^{-x^2}\,dx,\qquad R\gt 0.
```

Karena integran positif, $I_R$ meningkat terhadap $R$. Ia terbatas: jika $|x|\ge1$, maka $x^2\ge|x|$ dan $e^{-x^2}\le e^{-|x|}$. Jadi integral tak wajar ada dan berhingga.

Tetapi kita akan membuktikan nilainya menggunakan daerah berhingga, tanpa menukar dua integral tak wajar secara formal.

### Kuadrat integral dan persegi

Dengan Fubini untuk fungsi kontinu pada persegi panjang berhingga,

```math
I_R^2=\int_{-R}^R\int_{-R}^R e^{-(x^2+y^2)}\,dy\,dx.
```

Daerah ini adalah persegi $Q_R=[-R,R]^2$.

Definisikan cakram $D_R=\{(x,y):x^2+y^2\le R^2\}$. Kita memiliki inklusi

```math
D_R\subseteq Q_R\subseteq D_{\sqrt2R}.
```

Karena integran nonnegatif, integral menghormati inklusi tersebut:

```math
\iint_{D_R}e^{-(x^2+y^2)}\,dA
\le I_R^2
\le\iint_{D_{\sqrt2R}}e^{-(x^2+y^2)}\,dA.
```

Kita cukup menghitung integral pada cakram radius berhingga.

### Perhitungan polar

Pada cakram radius $S$, gunakan $x=r\cos\theta$, $y=r\sin\theta$ dan faktor luas $r$.

```math
\begin{aligned}
\iint_{D_S}e^{-(x^2+y^2)}\,dA
&=\int_0^{2\pi}\int_0^S e^{-r^2}r\,dr\,d\theta\\
&=2\pi\left[-\frac12e^{-r^2}\right]_0^S\\
&=\pi(1-e^{-S^2}).
\end{aligned}
```

Argumen di asal dan sambungan sudut tidak menjadi masalah untuk integran kontinu; batas berluas nol tidak berkontribusi.

Masukkan hasil ini pada dua sisi ketaksamaan:

```math
\pi(1-e^{-R^2})\le I_R^2\le\pi(1-e^{-2R^2}).
```

Kedua batas menuju $\pi$ ketika $R\to\infty$. Teorema apit memberi $I_R^2\to\pi$. Karena $I_R\gt 0$, limit $I_R=\sqrt\pi$.

Dengan simetri,

```math
\boxed{
\int_{-\infty}^\infty e^{-x^2}\,dx=\sqrt\pi,\qquad
\int_0^\infty e^{-x^2}\,dx=\frac{\sqrt\pi}{2}.
}
```

Kata *Gaussian* merujuk pada Carl Friedrich Gauss. Fungsi berbentuk eksponensial kuadrat negatif muncul dalam berbagai model, tetapi perhitungan di sini adalah identitas integral.

Hal yang penting secara analitis: kita menggunakan persegi dan cakram berhingga dahulu, lalu mengambil limit dengan ketaksamaan. Jadi tidak ada langkah yang hanya mengandaikan Fubini untuk integral tak wajar ganda.

### Skala dan pusat yang berubah

Untuk $a\gt 0$ dan $\mu\in\mathbb R$, substitusi $u=\sqrt a(x-\mu)$ pada potongan berhingga, lalu limit di kedua ujung, menghasilkan

```math
\int_{-\infty}^\infty e^{-a(x-\mu)^2}\,dx=\sqrt{\frac\pi a}.
```

Translasi $\mu$ tidak mengubah integral garis penuh. Penskalaan mengubahnya dengan faktor $1/\sqrt a$.

Jika $a=0$, integran konstan satu dan integral divergen. Jika $a\lt 0$, fungsi bertambah menuju tak hingga di kedua ujung; integral juga divergen. Karena itu syarat $a\gt 0$ esensial.

Contoh lain, jika $a,b\gt 0$, pada persegi panjang berhingga integrasi berulang memisahkan faktor. Ambil limit potongan:

```math
\int_{\mathbb R^2}e^{-ax^2-by^2}\,dx\,dy=\frac\pi{\sqrt{ab}}.
```

Di sini integral seluruh ruang dapat didefinisikan melalui limit persegi berpusat yang meningkat; karena fungsi positif, limit tidak menimbulkan pembatalan tanda. Transformasi linear $u=\sqrt a\,x$, $v=\sqrt b\,y$ memberi faktor yang sama, dengan daerah potongan perlu dibesarkan seiring limit.

### Hubungan dengan fungsi Gamma

Sebelumnya kita mendefinisikan fungsi Gamma untuk $s\gt 0$ melalui

```math
\Gamma(s)=\int_0^\infty t^{s-1}e^{-t}\,dt.
```

Ambil $s=1/2$, kemudian substitusi $t=x^2$ dengan $x\gt 0$. Pada batas potong $0\lt \varepsilon\lt T$,

```math
\int_\varepsilon^T t^{-1/2}e^{-t}\,dt
=2\int_{\sqrt\varepsilon}^{\sqrt T}e^{-x^2}\,dx.
```

Ambil limit $\varepsilon\to0^+$ dan $T\to\infty$. Konvergensi telah diketahui, maka

```math
\boxed{\Gamma(1/2)=\sqrt\pi.}
```

Dari rekursi $\Gamma(s+1)=s\Gamma(s)$,

```math
\Gamma(3/2)=\frac{\sqrt\pi}{2},\qquad
\Gamma(5/2)=\frac{3\sqrt\pi}{4}.
```

Secara umum untuk $n$ bilangan bulat nonnegatif,

```math
\Gamma(n+1/2)=\frac{(2n)!}{4^n n!}\sqrt\pi.
```

Rumus terakhir mengikuti induksi dengan perkalian faktor setengah bulat. Ia tidak perlu mengandaikan definisi faktorial untuk setiap bilangan real.

## 9. Massa, centroid dan irisan benda tiga dimensi

### Kepadatan massa sebagai bobot integral

Untuk benda padat $E$ dan rapat massa $\lambda(x,y,z)\ge0$ yang integrabel, massa total

```math
M=\iiint_E \lambda\,dV.
```

Dengan demikian unsur kecil $dV$ dikalikan densitas, menghasilkan unsur massa.

Momen pertama terhadap bidang-bidang koordinat:

```math
Q_x=\iiint_E x\lambda\,dV,\qquad
Q_y=\iiint_E y\lambda\,dV,\qquad
Q_z=\iiint_E z\lambda\,dV.
```

Notasi $Q_x$ menunjukkan komponen pertama dari vektor momen; secara geometris ia adalah momen terhadap bidang $x=0$.

Bila $M\gt 0$, pusat massa adalah

```math
(\bar x,\bar y,\bar z)=(Q_x/M,Q_y/M,Q_z/M).
```

Jika rapat massa konstan positif, faktor densitas membatalkan dan pusat massa menjadi centroid geometris. Jika benda berada antara bidang $a\le x\le b$, karena densitas nonnegatif, integrasi ketaksamaan $a\lambda\le x\lambda\le b\lambda$ memberi $a\le\bar x\le b$.

Satuan harus konsisten: apabila volume diukur dalam m³ dan densitas kg/m³, massa dalam kilogram, momen dalam kg m, dan koordinat pusat massa dalam meter.

### Contoh: setengah bola homogen

Ambil bagian atas bola berjari-jari $R$ dengan $z\ge0$, dan rapat massa satu.

Simetri terhadap $x\mapsto-x$ dan $y\mapsto-y$ memberi $Q_x=Q_y=0$. Volumenya $2\pi R^3/3$.

Hitung momen $z$ dengan sferis: $z=\rho\cos\varphi$, $\varphi\in[0,\pi/2]$.

```math
\begin{aligned}
Q_z
&=\int_0^{2\pi}\int_0^{\pi/2}\int_0^R
\rho^3\cos\varphi\sin\varphi\,d\rho\,d\varphi\,d\theta\\
&=2\pi\frac{R^4}4\frac12=\frac{\pi R^4}4.
\end{aligned}
```

Maka $\bar z=(\pi R^4/4)/(2\pi R^3/3)=3R/8$. Ini centroid setengah bola **padat**, bukan centroid selimut bola berongga.

### Contoh: silinder dengan densitas berubah sepanjang tinggi

Silinder berjari-jari $R$ dan tinggi $H$ mempunyai densitas $\lambda(z)=c(1+z/H)$, $c\gt 0$.

Dengan silindris, integral radial dan sudut menghasilkan luas alas $\pi R^2$.

```math
M=c\pi R^2\int_0^H(1+z/H)\,dz
=\frac32c\pi R^2 H.
```

Momen tinggi

```math
Q_z=c\pi R^2\int_0^H z(1+z/H)\,dz
=\frac56c\pi R^2H^2.
```

Karena itu $\bar z=5H/9$. Pusat massa sedikit lebih tinggi dibandingkan titik tengah, sesuai densitas yang meningkat ke atas.

### Momen inersia sebagai integral berbobot

Untuk sumbu $z$, jarak tegak lurus unsur massa ke sumbu adalah $r=\sqrt{x^2+y^2}$. Momen inersia terhadap sumbu tersebut didefinisikan

```math
I_z=\iiint_E (x^2+y^2)\lambda\,dV.
```

Satuannya kg m², berbeda dari momen pertama.

Untuk silinder homogen rapat massa $c$, radius $R$, tinggi $H$, koordinat silindris memberi

```math
I_z=c\int_0^H\int_0^{2\pi}\int_0^R r^3\,dr\,d\theta\,dz
=\frac12 c\pi H R^4=\frac12 MR^2.
```

Faktor $r^3$ muncul dari jarak kuadrat $r^2$ dikali Jacobian $r$. Bila kita melupakan salah satunya, dimensi hasil menjadi salah.

### Irisan dua silinder berjari-jari sama

Ambil dua silinder tegak lurus, dengan daerah perpotongan

```math
E=\{(x,y,z):x^2+z^2\le R^2,\ y^2+z^2\le R^2\}.
```

Untuk setiap $-R\le z\le R$, kedua koordinat $x,y$ masing-masing berada pada interval $[-\sqrt{R^2-z^2},\sqrt{R^2-z^2}]$.

Maka volume perpotongan dapat ditulis sebagai integral tiga tingkat:

```math
V=\int_{-R}^R\int_{-\sqrt{R^2-z^2}}^{\sqrt{R^2-z^2}}
\int_{-\sqrt{R^2-z^2}}^{\sqrt{R^2-z^2}}dx\,dy\,dz.
```

Integral dua koordinat dalam memberikan luas persegi $4(R^2-z^2)$. Maka $V=16R^3/3$ sebagaimana metode irisan satu variabel.

Karena simetris terhadap refleksi masing-masing koordinat, pusat massa homogen adalah asal. Untuk densitas yang tidak simetris, kesimpulan centroid tidak dapat diwarisi begitu saja.

### Irisan dengan transformasi berbeda

Jika kedua radius tidak sama, misalkan $R\lt S$, kondisi $x^2+z^2\le R^2$ dan $y^2+z^2\le S^2$ menghasilkan irisan persegi panjang pada setiap $|z|\le R$. Volumenya

```math
V=4\int_{-R}^R\sqrt{R^2-z^2}\sqrt{S^2-z^2}\,dz.
```

Umumnya integral ini tidak sesederhana kasus radius sama. Menulis batas yang benar sudah merupakan kemajuan penting, meskipun belum menemukan ekspresi elementer.

Ada hubungan lain dengan penskalaan linear. Ambil benda irisan radius satu di koordinat $(u,v,w)$, lalu transformasikan $x=au,y=bv,z=cw$ dengan $a,b,c\gt 0$. Batas baru adalah $x^2/a^2+z^2/c^2\le1$ dan $y^2/b^2+z^2/c^2\le1$. Volume menjadi $16abc/3$, karena determinannya $abc$.

Perhatikan bahwa penskalaan umum ini menghasilkan dua silinder eliptik, bukan dua silinder bundar berjari-jari berbeda. Kita tidak boleh mengganti satu dengan lainnya tanpa memeriksa persamaan batas.

Dari sudut epistemologi, yaitu kajian tentang dasar pengetahuan dan pembuktian, perhitungan integral banyak variabel yang sah memerlukan tiga hal: domain yang benar, faktor Jacobian yang benar, dan hipotesis yang memungkinkan perubahan variabel atau pertukaran integrasi. Nilai numerik sederhana bukan bukti bahwa ketiga syarat telah dipenuhi.

## Latihan bertahap

Nyatakan urutan integral dan faktor Jacobian. Tulis batas daerah melalui syarat koordinat sebelum menghitung.


1. Turunkan determinan Jacobian silindris dari matriks yang diberikan.
2. Jelaskan mengapa faktor volume silindris harus $r$ dan bukan $r^2$.
3. Tentukan batas silindris untuk silinder berjari-jari 2 dan tinggi 5 mulai $z=0$.
4. Hitung volume silinder soal 3 dengan integral tiga tingkat.
5. Hitung volume benda $0\le z\le4-r^2$ dalam koordinat silindris.
6. Hitung volume cincin silinder $1\le r\le3$, $0\le z\le2$, satu putaran penuh.
7. Hitung volume daerah $r\le2$, $0\le z\le r$.
8. Hitung $\iiint_E (x^2+y^2)\,dV$ pada silinder radius 2 dan tinggi 3.
9. Tentukan panjang ketiga vektor turunan sferis terhadap $\rho,\varphi,\theta$.
10. Jelaskan mengapa determinan sferis berubah tanda bila urutan kedua sudut ditukar, tetapi faktor volume tetap.
11. Hitung volume bola radius 2 melalui integral sferis.
12. Hitung volume kulit bola padat antara $\rho=1$ dan $\rho=3$.
13. Hitung volume bagian bola radius 3 pada $0\le\varphi\le\pi/3$ dan $0\le\theta\le2\pi$.
14. Hitung volume bagian bola radius 2 pada oktan positif $x,y,z\ge0$.
15. Hitung $\iiint_{\rho\le2}(x^2+y^2+z^2)\,dV$.
16. Jelaskan singularitas koordinat sferis pada $\varphi=0,\pi$.
17. Hitung faktor volume untuk transformasi $(x,y,z)=(2u,3v,4w)$.
18. Hitung volume ellipsoid semisumbu 2, 3, dan 4.
19. Hitung volume ellipsoid semisumbu 1, 2, dan 5.
20. Hitung volume silinder eliptik semisumbu alas 3, 2 dan tinggi 5.
21. Hitung luas jajaran genjang dari citra persegi satuan oleh $(x,y)=(2u+v,u-v)$.
22. Hitung $\iint_D y\,dA$ untuk daerah pada soal 21.
23. Jika transformasi linear tiga dimensi memiliki determinan $-7$ dan daerah asal bervolume 4, tentukan volume citra.
24. Jika transformasi $(u,v,w)\mapsto(u,v,0)$ memiliki determinan nol, apakah ia perubahan koordinat volume tiga dimensi? Jelaskan.
25. Jelaskan kesalahan menggunakan $0\lt \theta\lt 4\pi$ pada integral luas cakram penuh.
26. Buktikan $D_R\subseteq[-R,R]^2\subseteq D_{\sqrt2R}$.
27. Hitung $\iint_{x^2+y^2\le1}e^{-(x^2+y^2)}\,dA$.
28. Hitung integral Gaussian bidang pada cakram radius $2$.
29. Tulis batas bawah dan atas $I_R^2$ dari metode cakram-persegi.
30. Buktikan $\int_{-\infty}^{\infty}e^{-x^2}dx$ konvergen dengan perbandingan eksponensial di ujung.
31. Hitung $\int_0^\infty e^{-4x^2}\,dx$.
32. Hitung $\int_{-\infty}^\infty e^{-9(x-2)^2}\,dx$.
33. Jelaskan mengapa $\int_{-\infty}^{\infty}e^{x^2}\,dx$ divergen.
34. Hitung $\int_{\mathbb R^2} e^{-4x^2-9y^2}\,dA$.
35. Hitung $\Gamma(1/2)$ dengan substitusi $t=x^2$.
36. Hitung $\Gamma(7/2)$ melalui rekursi.
37. Tunjukkan formula umum $\Gamma(n+1/2)$ melalui induksi.
38. Silinder homogen radius 1 tinggi 4 dengan densitas 3 kg/m³. Hitung massa.
39. Tentukan pusat massa silinder soal 38 jika dasar pada $z=0$.
40. Hitung pusat massa setengah bola homogen berjari-jari 8 dengan $z\ge0$.
41. Hitung massa setengah bola radius 3 dengan densitas konstan 2.
42. Hitung momen $Q_z$ setengah bola soal 41.
43. Silinder radius 2 tinggi 3, densitas $\lambda(z)=1+z/3$. Hitung massa.
44. Tentukan koordinat tinggi pusat massa soal 43.
45. Hitung momen inersia terhadap sumbu $z$ untuk silinder homogen radius 3, tinggi 2, densitas 2.
46. Verifikasi $I_z=MR^2/2$ bagi soal 45.
47. Hitung volume irisan dua silinder radius 2 dengan sumbu saling tegak lurus melalui integral tiga tingkat.
48. Hitung volume irisan dua silinder radius 5.
49. Jelaskan mengapa centroid homogen benda pada soal 47 adalah asal.
50. Untuk irisan dua silinder radius 1 dan 2, tulis integral satu variabel yang sesuai (tidak perlu menemukan primitifnya).
51. Hitung volume irisan dua silinder eliptik $x^2/4+z^2/9\le1$, $y^2/16+z^2/9\le1$ melalui penskalaan.
52. Pada benda soal 51 berdensitas konstan 2, tentukan massa dan pusat massa.
53. Beri contoh alasan simetri tidak dapat langsung menentukan pusat massa bila densitas berubah secara tidak simetris.
54. Jika massa positif tersebar pada $2\le z\le5$, buktikan $2\le\bar z\le5$.
55. Tentukan satuan momen pertama $Q_z$ dan momen inersia $I_z$ jika panjang meter dan massa kilogram.
56. Jelaskan mengapa pembuktian Gaussian tidak memerlukan pertukaran dua integral tak wajar secara langsung.

## Pembahasan latihan

1. Matriks turunannya $\begin{pmatrix}\cos\theta&-r\sin\theta&0\\\sin\theta&r\cos\theta&0\\0&0&1\end{pmatrix}$. Determinan $r\cos^2\theta+r\sin^2\theta=r$.
2. Arah radial berskala satu, sudut berskala $r$, dan tinggi berskala satu. Karena hanya satu skala sudut melibatkan radius, hasilnya $r$.
3. $0\le r\le2$, $0\le\theta\le2\pi$, $0\le z\le5$.
4. $\int_0^{2\pi}\int_0^2\int_0^5 r\,dz\,dr\,d\theta=20\pi$.
5. Agar batas atas tinggi nonnegatif, $0\le r\le2$. Volume $2\pi\int_0^2(4-r^2)r\,dr=8\pi$.
6. $2\pi\int_1^3 2r\,dr=16\pi$.
7. $2\pi\int_0^2r^2\,dr=16\pi/3$.
8. Integran menjadi $r^2$, faktor volume $r$. Hasil $2\pi\cdot3\int_0^2r^3\,dr=24\pi$.
9. Panjang kolom radial satu; kolom inklinasi $\rho$; kolom azimut $\rho\sin\varphi$ untuk $\varphi\in[0,\pi]$.
10. Determinan berubah tanda ketika dua kolom ditukar. Faktor volume menggunakan nilai mutlak, sehingga hasil tidak berubah.
11. $\int_0^{2\pi}d\theta\int_0^\pi\sin\varphi\,d\varphi\int_0^2\rho^2\,d\rho=32\pi/3$.
12. $(4\pi/3)(3^3-1^3)=104\pi/3$.
13. $(2\pi/3)(3^3)(1-\cos(\pi/3))=9\pi$.
14. Oktan positif memiliki $\theta\in[0,\pi/2]$ dan $\varphi\in[0,\pi/2]$. Integral $(\pi/2)(1)(8/3)=4\pi/3$.
15. Integran $\rho^2$, faktor volume $\rho^2\sin\varphi$. Hasil $4\pi\int_0^2\rho^4d\rho=128\pi/5$.
16. Pada kutub utara atau selatan, $\sin\varphi=0$, sehingga proyeksi pada bidang $xy$ nol. Semua nilai azimut menggambarkan titik sama dan kolom azimut Jacobian nol.
17. Determinan $2\cdot3\cdot4=24$.
18. $4\pi(2)(3)(4)/3=32\pi$.
19. $4\pi(1)(2)(5)/3=40\pi/3$.
20. $\pi(3)(2)(5)=30\pi$.
21. Determinan $-3$, faktor luas $3$, luas daerah asal satu. Luas citra $3$.
22. $y=u-v$. Integral $3\int_0^1\int_0^1(u-v)\,dv\,du=0$.
23. $|-7|\cdot4=28$. Tanda negatif menunjukkan pembalikan orientasi, bukan volume bertanda.
24. Tidak. Seluruh citra berada di bidang $z=0$ dan transformasi tidak memiliki invers tiga dimensi.
25. Azimut sepanjang $4\pi$ melewati setiap titik selain asal dan sambungan dua kali. Integral $r$ akan menghasilkan dua kali luas geometris.
26. Jika $x^2+y^2\le R^2$, maka masing-masing $|x|,|y|\le R$. Jika $|x|,|y|\le R$, maka $x^2+y^2\le2R^2$. Kedua inklusi terbukti.
27. $\pi(1-e^{-1})$.
28. $\pi(1-e^{-4})$.
29. $\pi(1-e^{-R^2})\le I_R^2\le\pi(1-e^{-2R^2})$.
30. Untuk $|x|\ge1$, $e^{-x^2}\le e^{-|x|}$, dan integral pembatas di kedua ekor berhingga. Fungsi awal kontinu pada $[-1,1]$.
31. Substitusi $u=2x$ memberi $\frac12(\sqrt\pi/2)=\sqrt\pi/4$.
32. Substitusi $u=3(x-2)$ memberi faktor $1/3$ dan garis real tetap seluruh garis ketika limit diambil. Hasil $\sqrt\pi/3$.
33. Untuk semua real $x$, $e^{x^2}\ge1$. Integral garis penuh dari satu divergen.
34. Produk $\sqrt{\pi/4}\sqrt{\pi/9}=\pi/6$.
35. Pada potongan hingga, $t=x^2$ mengubah $t^{-1/2}e^{-t}dt$ menjadi $2e^{-x^2}dx$. Ambil limit; hasil $2(\sqrt\pi/2)=\sqrt\pi$.
36. $\Gamma(7/2)=(5/2)(3/2)(1/2)\sqrt\pi=15\sqrt\pi/8$.
37. Untuk $n=0$, formula $0!/(4^0 0!)\sqrt\pi=\sqrt\pi$. Jika sah untuk $n$, rekursi mengalikan hasil dengan $n+1/2=(2n+1)/2$. Pemeriksaan faktorial menunjukkan $\frac{(2n+2)!}{4^{n+1}(n+1)!}/\frac{(2n)!}{4^nn!}=(2n+1)/2$. Maka formula sah untuk $n+1$.
38. Volume $4\pi$, densitas 3, massa $12\pi$ kg.
39. Simetri sekitar sumbu memberi $\bar x=\bar y=0$. Homogen terhadap tinggi memberi $\bar z=4/2=2$. Pusat $(0,0,2)$.
40. Pusat $(0,0,3R/8)=(0,0,3)$.
41. Volume $2\pi(27)/3=18\pi$. Massa $36\pi$.
42. Momen homogen densitas 1 adalah $\pi R^4/4=81\pi/4$. Kalikan densitas 2, hasil $81\pi/2$.
43. Luas alas $4\pi$. Massa $4\pi\int_0^3(1+z/3)dz=18\pi$.
44. Formula $\bar z=5H/9$ memberi $5/3$.
45. $I_z=(1/2)c\pi H R^4=(1/2)(2)\pi(2)(81)=162\pi$.
46. Massa $c\pi R^2H=2\pi(9)(2)=36\pi$. Maka $MR^2/2=36\pi(9)/2=162\pi$.
47. Pada setiap $|z|\le2$, batas dua koordinat $\pm\sqrt{4-z^2}$. Integral dalam memberi $4(4-z^2)$. Volume $\int_{-2}^2 4(4-z^2)dz=128/3$.
48. $16(5^3)/3=2000/3$.
49. Daerah invariant terhadap refleksi setiap koordinat dan densitas konstan. Dalam integral momen $x$, substansi pada $x$ dan $-x$ membatalkan, dan demikian juga untuk momen $y,z$. Semua momen nol.
50. $4\int_{-1}^{1}\sqrt{1-z^2}\sqrt{4-z^2}\,dz$.
51. Penskalaan $x=2u,y=4v,z=3w$ mengubah batas menjadi irisan radius satu. Faktor volume $24$. Hasil $24(16/3)=128$.
52. Massa $2\cdot128=256$. Karena transformasi diagonal mempertahankan simetri koordinat dan densitas konstan, pusat massa asal.
53. Misalnya silinder simetris secara geometri terhadap tinggi tengah, tetapi densitas $1+z/H$ lebih besar di bagian atas. Pusat massa bergeser ke $5H/9$, bukan $H/2$.
54. $2\lambda\le z\lambda\le5\lambda$. Integrasi memberi $2M\le Q_z\le5M$. Karena $M\gt 0$, bagi dengan $M$.
55. Momen pertama kg m; momen inersia kg m².
56. Fubini diterapkan hanya pada persegi berhingga, tempat integran kontinu. Perbandingan inklusi cakram-persegi memberi dua batas konvergen yang sama. Limit integral tak wajar kemudian diperoleh melalui apitan.

## Evaluasi mandiri

Setiap soal bernilai empat poin. Batas daerah, faktor Jacobian, dan perubahan variabel harus jelas. Gunakan estimasi bertanda benar pada integral tak wajar.

1. Hitung volume benda di atas cakram $x^2+y^2\le4$, dengan $0\le z\le4-x^2-y^2$, melalui koordinat silindris.
2. Turunkan determinan sferis dengan kolom berurutan $(\rho,\varphi,\theta)$, lalu hitung volume bagian bola radius 4 di dalam kerucut dengan sudut inklinasi $\varphi\le\pi/4$.
3. Hitung volume ellipsoid $x^2/9+y^2/4+z^2/16\le1$ melalui transformasi linear.
4. Daerah $D$ adalah citra persegi satuan $0\le u,v\le1$ di bawah $x=3u+v,\ y=u-2v$. Hitung $\iint_D(2x-y)\,dA$.
5. Buktikan nilai integral Gaussian $\int_{-\infty}^\infty e^{-x^2}\,dx$ melalui cakram dan persegi berhingga.
6. Hitung $\int_{\mathbb R} e^{-16(x-3)^2}dx$ dan $\Gamma(9/2)$.
7. Untuk setengah bola padat radius 6 dan densitas konstan 3, hitung massa dan pusat massa.
8. Silinder berjari-jari 2 dan tinggi 6 memiliki densitas $\lambda(z)=2+z/3$. Hitung massa dan koordinat $\bar z$.
9. Hitung momen inersia terhadap sumbu $z$ untuk silinder homogen radius 2, tinggi 4 dan densitas 5, melalui integral silindris.
10. Hitung volume benda irisan $x^2/9+z^2/4\le1$, $y^2/25+z^2/4\le1$ melalui penskalaan linear dan jelaskan pusat massa homogen.

## Pembahasan evaluasi

**1.** Batas $0\le r\le2$, $0\le\theta\le2\pi$, $0\le z\le4-r^2$. Maka

```math
V=\int_0^{2\pi}\int_0^2\int_0^{4-r^2}r\,dz\,dr\,d\theta
=2\pi\int_0^2(4-r^2)r\,dr=8\pi.
```

**2.** Untuk urutan $(\rho,\varphi,\theta)$, kolom Jacobian saling tegak lurus dan mempunyai panjang $1,\rho,\rho\sin\varphi$ pada interior. Orientasi positif karena arah radial silang arah inklinasi menghasilkan arah azimut. Determinan $\rho^2\sin\varphi$.

Volume bagian kerucut dalam bola:

```math
V=\int_0^{2\pi}\int_0^{\pi/4}\int_0^4\rho^2\sin\varphi\,d\rho\,d\varphi\,d\theta
=\frac{128\pi}3(1-\sqrt2/2).
```

**3.** Penskalaan $x=3u,y=2v,z=4w$ mengubah ellipsoid menjadi bola satuan. Determinan $3\cdot2\cdot4=24$, sehingga volume $24(4\pi/3)=32\pi$.

**4.** Matriks $\begin{pmatrix}3&1\\1&-2\end{pmatrix}$ memiliki determinan $-7$. Faktor luas 7. Integran $2x-y=6u+2v-u+2v=5u+4v$. Maka

```math
\iint_D(2x-y)\,dA=7\int_0^1\int_0^1(5u+4v)\,dv\,du
=7(5/2+2)=63/2.
```

**5.** Misalkan $I_R=\int_{-R}^R e^{-x^2}dx$. Fubini pada persegi $Q_R$ memberi $I_R^2=\iint_{Q_R}e^{-(x^2+y^2)}\,dA$. Inklusi $D_R\subseteq Q_R\subseteq D_{\sqrt2R}$ serta integran nonnegatif menghasilkan batas dari dua integral cakram. Dalam polar, integral cakram radius $S$ adalah

```math
2\pi\int_0^S e^{-r^2}r\,dr=\pi(1-e^{-S^2}).
```

Akibatnya $\pi(1-e^{-R^2})\le I_R^2\le\pi(1-e^{-2R^2})$. Kedua sisi menuju $\pi$. Dengan $I_R\gt 0$, limit $I_R=\sqrt\pi$. Karena simetri dan integrabilitas kedua ekor, ini sama dengan integral garis penuh.

**6.** Substitusi $u=4(x-3)$ memberi faktor $1/4$, sehingga integral $\sqrt\pi/4$. Rekursi Gamma dari $\Gamma(1/2)=\sqrt\pi$ memberi

```math
\Gamma(9/2)=(7/2)(5/2)(3/2)(1/2)\sqrt\pi
=\frac{105\sqrt\pi}{16}.
```

**7.** Volume setengah bola $2\pi(6^3)/3=144\pi$, jadi massa $3(144\pi)=432\pi$. Simetri memberi $\bar x=\bar y=0$. Momen $z$ untuk densitas konstan $c$ ialah $c\pi R^4/4$, sehingga $\bar z=3R/8=9/4$. Pusat massa $(0,0,9/4)$.

**8.** Luas alas $4\pi$. Densitas $\lambda=2(1+z/6)$. Massa

```math
M=4\pi\int_0^6(2+z/3)\,dz=72\pi.
```

Momen tinggi $Q_z=4\pi\int_0^6 z(2+z/3)\,dz=240\pi$. Maka $\bar z=240/72=10/3$, dan pusat massa $(0,0,10/3)$.

**9.** Jarak kuadrat ke sumbu $z$ ialah $r^2$. Dengan $\lambda=5$,

```math
I_z=5\int_0^4\int_0^{2\pi}\int_0^2 r^3\,dr\,d\theta\,dz
=5\cdot4\cdot2\pi\cdot4=160\pi.
```

Satuan momen inersia ialah kg m² bila satuan panjang meter dan densitas kg/m³.

**10.** Ambil $x=3u,y=5v,z=2w$. Daerah menjadi irisan silinder satuan $u^2+w^2\le1$ dan $v^2+w^2\le1$. Volumenya $16/3$, faktor determinan $3\cdot5\cdot2=30$, maka volume akhir $160$. Daerah simetris terhadap ketiga refleksi koordinat, sehingga seluruh momen pertama nol untuk densitas homogen. Pusat massa di asal.

### Kriteria penguasaan

Target minimal $32/40$. Ulangi soal 1–4 bila batas variabel atau faktor Jacobian masih tertukar. Soal 5–6 menuntut alasan limit tak wajar yang sah. Ulangi soal 7–10 jika kepadatan, momen pertama, momen inersia, dan volume belum dapat dibedakan.

## Referensi dan audit cakupan

R5b Philip Korman, *Lectures on Linear Algebra and its Applications*, revisi 20 Agustus 2023, §7.2 hlm. 263–268, untuk aturan rantai Jacobian, faktor determinan perubahan luas dan volume, koordinat polar/silindris/sferis, dan transformasi linear ellipsoid atau daerah bersisi miring. Sumber resmi: https://homepages.uc.edu/~kormanp/Text1.pdf.

R6 Mark Zegarelli, *Calculus II For Dummies* (2008), Bab 14 hlm. 307–330, untuk koordinat ruang dan integral berulang, khususnya hlm. 323–330 untuk integral ganda dan tiga variabel. R4 Michael Spivak, *Calculus*, edisi keempat (2008), Bab 19 hlm. 388–408, terutama hlm. 394–398 mengenai Gamma dan integral Gaussian (di sana menggunakan pendekatan Wallis), serta Lampiran hlm. 402–408 mengenai volume ellipsoid dan irisan silinder.

Bukti Gaussian melalui apitan persegi dan cakram disajikan sebagai alternatif perubahan variabel dua dimensi, dengan semua integral awal berhingga. Contoh kerapatan, pusat massa dan momen inersia merupakan pengembangan matematis dari integral berbobot. Semua latihan baru. Geometri diferensial permukaan umum ditangani pada bab selanjutnya.
