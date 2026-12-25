# Bab 7.1 A — Integral sebagai pengukuran luas dan volume

Integral tentu bukan hanya cara menghitung luas di bawah grafik. Kita dapat mengukur daerah di antara beberapa kurva, daerah yang lebih mudah ditulis dalam koordinat polar, serta benda ruang yang mempunyai penampang berubah-ubah.

Gagasan penyatu seluruh bagian ini adalah mengiris objek menjadi potongan kecil, menghitung ukuran potongannya, lalu mengambil limit jumlah. Yang terpenting adalah memilih potongan yang benar-benar membentuk objek tanpa menghitung bagian yang sama dua kali.

**Prasyarat:** luas dan volume bangun dasar, koordinat Kartesius dan polar (Precalculus), fungsi invers, integral Riemann, FTC, serta substitusi.

**Rujukan:** R6, Mark Zegarelli, *Calculus II For Dummies*, Bab 9 hlm. 204–214 (luas), Bab 10 hlm. 219–240 (penampang, disk, washer, shell). R4, Michael Spivak, *Calculus*, Bab 13 soal 24 hlm. 277 (luas polar) serta Appendix Bab 19, *The Cosmopolitan Integral* hlm. 402–408, terutama hlm. 402–403 dan soal 1–10 hlm. 404–407. Contoh dan latihan disusun baru; panjang kurva, luas permukaan putar, dan aplikasi integral lanjutan diteruskan pada bab sesudahnya.

## CII07.01 — Luas antara kurva: pilih irisan, bukan sekadar tanda

### Istilah dan dasar konsep

Luas adalah ukuran dua dimensi. *Area* dalam bahasa Latin berkaitan dengan tempat atau ruang terbuka. Untuk daerah pada bidang, satuan luas adalah kuadrat satuan panjang, misalnya meter persegi.

Pertimbangkan dua fungsi kontinu $f,g$ pada $[a,b]$, $f(x)\ge g(x)$ untuk seluruh selang. Daerah tertutup yang dimaksud adalah semua titik $(x,y)$ dengan $a\le x\le b$ dan $g(x)\le y\le f(x)$.

Irisan vertikal pada posisi $x$ mempunyai tinggi $f(x)-g(x)$; jika lebar kecilnya $\Delta x$, luas kira-kira $(f-g)\Delta x$. Karena kedua fungsi kontinu seragam, perbedaan antara persegi panjang dalam dan luar dapat dibuat sekecil mungkin.

```math
A=\int_a^b[f(x)-g(x)]\,dx.
```

Kita tidak mensyaratkan kedua fungsi positif: jika keduanya di bawah sumbu horizontal, tingginya tetap nilai atas dikurangi nilai bawah.

### Potongan jika urutan kurva berubah

Apabila kedua fungsi berpotongan, tinggi irisan yang benar adalah $|f(x)-g(x)|$. Maka

```math
A=\int_a^b |f(x)-g(x)|\,dx.
```

Dalam praktik, cari titik potong $f=g$, kemudian periksa tanda pada tiap selang. Jika tanda berubah, pecah integral. Suatu akar singgung tidak selalu mengubah urutan, sehingga memecah di akar singgung boleh, tetapi tidak selalu perlu.

Contoh: hitung luas antara $y=x^2$ dan $y=2x$ pada $[-1,3]$. Titik potong $x=0,2$. Uji tanda $2x-x^2=x(2-x)$: negatif pada bagian kiri dan kanan, positif di tengah.

```math
A=\int_{-1}^0(x^2-2x)\,dx+
\int_0^2(2x-x^2)\,dx+
\int_2^3(x^2-2x)\,dx.
```

Ketiga nilai adalah $4/3,4/3,4/3$, sehingga luas total 4.

Perhatikan bahwa $\left|\int_{-1}^3(2x-x^2)dx\right|=4/3$, bukan 4. R6 hlm. 209 menggunakan analogi nilai absolut: bentuk benar ialah integral dari nilai absolut, bukan nilai absolut integral, kecuali fungsi selisih bertanda tetap hampir di seluruh selang.

### Irisan horizontal

Kita juga bisa memilih garis horizontal. Jika pada setiap $y\in[c,d]$, batas kanan $x=R(y)$ dan kiri $x=L(y)$, maka

```math
A=\int_c^d[R(y)-L(y)]\,dy.
```

Huruf $R,L$ berarti *right* dan *left*. Aturan ini sama dengan atas dikurangi bawah, tetapi arah irisan berubah.

Misalnya daerah di antara $x=y^2$ dan $x=2y+3$, dengan perpotongan $y^2=2y+3$ yaitu $y=-1,3$. Di antaranya garis berada di kanan parabola.

```math
A=\int_{-1}^3(2y+3-y^2)\,dy
=\frac{32}{3}.
```

Mengiris vertikal juga mungkin, tetapi harus memisahkan beberapa rentang $x$ karena parabola mempunyai dua cabang invers. Irisan horizontal menghindari kesulitan itu.

### Batas yang berganti

Pertimbangkan segitiga dengan titik $(0,0),(4,0),(1,3)$. Dua sisi miring memberi batas atas berbeda.

- Dari $x=0$ sampai $1$, sisi atas $y=3x$.
- Dari $x=1$ sampai $4$, sisi atas $y=4-x$.
- Batas bawah $y=0$.

```math
A=\int_0^1 3x\,dx+\int_1^4(4-x)\,dx=6.
```

Jika menggunakan $dy$, batas kiri $x=y/3$, kanan $x=4-y$, dan $0\le y\le3$. Integral tunggal $\int_0^3 (4-4y/3)dy=6$. Ini konfirmasi dengan rumus luas segitiga.

Jika satu irisan memuat dua selang terpisah, tinggi atau lebar irisan ialah **jumlah panjang** kedua selang. Jangan gunakan jarak antara ujung terluar jika terdapat celah di antaranya.

### Prosedur untuk masalah luas

1. Gambarkan atau deskripsikan posisi kurva.
2. Cari perpotongan dan batas domain.
3. Pilih arah irisan yang memberi batas paling sederhana.
4. Pecah bila batas berubah, urutan berganti, atau irisan terputus.
5. Pastikan integran panjang nonnegatif.
6. Periksa satuan dan kewajaran hasil.

