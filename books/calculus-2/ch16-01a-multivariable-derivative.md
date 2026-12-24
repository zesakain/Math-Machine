# Turunan fungsi banyak variabel

Dalam kalkulus satu variabel, masukan sebuah fungsi adalah satu bilangan real. Tetapi luas, volume, energi dan banyak besaran geometri dapat bergantung pada beberapa masukan sekaligus.

Untuk memperluas kalkulus, kita harus memahami apa yang terjadi ketika semua koordinat berubah secara bersamaan, bukan hanya satu demi satu.

## 1. Domain dalam ruang Euclidean dan sistem koordinat

### Titik, vektor dan besaran skalar

Ruang Euclidean $\mathbb R^n$ terdiri atas semua tupel terurut $(x_1,\ldots,x_n)$ dengan masing-masing komponen real.

Istilah Euclidean merujuk pada Euklides. Kita menggunakan panjang dan sudut yang ditentukan oleh hasil kali titik Euclidean.

Norma Euclidean untuk vektor $\mathbf v$ adalah

```math
\|\mathbf v\|=\sqrt{v_1^2+\cdots+v_n^2}.
```

Titik $\mathbf a$ menunjukkan posisi; vektor $\mathbf h$ menunjukkan perpindahan. Posisi setelah perpindahan adalah $\mathbf a+\mathbf h$. Keduanya dapat diwakili oleh tupel, tetapi perannya berbeda.

Fungsi skalar $f:D\subseteq\mathbb R^n\to\mathbb R$ memberi satu keluaran real per titik. Fungsi bernilai vektor $F:D\subseteq\mathbb R^n\to\mathbb R^m$ memberi $m$ keluaran.

Kata *skalar* berkaitan dengan skala besaran, sedangkan *vektor* berasal dari Latin *vehere*, membawa. Vektor di ruang Euclidean mempunyai panjang dan, bila bukan nol, arah.

### Domain terbuka

Bola terbuka berjari-jari $\delta\gt 0$ di sekitar $\mathbf a$ adalah

```math
B(\mathbf a,\delta)=\{\mathbf x:\|\mathbf x-\mathbf a\|\lt \delta\}.
```

Himpunan $D$ disebut terbuka jika untuk setiap $\mathbf a\in D$ ada bola terbuka kecil di sekitar $\mathbf a$ yang seluruhnya berada dalam $D$.

Mengapa ini penting? Turunan di titik interior melibatkan perpindahan kecil dari segala arah. Pada batas suatu domain, beberapa arah keluar dari domain, sehingga definisi turunan yang biasa perlu disesuaikan.

Contoh: fungsi $f(x,y)=\sqrt{4-x^2-y^2}$ terdefinisi pada cakram tertutup $x^2+y^2\le4$. Turunan biasa yang memakai lingkungan terbuka dibahas pada interior $x^2+y^2\lt 4$.

Fungsi $g(x,y,z)=\ln(x-y^2-z^2)$ mempunyai domain terbuka $x\gt y^2+z^2$.

### Kartesian, silindris dan sferis

Sistem koordinat Kartesian menulis titik ruang tiga dimensi sebagai $(x,y,z)$.

Untuk simetri terhadap sumbu $z$, koordinat silindris menggunakan $(r,\theta,z)$:

```math
x=r\cos\theta,\qquad y=r\sin\theta,\qquad z=z,
\qquad r\ge0.
```

Di luar sumbu $z$, $r=\sqrt{x^2+y^2}\gt 0$. Sudut polar $\theta$ ditentukan modulo $2\pi$; gunakan cabang sudut pada daerah tertentu jika memerlukan invers yang kontinu.

Koordinat sferis menggunakan $(\rho,\theta,\varphi)$, dengan $\rho$ jarak ke asal, $\theta$ azimut pada bidang $xy$, dan $\varphi$ sudut dari arah sumbu $z$ positif:

```math
\begin{aligned}
x&=\rho\sin\varphi\cos\theta,\\
y&=\rho\sin\varphi\sin\theta,\\
z&=\rho\cos\varphi.
\end{aligned}
```

Kita pilih $\rho\ge0$, $0\le\varphi\le\pi$. Azimut tetap periodik.

Konvensi simbol sudut dapat berbeda antarbuku; selalu periksa mana sudut dari sumbu vertikal dan mana sudut dalam bidang mendatar.

Contoh: titik $(\sqrt3,1,2)$ memiliki $r=2$, $\theta=\pi/6$, $\rho=2\sqrt2$, $\varphi=\pi/4$.

Sebuah *chart* atau peta koordinat adalah pemetaan dengan koordinat yang dapat dibalik secara lokal pada daerah yang sesuai. Pada sumbu silindris, $r=0$ menyebabkan semua $\theta$ menunjukkan titik yang sama. Pada kutub sferis, azimut juga tidak unik. Karena itu koordinat tersebut bukan satu chart mulus yang unik untuk seluruh ruang.

## 2. Grafik, himpunan level dan turunan parsial

### Dua cara memvisualisasikan fungsi

Untuk $f:\mathbb R^2\to\mathbb R$, grafik adalah permukaan $(x,y,z)$ dengan $z=f(x,y)$.

Himpunan level adalah kumpulan titik masukan yang memberikan nilai sama:

```math
L_c=\{(x,y)\in D:f(x,y)=c\}.
```

Sebagai contoh, $f(x,y)=x^2+4y^2$. Grafiknya paraboloid eliptik, sementara level $c\gt 0$ merupakan elips pada bidang $xy$; level nol hanya titik asal, dan level negatif kosong.

Untuk fungsi tiga variabel, grafik umumnya berada di $\mathbb R^4$ dan sulit digambar secara langsung. Tetapi permukaan level $f(x,y,z)=c$ masih dapat divisualisasikan di ruang tiga dimensi.

### Turunan sebagian

Misalkan $f$ terdefinisi pada lingkungan terbuka titik $(a,b)$. Turunan parsial terhadap variabel pertama adalah

```math
\frac{\partial f}{\partial x}(a,b)
=\lim_{h\to0}\frac{f(a+h,b)-f(a,b)}h.
```

Variabel $y$ ditahan tetap pada $b$.

Turunan parsial terhadap variabel kedua didefinisikan analog:

```math
\frac{\partial f}{\partial y}(a,b)
=\lim_{h\to0}\frac{f(a,b+h)-f(a,b)}h.
```

Kata *parsial* berasal dari Latin *pars*, bagian. Dalam definisi ini, kita meneliti satu bagian perubahan, yakni ketika hanya satu koordinat bergerak. Simbol $\partial$ dipakai untuk membedakan turunan parsial dari turunan biasa $d/dx$.

Contoh:

```math
f(x,y)=2x^2y+3xy^3.
```

Karena $y$ dianggap konstanta ketika menurunkan terhadap $x$,

```math
f_x=4xy+3y^3,\qquad
f_y=2x^2+9xy^2.
```

Pada $(1,2)$, $f_x=32$, $f_y=38$.

Secara geometris, $f_x(a,b)$ adalah kemiringan garis singgung dari irisan grafik pada bidang $y=b$. Turunan $f_y$ menggunakan irisan bidang $x=a$.

