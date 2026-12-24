# Bab 8.1 A — Kurva berparameter dan panjang busur

Pada bab integral sebelumnya, kita menggunakan integral untuk mengukur luas dan volume. Sekarang kita ingin mengukur panjang sepanjang suatu lintasan.

Jarak lurus antara dua titik tidak selalu sama dengan panjang perjalanan. Jika kita bergerak mengikuti setengah lingkaran dari satu ujung diameter ke ujung lain, jarak lurusnya adalah diameter; perjalanan kita lebih panjang.

Untuk mendefinisikan panjang lintasan secara tepat, kita harus terlebih dahulu memahami apa arti kurva berparameter.

## Kurva vektor, kecepatan, dan orientasi (CII08.01)

Kata **parameter** berasal dari gagasan Yunani tentang suatu besaran pengukur tambahan. Dalam bab ini, parameter adalah bilangan yang digunakan untuk menentukan posisi sepanjang kurva.

Misalnya, suatu kurva di bidang dapat ditulis

```math
\mathbf r(t)=(x(t),y(t)),\qquad t\in[a,b].
```

Kurva ruang dapat ditulis

```math
\mathbf r(t)=(x(t),y(t),z(t)).
```

Kita menganggap kurva sebagai suatu fungsi bernilai vektor: dari satu nilai parameter $t$, kita memperoleh satu titik atau vektor posisi.

Jika parameter adalah waktu, $\mathbf r(t)$ dapat menggambarkan gerakan. Tetapi secara matematis parameter tidak harus berupa waktu; ia dapat berupa sudut, panjang, atau bilangan bantu yang kita pilih.

### Grafik dan kurva yang bukan grafik

Grafik $y=f(x)$ dapat dinyatakan dengan $\mathbf r(t)=(t,f(t))$.

Sebaliknya, kurva tidak selalu dapat dituliskan sebagai grafik satu fungsi $y=f(x)$.

Lingkaran radius $R\gt 0$ adalah contoh:

```math
\mathbf r(t)=(R\cos t,R\sin t),\quad 0\le t\le2\pi.
```

Untuk nilai horizontal $x=0$, kita bisa memperoleh dua nilai vertikal, yaitu $R$ dan $-R$. Jadi seluruh lingkaran bukan grafik satu fungsi $y=f(x)$.

Parameter menyelesaikan masalah representasi: setiap nilai $t$ tetap menentukan satu titik tertentu.

### Lintasan dan himpunan titik yang sama

Dua fungsi kurva dapat menghasilkan himpunan titik yang sama, tetapi menelusurinya dengan cara berbeda.

```math
\mathbf c(t)=(\cos t,\sin t),\quad 0\le t\le2\pi,
```

```math
\mathbf d(t)=(\cos t,-\sin t),\quad 0\le t\le2\pi.
```

Keduanya menghasilkan lingkaran satuan. Kurva pertama bergerak berlawanan arah jarum jam, sedangkan kurva kedua bergerak searah jarum jam.

Perbedaan ini disebut **orientasi**, yaitu arah penelusuran.

Kurva $\mathbf e(t)=(\cos t,\sin t)$ dengan $0\le t\le4\pi$ juga menghasilkan himpunan titik yang sama, tetapi lingkaran ditelusuri dua kali. Panjang lintasan tersebut akan dua kali lebih besar, meskipun gambar geometrisnya sama.

### Limit vektor

Untuk mengukur kedekatan dua titik, gunakan norma Euclid:

```math
\|\mathbf v\|=\sqrt{v_1^2+\cdots+v_n^2}.
```

Definisi limit vektor adalah

```math
\lim_{t\to a}\mathbf r(t)=\mathbf p
```

jika untuk setiap $\varepsilon\gt 0$ terdapat $\delta\gt 0$ sehingga $0\lt |t-a|\lt \delta$ mengakibatkan $\|\mathbf r(t)-\mathbf p\|\lt \varepsilon$.

Jadi definisinya mirip limit fungsi real, hanya jarak antara nilai fungsi diukur dengan norma.

Limit ini setara dengan limit setiap komponen. Alasannya: setiap selisih koordinat bernilai mutlak tidak lebih besar dari norma selisih vektor. Sebaliknya, norma tersebut paling besar jumlah nilai mutlak semua komponen. Mengendalikan setiap komponen sampai $\varepsilon/n$ cukup untuk mengendalikan norma sampai $\varepsilon$.

### Turunan kurva vektor

Definisikan turunan di $t$ sebagai

```math
\mathbf r'(t)=\lim_{h\to0}
\frac{\mathbf r(t+h)-\mathbf r(t)}{h}.
```

Pembagian oleh $h$ berarti perkalian vektor dengan skalar $1/h$. Berkat kesetaraan limit komponen, hasilnya

```math
\mathbf r'(t)=(x'(t),y'(t),z'(t))
```

untuk kurva ruang (hilangkan komponen $z$ untuk bidang).

Jika $t$ menyatakan waktu, $\mathbf v(t)=\mathbf r'(t)$ disebut **vektor kecepatan** (*velocity*). Besarnya disebut **kelajuan** (*speed*):

```math
v(t)=\|\mathbf r'(t)\|.
```

Inilah perbedaan mendasar: kecepatan adalah vektor dan memiliki arah, sedangkan kelajuan adalah bilangan nonnegatif.

Sebagai contoh, $\mathbf r(t)=(3t,4t)$ mempunyai kecepatan $(3,4)$ dan kelajuan 5. Jika koordinat diukur dalam meter dan $t$ dalam detik, kelajuannya 5 meter per detik.

Vektor $\mathbf a(t)=\mathbf r''(t)$, jika ada, adalah percepatan.

### Aturan turunan yang masih berlaku

Penjumlahan kurva dan perkalian dengan fungsi skalar didefinisikan per komponen.

```math
(\mathbf r+\mathbf q)'=\mathbf r'+\mathbf q',
\quad
(f\mathbf r)'=f'\mathbf r+f\mathbf r'.
```

Untuk hasil kali titik, aturan hasil kali berlaku:

```math
(\mathbf r\cdot\mathbf q)'=
\mathbf r'\cdot\mathbf q+\mathbf r\cdot\mathbf q'.
```

Di bidang, determinan dua vektor $\det(\mathbf r,\mathbf q)$ juga memenuhi aturan turunan serupa, karena determinan bilinear.

Jika $\mathbf p(u)=\mathbf r(h(u))$ merupakan **parameterisasi ulang**, aturan rantai memberi

```math
\mathbf p'(u)=h'(u)\mathbf r'(h(u)).
```

Jika $h'(u)\gt 0$, arah vektor kecepatan dipertahankan. Jika $h'(u)\lt 0$, arahnya dibalik.

### Garis singgung dan titik berhenti

Pada titik dengan $\mathbf r'(t_0)\ne\mathbf0$, garis singgungnya adalah

```math
\mathbf l(\lambda)=\mathbf r(t_0)+\lambda\mathbf r'(t_0),
\qquad \lambda\in\mathbb R.
```

Simbol $\lambda$ hanya parameter garis, bukan waktu gerak kurva.

Kurva disebut **regular** jika turunannya tidak nol pada seluruh interval yang sedang dibahas. Kata regular mengacu pada keteraturan lokal: ada arah singgung yang dapat ditentukan langsung dari turunan.

Jika $\mathbf r'(t_0)=\mathbf0$, formula di atas hanya menghasilkan satu titik, bukan garis. Ini tidak otomatis berarti kurva tidak memiliki garis singgung geometris; kita harus menyelidiki arah garis sekan.

Contoh $\mathbf r(t)=(t^3,t^6)$ terletak pada parabola $y=x^2$, tetapi $\mathbf r'(0)=\mathbf0$. Parabola tetap memiliki garis singgung horizontal di asal. Parameterisasi ini hanya membuat laju mendekati nol di titik tersebut.