## CII07.02 — Luas polar: sektor, arah, dan penghitungan ganda

### Koordinat dan sektor

Kata *polar* berakar dari Latin dan Yunani yang berkaitan dengan poros atau kutub. Dalam koordinat polar, titik direpresentasikan oleh radius $r$ dan sudut $\theta$ dalam radian:

```math
(x,y)=(r\cos\theta,r\sin\theta).
```

Kita telah mempelajari di Precalculus bahwa satu titik dapat mempunyai beberapa representasi polar ($\theta$ modulo $2\pi$, atau radius negatif dengan pergeseran sudut $\pi$).

Sektor lingkaran berjari-jari $r\ge0$ dan sudut $\Delta\theta\ge0$ radian memiliki luas

```math
A_{\rm sektor}=\frac12r^2\Delta\theta,
```

karena pecahan $\Delta\theta/(2\pi)$ dari luas lingkaran $\pi r^2$.

### Bukti luas polar

Andaikan $r=f(\theta)\ge0$ kontinu pada $[\alpha,\beta]$, dengan $0\le\beta-\alpha\le2\pi$. Daerah yang diukur terdiri dari ruas pada setiap sinar, dari radius nol sampai $f(\theta)$. Sinar interior tidak diulang.

Ambil partisi sudut. Di subselang sudut, minimum dan maksimum $f$ adalah $m_i,M_i$. Sektor dengan radius $m_i$ berada di dalam daerah, sedangkan sektor radius $M_i$ menutupinya. Menjumlahkan sektor (yang tidak bertumpang tindih pada interior) memberi

```math
\frac12\sum_i m_i^2\Delta\theta_i
\le A\le
\frac12\sum_i M_i^2\Delta\theta_i.
```

Kedua jumlah adalah setengah jumlah bawah dan atas untuk $f^2$. Karena $f^2$ kontinu, celah menuju nol. Maka

```math
A=\frac12\int_\alpha^\beta f(\theta)^2\,d\theta.
```

Inilah pembuktian dari R4 Bab 13 soal 24: bukan luas persegi panjang dengan tinggi $r$, melainkan luas sektor dengan kuadrat radius.

### Daerah di antara dua kurva polar

Jika pada setiap sinar terdapat satu interval radial dari $r_{\rm in}(\theta)$ sampai $r_{\rm out}(\theta)$ dengan $0\le r_{\rm in}\le r_{\rm out}$, maka

```math
A=\frac12\int_\alpha^\beta
(r_{\rm out}^2-r_{\rm in}^2)\,d\theta.
```

Bila radius luar dan dalam bertukar, pecah di sudut perpotongan yang relevan. Bila ada lebih dari satu interval radial pada satu sinar, jumlahkan sektor cincin yang tidak beririsan. Gunakan batas radius fisik nonnegatif; bukan sekadar membandingkan dua angka radius bertanda.

Contoh $r=2+\cos\theta$ dan lingkaran $r=1$, sudut penuh. Radius pertama selalu $\ge1$.

```math
A=\frac12\int_0^{2\pi}[(2+\cos\theta)^2-1]\,d\theta
=\frac12(6\pi+\pi)=\frac{7\pi}{2}.
```

Suku kosinus linear mempunyai integral nol, sementara $\int_0^{2\pi}\cos^2\theta\,d\theta=\pi$.

### Contoh satu kelopak

Ambil $r=2\cos(2\theta)$ pada $-\pi/4\le\theta\le\pi/4$. Radius nonnegatif pada rentang ini dan kurva berawal serta berakhir di asal. Luas satu kelopak ialah

```math
A_{\rm kelopak}=\frac12\int_{-\pi/4}^{\pi/4}4\cos^2(2\theta)\,d\theta=\frac{\pi}{2}.
```

Dalam satu periode $2\pi$, kurva mawar mempunyai empat kelopak berbeda, tiap kelopak sama luas. Kita dapat mengalikan hasil empat bila telah memastikan keempat interior terpisah.

### Radius negatif dan orientasi

Jika $r(\theta)\lt 0$, titik fisik berada pada radius $|r|$ di sudut $\theta+\pi$. Rumus sektor untuk radius nonnegatif tetap dapat dipakai setelah menerjemahkan sinar. Jika beberapa bagian kurva menelusuri sinar daerah yang sama, menjumlahkannya dapat menghitung daerah itu lebih dari sekali.

Contoh $r=2\cos\theta$ pada $[-\pi/2,\pi/2]$: radius nonnegatif. Kurva memenuhi $r^2=2r\cos\theta$, atau $x^2+y^2=2x$, yaitu lingkaran berpusat $(1,0)$ dengan radius satu. Integral sektor memberi luas $\pi$.

Jika kita memperpanjang sampai $[-\pi/2,3\pi/2]$, bagian radius negatif mengulangi lingkaran yang sama. Integral $\frac12\int r^2d\theta$ memberi $2\pi$, bukan luas geometris baru.

Membalik arah integral dari $\beta$ ke $\alpha$ membalik tandanya. Itu adalah orientasi parameter, bukan luas fisik negatif. Untuk pelacakan bersama beberapa putaran atau kurva saling potong, perlu menganalisis daerah yang diinginkan terlebih dahulu. Rumus radial tidak memberikan otomatis luas union dari semua daerah yang mungkin tertelusuri.

## CII07.03 — Volume dengan irisan penampang

### Dari luas ke volume

*Volume* berhubungan dengan Latin *volumen*, sesuatu yang digulung. Dalam geometri, volume adalah ukuran tiga dimensi, dengan satuan kubik seperti meter kubik.

*Penampang* adalah irisan benda dengan bidang. Jika kita mengiris tegak lurus sumbu $x$ pada posisi $x$, bentuk dua dimensinya dapat berupa disk, segiempat, segitiga, atau daerah yang sama sekali berbeda.

Misalkan $A(x)$ adalah luas penampang tegak lurus sumbu $x$ dari sebuah benda di antara $x=a$ dan $x=b$. Dalam kondisi yang sesuai,

```math
V=\int_a^b A(x)\,dx.
```

### Alasan di balik formula

Untuk prisma, penampangnya konstan $A_0$, dan rumus langsung memberi $A_0(b-a)$. Untuk benda melengkung, kita ingin menghubungkan jumlah irisan dengan ukuran ruang yang sudah dimiliki.

