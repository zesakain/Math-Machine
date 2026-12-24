# CII 24.1 C — Rekreasi matematika: ekstrem, penampang, dan kurva menggelinding

Sebuah persoalan ekstrem yang sama dapat memiliki pembuktian melalui turunan, geometri, atau ketaksamaan. Kita akan membandingkan metode-metode tersebut. Kemudian kita gunakan integral dan prinsip penampang untuk menguji kesimpulan geometris, termasuk koreksi atas satu klaim konveksitas pada sumber.

## CII24.05 — Persoalan ekstrem dan metode geometris

### 1. Produk maksimum dan syarat positif

Jika $x$ dan $y$ nonnegatif dengan $x+y=s\gt 0$, maka

```math
xy=x(s-x)=\frac{s^2}{4}-(x-s/2)^2.
```

Karena kuadrat nonnegatif, maksimum ialah $s^2/4$, tercapai tepat saat $x=y$. Dengan kalkulus, turunan $s-2x$ nol di titik yang sama dan turunan kedua $-2$ membuktikan maksimum lokal; perbandingan ujung interval membuktikan maksimum global. Bukti kuadrat lengkap lebih langsung.

Untuk $n$ bilangan positif dengan jumlah tetap $s$, ketaksamaan AM–GM memberi

```math
x_1\cdots x_n\le\left(\frac{s}{n}\right)^n.
```

Kesamaan terjadi bila semuanya sama. Jika ada nilai nol, produk nol, sedangkan titik semua sama memberi produk positif. Bukti pertukaran pasangan: bila dua nilai berbeda $a,b\gt 0$, mengganti keduanya dengan $(a+b)/2$ mempertahankan jumlah dan memperbesar produk. Karena maksimum ada pada simplex tertutup dan produk maksimum positif, pada maksimum semua pasangan harus sama.

Istilah **ekstrem** berasal dari Latin *extremus*, paling ujung, tetapi titik ekstrem fungsi tidak selalu terletak di ujung interval. Pada titik interior yang terdiferensialkan, turunan nol merupakan syarat perlu untuk ekstrem, bukan syarat cukup.

Jika variabel harus bilangan bulat, kondisi semua sama bisa tidak tersedia. Untuk membagi $s=17$ benda identik ke dua kelompok ukuran bulat, produk maksimum diperoleh pada 8 dan 9. Untuk kuantitas kontinu, keduanya 8,5. Domain membedakan kedua hasil.

### 2. Persegi panjang dan segitiga

Dengan keliling persegi panjang $P$, jumlah dua sisi berdekatan ialah $P/2$. AM–GM menunjukkan luas maksimum pada setiap sisi $P/4$.

Untuk segitiga sisi $a,b,c$ dan semiperimeter $s=(a+b+c)/2$, rumus Heron memberi

```math
A^2=s(s-a)(s-b)(s-c).
```

Syarat segitiga tak degenerat memberi $s-a,s-b,s-c\gt 0$ dan jumlah ketiganya $s$. Maka

```math
A^2\le s\left(\frac{s}{3}\right)^3=\frac{s^4}{27}.
```

Kesamaan tepat bila ketiga sisi sama. Bila keliling tetap, segitiga sama sisi memaksimalkan luas.

Jika semiperimeter dan panjang alas $c$ tetap, maka jumlah sisi lain $a+b=2s-c$ tetap. Rumus Heron sudah menunjukkan $A^2=s(s-c)(s-a)(s-b)$ maksimal ketika $a=b$. Secara geometris, titik puncak dengan jumlah jarak konstan terhadap ujung alas bergerak pada elips. Altitude tertinggi terletak pada pembagi tegak lurus alas.

Jika justru kedua sisi yang mengapit sudut tetap panjang $a,b$ dan bukan keliling yang tetap, luas $A(\theta)=ab\sin\theta/2$ maksimum saat $\theta=\pi/2$. Ini menentang tebakan segitiga sama sisi: kendalanya berbeda.

### 3. Refleksi untuk pagar

Misalkan pagar panjang $P$ membentuk tiga sisi persegi panjang dengan tembok lurus sebagai sisi keempat. Jika dua sisi tegak lurus tembok panjangnya $x$ dan sisi sejajar tembok $y$, maka $2x+y=P$. Luas maksimum dapat diperoleh dengan refleksi bidang terhadap tembok. Gabungan bidang dan bayangannya adalah persegi panjang ukuran $2x$ dan $y$, dengan keliling $2P$.

