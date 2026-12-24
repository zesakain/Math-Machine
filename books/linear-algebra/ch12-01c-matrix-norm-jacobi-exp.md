# Bab 12.1 C — Gershgorin, iterasi Jacobi, norma dan eksponensial matriks

**Prasyarat:** nilai eigen, Jordan, rekursi afin, matriks positif definit, norma vektor dan turunan eksponensial skalar.

## 10. Cakram Gershgorin dan dominasi diagonal

Kita sudah mengetahui bahwa nilai eigen menentukan banyak sifat transformasi linear. Tetapi menentukan semua akar polinomial karakteristik dapat menjadi pekerjaan panjang. Adakah informasi yang dapat diperoleh hanya dengan membaca entri matriks?

### Definisi cakram

Untuk matriks persegi $A=(a_{ij})\in\mathbb C^{n\times n}$, definisikan jari-jari baris ke-$i$:

```math
r_i=\sum_{j\ne i}|a_{ij}|.
```

Cakram Gershgorin ke-$i$ adalah

```math
G_i=\{z\in\mathbb C:|z-a_{ii}|\le r_i\}.
```

*Cakram* di sini berarti seluruh daerah berbentuk lingkaran **beserta bagian dalam dan batasnya**. Pusatnya adalah $a_{ii}$, bukan selalu titik pada sumbu real jika matriks kompleks.

Nama Gershgorin menghormati matematikawan Semyon Gershgorin. *Dominasi* berakar pada Latin *dominari*, menguasai. Di sini entri diagonal disebut mendominasi jika besarnya mengalahkan jumlah besar entri lain pada baris.

### Teorema dan bukti

Setiap nilai eigen $\lambda$ dari $A$ terletak dalam setidaknya satu $G_i$.

Pilih vektor eigen $x\ne0$ dengan $Ax=\lambda x$. Di antara semua komponen $x$, pilih indeks $k$ yang mempunyai nilai mutlak terbesar.

```math
|x_k|=\max_{1\le j\le n}|x_j|\gt 0.
```

Baris ke-$k$ dari persamaan eigen adalah

```math
a_{kk}x_k+\sum_{j\ne k}a_{kj}x_j=\lambda x_k.
```

Pindahkan suku diagonal ke kanan dan ambil modulus.

```math
|\lambda-a_{kk}|\ |x_k|
=\left|\sum_{j\ne k}a_{kj}x_j\right|
\le\sum_{j\ne k}|a_{kj}|\ |x_j|.
```

Karena $|x_j|\le|x_k|$, kita boleh membagi dengan $|x_k|$ yang positif.

```math
|\lambda-a_{kk}|\le\sum_{j\ne k}|a_{kj}|=r_k.
```

Maka $\lambda\in G_k$. Selesai.

Pemilihan komponen terbesar merupakan langkah kunci. Jika kita memilih komponen sembarang, pembagian mungkin tidak terdefinisi, atau rasio komponen lainnya justru lebih besar dari satu.

Teorema hanya memberi **lokasi yang mungkin**, bukan nilai eigen secara eksak. Satu cakram bisa kosong dari nilai eigen, dan beberapa cakram dapat bertumpang tindih. Teorema dasar ini tidak memberikan satu nilai eigen per cakram.

Teorema dapat diterapkan pula pada $A^T$, yang mempunyai polinomial karakteristik sama. Hasilnya ialah cakram kolom dengan jari-jari $\sum_{j\ne i}|a_{ji}|$. Spektrum berada pada irisan antara gabungan cakram baris dan gabungan cakram kolom. Tidak berarti setiap nilai eigen harus berada dalam semua cakram.

### Contoh lokasi

```math
A=\begin{bmatrix}4&-1&1\\0&-3&2\\0&0&1\end{bmatrix}.
```

Cakramnya berpusat di $4,-3,1$ dengan jari-jari $2,2,0$. Nilai eigen yang sebenarnya $4,-3,1$, karena matriks segitiga.

Cakram pertama tidak memuat nol sebab pusatnya berjarak empat dari nol dan jari-jarinya dua. Cakram kedua juga tidak memuat nol. Cakram ketiga hanya titik $1$. Kita dapat menyimpulkan invertibilitas tanpa menghitung determinan.

### Dominasi diagonal ketat

Definisikan dominasi diagonal baris ketat dengan syarat

```math
|a_{ii}|\gt \sum_{j\ne i}|a_{ij}|
\quad\text{untuk setiap }i.
```

Nol tidak berada dalam cakram mana pun. Maka nol bukan nilai eigen, sehingga $A$ invertibel.

Mengganti tanda ketat menjadi tidak ketat tidak cukup. Matriks

```math
B=\begin{bmatrix}1&-1\\-1&1\end{bmatrix}
```

memenuhi kesamaan pada kedua baris, tetapi $B(1,1)^T=0$. Dominasi ketat adalah syarat cukup, bukan perlu. Matriks invertibel $\begin{bmatrix}0&1\\1&0\end{bmatrix}$ bahkan memiliki diagonal nol.

### Matriks simetris dengan diagonal positif

Jika $A$ real simetris, semua nilai eigennya real. Jika tambahan $a_{ii}\gt r_i$ untuk semua $i$, setiap cakram berada di sebelah kanan garis real bagian nol.

Lebih tepat, dari $\lambda\in G_i$ dan $\lambda$ real diperoleh

```math
\lambda\ge a_{ii}-r_i\gt 0.
```

Dengan teorema spektral, $A$ positif definit. Kita bahkan memiliki estimasi

```math
\min_i(a_{ii}-r_i)\le\lambda_{\min}(A)
\le\lambda_{\max}(A)\le\max_i(a_{ii}+r_i).
```

Contoh:

```math
S=\begin{bmatrix}5&-2&0\\-2&6&1\\0&1&3\end{bmatrix}.
```

Jari-jari barisnya $2,3,1$. Setiap nilai eigen berada di interval gabungan $[3,7]\cup[3,9]\cup[2,4]$; akibatnya $2\le\lambda\le9$ dan $S$ positif definit.

Syarat simetri penting untuk kesimpulan spektral tersebut. Matriks nonsimetris bisa memiliki nilai eigen kompleks. Jangan menyamakan cakram yang jauh dari nol dengan bukti positif definit melalui teorema spektral.

## 11. Iterasi Jacobi: titik tetap, konvergensi dan kesalahan

*Iterasi* berasal dari Latin *iterare*, mengulangi. Metode Jacobi, dinamai menurut Carl Gustav Jacob Jacobi, mencoba memperoleh solusi sistem dengan rangkaian pendekatan berulang.