Kondisi yang cukup: benda terbatas dan terukur secara Jordan, artinya dapat didekati dari dalam dan luar oleh gabungan berhingga kotak yang sejajar sumbu dengan selisih volume sekecil mungkin. Anggap setiap penampang yang kita gunakan mempunyai luas yang terukur dan fungsi $A(x)$ Riemann-integrabel.

Untuk gabungan kotak berhingga, pisahkan pada seluruh sisi kotak agar interior kotak saling terpisah. Fungsi luas penampang menjadi konstan sepotong-sepotong, selain titik batas yang tidak memengaruhi integral. Maka volume tepat sama dengan integral luas penampang.

Jika $S_{\rm in}\subset S\subset S_{\rm out}$, luas penampang dari kotak-kotak dalam dan luar juga mengapit $A(x)$ untuk setiap $x$ (batas bidang tidak memengaruhi integral). Integralkan:

```math
V(S_{\rm in})\le\int_a^b A(x)\,dx\le V(S_{\rm out}).
```

Kita dapat membuat selisih volume luar-dalam sekecil mungkin menurut definisi keterukuran Jordan. Volume benda $S$ juga berada dalam apitan yang sama. Hasilnya keduanya sama.

Argumen ini cukup untuk benda-benda teratur dalam bab ini, yang dapat diaproksimasi dengan kotak. Rumus lebih umum juga dikenal terkait prinsip Cavalieri: benda dengan luas penampang yang sama pada setiap posisi mempunyai volume yang sama.

R6 hlm. 220–225 berbicara tentang penampang yang kongruen atau serupa. Keserupaan dapat mempermudah menghitung $A(x)$, tetapi **bukan syarat wajib**. Bentuk penampang boleh berubah, selama luas tersedia dan asumsi pengukuran terpenuhi. Memilih irisan tegak lurus sumbu $y$ pun sah tanpa harus "memutar benda menjadi arah $x$".

### Prisma, piramida dan kerucut

Prisma dengan alas berluas $A_0$ dan tinggi $h$ mempunyai volume $A_0h$.

Untuk piramida, ukur koordinat $x$ dari puncak menuju alas di $x=h$. Semua penampang sejajar alas serupa dengan alas; skala panjang $x/h$. Luas berskala kuadrat:

```math
A(x)=A_0\left(\frac{x}{h}\right)^2.
```

Maka

```math
V=\frac{A_0}{h^2}\int_0^h x^2dx=\frac13A_0h.
```

Rumus ini juga berlaku pada kerucut dengan alas lingkaran, karena prinsip keserupaan sama. Kerucut berjari-jari alas $R$ mempunyai volume $\pi R^2h/3$.

### Contoh penampang segitiga

Daerah alas terletak di bawah $y=4-x^2$ dan di atas $y=0$ pada $[-2,2]$. Penampang tegak lurus $x$ adalah segitiga sama kaki dengan alas panjang $b(x)=4-x^2$ dan tinggi $b(x)/2$.

```math
A(x)=\frac12b(x)\frac{b(x)}2=\frac{(4-x^2)^2}{4}.
```

```math
V=\frac14\int_{-2}^2 (16-8x^2+x^4)\,dx=\frac{128}{15}.
```

Tidak ada rotasi dalam definisi benda ini. Kita menggunakan bentuk penampang dari informasi geometris yang diberikan.

### Contoh penampang tidak serupa

Untuk $0\le x\le1$, misalkan penampang persegi panjang mempunyai lebar $1+x$ dan tinggi $1+x^2$. Rasio sisi berubah, jadi penampang tidak semua serupa.

```math
V=\int_0^1(1+x)(1+x^2)\,dx
=1+\frac12+\frac13+\frac14=\frac{25}{12}.
```

Keserupaan tidak dibutuhkan, yang penting luasnya.

### Dua silinder saling memotong

Ambil dua silinder berjari-jari $R$ dengan poros saling tegak lurus, didefinisikan oleh $x^2+z^2\le R^2$ dan $y^2+z^2\le R^2$. Kita mencari volume perpotongan.

Pada ketinggian $z$, $|z|\le R$, kedua ketaksamaan membatasi $x$ dan $y$ secara independen antara $-\sqrt{R^2-z^2}$ dan $+\sqrt{R^2-z^2}$. Jadi penampang berbentuk persegi bersisi $2\sqrt{R^2-z^2}$.

```math
V=\int_{-R}^R 4(R^2-z^2)\,dz=\frac{16R^3}{3}.
```

Perhatikan bahwa volume gabungan dua silinder tanpa batas panjang bukan volume yang ditanyakan; yang digunakan adalah daerah perpotongannya yang terbatas.

## CII07.04 — Disk dan washer: radius adalah jarak

### Istilah

*Disk* berarti cakram padat, sedangkan *washer* berarti cincin pipih dengan lubang pusat (seperti ring pada baut). Metode ini menggunakan penampang tegak lurus sumbu putar.

Jika daerah antara kurva $y=f(x)\ge0$ dan sumbu $x$ diputar sekeliling sumbu $x$, setiap penampang menjadi disk berjari-jari $f(x)$. Luas penampang $\pi f(x)^2$. Maka

```math
V=\pi\int_a^b f(x)^2\,dx.
```

Jika daerah yang diputar tidak menyentuh poros dan penampang mempunyai radius dalam $r(x)$ serta luar $R(x)$, luas cincin $\pi(R^2-r^2)$:

```math
V=\pi\int_a^b[R(x)^2-r(x)^2]\,dx.
```

Jangan kuadratkan selisih $R-r$. Cincin diperoleh dengan mengurangi luas disk dalam dari disk luar, bukan membuat disk beradius selisih.

### Poros horizontal tidak harus sumbu x

Misalkan kita memutar interval vertikal $[u(x),v(x)]$, dengan $u(x)\le v(x)$, mengelilingi garis $y=k$. Jarak titik ke poros adalah $|y-k|$.

Radius luar dan dalam yang benar:

```math
R(x)=\max(|u(x)-k|,|v(x)-k|),
```

```math
r(x)=
\begin{cases}
0,&u(x)\le k\le v(x),\\
\min(|u(x)-k|,|v(x)-k|),&\text{jika tidak}.
\end{cases}
```