Contoh lain $\mathbf q(t)=(t|t|,t^2)$ memiliki gambar $y=|x|$. Kedua turunannya nol di asal, tetapi gambar memiliki sudut dengan dua garis singgung satu sisi yang berbeda. Jadi turunan nol dapat menyembunyikan bentuk sudut.

### Menjadi grafik secara lokal

Jika $x(t)$ satu-ke-satu pada interval $I$, maka ada invers $t=h(x)$ di gambar $x(I)$, dan

```math
y=f(x)=y(h(x)).
```

Jika $x'(t)\ne0$, aturan rantai memberikan

```math
\frac{dy}{dx}=\frac{y'(t)}{x'(t)},
\qquad
\frac{d^2y}{dx^2}
=\frac{x'(t)y''(t)-y'(t)x''(t)}{(x'(t))^3}
```

untuk kurva $C^2$.

Jika $x'(t_0)=0$ tetapi $y'(t_0)\ne0$, pembagian itu tidak sah. Namun vektor singgung vertikal, sehingga garis singgung adalah $x=x(t_0)$.

Jika kita memakai $y$ sebagai variabel dan $y'\ne0$, kita dapat menyatakan grafik $x=g(y)$ secara lokal.

### Dua aplikasi ortogonalitas

Jika kurva memiliki norma konstan $\|\mathbf r(t)\|=R$, maka

```math
\mathbf r(t)\cdot\mathbf r'(t)=0.
```

Sebab $\mathbf r\cdot\mathbf r=R^2$ dan aturan hasil kali memberi $2\mathbf r\cdot\mathbf r'=0$. Jadi kecepatan menyinggung lingkaran atau bola, tegak lurus vektor radial.

Lebih umum, jika titik $\mathbf r(t_0)$ merupakan titik terdekat atau terjauh dari titik tetap $\mathbf p$ pada interior interval dan kurva regular di sana, maka

```math
(\mathbf r(t_0)-\mathbf p)\cdot\mathbf r'(t_0)=0.
```

Buktinya dengan menurunkan fungsi kuadrat jarak $\|\mathbf r(t)-\mathbf p\|^2$ pada ekstrem interior. Jika $\mathbf r(t_0)=\mathbf p$, vektor jarak nol sehingga tidak menentukan arah normal. Jika ekstrem berada di ujung interval, turunan nol tidak otomatis berlaku.

Ada pula hubungan dengan Teorema Rolle. Jika $\mathbf r(a)\ne\mathbf r(b)$, ambil vektor $\mathbf n$ yang tegak lurus tali busur di bidang. Fungsi skalar $g(t)=\mathbf n\cdot\mathbf r(t)$ memiliki nilai sama di kedua ujung. Maka untuk suatu $t_0$ interior, $g'(t_0)=\mathbf n\cdot\mathbf r'(t_0)=0$. Jika $\mathbf r'(t_0)\ne0$, vektor singgung sejajar tali busur. Untuk kurva ruang, satu kondisi ortogonalitas tidak cukup untuk menjamin kesejajaran dua vektor; pernyataan ini khusus bidang.

## Panjang busur sebagai supremum panjang poligon (CII08.02)

Kata **busur** berarti bagian dari kurva. Kita tidak akan mendefinisikan panjang busur hanya dengan mengatakan bahwa ia adalah integral. Kita akan menurunkan rumus integral dari pengukuran poligon.

### Poligon yang mengikuti kurva

Misalkan $\mathbf r:[a,b]\to\mathbb R^n$ kontinu. Pilih suatu partisi

```math
a=t_0\lt t_1\lt \cdots\lt t_m=b.
```

Hubungkan berturut-turut titik $\mathbf r(t_0),\dots,\mathbf r(t_m)$ dengan ruas garis. Panjang poligon itu adalah

```math
L_P=\sum_{i=1}^m\|\mathbf r(t_i)-\mathbf r(t_{i-1})\|.
```

Jika kita menambah sebuah titik partisi, panjang poligon tidak berkurang. Ini adalah akibat ketaksamaan segitiga:

```math
\|\mathbf p-\mathbf q\|
\le\|\mathbf p-\mathbf z\|+\|\mathbf z-\mathbf q\|.
```

Karena itu, definisi panjang lintasan adalah

```math
L=\sup_P L_P.
```

Kata **supremum** berarti batas atas terkecil. Jika himpunan panjang poligon tidak terbatas di atas, lintasan memiliki panjang tak hingga dan disebut tidak dapat disearahkan (*nonrectifiable*). Jika supremumnya berhingga, lintasan disebut *rectifiable*.

### Panjang kurva tidak kurang dari tali busur

Partisi paling sederhana menggunakan kedua ujung saja. Jadi

```math
L\ge\|\mathbf r(b)-\mathbf r(a)\|.
```

Inilah pernyataan tepat dari gagasan bahwa perjalanan lurus adalah yang terpendek.

Jika kurva melewati satu titik di luar ruas garis kedua ujung, ketaksamaan segitiga ketat untuk poligon yang memuat titik tersebut. Maka panjangnya lebih besar dari jarak langsung.

Tetapi perjalanan sepanjang garis yang berbalik arah pun bisa lebih panjang. Memiliki gambar berupa satu ruas tidak menjamin bahwa ruas tersebut ditelusuri hanya sekali.

### Teorema panjang untuk kurva C¹

Asumsikan $\mathbf r$ terdiferensialkan kontinu pada interval tertutup $[a,b]$. Kita ingin membuktikan

```math
\boxed{L=\int_a^b\|\mathbf r'(t)\|dt}.
```

Kita buktikan kedua ketaksamaan.

**Pertama: poligon tidak lebih panjang daripada integral kelajuan.**

Dari Teorema Dasar Kalkulus per komponen,

```math
\mathbf r(t_i)-\mathbf r(t_{i-1})
=\int_{t_{i-1}}^{t_i}\mathbf r'(t)dt.
```

Untuk vektor kontinu $\mathbf v(t)$ berlaku $\|\int\mathbf v\|\le\int\|\mathbf v\|$. Ini diperoleh dengan menerapkan ketaksamaan segitiga pada jumlah Riemann, lalu mengambil limit.

Maka

```math
L_P\le \sum_{i=1}^m\int_{t_{i-1}}^{t_i}\|\mathbf r'(t)\|dt
=\int_a^b\|\mathbf r'(t)\|dt.
```

Karena ini berlaku untuk setiap partisi, supremum juga tidak melebihi integral.

**Kedua: integral dapat didekati oleh panjang poligon.**

Kita menggunakan kontinuitas seragam $\mathbf r'$ pada interval kompak.

Untuk setiap $\varepsilon\gt 0$, ada $\delta\gt 0$ sehingga $\|\mathbf r'(u)-\mathbf r'(v)\|\lt \varepsilon$ jika $|u-v|\lt \delta$. Pilih partisi dengan lebar maksimum kurang dari $\delta$.

Pada setiap potongan, pilih $\tau_i$ di dalamnya dan tulis

```math
\begin{aligned}
\mathbf r(t_i)-\mathbf r(t_{i-1})
&=\mathbf r'(\tau_i)(t_i-t_{i-1})+\mathbf E_i,\\
\mathbf E_i&=\int_{t_{i-1}}^{t_i}
(\mathbf r'(t)-\mathbf r'(\tau_i))dt.
\end{aligned}
```

Galat memenuhi $\|\mathbf E_i\|\le\varepsilon(t_i-t_{i-1})$.

Ketaksamaan segitiga terbalik mengatakan bahwa $|\|\mathbf u+\mathbf v\|-\|\mathbf u\||\le\|\mathbf v\|$. Terapkan pada persamaan di atas:

```math
\left|\|\mathbf r(t_i)-\mathbf r(t_{i-1})\|
-\|\mathbf r'(\tau_i)\|(t_i-t_{i-1})\right|
\le\varepsilon(t_i-t_{i-1}).
```

Jumlahkan:

```math
\left|L_P-\sum_{i=1}^m
\|\mathbf r'(\tau_i)\|(t_i-t_{i-1})\right|
\le\varepsilon(b-a).
```

