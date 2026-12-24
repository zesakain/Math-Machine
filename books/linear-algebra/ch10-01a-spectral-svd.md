# Bab 10.1 A — Teorema spektral dan dekomposisi nilai singular

Matriks umum tidak selalu dapat didiagonalisasi. Namun matriks real simetris memiliki perilaku yang jauh lebih teratur: terdapat basis eigen ortonormal. Kemudian kita akan memanfaatkan keteraturan ini untuk memfaktorkan matriks persegi panjang, bahkan jika matriks tersebut singular.

**Rujukan utama:** R5a, Philip Korman, *Lectures on Linear Algebra and its Applications*, revisi 15 Agustus 2023, §5.5 halaman cetak 162–172 (PDF 168–178), serta konteks representasi transformasi dalam §5.4 halaman 155–162 (PDF 161–168). Seluruh halaman dan latihan diperiksa. Penjelasan, pembuktian tambahan, contoh, dan latihan di bawah disusun mandiri. Bagian pseudoinvers merupakan pengayaan yang diturunkan dari SVD dan least squares sebelumnya.

## LA10.01 — Self-adjoint dan matriks simetris

### Bentuk koordinat dan struktur intrinsik

Matriks real persegi $A$ disebut **simetris** apabila $A^T=A$, yakni $a_{ij}=a_{ji}$ pada semua posisi. Kata simetri berasal dari Yunani *symmetria*, ukuran yang bersesuaian.

Untuk hasil kali titik biasa, kita sudah mengetahui

```math
(Ax)\cdot y=x\cdot(A^Ty).
```

Jika $A$ simetris, persamaan ini menjadi

```math
(Ax)\cdot y=x\cdot(Ay).
```

Jadi menerapkan $A$ pada argumen pertama hasil kali titik sama dengan menerapkannya pada argumen kedua.

Kita dapat mengungkapkan sifat tersebut tanpa terlebih dahulu memilih koordinat. Misalkan $W$ ruang bagian Euclidean dan $T:W\to W$ transformasi linear. Transformasi disebut **self-adjoint** jika untuk semua $x,y\in W$,

```math
\langle Tx,y\rangle=\langle x,Ty\rangle.
```

Istilah *adjoint* berkaitan dengan Latin *adiungere*, menghubungkan. *Self-adjoint* berarti operator yang merupakan adjoint dirinya sendiri. Sifat ini bergantung pada hasil kali dalam yang digunakan, tetapi tidak pada pilihan daftar basis untuk mewakili operator.

### Kapan matriks representasi simetris?

Pilih basis ortonormal $u_1,\ldots,u_p$ bagi $W$. Jika $x,y$ memiliki koordinat $c,d$, maka hasil kali dalam sama dengan $c^Td$, karena $u_i\cdot u_j$ bernilai satu untuk $i=j$ dan nol untuk $i\ne j$.

Namakan $M$ matriks representasi $T$ dalam basis tersebut. Koordinat $Tx$ adalah $Mc$. Maka

```math
\langle Tx,y\rangle=c^TM^Td,\qquad
\langle x,Ty\rangle=c^TMd.
```

Jika $T$ self-adjoint, kedua hasil sama untuk semua $c,d$. Pilih $c=e_i,d=e_j$, sehingga setiap entri $M^T-M$ harus nol. Jadi $M^T=M$.

Arah sebaliknya juga langsung: jika $M$ simetris, kedua ekspresi sama untuk semua koordinat. Maka

```math
T\text{ self-adjoint}
\quad\Longleftrightarrow\quad
[T]_{\mathcal B}\text{ simetris jika }\mathcal B\text{ ortonormal}.
```

Basis ortonormal adalah syarat penting dalam rumusan ini.

### Basis tidak ortonormal dan matriks Gram

Jika basis $u_1,\ldots,u_p$ tidak ortonormal, definisikan matriks Gram $G$ dengan $G_{ij}=\langle u_i,u_j\rangle$.

Untuk $x=\sum_i c_iu_i$ dan $y=\sum_j d_ju_j$, bilinearitas memberi

```math
\langle x,y\rangle=\sum_{i,j}c_id_jG_{ij}=c^TGd.
```

Jadi jika $M$ matriks representasi $T$ dalam basis tersebut, kondisi self-adjoint menjadi

```math
(Mc)^TGd=c^TG(Md)\quad\text{untuk semua }c,d.
```

Hal ini ekuivalen dengan

```math
M^TG=GM.
```

Matriks Gram simetris dan positif definit karena basis independen: untuk $c\ne0$, vektor $x=\sum_i c_iu_i$ bukan nol, sehingga $c^TGc=\|x\|^2\gt 0$.

Jika $G=I$, kita memperoleh kembali syarat $M^T=M$. Untuk basis yang tidak ortonormal, mengganti $G$ dengan $I$ akan mengubah makna hasil kali dalam.

### Contoh tandingan

Ambil operator $T(x,y)=(x,2y)$ di $\mathbb R^2$. Matriks standar $D=\operatorname{diag}(1,2)$ simetris, sehingga $T$ self-adjoint terhadap hasil kali titik biasa.

Pilih basis baru $u_1=(1,0)^T$, $u_2=(1,1)^T$.

```math
P=\begin{bmatrix}1&1\\0&1\end{bmatrix},\qquad
M=P^{-1}DP=\begin{bmatrix}1&-1\\0&2\end{bmatrix}.
```

Matriks $M$ tidak simetris. Tetapi operator $T$ tetap self-adjoint.

Matriks Gram basis baru adalah

```math
G=P^TP=\begin{bmatrix}1&1\\1&2\end{bmatrix}.
```

Hitung

```math
GM=\begin{bmatrix}1&1\\1&3\end{bmatrix}=M^TG.
```

Kondisi yang tepat dipenuhi. Jadi pernyataan dalam R5a p164 bahwa representasi self-adjoint simetris dalam basis apa pun perlu dibatasi pada basis ortonormal, atau diganti dengan kondisi Gram untuk basis umum.

**Dasar pengetahuan:** matriks mengkodekan operator setelah basis dipilih. Sifat operator tidak dapat disimpulkan dari pola entri tanpa memahami cara koordinat merepresentasikan geometri.

## LA10.02 — Nilai eigen real dan arah eigen ortogonal

### Mengapa nilai eigen harus real?

Untuk matriks real simetris $A$, kita ingin memastikan bahwa tidak ada nilai eigen nonreal, meskipun polinomial karakteristik awalnya diperiksa di $\mathbb C$.

Perluas perkalian matriks ke vektor kompleks. Definisikan transpose konjugat $z^*=\overline z^T$. Untuk vektor kompleks, norma Hermitian memenuhi

```math
z^*z=\sum_i|z_i|^2\gt 0\quad(z\ne0).
```

Istilah **Hermitian** dinamai menurut Charles Hermite. Penggunaan konjugasi penting: $z^Tz$ dapat nol walaupun $z\ne0$, misalnya $z=(1,i)^T$.

Karena $A$ real simetris, $A^*=A$. Jika $Az=\lambda z$, $z\ne0$, maka

```math
z^*Az=\lambda z^*z.
```

Bilangan $z^*Az$ real, karena

```math
\overline{z^*Az}=(z^*Az)^*=z^*A^*z=z^*Az.
```

Pecahan $\lambda=(z^*Az)/(z^*z)$ karenanya real. Ini membuktikan seluruh nilai eigen real dengan hasil kali dalam kompleks yang benar.

Jika $\lambda$ real dan $z=u+iv$ adalah vektor eigen kompleks, karena $A$ real kita mempunyai $Au=\lambda u$ dan $Av=\lambda v$. Paling tidak satu dari $u,v$ bukan nol. Maka terdapat vektor eigen real yang sesuai.

### Ortogonalitas nilai eigen berbeda

Ambil dua vektor eigen real $u,v$ dengan $\lambda,\mu$ berbeda. Karena $A$ self-adjoint,