Mengapa? Fungsi $y\mapsto|y-k|$ pada interval mempunyai minimum nol jika poros dilintasi, dan maksimum pada salah satu ujung. Semua jarak antara minimum dan maksimum tercapai karena kontinuitas. Jadi hasil rotasi interval mengisi seluruh cincin atau disk, tanpa hitungan ganda.

Jika irisan memiliki beberapa interval terpisah, rotasi menghasilkan union interval radial. Gabungkan bagian yang saling tumpang tindih sebelum menghitung luas; tidak boleh langsung menjumlahkan cincin yang overlap.

### Contoh dengan poros bergeser

Daerah $0\le x\le2$, $x\le y\le x+1$, diputar sekitar $y=-1$. Poros di bawah daerah, sehingga $R=x+2$, $r=x+1$.

```math
V=\pi\int_0^2[(x+2)^2-(x+1)^2]dx
=\pi\int_0^2(2x+3)dx=10\pi.
```

### Contoh ketika poros melintasi daerah

Ambil $0\le x\le2$, $0\le y\le x$, dan putar sekitar $y=1$. Untuk $0\le x\le1$, interval di bawah poros, $R=1,r=1-x$. Untuk $1\le x\le2$, poros berada di dalam interval; ujung terjauh tetap $y=0$, jadi $R=1,r=0$.

```math
V=\pi\int_0^1[1-(1-x)^2]dx+\pi\int_1^2 1\,dx
=\frac{5\pi}{3}.
```

Jika naif memakai $\pi[(x-1)^2-1]$ akan mendapat integran negatif pada sebagian rentang, pertanda radius salah. Jika menggunakan $\pi[1-(x-1)^2]$ untuk seluruh rentang, bagian setelah $x=1$ akan dianggap memiliki lubang yang sebenarnya tidak ada.

### Poros vertikal

Jika poros $x=k$, pilih penampang horizontal dan radius diukur secara horizontal: $|x-k|$. Rumus sama dengan sebelumnya dengan variabel $y$ dan batas kiri-kanan.

Contoh daerah $0\le y\le4$, $0\le x\le\sqrt y$, diputar sekitar $x=0$. Volume $\pi\int_0^4 y\,dy=8\pi$. Tidak perlu mengganti nama sumbu atau menuntut semua irisan tegak lurus sumbu $x$.

### Bola dan ellipsoid

Bola berjari-jari $R$ memiliki penampang pada koordinat $x$ berupa disk beradius $\sqrt{R^2-x^2}$. Maka

```math
V=\pi\int_{-R}^{R}(R^2-x^2)dx=\frac{4\pi R^3}{3}.
```

Ellipsoid rotasi dengan sumbu panjang horizontal $a$ dan radius vertikal $b$ diperoleh dari elips $x^2/a^2+y^2/b^2=1$. Radius penggalan $b\sqrt{1-x^2/a^2}$. Jadi volumenya $4\pi ab^2/3$.

Jika bola dilubangi silinder berjari-jari $r\lt R$ melalui pusat sepanjang poros $x$, benda sisa memiliki penampang cincin saat $|x|\le h=\sqrt{R^2-r^2}$. Di luar rentang itu lubang telah menghabiskan seluruh disk.

```math
V=\pi\int_{-h}^h(R^2-x^2-r^2)\,dx
=\frac{4\pi h^3}{3}.
```

Hasilnya bergantung hanya pada tinggi $2h$ sisa cincin, bukan pada $R$ dan $r$ secara terpisah.

## CII07.05 — Metode kulit silinder: keliling kali tinggi kali tebal

### Dari cincin tebal menuju integral

*Shell* berarti kulit atau lapisan. Dalam metode kulit silinder, kita mengiris daerah sejajar poros putar, bukan tegak lurus poros.

Pertama ambil daerah $a\le x\le b$, $0\le a\lt b$, $0\le y\le f(x)$ dengan $f$ kontinu nonnegatif. Putar sekeliling sumbu $y$.

Pada potongan radial $[r,r+\Delta r]$, jika tingginya konstan $H$, volume cincin tebal tepat

```math
V_{\rm cincin}=\pi[(r+\Delta r)^2-r^2]H
=2\pi\left(r+\frac{\Delta r}2\right)H\Delta r.
```

Dengan radius titik tengah, ekspresi keliling kali tinggi kali ketebalan ternyata tepat untuk cincin berketebalan hingga yang tingginya konstan.

Untuk tinggi berubah, minimum dan maksimum $f$ pada tiap subselang memberi volume dalam dan luar. Keduanya dapat ditulis menggunakan faktor keliling radius tengah dan lebar. Karena $x$ dan $f(x)$ kontinu seragam, celah kedua jumlah menuju nol. Riemann sum memberi

```math
V=2\pi\int_a^b x f(x)\,dx.
```

Jika batas bawah $g(x)$ juga ada dan $f\ge g$, tinggi menjadi $f-g$ karena pada setiap radius terdapat interval vertikal tersebut. Untuk pembuktian dalam-luar, kontrol batas bawah dan atas secara terpisah (maksimum batas bawah, minimum batas atas untuk bagian dalam; jika selisih negatif ambil tinggi nol). Kontinuitas seragam membuat galat volume menuju nol, sehingga hasil tetap sama.

```math
V=2\pi\int_a^b x[f(x)-g(x)]\,dx.
```

### Poros bergeser dan irisan horizontal

Jika poros vertikal $x=k$ berada di luar bagian interior daerah dan $x\mapsto |x-k|$ satu-ke-satu pada rentang, rumusnya

```math
V=2\pi\int_a^b |x-k|[f(x)-g(x)]\,dx.
```

Poros horizontal $y=k$ memakai irisan horizontal:

```math
V=2\pi\int_c^d |y-k|[R(y)-L(y)]\,dy.
```

Dalam hal ini tinggi shell adalah panjang horizontal. Dimensi perkalian tetap panjang pangkat tiga.

### Contoh bandingkan dua metode

Daerah $0\le x\le2$, $0\le y\le x^2$, diputar sekitar sumbu $y$. Metode kulit:

```math
V=2\pi\int_0^2 x\cdot x^2\,dx=8\pi.
```

