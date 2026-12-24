# Bab 9.1 B — Kuadrat terkecil, persamaan normal dan pendekatan data

Eliminasi Gauss mencari semua solusi tepat dari $Ax=b$. Akan tetapi, data pengukuran dapat saling bertentangan, sehingga tidak ada solusi tepat. Dalam situasi itu, kita harus menentukan pertanyaan baru. Misalnya: keluaran model mana yang paling dekat dengan data, menurut suatu ukuran jarak yang telah dipilih?

Kuadrat terkecil menyelesaikan pertanyaan tersebut menggunakan geometri ruang kolom. Kita akan membuktikan adanya peminimum, membedakan keunikan hasil prediksi dari keunikan parameter, dan menghubungkan hasilnya dengan QR.

## 8. Kuadrat terkecil, titik terdekat dan persamaan normal

### Masalah yang sebenarnya diminimalkan

Ambil $A\in\mathbb R^{m\times n}$, $b\in\mathbb R^m$ dan $x\in\mathbb R^n$. Sistem linear $Ax=b$ konsisten tepat jika $b$ berada di ruang kolom $C(A)$.

Jika $b$ tidak berada di ruang tersebut, tidak ada $x$ yang membuat $Ax=b$. Kita tidak akan menyebut pendekatan sebagai "solusi tepat" sistem.

Masalah kuadrat terkecil (*least squares*) adalah mencari $\widehat x$ yang meminimalkan fungsi objektif

```math
J(x)=\|Ax-b\|^2=\sum_{i=1}^m[(Ax)_i-b_i]^2.
```

Nama *least squares* berarti jumlah kuadrat terkecil: semua komponen penyimpangan dikuadratkan lalu dijumlahkan.

Norma sendiri juga dapat diminimalkan, karena fungsi akar meningkat pada bilangan nonnegatif. Menguadratkan norma menghilangkan akar dan memudahkan manipulasi.

Kita menggunakan konvensi residual

```math
r=b-A\widehat x.
```

Sebagian buku memilih tanda sebaliknya, yaitu $A\widehat x-b$. Keduanya memberi norma dan jumlah kuadrat yang sama. Namun saat melaporkan tanda penyimpangan, konvensi harus konsisten.

### Proyeksi pada ruang keluaran

Karena $C(A)$ adalah subruang berhingga dari $\mathbb R^m$, setiap $b$ mempunyai dekomposisi ortogonal unik

```math
b=p+r,\qquad p\in C(A),\quad r\in C(A)^\perp.
```

Vektor $p=\operatorname{Proj}_{C(A)}b$ adalah titik terdekat dalam ruang kolom.

Karena $p$ berada di $C(A)$, ada minimal satu $\widehat x$ sehingga $A\widehat x=p$. Untuk input lain $x$, tuliskan

```math
b-Ax=(b-p)+(p-Ax)=r+(p-Ax).
```

Suku pertama tegak lurus terhadap ruang kolom, sedangkan suku kedua anggota ruang kolom. Maka teorema Pythagoras memberi

```math
\|b-Ax\|^2=\|r\|^2+\|p-Ax\|^2.
```

Nilai terkecil adalah $\|r\|^2$, dicapai tepat ketika $Ax=p$.

**Teorema.** Untuk setiap matriks real berhingga $A$ dan setiap $b$, masalah kuadrat terkecil mempunyai minimal satu peminimum. Semua peminimum menghasilkan prediksi yang sama, yaitu $p$.

Bukti keberadaan tidak memerlukan asumsi independensi kolom. Bahkan bila matriks nol, $C(A)=\{0\}$ dan prediksi terbaik selalu nol; setiap $x$ merupakan peminimum.

### Persamaan normal

Istilah *normal* di sini berarti tegak lurus, seperti vektor normal terhadap bidang. Karena residual peminimum ortogonal terhadap ruang kolom,

```math
A^T(b-A\widehat x)=0.
```

Susun ulang:

```math
\boxed{A^TA\widehat x=A^Tb.}
```

Persamaan ini disebut persamaan normal (*normal equations*). Matriksnya berukuran $n\times n$ meskipun $A$ persegi panjang. Persamaan normal selalu konsisten, karena teorema proyeksi menjamin keberadaan peminimum.

Sebaliknya, jika $x$ memenuhi persamaan normal, residual $b-Ax$ berada di $N(A^T)=C(A)^\perp$. Karena $Ax\in C(A)$, dekomposisi $b=Ax+(b-Ax)$ merupakan dekomposisi ortogonal. Keunikan dekomposisi memberi $Ax=p$, sehingga $x$ peminimum.

Jadi kedua arah telah terbukti:

```math
x\text{ meminimalkan }J
\quad\Longleftrightarrow\quad
A^TAx=A^Tb.
```

Pembuktian ini berlaku juga saat $A^TA$ singular. Kita tidak menggunakan invers dalam pembuktian kesetaraan.

### Pembuktian alternatif melalui perubahan kuadrat

Jika $x_0$ memenuhi persamaan normal, untuk sembarang $h\in\mathbb R^n$,

```math
J(x_0+h)
=\|Ax_0-b+Ah\|^2.
```

Ekspansi memberi

```math
J(x_0+h)=J(x_0)+
2h^TA^T(Ax_0-b)+\|Ah\|^2.
```

Suku silang nol, sehingga $J(x_0+h)\ge J(x_0)$. Kesamaan tepat bila $Ah=0$.

Untuk membuktikan syarat perlu tanpa teori proyeksi, jika $x_0$ peminimum, fungsi satu variabel $t\mapsto J(x_0+th)$ memiliki titik minimum di $t=0$ bagi setiap $h$. Derivatif di nol memberi

```math
2h^TA^T(Ax_0-b)=0.
```

Karena berlaku untuk semua $h$, pilih $h=A^T(Ax_0-b)$. Kuadrat normanya nol; maka persamaan normal terpenuhi.

Kita dapat menyelesaikan bukti dengan aljabar serta geometri, tanpa mengandalkan teori optimasi multivariabel. Turunan satu variabel memberikan cara lain yang sejalan dengan Kalkulus I.

### Contoh matriks tinggi dan sistem inkonsisten

Ambil

```math
A=\begin{bmatrix}
1&0\\
0&1\\
1&1
\end{bmatrix},
\qquad
b=\begin{bmatrix}1\\2\\4\end{bmatrix}.
```

Jika solusi tepat ada, dua baris pertama memaksa $x_1=1,x_2=2$, dan baris ketiga mengharuskan $1+2=4$, mustahil.

Hitung matriks Gram dan ruas kanan persamaan normal:

```math
A^TA=\begin{bmatrix}2&1\\1&2\end{bmatrix},
\qquad A^Tb=\begin{bmatrix}5\\6\end{bmatrix}.
```

Selesaikan

```math
2x_1+x_2=5,\qquad x_1+2x_2=6.
```

Diperoleh $\widehat x=(4/3,7/3)^T$. Prediksi

```math
p=A\widehat x=(4/3,7/3,11/3)^T.
```

Residual

```math
r=b-p=(-1/3,-1/3,1/3)^T.
```

Periksa $r\cdot(1,0,1)=0$ dan $r\cdot(0,1,1)=0$. Nilai objektif minimum

```math
J(\widehat x)=\frac19+\frac19+\frac19=\frac13.
```

Model tidak memenuhi ketiga persamaan secara tepat; ia menyebarkan penyimpangan sehingga jumlah kuadratnya terkecil.

### Kasus solusi tepat

Jika $b\in C(A)$, proyeksi $p=b$, residual nol dan nilai minimum nol. Maka keluarga solusi kuadrat terkecil identik dengan keluarga solusi tepat $Ax=b$.

Jika $b\notin C(A)$, residual optimum bukan nol dan nilai minimum positif. Tidak ada perubahan metode aljabar yang dapat membuat sistem inkonsisten menjadi sistem tepat dengan matriks dan ruas kanan yang sama.

