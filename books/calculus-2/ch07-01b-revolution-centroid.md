# Bab 7.1 B — Volume, luas permukaan, kerja dan titik berat

Integral yang sama dapat menggambarkan besaran fisik yang berbeda. Kuncinya adalah mengetahui unsur kecil apa yang dijumlahkan: potongan volume, luas selimut, kerja, atau momen massa.

## 6. Kesetaraan metode cakram dan selimut silinder

### Menghitung objek yang sama dengan dua cara

Putar daerah $0\le x\le2$, $0\le y\le x^2$ terhadap sumbu $y$.

Dengan selimut silinder, setiap pita vertikal mempunyai jari-jari $x$ dan tinggi $x^2$. Volume adalah

```math
V=2\pi\int_0^2 x\cdot x^2\,dx=8\pi.
```

Dengan cincin mendatar, $0\le y\le4$. Untuk setiap $y$, batas dalam $x=\sqrt y$ dan batas luar $x=2$. Maka

```math
V=\pi\int_0^4(4-y)\,dy=8\pi.
```

Kita tidak boleh menggunakan cakram berjari-jari $\sqrt y$: daerah yang diputar berada di sebelah kanan kurva tersebut, bukan di sebelah kirinya.

### Kesetaraan melalui integrasi parsial

Misalkan $f$ meningkat ketat, terdiferensialkan kontinu, dan $f(x)\ge0$ pada $[a,b]$ dengan $0\le a\lt b$. Pertimbangkan daerah dari $x=a$ sampai $x=b$ di bawah grafik, lalu putar terhadap sumbu $y$.

Metode cincin menggunakan cakram terpotong dari sumbu hingga batas luar $b$. Untuk $0\le y\le f(a)$, jari-jari dalamnya $a$. Untuk $f(a)\le y\le f(b)$, jari-jari dalamnya $f^{-1}(y)$.

```math
V=\pi(b^2-a^2)f(a)+\pi\int_{f(a)}^{f(b)}\left[b^2-f^{-1}(y)^2\right]dy.
```

Gunakan $y=f(x)$ pada integral kedua. Penggantian ini sah oleh aturan rantai meski $f'$ dapat nol pada sebagian titik.

```math
V=\pi b^2f(b)-\pi a^2f(a)-\pi\int_a^b x^2 f'(x)\,dx
=2\pi\int_a^b x f(x)\,dx.
```

Persamaan terakhir berasal dari integrasi parsial. Jadi kesetaraan metode dapat diperoleh secara analitis, bukan hanya dari gambar.

Jika daerah melintasi sumbu putar, pita pada kedua sisi dapat menghasilkan selimut dengan jari-jari yang sama. Jangan menjumlahkan volume dua kali. Gunakan gabungan rentang tinggi pada setiap jari-jari atau pilih metode cincin yang lebih sederhana.

### Elipsoid putar

Elipsoid berasal dari kata *elips* dan akhiran yang berarti berbentuk serupa. Putar elips

```math
\frac{x^2}{a^2}+\frac{y^2}{b^2}=1,\qquad a,b\gt 0
```

terhadap sumbu $x$. Pada posisi $x$, jari-jari cakram adalah $b\sqrt{1-x^2/a^2}$.

```math
V=\pi b^2\int_{-a}^a(1-x^2/a^2)\,dx
=\frac43\pi ab^2.
```

Dengan $a=b=r$, kita memulihkan volume bola $4\pi r^3/3$.

### Torus

*Torus* berasal dari Latin, menunjuk pada bentuk bantalan membulat. Putar lingkaran berpusat di $(R,0)$ dan berjari-jari $r$ terhadap sumbu $y$, dengan $R\gt r\gt 0$. Benda padatnya berbentuk cincin tiga dimensi.

Pada tinggi $y$, dua jari-jari adalah $R\pm\sqrt{r^2-y^2}$.

```math
\begin{aligned}
V&=\pi\int_{-r}^r\left[(R+\sqrt{r^2-y^2})^2
-(R-\sqrt{r^2-y^2})^2\right]dy\\
&=4\pi R\int_{-r}^r\sqrt{r^2-y^2}\,dy\\
&=2\pi^2Rr^2.
\end{aligned}
```

Syarat $R\gt r$ memastikan lubang tidak menyentuh atau melintasi sumbu. Kasus $R\lt r$ memerlukan penanganan gabungan volume baru.

### Bola berlubang

Bola berjari-jari $R$ dilubangi oleh silinder koaksial berjari-jari $a$, dengan $0\lt a\lt R$. Sisa benda mempunyai tinggi

```math
h=2c,\qquad c=\sqrt{R^2-a^2}.
```

Pada posisi aksial $z$ dengan $\lvert z\rvert\le c$, cincin memiliki jari-jari luar $\sqrt{R^2-z^2}$ dan dalam $a$.

```math
V=\pi\int_{-c}^c(c^2-z^2)\,dz
=\frac43\pi c^3=\frac{\pi h^3}{6}.
```

Kesimpulan yang mengejutkan: volume sisa bergantung hanya pada tinggi sisa $h$, bukan secara terpisah pada radius awal dan radius lubang.

