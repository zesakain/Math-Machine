# Bab 9.1 A — Gram–Schmidt, faktorisasi QR, dan matriks ortogonal

## Menyusun kembali basis tanpa mengubah ruang

Pada bab sebelumnya kita melihat bahwa basis ortogonal memudahkan perhitungan koordinat dan proyeksi. Namun basis yang muncul dari masalah aljabar sering kali tidak ortogonal.

Bagaimana kita mengubah basis semacam itu menjadi basis ortonormal tanpa mengubah ruang yang dibentangnya? Jawabannya adalah proses Gram–Schmidt. Proses ini juga menghasilkan sebuah faktorisasi matriks yang penting, yaitu QR.

Kita akan menggunakan sifat produk dalam real, proyeksi ortogonal, kebebasan linear, basis kernel, nilai eigen, dan determinan yang telah dipelajari. Semua operasi dilakukan pada bilangan real kecuali ketika secara eksplisit membahas nilai eigen kompleks suatu matriks real.

## 1. Proses Gram–Schmidt: ortogonalitas dan bentangan setiap tahap (LA09.01)

**Ortogonalitas** berarti produk dalam bernilai nol. **Ortogonalisasi** (*orthogonalization*) berarti mengubah daftar vektor menjadi daftar saling ortogonal. Proses ini dapat membuat vektor-vektor baru jauh berbeda dari vektor awal, tetapi kita ingin menjaga bentangannya.

Metode Gram–Schmidt dinamai menurut Jørgen Pedersen Gram dan Erhard Schmidt. Prinsipnya ialah menghapus komponen yang sudah berada dalam ruang hasil tahap sebelumnya.

### Langkah pertama: satu vektor

Diberikan daftar bebas linear $w_1,\ldots,w_p$ di $\mathbb R^n$. Karena bebas linear, $w_1\ne0$. Ambil

```math
v_1=w_1.
```

Daftar yang terdiri dari satu vektor bukan nol sudah memenuhi syarat ortogonal antaranggotanya.

### Langkah kedua: menghilangkan arah yang sudah tersedia

Kita ingin membuat $v_2$ ortogonal terhadap $v_1$. Ambil $w_2$ dan kurangkan bagian yang terproyeksi pada arah $v_1$:

```math
v_2=w_2-\frac{w_2\cdot v_1}{\|v_1\|^2}v_1.
```

Karena $v_2$ merupakan residual dari proyeksi, $v_2\cdot v_1=0$. Tetapi kita masih harus memastikan dua hal:

1. $v_2$ bukan nol, agar dapat dipakai sebagai vektor basis.
2. Kedua vektor baru membentang ruang yang sama dengan $w_1,w_2$.

Keduanya dapat dibuktikan. Jika $v_2=0$, rumus di atas menyatakan bahwa $w_2$ merupakan kelipatan $v_1=w_1$. Itu bertentangan dengan kebebasan linear daftar awal.

Selain itu, $v_2$ kombinasi linear $w_1,w_2$. Jadi $\operatorname{span}\{v_1,v_2\}\subseteq\operatorname{span}\{w_1,w_2\}$. Dari rumus yang sama,

```math
w_2=v_2+\frac{w_2\cdot v_1}{\|v_1\|^2}v_1.
```

Karena $w_1=v_1$, kita juga memperoleh inklusi sebaliknya. Bentangan kedua daftar sama.

### Langkah umum

Misalkan kita sudah memperoleh $v_1,\ldots,v_{j-1}$ yang bukan nol, saling ortogonal dan membentang ruang yang sama dengan $w_1,\ldots,w_{j-1}$. Definisikan

```math
v_j=w_j-\sum_{i=1}^{j-1}\frac{w_j\cdot v_i}{\|v_i\|^2}v_i.
```

Jumlah di ruas kanan adalah proyeksi $w_j$ ke bentangan vektor-vektor yang sudah dibentuk. Maka $v_j$ merupakan residual ortogonal terhadap setiap $v_i$ untuk $i\lt j$.

Kita dapat memeriksanya langsung. Untuk $k\lt j$,

```math
\begin{aligned}
v_j\cdot v_k
&=w_j\cdot v_k-
\sum_{i=1}^{j-1}
\frac{w_j\cdot v_i}{\|v_i\|^2}(v_i\cdot v_k)\\
&=w_j\cdot v_k-
\frac{w_j\cdot v_k}{\|v_k\|^2}\|v_k\|^2\\
&=0.
\end{aligned}
```

Mengapa $v_j\ne0$? Jika $v_j=0$, rumus umum akan memberi $w_j\in\operatorname{span}\{v_1,\ldots,v_{j-1}\}$. Menurut asumsi tahap sebelumnya, itu sama dengan $\operatorname{span}\{w_1,\ldots,w_{j-1}\}$, bertentangan dengan kebebasan linear daftar awal.

Untuk menunjukkan kesamaan bentangan, perhatikan bahwa setiap $v_i$ baru merupakan kombinasi linear dari $w_1,\ldots,w_j$. Sebaliknya, dari formula Gram–Schmidt yang disusun ulang,

```math
w_j=v_j+\sum_{i=1}^{j-1}\frac{w_j\cdot v_i}{\|v_i\|^2}v_i,
```

sementara vektor awal sebelumnya sudah berada dalam bentangan $v_1,\ldots,v_{j-1}$. Oleh karena itu,

```math
\operatorname{span}\{v_1,\ldots,v_j\}=
\operatorname{span}\{w_1,\ldots,w_j\}.
```

Bukti induksi ini memberi kesimpulan yang lebih kuat daripada sekadar kesamaan bentangan di akhir. Pada setiap tahap, bagian awal daftar (*prefix*) membentang ruang yang sama. Semua vektor hasil bukan nol, sehingga tidak ada pembagian oleh nol.

Akhirnya normalisasikan setiap hasil:

```math
q_i=\frac{v_i}{\|v_i\|}.
```

Daftar $q_1,\ldots,q_p$ ortonormal dan membentang ruang awal.

### Contoh dua vektor dalam tiga dimensi

Ambil $w_1=(2,0,2)^T$ dan $w_2=(1,3,1)^T$.

```math
v_1=(2,0,2)^T,\qquad \|v_1\|^2=8.
```

Produk titik $w_2\cdot v_1=4$, sehingga

```math
v_2=(1,3,1)^T-\frac48(2,0,2)^T
=(0,3,0)^T.
```

Periksa $v_1\cdot v_2=0$. Kedua norma ialah $2\sqrt2$ dan 3. Maka basis ortonormal yang dihasilkan adalah

```math
q_1=\frac{(1,0,1)^T}{\sqrt2},
\qquad q_2=(0,1,0)^T.
```

Perhatikan bahwa $w_2$ bisa dikembalikan dari vektor-vektor baru: $w_2=\frac12 v_1+v_2$. Ini salah satu pemeriksaan kesamaan bentangan.

### Contoh tiga vektor dengan beberapa proyeksi

Ambil

```math
w_1=(1,2,2)^T,\quad
w_2=(3,1,2)^T,\quad
w_3=(5,5,-3)^T.
```

Kita mulai dari $v_1=w_1$ dengan norma kuadrat 9. Produk titik $w_2\cdot v_1=9$, jadi

```math
v_2=w_2-v_1=(2,-1,0)^T.
```

Norma kuadrat $v_2=5$.

Untuk tahap ketiga, hitung $w_3\cdot v_1=9$ dan $w_3\cdot v_2=5$. Maka

```math
v_3=w_3-v_1-v_2=(2,4,-5)^T.
```

Norma kuadrat $v_3=45$. Periksa:

```math
v_1\cdot v_2=0,\quad v_1\cdot v_3=0,\quad v_2\cdot v_3=0.
```

Ketiga hasil bukan nol, saling ortogonal, dan hubungan rekonstruksi $w_1=v_1$, $w_2=v_1+v_2$, $w_3=v_1+v_2+v_3$ menunjukkan kesamaan bentangan. Karena ketiga hasil bebas linear, ketiga vektor awal juga bebas linear.

Setelah normalisasi kita memperoleh

```math
q_1=\frac{(1,2,2)^T}{3},\quad
q_2=\frac{(2,-1,0)^T}{\sqrt5},\quad
q_3=\frac{(2,4,-5)^T}{3\sqrt5}.
```

### Bagaimana ketika daftar awal tergantung linear?

Jika daftar awal tidak bebas linear, suatu residual dapat menjadi nol. Misalnya $w_1=(1,1)^T$ dan $w_2=(2,2)^T$. Setelah mengambil $v_1=w_1$, kita memperoleh $v_2=w_2-2v_1=0$.

Kita tidak boleh menormalisasi $v_2$. Dalam prosedur untuk mencari basis bentangan daftar yang mungkin tergantung, kita dapat melewati vektor residual nol. Kita mempertahankan daftar basis ortonormal yang sudah ada dan menangani vektor awal berikutnya.