### Keunikan parameter

Jika $\widehat x$ dan $\widetilde x$ adalah dua peminimum, prediksi keduanya sama:

```math
A\widehat x=A\widetilde x=p.
```

Maka $A(\widetilde x-\widehat x)=0$. Sebaliknya, menambahkan vektor kernel pada suatu peminimum tidak mengubah prediksinya.

Seluruh peminimum mempunyai bentuk

```math
\widehat x_0+N(A).
```

Dengan demikian peminimum dalam ruang input unik tepat jika $N(A)=\{0\}$, atau setara dengan independensi kolom $A$.

Kita membedakan tiga pertanyaan:

| Pertanyaan | Jawaban |
| --- | --- |
| Apakah peminimum kuadrat terkecil ada? | Selalu, untuk matriks real berhingga. |
| Apakah prediksi terbaik $p$ unik? | Selalu. |
| Apakah parameter terbaik $\widehat x$ unik? | Tepat jika kolom-kolom $A$ independen. |

## 9. Matriks proyeksi, solusi melalui QR, dan keluarga solusi rank rendah

### Rumus ketika rank kolom penuh

Pada unit matriks Gram, kita membuktikan

```math
N(A^TA)=N(A).
```

Jika kolom $A$ independen, $N(A)=\{0\}$. Maka $G=A^TA$ invertibel dan persamaan normal memberi

```math
\widehat x=(A^TA)^{-1}A^Tb.
```

Rumus invers ini menggambarkan peminimum unik, tetapi tidak mengharuskan kita menghitung invers matriks secara eksplisit saat menyelesaikan sistem.

Prediksi terbaik adalah

```math
p=A(A^TA)^{-1}A^Tb.
```

Dengan demikian matriks proyeksi pada ruang kolom adalah

```math
P_A=A(A^TA)^{-1}A^T.
```

Periksa ukuran: $A$ berukuran $m\times n$, Gram dan inversnya $n\times n$, $A^T$ berukuran $n\times m$. Jadi $P_A$ berukuran $m\times m$. Ia memetakan vektor data ke vektor prediksi, bukan langsung menjadi parameter $n$ dimensi.

### Memverifikasi matriks proyeksi

Matriks Gram simetris, sehingga inversnya simetris. Akibatnya

```math
P_A^T=A(A^TA)^{-1}A^T=P_A.
```

Selain itu,

```math
P_A^2
=A(A^TA)^{-1}(A^TA)(A^TA)^{-1}A^T=P_A.
```

Semua keluarannya berada di $C(A)$ karena bentuknya $A$ kali suatu vektor. Jika $b=Ax$, maka $P_Ab=A(A^TA)^{-1}A^TAx=Ax=b$.

Jadi citra $P_A$ tepat $C(A)$; identitas simetri dan idempotensi memperlihatkan bahwa $P_A$ merupakan proyeksi ortogonal pada ruang tersebut.

Kernel proyeksi $P_A$ adalah $C(A)^\perp=N(A^T)$, sedangkan $I-P_A$ merupakan proyeksi residual menuju kernel transpose.

### Contoh proyeksi matriks penuh

Ambil

```math
A=\begin{bmatrix}1&0\\1&1\\0&1\end{bmatrix}.
```

Hitung

```math
A^TA=\begin{bmatrix}2&1\\1&2\end{bmatrix},\qquad
(A^TA)^{-1}=\frac13\begin{bmatrix}2&-1\\-1&2\end{bmatrix}.
```

Matriks proyeksi

```math
P_A=\frac13\begin{bmatrix}2&1&-1\\1&2&1\\-1&1&2\end{bmatrix}.
```

Untuk $b=(2,0,1)^T$,

```math
P_Ab=(1,1,0)^T.
```

Residual $r=(1,-1,1)^T$. Dot product dengan kolom-kolom $A$, yaitu $(1,1,0)$ dan $(0,1,1)$, sama-sama nol.

Peminimum unik diperoleh dari $Ax=p$; $x=(1,0)^T$. Jumlah kuadrat residual adalah 3.

### Menggunakan QR

Jika kolom $A$ independen, ambil faktorisasi QR tereduksi

```math
A=QR,\qquad Q^TQ=I_n,
```

dengan $Q$ ukuran $m\times n$, kolom ortonormal, dan $R$ segitiga atas invertibel ukuran $n\times n$.

Kolom-kolom $Q$ membentuk basis ortonormal dari $C(A)$, sehingga proyektor pada ruang kolom sama dengan $QQ^T$. Kita dapat memperoleh hubungan ini dengan dua cara.

Pertama, proyeksi pada basis ortonormal $q_i$ adalah $\sum_i(q_i^Tb)q_i=QQ^Tb$.

Kedua, secara aljabar $A^TA=R^TQ^TQR=R^TR$, sehingga

```math
A(A^TA)^{-1}A^T
=QR(R^TR)^{-1}R^TQ^T.
```

Karena $R$ invertibel, hasil kali tengah sama dengan identitas; akibatnya $P_A=QQ^T$.

Perhatikan $QQ^T$ umumnya bukan identitas $I_m$ jika $m\gt n$. Ia hanya proyektor yang mempertahankan komponen di dalam $C(A)$.

### Sistem segitiga yang harus diselesaikan

Karena prediksi terbaik $p=QQ^Tb$, maka

```math
A\widehat x=QR\widehat x=QQ^Tb.
```

Kalikan kiri dengan $Q^T$:

```math
\boxed{R\widehat x=Q^Tb.}
```

Selesaikan melalui substitusi balik. Tidak perlu membentuk $A^TA$.

Dari persamaan normal pun kita memperoleh hal yang sama:

```math
R^TR\widehat x=R^TQ^Tb.
```

Karena $R^T$ invertibel, batalkan dengan mengalikan invers dari kiri. Maka $R\widehat x=Q^Tb$.

### Contoh QR dengan pecahan sederhana

Ambil kolom $a_1=(1,0,1)^T$ dan $a_2=(1,2,1)^T$,

```math
A=\begin{bmatrix}1&1\\0&2\\1&1\end{bmatrix},
\qquad b=\begin{bmatrix}3\\2\\1\end{bmatrix}.
```

Kolom pertama mempunyai norma $\sqrt2$, sehingga $q_1=(1,0,1)^T/\sqrt2$. Komponen $a_2$ sepanjang $q_1$ adalah $r_{12}=\sqrt2$, residunya $(0,2,0)^T$. Maka $q_2=(0,1,0)^T$, $r_{22}=2$.

Faktorisasi:

```math
Q=\begin{bmatrix}
1/\sqrt2&0\\
0&1\\
1/\sqrt2&0
\end{bmatrix},\qquad
R=\begin{bmatrix}\sqrt2&\sqrt2\\0&2\end{bmatrix}.
```

Hitung

```math
Q^Tb=(4/\sqrt2,2)^T.
```

Sistem segitiga

```math
2x_2=2,\qquad \sqrt2(x_1+x_2)=4/\sqrt2
```

memberi $x_2=1$ dan $x_1=1$. Prediksi $A(1,1)^T=(2,2,2)^T$, residual $(1,0,-1)^T$. Residual ortogonal terhadap kedua kolom $A$.

Perhatikan bahwa memperoleh $Q$ dengan benar tidak berarti mengganti $b$ dengan $Qb$, yang bahkan memiliki ukuran yang tidak sesuai. Prosedur menggunakan $Q^Tb$.

### Pemilihan metode dan kestabilan numerik

Dalam aritmetika tepat, persamaan normal dan QR dengan asumsi rank penuh menghasilkan peminimum sama.

