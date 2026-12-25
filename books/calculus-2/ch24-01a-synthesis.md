# Bab 24.1 A — Sintesis Calculus II: memilih metode dan membuktikan keberlakuan

Setelah melalui seluruh domain matematika, kita dapat membaca sebuah masalah dari lebih dari satu sudut. Satu integral dapat diselesaikan dengan substitusi atau simetri. Satu fungsi dapat dipelajari lewat turunan, deret pangkat, atau persamaan diferensial. Persoalannya bukan memilih metode yang paling terlihat canggih, melainkan metode yang sah dan menjawab pertanyaan dengan jelas.

## CII24.01 — Pemilihan teknik integral dan aplikasi

### 1. Urutan keputusan sebelum menghitung

Mulailah dengan tiga pertanyaan.

- Apakah integran kontinu pada interval tertutup, atau ada ujung tak hingga/singularitas?
- Apakah pertanyaan meminta antiturunan, integral bertanda, luas geometris, volume, atau batas galat?
- Apakah ada struktur substitusi, produk, fungsi rasional, simetri, atau deret yang benar-benar dapat digunakan?

Integral tak wajar memerlukan limit terpisah di setiap singularitas. Luas membutuhkan nilai absolut bila integran berganti tanda. Untuk perubahan variabel, syarat transformasi dan interval harus ditetapkan sebelum menghitung.

### 2. Contoh pertama: tiga cara yang tampak berbeda

Hitung

```math
I=\int_{-1}^1 \frac{x^2}{1+x^2}\,dx.
```

Integran kontinu, genap, dan rasional. Karena derajat pembilang sama dengan penyebut, pembagian polinomial adalah pilihan yang langsung:

```math
\frac{x^2}{1+x^2}=1-\frac1{1+x^2}.
```

Maka $I=2-\pi/2$. Alternatif dengan simetri: kalikan integral pada $[0,1]$ dengan dua, yang memberi jawaban sama.

Substitusi $x=\tan\theta$ juga sah, dengan $\theta\in[-\pi/4,\pi/4]$. Integrannya berubah menjadi $\tan^2\theta$, sehingga integral menjadi $\int(\sec^2\theta-1)d\theta$. Hasil yang sama tidak berarti semua strategi sama efisien. Pembagian polinomial lebih sederhana di sini.

Jika pembaca mencoba deret geometri $1/(1+x^2)=\sum(-1)^n x^{2n}$, ada masalah di $x=\pm1$: suku tidak menuju nol. Integrasi termwise pada $[-r,r]$ untuk $r\lt 1$ sah oleh konvergensi seragam. Untuk mencapai ujung, diperlukan argumentasi tambahan, misalnya identitas sisa geometri yang diintegralkan. Jangan hanya mengutip konvergensi di interior sebagai jaminan pada interval tertutup yang lebih besar.

### 3. Contoh kedua: integral tak wajar dan simetri semu

Pertimbangkan

```math
\int_{-1}^1\frac{dx}{x}.
```

Integran ganjil, tetapi tidak kontinu atau terdefinisi di nol. Bagian negatif $\int_{-1}^{-\varepsilon}dx/x=\log\varepsilon\to-\infty$, sedangkan bagian positif $\int_{\delta}^1dx/x=-\log\delta\to+\infty$. Integral tak wajar biasa tidak ada.

Jika kedua cutoff dipilih sama, $\varepsilon=\delta$, jumlah terbatasnya nol. Ini disebut nilai utama Cauchy dalam konteks cutoff simetris, bukan integral tak wajar biasa. Di sini epistemologi berarti mengidentifikasi **definisi yang berbeda** sebelum memperlakukan nilai nol sebagai hasil.

### 4. Contoh ketiga: volume dan perubahan koordinat

Daerah bidang $0\le x\le1$, $0\le y\le x$ diputar terhadap sumbu vertikal. Jalur shell memakai radius $x$ dan tinggi $x$:

```math
V=2\pi\int_0^1x^2\,dx=\frac{2\pi}{3}.
```

Jalur washer: pada tinggi $0\le y\le1$, bagian radial dari $y$ hingga 1. Maka

```math
V=\pi\int_0^1(1-y^2)\,dy=\frac{2\pi}{3}.
```

Jalur integral tiga variabel dalam koordinat silindris:

```math
V=\int_0^{2\pi}\int_0^1\int_0^r r\,dz\,dr\,d\theta
=\frac{2\pi}{3}.
```

Tiga deskripsi mewakili himpunan ruang yang sama. Kesetaraan hasil didasarkan pada perubahan urutan dan koordinat yang memenuhi hipotesis, bukan kebetulan numerik. Jacobian radial $r$ sangat penting; menghilangkannya mengubah ukuran volume.

### 5. Contoh keempat: aproksimasi dengan batas galat

Untuk menduga $\log(1+x)$ pada $0\le x\le1/2$, gunakan polinomial

```math
P_3(x)=x-\frac{x^2}{2}+\frac{x^3}{3}.
```

Dari identitas geometri berhingga, integrasi memberi

```math
\log(1+x)-P_3(x)=-\int_0^x \frac{t^3}{1+t}\,dt.
```

Maka galat antara $-x^4/4$ dan nol. Untuk $x=1/2$, batas absolut paling besar $1/64$. Ini hasil matematis yang terjamin, bukan perbandingan dengan angka kalkulator.

Bila menggunakan aturan trapezoid untuk integral $1/(1+x)$ pada $[0,1/2]$, galat standar bergantung pada batas turunan kedua dan jumlah subinterval. Kedua metode memiliki hipotesis berbeda. Pilih sesuai struktur yang tersedia: sisa Taylor dapat sangat sederhana bila integran memiliki identitas geometri; aturan quadrature dapat berlaku lebih umum jika hanya tersedia bound turunan.

## CII24.02 — Sintesis deret, fungsi analitik, kalkulus multivariabel dan sistem

### 1. Dari deret formal ke fungsi

Deret formal mengatur koefisien menurut pangkat tanpa memerlukan nilai variabel tertentu. Deret konvergen memberikan fungsi pada himpunan yang memiliki radius konvergensi. Ia analitik di interior; pada titik batas, konvergensi dan diferensiasi harus diperiksa terpisah.

Contoh:

```math
G(z)=\sum_{n=0}^\infty z^n=\frac1{1-z},\qquad |z|\lt 1.
```

Secara formal, perkalian $(1-z)G=1$ sah karena tiap koefisien ditentukan oleh sejumlah suku berhingga. Sebagai identitas fungsi, deret kiri tidak terdefinisi melalui jumlah biasa untuk $|z|\ge1$, walaupun fungsi rasional kanan terdefinisi di banyak titik tersebut.

Diferensiasi pada interior memberi

```math
G'(z)=\sum_{n=1}^\infty nz^{n-1}=\frac1{(1-z)^2}.
```

Kita menggunakan konvergensi seragam lokal deret turunan, bukan dugaan bahwa setiap limit dapat diturunkan.

### 2. Fungsi halus belum tentu analitik

Definisikan $f(x)=e^{-1/x^2}$ jika $x\ne0$ dan $f(0)=0$. Pembahasan CII11 membuktikan bahwa setiap turunan di origin nol walau fungsi positif di luar origin. Deret Taylor di origin identik nol.

Hal ini menunjukkan bahwa "semua turunan ada" tidak menjamin fungsi sama dengan deret Taylor. Pada analisis kompleks, fungsi yang diberikan oleh deret pangkat pada disk pasti analitik. Teorema yang lebih luas tentang semua fungsi holomorfik memerlukan pengembangan teori kompleks lebih lanjut yang bukan bagian pembuktian domain ini. Kita tidak menerapkan teorema yang belum dibuktikan secara sembunyi-sembunyi.

### 3. Deret menyelesaikan sistem diferensial

Ambil matriks

```math
A=\begin{pmatrix}0&-1\\1&0\end{pmatrix}.
```

Karena $A^2=-I$, deret eksponensial dapat dipisah menurut pangkat genap dan ganjil:

```math
e^{tA}=I\cos t+A\sin t.
```

Solusi $x'=Ax$ dengan data $x(0)=x_0$ adalah $e^{tA}x_0$; verifikasi dengan turunan dan data awal. Matriks $A$ skew-symmetric, maka $e^{tA}$ ortogonal dan norma solusi konstan. Ini hubungan antara deret pangkat, Linear Algebra, dan persamaan diferensial.