Alasan mengapa penghapusan itu sah: residual nol berarti vektor awal bersangkutan telah berada dalam bentangan daftar sebelumnya. Menghapus residual nol tidak mengubah bentangan yang sudah diperoleh.

Gram–Schmidt standar dengan asumsi bebas linear tidak menjumpai kegagalan tersebut dalam aritmetika eksak. Pada perhitungan terbatas, residual yang sangat kecil tidak otomatis berarti nol. Pemilihan toleransi dan metode numerik memerlukan analisis galat; kita tidak akan menggunakan aturan pembulatan sebagai definisi kebebasan linear.

**Dasar pengetahuan.** Bukti Gram–Schmidt memerlukan tiga hal sekaligus: ortogonalitas, ketaknol-an, dan invariansi bentangan di setiap tahap. Menunjukkan bahwa produk titik antaranggotanya nol saja tidak cukup untuk membuktikan bahwa hasilnya merupakan basis.

## 2. Ortonormalisasi kernel, ruang eigen, dan proyeksi (LA09.02)

Gram–Schmidt bekerja pada sembarang subruang berdimensi hingga jika kita sudah memiliki basisnya. Ia tidak hanya berlaku pada daftar yang berasal dari kolom sebuah matriks.

### Basis ortonormal ruang nol

Ambil matriks baris $A=\begin{pmatrix}1&1&1\end{pmatrix}$. Ruang nolnya terdiri dari $x=(x_1,x_2,x_3)^T$ dengan $x_1+x_2+x_3=0$.

Ambil parameter bebas $x_2=s$, $x_3=t$. Maka

```math
x=s(-1,1,0)^T+t(-1,0,1)^T.
```

Basis kernel adalah $w_1=(-1,1,0)^T$, $w_2=(-1,0,1)^T$. Kedua vektor tidak ortogonal karena produk titiknya 1.

Terapkan Gram–Schmidt:

```math
v_1=(-1,1,0)^T,\qquad \|v_1\|^2=2.
```

Kemudian

```math
v_2=(-1,0,1)^T-\frac12(-1,1,0)^T
=(-1/2,-1/2,1)^T.
```

Norma $v_2=\sqrt6/2$, sehingga

```math
q_1=\frac{(-1,1,0)^T}{\sqrt2},
\qquad q_2=\frac{(-1,-1,2)^T}{\sqrt6}.
```

Periksa $Aq_1=Aq_2=0$ dan $q_1\cdot q_2=0$. Keduanya bernorma satu, dan kernel berdimensi dua, sehingga hasilnya memang basis ortonormal kernel.

### Proyeksi setelah ortonormalisasi

Sekarang kita ingin memproyeksikan $b=(3,1,2)^T$ ke $W=N(A)$. Dengan basis ortonormal yang baru diperoleh,

```math
b\cdot q_1=\frac{-3+1+0}{\sqrt2}=-\sqrt2,
\qquad
b\cdot q_2=\frac{-3-1+4}{\sqrt6}=0.
```

Maka

```math
\operatorname{proj}_W b=-\sqrt2\,q_1=(1,-1,0)^T.
```

Residual $b-\operatorname{proj}_W b=(2,2,2)^T$ ortogonal terhadap semua vektor $x$ yang jumlah komponennya nol. Dengan demikian proyeksi terverifikasi.

Kita dapat memeriksa menggunakan geometri bidang. Bidang $W$ memiliki vektor normal $(1,1,1)^T$. Mengurangkan komponen sepanjang vektor normal itu juga memberi hasil yang sama. Gram–Schmidt berguna bahkan ketika normal atau bentuk geometris subruangnya tidak terlihat langsung.

### Basis ortonormal ruang eigen

Untuk sebuah matriks persegi $H$ dengan nilai eigen $\lambda$, ruang eigen adalah $E_\lambda=N(H-\lambda I)$. Ini adalah subruang. Karena Gram–Schmidt hanya membentuk kombinasi linear dari vektor-vektor di ruang tersebut, semua hasil tetap berada dalam ruang eigen yang sama.

Contoh ambil $a=(1,1,1)^T$ dan

```math
H=2I_3+aa^T=\begin{pmatrix}3&1&1\\1&3&1\\1&1&3\end{pmatrix}.
```

Jika $a^Tx=0$, maka $Hx=2x$. Sebaliknya, jika $Hx=2x$, maka $a(a^Tx)=0$. Karena $a\ne0$, ini mengharuskan $a^Tx=0$. Jadi $E_2=N(a^T)$, yakni bidang kernel pada contoh sebelumnya.

Basis ortonormal $E_2$ adalah $q_1,q_2$ yang sudah dihitung. Selain itu $Ha=2a+a(a^Ta)=5a$, sehingga $a/\sqrt3$ adalah vektor satuan eigen untuk nilai eigen 5. Vektor $a$ ortogonal terhadap seluruh $E_2$.

Batas penting: apabila kita mencampurkan vektor eigen dari nilai eigen yang berbeda dan mengortogonalkan semuanya sembarangan, kombinasi barunya belum tentu menjadi vektor eigen. Gram–Schmidt mempertahankan **subruang yang dibentang**, bukan identitas nilai eigen pada setiap vektor apabila daftar mencampur ruang eigen berlainan. Untuk matriks simetris terdapat teorema tambahan yang menjamin struktur basis eigen ortonormal; pembahasan tersebut menyusul.

**Dasar pengetahuan.** Kernel dan ruang eigen adalah subruang; Gram–Schmidt menjaga bentangan setiap tahap. Karena itu keluaran metode tetap memenuhi kendala homogen atau eigen yang bersangkutan.

## 3. Faktorisasi QR tereduksi dari Gram–Schmidt (LA09.03)

**Faktorisasi** berarti menyatakan matriks sebagai hasil kali beberapa faktor. Faktorisasi **QR** memakai matriks $Q$ berkolom ortonormal dan matriks $R$ berbentuk segitiga atas. Huruf $Q,R$ adalah notasi konvensional.

Misalkan $A=[\,w_1\ \cdots\ w_n\,]$ berukuran $m\times n$, dengan $m\ge n$, dan seluruh kolom bebas linear. Gram–Schmidt menghasilkan basis ortonormal $q_1,\ldots,q_n$ dari ruang kolom $C(A)$. Bentuk matriks

```math
Q=[\,q_1\ \cdots\ q_n\,]\in\mathbb R^{m\times n}.
```

Karena bentangan setiap tahap dipertahankan, $w_j$ merupakan kombinasi dari $q_1,\ldots,q_j$ saja.

```math
w_j=r_{1j}q_1+\cdots+r_{jj}q_j.
```

Koefisiennya sederhana karena basis ortonormal:

```math
r_{ij}=q_i\cdot w_j,\qquad 1\le i\le j.
```

Untuk $i\gt j$, vektor $q_i$ ortogonal terhadap bentangan $w_1,\ldots,w_{i-1}$, yang memuat $w_j$. Maka $r_{ij}=0$.

Definisikan matriks segitiga atas

```math
R=\begin{pmatrix}
r_{11}&r_{12}&\cdots&r_{1n}\\
0&r_{22}&\cdots&r_{2n}\\
\vdots&\vdots&\ddots&\vdots\\
0&0&\cdots&r_{nn}
\end{pmatrix}\in\mathbb R^{n\times n}.
```

Kolom ke-$j$ dari $QR$ sama dengan kombinasi $q_i$ di atas, sehingga

```math
\boxed{A=QR}.
```

Ini disebut QR **tereduksi** (*reduced QR*, juga dikenal sebagai *thin QR*). Jika $m\gt n$, kita hanya menyimpan $n$ kolom ortonormal yang diperlukan oleh ruang kolom, bukan seluruh $m$ kolom basis ortonormal dari ruang $\mathbb R^m$.

### Mengapa diagonal $R$ positif?

Dalam Gram–Schmidt, vektor $v_j$ adalah residual ortogonal dari $w_j$ setelah menghapus proyeksi ke bentangan sebelumnya. Definisikan $q_j=v_j/\|v_j\|$. Dari rumus residual,

```math
w_j=\sum_{i\lt j}(q_i\cdot w_j)q_i+v_j.
```

Ambil produk titik dengan $q_j$. Semua suku sebelumnya lenyap karena ortogonalitas. Maka

```math
r_{jj}=q_j\cdot w_j=q_j\cdot v_j=\|v_j\|\gt 0.
```

Syarat positif muncul dari pilihan normalisasi yang konsisten. Karena semua diagonal $R$ bukan nol, $R$ invertibel.

Ini memberikan cara lain untuk memahami mengapa kolom $A$ bebas: ia dapat ditulis sebagai hasil kali $Q$ dengan kolom bebas dan $R$ yang invertibel.

### Rumus ringkas untuk $R$

Kolom $Q$ ortonormal, sehingga $Q^TQ=I_n$. Kalikan $A=QR$ dari kiri dengan $Q^T$:

```math
R=Q^TA.
```