Misalkan $Ax=b$ dengan diagonal $A$ tidak nol. Pisahkan matriks sebagai

```math
A=D+L+U,
```

dengan $D$ diagonal, $L$ bagian segitiga bawah ketat dan $U$ bagian segitiga atas ketat. Tanda entri $L,U$ tetap tanda asli dari $A$.

Persamaan sistem dapat ditulis

```math
Dx=b-(L+U)x.
```

Kalikan dengan $D^{-1}$.

```math
x=-D^{-1}(L+U)x+D^{-1}b.
```

Ini persamaan titik tetap. Definisikan matriks iterasi $C=-D^{-1}(L+U)$ dan vektor $d=D^{-1}b$. Dari tebakan awal $x^{(0)}$, lakukan

```math
x^{(k+1)}=Cx^{(k)}+d.
```

Dalam komponen:

```math
x_i^{(k+1)}
=\frac{b_i-\sum_{j\ne i}a_{ij}x_j^{(k)}}{a_{ii}}.
```

Semua komponen baru menggunakan vektor lama yang sama. Bila kita langsung menggunakan komponen yang baru diperbarui, metode tersebut menjadi metode lain, yaitu Gauss–Seidel.

### Contoh dengan dua variabel

```math
A=\begin{bmatrix}5&-2\\1&4\end{bmatrix},
\qquad b=\begin{bmatrix}8\\6\end{bmatrix}.
```

Maka

```math
C=\begin{bmatrix}0&2/5\\-1/4&0\end{bmatrix},
\qquad d=\begin{bmatrix}8/5\\3/2\end{bmatrix}.
```

Mulai dari nol, lakukan pengulangan.

```math
x^{(1)}=(8/5,3/2)^T,
\quad x^{(2)}=(11/5,11/10)^T,
\quad x^{(3)}=(51/25,19/20)^T.
```

Solusi eksaknya $(2,1)^T$, karena $5(2)-2(1)=8$ dan $2+4(1)=6$. Pendekatan tidak perlu bergerak monoton menuju solusi pada setiap koordinat.

### Mengapa konvergensi bergantung pada spektrum?

Jika $x_*$ memenuhi sistem, ia juga titik tetap iterasi. Kurangkan persamaan titik tetap dari persamaan iterasi untuk memperoleh kesalahan $e^{(k)}=x^{(k)}-x_*$.

```math
e^{(k+1)}=Ce^{(k)},\qquad e^{(k)}=C^ke^{(0)}.
```

Definisikan radius spektral (*spectral radius*):

```math
\rho(C)=\max\{|\lambda|:\lambda\text{ nilai eigen }C\}.
```

Jika $\rho(C)\lt 1$, hasil Jordan dari bab sebelumnya menjamin $C^k\to0$. Maka semua tebakan awal konvergen ke solusi. Bahkan $I-C=D^{-1}A$ invertibel, sebab $1$ bukan nilai eigen $C$.

Sebaliknya, jika semua tebakan konvergen ke solusi yang sama, selisih dua iterasi adalah $C^k$ kali selisih awal. Dengan memilih basis standar sebagai selisih, setiap kolom $C^k$ harus menuju nol. Dalam ruang kompleks hal ini juga berarti $C^kz\to0$ untuk setiap $z$. Jika ada vektor eigen dengan nilai eigen modulus minimal satu, $C^kz=\lambda^kz$ tidak menuju nol. Kontradiksi.

Jadi konvergensi global ke satu titik tetap ekuivalen dengan $\rho(C)\lt 1$. Pernyataan ini tidak mengatakan semua tebakan divergen ketika syarat gagal; tebakan yang sudah tepat selalu tetap, dan sebagian arah bisa tetap menyusut.

### Syarat cukup dari dominasi diagonal

Matriks $C$ berpusat di nol pada seluruh cakram Gershgorin, karena diagonalnya nol. Jari-jarinya

```math
r_i(C)=\frac{\sum_{j\ne i}|a_{ij}|}{|a_{ii}|}.
```

Jika $A$ dominan diagonal ketat, setiap jari-jari kurang dari satu. Maka $\rho(C)\lt 1$.

Dominasi tidak perlu. Contoh $A=\begin{bmatrix}1&2\\1/8&1\end{bmatrix}$ tidak dominan pada baris pertama, tetapi matriks iterasinya memiliki kuadrat $(1/4)I$, sehingga $\rho(C)=1/2$.

Positif definit saja juga tidak cukup. Ambil

```math
A=\begin{bmatrix}
1&3/4&3/4\\3/4&1&3/4\\3/4&3/4&1
\end{bmatrix}.
```

Matriks ini sama dengan $(1/4)I+(3/4)\mathbf1\mathbf1^T$. Nilai eigen di arah $\mathbf1$ adalah $5/2$, dan pada komplemen ortogonal adalah $1/4$. Maka positif definit.

Tetapi $D=I$ dan $C=I-A$. Pada arah $\mathbf1$ nilai eigennya $-3/2$. Dengan $b=0$ dan tebakan awal $\mathbf1$, iterasi menjadi $(-3/2)^k\mathbf1$, divergen.

### Estimasi kesalahan dan residual

Untuk vektor $x$, definisikan norma maksimum $\|x\|_\infty=\max_i|x_i|$. Ketaksamaan segitiga memberikan

```math
\|Cx\|_\infty\le q\|x\|_\infty,\qquad
q=\max_i\sum_j|c_{ij}|.
```

Jika $q\lt 1$, pengulangan memberi batas *a priori* (sebelum melihat hasil iterasi):

```math
\|e^{(k)}\|_\infty\le q^k\|e^{(0)}\|_\infty.
```

Biasanya solusi belum diketahui. Kita dapat menggunakan perubahan antarlangkah. Tuliskan $\delta_k=x^{(k+1)}-x^{(k)}$. Karena $\delta_{k+1}=C\delta_k$, sisa menuju limit merupakan jumlah perubahan setelah langkah $k$.

```math
\|x_*-x^{(k)}\|_\infty
\le\frac{\|\delta_k\|_\infty}{1-q}.
```

Ini mengikuti dengan menjumlahkan batas deret geometri, yang sudah kita pelajari di Precalculus. Ini estimasi *a posteriori*, setelah melihat langkah.

Residual sistem berbeda dari kesalahan solusi:

```math
r^{(k)}=b-Ax^{(k)}=-Ae^{(k)},
\qquad \delta_k=D^{-1}r^{(k)}.
```

Residual nol berarti solusi eksak. Residual kecil tidak otomatis berarti kesalahan kecil, karena sensitivitas $A^{-1}$ ikut berpengaruh. Pada dominasi ketat, batas perubahan di atas merupakan sertifikat kesalahan yang lebih eksplisit.

