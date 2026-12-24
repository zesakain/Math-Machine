# Bab PC 9.1 D — Kurva parametrik, beberapa variabel, dan pemetaan proyektif

> **Pertanyaan utama:** jika kurva merupakan kumpulan titik, bagaimana kita mencatat arah penelusuran, dan bagaimana kita mengubah koordinat tanpa kehilangan informasi tentang domain?

Di PC 9 A–C, kita mendeskripsikan konik dan kurva polar melalui persamaan atau lokus. Persamaan dapat menjawab pertanyaan apakah sebuah titik berada pada kurva. Namun, persamaan itu belum tentu menjawab kapan suatu titik dicapai, bagaimana kurva ditelusuri, atau berapa kali suatu titik dikunjungi.

Kita akan membedakan jejak geometris dari pemetaan itu sendiri. Kita juga memperluas pengertian fungsi ke beberapa variabel, kemudian menyelidiki transformasi proyektif dan inversi lingkaran. Semua langkah tetap memakai geometri, aljabar, dan konsep pemetaan yang telah dikembangkan.

## 1. Kurva sebagai citra pemetaan

**Parameter** adalah peubah yang mengatur posisi pada kurva; dari Yunani *para* (di samping) dan *metron* (ukuran). **Parametrisasi** memberikan koordinat titik sebagai fungsi parameter.

Misalkan I adalah sebuah interval real dan

```math
\gamma:I\to\mathbb R^2,\qquad
\gamma(t)=(x(t),y(t)).
```

Satu nilai t menghasilkan tepat satu pasangan koordinat. Himpunan seluruh hasilnya

```math
\gamma(I)=\{\gamma(t):t\in I\}
```

disebut citra pemetaan. Untuk kurva, kita menyebut himpunan titik ini jejak atau lintasan geometris.

Jejak dan pemetaan tidak selalu dapat dipertukarkan. Dua aturan waktu berbeda dapat menghasilkan himpunan titik yang persis sama.

### 1.1 Garis, sinar, ruas

Pilih titik awal P=(2,-1) dan vektor arah A=(3,4). Aturan

```math
\gamma(t)=P+tA=(2+3t,-1+4t)
```

memberi titik pada garis melalui P berarah A.

Jika $I=\mathbb R$, seluruh garis tercapai. Jika $I=[0,\infty)$, hanya sinar dari P ke arah A. Jika $I=[0,1]$, jejaknya ruas yang berujung P dan P+A=(5,3).

Persamaan garis tanpa batas parameter dapat diperoleh dengan menghapus t:

```math
t=\frac{x-2}{3},\qquad
y=-1+\frac43(x-2).
```

Untuk parameter $0\le t\le1$, tambahkan syarat $2\le x\le5$. Tanpa syarat ini kita secara tidak sengaja memperluas jejak menjadi seluruh garis.

Jika A=0, semua t menghasilkan P. Pemetaan konstan ini tidak menelusuri sebuah garis. Pada interval yang hanya memuat satu parameter, jejaknya juga hanya satu titik.

### 1.2 Elips dan orientasi

Perhatikan

```math
\gamma(t)=(5\cos t,3\sin t),
\qquad 0\le t\le2\pi.
```

Setiap titik hasil memenuhi

```math
\frac{x^2}{25}+\frac{y^2}{9}=1.
```

Ini diperoleh dari identitas kuadrat trigonometri.

Arah sebaliknya juga perlu dibuktikan. Jika sebuah titik memenuhi persamaan elips, koordinat $(x/5,y/3)$ berada pada lingkaran satuan. Ada sudut t sehingga kosinus dan sinusnya tepat kedua koordinat itu; maka titik berada pada citra $\gamma$.

Jejaknya seluruh elips. Pada t=0 titik mulai di (5,0), lalu melalui (0,3),(-5,0),(0,-3), dan kembali ke (5,0).

Pemetaan yang memakai t antara 0 dan $4\pi$ melewati elips dua kali. Pemetaan $\widetilde\gamma(t)=(5\cos t,-3\sin t)$ untuk satu putaran mempunyai citra sama, tetapi arah berlawanan.

Jika hanya interval $[0,\pi/2]$ diberikan, jejaknya seperempat elips di kuadran I.

### 1.3 Hapus parameter secara hati-hati

Misalkan

```math
\gamma(t)=(t^2,t^3),\qquad t\in\mathbb R.
```

Setiap titik hasil memenuhi

```math
y^2=x^3.
```

Untuk membuktikan arah sebaliknya, biarkan titik (x,y) memenuhi persamaan. Karena $y^2\ge0$, harus $x\ge0$. Jika x=0, y=0 dan pilih t=0. Jika x>0, pilih $t=y/x$. Maka

```math
t^2=\frac{y^2}{x^2}=x,
\qquad t^3=t\cdot t^2=y.
```

Jadi seluruh lokus $y^2=x^3$ memang citra $\gamma$.

Apabila kita membatasi t≥0, citra hanya bagian y≥0 dari lokus tersebut. Jika kita menggunakan interval $[-1,1]$, tambahkan batas $0\le x\le1$ dan pencocokan tanda y.

Contoh lain:

```math
\rho(t)=(t^4,t^8),\qquad t\in\mathbb R.
```

Semua hasil memenuhi $y=x^2$ dan $x\ge0$. Untuk setiap x≥0, ada t real dengan $t^4=x$. Maka jejaknya hanya bagian kanan parabola. Menulis $y=x^2$ tanpa syarat x≥0 akan menambah titik yang tidak dicapai.

### 1.4 Arah, pengulangan, dan parameter baru

Ambil dua pemetaan dari interval yang sama $[0,1]$:

```math
\alpha(t)=(t,2t),\qquad
\beta(t)=(t^2,2t^2).
```

Karena $t^2$ mengambil semua nilai di [0,1], jejaknya ruas sama. Keduanya berawal di (0,0) dan berakhir di (1,2). Namun, pada t=1/2, posisi $\alpha$ adalah (1/2,1) sementara posisi $\beta$ adalah (1/4,1/2).

Dengan demikian aturan parameter berbeda, meskipun lintasan dan arah sama.

Definisikan

```math
\eta(t)=\alpha(1-t).
```

Jejak tetap sama, sekarang arah terbalik. Jika kita memakai fungsi parameter $h(t)$ yang naik lalu turun, titik dapat dikunjungi ulang. Ini adalah gagasan **reparametrisasi**: menuliskan pemetaan yang sama atau citra sama dengan aturan parameter baru, dengan perhatian khusus pada domain dan cara penelusuran.

