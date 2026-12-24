# Bab 10.1 D — Persamaan integral, kondisi awal dan verifikasi

Integral tidak hanya berguna untuk luas. Ia memungkinkan kita menyatakan nilai fungsi sebagai nilai awal ditambah akumulasi perubahan. Dalam banyak model, laju perubahan sendiri bergantung pada nilai yang belum diketahui. Persamaan integral dan diferensial memberi dua cara untuk menyatakan ketergantungan tersebut.

## 10.1 D.1 — Dari persamaan diferensial ke persamaan integral

Jika $y$ diferensiabel pada interval yang memuat $a$, dengan $y'$ kontinu dan

```math
y'(x)=g(x),\qquad y(a)=y_0,
```

maka FTC II memberi

```math
y(x)=y_0+\int_a^x g(t)\,dt.
```

Sebaliknya, apabila $g$ kontinu, ruas kanan diferensiabel menurut FTC I, turunannya $g(x)$, dan di $x=a$ integral nol. Jadi persamaan integral ini setara dengan persamaan diferensial dan nilai awal.

Bila laju bergantung pada $y$, misalnya

```math
y'(x)=F(x,y(x)),\qquad y(a)=y_0,
```

dan fungsi komposit $F(x,y(x))$ kontinu, kita dapat menulis

```math
y(x)=y_0+\int_a^x F(t,y(t))\,dt.
```

Ini disebut persamaan integral, sebab fungsi yang dicari muncul di dalam integral. Rumus tersebut tidak otomatis memberi bentuk eksplisit solusi.

Sebaliknya, jika $y$ kontinu dan ruas kanan terintegral dengan integran kontinu, FTC menunjukkan bahwa setiap solusi persamaan integral adalah solusi diferensial dari masalah nilai awal.

**Batas:** kita membuktikan ekuivalensi dengan asumsi kontinuitas yang sesuai. Teorema keberadaan dan keunikan umum untuk semua fungsi $F$ memerlukan materi ODE yang lebih lanjut.

### Contoh sederhana

Cari fungsi kontinu yang memenuhi

```math
y(x)=3+\int_0^x 2t\,dt.
```

FTC langsung mengevaluasi integral $x^2$, sehingga $y=3+x^2$. Ia memenuhi $y'=2x$ dan $y(0)=3$.

Sekarang misalkan fungsi memenuhi

```math
y(x)=2+\int_0^x 3y(t)\,dt.
```

Karena $y$ kontinu, FTC memberi $y'=3y$, nilai awal 2. Dari CI06/08, solusi unik $y=2e^{3x}$. Verifikasi dengan integral:

```math
2+\int_0^x6e^{3t}\,dt
=2+2(e^{3x}-1)=2e^{3x}.
```

Kedua arah jelas.

### Ketika nilai integran dan fungsi solusi berbeda di titik tertentu

Persamaan integral kadang lebih halus daripada persamaan diferensial yang dipakai untuk menyelesaikannya. Misalkan kita mencari fungsi kontinu f pada seluruh real dengan

```math
\int_0^x f(t)\,dt = 2[f(x)]^2+C.
```

Dari x=0, $C=-2f(0)^2\le0$. Pada setiap lingkungan yang tidak memuat nol f, persamaan menunjukkan $f^2$ terdiferensiabel. Karena f kontinu dan tandanya tetap di lingkungan itu, f merupakan akar kuadrat lokal dengan tanda tetap, maka ia terdiferensialkan. Diferensiasikan:

```math
f=4ff',\qquad f\ne0\quad\Longrightarrow\quad f'=1/4.
```

Bila diasumsikan f paling banyak memiliki satu titik nol, setiap bagian tanpa nol adalah garis dengan kemiringan $1/4$. Kontinuitas di satu-satunya nol memaksa kedua garis bertemu dan menjadi garis yang sama. Jika tidak ada nol, seluruh real juga akan dipetakan oleh garis dengan kemiringan nonnol, sehingga pada kenyataannya ada satu nol. Jadi semua solusi dengan syarat ini ialah $f(x)=x/4+d$, $C=-2d^2$.

Tetapi tanpa syarat sedikit nol, pembagian f telah melewatkan kemungkinan bagian bernilai nol. Untuk $a,b\gt 0$, ambil