### Pangkat dengan eksponen berubah

Untuk fungsi $g(x,y)=x^y$ pada $x\gt 0$, definisikan $x^y=e^{y\ln x}$.

```math
g_x=yx^{y-1},\qquad
g_y=x^y\ln x.
```

Turunan pertama memakai $y$ sebagai konstanta, turunan kedua memakai $x$ sebagai konstanta. Syarat $x\gt 0$ diperlukan untuk representasi eksponensial real dengan eksponen sebarang.

### Contoh sensitivitas besaran

Volume kerucut $V(r,h)=\pi r^2h/3$, dengan $r,h\gt 0$. Pada geometri ideal ini,

```math
V_r=\frac{2\pi rh}{3},\qquad V_h=\frac{\pi r^2}{3}.
```

Keduanya memiliki satuan panjang kuadrat jika $r,h$ dinyatakan dalam panjang. Sensitivitas terhadap radius dan tinggi berbeda.

Menghitung kedua turunan parsial belum menjamin bahwa ketika keduanya berubah bersama, perubahan total selalu mendekati jumlah linier. Untuk itu diperlukan definisi turunan total.

## 3. Limit bersama dan perbedaan perubahan setiap koordinat

### Definisi limit multivariabel

Untuk fungsi real $f$ pada $D\subseteq\mathbb R^n$, limit $\lim_{\mathbf x\to\mathbf a}f(\mathbf x)=L$ berarti untuk setiap $\varepsilon\gt 0$ ada $\delta\gt 0$ sehingga

```math
0\lt \|\mathbf x-\mathbf a\|\lt \delta,\ \mathbf x\in D
\quad\Longrightarrow\quad |f(\mathbf x)-L|\lt \varepsilon.
```

Titik masukan dapat mendekat dari semua arah dan melalui semua lintasan yang berada dalam domain.

Kontinuitas di $\mathbf a$ berarti limit tersebut ada dan sama dengan $f(\mathbf a)$.

Secara ekuivalen, untuk setiap barisan $\mathbf x_k\in D\setminus\{\mathbf a\}$ dengan $\mathbf x_k\to\mathbf a$, berlaku $f(\mathbf x_k)\to L$. Arah dari definisi epsilon–delta langsung; konvers mengikuti kontradiksi dengan memilih titik yang melanggar batas galat pada jarak kurang dari $1/k$.

### Contoh membuktikan limit

Untuk $f(x,y)=x^2y/(x^2+y^2)$ di luar asal,

```math
\left|\frac{x^2y}{x^2+y^2}\right|\le|y|\le\sqrt{x^2+y^2}.
```

Ketika $(x,y)\to(0,0)$, batas kanan menuju nol. Jadi limit bersama nol. Cara ini mengontrol seluruh lingkungan, bukan beberapa garis khusus.

### Dua lintasan cukup untuk menolak limit

Ambil $g(x,y)=xy/(x^2+y^2)$ di luar asal.

Pada lintasan $y=x$, hasilnya $1/2$. Pada lintasan $y=0$, hasilnya nol. Kedua lintasan menuju asal; limit bersama tidak ada.

Menemukan dua lintasan dengan limit berbeda sudah cukup menolak limit bersama. Sebaliknya, memeriksa semua garis lurus belum cukup membuktikan keberadaan limit.

Ambil

```math
h(x,y)=\frac{x^2y}{x^4+y^2},\qquad (x,y)\ne(0,0).
```

Pada garis $y=mx$ dengan $m\ne0$, kita memperoleh $mx/(x^2+m^2)\to0$. Pada $y=0$ maupun $x=0$, nilainya nol.

Namun pada parabola $y=x^2$, nilainya tepat $1/2$. Jadi meski semua garis lurus memberi limit nol, limit bersama tidak ada.

Lintasan bergantung pada koordinat seperti parabola dapat mengungkap pertumbuhan yang disembunyikan oleh pendekatan linear.

### Parsial dapat ada tanpa kontinuitas

Definisikan $h(0,0)=0$ menggunakan fungsi terakhir. Pada kedua sumbu nilainya nol, sehingga $h_x(0,0)=h_y(0,0)=0$.

Tetapi fungsi tidak kontinu di asal karena nilai pada $y=x^2$ adalah $1/2$. Akibatnya ia tidak dapat terdiferensialkan total di asal.

Ini menunjukkan bahwa eksistensi semua turunan parsial pada satu titik hanya mengontrol perubahan di sepanjang sumbu, bukan seluruh perubahan kecil.

## 4. Turunan total, matriks Jacobi dan kondisi kecukupan

### Turunan sebagai pemetaan linear

Misalkan $F:D\subseteq\mathbb R^n\to\mathbb R^m$ dan $\mathbf a$ titik interior.

Kita mengatakan $F$ terdiferensialkan total di $\mathbf a$ bila terdapat pemetaan linear $L:\mathbb R^n\to\mathbb R^m$ sehingga

```math
F(\mathbf a+\mathbf h)=F(\mathbf a)+L\mathbf h+\mathbf r(\mathbf h),
\qquad
\frac{\|\mathbf r(\mathbf h)\|}{\|\mathbf h\|}\to0
```

saat $\mathbf h\to\mathbf0$.

Pemetaan $L$ disebut turunan total atau turunan Fréchet di $\mathbf a$, ditulis $DF(\mathbf a)$. Nama tersebut merujuk pada Maurice Fréchet.

Galat $\mathbf r$ lebih kecil dibandingkan panjang perpindahan. Definisi ini memperluas ide pendekatan linear terbaik pada kalkulus satu variabel.

### Keunikan dan kaitan dengan turunan parsial

Jika dua pemetaan linear $L_1,L_2$ memenuhi definisi, maka $(L_1-L_2)\mathbf h=o(\|\mathbf h\|)$. Ambil $\mathbf h=t\mathbf v$ untuk vektor tetap $\mathbf v\ne0$ dan $t\gt 0$. Bagi dengan $t$ lalu ambil limit; didapat $(L_1-L_2)\mathbf v=0$. Ini berlaku untuk semua arah, jadi $L_1=L_2$.

Ambil $\mathbf h=t\mathbf e_j$ dengan $\mathbf e_j$ vektor basis koordinat. Definisi menunjukkan

```math
L\mathbf e_j=\frac{\partial F}{\partial x_j}(\mathbf a).
```

Kolom matriks pemetaan linear $L$ berisi turunan parsial vektor tersebut. Jika $F=(F_1,\ldots,F_m)$, matriks Jacobian (matriks Jacobi) ialah

```math
JF(\mathbf a)=\left[\frac{\partial F_i}{\partial x_j}(\mathbf a)\right]_
{1\le i\le m,\,1\le j\le n}.
```

Nama Jacobian berasal dari Carl Gustav Jacob Jacobi. Ukurannya $m\times n$: jumlah keluaran menunjukkan banyak baris, jumlah masukan banyak kolom.

Jika $m=1$, Jacobian adalah baris turunan parsial. Turunan total bekerja melalui perkalian matriks dan vektor.

