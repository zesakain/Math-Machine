# Bab 3.1 B — Integral siklik, rekursi, fungsi invers, dan osilasi

Pada bagian sebelumnya kita telah mempelajari rumus integrasi parsial. Sekarang kita ingin mengetahui apa yang terjadi jika integrasi parsial tidak selesai dalam satu langkah.

Ada tiga kemungkinan yang akan kita jumpai:

- Integral kembali ke dirinya sendiri, sehingga kita memperoleh persamaan untuk integral yang belum diketahui.
- Integral baru mempunyai parameter bilangan bulat yang lebih kecil, sehingga langkah dapat diulang hingga persoalan dasar.
- Integrasi parsial tidak dipakai untuk mencari antiturunan, tetapi untuk membuktikan sebuah batas atau limit.

## Integral siklik dan penetapan konstanta (CII03.05)

Kata *siklik* berasal dari bahasa Yunani *kyklos*, lingkaran. Dalam persoalan integral, siklus berarti setelah beberapa langkah kita kembali menemukan integran awal.

Kita akan menghitung

```math
\int e^{pt}\sin(kt)\,dt,
\qquad
\int e^{pt}\cos(kt)\,dt,
```

dengan $p,k$ konstanta real. Huruf $t$ adalah variabel integrasi.

Dua bentuk ini berkaitan karena turunan sinus menghasilkan kosinus dan turunan kosinus menghasilkan negatif sinus. Eksponensial juga mempertahankan bentuknya ketika diturunkan.

### Mengapa konstanta tidak boleh diperlakukan sembarang?

Sebelum memulai, perhatikan bahwa $\int e^{pt}\sin(kt)\,dt$ adalah keluarga antiturunan, bukan satu bilangan atau satu fungsi yang telah dipilih.

Kita boleh memilih satu antiturunan tertentu. Namun jika simbol integral yang sama muncul dua kali dalam persamaan aljabar, kita harus pastikan keduanya menunjuk pada antiturunan yang sama.

Cara yang paling aman adalah menetapkan batas awal $t_0$. Definisikan

```math
S(t)=\int_{t_0}^{t}e^{ps}\sin(ks)\,ds,
\qquad
Q(t)=\int_{t_0}^{t}e^{ps}\cos(ks)\,ds.
```

Huruf $s$ adalah variabel boneka: tidak muncul sebagai variabel bebas dalam hasil akhir.

Secara otomatis $S(t_0)=Q(t_0)=0$. Tidak ada lagi konstanta yang perlu ditebak.

### Menurunkan pasangan rumus umum

Asumsikan dahulu $k\ne0$. Integrasikan sinus sebagai bagian $dv$ dan turunkan eksponensial sebagai bagian $u$.

```math
S(t)=\left[-\frac{e^{ps}\cos(ks)}k\right]_{t_0}^{t}
+\frac pk Q(t).
```

Lakukan hal serupa untuk kosinus.

```math
Q(t)=\left[\frac{e^{ps}\sin(ks)}k\right]_{t_0}^{t}
-\frac pk S(t).
```

Definisikan nama pendek untuk kedua suku batas.

```math
A=\left[-\frac{e^{ps}\cos(ks)}k\right]_{t_0}^{t},
\qquad
B=\left[\frac{e^{ps}\sin(ks)}k\right]_{t_0}^{t}.
```

Kita sekarang memperoleh sistem dua persamaan.

```math
S=A+\frac pk Q,\qquad Q=B-\frac pk S.
```

Masukkan persamaan kedua ke persamaan pertama.

```math
\begin{aligned}
S&=A+\frac pk\left(B-\frac pkS\right),\\
\left(1+\frac{p^2}{k^2}\right)S&=A+\frac pk B.
\end{aligned}
```

Karena $1+p^2/k^2\gt 0$, pembagian sah. Setelah memasukkan kembali $A$ dan $B$, diperoleh

```math
S(t)=\left[\frac{e^{ps}(p\sin(ks)-k\cos(ks))}{p^2+k^2}\right]_{t_0}^{t}.
```

Demikian pula,

```math
Q(t)=\left[\frac{e^{ps}(p\cos(ks)+k\sin(ks))}{p^2+k^2}\right]_{t_0}^{t}.
```

Oleh karena itu, untuk $p^2+k^2\gt 0$, kita mempunyai dua antiturunan berikut.

```math
\begin{aligned}
\int e^{pt}\sin(kt)\,dt
&=\frac{e^{pt}}{p^2+k^2}(p\sin(kt)-k\cos(kt))+C_1,\\
\int e^{pt}\cos(kt)\,dt
&=\frac{e^{pt}}{p^2+k^2}(p\cos(kt)+k\sin(kt))+C_2.
\end{aligned}
```

### Kasus parameter nol

Derivasi dengan pembagi $k$ tadi membutuhkan $k\ne0$. Tetapi rumus terakhir juga sah jika $k=0$, $p\ne0$, sebab dapat diperiksa langsung.

- Jika $k=0$, sinus identik nol, sedangkan kosinus identik satu. Integral pertama konstan; integral kedua $e^{pt}/p+C$ jika $p\ne0$.
- Jika $p=0$, $k\ne0$, hasilnya $-\cos(kt)/k+C$ dan $\sin(kt)/k+C$.
- Jika $p=k=0$, penyebut pada rumus umum nol. Integral pertama $C$, integral kedua $t+C$.

Tidak boleh memakai rumus yang penyebutnya nol hanya karena bentuk integrannya mudah.

### Contoh 1: periksa tanda sebelum menghafal

Hitung $\int e^{2x}\sin(3x)\,dx$.

Dari rumus, $p=2$, $k=3$.

```math
F(x)=\frac{e^{2x}}{13}(2\sin(3x)-3\cos(3x)).
```

Turunkan kedua faktor dengan aturan hasil kali.

```math
\begin{aligned}
F'(x)
&=\frac{e^{2x}}{13}\bigl(4\sin(3x)-6\cos(3x)
+6\cos(3x)+9\sin(3x)\bigr)\\
&=e^{2x}\sin(3x).
\end{aligned}
```

Suku kosinus di tengah saling membatalkan. Pemeriksaan ini membantu kita memahami mengapa tanda minus pada rumus sinus sangat penting.

### Contoh 2: tetap gunakan batas awal