### Irisan dua silinder

Ambil dua silinder berjari-jari sama $r$ dengan sumbu masing-masing sejajar sumbu $x$ dan $y$, saling tegak lurus:

```math
y^2+z^2\le r^2,\qquad x^2+z^2\le r^2.
```

Pada tinggi $z$, perpotongan kedua syarat memberi persegi dengan sisi $2\sqrt{r^2-z^2}$. Jadi

```math
V=\int_{-r}^r4(r^2-z^2)\,dz=\frac{16r^3}{3}.
```

Tidak ada faktor $\pi$ karena irisan mendatar adalah persegi, bukan lingkaran.

Bila irisan tegak dari alas lingkaran berjari-jari $r$ berupa segitiga sama sisi, panjang sisinya $2\sqrt{r^2-x^2}$, luasnya $\sqrt3(r^2-x^2)$, sehingga volume $\frac43\sqrt3r^3$. Prinsip irisan tidak mensyaratkan benda berputar.

## 7. Luas permukaan hasil putaran

### Dari garis miring ke selimut frustum

Frustum berasal dari Latin *frustum*, potongan. Dalam geometri ini menunjuk pada kerucut yang puncaknya dipotong oleh bidang sejajar alas.

Jika dua jari-jari frustum adalah $r_1,r_2$ dan panjang rusuk miringnya $s$, luas selimutnya

```math
S=\pi(r_1+r_2)s.
```

Untuk membuktikan, lengkapi frustum menjadi kerucut besar. Kesebangunan memberi panjang rusuk miring kedua kerucut sebanding dengan jari-jari. Selisih luas selimut $\pi r\ell$ menghasilkan $\pi(r_1+r_2)s$. Jika $r_1=r_2$, frustum menjadi silinder dan rumusnya $2\pi r_1s$.

### Turunkan rumus permukaan kurva

Misalkan $f(x)\ge0$ dan $f\in C^1[a,b]$. Putar grafik $y=f(x)$ terhadap sumbu $x$.

Bagi interval menjadi titik $x_0=a\lt x_1\lt \cdots\lt x_n=b$. Potongan grafik didekati oleh ruas garis. Panjang ruas adalah

```math
s_i=\sqrt{(x_i-x_{i-1})^2+(f(x_i)-f(x_{i-1}))^2}.
```

Luas frustum bersesuaian adalah $\pi(f(x_{i-1})+f(x_i))s_i$. Teorema nilai rata-rata memberi suatu $\xi_i$ dalam interval sehingga

```math
s_i=\sqrt{1+f'(\xi_i)^2}\,\Delta x_i.
```

Kontinuitas seragam $f$ memastikan rata-rata dua nilai ujung mendekati nilai $f(\xi_i)$ ketika mesh menuju nol. Karena $f'$ kontinu, faktor akar terbatas. Jadi selisih jumlah frustum dan jumlah Riemann dari $2\pi f(x)\sqrt{1+f'(x)^2}$ menuju nol.

Dengan demikian, luas selimut adalah

```math
\boxed{S=2\pi\int_a^b f(x)\sqrt{1+f'(x)^2}\,dx.}
```

Jika grafik negatif, gunakan $\lvert f(x)\rvert$ sebagai jari-jari. Untuk grafik yang melintasi nol, pisahkan potongan sesuai tanda; dengan grafik terhadap $x$ yang tunggal, titik sumbu tidak menyebabkan pengulangan bidang selimut.

Bagian penutup berbentuk cakram atau cincin pada ujung bukan bagian dari rumus ini. Tambahkan luasnya jika yang diminta seluruh permukaan benda tertutup.

### Parameter umum

Untuk kurva reguler $x=x(t),y=y(t)$, $t\in[\alpha,\beta]$, luas selimut terhadap sumbu $x$ adalah

```math
S=2\pi\int_\alpha^\beta \lvert y(t)\rvert\sqrt{x'(t)^2+y'(t)^2}\,dt.
```

Terhadap sumbu $y$, ganti jari-jari menjadi $\lvert x(t)\rvert$.

Rumus ini mengukur permukaan yang disapu sepanjang lintasan. Bila kurva menyapu bagian permukaan yang sama lebih dari sekali, integral menghitung multiplicity, yakni jumlah lintasan yang melewati bagian tersebut. Untuk luas geometris permukaan, gunakan parameter yang tidak mengulang bagian positif luas.

Contoh: satu lingkaran penuh pada bidang $xy$ diputar terhadap diameter bukan dua belahan bola yang terpisah. Belahan atas dan bawah membentuk permukaan bola yang sama. Gunakan hanya satu setengah lingkaran.

### Contoh: kerucut terpotong

Putar grafik $y=1+2x$, $0\le x\le3$, terhadap sumbu $x$. Jari-jari ujung $1,7$, dan panjang miring $3\sqrt5$.

```math
S=2\pi\int_0^3(1+2x)\sqrt5\,dx=24\pi\sqrt5.
```

Jika kedua ujung ditutup, tambah $\pi(1^2+7^2)=50\pi$. Luas total tidak sama dengan volume; satuannya panjang kuadrat, bukan pangkat tiga.