Dalam aritmetika yang mengalami pembulatan, jika setiap langkah ditambah gangguan $w_k$ dengan $\|w_k\|_\infty\le\eta$, maka $\|e_{k+1}\|_\infty\le q\|e_k\|_\infty+\eta$. Iterasi batas memberi

```math
\|e_k\|_\infty\le q^k\|e_0\|_\infty
+\eta\frac{1-q^k}{1-q}.
```

Gangguan terbatas memberi batas akhir, bukan jaminan bahwa kesalahan hilang sama sekali. Tidak perlu menulis program untuk memahami bukti ini.

## 12. Norma Frobenius dan norma terinduksi

*Norma* berasal dari Latin *norma*, alat atau patokan pengukur. Dalam ruang matriks, terdapat berbagai patokan yang sah.

Norma Frobenius, dinamai menurut Ferdinand Georg Frobenius, didefinisikan untuk $A\in\mathbb C^{m\times n}$ sebagai

```math
\|A\|_F=\sqrt{\sum_{i=1}^m\sum_{j=1}^n|a_{ij}|^2}.
```

Ini sama dengan norma Euclid dari daftar seluruh entri. Karena itu positif kecuali matriks nol, homogen terhadap skalar, dan memenuhi ketaksamaan segitiga. Bukti segitiga: anggap entri sebagai koordinat vektor dan gunakan Cauchy–Schwarz.

```math
\|A+B\|_F^2\le\|A\|_F^2+
2\|A\|_F\|B\|_F+\|B\|_F^2.
```

### Aksi matriks dan submultiplikativitas

Untuk setiap baris $a_i$, Cauchy–Schwarz memberi

```math
|(Ax)_i|^2\le
\left(\sum_j|a_{ij}|^2\right)\|x\|_2^2.
```

Jumlahkan semua baris:

```math
\|Ax\|_2\le\|A\|_F\|x\|_2.
```

Jika $B$ mempunyai kolom $b_j$, maka $AB$ mempunyai kolom $Ab_j$. Terapkan estimasi pada setiap kolom.

```math
\|AB\|_F^2=\sum_j\|Ab_j\|_2^2
\le\|A\|_F^2\sum_j\|b_j\|_2^2
=\|A\|_F^2\|B\|_F^2.
```

Jadi $\|AB\|_F\le\|A\|_F\|B\|_F$, disebut submultiplikativitas. Ini batas, bukan kesamaan umum.

### Norma terinduksi

Untuk norma Euclid, definisikan

```math
\|A\|_2=\sup_{x\ne0}\frac{\|Ax\|_2}{\|x\|_2}.
```

Ini disebut norma operator terinduksi: kita mengukur perubahan terbesar pada panjang vektor. Melalui SVD, nilai ini sama dengan nilai singular terbesar, sedangkan Frobenius sama dengan akar jumlah kuadrat semua nilai singular.

Dari definisi dan Cauchy–Schwarz:

```math
\|A\|_2\le\|A\|_F.
```

Pada matriks persegi $n\times n$,

```math
\|I\|_2=1,\qquad \|I\|_F=\sqrt n.
```

Ini perbedaan yang penting. Untuk $n\gt 1$, norma Frobenius tidak dapat menjadi norma operator yang terinduksi oleh satu norma vektor pada ruang domain/kodomain yang sama, karena setiap norma operator semacam itu harus menilai identitas sebesar satu.

Norma maksimum terinduksi adalah

```math
\|A\|_\infty=\max_i\sum_j|a_{ij}|.
```

Batas atas mengikuti segitiga. Kesamaan dicapai dengan memilih $x_j$ yang fasenya mengimbangi entri baris maksimum (untuk entri nol pilih fase sembarang), sehingga semua hasil kali pada baris itu menjadi bilangan real tak negatif. Norma satu terinduksi serupa, dengan jumlah modulus kolom maksimum; batas atas dari penjumlahan kolom dan kesamaan dari vektor basis kolom maksimum.

Untuk setiap norma terinduksi, submultiplikativitas mengikuti langsung dari menerapkan dua operator berturut-turut. Nilai eigen $\lambda$ memenuhi $|\lambda|\le\|A\|$ karena $Ax=\lambda x$ untuk $x\ne0$.

### Batas pangkat untuk matriks diagonalizable

Jika $A=PDP^{-1}$, maka $A^k=PD^kP^{-1}$. Dengan norma Frobenius,

```math
\|D^k\|_F
=\sqrt{\sum_i|\lambda_i|^{2k}}
\le\sqrt n\,\rho(A)^k \quad(k\ge1).
```

Jadi $\|A^k\|_F\le\|P\|_F\|P^{-1}\|_F\sqrt n\,\rho(A)^k$. Untuk $k=0$ gunakan $\|I\|_F=\sqrt n$ secara langsung. Batas khusus diagonalizable ini tidak boleh disalin tanpa syarat ke matriks Jordan nontrivial. Misalnya blok $\begin{bmatrix}1&1\\0&1\end{bmatrix}$ memiliki radius satu tetapi pangkatnya mengandung $k$ yang tak terbatas.

### Koreksi estimasi eksponensial

Bab berikut mendefinisikan aksi eksponensial matriks dari Jordan tanpa deret tak hingga. Kita kelak akan membuktikan di Kalkulus II bahwa aksi itu juga dapat dinyatakan dengan deret pangkat.

Jika kita memakai representasi deret tersebut, norma terinduksi memenuhi estimasi $\|e^A\|_2\le e^{\|A\|_2}$, karena suku konstanta $I$ mempunyai norma satu.

Namun jika memakai norma Frobenius, pernyataan $\|e^A\|_F\le e^{\|A\|_F}$ salah untuk $n\gt 1$. Ambil $A=0$, maka sisi kiri $\sqrt n$ dan sisi kanan $1$.

Batas benar yang diperoleh melalui deret kelak adalah

```math
\|e^A\|_F\le\sqrt n+e^{\|A\|_F}-1.
```

Ini memperhitungkan suku $k=0$ secara terpisah dan memakai submultiplikativitas untuk $k\ge1$. Kita mencatat estimasi tersebut sebagai konsekuensi representasi deret yang akan dibuktikan, bukan mengasumsikan hasil analisis konvergensi yang belum diajarkan.

Untuk matriks nilpoten, jumlah berhenti sehingga bukti langsung hingga sudah berlaku sekarang:

```math
N^r=0\quad\Longrightarrow\quad
\left\|\sum_{k=0}^{r-1}\frac{N^k}{k!}\right\|_F
\le\sqrt n+\sum_{k=1}^{r-1}\frac{\|N\|_F^k}{k!}.
```

## 13. Aksi eksponensial diagonal dan Jordan

Tujuan bagian ini terbatas: menggunakan hasil aljabar Jordan untuk membangun solusi sistem koefisien konstan melalui eksponensial skalar dan polinomial hingga. Teori umum deret matriks dan metode ODE yang lebih luas disimpan untuk Kalkulus II.

Persamaan skalar $y'=\lambda y$ dengan $y(0)=y_0$ diselesaikan oleh $y(t)=e^{\lambda t}y_0$. Jika persamaan menjadi vektor,

```math
x'(t)=Ax(t),\qquad x(0)=x_0,
```

kita menginginkan aksi matriks $E_A(t)$ yang menghasilkan solusi lewat perkalian $E_A(t)x_0$. Huruf *eksponensial* berakar pada istilah *exponent*, dari Latin *exponere*, menyatakan atau meletakkan di luar.

### Matriks diagonal

Untuk $D=\operatorname{diag}(\lambda_1,\dots,\lambda_n)$, definisikan

```math
E_D(t)=\operatorname{diag}(e^{\lambda_1t},\dots,e^{\lambda_nt}).
```

Setiap koordinat berkembang menurut persamaan skalarnya. Jika $A=PDP^{-1}$, gunakan

```math
E_A(t)=PE_D(t)P^{-1}.
```

Turunan terhadap $t$ langsung memberi $E_A'(t)=AE_A(t)$ dan $E_A(0)=I$.

### Nilpoten: polinomial hingga

Jika $N^r=0$, definisikan

```math
F_N(t)=I+tN+\frac{t^2N^2}{2!}
+\cdots+\frac{t^{r-1}N^{r-1}}{(r-1)!}.
```

Diferensiasikan **jumlah hingga**:

```math
F_N'(t)=N+tN^2+\cdots+
\frac{t^{r-2}N^{r-1}}{(r-2)!}=NF_N(t).
```

Untuk $r=1$, $N=0$ dan kedua sisi nol. Suku terakhir pada $NF_N$ mengandung $N^r=0$, sehingga hilang. Demikian pula $F_N(0)=I$.

Contoh orisinal:

```math
N=\begin{bmatrix}0&2&1\\0&0&3\\0&0&0\end{bmatrix},
\quad
N^2=\begin{bmatrix}0&0&6\\0&0&0\\0&0&0\end{bmatrix}.
```

Karena $N^3=0$,

```math
F_N(t)=\begin{bmatrix}1&2t&t+3t^2\\0&1&3t\\0&0&1\end{bmatrix}.
```

Tidak ada deret tak hingga yang perlu diringkas. Semua suku pangkat mulai tiga identik nol.

### Blok Jordan

Untuk $J=\lambda I+N$ dengan $N^r=0$, letakkan

```math
E_J(t)=e^{\lambda t}F_N(t).
```

Aturan turunan produk memberi

```math
E_J'(t)=\lambda e^{\lambda t}F_N(t)+
e^{\lambda t}NF_N(t)=JE_J(t).
```

Untuk blok Jordan berukuran dua dengan diagonal $-3$ dan superdiagonal $1$:

```math
E_J(t)=e^{-3t}\begin{bmatrix}1&t\\0&1\end{bmatrix}.
```

Jika masukan awal $(2,4)^T$, keluaran menjadi $e^{-3t}(2+4t,4)^T$. Faktor polinomial muncul karena vektor kedua adalah vektor eigen tergeneralisasi, bukan vektor eigen biasa.

Secara umum jika $v_1,\dots,v_r$ adalah rantai Jordan dengan $Nv_1=0$, $Nv_j=v_{j-1}$, aksi pada $v_j$ adalah

```math
E_A(t)v_j=e^{\lambda t}
\sum_{k=0}^{j-1}\frac{t^k}{k!}v_{j-k}.
```

Di sini $N$ dipahami sebagai $A-\lambda I$ pada subruang rantai. Rumus mengikuti karena setiap perkalian dengan $N$ bergerak satu tingkat ke bawah rantai.

### Komposisi waktu dan invers

Untuk polinomial nilpoten, kalikan $F_N(t)F_N(s)$. Suku yang menyumbang pangkat $N^\ell$ untuk $\ell\lt r$ memiliki koefisien

```math
\sum_{j=0}^{\ell}\frac{t^js^{\ell-j}}{j!(\ell-j)!}
=\frac{(t+s)^\ell}{\ell!}.
```

Semua pangkat lebih tinggi hilang. Jadi $F_N(t)F_N(s)=F_N(t+s)$ oleh teorema binomial hingga. Eksponensial skalar memberi hal yang sama untuk $E_J$.

Jika $A=PJP^{-1}$ dengan $J$ diagonal blok Jordan atas $\mathbb C$, definisikan $E_A(t)=PE_J(t)P^{-1}$, dengan setiap blok dihitung sendiri. Dengan demikian

```math
E_A(0)=I,\qquad
E_A(t+s)=E_A(t)E_A(s),\qquad E_A(-t)=E_A(t)^{-1}.
```

Setiap blok juga komutatif dengan blok $J$ sendiri, sehingga $AE_A(t)=E_A(t)A$.

### Verifikasi dan ketunggalan masalah nilai awal

Kita sudah membangun $E_A$ secara hingga untuk setiap matriks kompleks persegi melalui Jordan. Jika $x(t)=E_A(t)x_0$, persamaan dan nilai awal dipenuhi.

Jika $y(t)$ solusi terdiferensialkan lain dengan nilai awal yang sama, turunkan hasil kali berikut:

```math
\frac{d}{dt}\bigl(E_A(-t)y(t)\bigr)
=-AE_A(-t)y(t)+E_A(-t)Ay(t)=0.
```

Karena komutasi, kedua suku saling menghapus. Fungsi itu konstan dan nilainya pada nol adalah $x_0$. Maka $y(t)=E_A(t)x_0$.

Bukti ini juga menunjukkan konstruksi tidak bergantung pada pilihan basis Jordan: dua aksi yang memenuhi kondisi harus sama pada setiap vektor awal.

Sekarang notasi $e^{tA}$ dapat digunakan untuk $E_A(t)$. Bentuk deret tak hingga akan dibuktikan di Kalkulus II.

### Matriks real dengan nilai eigen kompleks

Jika $A$ real dan $z(t)$ solusi kompleks, tulis $z=u+iv$. Dari $z'=Az$ mengikuti $u'=Au$ dan $v'=Av$. **Seluruh** fungsi $z(t)$ harus diambil bagian real atau imajinernya, bukan hanya bagian vektor eigen.