Pemetaan berparameter tidak otomatis injektif. Contoh lingkaran kembali ke titik awal pada akhir putaran. Pada parameter satu putaran dengan interval $[0,2\pi)$, justru setiap titik lingkaran dicapai tepat sekali.

## 2. Waktu, perpindahan dan laju rata-rata

Jika t mewakili waktu, koordinat menggambarkan posisi. **Perpindahan** antara dua waktu adalah vektor selisih posisi.

```math
\Delta P=\gamma(t_2)-\gamma(t_1).
```

Kecepatan rata-rata berbentuk vektor

```math
\overline v=\frac{\gamma(t_2)-\gamma(t_1)}{t_2-t_1},
\qquad t_2>t_1.
```

Magnitudo vektor tersebut adalah jarak lurus antara posisi awal dan akhir dibagi selang waktu. Ini berbeda dari panjang perjalanan di sepanjang lintasan dibagi waktu. Yang kedua disebut kelajuan rata-rata.

Sebagai contoh, sebuah demonstrasi ideal titik bergerak menurut

```math
\gamma(t)=(3t,12-t^2),
\qquad 0\le t\le\sqrt{12}.
```

Satuan posisi meter; t dalam detik. Kita tidak menyatakan bahwa rumus ini berasal dari dinamika tertentu; ia diberikan sebagai aturan gerak untuk belajar membaca parameter.

Pada t=1, posisi (3,11); pada t=3, posisi (9,3). Perpindahan (6,-8) meter, sehingga vektor rata-rata (3,-4) meter per detik, dan magnitudonya 5 meter per detik.

Jejak memenuhi $y=12-x^2/9$ dengan $0\le x\le3\sqrt{12}$. Tanpa batas ini kita tidak dapat menyimpulkan semua titik parabola dikunjungi.

Pada lintasan berulang, perpindahan bisa nol meskipun panjang lintasan positif. Sebuah putaran lingkaran berjari-jari r total panjangnya $2\pi r$. Jika dilalui dalam durasi T, kelajuan rata-rata $2\pi r/T$, sedangkan vektor kecepatan rata-rata nol.

Laju sesaat membutuhkan analisis perubahan dalam selang yang semakin kecil. Kita belum memperkenalkan turunan, sehingga tidak akan mengklaim rumus kecepatan sesaat berdasarkan pembagian langsung oleh selang nol.

## 3. Pemetaan dengan beberapa variabel

Sebuah pemetaan umum dapat menerima satu angka, pasangan, atau lebih banyak koordinat. Dalam notasi,

```math
F:D\subseteq\mathbb R^n\to\mathbb R^m.
```

Di sini n adalah jumlah koordinat input, dan m jumlah koordinat keluaran. Bila m=1, keluaran disebut skalar. Bila m>1, keluaran terdiri dari beberapa koordinat.

Kata skalar berhubungan dengan Latin *scala*, tangga atau skala. Dalam konteks ini, skalar berarti satu nilai bilangan, bukan vektor berkomponen beberapa.

Misalkan

```math
F(x,y)=\sqrt{9-x^2-y^2}.
```

Dua input menentukan tepat satu keluaran, dengan syarat bagian dalam akar tidak negatif. Domain adalah cakram tertutup $x^2+y^2\le9$. Citra $[0,3]$, sebab jarak dari asal dapat mengambil semua nilai antara 0 dan 3. Contohnya, $F(0,0)=3$ dan $F(3,0)=0$.

### 3.1 Grafik, irisan, dan himpunan level

Grafik fungsi skalar dua variabel ialah himpunan titik dalam ruang tiga dimensi:

```math
G_F=\{(x,y,z):(x,y)\in D,\ z=F(x,y)\}.
```

Untuk fungsi di atas, grafik merupakan setengah permukaan bola, bukan seluruh bola:

```math
x^2+y^2+z^2=9,\qquad z\ge0.
```

Syarat z≥0 menjaga arah sebaliknya.

Sebaliknya, sebuah **himpunan level** (*level set*) pada nilai tetap c didefinisikan sebagai

```math
L_c=\{(x,y)\in D:F(x,y)=c\}.
```

Pada contoh F, bila $0<c<3$, level adalah lingkaran $x^2+y^2=9-c^2$. Jika c=3, level hanya asal; jika c=0, lingkaran radius 3. Untuk c<0 atau c>3, level kosong.

Jangan mencampur himpunan level dengan grafik. Level ini berada dalam ruang input dua dimensi; grafik berada dalam ruang tiga dimensi. Irisan grafik pada bidang z=c dapat diproyeksikan ke level dalam domain.

Untuk fungsi dari $\mathbb R^3$ ke real, grafik umumnya berada dalam $\mathbb R^4$ (tiga input dan satu keluaran). Kita dapat memvisualisasikan level dalam $\mathbb R^3$. R3 Pendahuluan 1 memberi contoh fungsi beberapa variabel dan perluasan koordinat; kita membedakan dengan tegas ruang input dari ruang grafik.

### 3.2 Level yang tidak selalu lingkaran

Misalkan $H(x,y)=xy$. Pada c=0, level memenuhi xy=0. Jadi gabungan dua sumbu. Pada c=4, level ialah hiperbola $y=4/x$, dengan x taknol. Pada c=-4, cabang terletak pada dua kuadran yang berbeda.

Untuk fungsi $K(x,y,z)=x^2+2y^2+z^2$, level c=8 adalah permukaan elipsoid dalam ruang input tiga dimensi. Level c=0 hanya (0,0,0). Level negatif kosong.

Contoh domain bukan seluruh bidang:

```math
J(x,y)=\frac{x+y}{x-y}.
```

Domain melarang garis x=y. Level untuk c memberi $(1-c)x+(1+c)y=0$ dengan syarat x≠y. Ketika c=1, level y=0 tanpa titik asal; ketika c=-1, level x=0 tanpa titik asal. Tidak boleh mengembalikan asal hanya karena persamaan linear level dipenuhi.

### 3.3 Pembatasan ke lintasan

Untuk mengetahui nilai F sepanjang suatu kurva $\gamma$, bentuk komposisi $F\circ\gamma$. Masukan parameter sah jika titik kurva berada pada domain F.

Misalkan $H(x,y)=x^2+y^2$. Sepanjang $\gamma(t)=(3t,4t)$,

```math
H(\gamma(t))=25t^2.
```

Sepanjang $\rho(t)=(5\cos t,5\sin t)$,

```math
H(\rho(t))=25.
```