```math
\lambda(u\cdot v)=(Au)\cdot v
=u\cdot(Av)=\mu(u\cdot v).
```

Jadi $(\lambda-\mu)(u\cdot v)=0$. Karena $\lambda-\mu\ne0$, maka $u\cdot v=0$.

Ini berlaku untuk setiap pasangan anggota ruang eigen berbeda. Di dalam satu ruang eigen berulang, vektor-vektor eigen tidak otomatis ortogonal. Kita dapat memakai Gram–Schmidt pada basis ruang tersebut karena kombinasi linear anggotanya tetap di ruang eigen.

Contoh

```math
A=\begin{bmatrix}4&2\\2&1\end{bmatrix}
```

mempunyai nilai eigen $5,0$, dengan arah $(2,1)^T$ dan $(1,-2)^T$. Hasil kali titiknya $2-2=0$.

### Matriks antisimetri: pola kebalikan

Sumber juga membahas matriks real antisimetri (*skew-symmetric*) $K^T=-K$. Karena $K^*=-K$, untuk vektor eigen kompleks $z$ kita mendapatkan

```math
z^*Kz=\lambda z^*z,\qquad
\overline{z^*Kz}=z^*K^*z=-z^*Kz.
```

Maka $\overline\lambda=-\lambda$. Bagian real $\lambda$ nol: nilai eigen bisa nol atau murni imajiner.

Jika ukuran ganjil, paling sedikit satu nilai eigen nol, sebagaimana telah dibuktikan melalui determinan pada LA05.07.

Matriks $I+K$ dan $I-K$ selalu invertibel: jika salah satunya singular, $K$ akan memiliki nilai eigen $-1$ atau $1$, yang bukan murni imajiner dan bukan nol.

### Transformasi Cayley

Definisikan

```math
Q=(I-K)(I+K)^{-1}.
```

Ini disebut transformasi Cayley dari matriks antisimetri. Karena $I-K$ dan $I+K$ keduanya polinomial dalam $K$, keduanya komutatif; inversnya juga komutatif dengan faktor tersebut.

Transpose produk memberi

```math
Q^T=(I-K)^{-1}(I+K).
```

Maka

```math
Q^TQ=(I-K)^{-1}(I+K)(I-K)(I+K)^{-1}=I.
```

Karena $Q$ persegi, ia ortogonal. Transformasi ini memberi contoh bagaimana matriks antisimetri menghasilkan transformasi yang mempertahankan panjang dan sudut.

## LA10.03 — Teorema spektral real

### Pernyataan

**Teorema spektral:** setiap matriks real simetris ukuran $n$ mempunyai basis ortonormal dari vektor eigen real.

Istilah **spektrum** berasal dari Latin *spectrum*, tampakan; dalam konteks ini spektrum adalah himpunan nilai eigen suatu transformasi. Teorema spektral jauh lebih kuat daripada sekadar pernyataan semua nilai eigen real. Ia menjamin bahwa seluruh ruang dapat diuraikan menjadi arah eigen yang saling ortogonal.

Kita akan membuktikannya secara induktif, bukan hanya dengan menghitung jumlah nilai eigen berbeda.

### Langkah pertama: adanya satu vektor eigen

Untuk $n\ge1$, polinomial karakteristik berderajat $n$ mempunyai akar kompleks menurut teorema dasar aljabar.

LA10.02 membuktikan bahwa akar tersebut real dan memiliki vektor eigen real tak nol. Normalisasikan vektor itu untuk memperoleh $u$ dengan $\|u\|=1$.

### Komplemen ortogonal yang invarian

Misalkan $Au=\lambda u$. Definisikan

```math
W=\{x\in\mathbb R^n:x\cdot u=0\}=u^\perp.
```

Ruang bagian ini berdimensi $n-1$. Untuk setiap $x\in W$, kita mempunyai

```math
(Ax)\cdot u=x\cdot Au=\lambda(x\cdot u)=0.
```

Maka $Ax\in W$. Artinya, $W$ invarian terhadap $A$.

Restriksi operator $T(x)=Ax$ ke $W$ tetap self-adjoint, karena untuk setiap $x,y\in W$, identitas hasil kali dalam masih berlaku.

### Induksi dimensi

Kasus $n=1$ jelas: vektor satuan membentuk basis eigen.

Andaikan teorema benar untuk ruang bagian dengan dimensi $n-1$. Pilih basis ortonormal dalam $W$, misalnya melalui Gram–Schmidt. Dalam basis ini, matriks representasi restriksi $T|_W$ adalah matriks real simetris ukuran $(n-1)\times(n-1)$, menurut LA10.01.

Hipotesis induksi memberi basis ortonormal $u_2,\ldots,u_n$ dari vektor eigen restriksi tersebut. Karena $W$ invarian, mereka juga vektor eigen dari operator awal $A$. Mereka semua tegak lurus terhadap $u$.

Gabungan $u,u_2,\ldots,u_n$ merupakan basis ortonormal $\mathbb R^n$, dan semua anggotanya vektor eigen $A$.

Induksi selesai.

Untuk dimensi nol, basis kosong menjadi kasus formal yang konsisten. Argumen mencari akar karakteristik hanya diterapkan pada dimensi positif.

### Representasi restriksi yang tepat

Penting bahwa matriks restriksi tidak sekadar diperoleh dengan menghapus satu baris dan kolom dari matriks standar. Ruang $W$ mungkin tidak sejajar dengan sumbu koordinat standar.

Jika $Q_W$ memiliki kolom basis ortonormal $W$, representasi restriksi adalah

```math
A_W=Q_W^TAQ_W.
```

Matriks tersebut berukuran $(n-1)\times(n-1)$, dan $(A_W)^T=Q_W^TA^TQ_W=A_W$. Invariansi memastikan $AQ_W=Q_W A_W$, sehingga matriks itu benar-benar merepresentasikan restriksi, bukan sekadar proyeksi dari operator yang keluar ruang.

Dengan demikian proses induksi adalah proses pada operator yang dibatasi ke ruang lebih kecil, bukan penghapusan entri secara sembarang.

## LA10.04 — Diagonalisasi ortogonal, bentuk kuadrat, dan spektrum

### Diagonalisasi ortogonal

Jika $u_1,\ldots,u_n$ adalah basis eigen ortonormal dan $Q=[u_1\ \cdots\ u_n]$, maka

```math
Q^TQ=I,\qquad Q^{-1}=Q^T.
```

Dengan $D=\operatorname{diag}(\lambda_1,\ldots,\lambda_n)$, persamaan $AQ=QD$ memberi

```math
Q^TAQ=D,\qquad A=QDQ^T.
```

Ini disebut diagonalisasi ortogonal. Kebalikannya juga benar: jika $A=QDQ^T$ dengan $Q$ ortogonal dan $D$ diagonal real, maka $A^T=Q D^TQ^T=A$, sehingga $A$ simetris.

Jadi matriks real ortogonal-diagonalizable tepat merupakan matriks real simetris.

### Contoh numerik

Ambil

```math
A=\begin{bmatrix}5&2\\2&2\end{bmatrix}.
```

Polinomial karakteristik $t^2-7t+6=(t-1)(t-6)$. Vektor eigen untuk satu adalah $(1,-2)^T$, dan untuk enam adalah $(2,1)^T$.

Norma kedua vektor $\sqrt5$, hasil kali titik nol. Maka

```math
Q=\frac1{\sqrt5}\begin{bmatrix}1&2\\-2&1\end{bmatrix},\qquad D=\operatorname{diag}(1,6).
```

Verifikasi dengan ekspansi:

```math
A=\frac15\begin{bmatrix}1&-2\\-2&4\end{bmatrix}
+\frac65\begin{bmatrix}4&2\\2&1\end{bmatrix}
=\begin{bmatrix}5&2\\2&2\end{bmatrix}.
```

### Positif definit dan semidefinit

