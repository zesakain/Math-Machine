# Bab 18.1 A — Permukaan reguler, metrik, dan luas

**Unit:** CII18.01–05. **Prasyarat:** kurva parametrik, produk titik dan silang, panjang busur, Jacobian, teorema fungsi invers, integral ganda dan perubahan variabel.

Di geometri datar, dua koordinat menentukan titik, ukuran jarak, dan sudut. Di permukaan melengkung, dua parameter juga dapat menentukan titik. Tetapi satu langkah parameter tidak selalu memiliki panjang yang sama dengan satu langkah di ruang.

Kita akan mengembangkan aturan pengukuran tersebut dari turunan permukaan. Hasilnya berupa matriks simetris $2\times2$ yang menyimpan panjang dan sudut setempat serta faktor perubahan luas.

## Permukaan parametrik dan peta koordinat reguler (CII18.01)

### Parameter bukan selalu koordinat ruang

Sebuah peta permukaan adalah fungsi

```math
\sigma:D\subset\mathbb R^2\to\mathbb R^3,\qquad
\sigma(u,v)=(x(u,v),y(u,v),z(u,v)).
```

Untuk pembahasan kelancaran lokal, $D$ terbuka dan $\sigma$ kelas $C^1$. Ketika menghitung integral atas daerah parameter tertutup, kita anggap peta meluas dengan kelancaran yang diperlukan ke lingkungan, atau potongan batas diperlakukan secara terpisah.

Satu parameter menggerakkan titik di sepanjang kurva. Dua parameter memungkinkan keluarga kurva yang biasanya menyapu sebuah permukaan. Namun tidak setiap fungsi dua parameter melukiskan permukaan reguler.

Contoh yang paling mudah adalah bidang:

```math
\sigma(u,v)=p+ua+vb,
```

dengan $a,b\in\mathbb R^3$ bebas linear. Perubahan $u$ menggerakkan titik sejajar $a$; perubahan $v$ sejajar $b$.

Grafik $z=f(x,y)$ memiliki parameterisasi alami $\sigma(u,v)=(u,v,f(u,v))$. Grafik kelas $C^1$ adalah reguler karena dua komponen koordinat pertamanya memberi matriks identitas.

Sebaliknya $\sigma(u,v)=(u+v,2u+2v,0)$ hanya menghasilkan garis. Dua parameter ada, tetapi tidak memberi dua arah gerakan independen.

### Definisi regularitas dan chart

Peta $\sigma$ disebut reguler di $(u,v)$ bila turunan totalnya ber-rank dua:

```math
D\sigma=[\sigma_u\ \sigma_v],\qquad
\operatorname{rank} D\sigma=2.
```

Di $\mathbb R^3$, syarat ini setara dengan $\sigma_u\times\sigma_v\ne0$.

Kata *reguler* berasal dari Latin *regula*, aturan. Dalam konteks geometri, reguler berarti parameter memberikan dua arah independen yang layak dipakai sebagai koordinat lokal.

Istilah *chart* berarti peta koordinat lokal; secara tepat, agar sebuah potongan permukaan menjadi sebuah **chart**, parameterisasi reguler harus memberi korespondensi satu-ke-satu dengan invers kontinu pada citra lokalnya.

Mengapa rank dua menyediakan koordinat lokal? Karena suatu minor $2\times2$ Jacobian tak nol. Pilih dua komponen ruang yang sesuai, misalnya $x,y$. Teorema invers menjamin $(u,v)\mapsto(x,y)$ dapat dibalik pada lingkungan kecil. Komponen $z$ kemudian menjadi fungsi $z=h(x,y)$. Kita jadi memiliki grafik lokal dan invers kontinu.

Ini membuktikan sifat lokal dari satu lembar parameter reguler. Peta global yang reguler masih mungkin meliputi lokasi yang sama berkali-kali atau memotong dirinya sendiri; pada persilangan seperti itu, beberapa lembar grafik lokal boleh memiliki tangensi berbeda.

### Contoh bola, silinder, torus, dan rotasi

Bola berjari-jari $a\gt 0$:

```math
\sigma(\theta,\phi)=a(\sin\phi\cos\theta,\sin\phi\sin\theta,\cos\phi)
```

dengan $0\leq\phi\leq\pi$ dan $0\leq\theta\leq2\pi$. Parameter $\phi$ adalah sudut kutub dari sumbu $z$ positif, $\theta$ azimut.

Pada $0\lt \phi\lt \pi$, rank dua. Di $\phi=0$ atau $\pi$, turunan terhadap $\theta$ nol karena semua azimut tiba di kutub yang sama.

Ini **singularitas koordinat**, bukan singularitas geometris bola. Di sekitar kutub, kita dapat memakai grafik $z=\pm\sqrt{a^2-x^2-y^2}$ yang halus untuk $x^2+y^2\lt a^2$.

Pada $\theta=0$ dan $2\pi$, titik-titik berkorespondensi. Ini *seam* (jahitan koordinat): sebuah batas artifisial ketika permukaan melingkar dibuka menjadi daerah parameter datar. Untuk chart terbuka di jahitan, gunakan azimut dalam interval kecil yang melintasi nol, misalnya $-\delta\lt \theta\lt \delta$.

Silinder berjari-jari $a$:

```math
\sigma(u,v)=(a\cos v,a\sin v,u).
```

Rank dua di semua parameter. Tetapi vektor parameter $v$ periodik, dan chart satu-ke-satu harus memilih interval sudut panjang kurang dari atau sama dengan satu putaran (dengan perhatian khusus pada ujung).

Permukaan rotasi dari profil $(r(u),z(u))$:

```math
\sigma(u,v)=(r(u)\cos v,r(u)\sin v,z(u)).
```

Untuk $r(u)\gt 0$, regularitas setara dengan $(r'(u),z'(u))\ne(0,0)$. Sumbu $r=0$ memerlukan chart lain atau analisis singularitas geometri.

Torus cincin dengan $b\gt a\gt 0$ terbentuk dari rotasi lingkaran profil $r=b+a\cos u,\ z=a\sin u$:

```math
\sigma(u,v)=((b+a\cos u)\cos v,(b+a\cos u)\sin v,a\sin u).
```

Karena $b+a\cos u\geq b-a\gt 0$ dan kecepatan profil selalu $a\gt 0$, peta ini reguler. Kedua parameter periodik; persegi $[0,2\pi]^2$ menutupi seluruh torus, dengan sisi-sisi berpasangan.

### Perbedaan titik singular asli dan chart buruk

Kerucut $z=\sqrt{x^2+y^2}$ mempunyai parameterisasi $\sigma(u,v)=(u\cos v,u\sin v,u)$ untuk $u\geq0$. Di $u=0$, semua $v$ menunjuk puncak dan rank berkurang. Berbeda dari kutub bola, puncak kerucut tidak memiliki satu bidang singgung reguler: kurva pembangkit menuju puncak datang dari berbagai arah dan tidak bisa semuanya termuat dalam satu bidang.

Contoh sebaliknya adalah $\sigma(u,v)=(u^3,v,0)$, rank turun di $u=0$, tetapi citra tetap bidang yang halus. Rank menguji parameterisasi tertentu; untuk menilai keseluruhan permukaan, kita perlu melihat apakah ada chart reguler lain.

## Kurva koordinat, bidang singgung dan normal (CII18.02)