Kedua pemetaan menggunakan parameter satu dimensi, tetapi fungsi dua variabel mempunyai perilaku berbeda sepanjang lintasan yang berbeda.

Untuk soal lebih tajam, definisikan

```math
Q(x,y)=\frac{xy}{x^2+y^2},
\qquad (x,y)\ne(0,0).
```

Sepanjang garis y=mx, dengan x taknol, kita memperoleh

```math
Q(x,mx)=\frac{m}{1+m^2}.
```

Pada y=0 nilainya 0, pada y=x nilainya 1/2, pada y=-x nilainya -1/2. Jadi tidak ada satu nilai yang didekati sepanjang semua lintasan ke asal.

Namun, kesamaan nilai pada beberapa lintasan tidak otomatis membuktikan nilai pendekatan universal. Misalkan

```math
P(x,y)=\frac{x^2y}{x^4+y^2},
\qquad (x,y)\ne(0,0).
```

Sepanjang y=mx dengan x taknol,

```math
P(x,mx)=\frac{mx}{x^2+m^2}.
```

Jika m≠0, magnitudonya dapat dibuat kecil dengan x. Jika m=0, nilainya 0. Sepanjang vertikal x=0, hasil juga nol. Semua garis menuju asal memberi nilai pendekatan 0.

Tetapi di parabola y=x² untuk x taknol,

```math
P(x,x^2)=\frac{x^4}{2x^4}=\frac12.
```

Perbedaan ini menunjukkan bahaya memeriksa hanya garis. Bukti limit banyak variabel umum bukan materi Precalculus; yang kita tetapkan adalah penyangkal eksplisit untuk klaim universal.

## 4. Pemetaan bidang dan koordinat parameter

Dalam R1 §14.1, pemetaan bidang memperlihatkan bagaimana garis atau persegi panjang dapat berubah menjadi lingkaran, ruas radial, dan sektor.

Ambil pemetaan polar

```math
F(r,\theta)=(r\cos\theta,r\sin\theta).
```

Pada $r=R>0$ tetap, $\theta$ real penuh, citra lingkaran radius R. Pada $\theta=\theta_0$ tetap dan $r\ge0$, citra sinar arah $\theta_0$. Jika r dibolehkan negatif, citra menjadi seluruh garis dengan arah $\theta_0$ melalui asal.

Jika domain sumber adalah persegi panjang parameter

```math
1\le r\le3,\qquad
\frac\pi4\le\theta\le\frac{3\pi}4,
```

citranya potongan cincin pada kuadran I dan II, dibatasi dua busur radius 1 dan 3 serta dua ruas radial.

Jika r dimulai dari 0, sektor mencakup asal, tetapi semua nilai $\theta$ pada $r=0$ menghasilkan satu titik sama. Jika $\theta$ mencakup 0 sampai $2\pi$, citra cincin penuh, dan dua tepi sudut berimpit. Pada r>0 dan interval sudut setengah terbuka sepanjang $2\pi$, tiap titik mempunyai satu representasi di domain tersebut; pada r=0, keunikan gagal.

Bandingkan dengan pemetaan afin

```math
A(x,y)=(2x-y, x+3y).
```

Matriksnya mempunyai determinan 7, sehingga invers ada. Garis parameter P+tV dipetakan menjadi A(P)+tA(V). Karena V taknol dan A injektif, arah A(V) juga taknol. Ini menunjukkan pemetaan afin takdegenerat mengirim garis ke garis, dan mempertahankan parameter linier (meskipun panjang atau sudut dapat berubah).

Pemetaan nonlinier dapat mengubah garis ke kurva. Misalkan

```math
T(x,y)=(x,y+x^2).
```

Garis y=1 berubah menjadi parabola $Y=1+X^2$. Sebaliknya, $T^{-1}(X,Y)=(X,Y-X^2)$ terdefinisi di seluruh bidang; jadi perubahan geometri garis bukan berarti pemetaan tidak bisa dibalik.

## 5. Koordinat homogen dan transformasi proyektif bidang

Pada PC 5, kita memperkenalkan garis proyektif sebagai perluasan garis real dengan representasi homogen. Kini kita perluas ide itu ke bidang.

Kata *proyeksi* berkaitan dengan Latin *proicere*, melempar ke depan. Secara geometri, proyeksi dapat menggambarkan hubungan antara suatu objek dan bidang tempat bayangannya ditampilkan. Dalam geometri proyektif, kita menambahkan titik arah tak hingga sebagai **objek baru**, bukan sebagai bilangan real.

Definisikan titik proyektif

```math
[X:Y:Z],
```

yakni kelas triple real taknol. Triple dianggap mewakili titik sama jika berbeda hanya melalui perkalian dengan skalar taknol:

```math
[X:Y:Z]=[\lambda X:\lambda Y:\lambda Z]
\qquad(\lambda\ne0).
```

Jika Z≠0, kita memilih wakil Z=1 dan mendapatkan titik bidang biasa

```math
(x,y)=\left(\frac XZ,\frac YZ\right).
```

Jika Z=0, triple tetap sah asalkan X dan Y tidak sekaligus nol. Ia mewakili suatu arah pada garis tak hingga. Kita tidak membaginya dengan nol.

Contoh $[4:-6:2]=[2:-3:1]$ merupakan titik biasa (2,-3), sedangkan $[3:2:0]$ adalah titik proyektif tambahan.

### 5.1 Transformasi dengan matriks 3×3

Misalkan M matriks real 3×3 yang dapat dibalik. Pemetaan

```math
[X:Y:Z]\longmapsto[M(X,Y,Z)^{\mathsf T}]
```

terdefinisi pada setiap titik proyektif. Notasi ruas kanan berarti kelas homogen dari tiga komponen hasil matriks.

Ada dua alasan mengapa ini sah.

Pertama, M tidak mengirim vektor taknol ke vektor nol karena M memiliki invers. Kedua, mengganti wakil vektor v dengan $\lambda v$ mengubah $Mv$ menjadi $\lambda Mv$, yang masih mewakili titik sama.

Invers proyektif diberikan oleh matriks $M^{-1}$. Jika semua koefisien M dikalikan skalar taknol, pemetaan titik tetap sama.

Dalam koordinat biasa, matriks

```math
M=\begin{pmatrix}
a&b&c\\
d&e&f\\
g&h&i
\end{pmatrix}
```

menghasilkan

```math
(x,y)\longmapsto
\left(\frac{ax+by+c}{gx+hy+i},
\frac{dx+ey+f}{gx+hy+i}\right)
```