## 8. Bola, zona, elipsoid dan terompet tak hingga

### Zona bola

Putar $f(x)=\sqrt{r^2-x^2}$ terhadap sumbu $x$. Pada $-r\lt x\lt r$,

```math
f'(x)=-\frac{x}{\sqrt{r^2-x^2}},\qquad
f(x)\sqrt{1+f'(x)^2}=r.
```

Permukaan antara bidang $x=c$ dan $x=d$ mempunyai luas

```math
S=2\pi r(d-c).
```

Bagian ini disebut zona bola. Luasnya hanya bergantung pada tinggi $d-c$, bukan lokasinya.

Untuk seluruh bola, ambil limit $c\to-r^+$ dan $d\to r^-$ karena turunan grafik tidak terhingga di kedua kutub. Hasil $4\pi r^2$. Alternatifnya, parameter setengah lingkaran menghindari singularitas turunan grafik.

Ada konsekuensi geometris menarik: pada proyeksi ortogonal belahan bola ke cakram, pita paralel dengan lebar $w$ terangkat menjadi setengah zona seluas $\pi rw$, terlepas dari arah pita. Jika kumpulan pita dengan jumlah lebar tepat $2r$ menutup cakram, lalu ada tumpang tindih positif luas pada bagian dalam cakram, luas naikannya tidak cukup untuk menutup seluruh belahan tanpa pengulangan. Ini menjelaskan mengapa tumpang tindih dalam pengaturan strip yang semula menutup tepat dapat menyebabkan kekurangan cakupan.

### Permukaan torus

Gunakan kurva pembangkit

```math
x=R+r\cos t,\qquad y=r\sin t,\qquad 0\le t\le2\pi.
```

Karena $R\gt r$, $x\gt 0$. Kecepatan sepanjang kurva adalah $r$. Putar terhadap sumbu $y$:

```math
S=2\pi r\int_0^{2\pi}(R+r\cos t)\,dt=4\pi^2Rr.
```

Parameter pembangkit mengulang titik awal di akhir, tetapi tidak mengulang busur positif panjang. Karena itu tidak ada penghitungan luas ganda.

### Permukaan elipsoid putar

Untuk elips pembangkit $x=a\cos t$, $y=b\sin t$, $0\le t\le\pi$, hitung luas rotasi terhadap sumbu $x$.

```math
S=2\pi b\int_0^\pi \sin t\sqrt{a^2\sin^2t+b^2\cos^2t}\,dt.
```

Dengan $u=\cos t$ dan simetri,

```math
S=4\pi b\int_0^1\sqrt{a^2+(b^2-a^2)u^2}\,du.
```

Terdapat tiga kasus.

Jika $a=b$, hasil $4\pi a^2$.

Jika $a\gt b$, definisikan $e=\sqrt{1-b^2/a^2}$. Ini bilangan positif kurang dari satu. Dari integral akar selisih kuadrat,

```math
S=2\pi b^2+\frac{2\pi ab}{e}\arcsin e.
```

Jika $b\gt a$, definisikan $q=\sqrt{b^2/a^2-1}$. Dari integral akar jumlah kuadrat,

```math
S=2\pi b^2+\frac{2\pi ab}{q}\operatorname{arsinh}q.
```

Kedua rumus memiliki limit yang benar pada kasus bola karena $\arcsin e/e\to1$ dan $\operatorname{arsinh}q/q\to1$.

### Terompet Gabriel

Putar grafik $y=1/x$, $x\ge1$, terhadap sumbu $x$.

Potong objek pada $x=T$. Volume bagian terbatas

```math
V(T)=\pi\int_1^T\frac{dx}{x^2}=\pi(1-1/T).
```

Limitnya $\pi$. Jadi benda tak hingga panjang dapat memiliki volume berhingga.

Luas selimut bagian tersebut adalah

```math
S(T)=2\pi\int_1^T\frac1x\sqrt{1+\frac1{x^4}}\,dx
\ge2\pi\ln T.
```

Batas bawah menuju tak hingga, sehingga luas permukaannya tak berhingga.

Bagaimana benda dapat diisi cat dengan jumlah berhingga, tetapi tidak mempunyai cukup cat untuk melapisi permukaan dengan ketebalan konstan positif? Ketika $x$ membesar, jari-jari tabung menuju nol. Lapisan yang menempati interior tidak dapat mempertahankan ketebalan radial positif yang sama di sepanjang tabung. Volume di dalam dan luas batas tidak mengukur hal yang sama.

Model ini ideal matematis; ukuran molekul atau ketebalan minimum lapisan menghilangkan asumsi geometris tanpa batas tersebut.

Lebih umum, untuk $y=x^{-p}$, $x\ge1$, $p\gt 0$, volume berhingga jika dan hanya jika $2p\gt 1$. Luas selimut berhingga jika dan hanya jika $p\gt 1$, karena

```math
1\le\sqrt{1+p^2x^{-2p-2}}\le\sqrt{1+p^2}.
```