### Dua arah dasar

Pada suatu parameter $p=(u_0,v_0)$, dua kurva koordinat adalah

```math
u\longmapsto\sigma(u,v_0),\qquad
v\longmapsto\sigma(u_0,v).
```

Vektor kecepatannya di $p$ masing-masing $\sigma_u(p)$ dan $\sigma_v(p)$. Jika reguler, keduanya bebas linear.

Sembarang kurva dalam daerah parameter $\alpha(t)=(u(t),v(t))$ menghasilkan kurva sebenarnya $\gamma(t)=\sigma(\alpha(t))$ pada permukaan. Aturan rantai memberi

```math
\gamma'(t)=\sigma_u u'(t)+\sigma_v v'(t).
```

Jadi semua vektor kecepatan kurva permukaan berada dalam rentang dua vektor koordinat. Sebaliknya setiap kombinasi $a\sigma_u+b\sigma_v$ diperoleh dari lintasan parameter garis $(u_0+at,v_0+bt)$ untuk $t$ kecil. Maka ruang singgung tepat

```math
T_{\sigma(p)}S=\operatorname{span}\{\sigma_u(p),\sigma_v(p)\}.
```

Bidang singgung adalah translasi ruang vektor itu melalui titik $P=\sigma(p)$.

### Normal dan orientasi

Produk silang $n=\sigma_u\times\sigma_v$ tegak lurus kedua vektor singgung. Jika reguler, $n\ne0$ dan kita boleh menormalisasi:

```math
\widehat n=\frac{\sigma_u\times\sigma_v}{\|\sigma_u\times\sigma_v\|}.
```

Persamaan bidang singgung adalah $n\cdot(X-P)=0$, dengan $X=(x,y,z)$. Urutan parameter menentukan tanda normal; tukar $u,v$, normal berubah tanda, tetapi bidang singgung tetap sama.

Kata *orientasi* berasal dari gagasan menentukan arah. Dalam pemakaian lokal ini, kita memilih satu dari dua arah normal unit. Tidak setiap permukaan memiliki pilihan normal kontinu global (contohnya pita Möbius); perhitungan metrik dan luas tetap dapat dilakukan secara lokal tanpa orientasi global.

### Contoh: permukaan bukan grafik langsung

Ambil $\sigma(u,v)=(u+v,u^2+v,uv)$ di $(u,v)=(1,2)$. Titik permukaannya $P=(3,3,2)$.

```math
\sigma_u=(1,2u,v),\qquad \sigma_v=(1,1,u).
```

Di parameter tersebut, $\sigma_u=(1,2,2)$ dan $\sigma_v=(1,1,1)$, sehingga $n=(0,1,-1)$. Bidang singgung $y-z=1$. Minor koordinat $x,y$ bernilai $-1$; jadi permukaan mempunyai representasi lokal $z=h(x,y)$.

Untuk grafik $z=f(x,y)$, vektor singgung dasar $(1,0,f_x)$ dan $(0,1,f_y)$. Normal yang menunjuk ke atas adalah

```math
\widehat n=\frac{(-f_x,-f_y,1)}{\sqrt{1+f_x^2+f_y^2}}.
```

### Bola dan normal radial

Jika $\sigma$ menyapu bola berjari-jari $a$, $\sigma\cdot\sigma=a^2$. Turunkan terhadap kedua parameter:

```math
\sigma\cdot\sigma_u=0,\qquad
\sigma\cdot\sigma_v=0.
```

Jadi vektor radius adalah normal. Di titik reguler, arah normal unit keluar adalah $\sigma/a$. Pada titik kutub ini tetap arah normal geometri, meskipun peta bola polar harus diganti dengan chart lain.

Bila $\gamma$ adalah kurva pada bola, turunan $\gamma'(t)$ tegak lurus radius $\gamma(t)$, bukan selalu tegak lurus sumbu $z$. Kurva lintang tetap adalah lingkaran horizontal; meridian adalah bagian lingkaran besar pada bidang vertikal yang melalui sumbu bola.

## Bentuk fundamental pertama: matriks metrik (CII18.03)

### Mengukur perpindahan kecil

Di domain parameter, perpindahan infinitesimal ditulis $(du,dv)$. Peta linear $D\sigma$ membawanya menjadi vektor singgung $\sigma_u\,du+\sigma_v\,dv$.

Panjang kuadrat vektor tersebut adalah

```math
ds^2=\|\sigma_u\,du+\sigma_v\,dv\|^2.
```

Bukalah hasil kali titik:

```math
ds^2=E\,du^2+2F\,du\,dv+G\,dv^2,\qquad
E=\sigma_u\cdot\sigma_u,\ F=\sigma_u\cdot\sigma_v,\ G=\sigma_v\cdot\sigma_v.
```

Inilah **bentuk fundamental pertama**, yaitu bentuk kuadratik yang mengukur panjang vektor singgung dalam koordinat parameter.

*Fundamental* berasal dari Latin *fundamentum*, landasan. Istilah *metrik* berasal dari Yunani *metron*, ukuran. Dalam unit ini kata metrik mengacu pada produk dalam pada ruang singgung, bukan jarak langsung antara dua titik yang berjauhan. Untuk jarak sepanjang permukaan, kita perlu mencari infimum panjang lintasan yang menghubungkan titik-titik tersebut.

Tuliskan matriks metrik

```math
M=\begin{pmatrix}E&F\\F&G\end{pmatrix}=(D\sigma)^TD\sigma.
```

Ini matriks Gram dari dua vektor dasar. Jika $w=(a,b)^T$, bentuk kuadratik $w^TMw=\|a\sigma_u+b\sigma_v\|^2$.

Karena rank dua, $w\ne0$ menyebabkan kombinasi nonnol dan norma kuadrat positif. Jadi $M$ SPD. Khususnya

```math
E\gt 0,\quad G\gt 0,\quad EG-F^2=\|\sigma_u\times\sigma_v\|^2\gt 0.
```

Identitas terakhir adalah identitas Lagrange: $\|p\times q\|^2=\|p\|^2\|q\|^2-(p\cdot q)^2$. Ia dapat dibuktikan langsung dari rumus komponen produk silang, atau dengan menyusun $q$ sebagai komponen sejajar dan tegak lurus terhadap $p$.

### Grafik dan suku silang

Untuk grafik $z=f(x,y)$,

```math
E=1+f_x^2,\qquad F=f_xf_y,\qquad G=1+f_y^2.
```

Maka

```math
ds^2=(1+f_x^2)dx^2+2f_xf_y\,dx\,dy+(1+f_y^2)dy^2.
```

Perhatikan faktor dua. Sumber R5b hlm. 282 menuliskan suku silang grafik tanpa dua; ini kesalahan ketik. Perkalian matriks Gram menjelaskan faktor yang benar: terdapat dua entri $F$ yang berkontribusi.

Untuk paraboloid miring $\sigma(u,v)=(u-v,u+v,u^2+v^2)$, $E=2+4u^2$, $F=4uv$, $G=2+4v^2$. Suku silang yang benar $8uv\,du\,dv$, bukan $4uv\,du\,dv$ seperti pada jawaban sumber. Kesalahan serupa muncul pada grafik paraboloid yang ditranslasikan.

### Beberapa metrik penting

**Bola** berjari-jari $a$, dengan urutan parameter $(\theta,\phi)$:

```math
\begin{aligned}
\sigma_\theta&=a(-\sin\phi\sin\theta,\sin\phi\cos\theta,0),\\
\sigma_\phi&=a(\cos\phi\cos\theta,\cos\phi\sin\theta,-\sin\phi).
\end{aligned}
```

Maka $E=a^2\sin^2\phi$, $F=0$, $G=a^2$. Di dalam chart

```math
ds^2=a^2\sin^2\phi\,d\theta^2+a^2\,d\phi^2.
```

Dalam perhitungan $G$, gunakan $\cos^2\theta+\sin^2\theta=1$, bukan dua kali $\sin^2\theta$ seperti salah ketik di R5b hlm. 277. Determinan metrik nol di kutub merupakan tanda chart polar gagal, bukan berarti metrik bola geometri gagal.

**Permukaan rotasi:** untuk profil $\sigma(u,v)=(r(u)\cos v,r(u)\sin v,z(u))$,

```math
E=r'^2+z'^2,\qquad F=0,\qquad G=r^2.
```

Untuk torus cincin diperoleh $E=a^2,F=0,G=(b+a\cos u)^2$. Untuk kerucut $r=u,z=u$ diperoleh $E=2,F=0,G=u^2$. Untuk silinder dengan $u$ tinggi, $E=1,F=0,G=a^2$.

**Helikoid:** $\sigma(u,v)=(u\cos v,u\sin v,cv)$ dengan $c\ne0$. Turunan menghasilkan $E=1,F=0,G=u^2+c^2$. Meskipun $u=0$, determinan metrik $c^2\gt 0$, berbeda dari kerucut.

### Perubahan koordinat pada permukaan

Misalkan parameter lama $p=(u,v)$ dinyatakan melalui parameter baru $q=(s,t)$ oleh difeomorfisme lokal $p=\psi(q)$ dengan Jacobian $J=D\psi$. Peta baru $\widetilde\sigma=\sigma\circ\psi$. Aturan rantai $D\widetilde\sigma=D\sigma J$ menghasilkan

```math
\widetilde M(q)=J(q)^TM(\psi(q))J(q).
```

Ini transformasi kongruensi, bukan transformasi similarity $J^{-1}MJ$. Karena yang diukur vektor singgung sama, nilai bentuk kuadratik tidak berubah ketika koordinat vektor diubah sesuai aturan.

Contoh bidang dengan parameter $(x,y)=(u+v,v)$: $J=\begin{pmatrix}1&1\\0&1\end{pmatrix}$, sehingga $M=J^TJ=\begin{pmatrix}1&1\\1&2\end{pmatrix}$. Komponen silang bukan bukti bidang melengkung: koordinatnya saja miring.

## Panjang, sudut, dan konformitas (CII18.04)

### Panjang kurva pada permukaan

Untuk lintasan parameter $\alpha(t)=(u(t),v(t))$ dari $t_0$ sampai $t_1$, panjang kurva ruang adalah

```math
L=\int_{t_0}^{t_1}\sqrt{E(u,v)u'^2+2F(u,v)u'v'+G(u,v)v'^2}\,dt.
```

Nilai $E,F,G$ pada integran dievaluasi di sepanjang lintasan. Ini mengikuti langsung aturan rantai dan rumus panjang kurva satu parameter yang telah dibuktikan sebelumnya. Bila perubahan parameter monoton reguler, panjang tetap sama; bila lintasan menelusuri ulang jalur, panjang menghitung perjalanan berulang.

**Contoh: lingkaran lintang.** Pada bola berjari-jari $a$, ambil $\phi=\phi_0$ dan $\theta=t$. Kecepatan adalah $a\sin\phi_0$, sehingga panjang satu putaran $2\pi a\sin\phi_0$. Untuk meridian dari kutub ke ekuator, $\theta$ tetap dan $\phi$ dari nol sampai $\pi/2$, panjang $a\pi/2$.

**Contoh: lintasan spiral pada kerucut.** Gunakan $u=e^t$, $v=t$, $0\leq t\leq1$. Metrik $2du^2+u^2dv^2$ memberi

```math
L=\int_0^1\sqrt{2e^{2t}+e^{2t}}\,dt=\sqrt3(e-1).
```

Kerucut regular di sepanjang lintasan karena $u\gt 0$.

### Sudut antara lintasan

Jika dua kurva berpotongan pada titik chart dengan kecepatan parameter $w_1=(a,b)^T,w_2=(c,d)^T$ nonnol, vektor ruangnya $D\sigma w_1,D\sigma w_2$. Sudut antara **vektor singgung berarah** memenuhi

```math
\cos\vartheta=
\frac{w_1^TMw_2}{\sqrt{w_1^TMw_1}\sqrt{w_2^TMw_2}}
=\frac{Eac+F(ad+bc)+Gbd}{\sqrt{Ea^2+2Fab+Gb^2}\sqrt{Ec^2+2Fcd+Gd^2}}.
```

Jika yang dimaksud sudut tak berarah antara garis singgung, pilih sudut terkecil $[0,\pi/2]$ dengan nilai absolut kosinus. Perbedaan ini penting ketika membalik orientasi sebuah kurva.

Kurva koordinat mempunyai arah $(1,0)$ dan $(0,1)$; kosinus sudutnya $F/\sqrt{EG}$. Jadi koordinat ortogonal tepat ketika $F=0$.

**Contoh:** grafik $z=x^2+y^2$ di $(1,2)$ memiliki $E=5,F=8,G=17$. Kosinus sudut koordinat $8/\sqrt{85}$, bukan nol. Jadi sumbu di bidang parameter tegak lurus, tetapi citranya pada grafik belum tentu demikian.

### Konformal: mempertahankan sudut

Kata *konformal* berasal dari Latin *conformare*, membentuk sepadan. Peta permukaan yang terdiferensiasi dan ber-rank penuh lokal disebut konformal bila mempertahankan sudut antara semua arah singgung.

Misalkan dua metrik $M_1,M_2$ dinyatakan dalam parameter yang sama. Jika ada $\lambda(u,v)\gt 0$ sehingga

```math
M_2=\lambda M_1,
```

maka faktor $\lambda$ pada pembilang dan akar-akar penyebut rumus kosinus saling habis. Jadi peta konformal. Panjang vektor justru dikalikan $\sqrt\lambda$; luas lokal dikalikan $\lambda$. Konformal bukan selalu isometri atau pelestari luas.

Bahkan untuk dua metrik positif definit pada bidang, pelestarian semua sudut berarti keduanya proporsional. Buktinya pilih basis ortonormal untuk $M_1$ (Gram-Schmidt). Karena arah basis saling tegak lurus, $M_2$ diagonal dalam basis tersebut, misal diagonal $(p,q)$ dengan $p,q\gt 0$. Arah $e_1+e_2$ dan $e_1-e_2$ juga tegak lurus menurut $M_1$; menurut $M_2$ produk dalamnya $p-q$, harus nol. Maka $p=q$ dan kedua bentuk proporsional.

### Mercator dan hiperbolik

Peta Mercator invers dari bidang strip ke bola berjari-jari $a$ dapat ditulis

```math
\sigma(u,v)=a(\operatorname{sech}u\cos v,\operatorname{sech}u\sin v,\tanh u).
```