Namun pembentukan Gram menguadratkan pengaruh skala suatu arah tertentu, sebagaimana $\|Ax\|^2=x^TA^TAx$. Misalkan $A=\operatorname{diag}(1,\varepsilon)$ dengan $\varepsilon\gt 0$ kecil. Matriks Gram adalah $\operatorname{diag}(1,\varepsilon^2)$. Perbedaan skala antara dua arah makin besar.

Dalam teori numerik, untuk rank kolom penuh, rasio nilai singular terbesar dan terkecil menentukan bilangan kondisi norma 2, dan pembentukan Gram menguadratkan bilangan kondisi tersebut. Teori nilai singular akan dibahas terpisah; di sini contoh diagonal sudah menunjukkan mekanisme dasar.

QR menghindari pembentukan Gram dan lazimnya digunakan dalam komputasi kuadrat terkecil. Akan tetapi, tidak setiap implementasi QR sama kestabilannya. Gram–Schmidt klasik dapat kehilangan ortogonalitas dalam floating-point saat kolom hampir dependen. Metode stabilitas numerik khusus memerlukan analisis tambahan.

Kita tidak mengklaim bahwa suatu hasil numerik tepat hanya karena proyeksinya menggunakan rumus aljabar yang benar.

### Ketika rank kolom tidak penuh

Jika kolom dependen (rank kurang dari jumlah kolom, atau *rank deficient*), Gram singular dan formula $(A^TA)^{-1}$ tidak terdefinisi. Istilah rank rendah di sini berarti rank kolom tidak penuh, bukan bahwa angkanya harus sangat kecil. Namun persamaan normal masih konsisten.

Contoh

```math
A=\begin{bmatrix}
1&2\\
1&2\\
0&0
\end{bmatrix},\qquad b=(4,2,5)^T.
```

Setiap prediksi berbentuk $(s,s,0)^T$ dengan $s=x_1+2x_2$. Maka

```math
J=(s-4)^2+(s-2)^2+25
=2(s-3)^2+27.
```

Minimum dicapai tepat pada $s=3$, sehingga prediksi unik $(3,3,0)^T$ dan residual $(1,-1,5)^T$. Semua peminimum parameter

```math
(x_1,x_2)=(3-2t,t),\qquad t\in\mathbb R.
```

Persamaan normal juga memberi kondisi sama:

```math
A^TA=\begin{bmatrix}2&4\\4&8\end{bmatrix},
\qquad A^Tb=\begin{bmatrix}6\\12\end{bmatrix}.
```

Kedua baris ekuivalen dengan $x_1+2x_2=3$.

### Cara memakai basis kolom independen

Misalkan rank $A$ adalah $r$. Pilih $r$ kolom independen yang membangun $C(A)$ dan letakkan dalam matriks $B$ berukuran $m\times r$.

Jika $r\gt 0$, proyektor dapat ditulis

```math
P=B(B^TB)^{-1}B^T.
```

Walaupun $A^TA$ singular, Gram $B^TB$ invertibel. Hitung $p=Pb$, lalu selesaikan sistem konsisten $Ax=p$ dengan eliminasi untuk memperoleh keluarga parameter.

Alternatifnya ambil $Q_r$ berukuran $m\times r$ dengan kolom ortonormal yang membangun $C(A)$. Karena setiap kolom $A$ berada pada ruang tersebut,

```math
A=Q_rR_r,\qquad R_r=Q_r^TA.
```

Matriks $R_r$ berukuran $r\times n$, rank baris penuh $r$. Ia tidak selalu segitiga persegi. Keluarga peminimum adalah tepat solusi

```math
R_r x=Q_r^Tb.
```

Bukti: pengalian dari kiri dengan $Q_r^T$ dan fakta $A=Q_rR_r$ menunjukkan kondisi tersebut ekuivalen dengan $Ax=Q_rQ_r^Tb$. Karena $R_r$ mungkin persegi panjang, kita menggunakan penyelesaian sistem yang sesuai, bukan membagi dengan pivot terakhir seolah matriks persegi invertibel.

Jika $r=0$, $A=0$, proyektor nol dan semua parameter peminimum. Jangan menggunakan invers matriks kosong tanpa mendefinisikannya ketika kasus itu cukup ditangani langsung.

### Pemilihan sekunder: parameter dengan norma terkecil

Untuk kasus rank rendah, masalah kuadrat terkecil saja tidak memilih satu parameter unik. Jika kita menambahkan syarat "pilih peminimum dengan norma parameter terkecil", akan diperoleh satu pilihan unik.

Ambil satu peminimum $x_0$. Dekomposisikan terhadap kernel:

```math
x_0=u+v,\qquad u\in N(A)^\perp,\quad v\in N(A).
```

Karena semua peminimum berbentuk $x_0+h$ dengan $h\in N(A)$, keluarga itu sama dengan

```math
u+N(A).
```

Untuk $h\in N(A)$,

```math
\|u+h\|^2=\|u\|^2+\|h\|^2.
```

Jadi $u$ adalah satu-satunya peminimum dengan norma terkecil. Ia berada dalam $N(A)^\perp$ (ruang baris). Pemilihan ini menggunakan objektif tambahan, bukan keunikan kuadrat terkecil itu sendiri.

Pada contoh rank rendah sebelumnya, syarat $x_1+2x_2=3$ dan norma terkecil menghasilkan proyeksi garis tersebut dari asal, yaitu

```math
\widehat x_{\min}=\frac35(1,2)=(3/5,6/5).
```

Ia memenuhi constraint dan tegak lurus $(-2,1)$ yang membangun kernel.

Konsep ini memotivasi pseudoinvers Moore–Penrose, tetapi definisi dan teori lengkap pseudoinvers tidak dibahas di bagian ini.

## 10. Pencocokan data, interpretasi residual dan batas model

### Membuat model linear dalam parameter

Kuadrat terkecil bukan hanya untuk memperbaiki sistem inkonsisten secara abstrak. Kita sering membangun model dari pengamatan.

Misalnya data pasangan $(t_i,y_i)$, dan kita mengusulkan hubungan garis

```math
y\approx c+dt.
```

Parameter $c$ adalah intersep (nilai pada $t=0$), $d$ slope atau laju perubahan menurut variabel $t$.

Untuk $m$ data, susun matriks desain

```math
A=\begin{bmatrix}
1&t_1\\
\vdots&\vdots\\
1&t_m
\end{bmatrix},\qquad
x=\begin{bmatrix}c\\d\end{bmatrix},
\qquad b=\begin{bmatrix}y_1\\\vdots\\y_m\end{bmatrix}.
```

Istilah *design matrix* berarti matriks yang menyusun bagaimana parameter model memengaruhi setiap pengamatan. Baris ke-$i$ memberi nilai model $c+dt_i$.

Objektif kuadrat terkecil ialah

```math
J(c,d)=\sum_{i=1}^m[y_i-(c+dt_i)]^2.
```

Ini meminimalkan **residual vertikal** pada koordinat $y$, bukan jarak Euclidean tegak lurus setiap titik data terhadap garis pada bidang $(t,y)$.

### Menurunkan rumus garis

Persamaan normal

```math
\begin{bmatrix}
m&\sum_i t_i\\
\sum_i t_i&\sum_i t_i^2
\end{bmatrix}
\begin{bmatrix}c\\d\end{bmatrix}
=\begin{bmatrix}\sum_i y_i\\\sum_i t_iy_i\end{bmatrix}.
```

Definisikan rata-rata $\bar t=(\sum t_i)/m$ dan $\bar y=(\sum y_i)/m$.

Baris pertama memberi $c=\bar y-d\bar t$. Substitusi ke baris kedua:

```math
d\left[\sum_i t_i^2-m\bar t^2\right]
=\sum_i t_iy_i-m\bar t\bar y.
```

Karena

```math
\sum_i(t_i-\bar t)^2=\sum_i t_i^2-m\bar t^2,
```