```math
f(x)=\begin{cases}
(x+a)/4,&x\lt -a,\\
0,&-a\le x\le b,\\
(x-b)/4,&x\gt b.
\end{cases}
```

Ia kontinu tetapi tidak diferensiabel pada sambungan. Dengan $C=0$, setiap bagian memenuhi persamaan integral: di bagian kanan integral adalah $(x-b)^2/8$; bagian kiri $(x+a)^2/8$ dengan orientasi integral terbalik, dan keduanya sama dengan $2f(x)^2$; di tengah keduanya nol. Jadi memaksa seluruh solusi f diferensiabel akan menghilangkan solusi sah. Yang selalu terdiferensialkan di sini adalah $f^2$, bukan f sendiri.

Contoh lain memeriksa integrabilitas, bukan sekadar mengambil turunan formal. Persamaan

```math
\int_0^x t\,g(t)dt=2x+x^2
```

mempunyai solusi $g(t)=2/t+2$ ketika $t\ne0$; di nol g dapat diberi nilai hingga sebarang. Integran $t g(t)$ berbatas dan berimpit dengan fungsi $2+2t$ selain satu titik; mengubah satu nilai tidak mengubah integral Riemann.

Namun g sendiri tak terbatas dekat nol. Jangan menyimpulkan integral dari g saja adalah integral Riemann biasa.

Sekarang ubah batas atas menjadi kuadrat:

```math
\int_0^{x^2}t\,g(t)dt=2x+x^2.
```

Pada domain dua sisi di sekitar nol, ruas kiri genap sebagai fungsi x tetapi ruas kanan bukan genap. Maka tidak ada solusi di domain tersebut. Bahkan bila domain dibatasi $x\ge0$, tidak ada solusi dengan integran $t g(t)$ terbatas dekat nol: jika nilai mutlaknya paling banyak M, ruas kiri dibatasi $Mx^2$, sedangkan untuk x positif kecil ruas kanan sedikitnya $2x$. Ketaksamaan $2x\le Mx^2$ tidak mungkin untuk semua x cukup kecil. Jadi diferensiasi formal yang menghasilkan fungsi tak terbatas tidak memecahkan persoalan Riemann biasa; versi integral tak wajar memerlukan definisi berbeda.

### Jalur tambahan teorema nilai antara

Misalkan f kontinu pada [a,b]. Fungsi akumulasi $F(x)=\int_a^x f$ mempunyai turunan f pada interval (dan turunan satu sisi yang cocok di ujung). Darboux menyatakan semua turunan mempunyai sifat nilai antara. Jadi kita juga dapat memperoleh IVT bagi fungsi kontinu dari FTC dan teorema Darboux, dengan memastikan argumen pada ujung memakai definisi turunan relatif atau memperpanjang f terus secara kontinu ke luar interval. Ini pemeriksaan hubungan dua teorema yang telah kita buktikan, bukan dasar awal pembuktian IVT.

### Contoh dengan batas berubah

Definisikan $H(x)=\int_{x}^{2x}(1+t^2)\,dt$ pada seluruh real. Aturan batas berubah (FTC dan rantai) memberi

```math
H'(x)=2(1+4x^2)-(1+x^2)=1+7x^2.
```

Karena $H(0)=0$, antiturunan dengan nilai awal memberi $H=x+7x^3/3$. Periksa melalui evaluasi langsung $[t+t^3/3]_x^{2x}$. Ini contoh mencari fungsi integral melalui turunannya dan satu nilai.

## 10.1 D.2 — Hubungan separabel dengan antiturunan

Istilah *separabel* berasal dari Latin *separare*, memisahkan. Dalam persamaan diferensial tertentu, faktor yang berkaitan dengan fungsi $y$ dapat dikumpulkan pada satu sisi.

Misalkan fungsi diferensiabel $y(x)$ memenuhi

```math
q(y(x))\,y'(x)=p(x)
```

pada suatu interval, dengan $P'=p$ dan $Q'=q$. Aturan rantai langsung memberi

```math
\frac d{dx}Q(y(x))=\frac d{dx}P(x).
```

Maka turunan $Q(y(x))-P(x)$ nol. MVT menunjukkan

```math
\boxed{Q(y(x))=P(x)+C}
```

untuk suatu konstanta pada interval. Sebaliknya, jika fungsi diferensiabel $y$ memenuhi identitas tersebut, aturan rantai menghasilkan persamaan awal.