Matriks real simetris disebut **positif definit** (*positive definite*, PD) jika semua nilai eigen positif. Disebut **positif semidefinit** (*positive semidefinite*, PSD) jika semua nilai eigen tidak negatif.

Kata *definit* berasal dari Latin *definire*, membatasi atau menetapkan. Awalan *semi-* memberi makna bahwa nol diperbolehkan pada semidefinit.

Untuk $A=QDQ^T$, misalkan $y=Q^Tx$. Maka $x^TAx=y^TDy$, sehingga

```math
x^TAx=\lambda_1y_1^2+\cdots+\lambda_ny_n^2.
```

Jika semua $\lambda_i\gt 0$ dan $x\ne0$, maka $y\ne0$ dan paling tidak satu suku positif; hasilnya positif. Jika semua $\lambda_i\ge0$, hasilnya tidak negatif untuk semua $x$.

Sebaliknya, jika $x^TAx\gt 0$ bagi semua $x\ne0$, pilih $x$ sebagai vektor eigen mana pun. Maka

```math
0\lt x^TAx=\lambda\|x\|^2,
```

yang memaksa $\lambda\gt 0$. Untuk pertidaksamaan lemah, bukti yang sama memberi $\lambda\ge0$.

Jadi untuk matriks simetris,

```math
\begin{aligned}
A\text{ PD}&\Longleftrightarrow x^TAx\gt 0\text{ untuk semua }x\ne0,\\
A\text{ PSD}&\Longleftrightarrow x^TAx\ge0\text{ untuk semua }x.
\end{aligned}
```

Syarat simetris penting. Bentuk kuadrat dari matriks tak simetris hanya melihat bagian simetrisnya karena $x^TKx=0$ jika $K$ antisimetri. Dalam bab ini istilah PD dan PSD diterapkan pada matriks simetris.

### Pemeriksaan cepat dan beberapa sifat

Jika $A$ PD, setiap entri diagonal positif karena $e_i^TAe_i=a_{ii}\gt 0$. Namun diagonal positif saja tidak cukup; $\begin{bmatrix}1&2\\2&1\end{bmatrix}$ mempunyai diagonal positif tetapi nilai eigen $3,-1$.

Trace dan determinan PD positif karena jumlah serta produk nilai eigen positif.

Jika $A$ simetris invertibel, maka $A^{-1}$ juga simetris:

```math
(A^{-1})^T=(A^T)^{-1}=A^{-1}.
```

Untuk sembarang $A$ persegi, $A+A^T$ simetris. Untuk $B$ simetris, $A^TBA$ simetris (ukuran sesuai), karena transpose membalik urutan faktor.

Jika $A,B$ simetris ukuran sama,

```math
(AB)^T=BA.
```

Jadi $AB$ simetris tepat jika $AB=BA$. Syarat komutatif tidak otomatis dipenuhi karena kedua faktor simetris.

### Dekomposisi spektral sebagai proyeksi

Karena $A=QDQ^T$,

```math
A=\sum_{i=1}^n\lambda_i u_iu_i^T.
```

Setiap $P_i=u_iu_i^T$ adalah matriks proyeksi ortogonal pada garis $\operatorname{Span}\{u_i\}$. Matriks tersebut simetris dan idempoten. Karena basis ortonormal, $P_iP_j=O$ untuk $i\ne j$ dan $\sum_iP_i=I$.

Maka

```math
Ax=\sum_{i=1}^n\lambda_iP_ix.
```

Geometrinya: uraikan $x$ menjadi komponen ortogonal, lalu kalikan setiap komponen dengan nilai eigen yang sesuai.

Jika nilai $\lambda$ berulang, pilihan basis ortonormal dalam ruang eigen tidak unik. Namun proyektor ke **seluruh** ruang eigen nilai tersebut,

```math
P_\lambda=\sum_{i:\lambda_i=\lambda}u_iu_i^T,
```

unik karena proyeksi ortogonal terhadap ruang bagian itu unik. Jadi dekomposisi yang dikelompokkan menurut nilai eigen berbeda tidak bergantung pilihan basis individual.

Untuk bilangan bulat positif $k$ dan polinomial $f$,

```math
A^k=\sum_i\lambda_i^kP_i,\qquad
f(A)=\sum_i f(\lambda_i)P_i.
```

Ini mengikuti $P_iP_j=0$ untuk indeks berbeda dan $P_i^2=P_i$. Pada pangkat nol, gunakan jumlah proyektor $I$.

### Akar kuadrat PSD

Untuk $A$ PSD, setiap $\lambda_i\ge0$ sehingga kita dapat membentuk

```math
A^{1/2}=Q\operatorname{diag}(\sqrt{\lambda_i})Q^T.
```

Matriks tersebut simetris PSD dan kuadratnya $A$. Jika $A$ PD, akar ini juga PD.

Akar PSD ini unik. Misalkan $C$ simetris PSD dengan $C^2=A$. Karena $CA=AC$, $C$ mempertahankan setiap ruang eigen $A$. Restriksinya pada ruang eigen $\lambda$ masih self-adjoint dan PSD; teorema spektral memberinya basis dengan nilai eigen $\mu\ge0$. Persamaan $C^2=\lambda I$ pada ruang itu memaksa $\mu=\sqrt\lambda$. Maka restriksi $C$ adalah $\sqrt\lambda I$ pada seluruh ruang eigen tersebut, dan $C$ persis jumlah $\sum_\lambda\sqrt\lambda P_\lambda$.

Pilihan tanda negatif mungkin juga menghasilkan akar kuadrat lain, tetapi bukan akar PSD jika nilai terkait positif.

## LA10.05 — Matriks Gram produk dan nilai singular

### Dua matriks persegi dari matriks persegi panjang

Misalkan $A\in\mathbb R^{m\times n}$, sehingga $A$ memetakan $\mathbb R^n$ ke $\mathbb R^m$.

Dua produk berikut sama-sama persegi tetapi ukuran berbeda:

```math
A^TA\in\mathbb R^{n\times n},\qquad
AA^T\in\mathbb R^{m\times m}.
```

Keduanya simetris. Untuk setiap $x\in\mathbb R^n$,

```math
x^TA^TAx=(Ax)^T(Ax)=\|Ax\|^2\ge0.
```

Jadi $A^TA$ PSD. Argumen yang sama untuk $A^T$ menunjukkan $AA^T$ PSD.

Jika $A$ mempunyai kolom independen, setiap $x\ne0$ memberi $Ax\ne0$, sehingga $A^TA$ PD. Kebalikannya juga benar: jika $A^TA$ PD, $\|Ax\|^2\gt 0$ untuk $x\ne0$, sehingga kernel $A$ hanya nol.

Begitu pula $AA^T$ PD tepat ketika baris $A$ independen. Untuk $A$ persegi invertibel, keduanya PD.

Matriks $A^TA+I_n$ selalu PD, karena

```math
x^T(A^TA+I_n)x=\|Ax\|^2+\|x\|^2\gt 0\quad(x\ne0).
```

### Korespondensi nilai eigen positif

Misalkan $A^TAv=\lambda v$ dengan $v\ne0$. Karena $A^TA$ PSD, $\lambda\ge0$.

Kalikan kiri dengan $A$,

```math
AA^T(Av)=\lambda(Av).
```

Jika $\lambda\gt 0$, maka $\|Av\|^2=\lambda\|v\|^2\gt 0$, sehingga $Av\ne0$. Jadi $Av$ merupakan vektor eigen $AA^T$ dengan nilai $\lambda$.

Jika $\lambda=0$, justru $Av=0$, sehingga hasil **bukan** vektor eigen. Inilah batas penting dalam lema sumber p168.

Sebaliknya jika $AA^Tu=\lambda u$ dengan $u\ne0$ dan $\lambda\gt 0$, maka $A^Tu\ne0$ dan $A^TA(A^Tu)=\lambda A^Tu$.

