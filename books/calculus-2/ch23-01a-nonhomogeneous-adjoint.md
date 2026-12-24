# Bab 23.1 A — Sistem nonhomogen, transisi keadaan dan sistem adjoint

**Unit:** CII23.01–05. **Prasyarat:** sistem linear homogen dengan koefisien konstan, eksponensial matriks dan Jordan, integral vektor, norma operator, limit seragam, determinan, serta transpos matriks.

Sistem homogen $x'=Ax$ menggambarkan evolusi yang ditentukan oleh keadaan awal dan dinamika internal. Namun banyak masalah memiliki masukan yang berubah terhadap waktu dan koefisien yang juga berubah.

Bab ini membangun solusi sistem linear

```math
x'(t)=A(t)x(t)+f(t)
```

tanpa mensyaratkan bahwa matriks pada waktu berbeda saling komutatif. Kita akan membuktikan keberadaan solusi terlebih dahulu, baru menentukan metode perhitungan dan identitas yang menghubungkannya dengan sistem adjoint.

## Sistem linear nonhomogen dan keberadaan global (CII23.01)

### Bentuk sistem dan peran kondisi awal

Misalkan $I\subseteq\mathbb R$ suatu interval, $t_0\in I$, $A:I\to\mathbb R^{n\times n}$ kontinu, dan $f:I\to\mathbb R^n$ kontinu. Untuk $x_0\in\mathbb R^n$, pertimbangkan masalah nilai awal

```math
x'=A(t)x+f(t),\qquad x(t_0)=x_0.
```

Istilah *homogen* berasal dari gagasan unsur yang serupa jenisnya. Dalam konteks sistem linear diferensial, homogen berarti $f=0$; nonhomogen berarti ada suku sumber yang tidak dikalikan keadaan $x$.

Model ini masih linear terhadap $x$, bukan berarti $A(t)$ harus fungsi linear dari $t$. Meskipun $f(t)$ sembarang fungsi kontinu, operator $Lx=x'-A(t)x$ tetap linear pada ruang fungsi yang terdiferensiasi.

**Teorema.** Dengan hipotesis kontinuitas di atas, masalah nilai awal mempunyai tepat satu solusi kelas $C^1$ pada seluruh interval $I$ (dengan turunan satu sisi jika ujung interval termasuk domain).

Kata "seluruh" penting. Sistem nonlinear dapat mengalami ledakan hingga dalam waktu terbatas, misalnya $x'=x^2,x(0)=1$. Sistem linear dengan koefisien kontinu pada interval $I$ tidak memiliki ledakan pada bagian interior $I$; bila $A$ atau $f$ tidak meluas kontinu ke batas interval, teorema tidak mengklaim kelanjutan melewati batas itu.

### Mengubah ODE menjadi persamaan integral

Menurut teorema dasar kalkulus, solusi memenuhi

```math
x(t)=x_0+\int_{t_0}^{t}[A(s)x(s)+f(s)]\,ds.
```

Sebaliknya, solusi kontinu dari persamaan integral mempunyai ruas kanan yang terdiferensiasi karena integran kontinu, sehingga memenuhi ODE dan kondisi awal. Integral dengan $t\lt t_0$ diartikan bertanda.

Ini sebuah masalah titik tetap bagi fungsi $x$, bukan bagi satu vektor. Iterasi Picard, dinamai dari Émile Picard, membangun urutan fungsi melalui substitusi berulang.

### Bukti Picard dengan batas faktorial

Ambil interval kompak $J=[a,b]\subseteq I$ yang memuat $t_0$. Definisikan

```math
x^{(0)}(t)=x_0,\qquad
x^{(k+1)}(t)=x_0+\int_{t_0}^{t}[A(s)x^{(k)}(s)+f(s)]\,ds.
```

Superskrip dalam tanda kurung adalah **nomor iterasi**, bukan turunan.

Pilih norma vektor Euclidean dan norma operator terkait. Karena fungsi kontinu pada $J$, ada $M=\sup_J\|A(s)\|\lt \infty$, dan $B=\sup_J\|A(s)x_0+f(s)\|\lt \infty$.

Beda iterasi pertama dibatasi $B|t-t_0|$. Untuk $k\geq1$, beda berikutnya memenuhi

```math
x^{(k+1)}(t)-x^{(k)}(t)
=\int_{t_0}^{t} A(s)[x^{(k)}(s)-x^{(k-1)}(s)]\,ds.
```

Induksi memberi, untuk $k\geq1$,

```math
\|x^{(k)}(t)-x^{(k-1)}(t)\|
\leq B M^{k-1}\frac{|t-t_0|^k}{k!}.
```

Buktinya: jika estimasi tingkat $k$ berlaku, norma integral tingkat $k+1$ dibatasi oleh integral $BM^k|s-t_0|^k/k!$ di antara $t_0,t$ dalam arah tak bertanda. Hasilnya $BM^k|t-t_0|^{k+1}/(k+1)!$.

Jika $L=\max(|a-t_0|,|b-t_0|)$, jumlah semua batas $\sum_{k\geq1}BM^{k-1}L^k/k!$ konvergen (bahkan jika $ML\gt 1$) karena faktor faktorial. Kasus $M=0$ langsung berarti semua beda sesudah beda pertama nol. Uji-M menunjukkan urutan Picard konvergen seragam ke fungsi kontinu $x$ pada $J$. Norma integran selisih $A(x^{(k)}-x)$ dibatasi oleh $M\|x^{(k)}-x\|_\infty$, sehingga integral konvergen seragam ke integral limit. Maka $x$ memenuhi persamaan integral; teorema dasar kalkulus memberi solusi kelas $C^1$.

Keunggulan batas faktorial: kita tidak perlu memotong interval menjadi bagian kecil hanya agar iterasi menjadi kontraksi langsung dalam norma supremum.

### Keunikan melalui estimasi yang sama

Jika $x,y$ adalah dua solusi dengan kondisi awal sama, $w=x-y$ memenuhi

```math
w(t)=\int_{t_0}^{t}A(s)w(s)\,ds.
```

Tetapkan $K=\sup_{J}\|w\|$. Iterasi ketaksamaan integral sebanyak $k$ kali menghasilkan

```math
\|w(t)\|\leq K\frac{(M|t-t_0|)^k}{k!}.
```

Karena ruas kanan menuju nol saat $k\to\infty$, $w=0$. Jadi solusi tunggal pada $J$.

Untuk setiap titik $t\in I$, ruas tertutup antara $t$ dan $t_0$ adalah kompak dan berada di $I$. Konstruksi tadi berlaku. Bila dua interval kompak beririsan pada ruas yang memuat $t_0$, keunikan membuat solusi bertepatan di sana. Maka semua solusi lokal tersebut menyatu menjadi satu solusi di seluruh $I$.

### Ketergantungan pada kondisi awal dan sumber

Dengan argumen integral yang serupa, untuk dua solusi dengan matriks sama, beda nilai awal $\delta_0$ dan beda sumber $\delta_f(t)$, pada $t\geq t_0$ kita peroleh estimasi

```math
\|x(t)-y(t)\|\leq
e^{M(t-t_0)}\|\delta_0\|
+\int_{t_0}^t e^{M(t-s)}\|\delta_f(s)\|\,ds
```

dengan $M$ batas $\|A\|$ pada interval yang sedang ditinjau. Salah satu bukti adalah mengulang ketaksamaan integral, memisahkan beda awal dan sumber, lalu menjumlahkan kernel berantai yang menghasilkan deret eksponensial; sisa iterasi tertahan faktorial seperti pada bukti keunikan. Untuk waktu mundur gunakan integral tak bertanda di ruas yang dilalui dan $e^{M|t-s|}$.

Estimasi tersebut memastikan perubahan kecil data memberi perubahan kecil solusi pada interval kompak, walaupun peningkatan faktor eksponensial bisa besar. Ia bukan jaminan bahwa setiap sistem stabil ketika $t\to\infty$.

### Solusi homogen dan ruang affine

Untuk persamaan homogen $x'=A(t)x$, pemetaan nilai awal $x_0\mapsto x(t)$ linear oleh keunikan (jumlah dan kelipatan solusi memenuhi masalah awal yang sesuai).