```math
\sum_i(t_i-\bar t)(y_i-\bar y)
=\sum_i t_iy_i-m\bar t\bar y,
```

kita memperoleh

```math
d=\frac{\sum_i(t_i-\bar t)(y_i-\bar y)}
{\sum_i(t_i-\bar t)^2},\qquad
c=\bar y-d\bar t.
```

Rumus ini sah jika penyebut positif, yaitu jika setidaknya dua nilai $t_i$ berbeda. Jika semua $t_i$ sama dengan $t_0$, kedua kolom matriks desain dependen: model hanya dapat menentukan kombinasi $c+dt_0$, yang optimum sama dengan $\bar y$. Parameter $c,d$ tidak unik.

### Contoh data

Misalkan pengamatan berikut.

| $t$ (menit) | $y$ (unit yang diukur) |
| ---: | ---: |
| 0 | 2 |
| 1 | 3 |
| 2 | 7 |

Kita mengusulkan garis $y=c+dt$.

```math
A^TA=\begin{bmatrix}3&3\\3&5\end{bmatrix},
\qquad A^Tb=\begin{bmatrix}12\\17\end{bmatrix}.
```

Baris pertama memberi $c+d=4$. Substitusi pada baris kedua memberi $2d=5$, sehingga $d=5/2$, $c=3/2$.

Prediksi pada ketiga waktu adalah $(1.5,4,6.5)$; residual $(0.5,-1,0.5)$. Jumlah kuadrat $0.25+1+0.25=1.5$.

Perhatikan dua kendala residual:

```math
\sum_i r_i=0,\qquad \sum_i t_ir_i=0.
```

Keduanya persis ortogonalitas terhadap kolom konstan 1 dan kolom prediktor $t$. Ini tidak berarti setiap residual nol, ataupun residual tidak mempunyai pola lain.

Garis hasil pencocokan melalui $(\bar t,\bar y)=(1,4)$, konsekuensi persamaan $c=\bar y-d\bar t$.

Jika intersep sengaja dihilangkan (model garis melalui asal $y=dt$), kolom konstan 1 tidak lagi ada. Kemudian kita tidak berhak menyatakan jumlah residual nol. Yang tetap dijamin hanya ortogonalitas residual terhadap kolom-kolom yang benar-benar digunakan.

### Model dengan fungsi nonlinear terhadap data tetapi linear terhadap parameter

Model $y\approx c_0+c_1t+c_2t^2$ tetap merupakan masalah kuadrat terkecil linear terhadap parameter $(c_0,c_1,c_2)$, karena setiap $t_i$ adalah data yang telah diketahui. Matriks desain mempunyai kolom $1,t,t^2$.

Demikian pula, model $y\approx c_0+c_1\cos t+c_2\sin t$ linear terhadap parameternya.

Sebaliknya model $y\approx ce^{kt}$ dengan kedua $c,k$ tak diketahui tidak linear terhadap pasangan parameter tersebut. Logaritma mungkin mengubah model positif tertentu menjadi model linear, tetapi meminimalkan galat pada skala logaritmik bukan sama dengan meminimalkan galat pada skala asli $y$.

Jadi istilah "linear" dapat merujuk kepada struktur parameter, bukan bentuk grafik terhadap variabel pengamatan.

### Model kuadratik sederhana

Ambil tiga data $(0,1),(1,4),(2,9)$. Dengan model $c_0+c_1t+c_2t^2$, sistem persegi

```math
\begin{bmatrix}1&0&0\\1&1&1\\1&2&4\end{bmatrix}
\begin{bmatrix}c_0\\c_1\\c_2\end{bmatrix}
=\begin{bmatrix}1\\4\\9\end{bmatrix}
```

mempunyai solusi $(1,2,1)$, sehingga residual nol. Model itu cocok tepat pada ketiga data.

Tetapi misalkan kita menambah fungsi $\alpha t(t-1)(t-2)$ ke model, untuk skalar $\alpha$ sembarang. Fungsi tambahan nol pada semua tiga waktu, sehingga prediksi data tetap sama, sementara di antara atau di luar waktu pengamatan kurva dapat berbeda.

Dengan hanya tiga data, kecocokan sempurna tidak menentukan bentuk fungsi di luar keluarga model yang dipilih. Pemilihan model, pengetahuan domain, dan data tambahan diperlukan.

### Satuan dan penskalaan

Jika seluruh komponen $b$ mengukur kuantitas yang sama, misalnya panjang dalam meter, jumlah kuadrat residual mempunyai satuan meter kuadrat.

Jika variabel $t$ dalam detik dan $y$ dalam meter, koefisien $d$ dalam meter per detik sedangkan $c$ dalam meter. Jangan menjumlahkan parameter yang satuannya berbeda tanpa memperhatikan model; norma parameter terkecil bisa berubah jika unit parameter diubah.

Jika seluruh data dan prediksi pada variabel keluaran berubah satuan dengan faktor tetap $k\ne0$, objektif dikali $k^2$ dan prediksi fisik terbaik tetap sama setelah mengonversi unit. Perubahan bobot berbeda per baris bukan sekadar satu faktor global.

Sebagai contoh, matriks model $A$ diganti dengan $AS$ untuk matriks transformasi koordinat parameter invertibel $S$. Ruang kolom tetap sama. Prediksi optimum tetap, tetapi koordinat parameter berubah. Pada kasus parameter tidak unik, syarat tambahan "norma parameter paling kecil" dapat berubah maknanya bila $S$ bukan ortogonal.

### Bobot sebagai keputusan model

Jika pengamatan mempunyai tingkat kepentingan atau ketidakpastian yang berbeda, kita kadang memilih objektif

```math
J_w(x)=\sum_{i=1}^m w_i[(Ax)_i-b_i]^2,\quad w_i\gt 0.
```

Definisikan $D=\operatorname{diag}(\sqrt{w_1},\ldots,\sqrt{w_m})$. Maka

```math
J_w(x)=\|DAx-Db\|^2.
```

Jadi kuadrat terkecil berbobot (*weighted least squares*) adalah kuadrat terkecil biasa pada sistem yang telah diskalakan oleh $D$.

Kondisi normal menjadi

```math
A^TW(Ax-b)=0,\qquad W=D^TD=\operatorname{diag}(w_i).
```

Jika semua bobot positif, $D$ invertibel sehingga rank kolom tidak berubah. Namun prediksi terbaik dalam metrik berbobot dapat berbeda dari prediksi tanpa bobot.

Contoh model kuantitas tetap $y\approx c$ untuk dua pengamatan 2 dan 6. Tanpa bobot optimum $c=4$. Dengan bobot 3 pada pengamatan pertama dan 1 pada kedua, minimalkan $3(c-2)^2+(c-6)^2$, yang memberi $c=3$. Kedua minimizer benar terhadap objektif masing-masing.

Bobot positif bukan asumsi dekoratif. Bobot negatif dapat membuat objektif tidak lagi berupa norma kuadrat dan bahkan tak mempunyai minimum. Bobot nol mengabaikan pengamatan tertentu serta dapat mengubah rank efektif.

### Membaca hasil secara bertanggung jawab

Setiap pencocokan perlu menyatakan:

- model yang dipilih dan domain pengukurannya;
- parameter yang unik atau tidak;
- residual dan ukuran galat yang digunakan;
- satuan dan asumsi bobot;
- apakah prediksi berada dalam rentang data atau merupakan ekstrapolasi.

Galat parameter bukan residual. Residual mengukur selisih prediksi dan pengamatan yang diberikan. Ia tidak mengukur secara otomatis kedekatan terhadap parameter fisik sebenarnya, terutama jika model belum merepresentasikan sistem.

Residual kecil juga tidak membuktikan sebab-akibat. Data sedikit bisa cocok dengan sebuah kurva yang salah di luar interval pengamatan. Sebaliknya residual nonnol tidak berarti model tidak berguna; model mungkin sengaja merupakan aproksimasi sederhana.