Ini memberi perbandingan dua arah dengan integral $x^{-p}$. Terompet dengan volume berhingga dan luas tak berhingga terjadi pada $1/2\lt p\le1$.

## 9. Kerja berbobot, momen dan pusat massa

### Kerja dari penjumlahan gaya kecil

Jika gaya $F(x)$ sejajar arah perpindahan posisi $x$, kerja untuk perpindahan kecil $\Delta x$ didekati oleh $F(\xi)\Delta x$.

Untuk gaya kontinu dan perpindahan dari $a$ ke $b$,

```math
W=\int_a^b F(x)\,dx.
```

Kerja memiliki satuan newton meter atau joule. Tanda kerja menunjukkan kesesuaian arah gaya dengan perpindahan. Kerja negatif bukan kesalahan hitung.

Contoh: pegas ideal memiliki gaya pemulih $F(x)=-kx$, $k\gt 0$. Untuk meregangkan pegas dari posisi $x_1$ ke $x_2$ secara kuasistatik, gaya luar menyeimbangkan gaya pegas dan melakukan kerja

```math
W_{\rm luar}=\int_{x_1}^{x_2}kx\,dx=\frac k2(x_2^2-x_1^2).
```

Kerja oleh pegas adalah negatif dari nilai ini. Bila $k=80\,\mathrm{N/m}$, $x_1=0.1\,\mathrm m$, $x_2=0.3\,\mathrm m$, kerja luar $3.2\,\mathrm J$.

### Memindahkan isi wadah

Tangki tegak silinder berjari-jari $r$ terisi air dari dasar $z=0$ hingga $z=H$. Air dipompa menuju lubang di $z=L$, dengan $L\ge H$. Misalkan rapat massa $\rho$ konstan dan percepatan gravitasi $g$ konstan.

Potongan setebal $dz$ mempunyai volume $\pi r^2dz$, massa $\rho\pi r^2dz$, berat $\rho g\pi r^2dz$. Potongan tersebut diangkat sejauh $L-z$.

```math
W=\rho g\pi r^2\int_0^H(L-z)\,dz
=\rho g\pi r^2(LH-H^2/2).
```

Rumus ini berbeda dari berat seluruh air dikali jarak $L$, karena ketinggian awal setiap potongan berbeda. Jika rapat massa bergantung pada ketinggian atau tangki menyempit, letakkan $\rho(z)$ dan luas irisan $A(z)$ di dalam integral.

Kerja ini adalah model ideal untuk pertambahan energi potensial tanpa kehilangan energi karena gesekan atau pompa.

### Momen massa

Momen berasal dari Latin *momentum*, terkait dorongan atau pengaruh. Momen pertama massa terhadap titik asal mengukur distribusi massa dengan memberi bobot jarak bertanda.

Untuk batang pada $a\le x\le b$ dengan rapat massa linear $\lambda(x)\ge0$, massa dan momen adalah

```math
M=\int_a^b\lambda(x)\,dx,\qquad
Q=\int_a^b x\lambda(x)\,dx.
```

Jika $M\gt 0$, pusat massa

```math
\bar x=\frac QM.
```

Satuan $\lambda$ adalah kg/m, massa kg, momen pertama kg m, dan pusat massa m. Bila semua massa berada pada $[a,b]$, mengintegralkan $a\lambda(x)\le x\lambda(x)\le b\lambda(x)$ menunjukkan $a\le\bar x\le b$.

Untuk batang sepanjang $2$ m dengan $\lambda(x)=1+x$ kg/m ketika $x$ diukur numerik dalam meter,

```math
M=4,\qquad Q=\frac{14}{3},\qquad \bar x=\frac76\ \mathrm m.
```

Pusat massa bergeser ke kanan titik tengah karena sisi kanan lebih rapat.

### Centroid bidang

Centroid adalah pusat geometris suatu daerah (berasal dari *centre* dan akhiran bentuk *-oid*). Untuk lamina homogen, centroid berimpit dengan pusat massa.

Misalkan daerah dibatasi oleh $g(x)\le y\le f(x)$ pada $[a,b]$, dengan $g,f$ kontinu dan luas $A\gt 0$.

Irisan vertikal mempunyai luas kecil $(f-g)\,dx$. Titik tengah irisan berada di $y=(f+g)/2$. Dengan penjumlahan Riemann, diperoleh

```math
\begin{gathered}
A=\int_a^b(f-g)\,dx,\\
\bar x=\frac1A\int_a^b x(f-g)\,dx,\qquad
\bar y=\frac1{2A}\int_a^b(f^2-g^2)\,dx.
\end{gathered}
```

Untuk daerah $0\le y\le x^2$, $0\le x\le1$,

```math
A=\frac13,\qquad \bar x=\frac34,\qquad \bar y=\frac3{10}.
```

Jika rapat massa hanya bergantung pada $x$, kalikan setiap irisan dan momen dengan $\rho(x)$, lalu bagi dengan massa. Rapat massa yang bergantung pada kedua koordinat akan ditangani melalui integral ganda.

### Teorema Pappus sebagai akibat formula momen