Bila tambahkan forcing konstan $b$, solusi tidak diperoleh dengan mengganti $x_0$ secara sewenang-wenang. Variasi parameter memberi

```math
x(t)=e^{tA}x_0+\int_0^t e^{(t-s)A}b\,ds.
```

Jika $b=(1,0)^T$ dan $x_0=0$, integral langsung menghasilkan $x(t)=(\sin t,1-\cos t)^T$. Norma tidak lagi harus konstan. Identitas pairing/energi bergantung struktur persamaan, bukan sekadar terdapat matriks rotasi dalam bagian homogen.

### 4. Dari Hessian ke optimasi dengan kendala

Pertimbangkan bentuk kuadrat

```math
f(x,y)=x^2+2xy+3y^2.
```

Hessian adalah $H=2\begin{pmatrix}1&1\\1&3\end{pmatrix}$, positif definit. Tanpa kendala, minimum global nol hanya di origin.

Tambahkan kendala lingkaran $x^2+y^2=1$. Kini origin tidak layak. Minimum dan maksimum di lingkaran adalah nilai eigen terkecil dan terbesar dari matriks bentuk kuadrat $B=H/2$. Polinomial karakteristik $B$ ialah $\lambda^2-4\lambda+2$; solusi $2\pm\sqrt2$. Karena $B$ simetris, eigenvector unit yang bersesuaian tercapai di lingkaran.

Bukti bisa memakai Lagrange: $\nabla f=2Bx$ dan $\nabla g=2x$ berbeda arah hanya jika $Bx=\lambda x$. Karena lingkaran kompak, ekstrem ada, dan gradien kendala bukan nol. Perspektif lain ialah Rayleigh quotient dari Linear Algebra. Keduanya memakai hipotesis yang sama secara berbeda.

### 5. Gaussian, Gamma dan transformasi bidang

Integral Gaussian tidak mempunyai antiturunan elementer sederhana, tetapi integral pada seluruh garis dapat dihitung dengan menguadratkan integral berhingga dan membandingkan disk dengan persegi:

```math
\int_{-\infty}^{\infty}e^{-ax^2}\,dx=\sqrt{\frac{\pi}{a}},\quad a\gt 0.
```

Setelah transformasi $u=\sqrt a\,x$, persoalan menjadi kasus $a=1$. Pada bidang, jika $B$ simetris positif definit, ortogonalisasi menghasilkan nilai eigen positif $\lambda_1,\lambda_2$. Transformasi linear bergabung dengan hasil Gaussian untuk memberi

```math
\iint_{\mathbb R^2}e^{-x^TBx}\,dx=\frac{\pi}{\sqrt{\det B}}.
```

Kita menggunakan integran positif dan exhaustion yang tepat, bukan pertukaran integral tak wajar secara sembarang. Jika $B$ punya eigenvalue nol, integral tak terbatas sepanjang arah tersebut. Jika eigenvalue negatif, integran tumbuh sepanjang arah itu. Positif definit adalah syarat yang bermakna, bukan formalitas.

## Latihan integratif

**1.** Hitung $\int_{-2}^2 x^4/(1+x^2)\,dx$ dengan pembagian polinomial dan simetri.

**2.** Hitung $\int_0^1 x^3e^{x^4}\,dx$; jelaskan mengapa integrasi parsial bukan pilihan paling sederhana.

**3.** Tentukan konvergensi $\int_{-1}^1 1/x^2\,dx$. Apakah cutoff simetris menolong?

**4.** Daerah $0\le y\le x^2$ untuk $0\le x\le1$ diputar terhadap sumbu vertikal. Hitung volume dengan shell.

**5.** Ulangi soal 4 memakai washer.

**6.** Gunakan sisa geometri untuk membatasi galat aproksimasi $\arctan(1/2)\approx1/2-(1/2)^3/3$.

**7.** Tentukan domain deret biasa $\sum_{n=0}^\infty (2z)^n$. Bandingkan domain fungsi rasional $1/(1-2z)$.

**8.** Buktikan pertukaran turunan untuk deret soal 7 pada disk $|z|\le1/4$ melalui majoran.

**9.** Jika $A^2=-4I$, nyatakan $e^{tA}$ dalam fungsi sinus dan kosinus.

**10.** Untuk $A=\begin{pmatrix}0&-2\\2&0\end{pmatrix}$ dan $x(0)=(3,0)^T$, hitung solusi dan norma.

