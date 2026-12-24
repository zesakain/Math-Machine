# Bab 8.1 A — Produk dalam, panjang, dan proyeksi ortogonal

## Memperkenalkan ukuran geometris pada ruang vektor

Dalam aljabar linear sejauh ini, kita dapat menentukan apakah beberapa vektor bebas linear, ruang apa yang dibentangnya, dan bagaimana sebuah matriks memetakan satu ruang ke ruang lain. Akan tetapi, kita belum memakai panjang dan sudut sebagai bagian dari struktur aljabarnya.

Produk dalam menghubungkan dua dunia itu. Dari satu operasi yang menghasilkan bilangan real, kita dapat menentukan panjang, sudut, ketegaklurusan, koordinat terhadap basis ortogonal, dan titik terdekat dalam sebuah subruang.

Kita mulai dengan produk dalam Euclidean (dinamai menurut Euclid, tokoh geometri klasik) pada $\mathbb R^n$. Seluruh vektor dalam bab ini berentri real; kasus bilangan kompleks memerlukan aturan konjugasi yang berbeda dan dibahas kemudian.

## 1. Produk titik, norma, sudut, dan komponen bertanda (LA08.01)

**Produk dalam** (*inner product*) pada ruang Euclidean juga disebut produk titik (*dot product*) atau produk skalar (*scalar product*). Nama produk titik berasal dari simbol titik yang dipakai untuk operasi tersebut, sedangkan kata skalar merujuk pada hasilnya berupa satu bilangan.

Untuk vektor $a,b\in\mathbb R^n$, definisikan

```math
a\cdot b=a_1b_1+\cdots+a_nb_n
=\sum_{i=1}^{n}a_i b_i.
```

Operasi membutuhkan dua vektor yang berada pada ruang dengan jumlah komponen sama. Hasilnya bukan vektor, melainkan bilangan real.

Contoh dalam empat dimensi:

```math
a=(1,-2,3,0)^T,\qquad b=(4,1,-1,5)^T.
```

Maka

```math
a\cdot b=1(4)+(-2)(1)+3(-1)+0(5)=-1.
```

Di sini nilai negatif sah. Produk titik bukan jarak dan tidak harus positif.

Karena setiap vektor ditulis sebagai kolom, kita juga dapat menghitung produk titik menggunakan matriks.

```math
a\cdot b=a^Tb.
```

Vektor baris $a^T$ berukuran $1\times n$, sehingga produk $a^Tb$ merupakan matriks $1\times1$ yang kita identifikasi dengan skalarnya.

### Norma Euclidean

**Norma** (*norm*, dari Latin *norma*, alat siku atau standar pengukuran) menyatakan panjang menurut suatu aturan pengukuran. Norma Euclidean didefinisikan oleh

```math
\|a\|=\sqrt{a\cdot a}
=\sqrt{a_1^2+\cdots+a_n^2}.
```

Karena setiap kuadrat tidak negatif, panjang selalu tidak negatif. Seluruh kuadrat bernilai nol tepat ketika semua komponen nol. Jadi

```math
\|a\|\ge0,\qquad \|a\|=0\Longleftrightarrow a=0.
```

Pada dimensi dua atau tiga, rumus ini berasal dari teorema Pythagoras. Di ruang berdimensi lebih tinggi, kita mengambil formula tersebut sebagai definisi panjang Euclidean.

Contoh: $a=(2,-3,6)^T$ mempunyai $\|a\|=\sqrt{4+9+36}=7$.

Perhatikan perbedaan berikut:

- $a\cdot a$ adalah kuadrat norma.
- $\|a\|$ adalah akar kuadrat yang tidak negatif.
- $a\cdot b$ dapat bernilai negatif jika $a,b$ berbeda.

### Sudut antara dua vektor bukan nol

Untuk dua vektor bukan nol, sudut $\theta$ antara keduanya didefinisikan sebagai satu-satunya nilai dalam interval $[0,\pi]$ yang memenuhi

```math
\cos\theta=\frac{a\cdot b}{\|a\|\,\|b\|}.
```

Di dimensi dua dan tiga, ini sesuai dengan rumus geometris yang diperoleh dari hukum cosinus. Secara aljabar, kita perlu membuktikan bahwa pecahan di ruas kanan selalu berada dalam $[-1,1]$. Itu dijamin oleh ketaksamaan Cauchy–Schwarz, yang akan kita buktikan pada bagian berikutnya.

Karena $\cos$ menurun dari 1 ke $-1$ pada $[0,\pi]$, fungsi invers $\arccos$ memberi sudut unik. Apabila salah satu vektor nol, pembagiannya tidak terdefinisi; tidak ada sudut antara vektor nol dan vektor lain dalam definisi ini.

Jika $a\cdot b=0$ dan kedua vektor bukan nol, $\cos\theta=0$ sehingga $\theta=\pi/2$. Vektor-vektor tersebut tegak lurus.

Kata **ortogonal** (*orthogonal*, dari Yunani *orthos*, lurus atau benar, dan *gōnia*, sudut) diperluas melalui definisi $a\cdot b=0$. Definisi ini berlaku juga jika salah satu vektor nol: vektor nol ortogonal terhadap semua vektor, meskipun ia tidak memiliki arah dan sudut geometris dengannya tidak terdefinisi.

### Sudut vektor dan sudut antara dua garis

Jika $a\cdot b\lt 0$, sudut antara kedua vektor tumpul. Sudut antara garis yang mereka bentang sering didefinisikan sebagai sudut terkecil antara dua arah garis, yaitu

```math
\varphi=\arccos\left(\frac{\lvert a\cdot b\rvert}
{\|a\|\,\|b\|}\right)\in[0,\pi/2].
```

Kedua definisi tidak boleh dicampur.

Sebagai contoh ambil $a=(1,0)^T$ dan $b=(-1,1)^T$. Maka $a\cdot b=-1$, panjang $a=1$ dan $b=\sqrt2$. Sudut vektornya $3\pi/4$, sedangkan sudut antara garis arah kedua vektor adalah $\pi/4$.

### Komponen bertanda versus panjang proyeksi

**Proyeksi** (*projection*, dari Latin *proicere*, melempar ke depan) memisahkan bagian vektor pada arah atau subruang tertentu. Untuk garis yang dibentang oleh vektor $a\ne0$, kita menghendaki proyeksi $p$ dari $b$ berbentuk $p=ta$, dengan sisa $b-p$ ortogonal terhadap $a$.

Dari $a\cdot(b-ta)=0$, diperoleh

```math
t=\frac{a\cdot b}{a\cdot a}=\frac{a\cdot b}{\|a\|^2}.
```

Jadi proyeksi vektornya adalah

```math
\operatorname{proj}_a b=\frac{a\cdot b}{\|a\|^2}a.
```

Jika $u=a/\|a\|$ adalah vektor satuan searah $a$, maka $\operatorname{proj}_a b=(u\cdot b)u$.

Bilangan $u\cdot b=\|b\|\cos\theta$ adalah **komponen skalar bertanda** sepanjang arah $a$ (bila $b\ne0$ dan sudut terdefinisi). Panjang dari vektor proyeksi ialah

```math
\|\operatorname{proj}_a b\|=\lvert u\cdot b\rvert
=\frac{\lvert a\cdot b\rvert}{\|a\|}.
```

Nilai mutlak diperlukan. Jika sudut tumpul, komponen bertanda negatif, tetapi panjang tidak mungkin negatif.

Contoh $a=(2,0)^T$, $b=(-3,4)^T$. Produk titik $-6$ dan $\|a\|^2=4$, sehingga

```math
p=-\frac32(2,0)^T=(-3,0)^T.
```

Komponen bertanda sepanjang vektor satuan $(1,0)^T$ adalah $-3$, tetapi panjang $p$ adalah 3. Sisa $b-p=(0,4)^T$ ortogonal terhadap $a$.