pada domain $gx+hy+i\ne0$. Jika penyebut nol, titik hasil berada di Z=0, bukan pada bidang real biasa.

Kita tidak perlu terlebih dahulu menguasai teori umum matriks untuk memahami representasi ini. Invertibilitas 3×3 akan diperdalam di Linear Algebra. Di sini kita memilih matriks dengan invers eksplisit dan memeriksa identitasnya secara langsung.

### 5.2 Contoh domain dan invers eksplisit

Ambil

```math
M=\begin{pmatrix}
1&0&0\\
0&1&0\\
1&0&1
\end{pmatrix}.
```

Hasilnya pada bidang biasa adalah

```math
F(x,y)=\left(\frac{x}{1+x},\frac{y}{1+x}\right),
\qquad x\ne-1.
```

Jika $(u,v)=F(x,y)$, dari $u=x/(1+x)$ kita memperoleh $x=u/(1-u)$, yang memerlukan u≠1. Dari v, $y=v(1+x)=v/(1-u)$.

Jadi

```math
F^{-1}(u,v)=\left(\frac{u}{1-u},\frac{v}{1-u}\right),
\qquad u\ne1.
```

Periksa komposisi: $1+x=1/(1-u)$ pada titik invers. Masukkan kembali menghasilkan (u,v). Domain asal ialah bidang tanpa garis x=-1; citra ialah bidang tanpa garis u=1. Kedua garis memiliki peran berbeda. Transformasi real biasa adalah bijeksi antara dua domain tersebut, bukan dari seluruh bidang ke seluruh bidang.

Dalam bidang proyektif, titik $[-1:y:1]$ dipetakan ke $[-1:y:0]$. Karena itu larangan real x=-1 tidak berarti tidak ada hasil dalam geometri yang diperluas.

### 5.3 Garis dan insidensi

Insidensi menyatakan hubungan suatu titik berada pada garis. Dalam koordinat homogen, sebuah garis dapat ditulis

```math
l_1X+l_2Y+l_3Z=0
```

dengan koefisien tidak semua nol. Jika v adalah wakil titik dan l vektor kolom koefisien, hubungan itu ditulis $l^{\mathsf T}v=0$.

Jika w=Mv, maka v=$M^{-1}w$. Jadi titik hasil memenuhi

```math
l^{\mathsf T}M^{-1}w=0.
```

Koefisien baru tetap tidak semua nol karena M dapat dibalik; dengan demikian garis berpeta ke garis. Hubungan titik-pada-garis terpelihara.

Garis paralel di bidang biasa berpotongan di satu titik arah pada perluasan proyektif: misalnya y=1 dan y=3 mempunyai persamaan homogen Y=Z dan Y=3Z. Kedua persamaan bersama-sama memaksa Z=Y=0. Triple taknol yang sah adalah [1:0:0], arah mendatar.

Transformasi proyektif tidak harus menjaga panjang, sudut, atau paralelisme dalam satu gambar afin. Inilah sebabnya kita tidak menyebutnya isometri atau pemetaan afin umum.

### 5.4 Contoh pemotongan domain di suatu garis

Dengan F dari contoh §5.2, ambil garis y=2x+3. Pada x≠-1, titik hasil memenuhi

```math
v=\frac{2x+3}{1+x}
=2u+3(1-u)=3-u.
```

Jadi citra real berada pada garis v=3-u. Namun u=1 hilang, sehingga titik (1,2) bukan bagian dari citra real tersebut. Dalam proyeksi yang diperluas, titik itu berkaitan dengan titik arah dari garis asal, bukan masukan real biasa.

Transformasi ini mempertahankan insidensi tetapi analog dengan komposisi fungsi rasional: penyederhanaan persamaan tidak membenarkan pemulihan masukan atau keluaran yang terlarang.

## 6. Inversi lingkaran

Inversi lingkaran adalah pemetaan geometri khusus. Istilah *inversi* mengacu pada pembalikan hubungan relatif jarak terhadap suatu radius.

Tetapkan pusat asal O dan radius R>0. Untuk titik P≠O, definisikan P' pada sinar OP sehingga

```math
OP\cdot OP'=R^2.
```

Dalam koordinat vektor, untuk p taknol,

```math
I_R(p)=\frac{R^2p}{\|p\|^2}.
```

Titik asal tidak termasuk domain. Semua titik pada lingkaran radius R tetap, karena $\|p\|^2=R^2$ membuat faktor skala 1. Titik di luar lingkaran dipetakan ke bagian dalam (kecuali asal), dan sebaliknya.

### 6.1 Involusi, titik tetap, dan invers

Magnitudo titik hasil ialah $R^2/\|p\|$. Jika kita menerapkan inversi lagi, magnitudo kembali ke $\|p\|$ dan arah tetap sama. Secara aljabar,

```math
I_R(I_R(p))
=\frac{R^2(R^2p/\|p\|^2)}
{R^4/\|p\|^2}=p.
```

Jadi inversi adalah involusi pada bidang tanpa asal. Ia merupakan bijeksi domain tersebut ke dirinya sendiri.

Jika pusat C bukan asal, geser ke asal, lakukan inversi, lalu geser balik:

```math
I_{C,R}(P)
=C+\frac{R^2(P-C)}{\|P-C\|^2},\qquad P\ne C.
```

Contoh R=2 dan P=(3,4). Jarak awal 5, sehingga jarak hasil 4/5. Koordinat hasil $(12/25,16/25)$. Penerapan ulang mengembalikan (3,4).

### 6.2 Garis melalui asal dan garis yang tidak melalui asal

Garis melalui asal mempunyai parameter p=tv untuk v taknol dan t≠0. Maka inversinya adalah

```math
I_R(tv)=\frac{R^2}{t\|v\|^2}v.
```

Ketika t berjalan melalui semua real taknol, koefisien hasil juga demikian. Citra garis adalah garis yang sama tanpa asal.

Sekarang ambil garis $ax+by=c$ dengan $(a,b)\ne(0,0)$ dan c≠0. Gunakan fakta inversi adalah inversnya sendiri. Untuk koordinat hasil (u,v)≠(0,0), koordinat awal

```math
(x,y)=\frac{R^2}{u^2+v^2}(u,v).
```

Substitusi ke persamaan garis menghasilkan

```math
c(u^2+v^2)=R^2(au+bv).
```

Lengkapi kuadrat:

```math
\left(u-\frac{R^2a}{2c}\right)^2+
\left(v-\frac{R^2b}{2c}\right)^2
=\frac{R^4(a^2+b^2)}{4c^2}.
```