Untuk $\lambda=a+ib$, fungsi skalar kompleks pada waktu real didefinisikan

```math
e^{\lambda t}=e^{at}(\cos bt+i\sin bt).
```

Aturan turunan membuktikan bahwa turunannya $\lambda e^{\lambda t}$, tanpa deret.

Contoh:

```math
A=\begin{bmatrix}-1&-2\\2&-1\end{bmatrix},
\qquad E_A(t)=e^{-t}\begin{bmatrix}
\cos2t&-\sin2t\\
\sin2t&\cos2t
\end{bmatrix}.
```

Periksa nilai awal dan turunan langsung. Jika $\lambda=-1+2i$ dengan vektor eigen $(1,-i)^T$, bagian real dari $e^{\lambda t}(1,-i)^T$ adalah $e^{-t}(\cos2t,\sin2t)^T$. Ini solusi real dengan keadaan awal $(1,0)^T$.

Untuk matriks real dan masukan real, konstruksi Jordan kompleks tetap menghasilkan nilai real: konjugat solusi juga memenuhi sistem dan keadaan awal sama, sehingga ketunggalan memaksa solusi sama dengan konjugatnya.

### Identitas hingga tambahan

Dari Jordan, eigenvalues $E_A(t)$ ialah $e^{\lambda_i t}$ dengan multiplicitas diagonal. Maka

```math
\det E_A(t)=e^{t\operatorname{tr}A}.
```

Jika $A$ simetris real, diagonalitas ortogonal memberi $E_A(t)$ simetris positif definit untuk semua $t$ real, karena eksponensial setiap nilai eigen real positif.

Jika $A^T=-A$, turunkan $E_A(t)^TE_A(t)$:

```math
(E_A^TE_A)'=E_A^T(A^T+A)E_A=0.
```

Nilai awal identitas, maka $E_A^TE_A=I$. Oleh karena itu aksi mempertahankan norma Euclid.

Jika $AB=BA$, $B$ komutatif dengan $E_A(t)$: turunkan $E_A(-t)BE_A(t)$ dan gunakan $AB=BA$, sehingga ekspresi konstan sama dengan $B$. Aturan produk membuktikan bahwa $E_A(t)E_B(t)$ memiliki turunan $(A+B)E_A(t)E_B(t)$ dan nilai awal identitas. Oleh ketunggalan,

```math
E_{A+B}(t)=E_A(t)E_B(t).
```

Tanpa komutasi, identitas itu tidak berlaku umum. Misalkan $A=\begin{bmatrix}0&1\\0&0\end{bmatrix}$ dan $B=A^T$. Kedua nilpoten berkuadrat nol, sehingga $E_A(t)E_B(t)$ memiliki diagonal $(1+t^2,1)$. Tetapi $A+B$ simetris dan vektor $(1,1)^T,(1,-1)^T$ adalah eigenvektor dengan nilai eigen $1,-1$. Eksponensialnya mempunyai kedua entri diagonal sama dengan $(e^t+e^{-t})/2$. Untuk $t=1$ diagonal berbeda, sehingga tidak sama.

### Jembatan ke Kalkulus II

Kita telah membuktikan konstruksi Jordan hingga, komposisi waktu, invers dan ketunggalan masalah koefisien konstan homogen. Belum dibuktikan representasi deret pangkat umum, izin mendiferensiasikan deret, konvergensi mutlak produk deret atau sistem dengan koefisien bergantung waktu dan gaya luar. Pembahasan tersebut tetap menjadi bagian kalkulus lanjut.

## Latihan bertahap

### A. Cakram dan dominasi diagonal

1. Cari pusat dan jari-jari cakram baris untuk $\begin{bmatrix}3&2\\-1&-4\end{bmatrix}$.
2. Apakah cakram nomor 1 memuat nol? Apa kesimpulan invertibilitas?
3. Cari cakram kolom untuk matriks nomor 1.
4. Cari cakram baris untuk $\begin{bmatrix}2+i&1\\2i&3-i\end{bmatrix}$.
5. Cari cakram baris untuk $\operatorname{diag}(2,-5,0)$.
6. Buktikan teorema Gershgorin untuk satu matriks ukuran satu.
7. Jika setiap baris memenuhi $|a_{ii}|\ge r_i+2$, berikan batas bawah modulus setiap nilai eigen.
8. Berikan contoh matriks dominan diagonal tidak ketat tetapi singular.
9. Berikan contoh matriks invertibel yang tidak dominan diagonal ketat.
10. Apakah $\begin{bmatrix}4&2\\2&3\end{bmatrix}$ positif definit melalui Gershgorin?
11. Berikan interval yang memuat seluruh nilai eigen $\begin{bmatrix}6&-1&0\\-1&4&2\\0&2&5\end{bmatrix}$.
12. Berikan contoh matriks simetris positif definit yang tidak dominan diagonal ketat.
13. Buktikan dominasi diagonal ketat kolom cukup untuk invertibilitas.
14. Apakah masing-masing cakram harus memuat satu nilai eigen? Uji $\begin{bmatrix}0&4\\1&0\end{bmatrix}$.

### B. Jacobi

15. Turunkan matriks Jacobi dan vektor konstanta untuk $A=\begin{bmatrix}4&1\\-2&5\end{bmatrix}$ dan $b=(6,8)^T$.
16. Hitung dua iterasi pertama nomor 15 dari tebakan nol.
17. Hitung solusi eksak nomor 15.
18. Tentukan $q=\|C\|_\infty$ dan buktikan konvergensi.
19. Untuk nomor 15, dengan tebakan awal nol, berikan batas kesalahan maksimum setelah tiga iterasi.
20. Hitung residual setelah satu iterasi nomor 15.
21. Gunakan perubahan antara iterasi pertama dan kedua nomor 16 untuk estimasi kesalahan a posteriori iterasi pertama.
22. Untuk $A=\begin{bmatrix}1&8\\1/32&1\end{bmatrix}$, tentukan apakah Jacobi konvergen untuk semua tebakan. Gunakan $C^2$.
23. Untuk $A=\begin{bmatrix}1&2\\2&1\end{bmatrix}$ dan $b=0$, berikan tebakan awal yang divergen dan yang tetap.
24. Jika suatu $A$ memiliki entri diagonal nol, apakah formula Jacobi yang diberikan terdefinisi?
25. Buktikan SPD tidak menjamin konvergensi Jacobi dengan matriks tiga kali tiga berentri diagonal $1$ dan seluruh entri luar diagonal $2/3$.
26. Untuk matriks nomor 25 dengan $b=0$, tentukan iterasi dari tebakan awal $\mathbf1$.
27. Tuliskan formula Jacobi dari varian matriks Hilbert ukuran tiga dengan entri $h_{ij}=1/(i+j)$ untuk sembarang $b=(u,v,w)^T$. Tidak perlu menyimpulkan konvergensi.
28. Jika $q=1/4$, $\|e_0\|_\infty=8$ dan gangguan setiap langkah paling besar $1/100$, berikan batas saat $k=3$.
29. Apakah residual nol pada suatu langkah berarti solusi eksak? Jelaskan perbedaan jika sistem singular.