Jika arah yang diberikan adalah vektor nol, rumus dengan $\|a\|^2$ tidak sah. Kita dapat mendefinisikan proyeksi pada subruang nol sebagai vektor nol, tetapi bukan dengan membagi oleh nol.

**Dasar pengetahuan.** Produk titik, norma dan sudut adalah definisi; identitas proyeksi diturunkan dari syarat ortogonalitas. Perbedaan antara komponen bertanda dan panjang mengikuti dari norma yang tidak negatif.

## 2. Sifat produk dalam dan ketaksamaan Cauchy–Schwarz (LA08.02)

Kata **bilinear** terdiri dari unsur *bi-* (dua) dan linear. Produk dalam real Euclidean bersifat linear pada setiap argumennya ketika argumen lain ditahan tetap.

Untuk $x,y,z\in\mathbb R^n$ dan $a,b\in\mathbb R$, identitas berikut berlaku:

```math
\begin{aligned}
(ax+by)\cdot z&=a(x\cdot z)+b(y\cdot z),\\
z\cdot(ax+by)&=a(z\cdot x)+b(z\cdot y).
\end{aligned}
```

Bukti untuk argumen pertama diperoleh langsung dari definisi:

```math
\begin{aligned}
(ax+by)\cdot z
&=\sum_i(ax_i+by_i)z_i\\
&=a\sum_i x_i z_i+b\sum_i y_i z_i\\
&=a(x\cdot z)+b(y\cdot z).
\end{aligned}
```

Argumen kedua memiliki bukti serupa. Produk dalam real juga **simetris**, karena perkalian bilangan real komutatif:

```math
x\cdot y=\sum_i x_i y_i=\sum_i y_i x_i=y\cdot x.
```

Selain itu, $x\cdot x\ge0$ dan $x\cdot x=0$ tepat ketika $x=0$. Sifat ini disebut **definit positif** (*positive definite*). Bilinearitas, simetri, dan definit positif merupakan aksioma yang akan dipakai saat memperkenalkan produk dalam yang lebih umum.

Dari homogenitas skalar, kita mendapatkan sifat norma

```math
\|cx\|=\sqrt{c^2(x\cdot x)}
=\lvert c\rvert\,\|x\|.
```

Nilai absolut $c$ wajib karena norma mengukur panjang. Penskalaan negatif membalik arah tetapi tidak menghasilkan panjang negatif.

### Identitas transpos pada matriks persegi panjang

Misalkan $A$ berukuran $m\times n$, $x\in\mathbb R^n$, dan $y\in\mathbb R^m$. Produk $Ax$ terletak di $\mathbb R^m$, sedangkan $A^Ty$ terletak di $\mathbb R^n$.

Kedua hasil produk dalam berikut terdefinisi:

```math
(Ax)\cdot y=x\cdot(A^Ty).
```

Buktinya:

```math
(Ax)\cdot y=(Ax)^Ty=x^TA^Ty=x\cdot(A^Ty).
```

Ini disebut identitas transpos (atau identitas adjoint dalam koordinat ortonormal real). Ia tidak memerlukan $A$ persegi.

Contoh:

```math
A=\begin{pmatrix}1&2\\-1&3\\2&0\end{pmatrix},
\quad x=(2,1)^T,\quad y=(1,-2,3)^T.
```

Kita memperoleh $Ax=(4,1,4)^T$, dan $(Ax)\cdot y=4-2+12=14$.

Sebaliknya, $A^Ty=(9,-4)^T$ sehingga $x\cdot(A^Ty)=18-4=14$. Identitas dibuktikan secara umum di atas, bukan hanya oleh kecocokan angka contoh.

Jika $e_i$ merupakan vektor koordinat standar di $\mathbb R^m$ dan $e_j$ di $\mathbb R^n$, maka

```math
(Ae_j)\cdot e_i=a_{ij}.
```

Produk $Ae_j$ memilih kolom ke-$j$; mengalikan dengan $e_i$ melalui produk titik memilih komponen ke-$i$ dari kolom tersebut.

### Teorema Cauchy–Schwarz

Ketaksamaan Cauchy–Schwarz dinamai menurut Augustin-Louis Cauchy dan Hermann Amandus Schwarz. Ia menyatakan bahwa untuk semua $x,y\in\mathbb R^n$,

```math
\boxed{\lvert x\cdot y\rvert\le\|x\|\,\|y\|}.
```

Bukti kita tidak memakai definisi sudut, karena keabsahan definisi sudut sendiri bergantung pada ketaksamaan ini.

Jika $x=0$, kedua ruas nol dan ketaksamaan benar. Sekarang anggap $x\ne0$. Pertimbangkan vektor

```math
y-\lambda x,\qquad
\lambda=\frac{x\cdot y}{\|x\|^2}.
```

Norma kuadratnya tidak negatif. Gunakan bilinearitas dan simetri untuk mengembangkan:

```math
\begin{aligned}
0&\le\|y-\lambda x\|^2\\
&=\|y\|^2-2\lambda(x\cdot y)+\lambda^2\|x\|^2\\
&=\|y\|^2-\frac{(x\cdot y)^2}{\|x\|^2}.
\end{aligned}
```

Kalikan dengan $\|x\|^2\gt 0$ sehingga

```math
(x\cdot y)^2\le\|x\|^2\|y\|^2.
```

Ambil akar kuadrat tidak negatif di kedua ruas. Ini menghasilkan $\lvert x\cdot y\rvert\le\|x\|\,\|y\|$, seperti yang ingin dibuktikan.

### Syarat kesamaan

Apabila $x\ne0$, kesamaan terjadi tepat ketika norma kuadrat vektor $y-\lambda x$ nol. Definit positif menyatakan hal itu setara dengan $y=\lambda x$.

Jika $x=0$, kesamaan terjadi untuk semua $y$. Jadi secara lengkap, kesamaan berlaku tepat ketika $x,y$ **tergantung linear**, termasuk kasus ketika salah satu vektor nol.

Sebagai contoh $x=(1,2)^T$, $y=(-3,-6)^T$. Di sini $x\cdot y=-15$, sedangkan $\|x\|=\sqrt5$ dan $\|y\|=3\sqrt5$. Kedua ruas ketaksamaan bernilai 15; kesamaan terjadi karena $y=-3x$. Itu bukan berarti produk titiknya positif.

Untuk $x=(1,0)^T$, $y=(1,1)^T$, produk titik 1 dan hasil kali norma $\sqrt2$. Ketaksamaan ketat, karena kedua vektor tidak saling merupakan kelipatan.

### Hubungan dengan diskriminan

Bukti setara dapat diperoleh dari polinomial

```math
f(t)=\|tx+y\|^2=\|x\|^2t^2+2(x\cdot y)t+\|y\|^2.
```

Untuk $x\ne0$, koefisien kuadrat positif dan $f(t)\ge0$ untuk semua $t$. Maka grafiknya dapat memotong sumbu horizontal paling banyak pada satu akar real berbeda (akar ganda boleh terjadi). Diskriminannya $\le0$.

```math
4(x\cdot y)^2-4\|x\|^2\|y\|^2\le0.
```

Jika $x=0$, polinomial tidak lagi kuadrat; itulah sebabnya kasus nol harus ditangani terpisah. Bukti diskriminan ini dan bukti norma residual sebelumnya memberikan syarat yang sama.

### Keabsahan sudut

Jika $x,y\ne0$, Cauchy–Schwarz memberi

```math
-1\le\frac{x\cdot y}{\|x\|\,\|y\|}\le1.
```

Karena itu angka di dalam fungsi invers cosinus selalu sah. Sekarang definisi sudut pada bagian 1 mempunyai dasar aljabar yang lengkap.