Ambil solusi dari kondisi awal vektor basis standar $e_1,\ldots,e_n$ sebagai kolom matriks $X(t)$:

```math
X(t_0)=I,\qquad X'=A(t)X.
```

Untuk setiap $t$, matriks $X(t)$ invertibel. Jika $X(t)c=0$, solusi homogen $X(s)c$ pada waktu $t$ bernilai nol; keunikan masalah awal di waktu $t$ memaksa solusi itu nol di seluruh interval. Evaluasi di $t_0$ memberi $c=0$. Jadi kernel trivial dan matriks persegi invertibel.

Inilah matriks fundamental yang dinormalisasi di $t_0$. Matriks solusi homogen lain dengan kolom bebas linear adalah $X(t)C$ untuk matriks konstan invertibel $C$.

Untuk sistem nonhomogen, jika $Y$ adalah satu solusi partikular, maka

```math
x(t)=Y(t)+X(t)c,\qquad c\in\mathbb R^n,
```

menyatakan seluruh solusi. Buktinya $x-Y$ memenuhi homogen, dan setiap penjumlahan partikular dengan homogen memenuhi persamaan asal.

Himpunan solusi nonhomogen adalah ruang affine, yaitu translasi ruang vektor solusi homogen. Jumlah dua solusi partikular biasanya bukan solusi untuk sumber semula; ia menyelesaikan persamaan dengan sumber $2f$.

## Koefisien tak tentu dan resonansi (CII23.02)

### Kapan cara menebak bentuk solusi sah?

Metode koefisien tak tentu (*undetermined coefficients*) cocok untuk matriks konstan $A$ dan sumber yang dibentuk dari polinomial, eksponensial, sinus/kosinus, serta jumlah atau produk terbatas dari keluarga tersebut. Kita memilih bentuk yang ditutup oleh operasi turunan, lalu menentukan koefisien melalui sistem aljabar linear.

Untuk $A(t)$ variabel umum, perkalian dengan $A(t)$ dapat menghasilkan jenis fungsi baru. Tebakan polinomial atau eksponensial belum tentu mencakup solusi partikular; metode variasi parameter nanti lebih umum.

### Sumber eksponensial nonresonan

Misalkan $x'=Ax+e^{\lambda t}b$ untuk $A$ konstan, $\lambda$ real, $b$ vektor konstan. Coba $Y=e^{\lambda t}v$ sehingga

```math
(\lambda I-A)v=b.
```

Jika $\lambda$ bukan nilai eigen $A$, matriks itu invertibel, maka ada tepat satu $v$ dengan bentuk tebakan tersebut.

**Contoh.** Ambil

```math
A=\begin{pmatrix}1&1\\0&-2\end{pmatrix},\qquad f(t)=e^{2t}\begin{pmatrix}3\\4\end{pmatrix}.
```

Maka $(2I-A)=\begin{pmatrix}1&-1\\0&4\end{pmatrix}$, sehingga $v_2=1,v_1=4$. Solusi partikular $e^{2t}(4,1)^T$.

Untuk solusinya secara lengkap, nilai eigen $1,-2$ memiliki vektor eigen $(1,0)^T$ dan $(1,-3)^T$. Maka

```math
x=e^{2t}\begin{pmatrix}4\\1\end{pmatrix}
+c_1e^t\begin{pmatrix}1\\0\end{pmatrix}
+c_2e^{-2t}\begin{pmatrix}1\\-3\end{pmatrix}.
```

### Sumber polinomial tanpa resonansi nol

Misalkan $f(t)=\sum_{j=0}^m b_jt^j$ dan $A$ invertibel. Cari $Y(t)=\sum_{j=0}^m v_jt^j$, lalu cocokkan koefisien:

```math
(j+1)v_{j+1}=Av_j+b_j,\quad j=0,\ldots,m,\qquad v_{m+1}=0.
```

Mulai dari orde tertinggi $Av_m=-b_m$, lalu hitung turun hingga $v_0$. Ini menentukan solusi partikular polinomial unik dari derajat paling besar $m$ bila $A$ invertibel.

Jika $A$ singular, nol adalah nilai eigen dan tebakan derajat yang sama mungkin gagal. Misalnya $x'=0\cdot x+1$ tidak mempunyai solusi partikular konstan, tetapi $Y=t$ bekerja.

### Sumber polinomial kali eksponensial dan resonansi

Untuk $f(t)=e^{\lambda t}p(t)$, coba $Y=e^{\lambda t}q(t)$ dengan $p,q$ polinomial vektor. Substitusi menghasilkan

```math
q'=(A-\lambda I)q+p(t).
```

Jika $A-\lambda I$ invertibel, metode polinomial di atas berlaku.

Resonansi pada koefisien konstan terjadi bila $\lambda$ adalah nilai eigen $A$. Kata *resonansi* dalam konteks ini menandakan sumber berbagi laju eksponensial/frekuensi dengan mode homogen sehingga tebakan standar dapat gagal. Tidak berarti setiap sumber yang mempunyai frekuensi tersebut pasti menumbuhkan semua komponen; arah vektor sumber juga menentukan.

Pada blok Jordan $J=\lambda I+N$ dengan $N^r=0$, substitusi mengubah masalah menjadi $q'=Nq+p(t)$. Karena $e^{Nt}=\sum_{k=0}^{r-1}N^kt^k/k!$, solusi dengan $q(0)=0$ adalah

```math
q(t)=\int_0^t e^{N(t-s)}p(s)\,ds.
```

Formula ini dapat diperiksa langsung dengan diferensiasi. Jika $p$ derajat paling besar $m$, setiap suku integrasi menghasilkan polinomial derajat paling besar $m+r$. Dengan demikian memperbesar derajat tebakan sampai $m+r$ cukup pada blok resonan, meskipun mungkin terjadi pembatalan dan derajat aktual lebih kecil.

Pada blok Jordan dengan nilai eigen berbeda dari $\lambda$, gunakan sistem koefisien nonresonan. Jadi klaim "kalikan $t$ sekali" tidak berlaku untuk semua blok atau semua suku; struktur Jordan menentukan pangkat yang mungkin diperlukan.

**Contoh resonansi eksponensial sederhana.** Ambil

```math
A=\begin{pmatrix}2&0\\0&-1\end{pmatrix},\qquad f=e^{2t}\begin{pmatrix}3\\5\end{pmatrix}.
```

Komponen pertama resonan, kedua tidak. Partikular $Y=(3te^{2t},(5/3)e^{2t})^T$. Verifikasi langsung: turunan komponen pertama $(3+6t)e^{2t}$, sama dengan $2(3te^{2t})+3e^{2t}$.

**Contoh blok nilpoten.** Ambil $A=\begin{pmatrix}0&1\\0&0\end{pmatrix}$ dan $f=(0,1)^T$. Persamaan kedua $x_2'=1$, sehingga $Y_2=t$. Persamaan pertama $x_1'=t$, sehingga $Y_1=t^2/2$. Partikular membutuhkan pangkat dua walaupun sumber konstan dan cukup satu blok resonan berukuran dua.

### Sumber sinus dan kosinus

Untuk sumber $f(t)=b\cos\omega t+d\sin\omega t$ dengan vektor real, gunakan

```math
f(t)=\operatorname{Re}\big(e^{i\omega t}(b-id)\big).
```

Jika $i\omega I-A$ invertibel dalam matriks kompleks, tetapkan $v=(i\omega I-A)^{-1}(b-id)$ dan ambil $Y(t)=\operatorname{Re}(e^{i\omega t}v)$. Karena $A$ real, mengambil bagian real dari persamaan kompleks menghasilkan persamaan real dengan sumber yang diinginkan.

Secara langsung kita juga bisa menulis $Y=p\cos\omega t+q\sin\omega t$ dan mencocokkan koefisien:

```math
\omega q=Ap+b,\qquad -\omega p=Aq+d.
```

**Contoh.** Untuk matriks rotasi $A=\begin{pmatrix}0&-1\\1&0\end{pmatrix}$ dan sumber $(0,8\cos3t)^T$, coba $Y=(a\cos3t,b\sin3t)^T$. Persamaan pertama memberi $-3a=-b$ sehingga $b=3a$. Persamaan kedua memberi $3b=a+8$ sehingga $a=1,b=3$. Maka partikular $(\cos3t,3\sin3t)^T$.

