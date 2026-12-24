# Bab 10.1 B — Bentuk kuadrat, kongruensi, dan hukum inersia

Pada bagian sebelumnya kita memahami bagaimana matriks simetris dapat didiagonalisasi secara ortogonal. Sekarang kita menggunakan hasil itu untuk membaca fungsi kuadrat multivariabel, menentukan bentuk geometrinya, dan menguji positif definit tanpa selalu menghitung semua nilai eigen.

**Rujukan utama:** R5a, Philip Korman, *Lectures on Linear Algebra and its Applications*, revisi 15 Agustus 2023, §5.6 halaman cetak 173–184 (PDF 179–190), termasuk semua latihan. R5b, revisi lengkap 20 Agustus 2023 [naskah penulis](https://homepages.uc.edu/~kormanp/Text1.pdf), §7.1 halaman 254–257 dan latihan matriks halaman 260–261, menjadi sumber tambahan untuk LDL dan kriteria Sylvester. Diagonalisasi simultan bentuk kuadrat dan hasil bagi Rayleigh dari pp177–181 dilanjutkan pada LA10.12–14; aplikasi Hessian dan kalkulus multivariabel dikembangkan tersendiri. Contoh, pembuktian pengganti, dan latihan berikut disusun mandiri.

## LA10.08 — Bentuk kuadrat dan representasi simetris

### Definisi yang lebih sempit daripada polinomial derajat dua

Bentuk kuadrat (*quadratic form*) ialah polinomial homogen berderajat dua dalam variabel real $x_1,\ldots,x_n$. Kata **kuadrat** berasal dari Latin *quadratus*, berkaitan dengan persegi; **bentuk** di sini menyatakan pola aljabar homogen tertentu.

Contohnya $2x^2-6xy+5y^2$ adalah bentuk kuadrat. Semua sukunya memiliki jumlah pangkat dua.

Sebaliknya, $2x^2-6xy+5y^2+3x-1$ bukan bentuk kuadrat murni, karena memiliki suku linear dan konstanta. Ia adalah fungsi kuadratik yang bagian derajat duanya merupakan bentuk kuadrat. Perbedaan ini akan penting saat membahas translasi titik pusat atau Hessian.

Bentuk umum dapat ditulis

```math
q(x)=\sum_{i=1}^n d_i x_i^2+\sum_{i\lt j}k_{ij}x_ix_j.
```

Sifat homogen berarti $q(tx)=t^2q(x)$ untuk setiap skalar real $t$.

### Dari matriks ke bentuk kuadrat

Jika $A\in\mathbb R^{n\times n}$, maka

```math
x^TAx=\sum_{i=1}^n\sum_{j=1}^n a_{ij}x_ix_j.
```

Jika $A$ simetris, dua entri luar diagonal $a_{ij}=a_{ji}$ menyumbang pada monomial yang sama. Jadi

```math
x^TAx=\sum_i a_{ii}x_i^2+2\sum_{i\lt j}a_{ij}x_ix_j.
```

Untuk memperoleh matriks simetris suatu bentuk kuadrat:

1. Koefisien $x_i^2$ menjadi entri diagonal ke-$i$.
2. Separuh koefisien $x_ix_j$ untuk $i\ne j$ menjadi kedua entri $a_{ij},a_{ji}$.
3. Suku yang tidak ada mendapat koefisien nol.

Contoh:

```math
q(x,y,z)=3x^2-4xy+2yz+7z^2.
```

Matriks simetrisnya adalah

```math
A=\begin{bmatrix}3&-2&0\\-2&0&1\\0&1&7\end{bmatrix}.
```

Pemeriksaan: suku silang $xy$ adalah $(-2)xy+(-2)yx=-4xy$, sedangkan $yz$ muncul dua kali dengan koefisien satu.

Matriks diagonal mewakili kombinasi linear kuadrat variabel tanpa suku silang. Koefisien diagonal dapat negatif, nol, atau positif. Karena itu ungkapan jumlah kuadrat perlu dibedakan dari jumlah kuadrat berbobot positif biasa.

### Jika matriks awal tidak simetris

Setiap matriks real persegi dapat diuraikan secara unik menjadi bagian simetris dan antisimetri,

```math
A=H+K,\qquad H=\frac{A+A^T}{2},\qquad K=\frac{A-A^T}{2}.
```

Untuk vektor real $x$, skalar $x^TKx$ sama dengan transpose dirinya sendiri. Karena $K^T=-K$,

```math
x^TKx=(x^TKx)^T=x^TK^Tx=-x^TKx.
```

Jadi $x^TKx=0$. Maka $x^TAx=x^THx$.

Contoh $A=\begin{bmatrix}2&5\\-1&3\end{bmatrix}$ menghasilkan $2x^2+4xy+3y^2$. Matriks simetris representatifnya adalah $\begin{bmatrix}2&2\\2&3\end{bmatrix}$. Matriks awal dan representasi simetrisnya menghasilkan bentuk kuadrat yang sama meskipun tidak sama sebagai transformasi linear.

**Keunikan representasi simetris.** Andaikan $A,B$ simetris dan $x^T(A-B)x=0$ untuk semua $x$. Tuliskan $C=A-B$. Memilih $x=e_i$ memberi $c_{ii}=0$. Memilih $x=e_i+e_j$ memberi $c_{ii}+c_{jj}+2c_{ij}=0$, jadi $c_{ij}=0$. Maka $C=O$, atau $A=B$.

Dengan demikian sebuah bentuk kuadrat memiliki tepat satu matriks simetris representatif, walaupun ada banyak representasi nonsimetris.

### Polarization identity

Bentuk kuadrat menentukan hasil kali bilinear simetris yang melandasinya. Untuk $q(x)=x^TAx$ dengan $A$ simetris,

```math
q(x+y)-q(x-y)=4x^TAy.
```

Buktinya dengan mengembangkan kedua kuadrat: suku $q(x)$ dan $q(y)$ saling menghapus, sedangkan suku silang memberi empat kali bentuk bilinear $x^TAy$.

Ini disebut identitas polarisasi, dari gagasan pemisahan kontribusi arah melalui kombinasi tambah dan kurang. Identitas menunjukkan bahwa matriks simetris dapat dipulihkan dari fungsi $q$ saja, bukan sekadar dari contoh numerik.

### Jumlah monomial

Karena $x_ix_j=x_jx_i$ untuk bilangan real, terdapat $n$ monomial kuadrat murni dan $n(n-1)/2$ monomial campuran berbeda. Maksimum jumlah monomial adalah $n(n+1)/2$.

Sebagai contoh, jika $a_{ij}=2i+2j$ bahkan untuk ukuran besar, matriks simetris karena pertukaran $i,j$ tidak mengubah entri. Koefisien monomial $x_2x_5$ adalah $2a_{25}=2(4+10)=28$.

## LA10.09 — Perubahan koordinat, kongruensi, dan hukum inersia

### Mengganti variabel

Misalkan $x=Sy$ dengan $S$ matriks real invertibel. Setiap $x$ bersesuaian tepat dengan satu $y=S^{-1}x$. Bentuk kuadrat berubah menjadi

```math
q(x)=x^TAx=(Sy)^TA(Sy)=y^T(S^TAS)y.
```

Matriks $B=S^TAS$ dikatakan **kongruen** dengan $A$. Istilah kongruen berasal dari Latin *congruere*, berkorespondensi atau bersesuaian.

Jika $A$ simetris, $B$ juga simetris karena $B^T=S^TA^TS=B$.

Jangan menyamakan kongruensi dengan keserupaan matriks. Keserupaan operator adalah $S^{-1}AS$, sedangkan kongruensi bentuk kuadrat adalah $S^TAS$. Keduanya sama dalam kasus khusus $S$ ortogonal, karena $S^{-1}=S^T$.

Contoh $A=I_2$ dan $S=\operatorname{diag}(2,3)$ memberi $S^TAS=\operatorname{diag}(4,9)$. Kedua matriks kongruen, tetapi nilai eigen berbeda. Jadi kongruensi umum tidak mempertahankan daftar nilai eigen.

### Diagonalisasi ortogonal bentuk kuadrat

Dari teorema spektral, matriks simetris $A=QDQ^T$ dengan $Q$ ortogonal dan $D=\operatorname{diag}(\lambda_i)$.

Pilih $x=Qy$, sehingga

```math
q(x)=\lambda_1y_1^2+\cdots+\lambda_ny_n^2.
```

Tidak ada suku silang dalam koordinat baru. Karena $Q$ ortogonal, panjang dan sudut tetap.

Sebagai contoh, untuk

```math
q(x_1,x_2)=5x_1^2+4x_1x_2+5x_2^2,
```

matriksnya $\begin{bmatrix}5&2\\2&5\end{bmatrix}$ dengan nilai eigen $7,3$. Pilih

```math
Q=\frac1{\sqrt2}\begin{bmatrix}1&1\\1&-1\end{bmatrix}.
```

Kolom pertama berpasangan dengan nilai tujuh, kolom kedua dengan nilai tiga. Substitusi $x_1=(y_1+y_2)/\sqrt2$, $x_2=(y_1-y_2)/\sqrt2$ menghasilkan $q=7y_1^2+3y_2^2$.

### Normalisasi tanda

Dengan kongruensi yang lebih umum, kita dapat menormalisasi besarnya koefisien eigen tak nol.

Jika $D=\operatorname{diag}(\lambda_1,\ldots,\lambda_n)$, pilih $R$ diagonal dengan entri $1/\sqrt{|\lambda_i|}$ bila $\lambda_i\ne0$, dan entri satu bila $\lambda_i=0$. Matriks $R$ invertibel.

Maka

```math
R^TDR=\operatorname{diag}(\operatorname{sgn}\lambda_i).
```

Setelah mengatur ulang koordinat, setiap bentuk kuadrat real dapat dibawa ke bentuk kanonik

```math
z_1^2+\cdots+z_p^2-z_{p+1}^2-\cdots-z_{p+q}^2,
```

dengan $r=n-p-q$ variabel lainnya tidak muncul.

Tripel $(p,q,r)$ disebut **inersia**, yaitu banyak nilai eigen positif, negatif, dan nol dengan multiplicity. Kata inersia berasal dari Latin *inertia*, keadaan tidak berubah atau lamban. Di sini yang tidak berubah adalah jumlah tanda ketika kita melakukan kongruensi invertibel.

### Bukti hukum inersia Sylvester

Kita akan membuktikan secara langsung, tanpa mengasumsikan kontinuitas akar polinomial atau menelusuri suatu lintasan matriks.

Misalkan bentuk kuadrat memiliki $p$ nilai eigen positif. Dalam koordinat ortogonal di mana bentuk diagonal, subruang yang dibangkitkan $p$ arah eigen positif memiliki sifat $q(x)\gt 0$ untuk setiap anggotanya yang bukan nol.

Kita klaim bahwa $p$ adalah **dimensi maksimum** ruang bagian yang memiliki sifat tersebut.

Ambil ruang bagian $W$ dengan $\dim W\gt p$. Definisikan $Z$ sebagai jumlah ruang eigen negatif dan nol, yang berdimensi $n-p$. Maka

```math
\dim W+\dim Z\gt p+(n-p)=n.
```

Dari rumus dimensi penjumlahan subruang,

```math
\dim(W\cap Z)=\dim W+\dim Z-\dim(W+Z)\gt 0.
```

Jadi terdapat vektor tak nol di $W\cap Z$. Pada $Z$, bentuk kuadrat tidak positif secara ketat: $q(x)\le0$. Ini bertentangan dengan sifat bahwa setiap vektor tak nol di $W$ mempunyai nilai positif.

Maka tidak ada ruang positif dengan dimensi lebih besar dari $p$, dan dimensi $p$ memang tercapai.

Argumen yang sama untuk $-A$ menunjukkan bahwa $q$, banyak nilai eigen negatif, adalah dimensi maksimum ruang bagian tempat bentuk bernilai negatif ketat.

Sekarang jika $B=S^TAS$ dan $S$ invertibel, setiap ruang bagian $W$ pada variabel $y$ dipetakan bijektif secara linear ke $SW$ pada variabel $x$, dan

```math
y^TBy=(Sy)^TA(Sy).
```

Invertibilitas mempertahankan dimensi, vektor tak nol, serta tanda nilai bentuk. Jadi maksimal dimensi positif dan negatif masing-masing tetap, sehingga $p_B=p_A$, $q_B=q_A$. Karena ukuran matriks sama, $r_B=n-p_B-q_B=r_A$.

Hukum inersia terbukti untuk matriks simetris real, termasuk singular.

Bukti ini melengkapi pendekatan R5a p179 yang memakai kontinuitas nilai eigen dan QR dengan diagonal tertentu; pembuktian di atas tidak perlu asumsi diagonal QR positif atau argumen perturbasi nilai nol.

### Rank, determinan, dan klasifikasi

Karena $S$ invertibel,

```math
\operatorname{rank}(S^TAS)=\operatorname{rank}A,\qquad
\det(S^TAS)=(\det S)^2\det A.
```

Jadi tanda determinan (atau nolnya) tetap, tetapi nilainya tidak harus sama. Banyak akar nol juga tetap berdasarkan hukum inersia atau kesamaan rank pada matriks simetris.

Hukum inersia memberi klasifikasi lengkap kongruensi matriks real simetris: dua matriks simetris ukuran sama kongruen jika dan hanya jika memiliki tripel inersia sama.

Arah keharusan telah dibuktikan. Untuk kecukupan, setiap matriks dapat dibawa ke diagonal tanda $\operatorname{diag}(I_p,-I_q,0_r)$ melalui matriks invertibel. Jika $S_A^TAS_A=J=S_B^TBS_B$, maka

```math
B=(S_A S_B^{-1})^T A(S_A S_B^{-1}).
```

Jadi dua matriks benar-benar kongruen, walaupun nilai eigen awalnya dapat berbeda.

## LA10.10 — Klasifikasi bentuk, geometri, dan bentuk Gram

### Klasifikasi tanda

Untuk matriks simetris $A$ dengan inersia $(p,q,r)$, bentuk kuadratnya termasuk salah satu kategori berikut.

- **Positif definit:** $p=n$; nilai bentuk selalu positif untuk $x\ne0$.
- **Negatif definit:** $q=n$; nilai bentuk selalu negatif untuk $x\ne0$.
- **Positif semidefinit:** $q=0$; bentuk tidak negatif. Jika $r\gt 0$, bukan positif definit.
- **Negatif semidefinit:** $p=0$; bentuk tidak positif. Jika $r\gt 0$, bukan negatif definit.
- **Indefinit:** $p,q\gt 0$; ada arah dengan nilai positif dan ada arah dengan nilai negatif.

Bentuk nol, dengan $p=q=0,r=n$, sekaligus positif dan negatif semidefinit. Istilah semidefinit di sini mencakup definit sebagai kasus khusus jika semua tanda memenuhi pertidaksamaan lemah.

Jika matriks PSD mempunyai determinan tak nol, tidak ada nilai eigen nol; maka seluruh nilai eigen positif dan matriks PD.

Untuk bentuk indefinit atau semidefinit singular, adanya vektor tak nol dengan nilai bentuk nol tidak selalu berarti $Ax=0$. Pada PSD, $x^TAx=0$ memang ekuivalen $Ax=0$, karena dalam basis eigen hanya koordinat pada nilai eigen nol yang dapat bertahan. Pada indefinit, kontribusi positif dan negatif dapat saling membatalkan.

Contoh $A=\operatorname{diag}(1,-1)$ dan $x=(1,1)^T$ memberi $x^TAx=0$ tetapi $Ax=(1,-1)^T\ne0$.

### Kurva tingkat dua variabel

Setelah diagonalisasi ortogonal, persamaan $q(x)=c$ menjadi $\lambda_1y_1^2+\lambda_2y_2^2=c$.

Untuk $\lambda_1,\lambda_2\gt 0$:

- Jika $c\gt 0$, hasilnya elips dengan panjang semisumbu $\sqrt{c/\lambda_1}$ dan $\sqrt{c/\lambda_2}$.
- Jika $c=0$, hanya titik asal.
- Jika $c\lt 0$, himpunan kosong.

Jika kedua nilai eigen negatif, kalikan persamaan dengan minus satu dan gunakan klasifikasi sama dengan tanda $c$ dibalik.

Jika $\lambda_1\gt 0,\lambda_2\lt 0$ dan $c\gt 0$, hiperbola terbuka pada arah $y_1$. Jika $c\lt 0$, ia terbuka pada arah $y_2$. Jika $c=0$, persamaan menjadi pasangan garis melalui asal,

```math
y_2=\pm\sqrt{\lambda_1/|\lambda_2|}\,y_1.
```

Jika $\lambda_1\gt 0,\lambda_2=0$, maka untuk $c\gt 0$ kita memperoleh dua garis paralel $y_1=\pm\sqrt{c/\lambda_1}$; $c=0$ memberi satu garis; $c\lt 0$ kosong. Kasus negatif semidefinit serupa dengan pembalikan tanda.

Jika kedua nilai nol, seluruh bidang memenuhi saat $c=0$, dan tidak ada titik memenuhi saat $c\ne0$.

Karena bentuk kuadrat homogen tidak memiliki suku linear, parabola tidak muncul sebagai kurva tingkat nondegenerat dari bentuk murni ini. Parabola dapat muncul setelah menambahkan suku linear dalam arah nilai eigen nol.

### Contoh elips dan hiperbola yang diputar

Gunakan bentuk $q(x)=5x_1^2+4x_1x_2+5x_2^2$ dari LA10.09, yang menjadi $7y_1^2+3y_2^2$.

Untuk $q(x)=1$, kurva merupakan elips. Arah sumbu eigen $u_1=(1,1)^T/\sqrt2$ dan $u_2=(1,-1)^T/\sqrt2$, dengan semisumbu $1/\sqrt7$ dan $1/\sqrt3$. Dalam koordinat awal garis sumbunya $x_2=x_1$ dan $x_2=-x_1$.

Sekarang kurangi empat kali norma kuadrat. Bentuk baru

```math
q_H(x)=x_1^2+4x_1x_2+x_2^2
=q(x)-4\|x\|^2
```

memiliki matriks awal dikurangi $4I$. Basis eigen sama, nilai eigen bergeser menjadi $3,-1$.

Maka $q_H(x)=1$ berubah menjadi $3y_1^2-y_2^2=1$. Hiperbola terbuka sepanjang $y_1$, yaitu arah garis $x_2=x_1$. Dari persamaan, jika $y_2=0$, titik puncaknya $y_1=\pm1/\sqrt3$; ketika $y_1=0$, tidak ada solusi real.

Sumber R5a p177 menuliskan contoh hiperbola dengan satu koefisien positif pada arah $y_1$ dan satu negatif pada arah $y_2$, tetapi menyebut hiperbola terbuka pada arah $y_2$. Arah yang benar untuk ruas kanan positif adalah arah koefisien positif $y_1$. Pemeriksaan dengan menetapkan salah satu koordinat nol mencegah kesalahan ini.

### Matriks Hilbert sebagai Gram integral

Hilbert matrix dinamai menurut David Hilbert. Untuk ukuran $n$, entrinya

```math
H_{ij}=\frac1{i+j-1}.
```

Kita ingin membuktikan bahwa $H$ PD tanpa menghitung semua nilai eigen.

Di kalkulus kita telah mengetahui bahwa

```math
\int_0^1t^{i+j-2}\,dt=\frac1{i+j-1}.
```

Jadi entri Hilbert adalah hasil kali dalam fungsi $t^{i-1}$ dan $t^{j-1}$ pada interval $[0,1]$.

Untuk $x=(x_1,\ldots,x_n)^T$, bentuk polinomial $p_x(t)=x_1+x_2t+\cdots+x_nt^{n-1}$. Karena jumlah berhingga, kita dapat menukar penjumlahan dan integral.

```math
\begin{aligned}
x^THx
&=\sum_{i,j}x_ix_j\int_0^1t^{i+j-2}\,dt\\
&=\int_0^1\left(\sum_i x_it^{i-1}\right)^2dt\\
&=\int_0^1p_x(t)^2\,dt.
\end{aligned}
```

Integrannya tidak negatif. Jika $x\ne0$, polinomial $p_x$ bukan polinomial nol. Ia tidak mungkin nol di setiap titik $[0,1]$ karena polinomial nonnol dengan derajat hingga hanya mempunyai berhingga banyak akar.

Maka terdapat titik $t_0\in(0,1)$ dengan $p_x(t_0)\ne0$. Karena kontinu, ada interval kecil sekitar titik itu di mana $p_x(t)^2$ dibatasi di bawah oleh suatu bilangan positif. Oleh karena itu integral benar-benar positif, bukan sekadar tidak negatif.

Maka $H$ positif definit.

Ini contoh khusus matriks Gram integral: bila fungsi kontinu $f_i$ independen pada interval, matriks dengan entri $\int f_if_j$ PD. Jika tidak independen, matriks tetap PSD, tetapi kombinasi fungsi yang identik nol memberikan arah koefisien nontrivial bernilai nol.

Perhatikan bahwa positif definit secara eksak tidak menjamin perhitungan numerik mudah. Matriks Hilbert berukuran besar terkenal dapat sangat buruk kondisinya karena beberapa arah kombinasi polinomial menghasilkan integral sangat kecil. Kita tidak menyimpulkan ukuran kondisi hanya dari tanda definiteness.

### Produk dua matriks positif definit

Untuk melengkapi hubungan dengan latihan spektral di R5a p173, jika $A,U$ simetris PD, maka

```math
\sum_{i,j}a_{ij}u_{ij}=\operatorname{tr}(AU)\gt 0.
```

Kesamaan pertama mengikuti simetri $U$: $\operatorname{tr}(AU)=\sum_{i,j}a_{ij}u_{ji}$.

Pilih diagonalisasi ortogonal $A=QDQ^T$ dan tulis $V=Q^TUQ$. Matriks $V$ PD karena kongruensi invertibel. Maka seluruh $v_{ii}\gt 0$, dan sifat siklik trace memberi

```math
\operatorname{tr}(AU)=\operatorname{tr}(DV)=\sum_i\lambda_iv_{ii}\gt 0.
```

Tidak boleh mengganti kongruensi ortogonal ini dengan sembarang keserupaan tak ortogonal lalu menyimpulkan matriks hasil tetap simetris PD. Yang menjaga sifat bentuk kuadrat adalah kongruensi.

## LA10.11 — LDL, kriteria Sylvester, dan minor utama

### Mengapa tidak selalu menghitung nilai eigen?

Definisi PD melalui nilai eigen benar, tetapi menentukan seluruh nilai eigen dapat mahal atau tidak praktis. Kita menginginkan uji aritmetika yang dapat dilakukan melalui eliminasi dan determinan submatriks.

Nama **kriteria Sylvester** merujuk pada James Joseph Sylvester. Kriteria ini menyatakan syarat perlu dan cukup untuk definiteness melalui minor-minor tertentu.

### Submatriks utama dan minor utama awal

Untuk himpunan indeks $I\subseteq\{1,\ldots,n\}$, submatriks utama (*principal submatrix*) diperoleh dengan mempertahankan baris dan kolom dengan indeks sama dalam himpunan $I$. Determinannya disebut minor utama.

Yang disebut **minor utama awal** (*leading principal minor*) memakai indeks $1,\ldots,k$ untuk suatu $k$.

Tulis $A_k=A_{\{1,\ldots,k\},\{1,\ldots,k\}}$ dan $\Delta_k=\det A_k$, serta konvensi $\Delta_0=1$.

Contoh pada matriks ukuran tiga: submatriks utama pada indeks $\{1,3\}$ adalah $\begin{bmatrix}a_{11}&a_{13}\\a_{31}&a_{33}\end{bmatrix}$, tetapi ia bukan submatriks utama awal ukuran dua.

R5b pp255–256 menggunakan istilah *principal minors* untuk daftar blok kiri atas $A_1,\ldots,A_n$. Kita membedakan istilah awal tersebut dari seluruh minor utama agar uji semidefinit tidak disalahgunakan.

### LDL dengan pivot skalar

Misalkan $A$ simetris dan semua minor utama awal $\Delta_k\ne0$. Maka eliminasi dapat dilakukan tanpa pertukaran baris dan memperoleh faktorisasi

```math
A=LDL^T,
```

dengan $L$ segitiga bawah berdiagonal satu, dan $D=\operatorname{diag}(d_1,\ldots,d_n)$ berisi pivot skalar tak nol.

Kita buktikan langsung dengan satu langkah blok, bukan hanya mengasumsikan bahwa simetri akan membuat $U=L^T$.

Tulis $A$ sebagai

```math
A=\begin{bmatrix}a&b^T\\b&C\end{bmatrix},\qquad a=\Delta_1\ne0.
```

Definisikan $S=C-bb^T/a$, yaitu komplemen Schur yang simetris. Perkalian blok memberi

```math
A=
\begin{bmatrix}1&0\\b/a&I\end{bmatrix}
\begin{bmatrix}a&0\\0&S\end{bmatrix}
\begin{bmatrix}1&b^T/a\\0&I\end{bmatrix}.
```

Untuk setiap minor utama awal ukuran $k\ge2$ dari $A$, operasi eliminasi serupa pada blok berukuran $k$ menunjukkan bahwa determinannya sama dengan $a$ kali minor utama awal ukuran $k-1$ dari $S$. Karena $\Delta_k\ne0$, semua minor utama awal dari $S$ juga tak nol.

Induksi pada ukuran memberi faktorisasi $S=L_SD_SL_S^T$, dan memasukkan faktorisasi tersebut menghasilkan $A=LDL^T$ dengan struktur yang diinginkan.

Pivot pertama adalah $d_1=a$. Untuk setiap $k$, blok utama awal dari $A=LDL^T$ adalah $A_k=L_kD_kL_k^T$ karena $L$ segitiga bawah. Maka

```math
\Delta_k=d_1d_2\cdots d_k,\qquad
d_k=\frac{\Delta_k}{\Delta_{k-1}}.
```

Ini menunjukkan hubungan yang tepat antara minor utama awal, pivot, dan faktorisasi. Faktorisasi tanpa pivot skalar nol tidak dijamin oleh $\det A\ne0$ saja. Misalnya $A=\begin{bmatrix}0&1\\1&0\end{bmatrix}$ invertibel tetapi pivot pertama nol; LDL dengan pivot skalar tak nol tanpa permutasi tidak mungkin. Metode pivot blok atau pertukaran simetris diperlukan dalam keadaan seperti itu.

### Contoh LDL numerik

Ambil

```math
A=\begin{bmatrix}4&2&0\\2&5&2\\0&2&3\end{bmatrix}.
```

Pivot pertama empat dan pengali $l_{21}=1/2$, $l_{31}=0$. Komplemen Schur menjadi $\begin{bmatrix}4&2\\2&3\end{bmatrix}$.

Pivot kedua empat, pengali $l_{32}=1/2$, dan pivot ketiga $3-2^2/4=2$.

Maka

```math
L=\begin{bmatrix}1&0&0\\1/2&1&0\\0&1/2&1\end{bmatrix},
\qquad D=\operatorname{diag}(4,4,2).
```

Perkalian $LDL^T$ memberikan $A$. Bentuk kuadratnya sekarang dapat ditulis sebagai

```math
x^TAx=4(x_1+x_2/2)^2+4(x_2+x_3/2)^2+2x_3^2.
```

Karena setiap pivot positif dan $L^T$ invertibel, bentuk positif untuk setiap vektor tak nol.

Minor utama awal $\Delta_1=4,\Delta_2=16,\Delta_3=32$ dan rasionya sesuai pivot $4,4,2$.

### Kriteria Sylvester untuk positif definit

Teorema: matriks real simetris $A$ positif definit jika dan hanya jika semua $\Delta_k\gt 0$ untuk $k=1,\ldots,n$.

**Arah perlu.** Jika $A$ PD, setiap submatriks utama $A_I$ juga PD. Ambil vektor tak nol $y$ di koordinat indeks $I$, sisipkan nol di koordinat lain untuk memperoleh $x\ne0$. Maka $y^TA_Iy=x^TAx\gt 0$.

Karena submatriks utama simetris PD, semua nilai eigennya positif; determinannya positif. Secara khusus setiap minor utama awal positif.

**Arah cukup.** Jika semua $\Delta_k\gt 0$, LDL tanpa pertukaran tersedia menurut bukti tadi. Pivot $d_k=\Delta_k/\Delta_{k-1}\gt 0$. Untuk sembarang $x\ne0$, ambil $y=L^Tx$. Vektor $y\ne0$ karena $L^T$ invertibel.

```math
x^TAx=y^TDy=\sum_{i=1}^n d_i y_i^2\gt 0.
```

Maka $A$ PD.

Untuk negatif definit, terapkan kriteria pada $-A$. Blok utamanya $(-A)_k=-A_k$ sehingga

```math
A\text{ negatif definit}
\quad\Longleftrightarrow\quad
(-1)^k\Delta_k\gt 0\quad\text{untuk setiap }k.
```

Dengan kata lain tanda minor utama awal harus berselang negatif, positif, negatif, dan seterusnya.

### PSD memerlukan perhatian tambahan

Kriteria PD tidak dapat diubah begitu saja dari $\gt 0$ menjadi $\ge0$ untuk minor utama awal.

Contoh $A=\operatorname{diag}(0,-1)$ mempunyai $\Delta_1=0$ dan $\Delta_2=0$, keduanya tidak negatif, tetapi $e_2^TAe_2=-1\lt 0$, sehingga tidak PSD.

Kriteria tepat untuk PSD adalah: **seluruh minor utama**, bukan hanya minor utama awal, tidak negatif.

Bukti arah perlu sama seperti sebelumnya, dengan pertidaksamaan lemah: setiap submatriks utama dari PSD tetap PSD. Produk nilai eigen tidak negatif; semua minor utama tidak negatif.

Untuk arah cukup, andaikan semua minor utama $A$ tidak negatif. Ambil $\varepsilon\gt 0$. Untuk setiap blok utama awal $A_k$, kita gunakan identitas

```math
\det(A_k+\varepsilon I_k)
=\sum_{I\subseteq\{1,\ldots,k\}}
\varepsilon^{k-|I|}\det(A_k[I,I]).
```

Identitas ini mengikuti multilinearitas determinan terhadap kolom. Pilih pada tiap kolom antara kolom asli dan $\varepsilon e_j$. Jika memilih kolom identitas pada indeks di luar $I$, ekspansi kofaktor pada indeks yang sama menghapus baris dan kolom yang sesuai, meninggalkan determinan submatriks utama $A_k[I,I]$ dengan tanda positif. Suku $I=\varnothing$ memakai determinan kosong satu.

Semua suku tidak negatif menurut hipotesis, dan suku $\varepsilon^k$ positif. Maka semua minor utama awal dari $A+\varepsilon I$ positif. Kriteria Sylvester ketat menunjukkan matriks itu PD.

Untuk setiap $x\ne0$,

```math
x^TAx+\varepsilon\|x\|^2\gt 0\qquad(\varepsilon\gt 0).
```

Jika $x^TAx\lt 0$, kita dapat memilih $\varepsilon$ cukup kecil sehingga ruas kiri negatif, kontradiksi. Maka $x^TAx\ge0$ untuk semua $x$. Jadi $A$ PSD.

Hal serupa berlaku bagi negatif semidefinit dengan menerapkan kriteria PSD pada $-A$, yakni setiap minor utama berukuran $k$ memenuhi $(-1)^k\det A_I\ge0$.

Kriteria seluruh minor utama ini tidak selalu merupakan metode komputasi efisien karena ada banyak himpunan indeks. Secara numerik, metode yang tepat menyesuaikan struktur dan toleransi kesalahan. Kebenaran aljabar eksak tidak menghapus persoalan pembulatan.

### Beberapa uji cepat

Untuk simetris ukuran dua $A=\begin{bmatrix}a&b\\b&c\end{bmatrix}$, dapat diringkas:

- PD jika $a\gt 0$ dan $ac-b^2\gt 0$.
- Negatif definit jika $a\lt 0$ dan $ac-b^2\gt 0$.
- Indefinit jika determinan $ac-b^2\lt 0$ (produk dua nilai eigen negatif).
- PSD jika $a\ge0,c\ge0,ac-b^2\ge0$.
- Negatif semidefinit jika $a\le0,c\le0,ac-b^2\ge0$.

Jika determinan nol, jangan langsung menyatakan indefinit; mungkin PSD, negatif semidefinit, atau nol. Pada ukuran lebih besar, determinan negatif saja hanya menunjukkan jumlah nilai negatif ganjil bila semua nilai tidak nol, bukan keseluruhan kategori.

Uji cukup lain untuk PD adalah dominasi diagonal ketat dengan diagonal positif:

```math
a_{ii}\gt \sum_{j\ne i}|a_{ij}|\quad\text{untuk semua }i.
```

Bukti langsung: dari $2|x_ix_j|\le x_i^2+x_j^2$, kita mendapat

```math
x^TAx\ge\sum_i\left(a_{ii}-\sum_{j\ne i}|a_{ij}|\right)x_i^2\gt 0\quad(x\ne0).
```

Ini sejalan dengan batas Gershgorin. Jika $\lambda$ nilai eigen dengan vektor eigen $v$ tak nol, pilih indeks $i$ dengan $|v_i|$ maksimum. Dari $(\lambda-a_{ii})v_i=\sum_{j\ne i}a_{ij}v_j$, diperoleh $|\lambda-a_{ii}|\le\sum_{j\ne i}|a_{ij}|$. Jika setiap interval Gershgorin dari matriks simetris terletak di sebelah kanan nol, semua nilai eigen positif.

Uji dominasi diagonal hanyalah syarat cukup, bukan syarat perlu; misalnya matriks $H$ Hilbert dapat PD walaupun tidak dominan diagonal ketat.

**Batas sumber:** R5b §7.1 menggunakan LDL dan minor utama awal untuk kriteria PD; kondisi yang tepat dibedakan dari semua minor utama untuk uji PSD. Aplikasi Hessian akan memerlukan teori turunan multivariabel dan galat Taylor; kita belum mengklaim bahwa seluruh §7.1 selesai hanya dengan membuktikan definiteness.

## Latihan bertingkat

### A — Representasi bentuk kuadrat

1. Dari $A=\begin{bmatrix}4&-2\\-2&3\end{bmatrix}$, tulis bentuk kuadrat.
2. Dari $A=\begin{bmatrix}0&3\\3&-1\end{bmatrix}$, tulis bentuk kuadrat.
3. Tulis bentuk kuadrat untuk $A=\begin{bmatrix}2&1&-3\\1&0&2\\-3&2&5\end{bmatrix}$.
4. Tulis matriks simetris bentuk $3x^2+6xy-2y^2$.
5. Tulis matriks simetris bentuk $-4xy+7yz+2z^2$.
6. Tulis matriks simetris bentuk $x_1^2-3x_1x_3+2x_2x_4+8x_4^2$.
7. Untuk $A=\begin{bmatrix}3&5\\1&-2\end{bmatrix}$, cari representasi simetris dari $x^TAx$.
8. Buktikan bagian antisimetri suatu matriks tidak memengaruhi bentuk kuadrat real.
9. Buktikan keunikan matriks simetris representatif.
10. Jika $a_{ij}=3i+j$ untuk ukuran sepuluh, apakah matriks simetris? Berapa koefisien monomial $x_2x_5$ dari $x^TAx$?
11. Berapa maksimum monomial berbeda untuk bentuk kuadrat dengan 12 variabel?
12. Untuk $q(x,y)=x^2+2xy+4y^2$, verifikasi identitas polarisasi dengan vektor $u=(1,0)$, $v=(0,1)$.

### B — Kongruensi dan inersia

13. Hitung $S^TAS$ untuk $A=\operatorname{diag}(2,-3)$ dan $S=\operatorname{diag}(3,2)$.
14. Untuk soal 13, bandingkan nilai eigen dan inersia sebelum dan sesudah.
15. Jika $A=\operatorname{diag}(4,-9,0)$, cari kongruensi diagonal yang mengubahnya menjadi $\operatorname{diag}(1,-1,0)$.
16. Jika $A$ PD dan $S$ invertibel, buktikan $S^TAS$ PD.
17. Buktikan bahwa jika $A$ simetris, $S^TAS$ simetris untuk setiap $S$ sesuai ukuran.
18. Berikan contoh kongruensi yang mengubah nilai eigen.
19. Buktikan inersia matriks simetris tidak berubah oleh kongruensi invertibel melalui dimensi maksimum ruang positif dan negatif.
20. Jika $A$ memiliki inersia $(3,2,1)$, apa rank dan nullity-nya?
21. Dapatkah $\operatorname{diag}(2,-1,0)$ dan $\operatorname{diag}(7,0,-4)$ kongruen? Jelaskan.
22. Dapatkah $\operatorname{diag}(2,1,0)$ dan $\operatorname{diag}(7,0,-4)$ kongruen?
23. Jika $S$ singular, apakah hukum inersia masih berlaku? Berikan contoh tandingan.
24. Jika $\det A=-5$ dan $\det S=3$, hitung $\det(S^TAS)$.

### C — Diagonalisasi dan geometri

25. Diagonalisasikan $4x^2+2xy+4y^2$ menggunakan basis ortonormal.
26. Diagonalisasikan $2x^2-4xy-y^2$ dengan melengkapi kuadrat (kongruensi tidak harus ortogonal).
27. Diagonalisasikan $3x^2+2y^2+4yz+2z^2$ secara ortogonal.
28. Diagonalisasikan $-2x^2-2y^2-2z^2+2xy+2xz+2yz$ secara ortogonal. Jelaskan nilai eigen berulang.
29. Klasifikasikan kurva $5x^2+4xy+5y^2=1$ dan sebutkan kedua arah sumbunya.
30. Untuk kurva $x^2+4xy+y^2=1$, arah mana hiperbola terbuka?
31. Klasifikasikan $x^2-4y^2=0$.
32. Klasifikasikan $3x^2=6$ dan $3x^2=-6$.
33. Jelaskan mengapa bentuk kuadrat homogen murni tidak memberi parabola nondegenerat sebagai kurva tingkat.
34. Berikan contoh bentuk indefinit yang mempunyai vektor $x\ne0$ dengan $q(x)=0$ namun $Ax\ne0$.

### D — Definiteness dan Gram

35. Klasifikasikan $\operatorname{diag}(1,4,0)$.
36. Klasifikasikan $\operatorname{diag}(-1,0,-3)$.
37. Klasifikasikan $\operatorname{diag}(2,-1,0)$.
38. Apakah matriks PSD dengan determinan $3$ PD? Jelaskan.
39. Buktikan Hilbert ukuran dua $\begin{bmatrix}1&1/2\\1/2&1/3\end{bmatrix}$ PD menggunakan bentuk kuadrat atau melengkapi kuadrat.
40. Hitung matriks Gram integral untuk $f_1(t)=1$ dan $f_2(t)=2t$ pada $[0,1]$. Buktikan PD.
41. Jika $f_2=3f_1$ dengan $f_1$ kontinu tak nol, apakah matriks Gram keduanya PD?
42. Buktikan jika $A,U$ simetris PD, maka $\operatorname{tr}(AU)\gt 0$.

### E — LDL dan Sylvester

43. Tentukan minor utama awal matriks $\begin{bmatrix}3&1\\1&2\end{bmatrix}$, lalu putuskan PD.
44. Tentukan status negatif definit matriks $\begin{bmatrix}-3&1\\1&-2\end{bmatrix}$.
45. Tentukan status definiteness $\begin{bmatrix}2&3\\3&1\end{bmatrix}$.
46. Gunakan minor utama untuk menentukan apakah $\operatorname{diag}(0,-2)$ PSD.
47. Untuk $A=\begin{bmatrix}2&1&0\\1&3&1\\0&1&2\end{bmatrix}$, hitung $\Delta_1,\Delta_2,\Delta_3$.
48. Gunakan hasil soal 47 untuk menentukan pivot LDL dan definiteness.
49. Untuk $A=\begin{bmatrix}4&2\\2&5\end{bmatrix}$, temukan $L,D$ dalam $A=LDL^T$.
50. Berikan contoh matriks simetris invertibel yang gagal LDL tanpa pertukaran dengan pivot skalar pertama nol.
51. Jika $A$ PD, buktikan setiap submatriks utama juga PD.
52. Buktikan bahwa minor utama awal tidak negatif saja tidak cukup bagi PSD.
53. Gunakan dominasi diagonal untuk membuktikan $\begin{bmatrix}5&1&-1\\1&4&1\\-1&1&5\end{bmatrix}$ PD.
54. Buktikan bahwa jika semua minor utama matriks simetris tidak negatif, maka matriks PSD dengan menggunakan perturbasi $A+\varepsilon I$.

## Evaluasi mandiri

E1. Tulis matriks simetris dari $3x^2-4xy+2xz+6y^2-8yz$ lalu verifikasi dengan ekspansi.

E2. Untuk $A=\begin{bmatrix}1&4\\-2&3\end{bmatrix}$, cari bagian simetris dan antisimetri. Buktikan bentuk kuadrat hanya melihat bagian simetris.

E3. Diagonalisasikan $6x^2+4xy+6y^2$ secara ortogonal dan tentukan geometri kurva tingkat satu.

E4. Buktikan hukum inersia Sylvester, termasuk multiplicity nol, melalui karakterisasi dimensi maksimum subruang positif dan negatif.

E5. Untuk $A=\operatorname{diag}(2,-3,0)$ dan $S=\operatorname{diag}(2,3,1)$, hitung $B=S^TAS$ dan bandingkan inersia, determinan, serta nilai eigen.

E6. Buktikan matriks Hilbert ukuran $n$ PD melalui representasi Gram integral, termasuk alasan integral positif untuk polinomial nonnol.

E7. Hitung faktorisasi LDL untuk $A=\begin{bmatrix}4&2&0\\2&5&2\\0&2&4\end{bmatrix}$ dan nilai pivotnya.

E8. Buktikan kriteria Sylvester PD melalui LDL dan hubungan $d_k=\Delta_k/\Delta_{k-1}$.

E9. Jelaskan perbedaan syarat minor utama awal untuk PD dan seluruh minor utama untuk PSD. Berikan contoh kegagalan syarat longgar minor awal.

E10. Buktikan kriteria Sylvester negatif definit dan gunakan pada $\begin{bmatrix}-2&1&0\\1&-3&1\\0&1&-2\end{bmatrix}$.

## Pembahasan latihan

### A

1. $4x^2-4xy+3y^2$.
2. $6xy-y^2$.
3. $2x^2+2xy-6xz+4yz+5z^2$.
4. $\begin{bmatrix}3&3\\3&-2\end{bmatrix}$.
5. $\begin{bmatrix}0&-2&0\\-2&0&7/2\\0&7/2&2\end{bmatrix}$.
6. $\begin{bmatrix}1&0&-3/2&0\\0&0&0&1\\-3/2&0&0&0\\0&1&0&8\end{bmatrix}$.
7. $(A+A^T)/2=\begin{bmatrix}3&3\\3&-2\end{bmatrix}$.
8. Jika $K^T=-K$, skalar $x^TKx$ sama dengan transposenya $x^TK^Tx=-x^TKx$. Jadi nol.
9. Jika dua matriks simetris memiliki bentuk sama, selisih $C$ memenuhi $x^TCx=0$ untuk semua $x$. Gunakan $x=e_i$ untuk diagonal dan $x=e_i+e_j$ untuk luar diagonal, sehingga semua entri nol.
10. Tidak, secara umum $3i+j\ne3j+i$. Koefisien $x_2x_5$ adalah $a_{25}+a_{52}=11+17=28$.
11. $12\cdot13/2=78$.
12. $q(u+v)=q(1,1)=7$, $q(u-v)=q(1,-1)=3$, selisih empat. Matriks $A=\begin{bmatrix}1&1\\1&4\end{bmatrix}$ memberi $4u^TAv=4$.

### B

13. $\operatorname{diag}(18,-12)$.
14. Nilai eigen awal $2,-3$, hasil $18,-12$, berbeda. Inersia keduanya $(1,1,0)$.
15. Pilih $S=\operatorname{diag}(1/2,1/3,1)$. Maka $S^TAS=\operatorname{diag}(1,-1,0)$.
16. Untuk $y\ne0$, $Sy\ne0$ karena $S$ invertibel. Maka $y^TS^TASy=(Sy)^TA(Sy)\gt 0$. Matriks hasil simetris sehingga PD.
17. $(S^TAS)^T=S^TA^TS=S^TAS$.
18. $I_2$ dan $\operatorname{diag}(4,1)$ kongruen melalui $\operatorname{diag}(2,1)$, nilai eigen berbeda.
19. Pada koordinat diagonal, ruang arah positif berdimensi $p$. Ruang lain dengan dimensi lebih dari $p$ harus berpotongan nontrivial dengan ruang arah negatif dan nol, sehingga tak mungkin positif ketat. Jadi $p$ dimensi maksimum. Argumen untuk $-A$ memberi $q$. Kongruensi invertibel memetakan ruang bagian bijektif dengan tanda sama, maka $p,q$ tetap.
20. Rank $3+2=5$, nullity satu.
21. Ya, keduanya inersia $(1,1,1)$. Misalnya tukar posisi kedua dan ketiga, lalu skalakan arah positif serta negatif untuk mencocokkan koefisien.
22. Tidak. Inersia pertama $(2,0,1)$ dan kedua $(1,1,1)$.
23. Tidak. Dengan $A=I_2$, $S=\operatorname{diag}(1,0)$, hasil kongruensi $\operatorname{diag}(1,0)$ mempunyai satu nilai eigen nol baru.
24. $(\det S)^2\det A=9(-5)=-45$.

### C

25. Matriks $\begin{bmatrix}4&1\\1&4\end{bmatrix}$ memiliki nilai lima dan tiga. Gunakan $x=(y_1+y_2)/\sqrt2$, $y=(y_1-y_2)/\sqrt2$. Bentuk menjadi $5y_1^2+3y_2^2$.
26. $2(x-y)^2-3y^2$. Ambil $u=x-y,v=y$ (invers $x=u+v,y=v$), bentuk $2u^2-3v^2$.
27. Blok $y,z$ mempunyai matriks $\begin{bmatrix}2&2\\2&2\end{bmatrix}$, nilai empat dan nol. Gunakan $y=(u+v)/\sqrt2$, $z=(u-v)/\sqrt2$, maka bentuk $3x^2+4u^2$.
28. Matriks adalah $J-3I_3$. Nilai nol pada $(1,1,1)^T$, nilai minus tiga berulang dua pada bidang komponen berjumlah nol. Basis ortonormal: $(1,-1,0)^T/\sqrt2$, $(1,1,-2)^T/\sqrt6$, $(1,1,1)^T/\sqrt3$. Bentuk diagonal $-3u^2-3v^2$.
29. Elips, sumbu sepanjang garis $x_2=x_1$ dan $x_2=-x_1$, panjang semisumbu $1/\sqrt7$ dan $1/\sqrt3$.
30. Dengan basis sama seperti soal 29, matriks memiliki nilai $3,-1$. Hiperbola $3u^2-v^2=1$ terbuka pada arah $u$, yakni $x_2=x_1$.
31. $x=\pm2y$, pasangan garis melalui asal.
32. Pertama $x=\pm\sqrt2$, dua garis sejajar; kedua tidak memiliki solusi real.
33. Setelah perubahan ortogonal, bentuk menjadi hanya kuadrat kedua koordinat. Jika satu nilai nol, variabel itu bebas sepenuhnya, menghasilkan garis paralel, satu garis, atau kosong; tidak terdapat suku linear pada arah bebas seperti yang diperlukan parabola.
34. $A=\operatorname{diag}(1,-1)$, $x=(1,1)^T$. Bentuk nol, tetapi $Ax=(1,-1)^T$.

### D

35. PSD bukan PD, inersia $(2,0,1)$.
36. Negatif semidefinit bukan negatif definit, inersia $(0,2,1)$.
37. Indefinit, inersia $(1,1,1)$.
38. Ya. PSD berarti nilai eigen tidak negatif; determinan tak nol meniadakan nilai nol, sehingga seluruh nilai positif.
39. $x^2+xy+y^2/3=(x+y/2)^2+y^2/12$. Untuk $(x,y)\ne0$, setidaknya satu suku positif, maka PD.
40. $G=\begin{bmatrix}1&1\\1&4/3\end{bmatrix}$, dari integral $1$, $2t$, dan $4t^2$. Bentuknya $(x+y)^2+y^2/3\gt 0$ untuk vektor nonnol, jadi PD.
41. Tidak PD. Kombinasi $3f_1-f_2=0$ identik memberi arah koefisien nonnol dengan bentuk Gram nol. Matriks tetap PSD.
42. Diagonalisasikan $A=QDQ^T$ ortogonal. Matriks $V=Q^TUQ$ PD, sehingga $v_{ii}\gt 0$. Trace siklik memberi $\operatorname{tr}(AU)=\operatorname{tr}(DV)=\sum_i\lambda_iv_{ii}\gt 0$.

### E

43. $\Delta_1=3,\Delta_2=6-1=5\gt 0$. Keduanya positif, PD.
44. $\Delta_1=-3,\Delta_2=6-1=5$. Tanda negatif lalu positif, negatif definit.
45. Determinan $2-9=-7\lt 0$, nilai eigen berlainan tanda, indefinit.
46. Minor utama pada indeks kedua adalah $-2\lt 0$, sehingga bukan PSD. Matriks ini negatif semidefinit.
47. $\Delta_1=2,\Delta_2=6-1=5,\Delta_3=2(6-1)-2=8$.
48. Pivot $d_1=2,d_2=5/2,d_3=8/5$. Semuanya positif, PD.
49. $L=\begin{bmatrix}1&0\\1/2&1\end{bmatrix}$, $D=\operatorname{diag}(4,4)$ karena pivot kedua $5-2^2/4=4$.
50. $\begin{bmatrix}0&1\\1&0\end{bmatrix}$ mempunyai determinan minus satu, tetapi minor awal pertama nol; tidak bisa memulai eliminasi pivot skalar tanpa pertukaran.
51. Sisipkan nol pada koordinat di luar indeks submatriks. Vektor nonnol pada submatriks tetap nonnol setelah disisipkan. Bentuk kuadrat submatriks sama dengan bentuk kuadrat asal, yang positif ketat.
52. $\operatorname{diag}(0,-1)$ memiliki kedua minor awal nol tetapi bentuk kuadrat negatif pada $e_2$.
53. Baris pertama: $5\gt 2$, kedua: $4\gt 2$, ketiga: $5\gt 2$. Semua dominan diagonal ketat dengan diagonal positif. Batas kuadrat atau Gershgorin memberi PD.
54. Untuk $\varepsilon\gt 0$, setiap minor awal $A+\varepsilon I$ merupakan jumlah dari minor-minor utama yang sesuai, dikalikan pangkat $\varepsilon$, dan suku $\varepsilon^k$ positif. Jadi matriks PD dari Sylvester. Untuk setiap $x\ne0$, $x^TAx+\varepsilon\|x\|^2\gt 0$ untuk semua $\varepsilon\gt 0$; mengambil $\varepsilon\to0^+$ memberi $x^TAx\ge0$.

## Pembahasan evaluasi

E1. Matriks $\begin{bmatrix}3&-2&1\\-2&6&-4\\1&-4&0\end{bmatrix}$. Diagonal menyumbang $3x^2+6y^2$; entri luar diagonal menyumbang $2(-2)xy+2(1)xz+2(-4)yz$. Tepat bentuk yang diminta.

E2. $H=(A+A^T)/2=\begin{bmatrix}1&1\\1&3\end{bmatrix}$, $K=(A-A^T)/2=\begin{bmatrix}0&3\\-3&0\end{bmatrix}$. Karena $K^T=-K$, skalar $x^TKx=-x^TKx$ sehingga nol. Maka $x^TAx=x^THx$.

E3. Matriks $\begin{bmatrix}6&2\\2&6\end{bmatrix}$ memiliki nilai delapan dan empat, dengan basis satuan $(1,1)^T/\sqrt2$ serta $(1,-1)^T/\sqrt2$. Substitusi $x=(u+v)/\sqrt2$, $y=(u-v)/\sqrt2$ memberi $8u^2+4v^2$. Kurva tingkat satu elips dengan semisumbu $1/\sqrt8$ dan $1/2$ pada dua arah eigen.

E4. Diagonal spektral menunjukkan adanya ruang positif berdimensi $p$ dan ruang nonpositif berdimensi $n-p$. Jika ada ruang positif berdimensi lebih dari $p$, ia berpotongan nontrivial dengan ruang nonpositif, kontradiksi. Maka $p$ adalah dimensi maksimum ruang positif; demikian juga $q$ melalui bentuk negatif. Di bawah kongruensi $B=S^TAS$, pemetaan invertibel $y\mapsto Sy$ mempertahankan ukuran ruang serta tanda bentuk. Jadi $p,q$ tetap. Karena $r=n-p-q$, multiplicity nol juga tetap.

E5. $B=\operatorname{diag}(8,-27,0)$. Kedua matriks memiliki inersia $(1,1,1)$ dan determinan nol. Nilai eigen tak nol berubah dari $2,-3$ menjadi $8,-27$; kongruensi tidak mempertahankan nilai eigen eksak.

E6. $H_{ij}=\int_0^1t^{i+j-2}\,dt$. Maka $x^THx=\int_0^1p_x(t)^2dt$, dengan $p_x=\sum_i x_it^{i-1}$. Untuk $x\ne0$, polinomial tidak identik nol. Ia memiliki titik interior interval dengan nilai tak nol; kontinuitas memberi subinterval tempat kuadrat dibatasi positif. Integral positif, sehingga $H$ PD.

E7. Pivot pertama empat, pengali $l_{21}=1/2,l_{31}=0$. Komplemen Schur $\begin{bmatrix}4&2\\2&4\end{bmatrix}$, pivot kedua empat, pengali $l_{32}=1/2$, pivot ketiga tiga. Jadi

```math
L=\begin{bmatrix}1&0&0\\1/2&1&0\\0&1/2&1\end{bmatrix},\qquad D=\operatorname{diag}(4,4,3).
```

Perkalian menghasilkan $A$, dengan entri diagonal terakhir $4(1/2)^2+3=4$.

E8. Jika $A$ PD, setiap submatriks utama awal PD, sehingga determinannya positif. Sebaliknya, jika semua $\Delta_k\gt 0$, faktorisasi LDL tanpa pivot nol tersedia. Karena $d_k=\Delta_k/\Delta_{k-1}\gt 0$, bentuk $x^TAx=(L^Tx)^TD(L^Tx)\gt 0$ untuk $x\ne0$. Jadi PD.

E9. Untuk PD, cukup dan perlu bahwa seluruh minor utama awal positif. Untuk PSD, syarat yang tepat ialah semua minor utama tidak negatif, termasuk himpunan indeks bukan awal. Contoh $\operatorname{diag}(0,-1)$ mempunyai minor utama awal nol seluruhnya tetapi bukan PSD karena minor utama kedua (indeks $\{2\}$) negatif.

E10. $A$ negatif definit tepat ketika $-A$ PD. Minor utama awal $-A$ adalah $(-1)^k\Delta_k$, sehingga kriterianya tanda berselang. Matriks yang diberikan punya $\Delta_1=-2$, $\Delta_2=5$, dan $\Delta_3=-8$. Karena $(-1)^1(-2)=2\gt 0$, $(-1)^2(5)=5\gt 0$, $(-1)^3(-8)=8\gt 0$, maka negatif definit.

## Cek penguasaan

Anda harus dapat membaca koefisien suku silang sebagai dua kali entri simetris, membedakan perubahan basis operator dari kongruensi bentuk, dan membuktikan inersia tanpa menganggap nilai eigen eksak dipertahankan.

Jika masih keliru dalam memakai minor utama untuk semidefinit, ulangi soal 46, 52, 54 dan E9. Jika belum nyaman membaca arah hiperbola setelah perubahan koordinat, ulangi soal 29–30 dengan memeriksa titik potong sumbu.