Hitung $\int_0^{\pi/2} e^{-x}\cos(2x)\,dx$.

```math
\begin{aligned}
\int_0^{\pi/2}e^{-x}\cos(2x)\,dx
&=\left[\frac{e^{-x}(-\cos(2x)+2\sin(2x))}{5}\right]_0^{\pi/2}\\
&=\frac{e^{-\pi/2}+1}{5}.
\end{aligned}
```

Dua suku ujung sama pentingnya. Menghilangkan nilai di nol mengubah integral tentu menjadi besaran yang salah.

### Menemukan rumus melalui koefisien yang belum diketahui

Ada cara lain yang berguna jika kita sudah mengenal ruang vektor. Turunan fungsi berbentuk

```math
e^{px}(a\sin(kx)+b\cos(kx))
```

masih berada dalam bentang dua fungsi tersebut.

Dengan aturan hasil kali, turunannya adalah

```math
e^{px}\big((pa-kb)\sin(kx)+(ka+pb)\cos(kx)\big).
```

Jika kita ingin antiturunan dari $e^{px}\sin(kx)$, cukup menyelesaikan sistem

```math
pa-kb=1,\qquad ka+pb=0.
```

Determinan matriksnya adalah $p^2+k^2$. Selama tidak nol, sistem memiliki solusi unik $a=p/(p^2+k^2)$ dan $b=-k/(p^2+k^2)$.

Ini bukan teknik baru yang terpisah. Ia mengungkapkan struktur yang sama dengan integrasi parsial siklik: turunan bekerja sebagai transformasi linear dua dimensi.

## Rumus reduksi dan antiturunan berulang (CII03.06)

Kata *reduksi* berasal dari Latin *reducere*, membawa kembali. Dalam kalkulus, kita membawa persoalan integral dengan indeks besar ke persoalan indeks lebih kecil.

### Pangkat polinomial dikali eksponensial

Definisikan $I_n(x)=\int_0^x t^n e^{at}\,dt$ untuk bilangan bulat $n\ge0$.

Jika $a\ne0$ dan $n\ge1$, integrasi parsial dengan $u=t^n$ memberi

```math
I_n(x)=\frac{x^ne^{ax}}a-\frac na I_{n-1}(x).
```

Suku batas di nol adalah nol karena $n\ge1$. Untuk indeks dasar, hitung terpisah:

```math
I_0(x)=\frac{e^{ax}-1}a.
```

Kita tidak mengganti $n=0$ ke suku batas tadi dengan asumsi keliru bahwa $0^0=0$.

Jika $a=0$, kita tidak membagi dengan $a$: $I_n(x)=x^{n+1}/(n+1)$.

Untuk menemukan satu antiturunan tanpa batas tertentu, rumus berulang memberikan

```math
\int x^n e^{ax}\,dx=
e^{ax}\sum_{j=0}^n
\frac{(-1)^j n!}{(n-j)!\,a^{j+1}}x^{n-j}+C.
```

Pembuktiannya melalui induksi. Basis $n=0$ jelas. Langkah induksi memasukkan rumus derajat $n-1$ ke identitas parsial; perkalian $-n/a$ membawa koefisien $(n-1)!$ menjadi $-n!$ dan menambahkan satu pangkat penyebut $a$. Indeks $j=0$ berasal dari suku $x^ne^{ax}/a$.

Contoh $n=2$, $a=2$:

```math
\int x^2e^{2x}\,dx=e^{2x}
\left(\frac{x^2}{2}-\frac x2+\frac14\right)+C.
```

Periksa dengan mendiferensialkan fungsi di kanan. Suku derajat satu dan konstanta dari dua bagian aturan hasil kali saling membatalkan.

### Pangkat logaritma

Untuk $x\gt 0$ definisikan $L_n(x)=\int_1^x(\ln t)^n\,dt$, dengan $n\ge0$ bilangan bulat.

Pilih $u=(\ln t)^n$ dan $dv=dt$. Untuk $n\ge1$, $du=n(\ln t)^{n-1}dt/t$ dan $v=t$.

```math
L_n(x)=x(\ln x)^n-nL_{n-1}(x),
\qquad L_0(x)=x-1.
```

Perhatikan bahwa $(\ln1)^n=0$ hanya untuk $n\ge1$.

Untuk $n=3$, rumus memberi

```math
\int (\ln x)^3\,dx=
x\big((\ln x)^3-3(\ln x)^2+6\ln x-6\big)+C.
```

Kita juga dapat mengembangkan bentuk umum untuk $x^q(\ln x)^n$ jika $q\ne-1$.

```math
\int x^q(\ln x)^n\,dx=
\frac{x^{q+1}(\ln x)^n}{q+1}
-\frac n{q+1}\int x^q(\ln x)^{n-1}\,dx.
```

Syarat $x\gt 0$ menghindari persoalan pangkat real dan logaritma. Kasus $q=-1$ berbeda: substitusi $u=\ln x$ memberi langsung $(\ln x)^{n+1}/(n+1)+C$.

### Antiturunan berulang: satu integral menggantikan banyak lapisan

Ambil fungsi kontinu $f$ pada interval $[a,b]$. Definisikan $P_1(x)=\int_a^x f(t)\,dt$ dan

```math
P_{m+1}(x)=\int_a^x P_m(t)\,dt.
```

Fungsi $P_m$ adalah antiturunan berulang dengan kondisi awal nol. Setiap integrasi tambahan menambahkan sebuah lapisan.

Akan kita buktikan bahwa untuk setiap bilangan bulat $m\ge1$,

```math
P_m(x)=\frac1{(m-1)!}\int_a^x (x-t)^{m-1}f(t)\,dt.
```

Jika $m=1$, rumus ini hanya mengulang definisi.

Untuk $m\ge1$, definisikan suatu calon antiturunan berikutnya:

```math
R(x)=\frac1{m!}\int_a^x (x-t)^m f(t)\,dt.
```

Asumsikan rumus $P_m$ sudah benar. Turunkan $R$ terhadap $x$. Suku batas atas adalah nol karena $(x-x)^m=0$.

```math
R'(x)=\frac1{(m-1)!}\int_a^x(x-t)^{m-1}f(t)\,dt=P_m(x).
```