Rumus ini juga memberi setiap entri $r_{ij}=q_i^Tw_j$, termasuk nol di bawah diagonal. Ia sah pada QR tereduksi tanpa memerlukan $Q$ persegi.

### Contoh QR tereduksi

Ambil matriks

```math
A=\begin{pmatrix}2&1\\0&3\\2&1\end{pmatrix}.
```

Kolomnya merupakan dua vektor pada contoh Gram–Schmidt bagian 1. Kita telah menemukan $q_1=(1,0,1)^T/\sqrt2$ dan $q_2=(0,1,0)^T$. Bentuk

```math
Q=\begin{pmatrix}
1/\sqrt2&0\\
0&1\\
1/\sqrt2&0
\end{pmatrix}.
```

Koefisien $r_{11}=\|w_1\|=2\sqrt2$, $r_{12}=q_1\cdot w_2=\sqrt2$, $r_{22}=3$. Maka

```math
R=\begin{pmatrix}2\sqrt2&\sqrt2\\0&3\end{pmatrix}.
```

Periksa perkalian $QR$:

```math
2\sqrt2\,q_1=(2,0,2)^T=w_1,\qquad
\sqrt2\,q_1+3q_2=(1,3,1)^T=w_2.
```

Kedua kolom cocok, sehingga faktorisasi benar.

### Contoh QR persegi

Gunakan tiga vektor $w_1,w_2,w_3$ pada contoh tiga dimensi bagian 1. Kita sudah mengetahui $w_1=v_1$, $w_2=v_1+v_2$, dan $w_3=v_1+v_2+v_3$.

Panjang $v_1,v_2,v_3$ masing-masing adalah $3,\sqrt5,3\sqrt5$. Karena $v_i=\|v_i\|q_i$,

```math
R=\begin{pmatrix}
3&3&3\\
0&\sqrt5&\sqrt5\\
0&0&3\sqrt5
\end{pmatrix}.
```

Matriks $Q$ mempunyai tiga kolom ortonormal yang telah dihitung. Kita dapat merekonstruksi matriks semula tanpa mengulangi proses eliminasi.

### Ketunggalan QR dengan diagonal positif

Misalkan $A=QR=\widetilde Q\widetilde R$ adalah dua QR tereduksi dari matriks yang sama, semua kolom $Q,\widetilde Q$ ortonormal, kedua $R$ segitiga atas dan diagonalnya positif.

Karena $R,\widetilde R$ invertibel, $Q$ dan $\widetilde Q$ memiliki ruang kolom sama, yaitu $C(A)$.

Dari persamaan, $Q=\widetilde Q\widetilde R R^{-1}$. Matriks $S=\widetilde R R^{-1}$ berbentuk segitiga atas, dan diagonalnya positif. Karena kolom $Q$ serta $\widetilde Q$ ortonormal,

```math
I=Q^TQ=S^T\widetilde Q^T\widetilde Q S=S^TS.
```

Jadi $S$ persegi ortogonal. Matriks segitiga atas yang ortogonal harus merupakan matriks diagonal dengan diagonal $\pm1$ (dibuktikan di bagian 6). Karena diagonal $S$ positif, semua diagonal satu, sehingga $S=I$. Maka $Q=\widetilde Q$ dan $R=\widetilde R$.

Tanpa syarat diagonal positif, tanda kolom $Q$ dan baris terkait dari $R$ dapat diubah bersama-sama tanpa mengubah $A$. Ketunggalan memerlukan konvensi tanda.

### Bagaimana QR membantu sistem?

Jika $A$ persegi nonsingular, QR menghasilkan $Q^T=Q^{-1}$, sehingga sistem $Ax=b$ ekuivalen dengan

```math
Rx=Q^Tb.
```

Kita dapat menyelesaikannya dengan substitusi mundur. Bila $A$ persegi panjang berkolom bebas, persamaan yang sama muncul dalam solusi kuadrat terkecil, yang akan dibuktikan pada bagian tersendiri. Kita tidak menyimpulkan bahwa setiap sistem persegi panjang otomatis konsisten, hanya karena faktorisasi QR ada.

**Dasar pengetahuan.** QR berasal dari perubahan basis dan koefisien ortonormal, bukan dari tebakan bentuk matriks. Sifat segitiga atas dan diagonal positif mengikuti residual Gram–Schmidt serta kesamaan bentangan setiap tahap.

## 4. Kolom ortonormal pada matriks persegi panjang (LA09.04)

Misalkan $Q$ berukuran $m\times n$ dengan kolom $q_1,\ldots,q_n$ yang ortonormal, $m\ge n$. Entri $(i,j)$ dari $Q^TQ$ adalah $q_i\cdot q_j$. Maka

```math
Q^TQ=I_n.
```

Apakah kita juga dapat menyatakan $QQ^T=I_m$? Tidak jika $m\gt n$.

Matriks $QQ^T$ berukuran $m\times m$, tetapi ranknya paling tinggi $n$. Pada matriks tinggi dengan $m\gt n$, rank tersebut lebih kecil dari rank $I_m$ yang sama dengan $m$. Jadi $QQ^T$ bukan identitas pada seluruh ruang keluaran.

### $QQ^T$ adalah matriks proyeksi

Untuk sembarang $b\in\mathbb R^m$,

```math
QQ^Tb=\sum_{i=1}^{n}(q_i\cdot b)q_i.
```

Ini adalah rumus proyeksi ortogonal ke ruang $C(Q)$. Jika $b\in C(Q)$, ada $x$ dengan $b=Qx$, sehingga $QQ^Tb=QQ^TQx=Qx=b$. Tetapi jika $b$ berada di komplemen ortogonal $C(Q)$, maka $Q^Tb=0$ dan $QQ^Tb=0$.

Proyektor $P=QQ^T$ simetris dan idempoten:

```math
P^T=P,\qquad
P^2=QQ^TQQ^T=Q I_n Q^T=P.
```

Pemetaan $Q$ sendiri tidak sama dengan proyektor $P$: $Q$ menerima koordinat berdimensi $n$ dan membentuk vektor dalam $C(Q)$, sedangkan $P$ menerima vektor berdimensi $m$ dan menghapus bagian ortogonal terhadap $C(Q)$.

### Contoh

Gunakan $Q$ dari faktorisasi QR tereduksi bagian sebelumnya:

```math
Q=\begin{pmatrix}1/\sqrt2&0\\0&1\\1/\sqrt2&0\end{pmatrix}.
```

Maka $Q^TQ=I_2$, tetapi

```math
QQ^T=
\begin{pmatrix}
1/2&0&1/2\\
0&1&0\\
1/2&0&1/2
\end{pmatrix}.
```

Ini bukan $I_3$. Ia memproyeksikan $(a,b,c)^T$ ke $((a+c)/2,b,(a+c)/2)^T$, yaitu titik pada bidang dengan komponen pertama dan ketiga sama.

Sebagai noncontoh terhadap $QQ^T=I_m$, ambil vektor $(1,0,-1)^T$. Proyektor memberi nol, padahal identitas akan mengembalikan vektor bukan nol itu.

### Apakah $Q^T$ merupakan invers?

Untuk $Q$ persegi panjang berkolom ortonormal, $Q^TQ=I_n$ menyatakan $Q^T$ adalah **invers kiri**. Ini berarti $Q^T(Qx)=x$ untuk setiap $x\in\mathbb R^n$. Tetapi $QQ^T$ bukan identitas pada seluruh $\mathbb R^m$ jika $m\gt n$, sehingga $Q^T$ bukan invers dua sisi.

Pada ruang kolom $C(Q)$ saja, $Q^T$ benar-benar memulihkan koordinat unik dari vektor. Pembedaan domain dan kodomain tersebut mencegah kita membalik matriks persegi panjang seolah-olah matriks persegi biasa.

### Kasus rank kurang dari jumlah kolom

Gram–Schmidt standar terhadap $n$ kolom membutuhkan semua residual positif normanya. Jika $A$ tergantung kolom, suatu residual nol muncul. Kita tidak mampu menghasilkan $n$ kolom ortonormal dari ruang kolom yang hanya berdimensi $r\lt n$.

Salah satu pilihan adalah mencari basis ruang kolom dahulu, lalu melakukan Gram–Schmidt pada basis tersebut. Hasilnya $Q_r$ berukuran $m\times r$, dengan $Q_r^TQ_r=I_r$. Untuk $S=Q_r^TA$ berukuran $r\times n$, berlaku $A=Q_rS$. Bukti: setiap kolom $A$ berada di $C(Q_r)$ dan $Q_rQ_r^T$ bertindak sebagai identitas pada ruang itu. Matriks $S$ tidak harus berbentuk segitiga persegi terbalik seperti $R$ pada kasus full-column-rank.

QR dengan kolom tergantung dapat didefinisikan dengan pelengkapan basis atau permutasi kolom dan faktor segitiga yang memiliki entri diagonal nol, tetapi ketunggalan serta invertibilitas $R$ tidak mengikuti teorema sebelumnya. Demikian pula matriks lebar $m\lt n$ tidak dapat memiliki $n$ kolom ortonormal dalam $\mathbb R^m$.