Lebih jauh, pemetaan $v\mapsto Av$ dari ruang eigen positif $A^TA$ ke ruang eigen positif $AA^T$ memiliki invers pada ruang tersebut, yaitu $u\mapsto A^Tu/\lambda$. Kedua komposisi sama dengan identitas karena persamaan eigen masing-masing. Jadi dimensi ruang eigen positif yang bersesuaian sama.

Kedua matriks simetris, sehingga multiplicity geometri sama dengan aljabar. Maka seluruh nilai eigen positif beserta multiplicity sama. Jumlah nilai nol dapat berbeda karena ukuran matriksnya berbeda.

### Definisi nilai singular

**Nilai singular** berasal dari istilah *singular value*, yang berhubungan dengan peregangan dan kehilangan arah oleh transformasi, bukan berarti setiap matriks yang memiliki nilai singular pasti singular. Bahkan matriks invertibel memiliki nilai singular.

Jika $\lambda_i$ adalah nilai eigen $A^TA$, definisikan

```math
\sigma_i=\sqrt{\lambda_i}\ge0.
```

Apabila $v_i$ vektor eigen satuan dari $A^TA$, maka

```math
\|Av_i\|^2=v_i^TA^TAv_i=\lambda_i,\qquad
\|Av_i\|=\sigma_i.
```

Jika vektor eigen belum satuan, rumus yang tepat adalah $\|Av_i\|=\sigma_i\|v_i\|$.

Secara konvensi SVD biasanya menuliskan $\min(m,n)$ nilai singular termasuk nol yang dibutuhkan. Daftar $n$ akar kuadrat eigen $A^TA$ berisi nilai positif yang sama ditambah nol ekstra jika $n\gt m$.

Untuk dua vektor eigen ortogonal $v_i,v_j$ dari $A^TA$,

```math
(Av_i)\cdot(Av_j)=v_i^TA^TAv_j=\lambda_j(v_i\cdot v_j)=0.
```

Jadi hasil keduanya ortogonal, meskipun suatu hasil bisa nol. Jika masing-masing nilai singular positif, normalisasikan menjadi $u_i=Av_i/\sigma_i$. Keluarga $u_i$ ortonormal.

## LA10.06 — SVD penuh dan ringkas

### Pernyataan faktorisasi

**Singular value decomposition** atau SVD, dalam bahasa Indonesia dekomposisi nilai singular, menyatakan bahwa setiap matriks real $A$ berukuran $m\times n$ dapat difaktorkan

```math
A=U\Sigma V^T.
```

Di sini $U$ matriks ortogonal $m\times m$, $V$ matriks ortogonal $n\times n$, dan $\Sigma$ matriks diagonal persegi panjang $m\times n$. Istilah diagonal persegi panjang berarti entri selain posisi $(i,i)$ nol.

Entri diagonal $\Sigma$ adalah nilai singular yang disusun menurun, lalu nol jika diperlukan.

SVD tidak membutuhkan bahwa $A$ persegi, simetris, invertibel, atau dapat didiagonalisasi. Ia menggunakan basis input dan output yang berbeda.

### Konstruksi umum

Karena $A^TA$ simetris PSD, teorema spektral memberikan basis ortonormal $v_1,\ldots,v_n$. Urutkan nilai eigen sehingga $\lambda_1\ge\cdots\ge\lambda_r\gt 0$ dan sisanya nol.

Untuk $1\le i\le r$, definisikan $\sigma_i=\sqrt{\lambda_i}$ dan $u_i=Av_i/\sigma_i$.

Keluarga $u_1,\ldots,u_r$ ortonormal, sehingga $r\le m$. Jika belum memenuhi seluruh basis output, perluas dengan vektor ortonormal $u_{r+1},\ldots,u_m$. Ini dapat dilakukan melalui Gram–Schmidt pada perluasan basis, atau dengan mengambil basis ortonormal komplemen ruang kolom.

Untuk $i\gt r$, berlaku $\|Av_i\|^2=\lambda_i=0$, maka $Av_i=0$. Kita **tidak** mendefinisikan $u_i=Av_i/\sigma_i$ pada indeks nilai nol. Pembagian itu tidak sah; arah output sisanya dipilih melalui perluasan ortonormal.

Susun $U=[u_1\ \cdots\ u_m]$, $V=[v_1\ \cdots\ v_n]$, dan $\Sigma$ dengan diagonal $\sigma_1,\ldots,\sigma_r,0,\ldots$.

Kolom ke-$i$ dari $AV$ adalah $Av_i$. Untuk $i\le r$, kolom ini sama dengan $\sigma_i u_i$; untuk $i\gt r$, sama dengan nol. Hal ini persis kolom ke-$i$ dari $U\Sigma$.

```math
AV=U\Sigma,\qquad U^TAV=\Sigma,\qquad A=U\Sigma V^T.
```

Bukti lengkap, termasuk kasus $r=0$ ketika $A=O$ dan $U,V$ dapat berupa identitas.

### Bentuk ringkas

Untuk $r\gt 0$, kumpulkan hanya kolom yang bersesuaian dengan nilai singular positif:

```math
U_r=[u_1\ \cdots\ u_r],\quad
V_r=[v_1\ \cdots\ v_r],\quad
\Sigma_r=\operatorname{diag}(\sigma_1,\ldots,\sigma_r).
```

Maka **SVD ringkas rank** (*compact SVD*) adalah

```math
A=U_r\Sigma_rV_r^T.
```

Ukuran ketiganya $m\times r$, $r\times r$, dan $r\times n$ pada faktor terakhir. Kolom $U_r,V_r$ ortonormal, sehingga $U_r^TU_r=I_r$ dan $V_r^TV_r=I_r$. Tetapi $U_rU_r^T$ tidak selalu $I_m$; ia adalah proyektor ruang kolom.

Sebagian literatur menggunakan istilah *thin/economy SVD* untuk mempertahankan $\min(m,n)$ kolom, termasuk nilai nol. Di sini kita membedakan bentuk penuh, bentuk tipis, dan bentuk ringkas rank; bentuk ringkas hanya menyimpan arah dengan peregangan positif.

### Contoh SVD matriks tinggi

Ambil

```math
A=\begin{bmatrix}2&2\\1&-1\\0&0\end{bmatrix}.
```

Hitung

```math
A^TA=\begin{bmatrix}5&3\\3&5\end{bmatrix}.
```

Nilai eigen $8,2$ dengan vektor eigen satuan $v_1=(1,1)^T/\sqrt2$ dan $v_2=(1,-1)^T/\sqrt2$.

Nilai singular $\sigma_1=2\sqrt2$ dan $\sigma_2=\sqrt2$.

```math
Av_1=(2\sqrt2,0,0)^T,\qquad Av_2=(0,\sqrt2,0)^T.
```

Maka $u_1=e_1,u_2=e_2$ di $\mathbb R^3$. Tambahkan $u_3=e_3$. Kita memperoleh

```math
U=I_3,\quad
\Sigma=\begin{bmatrix}2\sqrt2&0\\0&\sqrt2\\0&0\end{bmatrix},\quad
V=\frac1{\sqrt2}\begin{bmatrix}1&1\\1&-1\end{bmatrix}.
```

Periksa $\Sigma V^T$ menghasilkan matriks awal $A$.

### Contoh rank kurang dari ukuran

Ambil

```math
B=\begin{bmatrix}1&2&2\\2&4&4\end{bmatrix}.
```

Matriks ini dapat ditulis sebagai hasil kali luar $ab^T$ dengan $a=(1,2)^T$, $b=(1,2,2)^T$.

Karena $\|a\|=\sqrt5$ dan $\|b\|=3$, kita pilih

```math
u_1=\frac{a}{\sqrt5},\qquad
v_1=\frac{b}{3},\qquad
\sigma_1=3\sqrt5.
```

Lalu $B=\sigma_1u_1v_1^T$. Jadi SVD ringkas hanya memerlukan satu arah.