Ini lingkaran melalui asal, tetapi asal harus dikeluarkan karena tidak mungkin menjadi hasil inversi dari titik berhingga. Setiap titik nonasal pada lingkaran memenuhi persamaan awal setelah diinvers, sehingga hubungan dua arah berlaku.

Contoh R=2 dan garis x=2, persamaan hasil $u^2+v^2=2u$ atau $(u-1)^2+v^2=1$, tanpa titik asal. Titik (2,0) tetap karena jaraknya R.

### 6.3 Citra lingkaran

Lingkaran dapat ditulis

```math
x^2+y^2+Dx+Ey+F=0.
```

Masukkan koordinat awal dari inversi titik hasil, kalikan dengan $u^2+v^2$ pada domain nonasal, dan sederhanakan:

```math
F(u^2+v^2)+R^2(Du+Ev)+R^4=0.
```

Jika F=0, lingkaran asal melewati asal, dan persamaan hasil berupa garis. Untuk lingkaran nondegenerat melalui asal, D dan E tidak sekaligus nol; garis hasil tidak melalui asal.

Jika F≠0, persamaan dapat dilengkapi kuadrat menghasilkan lingkaran. Untuk lingkaran nondegenerat asal, radius hasil positif dan hasil tidak melalui asal. Asal bukan solusi karena ruas kiri menjadi $R^4>0$.

Dalam semua kasus, kita harus mengecualikan pusat inversi dari domain, serta memeriksa apakah persamaan hasil menyertakan titik yang tidak dapat dicapai. Jika lingkaran semula merosot menjadi satu titik, hasilnya satu titik jika titik awal taknol; jika hanya asal, domain pembatas kosong. Kita tidak menyebut kasus merosot itu lingkaran nondegenerat.

### 6.4 Inversi bukan transformasi proyektif matriks sebelumnya

Contoh garis x=2 berpeta menjadi sebuah lingkaran pada inversi radius 2. Transformasi proyektif nondegenerat memetakan garis ke garis pada bidang proyektif. Jadi inversi lingkaran secara umum bukan pemetaan proyektif 3×3 seperti §5.

Keduanya sama-sama perubahan geometris dengan perhatian khusus pada domain. Namun, menjaga lingkaran atau garis dalam kelas tertentu tidak sama dengan menjaga semua sifat insidensi dari transformasi proyektif.

R7 VI §1 memberikan konteks proyeksi, transformasi, inversi, dan pemetaan; kita memperkenalkan contoh matriks dan argumen aljabar yang dapat diverifikasi sebelum pembahasan linear algebra lebih lanjut.

## 7. Latihan bertahap

### A. Parameter dan jejak

1. Parametrisasikan garis melalui P=(1,4) dengan arah (2,-3). Tentukan titik untuk t=2.
2. Gunakan aturan pada soal 1 dengan $0\le t\le2$. Tentukan kedua ujung ruas dan persamaan Kartesius beserta batas x.
3. Parametrisasikan ruas dari A=(-2,5) ke B=(4,-1) pada $[0,1]$. Tulis parameterisasi dengan arah terbalik.
4. Tentukan jejak $\gamma(t)=(3\cos t,7\sin t)$, t real. Buktikan kedua arah.
5. Pada soal 4, jika $t\in[\pi,3\pi/2]$, kuadran apa yang ditelusuri dan dari titik mana ke mana?
6. Untuk $\gamma(t)=(t^2,t^3)$ dan $t\ge0$, tulis jejak tepat dalam bentuk persamaan dan syarat.
7. Untuk $\rho(t)=(t^2,4t^4)$, t real, cari persamaan jejak dan pembatasan.
8. Untuk $r(t)=(t,t^2)$ pada $[-2,3]$, tentukan jejak. Apakah titik (4,16) dicapai?
9. Buktikan $\gamma(t)=(\cos2t,\sin2t)$ mempunyai periode positif terkecil $\pi$, meskipun jejaknya lingkaran radius 1 yang sama dengan $\rho(t)=(\cos t,\sin t)$.
10. Bandingkan dua pemetaan $(t,3t)$ dan $(t^3,3t^3)$ pada [0,1]. Apakah jejak, arah, dan posisi pada t=1/2 sama?
11. Untuk gerak satu dimensi pada bidang dengan posisi $(4t,20-5t^2)$, $0\le t\le2$, cari titik akhir dan vektor kecepatan rata-rata selama interval.
12. Posisi $(6\cos t,6\sin t)$ bergerak satu putaran pada $[0,2\pi]$. Jika parameter waktu dalam detik, cari jarak total, perpindahan, kelajuan rata-rata dan magnitudo kecepatan rata-rata.
13. Jika $\gamma(t)=(2t,9-t^2)$ dengan $0\le t\le3$, tentukan waktu ketika y=5 dan posisi saat itu.
14. Cari seluruh t dalam $[-3,3]$ yang menghasilkan jarak 5 dari asal untuk $\gamma(t)=(3t,4t)$.

### B. Beberapa variabel dan citra bidang

15. Tentukan domain dan citra $F(x,y)=\sqrt{16-x^2-y^2}$.
16. Untuk soal 15, tentukan level 0,2,4, dan 5. Nyatakan bentuk grafik dalam ruang tiga dimensi beserta syarat z.
17. Untuk $H(x,y)=x^2-4y^2$, cari level c=0 dan c=4. Apakah H memiliki keluaran negatif?
18. Tentukan domain $J(x,y)=1/(x^2+y^2-1)$ dan level 1.
19. Tentukan level c=3 dari $G(x,y,z)=x^2+y^2+z^2$. Bedakan dimensi ambient ruang grafik G dan ruang level.
20. Evaluasi $F(x,y)=xy+2$ sepanjang garis $(t,2t)$, lalu sepanjang $(\cos t,\sin t)$. Apakah kedua komposisi fungsi parameter sama?
21. Untuk P pada bagian 3.3, bandingkan lintasan y=2x dan y=x². Tunjukkan salah satu memberi hasil kecil dekat asal dan yang lain memberi konstanta.
22. Tentukan citra $1\le r\le2,\ 0\le\theta\le\pi/2$ melalui peta polar. Apakah asal tercapai?
23. Tentukan citra peta polar dari $r=3$, $\theta$ real, lalu $\theta=\pi/4$ tetap dengan r seluruh real.
24. Dari domain $0\le r\le4,\ \theta\in[0,2\pi]$, sebutkan semua jenis ketakunikkan titik akibat radius nol atau ujung sudut.
25. Untuk $T(x,y)=(x,y+2x^2)$, cari citra garis y=-3, invers, dan domain.
26. Untuk $A(x,y)=(x+2y,3x-y)$, tentukan citra garis y=x dan buktikan A dapat dibalik.