Jika memilih washer terhadap $y$, untuk $0\le y\le4$ kita memiliki $x$ dari $\sqrt y$ sampai 2. Maka $R=2,r=\sqrt y$.

```math
V=\pi\int_0^4(4-y)\,dy=8\pi.
```

Kedua metode mengukur benda yang sama. Kesamaan bukan kebetulan, melainkan karena masing-masing memberi pemisahan ruang yang tidak tumpang tindih.

### Identitas analitis ketika dua metode bertemu

R4 Appendix soal 7 hlm. 406 memotivasi kesamaan tertentu antara disk dan shell melalui fungsi invers. Ambil $f$ nonnegatif, terdiferensialkan kontinu, meningkat ketat pada $[a,b]$. Substitusi $y=f(x)$ memberi

```math
2\pi\int_{f(a)}^{f(b)}y f^{-1}(y)\,dy
=2\pi\int_a^b x f(x)f'(x)\,dx.
```

Karena $(f^2)'=2ff'$, integrasi parsial menghasilkan

```math
2\pi\int_{f(a)}^{f(b)}y f^{-1}(y)\,dy
=\pi[b f(b)^2-a f(a)^2]-\pi\int_a^b f(x)^2\,dx.
```

Untuk interpretasi volume, ambil $0\le a\lt b$: ruas kanan adalah volume silinder radius $f(b)$ dan panjang $b$, dikurangi silinder radius $f(a)$ dan panjang $a$, dikurangi benda dengan disk radius $f(x)$ di $[a,b]$. Ruang yang tersisa memiliki kulit radius $y$ dengan tinggi $f^{-1}(y)$ pada $[f(a),f(b)]$. Hubungan tersebut menunjukkan secara analitis bahwa dua pemilihan irisan konsisten; tidak perlu mengasumsikan turunan invers berhingga di setiap ujung.

### Bahaya dua sisi poros

Ambil persegi panjang $-1\le x\le1$, $0\le y\le2$ dan putar tentang $x=0$. Jika langsung mengintegralkan $2\pi|x|$ kali tinggi dari $-1$ ke 1, hasilnya $4\pi$. Tetapi kedua sisi menghasilkan **kulit yang sama** pada radius $r=|x|$. Benda hasil rotasi adalah silinder radius satu, tinggi dua, volume $2\pi$.

Perbaikan: untuk radius $r\gt 0$, kumpulkan interval vertikal dari kedua titik $x=k-r$ dan $x=k+r$ yang ada dalam daerah. Panjang tinggi yang benar ialah panjang union interval tersebut; bukan otomatis penjumlahan.

```math
V=2\pi\int_0^{R_{\max}} r\,H(r)\,dr,
```

dengan $H(r)$ panjang total interval vertikal union pada radius itu. Rumus ini berlaku untuk benda yang dapat dipartisi menjadi shell teratur seperti di atas.

Jika interval kedua sisi saling terpisah, panjangnya boleh dijumlahkan; jika overlap, hitung bagian overlap satu kali. Sebagai contoh, jika pada radius $r$ sisi kiri mempunyai tinggi vertikal $[0,2]$ dan kanan $[1,4]$, union adalah $[0,4]$ sehingga panjang empat, bukan lima.

### Torus

Putar disk $(x-a)^2+y^2\le b^2$, $a\gt b\gt 0$, sekitar sumbu $y$. Torus adalah benda berbentuk cincin tiga dimensi. Poros berada di luar disk, jadi tiap radius unik. Pada $a-b\le x\le a+b$, tinggi kulit $2\sqrt{b^2-(x-a)^2}$.

```math
V=4\pi\int_{a-b}^{a+b}x\sqrt{b^2-(x-a)^2}\,dx.
```

Substitusi $t=x-a$. Suku $t\sqrt{b^2-t^2}$ ganjil dan integralnya nol pada $[-b,b]$. Suku sisa memakai luas setengah lingkaran:

```math
V=4\pi a\int_{-b}^b\sqrt{b^2-t^2}\,dt
=2\pi^2ab^2.
```

Hipotesis $a\gt b$ memastikan disk tidak melintasi poros; formula ini tidak boleh dipakai tanpa pemeriksaan pada kasus torus yang menyeberangi poros.

### Memilih disk, washer atau shell

- Jika irisan tegak lurus poros memberikan satu disk atau cincin dengan radius mudah ditulis, gunakan metode penampang.
- Jika irisan sejajar poros memberikan kulit dengan tinggi mudah ditulis dan setiap radius unik, shell lebih efisien.
- Jika poros melintasi daerah, periksa apakah disk menjadi tanpa lubang dan apakah radius shell tertelusuri dua kali.
- Jika metode memerlukan fungsi invers yang rumit, coba arah irisan lain. Tidak ada metode yang selalu paling pendek.
- Luas permukaan putar adalah masalah lain; keliling kali tinggi tidak memberikan volumenya tanpa ketebalan, dan bukan formula luas permukaan kurva melengkung.

## Latihan bertahap

Tulis irisan yang dipilih, batas integrasi dan satuan. Pada rotasi, gambarkan poros dan ukur jarak radius dari poros, bukan dari sumbu yang kebetulan digunakan dalam persamaan.

### A. Luas Kartesius (1–10)

1. Cari luas di antara $y=x+2$ dan $y=x^2$ pada $[0,1]$.
2. Cari luas antara $y=x$ dan $y=x^2$ pada $[0,1]$.
3. Hitung luas antara $y=x$ dan $y=x^3$ pada $[-1,1]$.
4. Hitung $\int_{-1}^1(x-x^3)dx$; bandingkan dengan nomor 3.
5. Cari luas tertutup oleh $y=3-x^2$ dan $y=2$.
6. Cari luas antara $x=y^2$ dan $x=4$ untuk $-2\le y\le2$.
7. Daerah tertutup oleh $x=2y$ dan $x=y^2$. Gunakan irisan horizontal.
8. Cari luas segitiga $(0,0),(3,0),(2,4)$ dengan irisan horizontal.
9. Daerah terdiri dari dua bagian vertikal $0\le y\le1$ dan $2\le y\le x+3$ pada $0\le x\le2$. Hitung luas union.
10. Untuk $y=|x|$ dan $y=2$ pada $[-2,2]$, hitung luas di antaranya; apakah boleh memakai simetri?