Kita boleh menurunkan terhadap parameter di integral ini tanpa menggunakan teori lanjutan: $(x-t)^m$ adalah polinomial berhingga dalam $x,t$; ekspansi binomial mengubah $R$ menjadi jumlah berhingga dari hasil kali pangkat $x$ dengan integral $\int_a^x t^j f(t)\,dt$. Aturan hasil kali dan Teorema Dasar Kalkulus memberi persis turunan di atas.

Karena $R(a)=P_{m+1}(a)=0$, kedua fungsi dengan turunan sama tersebut identik.

Ini menyelesaikan induksi.

Ada pula bukti langsung melalui integrasi parsial. Jika $m\ge2$, ambil $u=(x-t)^{m-1}$ dan $dv=f(t)\,dt$, sehingga $v=P_1(t)$. Suku batas nol: di $t=a$ berlaku $P_1(a)=0$, sedangkan di $t=x$ berlaku $(x-x)^{m-1}=0$.

```math
\int_a^x (x-t)^{m-1}f(t)\,dt
=(m-1)\int_a^x (x-t)^{m-2}P_1(t)\,dt.
```

Ulangi langkah tersebut dengan antiturunan $P_2,P_3,\dots$. Setiap kali, eksponen kernel turun satu dan faktor di depan bertambah. Sesudah $m-1$ langkah, integral sisa menjadi

```math
(m-1)!\int_a^x P_{m-1}(t)\,dt=(m-1)!\,P_m(x).
```

Pembagian oleh $(m-1)!$ memberikan rumus yang sama. Hal ini juga menunjukkan secara langsung mengapa setiap kondisi awal nol diperlukan.

### Makna kernel

Faktor

```math
\frac{(x-t)^{m-1}}{(m-1)!}
```

disebut **kernel**, dari gagasan biji atau inti. Ia menentukan bobot setiap nilai lama $f(t)$ terhadap hasil baru $P_m(x)$.

Untuk $m=2$,

```math
P_2(x)=\int_a^x(x-t)f(t)\,dt.
```

Maknanya: makin jauh waktu $t$ dari $x$, makin besar bobotnya, jika $x\ge t$.

Pada $a=0$, bentuk ini merupakan konvolusi satu sisi antara $f$ dan kernel pangkat yang didefinisikan untuk selang waktu nonnegatif. Kata *konvolusi* terkait Latin *convolvere*, menggulung bersama. Di sini tidak ada asumsi bahwa integral di seluruh garis real ada; kita hanya bekerja pada interval berhingga.

Contoh $f(t)=2$, $a=0$. Untuk $m=3$,

```math
P_3(x)=\frac12\int_0^x2(x-t)^2\,dt=\frac{x^3}{3}.
```

Tiga kali menurunkan hasil memberi 2. Nilai fungsi dan dua turunan pertamanya di nol adalah nol.

Jika kondisi awal bukan nol, tambahkan polinomial derajat paling tinggi $m-1$ yang sesuai:

```math
y(x)=\sum_{j=0}^{m-1}
\frac{c_j(x-a)^j}{j!}+P_m(x).
```

Fungsi ini memenuhi $y^{(m)}=f$ dan $y^{(j)}(a)=c_j$ untuk $j=0,\dots,m-1$. Ini merupakan jembatan dasar menuju persamaan diferensial.

## Integral suatu fungsi invers (CII03.07)

Kita sudah tahu bagaimana mengambil turunan invers. Sekarang kita ingin mencari antiturunan invers tanpa harus menyelesaikan integral baru dari nol.

### Rumus dan bukti

Misalkan $f:I\to J$ terdiferensialkan kontinu, satu-ke-satu, dengan $f'(x)\ne0$. Misalkan $F'=f$ pada $I$, dan $h=f^{-1}$ pada $J$.

Integrasi parsial untuk $\int h(y)\,dy$ memberi

```math
\int h(y)\,dy=yh(y)-\int yh'(y)\,dy.
```

Karena $y=f(h(y))$,

```math
\frac{d}{dy}F(h(y))=f(h(y))h'(y)=yh'(y).
```

Jadi

```math
\boxed{\int f^{-1}(y)\,dy
=yf^{-1}(y)-F(f^{-1}(y))+C}.
```

Untuk membuktikan rumus, kita sebenarnya dapat langsung mendiferensialkan sisi kanan. Kedua suku yang mengandung $h'(y)$ akan saling membatalkan.

### Contoh 3: invers dari eksponensial

Ambil $f(x)=e^x$ dan $F(x)=e^x$. Inversnya $h(y)=\ln y$ pada $y\gt 0$.

```math
\int\ln y\,dy=y\ln y-y+C.
```

Rumus ini sesuai hasil integrasi parsial langsung. Tetapi kali ini kita memperolehnya hanya dari antiturunan eksponensial.

### Contoh 4: invers dari fungsi naik dengan titik khusus

Pilih $f(x)=x^3$ pada $x\gt 0$ terlebih dahulu. Antiturunannya $F(x)=x^4/4$, dan $h(y)=y^{1/3}$.

```math
\int y^{1/3}dy
=y\cdot y^{1/3}-\frac14(y^{1/3})^4+C
=\frac34 y^{4/3}+C.
```

Hasil terakhir juga terdiferensialkan di nol dan benar untuk semua real jika pangkat pecahan dipahami melalui akar pangkat tiga. Namun perluasan itu dibuktikan dengan pemeriksaan langsung, bukan dengan diam-diam menerapkan hipotesis $f'(0)\ne0$ yang sebenarnya salah.

### Contoh 5: memilih cabang arctan

Ambil $f(x)=\tan x$ untuk $-\pi/2\lt x\lt \pi/2$. Pada interval tersebut, $F(x)=-\ln(\cos x)$.

Maka inversnya $\arctan y$, dan

```math
\begin{aligned}
\int\arctan y\,dy
&=y\arctan y+\ln(\cos(\arctan y))+C\\
&=y\arctan y-\frac12\ln(1+y^2)+C.
\end{aligned}
```

Tanda pada kosinus benar karena cabang utama arctan berada di interval dengan kosinus positif.

### Contoh 6: fungsi menurun juga memiliki invers

Ambil $f(x)=\cos x$ pada $0\lt x\lt \pi$. Di sini $F(x)=\sin x$ dan $h(y)=\arccos y$ pada $-1\lt y\lt 1$.