Kita tidak boleh memaksakan rumus QR tereduksi full-column-rank ke situasi yang tidak memenuhi syarat tersebut.

**Dasar pengetahuan.** $Q^TQ=I_n$ adalah identitas di ruang koordinat. $QQ^T$ adalah proyektor di ruang ambient. Kedua matriks bahkan dapat berbeda ukuran; tidak ada alasan menganggapnya sama.

## 5. Matriks ortogonal persegi dan pelestarian geometri (LA09.05)

Matriks real persegi $Q\in\mathbb R^{n\times n}$ disebut **matriks ortogonal** jika kolom-kolomnya ortonormal. Ini setara dengan

```math
Q^TQ=I_n.
```

Karena $Q$ persegi, identitas tersebut membuat $Q$ invertibel dan $Q^T$ invers dua sisinya. Cara membuktikan invertibilitas: jika $Qx=0$, maka $x=Q^TQx=0$. Jadi kolom bebas linear; untuk matriks persegi, itu setara dengan invertibilitas.

Maka

```math
Q^{-1}=Q^T,\qquad QQ^T=I_n.
```

Sebaliknya jika $Q^{-1}=Q^T$, perkalian $Q^TQ=I_n$ menegaskan kolom ortonormal. Karena $QQ^T=I_n$, produk titik setiap pasangan baris juga nol untuk baris berbeda dan satu untuk baris yang sama. Jadi baris-baris matriks ortogonal juga ortonormal.

### Pelestarian produk dalam, panjang, dan sudut

Untuk $x,y\in\mathbb R^n$,

```math
(Qx)\cdot(Qy)=x^TQ^TQy=x^Ty=x\cdot y.
```

Dengan mengambil $y=x$, kita memperoleh $\|Qx\|^2=\|x\|^2$ dan karenanya $\|Qx\|=\|x\|$.

Untuk vektor bukan nol $x,y$, citra mereka juga bukan nol karena panjang dipertahankan. Rumus cosinus memberi

```math
\frac{(Qx)\cdot(Qy)}{\|Qx\|\,\|Qy\|}
=\frac{x\cdot y}{\|x\|\,\|y\|}.
```

Jadi sudut antara vektor dipertahankan. Jarak juga dipertahankan karena linearitas:

```math
\|Qx-Qy\|=\|Q(x-y)\|=\|x-y\|.
```

Matriks ortogonal menentukan suatu isometri linear. **Isometri** (*isometry*, dari Yunani *isos*, sama, dan *metron*, ukuran) ialah pemetaan yang mempertahankan jarak. Translasi juga isometri, tetapi pada umumnya bukan pemetaan linear karena menaikkan titik nol menjadi vektor bukan nol.

Sifat pelestarian panjang ini sebenarnya juga berlaku bagi $Q$ persegi panjang berkolom ortonormal, karena $Q^TQ=I$ tetap sah. Perbedaannya ialah ia bukan isometri bijektif terhadap seluruh ruang ambient yang lebih besar.

### Determinan dan sifat tertutup

Ambil determinan pada persamaan $Q^TQ=I$.

```math
1=\det(Q^TQ)=\det(Q^T)\det(Q)=(\det Q)^2.
```

Karena determinannya real, $\det Q=+1$ atau $\det Q=-1$. Matriks ortogonal tidak mengubah faktor volume absolut: $|\det Q|=1$.

Tanda $+1$ mempertahankan orientasi, sedangkan $-1$ membalik orientasi. Kedua tanda tetap mempertahankan panjang, sudut dan volume absolut.

Jika $P,Q$ sama-sama ortogonal berukuran $n\times n$,

```math
(PQ)^T(PQ)=Q^TP^TPQ=Q^TIQ=I.
```

Jadi hasil kalinya ortogonal. Transpos $Q^T$ juga ortogonal karena $(Q^T)^TQ^T=QQ^T=I$. Invers $Q^{-1}$ adalah transpos, sehingga ikut ortogonal.

Himpunan seluruh matriks ortogonal ukuran $n$ ditulis $O(n)$, grup ortogonal. Istilah grup di sini merujuk pada himpunan yang tertutup di bawah perkalian, memiliki identitas dan invers, serta memenuhi asosiativitas perkalian. Subgrup dengan determinan $+1$ ditulis $SO(n)$.

Contoh $Q=\operatorname{diag}(-1,1,-1)$ ortogonal karena $Q^TQ=I_3$. Determinannya $(-1)(1)(-1)=1$. Matriks ini membalik dua sumbu tetapi mempertahankan orientasi total. Jadi tanda determinan tidak dapat ditebak hanya dari adanya satu atau beberapa entri negatif.

**Dasar pengetahuan.** Ortogonalitas matriks merupakan definisi aljabar; invers transpos dan pelestarian ukuran adalah teorema hasil perkalian matriks. Det $\pm1$ berasal dari identitas determinan, bukan kesimpulan dari contoh rotasi saja.

## 6. Klasifikasi O(2), nilai eigen, dan bentuk segitiga (LA09.06)

### Klasifikasi semua matriks ortogonal bidang

Ambil matriks ortogonal $2\times2$ dengan kolom pertama $(a,c)^T$. Karena panjang kolom pertama satu,

```math
a^2+c^2=1.
```

Maka terdapat sudut $\theta$ dengan $a=\cos\theta$ dan $c=\sin\theta$.

Kolom kedua harus panjang satu serta ortogonal terhadap kolom pertama. Himpunan semua vektor ortogonal terhadap $(a,c)^T$ di $\mathbb R^2$ adalah garis yang dibentang oleh $(-c,a)^T$. Vektor $( -c,a)^T$ sudah bernorma satu, jadi ada tepat dua kemungkinan kolom kedua: $(-c,a)^T$ atau $(c,-a)^T$.

Kasus pertama:

```math
Q_+=\begin{pmatrix}\cos\theta&-\sin\theta\\
\sin\theta&\cos\theta\end{pmatrix}.
```

Determinannya $\cos^2\theta+\sin^2\theta=1$. Matriks ini merupakan rotasi terhadap titik asal dengan sudut $\theta$ berlawanan arah jarum jam.

Kasus kedua:

```math
Q_-=\begin{pmatrix}\cos\theta&\sin\theta\\
\sin\theta&-\cos\theta\end{pmatrix}.
```

Determinan $-\cos^2\theta-\sin^2\theta=-1$.

Mengapa kasus kedua merupakan refleksi? Ambil matriks rotasi $R_\alpha$ dan refleksi pada sumbu pertama $F=\operatorname{diag}(1,-1)$. Refleksi pada garis yang membentuk sudut $\alpha$ terhadap sumbu pertama dapat dilakukan dengan memutar ke sumbu pertama, melakukan refleksi, dan memutar kembali.

```math
R_\alpha F R_{-\alpha}
=\begin{pmatrix}\cos(2\alpha)&\sin(2\alpha)\\
\sin(2\alpha)&-\cos(2\alpha)\end{pmatrix}.
```

Dengan $\alpha=\theta/2$, kita mendapatkan bentuk $Q_-$. Sudut $\theta$ yang tampil di entri matriks refleksi adalah **dua kali** sudut garis refleksinya.

Jadi setiap matriks ortogonal bidang adalah rotasi atau refleksi pada garis melalui titik asal, dengan klasifikasi berdasarkan tanda determinan. Ini klaim khusus dimensi dua; matriks ortogonal berdimensi lebih tinggi dapat memiliki struktur lebih beragam.

Contoh

```math
Q=\begin{pmatrix}0&1\\1&0\end{pmatrix}
```

memiliki det $-1$ dan menukar komponen $(x,y)\mapsto(y,x)$. Garis refleksinya $y=x$, sudut $\pi/4$ terhadap sumbu pertama. Di bentuk $Q_-$, $\theta=\pi/2$.

### Matriks ortogonal dengan blok diketahui

Diberikan matriks ortogonal $3\times3$ yang blok kiri atasnya adalah rotasi bidang $2\times2$:

```math
Q=\begin{pmatrix}
\cos\theta&-\sin\theta&a\\
\sin\theta&\cos\theta&b\\
c&d&e
\end{pmatrix}.
```

Dua kolom pertama sudah mempunyai panjang kuadrat 1 dari dua komponen atas. Karena kolom lengkap wajib bernorma satu, $c=d=0$. Dua komponen atas dari kolom pertama dan kedua membentuk basis $\mathbb R^2$. Agar kolom ketiga ortogonal terhadap keduanya, $(a,b)^T=(0,0)^T$.

Akhirnya norma kolom ketiga memberi $e^2=1$, yaitu $e=\pm1$. Semua isian yang sah adalah blok rotasi planar dan entri terakhir $\pm1$. Syarat orientasi positif akan memilih $e=1$; tanpa syarat tambahan, keduanya mungkin.

### Nilai eigen real