**Dasar pengetahuan.** Ketaksamaan Cauchy–Schwarz merupakan teorema dari sifat produk dalam dan definit positif. Syarat kesamaan tidak boleh dibuang: ia menentukan kapan sudut antara vektor sejajar atau berlawanan dan kapan beberapa batas jarak tercapai.

## 3. Pythagoras, ketaksamaan segitiga, arah, dan proyeksi garis (LA08.03)

### Teorema Pythagoras pada dimensi berapa pun

Untuk semua $x,y\in\mathbb R^n$, perluasan norma kuadrat memberi

```math
\|x+y\|^2
=\|x\|^2+2x\cdot y+\|y\|^2.
```

Jika $x\cdot y=0$, suku silang lenyap. Maka

```math
\|x+y\|^2=\|x\|^2+\|y\|^2.
```

Ini adalah teorema Pythagoras dalam bentuk vektor, berlaku pada semua dimensi. Sebaliknya, jika kesamaan Pythagoras berlaku untuk $x,y$, membandingkan perluasan di atas memberi $2x\cdot y=0$. Jadi kesamaan tersebut juga menyiratkan ortogonalitas.

Contoh $x=(1,2,0)^T$, $y=(2,-1,3)^T$. Produk titik $2-2+0=0$. Norma kuadrat masing-masing 5 dan 14. Jumlah vektornya $(3,1,3)^T$ mempunyai norma kuadrat $9+1+9=19=5+14$.

Untuk keluarga vektor yang saling ortogonal $v_1,\ldots,v_p$, perluasan semua suku silang memberi

```math
\left\|\sum_{i=1}^{p}v_i\right\|^2
=\sum_{i=1}^{p}\|v_i\|^2.
```

Pernyataan ini berlaku juga apabila salah satu vektor nol.

### Diagonal jajargenjang

Dua sisi jajargenjang dapat dinyatakan oleh vektor $x,y$. Diagonal-diagonalnya dinyatakan (hingga tanda) oleh $x+y$ dan $x-y$.

```math
\begin{aligned}
(x+y)\cdot(x-y)
&=x\cdot x-x\cdot y+y\cdot x-y\cdot y\\
&=\|x\|^2-\|y\|^2.
\end{aligned}
```

Maka kedua diagonal ortogonal tepat ketika $\|x\|=\|y\|$. Untuk jajargenjang tidak degenerat, kesamaan panjang sisi ini berarti belah ketupat. Jika kedua sisi kolinear atau nol, kita harus berhati-hati menggunakan istilah bangun geometri; identitas vektornya tetap berlaku.

Ada juga identitas jajargenjang:

```math
\|x+y\|^2+\|x-y\|^2=2\|x\|^2+2\|y\|^2.
```

Suku silang dari penjumlahan dan pengurangan saling menghilangkan. Ini identitas penting yang khusus terkait dengan norma berasal dari produk dalam.

### Ketaksamaan segitiga

Cauchy–Schwarz menyatakan $x\cdot y\le \|x\|\,\|y\|$. Substitusikan ke perluasan norma jumlah.

```math
\begin{aligned}
\|x+y\|^2
&=\|x\|^2+2x\cdot y+\|y\|^2\\
&\le\|x\|^2+2\|x\|\|y\|+\|y\|^2\\
&=(\|x\|+\|y\|)^2.
\end{aligned}
```

Karena kedua ruas tidak negatif, ambil akar:

```math
\boxed{\|x+y\|\le\|x\|+\|y\|}.
```

Secara geometris, panjang perjalanan dari asal menuju $x$, lalu dari $x$ menuju $x+y$, tidak lebih kecil dari panjang ruas langsung menuju $x+y$.

Kapan terjadi kesamaan? Jika salah satu vektor nol, kesamaan otomatis. Jika keduanya bukan nol, kesamaan mengharuskan $x\cdot y=\|x\|\|y\|$. Berdasarkan Cauchy–Schwarz, $y=cx$ dan $c\gt 0$. Jadi kedua vektor searah, bukan berlawanan. Perhatikan perbedaan dengan kesamaan Cauchy–Schwarz yang juga mengizinkan kelipatan negatif.

Ketaksamaan segitiga juga memberi batas bawah:

```math
\lvert\|x\|-\|y\|\rvert\le\|x-y\|.
```

Sebab $\|x\|=\|(x-y)+y\|\le\|x-y\|+\|y\|$, sehingga $\|x\|-\|y\|\le\|x-y\|$. Tukarkan peran $x,y$ untuk memperoleh batas yang lain.

Kedua sifat tersebut, bersama sifat nonnegatif dan homogenitas absolut, membuktikan bahwa rumus panjang Euclidean memenuhi aksioma norma pada ruang vektor real.

### Vektor satuan dan kosinus arah

**Normalisasi** (*normalization*, dari *norm*, norma) dari vektor $v\ne0$ ialah $u=v/\|v\|$. Vektor $u$ mempunyai panjang satu, karena $\|u\|=\|v\|/\|v\|=1$.

Jika $x\ne0$ dan $e_i$ vektor basis standar, sudut antara $x$ dan $e_i$ disebut **sudut arah** $\theta_i$; cosinusnya disebut **kosinus arah**.

```math
\cos\theta_i=
\frac{x\cdot e_i}{\|x\|\|e_i\|}
=\frac{x_i}{\|x\|}.
```

Karena itu,

```math
\sum_{i=1}^{n}\cos^2\theta_i
=\frac{\sum_i x_i^2}{\|x\|^2}
=1.
```

Kosinus-kosinus arah adalah komponen vektor satuan searah $x$. Pada dua dimensi, keduanya dapat ditulis $(\cos\alpha,\sin\alpha)$ jika $\alpha$ adalah sudut polar terarah dari sumbu pertama; kuadratnya memenuhi identitas $\cos^2\alpha+\sin^2\alpha=1$. Jika sudut antara vektor dan sumbu didefinisikan tanpa arah pada $[0,\pi]$, komponen kedua tetap $x_2/\|x\|$, tidak otomatis $\sin\theta_1$ positif ketika komponen kedua negatif.

Contoh $x=(2,-1,2)^T$ memiliki norma 3. Kosinus arah adalah $(2/3,-1/3,2/3)$. Jumlah kuadratnya $4/9+1/9+4/9=1$. Nilai negatif pada komponen kedua menunjukkan bahwa sudut terhadap arah sumbu kedua positif adalah tumpul.

### Proyeksi garis, residual, dan panjang

Kembali ke proyeksi garis $\operatorname{proj}_a b$ untuk $a\ne0$ dan $b$ sembarang. Tuliskan $p=\operatorname{proj}_a b$ dan $r=b-p$.

Kata **residual** berasal dari Latin *residuus*, yang tersisa. Dalam konteks proyeksi, ia adalah bagian vektor yang tersisa setelah bagian sepanjang arah $a$ diambil.

Periksa syarat ortogonal:

```math
a\cdot r=a\cdot b-
\frac{a\cdot b}{\|a\|^2}(a\cdot a)=0.
```

Karena $p$ kelipatan $a$, $p$ ortogonal terhadap $r$. Maka

```math
\|b\|^2=\|p\|^2+\|r\|^2.
```

Segera diperoleh $\|p\|\le\|b\|$. Kesamaan terjadi tepat ketika residual nol, yaitu $b$ telah berada pada garis $\operatorname{span}\{a\}$.

Namun $\|p\|\le\|a\|$ tidak selalu berlaku. Ambil $a=(1,0)^T$ dan $b=(8,1)^T$. Proyeksinya $(8,0)^T$ dengan panjang 8, lebih besar dari panjang arah $a$ yang hanya 1.

Proyeksi ke garis tidak bergantung pada besar skalar yang digunakan untuk menentukan arah garis. Jika $c\ne0$,