### C. Norma

30. Cari Frobenius dari $\begin{bmatrix}2&-3\\0&6\end{bmatrix}$.
31. Cari norma maksimum terinduksi matriks nomor 30.
32. Cari norma satu terinduksi matriks nomor 30.
33. Cari norma Euclid terinduksi dan Frobenius dari $\operatorname{diag}(-2,5,1)$.
34. Cari kedua norma tersebut untuk identitas ukuran empat.
35. Tunjukkan submultiplikativitas Frobenius dapat ketat dengan dua identitas ukuran dua.
36. Buktikan $|a_{ij}|\le\|A\|_F$.
37. Jika $Ax=\lambda x$ dengan $x\ne0$, buktikan $|\lambda|\le\|A\|_F$.
38. Jika $A=PDP^{-1}$ dan $\rho(A)=1/2$, beri batas $\|A^k\|_F$ untuk $k\ge1$ dalam $\|P\|_F,\|P^{-1}\|_F$ dan $n$.
39. Mengapa batas nomor 38 tidak langsung berlaku untuk blok Jordan $\begin{bmatrix}1/2&1\\0&1/2\end{bmatrix}$?
40. Berikan kontra contoh $\|e^A\|_F\le e^{\|A\|_F}$ pada ukuran tiga.

### D. Eksponensial melalui aljabar hingga

41. Cari $E_D(t)$ untuk $D=\operatorname{diag}(2,-1,0)$.
42. Cari $F_N(t)$ untuk $N=\begin{bmatrix}0&4\\0&0\end{bmatrix}$.
43. Cari $E_J(t)$ untuk $J=\begin{bmatrix}3&1\\0&3\end{bmatrix}$.
44. Cari $E_A(t)$ untuk $A=\begin{bmatrix}1&2&0\\0&1&3\\0&0&1\end{bmatrix}$.
45. Gunakan nomor 44 untuk menyelesaikan keadaan awal $(0,0,1)^T$.
46. Buktikan $F_N(t)^{-1}=F_N(-t)$ apabila $N^2=0$ dengan perkalian langsung.
47. Jika $J$ blok Jordan ukuran tiga dengan nilai eigen $-2$, tuliskan aksi $E_J(t)e_3$.
48. Cari determinan $E_A(t)$ untuk $A$ di nomor 44.
49. Cari $E_A(t)$ untuk $A=\begin{bmatrix}0&-3\\3&0\end{bmatrix}$.
50. Verifikasi bahwa solusi nomor 49 dengan masukan $(2,0)^T$ mempertahankan norma Euclid.
51. Jika $A$ simetris real dengan nilai eigen $-1,0,2$, berikan nilai eigen $E_A(t)$ dan jelaskan definiteness.
52. Untuk $A=\begin{bmatrix}0&1\\0&0\end{bmatrix}$ dan $B=2A$, buktikan langsung $E_{A+B}(t)=E_A(t)E_B(t)$.
53. Untuk $N^4=0$, jika perluas polinomial sinus sampai derajat tiga, tuliskan bentuk evaluasinya pada $tN$ dan alasan tidak ada pangkat lebih tinggi. Ini evaluasi polinomial hingga, bukan pembuktian representasi deret sinus umum.
54. Buktikan bila $A$ real, kompleks $z(t)$ solusi $z'=Az$, maka bagian realnya memenuhi persamaan real.
55. Jika $x'=Ax$ dan $x(0)=0$, buktikan hanya ada solusi nol dengan menggunakan aksi yang dibangun pada bab ini.

## Pembahasan latihan

1. Pusat $3,-4$ dan jari-jari $2,1$.
2. Tidak; $3\gt 2$ dan $4\gt 1$. Nol bukan nilai eigen; matriks invertibel.
3. Pusat sama, jari-jari kolom $1,2$.
4. Pusat $2+i,3-i$; modulus luar diagonal $1,2$, masing-masing jari-jari tersebut.
5. Ketiga cakram beradius nol, yaitu titik $2,-5,0$.
6. Nilai eigen matriks satu kali satu $(a)$ adalah $a$; jari-jari jumlah kosong bernilai nol sehingga cakram tepat $\{a\}$.
7. Jika $\lambda\in G_i$, ketaksamaan segitiga terbalik memberi $|\lambda|\ge|a_{ii}|-|\lambda-a_{ii}|\ge|a_{ii}|-r_i\ge2$.
8. $\begin{bmatrix}2&-2\\-3&3\end{bmatrix}$ memuat vektor $(1,1)^T$ dalam inti, dan setiap baris memenuhi kesamaan.
9. $\begin{bmatrix}0&2\\3&0\end{bmatrix}$ berdeterminan $-6$ tetapi diagonal nol.
10. Ya, simetris, diagonal positif dan jari-jari $2,2$ lebih kecil daripada diagonal $4,3$.
11. Jari-jari $1,3,2$. Interval baris $[5,7],[1,7],[3,7]$. Seluruh spektrum real berada dalam $[1,7]$.
12. $\begin{bmatrix}1&2\\2&5\end{bmatrix}$ SPD karena minor utama berturut-turut $1,1$ positif; baris pertama tidak dominan.
13. $A^T$ dominan diagonal ketat baris, maka invertibel. Transpos memiliki determinan sama.
14. Cakram sama-sama berpusat di nol dengan jari-jari $4$ dan $1$. Eigenvalue sebenarnya $\pm2$; cakram kecil tidak memuat satu pun. Jadi tidak ada jaminan satu per cakram.