Misalkan $Q$ ortogonal real, dan $Qx=\lambda x$ dengan $x\ne0$ serta $\lambda\in\mathbb R$. Pelestarian panjang memberi

```math
\|x\|=\|Qx\|=\|\lambda x\|=\lvert\lambda\rvert\|x\|.
```

Karena $\|x\|\gt 0$, $\lvert\lambda\rvert=1$. Jadi semua nilai eigen real dari matriks ortogonal merupakan $+1$ atau $-1$.

Bukan berarti semua matriks ortogonal harus memiliki nilai eigen real. Contoh rotasi $90^\circ$:

```math
R=\begin{pmatrix}0&-1\\1&0\end{pmatrix}.
```

Polinomial karakteristiknya $\lambda^2+1$, sehingga nilai eigennya $i,-i$ dan tidak ada yang real.

### Nilai eigen kompleks

Matriks real $Q$ tetap dapat bekerja pada vektor kompleks. Untuk $z\in\mathbb C^n$, gunakan norma kompleks

```math
\|z\|_{\mathbb C}^2=z^*z=\sum_i\lvert z_i\rvert^2,
```

dengan $z^*=\overline z^T$ adalah transpos-konjugat. Karena $Q$ real, $Q^*=Q^T$. Maka

```math
\|Qz\|_{\mathbb C}^2=z^*Q^*Qz=z^*z.
```

Jika $Qz=\lambda z$, $z\ne0$ dan $\lambda\in\mathbb C$, maka

```math
\|z\|_{\mathbb C}=\lvert\lambda\rvert\|z\|_{\mathbb C}.
```

Jadi setiap nilai eigen kompleks mempunyai modulus satu. Ia terletak pada lingkaran satuan bidang kompleks. Tidak sah menggunakan $z^Tz$ sebagai norma kompleks, karena kuadrat tanpa konjugasi dapat saling menghilangkan.

### Matriks ortogonal segitiga

Misalkan $Q$ segitiga atas dan ortogonal. Kolom pertama hanya mungkin memiliki entri tidak nol pada baris pertama. Karena panjangnya satu, $q_{11}=\pm1$.

Untuk setiap kolom berikutnya, ortogonalitas terhadap kolom pertama memaksa entri pada baris pertama nol. Jadi seluruh entri baris pertama di kanan diagonal nol.

Setelah menghapus baris dan kolom pertama, blok tersisa adalah matriks segitiga atas yang masih memiliki kolom ortonormal. Ulangi argumen tersebut sampai ukuran satu. Maka

```math
Q=\operatorname{diag}(\varepsilon_1,\ldots,\varepsilon_n),
\qquad \varepsilon_i\in\{1,-1\}.
```

Kebalikannya jelas: setiap matriks diagonal dengan tanda $\pm1$ memiliki kolom ortonormal. Untuk matriks segitiga bawah, ambil transpos untuk mengurangi ke kasus segitiga atas.

Teorema ini menutup langkah terakhir bukti ketunggalan QR positif di bagian 3. Jika sebuah matriks sekaligus ortogonal dan segitiga atas berdiagonal positif, ia identitas.

**Dasar pengetahuan.** Klasifikasi $O(2)$ diturunkan dari panjang satu dan ortogonalitas kolom dalam ruang berdimensi dua. Batas nilai eigen dibuktikan dari pelestarian norma, termasuk norma kompleks yang benar. Bentuk segitiga dibuktikan dengan induksi atas ukuran matriks.

## 7. Determinan kolom ortogonal dan ketaksamaan Hadamard (LA09.07)

Pada bab determinan, kita melihat bahwa determinan absolut sebuah matriks persegi mengukur volume paralelotop yang dibentang oleh vektor-vektor kolomnya. Dalam $\mathbb R^3$ ia adalah volume paralelipiped, yaitu bangun ruang dengan enam sisi berjajar.

Apa yang dapat kita katakan mengenai volume jika panjang masing-masing kolom tetap?

### Determinan matriks dengan kolom ortogonal

Misalkan $A=[\,a_1\ \cdots\ a_n\,]$ persegi dengan kolom saling ortogonal. Jika semua kolom bukan nol, mereka bebas linear. Dengan normalisasi, kita memperoleh

```math
Q=\left[\frac{a_1}{\|a_1\|}\ \cdots\
\frac{a_n}{\|a_n\|}\right],
\qquad R=\operatorname{diag}(\|a_1\|,\ldots,\|a_n\|).
```

Maka $A=QR$, $Q$ ortogonal dan $\det Q=\pm1$. Karena determinan matriks diagonal adalah produk diagonal,

```math
|\det A|
=|\det Q||\det R|
=\prod_{j=1}^{n}\|a_j\|.
```

Jika salah satu kolom nol, determinan nol dan produk panjang juga nol. Jadi kesamaan tetap berlaku, tetapi bukan melalui normalisasi kolom nol.

### Ketaksamaan Hadamard umum

Ketaksamaan ini dinamai menurut Jacques Hadamard. Untuk setiap matriks real persegi $A=[\,a_1\ \cdots\ a_n\,]$,

```math
\boxed{\lvert\det A\rvert\le
\prod_{j=1}^{n}\|a_j\|}.
```

Bukti terlebih dahulu untuk kolom bebas linear. Faktorkan $A=QR$ dengan QR persegi dan diagonal $R$ positif. Karena $Q$ ortogonal,

```math
|\det A|=|\det Q||\det R|
=\prod_{j=1}^{n}r_{jj}.
```

Di Gram–Schmidt, setiap kolom awal memiliki dekomposisi

```math
a_j=\sum_{i=1}^{j}r_{ij}q_i.
```

Karena $q_i$ ortonormal, Pythagoras memberi

```math
\|a_j\|^2=\sum_{i=1}^{j}r_{ij}^2\ge r_{jj}^2.
```

Maka $r_{jj}\le\|a_j\|$ untuk tiap $j$. Dengan mengalikan semua ketaksamaan positif tersebut, diperoleh ketaksamaan Hadamard.

Jika kolom $A$ tergantung linear, determinan nol. Produk panjang tidak negatif, sehingga ketaksamaan tetap benar. Bukti ini tidak memaksakan QR full-rank pada matriks yang singular.

### Syarat kesamaan

Ketaksamaan berubah menjadi kesamaan dalam dua keadaan.

- Jika ada kolom nol, kedua ruas nol. Ini adalah kasus degenerat, dan kolom-kolom lainnya tidak harus saling ortogonal.
- Jika semua kolom bukan nol, kesamaan berlaku tepat ketika seluruh kolom saling ortogonal.

Untuk membuktikan keadaan kedua, andaikan semua kolom bukan nol dan kesamaan berlaku. Produk panjang positif, sehingga determinan absolut juga positif. Matriks nonsingular, dan QR dengan diagonal positif tersedia.

Karena setiap $r_{jj}/\|a_j\|\le1$ dan positif, produk rasio hanya bisa sama dengan satu jika semua rasio sama dengan satu. Maka $r_{jj}=\|a_j\|$ untuk setiap $j$. Dari persamaan norma kuadrat di atas, seluruh koefisien $r_{ij}$ dengan $i\lt j$ harus nol.

Dengan demikian, $a_j=r_{jj}q_j$ untuk setiap $j$. Karena basis $q_i$ ortonormal, seluruh kolom awal saling ortogonal. Sebaliknya, jika seluruh kolom bukan nol saling ortogonal, hasil bagian sebelumnya memberi kesamaan.

Jika kolom tergantung tetapi tidak ada kolom nol, determinan nol sedangkan produk panjang positif. Ketaksamaan ketat.

### Interpretasi geometri

Misalkan di $\mathbb R^3$ panjang tiga rusuk suatu paralelipiped diberikan. Volume maksimal adalah hasil kali panjang tiga rusuk, yang dicapai ketika mereka saling tegak lurus, yaitu sebuah bangun balok.

Contoh:

```math
A=\begin{pmatrix}2&1&0\\0&2&1\\0&0&3\end{pmatrix}.
```

Volume aktual $|\det A|=2\cdot2\cdot3=12$.

Panjang kolomnya ialah $2,\sqrt5,\sqrt{10}$, sehingga produk panjang adalah $2\sqrt{50}=10\sqrt2\approx14.14$. Ketaksamaan $12\lt 10\sqrt2$ ketat karena kolom-kolom tidak saling ortogonal.

Jika kita mengganti dengan tiga vektor saling tegak lurus yang tetap mempunyai panjang $2,\sqrt5,\sqrt{10}$, volume baru persis $10\sqrt2$. Geometri ini menjelaskan makna residual Gram–Schmidt: tiap tahap mengukur tinggi baru yang benar-benar tegak lurus terhadap ruang sebelumnya, bukan panjang seluruh rusuk miring.

**Dasar pengetahuan.** Ketaksamaan berasal dari faktor volume QR dan batas panjang residual proyeksi. Kasus kesamaan membutuhkan analisis khusus karena matriks singular dan kolom nol tidak memenuhi syarat QR nonsingular. Tafsir volume mengikuti teori determinan, bukan perkiraan bentuk visual.