Contoh $F(x,y)=(x^2y,\sin(x+y),x-y)$. Matriksnya

```math
JF=
\begin{pmatrix}
2xy&x^2\\
\cos(x+y)&\cos(x+y)\\
1&-1
\end{pmatrix}.
```

### Diferensiabilitas mengakibatkan kontinuitas

Dari definisi, $F(\mathbf a+\mathbf h)-F(\mathbf a)=L\mathbf h+\mathbf r(\mathbf h)$. Karena setiap pemetaan linear berdimensi berhingga memiliki batas $\|L\mathbf h\|\le C\|\mathbf h\|$, kedua suku menuju nol. Jadi $F$ kontinu di $\mathbf a$.

### Cukup: parsial kontinu di sekitar titik

Jika seluruh turunan parsial $F_i$ ada pada lingkungan titik $\mathbf a$ dan kontinu di titik itu, maka $F$ terdiferensialkan total di $\mathbf a$ dengan turunan $JF(\mathbf a)$.

Bukti untuk fungsi skalar $f$ sudah mencukupi karena fungsi vektor dapat diperiksa komponen demi komponen.

Untuk $\mathbf h=(h_1,\ldots,h_n)$ kecil, definisikan titik bertahap

```math
\mathbf a^{(j)}=\mathbf a+\sum_{k=1}^j h_k\mathbf e_k,\qquad
\mathbf a^{(0)}=\mathbf a.
```

Karena ada bola kecil di dalam domain, semua ruas pendek ini berada di domain untuk $\|\mathbf h\|$ kecil.

Jumlah perubahan adalah jumlah teleskopik:

```math
f(\mathbf a+\mathbf h)-f(\mathbf a)=
\sum_{j=1}^n[f(\mathbf a^{(j)})-f(\mathbf a^{(j-1)})].
```

Pada setiap ruas hanya koordinat ke-$j$ berubah. Teorema nilai rata-rata satu variabel memberi suatu titik $\boldsymbol\xi_j$ di ruas itu sehingga suku ke-$j$ bernilai $\partial_j f(\boldsymbol\xi_j)h_j$. Bila $h_j=0$, suku nol tanpa perlu memilih titik khusus.

Kurangi bentuk linear $\sum_j\partial_j f(\mathbf a)h_j$. Galat dibatasi oleh

```math
\sum_{j=1}^n|\partial_j f(\boldsymbol\xi_j)-\partial_j f(\mathbf a)|\,|h_j|.
```

Semua $\boldsymbol\xi_j$ menuju $\mathbf a$ saat $\mathbf h\to0$. Karena jumlah koordinat berhingga dan turunan parsial kontinu di $\mathbf a$, untuk $\mathbf h$ cukup kecil semua perbedaan turunan lebih kecil dari $\varepsilon$.

Dengan ketaksamaan Cauchy–Schwarz, $\sum|h_j|\le\sqrt n\|\mathbf h\|$. Maka besar galat tidak melebihi $\varepsilon\sqrt n\|\mathbf h\|$. Karena $\varepsilon$ dapat dibuat sekecil apa pun, galat adalah $o(\|\mathbf h\|)$.

Ini membuktikan kondisi kecukupan, bukan kondisi perlu. Suatu fungsi dapat terdiferensialkan walau turunan parsialnya tidak kontinu di titik tersebut.

### Semua turunan arah pun belum cukup

Definisikan $\psi(0,0)=0$ dan di luar asal

```math
\psi(x,y)=\frac{x^3y}{x^4+y^2}.
```

Karena $2|x^2y|\le x^4+y^2$, berlaku $|\psi(x,y)|\le|x|/2$, sehingga kontinu di asal.

Pada arah tetap $(a,b)$, ambil $(x,y)=(ta,tb)$.

Jika $b\ne0$, maka

```math
\frac{\psi(ta,tb)}t=\frac{t a^3b}{t^2a^4+b^2}\to0.
```

Jika $b=0$, hasil bagi beda nol. Jadi semua turunan arah di asal ada dan nol.

Jika turunan total ada, kolom-kolomnya harus nol karena turunan parsial nol. Turunan total tersebut harus pemetaan nol.

Namun pada $y=x^2$, $\psi(x,x^2)=x/2$. Untuk $x\gt 0$,

```math
\frac{|\psi(x,x^2)|}{\sqrt{x^2+x^4}}
=\frac1{2\sqrt{1+x^2}}\to\frac12.
```

Galat tidak kecil dibandingkan norma perpindahan. Maka fungsi kontinu dengan semua turunan arah nol ini tidak terdiferensialkan total.

## 5. Gradien, turunan arah, bidang singgung dan fungsi radial

### Gradien

Pada fungsi skalar terdiferensialkan $f:\mathbb R^n\to\mathbb R$, gradien adalah vektor

```math
\nabla f(\mathbf a)=(\partial_1 f(\mathbf a),\ldots,\partial_n f(\mathbf a)).
```

Kata *gradien* berkaitan dengan Latin *gradus*, langkah atau tingkat. Ia mengukur perubahan linear per perpindahan di berbagai arah.

Definisi turunan total dapat ditulis

```math
f(\mathbf a+\mathbf h)=f(\mathbf a)+\nabla f(\mathbf a)\cdot\mathbf h+o(\|\mathbf h\|).
```

Turunan arah pada vektor satuan $\mathbf v$ adalah limit

```math
D_{\mathbf v}f(\mathbf a)=\lim_{t\to0}
\frac{f(\mathbf a+t\mathbf v)-f(\mathbf a)}t.
```

Jika fungsi terdiferensialkan total, limit ini bernilai $\nabla f\cdot\mathbf v$. Jika panjang vektor bukan satu, turunan sepanjang parameter tetap sama dengan hasil kali titik tersebut, tetapi bukan laju per satuan jarak.

Dari ketaksamaan Cauchy–Schwarz, besar turunan arah tidak melebihi $\|\nabla f\|$ untuk setiap vektor satuan. Bila gradien bukan nol, arah kenaikan tercepat adalah $\nabla f/\|\nabla f\|$; arah penurunan tercepat adalah kebalikannya.

### Bidang singgung dan permukaan level

Untuk grafik terdiferensialkan $z=f(x,y)$ pada $(a,b)$, pendekatan linear memberi bidang singgung

```math
z=f(a,b)+f_x(a,b)(x-a)+f_y(a,b)(y-b).
```

Contoh $f(x,y)=x^2+3y^2$ pada $(1,1)$. Nilai fungsi 4, gradien $(2,6)$. Bidang singgung $z=4+2(x-1)+6(y-1)$.

Jika $F(x,y,z)=c$ adalah permukaan level dan $\gamma(t)$ kurva terdiferensialkan yang berada di permukaan, aturan rantai memberi $\nabla F(\gamma(t))\cdot\gamma'(t)=0$.

Pada titik dengan gradien bukan nol, gradien merupakan normal dari semua arah tangen permukaan. Ketika level set reguler itu membentuk permukaan halus, bidang singgungnya

```math
\nabla F(\mathbf a)\cdot(\mathbf x-\mathbf a)=0.
```