Di sini $u$ berkaitan dengan lintang, $v$ adalah bujur. Untuk pengantar fungsi hiperbolik, ingat $\cosh u=(e^u+e^{-u})/2$, $\sinh u=(e^u-e^{-u})/2$, $\tanh u=\sinh u/\cosh u$, dan $\operatorname{sech}u=1/\cosh u$.

Dari $\cosh^2u-\sinh^2u=1$, kita bagi dengan $\cosh^2u$ untuk memperoleh $\tanh^2u+\operatorname{sech}^2u=1$. Jadi $\|\sigma\|=a$.

Turunan yang dipakai:

```math
(\tanh u)'=\operatorname{sech}^2u,\qquad
(\operatorname{sech}u)'=-\operatorname{sech}u\tanh u.
```

Turunan permukaan:

```math
\begin{aligned}
\sigma_u&=a(-\operatorname{sech}u\tanh u\cos v,-\operatorname{sech}u\tanh u\sin v,\operatorname{sech}^2u),\\
\sigma_v&=a(-\operatorname{sech}u\sin v,\operatorname{sech}u\cos v,0).
\end{aligned}
```

Kedua vektor ortogonal. Dari identitas hiperbolik,

```math
E=G=a^2\operatorname{sech}^2u,\qquad F=0,
\qquad ds^2=a^2\operatorname{sech}^2u(du^2+dv^2).
```

Metrik proporsional terhadap metrik datar, jadi peta konformal pada setiap chart lokal. Untuk lintang $\ell$, $\sin\ell=\tanh u$, sehingga $u=\operatorname{artanh}(\sin\ell)$. Ketika $\ell$ mendekati $\pm\pi/2$, $u$ menuju $\pm\infty$, bukan titik bidang terbatas. Kedua kutub tidak dicapai oleh peta untuk $u$ hingga. Bujur tetap memiliki seam periodik.

Pada peta ini, garis $v=\text{konstan}$ memetakan meridian, garis $u=\text{konstan}$ memetakan paralel. Garis lurus dalam domain parameter dengan sudut tetap terhadap arah meridian menghasilkan lintasan dengan sudut lintasan tetap terhadap meridian di bola, disebut loksodrom (*rhumb line*). Konformitas menjelaskan pelestarian sudut lokal; tidak menjamin bahwa lintasan tersebut adalah lintasan terpendek di bola.

**Peringatan:** peta datar Mercator dari bola ke strip adalah invers lokal dari peta yang sedang ditulis, sehingga faktor panjang untuk arah bola-ke-peta adalah $1/(a\operatorname{sech}u)$ dalam satuan parameter; faktor ini membesar dekat kutub. Inilah alasan distorsi area yang besar walaupun sudut terpelihara.

## Elemen luas dan integrasi atas permukaan (CII18.05)

### Luas infinitesimal berasal dari Jacobian dua dimensi

Sebuah persegi panjang parameter kecil memiliki sisi $\Delta u,\Delta v$. Linearitas pertama peta permukaan menghasilkan jajargenjang dengan sisi $\sigma_u\Delta u,\sigma_v\Delta v$. Luasnya

```math
\|\sigma_u\times\sigma_v\||\Delta u\,\Delta v|.
```

Secara lebih teliti, diferensiabilitas memberi $\sigma(p+h)=\sigma(p)+D\sigma(p)h+o(\|h\|)$. Pada chart $C^1$ dan potongan parameter kompak, karena turunan kontinu seragam, galat pendekatan linear dapat dikontrol seragam saat diameter sel menuju nol. Faktor luas untuk peta linear dari bidang dua dimensi ke ruang tiga dimensi adalah norma produk silang dari dua kolom Jacobian, yaitu akar determinan matriks Gram.

Ini memotivasi **densitas luas permukaan**:

```math
dS=\|\sigma_u\times\sigma_v\|\,du\,dv
=\sqrt{EG-F^2}\,du\,dv.
```

Untuk chart injektif pada interior daerah Jordan-terukur $D$ dengan sifat regularitas yang sesuai, luasnya

```math
A(S)=\iint_D\sqrt{\det M(u,v)}\,du\,dv.
```

Batas yang hanya terdiri dari kurva halus sepotong-sepotong tidak mengubah integral dua dimensi, sehingga duplikasi pada seam chart periodik biasanya tidak menambah luas.

### Mengapa ini ukuran yang konsisten, bukan sekadar gambar

Pertama, pada grafik $z=f(x,y)$, densitas yang baru ditemukan menjadi

```math
\sqrt{EG-F^2}=\sqrt{1+f_x^2+f_y^2}.
```

Jadi luas grafik di atas daerah $R$ adalah $\iint_R\sqrt{1+f_x^2+f_y^2}\,dx\,dy$. Ini menyesuaikan luas proyeksi horizontal dengan faktor kemiringan bidang singgung. Secara lokal, proyeksi ortogonal dari bidang singgung ke bidang $xy$ mengalikan luas dengan $|\widehat n\cdot e_z|=1/\sqrt{1+f_x^2+f_y^2}$; kebalikannya memberi densitas grafik.

Kedua, chart reguler apa pun dapat secara lokal ditulis sebagai grafik pada dua koordinat ruang yang cocok, dari minor Jacobian tak nol. Karena transformasi metrik $M_{\rm baru}=J^TM_{\rm lama}J$, maka

```math
\sqrt{\det M_{\rm baru}}=|\det J|\sqrt{\det M_{\rm lama}}.
```

Ini persis aturan perubahan variabel integral ganda. Akibatnya, integral luas tidak bergantung pada pilihan chart pada bagian yang sama, dan dapat digabung melalui partisi chart yang tidak bertumpuk interior.

Dengan demikian kita dapat mendefinisikan luas halus melalui densitas tersebut secara konsisten. Interpretasi sel kecil menggunakan linearitas pertama dan jumlah Riemann dari densitas kontinu; ia tidak mengatakan bahwa **semua triangulasi sembarang** yang tampak semakin rapat otomatis menghasilkan luas yang benar. Pada permukaan melengkung, triangulasi dengan bentuk makin buruk (fenomena lentera Schwarz) dapat gagal. Untuk pembentukan dari jaring poligonal diperlukan kontrol tambahan pada kualitas aproksimasi. Definisi integral di sini menghindari klaim tersebut.

### Integral permukaan skalar

Untuk fungsi skalar kontinu $f$ pada permukaan, analog jumlah tertimbang luas adalah

```math
\iint_S f\,dS=\iint_D f(\sigma(u,v))\sqrt{EG-F^2}\,du\,dv.
```

Ini memberi, misalnya, massa lapisan tipis dengan densitas massa per satuan luas. Tidak diperlukan orientasi normal global karena densitas nonnegatif.

Jika chart meliputi setiap titik interior dua kali, integral parameter menghitung luas dua kali. Contohnya parameterisasi silinder dengan $0\leq v\leq4\pi$ mencakup permukaan dua putaran; integral bukan luas geometris unik tanpa penyesuaian multiplikitas. Sementara seam $v=0,2\pi$ untuk satu putaran hanya duplikasi garis berluas nol.

### Contoh 1: bola dan tutup bola

Bola berjari-jari $a$ memiliki $EG-F^2=a^4\sin^2\phi$. Pada $0\lt \phi\lt \pi$ akar positifnya $a^2\sin\phi$. Maka