### B. Luas polar (11–20)

11. Temukan luas sektor radius tiga dan sudut $\pi/4$.
12. Hitung luas disk $r=4$ dengan integral polar.
13. Hitung luas daerah $0\le r\le3\theta$ untuk $0\le\theta\le1$.
14. Hitung luas antara cincin $r=1$ dan $r=3$ pada sudut $0\le\theta\le\pi/2$.
15. Hitung luas satu kelopak $r=\sin(2\theta)$ pada $[0,\pi/2]$.
16. Hitung luas tertutup satu putaran kurva $r=1+\cos\theta$ pada $[0,2\pi]$.
17. Untuk $r=2\sin\theta$ pada $[0,\pi]$, tentukan luas. Identifikasi lingkarannya.
18. Apakah $\frac12\int_0^{2\pi}(2\sin\theta)^2d\theta$ memberi luas lingkaran pada nomor 17? Jelaskan.
19. Untuk $r=2+\sin\theta$ dan $r=2-\sin\theta$, hitung luas di antara dua radius pada semua sinar, dengan mengurutkan radius luar dan dalam.
20. Jika $r(\theta)=3$ dan integral orientasi dari $1$ ke 0, berapa nilai integral sektor bertanda? Berapa luas fisiknya?

### C. Penampang ruang (21–30)

21. Prisma memiliki penampang persegi panjang $3\times5$ dan panjang 7. Hitung volume.
22. Piramida memiliki alas persegi sisi 4 dan tinggi 9. Hitung volume melalui skala penampang.
23. Kerucut berjari-jari alas 3, tinggi 6. Gunakan formula integral.
24. Penampang tegak lurus $x$ adalah persegi dengan sisi $2x+1$ untuk $0\le x\le2$. Hitung volume.
25. Penampang adalah segitiga sama sisi dengan sisi $x$ pada $0\le x\le3$. Hitung volume.
26. Penampang persegi panjang memiliki sisi $x+1$ dan $2-x$ untuk $0\le x\le1$. Hitung volume.
27. Alas benda adalah lingkaran $x^2+y^2\le1$. Penampang tegak lurus $x$ berupa persegi dengan sisi sama dengan lebar alas. Hitung volume.
28. Untuk alas yang sama, penampang berupa segitiga sama sisi dengan sisi sama dengan lebar alas. Hitung volume.
29. Hitung volume perpotongan dua silinder tegak lurus berjari-jari 2 melalui irisan persegi.
30. Sebutkan syarat yang cukup bagi $V=\int A(x)dx$. Apakah keserupaan penampang merupakan syarat wajib?

### D. Disk dan washer (31–40)

31. Putar daerah $0\le x\le2$, $0\le y\le x$ sekitar sumbu $x$. Hitung volume.
32. Putar $0\le x\le1$, $0\le y\le\sqrt x$ sekitar sumbu $x$.
33. Putar daerah $0\le x\le2$, $1\le y\le x+1$ sekitar sumbu $x$.
34. Putar $0\le x\le1$, $x\le y\le2$ sekitar $y=-1$.
35. Putar $0\le x\le1$, $0\le y\le x+1$ sekitar $y=1$. Tentukan radius.
36. Putar persegi panjang $0\le x\le3$, $-2\le y\le1$ sekitar $y=0$. Hitung volume tanpa penghitungan ganda.
37. Putar $0\le y\le2$, $1\le x\le y+1$ sekitar $x=0$.
38. Putar $0\le y\le1$, $0\le x\le y$ sekitar $x=2$.
39. Bola radius 3 dilubangi sepanjang diameter oleh silinder radius $\sqrt5$. Hitung volume sisa.
40. Ellipsoid rotasi diperoleh dari $x^2/9+y^2/4=1$ diputar sekitar sumbu $x$. Hitung volume.

### E. Kulit silinder (41–50)

41. Putar $0\le x\le2$, $0\le y\le3$ sekitar sumbu $y$ dengan shell.
42. Putar $1\le x\le3$, $0\le y\le x$ sekitar sumbu $y$.
43. Putar $0\le x\le2$, $0\le y\le2-x$ sekitar $x=-1$.
44. Putar $0\le y\le3$, $0\le x\le y$ sekitar $y=0$ dengan shell horizontal.
45. Daerah $0\le x\le1$, $x^2\le y\le x$ diputar sekitar $y$. Hitung dengan shell.
46. Periksa hasil nomor 45 dengan washer horizontal.
47. Putar $-2\le x\le2$, $0\le y\le1$ sekitar $x=0$. Mengapa menjumlahkan kedua sisi tidak sah? Hitung volume.
48. Pada masing-masing radius $0\lt r\lt 2$, sisi kiri daerah memberi $y\in[0,3]$ dan sisi kanan $y\in[2,5]$. Putar sekitar sumbu $y$. Hitung volume union.
49. Pada kondisi yang sama dengan nomor 48, ganti interval kanan menjadi $[4,6]$. Hitung volume.
50. Torus diperoleh dengan memutar disk $(x-5)^2+y^2\le4$ sekitar sumbu $y$. Hitung volume.

## Solusi latihan