```math
\int\arccos y\,dy
=y\arccos y-\sqrt{1-y^2}+C.
```

Tanda minus berasal dari suku $-F(h(y))$. Walaupun invers menurun, bukti kita tetap berlaku.

### Hubungan luas dalam persegi panjang

Untuk $f$ kontinu dan naik ketat pada $[a,b]$, ambil $h=f^{-1}$. Jika $f$ memenuhi hipotesis diferensiabilitas sebelumnya,

```math
\int_a^b f(x)\,dx
+\int_{f(a)}^{f(b)}h(y)\,dy
=bf(b)-af(a).
```

Bukti cukup mengevaluasi rumus invers pada kedua batas dan menggunakan $h(f(a))=a$, $h(f(b))=b$.

Jika $a=0$, $f(0)=0$, $b\gt 0$, kedua integral menghitung dua bagian sebuah persegi panjang dengan sisi $b$ dan $f(b)$.

Misalnya $f(x)=x^2$ pada $[0,3]$, sehingga $h(y)=\sqrt y$. Perluasan ke ujung nol dapat diperoleh dengan kontinuitas dan limit.

```math
\int_0^3x^2dx+\int_0^9\sqrt y\,dy=9+18=27.
```

Untuk fungsi menurun, rumus berarah tetap benar, tetapi integral kedua memiliki batas yang terbalik. Interpretasi geometris sebagai penjumlahan dua luas positif harus disesuaikan. Integral bertanda bukan otomatis luas geometris.

## Lemma Riemann–Lebesgue dan pembatalan osilasi (CII03.08)

Sampai sekarang integrasi parsial dipakai untuk mencari nilai integral. Sekarang kita akan memakainya untuk membuktikan bahwa suatu integral menjadi kecil tanpa perlu menghitung nilainya secara persis.

Kata *osilasi* berasal dari Latin *oscillare*, berayun. Fungsi $\sin(\lambda x)$ dan $\cos(\lambda x)$ berayun semakin cepat ketika $|\lambda|$ membesar.

Pertanyaan kita: jika $f$ adalah fungsi tetap pada interval tertutup berhingga $[a,b]$, apakah nilai berikut menjadi kecil?

```math
\int_a^b f(x)\sin(\lambda x)\,dx.
```

Jawabannya ya, untuk fungsi Riemann-integrabel. Inilah bentuk satu dimensi dari **Lemma Riemann–Lebesgue**.

*Lemma* berasal dari bahasa Yunani *lēmma*, sesuatu yang diambil sebagai langkah bantu. Nama tersebut tidak berarti proposisinya tidak penting. Hasil ini menghubungkan integral dengan perilaku frekuensi tinggi.

### Bukti untuk fungsi dengan turunan kontinu

Asumsikan $f\in C^1([a,b])$. Notasi ini berarti $f$ dan turunannya kontinu pada interval.

Dengan $\lambda\ne0$, integrasi parsial memberikan

```math
\begin{aligned}
\int_a^b f(x)\sin(\lambda x)dx
&=\left[-\frac{f(x)\cos(\lambda x)}{\lambda}\right]_a^b\\
&\quad+\frac1{\lambda}\int_a^b f'(x)\cos(\lambda x)dx.
\end{aligned}
```

Karena nilai mutlak sinus dan kosinus tidak melebihi satu,

```math
\left|\int_a^b f(x)\sin(\lambda x)dx\right|
\le
\frac{|f(a)|+|f(b)|+\int_a^b|f'(x)|dx}{|\lambda|}.
```

Pembilang merupakan suatu konstanta berhingga yang tidak bergantung pada $\lambda$.

Akibatnya, integral menuju nol ketika $|\lambda|\to\infty$.

Untuk kosinus, langkahnya sama dengan $v=\sin(\lambda x)/\lambda$. Batas atas yang sama berlaku.

### Fungsi kontinu tanpa turunan

Kita tidak boleh memaksakan integrasi parsial jika turunan $f$ tidak ada. Misalnya $f(x)=|x|$ tidak terdiferensialkan di nol, tetapi tetap kontinu.

Gunakan **fungsi tangga**: fungsi yang bernilai konstan pada masing-masing potongan interval dari suatu partisi berhingga. Nilainya di titik batas tidak berpengaruh pada integral Riemann.

Untuk fungsi tangga $s$ dengan nilai $c_j$ pada $[x_{j-1},x_j]$, berlaku

```math
\int_a^b s(x)\sin(\lambda x)dx
=\sum_{j=1}^N
c_j\frac{\cos(\lambda x_{j-1})-\cos(\lambda x_j)}{\lambda}.
```

Karena hanya terdapat $N$ suku,

```math
\left|\int_a^b s(x)\sin(\lambda x)dx\right|
\le\frac{2\sum_{j=1}^N |c_j|}{|\lambda|}.
```

Jadi limitnya nol untuk setiap fungsi tangga tetap.

Sekarang ambil $\varepsilon\gt 0$. Jika $a=b$, hasil jelas nol, sehingga asumsikan $a\lt b$.

Kontinuitas seragam $f$ pada interval tertutup memungkinkan kita memilih suatu partisi dan fungsi tangga $s$ sehingga

```math
|f(x)-s(x)|\le\frac{\varepsilon}{2(b-a)}
```

pada seluruh interval.

Maka, untuk setiap $\lambda$,

```math
\left|\int_a^b (f(x)-s(x))\sin(\lambda x)\,dx\right|
\le\frac{\varepsilon}{2}.
```

Untuk fungsi tangga yang sudah dipilih, ambil $|\lambda|$ cukup besar sehingga

```math
\left|\int_a^b s(x)\sin(\lambda x)dx\right|
\lt \frac{\varepsilon}{2}.
```

Dengan menjumlahkan kedua perkiraan, nilai mutlak integral untuk $f$ lebih kecil daripada $\varepsilon$.

Urutan pemilihan penting: **pilih pendekatan $s$ dahulu berdasarkan $\varepsilon$, baru pilih frekuensi $\lambda$**. Kita tidak membutuhkan turunan $f$.

### Bahkan fungsi Riemann-integrabel

Jika $f$ hanya Riemann-integrabel, mungkin ia tidak kontinu. Akan tetapi definisi Darboux menjamin adanya partisi sehingga selisih jumlah atas dan bawah kurang dari $\varepsilon/2$.