### C. Pemetaan proyektif

27. Normalisasikan titik $[6:-9:3]$ ke koordinat biasa. Apakah $[2:-3:0]$ mempunyai koordinat biasa?
28. Buktikan bahwa $[2:1:3]=[-4:-2:-6]$. Apakah $[0:0:0]$ titik proyektif sah?
29. Gunakan F dari bagian 5.2 untuk menghitung hasil (1,6) dan (2,-3).
30. Tentukan domain dan invers pemetaan dari soal 29. Buktikan melalui perkalian bentuk sederhana bahwa komposisi invers sah.
31. Dengan F itu, cari citra garis y=4x-1, termasuk titik yang hilang.
32. Di koordinat homogen, tentukan titik arah yang merupakan perpotongan dua garis x=2 dan x=5.
33. Analisis transformasi $G(x,y)=(x/(1+y),y/(1+y))$ pada bidang biasa. Tentukan domain/citra/invers.
34. Carilah citra garis x=2 di bawah G lalu periksa apakah garis citra lengkap. Tentukan titik hilang.
35. Berikan contoh matriks homogen yang mempertahankan bidang biasa dan bersifat translasi. Jelaskan aksi pada titik arah.
36. Mengapa matriks singular tidak selalu mendefinisikan pemetaan seluruh bidang proyektif? Beri contoh nonnol yang dipetakan ke vektor nol.
37. Jika M invertibel, buktikan bahwa titik-titik segaris berpeta ke titik-titik segaris. Jangan mengasumsikan panjang atau sudut terpelihara.

### D. Inversi lingkaran

38. Hitung inversi radius 3 dari (0,6), lalu dari hasil yang didapat.
39. Untuk R=5, tentukan titik tetap yang memiliki ordinat atau absis nol.
40. Dengan pusat C=(1,2) dan R=2, hitung inversi P=(2,4).
41. Tentukan citra garis y=4 oleh inversi radius 2. Nyatakan pusat, radius, titik yang dikeluarkan.
42. Dengan inversi radius 3, tentukan citra garis $2x-y=6$.
43. Tentukan citra lingkaran $x^2+y^2-4x=0$ oleh inversi radius 2.
44. Tentukan citra lingkaran $x^2+y^2=16$ di bawah inversi radius 2.
45. Untuk inversi radius 2, cari citra lingkaran $(x-3)^2+y^2=1$. Tentukan pusat dan radius hasil.
46. Buktikan bahwa inversi adalah involusi, lalu jelaskan mengapa ia tidak bisa diperluas ke fungsi bidang real biasa dengan asal dipetakan ke titik yang konsisten dengan aturan produk jarak.
47. Bandingkan inversi dengan proyeksi matriks 3×3 pada garis x=2. Mengapa bukan kelas transformasi yang sama?
48. Hitung citra titik (1,1) oleh inversi radius 2 dan oleh F dari bagian 5.2. Jika hasil kedua transformasi berbeda, apakah ini kontradiksi? Jelaskan.

## 8. Evaluasi penguasaan

1. Parametrisasikan ruas dari (-1,2) ke (5,8) dengan t dalam [0,1]. Berikan persamaan jejak dan parameter untuk titik (2,5).
2. Untuk $\gamma(t)=(4\cos t,6\sin t)$ pada $t\in[\pi/2,3\pi/2]$, tentukan jejak tepat dan arah penelusuran.
3. Tentukan jejak $\rho(t)=(t^2,-t^4)$, t real dan t terbatas pada [1,2]. Periksa arah sebaliknya.
4. Model posisi $(2t,25-t^2)$, $0\le t\le5$. Cari waktu ketika y=9, posisi dan kecepatan rata-rata dari t=0 hingga waktu itu.
5. Tentukan domain serta citra $\sqrt{25-x^2-y^2}$ dan himpunan level 4; bedakan level dari grafik.
6. Untuk $W(x,y)=x^2y/(x^4+y^2)$, jelaskan mengapa pemeriksaan semua garis menuju asal tidak cukup untuk menetapkan nilai pendekatan. Berikan dua lintasan yang menghasilkan hasil berbeda.
7. Tentukan citra persegi panjang parameter $2\le r\le5$ dan $\pi/2\le\theta\le\pi$ di bawah peta polar.
8. Untuk pemetaan $H(x,y)=(x/(2+x),y/(2+x))$, cari domain, citra, invers dan citra garis y=3x+4.
9. Dengan inversi radius 4, tentukan citra garis y=2 dan cantumkan titik hilang, serta buktikan semua titik lain pada lingkaran dicapai.
10. Tentukan citra lingkaran $(x-2)^2+y^2=4$ oleh inversi radius 3; jelaskan hubungan garis hasil dengan pusat inversi.

## 9. Pembahasan latihan

### A. Parameter dan jejak

1. $\gamma(t)=(1+2t,4-3t)$. Pada t=2 hasil (5,-2).
2. Ujung (1,4) dan (5,-2). Hapus t: $y=4-\frac32(x-1)$, dengan $1\le x\le5$.
3. $A+t(B-A)=(-2+6t,5-6t)$. Arah balik $(4-6t,-1+6t)$. Keduanya pada [0,1].
4. Jejak $x^2/9+y^2/49=1$. Setiap titik hasil memenuhi via identitas trig. Sebaliknya, $(x/3,y/7)$ pada lingkaran satuan untuk semua titik yang memenuhi; pilih t sesuai arah.
5. Sudut dari $\pi$ sampai $3\pi/2$ melewati kuadran III, termasuk sumbu pada ujung. Titik mula (-3,0), titik akhir (0,-7).
6. $y^2=x^3$ dengan $x\ge0,y\ge0$. Untuk x>0, t=y/x nonnegatif dan memberi $t^2=x,t^3=y$; jika x=0, t=0.
7. $y=4x^2$ dan $x\ge0$. Setiap x≥0 mempunyai t=√x, sehingga hasil itu tepat.
8. Jejak $y=x^2$ dengan $-2\le x\le3$. (4,16) berada pada parabola tetapi tidak pada jejak terbatas.
9. Jika p adalah periode positif, dari t=0 diperlukan $(\cos2p,\sin2p)=(1,0)$, sehingga $2p$ kelipatan positif $2\pi$. Nilai p terkecil adalah $\pi$; jelas $\pi$ memang periode. Citra tetap seluruh lingkaran.
10. Kedua citra sama karena t³ mengambil semua nilai [0,1]; arah sama karena t³ naik. Pada t=1/2, posisi pertama $(1/2,3/2)$, kedua $(1/8,3/8)$.
11. Awal (0,20), akhir (8,0). Perpindahan (8,-20) dan vektor rata-rata (4,-10) per satuan waktu.
12. Satu putaran panjang $12\pi$, perpindahan nol. Durasi $2\pi$, kelajuan rata-rata 6, magnitudo vektor rata-rata 0.
13. $9-t^2=5$ memberi t=2 pada domain. Posisi (4,5).
14. Jarak $5|t|=5$, sehingga t=-1 atau 1, keduanya valid.