Istilah *least squares* berarti minimum dari objektif kuadrat tertentu, bukan "jawaban terbaik bagi semua tujuan".


## Latihan bertahap

### A. Persamaan normal dan geometri

1. Tuliskan fungsi objektif untuk sistem $A=\begin{bmatrix}1\\2\\-1\end{bmatrix}$, $b=(2,1,4)^T$.
2. Temukan persamaan normal dan peminimum pada soal 1.
3. Tentukan prediksi dan residual soal 2; verifikasi ortogonalitas.
4. Ambil $A=\begin{bmatrix}1&0\\0&1\\0&0\end{bmatrix}$, $b=(2,-1,3)^T$. Temukan peminimum, prediksi, residual, nilai minimum.
5. Untuk

```math
A=\begin{bmatrix}1&0\\0&1\\1&1\end{bmatrix},\qquad b=(3,1,2)^T,
```

tentukan persamaan normal dan peminimum.

6. Hitung residual dan nilai minimum pada soal 5.
7. Untuk

```math
A=\begin{bmatrix}1&1\\1&-1\\0&1\end{bmatrix},\quad b=(4,2,3)^T,
```

hitung peminimum melalui persamaan normal.

8. Jika $A$ invertibel persegi, jelaskan mengapa peminimum kuadrat terkecil selalu sama dengan solusi tepat.
9. Jika $A=0_{3\times2}$ dan $b=(1,2,3)^T$, tentukan seluruh peminimum dan nilai minimum.
10. Buktikan jika $x_0$ memenuhi persamaan normal, maka $J(x_0+h)=J(x_0)+\|Ah\|^2$.
11. Buktikan kondisi persamaan normal perlu dan cukup memakai proyeksi ortogonal.
12. Berikan contoh inkonsistensi dengan $b\ne0$ tetapi peminimum unik $x=0$.
13. Jika $A^Tb=0$, tentukan proyeksi $b$ pada $C(A)$ dan nilai minimum kuadrat terkecil. Apakah peminimum selalu unik?
14. Jika $b=Ax_0$ dan $A$ mempunyai kolom dependen, tentukan seluruh peminimum.
15. Buktikan residual optimal ortogonal pada tiap kolom $A$ dan jelaskan mengapa kondisi ini tidak berarti tiap residual nol.

### B. Proyektor dan QR

16. Hitung matriks proyeksi $P_A$ untuk $A=(1,2,2)^T$.
17. Gunakan soal 16 untuk memproyeksikan $b=(3,1,2)^T$.
18. Untuk

```math
A=\begin{bmatrix}1&0\\0&1\\1&1\end{bmatrix},
```

hitung $P_A$ dalam bentuk matriks $3\times3$.

19. Gunakan proyektor soal 18 untuk $b=(0,3,0)^T$. Tentukan prediksi, residual, dan peminimum.
20. Buktikan $A(A^TA)^{-1}A^T$ simetris ketika $A$ mempunyai kolom independen.
21. Buktikan idempotensi proyektor tersebut.
22. Tunjukkan proyektor itu memetakan setiap anggota $C(A)$ ke dirinya sendiri.
23. Jika $A=QR$ dengan $Q^TQ=I,R$ invertibel, buktikan $P_A=QQ^T$.
24. Jelaskan mengapa $QQ^T$ untuk $Q$ ukuran $4\times2$ dengan kolom ortonormal tidak dapat sama dengan $I_4$.
25. Matriks $A$ memiliki faktorisasi

```math
Q=\begin{bmatrix}1&0\\0&3/5\\0&4/5\end{bmatrix},
\qquad R=\begin{bmatrix}2&1\\0&5\end{bmatrix}.
```

Hitung $A$, lalu peminimum untuk $b=(3,1,2)^T$.

26. Hitung prediksi serta residual soal 25 dan cek dot product dengan kolom $Q$.
27. Ambil $A=\begin{bmatrix}1&1\\1&-1\\0&2\end{bmatrix}$ dan $b=(2,1,4)^T$. Dapatkan $Q,R$ melalui Gram–Schmidt dan selesaikan kuadrat terkecil.
28. Buktikan persamaan normal untuk $A=QR$ ekuivalen dengan $Rx=Q^Tb$ jika rank kolom penuh.
29. Misalkan $A=\operatorname{diag}(1,\varepsilon)$ dengan $0\lt \varepsilon\lt 1$. Hitung $A^TA$ dan bandingkan rasio entri diagonal terbesar dan terkecil.
30. Jelaskan mengapa tidak tepat menyatakan rumus invers Gram selalu lebih baik daripada QR secara numerik.

### C. Rank kurang dari penuh dan norma terkecil

31. Untuk

```math
A=\begin{bmatrix}1&3\\1&3\\1&3\end{bmatrix},
\quad b=(2,4,6)^T,
```

tentukan prediksi optimum dan keluarga peminimum.

32. Hitung residual dan nilai minimum soal 31.
33. Tentukan peminimum norma terkecil soal 31.
34. Untuk

```math
A=\begin{bmatrix}1&2&0\\0&0&1\\0&0&0\end{bmatrix},
\quad b=(3,2,-1)^T,
```

cari keluarga solusi kuadrat terkecil dan peminimum dengan norma terkecil.

35. Untuk matriks soal 34, pilih kolom independen $B$ yang membangun $C(A)$. Hitung proyektor.
36. Buktikan bahwa untuk basis kolom ortonormal $Q_r$ dari $C(A)$, $R_r=Q_r^TA$ memiliki rank $r$ dan $A=Q_rR_r$.
37. Buktikan solusi kuadrat terkecil dari matriks rank rendah dapat diperoleh dari sistem $R_r x=Q_r^Tb$.
38. Jika rank $A=3$ dan $A$ memiliki 7 kolom, berapa jumlah parameter bebas keluarga peminimum?
39. Buktikan peminimum dengan norma parameter paling kecil adalah anggota unik keluarga yang ortogonal terhadap kernel.
40. Beri contoh yang menunjukkan peminimum unik tidak sama artinya dengan sistem konsisten.

### D. Pencocokan data dan model

41. Untuk data $(0,1),(1,4),(2,4)$, cocokkan model garis $y=c+dt$ melalui persamaan normal.
42. Hitung residual ketiga data soal 41 dan nilai objektifnya; periksa dua jumlah residual yang normal.
43. Gunakan data soal 41 tetapi hilangkan intersep (model $y=dt$). Hitung $d$ dan cek apakah jumlah residual nol.
44. Cocokkan model garis pada data $(2,1),(2,5),(2,6)$. Mengapa parameter tidak unik?
45. Untuk data $(1,2),(2,4),(4,8)$, hitung garis kuadrat terkecil dan nilai minimum.
46. Susun matriks desain untuk model $y=c_0+c_1t+c_2t^2$ dengan data pada $t=-1,0,2$.
47. Apakah model $y=c_0+c_1e^{-t}$ linear dalam parameter? Apakah model $y=c_0e^{-c_1t}$ linear dalam pasangan parameter?
48. Dua pengamatan $y=1,7$ untuk model konstan $c$. Temukan optimum tanpa bobot dan dengan bobot 2 pada data pertama serta 1 pada kedua.
49. Untuk model konstan $c$, tiga data $1,3,8$ memiliki bobot $1,2,3$. Hitung optimum berbobot.
50. Jelaskan mengapa meminimalkan residual vertikal terhadap $y$ tidak sama dengan meminimalkan jarak Euclidean titik-titik ke garis.
51. Jika model $y=c+dt$ memakai $y$ dalam kilogram dan $t$ dalam detik, tentukan satuan $c$, $d$ dan jumlah kuadrat residual.
52. Sebuah model kuadratik cocok tepat pada waktu 0,1,2. Berikan fungsi tambahan tak nol yang tidak mengubah prediksi pada ketiga waktu. Jelaskan mengapa hasil cocok tidak menjamin kemampuan ekstrapolasi.