```math
A= \int_0^{2\pi}\int_0^\pi a^2\sin\phi\,d\phi\,d\theta=4\pi a^2.
```

Kutub dan seam tidak menambah luas dua dimensi.

Tutup bola dengan $0\leq\phi\leq\phi_0$ memiliki

```math
A_{\rm tutup}=2\pi a^2(1-\cos\phi_0).
```

Karena tinggi tutup $h=a(1-\cos\phi_0)$, luas juga $2\pi ah$.

### Contoh 2: torus, kerucut, permukaan rotasi

Densitas untuk permukaan rotasi reguler adalah $r\sqrt{r'^2+z'^2}$ bila $r\gt 0$. Untuk sekali putaran profil sederhana yang tidak meliputi permukaan ganda,

```math
A=2\pi\int r(u)\sqrt{r'^2+z'^2}\,du.
```

Pada torus cincin, $\sqrt{r'^2+z'^2}=a$ dan $r=b+a\cos u$. Integralkan $0$ sampai $2\pi$, hasil $4\pi^2ab$.

Pada kerucut dengan $0\leq u\leq R$, tinggi sama dengan jari-jari $R$, densitas $\sqrt2u$. Maka luas sisi miring (tanpa alas) adalah $\pi\sqrt2R^2$. Puncak diabaikan dalam integral sebagai titik berluas nol, atau dihitung dengan limit dari $u=\varepsilon\gt 0$.

Untuk silinder berjari-jari $a$ dengan tinggi $H$, densitas $a$. Luas sisi $2\pi aH$.

### Contoh 3: paraboloid dan densitas

Pada grafik $z=x^2+y^2$ di atas disk berjari-jari $R$, densitas $\sqrt{1+4x^2+4y^2}$. Gunakan koordinat polar di bidang proyeksi, dengan Jacobian $r$:

```math
A=2\pi\int_0^R r\sqrt{1+4r^2}\,dr
=\frac{\pi}{6}\big[(1+4R^2)^{3/2}-1\big].
```

Jangan menghilangkan faktor $r$ ketika mengganti koordinat bidang. Ia berasal dari perubahan variabel domain, sedangkan $\sqrt{1+4r^2}$ berasal dari kemiringan grafik. Keduanya memiliki alasan geometris berbeda.

Bila densitas permukaan $\rho=z+1$, massa di atas disk unit adalah

```math
m=2\pi\int_0^1(1+r^2)r\sqrt{1+4r^2}\,dr.
```

Substitusi $w=1+4r^2$ memberi $r\,dr=dw/8$ dan $1+r^2=(w+3)/4$.

```math
m=\frac{\pi}{16}\int_1^5(w^{3/2}+3w^{1/2})\,dw
=\frac{\pi}{16}\left[\frac25w^{5/2}+2w^{3/2}\right]_1^5.
```

### Hubungan dengan perubahan variabel bidang

Untuk peta datar $\sigma(u,v)=(x(u,v),y(u,v),0)$, produk silang vertikalnya adalah $x_uy_v-x_vy_u$. Maka densitas luas tepat

```math
dS=\left|\frac{\partial(x,y)}{\partial(u,v)}\right|du\,dv.
```

Jadi formula luas permukaan memperluas faktor Jacobian absolut dari integral bidang yang sudah dibuktikan sebelumnya. Nilai absolut memisahkan luas dari orientasi.

### Kesimpulan bagian pertama

Hanya dengan turunan pertama kita dapat mengetahui ruang singgung, panjang lokal, sudut, dan luas. Dua parameterisasi berbeda yang menggambarkan lembar permukaan sama memberi ukuran identik setelah aturan transformasi koordinat.

Belum ada pembahasan tentang cara permukaan membengkok menjauh dari bidang singgung, kelengkungan normal, utama, Gaussian atau rata-rata. Itu membutuhkan turunan kedua dan akan dibahas pada unit berikut, bukan disimpulkan hanya dari bentuk fundamental pertama di sini.

## Latihan bertingkat

### Chart dan regularitas

1. Identifikasi $\sigma(u,v)=(u+2,v-1,3u-2v)$ dan buktikan regularitas.
2. Identifikasi $\sigma(u,v)=(2u,3v,u^2+v^2)$ sebagai grafik.
3. Periksa rank $\sigma(u,v)=(u^2,v,u^2+v^2)$ pada $u=0$ dan $u\ne0$. Apakah kegagalan rank di nol membuktikan citra memiliki puncak kerucut?
4. Untuk bola berjari-jari tiga dengan koordinat polar, jelaskan di mana rank turun.
5. Tuliskan chart grafik dekat kutub selatan bola berjari-jari tiga.
6. Mengapa silinder $r(u,v)=(2\cos v,2\sin v,u)$ bukan peta injektif global untuk $v\in\mathbb R$?
7. Identifikasi permukaan $\sigma(u,v)=(\cosh u,\sinh u,v)$.
8. Identifikasi citra $\sigma(u,v)=(\sinh u\sinh v,\sinh u\cosh v,\sinh u)$, jelaskan rank di $u=0$.
9. Untuk torus dengan $a=2,b=5$, buktikan regular di seluruh parameter.
10. Untuk helikoid $\sigma(u,v)=(u\cos v,u\sin v,2v)$, periksa regularitas pada $u=0$.
11. Bedakan seam dengan singularitas geometri, dengan dua contoh.
12. Tunjukkan kurva pembangkit pada puncak kerucut tidak semuanya berada dalam satu bidang vektor dua dimensi.

### Bidang singgung dan normal

13. Hitung bidang singgung $\sigma(u,v)=(u,v,u^2+2v^2)$ di $(1,1)$.
14. Untuk $\sigma(u,v)=(u+v,2u-v,uv)$ di $(1,2)$, cari normal dan bidang singgung.
15. Pada bola berjari-jari dua, titik $(0,\sqrt2,\sqrt2)$, tentukan bidang singgung.
16. Pada silinder berjari-jari tiga, titik $(3,0,4)$, tentukan normal unit luar.
17. Jika $\sigma_v=(1,0,1)$ dan $\sigma_u=(0,1,1)$, hitung $\widehat n$.
18. Untuk $z=e^{xy}$, hitung normal unit yang mengarah ke atas di $(0,2,1)$.
19. Pada helikoid dengan $c=1$, tentukan bidang singgung di parameter $(1,0)$.
20. Kurva parameter $\alpha(t)=(t,t^2)$ pada grafik $\sigma(u,v)=(u,v,uv)$ memiliki kecepatan apa pada $t=1$?
21. Tunjukkan bahwa membalik urutan parameter mengubah normal tetapi tidak mengubah ruang singgung.
22. Tunjukkan setiap vektor di rentang $\sigma_u,\sigma_v$ dapat menjadi vektor kecepatan kurva melalui titik reguler.

### Metrik