Kita tidak memperlakukan simbol $dy$ dan $dx$ sebagai pecahan kecil taknol yang dapat selalu dicoret. Argumen sebenarnya adalah rantai, antiturunan, dan fungsi dengan turunan nol.

### Contoh dengan cabang solusi

Cari solusi yang memenuhi

```math
(y+2)y'=x+1,\qquad y(0)=0.
```

Ambil $Q(y)=y^2/2+2y$ dan $P(x)=x^2/2+x$. Nilai awal memberi $C=0$.

```math
\frac12y^2+2y=\frac12x^2+x.
```

Kalikan 2 dan lengkapi kuadrat:

```math
(y+2)^2=(x+1)^2+3.
```

Ruas kanan selalu positif. Jadi dua fungsi kandidat

```math
y=-2\pm\sqrt{(x+1)^2+3}.
```

Nilai awal nol hanya cocok cabang positif. Selain itu, solusi kontinu tidak dapat berganti tanda $y+2$ karena ruas kanan positif. Cabang yang diminta:

```math
y(x)=-2+\sqrt{(x+1)^2+3}.
```

Periksa $y'=(x+1)/\sqrt{(x+1)^2+3}$, sehingga $(y+2)y'=x+1$. Solusi terdefinisi dan diferensiabel untuk semua real. Perhitungan cabang dan verifikasi sama pentingnya dengan integrasi.

### Contoh domain yang berhenti

Cari solusi $yy'=-x$ dan $y(0)=2$. Antiturunan memberi

```math
\frac12 y^2=-\frac12 x^2+C,\qquad C=2.
```

Maka $x^2+y^2=4$. Nilai awal positif memilih $y=\sqrt{4-x^2}$ pada $(-2,2)$. Turunan $y'=-x/\sqrt{4-x^2}$ sah pada interior itu dan memenuhi persamaan.

Di $x=\pm2$, nilai $y=0$. Andaikan turunan hingga ada dan persamaan masih berlaku, ruas kiri $yy'=0$ tetapi ruas kanan $\mp2$ tidak nol. Kontradiksi. Tidak ada perluasan solusi diferensiabel pada interval melewati batas tersebut. Rumus antiturunan memberi relasi; domain real dan diferensiabilitas harus dipilih kembali.

### Kehilangan solusi bila membagi nol

Untuk $y'=y$, memisahkan dengan membagi $y$ menghasilkan $y'/y=1$. Ini sah hanya bila $y\ne0$ pada interval. Solusi nol identik juga memenuhi persamaan awal tetapi akan hilang jika pembagian dilakukan tanpa memeriksa kasus.

Pembuktian $y'=y$ menggunakan $e^{-x}y(x)$ dengan turunan nol (CI06) tidak membagi dengan $y$, sehingga mencakup semua kondisi awal. Ini contoh bahwa metode yang berbeda dapat mempunyai batas domain yang berbeda.

## 10.1 D.3 — Akumulasi berulang tanpa mengasumsikan pertukaran integral

Misal $g$ kontinu pada interval dari $0$ ke $x$ (dan diperluas secara kontinu pada lingkungan yang diperlukan). Definisikan

```math
F(x)=\int_0^x\left(\int_0^t g(u)\,du\right)dt.
```

Dengan FTC, $F''(x)=g(x)$ dan $F(0)=F'(0)=0$.

Kita dapat menulisnya sebagai satu integral berbobot:

```math
F(x)=\int_0^x(x-u)g(u)\,du.
```

Untuk membuktikan tanpa menukar urutan integral, uraikan ruas kanan menjadi

```math
H(x)=x\int_0^xg(u)\,du-\int_0^xu g(u)\,du.
```

Aturan produk dan FTC memberi

```math
H'(x)=\int_0^xg(u)\,du+xg(x)-xg(x)
=\int_0^xg(u)\,du.
```

Jadi $H'=F'$ dan $H(0)=F(0)$, sehingga MVT menunjukkan $H=F$. Ini identitas akumulasi berulang yang akan berguna untuk posisi dari percepatan. Ia tidak membutuhkan teorema umum pertukaran integral dua variabel.

Sebagai contoh, jika $g(u)=u$, maka integral berbobot