Karena persegi memiliki luas maksimum untuk keliling tetap dalam kelas persegi panjang, $2x=y$, sehingga

```math
x=P/4,\quad y=P/2,\quad A=P^2/8.
```

Bila pagar terdiri dari $n$ segmen dan tidak ada kendala sudut lain, refleksi menghasilkan poligon dengan $2n$ sisi. Menggunakan teorema maksimum luas poligon untuk keliling tetap, maksimum dicapai bila gabungannya merupakan poligon beraturan, dengan tembok sebagai sumbu simetri yang melewati titik sudut yang berlawanan. Pernyataan ini menggunakan teorema tersebut sebagai hasil yang diketahui, bukan menyimpulkan dari turunan satu variabel.

Untuk pagar lengkung dengan panjang $P$, refleksi memberi kurva tertutup panjang $2P$. **Teorema isoperimetrik** menyatakan $4\pi A\le L^2$ bagi kurva Jordan rektifiabel panjang $L$ yang membatasi luas $A$, dengan kesamaan pada lingkaran. Istilah isoperimetrik berasal dari unsur Yunani *isos* (sama), *peri* (sekitar), dan *metron* (ukuran).

Gabungan dua bagian memiliki luas $2A$ dan keliling $2P$. Maka $2A\le P^2/\pi$; maksimum dicapai oleh setengah lingkaran berjari-jari $P/\pi$.

Metode serupa dapat dipakai pada layar dua bagian sama panjang bertemu pada sudut ruangan 90°. Refleksi pada kedua dinding membentuk delapan sisi. Dengan teorema luas maksimum poligon beraturan, pilih seperempat oktagon reguler; sudut dalam di sambungan layar adalah $135^\circ$. Asumsi dinding lurus panjang cukup dan tanpa kendala lain penting.

### 4. Membagi luas segitiga dengan garis terpendek

Sumber menampilkan pertanyaan kurva terpendek yang membagi segitiga sama sisi menjadi dua luas sama. Refleksi enam salinan segitiga mengisi segi enam beraturan. Pilih busur lingkaran berpusat di titik pertemuan enam segitiga, dengan sudut pusat $\pi/3$ pada masing-masing segitiga. Bila sisi segitiga $a$, luas tiap segitiga $\sqrt3 a^2/4$. Untuk membagi dua:

```math
\frac12 r^2\frac{\pi}{3}=\frac{\sqrt3 a^2}{8}
\quad\Longrightarrow\quad
r^2=\frac{3\sqrt3 a^2}{4\pi}.
```

Panjang busur

```math
\ell=\frac{\pi r}{3}=a\sqrt{\frac{\pi\sqrt3}{12}}.
```

Nilai ini lebih kecil daripada garis sejajar alas yang memotong segitiga serupa dengan luas setengah, yaitu $a/\sqrt2$.

Pembuktian minimum untuk kandidat busur ini menggunakan teorema isoperimetrik sesudah refleksi yang membentuk kurva tertutup. Refleksi langsung sah untuk pemisah sederhana yang menghubungkan dua sisi yang bertemu pada titik pusat dan batas daerah kecilnya berimpit dengan bagian kedua sisi itu. Dalam kelas tersebut, luas hasil enam refleksi tetap, sehingga lingkaran optimal. Untuk pemisah umum dengan banyak komponen, perlu argumentasi tambahan tentang kelas daerah yang diizinkan; tidak cukup menunjuk gambar. Kita mengkreditkan hasil klasik sumber dan memberikan pembuktian dengan batas hipotesis eksplisit.

### 5. Kotak terbuka

Lembaran persegi sisi $a\gt 0$ dipotong pada empat sudutnya dengan ukuran $x$, lalu sisi dilipat menjadi kotak terbuka. Volume $V=x(a-2x)^2$, dengan $0\le x\le a/2$.

Turunan

```math
V'(x)=(a-2x)(a-6x).
```

Di bagian interior, satu-satunya titik kritis ialah $x=a/6$. Volume nol pada ujung, meningkat sebelum titik ini dan menurun sesudahnya. Maka maksimum global

```math
V_{\max}=\frac{a}{6}\left(\frac{2a}{3}\right)^2=\frac{2a^3}{27}.
```