## 8. Latihan bertingkat

### Gram–Schmidt dan subruang

1. Untuk $w_1=(1,2)^T,w_2=(2,0)^T$, lakukan Gram–Schmidt dan hasilkan basis ortonormal.
2. Untuk $w_1=(0,3,0)^T,w_2=(2,0,2)^T$, ortonormalisasikan daftar.
3. Untuk $w_1=(1,0,1)^T,w_2=(2,1,2)^T$, hitung residual $v_2$ dan normalisasikan kedua vektor.
4. Untuk $w_1=(2,0)^T,w_2=(-3,0)^T$, temukan residual kedua dan jelaskan bagaimana menangani daftar tergantung.
5. Untuk $w_1=(1,1,0)^T,w_2=(2,0,0)^T,w_3=(1,2,3)^T$, tentukan basis ortogonal dan ortonormal.
6. Buktikan bahwa pada langkah kedua Gram–Schmidt, $v_2\ne0$ jika dua vektor awal bebas linear.
7. Buktikan kesamaan bentangan dua daftar pada langkah kedua dengan dua inklusi.
8. Jika daftar awal panjangnya empat, bebas linear di $\mathbb R^6$, berapa anggota basis ortonormal yang dihasilkan?
9. Untuk $A=\begin{pmatrix}1&0&1\end{pmatrix}$, cari basis ortonormal kernel.
10. Untuk $A=\begin{pmatrix}1&1&0&0\\0&0&1&1\end{pmatrix}$, cari basis ortonormal kernel.
11. Proyeksikan $b=(4,3,0)^T$ ke kernel matriks pada nomor 9.
12. Jika $A=2I_3+aa^T$ untuk $a=(0,1,1)^T$, cari basis ortonormal ruang eigen $E_2$.
13. Mengapa mencampur vektor eigen dari dua nilai eigen berbeda tidak selalu menghasilkan vektor eigen?
14. Buktikan bahwa residual dari Gram–Schmidt pada setiap langkah ortogonal terhadap seluruh bentangan tahap sebelumnya.

### Faktorisasi QR dan matriks persegi panjang

15. Cari QR tereduksi dari $A=\begin{pmatrix}1&0\\1&2\\0&1\end{pmatrix}$.
16. Cari QR dari $A=\begin{pmatrix}3&0\\0&-4\end{pmatrix}$ dengan diagonal $R$ positif.
17. Cari QR dari $A=\begin{pmatrix}2&1\\0&3\end{pmatrix}$ dengan diagonal positif.
18. Cari QR tereduksi dari $A=\begin{pmatrix}1&1\\0&2\\1&1\\0&0\end{pmatrix}$.
19. Untuk QR nomor 17, periksa $R=Q^TA$.
20. Buktikan bahwa $r_{jj}=\|v_j\|$ pada Gram–Schmidt.
21. Jika $A$ berukuran $9\times4$ dengan rank 4, apa ukuran $Q$ dan $R$ pada QR tereduksi?
22. Jika $Q$ berukuran $7\times3$ dan berkolom ortonormal, jelaskan mengapa $Q^TQ=I_3$ tetapi $QQ^T\ne I_7$.
23. Untuk $Q=\begin{pmatrix}1&0\\0&0\\0&1\end{pmatrix}$, hitung kedua produk $Q^TQ$ dan $QQ^T$.
24. Dengan $Q$ nomor 23, proyeksikan $b=(3,4,5)^T$ ke $C(Q)$.
25. Untuk matriks $A$ berukuran $4\times5$, jelaskan mengapa QR dengan lima kolom ortonormal dalam $Q$ tidak mungkin.
26. Jika $A=\begin{pmatrix}1&2\\1&2\\0&0\end{pmatrix}$, cari $Q_r$ berkolom ortonormal yang membentang $C(A)$ dan $S=Q_r^TA$, lalu periksa $A=Q_rS$.
27. Jika faktor QR dengan diagonal $R$ positif telah tersedia untuk sistem persegi, jelaskan cara menyelesaikan $Ax=b$.

### Ortogonalitas, klasifikasi, dan Hadamard

28. Tentukan apakah $\operatorname{diag}(1,-1,1)$ ortogonal dan hitung determinannya.
29. Periksa apakah $Q=\begin{pmatrix}0&-1\\1&0\end{pmatrix}$ ortogonal. Cari inversnya.
30. Buktikan bahwa produk dua matriks ortogonal berukuran sama ortogonal.
31. Buktikan bahwa transpos dan invers suatu matriks ortogonal adalah ortogonal.
32. Untuk $Q$ nomor 29 dan $x=(3,4)^T$, hitung $Qx$ dan bandingkan kedua norma.
33. Untuk $Q$ nomor 29, $u=(1,2)^T$, $v=(3,-1)^T$, periksa pelestarian produk dalam.
34. Klasifikasikan matriks $\begin{pmatrix}0&-1\\1&0\end{pmatrix}$ sebagai rotasi atau refleksi.
35. Klasifikasikan $\begin{pmatrix}0&1\\1&0\end{pmatrix}$, termasuk garis refleksinya.
36. Klasifikasikan $\begin{pmatrix}-1&0\\0&1\end{pmatrix}$ dan garis refleksinya.
37. Lengkapi matriks ortogonal $3\times3$ yang dua kolom pertamanya $(0,1,0)^T,(-1,0,0)^T$. Sebutkan semua kemungkinan kolom ketiga.
38. Buktikan bahwa nilai eigen real dari matriks ortogonal hanya $\pm1$.
39. Berikan contoh matriks ortogonal yang tidak mempunyai nilai eigen real dan sebutkan nilai eigen kompleksnya.
40. Buktikan bahwa matriks ortogonal yang segitiga bawah adalah diagonal bertanda $\pm1$.
41. Hitung determinan absolut matriks dengan kolom ortogonal $(2,0,0)^T,(0,-3,0)^T,(0,0,4)^T$ melalui produk norma.
42. Periksa Hadamard untuk $A=\begin{pmatrix}1&3\\0&2\end{pmatrix}$ dan tentukan apakah kesamaan tercapai.
43. Berikan contoh matriks persegi dengan kolom bukan nol yang tergantung linear dan Hadamard ketat.
44. Berikan contoh matriks persegi dengan kolom nol yang memenuhi kesamaan Hadamard meskipun kolom bukan nol lain tidak saling ortogonal.
45. Buktikan syarat kesamaan Hadamard ketika semua kolom bukan nol.
46. Jelaskan makna volume ketaksamaan Hadamard untuk tiga vektor di $\mathbb R^3$ dengan panjang tetap.

## 9. Pembahasan latihan