Misalkan daerah berada pada satu sisi sumbu $y$, dengan $x\ge0$, dan diputar penuh tanpa mengulang volume positif. Dari metode selimut,

```math
V=2\pi\int_a^b x(f-g)\,dx=2\pi\bar x A.
```

Artinya volume adalah luas pembangkit dikali jarak yang ditempuh centroid. Untuk torus, luas cakram pembangkit $\pi r^2$ dan lintasan centroid $2\pi R$, sehingga volume $2\pi^2Rr^2$ kembali diperoleh.

Demikian pula untuk kurva reguler panjang $L_c$ di satu sisi sumbu, definisikan centroid panjang $\bar x_c=\int x\,ds/L_c$. Luas putarnya $2\pi\bar x_c L_c$, selama sapuan tidak berulang. Torus memiliki centroid kurva pada jarak $R$ dan keliling $2\pi r$, sehingga kembali mendapatkan $4\pi^2Rr$.

Jangan menggunakan formula ini secara buta jika sumbu memotong interior pembangkit; misalnya daerah simetris terhadap sumbu memiliki $\bar x=0$ tetapi volume putar positif.

Dari sudut epistemologi, keberhasilan dua formula untuk satu contoh tidak otomatis membuktikan keduanya berlaku untuk semua bentuk. Kesetaraan metode di atas bertumpu pada representasi irisan, hipotesis geometri, dan penjumlahan limit. Satuan dan tanda juga merupakan alat pemeriksaan yang berguna.

## Latihan bertahap

Gunakan panjang dalam satuan yang konsisten. Asumsikan rapat massa positif dan konstanta gravitasi seragam untuk masalah kerja, kecuali dinyatakan lain.


1. Putar daerah di bawah $y=2x$, $0\le x\le3$, terhadap sumbu $y$ dan hitung dengan selimut.
2. Hitung volume soal 1 dengan cincin.
3. Putar daerah di bawah $y=x^3$, $0\le x\le2$, terhadap sumbu $y$ dengan selimut.
4. Hitung soal 3 dengan cincin.
5. Putar persegi panjang $1\le x\le4$, $0\le y\le3$, terhadap sumbu $y$.
6. Putar daerah $-2\le x\le2$, $0\le y\le1$ terhadap sumbu $y$. Jelaskan mengapa menjumlahkan kedua sisi salah.
7. Hitung volume elipsoid dengan semisumbu aksial $a=5$ dan radius ekuator $b=2$.
8. Hitung volume bola berjari-jari $4$.
9. Hitung volume torus dengan $R=6,r=2$.
10. Hitung volume torus dengan $R=4,r=1$.
11. Bola berjari-jari $5$ dilubangi silinder berjari-jari $3$ melalui pusat. Hitung tinggi sisa dan volume.
12. Suatu bola berlubang memiliki tinggi sisa $6$. Tentukan volume sisa.
13. Hitung volume irisan dua silinder tegak lurus dengan jari-jari $3$.
14. Alas benda adalah cakram berjari-jari $2$. Irisan tegak terhadap diameter selalu persegi. Hitung volume.
15. Ganti irisan persegi soal 14 dengan segitiga sama sisi; hitung volume.
16. Piramida beralas luas $20$ memiliki tinggi $9$. Turunkan luas irisan sejajar alas dan hitung volume.
17. Hitung luas selimut frustum berjari-jari $2$ dan $5$ dengan panjang miring $4$.
18. Putar grafik $y=3$, $0\le x\le4$, terhadap sumbu $x$; hitung luas selimut dan luas total bila ditutup.
19. Putar grafik $y=2x$, $0\le x\le3$, terhadap sumbu $x$; hitung luas selimut.
20. Putar grafik $y=-2$, $0\le x\le5$, terhadap sumbu $x$; hitung luas selimut.
21. Putar grafik $y=1-x$ pada $[0,2]$ terhadap sumbu $x$. Hitung luas selimut.
22. Kurva $x=t,y=3t$, $0\le t\le2$, diputar terhadap sumbu $y$. Hitung luas selimut.
23. Putar kurva setengah lingkaran $x=2\cos t,y=2\sin t$, $0\le t\le\pi$, terhadap sumbu $x$; hitung luas selimut.
24. Jika parameter soal 23 diperluas hingga $2\pi$, berapa luas sapuan dengan multiplicity? Berapa luas geometrisnya?
25. Hitung luas zona pada bola berjari-jari $7$, tinggi zona $3$.
26. Hitung luas bola berjari-jari $5$.
27. Tentukan luas selimut topi bola berjari-jari $4$ dengan tinggi $1$; jangan masukkan bidang datar penutup.
28. Hitung luas torus dengan $R=6,r=2$.
29. Hitung luas torus dengan $R=5,r=1$.
30. Hitung luas elipsoid putar dengan $a=2,b=1$ dalam bentuk fungsi invers trigonometri.
31. Hitung luas elipsoid putar dengan $a=1,b=\sqrt2$ dalam bentuk arsinh.
32. Untuk terompet Gabriel, hitung volume hingga $T=4$.
33. Buktikan bahwa luas permukaan terompet Gabriel dari $1$ hingga $T$ minimal $2\pi\ln T$.
34. Tentukan konvergensi volume dan luas selimut untuk $y=x^{-3/4}$, $x\ge1$.
35. Tentukan konvergensi volume dan luas selimut untuk $y=x^{-2}$, $x\ge1$, dan hitung volumenya.
36. Tentukan konvergensi volume dan luas untuk $y=x^{-1/2}$, $x\ge1$.
37. Gaya konstan $7$ N searah gerak sejauh $3$ m. Hitung kerja.
38. Gaya $F(x)=12x$ N dengan $x$ dalam meter. Hitung kerja dari $0$ hingga $2$ m.
39. Pegas $k=50$ N/m diregangkan dari $0.2$ hingga $0.4$ m. Hitung kerja luar.
40. Pada pegas soal 39, hitung kerja oleh pegas selama peregangan tersebut.
41. Tangki silinder $r=1,H=2,L=3$ dalam meter. Densitas air $1000$ kg/m³ dan $g=10$ m/s². Hitung kerja ideal memompa air.
42. Tangki berbentuk kerucut dengan titik puncak dasar $z=0$, tinggi $2$, radius atas $1$, penuh air. Hitung kerja ideal mengangkat air sampai $z=2$ memakai $\rho g=10000$ N/m³.
43. Batang $0\le x\le3$ mempunyai $\lambda(x)=2$ kg/m. Hitung massa, momen, pusat.
44. Batang $0\le x\le2$ mempunyai $\lambda(x)=x$ kg/m. Hitung massa, momen, pusat.
45. Batang $-1\le x\le1$ mempunyai $\lambda(x)=2+x$. Hitung pusat massa.
46. Hitung centroid persegi panjang $[0,3]\times[0,2]$.
47. Hitung centroid daerah $0\le x\le2$, $0\le y\le x$.
48. Hitung centroid daerah $0\le x\le1$, $x^2\le y\le x$.
49. Hitung centroid daerah $0\le x\le1$, $0\le y\le1-x$ dengan rapat massa bidang $\rho(x)=1+x$.
50. Gunakan Pappus untuk menghitung volume putar persegi panjang $[2,4]\times[0,3]$ terhadap sumbu $y$.
51. Gunakan centroid panjang untuk menentukan luas selimut silinder dari ruas garis $x=4$, $1\le y\le6$, diputar terhadap sumbu $y$.
52. Berikan contoh saat Pappus tidak dapat diterapkan langsung karena sumbu melintasi interior pembangkit.