Pada frekuensi $\omega=1$, matriks rotasi mempunyai nilai eigen $\pm i$ sehingga muncul resonansi. Untuk sumber $(\cos t,\sin t)^T=e^{At}(1,0)^T$, partikular $te^{At}(1,0)^T$. Diferensiasi membuktikannya langsung. Tetapi untuk sumber sinus umum, perlu dekomposisi arah resonan dan nonresonan; tidak setiap suku sinus diperlakukan sama.

### Superposisi sumber

Jika $Y_1$ memenuhi $LY_1=f_1$ dan $Y_2$ memenuhi $LY_2=f_2$, maka $Y_1+Y_2$ memenuhi $L(Y_1+Y_2)=f_1+f_2$. Pecah sumber rumit menjadi keluarga sederhana, cari partikular masing-masing, kemudian tambah satu (bukan dua salinan independen) solusi homogen umum.

Jangan lupa kondisi awal: solusi partikular yang ditemukan dengan mencocokkan koefisien biasanya belum memenuhi kondisi awal. Koreksi dengan solusi homogen sesuai nilai $x_0-Y(t_0)$.

## Variasi parameter, matriks transisi dan Duhamel (CII23.03)

### Dari konstanta ke fungsi

Metode variasi parameter mengganti koefisien konstan dari solusi homogen menjadi fungsi waktu. Misalkan $X(t)$ matriks fundamental invertibel dari $x'=A(t)x$. Cari $Y(t)=X(t)c(t)$.

Dengan aturan hasil kali,

```math
Y'=X'c+Xc'=AXc+Xc'.
```

Untuk $Y'=AY+f$, perlu dan cukup $Xc'=f$. Jadi

```math
c'(t)=X(t)^{-1}f(t),\qquad
c(t)=X(t_0)^{-1}x_0+\int_{t_0}^tX(s)^{-1}f(s)\,ds.
```

Ini formula eksplisit masalah awal:

```math
x(t)=X(t)X(t_0)^{-1}x_0+
X(t)\int_{t_0}^tX(s)^{-1}f(s)\,ds.
```

Matriks $X$ dan sumber $f$ dievaluasi pada variabel integrasi yang benar. Secara khusus, $X(t)$ di luar integral bukan pengganti $X(s)$ di dalam.

Jika $X$ dinormalisasi di $t_0$, $X(t_0)=I$ dan konstanta pertama langsung $x_0$.

### Matriks transisi dua waktu

Definisikan

```math
\Phi(t,s)=X(t)X(s)^{-1}.
```

Terlepas dari pilihan basis solusi homogen: mengganti $X$ dengan $XC$ untuk $C$ konstan invertibel menyebabkan faktor $C$ dan $C^{-1}$ saling habis.

Matriks transisi memberi evolusi homogen dari keadaan pada waktu $s$ menuju waktu $t$. Sifat:

```math
\Phi(s,s)=I,\qquad \Phi(t,r)\Phi(r,s)=\Phi(t,s),\qquad
\Phi(t,s)^{-1}=\Phi(s,t).
```

Turunan terhadap waktu pertama:

```math
\partial_t\Phi(t,s)=A(t)\Phi(t,s).
```

Turunan terhadap waktu kedua menggunakan rumus diferensiasi invers, yang juga akan dibuktikan di .05:

```math
\partial_s\Phi(t,s)=-\Phi(t,s)A(s).
```

Urutan perkalian pada turunan terhadap $s$ tidak boleh dibalik. Matriks umum tidak komutatif.

Rumus solusi menjadi

```math
x(t)=\Phi(t,t_0)x_0+\int_{t_0}^t\Phi(t,s)f(s)\,ds.
```

Term kedua disebut integral Duhamel, dinamai dari Jean-Marie Duhamel. Secara konseptual, setiap kontribusi sumber pada waktu $s$ dipropagasikan dari $s$ ke $t$ menggunakan dinamika homogen, lalu semua kontribusi dijumlahkan integral.

Bukti verifikasi langsung memakai aturan Leibniz untuk turunan integral berbatas bergerak:

```math
\frac d{dt}\int_{t_0}^t\Phi(t,s)f(s)\,ds
=f(t)+A(t)\int_{t_0}^t\Phi(t,s)f(s)\,ds,
```

karena $\Phi(t,t)=I$. Pada waktu awal integral nol. Dengan keunikan, formula tepat solusi masalah awal.

### Kasus matriks konstan

Jika $A(t)=A$, $X(t)=e^{At}$ adalah matriks fundamental, dan

```math
\Phi(t,s)=e^{A(t-s)},\qquad
x(t)=e^{A(t-t_0)}x_0+\int_{t_0}^t e^{A(t-s)}f(s)\,ds.
```

Identitas eksponensial ini sah karena $At$ dan $-As$ komutatif (keduanya kelipatan matriks sama).

Jika $f=b$ konstan dan $A$ invertibel, integral dapat dihitung menjadi

```math
x(t)=e^{A(t-t_0)}x_0+A^{-1}(e^{A(t-t_0)}-I)b.
```

Cara lain adalah menemukan titik setimbang $Y=-A^{-1}b$. Formula ini tidak dapat dipakai dengan $A^{-1}$ ketika $A$ singular; integral asal tetap sah, atau gunakan deret eksponensial untuk menghitung $\sum A^k(t-t_0)^{k+1}b/(k+1)!$.

### Kasus matriks variabel: jangan langsung memakai eksponensial integral

Bila $A(t)$ saling komutatif untuk setiap pasangan waktu, formula

```math
\Phi(t,s)=\exp\left(\int_s^t A(r)\,dr\right)
```

sah. Karena $B(t)=\int_s^tA(r)\,dr$ dan $B'=A(t)$ saling komutatif, turunan setiap $B^k$ menjadi $kB^{k-1}B'$, sehingga diferensiasi deret eksponensial memberi $A(t)e^{B(t)}$.

Untuk matriks yang tidak komutatif, diferensiasi eksponensial integral tidak mempunyai bentuk sederhana tersebut. Contoh kontinu:

```math
A(t)=\begin{pmatrix}0&1\\t&0\end{pmatrix},\qquad t\geq0.
```

$A(t)A(s)=\operatorname{diag}(s,t)$ dan $A(s)A(t)=\operatorname{diag}(t,s)$, berbeda jika $t\ne s$.

Bentuk $B(t)=\int_0^tA(s)\,ds=\begin{pmatrix}0&t\\t^2/2&0\end{pmatrix}$. Dalam deret $e^{B(t)}$, entri diagonal sama karena $B(t)^2=(t^3/2)I$. Tetapi solusi fundamental sebenarnya memiliki entri diagonal yang berbeda pada orde tiga.

Buktinya iterasi Picard homogen dimulai dari $I$. Suku integral berantai orde dua:

```math
\int_0^t A(s)\int_0^s A(r)\,dr\,ds
=\begin{pmatrix}t^3/6&0\\0&t^3/3\end{pmatrix}.
```

Suku orde satu berentri diagonal nol. Suku berantai ganjil semuanya luar diagonal dan suku berantai genap berikutnya berorde paling sedikit enam pada diagonal (setiap pasangan faktor menyumbang dua integral dan satu pangkat waktu). Maka selisih diagonal berorde $-t^3/6+O(t^6)$, bukan nol untuk $t\gt 0$ kecil. Ini membuktikan formula eksponensial integral umum salah.

Untuk $A(t)$ kontinu umum, deret Peano–Baker dari Picard adalah

```math
\Phi(t,s)=I+\int_s^t A(t_1)\,dt_1+
\int_s^t A(t_1)\int_s^{t_1}A(t_2)\,dt_2dt_1+\cdots
```

untuk $t\geq s$ (dan analog integral bertanda untuk waktu mundur). Urutan matriks mengikuti urutan waktu: faktor waktu lebih akhir di kiri. Norma suku orde $k$ dibatasi $M^k|t-s|^k/k!$ pada interval kompak, sehingga konvergensi seragam dan solusi fundamental terjamin melalui bukti Picard.

### Contoh koefisien variabel dan sumber

Misalkan

```math
A(t)=\begin{pmatrix}t&0\\0&-t\end{pmatrix},\quad
f(t)=\begin{pmatrix}te^{t^2/2}\\1\end{pmatrix},\quad
x(0)=\begin{pmatrix}1\\2\end{pmatrix}.
```