### B. Beberapa variabel dan citra bidang

15. Domain cakram $x^2+y^2\le16$. Citra [0,4] karena nilai maksimum di asal dan setiap nilai antara 0–4 dicapai melalui titik $(\sqrt{16-c^2},0)$.
16. Level 0 lingkaran radius 4, level 2 lingkaran radius $\sqrt{12}$, level 4 asal, level 5 kosong. Grafik $x^2+y^2+z^2=16$ dengan z≥0.
17. Level 0 ialah dua garis y=±x/2. Level 4 ialah hiperbola $x^2/4-y^2=1$. Keluaran negatif, misalnya H(0,1)=-4.
18. Domain bidang tanpa lingkaran radius 1. Level 1 menuntut $x^2+y^2-1=1$, yaitu lingkaran radius √2, yang berada pada domain.
19. Level bola permukaan radius √3 dalam ruang input $\mathbb R^3$. Grafik G berada dalam $\mathbb R^4$, dengan koordinat keluaran tambahan.
20. Sepanjang garis hasil $2t^2+2$. Sepanjang lingkaran hasil $2+\cos t\sin t=2+\frac12\sin2t$. Tidak sama, misalnya $t=\pi/2$.
21. Pada y=2x, hasil $2x/(x^2+4)$, magnitudonya ≤|x|/2, menjadi kecil dekat asal. Pada y=x², hasil selalu 1/2 untuk x taknol.
22. Potongan cincin kuadran I, radius 1 sampai 2 termasuk batas. Asal tidak tercapai karena r≥1.
23. Untuk r=3, seluruh lingkaran radius 3. Sudut $\pi/4$ tetap dengan r real menghasilkan garis y=x, termasuk asal.
24. Pada r>0, titik dengan sudut $\theta=0$ dan $\theta=2\pi$ sama; selain pasangan tepi itu, sudut di $[0,2\pi]$ memberi representasi unik. Pada r=0, semua $\theta$ memberi titik asal yang sama.
25. Citra y=-3 adalah $Y=-3+2X^2$ dengan X real. Invers $(X,Y)\mapsto(X,Y-2X^2)$, domain penuh bidang.
26. Pada y=x=t, keluaran (3t,2t), sehingga citra adalah garis $Y=2X/3$. Matriks koefisien $\begin{pmatrix}1&2\\3&-1\end{pmatrix}$ mempunyai determinan -7, taknol. Invers linear dapat diperoleh dengan menyelesaikan dua persamaan.

### C. Pemetaan proyektif

27. Bagi tiga: $[2:-3:1]$, yaitu (2,-3). Titik dengan Z=0 tidak memiliki koordinat bidang biasa.
28. Kalikan triple pertama dengan -2. Nol tiga komponen dilarang, karena bukan wakil arah maupun titik.
29. F(1,6)=(1/2,3), F(2,-3)=(2/3,-1).
30. Domain x≠-1, citra u≠1. Invers $(u/(1-u),v/(1-u))$. Pada citra, $1+u/(1-u)=1/(1-u)$ taknol, sehingga substitusi memberi (u,v). Pada domain asal $1-u=1/(1+x)$ taknol, sehingga komposisi arah lain juga sah.
31. $v=(4x-1)/(1+x)=4u-(1-u)=5u-1$. Karena u≠1, titik hilang (1,4).
32. Homogen X=2Z dan X=5Z, sehingga Z=0 dan X=0. Pilih Y=1, titik arah vertikal $[0:1:0]$.
33. Domain y≠-1 dan citra v≠1. Selesaikan $v=y/(1+y)$, sehingga $y=v/(1-v)$ dan $x=u/(1-v)$. Verifikasi substitusi seperti bagian 5.
34. Untuk x=2, $u=2/(1+y)=2(1-v)$, dengan v≠1. Garis hasil $u+2v=2$ tanpa titik (0,1).
35. Matriks $\begin{pmatrix}1&0&a\\0&1&b\\0&0&1\end{pmatrix}$ memberi $(x+a,y+b)$. Pada triple dengan Z=0, komponen tambahan aZ,bZ nol, sehingga semua titik arah tetap.
36. Contoh matriks diagonal dengan elemen (1,1,0) mengirim triple [0:0:1] ke nol tiga komponen, yang tidak sah. Karena singular, terdapat vektor taknol di kernel, sehingga tidak dapat menjadi bijeksi proyektif.
37. Jika garis asal $l^{\mathsf T}v=0$ dan titik hasil w=Mv, maka $v=M^{-1}w$. Semua titik hasil memenuhi persamaan linear $l^{\mathsf T}M^{-1}w=0$. Koefisien tidak semua nol karena M invertibel. Jadi garis dipertahankan, dengan asumsi representasi homogen yang sah.

### D. Inversi lingkaran