## Pembahasan latihan

1. $2\pi\int_0^3 2x^2\,dx=36\pi$.
2. Pada $0\le y\le6$, cincin luar radius $3$ dan dalam $y/2$. Nilai $\pi\int_0^6(9-y^2/4)\,dy=36\pi$.
3. $2\pi\int_0^2x^4\,dx=64\pi/5$.
4. Cincin pada tinggi $y$ mempunyai radius luar $2$ dan dalam $y^{1/3}$. Integral $\pi\int_0^8(4-y^{2/3})\,dy=64\pi/5$.
5. Luas cincin $15\pi$ dan tinggi $3$; volume $45\pi$.
6. Benda adalah silinder radius $2$ dan tinggi $1$, volume $4\pi$. Pita kiri dan kanan menyapu selimut yang sama, sehingga penjumlahan keduanya menggandakan benda.
7. $\frac43\pi(5)(2^2)=80\pi/3$.
8. $\frac43\pi4^3=256\pi/3$.
9. $2\pi^2(6)(2^2)=48\pi^2$.
10. $2\pi^2(4)(1^2)=8\pi^2$.
11. $c=\sqrt{25-9}=4$, tinggi $8$, volume $4\pi c^3/3=256\pi/3$.
12. $\pi6^3/6=36\pi$.
13. $16(3^3)/3=144$.
14. Luas persegi pada posisi $x$ adalah $4(4-x^2)$. Integral pada $[-2,2]$ bernilai $128/3$.
15. Luas irisan $\sqrt3(4-x^2)$. Integral bernilai $32\sqrt3/3$.
16. Pada ketinggian $z$ dari dasar, skala panjang $1-z/9$, luas $20(1-z/9)^2$. Volume $\int_0^9 20(1-z/9)^2\,dz=60$.
17. $\pi(2+5)4=28\pi$.
18. Selimut $2\pi(3)(4)=24\pi$. Tambah kedua penutup $18\pi$, total $42\pi$.
19. $2\pi\int_0^3 2x\sqrt5\,dx=18\pi\sqrt5$.
20. Radius $\lvert -2\rvert=2$. Luas $20\pi$.
21. Turunan $-1$, kecepatan grafik $\sqrt2$. Integral $2\pi\sqrt2\int_0^2\lvert1-x\rvert\,dx=2\pi\sqrt2$.
22. Radius $t$, kecepatan $\sqrt{10}$. Luas $2\pi\sqrt{10}\int_0^2t\,dt=4\pi\sqrt{10}$.
23. Radius $2\sin t$, kecepatan $2$. Luas $8\pi\int_0^\pi\sin t\,dt=16\pi$.
24. Integral dengan radius mutlak pada $[0,2\pi]$ bernilai $32\pi$, tetapi permukaan yang sama disapu dua kali. Luas geometris $16\pi$.
25. $2\pi(7)(3)=42\pi$.
26. $4\pi(5^2)=100\pi$.
27. $2\pi(4)(1)=8\pi$.
28. $4\pi^2(6)(2)=48\pi^2$.
29. $4\pi^2(5)(1)=20\pi^2$.
30. $e=\sqrt3/2$. Hasil $2\pi+(8\pi/\sqrt3)\arcsin(\sqrt3/2)=2\pi+8\pi^2/(3\sqrt3)$.
31. $q=1$. Hasil $4\pi+2\sqrt2\pi\operatorname{arsinh}1$.
32. $\pi(1-1/4)=3\pi/4$.
33. Faktor $\sqrt{1+x^{-4}}\ge1$. Integrasi mempertahankan ketaksamaan, sehingga $S(T)\ge2\pi\int_1^Tdx/x=2\pi\ln T$.
34. Volume berhingga karena $2p=3/2\gt 1$; luas tak berhingga karena $p=3/4\le1$.
35. Keduanya berhingga. Volume $\pi\int_1^\infty x^{-4}\,dx=\pi/3$.
36. Keduanya divergen: volume berperilaku seperti integral $1/x$, dan luas setidaknya $2\pi\int_1^\infty x^{-1/2}dx$.
37. $W=7\cdot3=21$ J.
38. $\int_0^2 12x\,dx=24$ J.
39. $50(0.4^2-0.2^2)/2=3$ J.
40. Gaya pegas berlawanan arah peregangan; kerja $-3$ J.
41. $10000\pi\int_0^2(3-z)\,dz=40000\pi$ J.
42. Radius irisan $z/2$, luas $\pi z^2/4$. Kerja $10000\pi\int_0^2 (z^2/4)(2-z)\,dz=(10000\pi)/3$ J.
43. $M=6$ kg, $Q=9$ kg m, $\bar x=3/2$ m.
44. $M=2$ kg, $Q=8/3$ kg m, $\bar x=4/3$ m.
45. $M=\int_{-1}^1(2+x)dx=4$. Momen $\int_{-1}^1(2x+x^2)dx=2/3$. Pusat $1/6$.
46. Simetri memberi $(3/2,1)$.
47. Luas $\int_0^2x\,dx=2$. Momen terhadap sumbu $y$ adalah $\int_0^2x^2 dx=8/3$; terhadap sumbu $x$ adalah $\frac12\int_0^2x^2dx=4/3$. Centroid $(4/3,2/3)$.
48. $A=\int_0^1(x-x^2)dx=1/6$. Momen $x$ berbobot luas $=1/3-1/4=1/12$; momen $y$ berbobot luas $=(1/3-1/5)/2=1/15$. Centroid $(1/2,2/5)$.
49. Massa $\int_0^1(1+x)(1-x)dx=2/3$. Momen pertama terhadap sumbu $y$ adalah $\int_0^1 x(1-x^2)dx=1/4$; terhadap sumbu $x$ ialah $\frac12\int_0^1(1+x)(1-x)^2dx=5/24$. Pusat massa $(3/8,5/16)$.
50. Luas $6$, centroid berjarak $3$ dari sumbu. Volume $2\pi(3)(6)=36\pi$.
51. Panjang kurva $5$ dan centroid panjang berjarak $4$. Luas selimut $2\pi(4)(5)=40\pi$.
52. Cakram berjari-jari $1$ berpusat di titik asal yang diputar terhadap sumbu $y$ menghasilkan bola. Centroid berada tepat pada sumbu, sehingga formula $2\pi\bar x A$ memberi nol jika diterapkan tanpa syarat. Kesalahannya ialah sumbu melintasi interior dan sapuan berulang.