Pada titik maksimum, luas alas $(2a/3)^2=4a^2/9$ sama dengan luas gabungan empat sisi tegak $4x(a-2x)=4a^2/9$. Luas sudut yang dibuang $4x^2=a^2/9$, jadi rasio area sisi tegak terhadap area terbuang $4:1$. Sumber mengutip perluasan kesamaan untuk kotak poligonal konveks dan rasio untuk segitiga/poligon beraturan. Berikut pembuktian dengan syarat geometris yang jelas.

Misalkan poligon konveks memiliki luas awal $A_0$, keliling $P$, dan sudut interior $\theta_i$. Geser setiap sisi ke dalam sejauh $h$, selama kombinatorika sisi tidak berubah. Pada setiap ujung sisi, bagian panjang yang hilang adalah $h\cot(\theta_i/2)$. Jika $S=\sum_i\cot(\theta_i/2)$, keliling poligon dalam ialah $P(h)=P-2Sh$.

Ketika offset bertambah sedikit, luas berkurang pada orde pertama sebesar keliling saat itu dikalikan pertambahan offset. Maka $A'(h)=-P(h)$ dan integrasi memberi

```math
A(h)=A_0-Ph+Sh^2.
```

Volume kotak dalam model lipatan ini adalah $V(h)=hA(h)$. Luas gabungan dinding persegi panjang ialah $hP(h)=-hA'(h)$. Akibatnya $V'(h)=A(h)-hP(h)$, sehingga pada optimum interior yang memenuhi syarat offset, luas alas sama dengan luas dinding.

Jika poligon memiliki incircle berjari-jari $r$ menyentuh semua sisi (termasuk segitiga dan poligon beraturan), offset tetap serupa dan $A(h)=S(r-h)^2$. Maka $V'=S(r-h)(r-3h)$; optimum $h=r/3$. Luas sudut terbuang $Sh^2$, sedangkan dinding $2Sh(r-h)$. Pada $h=r/3$, luas dinding empat kali luas terbuang. Ini tidak mengklaim optimum universal saat sisi offset hilang atau konfigurasi lipatan berubah.

### 6. Persegi miring dalam kubus

Dalam kubus satuan, tempatkan sebuah persegi dengan pusat $(1/2,1/2,1/2)$ dan dua vektor sisi

```math
u=(3/4,3/4,0),\qquad v=(1/4,-1/4,1).
```

Dot product $u\cdot v=0$ dan kedua norma sama $3\sqrt2/4\gt 1$. Keempat titik sudut adalah pusat ditambah $(\pm u\pm v)/2$. Untuk setiap koordinat, total deviasi absolut paling besar $1/2$, maka semua titik sudut berada dalam kubus dan seluruh persegi juga di dalamnya karena kubus konveks.

Ini memberi konstruksi eksak persegi lebih besar daripada sisi muka kubus, dengan luas $9/8$. Sumber membahasnya sebagai persoalan geometris historis Prince Rupert dan menyatakan optimalitas persegi tersebut, tetapi tidak memberikan pembuktian maksimum global. Kita tidak menyimpulkan optimalitas universal dari konstruksi satu contoh. Demikian juga status persoalan dimensi lebih tinggi dinyatakan sumber secara historis; tidak ada klaim tentang status riset terkini.

Sebuah persegi panjang lain dapat dibentuk oleh diagonal dua wajah kubus yang berlawanan. Panjang sisinya $1$ dan $\sqrt2$, luas $\sqrt2$. Ini konstruksi yang berbeda dari persegi, sehingga tidak menentang hasil sebelumnya.

### Latihan bertahap 1

**1.** Bagilah 19 menjadi dua bilangan real nonnegatif dengan produk maksimum.

**2.** Ulangi soal 1 bagi bilangan bulat nonnegatif.

**3.** Bagilah 10 menjadi empat bilangan nonnegatif dengan produk maksimum.

**4.** Persegi panjang keliling 36: cari luas maksimum.

**5.** Segitiga keliling 18: gunakan Heron dan AM–GM untuk menghitung luas maksimum.

**6.** Segitiga mempunyai alas 6 dan keliling 16. Tentukan sisi lain untuk luas maksimum.

**7.** Dua sisi segitiga tetap 3 dan 7. Hitung luas maksimum saat sudut di antaranya berubah.