Ambil fungsi tangga bawah $l$ dan tangga atas $u$ pada setiap potongan, dengan $l\le f\le u$ kecuali pilihan nilai di finit banyak titik batas yang tidak memengaruhi integral.

Kita mempunyai

```math
\int_a^b |f-l|\,dx
\le\int_a^b (u-l)\,dx\lt \frac{\varepsilon}{2}.
```

Karena $|\sin(\lambda x)|\le1$, batas yang sama berlaku pada bagian galat berbobot sinus. Bagian integral untuk $l$ menuju nol karena $l$ adalah fungsi tangga.

Bukti selesai tanpa menggunakan teori deret Fourier. Perhatikan bahwa hasil berlaku untuk $\lambda$ real yang membesar dalam nilai mutlak, bukan hanya frekuensi bilangan bulat.

### Apa yang tidak dibuktikan?

Klaimnya adalah integral berbobot **menuju nol**. Ini tidak berarti $f(x)\sin(\lambda x)$ menuju nol pada setiap titik.

Juga, jika fungsi $f$ ikut bergantung pada $\lambda$, hipotesis fungsi tetap hilang. Misalnya ambil $f_\lambda(x)=\sin(\lambda x)$ pada $[0,1]$.

```math
\int_0^1\sin^2(\lambda x)dx=
\frac12-\frac{\sin(2\lambda)}{4\lambda}
\longrightarrow\frac12.
```

Laju $O(1/|\lambda|)$ telah dibuktikan untuk fungsi $C^1$ (dan fungsi tangga tetap), tetapi kita tidak boleh menyimpulkan laju yang sama bagi setiap fungsi Riemann-integrabel hanya dari argumen pendekatan tadi. Partisi yang diperlukan bergantung pada toleransi. Hasil umum di sini memberikan limit, bukan laju seragam.

Di bab integral tak wajar nanti, kita akan membedakan pembatalan pada interval berhingga dari perilaku ekor integral pada interval tak terbatas.

## Latihan bertingkat

Tentukan interval antiturunan. Untuk integral siklik, gunakan batas awal atau pilih satu antiturunan, lalu periksa hasil dengan turunan.

### A. Integral siklik (1–13)

1. Hitung $\int e^x\sin(2x)\,dx$.
2. Hitung $\int e^{3x}\cos x\,dx$.
3. Hitung $\int e^{-2x}\sin x\,dx$.
4. Hitung $\int e^{-x}\cos(3x)\,dx$.
5. Hitung $\int \sin(5x)\,dx$ sebagai kasus $p=0$.
6. Hitung $\int e^{4x}\cos(0x)\,dx$.
7. Hitung $\int e^{0x}\sin(0x)\,dx$ dan $\int e^{0x}\cos(0x)\,dx$.
8. Hitung $\int_0^\pi e^x\sin x\,dx$.
9. Hitung $\int_0^{\pi/2} e^{2x}\cos(2x)\,dx$.
10. Hitung $\int_0^{2\pi}e^{-x}\sin x\,dx$.
11. Temukan koefisien $A,B$ agar turunan $e^{2x}(A\sin x+B\cos x)$ sama dengan $e^{2x}\cos x$.
12. Definisikan $J(x)=\int_1^x e^{2t}\sin t\,dt$. Tunjukkan secara eksplisit bahwa hasilmu bernilai nol di $x=1$.
13. Mengapa menganggap $\int f=G+C$ yang satu identik dengan $\int f=G+D$ tanpa menetapkan konstanta dapat merusak aljabar integral siklik? Perbaiki dengan contoh $\int e^x\cos x\,dx$.

### B. Rumus reduksi dan antiturunan berulang (14–30)