```math
\operatorname{proj}_{ca}b
=\frac{ca\cdot b}{\|ca\|^2}ca
=\frac{c^2}{c^2}
\frac{a\cdot b}{\|a\|^2}a
=\operatorname{proj}_a b.
```

Bahkan jika $c\lt 0$, vektor proyeksi tetap sama. Yang berubah adalah orientasi komponen skalar jika arah satuannya dibalik. Jika $c=0$, rumus tersebut tidak terdefinisi.

### Contoh lengkap proyeksi dalam empat dimensi

Ambil $a=(1,2,0,-1)^T$ dan $b=(3,0,4,3)^T$. Produk titik $3+0+0-3=0$, sehingga proyeksinya nol. Residual adalah $b$ sendiri.

Sekarang ganti $b$ dengan $c=(3,2,4,1)^T$. Kita memperoleh

```math
a\cdot c=3+4-1=6,\qquad \|a\|^2=6.
```

Maka proyeksi $p=a=(1,2,0,-1)^T$ dan residual $r=(2,0,4,2)^T$. Hitung $a\cdot r=2+0+0-2=0$. Selain itu,

```math
\|p\|^2=6,\quad \|r\|^2=24,\quad \|c\|^2=30.
```

Pythagoras memeriksa bahwa pemisahan tersebut benar.

**Dasar pengetahuan.** Setiap teorema panjang dan sudut diperoleh dari produk dalam. Ortogonalitas menghilangkan suku silang; Cauchy–Schwarz mengendalikan suku silang ketika tidak nol. Proyeksi ditentukan oleh kondisi residual ortogonal, bukan oleh perkiraan visual.

## 4. Keluarga ortogonal, ortonormal, dan koordinat (LA08.04)

Suatu daftar vektor $(v_1,\ldots,v_p)$ disebut **keluarga ortogonal** jika $v_i\cdot v_j=0$ untuk semua $i\ne j$. Jika setiap $v_i$ juga bernorma satu, keluarga itu disebut **ortonormal** (*orthonormal*, gabungan ortogonal dan ternormalisasi).

Daftar ortogonal boleh memuat vektor nol menurut definisi ketegaklurusan aljabar. Namun agar menjadi basis, semua anggotanya harus bukan nol. Ortonormalitas otomatis menyingkirkan vektor nol karena setiap norma harus satu.

### Teorema kebebasan linear

Jika $v_1,\ldots,v_p$ saling ortogonal dan semuanya bukan nol, maka mereka bebas linear.

Bukti: misalkan

```math
c_1v_1+\cdots+c_pv_p=0.
```

Ambil produk titik kedua ruas dengan $v_j$.

```math
\sum_{i=1}^{p}c_i(v_i\cdot v_j)=0.
```

Karena semua suku dengan $i\ne j$ lenyap, diperoleh $c_j\|v_j\|^2=0$. Karena $v_j\ne0$, norma kuadrat positif, sehingga $c_j=0$. Argumen berlaku untuk setiap $j$. Maka seluruh koefisien nol, membuktikan bebas linear.

Syarat bukan nol penting. Daftar $(0,e_1)$ saling ortogonal, tetapi tidak bebas linear karena koefisien 1 pada vektor nol dan 0 pada $e_1$ menghasilkan kombinasi nol yang tidak trivial.

### Normalisasi keluarga

Jika semua anggota keluarga ortogonal bukan nol, definisikan

```math
u_i=\frac{v_i}{\|v_i\|}.
```

Setiap $u_i$ bernorma satu. Untuk $i\ne j$,

```math
u_i\cdot u_j=\frac{v_i\cdot v_j}{\|v_i\|\,\|v_j\|}=0.
```

Maka keluarga baru ortonormal. Bentangannya tetap sama karena setiap anggota lama merupakan kelipatan tak nol anggota baru, dan sebaliknya.

Contoh:

```math
v_1=(1,1,2)^T,\quad
v_2=(1,-1,0)^T,\quad
v_3=(1,1,-1)^T.
```

Periksa:

```math
v_1\cdot v_2=0,\quad v_1\cdot v_3=0,\quad v_2\cdot v_3=0.
```

Norma kuadrat masing-masing 6, 2 dan 3. Dengan membagi tiap vektor dengan $\sqrt6,\sqrt2,\sqrt3$, kita memperoleh basis ortonormal dari $\mathbb R^3$. Tiga vektor asal adalah basis ortogonal karena mereka bebas linear dan jumlahnya tiga.

Jika hanya dua vektor pertama dipakai, keduanya adalah basis ortogonal dari bidang $W=\operatorname{span}\{v_1,v_2\}$, bukan basis seluruh $\mathbb R^3$. Ortonormal tidak berarti harus membentang seluruh ruang ambient.

### Menghitung koordinat terhadap basis ortogonal

Misalkan $v_1,\ldots,v_p$ basis ortogonal dari subruang $W$. Ambil $w\in W$. Kita dapat menulisnya secara unik:

```math
w=c_1v_1+\cdots+c_pv_p.
```

Ambil produk dalam dengan $v_j$. Seperti pada bukti sebelumnya, suku lain hilang.

```math
w\cdot v_j=c_j(v_j\cdot v_j).
```

Jadi

```math
c_j=\frac{w\cdot v_j}{\|v_j\|^2}.
```

Apabila basis sudah ortonormal, penyebut satu, sehingga $c_j=w\cdot u_j$.

Rumus untuk seluruh dekomposisi adalah

```math
w=\sum_{j=1}^{p}\frac{w\cdot v_j}{\|v_j\|^2}v_j.
```

Syarat $w\in W$ tidak boleh dihapus. Jika $w$ berada di luar bentangan, ruas kanan masih dapat dihitung, tetapi hasilnya hanyalah proyeksi dari $w$ ke $W$, bukan $w$ itu sendiri. Kita akan mempelajari alasan ini pada bagian berikut.

Contoh: ambil dua vektor pertama $v_1=(1,1,2)^T$, $v_2=(1,-1,0)^T$. Vektor

```math
w=(5,-1,4)^T
```

berada dalam bentangan karena $w=2v_1+3v_2$. Dengan rumus koordinat,

```math
c_1=\frac{5-1+8}{6}=2,\qquad c_2=\frac{5+1}{2}=3.
```

Koordinat terhadap basis $(v_1,v_2)$ ialah $(2,3)^T$. Jika basis dinormalisasi menjadi $(u_1,u_2)$, koordinat baru adalah $(2\sqrt6,3\sqrt2)^T$ karena $v_1=\sqrt6u_1$ dan $v_2=\sqrt2u_2$.

### Pythagoras untuk koordinat ortonormal

Jika $w=\sum_j c_j u_j$ dan $(u_j)$ ortonormal, perluas norma kuadrat:

```math
\begin{aligned}
\|w\|^2
&=\left(\sum_i c_i u_i\right)\cdot
\left(\sum_j c_j u_j\right)\\
&=\sum_i\sum_j c_ic_j(u_i\cdot u_j)\\
&=\sum_i c_i^2.
\end{aligned}
```

Semua suku silang nol, sedangkan setiap diagonal produk dalam satu. Jadi panjang vektor sama dengan panjang daftar koordinatnya pada basis ortonormal.

Jika basis hanya ortogonal, tetapi tidak ortonormal, rumus menjadi $\|w\|^2=\sum_i c_i^2\|v_i\|^2$. Kita tidak boleh menghilangkan faktor norma tersebut.

Pada contoh $w=2v_1+3v_2$, panjang kuadrat ialah $4(6)+9(2)=42$. Dalam koordinat standar $5^2+(-1)^2+4^2=42$, sehingga kedua cara menghitung konsisten.