```math
F(x)=\int_0^x(x-u)u\,du
=x\frac{x^2}{2}-\frac{x^3}{3}=\frac{x^3}{6}.
```

Turunan keduanya $x$, cocok dengan $g(x)$.

Untuk akumulasi tiga tingkat, definisikan $K(x)=\tfrac12\int_0^x(x-u)^2g(u)\,du$. Uraikan kuadrat menjadi tiga suku dan diferensiasikan menggunakan aturan produk dan FTC. Suku batas saling membatalkan, sehingga $K'(x)=\int_0^x(x-u)g(u)\,du=F(x)$. Karena $K(0)=F(0)=F'(0)=0$, fungsi K memiliki tiga turunan dengan $K'''=g$ serta tiga kondisi awal nol. Ini menunjukkan bagaimana integral berulang menghasilkan antiturunan tingkat lebih tinggi tanpa teorema Fubini.

### Pengayaan: karakterisasi Schwarzian nol

Pada CI05, kita mempelajari operator Schwarzian dan bahwa transformasi pecahan linear mempunyai Schwarzian nol. Dapatkah arah kebalikannya dibuktikan?

Andaikan $f$ tiga kali diferensiabel pada interval, $f'(x)\ne0$ untuk semua $x$, dan

```math
Sf=\frac{f'''}{f'}-\frac32\left(\frac{f''}{f'}\right)^2=0.
```

Karena $f'$ kontinu dan tidak nol, tandanya konstan $\sigma\in\{-1,1\}$. Definisikan

```math
w=|f'|^{-1/2}\gt 0.
```

Aturan rantai dan logaritmik memberi $w'/w=-f''/(2f')$. Diferensiasikan $w'=-(f''/(2f'))w$; setelah menggunakan aturan hasil bagi,

```math
\begin{aligned}
w''&=-\frac12\left(\frac{f'''}{f'}-
\left(\frac{f''}{f'}\right)^2\right)w
+\frac14\left(\frac{f''}{f'}\right)^2w\\
&=-\frac12 Sf\cdot w=0.
\end{aligned}
```

Dua kali menggunakan hasil turunan nol memberi $w=Ax+B$ pada interval, dengan $Ax+B\gt 0$. Maka

```math
f'=\frac{\sigma}{(Ax+B)^2}.
```

Jika $A=0$, $f'$ konstan taknol, jadi $f$ afin. Jika $A\ne0$, integrasikan:

```math
f(x)=C-\frac{\sigma}{A(Ax+B)}
=\frac{CAx+CB-\sigma/A}{Ax+B}.
```

Jadi pada setiap interval nondegenerat, f adalah transformasi pecahan linear. Determinan koefisiennya $\sigma\ne0$. Titik yang membuat penyebut nol tidak termasuk interval. Pembuktian ini menjawab arah balik tanpa mengasumsikan solusi persamaan diferensial yang lebih umum.

## Latihan bertingkat

1. Cari fungsi $y$ yang memenuhi $y(x)=7+\int_0^x3t^2\,dt$.
2. Cari $y'$ dan $y(1)$ jika $y(x)=4+\int_1^x\sqrt{1+t^2}\,dt$.
3. Tulis persamaan integral setara dengan $y'=5x^4$, $y(2)=9$; cari solusi.
4. Jika $y(x)=\int_0^x y(t)\,dt$, dengan $y$ kontinu, buktikan $y=0$ pada interval yang memuat nol.
5. Verifikasi $y=3e^{-2x}$ memenuhi $y(x)=3-2\int_0^x y(t)\,dt$.
6. Misalkan $H(x)=\int_x^{3x}(2+t)\,dt$. Hitung $H'$ dan $H$ menggunakan $H(0)=0$.
7. Buktikan bila $q(y)y'=p(x)$ dan $P'=p,Q'=q$, maka $Q(y)=P(x)+C$.
8. Selesaikan $(y+1)y'=2x$ dengan $y(0)=1$; nyatakan cabang dan domain.
9. Selesaikan $yy'=x$ dengan $y(0)=-3$; verifikasi.
10. Selesaikan $yy'=-x$ dengan $y(0)=-3$; nyatakan domain interior dan alasan tidak dapat diperluas.
11. Beri contoh persamaan yang kehilangan solusi bila kita membagi dengan $y$ tanpa memeriksa kasus nol.
12. Cari relasi implisit solusi $(y^2+1)y'=2x$ dengan $y(0)=0$; buktikan ada satu cabang pada seluruh real.
13. Untuk $F(x)=\int_0^x\int_0^t u^2\,du\,dt$, hitung bentuk polinomial dan verifikasi $F''$.
14. Buktikan identitas akumulasi berbobot untuk $g$ kontinu seperti bagian D.3.
15. Misalkan posisi awal $s(0)=1$, kecepatan awal $v(0)=2$, dan percepatan $g(t)=3t$. Tulis solusi dalam bentuk integral berbobot dan evaluasi.
16. Buktikan $f(x)=\alpha x+\beta$ dengan $\alpha\ne0$ memiliki Schwarzian nol.
17. Pada $x\gt 0$, hitung Schwarzian dari $f(x)=1/x$.
18. Jelaskan mengapa asumsi $f'$ tidak nol diperlukan dalam karakterisasi Schwarzian.
19. Jika $w=|f'|^{-1/2}=2x+1$ pada $x\gt 0$ dan $f'\gt 0$, cari $f$ dengan $f(1)=0$.
20. Buktikan transformasi pecahan linear nondegenerat di interval tanpa pole sesuai bentuk hasil integrasi pada pengayaan.

## Solusi latihan

**1.** $y=7+x^3$.

**2.** FTC I memberi $y'=\sqrt{1+x^2}$, nilai $y(1)=4$.

**3.** $y(x)=9+\int_2^x5t^4dt=9+x^5-32=x^5-23$.

**4.** Karena $y$ kontinu, persamaan integral memberi $y'=y$ dan $y(0)=0$. Diferensiasi $e^{-x}y$ memberi nol, sehingga fungsi itu konstan nol, maka $y=0$.

**5.** Ruas kanan $3-2\int_0^x3e^{-2t}dt=3+3(e^{-2x}-1)=3e^{-2x}$.

**6.** $H'=3(2+3x)-(2+x)=4+8x$. Karena $H(0)=0$ dan domain real terhubung, $H=4x+4x^2$.

**7.** Rantai memberi $(Q(y))'=q(y)y'=p=P'$. Selisih memiliki turunan nol, jadi konstanta pada interval.

**8.** $\frac12y^2+y=x^2+C$. Nilai awal 1 memberi $C=3/2$. Lengkapi kuadrat $(y+1)^2=2x^2+4$. Nilai awal memilih $y=-1+\sqrt{2x^2+4}$ pada seluruh real; $y'=2x/\sqrt{2x^2+4}$ memeriksa persamaan.

**9.** $y^2=x^2+9$. Karena $y(0)=-3$, cabang $y=-\sqrt{x^2+9}$ pada seluruh real, dengan $yy'=x$ langsung.

**10.** $y^2=9-x^2$, nilai awal memilih $y=-\sqrt{9-x^2}$. Fungsi diferensiabel untuk $-3\lt x\lt 3$; di batas $y=0$ tetapi ruas kanan $-x\ne0$, sehingga tidak ada turunan hingga yang memenuhi relasi tersebut.

**11.** $y'=y$ mempunyai solusi $y=0$ yang hilang jika langsung membagi dengan $y$ tanpa syarat.

**12.** $y^3/3+y=x^2$ dari kondisi awal. Fungsi $H(t)=t^3/3+t$ kontinu naik ketat, citra seluruh real dan turunan $t^2+1\gt 0$. Jadi invers ada dan diferensiabel; $y=H^{-1}(x^2)$ adalah satu solusi global. Diferensiasi identitas memverifikasi ODE.

**13.** Integral dalam $t^3/3$. Integral luar $F=x^4/12$. Turunan $F'=x^3/3$, $F''=x^2$.

**14.** Kembangkan $\int_0^x(x-u)g(u)\,du=x\int_0^xg-\int_0^xu g$. Turunannya $\int_0^xg$ setelah dua suku batas saling membatalkan. Sama dengan turunan integral berulang, dan nilai awal keduanya nol; MVT memberi kesetaraan.

**15.** $s(t)=1+2t+\int_0^t(t-u)3u\,du=1+2t+t^3/2$. Periksa $s'=2+3t^2/2$, $s''=3t$ dan nilai awal.

**16.** $f'=\alpha\ne0$, $f''=f'''=0$, sehingga $Sf=0$.

**17.** $f'=-1/x^2,f''=2/x^3,f'''=-6/x^4$. Rasio $f'''/f'=6/x^2$ dan $(f''/f')^2=4/x^2$. Selisih $6/x^2-1{,}5(4/x^2)=0$.

**18.** Definisi operator membagi dengan $f'$; jika nol, rasio belum tentu bermakna. Bukti juga memakai $|f'|^{-1/2}$ yang membutuhkan nilai positif hingga. Karena itu pernyataan berlaku pada interval tanpa titik tersebut.

**19.** $f'=(2x+1)^{-2}$. Antiturunan $f=C-1/[2(2x+1)]$. Dari $f(1)=0$, $C=1/6$. Jadi $f=1/6-1/(4x+2)$.

**20.** Untuk $f(x)=(ax+b)/(cx+d)$ dengan $ad-bc\ne0$, turunan $f'=(ad-bc)/(cx+d)^2$. Pada interval tanpa pole, tanda $\sigma$ konstan, dan $w=|cx+d|/\sqrt{|ad-bc|}$ adalah fungsi afin positif. Maka $w''=0$, sehingga melalui identitas $w''=-Sf\,w/2$ didapat $Sf=0$. Kasus $c=0$ termasuk fungsi afin.

## Evaluasi integratif Bab 10

### A — FTC dan antiturunan

1. Misalkan $f$ Riemann-integrabel pada $[0,1]$ dan $|f|\le4$. Buktikan fungsi akumulasi $F(x)=\int_0^xf$ Lipschitz.
2. Buktikan FTC I di titik kontinuitas $c$ dengan hasil bagi rata-rata integral.
3. Berikan fungsi Riemann-integrabel diskontinu di satu titik, tetapi fungsi akumulasinya diferensiabel di titik tersebut.
4. Buktikan FTC II bila terdapat antiturunan diferensiabel dan turunannya Riemann-integrabel, menggunakan MVT pada subinterval partisi.
5. Tentukan semua antiturunan $1/x$ pada $\mathbb R\setminus\{0\}$.
6. Evaluasi $\int_0^2(3x^2+2x-1)\,dx$.
7. Cari antiturunan $(x^2+1)^{3/2}x$ dengan substitusi.
8. Hitung $\int_1^2 3x^2/(1+x^3)\,dx$ dan sebut batas baru.
9. Hitung turunan $F(x)=\int_{x^2}^{\sin x} (1+t^2)\,dt$.
10. Jika $F(x)=\int_0^x\int_0^t\cos u\,du\,dt$, cari $F'$ dan $F''$.

### B — Luas, log dan trig melalui integral

11. Cari luas antara $y=x^2$ dan $y=2-x^2$.
12. Hitung luas antara $x=y^2$ dan $x=4y$ pada $0\le y\le4$.
13. Buktikan $L(xy)=L(x)+L(y)$ bila $L(x)=\int_1^xdt/t$.
14. Tunjukkan $L$ surjektif dan naik ketat.
15. Jelaskan dengan MVT mengapa $L=\ln$ dari CI06.
16. Untuk $A(u)=\tfrac12u\sqrt{1-u^2}+\int_u^1\sqrt{1-t^2}dt$, hitung $A'$ pada $|u|\lt 1$.
17. Definisikan $B=2A$ dan kosinus sebagai invers $B$; buktikan turunannya.
18. Gunakan definisi sinus sebagai $\sqrt{1-\cos^2\theta}$ pada $(0,\pi)$ untuk memperoleh turunannya.
19. Buktikan $\int_0^1dt/(1+t^2)=\pi/4$.
20. Buktikan identitas integral invers bagi fungsi kontinu naik ketat tanpa mengasumsikan turunan.

### C — Invers, persamaan integral dan batas

21. Gunakan identitas invers untuk menghitung $\int_0^4\sqrt y\,dy$.
22. Dapatkan antiturunan $\ln x$ melalui antiturunan inverse.
23. Buktikan bentuk Young dengan $p=q=2$ untuk $a,b\ge0$ dan kondisi kesamaan.
24. Cari fungsi kontinu yang memenuhi $y(x)=4+\int_0^x2y(t)\,dt$.
25. Cari solusi $(y+3)y'=x$ dengan $y(0)=0$ dan pilih cabang.
26. Cari solusi $yy'=-x$ dengan $y(0)=1$, tulis domain.
27. Jelaskan mengapa $\int_0^1dx/x$ bukan integral Riemann-tentu biasa dan mengapa rumus antiturunan tidak sah langsung di nol.
28. Untuk $f$ positif, kontinu pada interval tertutup, jelaskan alasan rata-rata $\ln f$ tidak lebih besar dari $\ln$ rata-rata $f$, termasuk kondisi kesamaan.

## Pembahasan evaluasi

**1.** Untuk $x,y$ dalam interval, $F(x)-F(y)=\int_y^xf$. Dengan order/absolute integral, $|F(x)-F(y)|\le4|x-y|$. Jadi Lipschitz.

**2.** Untuk $h\ne0$ cukup kecil, $[F(c+h)-F(c)]/h=(1/h)\int_c^{c+h}f(t)dt$. Kontinuitas di $c$ memberi $|f(t)-f(c)|\lt \varepsilon$ pada seluruh interval kecil antara $c,c+h$. Ketaksamaan integral memberi nilai mutlak selisih hasil bagi dari $f(c)$ paling banyak $\varepsilon$ (orientasi terbalik untuk $h\lt 0$). Limit $F'(c)=f(c)$.

**3.** $f(t)=0$ kecuali $f(1/2)=1$ pada $[0,1]$. Perubahan satu titik tidak memengaruhi integral, sehingga $F(x)=0$ dan $F'(1/2)=0$, meskipun $f(1/2)=1$ dan diskontinu.

**4.** Jika $f=G'$ integrabel pada $[a,b]$, dengan $G$ kontinu sampai ujung dan diferensiabel di interior, untuk setiap subinterval MVT memberi $G(x_i)-G(x_{i-1})=f(c_i)\Delta x_i$. Jumlah teleskopik $G(b)-G(a)$ tepat, dan terletak di antara jumlah bawah/atas $f$. Ambil partisi dengan gap Darboux sekecil apa pun, sehingga nilai itu sama dengan integral.

**5.** $\ln|x|+C_-$ pada $x\lt 0$ dan $\ln x+C_+$ pada $x\gt 0$, dengan dua konstanta bebas. Domain tidak terhubung.

**6.** $[x^3+x^2-x]_0^2=8+4-2=10$.

**7.** $u=x^2+1$, $du=2x\,dx$. Antiturunan $(1/2)(2/5)u^{5/2}=(x^2+1)^{5/2}/5+C$, verifikasi melalui rantai.

**8.** $u=1+x^3$. Batas baru 2 dan 9; integral $\int_2^9 du/u=\ln(9/2)$.

**9.** FTC/rantai memberi $F'=(1+\sin^2x)\cos x-2x(1+x^4)$.

**10.** $F'=\int_0^x\cos u\,du=\sin x$ dan $F''=\cos x$.

**11.** Perpotongan $\pm1$, selisih $2-2x^2$ positif di antara. Integral $[2x-2x^3/3]_{-1}^1=8/3$.

**12.** $\int_0^4(4y-y^2)dy=[2y^2-y^3/3]_0^4=32-64/3=32/3$.

**13.** Untuk $y\gt 0$ tetap, $H(x)=L(xy)-L(x)-L(y)$ mempunyai turunan y/(xy)-1/x=0 dan $H(1)=0$. MVT memberi identitas.

**14.** $L'=1/x\gt 0$ memberi naik ketat. Karena $L(2^n)=nL2$, $L(2^{-n})=-nL2$, nilai tak terbatas ke dua arah. Kontinuitas/IVT memberi seluruh real.

**15.** Selisih $L-\ln$ memiliki turunan nol pada interval positif, dan nilai awal 0 di 1, jadi identik nol.

**16.** Turunan suku segitiga $(1-2u^2)/(2\sqrt{1-u^2})$, turunan integral $-\sqrt{1-u^2}$. Gabungan $-1/(2\sqrt{1-u^2})$.

**17.** $B'=-1/\sqrt{1-u^2}$. Karena invers $C(\theta)$, pada $(0,\pi)$, $C'=1/B'(C)=-\sqrt{1-C^2}=-\sin\theta$.

**18.** Turunan $S'=-CC'/\sqrt{1-C^2}$. Karena $C'=-S$ dan $S\gt 0$, $S'=C$.

**19.** Antiturunan arctan pada real, FTC II memberi $\arctan1-\arctan0=\pi/4$.

**20.** Dengan partisi $x_i$ dan $y_i=f(x_i)$, tambahkan suku jumlah bawah $f$ dan jumlah atas $g=f^{-1}$. Suku gabungan $y_{i-1}(x_i-x_{i-1})+x_i(y_i-y_{i-1})=x_iy_i-x_{i-1}y_{i-1}$. Jumlah teleskopik. Mesh citra menuju nol oleh kontinuitas seragam $f$, sehingga limit kedua jumlah adalah integral. Identitas diperoleh.

**21.** Untuk $f(x)=x^2$ pada $[0,2]$, integral invers $=2\cdot4-\int_0^2x^2dx=8-8/3=16/3$.

**22.** Dengan $f=e^x$ dan $F=e^x$, invers $g=\ln y$. Antiturunan $yg(y)-F(g(y))=y\ln y-y+C$.

**23.** Ambil $f(x)=x$ pada nonnegatif, invers juga identitas. Young memberi $ab\le a^2/2+b^2/2$. Kesamaan ketika $b=f(a)=a$.

**24.** Diferensiasi persamaan integral memberi $y'=2y$, nilai awal 4. Solusi unik $4e^{2x}$, diverifikasi $4+\int_0^x8e^{2t}dt=4e^{2x}$.

**25.** Integrasi $\frac12 y^2+3y=\frac12 x^2$ dari kondisi awal, sehingga $(y+3)^2=x^2+9$. Cabang positif memberi $y=-3+\sqrt{x^2+9}$, domain real. Verifikasi $(y+3)y'=x$.

**26.** $y^2=1-x^2$, cabang awal positif $y=\sqrt{1-x^2}$ pada $(-1,1)$. Di ujung $y=0$ dan ruas kanan $\mp1$ tidak nol, sehingga tidak ada turunan hingga yang memenuhi persamaan.

**27.** Integran $1/x$ tidak terbatas ketika $x\to0^+$ dan tidak didefinisikan di nol. Integral Riemann-tentu yang sudah dibangun menuntut fungsi terbatas pada interval tertutup. FTC dengan antiturunan $\ln x$ sah hanya pada interval yang tidak melewati nol. Konsep integral tak wajar memakai limit terpisah dan dibahas nanti; pada kasus ini $\int_\varepsilon^1dx/x=-\ln\varepsilon$ divergen ketika $\varepsilon\to0^+$.

**28.** Minimum positif dari EVT menjaga $\ln f$ kontinu. Tetapkan $m$ rata-rata positif. Ketaksamaan tangen $\ln f\le\ln m+(f-m)/m$ diintegralkan; suku linear rata-rata nol. Kesamaan iff $f=m$ pada semua titik, karena gap tangen positif di titik setiap penyimpangan dan kontinu.

## Gerbang penguasaan

Ada 28 soal, masing-masing 4 poin, sehingga total 112. Ambang 90/112, ditambah minimal 29/40 pada kelompok A dan B, serta 23/32 pada kelompok C. Jika masih salah pada FTC, ulangi CI10.1 A. Jika salah pada domain maupun batas substitusi, ulangi B. Jika dua konstruksi log/trig terasa membingungkan, ulangi C dan perhatikan urutan definisi. Persamaan integral/cabang ulangi D.

## Sumber

R4 Michael Spivak, *Calculus*, Ch14 pp285–302, terutama P23–24 pp300–301 mengenai separable equations dan converse Schwarzian, serta P14–22 pp299–300 mengenai antiturunan invers, periode, integral dan batas berubah; Ch13 problem21–22 pp276–277; Ch15 pp303–315; Ch18 pp339–351, P35–36 p359. R3 Thompson–Gardner XVII–XIX pp191–226; R7 Courant–Robbins VIII §§5–7 pp436–461 actual OCR, khususnya §7 pp453–461 untuk persamaan diferensial dan model. Seluruh contoh serta evaluasi disusun baru, dengan batas integral tak wajar dan teori ODE lanjut dinyatakan eksplisit.

[Kembali ke peta Calculus I](README.md).