Jika gradien nol, persamaan tersebut tidak menentukan bidang. Hipotesis reguler tidak boleh dihilangkan.

### Fungsi jarak radial

Pada $\mathbb R^n$, definisikan $r(\mathbf x)=\sqrt{x_1^2+\cdots+x_n^2}$. Untuk $r\gt 0$, aturan rantai memberi

```math
\partial_i r=\frac{x_i}{r},\qquad
\nabla r=\frac{\mathbf x}{r}.
```

Jadi gradien jarak radial adalah vektor satuan yang mengarah menjauhi asal.

Turunan parsial kedua pada arah koordinat:

```math
\partial_i^2r=\frac1r-\frac{x_i^2}{r^3}.
```

Definisikan operator Laplace atau Laplasian sebagai $\Delta f=\sum_i\partial_i^2 f$. Nama tersebut merujuk pada Pierre-Simon Laplace.

Jumlahkan rumus turunan kedua jarak:

```math
\Delta r=\frac nr-\frac{\sum_i x_i^2}{r^3}=\frac{n-1}{r}.
```

Pada ruang tiga dimensi, $\Delta r=2/r$ untuk $r\gt 0$. Di asal, norma tidak terdiferensialkan total: sepanjang sumbu pertama, $r(t\mathbf e_1)=|t|$, yang tidak memiliki turunan biasa di nol.

Lebih umum, untuk $f(\mathbf x)=q(r)$ dengan $q$ dua kali kontinu terdiferensialkan pada $r\gt 0$,

```math
\nabla f=q'(r)\frac{\mathbf x}{r},\qquad
\Delta f=q''(r)+\frac{n-1}{r}q'(r).
```

Rumus kedua diperoleh dengan aturan rantai pada $\partial_i^2 q(r)$ dan fakta $\sum_i(\partial_i r)^2=1$.

## 6. Aturan rantai, diferensial total dan turunan campuran

### Aturan rantai sebagai perkalian matriks

Misalkan $F:\mathbb R^n\to\mathbb R^m$ terdiferensialkan di $\mathbf a$ dan $G:\mathbb R^m\to\mathbb R^p$ terdiferensialkan di $F(\mathbf a)$, pada domain terbuka yang sesuai.

Bentuk pendekatan pertama:

```math
F(\mathbf a+\mathbf h)=F(\mathbf a)+A\mathbf h+\mathbf r(\mathbf h),
```

dengan $A=DF(\mathbf a)$ dan $\mathbf r=o(\|\mathbf h\|)$.

Tulis $\mathbf k=A\mathbf h+\mathbf r(\mathbf h)$. Karena $A$ terbatas sebagai pemetaan linear berdimensi berhingga, $\|\mathbf k\|=O(\|\mathbf h\|)$, artinya ada konstanta tetap yang membatasi rasionya untuk $\mathbf h$ kecil.

Pendekatan kedua:

```math
G(F(\mathbf a)+\mathbf k)=G(F(\mathbf a))+B\mathbf k+\mathbf s(\mathbf k),
```

dengan $B=DG(F(\mathbf a))$ dan $\mathbf s=o(\|\mathbf k\|)$.

Substitusi menghasilkan $G(F(\mathbf a+\mathbf h))=G(F(\mathbf a))+BA\mathbf h+B\mathbf r(\mathbf h)+\mathbf s(\mathbf k)$. Suku $B\mathbf r$ adalah $o(\|\mathbf h\|)$, dan begitu pula $\mathbf s(\mathbf k)$ karena $\|\mathbf k\|$ seorde atau lebih kecil dari $\|\mathbf h\|$. Jika $\mathbf k=0$, suku sisa nol.

Dari keunikan turunan linear,

```math
\boxed{D(G\circ F)(\mathbf a)=DG(F(\mathbf a))DF(\mathbf a).}
```

Urutan perkalian penting: matriks pertama berukuran $p\times m$, matriks kedua $m\times n$; hasil $p\times n$.

### Contoh komposisi

Misalkan $z=f(x,y)=x^2y$, $x=u+v$, dan $y=u-v$. Maka

```math
\frac{\partial z}{\partial u}=2xy+x^2,\qquad
\frac{\partial z}{\partial v}=2xy-x^2.
```

Ini juga diperoleh dari perkalian Jacobian

```math
(2xy,\ x^2)
\begin{pmatrix}1&1\\1&-1\end{pmatrix}.
```

Hasil aturan rantai tetap perlu dievaluasi pada $x=u+v,y=u-v$ jika kita ingin ekspresi murni dalam $u,v$.

### Relasi implisit: pembacaan bersyarat

Jika fungsi $y(x)$ terdiferensialkan dan memenuhi $F(x,y(x))=0$, aturan rantai memberi

```math
F_x+F_y\,y'=0.
```

Bila $F_y\ne0$, maka $y'=-F_x/F_y$.

Untuk lingkaran $F=x^2+y^2-1$, kita memperoleh $y'=-x/y$ saat $y\ne0$. Pada titik $y=0$, tidak boleh membagi dengan $F_y=0$; cabang lokal sebagai $x$ fungsi dari $y$ mungkin lebih sesuai.

Persamaan ini memberikan turunan **jika cabang terdiferensialkan ada**. Teorema fungsi implisit untuk menjamin cabang tersebut akan dibahas pada bagian selanjutnya.

### Diferensial total bukan perubahan hingga yang eksak

Untuk fungsi skalar terdiferensialkan, diferensial total adalah pemetaan linear

```math
df=f_x\,dx+f_y\,dy+\cdots.
```

Notasi $dx,dy$ dapat ditafsirkan sebagai komponen suatu perpindahan yang dimasukkan ke pemetaan linear $Df$.

Untuk $f(x,y)=xy$, perubahan hingga eksak adalah

```math
\Delta f=(x+\Delta x)(y+\Delta y)-xy
=y\Delta x+x\Delta y+\Delta x\Delta y.
```

Diferensial total hanya dua suku pertama. Galat berupa hasil kali perubahan; besarnya dibatasi $\|\Delta\mathbf x\|^2/2$, sehingga kecil relatif terhadap $\|\Delta\mathbf x\|$ ketika perpindahan menuju nol.

Sebagai contoh, volume kerucut pada $(r,h)=(3,4)$ berubah ketika $\Delta r=0.1$, $\Delta h=-0.2$. Aproksimasi linear adalah

```math
dV=8\pi\,\Delta r+3\pi\,\Delta h=0.2\pi.
```

Perubahan eksak tidak harus sama, sebab volume adalah polinomial nonlinear pada dua variabel.

### Turunan campuran dan urutan diferensiasi

Turunan kedua campuran diperoleh dengan menurunkan hasil parsial terhadap variabel lain. Untuk menghindari ambiguitas subskrip, tulis dengan tanda kurung:

```math
\partial_y(\partial_x f),\qquad
\partial_x(\partial_y f).
```

Jika $f$ memiliki turunan parsial hingga orde dua yang kontinu pada lingkungan titik, kedua turunan campuran ini sama. Inilah bentuk teorema Schwarz–Clairaut.

Gagasan bukti: untuk $(a,b)$ dan $h,k$ kecil bukan nol, bentuk beda persegi panjang