**Dasar pengetahuan.** Kebebasan linear dan rumus koordinat terbukti dari lenyapnya suku silang. Koordinat ortonormal sederhana bukan sekadar kemudahan algoritmik; kesederhanaannya mengikuti langsung dari hasil tiap produk dalam pasangan basis.

## 5. Proyeksi ortogonal ke sebuah subruang (LA08.05)

Sebelumnya kita memproyeksikan sebuah vektor ke satu garis. Sekarang kita akan memproyeksikannya ke subruang yang memiliki beberapa arah.

Misalkan $W\subseteq\mathbb R^n$ adalah subruang. Kita mengatakan bahwa vektor $r$ **ortogonal terhadap** $W$ apabila $r\cdot w=0$ bagi setiap $w\in W$.

Kita tidak perlu menguji tak hingga banyak vektor. Jika $w_1,\ldots,w_p$ adalah basis apa pun dari $W$, vektor $r$ ortogonal terhadap $W$ tepat ketika $r\cdot w_i=0$ untuk semua anggota basis.

Buktinya, jika $r$ ortogonal terhadap semua anggota basis dan $w=\sum_i c_iw_i$, bilinearitas memberi

```math
r\cdot w=\sum_i c_i(r\cdot w_i)=0.
```

Kebalikannya langsung karena setiap anggota basis termasuk dalam $W$.

Himpunan semua vektor yang ortogonal terhadap $W$ ditulis $W^\perp$. Ia disebut **komplemen ortogonal**. Kata komplemen berasal dari Latin *complementum*, pelengkap. Komplemen di sini berarti ruang arah yang tegak lurus terhadap seluruh ruang yang diberikan; ini bukan himpunan semua vektor yang tidak menjadi anggota $W$. Struktur dan dimensi komplemen ortogonal akan diperdalam pada bagian tersendiri.

### Definisi dan konstruksi proyeksi

Proyeksi ortogonal $b$ ke $W$ adalah vektor $p$ yang memenuhi dua syarat:

```math
p\in W,\qquad b-p\in W^\perp.
```

Misalkan $W$ sudah memiliki basis ortogonal $v_1,\ldots,v_p$ yang diketahui. Definisikan kandidat

```math
q=\sum_{i=1}^{p}\frac{b\cdot v_i}{\|v_i\|^2}v_i.
```

Karena $q$ kombinasi linear dari anggota $W$, maka $q\in W$. Untuk setiap $j$, gunakan ortogonalitas:

```math
q\cdot v_j=
\sum_i \frac{b\cdot v_i}{\|v_i\|^2}(v_i\cdot v_j)
=b\cdot v_j.
```

Jadi $(b-q)\cdot v_j=0$. Karena residual ortogonal terhadap setiap basis, ia ortogonal terhadap seluruh $W$. Maka $q$ memenuhi definisi proyeksi:

```math
\boxed{\operatorname{proj}_W b=
\sum_{i=1}^{p}\frac{b\cdot v_i}{\|v_i\|^2}v_i}.
```

Untuk basis ortonormal $(u_i)$, rumusnya lebih singkat:

```math
\operatorname{proj}_W b=\sum_{i=1}^{p}(b\cdot u_i)u_i.
```

Dalam ruang Euclidean berdimensi hingga, setiap subruang memang dapat diberi basis ortogonal. Kita akan menurunkan algoritma konstruktifnya melalui Gram–Schmidt di bagian berikutnya. Untuk rumus sekarang, basis ortogonal yang sudah diketahui adalah prasyarat.

### Mengapa proyeksi tunggal?

Andaikan $p,q\in W$ sama-sama memenuhi $b-p\in W^\perp$ dan $b-q\in W^\perp$. Maka $p-q\in W$ karena $W$ subruang. Selain itu,

```math
p-q=(b-q)-(b-p)
```

berada di $W^\perp$ karena selisih dua vektor yang ortogonal terhadap $W$ juga ortogonal terhadap $W$.

Jadi $p-q$ ortogonal terhadap dirinya sendiri (ia anggota $W$ sekaligus ortogonal terhadap seluruh $W$). Definit positif memaksa $\|p-q\|^2=0$, yaitu $p=q$.

Ketunggalan membuktikan bahwa hasil proyeksi tidak bergantung pada pilihan basis ortogonal, selama basis tersebut membentang ruang yang sama.

### Contoh proyeksi ke bidang

Gunakan basis ortogonal

```math
v_1=(1,1,2)^T,\qquad v_2=(1,-1,0)^T
```

dari $W=\operatorname{span}\{v_1,v_2\}$. Ambil $b=(3,2,0)^T$, yang belum tentu berada di dalam $W$.

Hitung koefisien:

```math
\frac{b\cdot v_1}{\|v_1\|^2}=\frac56,\qquad
\frac{b\cdot v_2}{\|v_2\|^2}=\frac12.
```

Maka

```math
p=\frac56(1,1,2)^T+\frac12(1,-1,0)^T
=(4/3,1/3,5/3)^T.
```

Residualnya

```math
r=b-p=(5/3,5/3,-5/3)^T.
```

Periksa langsung:

```math
r\cdot v_1=5/3+5/3-10/3=0,\qquad
r\cdot v_2=5/3-5/3=0.
```

Karena residual bukan nol, $b\notin W$. Koefisien $5/6,1/2$ adalah koordinat proyeksi $p$ terhadap basis $W$, bukan koordinat dari $b$ di dalam $W$.

### Titik terdekat dan jarak

Misalkan $p=\operatorname{proj}_W b$. Ambil sembarang $z\in W$. Kita dapat menulis

```math
b-z=(b-p)+(p-z).
```

Suku pertama berada di $W^\perp$; suku kedua berada di $W$. Keduanya ortogonal. Maka Pythagoras menghasilkan

```math
\|b-z\|^2
=\|b-p\|^2+\|p-z\|^2.
```

Suku terakhir tidak negatif. Jadi

```math
\|b-z\|\ge\|b-p\|.
```

Kesamaan terjadi tepat apabila $\|p-z\|^2=0$, yaitu $z=p$. Maka $p$ adalah vektor di $W$ yang **secara tunggal** mempunyai jarak paling kecil ke $b$.

**Jarak** dari $b$ ke $W$ didefinisikan sebagai nilai minimum $\min_{z\in W}\|b-z\|$. Karena kita telah menemukan titik yang mencapai nilai tersebut,

```math
d(b,W)=\|b-\operatorname{proj}_W b\|.
```

Pada contoh sebelumnya, jaraknya adalah

```math
\|r\|=\sqrt{3\left(\frac53\right)^2}
=\frac{5}{\sqrt3}.
```

Jika $b\in W$, proyeksinya sendiri dan jaraknya nol. Jika $W=\{0\}$, proyeksi $b$ adalah nol dan jaraknya $\|b\|$. Jika $W=\mathbb R^n$, proyeksi adalah $b$ untuk setiap $b$; residual selalu nol.

### Matriks proyeksi dari basis ortonormal

Jika $U=[\,u_1\ \cdots\ u_p\,]$ berukuran $n\times p$ mempunyai kolom-kolom basis ortonormal $W$, maka $U^TU=I_p$. Vektor $U^Tb$ memuat semua produk titik $u_i\cdot b$.

Dengan mengalikan kembali oleh $U$, kita memperoleh

```math
p=UU^Tb.
```

Matriks proyeksi ialah $P=UU^T$. Periksa

```math
P^T=P,\qquad
P^2=UU^TUU^T=UI_pU^T=P.
```

Simetri dan sifat **idempoten** (*idempotent*, dari Latin *idem*, sama, dan *potens*, berdaya) $P^2=P$ konsisten dengan fakta bahwa memproyeksikan sesuatu yang telah berada di $W$ mengembalikan vektor itu sendiri.