Karena diagonal, $X(t)=\operatorname{diag}(e^{t^2/2},e^{-t^2/2})$. Variasi parameter memberi

```math
x_1(t)=e^{t^2/2}\left(1+\frac{t^2}{2}\right),\qquad
x_2(t)=e^{-t^2/2}\left(2+\int_0^t e^{s^2/2}\,ds\right).
```

Tidak semua integral harus memiliki antiturunan elementer. Rumus integral tentu yang sah dan dapat diperiksa dari ODE merupakan jawaban eksak.

### Contoh basis tidak ternormalisasi

Untuk $A=\begin{pmatrix}0&1\\1&0\end{pmatrix}$, dua vektor eigen $(1,1)^T,(1,-1)^T$ memberi

```math
X(t)=\begin{pmatrix}e^t&e^{-t}\\e^t&-e^{-t}\end{pmatrix}.
```

$X(0)\ne I$. Untuk sumber $f(t)=(e^t,0)^T$, sistem $Xc'=f$ memberi $c_1'=1/2,c_2'=e^{2t}/2$. Maka partikular dengan integral dari nol adalah

```math
Y(t)=X(t)\begin{pmatrix}t/2\\(e^{2t}-1)/4\end{pmatrix}.
```

Jika $x(0)=(2,0)^T$, koefisien homogen harus $c=(1,1)^T$ karena $X(0)c=x(0)$, bukan langsung $(2,0)^T$. Normalisasi basis selalu perlu diperhatikan.

## Wronskian dan identitas Liouville (CII23.04)

### Determinan matriks yang berubah terhadap waktu

Untuk matriks solusi $Y(t)$ dari homogen, $Y'=A(t)Y$, definisikan Wronskian

```math
W(t)=\det Y(t).
```

Istilah ini dinamai dari Józef Hoene-Wroński. Dalam sistem pertama orde, kolom matriks adalah solusi vektor. Wronskian mengukur apakah kolom-kolom tersebut bebas linear pada waktu tertentu, serta faktor volume berarah dari peta linear yang dibentuknya.

Jangan terus memandang Wronskian dengan asumsi bahwa matriks sudah invertibel. Kita ingin identitas yang tetap benar bahkan untuk matriks solusi yang singular.

### Turunan determinan via multilinearitas

Tuliskan baris-baris $Y$ sebagai $R_1(t),\ldots,R_n(t)$. Karena determinan multilinear dalam baris, aturan hasil kali dari ekspansi determinan memberi

```math
\frac d{dt}\det(R_1,\ldots,R_n)
=\sum_{j=1}^n\det(R_1,\ldots,R_j',\ldots,R_n).
```

Buktinya bisa dilihat dengan memperluas setiap baris $R_j(t+h)=R_j(t)+hR_j'(t)+o(h)$; suku orde pertama adalah tepat satu baris yang berubah, sedangkan perubahan pada dua atau lebih baris memberi orde lebih tinggi. Atau gunakan definisi determinan sebagai jumlah hasil kali entri dan aturan turunan hasil kali berhingga.

Dari $Y'=AY$, baris turunan adalah

```math
R_j'=\sum_{k=1}^n a_{jk}(t)R_k.
```

Masukkan ke determinan. Setiap suku $k\ne j$ memiliki dua baris sama, sehingga nol oleh sifat alternasi. Suku $k=j$ adalah $a_{jj}\det Y$. Maka

```math
W'(t)=\sum_{j=1}^n a_{jj}(t)W(t)
=\operatorname{tr}A(t)\,W(t).
```

Ini berlaku bahkan saat $\det Y(t)=0$. Tidak ada pembagian dengan Wronskian, tidak menggunakan $Y^{-1}$ dalam bukti.

### Formula Liouville

Selesaikan ODE skalar $W'=\tau(t)W$, $\tau(t)=\operatorname{tr}A(t)$, dengan faktor integrasi: turunkan $e^{-\int_{t_0}^t\tau(s)ds}W(t)$, hasil nol. Maka

```math
W(t)=W(t_0)\exp\left(\int_{t_0}^t\operatorname{tr}A(s)\,ds\right).
```

Ini dikenal sebagai formula Abel–Liouville (dalam konteks ini identitas Liouville), bukan teorema Liouville tentang fungsi holomorf berbatas yang telah muncul dalam kompleks.

Konsekuensi:

- Jika Wronskian nol pada satu waktu, ia nol pada seluruh interval. Jika nonnol pada satu waktu, ia nonnol di seluruh interval.
- Untuk matriks transisi real $\Phi(t,s)$ yang bernilai identitas saat $t=s$, determinannya positif:

```math
\det\Phi(t,s)=\exp\left(\int_s^t\operatorname{tr}A(r)\,dr\right).
```

- Jika trace identik nol, determinant transisi selalu satu. Itu melestarikan volume linear berarah, tetapi bukan jaminan bahwa semua vektor keadaan tetap terbatas.
- Jika trace tidak nol, integral trace menentukan faktor perubahan volume, bukan langsung laju pertumbuhan setiap arah atau setiap lintasan.

Pada matriks konstan, formula memberi $\det e^{At}=e^{t\operatorname{tr}A}$, sejalan dengan pembuktian Jordan yang dapat dilakukan pada unit sebelumnya.

### Hubungan bebas linear dan Wronskian

Untuk $n$ solusi vektor dari sistem homogen yang sama, jika kolom-kolomnya bebas linear pada suatu waktu maka Wronskian nonnol di waktu itu dan seluruh interval. Jika Wronskian nol di satu waktu, ada kombinasi linier dengan koefisien konstan yang tidak semuanya nol dan menghasilkan vektor nol di waktu tersebut. Keunikan menyatakan solusi kombinasi itu harus nol di seluruh interval, sehingga kolom-kolomnya bergantung linear sebagai fungsi.

Syarat semua fungsi merupakan solusi dari sistem linear sama adalah penting. Perhatikan fungsi vektor arbitrer $v_1(t)=(t,0)^T$, $v_2(t)=(0,t)^T$: Wronskian $t^2$ nol di nol tetapi nonnol pada waktu lain. Keduanya tidak bisa merupakan solusi homogen sistem dengan koefisien kontinu pada interval yang memuat nol; kondisi awal nol akan memaksa mereka identik nol.

### Contoh

Ambil

```math
A(t)=\begin{pmatrix}2t&\cos t\\1&-t\end{pmatrix}.
```

Trace $t$. Tanpa mencari setiap entri solusi fundamental, dari normalisasi $X(0)=I$ kita tahu

```math
\det X(t)=e^{t^2/2}.
```

Jadi matriks fundamental invertibel pada setiap $t$. Kita tidak perlu menyelesaikan ODE matriks eksplisit untuk mengetahui determinantnya.

Sebaliknya, untuk $A=\operatorname{diag}(2,-2)$, trace nol. $\Phi(t,0)=\operatorname{diag}(e^{2t},e^{-2t})$ memiliki determinant satu tetapi meregangkan satu arah dan menyusutkan arah lain. Volume tetap tidak berarti norma setiap solusi tetap.

### Rumus Jacobi sebagai versi dengan invers