1. Selisih $x+2-x^2\ge0$ pada selang. Integral $[x^2/2+2x-x^3/3]_0^1=13/6$ satuan persegi.
2. $x\ge x^2$ pada $[0,1]$. Integral $1/2-1/3=1/6$.
3. Pada $[0,1]$, selisih $x-x^3\ge0$. Pada $[-1,0]$, selisih berlawanan. Simetri nilai absolut memberi $2\int_0^1(x-x^3)dx=1/2$.
4. Nol karena integran ganjil; luas fisik dari nomor 3 ialah $1/2$. Nilai absolut integral bukan luas total.
5. Titik potong $\pm1$. Tinggi $1-x^2$. Integral $2(1-1/3)=4/3$.
6. Lebar $4-y^2\ge0$. Integral $[4y-y^3/3]_{-2}^2=32/3$.
7. Potong di $y=0,2$; kanan $2y$, kiri $y^2$. Integral $[y^2-y^3/3]_0^2=4/3$.
8. Untuk $0\le y\le4$, kiri $x=y/2$, kanan $x=3-y/4$. Luas $\int_0^4(3-3y/4)dy=6$.
9. Panjang irisan $1+(x+3-2)=x+2$. Integral $[x^2/2+2x]_0^2=6$; celah $1\lt y\lt 2$ tidak dihitung.
10. Tinggi $2-|x|$ genap. Luas $2\int_0^2(2-x)dx=4$.
11. $\frac12(3^2)(\pi/4)=9\pi/8$.
12. $\frac12\int_0^{2\pi}16d\theta=16\pi$.
13. $\frac12\int_0^1 9\theta^2d\theta=3/2$.
14. Radius luar tiga, dalam satu. Luas $\frac12(9-1)(\pi/2)=2\pi$.
15. $\frac12\int_0^{\pi/2}\sin^2(2\theta)d\theta=\pi/8$.
16. $\frac12\int_0^{2\pi}(1+2\cos\theta+\cos^2\theta)d\theta=(2\pi+\pi)/2=3\pi/2$.
17. Luas $\frac12\int_0^\pi4\sin^2\theta\,d\theta=\pi$. Dari $r^2=2r\sin\theta$, $x^2+(y-1)^2=1$, lingkaran radius satu berpusat $(0,1)$.
18. Tidak. Pada bagian $[\pi,2\pi]$, radius negatif menelusuri lingkaran yang sama. Integral memberi $2\pi$, dua kali luas.
19. Selisih kuadrat $(2+\sin\theta)^2-(2-\sin\theta)^2=8\sin\theta$. Luas $\frac12\int_0^{2\pi}8|\sin\theta|d\theta=16$.
20. Integral bertanda $\frac12\int_1^0 9\,d\theta=-9/2$. Luas sektor sebenarnya $9/2$.
21. $15\cdot7=105$ satuan kubik.
22. $A(x)=16(x/9)^2$ dari puncak. Integral $16\cdot9/3=48$.
23. $A(x)=\pi(3x/6)^2$, volume $\pi(3^2)(6)/3=18\pi$.
24. $\int_0^2(4x^2+4x+1)dx=32/3+8+2=62/3$.
25. Luas segitiga sama sisi $\sqrt3 x^2/4$. Volume $\frac{\sqrt3}4\int_0^3 x^2dx=9\sqrt3/4$.
26. $\int_0^1(x+1)(2-x)dx=\int_0^1(2+x-x^2)dx=13/6$.
27. Lebar alas $2\sqrt{1-x^2}$. Luas persegi $4(1-x^2)$. Volume $\int_{-1}^1 4(1-x^2)dx=16/3$.
28. Luas segitiga $\sqrt3(1-x^2)$. Integral pada $[-1,1]$ memberi $4\sqrt3/3$.
29. $A(z)=4(4-z^2)$ untuk $-2\le z\le2$. Volume $16(2^3)/3=128/3$.
30. Benda terbatas terukur Jordan dengan penampang terukur dan fungsi luas penampang Riemann-integrabel merupakan syarat cukup. Keserupaan tidak wajib; persegi panjang dengan rasio sisi berubah pun sah.
31. Disk radius $x$. Volume $\pi\int_0^2x^2dx=8\pi/3$.
32. Disk radius $\sqrt x$. Volume $\pi\int_0^1x dx=\pi/2$.
33. Washer $R=x+1,r=1$. Integran $\pi(x^2+2x)$; volume $\pi(8/3+4)=20\pi/3$.
34. Poros $-1$, $R=3,r=x+1$. Volume $\pi\int_0^1(9-(x+1)^2)dx=20\pi/3$.
35. Poros dilintasi setiap irisan. Jarak ujung $1$ dan $x$. Karena $x\le1$, radius luar satu, dalam nol. Volume $\pi$.
36. Poros di dalam, radius luar dua, dalam nol. Volume $\pi(2^2)(3)=12\pi$. Sisi $0\le y\le1$ tidak membentuk volume tambahan.
37. Pada irisan horizontal, $R=y+1,r=1$. Volume $\pi\int_0^2(y^2+2y)dy=20\pi/3$.
38. Poros kanan, $R=2,r=2-y$. Volume $\pi\int_0^1(4-(2-y)^2)dy=\pi(2-1/3)=5\pi/3$.
39. $h=\sqrt{9-5}=2$. Volume $4\pi h^3/3=32\pi/3$.
40. $a=3,b=2$; volume $4\pi ab^2/3=16\pi$.
41. $V=2\pi\int_0^2 3x dx=12\pi$.
42. Radius $x$, tinggi $x$. Volume $2\pi\int_1^3x^2dx=52\pi/3$.
43. Radius $x+1$, tinggi $2-x$. Volume $2\pi\int_0^2(2+x-x^2)dx=20\pi/3$.
44. Radius $y$, tinggi horizontal $y$. Volume $2\pi\int_0^3 y^2dy=18\pi$.
45. Radius $x$, tinggi $x-x^2$. Volume $2\pi\int_0^1(x^2-x^3)dx=\pi/6$.
46. Untuk $0\le y\le1$, $y\le x\le\sqrt y$, sehingga washer $R=\sqrt y,r=y$. Volume $\pi\int_0^1(y-y^2)dy=\pi/6$.
47. Radius $r$ berasal dari dua titik $x=\pm r$ dengan interval tinggi identik. Hitung satu sisi: $2\pi\int_0^2r dr=4\pi$, juga volume silinder radius dua tinggi satu.
48. Union interval vertikal $[0,5]$, tinggi lima. Volume $2\pi\int_0^2 5r dr=20\pi$.
49. Kedua interval terpisah, panjang total $3+2=5$, volume tetap $20\pi$. Celah antara 3 dan 4 tidak dihitung.
50. $a=5,b=2$. Rumus torus $2\pi^2ab^2$ memberi $40\pi^2$.

## Evaluasi mandiri