Untuk basis ortogonal yang tidak dinormalisasi, bentuk koefisien memuat penyebut $\|v_i\|^2$. Jika matriks kolom $V_0=[\,v_1\ \cdots\ v_p\,]$, maka matriks proyeksi dapat ditulis $V_0D^{-1}V_0^T$, dengan $D=\operatorname{diag}(\|v_1\|^2,\ldots,\|v_p\|^2)$; semua penyebut positif karena anggota basis bukan nol.

Jangan menerapkan $UU^T$ pada kolom-kolom sembarang yang hanya bebas linear. Rumus sederhana tersebut membutuhkan kolom ortonormal. Untuk basis tidak ortogonal, metode persamaan normal pada bagian selanjutnya akan memberi formula yang sesuai.

**Dasar pengetahuan.** Keberadaan proyeksi dibuktikan dengan konstruksi dari basis ortogonal; ketunggalan berasal dari definit positif. Minimum jarak adalah akibat persamaan Pythagoras untuk setiap alternatif $z\in W$, bukan sekadar pemeriksaan beberapa titik.

## 6. Latihan bertingkat

### Produk titik, norma, dan sudut

1. Hitung produk titik $(2,-1,3)^T\cdot(4,0,-2)^T$.
2. Hitung norma $(1,-2,2)^T$.
3. Hitung norma $-4(2,1,-2)^T$.
4. Apakah $(1,3,2)^T$ ortogonal terhadap $(2,0,-1)^T$?
5. Apakah vektor nol ortogonal terhadap semua vektor? Apakah sudut dengannya terdefinisi?
6. Cari cosinus sudut antara $(1,1)^T$ dan $(1,-1)^T$.
7. Cari sudut vektor antara $(1,0)^T$ dan $(-1,-1)^T$, serta sudut antara garis yang mereka bentang.
8. Normalisasikan $(3,0,4)^T$.
9. Jika $u=(1,0)^T$ dan $b=(-5,2)^T$, tentukan komponen bertanda $u\cdot b$ dan panjang proyeksi.
10. Hitung proyeksi $(2,5)^T$ pada garis yang dibentang oleh $(3,0)^T$.

### Identitas produk dalam dan ketaksamaan

11. Untuk $x=(1,2)^T$, $y=(3,-1)^T$, $z=(-2,4)^T$, hitung $(2x-y)\cdot3z$ dengan menghitung vektornya terlebih dahulu.
12. Buktikan $(x+y)\cdot z=x\cdot z+y\cdot z$ melalui penjumlahan entri.
13. Buktikan $\|cx\|=\lvert c\rvert\|x\|$.
14. Untuk $A=\begin{pmatrix}2&0\\1&-1\\0&3\end{pmatrix}$, $x=(1,2)^T$, $y=(3,4,-1)^T$, hitung kedua ruas identitas $(Ax)\cdot y=x\cdot A^Ty$.
15. Dengan $A$ dari nomor 14, hitung $(Ae_2)\cdot e_3$.
16. Verifikasi Cauchy–Schwarz bagi $x=(1,2)^T$ dan $y=(3,4)^T$. Apakah kesamaan terjadi?
17. Verifikasi Cauchy–Schwarz bagi $x=(2,-1)^T$ dan $y=(-6,3)^T$. Apakah kesamaan terjadi?
18. Jelaskan mengapa Cauchy–Schwarz berlaku juga jika $x=0$.
19. Buktikan kembali Cauchy–Schwarz menggunakan $0\le\|y-tx\|^2$ dan pilihan $t$ yang tepat.
20. Mengapa kita harus menangani kasus $x=0$ secara terpisah ketika menggunakan bukti diskriminan?
21. Jika $\|x\|=5$, $\|y\|=2$, dan $x\cdot y=-3$, hitung $\|x+y\|$ serta $\|x-y\|$.
22. Buktikan identitas $(x+y)\cdot(x-y)=\|x\|^2-\|y\|^2$.
23. Pada jajargenjang tidak degenerat, mengapa diagonal ortogonal ekuivalen dengan belah ketupat?
24. Buktikan ketaksamaan segitiga menggunakan Cauchy–Schwarz dan sebutkan syarat kesamaan.
25. Cari kosinus arah untuk $x=(-2,2,1)^T$, lalu periksa jumlah kuadratnya.

### Proyeksi garis dan basis ortogonal

26. Hitung proyeksi $b=(4,2,2)^T$ pada $a=(1,1,0)^T$ dan residualnya.
27. Hitung proyeksi $b=(3,2,1)^T$ pada $a=(2,-3,0)^T$.
28. Jika $a=(1,1)^T$, $b=(-2,-4)^T$, apakah $\operatorname{proj}_{-3a}b$ berbeda dari $\operatorname{proj}_ab$?
29. Buktikan $\|\operatorname{proj}_ab\|\le\|b\|$ melalui Pythagoras.
30. Berikan noncontoh pernyataan $\|\operatorname{proj}_ab\|\le\|a\|$.
31. Uji ortogonalitas keluarga $v_1=(2,1,0)^T,v_2=(-1,2,0)^T,v_3=(0,0,3)^T$ dan temukan keluarga ortonormal.
32. Jelaskan apakah daftar $(e_1,0)$ ortogonal dan bebas linear.
33. Buktikan keluarga ortogonal tidak boleh berisi lebih dari $n$ vektor bukan nol di $\mathbb R^n$.
34. Untuk basis ortogonal $(v_1,v_2)$ dengan $v_1=(2,1)^T$, $v_2=(-1,2)^T$, cari koordinat $w=(3,4)^T$.
35. Ubah koordinat nomor 34 menjadi koordinat dalam basis ortonormal yang diperoleh dengan normalisasi.
36. Untuk basis ortonormal $u_1=(1,1)^T/\sqrt2$, $u_2=(-1,1)^T/\sqrt2$, cari koordinat $e_1$.
37. Jika $w=2u_1-3u_2+4u_3$ dengan $(u_i)$ ortonormal, hitung $\|w\|$.
38. Buktikan bahwa untuk basis ortogonal yang tidak dinormalisasi, panjang kuadrat kombinasi $\sum_i c_iv_i$ adalah $\sum_i c_i^2\|v_i\|^2$.

### Proyeksi subruang

39. Untuk $W=\operatorname{span}\{(1,1,0)^T,(0,0,1)^T\}$, hitung proyeksi $b=(4,0,3)^T$ dan residualnya.
40. Dengan $W$ nomor 39, cari jarak $b$ ke $W$.
41. Untuk $W=\operatorname{span}\{(1,0,1)^T,(0,2,0)^T\}$, hitung proyeksi $b=(1,4,-1)^T$.
42. Apakah $b=(2,3,2)^T$ berada di dalam $W$ nomor 41? Jelaskan melalui proyeksi.
43. Verifikasi bahwa $u_1=(1,0,1,0)^T/\sqrt2$ dan $u_2=(0,1,0,-1)^T/\sqrt2$ ortonormal. Proyeksikan $(4,2,0,0)^T$ ke bentangannya.
44. Buktikan bahwa jika $p,q$ merupakan dua proyeksi ortogonal dari $b$ ke subruang yang sama, maka $p=q$.
45. Buktikan bahwa $p=\operatorname{proj}_W b$ adalah hasil minimisasi $\|b-z\|$ untuk $z\in W$ dan tentukan syarat kesamaan.
46. Jika $U$ mempunyai kolom ortonormal, buktikan $P=UU^T$ memenuhi $P^2=P$ dan $P^T=P$.

## 7. Pembahasan latihan