**8.** Pagar tiga sisi panjang 24 pada tembok: tentukan dimensi.

**9.** Pagar lengkung panjang $5\pi$ pada tembok: tentukan jari-jari dan luas maksimum dengan teorema isoperimetrik.

**10.** Untuk segitiga sama sisi panjang 2, hitung panjang busur pemisah luas setengah dari contoh bagian 4.

**11.** Lembaran persegi sisi 18: tentukan tinggi dan volume kotak terbuka maksimal.

**12.** Tunjukkan untuk persegi pada contoh di kubus bahwa dot product nol dan luasnya $9/8$.

### Pembahasan latihan 1

**1.** Pasangan $19/2,19/2$, produk $361/4$.

**2.** Pasangan 9,10, produk 90.

**3.** Keempatnya $5/2$, produk $625/16$.

**4.** Setiap sisi 9; luas 81.

**5.** Segitiga sama sisi sisi 6. Luas $9\sqrt3$.

**6.** Jumlah kedua sisi lain sepuluh, maksimum pada 5 dan 5. Altitude $\sqrt{25-9}=4$ dan luas 12.

**7.** Sudut $90^\circ$, luas $3\cdot7/2=21/2$.

**8.** Dua sisi pendek masing-masing 6, sisi panjang 12, luas 72.

**9.** Jari-jari $P/\pi=5$, luas setengah lingkaran $25\pi/2$.

**10.** $\ell=2\sqrt{\pi\sqrt3/12}=\sqrt{\pi\sqrt3/3}$.

**11.** Tinggi $18/6=3$, sisi alas 12, volume 432.

**12.** $u\cdot v=3/16-3/16=0$. Kedua kuadrat norma ialah $18/16=9/8$. Karena sisi tegak lurus dengan panjang sama, luasnya $9/8$.

## CII24.06 — Silinder, prinsip Cavalieri dan kurva menggelinding

### 1. Ekstrem di dalam silinder

Tabung berjari-jari $R\gt 0$ tingginya setidaknya $2R$. Sebuah bola berjari-jari $r\in[0,R]$ terletak di dasar. Air ditambahkan hingga mencapai puncak bola, yaitu tinggi $2r$. Volume air ialah

```math
V(r)=2\pi R^2r-\frac{4\pi r^3}{3}.
```

Turunannya $V'(r)=2\pi R^2-4\pi r^2$, nol di $r=R/\sqrt2$. Turunan kedua $-8\pi r$ negatif untuk $r\gt 0$. Titik itu adalah maksimum di seluruh interval.

Jika tinggi tabung kurang dari $2R$, domain harus diganti menjadi $r\le H/2$ dan maksimum dapat berada pada ujung domain. Ini memperlihatkan bahwa benda yang paling besar tidak selalu membutuhkan volume air terbesar.

Untuk silinder volume tetap $V=\pi R^2H$, diferensiasi memberi

```math
2RH\,dR+R^2\,dH=0,\qquad
\frac{dH}{dR}=-\frac{2H}{R}.
```

Rasio $-2H/R$ adalah perubahan lokal; tidak ada nilai tetap universal untuk semua ukuran. Jika tinggi relatif terhadap jari-jari besar, penurunan kecil radius dapat diimbangi peningkatan tinggi yang relatif mencolok. Perubahan berhingga harus mengikuti persamaan volume tetap, bukan hanya perkiraan diferensial.

### 2. Pusat massa wadah dan isinya

Sebuah wadah silinder kosong bermassa $m_0\gt 0$ dengan pusat massa pada tinggi $h_0$. Cairan di dalamnya berdensitas konstan, dengan massa per satuan tinggi $k\gt 0$, mencapai tinggi $h$. Jika massa udara diabaikan, pusat massa cairan ada di $h/2$.

Pusat massa gabungan:

```math
Z(h)=\frac{m_0h_0+k h^2/2}{m_0+kh}.
```

Turunannya dapat ditulis secara ringkas:

```math
Z'(h)=\frac{k}{m_0+kh}\big(h-Z(h)\big).
```

Maka titik stasioner memenuhi $Z(h)=h$. Secara fisik, menambah lapisan cairan yang posisinya lebih rendah daripada pusat massa lama menurunkan pusat massa, sedangkan menambah di atasnya meningkatkan pusat massa.

Persamaan $Z(h)=h$ setara dengan $kh^2/2+m_0h-m_0h_0=0$. Akar positifnya