15. $C=\begin{bmatrix}0&-1/4\\2/5&0\end{bmatrix}$ dan $d=(3/2,8/5)^T$.
16. $x^{(1)}=(3/2,8/5)^T$ dan $x^{(2)}=(11/10,11/5)^T$.
17. Dari $4x+y=6$ dan $-2x+5y=8$, diperoleh $x=1,y=2$.
18. $q=\max(1/4,2/5)=2/5$, kurang dari satu, maka kontraksi.
19. $e_0=(-1,-2)^T$, norma maksimum dua. Batas $2(2/5)^3=16/125$.
20. $Ax^{(1)}=(38/5,5)^T$ sehingga residual $(-8/5,3)^T$.
21. $\delta_1=(-2/5,3/5)^T$ mempunyai norma $3/5$. Batas kesalahan pada iterasi satu $(3/5)/(1-2/5)=1$.
22. $C=\begin{bmatrix}0&-8\\-1/32&0\end{bmatrix}$ dengan $C^2=(1/4)I$. Radius spektral $1/2$ dan konvergen, walaupun norma maksimum delapan.
23. Untuk masukan $(1,1)^T$, nilai eigen $C$ adalah $-2$, sehingga divergen. Masukan nol tetap nol (solusi eksak).
24. Tidak, karena $D$ singular dan pembagian dengan diagonal nol tidak terdefinisi. Mungkin pengurutan ulang persamaan membuat diagonal tak nol, tetapi konvergensi tetap perlu diperiksa.
25. $A=(1/3)I+(2/3)\mathbf1\mathbf1^T$, eigenvalue $7/3$ pada $\mathbf1$ dan $1/3$ pada komplemennya. SPD, tetapi $\rho(I-A)\ge4/3$.
26. $x^{(k)}=(-4/3)^k\mathbf1$, sehingga tak terbatas.
27. Karena $h_{ij}=1/(i+j)$:
```math
x_1^{(k+1)}=2u-\tfrac23x_2^{(k)}-\tfrac12x_3^{(k)},
```
```math
x_2^{(k+1)}=4v-\tfrac43x_1^{(k)}-\tfrac45x_3^{(k)},
```
```math
x_3^{(k+1)}=6w-\tfrac32x_1^{(k)}-\tfrac65x_2^{(k)}.
```
28. Batas $8/64+(1/100)(1-1/64)/(3/4)=1/8+21/1600=221/1600$.
29. Ya, residual nol berarti vektor memenuhi sistem. Jika sistem singular, solusi mungkin bukan satu-satunya. Kesalahan terhadap salah satu solusi pilihan dapat tetap tak nol.

30. $\sqrt{4+9+36}=7$.
31. $\max(5,6)=6$.
32. $\max(2,9)=9$.
33. Norma Euclid terinduksi $5$; Frobenius $\sqrt{4+25+1}=\sqrt{30}$.
34. Norma Euclid terinduksi $1$, Frobenius $2$.
35. $\|I_2I_2\|_F=\sqrt2$ sedangkan $\|I_2\|_F^2=2$.
36. Jumlah kuadrat semua entri paling sedikit kuadrat entri yang dipilih. Ambil akar.
37. $|\lambda|\|x\|_2=\|Ax\|_2\le\|A\|_F\|x\|_2$; bagi dengan panjang positif.
38. $\|A^k\|_F\le\sqrt n\|P\|_F\|P^{-1}\|_F2^{-k}$.
39. Pangkat blok memiliki entri luar diagonal $k(1/2)^{k-1}$. Rasio terhadap $2^{-k}$ tumbuh seperti $2k$. Tidak ada konstanta tetap untuk batas jenis itu.
40. $A=0_{3\times3}$ memberi sisi kiri $\sqrt3$ dan kanan $1$.

41. $E_D(t)=\operatorname{diag}(e^{2t},e^{-t},1)$.
42. $N^2=0$, maka $F_N(t)=\begin{bmatrix}1&4t\\0&1\end{bmatrix}$.
43. $E_J(t)=e^{3t}\begin{bmatrix}1&t\\0&1\end{bmatrix}$.
44. $N=A-I$ mempunyai $N^2=6E_{13}$ dan $N^3=0$. Maka
```math
E_A(t)=e^t\begin{bmatrix}1&2t&3t^2\\0&1&3t\\0&0&1\end{bmatrix}.
```
45. Ambil kolom ketiga, yaitu $e^t(3t^2,3t,1)^T$. Nilai awal benar dan turunan memenuhi sistem karena konstruksi.
46. $(I+tN)(I-tN)=I-t^2N^2=I$, begitu juga urutan terbalik.
47. $e^{-2t}(e_3+te_2+(t^2/2)e_1)$.
48. Semua diagonal $e^t$ sehingga determinan $e^{3t}$, sama dengan eksponensial jejak.
49. $E_A(t)=\begin{bmatrix}\cos3t&-\sin3t\\\sin3t&\cos3t\end{bmatrix}$. Turunan langsung memenuhi $E'=AE$ dan nilai awal $I$.
50. Keluaran $(2\cos3t,2\sin3t)^T$ mempunyai kuadrat panjang $4(\cos^23t+\sin^23t)=4$.
51. $e^{-t},1,e^{2t}$ semuanya positif untuk $t$ real. Diagonalisasi ortogonal membuktikan SPD.
52. $E_{A+B}(t)=I+3tA$, dan $(I+tA)(I+2tA)=I+3tA+2t^2A^2=I+3tA$.
53. $tN-t^3N^3/6$. Karena semua pangkat minimal empat nol, suku Taylor sinus berpangkat lebih tinggi akan lenyap secara aljabar; pembuktian konvergensi deret tidak diperlukan untuk polinomial ini.
54. Tulis $z=u+iv$. Maka $u'+iv'=Au+iAv$. Kesamaan bagian real memberi $u'=Au$, menggunakan bahwa $A$ real.
55. Turunkan $E_A(-t)x(t)$; hasilnya nol akibat komutasi $A$ dengan aksi. Nilai awal nol, jadi hasil kali selalu nol. Kalikan dengan $E_A(t)$ untuk menyimpulkan $x=0$.

## Evaluasi mandiri

Masing-masing soal empat poin; satu untuk formulasi, dua untuk langkah, satu kesimpulan. Target 32/40. Jika gagal soal 1–2, ulangi cakram; 3–5, iterasi; 6–7, norma; 8–10, eksponensial hingga.