1. $2(4)+(-1)0+3(-2)=2$.
2. $\sqrt{1+4+4}=3$.
3. Norma $(2,1,-2)^T$ adalah 3; skala $-4$ memberi norma $4(3)=12$.
4. Ya. Produk titik $1(2)+3(0)+2(-1)=0$.
5. Ya, produk titik dengan vektor nol selalu nol. Namun sudut tidak terdefinisi karena penyebut norma nol.
6. Produk titik nol; norma masing-masing $\sqrt2$. Cosinus 0, sudut $\pi/2$.
7. Cosinus $-1/\sqrt2$, sudut vektor $3\pi/4$; sudut garis $\pi/4$.
8. Norma 5. Hasil normalisasi $(3/5,0,4/5)^T$.
9. Komponen bertanda $-5$, proyeksi $(-5,0)^T$, panjang 5.
10. Produk titik 6 dan norma kuadrat 9. Proyeksi $(6/9)(3,0)^T=(2,0)^T$.
11. $2x-y=(-1,5)^T$, $3z=(-6,12)^T$. Produk titik $6+60=66$.
12. $\sum_i(x_i+y_i)z_i=\sum_i x_iz_i+\sum_i y_iz_i$, tepat definisi produk titik ruas kanan.
13. $\|cx\|=\sqrt{\sum_i c^2x_i^2}=\sqrt{c^2}\sqrt{\sum_i x_i^2}=\lvert c\rvert\|x\|$.
14. $Ax=(2,-1,6)^T$ dan $(Ax)\cdot y=6-4-6=-4$. $A^Ty=(10,-7)^T$ dan $x\cdot A^Ty=10-14=-4$.
15. $Ae_2=(0,-1,3)^T$. Produk titik dengan $e_3$ adalah 3, entri $a_{32}$.
16. Produk titik 11, hasil kali norma $5\sqrt5$. Kuadrat masing-masing 121 dan 125, jadi $11\lt 5\sqrt5$. Tidak ada kesamaan karena vektor tidak bergantung linear.
17. Produk titik $-15$, norma $\sqrt5$ dan $3\sqrt5$. Nilai mutlak produk titik 15 sama dengan hasil kali norma; $y=-3x$.
18. Jika $x=0$, $x\cdot y=0$ dan $\|x\|\|y\|=0$.
19. Jika $x\ne0$, ambil $t=(x\cdot y)/\|x\|^2$. Perluas norma kuadrat untuk memperoleh $0\le\|y\|^2-(x\cdot y)^2/\|x\|^2$. Kalikan penyebut positif dan ambil akar. Kasus nol dipenuhi secara langsung.
20. Saat $x=0$, koefisien kuadrat $\|x\|^2$ nol sehingga polinomial bukan polinomial kuadrat. Argumen akar/diskriminan kuadrat tidak berlaku seperti biasa.
21. $\|x+y\|^2=25+4-6=23$, $\|x-y\|^2=25+4+6=35$. Norma masing-masing $\sqrt{23}$ dan $\sqrt{35}$.
22. Perluas produk dan gunakan $x\cdot y=y\cdot x$. Kedua suku silang lenyap, menyisakan kuadrat norma pertama dikurangi kedua.
23. Diagonal ditulis $x+y,x-y$ hingga tanda. Mereka ortogonal tepat saat $\|x\|^2-\|y\|^2=0$. Ini ekuivalen dengan kedua panjang sisi sama, yaitu belah ketupat untuk bangun tidak degenerat.
24. Dari Cauchy–Schwarz, $\|x+y\|^2\le(\|x\|+\|y\|)^2$. Ambil akar tidak negatif. Kesamaan jika salah satu nol atau kedua vektor bukan nol searah.
25. Norma $3$. Kosinus arah $(-2/3,2/3,1/3)$; jumlah kuadrat $4/9+4/9+1/9=1$.
26. Produk titik 6, norma kuadrat $a$ adalah 2, proyeksi $p=3a=(3,3,0)^T$. Residual $(1,-1,2)^T$; produk dengan $a$ nol.
27. Produk titik $6-6=0$, sehingga proyeksi nol.
28. Sama. Penskalaan arah oleh skalar tak nol tidak mengubah garis maupun rumus proyeksi. Dalam contoh, kedua proyeksi $(-3,-3)^T$.
29. Karena $p=\operatorname{proj}_ab$ dan $b-p$ ortogonal, $\|b\|^2=\|p\|^2+\|b-p\|^2\ge\|p\|^2$. Ambil akar.
30. Misalnya $a=(1,0)^T$, $b=(5,0)^T$. Proyeksi adalah $b$, panjang 5, lebih besar dari panjang $a=1$.
31. $v_1\cdot v_2=-2+2=0$ dan kedua produk dengan $v_3$ nol. Norma $\sqrt5,\sqrt5,3$. Ortonormalisasi menghasilkan $(2,1,0)^T/\sqrt5$, $(-1,2,0)^T/\sqrt5$, dan $(0,0,1)^T$.
32. Ortogonal karena $e_1\cdot0=0$, tetapi tidak bebas linear karena vektor nol berada dalam daftar.
33. Teorema kebebasan menyatakan semua anggota bukan nol dari keluarga ortogonal bebas linear. Di $\mathbb R^n$ tidak mungkin ada lebih dari $n$ vektor bebas linear.
34. $w\cdot v_1=10$, $w\cdot v_2=5$, norma kuadrat keduanya 5. Jadi koordinat $(2,1)^T$.
35. Karena $v_i=\sqrt5u_i$, koordinat terhadap $(u_i)$ adalah $(2\sqrt5,\sqrt5)^T$.
36. $e_1\cdot u_1=1/\sqrt2$ dan $e_1\cdot u_2=-1/\sqrt2$. Jadi koordinat $(1/\sqrt2,-1/\sqrt2)^T$.
37. Norma kuadrat $4+9+16=29$, sehingga norma $\sqrt{29}$.
38. Perluas produk dalam kombinasi dengan dirinya sendiri. Semua produk silang nol dan suku diagonal menjadi $c_i^2(v_i\cdot v_i)$.
39. Koefisien terhadap $(1,1,0)^T$ adalah $4/2=2$, dan terhadap $(0,0,1)^T$ ialah 3. Proyeksi $p=(2,2,3)^T$. Residual $(2,-2,0)^T$.
40. Jarak adalah norma residual: $\sqrt{4+4}=2\sqrt2$.
41. Koefisien pertama $(1-1)/2=0$, koefisien kedua $8/4=2$. Proyeksi $p=(0,4,0)^T$.
42. Ya. Koefisien pertama $(2+2)/2=2$, koefisien kedua $6/4=3/2$. Proyeksinya $2(1,0,1)^T+(3/2)(0,2,0)^T=b$.
43. Masing-masing bernorma satu dan produk titik nol. Koefisien pertama $4/\sqrt2$, kedua $2/\sqrt2$. Proyeksi $(2,1,2,-1)^T$.
44. Selisih $p-q$ berada di $W$ dan juga $W^\perp$, karena selisih residual ortogonal tetap ortogonal. Maka $(p-q)\cdot(p-q)=0$, sehingga $p=q$.
45. Untuk $z\in W$, tulis $b-z=(b-p)+(p-z)$. Kedua suku ortogonal. Oleh Pythagoras, $\|b-z\|^2=\|b-p\|^2+\|p-z\|^2$. Nilai pertama minimal dan kesamaan terjadi tepat jika $z=p$.
46. $U^TU=I$ karena kolom ortonormal. Maka $P^2=UU^TUU^T=UU^T=P$ dan $P^T=(UU^T)^T=UU^T=P$.

## 8. Evaluasi mandiri

E1. Untuk $x=(1,-2,2)^T$, $y=(3,1,-1)^T$, hitung produk titik, kedua norma, dan cosinus sudut. Tentukan apakah sudutnya lancip, siku-siku, atau tumpul.

E2. Untuk $a=(2,1)^T$, $b=(-3,-4)^T$, tentukan komponen skalar bertanda sepanjang $a/\|a\|$, panjang proyeksi, vektor proyeksi, dan residual. Periksa ortogonalitas residual.