## Pembahasan latihan

### A. Persamaan normal dan geometri

1. Variabel input berupa skalar $x$. Objektif

```math
J(x)=(x-2)^2+(2x-1)^2+(-x-4)^2.
```

2. $A^TA=6$ dan $A^Tb=2+2-4=0$. Maka $\widehat x=0$.

3. Prediksi nol, residual $(2,1,4)$. Dot product dengan kolom $A$ adalah $2+2-4=0$. Nilai minimum $4+1+16=21$.

4. Dua komponen pertama dapat dicapai tepat. Peminimum $(2,-1)$, prediksi $(2,-1,0)$, residual $(0,0,3)$, minimum 9.

5. Gram $\begin{bmatrix}2&1\\1&2\end{bmatrix}$ dan $A^Tb=(5,3)^T$. Persamaan $2x_1+x_2=5$, $x_1+2x_2=3$. Maka $x_1=7/3,x_2=1/3$.

6. Prediksi $(7/3,1/3,8/3)$, residual $(2/3,2/3,-2/3)$. Nilai minimum $12/9=4/3$.

7. Kedua kolom $a_1=(1,1,0)$ dan $a_2=(1,-1,1)$ ortogonal. Gram $\operatorname{diag}(2,3)$; ruas kanan $(6,5)^T$. Peminimum $(3,5/3)$.

8. Karena $A$ invertibel, setiap $b$ tercapai dan solusi tepat $x=A^{-1}b$ memberi nilai objektif nol. Kernel trivial, sehingga peminimum tunggal dan sama dengan solusi tepat.

9. Semua prediksi nol. Setiap vektor input merupakan peminimum. Nilai minimum $1+4+9=14$.

10. Ekspansi kuadrat memberi

```math
J(x_0+h)=J(x_0)+2h^TA^T(Ax_0-b)+\|Ah\|^2.
```

Suku tengah nol dari persamaan normal.

11. Jika $x$ peminimum, $Ax$ adalah proyeksi $b$ pada $C(A)$, sehingga $b-Ax\perp C(A)$ dan $A^T(b-Ax)=0$. Sebaliknya jika persamaan normal benar, $b-Ax$ ortogonal terhadap ruang kolom dan $Ax$ anggota ruang kolom. Dekomposisi ortogonal unik menunjukkan $Ax$ prediksi optimum.

12. Misalkan $A=(1,0)^T$, $b=(0,2)^T$. Sistem memerlukan $x=0$ dan $0=2$, inkonsisten. Kolom independen; prediksi terbaik nol dan peminimum unik $x=0$.

13. Syarat $A^Tb=0$ berarti $b\in C(A)^\perp$, sehingga proyeksi nol dan nilai minimum $\|b\|^2$. Peminimumnya semua $x$ dalam $N(A)$, unik hanya ketika kernel trivial.

14. Karena ada solusi tepat, nilai minimum 0. Seluruh peminimum $x_0+N(A)$.

15. Dari persamaan normal, $A^Tr=0$. Komponen ke-$j$ sama dengan $a_j^Tr$, sehingga ortogonal pada setiap kolom. Kondisi ini tidak berarti $r=0$ jika ruang kolom bukan seluruh kodomain; residual dapat berada pada komplemen ortogonal bukan nol.

### B. Proyektor dan QR

16. $A^TA=1+4+4=9$. Maka

```math
P_A=\frac19\begin{bmatrix}
1&2&2\\2&4&4\\2&4&4
\end{bmatrix}.
```

17. $A^Tb=3+2+4=9$. Proyeksi $A(A^Tb)/9=(1,2,2)^T$.

18. Gram $\begin{bmatrix}2&1\\1&2\end{bmatrix}$ dengan invers $\frac13\begin{bmatrix}2&-1\\-1&2\end{bmatrix}$. Maka

```math
P_A=\frac13\begin{bmatrix}
2&-1&1\\-1&2&1\\1&1&2
\end{bmatrix}.
```

19. $p=(-1,2,1)^T$, $r=(1,1,-1)^T$. Dari dua baris pertama $Ax=p$, peminimum $\widehat x=(-1,2)^T$. Baris ketiga $-1+2=1$, sesuai.

20. Gram $A^TA$ simetris, sehingga inversnya simetris: $[(A^TA)^{-1}]^T=[(A^TA)^T]^{-1}=(A^TA)^{-1}$. Ambil transpose produk proyektor dan balik urutan, hasil sama dengan semula.

21. Kalikan dua proyektor, sehingga faktor tengah $A^TA$ membatalkan satu invers:

```math
P_A^2=A(A^TA)^{-1}(A^TA)(A^TA)^{-1}A^T=P_A.
```

22. Untuk $b=Ax$, $P_Ab=A(A^TA)^{-1}(A^TA)x=Ax=b$.

23. $A^TA=R^TR$. Maka

```math
A(A^TA)^{-1}A^T
=QR(R^TR)^{-1}R^TQ^T
=QQ^T.
```

Urutan invers $(R^TR)^{-1}=R^{-1}(R^T)^{-1}$ memastikan faktor saling membatalkan.

24. $QQ^T$ mempunyai ruang kolom berdimensi 2, karena merupakan proyeksi pada span dua kolom ortonormal. Identitas $I_4$ mempunyai ruang kolom berdimensi 4. Jadi keduanya tidak sama.

25. Perkalian

```math
A=QR=\begin{bmatrix}2&1\\0&3\\0&4\end{bmatrix}.
```

$Q^Tb=(3,11/5)^T$. Selesaikan $5x_2=11/5$, jadi $x_2=11/25$. Baris pertama $2x_1+11/25=3$, sehingga $x_1=32/25$.

26. Prediksi $(3,33/25,44/25)^T$. Residual $(0,-8/25,6/25)^T$. Dot product dengan kolom pertama $Q$ adalah 0; dengan kolom kedua $(3/5)(-8/25)+(4/5)(6/25)=0$.

27. Kolom $a_1=(1,1,0)$ dan $a_2=(1,-1,2)$ sudah ortogonal. Normanya $\sqrt2,\sqrt6$. Maka

```math
Q=\begin{bmatrix}
1/\sqrt2&1/\sqrt6\\
1/\sqrt2&-1/\sqrt6\\
0&2/\sqrt6
\end{bmatrix},\qquad
R=\operatorname{diag}(\sqrt2,\sqrt6).
```

$Q^Tb=(3/\sqrt2,9/\sqrt6)^T$. Substitusi memberi $(x_1,x_2)=(3/2,3/2)$.

28. Persamaan normal adalah $(QR)^TQRx=(QR)^Tb$, yaitu $R^TRx=R^TQ^Tb$. Karena $R$ invertibel, $R^T$ juga invertibel. Kalikan dengan $(R^T)^{-1}$ dari kiri, memperoleh $Rx=Q^Tb$.

29. $A^TA=\operatorname{diag}(1,\varepsilon^2)$. Rasio diagonal maksimum/minimum pada $A$ adalah $1/\varepsilon$, pada Gram $1/\varepsilon^2$. Pembentukan Gram menguadratkan rasio ini.

30. Dalam aritmetika tepat kedua metode ekuivalen dengan rank penuh. Tetapi Gram dapat memperbesar perbedaan skala atau membuat sistem lebih sensitif akibat pembulatan. QR menghindari pembentukan Gram, walaupun implementasi QR juga harus memperhatikan stabilitas. Tidak ada jaminan satu rumus selalu lebih baik untuk setiap implementasi.

### C. Rank kurang dari penuh dan norma terkecil