14. Hitung $\int xe^{4x}\,dx$.
15. Hitung $\int x^2e^{-x}\,dx$.
16. Hitung $\int x^3e^{2x}\,dx$.
17. Hitung $\int_0^1 xe^x\,dx$.
18. Hitung $\int_0^1 x^2e^x\,dx$.
19. Hitung $\int x^4e^{0x}\,dx$ tanpa pembagi yang nol.
20. Hitung $\int(\ln x)^2\,dx$ pada $x\gt 0$.
21. Hitung $\int(\ln x)^4\,dx$ pada $x\gt 0$.
22. Hitung $\int x^2(\ln x)^2\,dx$ pada $x\gt 0$.
23. Hitung $\int(\ln x)^3/x\,dx$ pada $x\gt 0$.
24. Hitung $\int_1^e\ln x\,dx$.
25. Hitung $\int_1^e(\ln x)^2\,dx$.
26. Jika $f(t)=t$, $a=0$, tentukan $P_1,P_2,P_3$ melalui integrasi berulang.
27. Jika $f(t)=3t^2$, $a=0$, tentukan $P_2(x)$ melalui kernel.
28. Tentukan $y$ jika $y''=6x$, $y(0)=2$, $y'(0)=-1$.
29. Tentukan $y$ jika $y'''=2$, $y(1)=0$, $y'(1)=3$, $y''(1)=4$.
30. Buktikan $P_m'(x)=P_{m-1}(x)$ untuk $m\ge2$ menggunakan kernel dan jelaskan pengaruh kondisi $P_j(a)=0$.

### C. Integral invers (31–40)

31. Turunkan rumus untuk $\int \ln(2y)\,dy$ pada $y\gt 0$ menggunakan invers $f(x)=e^x/2$.
32. Hitung $\int y^{1/4}\,dy$ pada $y\gt 0$ melalui invers $f(x)=x^4$, $x\gt 0$.
33. Hitung $\int 1/y\,dy$ pada $y\gt 0$ melalui invers dari $f(x)=1/x$ (fungsi yang menjadi invers dirinya sendiri).
34. Hitung $\int\arcsin y\,dy$ pada $-1\lt y\lt 1$ melalui invers sinus.
35. Hitung $\int\arctan(3y)\,dy$ melalui substitusi tambahan.
36. Hitung $\int_0^{\pi/4}\arccos y\,dy$ dan tuliskan nilai eksaknya. (Batas atas adalah bilangan real $\pi/4\lt 1$, bukan sudut di dalam fungsi.)
37. Ambil $f(x)=2x+1$ pada $[0,2]$. Hitung $\int_0^2 f(x)dx+\int_1^5 f^{-1}(y)dy$.
38. Ambil $f(x)=3-x$ pada $[0,2]$. Hitung jumlah kedua integral dalam rumus luas berarah.
39. Ambil $f(x)=x^2$ pada cabang negatif $x\lt 0$. Tentukan $\int f^{-1}(y)\,dy$.
40. Jelaskan mengapa $\int f^{-1}$ bukan $\left(\int f\right)^{-1}$; berikan contoh numerik yang membedakannya.

### D. Osilasi dan limit (41–50)

41. Hitung $\int_0^1\sin(\lambda x)\,dx$ untuk $\lambda\ne0$ dan tunjukkan limitnya nol.
42. Hitung $\int_0^\pi x\cos(\lambda x)\,dx$ untuk $\lambda\ne0$.
43. Berikan batas eksplisit bagi $\left|\int_0^2 x^2\sin(\lambda x)dx\right|$ dari bukti untuk fungsi $C^1$.
44. Berikan batas eksplisit serupa untuk $\left|\int_0^1 e^x\cos(\lambda x)dx\right|$.
45. Ambil fungsi tangga $s=2$ pada $[0,1)$ dan $s=-3$ pada $[1,2]$. Peroleh integral $\int_0^2s(x)\sin(\lambda x)dx$ beserta batas menuju nol.
46. Gunakan fungsi tangga untuk menerangkan limit $\int_{-1}^1 |x|\cos(\lambda x)dx$, tanpa menurunkan $|x|$ di nol.
47. Misalkan $|f(x)-s(x)|\le\eta$ pada $[1,4]$. Batasi galat antara integral berbobot sinus untuk $f$ dan $s$.
48. Jika sebuah fungsi tangga memiliki $N=5$ potongan dengan nilai masing-masing tidak lebih besar dari 3 dalam nilai mutlak, seberapa besar $|\lambda|$ menjamin integral berbobotnya memiliki nilai mutlak kurang dari $0{,}01$?
49. Hitung limit $\int_0^1 \cos^2(\lambda x)dx$ dan jelaskan ketiadaan kontradiksi dengan Lemma Riemann–Lebesgue.
50. Buktikan bahwa jika $f$ kontinu pada $[0,1]$, maka $\int_0^1 f(x)(2\sin(\lambda x)-3\cos(\lambda x))dx\to0$. Apakah perlu mengasumsikan $f'$ kontinu?

## Pembahasan latihan

### A. Integral siklik

1. $p=1,k=2$. Jawaban $e^x(\sin(2x)-2\cos(2x))/5+C$. Turunkan untuk menghilangkan suku kosinus.
2. $p=3,k=1$. Jawaban $e^{3x}(3\cos x+\sin x)/10+C$.
3. $p=-2,k=1$. Hasil $e^{-2x}(-2\sin x-\cos x)/5+C$.
4. $p=-1,k=3$. Hasil $e^{-x}(-\cos(3x)+3\sin(3x))/10+C$.
5. $p=0,k=5$ memberi $-\cos(5x)/5+C$.
6. Kosinus nol sudut adalah 1. Hasil $e^{4x}/4+C$.
7. Sinus nol identik 0; antiturunannya $C_1$. Kosinus nol identik 1; antiturunannya $x+C_2$.
8. Evaluasi $[e^x(\sin x-\cos x)/2]_0^\pi=(e^\pi+1)/2$.
9. Evaluasi $[e^{2x}(\cos(2x)+\sin(2x))/4]_0^{\pi/2}=(-e^\pi-1)/4$. Nilai negatif ini sah karena bagian kosinus negatif pada ujung akhir lebih kuat dibobot eksponensial.
10. $[e^{-x}(-\sin x-\cos x)/2]_0^{2\pi}=(1-e^{-2\pi})/2$.
11. Koefisien sinus turunan $2A-B$, koefisien kosinus $A+2B$. Jadi $2A-B=0$, $A+2B=1$. Hasil $A=1/5$, $B=2/5$.
12. $J(x)=[e^{2t}(2\sin t-\cos t)/5]_1^x$. Pada $x=1$, kedua evaluasi identik dan selisihnya nol.
13. Simbol integral tak tentu merepresentasikan keluarga fungsi. Tetapkan $S=\int_0^x e^t\sin t\,dt$ dan $Q=\int_0^x e^t\cos t\,dt$. Maka $S=1-e^x\cos x+Q$, $Q=e^x\sin x-S$, sehingga $2Q=e^x(\sin x+\cos x)-1$. Antiturunan kosinus adalah $Q+C$; tidak ada konstanta independen yang masuk ke sistem tadi.

### B. Rumus reduksi

14. $e^{4x}(x/4-1/16)+C$ dari satu langkah integrasi parsial.
15. Untuk $a=-1$, rumus memberi $-e^{-x}(x^2+2x+2)+C$.
16. Gunakan $n=3,a=2$. Jawaban $e^{2x}(x^3/2-3x^2/4+3x/4-3/8)+C$.
17. $[e^x(x-1)]_0^1=1$.
18. $[e^x(x^2-2x+2)]_0^1=e-2$.
19. $e^{0x}=1$, maka $x^5/5+C$.
20. Reduksi dua kali: $x(\ln x)^2-2(x\ln x-x)+C=x[(\ln x)^2-2\ln x+2]+C$.
21. Reduksi empat kali memberi $x[(\ln x)^4-4(\ln x)^3+12(\ln x)^2-24\ln x+24]+C$.
22. Dengan $q=2,n=2$ dan reduksi berulang, hasil $x^3[(\ln x)^2/3-2\ln x/9+2/27]+C$. Turunan faktor polinomial log membatalkan suku yang tidak dikehendaki.
23. Substitusi $u=\ln x$ menghasilkan $\int u^3du=(\ln x)^4/4+C$.
24. $[x\ln x-x]_1^e=1$.
25. $[x((\ln x)^2-2\ln x+2)]_1^e=e-2$.
26. $P_1=x^2/2$, $P_2=x^3/6$, $P_3=x^4/24$. Setiap fungsi bernilai nol di titik awal.
27. $P_2=\int_0^x 3t^2(x-t)dt=3(x\cdot x^3/3-x^4/4)=x^4/4$.
28. Kernel memberi $P_2=\int_0^x 6t(x-t)dt=x^3$. Tambahkan $2-x$ sesuai kondisi awal. Jadi $y=x^3-x+2$.
29. Untuk konstanta 2, $P_3=(x-1)^3/3$. Polinomial awal $3(x-1)+2(x-1)^2$. Hasil jumlah keduanya; turunan ketiga 2 dan nilai awal terpenuhi.
30. Untuk $m\ge2$, turunan suku batas atas kernel nol. Menurunkan pangkat $m-1$ mengubah penyebut $(m-1)!$ menjadi $(m-2)!$; hasil persis kernel $P_{m-1}$. Jika kondisi di titik awal tidak ditetapkan, perbedaan berupa polinomial yang derajatnya paling tinggi $m-1$.

### C. Integral invers

31. Invers $h(y)=\ln(2y)$ dan $F(x)=e^x/2$. Rumus memberi $y\ln(2y)-y+C$.
32. Invers $h(y)=y^{1/4}$, $F(x)=x^5/5$. Hasil $y^{5/4}-y^{5/4}/5=4y^{5/4}/5+C$.
33. Pada positif, $h(y)=1/y$, $F(x)=\ln x$. Rumus memberi $yh(y)-F(h(y))=1-\ln(1/y)=1+\ln y$, konstanta 1 dapat diserap ke $C$.
34. Ambil sinus pada $(-\pi/2,\pi/2)$ dan $F(x)=-\cos x$. Hasil $y\arcsin y+\sqrt{1-y^2}+C$.
35. $u=3y$, $dy=du/3$. Hasil $y\arctan(3y)-(1/6)\ln(1+9y^2)+C$.
36. Evaluasi $[y\arccos y-\sqrt{1-y^2}]_0^{\pi/4}$. Hasil $1+(\pi/4)\arccos(\pi/4)-\sqrt{1-\pi^2/16}$.
37. Integral pertama $[x^2+x]_0^2=6$. Invers $(y-1)/2$ memberi integral kedua $[(y-1)^2/4]_1^5=4$. Jumlah 10, sama dengan $2\cdot5-0\cdot1$.
38. Integral pertama $[3x-x^2/2]_0^2=4$. Batas kedua dari $f(0)=3$ ke $f(2)=1$; invers $3-y$ memberi $\int_3^1(3-y)dy=-2$. Jumlah 2, sama dengan $2\cdot1-0\cdot3$.
39. Inversnya $-\sqrt y$ pada $y\gt 0$. Dengan $F(x)=x^3/3$, hasil $-y^{3/2}+y^{3/2}/3=-2y^{3/2}/3+C$.
40. Ambil $f(x)=2x$ pada positif. Satu antiturunan $F(x)=x^2$, invers $F^{-1}(y)=\sqrt y$. Tetapi antiturunan $f^{-1}(y)=y/2$ ialah $y^2/4+C$. Turunan $\sqrt y$ bukan $y/2$ sebagai fungsi. Invers dan integrasi adalah operasi yang berbeda.

### D. Osilasi

41. Hasil $(1-\cos\lambda)/\lambda$. Nilai mutlak paling besar $2/|\lambda|$, maka limit nol.
42. Integrasi parsial memberi $[x\sin(\lambda x)/\lambda+\cos(\lambda x)/\lambda^2]_0^\pi =\pi\sin(\lambda\pi)/\lambda+(\cos(\lambda\pi)-1)/\lambda^2$.
43. Pembilang batas $|f(0)|+|f(2)|+\int_0^2|2x|dx=0+4+4=8$. Jadi batas $8/|\lambda|$.
44. Pembilang $1+e+\int_0^1e^x dx=2e$. Batas $2e/|\lambda|$.
45. Hasil $[2(1-\cos\lambda)-3(\cos\lambda-\cos2\lambda)]/\lambda$. Batas $2(2+3)/|\lambda|=10/|\lambda|$.
46. $|x|$ kontinu seragam, sehingga tiap galat pendekatan tangga seragam dapat dibuat sekecil mungkin. Dengan partisi tetap, integral setiap potongan kosinus dibatasi $2/|\lambda|$ kali nilai mutlak tinggi tangga. Gabungkan kedua batas seperti bukti umum; limit nol.
47. Karena panjang interval 3 dan $|\sin|\le1$, galat paling besar $3\eta$.
48. Jumlah nilai mutlak tinggi tangga paling besar 15. Batas $30/|\lambda|$. Memilih $|\lambda|\gt 3000$ menjamin galat kurang dari $0{,}01$.
49. Identitas $\cos^2 u=(1+\cos 2u)/2$ memberi $1/2+\sin(2\lambda)/(4\lambda)$, menuju $1/2$. Jika ditulis $f_\lambda=\cos(\lambda x)$, fungsi bobot bergantung pada $\lambda$, bukan fungsi tetap.
50. Dengan linearitas, integral tersebut adalah dua integral berbobot sinus dan kosinus, masing-masing menuju nol. Kontinuitas $f$ cukup berdasarkan argumen fungsi tangga; tidak perlu turunan kontinu.

## Evaluasi penguasaan

1. Turunkan rumus siklik untuk $\int e^{ax}\sin(bx)\,dx$ dengan integral berjangkar pada $x=0$. Tuliskan kasus $a=b=0$ terpisah.
2. Hitung $\int_0^\pi e^{-2x}\cos x\,dx$.
3. Hitung $\int x^3e^{-2x}\,dx$ melalui reduksi.
4. Hitung $\int x(\ln x)^3\,dx$ pada $x\gt 0$.
5. Temukan $y$ dengan $y'''=6x$, $y(0)=1$, $y'(0)=2$, $y''(0)=3$ menggunakan kernel.
6. Buktikan dengan membedakan notasi dan kondisi awal bahwa $P_m$ bukan seluruh keluarga antiturunan berulang, melainkan satu anggota yang dipilih khusus.
7. Hitung $\int\arccos(2x)\,dx$ pada $-1/2\lt x\lt 1/2$ dengan rumus invers dan substitusi.
8. Untuk $f(x)=x^3$ pada $[0,2]$, hitung jumlah $\int_0^2 f(x)dx+\int_0^8 f^{-1}(y)dy$. Jelaskan penanganan invers di ujung nol.
9. Buktikan limit $\int_0^1 x^2\sin(\lambda x)dx\to0$ dengan batas eksplisit. Berikan satu nilai $|\lambda|$ yang menjamin nilai mutlak kurang dari $10^{-3}$.
10. Bedakan dua klaim: Lemma Riemann–Lebesgue untuk fungsi Riemann-integrabel tetap dan perkiraan laju $1/|\lambda|$ bagi fungsi $C^1$. Jelaskan bagaimana keduanya dibuktikan dan mengapa klaim pertama tidak memberi klaim kedua otomatis untuk fungsi umum.