## Evaluasi mandiri

Setiap soal bernilai empat poin. Nyatakan jari-jari, panjang, tinggi, atau bobot yang dijumlahkan sebelum menghitung. Jangan sertakan tutup bila hanya luas selimut diminta.

1. Putar daerah di bawah $y=x^2+1$, $1\le x\le3$, terhadap sumbu $y$. Hitung dengan selimut dan cincin.
2. Bola berjari-jari $13$ dilubangi silinder berjari-jari $5$. Hitung volume yang tersisa.
3. Benda irisan dua silinder dengan sumbu tegak lurus memiliki radius sama $2$. Turunkan volume menggunakan potongan mendatar.
4. Suatu frustum mempunyai jari-jari ujung $1,4$ dan tinggi aksial $4$. Tentukan luas permukaan total tertutup.
5. Hitung luas permukaan sferis antara bidang $x=-2$ dan $x=3$ pada bola berjari-jari $5$. Jelaskan mengapa luas tidak bergantung pada posisi bidang bila jaraknya tetap.
6. Hitung volume dan luas selimut torus dengan $R=7,r=2$.
7. Terompet $y=x^{-2/3}$, $x\ge1$, diputar terhadap sumbu $x$. Hitung volume dan buktikan luas selimut divergen.
8. Tangki silinder radius $2$ m berisi cairan hingga tinggi $3$ m. Cairan diangkat hingga tinggi $5$ m. Gunakan berat per satuan volume $9000$ N/m³. Hitung kerja ideal.
9. Tentukan massa, momen dan pusat massa batang $0\le x\le4$ dengan rapat linear $\lambda(x)=1+2x$ kg/m.
10. Tentukan centroid daerah $0\le x\le1$, $0\le y\le x^3$, lalu hitung volume putar terhadap sumbu $y$ melalui Pappus.