Untuk bentuk penuh, ambil $u_2=(-2,1)^T/\sqrt5$ serta lengkapi $v_1$ dengan basis ortonormal komplemen $v_1^\perp$. Misalnya $v_2=(2,-1,0)^T/\sqrt5$ dan $v_3=(2,4,-5)^T/(3\sqrt5)$.

Periksa kedua vektor tambahan memiliki hasil kali titik nol dengan $v_1$ dan satu sama lain, serta norma satu. Karena $b^Tv_2=b^Tv_3=0$, maka $Bv_2=Bv_3=0$.

Matriks $\Sigma$ berukuran $2\times3$ dengan entri pertama $3\sqrt5$, semua lainnya nol. Ini menggambarkan mengapa arah output nol tidak boleh diperoleh dengan membagi vektor nol.

## LA10.07 — Geometri SVD, rank, dan pseudoinvers

### Geometri transformasi

Dalam $Ax=U\Sigma V^Tx$, langkah pertama $V^T$ menyatakan masukan dalam basis ortonormal $v_i$. Langkah kedua $\Sigma$ mengalikan koordinat dengan nilai singular; arah dengan nilai singular nol menghilang. Langkah terakhir $U$ mengubah hasil ke koordinat output biasa.

Matriks ortogonal $U,V$ mempertahankan panjang dan hasil kali titik, sehingga perubahan besar panjang berasal dari $\Sigma$.

Untuk matriks persegi dua dimensi rank penuh, gambar lingkaran satuan melalui $A$ menjadi elips dengan panjang semisumbu $\sigma_1,\sigma_2$. Jika rank satu, gambar tersebut menjadi ruas garis, bukan elips penuh.

Untuk matriks tinggi atau lebar, citra bola satuan berada dalam ruang kolom dan berbentuk elipsoid pada subruang berdimensi rank. Arah kernel tidak berkontribusi terhadap keluaran.

Dari bentuk ringkas,

```math
A=\sum_{i=1}^r\sigma_i u_iv_i^T.
```

Setiap suku merupakan matriks rank satu. Penguraian ini berguna untuk merepresentasikan serta menganalisis data berbentuk matriks. Jika yang dikirim adalah $r$ nilai singular serta $r$ pasang vektor, biaya penyimpanan nominal $r(m+n+1)$ bilangan, dibandingkan $mn$ entri asal. Ini menguntungkan hanya jika rank cukup kecil. Bentuk ringkas eksak membutuhkan semua nilai positif; membuang sebagian suku menghasilkan aproksimasi, bukan identitas yang sama.

### Rank, kernel, dan citra

Dari $Av_i=\sigma_i u_i$ untuk $i\le r$ dan $Av_i=0$ untuk sisanya, kita memperoleh

```math
\operatorname{rank}A=r,\qquad
N(A)=\operatorname{Span}\{v_{r+1},\ldots,v_n\},
```

```math
C(A)=\operatorname{Span}\{u_1,\ldots,u_r\}.
```

Bukti rank: setiap keluaran merupakan kombinasi dari $u_1,\ldots,u_r$, sehingga rank paling besar $r$. Masing-masing $u_i$ dapat dicapai sebagai $A(v_i/\sigma_i)$, dan mereka independen, jadi rank paling kecil $r$.

Untuk kernel, tulis $x=\sum_i c_iv_i$. Jika $Ax=0$, maka $\sum_{i=1}^r c_i\sigma_i u_i=0$. Independensi dan $\sigma_i\ne0$ memaksa $c_i=0$ untuk $i\le r$. Sisanya bebas.

Dengan demikian SVD memperlihatkan rank-nullity secara geometris. Ia juga memberi ruang nol kiri $\operatorname{Span}\{u_{r+1},\ldots,u_m\}$, komplemen ortogonal ruang kolom.

### Pseudoinvers

Untuk matriks persegi panjang atau singular, invers biasa mungkin tidak ada. Kita dapat mendefinisikan matriks lain yang membalik hanya arah yang tidak hilang.

Kata **pseudo** berasal dari Yunani *pseudēs*, tidak asli atau menyerupai. **Pseudoinvers** Moore–Penrose bukan invers dua sisi umum, melainkan operator yang memberi solusi kuadrat terkecil dengan norma minimal.

Dari SVD ringkas definisikan

```math
A^+=V_r\Sigma_r^{-1}U_r^T
=\sum_{i=1}^r\frac1{\sigma_i}v_iu_i^T.
```

Ukuran $A^+$ adalah $n\times m$. Jika $r=0$, definisikan $A^+=O_{n\times m}$.

Hanya nilai positif yang dibalik; nilai nol dibiarkan nol. Untuk matriks persegi invertibel, $r=n=m$ dan $A^+$ sama dengan invers biasa.

Perkalian memberi

```math
AA^+=U_rU_r^T,\qquad A^+A=V_rV_r^T.
```

Masing-masing merupakan proyektor ortogonal pada ruang kolom dan ruang baris. Dari sini diperoleh identitas Moore–Penrose

```math
AA^+A=A,\quad
A^+AA^+=A^+,\quad
(AA^+)^T=AA^+,\quad
(A^+A)^T=A^+A.
```

Identitas tersebut mengikuti ortonormalitas kolom; tidak ada pembagian dengan nilai nol.

### Solusi least squares dengan norma terkecil

Misalkan kita ingin meminimalkan $\|Ax-b\|$, dengan $b\in\mathbb R^m$.

Tuliskan $b=\sum_{i=1}^m\beta_i u_i$ dengan $\beta_i=u_i^Tb$ dan $x=\sum_{j=1}^n c_jv_j$.

Karena $Av_j=\sigma_j u_j$ untuk $j\le r$, sementara sisanya nol,

```math
Ax-b=\sum_{i=1}^r(\sigma_i c_i-\beta_i)u_i
-\sum_{i=r+1}^m\beta_i u_i.
```

Ortonormalitas membuat kuadrat norma menjadi

```math
\|Ax-b\|^2=
\sum_{i=1}^r(\sigma_i c_i-\beta_i)^2+\sum_{i=r+1}^m\beta_i^2.
```

Suku kedua tidak dapat diubah oleh pilihan $x$. Suku pertama minimum nol, dengan $c_i=\beta_i/\sigma_i$ untuk $i\le r$.

Koefisien $c_j$ pada $j\gt r$ bebas. Mereka merupakan arah kernel yang tidak mengubah keluaran, sehingga ada banyak solusi least squares jika kernel tak nol.

Norma masukan memenuhi $\|x\|^2=\sum_j c_j^2$. Agar paling kecil, pilih semua koefisien bebas nol. Pilihan unik ini memberi

```math
x_*=V_r\Sigma_r^{-1}U_r^Tb=A^+b.
```

Jika sistem konsisten, residual minimum nol. Jika tidak konsisten, $Ax_*=U_rU_r^Tb$ adalah proyeksi $b$ ke ruang kolom. Maka bukti tersebut sekaligus menjelaskan mengapa pseudoinvers berguna untuk sistem yang memiliki banyak solusi atau tidak memiliki solusi eksak.

### Contoh minimum norm

Ambil

```math
A=\begin{bmatrix}1&1\\0&0\end{bmatrix},\qquad b=(4,3)^T.
```

SVD ringkas memiliki $\sigma_1=\sqrt2$, $u_1=e_1$, dan $v_1=(1,1)^T/\sqrt2$.

Pseudoinversnya

```math
A^+=\frac12\begin{bmatrix}1&0\\1&0\end{bmatrix}.
```

Maka $x_*=A^+b=(2,2)^T$. Keluaran $(4,0)^T$, residual $(0,-3)^T$ dengan norma tiga.

Setiap $(2+t,2-t)^T$ juga meminimalkan residual, karena jumlah komponennya empat. Tetapi norma kuadrat $8+2t^2$ minimum ketika $t=0$. Ini membuktikan kembali dari persamaan langsung bahwa $x_*$ adalah peminimum-norma unik.

### Catatan tentang batas sumber