### Pembahasan evaluasi

1. Definisikan $S(x),Q(x)$ dari batas nol. Untuk $b\ne0$, integrasi parsial memberi $S=[-e^{at}\cos(bt)/b]_0^x+(a/b)Q$ dan $Q=[e^{at}\sin(bt)/b]_0^x-(a/b)S$. Hilangkan $Q$; hasil $S=[e^{at}(a\sin(bt)-b\cos(bt))/(a^2+b^2)]_0^x$. Kasus $b=0,a\ne0$: $S=0$; kasus kedua nol: sinus tetap nol, sehingga $S=0$ dan $Q=x$.
2. Evaluasi $[e^{-2x}(-2\cos x+\sin x)/5]_0^\pi$. Jawaban $2(1+e^{-2\pi})/5$.
3. Dari rumus $n=3,a=-2$, hasil $e^{-2x}(-x^3/2-3x^2/4-3x/4-3/8)+C$.
4. Gunakan $q=1,n=3$. Hasil $x^2[(\ln x)^3/2-3(\ln x)^2/4+3\ln x/4-3/8]+C$.
5. $P_3=\frac12\int_0^x6t(x-t)^2dt$. Ekspansi memberi $3(x^2\cdot x^2/2-2x\cdot x^3/3+x^4/4)=x^4/4$. Tambahkan $1+2x+3x^2/2$. Turunan ketiga $6x$.
6. Semua $P_m^{(j)}(a)=0$ untuk $j\lt m$. Jika $y^{(m)}=f$, maka $(y-P_m)^{(m)}=0$. Dengan Teorema Nilai Rata-rata berulang, selisih adalah polinomial derajat paling tinggi $m-1$. Pilihan semua nilai awal nol memaksa polinomial tersebut nol.
7. $u=2x$, $dx=du/2$. Hasil $x\arccos(2x)-\sqrt{1-4x^2}/2+C$.
8. Integral pertama $[x^4/4]_0^2=4$. Integral kedua $[3y^{4/3}/4]_0^8=12$. Jumlah 16, luas persegi panjang $2\times8$. Rumus invers dibuktikan pada interior dengan turunan tak nol; kontinuitas kedua integran dan limit batas menuju nol memperluas kesamaan ke interval tertutup.
9. Pembilang batas adalah $|0|+|1|+\int_0^12x dx=2$. Batas $2/|\lambda|$; $|\lambda|=2001$ cukup.
10. Untuk $C^1$, satu langkah integrasi parsial memberi konstanta yang melibatkan nilai ujung dan integral $|f'|$. Untuk fungsi Riemann-integrabel, pendekatan fungsi tangga membuat selisih integral kecil terlepas dari frekuensi, lalu frekuensi dipilih besar untuk fungsi tangga tetap. Konstanta batas fungsi tangga dapat bertambah ketika toleransi diperkecil. Jadi argumen kedua hanya menghasilkan limit, bukan suatu konstanta laju tunggal.