## Pembahasan evaluasi

**1.** Selimut:

```math
V=2\pi\int_1^3x(x^2+1)dx=2\pi(20+4)=48\pi.
```

Untuk $0\le y\le2$, jari-jari dalam $1$ dan luar $3$. Untuk $2\le y\le10$, bagian dalam $\sqrt{y-1}$. Maka

```math
V=\pi\left[\int_0^2 8\,dy+\int_2^{10}(10-y)\,dy\right]=48\pi.
```

**2.** Tinggi setengah sisa $c=\sqrt{169-25}=12$. Pada posisi $z$ luas cincin $\pi(144-z^2)$ untuk $-12\le z\le12$. Volume $4\pi(12^3)/3=2304\pi$.

**3.** Untuk tinggi $z$ antara $-2$ dan $2$, kedua syarat silinder membatasi $x,y$ masing-masing pada $[-\sqrt{4-z^2},\sqrt{4-z^2}]$. Luas persegi $4(4-z^2)$, volume

```math
\int_{-2}^2 4(4-z^2)\,dz=\frac{128}{3}.
```

**4.** Panjang miring $\sqrt{4^2+(4-1)^2}=5$. Selimut $\pi(4+1)5=25\pi$. Dua tutup memberi $\pi(1+16)=17\pi$. Total $42\pi$.

**5.** $S=2\pi r(d-c)=2\pi(5)(5)=50\pi$. Pada setiap posisi interior grafik bola, produk antara radius dan faktor panjang busur sama dengan $r$, konstan. Jadi perpindahan zona selama tingginya tetap tidak mengubah luas permukaan sferisnya.

**6.** Volume $2\pi^2Rr^2=56\pi^2$, luas $4\pi^2Rr=56\pi^2$. Nilai numeriknya kebetulan sama, tetapi satuannya masing-masing panjang kubik dan panjang kuadrat.

**7.** Volume

```math
V=\pi\int_1^\infty x^{-4/3}dx=3\pi.
```

Untuk luas, faktor panjang busur minimal $1$. Karena itu $S(T)\ge2\pi\int_1^T x^{-2/3}dx=6\pi(T^{1/3}-1)$, yang divergen.

**8.** Irisan air beratnya $9000(4\pi)dz$. Jarak angkat $5-z$. Kerja

```math
W=36000\pi\int_0^3(5-z)dz=378000\pi\ \mathrm J.
```

**9.** Massa $\int_0^4(1+2x)dx=20$ kg. Momen $\int_0^4(x+2x^2)dx=8+128/3=152/3$ kg m. Pusat massa $\bar x=38/15$ m, lebih besar dari titik tengah karena rapat massa meningkat.

**10.** Luas $A=1/4$. Momen $\int_0^1x^4dx=1/5$ dan $\frac12\int_0^1x^6dx=1/14$. Centroid $(4/5,2/7)$. Volume $2\pi(4/5)(1/4)=2\pi/5$. Sumbu menyentuh batas, tidak memotong interior positif luas, sehingga penggunaan Pappus sah.

### Kriteria penguasaan

Target minimal $32/40$. Ulangi soal 1 bila pemilihan cincin dan selimut belum benar. Ulangi soal 4–7 apabila luas, volume, penutup atau limit tak wajar masih tertukar. Ulangi soal 8–10 jika satuan atau jarak berbobot belum jelas.

## Referensi dan audit cakupan

R4 Michael Spivak, *Calculus*, edisi keempat (2008), Lampiran Bab 19 hlm. 402–408 untuk pembuktian metode cakram/selimut melalui jumlah, frustum dan permukaan, elipsoid, torus, bola berlubang, irisan nonlingkaran, zona bola serta terompet tak hingga. R6 Mark Zegarelli, *Calculus II For Dummies* (2008), Bab 10 hlm. 219–240 untuk volume, metode irisan, putaran dan luas permukaan; metode di sini mempertahankan pemisahan daerah dan radius mutlak saat sumbu memotong atau bergeser. R7 Richard Courant, Herbert Robbins dan Ian Stewart, *What Is Mathematics?*, edisi kedua (1996), suplemen Bab VIII §1 hlm. 464–468 untuk definisi integral melalui jumlah, kerja gaya berubah dan dasar panjang busur.

Contoh dan latihan disusun baru. Variasi momen, centroid, dan teorema Pappus merupakan pengembangan dari metode irisan dan jumlah berbobot; tidak diatribusikan sebagai kutipan dari sumber. Integral ganda dan permukaan umum akan dibahas dalam bab multivariabel.