E3. Buktikan identitas transpos $(Ax)\cdot y=x\cdot(A^Ty)$ untuk $A$ berukuran $m\times n$, dengan menyebutkan ruang kedua vektor.

E4. Buktikan Cauchy–Schwarz tanpa memakai definisi sudut. Jelaskan lengkap kapan kesamaan terjadi.

E5. Jika $\|x\|=3,\|y\|=4$, dan $x\cdot y=2$, tentukan kedua norma $\|x+y\|,\|x-y\|$. Periksa identitas jajargenjang.

E6. Ambil $x=(1,-2,-2)^T$. Temukan ketiga kosinus arah dan buktikan bahwa kuadratnya berjumlah satu.

E7. Uji apakah $v_1=(2,1,-2)^T$ dan $v_2=(1,0,1)^T$ dapat dijadikan basis ortogonal dari bentangannya. Normalisasikan mereka dan tentukan koordinat $w=(4,1,0)^T$ terhadap kedua jenis basis.

E8. Untuk $W=\operatorname{span}\{(1,0,1)^T,(0,1,0)^T\}$ dan $b=(5,3,1)^T$, tentukan proyeksi, residual, dan jarak dari $b$ ke $W$. Periksa syarat residual ortogonal terhadap basis.

E9. Buktikan bahwa proyeksi tidak berubah jika arah $a$ diganti dengan $ca$ untuk sembarang $c\ne0$. Apakah komponen skalar bertanda sepanjang vektor satuan baru selalu sama?

E10. Andaikan $W$ mempunyai basis ortonormal $(u_1,\ldots,u_p)$ dan $U=[\,u_1\ \cdots\ u_p\,]$. Buktikan bahwa $UU^Tb$ adalah satu-satunya vektor di $W$ yang paling dekat dengan $b$.

## 9. Pembahasan evaluasi

E1. Produk titik $3-2-2=-1$; norma $x=3$, norma $y=\sqrt{11}$. Cosinus sudut $-1/(3\sqrt{11})$ negatif, jadi sudut tumpul.

E2. Norma $a=\sqrt5$, produk titik $a\cdot b=-10$. Komponen bertanda $-10/\sqrt5=-2\sqrt5$, panjang proyeksi $2\sqrt5$. Proyeksi $p=(-10/5)(2,1)^T=(-4,-2)^T$. Residual $r=b-p=(1,-2)^T$ dan $a\cdot r=2-2=0$.

E3. Jika $x\in\mathbb R^n$ dan $y\in\mathbb R^m$, maka $Ax,y$ berada di $\mathbb R^m$, sementara $x,A^Ty$ di $\mathbb R^n$. Hitung $(Ax)^Ty=x^TA^Ty=x^T(A^Ty)$.

E4. Jika $x=0$, kesamaan otomatis. Untuk $x\ne0$, pilih $t=(x\cdot y)/\|x\|^2$. Definit positif memberi

```math
0\le\|y-tx\|^2=\|y\|^2-\frac{(x\cdot y)^2}{\|x\|^2}.
```

Kalikan dengan $\|x\|^2\gt 0$, lalu ambil akar tidak negatif. Kesamaan berlaku tepat ketika $y-tx=0$ atau $x=0$. Jadi kedua vektor tergantung linear, termasuk salah satu vektor nol.

E5. $\|x+y\|^2=9+16+4=29$, $\|x-y\|^2=9+16-4=21$. Norma $\sqrt{29}$ dan $\sqrt{21}$. Jumlah kuadrat $29+21=50=2(9)+2(16)$.

E6. Norma $x=3$. Kosinus arah $(1/3,-2/3,-2/3)$. Jumlah kuadrat $1/9+4/9+4/9=1$, sesuai Pythagoras pada komponen normalisasi.

E7. Produk titik $2+0-2=0$, keduanya bukan nol, sehingga merupakan basis ortogonal dari bentangan. Norma 3 dan $\sqrt2$, sehingga basis ortonormal $(v_1/3,v_2/\sqrt2)$.

Koordinat ortogonal:

```math
c_1=(8+1)/9=1,\qquad c_2=(4+0)/2=2.
```

Memang $v_1+2v_2=w$, sehingga $w$ berada di bentangan. Koordinat ortonormal $(3,2\sqrt2)^T$.

E8. Koefisien proyeksi pertama $(5+1)/2=3$, koefisien kedua 3. Maka $p=(3,3,3)^T$ dan $r=(2,0,-2)^T$. Produk titik residual dengan basis pertama $2-2=0$, dengan basis kedua 0. Jarak $\|r\|=\sqrt8=2\sqrt2$.

E9. Untuk $c\ne0$,

```math
\frac{(ca)\cdot b}{\|ca\|^2}(ca)
=\frac{c^2(a\cdot b)a}{c^2\|a\|^2}
=\frac{a\cdot b}{\|a\|^2}a.
```

Vektor satuan baru adalah $(c/\lvert c\rvert)(a/\|a\|)$. Karena itu komponen skalar bertanda sama ketika $c\gt 0$ dan berlawanan tanda ketika $c\lt 0$ (kecuali komponen semula nol).

E10. $UU^Tb$ merupakan kombinasi linear anggota basis sehingga berada di $W$. Residual $r=b-UU^Tb$ memenuhi $U^Tr=U^Tb-U^TUU^Tb=0$, karena $U^TU=I$. Jadi residual ortogonal terhadap setiap basis dan seluruh $W$. Untuk setiap $z\in W$,

```math
\|b-z\|^2=\|r\|^2+\|UU^Tb-z\|^2\ge\|r\|^2.
```

Kesamaan hanya ketika $z=UU^Tb$. Maka titik terdekat ada dan unik.

## 10. Gerbang penguasaan dan kredit

Anda siap melanjutkan ketika mampu menghitung produk titik dan norma dalam dimensi sembarang; membedakan sudut vektor dan sudut garis, komponen proyeksi bertanda dan panjangnya; membuktikan Cauchy–Schwarz beserta syarat kesamaan; dan memakai ortogonalitas untuk menurunkan Pythagoras serta rumus koordinat basis.

Untuk proyeksi subruang, pastikan Anda dapat menunjukkan dua hal: kandidat proyeksi berada dalam subruang dan residualnya ortogonal terhadap semua anggota basis. Jika salah satu belum diperiksa, Anda belum membuktikan bahwa hasil tersebut benar-benar proyeksi.

**Sumber utama.** Philip Korman, *Lectures on Linear Algebra and Its Applications*, manuskrip pengguna 15 Agustus 2023 (R5a), §5.1 hlm. cetak 129–133: produk dalam, norma, sudut, identitas transpos, proyeksi, Cauchy–Schwarz, Pythagoras, kosinus arah, serta keluarga latihan 1–10. §5.2 hlm. 134–137 dan latihan terkait hlm. 141–142: keluarga ortogonal/ortonormal, kebebasan, rumus koordinat, proyeksi subruang, ortogonalitas terhadap basis, dan jarak minimum. Hlm. 138–143 juga diperiksa untuk batas materi komplemen ortogonal, Fredholm, Gramian dan kuadrat terkecil; pembuktian lengkap materi-materi tersebut disusun pada bagian lanjutan.

Koreksi istilah hlm. 129: $\|b\|\cos\theta$ ialah komponen bertanda, bukan panjang proyeksi tanpa nilai mutlak. Sudut dan proyeksi memerlukan vektor arah bukan nol. Bukti Cauchy–Schwarz hlm. 132 diperjelas dengan membedakan kasus nol, akar berbeda versus akar ganda, dan syarat kesamaan. Pada latihan mengenai sudut lancip, sudut antara garis dibedakan dari sudut vektor konvensional pada $[0,\pi]$. Bukti serta latihan baru disusun secara orisinal berdasarkan struktur sumber.