```math
h_*=\frac{-m_0+\sqrt{m_0^2+2km_0h_0}}{k}.
```

Untuk $h_0\gt 0$, titik ini lebih kecil dari $h_0$. Bila daya tampung wadah $H\ge h_*$, ini minimum; bila $H\lt h_*$, minimum terjadi di kapasitas penuh. Hasil "pusat massa sama tinggi permukaan cairan" bergantung pada model penambahan lapisan dan tidak otomatis berlaku pada wadah bentuk lain atau cairan berdensitas berubah. Bila massa udara hendak diperhitungkan, gunakan massa dasar wadah dengan seluruh volume berisi udara dan pusat massanya sebagai $m_0,h_0$. Pengisian mengganti udara dengan cairan, jadi $k$ ialah luas penampang dikalikan selisih densitas kedua zat. Formula yang sama berlaku bila selisih densitas positif.

### 3. Prinsip penampang dan dua silinder silang

Prinsip **Cavalieri**, dinamai matematikawan Bonaventura Cavalieri, menyatakan bahwa dua benda dengan tinggi sama dan luas penampang bersesuaian sama pada setiap tinggi memiliki volume sama, apabila volume dapat didefinisikan melalui integral penampang. Jika setiap luas berbanding konstan $c$, volumenya juga berbanding $c$ karena linearitas integral.

Dua silinder berjari-jari $R$ mempunyai sumbu berpotongan tegak lurus, misalnya kendala $x^2+z^2\le R^2$ dan $y^2+z^2\le R^2$. Pada tinggi $z$, penampang perpotongan adalah persegi dengan sisi $2\sqrt{R^2-z^2}$.

Bola berjari-jari $R$ pada tinggi yang sama mempunyai penampang lingkaran berjari-jari $\sqrt{R^2-z^2}$. Rasio luas persegi terhadap lingkaran adalah $4/\pi$ pada setiap tinggi interior. Maka volume perpotongan

```math
V=\frac4\pi\cdot\frac{4\pi R^3}{3}=\frac{16R^3}{3}.
```

Bukti integral langsung:

```math
V=\int_{-R}^{R}4(R^2-z^2)\,dz=\frac{16R^3}{3}.
```

Cara pertama merupakan alternatif geometris yang sah karena penampang dibandingkan untuk semua tinggi, bukan sekadar satu irisan.

Tiga silinder memiliki kendala tambahan $x^2+y^2\le R^2$. Pada tinggi $z$, penampang adalah irisan persegi dengan disk berjari-jari $R$; bentuknya berubah saat $|z|=R/\sqrt2$. Rumus volumennya $8(2-\sqrt2)R^3$, yang telah diturunkan lengkap melalui pemisahan daerah di CII17. Tidak cukup menggunakan rasio lingkaran terhadap persegi konstan, karena penampang ketiga tidak mempunyai rasio tetap. Prinsip Cavalieri sendiri tetap sah untuk membandingkan semua penampang yang benar; yang tidak tersedia di sini adalah perbandingan sederhana berupa rasio tetap seperti pada dua silinder.

Prinsip Cavalieri juga berlaku di bidang: dua daerah di antara garis horizontal sama mempunyai luas sama jika panjang setiap irisan horizontal bersesuaian sama. Ini merupakan pengintegralan panjang penampang.

### 4. Sumbat tiga proyeksi dan koreksi konveksitas

Contoh geometris lain ialah mencari benda dengan proyeksi pada tiga bidang koordinat berupa disk satuan, persegi sisi dua, dan segitiga sama kaki alas dua tinggi dua. Ambil koordinat $x,y,z$ dengan dasar disk $x^2+y^2\le1$ pada $z=0$, dan rusuk atas dari $x=-1$ ke $x=1$ pada $y=0,z=2$.

Konstruksi yang dipakai dalam sumber memilih setiap penampang vertikal $x=c$ sebagai segitiga dengan alas $2\sqrt{1-c^2}$ dan tinggi 2. Benda

```math
K=\{(x,y,z):|x|\le1,\ 0\le z\le2,\ 
|y|\le(1-z/2)\sqrt{1-x^2}\}
```

memiliki ketiga proyeksi disebutkan. Penampang adalah setengah penampang persegi panjang tabung dasar disk yang sama, sehingga volumenya $\pi$ melalui Cavalieri:

```math
V_K=\int_{-1}^1 2\sqrt{1-x^2}\,dx=\pi.
```

Sumber menyebutnya sebagai volume minimum di antara benda konveks. Untuk konstruksi irisan segitiga persis ini, klaim konveksitas memerlukan koreksi. Titik $(0,1,0)$ dan $(1,0,2)$ termasuk $K$. Titik tengahnya $(1/2,1/2,1)$ tidak termasuk karena syarat batas $|y|\le\sqrt3/4$.

Jika benar-benar mensyaratkan konveksitas serta benda memuat disk dasar dan rusuk atas itu, convex hull adalah pilihan minimal berdasarkan inklusi. Pada tinggi $z=2t$, hull memiliki penampang jumlah Minkowski disk radius $1-t$ dengan segmen horizontal panjang $2t$. Luas penampang adalah luas disk ditambah persegi panjang yang dibentuk oleh translasi disk:

```math
A(t)=\pi(1-t)^2+4t(1-t).
```

Maka dengan $dz=2dt$,

```math
V_{\mathrm{hull}}=2\int_0^1 A(t)\,dt
=\frac{2\pi}{3}+\frac43.
```

Pernyataan ini memakai syarat eksplisit memuat disk dasar dan rusuk atas. Kita tidak mengklaim minimalitas untuk kelas lain yang hanya menentukan tiga bayangan tanpa syarat tambahan.

Benda maksimal yang memenuhi tiga proyeksi tersebut dapat dibuat dengan irisan tiga silinder/proyeksi, yaitu disk pada bidang $xy$, persegi pada $xz$, serta segitiga pada $yz$. Deskripsi yang mudah:

```math
K_{\max}=\{x^2+y^2\le1,\quad 0\le z\le2(1-|y|)\}.
```

Volumenya

```math
V_{\max}=\iint_{x^2+y^2\le1} 2(1-|y|)\,dx\,dy
=2\pi-\frac83.
```

Untuk suku terakhir, $\int_{\text{disk}}|y|\,dA=4\int_0^1 y\sqrt{1-y^2}\,dy=4/3$. Ketiga proyeksi membatasi setiap benda dalam kelas ini ke himpunan irisan tersebut, sehingga inklusi memberi maksimalitas. Kritik terhadap konstruksi konveks sumber tidak mengubah hasil Cavalieri untuk bentuk $K$ sendiri.

### 5. Sikloid

Sebuah lingkaran radius $r$ menggelinding tanpa slip pada garis lurus. Pusat bergerak sejauh $rt$ setelah berputar melalui sudut $t$. Titik yang bermula di titik kontak menghasilkan **sikloid**, dari kata Yunani *kyklos* (lingkaran) dan akhiran bentuk.

```math
x(t)=r(t-\sin t),\qquad y(t)=r(1-\cos t),\qquad 0\le t\le2\pi.
```

Selisih koordinat berasal dari perpindahan pusat dan rotasi titik terhadap pusat. Kecepatan parametris mempunyai modulus

```math
\sqrt{(x')^2+(y')^2}
=r\sqrt{(1-\cos t)^2+\sin^2t}
=2r\sin(t/2)
```

pada interval ini. Panjang satu lengkungan

```math
L=\int_0^{2\pi}2r\sin(t/2)\,dt=8r.
```

Luas di bawah lengkungan menggunakan $dx=r(1-\cos t)dt$:

```math
A=\int_0^{2\pi}r^2(1-\cos t)^2\,dt=3\pi r^2.
```

Panjang adalah empat kali diameter, sedangkan luas tiga kali luas lingkaran pembangkit.

### 6. Hiposikloid, deltoid dan astroid

Hiposikloid dihasilkan titik pada lingkaran kecil radius $r$ yang menggelinding di **dalam** lingkaran besar radius $R$. Awalan *hypo-* berarti di bawah/dalam. Dengan tanpa slip dan parameter sudut pusat lingkaran kecil, salah satu representasi kompleksnya

```math
z(t)=(R-r)e^{it}+r e^{-i(R-r)t/r}.
```

Komponen real dan imajiner memberi parametrik di bidang. Bila $R/r=n$ bilangan bulat, kurva kembali pada posisi asal setelah $t=2\pi$, dan memiliki $n$ cusp (titik runcing tempat kecepatan parametrik nol). Untuk $n=2$, $r=R/2$, sehingga