23. Hitung $E,F,G$ untuk bidang $\sigma(u,v)=(u+v,2v,0)$.
24. Hitung $M$ dan $\det M$ untuk grafik $z=2x+3y$.
25. Hitung $E,F,G$ untuk $\sigma(u,v)=(u-v,u+v,2u^2+v^2)$.
26. Hitung metrik hiperbolik silinder pada nomor 7.
27. Hitung metrik kerucut $z=2\sqrt{x^2+y^2}$ dengan parameter radial $u\gt 0$ dan sudut $v$.
28. Hitung $E,F,G$ untuk torus dengan $a=1,b=4$.
29. Hitung metrik bola berjari-jari lima dan evaluasi di $\phi=\pi/2$.
30. Jelaskan mengapa $E,G\gt 0$ saja belum cukup untuk memastikan regularitas.
31. Untuk matriks metrik $M=\begin{pmatrix}2&1\\1&3\end{pmatrix}$, hitung panjang vektor parameter $(2,-1)$.
32. Untuk metrik nomor 31 dan vektor $w=(1,1),z=(1,-1)$, hitung produk dalam $w^TMz$.
33. Pada bidang datar, ubah koordinat $x=2s+t,y=s-2t$. Cari metrik baru.
34. Buktikan $\det(J^TMJ)=(\det J)^2\det M$ dan interpretasi densitas luas.

### Panjang, sudut, konformitas

35. Hitung panjang lingkaran lintang $\phi=\pi/3$ pada bola berjari-jari empat.
36. Hitung panjang meridian dari $\phi=\pi/6$ ke $\phi=\pi/2$ pada bola berjari-jari tiga.
37. Pada silinder radius dua, tentukan panjang lintasan $u=3t,v=t$ untuk $0\leq t\leq2$.
38. Pada helikoid dengan $c=2$, hitung panjang lintasan $u=3,v=t$ untuk satu putaran parameter.
39. Pada torus dengan $a=2,b=5$, hitung panjang kurva $u=\pi/3,v=t$ untuk satu putaran.
40. Pada kerucut dengan profil $r=u,z=2u$, hitung panjang $u=e^t,v=t$ untuk $0\leq t\leq1$.
41. Hitung kosinus sudut kurva koordinat grafik $z=xy$ di $(2,1)$.
42. Pada bidang miring $\sigma(u,v)=(u+v,v,0)$, apakah dua arah parameter koordinat ortogonal? Berapa sudut berarah antara arah positifnya?
43. Buktikan bahwa penskalaan seragam koordinat ruang dengan faktor $k\gt 0$ merupakan peta konformal, dan tentukan perubahan panjang serta luas.
44. Pada peta Mercator invers bola satuan, hitung panjang garis $u=0,v\in[0,\pi/2]$, serta faktor metrik di $u=\log2$.

### Luas

45. Hitung luas sisi silinder radius dua tinggi tujuh.
46. Hitung luas permukaan bola radius tiga di antara $\phi=0$ dan $\phi=\pi/3$.
47. Hitung luas torus cincin dengan $a=2,b=5$.
48. Hitung luas bidang grafik $z=2x-y$ di atas persegi $[0,2]^2$.
49. Hitung luas paraboloid $z=x^2+y^2$ di atas disk radius dua.
50. Hitung luas sisi kerucut dengan profil $r=u,z=2u$ untuk $0\leq u\leq3$.
51. Pada silinder radius satu tinggi dua, bagaimana hasil integral luas jika $v$ mencakup $[0,6\pi]$? Berapa luas geometrisnya?
52. Hitung massa bola satuan dengan densitas permukaan $2+z$.
53. Untuk peta datar $(u,v)\mapsto(x,y)=(2u+v,u-2v)$, hitung luas citra persegi unit memakai densitas Gram.
54. Buktikan bahwa dua chart satu-ke-satu yang terkait difeomorfisme menghasilkan integral luas sama (termasuk perubahan orientasi).
55. Mengapa tidak tepat membuktikan formula luas dengan menyatakan semua triangulasi yang diameter selnya menuju nol pasti memiliki limit luas yang sama?

## Penyelesaian latihan

### Chart dan regularitas

1. $x=u+2,y=v-1$, sehingga $z=3(x-2)-2(y+1)=3x-2y-8$, bidang. Dua vektor $(1,0,3)$ dan $(0,1,-2)$ bebas linear.
2. $u=x/2,v=y/3$, jadi $z=x^2/4+y^2/9$. Minor dua komponen pertama determinan enam, regular di mana pun.
3. Turunan $(2u,0,2u)$ dan $(0,1,2v)$. Untuk $u\ne0$ bebas, untuk $u=0$ rank satu. Citra adalah bagian grafik $z=x+y^2$ dengan $x\geq0$: memiliki batas di $x=0$, bukan puncak kerucut. Grafik dapat diperluas halus ke seluruh $x$.
4. Turunan terhadap azimut memiliki norma $3\sin\phi$. Ia nol di kedua kutub, sehingga rank satu pada chart tersebut. Untuk bagian interior $0\lt \phi\lt \pi$ kedua arah independen.
5. $\tau(x,y)=(x,y,-\sqrt{9-x^2-y^2})$ pada disk terbuka kecil dekat $(0,0)$, misalnya $x^2+y^2\lt 1$; ini chart reguler karena dua komponen pertama identitas.
6. Parameter $v$ berperiode $2\pi$, sehingga $(u,v)$ dan $(u,v+2\pi)$ memberikan titik sama. Rank tetap dua; kegagalan injektivitas global berbeda dari rank.
7. Identitas $\cosh^2u-\sinh^2u=1$ memberi $x^2-y^2=1$, dengan $x\geq1$; salah satu cabang silinder hiperbolik. Cabang $x\lt 0$ tidak tercakup.
8. $y^2-x^2=(\sinh u)^2=z^2$, jadi $y^2=x^2+z^2$. Untuk $u\gt 0$ mencakup bagian $y\gt 0,z\gt 0$ dari kerucut dan untuk $u\lt 0$ bagian $y\lt 0,z\lt 0$ (rasio $y/z=\cosh v\gt 0$). Tidak seluruh kerucut ganda; meridian dengan $z=0$ nonnol tak tercakup. Pada $u=0$, turunan terhadap $v$ nol dan semua $v$ menuju puncak, rank satu.
9. Jari-jari profil $5+2\cos u\geq3\gt 0$ dan kecepatan profil $2$. Kedua turunan ortogonal nonnol, maka rank dua.
10. Turunan di $u=0$: $(\cos v,\sin v,0)$ dan $(0,0,2)$, bebas. Reguler meskipun berada pada sumbu.
11. Seam bola muncul pada azimut nol dan $2\pi$, karena pilihan pembukaan koordinat; chart lain melintasi seam. Puncak kerucut tidak memiliki satu bidang singgung reguler; ini singularitas geometri. Kutub bola hanya singularitas chart, bukan seam biasa.
12. Arah pembangkit $(1,0,1),(-1,0,1),(0,1,1)$ bebas linear (determinannya tidak nol, misal dua awal merentang bidang $xz$ dan ketiga tidak di sana). Ruang singgung dua dimensi tidak dapat memuat semuanya.

### Bidang singgung dan normal