```math
Q(h,k)=\frac{
f(a+h,b+k)-f(a+h,b)-f(a,b+k)+f(a,b)
}{hk}.
```

Pertama terapkan teorema nilai rata-rata pada arah $x$ terhadap beda dua nilai $y$. Lalu terapkan pada arah $y$. Diperoleh $Q(h,k)=\partial_y(\partial_x f)(\xi,\eta)$ untuk titik interior persegi panjang tertentu.

Jika urutan penerapan teorema nilai rata-rata ditukar, diperoleh $Q(h,k)=\partial_x(\partial_y f)(\xi',\eta')$ untuk titik interior yang mungkin berbeda.

Ketika $h,k\to0$, semua titik perantara menuju $(a,b)$. Kontinuitas kedua turunan campuran membuat kedua limit sama, karena keduanya merupakan limit besaran yang sama $Q(h,k)$.

Pada fungsi banyak variabel, tahan semua koordinat selain dua yang dibahas. Kesimpulan yang sama berlaku.

### Mengapa kontinuitas turunan kedua penting

Definisikan

```math
f(x,y)=
\begin{cases}
\displaystyle\frac{xy(x^2-y^2)}{x^2+y^2},&(x,y)\ne(0,0),\\
0,&(x,y)=(0,0).
\end{cases}
```

Pada sumbu tegak, dengan definisi parsial, $f_x(0,y)=-y$; pada sumbu mendatar, $f_y(x,0)=x$.

Maka $\partial_y(\partial_x f)(0,0)=-1$, sedangkan $\partial_x(\partial_y f)(0,0)=1$. Kedua turunan campuran ada di titik tersebut namun tidak sama.

Kondisi kontinuitas orde kedua tidak terpenuhi. Kita tidak dapat menukar urutan diferensiasi tanpa hipotesis yang sesuai.

### Pemeriksaan persamaan gelombang satu dimensi

Misalkan $P$ dan $Q$ dua kali kontinu terdiferensialkan, $a$ konstanta real, dan

```math
w(x,t)=P(x+at)+Q(x-at).
```

Aturan rantai memberi

```math
w_{xx}=P''(x+at)+Q''(x-at),\qquad
w_{tt}=a^2[P''(x+at)+Q''(x-at)].
```

Jadi $w_{tt}=a^2w_{xx}$. Ini adalah verifikasi sebuah keluarga fungsi yang memenuhi persamaan gelombang linear satu dimensi; belum merupakan pembuktian bahwa setiap solusi mempunyai bentuk tersebut.

Dari sudut epistemologi, yakni kajian dasar pengetahuan yang sah, kalkulus banyak variabel menuntut perhatian pada urutan kuantor dan hipotesis. Turunan parsial melibatkan satu lintasan, sedangkan turunan total mengontrol semua perpindahan kecil. Kesimpulan geometris dan operasi matriks sah hanya ketika definisi yang lebih kuat terpenuhi atau telah dibuktikan.

## Latihan bertahap

Nyatakan domain dalam setiap soal yang melibatkan akar, logaritma, atau pembagian. Turunan arah per satuan panjang memakai vektor satuan.


1. Hitung norma Euclidean vektor $(2,-1,2)$.
2. Tentukan apakah titik $(1,1)$ berada di interior domain $\ln(5-x^2-y^2)$.
3. Tentukan domain $\sqrt{9-x^2-y^2}$ dan interiornya.
4. Ubah titik Kartesian $(1,\sqrt3,5)$ menjadi koordinat silindris.
5. Ubah koordinat silindris $(r,\theta,z)=(3,\pi/2,-2)$ menjadi Kartesian.
6. Ubah titik $(0,2,2)$ menjadi koordinat sferis dengan konvensi bab ini.
7. Ubah koordinat sferis $(2,\pi/2,\pi/3)$ menjadi Kartesian.
8. Jelaskan mengapa azimut tidak unik pada sumbu $z$.
9. Deskripsikan himpunan level $x^2+9y^2=9$.
10. Deskripsikan himpunan level $x^2+y^2+z^2=16$.
11. Hitung turunan parsial $f(x,y)=x^3y+2xy^2$.
12. Hitung $f_x(2,1),f_y(2,1)$ pada soal 11.
13. Hitung turunan parsial $f(x,y,z)=xyz+x^2z$.
14. Hitung turunan parsial $g(x,y)=e^{xy}$.
15. Hitung turunan parsial $g(x,y)=\ln(x^2+y^2)$ dan domain.
16. Hitung turunan parsial $x^y$ di $(2,3)$.
17. Hitung $V_r,V_h$ untuk kerucut pada $r=2,h=6$.
18. Buktikan limit $x^3/(x^2+y^2)\to0$ saat $(x,y)\to(0,0)$.
19. Tentukan apakah $\lim_{(x,y)\to(0,0)}(x^2-y^2)/(x^2+y^2)$ ada.
20. Untuk $g(x,y)=x^2y/(x^4+y^2)$, hitung limit sepanjang $y=2x$, $y=0$, dan $y=x^2$.
21. Definisikan $g(0,0)=0$ pada soal 20. Hitung dua turunan parsial pada asal.
22. Apakah fungsi soal 21 terdiferensialkan total di asal? Jelaskan.
23. Buktikan jika turunan total suatu fungsi ada di titik interior, fungsi kontinu di titik itu.
24. Untuk $f(x,y)=x^2+y^2$, tentukan pemetaan turunan total di $(1,2)$ dan sisa eksak.
25. Untuk $F(x,y)=(xy,y^2)$, hitung Jacobian di $(2,3)$.
26. Hitung Jacobian $F(x,y,z)=(x+y^2, yz)$.
27. Hitung Jacobian pemetaan silindris $(r,\theta,z)\mapsto(r\cos\theta,r\sin\theta,z)$.
28. Jelaskan mengapa Jacobian pemetaan silindris pada $r=0$ gagal memiliki rank penuh.
29. Hitung Jacobian pemetaan sferis $(\rho,\theta,\varphi)\mapsto(x,y,z)$.
30. Buktikan determinan Jacobian pada soal 29 bernilai $-\rho^2\sin\varphi$ menurut urutan kolom $(\rho,\theta,\varphi)$.
31. Untuk $\psi$ pada bagian 4, buktikan kontinuitasnya di asal melalui ketaksamaan $2|x^2 y|\le x^4+y^2$.
32. Hitung semua turunan arah $\psi$ di asal.
33. Buktikan bahwa $\psi$ tidak terdiferensialkan total di asal.
34. Hitung gradien $f(x,y)=x^2+2y^2$ di $(1,2)$.
35. Hitung turunan arah fungsi soal 34 di $(1,2)$ sepanjang vektor satuan $(3/5,4/5)$.
36. Tentukan arah kenaikan tercepat dan laju maksimal bagi fungsi soal 34.
37. Tentukan bidang singgung grafik $z=x^2+2y^2$ di $(1,2)$.
38. Tentukan vektor normal permukaan $x^2+y^2+z^2=9$ pada $(1,2,2)$.
39. Tentukan bidang singgung permukaan soal 38 di titik tersebut.
40. Untuk $r=\sqrt{x^2+y^2+z^2}$, hitung gradien dan Laplasian pada $(1,2,2)$.
41. Untuk $f=r^2$ dalam $\mathbb R^3$, hitung Laplasian langsung.
42. Untuk $f=1/r$ dalam $\mathbb R^3$ di luar asal, hitung Laplasian.
43. Hitung turunan parsial $z=x^2+y^2$ terhadap $u,v$ jika $x=2u+v,\ y=u-v$.
44. Untuk $F(x,y)=(x+y,x-y)$ dan $G(u,v)=uv$, hitung Jacobian komposisi dengan aturan rantai dan secara langsung.
45. Gunakan diferensiasi implisit untuk $x^2+4y^2=4$ pada cabang $y\gt 0$.
46. Mengapa rumus $dy/dx$ pada soal 45 tidak berlaku di $(2,0)$?
47. Hitung diferensial total $f=x^2y$ di $(1,3)$ untuk perpindahan $\mathbf h=(0.1,-0.2)$.
48. Hitung perubahan hingga eksak pada soal 47 dan selisih terhadap diferensial.
49. Untuk $f(x,y)=xy$ di $(2,1)$, hitung $df$ dan $\Delta f$ jika $\Delta x=0.2,\Delta y=0.1$.
50. Hitung perubahan eksak volume kerucut dari $r=3,h=4$ ke $r=3.1,h=3.8$.
51. Hitung kedua turunan campuran untuk $f=x^3y^2+e^{xy}$.
52. Untuk fungsi potongan pada bagian 6, turunkan secara langsung $f_x(0,y)$ dan $f_y(x,0)$.
53. Hitung dua turunan campuran pada asal untuk soal 52.
54. Jika $w(x,t)=\sin(x+2t)+e^{x-2t}$, verifikasi $w_{tt}=4w_{xx}$.
55. Jelaskan mengapa kesamaan turunan campuran untuk fungsi polinomial tidak langsung membuktikan kesamaan bagi setiap fungsi.
56. Untuk vektor bukan satuan $(2,0)$, hitung turunan parameter $f(a+t(2,0))$ saat $t=0$ bagi $f(x,y)=x^2+y^2$ dan $a=(1,2)$. Bandingkan dengan arah satuan.
57. Berikan contoh titik pada level set tempat gradien nol sehingga formula normal tidak menentukan bidang.
58. Jika $f(x,y)=x^2y$ dan $g(t)=(t,t^2)$, hitung turunan $(f\circ g)'(t)$ dengan aturan rantai dan secara langsung.