Jika $Y(t)$ invertibel, aturan determinan juga memberi $\frac d{dt}\det Y=(\det Y)\operatorname{tr}(Y^{-1}Y')$. Dengan $Y'=AY$, siklisitas trace menghasilkan $\operatorname{tr}(Y^{-1}AY)=\operatorname{tr} A$.

Ini konsisten dengan Liouville, tetapi bukti melalui baris di atas lebih kuat karena tidak membutuhkan invertibilitas. Jangan memakai versi dengan invers untuk membuktikan keberadaan invers pada langkah yang sama; itu akan melingkar.

## Sistem adjoint dan pasangan yang terpelihara (CII23.05)

### Turunan invers matriks

Jika $Y(t)$ kelas $C^1$ dan invertibel di seluruh interval, inversnya kelas $C^1$ karena rumus adjugate/determinan memberikan komponen berupa hasil bagi fungsi $C^1$ dengan penyebut tak nol.

Turunkan identitas $Y(t)Y(t)^{-1}=I$:

```math
Y'Y^{-1}+Y(Y^{-1})'=0.
```

Kalikan dari kiri dengan $Y^{-1}$:

```math
(Y^{-1})'=-Y^{-1}Y'Y^{-1}.
```

Untuk $Y=X$ yang memenuhi $X'=AX$, ini menjadi $(X^{-1})'=-X^{-1}A$, dengan urutan faktor tetap. Dalam notasi transisi, perhitungan tersebut memberi $\partial_s\Phi(t,s)=-\Phi(t,s)A(s)$ sebagaimana digunakan di atas.

### Definisi adjoint

Untuk sistem real homogen $x'=A(t)x$, sistem adjoint homogen adalah

```math
z'=-A(t)^Tz.
```

Istilah *adjoint* berkaitan dengan peta dual yang sesuai produk dalam. Bukan sama dengan adjugate matriks yang dipakai saat menghitung invers.

Mengapa terdapat tanda negatif? Ambil solusi $x$ dari sistem asal dan $z$ dari sistem adjoint. Dengan produk dalam real,

```math
\frac d{dt}(z^Tx)
=(z')^Tx+z^Tx'
=-z^TAx+z^TAx=0.
```

Maka $z(t)^Tx(t)$ konstan. Ini adalah pasangan terpelihara (*conserved pairing*).

Jika sistem kompleks digunakan dengan produk dalam Hermitian, adjoint yang sesuai adalah $z'=-A(t)^*z$, dan pasangan $z^*x$ konstan. Jika tetap memakai pairing bilinear transpos, rumus transpose berlaku tetapi pairing bukan produk dalam Hermitian. Bab ini menggunakan real, kecuali catatan tersebut.

### Matriks fundamental adjoint

Jika $X(t)$ fundamental sistem asal dengan $X(t_0)=I$, tetapkan

```math
Z(t)=X(t)^{-T}=(X(t)^T)^{-1}.
```

Transpos $X'=AX$ memberi $(X^T)'=X^TA^T$. Rumus invers memberi

```math
Z'=-X^{-T}(X^TA^T)X^{-T}=-A^TZ,\qquad Z(t_0)=I.
```

Jadi $Z$ adalah matriks fundamental adjoint. Identitas

```math
Z(t)^TX(t)=I
```

menyatakan bahwa pairing dari basis solusi adjoint yang sesuai dan basis asal tetap seperti pada waktu awal. Matriks transisi adjoint dari $s$ ke $t$ adalah $\Phi(t,s)^{-T}=\Phi(s,t)^T$.

Sebagai pemeriksaan konsistensi Liouville, trace adjoint $-\operatorname{tr}A$, sehingga determinant fundamental adjoint adalah kebalikan determinant fundamental asal.

### Sistem nonhomogen: identitas sumber

Jika $x'=A(t)x+f(t)$ dan $z'=-A(t)^Tz$, aturan hasil kali sekarang memberi

```math
\frac d{dt}(z^Tx)=z^Tf.
```

Integrasikan antara $t_0$ dan $T$:

```math
z(T)^Tx(T)-z(t_0)^Tx(t_0)=\int_{t_0}^Tz(s)^Tf(s)\,ds.
```

Ini mengukur bagaimana sumber mengubah pasangan antara solusi asal dan adjoint. Jika sumber ortogonal terhadap $z(s)$ pada setiap waktu, pasangan itu terpelihara bahkan pada sistem nonhomogen.

Sebagai konsekuensi, jika kita ingin mengetahui suatu komponen linear dari keadaan terminal $d^Tx(T)$, pilih adjoint dengan kondisi terminal $z(T)=d$. Keunikan global memberi solusi mundur $z(s)=\Phi(T,s)^Td$. Maka

```math
d^Tx(T)=z(t_0)^Tx_0+\int_{t_0}^T z(s)^Tf(s)\,ds.
```

Formula ini menghitung satu proyeksi terminal tanpa perlu secara terpisah menuliskan semua komponen solusi asal dalam bentuk tertutup. Ia juga menunjukkan bagaimana kondisi awal dan sumber berkontribusi terhadap proyeksi tersebut.

### Contoh pasangan terpelihara

Untuk $A=\begin{pmatrix}1&2\\0&-1\end{pmatrix}$, solusi asal

```math
x(t)=\begin{pmatrix}e^t-e^{-t}\\e^{-t}\end{pmatrix}
```

dan solusi adjoint $z(t)=(e^{-t},e^{-t})^T$ masing-masing memenuhi sistemnya: $z'=-A^Tz=(-e^{-t},-e^{-t})^T$. Pairing adalah

```math
z^Tx=e^{-t}(e^t-e^{-t})+e^{-2t}=1.
```

Norma $x$ dapat membesar sedangkan norma $z$ menyusut. Yang konstan adalah pairing, bukan otomatis norma masing-masing.

### Contoh proyeksi terminal dengan sumber

Misalkan $A=\operatorname{diag}(1,-2)$, $x(0)=(3,1)^T$, $f(t)=(e^{-t},t)^T$. Ingin mencari komponen kedua pada $T=1$. Pilih $d=e_2$ dan adjoint terminal $z(1)=e_2$. Persamaan kedua adjoint $z_2'=2z_2$ memberi $z_2(t)=e^{2(t-1)}$, komponen pertama nol.

Maka

```math
x_2(1)=e^{-2}+\int_0^1e^{2(s-1)}s\,ds
=e^{-2}+\frac14(1+e^{-2})
=\frac14+\frac54e^{-2}.
```

Kita hanya menggunakan mode adjoint yang diperlukan, tidak mencari komponen pertama.

### Batas bahan berikut

Pembuktian pairing tidak memerlukan koefisien periodik. Pada bab berikut, identitas ini akan dipakai bersama kondisi periodik untuk mendapatkan kriteria keterpecahan melalui solusi adjoint. Teori Floquet, Massera, kestabilan periodik, dan sistem Hamiltonian belum disimpulkan pada bagian ini.

## Latihan bertingkat

### Keberadaan dan ruang solusi

1. Tuliskan persamaan integral ekuivalen untuk $x'=tx+1,\ x(2)=3$.
2. Jelaskan interval keberadaan yang dijamin untuk $x'=(1/t)x+\sin t,\ x(1)=0$.
3. Hitung iterasi Picard $x^{(1)},x^{(2)},x^{(3)}$ untuk $x'=x+2,x(0)=0$.
4. Hitung iterasi Picard pertama dan kedua untuk $x'=tx,\ x(0)=1$.
5. Untuk $M=2,B=3,L=1$, hitung batas norma beda iterasi kelima pada bukti Picard.
6. Jelaskan mengapa batas faktorial Picard cukup meskipun $ML=10$.
7. Buktikan bahwa beda dua solusi dengan data awal sama memenuhi persamaan integral homogen.
8. Jika $A(t)=O$, gunakan Picard untuk menemukan solusi eksak.
9. Jika $Y_1,Y_2$ sama-sama solusi sistem nonhomogen dengan sumber $f$, buktikan selisihnya solusi homogen.
10. Buktikan $2Y_1-Y_2$ tetap solusi nonhomogen dengan sumber $f$.
11. Untuk matriks fundamental $X$ dengan $X(2)=I$, jika $X(3)c=0$, jelaskan mengapa $c=0$.
12. Beri contoh sistem linear dengan koefisien kontinu pada $(0,\infty)$ yang solusinya tak dapat diperluas ke $t=0$.

### Koefisien tak tentu

13. Selesaikan $x'=2x+3e^{4t}$.
14. Selesaikan $x'=-x+2t+1$.
15. Selesaikan $x'=3x+6e^{3t}$.
16. Cari partikular untuk $x'=0\cdot x+3t^2$.
17. Untuk $A=\operatorname{diag}(2,-1)$, $f=e^{3t}(1,4)^T$, temukan solusi umum.
18. Untuk $A=\operatorname{diag}(1,-2)$, $f=(2t,3)^T$, cari partikular polinomial.
19. Untuk $A=\begin{pmatrix}0&1\\0&0\end{pmatrix}$, $f=(0,t)^T$, cari partikular bernilai nol di $t=0$.
20. Untuk $A=\begin{pmatrix}2&1\\0&2\end{pmatrix}$, $f=e^{2t}(0,1)^T$, cari partikular bernilai nol di $t=0$.
21. Untuk $A=\begin{pmatrix}0&-1\\1&0\end{pmatrix}$, $f=(0,6\cos 2t)^T$, cari partikular dengan koefisien sinus-kosinus. Gunakan persamaan koefisien, bukan menebak nilai akhirnya.
22. Selesaikan $x'=-x+\sin t$ dengan metode koefisien tak tentu.
23. Cari partikular sistem rotasi $A=\begin{pmatrix}0&-1\\1&0\end{pmatrix}$ dengan $f=(\sin t,-\cos t)^T$ (resonan).
24. Selesaikan $x'=2x+(t+1)e^t$.
25. Selesaikan $x'=x+(t+2)e^t$ dengan kondisi $x(0)=0$.
26. Cari solusi umum $x'=3x+2e^t+6$ menggunakan superposisi sumber.
27. Untuk $A=\begin{pmatrix}1&0\\0&2\end{pmatrix}$, sumber $e^t(0,1)^T$, apakah matriks $\lambda I-A$ singular? Apakah partikular eksponensial tanpa $t$ tetap mungkin?
28. Untuk $A$ invertibel dan sumber konstan $b$, buktikan partikular konstan unik.

### Variasi parameter dan transisi

29. Untuk skalar $A(t)=t$, tulis $\Phi(t,s)$.
30. Hitung solusi $x'=tx+te^{t^2/2},x(0)=2$.
31. Selesaikan $x'=2x+1,\ x(1)=3$ dengan Duhamel.
32. Selesaikan $x'=0\cdot x+e^t,\ x(0)=5$ tanpa menggunakan $A^{-1}$.
33. Untuk $A=\operatorname{diag}(1,2)$, $f=(e^t,e^{3t})^T$, $x(0)=0$, hitung solusi dengan Duhamel.
34. Jika $X(t)=\operatorname{diag}(2e^t,3e^{-t})$ matriks solusi homogen, temukan $\Phi(t,s)$.
35. Buktikan $\Phi(t,r)\Phi(r,s)=\Phi(t,s)$ dari definisi.
36. Buktikan $\partial_s\Phi(t,s)=-\Phi(t,s)A(s)$.
37. Untuk $A(t)=\operatorname{diag}(t,t^2)$, temukan matriks transisi eksplisit.
38. Periksa apakah $A(t)=\begin{pmatrix}1&t\\0&1\end{pmatrix}$ saling komutatif pada waktu berbeda; jika ya, hitung fundamental di nol.
39. Untuk $A(t)=\begin{pmatrix}0&1\\t&0\end{pmatrix}$, hitung komutator $A(t)A(s)-A(s)A(t)$.
40. Pada Peano–Baker, mengapa urutan faktor $A(t_1)A(t_2)$ tidak boleh dibalik sembarangan?
41. Selesaikan sistem $x_1'=x_2,\ x_2'=t$ dengan kondisi $x(0)=(1,2)^T$; bandingkan hasil Duhamel.
42. Buktikan mengganti $X$ dengan $XC$ ($C$ konstan invertibel) tidak mengubah formula solusi transisi.

### Wronskian

43. Hitung Wronskian dari $X(t)=\begin{pmatrix}e^t&te^t\\0&e^t\end{pmatrix}$ dan cocokkan dengan trace matriks generator.
44. Jika $\operatorname{tr}A(t)=3t^2$ dan $W(1)=2$, temukan $W(t)$.
45. Jika $\operatorname{tr}A(t)=\sin t$ dan $X(0)=I$, hitung determinant $X(\pi)$.
46. Jika $W(2)=0$, apakah $W(3)$ boleh nonnol pada sistem dengan koefisien kontinu di $[2,3]$?
47. Turunkan $W'=(a_{11}+a_{22})W$ untuk matriks solusi $2\times2$ melalui perhitungan baris.
48. Jelaskan dengan satu contoh mengapa trace nol belum menjamin solusi terbatas.
49. Jika $Y(t)$ merupakan matriks solusi dengan $Y(0)=C$ singular, apakah identitas Liouville masih berlaku? Jelaskan.

### Adjoint

50. Untuk $A=\begin{pmatrix}2&1\\0&3\end{pmatrix}$, tulis matriks adjoint real.
51. Jika $X(t)=\operatorname{diag}(e^{2t},e^{-t})$, hitung fundamental adjoint.
52. Buktikan rumus turunan invers matriks dari $YY^{-1}=I$.
53. Untuk $x'=2x+t$, ambil $z'= -2z$ dengan $z(0)=1$. Hitung turunan $zx$ dan integralkan dari nol ke satu.
54. Jika $X(t_0)=I$ dan $Z$ fundamental adjoint dinormalisasi sama, buktikan $Z(t)^TX(t)=I$.
55. Untuk sistem $x'=\operatorname{diag}(1,-1)x+(0,2)^T$ dengan $x(0)=(4,3)^T$, hitung proyeksi $x_2(2)$ dengan adjoint terminal.

## Penyelesaian latihan

1. $x(t)=3+\int_2^t[sx(s)+1]\,ds$.
2. Koefisien kontinu pada $(0,\infty)$ yang memuat satu, sehingga solusi unik pada seluruh interval itu. Teorema tidak menyatakan kelanjutan lewat nol.
3. $x^{(0)}=0$, $x^{(1)}=2t$, $x^{(2)}=2t+t^2$, $x^{(3)}=2t+t^2+t^3/3$. Limit $2(e^t-1)$.
4. $x^{(1)}=1+\int_0^t s\,ds=1+t^2/2$. $x^{(2)}=1+t^2/2+t^4/8$.
5. $BM^{4}L^5/5!=3\cdot16/120=2/5$.
6. Untuk batas beda ke-$k$, rasio batas berturut-turut $ML/(k+1)$ menuju nol, sehingga jumlahnya konvergen. Bahkan ketika $ML$ besar, faktorial akhirnya mengalahkan pangkat.
7. Kurangkan persamaan integral kedua solusi; nilai awal dan sumber sama sehingga $w(t)=\int_{t_0}^t A(s)w(s)\,ds$, bukan persamaan integral dengan sumber lama.
8. Iterasi pertama $x_0+\int_{t_0}^t f(s)\,ds$ sudah solusi dan seluruh iterasi berikut tetap sama karena $A=O$.
9. $L(Y_1-Y_2)=f-f=0$.
10. $L(2Y_1-Y_2)=2f-f=f$.
11. $X(t)c$ solusi homogen bernilai nol di tiga. Keunikan dari waktu tiga membuatnya identik nol. Pada dua, $X(2)c=c=0$.
12. $x'=-(1/t)x$ dengan $x(1)=1$ memiliki solusi $1/t$ pada $(0,\infty)$, tidak memiliki limit hingga di nol; koefisien tidak kontinu di nol.

### Koefisien tak tentu

13. Coba $ve^{4t}$: $(4-2)v=3$, $v=3/2$. Umum $x=Ce^{2t}+\tfrac32e^{4t}$.
14. Coba $at+b$: $a=-(at+b)+2t+1$, jadi $a=2,b=-1$. Umum $2t-1+Ce^{-t}$.
15. Resonansi; partikular $6te^{3t}$. Umum $(C+6t)e^{3t}$.
16. Integrasi langsung memberi $Y=t^3$; konstanta dapat dimasukkan homogen.
17. $(3I-A)v=(1,4)^T$ memberi $v=(1,1)^T$. Umum $(e^{3t}+c_1e^{2t},e^{3t}+c_2e^{-t})^T$.
18. Pada komponen satu, $Y_1=at+b$ memberi $a=a t+b+2t$, maka $a=-2,b=-2$. Komponen dua solusi konstan $Y_2=3/2$. Jadi $Y=(-2t-2,3/2)^T$.
19. $Y_2'=t$ memberi $Y_2=t^2/2$, lalu $Y_1'=Y_2$ memberi $Y_1=t^3/6$, keduanya nol di nol.
20. $Y=e^{2t}q$, maka $q_2'=1$, $q_1'=q_2$. Dari kondisi nol, $q=(t^2/2,t)^T$, jadi partikular $e^{2t}(t^2/2,t)^T$.
21. Coba $Y=(a\cos 2t,b\sin2t)^T$. Persamaan pertama $-2a=-b$, persamaan kedua $2b=a+6$. Jadi $a=2,b=4$; $Y=(2\cos2t,4\sin2t)^T$.
22. Coba $Y=a\cos t+b\sin t$. Koefisien kosinus $b=-a$ dan sinus $-a=-b+1$. Jadi $a=-1/2,b=1/2$. Umum $Ce^{-t}+(\sin t-\cos t)/2$.
23. $f(t)=e^{At}(0,-1)^T$. Maka $Y=te^{At}(0,-1)^T=(t\sin t,-t\cos t)^T$.
24. $Y=e^t(at+b)$. Persamaan menjadi $q'=q+t+1$, dengan $q=at+b$. Maka $a=-1$, $b=-2$, partikular $-(t+2)e^t$. Umum $Ce^{2t}-(t+2)e^t$.
25. $x=e^tq$ memberi $q'=t+2,q(0)=0$, jadi $x=e^t(t^2/2+2t)$.
26. Untuk $2e^t$ pilih $-e^t$ karena $(1-3)v=2$. Untuk sumber enam pilih $Y=-2$. Umum $Ce^{3t}-e^t-2$.
27. Untuk $\lambda=1$, matriks $\operatorname{diag}(0,-1)$ singular. Tetapi $b=(0,1)^T$ berada di range; pilih $v=(0,-1)^T$ dan $Y=(0,-e^t)^T$ bekerja. Resonansi kandidat tidak otomatis memaksa faktor $t$ bila sumber tidak mengeksitasi arah yang bermasalah.
28. Partikular konstan $Y=v$ memenuhi $Av+b=0$, sehingga $v=-A^{-1}b$. Karena $A$ invertibel, solusi aljabar unik.

### Variasi parameter dan transisi

29. $\Phi(t,s)=\exp(\int_s^t r\,dr)=e^{(t^2-s^2)/2}$.
30. $X(t)=e^{t^2/2}$; variasi parameter $x=e^{t^2/2}[2+\int_0^t s\,ds]=e^{t^2/2}(2+t^2/2)$.
31. $x(t)=3e^{2(t-1)}+\int_1^t e^{2(t-s)}\,ds=3e^{2(t-1)}+\tfrac12(e^{2(t-1)}-1)$.
32. $\Phi(t,s)=1$, sehingga $x=5+\int_0^t e^sds=4+e^t$.
33. $x_1=\int_0^t e^{t-s}e^sds=te^t$, $x_2=\int_0^t e^{2(t-s)}e^{3s}ds=e^{2t}(e^t-1)$.
34. $X(t)X(s)^{-1}=\operatorname{diag}(e^{t-s},e^{-(t-s)})$; faktor dua dan tiga hilang.
35. $X(t)X(r)^{-1}X(r)X(s)^{-1}=X(t)X(s)^{-1}$.
36. Dari $\Phi(t,s)=X(t)X(s)^{-1}$ dan $(X^{-1})'=-X^{-1}A$, diperoleh $\partial_s\Phi=-X(t)X(s)^{-1}A(s)=-\Phi A(s)$.
37. Matriks diagonal komutatif, $\Phi(t,s)=\operatorname{diag}(e^{(t^2-s^2)/2},e^{(t^3-s^3)/3})$.
38. $A(t)=I+tN$ dengan $N=\begin{pmatrix}0&1\\0&0\end{pmatrix}$, $N^2=0$. Semua komutatif. $\int_0^tA(r)dr=tI+(t^2/2)N$. Eksponensial memberi $X(t)=e^t(I+(t^2/2)N)$.
39. $A(t)A(s)=\operatorname{diag}(s,t)$, $A(s)A(t)=\operatorname{diag}(t,s)$, komutator $\operatorname{diag}(s-t,t-s)$.
40. Iterasi persamaan integral $X'=AX$ meletakkan matriks waktu luar di kiri. Jika faktor ditukar tanpa komutativitas, hasil peta berbeda; contoh nomor 39 menunjukkan faktor tidak identik saat waktu berbeda.
41. Integrasi langsung $x_2=2+t^2/2$, $x_1=1+2t+t^3/6$. Untuk Duhamel $A=N$ nilpoten orde dua, $\Phi(t,s)=I+(t-s)N$; pengaruh sumber $(0,s)^T$ berubah menjadi $((t-s)s,s)^T$, integralnya $(t^3/6,t^2/2)^T$. Bagian homogen $(1+2t,2)^T$, hasil sama.
42. $(X(t)C)(X(s)C)^{-1}=X(t)CC^{-1}X(s)^{-1}=\Phi(t,s)$. Karena Duhamel hanya bergantung pada $\Phi$, solusi sama.

### Wronskian

43. Determinan $e^{2t}$. Generator $A=\begin{pmatrix}1&1\\0&1\end{pmatrix}$ ber-trace dua; formula dengan $X(0)=I$ memberi $e^{2t}$.
44. $W(t)=2\exp(\int_1^t3s^2ds)=2e^{t^3-1}$.
45. Integral trace $\int_0^\pi\sin s\,ds=2$, determinant $e^2$.
46. Tidak. $W(3)=W(2)\exp(\int_2^3\operatorname{tr}A)=0$.
47. Tuliskan baris $R_1,R_2$. $W'=\det(R_1',R_2)+\det(R_1,R_2')$. Karena $R_1'=a_{11}R_1+a_{12}R_2$, suku pertama $a_{11}W$ (suku dua baris sama nol). Karena $R_2'=a_{21}R_1+a_{22}R_2$, suku kedua $a_{22}W$. Jumlah sesuai.
48. $A=\operatorname{diag}(1,-1)$ ber-trace nol, determinant transisi satu, tetapi solusi $(e^t,0)^T$ tak terbatas saat $t\to\infty$.
49. Ya. Pembuktian Liouville memakai multilinearitas determinan tanpa invers; jika $W(0)=0$, formula memberi $W(t)=0$ untuk semua $t$. Matriks solusi tidak menjadi fundamental.

### Adjoint

50. $-A^T=\begin{pmatrix}-2&0\\-1&-3\end{pmatrix}$.
51. $Z=X^{-T}=\operatorname{diag}(e^{-2t},e^t)$.
52. Turunkan $YY^{-1}=I$ menjadi $Y'Y^{-1}+Y(Y^{-1})'=0$, kalikan dari kiri $Y^{-1}$, hasil $-Y^{-1}Y'Y^{-1}$.
53. $z=e^{-2t}$, $(zx)'=z t=te^{-2t}$. Maka $e^{-2}x(1)-x(0)=\int_0^1te^{-2t}dt=(1-3e^{-2})/4$. Nilai $x(1)$ dapat dinyatakan dalam nilai awal apa pun.
54. Turunkan $Z^TX$: $(Z')^TX+Z^TX'=-Z^TAX+Z^TAX=O$. Jadi konstan, evaluasi di $t_0$ memberi $I$.
55. Pilih $z(2)=e_2$, adjoint $z_2'=z_2$, jadi $z(t)=(0,e^{t-2})^T$. Pairing terminal memberi $x_2(2)=3e^{-2}+\int_0^2 2e^{s-2}ds=3e^{-2}+2(1-e^{-2})=2+e^{-2}$.

## Evaluasi mandiri

1. Buktikan keberadaan dan keunikan global pada interval untuk $x'=A(t)x+f(t)$ dengan $A,f$ kontinu, memakai iterasi Picard dan batas faktorial.
2. Untuk $A=\begin{pmatrix}0&1\\0&0\end{pmatrix}$ dan $f=(e^t,t)^T$, cari solusi umum dengan superposisi partikular serta kondisi awal $x(0)=(1,2)^T$.
3. Untuk $A=\begin{pmatrix}1&1\\0&1\end{pmatrix}$ dan $f=e^t(1,1)^T$, hitung solusi awal nol dan jelaskan mengapa derajat dua muncul.
4. Untuk $x_1'=-2x_2+3\cos3t,\ x_2'=2x_1$, cari partikular sinus-kosinus dan solusi umum real.
5. Turunkan rumus variasi parameter dari $x=Xc(t)$, dan buktikan bentuk transisi dua waktu tidak bergantung pada basis homogen.
6. Berikan syarat cukup agar $\Phi(t,s)=e^{\int_s^t A(r)dr}$ sah. Beri contoh matriks kontinu yang melanggar komutativitas.
7. Buktikan Liouville untuk matriks solusi persegi yang mungkin singular tanpa menggunakan $Y^{-1}$.
8. Untuk $A(t)=\begin{pmatrix}t&1\\0&-2t\end{pmatrix}$, $X(0)=I$, tentukan determinant $X(t)$ dan keadaan apakah matriks bisa singular.
9. Buktikan pasangan asal-adjoint terpelihara dan identitas sumber, lalu deduksi $\Phi$ adjoint.
10. Untuk $A=\begin{pmatrix}1&0\\0&-2\end{pmatrix}$, $f=(0,e^t)^T$, $x(0)=(2,1)^T$, cari $x_2(T)$ memakai adjoint terminal $z(T)=e_2$, dan uji dengan solusi langsung.

## Penyelesaian evaluasi

1. Pada $J$ kompak yang memuat $t_0$, ambil iterasi $x^{(0)}=x_0$, $x^{(k+1)}=x_0+\int_{t_0}^t(Ax^{(k)}+f)$. Dengan $M=\sup\|A\|$, $B=\sup\|Ax_0+f\|$, beda pertama dibatasi $B|t-t_0|$. Induksi integrasi memberi beda ke-$k$ $\leq BM^{k-1}|t-t_0|^k/k!$. Jumlah batas konvergen seragam oleh uji rasio; bila $M=0$ hanya beda pertama yang perlu. Limit kontinu, dan integral limit sah karena $A$ terbatas; persamaan integral memberi solusi $C^1$. Jika dua solusi dengan data sama, selisih $w$ memenuhi $w=\int Aw$; iterasi memberi $\|w(t)\|\leq K(M|t-t_0|)^k/k!$ untuk semua $k$ dengan $K=\sup_J\|w\|$, sehingga nol. Untuk seluruh interval, gunakan setiap ruas kompak yang menghubungkan $t_0$ dengan waktu yang dituju; keunikan membuat limit pada ruas berbeda konsisten.
2. Sumber pertama $(e^t,0)^T$ mempunyai partikular $(e^t,0)^T$; sumber kedua $(0,t)^T$ mempunyai partikular $(t^3/6,t^2/2)^T$. Homogen $e^{At}c=(c_1+tc_2,c_2)^T$. Umum $x=(e^t+t^3/6+c_1+tc_2,t^2/2+c_2)^T$. Pada nol, $1+c_1=1,c_2=2$; jadi $c_1=0,c_2=2$.
3. Tulis $x=e^tq$. Maka $q'=Nq+(1,1)^T$ dengan $N=\begin{pmatrix}0&1\\0&0\end{pmatrix}$ dan $q(0)=0$. Jadi $q_2=t$, $q_1=t+t^2/2$, hasil $x=e^t(t+t^2/2,t)^T$. Sumber konstan sesudah penghilangan eksponensial menggairahkan ujung rantai Jordan nilpoten; integrasi berulang dari $q_2$ ke $q_1$ menghasilkan derajat dua.
4. Coba $Y=(a\sin3t,b\cos3t)^T$. Persamaan pertama $3a=-2b+3$, kedua $-3b=2a$. Maka $b=-2a/3$, $3a=4a/3+3$ sehingga $a=9/5,b=-6/5$. Homogen matriks rotasi dengan kecepatan dua memberi $c_1(\cos2t,\sin2t)^T+c_2(-\sin2t,\cos2t)^T$. Jumlahkan dengan partikular.
5. Substitusi $x=Xc(t)$ menghasilkan $x'=AXc+Xc'$. Karena $x'=AXc+f$, maka $c'=X^{-1}f$. Integralkan dan pasang kondisi awal, didapat $x=X(t)X(t_0)^{-1}x_0+\int_{t_0}^t X(t)X(s)^{-1}f(s)\,ds$. Dengan $\Phi(t,s)=X(t)X(s)^{-1}$, mengganti $X$ dengan $XC$ membuat $C$ dan $C^{-1}$ saling hapus, sehingga formula tidak berubah.
6. Jika $A(t)A(s)=A(s)A(t)$ untuk semua waktu, maka $B(t)=\int_s^tA(r)\,dr$ komutatif dengan $B'(t)=A(t)$. Diferensiasi $e^{B}$ suku demi suku memberi $A(t)e^{B}$ dan nilai identitas di $t=s$, sehingga formula sah dari keunikan. Contoh pelanggaran komutativitas $A(t)=\begin{pmatrix}0&1\\t&0\end{pmatrix}$: komutatornya $\operatorname{diag}(s-t,t-s)$.
7. Tuliskan $Y$ dengan baris $R_j$. Multilinearitas memberi turunan determinant sebagai jumlah determinant yang pada satu baris $j$ diganti $R_j'$. Karena $Y'=AY$, $R_j'=\sum_k a_{jk}R_k$. Semua suku $k\ne j$ nol karena ada dua baris identik, suku $k=j$ ialah $a_{jj}\det Y$. Maka $W'=(\operatorname{tr}A)W$. Faktor integrasi $e^{-\int_{t_0}^t\operatorname{tr}A}$ menghasilkan $W(t)=W(t_0)e^{\int_{t_0}^t\operatorname{tr}A}$. Bukti tidak memerlukan invers ataupun pembagian oleh $W$.
8. Trace $t-2t=-t$. Dari Liouville dan $X(0)=I$, determinant $e^{-t^2/2}\gt 0$ pada seluruh waktu hingga; matriks tidak singular. Tidak berarti inversnya tetap terbatas saat $t\to\infty$.
9. Jika $x'=Ax$, $z'=-A^Tz$, maka $(z^Tx)'=-z^TAx+z^TAx=0$. Untuk $x'=Ax+f$ ditambah suku $z^Tf$, sehingga selisih pairing ujung sama dengan integral sumber. Matriks adjoint fundamental di waktu $s$ adalah $\Phi(t,s)^{-T}$ karena diferensiasi invers memberi $Z'=-A^TZ$, dan nilai pada $s$ identitas. Ini juga dapat diperoleh dari konservasi $Z^T\Phi=I$.
10. Adjoint terminal memenuhi $z_2'=2z_2$, $z_2(T)=1$, jadi $z=(0,e^{2(t-T)})^T$. Maka

```math
x_2(T)=e^{-2T}+\int_0^T e^{2(t-T)}e^t\,dt
=e^{-2T}+\frac{e^T-e^{-2T}}3
=\frac{e^T+2e^{-2T}}3.
```

Solusi langsung $x_2'+2x_2=e^t$ mempunyai partikular $e^t/3$, homogen $Ce^{-2t}$; nilai awal satu memberi $C=2/3$. Hasil identik.

## Rujukan dan ruang lingkup

- [R5b] Philip Korman, *Lectures on Linear Algebra and its Applications*, naskah revisi 20 Agustus 2023, §6.5 hlm. 228–232 dan latihan hlm. 240–243. Hlm. 228–230: struktur solusi nonhomogen, koefisien tak tentu eksponensial/polinomial; hlm. 230–232: variasi parameter, matriks solusi tak singular, integral Duhamel; hlm. 240–241: latihan sumber polinomial, eksponensial, sinus/kosinus, superposisi dan resonansi; hlm. 241–242: diferensiasi determinan dan formula Liouville; hlm. 242–243: diferensiasi invers dan fundamental adjoint. Pembuktian multilinear diberlakukan juga pada matriks solusi singular sehingga tidak melingkar.
- Hlm. 233–240 dan latihan periodik/Hamiltonian hlm. 243 dibaca sebagai batas materi. Periodisitas, monodromi, Fredholm alternatif untuk kompatibilitas kondisi periodik, Floquet, Massera, sistem Hamiltonian dan sifat simpektik ditangani pada unit lanjutan, bukan diklaim selesai di sini.
- Pembuktian Picard pada interval kompak sebarang dan perakitan global, Peano–Baker, peringatan ketidakkomutatifan matriks bergantung waktu, resonansi blok Jordan serta pairing adjoint untuk sumber merupakan pengembangan rigor yang memakai dasar matematika dari bab sebelumnya. Seluruh contoh, latihan dan penyelesaian dibuat baru.