13. Titik $(1,1,3)$, gradien grafik $(2,4)$. Bidang $z-3=2(x-1)+4(y-1)$.
14. Titik $(3,0,2)$, turunan $(1,2,2)$ dan $(1,-1,1)$; normal $(4,1,-3)$; bidang $4(x-3)+y-3(z-2)=0$.
15. Normal radial $(0,\sqrt2,\sqrt2)$; persamaan $y+z=2\sqrt2$.
16. Normal unit luar $(1,0,0)$.
17. Produk $\sigma_u\times\sigma_v=(1,1,-1)$, jadi $\widehat n=(1,1,-1)/\sqrt3$.
18. $f_x=ye^{xy}=2$ dan $f_y=xe^{xy}=0$, normal $(-2,0,1)/\sqrt5$.
19. Titik $(1,0,0)$, turunan $(1,0,0)$ dan $(0,1,1)$; normal $(0,-1,1)$, bidang $z-y=0$.
20. $\gamma(t)=(t,t^2,t^3)$, sehingga kecepatan $(1,2,3)$ di $t=1$.
21. Tukar $\sigma_u,\sigma_v$, rentang keduanya sama. Produk silang antikomutatif, sehingga $\widehat n$ menjadi negatifnya. Persamaan bidang tetap sama setelah kedua ruas dikalikan $-1$.
22. Untuk $a\sigma_u+b\sigma_v$, ambil kurva $\gamma(t)=\sigma(u_0+at,v_0+bt)$ dekat nol. Karena domain terbuka, parameter ada untuk $t$ cukup kecil. Aturan rantai memberi kecepatan yang diinginkan.

### Metrik

23. Turunan $(1,0,0)$ dan $(1,2,0)$, sehingga $E=1,F=1,G=5$.
24. $E=5,F=6,G=10$, matriks $\begin{pmatrix}5&6\\6&10\end{pmatrix}$, determinan $50-36=14$.
25. Turunan $(1,1,4u)$ dan $(-1,1,2v)$. Jadi $E=2+16u^2,F=8uv,G=2+4v^2$, suku silang $16uv\,du\,dv$.
26. Turunan $(\sinh u,\cosh u,0)$ dan $(0,0,1)$, maka $ds^2=(\sinh^2u+\cosh^2u)du^2+dv^2$.
27. $r=u,z=2u$, jadi $E=5,F=0,G=u^2$.
28. $E=1,F=0,G=(4+\cos u)^2$.
29. Dengan urutan $(\theta,\phi)$: $E=25\sin^2\phi,F=0,G=25$; di ekuator matriks $25I$.
30. Kedua turunan mungkin nonnol tetapi sejajar, misalnya $\sigma(u,v)=(u+v,0,0)$ memiliki $E=G=F=1$, determinant nol, rank satu. Perlu $EG-F^2\gt 0$.
31. $w^TMw=2(4)+2(1)(2)(-1)+3=7$, panjang $\sqrt7$.
32. $Mz=(1,-2)^T$, sehingga $w^TMz=-1$.
33. Jacobian $\begin{pmatrix}2&1\\1&-2\end{pmatrix}$, matriks Gram $J^TJ=5I$, jadi dengan notasi $\ell$ untuk panjang, $d\ell^2=5(ds^2+dt^2)$.
34. Gunakan multiplicativitas determinan dan $\det J^T=\det J$. Akar determinan baru $|\det J|\sqrt{\det M}$, tepat faktor perubahan variabel luas, bukan $\det J$ bertanda.

### Panjang, sudut, konformitas

35. $2\pi(4)\sin(\pi/3)=4\pi\sqrt3$.
36. $3(\pi/2-\pi/6)=\pi$.
37. Metrik $du^2+4dv^2$, kecepatan $\sqrt{9+4}=\sqrt{13}$, panjang $2\sqrt{13}$.
38. Kecepatan $\sqrt{3^2+2^2}=\sqrt{13}$ dan interval $2\pi$, panjang $2\pi\sqrt{13}$. Ini satu putaran azimut; tinggi meningkat $4\pi$, lintasan tidak tertutup.
39. Jari-jari lintasan $5+2\cos(\pi/3)=6$, panjang $12\pi$.
40. Kecepatan $\sqrt{5e^{2t}+e^{2t}}=\sqrt6 e^t$, panjang $\sqrt6(e-1)$.
41. $f_x=1,f_y=2$, $E=2,F=2,G=5$, kosinus $2/\sqrt{10}$.
42. Turunan $(1,0,0)$ dan $(1,1,0)$, kosinus $1/\sqrt2$; sudut $\pi/4$.
43. Semua vektor singgung dikalikan $k$, sehingga metrik dikalikan $k^2$, sudut tetap, panjang dikalikan $k$, luas dikalikan $k^2$.
44. Pada $u=0$, $\operatorname{sech}(0)=1$, panjang $\pi/2$. Pada $u=\log2$, $\cosh u=(2+1/2)/2=5/4$, sehingga $\operatorname{sech}^2u=16/25$; matriks metrik $(16/25)I$.

### Luas

45. $2\pi(2)(7)=28\pi$.
46. $2\pi(9)(1-\cos(\pi/3))=9\pi$.
47. $4\pi^2(2)(5)=40\pi^2$.
48. Densitas $\sqrt{1+4+1}=\sqrt6$, luas proyeksi empat, hasil $4\sqrt6$.
49. $\frac\pi6(17^{3/2}-1)$ dari integral radial.
50. Densitas $\sqrt5u$, luas $2\pi\sqrt5\int_0^3u\,du=9\pi\sqrt5$.
51. Integral parameter $2\cdot6\pi=12\pi$. Luas geometris $2\cdot2\pi=4\pi$, karena tiga liputan atas bagian interior.
52. Densitas $2+\cos\phi$, unsur luas $\sin\phi\,d\phi\,d\theta$. Integral $2\pi\int_0^\pi(2+\cos\phi)\sin\phi\,d\phi=8\pi$; kontribusi $\cos\phi$ nol karena simetri.
53. Kolom Jacobian $(2,1)$ dan $(1,-2)$, Gram $5I$, determinant 25. Akar lima; luas parameter satu, hasil lima.
54. Jika parameter lama $p=\psi(q)$, transformasi kongruensi memberi $\sqrt{\det\widetilde M(q)}=|\det D\psi(q)|\sqrt{\det M(\psi(q))}$. Integralkan dan gunakan perubahan variabel ganda; faktor absolut mengakomodasi orientasi terbalik. Injektivitas memastikan bagian sama dihitung sekali.
55. Diferensiabilitas mengontrol aproksimasi linear lokal, tetapi jumlah luas segitiga dengan bentuk buruk dapat memperbesar kesalahan secara global. Fenomena lentera Schwarz adalah contoh bahwa diameter saja bukan syarat cukup. Definisi integral memakai densitas Gram yang kontinu, jumlah Riemannnya konvergen, dan invariant terhadap chart.

## Evaluasi mandiri

1. Untuk $\sigma(u,v)=(u\cos v,u\sin v,u^2)$ dengan $u\gt 0$, identifikasi permukaan, hitung rank, normal unit naik, dan metrik.
2. Untuk parameterisasi bola polar, buktikan rank di interior dan berikan chart alternatif di kutub. Jelaskan seam serta perlakuannya dalam integral luas.
3. Pada grafik $z=x^2+xy$ di $(1,2)$, hitung normal naik, bidang singgung, $E,F,G$, dan sudut koordinat.
4. Buktikan secara aljabar $M$ positif definit jika dan hanya jika turunan parameterisasi ber-rank dua.
5. Jika $M=\begin{pmatrix}3&1\\1&2\end{pmatrix}$ dan perubahan koordinat $u=2s+t,v=t$, hitung $\widetilde M$ dan hubungan determinannya.
6. Untuk helikoid $\sigma(u,v)=(u\cos v,u\sin v,v)$, tentukan panjang kurva $u=2,v=3t$ pada $0\leq t\leq\pi$ dan sudut singgung antara arah positif koordinat.
7. Buktikan bahwa Mercator invers bola berjari-jari dua konformal; hitung luas pita dengan $-\log2\leq u\leq\log2$, $0\leq v\leq2\pi$.
8. Hitung luas permukaan grafik $z=x-y$ di atas disk radius tiga, lalu massa jika densitas $1+z^2$.
9. Turunkan rumus luas torus $4\pi^2ab$ dari metrik dan jelaskan mengapa $b\gt a\gt 0$ penting.
10. Buktikan invariansi integral luas terhadap perubahan chart reguler satu-ke-satu, dan beri contoh eksplisit parameterisasi yang memberikan dua kali luas karena tidak injektif.