**11.** Tentukan minimum dan maksimum $x^2+2y^2$ dengan kendala $x^2+y^2=1$.

**12.** Hitung integral Gaussian bidang untuk $B=\operatorname{diag}(2,8)$.

**13.** Jelaskan mengapa $\iint_{\mathbb R^2} e^{-x^2+y^2}\,dx\,dy$ tidak berhingga sebagai integral positif.

**14.** Simpan definisi $f$ halus tetapi flat di origin dari bagian 2. Apa kesalahan klaim bahwa deret Taylor menentukan setiap fungsi halus?

**15.** Jika $A(t)$ tidak konstan, apakah $e^{tA(t)}$ selalu fundamental? Beri contoh skalar.

**16.** Nyatakan hipotesis yang mengizinkan pertukaran limit dan integral pada interval tertutup.

## Pembahasan latihan

**1.** Pembagian memberi $x^2-1+1/(1+x^2)$. Integral pada $[-2,2]$ ialah $16/3-4+2\arctan2=4/3+2\arctan2$.

**2.** Substitusi $u=x^4$ memberi $du=4x^3dx$, sehingga integral $(e-1)/4$. Integrasi parsial tidak memanfaatkan struktur rantai sesederhana ini.

**3.** Divergen, sebab pada $[\varepsilon,1]$, integral $1/\varepsilon-1\to\infty$. Cutoff simetris menggandakan divergensi positif; tidak menghasilkan nilai berhingga.

**4.** $V=2\pi\int_0^1x\cdot x^2dx=\pi/2$.

**5.** Untuk $y\in[0,1]$, radius dalam $\sqrt y$ dan radius luar 1. Maka $V=\pi\int_0^1(1-y)dy=\pi/2$.

**6.** Integrasi identitas $1/(1+t^2)=1-t^2+t^4/(1+t^2)$ memberi galat nonnegatif dan paling besar $\int_0^{1/2}t^4dt=1/160$.

**7.** Deret konvergen untuk $|z|\lt 1/2$, sedangkan fungsi rasional terdefinisi di semua $\mathbb C$ kecuali $z=1/2$.

**8.** Deret turunan memiliki suku $n2^nz^{n-1}$. Pada disk $|z|\le1/4$, modulus paling besar $4n(1/2)^n$. Deret mayoran konvergen, sehingga turunan termwise sah.

**9.** Pisahkan genap dan ganjil: $e^{tA}=I\cos2t+(A/2)\sin2t$.

**10.** $x(t)=(3\cos2t,3\sin2t)^T$; norma 3.

**11.** Matriks diagonal mempunyai nilai eigen 1 dan 2. Minimum 1 di $(\pm1,0)$, maksimum 2 di $(0,\pm1)$.

**12.** Determinan $16$, jadi hasil $\pi/4$.

**13.** Pada strip $|x|\le1$, integran $\ge e^{-1} e^{y^2}\ge e^{-1}$. Integrasi atas strip tak terbatas memberi divergensi positif.

**14.** Taylor hanya mencatat turunan di satu titik; tanpa analitik atau kontrol sisa, fungsi dapat berbeda dari deret Taylor walaupun semua koefisien ada.

**15.** Tidak. Untuk $a(t)=t$, solusi ternormalisasi $x(0)=1$ ialah $e^{t^2/2}$, bukan $e^{t^2}$.

**16.** Salah satu syarat cukup: fungsi-fungsi Riemann-integrable pada interval tertutup konvergen seragam menuju fungsi $f$. Integrabilitas limit dan ketaksamaan bound sup mengizinkan pertukaran.

## Rujukan dan penggunaan

Seluruh bab mengintegrasikan materi yang telah dibaca dan ditulis di CII01–23, berdasarkan Zegarelli Ch1–17 hlm.11–352, Spivak Ch19–30 hlm.363–606 dan Ch16–17 hlm.324–338, Thompson–Gardner XX–XXIII hlm.227–275, Korman §§6.1–7.6 hlm.192–296, dan Courant–Robbins VIII Supplement hlm.462–486. Contoh dan soal dibuat orisinal. Sumber memberi dasar konsep; metode tidak dipaksakan bila alternatif yang lebih sederhana tersedia.