1. $v_1=(1,2)^T$, norma kuadrat 5. $v_2=(2,0)^T-(2/5)(1,2)^T=(8/5,-4/5)^T$, searah $(2,-1)^T$. Basis ortonormal $(1,2)^T/\sqrt5$ dan $(2,-1)^T/\sqrt5$.
2. Datanya sudah ortogonal. Norma 3 dan $2\sqrt2$, sehingga hasil $(0,1,0)^T$ dan $(1,0,1)^T/\sqrt2$.
3. $w_2\cdot w_1=4$ dan $\|w_1\|^2=2$. Residual $(2,1,2)^T-2(1,0,1)^T=(0,1,0)^T$. Basis ortonormal $(1,0,1)^T/\sqrt2$ serta $(0,1,0)^T$.
4. $w_2$ merupakan kelipatan $w_1$, sehingga $v_2=0$. Lewati residual nol; basis bentangan terdiri dari $(1,0)^T$ saja setelah normalisasi.
5. $v_1=(1,1,0)^T$. Karena $w_2\cdot v_1=2$, $\|v_1\|^2=2$, residual kedua $v_2=(1,-1,0)^T$. Pada langkah ketiga, koefisien terhadap $v_1$ adalah $3/2$, terhadap $v_2$ adalah $-1/2$. Maka residual $v_3=(0,0,3)^T$. Setelah normalisasi diperoleh $(1,1,0)^T/\sqrt2$, $(1,-1,0)^T/\sqrt2$, dan $(0,0,1)^T$.
6. Jika $v_2=0$, maka $w_2=(w_2\cdot v_1/\|v_1\|^2)v_1$, sedangkan $v_1=w_1$. Ini bertentangan dengan kebebasan linear.
7. $v_1=w_1$ dan $v_2=w_2-cw_1$ menunjukkan bentangan baru terkandung di lama. Rumus balik $w_2=v_2+cv_1$ menunjukkan inklusi sebaliknya.
8. Empat anggota. Setiap residual bukan nol karena daftar awal bebas; normalisasi tidak mengubah jumlah anggota.
9. Kernel memenuhi $x_1+x_3=0$, sehingga basis $\{(1,0,-1)^T,(0,1,0)^T\}$. Sudah ortogonal. Hasil ortonormal $(1,0,-1)^T/\sqrt2$, $(0,1,0)^T$.
10. Kernel memenuhi $x_1=-x_2,x_3=-x_4$. Basis ortonormal $(1,-1,0,0)^T/\sqrt2$, $(0,0,1,-1)^T/\sqrt2$.
11. Dengan basis nomor 9, koefisien pertama $4/\sqrt2$, kedua 3. Proyeksi $(2,3,-2)^T$. Residual $(2,0,2)^T$ ortogonal terhadap kernel.
12. $Hx=2x$ tepat ketika $a^Tx=0$, yaitu $x_2+x_3=0$. Basis ortonormal $e_1=(1,0,0)^T$ dan $(0,1,-1)^T/\sqrt2$.
13. Jika $Tu=\lambda u$, $Tv=\mu v$, $\lambda\ne\mu$, dan $u,v$ bebas, maka $T(u+v)=\lambda u+\mu v$ tidak merupakan kelipatan $u+v$. Jadi kombinasi dapat keluar dari suatu ruang eigen tertentu meskipun masih berada dalam bentangan dua ruang eigen.
14. Untuk tiap $i\lt j$, produk $v_j\cdot v_i$ nol karena hanya suku proyeksi pada $v_i$ yang tersisa dalam jumlah dan membatalkan $w_j\cdot v_i$. Bilinearitas lalu menunjukkan residual ortogonal terhadap semua kombinasi linear vektor-vektor sebelumnya.
15. $w_1=(1,1,0)^T$, norma $\sqrt2$. Kolom kedua $w_2=(0,2,1)^T$ memberi produk titik $w_2\cdot w_1=2$. Karena $\|w_1\|^2=2$, residual $v_2=w_2-w_1=(-1,1,1)^T$. Norma residual $\sqrt3$. Maka
```math
Q=\begin{pmatrix}1/\sqrt2&-1/\sqrt3\\1/\sqrt2&1/\sqrt3\\0&1/\sqrt3\end{pmatrix},
\quad R=\begin{pmatrix}\sqrt2&\sqrt2\\0&\sqrt3\end{pmatrix}.
```
16. $Q=\operatorname{diag}(1,-1)$ dan $R=\operatorname{diag}(3,4)$.
17. Kolom pertama searah $e_1$. Setelah mengurangi proyeksi kolom kedua pada $e_1$, residual $(0,3)^T$. Jadi $Q=I_2$, $R=A=\begin{pmatrix}2&1\\0&3\end{pmatrix}$.
18. $w_1=(1,0,1,0)^T$, norma $\sqrt2$. Kolom kedua memberi produk titik 2 dengan $w_1$, jadi residual $(0,2,0,0)^T$. Maka kolom $Q$ ialah $(1,0,1,0)^T/\sqrt2$ dan $(0,1,0,0)^T$; $R=\begin{pmatrix}\sqrt2&\sqrt2\\0&2\end{pmatrix}$.
19. Karena $Q=I$, $Q^TA=A=R$.
20. Tulis $w_j=\sum_{i\lt j}r_{ij}q_i+v_j$. Mengambil produk titik dengan $q_j$ menghapus semua suku sebelumnya. Sisa $q_j\cdot v_j=(v_j/\|v_j\|)\cdot v_j=\|v_j\|$.
21. $Q$ berukuran $9\times4$ dan $R$ berukuran $4\times4$.
22. Produk $Q^TQ$ adalah matriks Gram tiga kolom ortonormal, sehingga $I_3$. Produk $QQ^T$ memiliki rank paling besar 3, sedangkan $I_7$ rank 7.
23. $Q^TQ=I_2$, $QQ^T=\operatorname{diag}(1,0,1)$.
24. Proyeksi $QQ^Tb=(3,0,5)^T$; residual $(0,4,0)^T$.
25. Lima kolom ortonormal akan merupakan lima vektor bebas linear dalam $\mathbb R^4$, mustahil.
26. Kolom kedua adalah dua kali kolom pertama. Maka $Q_r=(1,1,0)^T/\sqrt2$, $S=\begin{pmatrix}\sqrt2&2\sqrt2\end{pmatrix}$. Produk $Q_rS$ mengembalikan kedua kolom asli.
27. Kalikan sistem $QRx=b$ dari kiri oleh $Q^T$ sehingga $Rx=Q^Tb$. Selesaikan sistem segitiga atas dengan substitusi mundur, yang sah karena diagonal $R$ bukan nol.
28. Ya. $Q^TQ=I_3$. Determinannya $-1$.
29. $Q^TQ=I_2$, sehingga ortogonal. Inversnya $Q^T=\begin{pmatrix}0&1\\-1&0\end{pmatrix}$.
30. $(PQ)^T(PQ)=Q^TP^TPQ=Q^TQ=I$.
31. Karena $Q^TQ=QQ^T=I$, $(Q^T)^TQ^T=I$. Maka transpos ortogonal; invers sama dengan transpos.
32. $Qx=(-4,3)^T$. Kedua norma $\sqrt{3^2+4^2}=5$.
33. $u\cdot v=3-2=1$. $Qu=(-2,1)^T$, $Qv=(1,3)^T$, hasil produk titik $-2+3=1$.
34. Rotasi $+\pi/2$ terhadap asal, karena bentuk rotasi dengan cosinus 0 dan sinus 1.
35. Refleksi pada garis $y=x$. Matriks menukar kedua komponen, memperbaiki titik pada garis tersebut, dan memiliki determinan $-1$.
36. Refleksi pada sumbu kedua ($x=0$), karena $(x,y)\mapsto(-x,y)$. Determinan $-1$.
37. Kolom ketiga harus ortogonal terhadap kedua arah pada bidang $xy$. Maka kolom ketiga $(0,0,1)^T$ atau $(0,0,-1)^T$.
38. Jika $Qx=\lambda x$ dengan $x\ne0$ dan $\lambda$ real, $\|x\|=\|Qx\|=\lvert\lambda\rvert\|x\|$, sehingga $\lvert\lambda\rvert=1$ dan $\lambda=\pm1$.
39. Rotasi sudut $\pi/2$ memiliki polinomial karakteristik $\lambda^2+1$, sehingga nilai eigen $i,-i$.
40. Transpos matriks itu segitiga atas dan ortogonal, jadi (hasil induksi bagian 6) diagonal bertanda $\pm1$. Transposnya kembali matriks diagonal yang sama.
41. Produk norma $2\cdot3\cdot4=24$, sama dengan determinan absolut. Determinan bertanda $-24$ karena diagonal kedua negatif.
42. Determinan absolut 2, panjang kolom pertama 1 dan kedua $\sqrt{13}$. Jadi $2\lt \sqrt{13}$. Ketaksamaan ketat sebab kolom tidak ortogonal.
43. Misalnya $A=\begin{pmatrix}1&2\\1&2\end{pmatrix}$. Determinan nol karena kolom kedua dua kali pertama, tetapi produk norma $(\sqrt2)(2\sqrt2)=4\gt 0$.
44. Ambil $A=[\,e_1\ \ e_1\ \ 0\,]$ berukuran $3\times3$. Determinan dan produk panjang nol, tetapi dua kolom bukan nol pertama berproduk titik 1.
45. Jika semua kolom bukan nol dan kesamaan terjadi, determinan absolut positif, sehingga QR nonsingular tersedia. Setiap rasio $r_{jj}/\|a_j\|$ berada di $(0,1]$; produk satu mengharuskan semuanya satu. Dari dekomposisi ortogonal, semua koefisien di atas diagonal dalam kolom terkait harus nol. Jadi tiap $a_j$ kelipatan $q_j$, dan kolom-kolom saling ortogonal. Kebalikannya dibuktikan melalui normalisasi kolom.
46. Volume paralelipiped adalah determinan absolut. Hadamard membatasi volume itu oleh hasil kali panjang ketiga rusuk. Dengan panjang tetap dan bukan nol, volume maksimal terjadi ketika rusuk-rusuk saling tegak lurus, sehingga menghasilkan balok.

## 10. Evaluasi mandiri

E1. Terapkan Gram–Schmidt pada $w_1=(1,2,0)^T,w_2=(3,1,0)^T,w_3=(1,1,2)^T$. Tunjukkan norma residual tidak nol dan beri basis ortonormal.

E2. Buktikan secara induktif bahwa setiap bagian awal daftar hasil Gram–Schmidt membentang ruang yang sama dengan bagian awal daftar asal, selama daftar asal bebas linear.

E3. Temukan basis ortonormal kernel $A=\begin{pmatrix}1&1&-1&0\\0&0&0&1\end{pmatrix}$ dan gunakan untuk memproyeksikan $b=(2,1,0,3)^T$ ke kernel tersebut.

E4. Untuk $A=\begin{pmatrix}2&3\\0&4\\2&3\end{pmatrix}$, cari QR tereduksi dengan diagonal $R$ positif dan periksa produk faktornya.

E5. Dengan $Q$ dari E4, hitung $Q^TQ$ dan $QQ^T$. Jelaskan mengapa keduanya berbeda dan interpretasikan produk kedua.