R5a p164 menyatakan bahwa self-adjoint ekuivalen dengan matriks simetris di basis apa pun; kondisi tepatnya di basis ortonormal atau $M^TG=GM$ di basis umum. Pada p168 tertulis $A^TA$ dua kali untuk ukuran berbeda; produk kedua seharusnya $AA^T$. Lema korespondensi vektor eigen di halaman tersebut hanya berlaku untuk nilai positif jika ingin menganggap $Av$ vektor eigen. Pada p169 kesamaan $\sigma_i=\|Av_i\|$ memerlukan vektor eigen satuan. P170 memiliki kekeliruan label pada vektor tambahan dan penulisan norma; konstruksi umum di sini memakai $\sigma_i\gt 0$ dan memperluas basis secara ortonormal tanpa pembagian nol.

Pseudoinvers serta pembuktian solusi minimum norm adalah pengembangan original dari struktur SVD, bukan klaim bahwa seluruh rincian ini ditulis di sumber.

## Latihan bertingkat

### A — Self-adjoint dan antisimetri

1. Apakah $\begin{bmatrix}2&-3\\-3&1\end{bmatrix}$ simetris?
2. Apakah $T(x,y)=(x+2y,3x+y)$ self-adjoint terhadap hasil kali titik biasa?
3. Buktikan $A+A^T$ simetris untuk matriks persegi apa pun.
4. Jika $B$ simetris, buktikan $A^TBA$ simetris untuk ukuran sesuai.
5. Jika $A,B$ simetris, buktikan $AB$ simetris tepat ketika $AB=BA$.
6. Untuk $D=\operatorname{diag}(2,5)$ dan basis $u_1=(1,0)^T,u_2=(2,1)^T$, hitung $M=P^{-1}DP$ dan $G=P^TP$, lalu uji $M^TG=GM$.
7. Untuk $K=\begin{bmatrix}0&-3\\3&0\end{bmatrix}$, cari nilai eigen kompleksnya.
8. Buktikan $I+K$ invertibel untuk setiap matriks real antisimetri $K$.
9. Buktikan $(I-K)(I+K)^{-1}$ ortogonal.
10. Buktikan matriks real antisimetri ukuran lima singular.

### B — Spektral dan PD/PSD

11. Untuk $A=\begin{bmatrix}0&2\\2&0\end{bmatrix}$, temukan basis eigen ortonormal dan diagonal; apakah PD?
12. Lakukan hal sama untuk $\begin{bmatrix}3&1\\1&3\end{bmatrix}$.
13. Lakukan hal sama untuk $\begin{bmatrix}0&3&0\\3&0&0\\0&0&4\end{bmatrix}$.
14. Untuk $A=2I_3+J$ dengan $J$ matriks semua satu, temukan basis eigen ortonormal dan diagonal.
15. Buktikan dua vektor eigen dari matriks real simetris dengan nilai berbeda ortogonal.
16. Jelaskan mengapa dua vektor eigen dengan nilai sama tidak otomatis ortogonal.
17. Buktikan bila $Au=\lambda u$, $u$ vektor satuan, dan $A$ simetris, maka komplemen ortogonal $u$ invarian.
18. Buktikan jika matriks real simetris $A$ PD, maka trace dan determinannya positif.
19. Berikan matriks simetris dengan semua entri diagonal positif namun tidak PSD.
20. Uji PD untuk $\begin{bmatrix}-2&1\\1&5\end{bmatrix}$ tanpa mencari nilai eigen.
21. Uji PSD untuk $\begin{bmatrix}1&-2\\-2&4\end{bmatrix}$ melalui bentuk kuadrat.
22. Buktikan $A^{-1}$ simetris jika $A$ simetris invertibel.
23. Untuk $u=(1,1)^T/\sqrt2$ dan $v=(1,-1)^T/\sqrt2$, bentuk $A=5uu^T-2vv^T$; hitung matriksnya dan nilai eigen.
24. Gunakan dekomposisi pada soal 23 untuk menentukan $A^2$.
25. Temukan akar kuadrat PSD dari $\operatorname{diag}(9,0,16)$.
26. Jika $A$ PSD dan $C$ akar PSD dari $A$, jelaskan mengapa setiap ruang eigen $A$ dipertahankan oleh $C$.

### C — Produk Gram dan nilai singular

27. Jika $A$ berukuran $4\times2$, tentukan ukuran $A^TA$ dan $AA^T$.
28. Untuk $A=\begin{bmatrix}1&2\\2&4\\0&0\end{bmatrix}$, hitung $A^TA$, cari nilai eigen dan nilai singular.
29. Apakah $A^TA$ pada soal 28 PD? Jelaskan.
30. Buktikan $A^TA+I_n$ PD untuk setiap $A$ berukuran $m\times n$.
31. Jika $A^TAv=9v$ dengan $\|v\|=1$, berapa norma $Av$?
32. Jika $A^TAv=0$ dengan $v\ne0$, apakah $Av$ menjadi vektor eigen $AA^T$?
33. Jika $AA^Tu=4u$ dengan $u$ satuan, tentukan vektor eigen satuan dari $A^TA$ yang bersesuaian.
34. Buktikan jika $v,w$ vektor eigen ortogonal dari $A^TA$, maka $Av,Aw$ ortogonal.

### D — SVD

35. Tentukan SVD penuh dari $\begin{bmatrix}3&0\\0&2\\0&0\end{bmatrix}$.
36. Tentukan SVD penuh dari $\begin{bmatrix}0&4\\2&0\end{bmatrix}$ dengan singular values menurun.
37. Tentukan SVD ringkas matriks $\begin{bmatrix}2&-2\\1&-1\end{bmatrix}$.
38. Tentukan SVD ringkas matriks $\begin{bmatrix}3&4&0\end{bmatrix}$.
39. Untuk matriks $5\times3$ dengan rank dua, berapa ukuran faktor SVD penuh dan ringkas?
40. Jika matriks $2\times4$ berank dua, berapa nilai eigen positif dan nol dari $A^TA$? Berapa dari $AA^T$?
41. Jika ketiga nilai singular matriks $3\times3$ adalah $4,2,0$, berapa rank dan nullity?
42. Jelaskan prosedur mendapatkan vektor output tambahan ketika nilai singular nol.
43. Buktikan formula hasil kali luar $A=\sum_i\sigma_i u_iv_i^T$.
44. Jika $m=n=1000$ dan rank tiga, berapa banyak bilangan dalam SVD ringkas dibandingkan menyimpan seluruh matriks?

### E — Pseudoinvers dan least squares

45. Cari pseudoinvers $\operatorname{diag}(4,0,2)$.
46. Cari pseudoinvers $A=\begin{bmatrix}1&0\\0&2\\0&0\end{bmatrix}$.
47. Untuk matriks pada soal 46, tentukan solusi least squares minimum norm untuk $b=(3,4,5)^T$ dan norma residual.
48. Untuk $A=\begin{bmatrix}2&2\\0&0\end{bmatrix}$, tentukan $A^+$.
49. Pada soal 48, cari solusi minimum norm bagi $b=(8,1)^T$ dan semua peminimum residual.
50. Buktikan $AA^+$ merupakan proyektor ortogonal ke ruang kolom.
51. Jika $A$ persegi invertibel, mengapa $A^+=A^{-1}$?
52. Apakah pseudoinvers matriks nol didefinisikan? Berapa solusi minimum norm untuk least squares dengan matriks nol?

## Evaluasi mandiri

E1. Buktikan self-adjoint dalam basis umum ekuivalen dengan $M^TG=GM$, serta sebutkan mengapa kondisi simetris biasa membutuhkan basis ortonormal.

E2. Buktikan nilai eigen matriks real simetris harus real menggunakan transpose konjugat.

E3. Buktikan teorema spektral real dengan induksi pada dimensi, termasuk invariansi komplemen ortogonal.

E4. Diagonalisasikan $\begin{bmatrix}4&3\\3&4\end{bmatrix}$ dengan matriks ortogonal; tentukan apakah PD dan tulis dekomposisi spektral.