Saat partisi diperhalus, jumlah Riemann konvergen ke integral kelajuan. Karena $\varepsilon$ dapat dipilih sekecil mungkin, panjang poligon arbitrer dekat dengan integral.

Jadi supremum tidak lebih kecil dari integral. Kedua ketaksamaan membuktikan teorema.

Tidak ada hipotesis $\mathbf r'\ne0$ di sini. Kurva dapat berhenti di suatu titik, namun selama ia $C^1$, panjangnya tetap diberikan oleh integral norma turunan.

Untuk kurva $C^1$ sepotong-sepotong, jumlahkan panjang pada setiap potongan. Pada ujung dengan turunan tidak terbatas, kita dapat memakai limit integral tak wajar jika kurva kontinu sampai ujung. Syarat serta konvergensi harus diperiksa; tidak semua kurva kontinu mempunyai panjang berhingga.

### Rumus grafik

Untuk $\mathbf r(x)=(x,f(x))$, turunan vektor adalah $(1,f'(x))$. Maka

```math
L=\int_a^b\sqrt{1+[f'(x)]^2}\,dx.
```

Jika grafik lebih alami ditulis $x=g(y)$, rumusnya

```math
L=\int_c^d\sqrt{1+[g'(y)]^2}\,dy,
\qquad c\lt d.
```

Kedua rumus adalah kasus dari teorema vektor. Tidak ada alasan menganggap $x$ selalu parameter yang terbaik.

Untuk grafik, ada hasil sedikit lebih luas daripada hipotesis $C^1$: jika $f$ kontinu pada $[a,b]$, terdiferensialkan pada interior, turunannya terbatas, dan fungsi $w(x)=\sqrt{1+[f'(x)]^2}$ Riemann-integrabel (dengan pilihan nilai hingga di ujung), rumus panjang grafik tetap berlaku. Teorema Nilai Rata-rata memberi suatu $\xi_i$ pada setiap potongan sehingga panjang ruas grafik sama dengan $w(\xi_i)\Delta x_i$. Jadi panjang poligon adalah jumlah Riemann dari $w$. Untuk sembarang partisi awal, tambahkan titik-titik agar lebar maksimum kecil. Panjang tidak berkurang, sedangkan jumlah Riemann mendekati integral. Ini menunjukkan panjang setiap poligon tidak melebihi integral. Di sisi lain partisi halus menghasilkan jumlah arbitrer dekat integral, maka supremumnya sama. Perhatikan bahwa integrabilitas $w$ tetap diperlukan.

### Contoh 1: ruas garis

Untuk $y=2x+1$ pada $0\le x\le3$, turunannya 2.

```math
L=\int_0^3\sqrt{1+4}\,dx=3\sqrt5.
```

Jarak langsung ujung $(0,1)$ dan $(3,7)$ juga $\sqrt{3^2+6^2}=3\sqrt5$. Ruas garis ditelusuri satu kali, sehingga sesuai dengan ketaksamaan sebelumnya.

### Contoh 2: parabola sederhana

Hitung panjang $y=x^2/2$ pada $0\le x\le1$.

Turunannya $x$, jadi

```math
L=\int_0^1\sqrt{1+x^2}\,dx.
```

Dari substitusi hiperbolik yang dipelajari sebelumnya, salah satu antiturunan $\sqrt{1+x^2}$ adalah

```math
\frac12\bigl(x\sqrt{1+x^2}+\operatorname{arsinh}x\bigr).
```

Notasi $\operatorname{arsinh}x=\ln(x+\sqrt{1+x^2})$ berarti invers sinus hiperbolik, bukan $1/\sinh x$.

Maka

```math
L=\frac{\sqrt2+\ln(1+\sqrt2)}2.
```

### Contoh 3: katenaria

Kata **katenaria** berasal dari Latin *catena*, rantai. Bentuk ini mendeskripsikan rantai ideal yang tergantung di bawah gravitasi seragam.

Ambil $y=a\cosh(x/a)$, $a\gt 0$. Turunannya $\sinh(x/a)$.

Karena $1+\sinh^2u=\cosh^2u$ dan $\cosh u\gt 0$,

```math
L=\int_{x_1}^{x_2}\cosh(x/a)dx
=a(\sinh(x_2/a)-\sinh(x_1/a)).
```

Ini contoh mengapa identitas hiperbolik dapat menyederhanakan integral panjang.

## Panjang kurva parametrik dan parameterisasi ulang (CII08.03)

Untuk kurva bidang $\mathbf r(t)=(x(t),y(t))$,

```math
L=\int_a^b\sqrt{x'(t)^2+y'(t)^2}\,dt.
```

Untuk kurva ruang, tambahkan $z'(t)^2$ di bawah akar.

### Contoh 4: heliks

**Heliks** (dari Yunani *helix*, pilinan) adalah kurva yang mengelilingi suatu sumbu sambil bergerak sepanjang sumbu itu.

Ambil

```math
\mathbf r(t)=(R\cos t,R\sin t,ct),
\quad 0\le t\le2\pi,
```

dengan $R\gt 0$, $c$ real.

Turunannya $(-R\sin t,R\cos t,c)$. Kelajuan konstan $\sqrt{R^2+c^2}$.

```math
L=2\pi\sqrt{R^2+c^2}.
```

Jika $c=0$, hasil menjadi keliling lingkaran. Jika $c\ne0$, lintasannya lebih panjang karena juga mengalami perpindahan vertikal.

### Contoh 5: lingkaran dengan grafik invers

Satu kuadran lingkaran radius $R\gt 0$ dapat dilihat sebagai grafik $y=\sqrt{R^2-x^2}$ pada $0\le x\le R$.

Turunannya $-x/\sqrt{R^2-x^2}$, yang tidak berhingga di ujung kanan. Gunakan integral tak wajar:

```math
\begin{aligned}
L&=\lim_{c\to R^-}\int_0^c\frac{R}{\sqrt{R^2-x^2}}dx\\
&=\lim_{c\to R^-}R\arcsin(c/R)=\frac{\pi R}{2}.
\end{aligned}
```

Mengapa limit panjang potongan benar-benar memberi panjang sampai ujung? Untuk kurva kontinu di ujung, setiap poligon dengan titik akhir $R$ dapat didekati oleh poligon dengan titik akhir $c\lt R$ yang menuju $R$ (pertahankan titik partisi yang lain). Panjang ruas terakhir kontinu terhadap posisi ujung. Jadi supremum atas poligon pada interval tertutup adalah limit supremum panjang poligon pada interval terpotong. Argumen yang sama berlaku jika limit panjangnya tak hingga.

Kurva parametris $(R\cos t,R\sin t)$ pada $0\le t\le\pi/2$ memberi hasil yang sama tanpa singularitas koordinat. Perbedaan ini disebabkan oleh pemilihan parameter, bukan oleh panjang fisik yang berbeda.

### Contoh 6: sikloid dan titik puncak

**Sikloid** adalah lintasan titik pada tepi roda yang menggelinding tanpa selip.

Jika radius roda $a\gt 0$ dan sudut putaran $t$, pusat bergerak ke kanan sejauh $at$. Vektor dari pusat ke titik awal bawah berotasi dengan komponen $(-a\sin t,-a\cos t)$.

Maka

```math
\mathbf r(t)=(a(t-\sin t),a(1-\cos t)),
\quad 0\le t\le2\pi.
```

Turunannya

```math
\mathbf r'(t)=(a(1-\cos t),a\sin t).
```

Kelajuan

```math
\sqrt{a^2(1-\cos t)^2+a^2\sin^2t}
=2a|\sin(t/2)|.
```

Pada interval satu lengkung, sinus setengah sudut nonnegatif. Jadi

```math
L=2a\int_0^{2\pi}\sin(t/2)dt=8a.
```

Pada $t=0$ dan $t=2\pi$, kecepatan nol. Garis singgung tidak diperoleh dengan membagi $y'$ oleh $x'$ langsung. Untuk $0\lt t\lt 2\pi$,

```math
\frac{dy}{dx}=\frac{\sin t}{1-\cos t}=\cot(t/2).
```

Ketika mendekati kedua ujung, kemiringan divergen dengan tanda berbeda, menunjukkan garis singgung vertikal sebagai limit. Panjang busur tetap berhingga.

### Panjang tidak berubah akibat penggantian parameter monoton

Misalkan $\mathbf r$ kontinu pada $[a,b]$, dan $h:[c,d]\to[a,b]$ kontinu, monoton ketat, serta onto (gambar tepat seluruh interval $[a,b]$).

Jika $h$ meningkat, setiap partisi $[c,d]$ dipetakan menjadi partisi $[a,b]$ dengan urutan sama. Panjang poligon tidak berubah. Invers $h$ juga mengubah setiap partisi lama menjadi partisi baru, sehingga supremumnya sama.

Jika $h$ menurun, urutan titik dibalik; karena panjang ruas simetris terhadap urutan, kesamaan panjang tetap berlaku.

Untuk $h$ yang monoton tetapi tidak ketat, dengan interval datar, kesimpulan panjang juga berlaku selama kontinu dan onto: titik partisi yang berulang pada gambar menyumbang ruas panjang nol; setiap partisi lama tetap dapat diangkat ke partisi baru dengan urutan yang sesuai. Jika tidak onto, yang ditelusuri mungkin hanya sebagian kurva.

Dalam keadaan terdiferensialkan kontinu, aturan rantai memberi pembuktian kedua:

```math
\|\mathbf p'(u)\|=\|\mathbf r'(h(u))\|\,|h'(u)|.
```

Jika $h$ meningkat, $|h'|=h'$, sehingga substitusi integral memberikan panjang lama.

Jika $h$ menurun, $|h'|=-h'$; minus ini membatalkan pembalikan batas.

Dengan demikian panjang tidak bergantung pada cepat atau lambat parameter bergerak, selama kurva ditelusuri satu kali dalam urutan monoton.

Jika $h$ berubah arah, kesimpulan tidak berlaku secara umum. Misalnya $\mathbf p(t)=(t^2,0)$ dengan $-1\le t\le1$ menelusuri ruas dari 1 ke 0 lalu kembali ke 1. Panjangnya 2, bukan 1, meskipun himpunan titiknya hanya ruas $[0,1]$.

### Contoh 7: panjang tractrix

**Tractrix** berkaitan dengan kata Latin *trahere*, menarik. Kurva ini dapat didefinisikan secara geometris: panjang ruas garis singgung dari titik kurva sampai memotong sumbu horizontal selalu sama dengan $a\gt 0$.

Asumsikan cabang yang bergerak ke kanan, turun dari tinggi $y=a$ menuju $y\gt 0$. Dari segitiga siku-siku yang sisi miringnya $a$ dan sisi vertikalnya $y$, komponen arah singgung vertikal per satuan panjang adalah $-y/a$.

Jika $s$ adalah panjang yang sudah ditempuh,

```math
\frac{dy}{ds}=-\frac ya.
```

Dengan kondisi $s=0$ saat $y=a$, diperoleh

```math
s=a\ln(a/y).
```

Panjang ini nonnegatif dan meningkat saat $y$ mengecil menuju nol.

Jika ingin persamaan kurvanya juga, kemiringan pada $0\lt y\lt a$ adalah

```math
\frac{dx}{dy}=-\frac{\sqrt{a^2-y^2}}y.
```

Integrasi dengan $x(a)=0$ memberi

```math
x=a\ln\left(\frac{a+\sqrt{a^2-y^2}}y\right)-\sqrt{a^2-y^2}.
```

Panjang total menuju $y=0$ tak hingga. Ini contoh panjang yang ditemukan dari kendala geometris, bukan hanya dari rumus grafik yang telah diketahui.

## Kurva polar dan panjang busurnya (CII08.04)

Dalam koordinat polar, suatu kurva dapat didefinisikan oleh radius $r=f(\theta)$ dan sudut $\theta$ (radian).

Kurva vektornya

```math
\mathbf r(\theta)=(f(\theta)\cos\theta,f(\theta)\sin\theta).
```

Turunannya

```math
\mathbf r'(\theta)=
(f'\cos\theta-f\sin\theta,\ f'\sin\theta+f\cos\theta).
```

Jika kita menguadratkan dan menjumlahkan kedua komponen, suku silang saling melenyapkan:

```math
\|\mathbf r'(\theta)\|^2=f'(\theta)^2+f(\theta)^2.
```

Jadi, untuk interval yang ditelusuri sekali dan $f$ terdiferensialkan kontinu,

```math
L=\int_{\alpha}^{\beta}\sqrt{f'(\theta)^2+f(\theta)^2}\,d\theta.
```

Bahkan jika $f$ negatif pada beberapa sudut, representasi vektornya tetap sah dan rumus menggunakan kuadrat. Yang harus diperiksa adalah penelusuran ulang dan cakupan parameter.

### Garis singgung polar

Jika komponen horizontal turunan tidak nol, kemiringan adalah

```math
\frac{dy}{dx}
=\frac{f'\sin\theta+f\cos\theta}
{f'\cos\theta-f\sin\theta}.
```

Jika $f(\theta_0)=0$ dan $f'(\theta_0)\ne0$, turunan menjadi $f'(\theta_0)(\cos\theta_0,\sin\theta_0)$, sehingga garis singgung radial.

Jika $f=f'=0$, turunan nol. Kita harus memeriksa limit arah; jangan menerapkan rumus dengan pembilang dan penyebut nol.

Lebih geometris, gunakan basis satuan radial $\mathbf e_r$ dan melintang $\mathbf e_\theta$.

```math
\mathbf r'=f'\mathbf e_r+f\mathbf e_\theta.
```

Jika sudut arah singgung adalah $\alpha$ dan $f'\ne0$, maka $\tan(\alpha-\theta)=f/f'$. Untuk $f'=0$ tetapi $f\ne0$, arah singgung melintang. Pada titik ekstrem jarak dari pusat yang terjadi di interior, jika $f\ne0$, turunan jarak nol memberi $f'=0$ sehingga tangent tegak lurus radial.

### Contoh 8: spiral logaritmik

Ambil $r=Ae^{k\theta}$ dengan $A\gt 0$, $k$ real.

Karena $r'=kr$, kelajuannya $\sqrt{1+k^2}Ae^{k\theta}$.

Untuk $k\ne0$,

```math
L=\frac{A\sqrt{1+k^2}}k(e^{k\beta}-e^{k\alpha}).
```

Jika $k=0$, rumus langsung memberi $A(\beta-\alpha)$ (lingkaran).

Untuk $k\lt 0$ dan $\theta\in[0,\infty)$, spiral berputar tak terbatas kali menuju pusat. Akan tetapi panjangnya berhingga, yaitu $-A\sqrt{1+k^2}/k$, diperoleh melalui limit integral.

Ini menunjukkan bahwa jumlah putaran tak hingga tidak otomatis berarti panjang tak hingga.

### Contoh 9: kardioid

**Kardioid** berasal dari Yunani *kardia*, jantung. Bentuk $r=a(1-\cos\theta)$, $a\gt 0$, mempunyai satu lekukan tajam di pusat.

Untuk $0\le\theta\le2\pi$,

```math
\begin{aligned}
\sqrt{r^2+(r')^2}
&=a\sqrt{(1-\cos\theta)^2+\sin^2\theta}\\
&=2a|\sin(\theta/2)|.
\end{aligned}
```

Jadi panjang seluruh kurva adalah $8a$.

Pada $\theta=0$, $r=r'=0$. Untuk sudut dekat nol, arah garis sekan $\mathbf r(\theta)$ mendekati sumbu horizontal; garis singgung geometris di cusp (titik lancip) adalah horizontal, walaupun vektor turunan nol. Kardioid $r=a(1-\sin\theta)$ adalah rotasinya, dengan sumbu singgung di cusp vertikal.

### Contoh 10: astroid

**Astroid** adalah kurva empat lekukan dengan parameterisasi

```math
x=a\cos^3 t,\qquad y=a\sin^3 t,\qquad a\gt 0.
```

Ia memenuhi $|x|^{2/3}+|y|^{2/3}=a^{2/3}$.

Kelajuannya

```math
\begin{aligned}
\sqrt{x'^2+y'^2}
&=3a\sqrt{\cos^4t\sin^2t+\sin^4t\cos^2t}\\
&=3a|\sin t\cos t|.
\end{aligned}
```

Panjang satu kuadran dengan $0\le t\le\pi/2$ adalah

```math
3a\int_0^{\pi/2}\sin t\cos tdt=\frac{3a}{2}.
```

Maka panjang total adalah $6a$.

Astroid ditulis parametrik karena gambar penuh bukan grafik satu fungsi. Nilai mutlak pada kelajuan penting jika kita mengintegralkan langsung satu putaran.

### Contoh 11: garis dalam bentuk polar

Jika $r=a\sec\theta$, $a\gt 0$, dan $-\pi/2\lt \theta\lt \pi/2$, maka $x=a$ dan $y=a\tan\theta$. Kurva adalah garis vertikal.

Kelajuan polar

```math
\sqrt{a^2\sec^2\theta+a^2\sec^2\theta\tan^2\theta}
=a\sec^2\theta.
```

Jadi panjang dari $\theta=0$ sampai $\theta=\beta$ dengan $0\lt \beta\lt \pi/2$ adalah $a\tan\beta$.

Jika kita ingin mencapai batas cabang, ambil limit $\beta\to\pi/2^-$, bukan dari kanan. Panjang tersebut divergen ke tak hingga.

## Parameter panjang busur, singgung satuan, dan normal (CII08.05)

Sebelumnya parameter bisa berupa waktu atau sudut. Sekarang kita akan memilih panjang yang sudah ditempuh sebagai parameter itu sendiri.

### Fungsi panjang busur

Untuk kurva regular $C^1$ pada $[a,b]$, definisikan

```math
s(t)=\int_a^t\|\mathbf r'(u)\|du.
```

Karena $\|\mathbf r'\|\gt 0$, Teorema Dasar Kalkulus memberi $s'(t)\gt 0$. Jadi $s$ naik ketat dan mempunyai invers $t=h(s)$ pada interval $[0,L]$.

Inilah alasan hipotesis regular diperlukan: jika laju nol sepanjang interval tertentu, fungsi $s$ dapat konstan pada interval itu dan tidak memiliki invers fungsi.

Definisikan kurva baru $\mathbf R(s)=\mathbf r(h(s))$.

Aturan rantai serta rumus turunan invers memberi

```math
\frac{d\mathbf R}{ds}=
\frac{\mathbf r'(t)}{\|\mathbf r'(t)\|}.
```

Norma turunan tersebut persis satu. Kurva dengan norma turunan satu disebut **berkelajuan satuan** (*unit speed*).

### Vektor singgung satuan

Definisikan

```math
\mathbf T(t)=\frac{\mathbf r'(t)}{\|\mathbf r'(t)\|}.
```

Ini vektor arah garis singgung sesuai orientasi parameter. Ia mempunyai norma satu.

Pada parameter panjang busur, $\mathbf R'(s)=\mathbf T(s)$.

Misalkan kurva juga $C^2$. Karena $\mathbf T\cdot\mathbf T=1$,

```math
\mathbf T\cdot\frac{d\mathbf T}{ds}=0.
```

Jadi turunan vektor singgung tegak lurus vektor singgung (atau nol).

Vektor $d\mathbf T/ds=\mathbf R''(s)$ disebut vektor lengkung atau vektor normal dalam arti arah pembelokan. Ia belum tentu satuan.

Jika $d\mathbf T/ds\ne0$, kita dapat mendefinisikan normal utama satuan

```math
\mathbf N(s)=\frac{d\mathbf T/ds}{\|d\mathbf T/ds\|}.
```

Jika vektor lengkung nol, normal utama tidak ditentukan oleh rumus ini; jangan memilih arah arbitrer lalu menyebutnya normal utama. Di ruang, masih ada banyak vektor tegak lurus singgung.

Besaran $\|d\mathbf T/ds\|$ mengukur laju perubahan arah terhadap panjang, dan disebut **kelengkungan**. Rumus kelengkungan yang bebas dari parameter, jari-jari kelengkungan, serta pusat kelengkungan akan dibahas pada bagian berikutnya.

### Contoh 12: heliks dengan parameter panjang

Ambil $\mathbf r(t)=(2\cos t,2\sin t,3t)$ untuk $t\ge0$.

Kelajuannya $\sqrt{13}$, sehingga $s=\sqrt{13}\,t$ dan $t=s/\sqrt{13}$.

Parameterisasi ulang:

```math
\mathbf R(s)=
\left(2\cos\frac{s}{\sqrt{13}},
2\sin\frac{s}{\sqrt{13}},
\frac{3s}{\sqrt{13}}\right).
```

Turunan pertamanya

```math
\mathbf T(s)=
\left(-\frac2{\sqrt{13}}\sin\frac{s}{\sqrt{13}},
\frac2{\sqrt{13}}\cos\frac{s}{\sqrt{13}},
\frac3{\sqrt{13}}\right).
```

Norma kuadratnya $(4+9)/13=1$.

Turunan arah singgung terhadap panjang

```math
\mathbf T_s(s)=
\left(-\frac2{13}\cos\frac{s}{\sqrt{13}},
-\frac2{13}\sin\frac{s}{\sqrt{13}},0\right).
```

Hasil kali titik $\mathbf T\cdot\mathbf T_s=0$. Normal utama satuan adalah $(-\cos(s/\sqrt{13}),-\sin(s/\sqrt{13}),0)$.

Ini tidak hanya menunjukkan arah normal, tetapi juga mempersiapkan pembahasan kelengkungan: perubahan arah singgung heliks adalah $2/13$ per satuan panjang.

### Contoh 13: parameter satuan tidak selalu memiliki rumus elementer

Untuk parabola umum, fungsi $s(t)=\int_a^t\|\mathbf r'(u)\|du$ mungkin dapat dihitung, tetapi invers $t=h(s)$ belum tentu bisa diekspresikan dengan fungsi elementer.

Keberadaan invers mengikuti monotonitas, bukan kemampuan kita menulis invers secara eksplisit. Ini perbedaan penting antara keberadaan matematis dan bentuk rumus yang mudah dihitung.

## Latihan bertingkat

Untuk setiap kurva, nyatakan interval parameter, dan perhatikan apakah kurva regular. Untuk panjang busur, hasil akhir harus nonnegatif. Jika panjang ditentukan melalui integral tak wajar, tunjukkan limit yang digunakan.

### A. Kurva vektor dan garis singgung (1–13)

1. Hitung kecepatan, kelajuan, dan percepatan $\mathbf r(t)=(2t,t^2)$.
2. Temukan garis singgung $\mathbf r(t)=(2t,t^2)$ pada $t=1$.
3. Hitung kelajuan $\mathbf r(t)=(3\cos t,3\sin t)$.
4. Tentukan orientasi lingkaran $\mathbf r(t)=(\cos t,-\sin t)$ dari $0$ ke $2\pi$.
5. Buktikan bahwa semua titik $\mathbf r(t)=(4\cos t,2\sin t)$ memenuhi persamaan elips, lalu jelaskan mengapa $t$ bukan selalu sudut polar.
6. Jika $\mathbf p(u)=(u^2,u^4)$, tentukan $\mathbf p'(u)$ dan keadaan di nol. Apakah gambar parabola mempunyai singgung geometris di asal?
7. Untuk $\mathbf r(t)=(t^2,t)$, tentukan garis singgung di nol dan jelaskan mengapa rumus $dy/dx$ tidak langsung berlaku.
8. Untuk $\mathbf r(t)=(t^2,t^3)$ pada $t\gt 0$, tentukan $dy/dx$ dan $d^2y/dx^2$.
9. Jika $\mathbf r(t)=(t,t^2)$, $\mathbf q(t)=(1,t)$, hitung turunan $\mathbf r\cdot\mathbf q$ dengan aturan hasil kali.
10. Jika $\mathbf p(t)=t\mathbf r(t)$ dan $\mathbf r(t)=(\cos t,\sin t)$, hitung $\mathbf p'$.
11. Untuk $\mathbf r(t)=(2\cos t,2\sin t,0)$ dan titik $\mathbf p=(3,0,0)$, cari titik terdekat dan periksa ortogonalitas.
12. Buktikan bahwa jika $\|\mathbf r(t)\|=3$ untuk semua $t$, maka $\mathbf r'$ selalu ortogonal terhadap $\mathbf r$.
13. Berikan contoh kurva regular bidang yang menghubungkan dua titik berbeda, dan tunjukkan satu titik yang garis singgungnya sejajar tali busur penghubung.

### B. Definisi panjang dan grafik (14–25)

14. Hitung panjang poligon untuk $\mathbf r(t)=(t,t^2)$ dengan partisi $0,1,2$.
15. Bandingkan jawaban 14 dengan jarak ujung langsung. Mana yang lebih besar?
16. Hitung panjang $y=3x-1$ dari $x=-1$ sampai $x=2$.
17. Hitung panjang $y=0$ dari $x=2$ sampai $x=7$.
18. Hitung panjang $y=(2/3)x^{3/2}$ pada $[0,4]$.
19. Hitung panjang $y=x^2$ pada $[0,1]$.
20. Hitung panjang $y=2\cosh(x/2)$ pada $[0,2]$.
21. Hitung panjang $y=\ln(\cos x)$ pada $[0,\pi/4]$.
22. Hitung panjang kurva $x=y^2$ pada $0\le y\le1$, dan jelaskan pemilihan parameter.
23. Hitung panjang bagian lingkaran $x^2+y^2=9$ pada kuadran pertama menggunakan grafik $y=\sqrt{9-x^2}$.
24. Mengapa panjang poligon tidak dapat berkurang ketika partisi ditambah titik baru?
25. Buktikan bahwa kurva $C^1$ dengan $\|\mathbf r'\|\le M$ pada $[a,b]$ memiliki panjang paling besar $M(b-a)$.

### C. Parameterisasi dan panjang (26–35)

26. Hitung panjang heliks $(\cos t,\sin t,2t)$ pada $[0,2\pi]$.
27. Hitung panjang ruas parametrik $(3t,4t,12t)$ pada $[0,2]$.
28. Hitung panjang lingkaran radius 2 jika ditelusuri dari $t=0$ ke $t=4\pi$.
29. Hitung panjang $\mathbf p(t)=(\cos(2t),\sin(2t))$ pada $[0,\pi]$. Bandingkan dengan parameterisasi lingkaran biasa.
30. Hitung panjang $\mathbf r(t)=(t^2,0)$ pada $[-2,2]$. Bedakan panjang dari jarak perpindahan.
31. Untuk $\mathbf r(t)=(t,t^2)$, jelaskan mengapa parameterisasi ulang $\mathbf q(u)=\mathbf r(u^3)$ pada $[0,1]$ memiliki panjang sama walaupun $h'(0)=0$.
32. Hitung panjang satu lengkung sikloid radius 3.
33. Hitung kemiringan sikloid pada $t=\pi/2$ dan $t=\pi$ bila $a\gt 0$.
34. Hitung jarak sepanjang tractrix $a=4$ dari tinggi 4 ke tinggi 1.
35. Tentukan panjang setengah lingkaran radius 5 melalui grafik atau parameterisasi, lalu bandingkan dengan jarak lurus kedua ujung diameter.

### D. Kurva polar (36–44)

36. Hitung panjang $r=3$ dari $\theta=0$ sampai $\theta=\pi/3$.
37. Hitung panjang spiral $r=2e^\theta$ dari 0 sampai 1.
38. Hitung panjang spiral $r=3e^{-\theta}$ dari 0 sampai tak hingga.
39. Hitung panjang satu kuadran astroid dengan $a=4$.
40. Hitung panjang kardioid $r=2(1-\cos\theta)$ dari 0 sampai $2\pi$.
41. Hitung panjang $r=5\sec\theta$ dari 0 sampai $\pi/4$.
42. Hitung panjang $r=4\cos\theta$ dari 0 sampai $\pi$. Identifikasi bentuk kurva dan jumlah penelusuran.
43. Tentukan garis singgung polar $r=2\theta$ di $\theta=0$ dan jelaskan syarat yang digunakan.
44. Pada $r=1+\sin\theta$, tentukan kelajuan dan arah singgung di $\theta=\pi/2$. Apakah titik ini ekstrem radial?

### E. Parameter panjang dan normal (45–50)

45. Ubah $\mathbf r(t)=(3t,4t)$, $t\ge0$, menjadi parameter panjang dari asal.
46. Untuk lingkaran radius 4, cari $\mathbf R(s)$, $\mathbf T(s)$, dan $\mathbf T_s(s)$ yang dimulai di $(4,0)$ dan berlawanan arah jarum jam.
47. Ubah heliks $(\cos t,\sin t,2t)$ menjadi parameter panjang dari $t=0$ dan hitung normanya.
48. Untuk kurva regular $C^2$, buktikan ortogonalitas $\mathbf T\cdot\mathbf T_s=0$.
49. Berikan contoh kurva berkelajuan satuan dengan $\mathbf R''(s)=\mathbf0$; jelaskan implikasinya untuk normal utama.
50. Jika $\mathbf R(s)$ adalah kurva berkelajuan satuan dari $s=0$ hingga $s=7$, berapa panjangnya? Apakah jarak ujung harus sama dengan 7?

## Pembahasan latihan

### A. Kurva vektor

1. $\mathbf v=(2,2t)$, kelajuan $2\sqrt{1+t^2}$, $\mathbf a=(0,2)$.
2. Titik $\mathbf r(1)=(2,1)$, turunan $(2,2)$. Garis $\mathbf l(\lambda)=(2,1)+\lambda(2,2)$, atau $y-1=x-2$.
3. Turunan $(-3\sin t,3\cos t)$; norma $3\sqrt{\sin^2t+\cos^2t}=3$.
4. Di $t=0$ titik $(1,0)$ bergerak ke bawah karena turunan $(0,-1)$. Arah searah jarum jam.
5. Persamaan $x^2/16+y^2/4=1$. Pada $t=\pi/4$, koordinat $(2\sqrt2,\sqrt2)$ sehingga rasio $y/x=1/2$, bukan satu. Jadi sudut polar bukan $\pi/4$.
6. Turunan $(2u,4u^3)$, nol di $u=0$. Gambar $y=x^2$ tetapi hanya $x\ge0$, ditelusuri balik jika domain memuat positif dan negatif. Garis sekan dari asal mendekati horizontal, meskipun vektor turunan nol.
7. Turunan $(2t,1)$ di nol menjadi $(0,1)$. Garis $x=0$; pembagi $dx/dt=0$ membuat kemiringan $dy/dx$ tidak terdefinisi.
8. $dy/dx=3t^2/(2t)=3t/2$. Turunkan terhadap $t$, lalu bagi $2t$: $d^2y/dx^2=3/(4t)$.
9. $\mathbf r\cdot\mathbf q=t+t^3$. Aturan hasil kali memberi $(1,2t)\cdot(1,t)+(t,t^2)\cdot(0,1)=1+3t^2$.
10. $\mathbf p'=(\cos t,\sin t)+t(-\sin t,\cos t)$.
11. Titik terdekat adalah $(2,0,0)$ karena kuadrat jarak $13-12\cos t$ minimum saat $\cos t=1$. Vektor radial dari $\mathbf p$ ke titik tersebut adalah $(-1,0,0)$, ortogonal terhadap turunan $(0,2,0)$.
12. Turunkan $\mathbf r\cdot\mathbf r=9$: hasil $2\mathbf r'\cdot\mathbf r=0$.
13. Misalnya $\mathbf r(t)=(t,t^2)$ pada $[0,2]$. Tali busur memiliki arah $(2,4)$; di $t=1$, turunan $(1,2)$ adalah setengahnya. Kurva regular karena komponen horizontal kecepatan selalu 1.

### B. Definisi panjang dan grafik

14. Selisih titik $(0,0)\to(1,1)$ panjang $\sqrt2$, lalu $(1,1)\to(2,4)$ panjang $\sqrt{10}$. Jumlah $\sqrt2+\sqrt{10}$.
15. Jarak ujung $\sqrt{2^2+4^2}=\sqrt{20}$. Poligon dua ruas lebih panjang karena tiga titik tidak kolinear (ketaksamaan segitiga ketat).
16. Turunan 3, panjang $\int_{-1}^2\sqrt{10}\,dx=3\sqrt{10}$.
17. Panjang $\int_2^7 1dx=5$.
18. $f'(x)=\sqrt x$. Integral $\int_0^4\sqrt{1+x}dx=\frac23(5\sqrt5-1)$.
19. $f'(x)=2x$, pilih $u=2x$. Integral $\frac12\int_0^2\sqrt{1+u^2}du=\frac14(2\sqrt5+\ln(2+\sqrt5))$.
20. Turunan $\sinh(x/2)$; kelajuan abskisa $\cosh(x/2)$. Panjang $[2\sinh(x/2)]_0^2=2\sinh1$.
21. Turunan $-\tan x$, sehingga panjang $\int_0^{\pi/4}\sec x\,dx=\ln(\sqrt2+1)$. Kosinus positif di interval.
22. Karena $x$ dinyatakan sebagai fungsi $y$, pakai $y$ langsung. Kelajuan $\sqrt{1+4y^2}$, hasil sama dengan soal 19, yaitu $(2\sqrt5+\ln(2+\sqrt5))/4$.
23. Integral $\lim_{c\to3^-}3[\arcsin(x/3)]_0^c=3\pi/2$.
24. Jika ruas $PQ$ diganti $PZ$ dan $ZQ$, ketaksamaan segitiga memberi $|PQ|\le |PZ|+|ZQ|$. Setiap penambahan titik hanya melakukan operasi sejenis.
25. Rumus panjang kurva $C^1$ memberi $L=\int_a^b\|\mathbf r'\|\le\int_a^b M=M(b-a)$.

### C. Parameterisasi dan panjang

26. Turunan $(-\sin t,\cos t,2)$ bernorma $\sqrt5$. Panjang $2\pi\sqrt5$.
27. Norma turunan $\sqrt{9+16+144}=13$. Panjang $13(2)=26$.
28. Kelajuan konstan 2, durasi parameter $4\pi$, maka panjang $8\pi$. Lingkaran ditelusuri dua kali.
29. Turunannya $(-2\sin(2t),2\cos(2t))$, norma 2. Panjang $2\pi$; ini sama dengan lingkaran satu kali pada parameter biasa.
30. Kelajuan $|2t|$. Panjang $2\int_0^2 2t\,dt=8$. Titik awal dan akhir sama, yakni $(4,0)$, sehingga jarak perpindahan nol.
31. $h(u)=u^3$ kontinu, meningkat ketat, dan onto $[0,1]$. Korespondensi partisi membuktikan panjang sama tanpa membagi dengan $h'$. Rumus integral juga memberi $\|\mathbf q'\|=3u^2\|\mathbf r'(u^3)\|$, lalu substitusi $t=u^3$. Titik parameter nol tidak mengganggu rumus panjang.
32. Rumus satu lengkung $8a$, sehingga panjang 24.
33. Kemiringan $\cot(t/2)$. Pada $t=\pi/2$ hasil 1; pada $t=\pi$ hasil 0. Kedua titik regular.
34. $s=4\ln(4/1)=4\ln4$.
35. Parametris $5(\cos t,\sin t)$ untuk $0\le t\le\pi$ memiliki kelajuan 5. Panjang $5\pi$, sedangkan diameter 10. Karena $\pi\gt 2$, panjang busur lebih besar.

### D. Kurva polar

36. $r'=0$, kelajuan 3, panjang $\pi$.
37. Kelajuan $2\sqrt2e^\theta$, panjang $2\sqrt2(e-1)$.
38. Kelajuan $3\sqrt2e^{-\theta}$, integral tak wajar konvergen menjadi $3\sqrt2$.
39. Panjang satu kuadran $3a/2=6$.
40. Panjang seluruh kardioid $8a=16$.
41. Kelajuan $5\sec^2\theta$; panjang $5\tan(\pi/4)=5$.
42. $r'=-4\sin\theta$, kelajuan $\sqrt{16(\cos^2\theta+\sin^2\theta)}=4$. Panjang $4\pi$. Identitas $x^2+y^2=4x$ memberi $(x-2)^2+y^2=4$, lingkaran radius 2. Karena $x=2+2\cos2\theta$, $y=2\sin2\theta$, interval panjang $\pi$ menelusurinya tepat satu kali meski radius polar negatif pada sebagian interval.
43. Di nol, $r=0$ dan $r'=2\ne0$. Vektor singgung $2(\cos0,\sin0)=(2,0)$, garis $y=0$.
44. $r=2,r'=\cos(\pi/2)=0$, kelajuan 2. Turunan $(-2,0)$ memberi singgung horizontal. Jarak radial maksimum 2 dan vektor singgung ortogonal vektor radial vertikal.

### E. Parameter panjang dan normal

45. Kelajuan 5, $s=5t$, jadi $\mathbf R(s)=(3s/5,4s/5)$. Norma turunan satu.
46. $s=4t$, $\mathbf R(s)=(4\cos(s/4),4\sin(s/4))$. Maka $\mathbf T=(-\sin(s/4),\cos(s/4))$ dan $\mathbf T_s=(-\cos(s/4)/4,-\sin(s/4)/4)$.
47. Kelajuan $\sqrt5$, sehingga $\mathbf R(s)=(\cos(s/\sqrt5),\sin(s/\sqrt5),2s/\sqrt5)$. Norma kuadrat turunannya $(1+4)/5=1$.
48. Dari $\|\mathbf T\|^2=1$, turunkan terhadap $s$: $2\mathbf T\cdot\mathbf T_s=0$. Tidak perlu membagi dengan kelengkungan (yang mungkin nol).
49. Ambil $\mathbf R(s)=(s,0,0)$. Turunan $(1,0,0)$ bernorma satu dan turunan kedua nol. Tidak terdapat arah normal utama yang ditentukan oleh pembelokan, meski banyak arah ortogonal terhadap singgung.
50. Panjang $\int_0^7 1ds=7$. Jarak ujung paling besar 7, tetapi dapat lebih kecil. Lingkaran dengan keliling 7 dan satu putaran kembali ke titik awal, sehingga jarak perpindahan nol.

## Evaluasi penguasaan

1. Buktikan bahwa limit vektor dalam norma Euclid setara dengan limit komponen, lalu gunakan untuk menjelaskan turunan per komponen.
2. Hitung kecepatan, kelajuan, dan garis singgung $\mathbf r(t)=(t^2-1,2t,t^3)$ pada $t=1$.
3. Buktikan rumus panjang lintasan $C^1$ melalui supremum panjang poligon. Jelaskan peran kontinuitas seragam.
4. Hitung panjang $y=x^2/4$ pada $[0,2]$.
5. Hitung panjang heliks $(3\cos t,3\sin t,4t)$ selama satu putaran.
6. Hitung panjang $\mathbf r(t)=(t^3,0)$ pada $[-1,1]$ dan jelaskan mengapa turunan nol di satu titik tidak mengganggu hasil.
7. Hitung panjang $r=2e^{-2\theta}$ dari 0 hingga tak hingga. Tentukan apakah panjang konvergen.
8. Hitung panjang kardioid $r=3(1-\sin\theta)$ untuk satu putaran, dan jelaskan bagaimana menentukan garis singgung di cusp.
9. Ubah lingkaran radius 6 menjadi parameter panjang busur dari $(6,0)$ dalam arah lawan jarum jam. Hitung $\mathbf T$ dan $\mathbf T_s$.
10. Jelaskan perbedaan vektor kecepatan, kelajuan, singgung satuan, dan normal utama. Kapan normal utama tidak dapat ditentukan?

### Pembahasan evaluasi

1. Jika norma selisih vektor kecil, setiap komponen selisih tidak lebih besar dari normanya dan juga kecil. Sebaliknya, jika semua $n$ komponen selisih lebih kecil daripada $\varepsilon/n$, norma paling besar jumlah nilai mutlaknya, kurang dari $\varepsilon$. Ambil $\delta$ minimum dari syarat semua komponen. Terapkan kesetaraan tersebut pada vektor hasil bagi selisih untuk memperoleh turunan per komponen.
2. Turunan $(2t,2,3t^2)$, di $t=1$ menjadi $(2,2,3)$. Kelajuan $\sqrt{4+4+9}=\sqrt{17}$. Titik awal $(0,2,1)$ sehingga garis singgung $(0,2,1)+\lambda(2,2,3)$.
3. Setiap ruas poligon merupakan integral vektor turunan pada potongan. Ketaksamaan segitiga terhadap integral memberi panjang poligon tidak melebihi integral norma. Untuk pendekatan sebaliknya, pilih partisi halus sehingga semua nilai $\mathbf r'$ dalam satu potongan berbeda dari nilai pada titik wakil paling besar $\varepsilon$. Integral galat vektor pada potongan paling besar $\varepsilon\Delta t$. Ketaksamaan norma terbalik memberi selisih panjang poligon dan jumlah Riemann paling besar $\varepsilon(b-a)$. Jumlah Riemann konvergen ke integral; supremum panjang poligon sama dengan integral. Kontinuitas seragam memungkinkan $\delta$ yang sama untuk seluruh potongan.
4. Turunan $x/2$. Ganti $u=x/2$, $dx=2du$, batas 0 dan 1. Panjang $2\int_0^1\sqrt{1+u^2}du=\sqrt2+\ln(1+\sqrt2)$.
5. Turunan $(-3\sin t,3\cos t,4)$ bernorma 5, sehingga panjang $10\pi$.
6. Kelajuan $|3t^2|=3t^2$, integral dari $-1$ ke 1 sama dengan 2. Kurva $C^1$, meskipun tidak regular di nol; teorema panjang hanya memerlukan turunan kontinu.
7. $r'= -4e^{-2\theta}$, sehingga kelajuan $2\sqrt5e^{-2\theta}$. Integral dari 0 ke $B$ bernilai $\sqrt5(1-e^{-2B})$, limit $\sqrt5$. Jadi konvergen.
8. Kurva tersebut adalah rotasi kardioid $r=3(1-\cos\theta)$, yang memiliki panjang $8a=24$. Rotasi mempertahankan norma turunan dan panjang. Di $\theta=\pi/2$, $r=r'=0$, sehingga tidak boleh membagi dengan komponen turunan. Arah sekan dari asal mendekati radial vertikal, karena $\mathbf r(\theta)/\|\mathbf r(\theta)\|=(\cos\theta,\sin\theta)$ ketika $r\gt 0$. Jadi garis singgung vertikal (orientasi sekan dapat berlawanan dengan arah perjalanan).
9. $\mathbf R(s)=(6\cos(s/6),6\sin(s/6))$, $0\le s\le12\pi$. Turunan $\mathbf T=(-\sin(s/6),\cos(s/6))$. Turunan berikut $\mathbf T_s=(-\cos(s/6)/6,-\sin(s/6)/6)$, tegak lurus terhadap $\mathbf T$.
10. $\mathbf r'$ adalah kecepatan vektor jika parameter waktu; $\|\mathbf r'\|$ adalah kelajuan skalar; $\mathbf T=\mathbf r'/\|\mathbf r'\|$ adalah singgung satuan ketika kurva regular. Normal utama $\mathbf N=\mathbf T_s/\|\mathbf T_s\|$ menunjuk arah pembelokan dalam parameter panjang. Jika $\mathbf T_s=0$, pembagian ini tidak terdefinisi, sehingga tidak ada arah normal utama yang ditentukan oleh rumus. Jika $\mathbf r'=0$, bahkan singgung satuan dari turunan juga gagal.

## Pemeriksaan diri

- Apakah saya mampu membedakan kurva berparameter dari himpunan titik yang dihasilkan?
- Dapatkah saya menafsirkan kecepatan, kelajuan, arah, garis singgung dan kasus turunan nol?
- Bisakah saya membuktikan rumus panjang dari poligon dan bukan dari simbol diferensial saja?
- Sudahkah saya memeriksa jumlah penelusuran serta singularitas parameter?
- Bisakah saya memilih koordinat grafik, invers, parameter, atau polar yang paling sederhana?
- Dapatkah saya menerangkan syarat regularitas untuk parameter panjang busur?
- Apakah saya memahami bahwa normal utama memerlukan pembelokan tak nol?

## Kredit sumber dan batas cakupan

- **R4, Michael Spivak, *Calculus*, edisi keempat, Bab 12 Appendix, hlm. 244–252:** kurva vektor, limit dengan norma, aturan turunan, invers, garis singgung, parameterisasi ulang, titik singular, ekstrem jarak, singgung polar dan sikloid. Hlm. 277–278 (Bab 13 latihan 25), hlm. 282–284 (Appendix Riemann Sums, latihan 3–4): definisi panjang lewat supremum poligon dan rumus grafik, vektor serta polar. Bab 19 hlm. 390–391, latihan 29–32: invariansi parameter, keluarga panjang grafik, spiral, astroid dan sikloid. Di hlm. 249, kondisi $f(\theta)=0$ perlu dilengkapi dengan $f'(\theta)\ne0$ agar garis singgung langsung diperoleh dari vektor turunan; cusp memerlukan limit arah.
- **R5b, Philip Korman, *Lectures on Linear Algebra and its Applications*, naskah lengkap Agustus 2020, §7.3 hlm. 268–272, serta latihan 1 dan 3 hlm. 275–276:** kurva ruang, kelajuan, heliks, parameter panjang, singgung satuan, turunan normal dan ortogonalitas; pernyataan parameterisasi panjang memerlukan regularitas pada interval tempat invers digunakan. Rumus sudut dari rasio koordinat di hlm. 275 membutuhkan pemilihan kuadran yang benar; kami menggunakan vektor singgung agar tidak salah orientasi. Parameterisasi permukaan dan koordinat kurva hlm. 272–276, rumus kelengkungan bebas parameter hlm. 271–275, dilanjutkan pada bagian/bab khusus berikutnya.
- **R3, Silvanus P. Thompson, *Calculus Made Easy*, Bab XXII–XXIII hlm. 249–275 (khususnya 263–275):** panjang grafik/invers, koordinat polar, lingkaran, katenaria, tractrix, spiral logaritmik, hubungan hiperbolik dan keluarga soal panjang sikloid, astroid, serta kardioid. Pendekatan diferensial geometris sumber diganti dengan bukti limit poligon. Panjang nonnegatif; tanda arah pada contoh tractrix hlm. 270 ditangani melalui orientasi, bukan panjang negatif. Kelengkungan dan pusatnya dari Bab XXII disediakan pada bagian selanjutnya.
- **R6, Mark Zegarelli, *Calculus II For Dummies* (2008), Bab 9 hlm. 215–217:** perbandingan panjang busur dengan tali busur dan substitusi untuk panjang grafik parabola, dilengkapi di sini dengan definisi dan bukti umum. Ketaksamaan panjang versus jarak tidak selalu ketat; ruas yang ditelusuri sekali dapat mencapai kesamaan.

Seluruh contoh dan latihan ditulis secara mandiri. Bagian ini mencakup CII08.01–05.