31. Set $s=x_1+3x_2$. Prediksi $(s,s,s)$, sedangkan rata-rata data $(2+4+6)/3=4$. Jumlah kuadrat minimal saat $s=4$. Keluarga $(4-3t,t)$.

32. Residual $(-2,0,2)$ dan minimum $4+0+4=8$.

33. Norma terkecil terjadi ketika parameter sejajar $(1,3)$ karena ortogonal terhadap kernel span $(-3,1)$. Tuliskan $x=c(1,3)$. Syarat $x_1+3x_2=10c=4$ memberi $c=2/5$. Hasil $(2/5,6/5)$.

34. Prediksi optimum $(3,2,0)$, karena ruang kolom adalah bidang dengan koordinat ketiga nol. Maka $x_1+2x_2=3,x_3=2$, keluarga $(3-2t,t,2)$. Norma minimum memperlakukan dua komponen pertama tegak lurus kernel $(-2,1,0)$. Jadi $x_2=2x_1$ dan $5x_1=3$, menghasilkan $(3/5,6/5,2)$.

35. Pilih kolom pertama dan ketiga $B=\begin{bmatrix}1&0\\0&1\\0&0\end{bmatrix}$. $B^TB=I_2$, maka $P=BB^T=\operatorname{diag}(1,1,0)$.

36. Karena kolom $Q_r$ basis ortonormal $C(A)$, proyektor $Q_rQ_r^T$ mempertahankan setiap kolom $A$. Jadi $Q_rR_r=Q_rQ_r^TA=A$. Jika rank $R_r\lt r$, rank hasil kali $Q_rR_r$ tidak dapat mencapai $r$, kontradiksi. Maka $\operatorname{rank}R_r=r$.

37. Prediksi optimum adalah $Q_rQ_r^Tb$. Syarat $Ax=Q_rQ_r^Tb$ ekuivalen dengan $Q_rR_rx=Q_rQ_r^Tb$. Kalikan kiri dengan $Q_r^T$ untuk memberi $R_rx=Q_r^Tb$. Arah balik diperoleh dengan mengalikan kiri oleh $Q_r$.

38. Nullity $7-3=4$. Keluarga peminimum adalah $x_0+N(A)$, sehingga empat parameter bebas.

39. Dekomposisikan salah satu peminimum $x_0=u+v$ dengan $u\perp N(A)$ dan $v\in N(A)$. Semua peminimum berbentuk $u+h$, $h\in N(A)$. Kuadrat normanya $\|u\|^2+\|h\|^2$, minimal unik untuk $h=0$. Jadi peminimum norma minimum tepat $u$, anggota yang ortogonal terhadap kernel.

40. Contoh $A=(1,1)^T$, $b=(1,3)^T$. Sistem membutuhkan $x=1$ dan $x=3$, sehingga inkonsisten. Objektif $(x-1)^2+(x-3)^2=2(x-2)^2+2$ mempunyai satu peminimum $x=2$.

### D. Pencocokan data dan model

41. $\sum t=3,\sum t^2=5,\sum y=9,\sum ty=12$. Persamaan normal $3c+3d=9$, $3c+5d=12$. Maka $d=3/2$, $c=3/2$.

42. Prediksi $(3/2,3,9/2)$; residual $(-1/2,1,-1/2)$. Nilai objektif $1/4+1+1/4=3/2$. Jumlah residual nol dan jumlah berpembobot waktu $0(-1/2)+1+2(-1/2)=0$.

43. Persamaan normal menjadi $(\sum t^2)d=\sum ty$, yakni $5d=12$, sehingga $d=12/5$. Prediksi $(0,12/5,24/5)$ dan residual $(1,8/5,-4/5)$. Jumlah $1+8/5-4/5=9/5\ne0$, namun dot product dengan kolom waktu adalah $8/5-8/5=0$.

44. Semua nilai prediktor sama, sehingga prediksi seluruh data sama dengan $s=c+2d$. Nilai optimal $s=(1+5+6)/3=4$, keluarga parameter $(c,d)=(4-2t,t)$. Model tidak bisa membedakan kontribusi intersep dan slope karena pengamatan dilakukan pada nilai prediktor tunggal.

45. Ketiga data berada tepat pada $y=2t$. Karena nilai $t$ berbeda, matriks desain rank penuh kolom. Jadi garis optimum unik $c=0,d=2$, nilai minimum nol.

46.

```math
A=\begin{bmatrix}
1&-1&1\\
1&0&0\\
1&2&4
\end{bmatrix}.
```

47. Model pertama linear dalam $(c_0,c_1)$ karena $e^{-t}$ adalah koefisien diketahui untuk setiap data. Model kedua tidak linear pada pasangan $(c_0,c_1)$ karena $c_1$ berada dalam eksponen, dan keduanya saling memengaruhi nilai model.

48. Tanpa bobot $c=(1+7)/2=4$. Dengan bobot 2 dan 1, $c=(2\cdot1+1\cdot7)/3=3$.

49. Kondisi normal skalar $\sum w_i(c-y_i)=0$ memberi $c=(1\cdot1+2\cdot3+3\cdot8)/(1+2+3)=31/6$.

50. Untuk prediktor $t_i$ tetap, residual vertikal adalah $y_i-(c+dt_i)$. Jarak terpendek ke garis adalah magnitudo residual tersebut dibagi $\sqrt{1+d^2}$ dalam koordinat Euclidean dengan satuan kompatibel. Faktor ini bergantung pada slope $d$, sehingga minimisasi bukan objektif sama. Jika kedua sumbu memiliki dimensi fisik berbeda, jarak Euclidean antar koordinat bahkan memerlukan pemilihan skala yang sesuai.

51. $c$ dalam kilogram, $d$ kilogram per detik, dan jumlah kuadrat residual dalam kilogram kuadrat.

52. Tambahkan $g(t)=t(t-1)(t-2)$ atau kelipatannya. Ia bernilai nol pada ketiga waktu, namun tidak nol di tempat lain; misalnya $g(3)=6$. Data yang diberikan tidak membedakan model semula dengan model yang ditambah fungsi itu.

## Evaluasi mandiri

Maksimum 40 poin (masing-masing 4); target penguasaan 32. Cantumkan asumsi rank, konvensi residual dan interpretasi objektif.

1. Untuk

```math
A=\begin{bmatrix}1&0\\1&1\\1&2\end{bmatrix},
\qquad b=(1,2,6)^T,
```

hitung persamaan normal, peminimum, prediksi, residual dan nilai minimum.

2. Buktikan bahwa untuk setiap bentuk matriks real berhingga, persamaan normal adalah syarat perlu dan cukup untuk peminimum. Jelaskan keberadaan tanpa mengasumsikan rank penuh.
3. Untuk matriks $A=\begin{bmatrix}1&2\\1&2\\0&0\end{bmatrix}$ dan $b=(5,1,2)^T$, tentukan keluarga peminimum dan anggota norma terkecil.
4. Buktikan $P_A=A(A^TA)^{-1}A^T$ adalah proyeksi ortogonal pada ruang kolom jika $A$ rank penuh kolom.
5. Diberikan faktor QR

```math
Q=\begin{bmatrix}3/5&0\\4/5&0\\0&1\end{bmatrix},
\qquad R=\begin{bmatrix}5&2\\0&3\end{bmatrix}.
```

Gunakan QR untuk meminimalkan $\|QRx-b\|^2$ dengan $b=(1,3,6)^T$. Verifikasi residual ortogonal pada kolom $Q$.