## Pembahasan latihan

1. $\sqrt{4+1+4}=3$.
2. $5-1-1=3\gt 0$, sehingga titik berada pada domain terbuka $x^2+y^2\lt 5$.
3. Domain $x^2+y^2\le9$; interior $x^2+y^2\lt 9$.
4. $r=2$, $\theta=\pi/3$, $z=5$.
5. $(x,y,z)=(0,3,-2)$.
6. $\rho=2\sqrt2,\ \theta=\pi/2,\ \varphi=\pi/4$.
7. $x=0,y=2\sin(\pi/3)=\sqrt3,z=2\cos(\pi/3)=1$.
8. Pada sumbu $z$, proyeksi titik pada bidang $xy$ adalah asal, sehingga perubahan azimut tidak mengubah titik.
9. Elips dengan semisumbu mendatar 3 dan tegak 1.
10. Permukaan bola berjari-jari 4 berpusat di asal.
11. $f_x=3x^2y+2y^2$, $f_y=x^3+4xy$.
12. $f_x(2,1)=12+2=14$, $f_y(2,1)=8+8=16$.
13. $f_x=yz+2xz$, $f_y=xz$, $f_z=xy+x^2$.
14. $g_x=ye^{xy}$, $g_y=xe^{xy}$.
15. $g_x=2x/(x^2+y^2)$, $g_y=2y/(x^2+y^2)$. Domain seluruh bidang kecuali asal.
16. $g_x=3\cdot2^2=12$ dan $g_y=2^3\ln2=8\ln2$.
17. $V_r=2\pi rh/3=8\pi$, $V_h=\pi r^2/3=4\pi/3$.
18. $|x^3/(x^2+y^2)|\le|x|\le\sqrt{x^2+y^2}\to0$.
19. Pada $y=0$, hasil $1$; pada $x=0$, hasil $-1$. Limit bersama tidak ada.
20. Pada $y=2x$, hasil $2x/(x^2+4)\to0$; pada $y=0$, hasil nol; pada $y=x^2$, hasil $1/2$.
21. Kedua turunan parsial nol, karena fungsi nol pada kedua sumbu.
22. Tidak, sebab fungsi tidak kontinu di asal menurut dua lintasan soal 20; diferensiabilitas total mengakibatkan kontinuitas.
23. Dari definisi, beda fungsi adalah $L\mathbf h+o(\|\mathbf h\|)$; kedua suku menuju nol sebab pemetaan linear berdimensi berhingga terbatas.
24. Turunan total $L(h,k)=2h+4k$. Karena $(1+h)^2+(2+k)^2=5+2h+4k+h^2+k^2$, sisa $h^2+k^2=o(\sqrt{h^2+k^2})$.
25. $JF(2,3)=\begin{pmatrix}3&2\\0&6\end{pmatrix}$.
26. $JF=\begin{pmatrix}1&2y&0\\0&z&y\end{pmatrix}$.
27. Matriks kolom $r,\theta,z$ adalah $\begin{pmatrix}\cos\theta&-r\sin\theta&0\\\sin\theta&r\cos\theta&0\\0&0&1\end{pmatrix}$.
28. Pada $r=0$, kolom kedua nol. Rank tidak melebihi dua.
29. Jacobian berurutan $(\rho,\theta,\varphi)$:

```math
\begin{pmatrix}
\sin\varphi\cos\theta&-\rho\sin\varphi\sin\theta&\rho\cos\varphi\cos\theta\\
\sin\varphi\sin\theta&\rho\sin\varphi\cos\theta&\rho\cos\varphi\sin\theta\\
\cos\varphi&0&-\rho\sin\varphi
\end{pmatrix}.
```