E6. Buktikan bahwa $Q$ persegi berkolom ortonormal pasti invertibel, serta membuktikan $Q^{-1}=Q^T$ dan normanya terpelihara.

E7. Untuk

```math
P=\frac15\begin{pmatrix}3&4\\4&-3\end{pmatrix},
```

periksa ortogonalitas, tentukan tanda determinan, klasifikasikan transformasi, dan sebutkan arah garis refleksi melalui sudut yang sesuai.

E8. Buktikan bahwa semua nilai eigen kompleks dari matriks ortogonal real memiliki modulus satu.

E9. Buktikan bahwa setiap matriks ortogonal segitiga atas dengan diagonal positif harus identitas.

E10. Gunakan QR atau struktur segitiga untuk memeriksa Hadamard pada

```math
A=\begin{pmatrix}1&2&0\\0&2&3\\0&0&4\end{pmatrix}.
```

Tentukan apakah kesamaan tercapai, dan jelaskan apa yang terjadi jika salah satu kolom diganti nol.

## 11. Pembahasan evaluasi

E1. Mulai $v_1=(1,2,0)^T$ dengan norma kuadrat 5. Produk $w_2\cdot v_1=5$, sehingga $v_2=(2,-1,0)^T$, norma kuadrat 5. Pada tahap ketiga, produk terhadap $v_1$ adalah 3 dan terhadap $v_2$ adalah 1, maka

```math
v_3=(1,1,2)^T-\frac35(1,2,0)^T-\frac15(2,-1,0)^T
=(0,0,2)^T.
```

Ketiga residual mempunyai norma positif $\sqrt5,\sqrt5,2$. Hasil ortonormal $(1,2,0)^T/\sqrt5$, $(2,-1,0)^T/\sqrt5$, $(0,0,1)^T$.

E2. Pada tahap pertama, $v_1=w_1$. Andaikan kesamaan bentangan berlaku sampai $j-1$. Rumus $v_j=w_j-\sum_{i\lt j}c_iv_i$ menunjukkan $v_j$ berada dalam bentangan bagian awal $w_1,\ldots,w_j$. Rumus balik $w_j=v_j+\sum_{i\lt j}c_iv_i$ menunjukkan $w_j$ berada dalam bentangan bagian awal hasil. Kedua inklusi memberi kesamaan. Karena $w_j$ tidak berada dalam bentangan tahap sebelumnya (kebebasan linear), residual tidak mungkin nol, sehingga langkah tersebut sah.

E3. Syarat kernel memberi $x_3=x_1+x_2$, $x_4=0$. Basis $w_1=(1,0,1,0)^T$, $w_2=(0,1,1,0)^T$. Produk titik 1, norma kuadrat $w_1$ adalah 2. Residual kedua $v_2=w_2-\frac12w_1=(-1/2,1,1/2,0)^T$. Maka

```math
q_1=\frac{(1,0,1,0)^T}{\sqrt2},
\qquad q_2=\frac{(-1,2,1,0)^T}{\sqrt6}.
```

$b\cdot q_1=2/\sqrt2$, $b\cdot q_2=(-2+2+0)/\sqrt6=0$. Proyeksi $p=(1,0,1,0)^T$. Residual $(1,1,-1,3)^T$ ortogonal terhadap kedua basis kernel.

E4. $q_1=(1,0,1)^T/\sqrt2$. Produk $q_1\cdot(3,4,3)^T=3\sqrt2$, residual kedua $(0,4,0)^T$, sehingga $q_2=(0,1,0)^T$.

```math
Q=\begin{pmatrix}1/\sqrt2&0\\0&1\\1/\sqrt2&0\end{pmatrix},
\quad
R=\begin{pmatrix}2\sqrt2&3\sqrt2\\0&4\end{pmatrix}.
```

Kolom pertama $QR$ adalah $(2,0,2)^T$, kolom kedua $(3,4,3)^T$, sama dengan $A$.

E5. $Q^TQ=I_2$ dan

```math
QQ^T=\begin{pmatrix}1/2&0&1/2\\0&1&0\\1/2&0&1/2\end{pmatrix}.
```

Produk pertama identitas pada ruang koordinat dua dimensi. Produk kedua adalah proyektor ke bidang $x_1=x_3$ dalam $\mathbb R^3$; bukan identitas karena ia meniadakan arah $(1,0,-1)^T$.

E6. $Q^TQ=I_n$ dari ortonormalitas kolom. Jika $Qx=0$, kalikan dengan $Q^T$ sehingga $x=0$. Karena $Q$ persegi, ini menjamin invertibilitas. Dari $Q^TQ=I_n$, kalikan dengan $Q^{-1}$ di kanan untuk mendapatkan $Q^T=Q^{-1}$. Norma kuadrat $\|Qx\|^2=x^TQ^TQx=\|x\|^2$.

E7. Kolom pertama $(3,4)^T/5$ bernorma satu, kolom kedua $(4,-3)^T/5$ bernorma satu, produk titik nol. Jadi $P$ ortogonal. Det $P=(-9-16)/25=-1$, sehingga refleksi. Jika $\cos\theta=3/5$ dan $\sin\theta=4/5$, garis refleksi membentuk sudut $\theta/2$ terhadap sumbu pertama. Karena kedua nilai trigonometri positif, dapat dipilih $\theta\in(0,\pi/2)$.

E8. Untuk $z\in\mathbb C^n$ bukan nol dengan $Qz=\lambda z$, gunakan norma kompleks dari $z^*z$. Karena $Q$ real dan ortogonal, $Q^*=Q^T$ dan $Q^*Q=I$. Maka $\|z\|_{\mathbb C}^2=\|Qz\|_{\mathbb C}^2=\lvert\lambda\rvert^2\|z\|_{\mathbb C}^2$, sehingga $\lvert\lambda\rvert=1$.

E9. Kolom pertama matriks segitiga atas hanya mempunyai satu entri yang mungkin bukan nol, yaitu diagonal pertama. Norma satu dan tanda positif memaksa entri 1. Ortogonalitas kolom lain terhadap kolom pertama membuat semua entri baris pertama di kanan diagonal nol. Blok berikutnya tetap segitiga atas ortogonal dan berdiagional positif; terapkan induksi hingga semua diagonal satu dan semua entri lain nol.

E10. Determinan absolut $1\cdot2\cdot4=8$. Norma kolom pertama 1, kolom kedua $\sqrt8$, kolom ketiga 5. Jadi produk norma $5\sqrt8\gt 8$. Hadamard ketat, misalnya karena dua kolom pertama tidak ortogonal.

Jika sebuah kolom diganti nol, determinan dan produk norma sama-sama nol, sehingga Hadamard mencapai kesamaan degenerat walaupun kolom bukan nol lainnya mungkin tidak ortogonal.

## 12. Gerbang penguasaan dan kredit

Sebelum melanjutkan, Anda harus dapat:

- Melakukan Gram–Schmidt dengan membuktikan tiap residual ortogonal, bukan nol, dan menjaga bentangan bagian awal.
- Memakai metode tersebut untuk basis kernel dan ruang eigen, kemudian menghitung proyeksi.
- Menurunkan QR tereduksi, diagonal positif $R$, serta rumus $R=Q^TA$.
- Membedakan $Q^TQ=I_n$ dan $QQ^T$, termasuk batas matriks lebar atau rank kurang.
- Membuktikan sifat matriks ortogonal persegi, klasifikasi $O(2)$, batas nilai eigen kompleks, dan bentuk segitiga ortogonal.
- Membuktikan Hadamard beserta seluruh kondisi kesamaannya, bukan hanya kasus matriks nonsingular.

**Kredit sumber.** Philip Korman, *Lectures on Linear Algebra and Its Applications*, manuskrip pengguna 15 Agustus 2023 (R5a), §5.2 hlm. cetak 134–142 mendukung basis ortogonal, proyeksi, rumus koordinat, dan Pythagoras. §5.3 hlm. 144–145 memberikan proses Gram–Schmidt; §5.3.1 hlm. 146–148 memberikan QR; §5.3.2 hlm. 148–154 memberikan sifat matriks ortogonal, klasifikasi dimensi dua, serta keluarga latihan 1–11 (Gram–Schmidt, kernel, QR, ortogonalitas, nilai eigen, dan Hadamard). Bukti hlm. 144 dilengkapi dengan induksi kesamaan bentangan pada setiap bagian awal dan pembuktian bahwa residual bukan nol, sehingga penggunaan ketaknol-an dalam teorema kebebasan tidak melingkar. Perhitungan QR memakai definisi transpos dengan orientasi baris/kolom yang konsisten. Bukti ketunggalan QR, kasus rank kurang, norma kompleks, dan kondisi kesamaan Hadamard termasuk kolom nol merupakan pendalaman matematis orisinal. Tidak ada klaim bahwa metode ortonormalisasi itu sendiri telah menyelesaikan dekomposisi spektral atau SVD.