## Ringkasan dan pemeriksaan diri

- Bisakah saya menjelaskan mengapa dua integral siklik menjadi sistem dua persamaan, bukan jalan buntu?
- Apakah saya selalu menangani parameter nol sebelum membagi?
- Dapatkah saya menurunkan rekursi dan menyebutkan indeks dasar?
- Apakah saya memahami kernel antiturunan berulang dan peran kondisi awal?
- Bisakah saya memilih cabang invers dan memeriksa tanda ketika invers menurun?
- Dapatkah saya membuktikan pembatalan osilasi untuk fungsi tangga, kontinu, dan Riemann-integrabel?
- Apakah saya dapat membedakan sebuah limit menuju nol dari perkiraan laju konvergensi?

Jangan menghafal rumus tambahan sebelum dapat menjawab pertanyaan tersebut dengan alasan yang jelas.

## Kredit sumber dan batas cakupan

- **R6, Mark Zegarelli, *Calculus II For Dummies*, 2008, Bab 6, hlm. 135–150 (terutama 146–150):** pengintegralan parsial berulang, tabel diferensiasi–integrasi dan siklus produk eksponensial/trigonometri. Tabel dibahas pada bagian A; di sini siklus diformalkan dengan batas tetap dan kasus parameter nol. Pemilihan faktor pada buku adalah heuristik, bukan aturan universal.
- **R4, Michael Spivak, *Calculus*, edisi keempat, Bab 19, hlm. 366–368, latihan 14 dan 16–22 hlm. 388, latihan 33–34 hlm. 391:** integrasi parsial berulang, perhatian pada konstanta integral, invers dan rumus reduksi, antiturunan berulang serta Lemma Riemann–Lebesgue. Pendukung: Bab 12 latihan 21 hlm. 242 (primitif fungsi invers), Bab 14 latihan 9–10 hlm. 298 dan latihan 14 hlm. 299 (integrasi berulang dan invers), Bab 15 latihan 26 hlm. 320 (fungsi tangga dan Lemma Riemann–Lebesgue untuk fungsi Riemann-integrabel). Keluarga latihan lanjut Bab 19 hlm. 392–398 tentang Abel, integral tak wajar, gamma, Wallis, Gaussian, dan integral Dirichlet ditempatkan pada bab berikutnya yang sesuai; bagian ini tidak menyatakan semuanya sudah diajarkan.
- **R3, Silvanus P. Thompson, *Calculus Made Easy*, Bab XX hlm. 227–234, Bab XXI hlm. 235–242 (terutama 239–240):** integrasi parsial dan pasangan integral eksponensial–sinus/kosinus, berikut motivasi persamaan diferensial. Rumus umum di sini disertai bukti yang menjaga konstanta integrasi, parameter nol dan orientasi batas; aplikasi ODE akan dikembangkan pada domain Calc II bagian ODE.

Seluruh contoh, latihan dan evaluasi ditulis secara mandiri. Bagian ini mencakup CII03.05–08.