38. $I_3(0,6)=9(0,6)/36=(0,3/2)$. Inversi lagi $9(0,3/2)/(9/4)=(0,6)$.
39. Titik tetap pada radius 5. Dengan satu koordinat nol, titiknya (±5,0) dan (0,±5).
40. Selisih P-C=(1,2), kuadrat norma 5. Hasil $C+\frac45(1,2)=(9/5,18/5)$.
41. Untuk y=4 dan R=2, persamaan $4(u^2+v^2)=4v$. Jadi $u^2+(v-1/2)^2=1/4$. Pusat (0,1/2), radius 1/2, asal dikeluarkan.
42. $6(u^2+v^2)=9(2u-v)$. Bagi enam: $u^2+v^2=3u-\frac32v$. Lengkapi kuadrat: pusat $(3/2,-3/4)$, radius $\sqrt{(3/2)^2+(3/4)^2}=3\sqrt5/4$. Asal dikeluarkan.
43. D=-4,E=0,F=0, R²=4. Rumus citra memberi $-16u+16=0$, yaitu garis u=1. Semua v real sah; garis tidak memuat asal.
44. Jarak awal 4, hasil radius $4/4=1$. Arah tetap dan setiap arah pada lingkaran awal ada, sehingga citra seluruh lingkaran radius 1.
45. Ekspansi awal $x^2+y^2-6x+8=0$. Hasil $8(u^2+v^2)-24u+16=0$, atau $u^2+v^2-3u+2=0$. Lengkapi kuadrat: $(u-3/2)^2+v^2=1/4$. Pusat (3/2,0), radius 1/2; asal tidak termasuk.
46. Norma hasil inversi ialah $R^2/\|p\|$. Penerapan ulang memberi norma asli dan arah sama. Persamaan $OP\cdot OP'=R^2$ pada P=O tidak mungkin berlaku untuk jarak berhingga OP', karena ruas kiri nol sedangkan R² positif.
47. Inversi radius 2 mengirim x=2 ke lingkaran $(u-1)^2+v^2=1$ tanpa asal. Matriks proyektif nondegenerat mengirim garis proyektif ke garis proyektif (dan bagian realnya tetap berada pada garis). Maka kelas transformasinya berbeda.
48. Inversi menghasilkan $4(1,1)/2=(2,2)$. F menghasilkan $(1/2,1/2)$. Transformasi berbeda mempunyai aturan berbeda; tidak ada keharusan hasilnya sama.

## 10. Pembahasan evaluasi penguasaan

1. $\gamma(t)=(-1+6t,2+6t)$, $0\le t\le1$. Jejak $y=x+3$ dengan $-1\le x\le5$. Pada titik (2,5), $t=(2+1)/6=1/2$.
2. Jejak bagian kiri elips $x^2/16+y^2/36=1$, dengan x≤0; sebab cos nonpositif pada interval tersebut. Mulai (0,6), melewati (-4,0) dan berakhir (0,-6). Setiap titik pada bagian kiri memiliki arah normalisasi pada rentang yang dipilih.
3. Pada semua t real, $y=-x^2$ dan x≥0. Bila $1\le t\le2$, x antara 1 dan 4. Sebaliknya, untuk setiap x di [1,4], t=√x di [1,2], sehingga $-t^4=-x^2$.
4. $25-t^2=9$ memberi t=4 pada domain. Posisi (8,9). Posisi awal (0,25), perpindahan (8,-16), vektor kecepatan rata-rata $(2,-4)$.
5. Domain cakram radius 5, citra [0,5]. Level 4 ialah $x^2+y^2=9$ (lingkaran radius 3 pada ruang input). Grafik setengah permukaan bola $x^2+y^2+z^2=25,z\ge0$ di ruang tiga dimensi.
6. Sepanjang y=mx, nilai $mx/(x^2+m^2)$ mendekati nol jika m taknol, dan nol ketika m=0; vertikal x=0 juga nol. Sepanjang y=x², nilainya konstan 1/2 untuk x taknol. Jadi semua pemeriksaan garis gagal menyingkap penyangkal pada parabola.
7. Citra sektor cincin kuadran II, radius dari 2 sampai 5, termasuk batas busur serta garis radial sumbu vertikal positif dan horizontal negatif. Asal tidak tercapai.
8. Domain x≠-2. Persamaan $u=x/(2+x)$ memberi $x=2u/(1-u)$, maka $y=2v/(1-u)$ dan citra u≠1. Untuk y=3x+4, $v=3u+4/(2+x)=3u+2(1-u)=u+2$. Titik yang hilang (1,3).
9. Persamaan citra dari y=2 adalah $2(u^2+v^2)=16v$, jadi $u^2+(v-4)^2=16$. Lingkaran pusat (0,4), radius 4, asal hilang. Jika titik nonasal memenuhi lingkaran ini, inversi memberi $y=16v/(u^2+v^2)=2$; dengan demikian setiap titik nonasal benar-benar berasal dari garis.
10. Lingkaran awal $x^2+y^2-4x=0$. Dengan R²=9, hasil $-36u+81=0$, yaitu garis $u=9/4$. Garis ini tidak melalui asal, dan setiap titiknya dapat diinvers balik menjadi titik nonasal pada lingkaran awal.

## 11. Kredit sumber dan batas cakupan

Serge Lang, *Basic Mathematics*, §14.1 hlm.345–351 (PDF361–367), dibaca ulang penuh. Pemetaan garis dan lingkaran, elips dilasi campuran, parametrik polinomial, jejak yang sebagian, parameter waktu, fungsi jarak, pemetaan polar atas persegi panjang/radial/lingkaran merupakan keluarga konsep dan latihan yang menjadi dasar Bagian 1–4. Semua angka, situasi, dan tugas ditulis baru. Pernyataan pada sumber tentang $t^2$ sebagai fungsi yang meningkat disertai pembatasan tanda t yang diperlukan; pada seluruh real ia tidak monoton.

R3, *Calculus Made Easy*, Pendahuluan 1 hlm.10–17 (PDF17–24), dibaca ulang penuh untuk pengertian fungsi beberapa variabel dan pemetaan. Kita membedakan dimensi domain dari dimensi grafik; klaim historis tentang dimensi koordinat tidak dijadikan alasan menghapus koordinat keluaran.

R7 Courant–Robbins, *What Is Mathematics?*, VI §1 hlm.273–289 (PDF298–314), telah dibaca dalam audit OCR/visual tim sebelumnya. Ini mendukung pemetaan, proyeksi, koordinat, fungsi beberapa variabel, inversi lingkaran dan hubungan insidensi. Bukti homogen, pemeriksaan domain/citra, contoh inversi garis/lingkaran, serta penyangkal lintasan garis adalah pengembangan orisinal. Topologi umum, transformasi proyektif secara sistematis, teori matriks 3×3, limit multivariabel formal dan analisis diferensial parametrik tidak diklaim tuntas; fondasinya terbuka ke Linear Algebra dan kalkulus.

Bab ini memuat 48 latihan dan 10 evaluasi dengan pembahasan terpisah. Sebelum melanjutkan, pastikan Anda mampu menemukan citra tepat sebuah pemetaan, mempertahankan domain saat menghapus parameter, membedakan jejak dan gerak, menghubungkan level dengan fungsi banyak variabel, dan memeriksa transformasi proyektif serta inversi dua arah.

[Kembali ke peta Precalculus](README.md).