30. Kolom pertama adalah radial satuan $\mathbf e_\rho$. Kolom ketiga adalah $\rho\mathbf e_\varphi$, arah kenaikan inklinasi. Kolom kedua $\rho\sin\varphi\,\mathbf e_\theta$, arah azimut. Matriks basis $(\mathbf e_\rho,\mathbf e_\varphi,\mathbf e_\theta)$ berorientasi positif, seperti dapat diperiksa melalui hasil kali silang. Menukar dua kolom terakhir membalik tanda, sehingga determinan $-\rho^2\sin\varphi$.
31. Dari $(|x^2|-|y|)^2\ge0$, diperoleh $2|x^2y|\le x^4+y^2$. Maka $|\psi|\le|x|/2\to0$.
32. Untuk arah $(a,b)$, hasil bagi arah $ta,tb$ saat $b\ne0$ adalah $t a^3b/(t^2a^4+b^2)\to0$; bila $b=0$ hasil nol. Semua turunan arah nol.
33. Bila terdiferensialkan total, matriks turunan harus nol karena semua parsial nol. Pada $y=x^2$ nilai $\psi=x/2$, sehingga rasio galat terhadap norma perpindahan menuju $1/2$ untuk $x\gt 0$. Kontradiksi.
34. $\nabla f(1,2)=(2,8)$.
35. Hasil kali titik $(2,8)\cdot(3/5,4/5)=38/5$.
36. Gradien bernorma $\sqrt{4+64}=2\sqrt{17}$. Arah tercepat $(1/\sqrt{17},4/\sqrt{17})$ dan laju $2\sqrt{17}$.
37. Nilai fungsi $1+8=9$. Bidang singgung $z=9+2(x-1)+8(y-2)$.
38. Fungsi level $F=x^2+y^2+z^2$. Gradien di titik tersebut $(2,4,4)$.
39. $2(x-1)+4(y-2)+4(z-2)=0$.
40. $r=3$; gradien $(1/3,2/3,2/3)$ dan $\Delta r=2/3$.
41. $r^2=x^2+y^2+z^2$, setiap turunan kedua terhadap koordinat sendiri bernilai 2, sehingga Laplasian 6.
42. $q(r)=r^{-1}$, $q'=-r^{-2}$ dan $q''=2r^{-3}$. Formula radial pada dimensi tiga memberi $2r^{-3}+(2/r)(-r^{-2})=0$ di luar asal.
43. $z_u=4x+2y$ dan $z_v=2x-2y$, dengan $x=2u+v,y=u-v$.
44. $DG(u,v)=(v,u)$, $DF=\begin{pmatrix}1&1\\1&-1\end{pmatrix}$. Hasil $(u+v,v-u)=(2x,-2y)$. Langsung, $G(F(x,y))=(x+y)(x-y)=x^2-y^2$, memberi hasil sama.
45. Diferensiasi memberi $2x+8yy'=0$, sehingga $y'=-x/(4y)$ pada $y\gt 0$.
46. Di $(2,0)$, penyebut nol. Cabang grafik sebagai fungsi $x$ memiliki tangen vertikal; rumus yang membagi dengan $F_y=0$ tidak sah.
47. $f_x=2xy=6$, $f_y=x^2=1$. Diferensial $6(0.1)+1(-0.2)=0.4$.
48. Nilai baru $(1.1)^2(2.8)=3.388$, nilai awal 3, sehingga $\Delta f=0.388$. Selisih terhadap diferensial $-0.012$.
49. $df=1(0.2)+2(0.1)=0.4$. Perubahan eksak $(2.2)(1.1)-2=0.42$, selisih $0.02$ berasal dari $\Delta x\Delta y$.
50. Volume awal $12\pi$. Volume baru $\pi(3.1)^2(3.8)/3=18259\pi/1500$. Perubahan $\Delta V=259\pi/1500$, sementara diferensial $0.2\pi=300\pi/1500$. Selisih $-41\pi/1500$.
51. $f_x=3x^2y^2+ye^{xy}$. Turunan terhadap $y$ memberi $6x^2y+e^{xy}+xy e^{xy}$. Turunan terhadap $x$ dari $f_y=2x^3y+xe^{xy}$ memberi ekspresi yang sama.
52. Untuk $y\ne0$, definisi memberi $f_x(0,y)=\lim_{h\to0}y(h^2-y^2)/(h^2+y^2)=-y$. Nilai di nol juga nol. Analog pada sumbu mendatar memberi $f_y(x,0)=x$.
53. $\partial_y(\partial_x f)(0,0)=-1$ dan $\partial_x(\partial_y f)(0,0)=1$.
54. $w_{xx}=-\sin(x+2t)+e^{x-2t}$. $w_{tt}=-4\sin(x+2t)+4e^{x-2t}=4w_{xx}$.
55. Polinomial memiliki turunan parsial orde dua kontinu, sehingga memenuhi hipotesis teorema Schwarz–Clairaut. Fungsi tanpa kontinuitas turunan campuran dapat gagal, sebagaimana soal 52–53.
56. $Df(1,2)=(2,4)$. Turunan parameter sepanjang $(2,0)$ adalah $4$. Sepanjang arah satuan $(1,0)$, hasil $2$. Yang pertama adalah laju per unit parameter, bukan per unit jarak.
57. Level nol $F(x,y,z)=x^2+y^2+z^2=0$ hanya memuat asal, tempat $\nabla F=0$. Persamaan normal menjadi $0=0$ dan tidak menentukan bidang singgung.
58. Langsung $f(g(t))=t^4$, turunannya $4t^3$. Aturan rantai: gradien $f$ di $(t,t^2)$ adalah $(2t^3,t^2)$, dan $g'(t)=(1,2t)$; hasil kali titik $2t^3+2t^3=4t^3$.

## Evaluasi mandiri

Setiap soal bernilai empat poin. Gunakan definisi yang sesuai, dan bedakan perubahan eksak, pendekatan linear, turunan parsial dan turunan total.

1. Untuk titik $(\sqrt3,1,2\sqrt3)$, hitung koordinat silindris dan sferis menggunakan konvensi sudut bab ini.
2. Buktikan limit $\frac{x^2y^2}{x^2+y^2}\to0$ ketika $(x,y)\to(0,0)$. Mengapa pembuktian melalui batas seluruh lingkungan lebih kuat daripada memeriksa beberapa garis saja?
3. Buktikan bahwa fungsi $h(x,y)=x^2y/(x^4+y^2)$ di luar asal, $h(0,0)=0$, memiliki dua turunan parsial nol tetapi tidak terdiferensialkan total.
4. Nyatakan definisi turunan total dan buktikan keunikannya.
5. Buktikan bahwa turunan parsial yang tersedia di lingkungan terbuka dan kontinu di titik memberi diferensiabilitas total di titik tersebut.
6. Untuk $f(x,y,z)=xy+z^2$, hitung gradien di $(1,2,3)$, turunan arah sepanjang $(1,2,2)/3$, dan bidang singgung level yang melalui titik itu.
7. Turunkan rumus $\Delta r=(n-1)/r$ untuk $r=\|\mathbf x\|\gt 0$ di $\mathbb R^n$. Mengapa tidak dapat diperluas langsung ke asal?
8. Untuk $F(u,v)=(u^2,v)$ dan $G(x,y)=(xy,x+y)$, hitung Jacobian komposisi di $(u,v)=(2,3)$.
9. Untuk $f(x,y)=x^2+y^2$, hitung diferensial pada $(2,3)$ dengan perpindahan $(0.1,-0.2)$ dan bandingkan dengan perubahan eksak.
10. Buktikan kesamaan turunan campuran jika semua turunan parsial orde dua kontinu pada lingkungan titik, melalui beda persegi panjang.

## Pembahasan evaluasi