```math
z(t)=r(e^{it}+e^{-it})=R\cos t.
```

Kurva merosot menjadi segmen diameter yang dilalui bolak-balik, dengan area tertutup nol.

Untuk $n\ge3$, lintasan sederhana yang relevan membatasi satu daerah. Luas dapat dihitung dari rumus integral parametrik $A=\tfrac12\int(xy'-yx')\,dt$ (orientasi positif). Karena $xy'-yx'=\operatorname{Im}(\bar z z')$, tetapkan $a=R-r$ dan $k=a/r$. Perkalian memberi suku konstanta $a^2-kr^2$ serta suku osilasi berfrekuensi $k+1=n$ dengan integral nol. Maka

```math
A=\pi(a^2-kr^2)=\pi(R-r)(R-2r).
```

Untuk deltoid $r=R/3$, luas $2\pi R^2/9=2\pi r^2$. Untuk astroid $r=R/4$, luas $3\pi R^2/8=6\pi r^2$.

Pada astroid, identitas tiga sudut menyederhanakan parametrik:

```math
x=R\cos^3 t,\qquad y=R\sin^3 t.
```

Kesetaraan lintasan saat memakai lingkaran kecil radius $R-r$ dapat dilihat dengan menukar peran kedua suku eksponensial dan melakukan reparameterisasi, sehingga luas geometris sama meskipun formula integral periode harus disesuaikan. Sumber juga mengaitkan kurva ini dengan persoalan jarum Kakeya: daerah konveks minimum berbeda dari luas yang dapat dibuat sekecil dikehendaki pada kelas nonkonveks. Kita menyatakan ini sebagai hasil klasik yang dikreditkan, bukan memberikan pembuktian teori Kakeya umum.

### Latihan bertahap 2

**13.** Tabung jari-jari 3 cukup tinggi. Tentukan radius bola yang memerlukan air terbanyak untuk menutupinya.

**14.** Silinder tinggi 10 dan radius 2 dengan volume tetap. Hitung $dH/dR$.

**15.** Wadah memiliki $m_0=1,h_0=2,k=1,H=4$. Tentukan tinggi cairan saat pusat massa minimum.

**16.** Dua silinder berpotongan tegak lurus dengan radius 2. Hitung volume perpotongan.

**17.** Tiga silinder dengan radius 1: bandingkan volume perpotongan dengan dua silinder.

**18.** Jika dua benda memiliki luas setiap penampang dengan rasio $5:2$, apa rasio volumenya?

**19.** Hitung volume sumbat irisan segitiga $K$ dan hull konveks yang ditentukan di bagian 4. Mana lebih besar?

**20.** Tunjukkan kedua titik dan titik tengah pada bagian 4 membantah konveksitas $K$.

**21.** Sikloid dengan $r=3$: hitung panjang satu arch dan luas di bawahnya.

**22.** Hiposikloid dengan $R=6,r=2$: tentukan nama dan luas.

**23.** Hiposikloid dengan $R=8,r=2$: tentukan nama dan luas.

**24.** Jelaskan mengapa hiposikloid dengan $R=2r$ mempunyai luas nol.

### Pembahasan latihan 2

**13.** $r=3/\sqrt2$.

**14.** $-2H/R=-10$.

**15.** $h_*=-1+\sqrt5$. Nilai ini berada di $[0,4]$, dan pusat massa minimum sama tinggi tersebut.

**16.** $16(2^3)/3=128/3$.

**17.** Volume tiga silinder $8(2-\sqrt2)\lt16/3$, karena kendala tambahan memperkecil daerah. Ketaksamaan juga dapat dicek dari $\sqrt2\gt 4/3$.

**18.** Rasio volume $5:2$ dengan asumsi penampang bersesuaian pada tinggi sama.

**19.** $V_K=\pi$ dan $V_{\mathrm{hull}}=2\pi/3+4/3$. Hull lebih besar karena $4-\pi\gt 0$.

**20.** Pada titik tengah $(1/2,1/2,1)$, batas $|y|\le(1-1/2)\sqrt{1-1/4}=\sqrt3/4$, sedangkan $1/2\gt \sqrt3/4$.

**21.** $L=8r=24$, $A=3\pi r^2=27\pi$.

**22.** Rasio $3$, deltoid. Luas $2\pi r^2=8\pi$.

**23.** Rasio $4$, astroid. Luas $6\pi r^2=24\pi$.

**24.** Representasi kompleks menyederhana menjadi $R\cos t$ yang real; lintasan segmen diameter tidak membatasi daerah dua dimensi.

## Evaluasi mandiri

**E1.** Untuk jumlah 21, tentukan produk maksimal tiga bilangan real nonnegatif.

**E2.** Segitiga dua sisi tetap 4,5: luas maksimalnya?

**E3.** Lembaran persegi sisi 30, cari volume kotak optimal.

**E4.** Pagar tiga sisi panjang 18, cari luas maksimum.

**E5.** Jelaskan mengapa konstruksi persegi miring dalam kubus bukan pembuktian maksimum global.

**E6.** Tabung radius 4 dan tinggi 3. Tentukan radius bola optimal yang dapat sepenuhnya ditutup air.

**E7.** Pada wadah kosong dan cairan model bagian 2, kapan laju pusat massa terhadap tinggi cairan nol?

**E8.** Jika dua silinder radius 5 berpotongan tegak lurus, hitung volume irisan.

**E9.** Sikloid radius $1/2$: hitung panjang satu arch dan luasnya.

**E10.** Astroid radius luar 4: hitung luas dan jelaskan syarat periode yang digunakan pada derivasi.

## Pembahasan evaluasi

**E1.** Ketiganya 7; produk 343.

**E2.** Sudut siku-siku dan luas 10.

**E3.** Tinggi 5, alas sisi 20, volume 2000.

**E4.** $P^2/8=324/8=40{,}5$.

**E5.** Konstruksi menunjukkan ukuran tersebut tercapai. Untuk membuktikan maksimum, perlu batas atas bagi seluruh kemungkinan orientasi dan posisi persegi; satu contoh memberi batas bawah maksimum saja.

**E6.** Radius tidak boleh melebihi $H/2=1{,}5$. Titik kritis $4/\sqrt2\gt 1{,}5$, sehingga maksimum pada radius $1{,}5$.

**E7.** Saat $h=Z(h)$, dengan model massa konstan per tinggi dan pusat massa wadah tetap.

**E8.** $16\cdot125/3=2000/3$.

**E9.** Panjang 4, luas $3\pi/4$.

**E10.** $r=1$, luas $6\pi$. Derivasi menggunakan satu putaran parameter $[0,2\pi]$ untuk rasio bulat, lintasan sederhana satu daerah, dan orientasi positif.

### 7. Titik paling rendah suatu kurva dan batas aturan turunan

Sumber menutup Appendix dengan anekdot menggambar kurva memakai penggaris lengkung. Inti matematisnya sederhana: pada titik dalam grafik yang mencapai minimum lokal dan terdiferensialkan, garis singgung horizontal. Ini adalah teorema Fermat tentang turunan nol.

Namun pada grafik $y=|x|$, origin adalah minimum dengan sudut tajam, sehingga tidak memiliki garis singgung klasik yang unik. Kurva yang berhenti pada suatu titik ujung juga dapat mencapai minimum dengan turunan tidak nol. Pada kurva parametrik regular dengan minimum tinggi di titik parameter interior, komponen vertikal kecepatan nol; regularitas memastikan komponen horizontal tidak nol. Itulah syarat yang membuat garis singgung horizontal.

Kembali ke semangat sumber: pembuktian geometris, ketaksamaan, atau simetri sama sahnya dengan kalkulus jika asumsi dan kesimpulannya jelas.

## Referensi dan batas cakupan

Thompson–Gardner, *Calculus Made Easy*, Appendix hlm.308–325 dibaca lengkap, serta XI hlm.116–131 dan XVI hlm.184–190 sebagai landasan. R4 Spivak, Ch19 Appendix hlm.402–408, terkait perbandingan penampang. Seluruh contoh, nilai dan solusi ditulis baru. Teorema isoperimetrik dan poligon reguler, hasil klasik Kakeya, serta optimalitas Prince Rupert dipisahkan dari bukti yang benar-benar diberikan; status riset historis tidak diubah menjadi klaim saat ini. Konstruksi sumbat dari sumber diuji terhadap konveksitas dengan titik tengah dan dihitung ulang untuk hull dengan syarat eksplisit. Tidak ada komputasi perangkat lunak.