1. Untuk $A=\begin{bmatrix}5&-1&2\\-1&4&0\\2&0&6\end{bmatrix}$, cari cakram dan simpulkan interval spektrum dan definiteness.
2. Buktikan bahwa bila $A$ dominan diagonal ketat, sistem $Ax=b$ mempunyai satu solusi untuk semua $b$. Jangan memakai determinan eksplisit.
3. Untuk $A=\begin{bmatrix}6&-3\\2&4\end{bmatrix}$ dan $b=(3,6)^T$, hitung dua langkah Jacobi dari nol dan estimasi a posteriori untuk langkah pertama.
4. Tentukan solusi eksak nomor 3 dan bandingkan kesalahan iterasi pertama dengan batasnya.
5. Untuk $A$ ukuran empat berentri diagonal $1$ dan entri lainnya $1/2$, buktikan SPD dan tunjukkan Jacobi divergen untuk satu kondisi awal dengan $b=0$.
6. Cari norma Frobenius, maksimum terinduksi dan satu terinduksi dari $\begin{bmatrix}1&-2&0\\3&4&-1\end{bmatrix}$. Mana yang mengukur faktor perluasan maksimum Euclid?
7. Untuk $N=\begin{bmatrix}0&3\\0&0\end{bmatrix}$, cari norma Frobenius dari $E_N(t)$ dan batas hingga dari segitiga. Periksa pada $t=0$.
8. Cari $E_J(t)$ jika $J=\begin{bmatrix}-1&2&0\\0&-1&2\\0&0&-1\end{bmatrix}$, lalu hitung keadaan awal $(1,0,2)^T$.
9. Buktikan $E_A(t)^T=E_{A^T}(t)$ tanpa deret tak hingga.
10. Untuk $A=\begin{bmatrix}2&-1\\1&2\end{bmatrix}$, cari solusi dari keadaan awal $(0,1)^T$. Verifikasi turunan kedua komponen melalui persamaan sistem.

## Pembahasan evaluasi

1. Jari-jari $3,1,2$. Interval real $[2,8]$, $[3,5]$, $[4,8]$. Spektrum terletak di $[2,8]$ karena simetri, semua eigenvalue positif. Maka SPD.
2. Setiap pusat cakram berjarak $|a_{ii}|$ dari nol, lebih besar dari jari-jari. Nol tidak termasuk gabungan cakram, sehingga bukan eigenvalue. Dengan demikian $A$ invertibel dan solusi unik $A^{-1}b$.
3. $C=\begin{bmatrix}0&1/2\\-1/2&0\end{bmatrix}$, $d=(1/2,3/2)^T$. Dua langkah:
```math
x^{(1)}=(1/2,3/2)^T,\qquad
x^{(2)}=(5/4,5/4)^T.
```
$\|\delta_1\|_\infty=3/4$ dan $q=1/2$, sehingga batas kesalahan langkah pertama $3/2$.
4. Dua persamaan setara $2x-y=1$ dan $x+2y=3$. Substitusi $y=2x-1$ menghasilkan $5x=5$, jadi $(1,1)^T$. Kesalahan iterasi pertama $(-1/2,1/2)^T$ bernorma maksimum $1/2$, dalam batas $3/2$.
5. $A=(1/2)I+(1/2)\mathbf1\mathbf1^T$ mempunyai eigenvalue $5/2$ pada $\mathbf1$ dan $1/2$ pada komplemen ortogonal. SPD. $D=I$ dan $C=I-A$ memberi eigenvalue $-3/2$ di arah $\mathbf1$. Dengan $x^{(0)}=\mathbf1$, $x^{(k)}=(-3/2)^k\mathbf1$ divergen.
6. Frobenius $\sqrt{1+4+9+16+1}=\sqrt{31}$, maksimum terinduksi $\max(3,8)=8$, satu terinduksi $\max(4,6,1)=6$. Tidak satu pun secara definisi merupakan faktor perluasan maksimum Euclid; faktor tersebut adalah $\|A\|_2$, nilai singular terbesar, yang dibatasi oleh Frobenius.
7. $E_N(t)=I+tN$ sehingga $\|E_N(t)\|_F=\sqrt{2+9t^2}\le\sqrt2+3|t|$. Saat $t=0$ kedua sisi $\sqrt2$.
8. $N=J+I$ memiliki kuadrat $4E_{13}$ dan kubik nol. Maka
```math
E_J(t)=e^{-t}\begin{bmatrix}1&2t&2t^2\\0&1&2t\\0&0&1\end{bmatrix}.
```
Keadaan $e^{-t}(1+4t^2,4t,2)^T$. Pada nol diperoleh keadaan awal. Turunan operator memenuhi sistem.
9. Turunkan $E_A(t)^T$. Karena $E_A(t)$ komutatif dengan $A$,
```math
(E_A(t)^T)'=(E_A(t)A)^T
=A^TE_A(t)^T.
```
Nilai awal identitas. Ketunggalan membuktikan kesamaan dengan $E_{A^T}(t)$.
10. Solusi $x(t)=e^{2t}(-\sin t,\cos t)^T$. Turunan komponen pertama $e^{2t}(-2\sin t-\cos t)$ sama dengan $2x_1-x_2$. Turunan komponen kedua $e^{2t}(2\cos t-\sin t)$ sama dengan $x_1+2x_2$. Keadaan awal $(0,1)^T$.

## Sumber dan batas cakupan

R5b: Philip Korman, [manuskrip lengkap resmi penulis, Lectures on Linear Algebra and its Applications](https://homepages.uc.edu/~kormanp/Text1.pdf), 20 Agustus 2023. §6.6 hlm. 248–253 (PDF 254–259) untuk cakram, dominasi, Jacobi dan keluarga latihan matriks Hilbert; §6.3 hlm. 207–213 (PDF 213–219) untuk norma, eksponensial diagonal/nilpoten, koreksi estimasi, sifat transpose dan determinan; §6.4 khusus hlm. 215–217 untuk aksi pada rantai Jordan. Konsep mode pada §6.1–6.2 dan teori Jordan pada §6.4 merupakan prasyarat/alur yang dipakai dari unit sebelumnya, bukan klaim bahwa seluruh teori sistem diferensial telah selesai.

Pembuktian, contoh matriks, eksperimen angka, kontra contoh SPD dan latihan ditulis orisinal. Cakram kompleks ditulis dengan pusat $a_{ii}$ yang dapat kompleks, dan dominasi dibedakan ketat/tidak ketat. Estimasi Frobenius yang diminta pada latihan hlm. 213 tidak benar tanpa koreksi suku identitas. Bukti konvergensi Jacobi dibangun dari radius spektral dan kontraksi; estimasi pembulatan menyatakan batas gangguan, tidak menjanjikan hilangnya semua galat.

Kita menggunakan konstruksi Jordan hingga untuk membuktikan masalah nilai awal homogen koefisien konstan, bukan mengambil bukti konvergensi deret eksponensial secara diam-diam. Deret matriks umum, analisis konvergensinya, metode sinus/eksponensial melalui deret, sistem nonhomogen dan koefisien variabel tetap menjadi materi Kalkulus II. Latihan pemrograman sumber secara eksplisit ditunda, sementara matematika algoritme dan keluarga latihan terkait sudah dipelajari.