**1.** Koordinat silindris $r=\sqrt{3+1}=2$, $\theta=\pi/6$, $z=2\sqrt3$. Koordinat sferis $\rho=\sqrt{4+12}=4$, $\cos\varphi=z/\rho=\sqrt3/2$, sehingga $\varphi=\pi/6$. Hasil $(r,\theta,z)=(2,\pi/6,2\sqrt3)$ dan $(\rho,\theta,\varphi)=(4,\pi/6,\pi/6)$.

**2.** Untuk titik di luar asal, $0\le x^2y^2/(x^2+y^2)\le x^2\le x^2+y^2$. Ruas terakhir menuju nol ketika norma titik menuju nol, sehingga limit bersama nol. Karena batas berlaku pada seluruh lingkungan, ia mengontrol setiap lintasan, termasuk lintasan melengkung yang tidak tercakup oleh pengujian garis.

**3.** Pada kedua sumbu, nilai fungsi nol, sehingga kedua hasil bagi beda parsial di asal tepat nol. Tetapi pada parabola $y=x^2$, nilai fungsi adalah $1/2$ untuk $x\ne0$. Ini membuktikan diskontinuitas di asal. Diferensiabilitas total mengakibatkan kontinuitas, sehingga tidak mungkin ada turunan total.

**4.** Fungsi $F$ terdiferensialkan di $\mathbf a$ bila ada pemetaan linear $L$ dengan $F(\mathbf a+\mathbf h)-F(\mathbf a)-L\mathbf h=o(\|\mathbf h\|)$. Jika $L_1,L_2$ sama-sama memenuhi kondisi, selisihnya memberi $(L_1-L_2)\mathbf h=o(\|\mathbf h\|)$. Ambil $\mathbf h=t\mathbf v$ dengan $t\gt 0$ dan $\mathbf v$ tetap. Bagi dengan $t$ dan ambil limit. Diperoleh $(L_1-L_2)\mathbf v=0$ untuk setiap $\mathbf v$, maka pemetaan sama.

**5.** Untuk fungsi skalar, pecah perpindahan $\mathbf h$ menjadi perubahan koordinat satu demi satu. Teorema nilai rata-rata pada tiap ruas memberi

```math
f(\mathbf a+\mathbf h)-f(\mathbf a)
=\sum_{j=1}^n \partial_jf(\boldsymbol\xi_j)h_j,
```

dengan setiap $\boldsymbol\xi_j$ menuju $\mathbf a$ saat $\mathbf h\to0$. Kontinuitas parsial membuat selisih $\partial_jf(\boldsymbol\xi_j)-\partial_jf(\mathbf a)$ kurang dari $\varepsilon$ untuk seluruh $j$ jika perpindahan cukup kecil.

Galat terhadap bentuk linear $\sum_j\partial_jf(\mathbf a)h_j$ tidak melebihi $\varepsilon\sum|h_j|\le\varepsilon\sqrt n\|\mathbf h\|$. Ini memberi $o(\|\mathbf h\|)$ karena $\varepsilon$ arbitrer. Fungsi vektor ditangani komponen demi komponen.

**6.** Gradien $(y,x,2z)$, sehingga di $(1,2,3)$ hasil $(2,1,6)$. Vektor arah $\mathbf v=(1,2,2)/3$ memiliki norma satu. Maka turunan arah $(2+2+12)/3=16/3$. Nilai level $2+9=11$. Gradien tidak nol, sehingga bidang singgung

```math
2(x-1)+(y-2)+6(z-3)=0.
```

**7.** Untuk $r\gt 0$, $\partial_i r=x_i/r$. Diferensiasi terhadap koordinat yang sama memberi $\partial_i^2 r=1/r-x_i^2/r^3$. Jumlahkan:

```math
\Delta r=\frac nr-\frac{\sum_i x_i^2}{r^3}
=\frac{n-1}{r}.
```

Di asal, penyebut nol dan fungsi norma tidak terdiferensialkan total karena sepanjang satu sumbu menjadi $|t|$. Jadi rumus tidak berlaku langsung di sana.

**8.** $F(2,3)=(4,3)$. Jacobian $DF(2,3)=\begin{pmatrix}4&0\\0&1\end{pmatrix}$ dan $DG(4,3)=\begin{pmatrix}3&4\\1&1\end{pmatrix}$. Aturan rantai:

```math
D(G\circ F)(2,3)=
\begin{pmatrix}3&4\\1&1\end{pmatrix}
\begin{pmatrix}4&0\\0&1\end{pmatrix}
=\begin{pmatrix}12&4\\4&1\end{pmatrix}.
```

**9.** Gradien pada $(2,3)$ ialah $(4,6)$, sehingga $df=4(0.1)+6(-0.2)=-0.8$. Perubahan eksak $(2.1)^2+(2.8)^2-(2^2+3^2)=4.41+7.84-13=-0.75$. Selisih $\Delta f-df=0.05$, yaitu $(0.1)^2+(-0.2)^2$.

**10.** Misalkan $h,k$ bukan nol cukup kecil. Definisikan

```math
Q(h,k)=\frac{f(a+h,b+k)-f(a+h,b)-f(a,b+k)+f(a,b)}{hk}.
```

Terapkan teorema nilai rata-rata terlebih dahulu terhadap $x$, kemudian terhadap $y$; ini memberi $Q(h,k)=\partial_y(\partial_x f)(\xi,\eta)$. Tukarkan urutan penerapan dan dapatkan $Q(h,k)=\partial_x(\partial_y f)(\xi',\eta')$. Keempat koordinat perantara berada pada interval antara koordinat awal dan akhir; semua menuju titik asal $(a,b)$ ketika $h,k\to0$. Kontinuitas masing-masing turunan campuran berarti kedua nilai menuju turunan campuran di $(a,b)$. Karena ruas kiri sama, kedua turunan campuran tersebut sama.

### Kriteria penguasaan

Target minimal $32/40$. Ulangi soal 2–5 bila limit bersama dan turunan total masih tertukar dengan pemeriksaan per koordinat. Ulangi soal 6–10 jika ukuran Jacobian, urutan aturan rantai, gradien, atau syarat turunan campuran belum jelas.

## Referensi dan audit cakupan

R6 Mark Zegarelli, *Calculus II For Dummies* (2008), Bab 14 hlm. 307–323 untuk vektor, koordinat, grafik fungsi banyak variabel dan turunan parsial. R3 Silvanus P. Thompson dan Martin Gardner, *Calculus Made Easy* (1998), Bab XVI hlm. 184–190 untuk turunan parsial, diferensial total, aturan rantai, sensitivitas volume, fungsi radial dan persamaan gelombang. R5b Philip Korman, *Lectures on Linear Algebra and its Applications*, revisi 20 Agustus 2023, §§7.1–7.3 hlm. 254–276 untuk turunan sebagai pemetaan linear, Jacobian, koordinat dan kurva; sumber resmi https://homepages.uc.edu/~kormanp/Text1.pdf.

Pembuktian formal limit bersama, turunan total Fréchet, kondisi kecukupan parsial kontinu, dan contoh penyangkal melengkapi pengantar intuitif pada sumber. Semua latihan disusun baru. Teorema fungsi invers dan implisit beserta hipotesis lengkapnya, Hessian, optimisasi, dan integral banyak variabel dibahas pada bagian-bagian berikutnya.