6. Matriks $A$ berukuran $3\times5$ mempunyai rank 2. Tentukan dimensi keluarga solusi kuadrat terkecil, jelaskan keberadaan, dan berikan prosedur penyelesaian memakai basis kolom $B$ serta eliminasi.
7. Cocokkan garis dengan intersep pada data $(0,2),(1,2),(3,8)$. Hitung parameter dan nilai residual setiap titik.
8. Cocokkan model konstan $c$ untuk data $2,4,10$, masing-masing bobot $1,1,2$. Bandingkan dengan peminimum tanpa bobot.
9. Jelaskan secara aljabar dan geometris mengapa residual optimal unik tetapi parameter tidak selalu unik. Beri contoh konkret dengan matriks rank rendah.
10. Data $(0,1),(1,2),(2,3)$ cocok dengan model $y=1+t$. Susun suatu model lain yang memberi prediksi sama pada ketiga titik tetapi berbeda pada $t=3$, lalu jelaskan mengapa fit nol bukan bukti kebenaran model. Nyatakan juga mengapa perubahan unit/penskalaan residual antar pengamatan dapat memengaruhi pencocokan.

## Pembahasan evaluasi

1. Gram dan ruas kanan

```math
A^TA=\begin{bmatrix}3&3\\3&5\end{bmatrix},
\quad A^Tb=(9,14)^T.
```

Persamaan pertama memberi $x_1+x_2=3$. Kedua memberi $3(3-x_2)+5x_2=14$, sehingga $x_2=5/2,x_1=1/2$.

Prediksi $(1/2,3,11/2)$, residual $(1/2,-1,1/2)$. Nilai minimum $1/4+1+1/4=3/2$.

2. Proyeksikan $b$ pada subruang $C(A)$; proyeksi $p$ unik dan dapat dicapai oleh suatu $x$ karena $p\in C(A)$. Untuk setiap kandidat $x$, Pythagoras memberi $J(x)=\|b-p\|^2+\|p-Ax\|^2$. Jadi peminimum tepat ketika $Ax=p$. Ini ekuivalen dengan syarat $b-Ax\perp C(A)$ karena kedua komponen membentuk dekomposisi ortogonal unik. Syarat tersebut sama dengan $A^T(b-Ax)=0$, yaitu persamaan normal. Rank penuh tidak diperlukan untuk salah satu arah.

3. Prediksi berbentuk $(s,s,0)$ dengan $s=x_1+2x_2$. Objektif $(s-5)^2+(s-1)^2+4$ minimal saat $s=3$. Maka keluarga $(3-2t,t)$. Kernel span $(-2,1)$; anggota norma terkecil sejajar $(1,2)$ dan memenuhi $x_1+2x_2=3$, sehingga $(3/5,6/5)$.

4. Gram invertibel karena kolom independen. $P_A$ simetris karena Gram invers simetris, dan idempoten karena pembatalan faktor Gram ketika dikuadratkan. Citra berada di $C(A)$ karena semua keluarannya berbentuk $A$ kali suatu vektor, dan setiap vektor $Ax$ dipetakan ke dirinya. Jadi citra tepat $C(A)$, dan proyektor simetris idempoten adalah proyeksi ortogonal.

5. $Q^Tb=(3/5+12/5,6)^T=(3,6)^T$. Selesaikan $3x_2=6$ dan $5x_1+2x_2=3$, sehingga $x_2=2,x_1=-1/5$. Prediksi $Q(Rx)=Q(3,6)^T=(9/5,12/5,6)^T$. Residual $(-4/5,3/5,0)^T$ memiliki dot product nol dengan kedua kolom $Q$.

6. Nullity $5-2=3$, sehingga keluarga peminimum berdimensi tiga. Peminimum ada karena proyeksi $b$ pada ruang kolom selalu ada. Pilih dua kolom independen $B$ dari kolom pivot asal. Hitung $p=B(B^TB)^{-1}B^Tb$, lalu selesaikan $Ax=p$ melalui eliminasi. Sistem ini konsisten karena $p\in C(A)$, dan semua solusi yang diperoleh adalah seluruh peminimum.

7. $\sum t=4,\sum t^2=10,\sum y=12,\sum ty=26$. Persamaan normal

```math
3c+4d=12,\qquad4c+10d=26.
```

Diperoleh $d=15/7$ dan $c=8/7$. Prediksi pada $t=0,1,3$ adalah $(8/7,23/7,53/7)$. Residual $(6/7,-9/7,3/7)$. Periksa jumlahnya nol dan dot product dengan waktu $(-9+9)/7=0$.

8. Bobot total 4. Optimum berbobot $c=(2+4+20)/4=13/2$. Tanpa bobot $c=(2+4+10)/3=16/3$. Kedua jawaban meminimalkan objektif yang berbeda.

9. Prediksi optimum adalah proyeksi unik $p$ dari $b$ pada ruang kolom; oleh karena itu residual $b-p$ unik. Tetapi pemetaan $x\mapsto Ax$ bisa mempunyai kernel tidak trivial. Jika $x_0$ mencapai $p$, setiap $x_0+h$ dengan $Ah=0$ juga mencapai $p$, dan hanya itu yang mencapai $p$.

   Contoh $A=(1,1)$ sebagai matriks $1\times2$, $b=3$. Semua pasangan dengan $x_1+x_2=3$ memberi prediksi 3 dan residual nol. Parameter tak berhingga meskipun prediksi dan residual unik.

10. Model $y=1+t+t(t-1)(t-2)$ mempunyai prediksi $1,2,3$ pada $0,1,2$, sama dengan model garis. Pada $t=3$, model baru memberi $4+6=10$, tetapi garis memberi 4. Fit nol hanya mengukur kecocokan pada titik sampel dalam objektif dan keluarga model yang dipilih. Jika semua unit keluaran diubah dengan faktor seragam, semua residual diskalakan bersama dan minimizer fisik tidak berubah. Jika skala berbeda per pengamatan tanpa kompensasi, kontribusi relatif kuadrat residual berubah, seperti memberi bobot berbeda; model optimum dapat berubah.

### Remediasi

- Soal 1–3 salah: ulangi definisi residual, Pythagoras, dan perbedaan peminimum dengan prediksi.
- Soal 4–6 salah: ulangi bentuk proyektor, syarat invertibilitas Gram, QR tereduksi, dan basis kolom independen.
- Soal 7–8 salah: turunkan ulang persamaan normal dari matriks desain dan perhatikan bobot.
- Soal 9–10 salah: bedakan rank, residual, galat parameter, identifikasi model, dan kemampuan prediksi.

## Kredit sumber dan batas cakupan

R5a Philip Korman, *Lectures on Linear Algebra and its Applications*, 15 Agustus 2023, §5.2 hlm. cetak 134–143 (PDF 140–149), khususnya proyeksi dan ortogonalitas hlm. 135–138, kuadrat terkecil dan persamaan normal hlm. 139–141, latihan Gram serta sistem inkonsisten dengan prediksi nol hlm. 142–143. Selanjutnya §5.3.1 hlm. 146–148 (PDF 152–154) membangun faktorisasi QR penuh kolom dan bentuk hasil kali kolom ortonormal, yang digunakan di sini untuk menurunkan sistem segitiga peminimum.

Perluasan ke rank rendah, keunikan hasil prediksi dan residual tetapi tidak selalu parameter, pemilihan norma parameter terkecil, sistem QR persegi panjang dalam ruang rank rendah, pencocokan garis dan bobot merupakan pengembangan pedagogis orisinal. Dasar interpretasi model, satuan dan perbedaan estimasi terhadap data mengacu pula pada materi model serta nilai rata-rata dalam Precalculus dan CI08/CI11 yang telah dipelajari. Semua soal serta angka contoh baru disusun tanpa menyalin rangkaian latihan sumber.

Cakupan bagian ini LA09.08–LA09.10. Pseudoinvers formal, analisis stabilitas numerik tingkat lanjut, regresi statistik dan optimasi nonlinear belum menjadi pokok bahasan. Evaluasi terpadu bab Gram–Schmidt, QR, transformasi ortogonal, Hadamard dan kuadrat terkecil mengikuti pada LA09.11.