E5. Buktikan ekuivalensi PSD dengan $x^TAx\ge0$ untuk semua $x$, untuk matriks real simetris.

E6. Buktikan korespondensi ruang eigen positif dari $A^TA$ dan $AA^T$, serta jelaskan kegagalan rumusan tersebut pada nilai nol.

E7. Hitung SVD matriks $A=\begin{bmatrix}1&1\\2&-2\\0&0\end{bmatrix}$ dengan nilai singular menurun.

E8. Untuk matriks $m\times n$ rank $r$, buktikan konstruksi $AV=U\Sigma$ dan jelaskan mengapa $r\le\min(m,n)$.

E9. Tentukan pseudoinvers $A=\begin{bmatrix}3&3\\0&0\end{bmatrix}$, solusi minimum norm untuk $b=(6,2)^T$, serta semua peminimum residual.

E10. Gunakan SVD untuk membuktikan $A^+b$ adalah solusi least squares dengan norma minimum yang unik.

## Pembahasan latihan

### A

1. Ya, entri simetris di kedua sisi diagonal.
2. Tidak. Matriks standar $\begin{bmatrix}1&2\\3&1\end{bmatrix}$ tidak simetris.
3. $(A+A^T)^T=A^T+A=A+A^T$.
4. $(A^TBA)^T=A^TB^TA=A^TBA$.
5. $(AB)^T=B^TA^T=BA$. Maka simetris jika dan hanya jika $AB=BA$.
6. $P=\begin{bmatrix}1&2\\0&1\end{bmatrix}$, $M=\begin{bmatrix}2&-6\\0&5\end{bmatrix}$, $G=\begin{bmatrix}1&2\\2&5\end{bmatrix}$. Hitung $GM=\begin{bmatrix}2&4\\4&13\end{bmatrix}=M^TG$. Jadi operator tetap self-adjoint walaupun $M$ nonsimetris.
7. Polinomial $t^2+9$, nilai $3i,-3i$.
8. Jika $I+K$ singular, ada $Kv=-v$ dengan $v\ne0$. Nilai eigen minus satu bukan murni imajiner, kontradiksi.
9. Karena $K^T=-K$, transpose $Q$ menjadi $(I-K)^{-1}(I+K)$. Kedua faktor $I\pm K$ komutatif dan invertibel, sehingga $Q^TQ=I$.
10. $\det K=\det K^T=\det(-K)=(-1)^5\det K=-\det K$, sehingga $\det K=0$.

### B

11. Nilai $2,-2$ dengan vektor satuan $(1,1)^T/\sqrt2$ dan $(1,-1)^T/\sqrt2$. Matriks diagonal $\operatorname{diag}(2,-2)$; tidak PD.
12. Nilai empat dan dua, basis $(1,1)^T/\sqrt2,(1,-1)^T/\sqrt2$. Kedua nilai positif, jadi PD.
13. Nilai tiga, minus tiga, empat, dengan basis $(1,1,0)^T/\sqrt2,(1,-1,0)^T/\sqrt2,e_3$. Tidak PD.
14. Untuk ruang eigen dua, ambil $(1,-1,0)^T/\sqrt2$ dan $(1,1,-2)^T/\sqrt6$. Untuk nilai lima, ambil $(1,1,1)^T/\sqrt3$. Ketiga vektor ortonormal; diagonal $(2,2,5)$.
15. $(\lambda-\mu)u\cdot v=Au\cdot v-u\cdot Av=0$. Karena $\lambda\ne\mu$, hasil kali titik nol.
16. Misalnya identitas memiliki seluruh vektor tak nol sebagai vektor eigen nilai satu, termasuk pasangan yang tidak ortogonal. Gram–Schmidt dapat dipakai di dalam ruang tersebut.
17. Jika $x\cdot u=0$, maka $(Ax)\cdot u=x\cdot Au=\lambda(x\cdot u)=0$, jadi $Ax\in u^\perp$.
18. Jumlah dan produk nilai-nilai positif juga positif.
19. $\begin{bmatrix}1&3\\3&1\end{bmatrix}$ memiliki nilai empat dan minus dua. Vektor $(1,-1)^T$ memberi bentuk kuadrat negatif.
20. $e_1^TAe_1=-2\lt 0$, jadi bukan PD.
21. $x^TAx=x_1^2-4x_1x_2+4x_2^2=(x_1-2x_2)^2\ge0$. Matriks PSD tetapi bukan PD karena $(2,1)^T$ bukan nol dan memberi nol.
22. $(A^{-1})^T=(A^T)^{-1}=A^{-1}$.
23. $A=(5/2)\begin{bmatrix}1&1\\1&1\end{bmatrix}-\begin{bmatrix}1&-1\\-1&1\end{bmatrix}=\begin{bmatrix}3/2&7/2\\7/2&3/2\end{bmatrix}$. Nilai lima pada $u$, minus dua pada $v$.
24. $A^2=25uu^T+4vv^T=\begin{bmatrix}29/2&21/2\\21/2&29/2\end{bmatrix}$.
25. $\operatorname{diag}(3,0,4)$.
26. Karena $A=C^2$, $AC=CA=C^3$. Jika $Av=\lambda v$, maka $A(Cv)=C(Av)=\lambda Cv$; jadi ruang eigen invarian.

### C

27. $A^TA$ berukuran $2\times2$; $AA^T$ berukuran $4\times4$.
28. $A^TA=\begin{bmatrix}5&10\\10&20\end{bmatrix}$. Trace 25 dan determinan nol, nilai 25 dan nol. Nilai singular lima dan nol.
29. Bukan PD karena mempunyai nilai eigen nol, atau karena kolom kedua dua kali pertama.
30. Untuk $x\ne0$, $x^T(A^TA+I)x=\|Ax\|^2+\|x\|^2\gt 0$. Matriks simetris, jadi PD.
31. Norma tiga, sebab $\|Av\|^2=v^TA^TAv=9$.
32. Tidak. $\|Av\|^2=0$, sehingga $Av=0$; vektor eigen harus tak nol.
33. $v=A^Tu/2$, karena $\|A^Tu\|^2=u^TAA^Tu=4$. Perkalian $A^TAv=A^TAA^Tu/2=4v$.
34. Jika $A^TAw=\lambda w$, $(Av)\cdot(Aw)=v^TA^TAw=\lambda v\cdot w=0$.

### D

35. $U=I_3$, $V=I_2$, $\Sigma=A$ dengan singular values tiga dan dua.
36. $A^TA=\operatorname{diag}(4,16)$. Urutan menurun memakai $v_1=e_2,v_2=e_1$. Lalu $Av_1=4e_1,Av_2=2e_2$. $U=I_2$, $\Sigma=\operatorname{diag}(4,2)$, $V=\begin{bmatrix}0&1\\1&0\end{bmatrix}$.
37. $A=(2,1)^T(1,-1)$. Normanya $\sqrt5$ dan $\sqrt2$. $u_1=(2,1)^T/\sqrt5$, $v_1=(1,-1)^T/\sqrt2$, $\sigma_1=\sqrt{10}$. Hasil $\sigma_1u_1v_1^T=A$.
38. $u_1=[1]$, $v_1=(3,4,0)^T/5$, $\sigma_1=5$. Maka $A=5u_1v_1^T$.
39. Penuh: $U$ ukuran $5\times5$, $\Sigma$ ukuran $5\times3$, $V$ ukuran $3\times3$. Ringkas: $U_r$ ukuran $5\times2$, $\Sigma_r$ ukuran $2\times2$, $V_r$ ukuran $3\times2$.
40. $A^TA$ berukuran empat, dua nilai positif dan dua nol. $AA^T$ berukuran dua, kedua nilai positif.
41. Rank dua, nullity satu.
42. Untuk nilai positif, gunakan $u_i=Av_i/\sigma_i$. Untuk nilai nol, $Av_i=0$; kita tidak membagi dengan nol. Pilih tambahan basis ortonormal pada komplemen ruang yang telah dibentuk.
43. Pada $U\Sigma V^T$, diagonal tak nol mengalikan kolom $u_i$ dengan $\sigma_i$ dan baris $v_i^T$ pada $V^T$. Penjumlahan produk kolom-baris menghasilkan formula.
44. SVD ringkas nominal $3(1000+1000+1)=6003$ bilangan, dibanding $1{,}000{,}000$ bilangan asal. Ini penghitungan penyimpanan eksak tanpa overhead atau kuantisasi.