1. Temukan luas antara $y=x^2-1$ dan $y=1-x$ pada $[-2,2]$. Cari semua perpotongan, pecah tanda dengan benar.
2. Temukan luas daerah segitiga $(0,0),(6,0),(2,4)$ dengan irisan vertikal dan horizontal; periksa kesamaan.
3. Buktikan formula luas polar dengan sektor dalam dan luar, dengan menyatakan hipotesis tidak tumpang tindih.
4. Untuk kurva $r=3\cos\theta$ pada $[-\pi/2,\pi/2]$, hitung luas dan identifikasi lingkaran. Berapa hasil integral jika mengulang sudut satu putaran penuh?
5. Sebuah benda mempunyai alas elips $x^2/4+y^2\le1$ dan penampang tegak lurus $x$ berbentuk persegi dengan sisi sama panjang lebar alas. Hitung volume.
6. Turunkan rumus volume piramida dari integral dan jelaskan skala panjang versus skala luas.
7. Putar $0\le x\le3$, $0\le y\le x$ sekitar $y=1$. Tentukan rentang ketika radius luar berubah dan hitung volume.
8. Putar daerah $0\le x\le2$, $0\le y\le\sqrt{x}$ sekitar sumbu $y$. Hitung menggunakan shell dan washer.
9. Benda hasil putaran persegi panjang $-1\le x\le2$, $0\le y\le3$ sekitar sumbu $y$. Hitung volume dengan union radius. Bandingkan dengan hasil penjumlahan shell dari kedua sisi tanpa koreksi.
10. Buktikan volume torus untuk $a\gt b\gt 0$ dengan metode shell. Jelaskan mengapa hipotesis poros di luar disk digunakan.

## Solusi evaluasi

1. Selisih $(1-x)-(x^2-1)=2-x-x^2$. Akar $x=-2,1$. Selisih nonnegatif pada $[-2,1]$, negatif pada $[1,2]$. Luas $\int_{-2}^1(2-x-x^2)dx+\int_1^2(x^2+x-2)dx$. Bagian pertama $9/2$, kedua $11/6$, jumlah $19/3$.
2. Vertikal: batas atas $2x$ untuk $0\le x\le2$, dan $6-x$ untuk $2\le x\le6$. Luas $[x^2]_0^2+[6x-x^2/2]_2^6=4+8=12$. Horizontal: kiri $x=y/2$, kanan $x=6-y$, $0\le y\le4$. Luas $\int_0^4(6-3y/2)dy=12$.
3. Tetapkan $r=f(\theta)\ge0$ kontinu, rentang sudut paling panjang $2\pi$ tanpa pengulangan sinar interior. Minimum dan maksimum radius pada potongan memberi sektor dalam-luar berluas $\frac12m_i^2\Delta\theta_i$ dan $\frac12M_i^2\Delta\theta_i$. Jumlah sektor mengapit luas daerah. Karena $f^2$ kontinu, jumlah bawah dan atas menyatu saat mesh menuju nol. Jadi luas $\frac12\int f^2$.
4. Luas $\frac92\int_{-\pi/2}^{\pi/2}\cos^2\theta\,d\theta=9\pi/4$. Lingkaran $x^2+y^2=3x$, pusat $(3/2,0)$, radius $3/2$. Interval sepanjang $2\pi$ mengulangi kurva dengan radius negatif sehingga rumus bertanda positif memberi $9\pi/2$, dua kali luas.
5. Lebar alas pada $x$ ialah $2\sqrt{1-x^2/4}$. Luas persegi $4-x^2$. Volume $\int_{-2}^2(4-x^2)dx=32/3$.
6. Pada jarak $x$ dari puncak, penampang sejajar alas memiliki skala panjang $x/h$. Luas skala kuadrat, sehingga $A(x)=A_0x^2/h^2$. Integral hingga alas memberi $A_0h/3$.
7. $0\le x\le1$: radius $R=1,r=1-x$. $1\le x\le2$: poros di dalam, $R=1,r=0$. $2\le x\le3$: poros di dalam, ujung atas lebih jauh, $R=x-1,r=0$. Volume $\pi[2/3+1+\int_2^3(x-1)^2dx]=\pi(2/3+1+7/3)=4\pi$.
8. Shell: $2\pi\int_0^2x^{3/2}dx=2\pi(2/5)2^{5/2}=16\pi\sqrt2/5$. Washer: $0\le y\le\sqrt2$, $y^2\le x\le2$. Volume $\pi\int_0^{\sqrt2}(4-y^4)dy=\pi(4\sqrt2-4\sqrt2/5)=16\pi\sqrt2/5$.
9. Union radius $[0,2]$, tinggi tiga. Volume $2\pi\int_0^2 3rdr=12\pi$. Penjumlahan salah dari kedua sisi memberi $2\pi[3\int_0^1rdr+3\int_0^2rdr]=15\pi$, menghitung radius $0\lt r\lt 1$ dua kali.
10. Radius $x\in[a-b,a+b]$ tunggal karena semua $x\gt 0$ dan poros di luar disk. Tinggi $2\sqrt{b^2-(x-a)^2}$. Dengan $t=x-a$, volume $4\pi\int_{-b}^b(t+a)\sqrt{b^2-t^2}dt$. Suku ganjil bernilai nol, suku lain $4\pi a$ dikali luas setengah lingkaran $\pi b^2/2$. Hasil $2\pi^2ab^2$. Jika disk melintasi poros, radius pada kedua sisi dapat menghasilkan kulit yang sama; argumen ini tidak otomatis berlaku.

## Ringkasan dan audit belajar

Luas Kartesius menjumlahkan panjang irisan. Periksa perpotongan, pergantian urutan, dan irisan yang terputus. Luas polar menjumlahkan sektor lingkaran, bukan persegi panjang; radius bertanda dan pengulangan sinar harus diperiksa.

Volume diperoleh dari integral luas penampang untuk benda teratur. Penampang tidak harus serupa. Metode disk dan washer mengukur penampang tegak lurus poros; radius adalah jarak nyata dari garis poros dan radius dalam nol saat poros dilintasi. Shell memakai cincin tebal dan irisan sejajar poros; jika kedua sisi daerah menghasilkan radius sama, gabungkan interval yang bertumpang tindih sebelum integrasi.

R4 Appendix hlm. 403–408 juga mengembangkan luas permukaan putar, termasuk bola/ellipsoid/torus dan terompet tak hingga, sedangkan R6 Bab 9–10 mencakup nilai rata-rata, panjang kurva, dan luas permukaan. Bagian ini menyelesaikan luas dan volume; keluarga panjang, permukaan, dan aplikasi lainnya diulas pada locator sesudahnya, bukan dihitung selesai di sini.