## Penyelesaian evaluasi

1. $z=x^2+y^2$, bagian paraboloid tanpa titik puncak. Turunan $(\cos v,\sin v,2u)$ dan $(-u\sin v,u\cos v,0)$ bebas untuk $u\gt 0$, dengan hasil silang $(-2u^2\cos v,-2u^2\sin v,u)$. Normal unit naik $(-2u\cos v,-2u\sin v,1)/\sqrt{1+4u^2}$. Metrik $E=1+4u^2,F=0,G=u^2$.
2. Turunan $\sigma_\theta,\sigma_\phi$ ortogonal dengan norma $a\sin\phi$ dan $a$, sehingga rank dua untuk $0\lt \phi\lt \pi$. Di kutub gunakan grafik $z=\pm\sqrt{a^2-x^2-y^2}$ sekitar pusat proyeksi. Seam azimut nol dan $2\pi$ menunjukkan garis meridian sama. Memakai satu putaran parameter menghitung setiap titik interior nonseam sekali, sedangkan seam dan kedua kutub memiliki luas nol. Dapat pula mengintegralkan region dalam chart reguler yang mengecualikan batas, lalu mengambil limit.
3. $f(1,2)=3$, $f_x=2x+y=4$, $f_y=x=1$. Normal naik $(-4,-1,1)/\sqrt{18}$. Bidang $z-3=4(x-1)+(y-2)$. Metrik $E=17,F=4,G=2$; kosinus sudut koordinat $4/\sqrt{34}$.
4. Untuk $w\ne0$, $w^TMw=w^T(D\sigma)^T(D\sigma)w=\|D\sigma w\|^2$. Nilai ini positif tepat bila kernel $D\sigma$ trivial; dengan dua kolom, itu setara rank dua. Jika rank kurang, terdapat $w\ne0$ dalam kernel, maka metrik tidak SPD.
5. $J=\begin{pmatrix}2&1\\0&1\end{pmatrix}$. Hitung $MJ=\begin{pmatrix}6&4\\2&3\end{pmatrix}$, lalu $\widetilde M=J^TMJ=\begin{pmatrix}12&8\\8&7\end{pmatrix}$. Determinan semula lima, baru $84-64=20=2^2\cdot5$.
6. $E=1,F=0,G=5$ sepanjang $u=2$. Kecepatan $3\sqrt5$, panjang $3\pi\sqrt5$. Sudut antara arah positif koordinat $\pi/2$ karena $F=0$.
7. Metrik $4\operatorname{sech}^2u\,I$ proporsional terhadap metrik datar dengan faktor positif, sehingga sudut dipertahankan. Akar determinan metrik $4\operatorname{sech}^2u$. Luas $8\pi[\tanh u]_{-\log2}^{\log2}=8\pi(6/5)=48\pi/5$, karena $\tanh(\log2)=(2-1/2)/(2+1/2)=3/5$.
8. $f_x=1,f_y=-1$, densitas luas $\sqrt3$, sehingga area $9\pi\sqrt3$. Massa $\sqrt3\iint_{r\leq3}(1+(x-y)^2)\,dx\,dy$. Simetri memberi integral $xy$ nol. Dengan polar, $\iint (x^2+y^2)\,dx\,dy=2\pi\int_0^3r^3dr=81\pi/2$. Massa $\sqrt3(9\pi+81\pi/2)=99\pi\sqrt3/2$.
9. Torus $\sigma=((b+a\cos u)\cos v,(b+a\cos u)\sin v,a\sin u)$. Karena $E=a^2,F=0,G=(b+a\cos u)^2$, densitas $a(b+a\cos u)$ positif untuk $b\gt a$. Integral dua sudut dari nol sampai $2\pi$ memberi $a(2\pi)(2\pi b)=4\pi^2ab$. Bila $b=a$, profil menyentuh sumbu sehingga determinant metrik nol di titik tertentu; bila $b\lt a$, profil melintasi sumbu dan citra dapat berlipat/bersinggungan. Formula tanpa absolut dan asumsi cover satu kali tidak boleh diterapkan otomatis.
10. Untuk difeomorfisme $\psi$ yang menghubungkan parameter, $D(\sigma\circ\psi)=D\sigma D\psi$. Maka metrik baru transformasi kongruensi dan densitas baru sama dengan densitas lama komposisi dikali $|\det D\psi|$. Integral perubahan variabel ganda membuktikan invariant. Contoh silinder radius satu tinggi satu dengan $0\leq u\leq1,0\leq v\leq4\pi$ memiliki densitas satu, integral $4\pi$; luas unik $2\pi$ karena permukaan ditutupi dua kali. Ini bukan perubahan chart bijektif.

## Referensi dan batas pembahasan

- [R5b] Philip Korman, *Lectures on Linear Algebra and its Applications*, naskah revisi 20 Agustus 2023, §7.3 hlm. 268–276, §7.4 hlm. 276–283. Hlm. 272–276: parameterisasi grafik, bola, Mercator, permukaan rotasi, torus, kurva koordinat, bidang singgung dan identitas hiperbolik. Bagian kelengkungan kurva pada hlm. 268–272 telah dipelajari di bab panjang busur dan kelengkungan, bukan diulang sebagai unit baru.
- Hlm. 276–283: bentuk fundamental pertama, Gram dan panjang, sudut, konformitas, Mercator, latihan contoh grafik/kerucut, produk silang dan luas, serta hubungan Jacobian pengubahan koordinat. Kesalahan ketik diperbaiki secara eksplisit: suku $\sin^2\theta$ yang muncul dua kali pada hlm. 277 mestinya $\sin^2\theta+\cos^2\theta$; suku silang $4uv\,du\,dv$ pada dua contoh paraboloid hlm. 282 mestinya $8uv\,du\,dv$; suku silang bentuk grafik umum mestinya $2f_xf_y\,dx\,dy$. Parameterisasi kerucut hiperbolik hlm. 282 memang menghasilkan bagian kerucut, tidak otomatis seluruh kerucut ganda.
- §7.5 hlm. 284–288 menghubungkan metrik SPD dengan pembengkokan permukaan dan generalized eigenproblem. Unit ini hanya mengambil fakta metrik SPD dan ruang singgung yang menjadi prasyarat; bentuk fundamental kedua, kelengkungan normal, utama, Gaussian dan rata-rata tidak diklaim selesai di sini.
- Pembuktian perubahan chart dengan teorema invers lokal, arah sebaliknya dari kriteria konformal, regularitas versus multiplikitas, serta batas interpretasi triangulasi dikembangkan untuk ketepatan rigor. Contoh dan latihan disusun secara mandiri.