### E

45. $\operatorname{diag}(1/4,0,1/2)$.
46. $A^+=\begin{bmatrix}1&0&0\\0&1/2&0\end{bmatrix}$.
47. $x_*=(3,2)^T$. Keluaran $(3,4,0)^T$, residual $(0,0,-5)^T$, norma lima.
48. $u_1=e_1$, $v_1=(1,1)^T/\sqrt2$, $\sigma_1=2\sqrt2$. Maka $A^+=\frac14\begin{bmatrix}1&0\\1&0\end{bmatrix}$.
49. $x_*=A^+b=(2,2)^T$, residual $(0,-1)^T$. Semua peminimum berbentuk $(2+t,2-t)^T$ karena harus $2x_1+2x_2=8$. Norma terkecil pada $t=0$.
50. SVD ringkas memberi $AA^+=U_rU_r^T$. Untuk setiap $b$, hasilnya $\sum_i u_i(u_i^Tb)$, proyeksi ortogonal ke span $u_i=C(A)$; residual tegak lurus semua $u_i$.
51. Jika penuh-rank persegi, $\Sigma$ invertibel dan $A^+=V\Sigma^{-1}U^T$ adalah invers produk $U\Sigma V^T$.
52. Ya, pseudoinversnya matriks nol berukuran terbalik. Residual $-b$ tidak bergantung pada $x$, jadi semua $x$ meminimalkan residual tetapi $x=0$ satu-satunya dengan norma minimum nol.

## Pembahasan evaluasi

E1. Dalam basis umum, $x,y$ dengan koordinat $c,d$ memiliki hasil kali dalam $c^TGd$. Self-adjoint berarti $(Mc)^TGd=c^TG(Md)$ untuk semua $c,d$, atau $c^T(M^TG-GM)d=0$. Pilih koordinat satuan untuk memaksa setiap entri matriks selisih nol. Jika basis ortonormal, $G=I$ sehingga $M^T=M$. Dalam basis tidak ortonormal, menggunakan identitas akan mengabaikan geometri yang dikodekan Gram.

E2. Jika $Az=\lambda z$, $z\ne0$ kompleks, maka $z^*Az=\lambda z^*z$. Karena $A^*=A$, skalar $z^*Az$ sama dengan konjugatnya dan real. Penyebut $z^*z\gt 0$ real, maka $\lambda$ real.

E3. Untuk dimensi positif, polinomial karakteristik mempunyai akar kompleks, yang dari E2 harus real, dan terdapat vektor eigen real tak nol. Normalisasi menjadi $u$. Komplemen $u^\perp$ invarian karena $(Ax)\cdot u=x\cdot Au=\lambda x\cdot u=0$. Restriksi tetap self-adjoint, dengan matriks simetris dalam basis ortonormal komplemen. Induksi dimensi memberi basis eigen ortonormal komplemen; tambahkan $u$. Dimensi satu langsung benar dan induksi selesai.

E4. Nilai tujuh dan satu, basis $u=(1,1)^T/\sqrt2$, $v=(1,-1)^T/\sqrt2$. Maka $Q=[u\ v]$, $D=\operatorname{diag}(7,1)$, $A=QDQ^T=7uu^T+vv^T$. Kedua nilai positif, matriks PD.

E5. Jika $A$ PSD, tulis $A=QDQ^T$ dengan diagonal $\lambda_i\ge0$. Untuk $y=Q^Tx$, bentuk kuadrat $\sum_i\lambda_i y_i^2\ge0$. Sebaliknya bila bentuk kuadrat selalu tak negatif, terapkan pada vektor eigen tak nol untuk mendapat $\lambda_i\|u_i\|^2\ge0$ sehingga setiap $\lambda_i\ge0$.

E6. Jika $A^TAv=\lambda v$ dengan $\lambda\gt 0$, maka $\|Av\|^2=\lambda\|v\|^2\gt 0$ dan $AA^T(Av)=\lambda Av$. Pemetaan ini memiliki invers $u\mapsto A^Tu/\lambda$ pada ruang eigen positif karena persamaan kedua produk. Pada $\lambda=0$, $\|Av\|^2=0$ sehingga $Av$ nol, bukan vektor eigen.

E7. $A^TA=\begin{bmatrix}5&-3\\-3&5\end{bmatrix}$, nilai delapan dan dua. Ambil $v_1=(1,-1)^T/\sqrt2$, $v_2=(1,1)^T/\sqrt2$. Hasil $Av_1=(0,2\sqrt2,0)^T$, $Av_2=(\sqrt2,0,0)^T$. Maka $u_1=e_2,u_2=e_1,u_3=e_3$, singular values $2\sqrt2,\sqrt2$. Matriks $U=[e_2\ e_1\ e_3]$, $V=[v_1\ v_2]$, dan $\Sigma=\begin{bmatrix}2\sqrt2&0\\0&\sqrt2\\0&0\end{bmatrix}$. Periksa $U\Sigma V^T$ memberi baris $(1,1),(2,-2),(0,0)$.

E8. Ambil basis eigen ortonormal $v_i$ dari $A^TA$, urutkan nilai positif. Untuk $i\le r$, definisikan $u_i=Av_i/\sigma_i$. Keluarga $u_i$ ortonormal, sehingga $r\le m$, dan jelas $r\le n$. Perluas menjadi basis output. Untuk $i\gt r$, $Av_i=0$. Bandingkan setiap kolom $AV$ dengan $U\Sigma$; keduanya $\sigma_i u_i$ untuk indeks positif dan nol untuk lainnya. Jadi $AV=U\Sigma$ dan $A=U\Sigma V^T$.

E9. $u_1=e_1$, $v_1=(1,1)^T/\sqrt2$, $\sigma_1=3\sqrt2$. Maka $A^+=\frac16\begin{bmatrix}1&0\\1&0\end{bmatrix}$, dan $x_*=(1,1)^T$. Semua peminimum residual memenuhi $3x_1+3x_2=6$, sehingga berbentuk $(1+t,1-t)^T$. Residual minimum $(0,-2)^T$ dan norma masukan kuadrat $2+2t^2$ minimum unik pada $t=0$.

E10. Tulis $b=\sum_i\beta_i u_i$, $x=\sum_jc_jv_j$. Norma residual kuadrat sama dengan $\sum_{i=1}^r(\sigma_i c_i-\beta_i)^2+\sum_{i=r+1}^m\beta_i^2$. Minimum mengharuskan $c_i=\beta_i/\sigma_i$ pada indeks positif, dan membebaskan indeks sisanya. Karena norma masukan kuadrat $\sum_jc_j^2$, pilihan minimum unik mengatur semua koefisien bebas nol, menghasilkan $x_*=\sum_i(\beta_i/\sigma_i)v_i=A^+b$.

## Cek penguasaan

Sebelum melanjutkan, pastikan Anda dapat menerangkan perbedaan diagonalisasi ortogonal dan SVD: yang pertama menggunakan satu basis ortonormal untuk operator simetris persegi, yang kedua memakai dua basis ortonormal yang mungkin berbeda ukuran.

Jika pernah membagi $Av_i$ dengan nilai singular nol atau menganggap $U_rU_r^T$ selalu identitas, ulangi LA10.05–07 dan E6–E10. Perhatikan pula bahwa bentuk kuadrat positif tidak boleh diperiksa hanya dari entri diagonal tanpa syarat tambahan.
