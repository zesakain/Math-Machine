# Bab 22.1 A — Sistem linear homogen: mode, kestabilan dan matriks solusi

Persamaan diferensial skalar mengatur perubahan satu fungsi. Untuk beberapa besaran yang saling bergantung, kita menulis sistem persamaan dalam bentuk matriks.

Kita mulai dengan koefisien konstan. Tujuan utama ialah memahami hubungan antara nilai eigen matriks, bentuk solusi, dan perilaku solusi ketika waktu meningkat.

## 1. Sistem linear koefisien konstan dan mode eigen real

### Dari persamaan komponen ke matriks

Pertimbangkan sistem

```math
\begin{aligned}
x_1'&=3x_1+x_2,\\
x_2'&=x_1+3x_2.
\end{aligned}
```

Dengan $\mathbf x(t)=(x_1(t),x_2(t))^T$ dan $A=\begin{pmatrix}3&1\\1&3\end{pmatrix}$, sistem menjadi $\mathbf x'=A\mathbf x$.

Secara umum, untuk matriks konstan real $A$ berukuran $n\times n$, sistem homogen adalah

```math
\mathbf x'(t)=A\mathbf x(t).
```

Homogen berarti tidak ada paksaan tambahan pada ruas kanan yang independen dari $\mathbf x$.

Masalah nilai awal menambahkan $\mathbf x(t_0)=\mathbf w$, dengan $\mathbf w$ vektor yang diketahui. Tujuan kita mencari seluruh lintasan waktu yang memenuhi kedua syarat.

### Superposisi solusi

Jika $\mathbf x_1,\mathbf x_2$ solusi, dan $c_1,c_2$ konstanta skalar, maka

```math
(c_1\mathbf x_1+c_2\mathbf x_2)'
=A(c_1\mathbf x_1+c_2\mathbf x_2).
```

Jadi kombinasi linear solusi juga solusi. Inilah prinsip superposisi.

Prinsip ini tidak berlaku begitu saja untuk persamaan nonlinear atau untuk jumlah dua solusi tak homogen yang memiliki paksaan tetap sama.

### Vektor eigen menghasilkan mode solusi

Jika $A\mathbf v=\lambda\mathbf v$, $\mathbf v\ne0$, coba

```math
\mathbf x(t)=e^{\lambda t}\mathbf v.
```

Diferensiasi memberi $\mathbf x'=\lambda e^{\lambda t}\mathbf v=A\mathbf x$. Ini sebuah mode eigen: arah vektor tetap, hanya faktor skalarnya berubah terhadap waktu.

Istilah *mode* di sini berarti pola solusi dasar. Nilai eigen mengatur laju eksponensial, vektor eigen mengatur perbandingan komponen.

Pada contoh $A=\begin{pmatrix}3&1\\1&3\end{pmatrix}$, dua nilai eigen adalah 4 dan 2, dengan vektor eigen $\mathbf v_1=(1,1)^T$ dan $\mathbf v_2=(1,-1)^T$.

Karena kedua vektor bebas linear, solusi umum adalah

```math
\mathbf x(t)=c_1e^{4t}\begin{pmatrix}1\\1\end{pmatrix}
+c_2e^{2t}\begin{pmatrix}1\\-1\end{pmatrix}.
```

Untuk $\mathbf x(0)=(3,1)^T$, pecahkan sistem $c_1+c_2=3,\ c_1-c_2=1$. Hasil $c_1=2,c_2=1$.

### Basis eigen lengkap

Jika $A$ memiliki basis vektor eigen $\mathbf v_1,\ldots,\mathbf v_n$ dengan nilai eigen real $\lambda_1,\ldots,\lambda_n$, bentuk matriks $S=[\mathbf v_1\ \cdots\ \mathbf v_n]$ dan $\Lambda=\operatorname{diag}(\lambda_1,\ldots,\lambda_n)$.

Maka $AS=S\Lambda$ dan $S$ invertibel. Ubah koordinat dengan $\mathbf x=S\mathbf y$. Karena $S$ konstan,

```math
S\mathbf y'=AS\mathbf y=S\Lambda\mathbf y,
\qquad\mathbf y'=\Lambda\mathbf y.
```

Sistem baru terpisah menjadi $y_j'=\lambda_jy_j$. Setiap komponen memiliki solusi lengkap $y_j=c_je^{\lambda_jt}$, termasuk nol.

Dengan demikian

```math
\mathbf x(t)=\sum_{j=1}^n c_je^{\lambda_jt}\mathbf v_j.
```

Ini bukan hanya keluarga beberapa solusi: perubahan basis yang dapat dibalik membuktikan seluruh solusi ditangkap. Nilai awal menentukan $\mathbf c$ dari sistem linear yang invertibel.

Untuk titik awal $t_0$ yang tidak nol, penggunaan $e^{\lambda_j(t-t_0)}$ menyederhanakan pencocokan nilai awal: koefisien $\mathbf c=S^{-1}\mathbf w$.

### Nilai eigen berulang yang tetap dapat didiagonalkan

Nilai eigen berulang tidak langsung berarti matriks memiliki kekurangan vektor eigen.

Contoh $A=\operatorname{diag}(2,2,-1)$. Nilai eigen 2 berulang dua kali tetapi ruang eigennya berdimensi dua. Terdapat basis eigen lengkap, sehingga solusi tetap berupa tiga mode eksponensial tanpa faktor $t$:

```math
\mathbf x(t)=(c_1e^{2t},c_2e^{2t},c_3e^{-t})^T.
```

Masalah muncul ketika multiplikitas geometris lebih kecil daripada multiplikitas aljabar. Untuk itulah kita membutuhkan vektor eigen umum.

## 2. Nilai eigen cacat dan rantai Jordan

### Mengapa mode biasa tidak cukup?

Anggap $A=\begin{pmatrix}2&1\\0&2\end{pmatrix}$. Nilai eigen 2 memiliki multiplikitas aljabar dua, tetapi eigenspace-nya hanya bentang $\mathbf e_1$.

Satu mode $e^{2t}\mathbf e_1$ tidak dapat memenuhi nilai awal seperti $(0,1)^T$. Kita perlu mode kedua yang bukan perkalian eksponensial dengan vektor eigen tetap.

### Rantai panjang dua

Misalkan $\mathbf v_1\ne0$ dan $\mathbf v_2$ memenuhi

```math
(A-\lambda I)\mathbf v_1=0,\qquad
(A-\lambda I)\mathbf v_2=\mathbf v_1.
```

Ini rantai Jordan panjang dua; nama Jordan merujuk pada Camille Jordan.

Bentuk dua fungsi

```math
\mathbf x_1(t)=e^{\lambda t}\mathbf v_1,\qquad
\mathbf x_2(t)=e^{\lambda t}(\mathbf v_2+t\mathbf v_1).
```

Periksa mode kedua. Turunannya

```math
\mathbf x_2'=e^{\lambda t}\bigl(\lambda\mathbf v_2+
\lambda t\mathbf v_1+\mathbf v_1\bigr).
```

Sementara hasil kali $A\mathbf x_2$ memberi ekspresi sama karena $A\mathbf v_2=\lambda\mathbf v_2+\mathbf v_1$.

Jadi faktor $t$ tidak muncul secara spekulatif. Ia dibutuhkan untuk mengimbangi hubungan antara vektor eigen dan vektor eigen umum.

Untuk contoh matriks tadi, ambil $\mathbf v_1=\mathbf e_1,\mathbf v_2=\mathbf e_2$. Solusi nilai awal $(0,1)^T$ adalah $e^{2t}(t,1)^T$.

### Rantai panjang m

Rantai umum untuk nilai eigen $\lambda$ adalah vektor $\mathbf v_1,\ldots,\mathbf v_m$ yang memenuhi

```math
(A-\lambda I)\mathbf v_1=0,\qquad
(A-\lambda I)\mathbf v_j=\mathbf v_{j-1}\quad (2\le j\le m),
```

dengan $\mathbf v_1\ne0$.

Untuk setiap $j$, definisikan

```math
\mathbf x_j(t)=e^{\lambda t}\sum_{k=0}^{j-1}\frac{t^k}{k!}\mathbf v_{j-k}.
```

Diferensiasi jumlah berhingga memberi suku $\lambda$ dari eksponensial dan suku dengan pangkat satu lebih rendah dari polinomial. Hasil kali $A\mathbf x_j$ memberi suku yang sama karena $A\mathbf v_\ell=\lambda\mathbf v_\ell+\mathbf v_{\ell-1}$ untuk $\ell\ge2$, dan $A\mathbf v_1=\lambda\mathbf v_1$.

Dengan demikian setiap $\mathbf x_j$ adalah solusi. Nilai pada waktu nol adalah $\mathbf x_j(0)=\mathbf v_j$.

Rantai bebas linear. Jika $\sum_{j=1}^m c_j\mathbf v_j=0$ dan $r$ adalah indeks terbesar dengan $c_r\ne0$, terapkan $(A-\lambda I)^{r-1}$. Semua suku dengan indeks lebih kecil hilang, sedangkan suku terakhir menjadi $c_r\mathbf v_1=0$, kontradiksi.

Rantai dapat dibangun dari vektor tingkat tertinggi $\mathbf v_m$ yang memenuhi $(A-\lambda I)^m\mathbf v_m=0$ tetapi $(A-\lambda I)^{m-1}\mathbf v_m\ne0$. Ambil

```math
\mathbf v_j=(A-\lambda I)^{m-j}\mathbf v_m.
```

Tidak setiap vektor eigen dapat diperpanjang menjadi rantai panjang dua. Kita perlu agar ia terletak di citra $A-\lambda I$.

Contoh $A=\operatorname{diag}(J_2(1),1)$ dengan $J_2(1)=\begin{pmatrix}1&1\\0&1\end{pmatrix}$. Nilai eigen 1 mempunyai eigenspace berbentang $\mathbf e_1,\mathbf e_3$; tetapi hanya $\mathbf e_1$ berada dalam citra $A-I$. Maka $\mathbf e_1$ dapat menjadi kepala rantai panjang dua, sementara $\mathbf e_3$ merupakan rantai panjang satu.

Dalam kasus umum, teorema bentuk Jordan dari aljabar linear menjamin basis yang tersusun dari rantai yang dipilih secara konsisten. Kita tidak dapat mengasumsikan sembarang daftar vektor eigen bebas sudah cocok sebagai semua kepala rantai.

### Contoh rantai panjang tiga

Untuk

```math
A=\begin{pmatrix}
-1&1&0\\
0&-1&1\\
0&0&-1
\end{pmatrix},
```

vektor basis standar merupakan rantai panjang tiga dengan $\lambda=-1$. Tiga mode:

```math
\begin{aligned}
\mathbf x_1&=e^{-t}(1,0,0)^T,\\
\mathbf x_2&=e^{-t}(t,1,0)^T,\\
\mathbf x_3&=e^{-t}(t^2/2,t,1)^T.
\end{aligned}
```

Bagi nilai awal $(2,3,4)^T$, koefisien masing-masing 2, 3, 4. Solusinya

```math
\mathbf x(t)=e^{-t}(2+3t+2t^2,\ 3+4t,\ 4)^T.
```

Faktor polinomial mengikuti hierarki rantai, bukan orde persamaan skalar yang terpisah.

Untuk rantai panjang empat, suku tertinggi $t^3/3!$. Jika terdapat beberapa rantai dengan panjang berbeda pada nilai eigen yang sama, masing-masing memberi mode sebanyak panjang rantainya.

## 3. Pasangan eigen kompleks dan solusi real

### Mengambil bagian real serta imajiner

Untuk matriks real $A$, nilai eigen kompleks nonreal muncul berpasangan. Jika $\lambda=p+iq$ dengan $q\ne0$ dan vektor eigen $\mathbf v=\xi+i\eta$, konjugasi persamaan $A\mathbf v=\lambda\mathbf v$ menunjukkan pasangan $p-iq$ dan $\xi-i\eta$.

Fungsi kompleks waktu real $\mathbf z(t)=e^{(p+iq)t}\mathbf v$ memenuhi sistem kompleks. Karena matriks $A$ real, bagian real dan bagian imajinernya masing-masing memenuhi sistem real.

Dari rumus Euler,

```math
\begin{aligned}
\mathbf u(t)&=e^{pt}(\xi\cos qt-\eta\sin qt),\\
\mathbf v_{\mathrm{real}}(t)&=e^{pt}(\xi\sin qt+\eta\cos qt).
\end{aligned}
```

Tanda sinus penting: ia diperoleh dari perkalian $(\cos qt+i\sin qt)(\xi+i\eta)$.

Kedua vektor $\xi,\eta$ bebas linear atas bilangan real. Jika bergantung linear, vektor eigen kompleks adalah kelipatan kompleks dari satu vektor real bukan nol. Maka vektor real itu menjadi eigenvektor dengan nilai eigen nonreal, padahal $A$ real menghasilkan vektor real: kontradiksi.

Pada setiap $t$, kedua mode merupakan kombinasi vektor basis $\xi,\eta$ melalui matriks rotasi yang berskala $e^{pt}$ dan invertibel. Jadi kedua mode bebas linear.

### Bentuk blok real

Dengan $S=[\xi\ \eta]$ dapat diturunkan

```math
A\xi=p\xi-q\eta,\qquad
A\eta=q\xi+p\eta.
```

Matriks representasi terhadap basis $(\xi,\eta)$ adalah

```math
\begin{pmatrix}p&q\\-q&p\end{pmatrix}.
```

Jika basis atau pilihan eigen konjugat dibalik, tanda rotasi juga berbalik. Jangan menghafal tanda tanpa mencocokkan persamaan eigen.

Untuk bentuk langsung

```math
A=\begin{pmatrix}p&-q\\q&p\end{pmatrix},
```

solusi dengan nilai awal $(a,b)^T$ adalah

```math
\mathbf x(t)=e^{pt}
\begin{pmatrix}
\cos qt&-\sin qt\\
\sin qt&\cos qt
\end{pmatrix}
\begin{pmatrix}a\\b\end{pmatrix}.
```

Ini rotasi melawan arah jarum jam untuk $q\gt 0$ dan waktu positif, disertai skala $e^{pt}$.

Dalam koordinat awal yang bukan ortonormal, kurva hasil transformasi blok rotasi dapat berbentuk elips, bukan lingkaran. Nilai eigen menentukan karakter waktu, sedangkan perubahan basis menentukan bentuk fisiknya.

### Contoh campuran real dan kompleks

Pertimbangkan

```math
A=\begin{pmatrix}
-2&-3&0\\
3&-2&0\\
0&0&1
\end{pmatrix},\qquad
\mathbf x(0)=(1,2,4)^T.
```

Dua komponen awal memberi rotasi terskala $e^{-2t}$ dengan frekuensi sudut 3. Komponen ketiga tumbuh menurut $e^t$.

```math
\mathbf x(t)=
\begin{pmatrix}
e^{-2t}(\cos3t-2\sin3t)\\
e^{-2t}(\sin3t+2\cos3t)\\
4e^t
\end{pmatrix}.
```

Kita tidak dapat menyatakan seluruh sistem meluruh hanya karena sebagian nilai eigennya memiliki bagian real negatif.

### Rantai untuk nilai eigen kompleks berulang

Jika nilai eigen kompleks mempunyai rantai panjang lebih dari satu, gunakan rumus rantai berhingga yang sama di ruang kompleks, kemudian ambil bagian real dan imajiner dari mode rantai dan pasangan konjugatnya.

Setiap mode real mempunyai kombinasi suku $t^k e^{pt}\cos qt$ dan $t^k e^{pt}\sin qt$. Dengan basis Jordan kompleks yang lengkap serta pasangan konjugat, bagian real-imajiner menghasilkan basis solusi real.

Pembuktiannya mengikuti kebebasan linear rantai dan fakta konjugasi mengubah rantai nilai eigen $\lambda$ menjadi rantai nilai eigen $\bar\lambda$. Satu rantai kompleks berpanjang $m$ beserta pasangan konjugat menghasilkan $2m$ arah real.

## 4. Kestabilan, rotasi dan periodisitas

### Kestabilan terhadap waktu maju

Untuk sistem homogen otonom, keadaan nol adalah kesetimbangan. Kita membahas dua sifat:

- stabil: perturbasi awal yang cukup kecil tetap kecil sepanjang waktu maju;
- stabil asimtotik: selain stabil, solusi yang dimulai cukup dekat nol menuju nol.

Berdasarkan semua mode Jordan, bila seluruh nilai eigen mempunyai bagian real negatif, setiap suku solusi memiliki bentuk eksponensial meluruh dikali polinomial waktu; faktor tersebut menuju nol ketika $t\to+\infty$.

Karena matriks solusi kontinu pada interval waktu berhingga dan setiap mode meluruh pada ekor, terdapat batas operator seragam untuk $t\ge0$. Jadi perturbasi awal kecil tetap kecil, dan semua solusi menuju nol.

Sebaliknya, bila ada nilai eigen dengan bagian real positif, mode real yang sesuai (atau mode real dari pasangan kompleks) membesar eksponensial. Maka keadaan nol tidak stabil.

Jika ada nilai eigen pada sumbu imajiner, kestabilan masih mungkin jika semua blok Jordan terkait berpanjang satu dan tidak ada nilai eigen dengan bagian real positif. Mode tersebut konstan atau osilatori terbatas. Sistem stabil tetapi bukan stabil asimtotik karena ada solusi bukan nol yang tidak menuju nol.

Jika ada blok Jordan panjang lebih dari satu pada sumbu imajiner, faktor $t^k$ dapat membuat mode bertumbuh, sehingga sistem tidak stabil.

Penilaian ini mengikuti bentuk mode, bukan sekadar menyebut semua nilai eigen berada di kiri atau tepat pada sumbu imajiner tanpa memeriksa struktur Jordan.

### Uji jejak dan determinan untuk sistem dua dimensi

Untuk matriks real $2\times2$ dengan jejak $\tau$ dan determinan $\Delta$, polinomial karakteristik adalah

```math
\lambda^2-\tau\lambda+\Delta=0.
```

Jika $\tau\lt 0$ dan $\Delta\gt 0$, nilai eigen real (jika real) memiliki tanda sama dan jumlah negatif, sehingga keduanya negatif. Jika kompleks konjugat, bagian real keduanya $\tau/2\lt 0$.

Maka kedua syarat itu menjamin stabil asimtotik. Sebaliknya, jika kedua nilai eigen memiliki bagian real negatif, jumlah realnya negatif dan produk positif (untuk pasangan kompleks, sama dengan modulus kuadrat), sehingga kedua syarat terpenuhi.

Jika $\Delta\lt 0$, nilai eigen real dengan tanda berlawanan. Keadaan nol tidak stabil. Tidak ada solusi periodik **nonkonstan** karena setiap komponen eigen berhubungan dengan eksponensial real bukan nol. Solusi nol tetap merupakan solusi konstan, dan secara definisi ia memenuhi persamaan periodisitas untuk sebarang periode positif.

### Matriks skew-simetris

Matriks real $A$ disebut skew-simetris jika $A^T=-A$. Istilah skew menunjukkan simetri dengan perubahan tanda ketika ditranspos.

Untuk dua solusi $\mathbf x,\mathbf y$ dari sistem sama,

```math
\frac{d}{dt}(\mathbf x\cdot\mathbf y)
=(A\mathbf x)\cdot\mathbf y+\mathbf x\cdot(A\mathbf y)
=\mathbf x^T(A^T+A)\mathbf y=0.
```

Jadi hasil kali titik terjaga. Khususnya, $\|\mathbf x(t)\|=\|\mathbf x(0)\|$.

Pada matriks skew-simetris tiga dimensi,

```math
A=\begin{pmatrix}0&-c&b\\c&0&-a\\-b&a&0\end{pmatrix},
```

dengan $\omega=\sqrt{a^2+b^2+c^2}$, polinomial karakteristiknya $\lambda(\lambda^2+\omega^2)$. Jika matriks bukan nol, $\omega\gt 0$ dan ketiga nilai eigen $0,\pm i\omega$ berbeda.

Arah eigen untuk nol adalah $(a,b,c)^T$. Pada bidang pelengkap ortogonal, solusi berotasi dengan frekuensi sudut $\omega$. Komponen sepanjang sumbu tetap. Maka setiap solusi nonkonstan memiliki periode $2\pi/\omega$; solusi yang hanya memiliki komponen sumbu adalah konstan.

Kita juga dapat memperoleh periodisitas dari identitas $\mathbf x'=A\mathbf x$ dan mode kompleks: hanya satu frekuensi osilasi bukan nol, dan ada mode konstan.

### Bounded pada waktu maju dan mundur

Jika seluruh solusi sistem real berukuran $3\times3$ terbatas baik saat $t\to+\infty$ maupun $t\to-\infty$, tidak boleh ada nilai eigen dengan bagian real bukan nol, karena salah satu arah waktu akan membuat eksponensial tumbuh. Tidak boleh ada blok Jordan panjang lebih dari satu pada sumbu imajiner, karena faktor polinomial tumbuh.

Matriks real berukuran ganjil memiliki setidaknya satu nilai eigen real. Dalam kondisi ini nilai eigen real harus nol. Kemungkinannya semua nilai eigen nol semisimpel (maka $A=0$ dan semua solusi konstan), atau nol beserta pasangan $\pm i\omega$ dengan $\omega\gt 0$.

Dalam kasus kedua seluruh solusi nonkonstan periodik dengan periode bersama $2\pi/\omega$.

### Beberapa frekuensi tidak otomatis periodik

Dalam dimensi empat atau lebih, mungkin ada pasangan eigen $\pm i\omega_1,\pm i\omega_2$ dengan frekuensi berbeda.

Jika suatu solusi benar-benar mengandung kedua mode tak nol, periode bersama $T\gt 0$ mengharuskan

```math
\omega_1T=2\pi m,\qquad
\omega_2T=2\pi n
```

untuk bilangan bulat $m,n$.

Jika rasio $\omega_1/\omega_2$ rasional, kita dapat memilih periode bersama. Jika rasio irasional, tidak ada periode positif bersama; solusi tetap terbatas tetapi bukan periodik.

Contoh dua blok rotasi dengan frekuensi 1 dan $\sqrt2$, serta nilai awal bukan nol pada keduanya. Solusi berosilasi terus tanpa periode global karena rasio kedua frekuensi irasional.

Jadi kestabilan, keterbatasan dan periodisitas adalah sifat yang berbeda.

Bagian berikut dari bab ini mengembangkan eksponensial matriks melalui definisi dan operasi deret pangkat. Di bawah ini kita terlebih dahulu membahas matriks solusi melalui mode yang sudah diperoleh, sehingga pembuktian masalah nilai awal tidak bergantung pada manipulasi deret tak hingga.

## 9. Eksistensi dan ketunggalan global IVP melalui matriks solusi

### Matriks solusi dari basis mode

Gunakan basis eigen atau rantai Jordan yang lengkap (untuk nilai eigen kompleks, gunakan mode real yang berpasangan). Konstruksi sebelumnya menghasilkan $n$ solusi $\mathbf x_1(t),\ldots,\mathbf x_n(t)$.

Susun sebagai kolom:

```math
X(t)=[\mathbf x_1(t)\ \cdots\ \mathbf x_n(t)].
```

Karena setiap kolom solusi, $X'(t)=AX(t)$.

Kita juga memerlukan $X(t)$ invertibel untuk setiap $t$, bukan hanya pada waktu nol.

Dalam koordinat rantai Jordan, matriks kolom mode untuk blok real panjang $m$ berbentuk segitiga atas dengan diagonal $e^{\lambda t}$:

```math
e^{\lambda t}
\begin{pmatrix}
1&t&t^2/2!&\cdots\\
0&1&t&\cdots\\
0&0&1&\cdots\\
\vdots&\vdots&\vdots&\ddots
\end{pmatrix}.
```

Determinannya bukan nol. Untuk blok kompleks, matriks serupa memiliki blok rotasi berskala $e^{pt}$ yang invertibel pada diagonal. Dengan basis real yang dibangun dari pasangan rantai, matriks keseluruhan invertibel karena tiap blok invertibel dan perubahan basis invertibel.

Sebagai alternatif, kita dapat bekerja dengan basis Jordan kompleks yang invertibel, kemudian mengambil kombinasi linear konstan untuk memperoleh basis real. Invertibilitas tetap terjaga.

### Eksistensi global

Untuk sembarang $\mathbf w\in\mathbb R^n$ dan waktu awal $t_0$, definisikan

```math
\mathbf x(t)=X(t)X(t_0)^{-1}\mathbf w.
```

Semua mode didefinisikan untuk setiap $t\in\mathbb R$, sehingga fungsi ini juga terdefinisi global.

Diferensiasi terhadap $t$ memberi $A X(t)X(t_0)^{-1}\mathbf w=A\mathbf x(t)$, dan nilai awalnya $\mathbf w$. Eksistensi terbukti.

### Ketunggalan melalui invers matriks yang berubah

Misalkan $\mathbf y(t)$ sebarang solusi pada suatu interval yang memuat $t_0$. Karena $X(t)$ invertibel, kita dapat mengubah ke koordinat bergerak

```math
\mathbf c(t)=X(t)^{-1}\mathbf y(t).
```

Dari diferensiasi $X^{-1}X=I$,

```math
(X^{-1})'=-X^{-1}X'X^{-1}.
```

Karena $X'=AX$ dan $\mathbf y'=A\mathbf y$,

```math
\begin{aligned}
\mathbf c'
&=-X^{-1}AXX^{-1}\mathbf y+X^{-1}A\mathbf y\\
&=-X^{-1}A\mathbf y+X^{-1}A\mathbf y=0.
\end{aligned}
```

Jadi $\mathbf c(t)$ konstan. Nilai awal menentukan $\mathbf c=X(t_0)^{-1}\mathbf w$ secara tunggal.

Maka setiap solusi pada interval mana pun yang memuat $t_0$ adalah pembatasan dari solusi global yang telah dibangun. Kita tidak hanya menemukan kumpulan solusi, tetapi membuktikan eksistensi dan ketunggalan global.

## 10. Matriks fundamental, propagator dan pratinjau koefisien berubah

### Matriks fundamental ternormalisasi

Dengan matriks solusi invertibel $X(t)$, definisikan

```math
\Phi(t)=X(t)X(0)^{-1}.
```

Matriks $\Phi$ memenuhi

```math
\Phi'=A\Phi,\qquad \Phi(0)=I.
```

Kolom ke-$j$ adalah solusi dengan nilai awal vektor basis $\mathbf e_j$. Matriks ini disebut matriks fundamental ternormalisasi. Ia tidak bergantung pada basis mode tertentu karena ketunggalan solusi.

Solusi dengan nilai awal $\mathbf x(0)=\mathbf w$ adalah $\Phi(t)\mathbf w$.

Untuk matriks koefisien konstan, simbol $\Phi(t)$ nantinya akan diperlihatkan sama dengan eksponensial matriks $e^{tA}$. Pada bagian ini kita tidak menggunakan definisi deret untuk membuktikan sifat-sifat dasar $\Phi$.

### Propagator dua waktu

Definisikan propagator dari waktu $s$ ke $t$ sebagai

```math
U(t,s)=X(t)X(s)^{-1}.
```

Kata *propagator* berhubungan dengan Latin *propagare*, meneruskan atau menyebarkan. Di sini ia meneruskan keadaan awal dari satu waktu ke waktu lain.

Sifat-sifatnya langsung dari perkalian matriks:

```math
U(s,s)=I,\qquad U(t,s)U(s,r)=U(t,r),\qquad U(t,s)^{-1}=U(s,t).
```

Karena sistem konstan terhadap waktu, fungsi $\Phi(t-s)$ memenuhi persamaan terhadap $t$ dengan nilai identitas pada $t=s$. Dengan ketunggalan,

```math
U(t,s)=\Phi(t-s).
```

Akibatnya $\Phi(t+s)=\Phi(t)\Phi(s)$ dan $\Phi(-t)=\Phi(t)^{-1}$. Sifat ini diturunkan dari IVP dan ketunggalan, bukan dari perkalian deret.

### Contoh propagator rotasi

Untuk $A=\begin{pmatrix}0&-2\\2&0\end{pmatrix}$, matriks fundamental dari mode rotasi adalah

```math
\Phi(t)=
\begin{pmatrix}
\cos2t&-\sin2t\\
\sin2t&\cos2t
\end{pmatrix}.
```

Jika $\mathbf x(s)=\mathbf w$, maka $\mathbf x(t)=\Phi(t-s)\mathbf w$.

Propagator melindungi struktur geometris dari sistem. Pada contoh skew-simetris, ia ortogonal karena kolom-kolomnya memiliki hasil kali titik awal sama dengan kolom identitas.

### Koefisien yang bergantung pada waktu

Pertimbangkan kemudian

```math
\mathbf x'=A(t)\mathbf x,
```

dengan $A(t)$ matriks kontinu pada interval terbuka $I$.

Teorema eksistensi-ketunggalan untuk sistem linear koefisien kontinu menjamin solusi pada seluruh $I$ bagi nilai awal di $I$. Untuk memahami ketunggalannya tanpa harus menggunakan eksponensial matriks konstan, misalkan $\mathbf x_1,\mathbf x_2$ dua solusi dengan nilai awal sama. Selisihnya $\mathbf w$ memenuhi $\mathbf w'=A(t)\mathbf w$ dan $\mathbf w(t_0)=0$.

Pada interval kompak kecil di sekitar $t_0$, ada batas norma operator $\|A(t)\|\le K$. Dari integrasi,

```math
\|\mathbf w(t)\|\le K|t-t_0|\max_{s} \|\mathbf w(s)\|.
```

Pilih panjang interval dari $t_0$ ke ujung kurang dari $1/K$ jika $K\gt 0$. Dengan mengambil maksimum, diperoleh maksimum nol. Jika $K=0$, kesimpulan langsung.

Dengan mengulang di sekitar titik pertemuan (atau memakai fakta bahwa himpunan waktu pertemuan terbuka dan tertutup dalam interval), solusi sama di seluruh interval. Ini membuktikan ketunggalan untuk solusi yang tersedia; konstruksi eksistensi umum melalui integral berulang memerlukan pembahasan lanjutan.

Jika $X(t)$ adalah matriks solusi fundamental yang telah diperoleh untuk sistem koefisien berubah, maka $U(t,s)=X(t)X(s)^{-1}$ tetap propagator yang sah. Identitas komposisi tetap. Namun pada umumnya tidak ada hubungan $U(t,s)=\Phi(t-s)$, karena sistem tidak invarian terhadap translasi waktu.

### Contoh yang tidak memakai eksponensial matriks umum

Untuk ODE skalar $x'=t x$, yang juga dapat dilihat sebagai sistem berukuran satu,

```math
U(t,s)=e^{(t^2-s^2)/2}.
```

Ia tidak hanya bergantung pada selisih $t-s$. Misalnya $U(2,1)=e^{3/2}$, sedangkan $U(1,0)=e^{1/2}$, padahal selisih waktu keduanya sama.

Untuk matriks berubah-waktu, rumus sederhana $\exp(\int_s^t A(u)\,du)$ tidak otomatis sah, karena matriks pada waktu berbeda dapat tidak berkomutasi.

Bila $A(t)$ skew-simetris untuk setiap $t$, hasil kali titik dua solusi masih konstan. Pembuktian hanya menggunakan $A(t)^T+A(t)=0$ pada setiap waktu, sehingga tidak memerlukan koefisien konstan. Maka matriks fundamental ternormalisasi, jika telah dibangun, ortogonal sepanjang interval.

Secara epistemologis, yaitu kajian tentang dasar pengetahuan dan pembuktian, kita telah memisahkan konstruksi mode, kelengkapan basis, keberadaan solusi, ketunggalan, dan representasi matriks propagator. Masing-masing memiliki alasan sendiri. Menulis simbol eksponensial matriks saja tidak menggantikan pembuktian tersebut.

## Latihan bertahap

Tunjukkan hubungan eigen atau rantai yang digunakan. Untuk solusi periodik dan kestabilan, periksa mode yang aktif dan bedakan solusi konstan dari nonkonstan.


1. Tuliskan $x_1'=2x_1-x_2$, $x_2'=3x_1+4x_2$ sebagai sistem matriks.
2. Buktikan kombinasi linear dua solusi $\mathbf x'=A\mathbf x$ adalah solusi.
3. Periksa bahwa jika $A\mathbf v=-3\mathbf v$, maka $e^{-3t}\mathbf v$ solusi.
4. Selesaikan sistem $A=\operatorname{diag}(3,-2)$ dengan $\mathbf x(0)=(2,5)^T$.
5. Selesaikan sistem $A=\begin{pmatrix}2&1\\1&2\end{pmatrix}$ dengan $\mathbf x(0)=(4,2)^T$.
6. Selesaikan sistem soal 5 dengan nilai awal pada $t=2$ sebesar $(1,-1)^T$.
7. Selesaikan sistem $A=\operatorname{diag}(4,4,-1)$ dengan nilai awal $(1,2,3)^T$.
8. Mengapa nilai eigen 4 yang berulang pada soal 7 tidak menimbulkan faktor $t$?
9. Jika $A=S\Lambda S^{-1}$ dengan $S$ konstan, turunkan sistem untuk $\mathbf y=S^{-1}\mathbf x$.
10. Untuk $A=\begin{pmatrix}1&1\\0&2\end{pmatrix}$, tentukan dua nilai eigen dan vektor eigen.
11. Selesaikan sistem soal 10 dengan nilai awal $(1,1)^T$.
12. Buktikan $e^{\lambda(t-t_0)}\mathbf v$ merupakan solusi bernilai awal $\mathbf v$ di waktu $t_0$ bila $\mathbf v$ eigenvektor.
13. Tentukan eigenspace matriks $\begin{pmatrix}3&1\\0&3\end{pmatrix}$.
14. Temukan rantai panjang dua pada soal 13 berbasis koordinat standar.
15. Selesaikan sistem soal 13 dengan nilai awal $(0,1)^T$.
16. Selesaikan sistem $A=\begin{pmatrix}-2&1\\0&-2\end{pmatrix}$ dengan nilai awal $(1,3)^T$.
17. Verifikasi dengan diferensiasi solusi pada soal 16.
18. Untuk $A=\begin{pmatrix}0&1&0\\0&0&1\\0&0&0\end{pmatrix}$, tuliskan tiga mode rantai.
19. Selesaikan sistem soal 18 dengan nilai awal $(1,2,4)^T$.
20. Untuk $A=\lambda I+N$ dengan $N\mathbf e_4=\mathbf e_3$, $N\mathbf e_3=\mathbf e_2$, $N\mathbf e_2=\mathbf e_1$, $N\mathbf e_1=0$, tulis mode dengan nilai awal $\mathbf e_4$.
21. Tentukan panjang rantai terbesar untuk $A=\operatorname{diag}(J_2(1),1)$.
22. Jelaskan mengapa $\mathbf e_3$ pada soal 21 tidak dapat menjadi kepala rantai panjang dua.
23. Buktikan bahwa kumpulan vektor dalam satu rantai Jordan bebas linear.
24. Bila suatu matriks memiliki rantai panjang tiga untuk $\lambda=0$ dan rantai panjang dua untuk $\lambda=-2$ serta satu rantai panjang satu untuk $\lambda=-2$, tentukan ukuran matriks dan bentuk umum faktor waktu setiap rantai.
25. Hitung nilai eigen $A=\begin{pmatrix}0&-3\\3&0\end{pmatrix}$.
26. Selesaikan sistem soal 25 dengan nilai awal $(1,0)^T$.
27. Tentukan periode minimum solusi soal 26.
28. Selesaikan sistem $A=\begin{pmatrix}-2&-1\\1&-2\end{pmatrix}$ dengan nilai awal $(2,-1)^T$.
29. Apakah solusi soal 28 periodik? Jelaskan.
30. Dari $\lambda=p+iq$ dan eigenvektor $\xi+i\eta$, tuliskan kedua mode real.
31. Untuk blok rotasi berskala $A=\begin{pmatrix}1&-2\\2&1\end{pmatrix}$, hitung solusi bernilai awal $(0,1)^T$.
32. Tentukan apakah norma solusi soal 31 meningkat atau menurun ketika $t\gt 0$.
33. Selesaikan sistem blok diagonal dengan blok rotasi $B=\begin{pmatrix}0&-1\\1&0\end{pmatrix}$ dan komponen scalar $-3$, nilai awal $(1,2,4)^T$.
34. Jika nilai eigen kompleks memiliki rantai Jordan panjang dua, sebutkan bentuk faktor waktu real yang muncul.
35. Buktikan bagian real dan bagian imajiner dari solusi kompleks masing-masing solusi real ketika $A$ real.
36. Klasifikasikan kestabilan untuk $A=\operatorname{diag}(-1,-4)$.
37. Klasifikasikan kestabilan untuk $A=\operatorname{diag}(-1,0)$.
38. Klasifikasikan kestabilan untuk $A=\begin{pmatrix}0&1\\0&0\end{pmatrix}$.
39. Klasifikasikan kestabilan untuk $A=\begin{pmatrix}-1&1\\0&-1\end{pmatrix}$.
40. Klasifikasikan kestabilan untuk $A=\begin{pmatrix}0&-2\\2&0\end{pmatrix}$.
41. Gunakan jejak dan determinan untuk menentukan kestabilan $A=\begin{pmatrix}-2&-1\\3&-2\end{pmatrix}$.
42. Gunakan jejak dan determinan untuk menentukan perilaku $A=\begin{pmatrix}1&2\\2&1\end{pmatrix}$.
43. Buktikan bila $\det A\lt 0$ untuk matriks real $2\times2$, sistem tidak memiliki solusi periodik nonkonstan.
44. Untuk matriks skew-simetris $A$, buktikan $\|\mathbf x(t)\|$ konstan.
45. Untuk matriks skew-simetris tiga dimensi dengan $(a,b,c)=(1,2,2)$ pada bentuk bagian 4, hitung nilai eigen dan periode solusi nonkonstan.
46. Tuliskan satu solusi konstan pada soal 45.
47. Jika semua solusi sistem tiga dimensi terbatas pada kedua arah waktu, jelaskan mengapa nilai eigen real harus nol.
48. Dua blok rotasi memiliki frekuensi sudut 2 dan 3. Tentukan periode bersama bagi solusi yang aktif di keduanya.
49. Dua blok rotasi memiliki frekuensi sudut 1 dan $\sqrt3$. Apakah solusi dengan kedua mode aktif periodik?
50. Dua blok rotasi seperti soal 49, tetapi nilai awal nol pada blok kedua. Apakah solusi nonkonstan periodik?
51. Untuk $A=\operatorname{diag}(1,-2)$, tulis matriks fundamental ternormalisasi $\Phi(t)$.
52. Untuk $A=\begin{pmatrix}0&1\\0&0\end{pmatrix}$, tulis $\Phi(t)$ dari rantai.
53. Hitung $\det\Phi(t)$ pada soal 52 dan jelaskan mengapa selalu invertibel.
54. Untuk matriks solusi invertibel $X(t)$ dengan $X'=AX$, hitung turunan $X^{-1}$.
55. Jika $\mathbf y$ solusi, buktikan $X^{-1}\mathbf y$ konstan.
56. Untuk $A=\operatorname{diag}(-1,3)$, hitung propagator $U(4,2)$ dan gunakan pada nilai awal $(2,1)^T$ di waktu 2.
57. Buktikan identitas $U(t,s)U(s,r)=U(t,r)$ dari definisi propagator.
58. Buktikan $U(t,s)^{-1}=U(s,t)$.
59. Mengapa untuk sistem konstan $U(t,s)=\Phi(t-s)$?
60. Untuk $x'=2t x$, hitung propagator $U(t,s)$ dan verifikasi terhadap persamaan.
61. Bandingkan $U(3,2)$ dan $U(1,0)$ pada soal 60. Apakah hanya selisih waktu menentukan propagator?
62. Untuk matriks berubah-waktu yang selalu skew-simetris, buktikan hasil kali titik dua solusi tetap.
63. Jelaskan mengapa teorema ketunggalan tetap diperlukan meskipun kita sudah menemukan $n$ solusi bebas linear.
64. Untuk sistem konstan, jelaskan mengapa mode Jordan yang derajat polinomialnya tinggi tetap meluruh bila bagian real nilai eigennya negatif.

## Pembahasan latihan

1. $\mathbf x'=A\mathbf x$ dengan $A=\begin{pmatrix}2&-1\\3&4\end{pmatrix}$.
2. Untuk konstanta $c,d$, $(c\mathbf x+d\mathbf y)'=cA\mathbf x+dA\mathbf y=A(c\mathbf x+d\mathbf y)$.
3. Turunan $-3e^{-3t}\mathbf v=e^{-3t}A\mathbf v$.
4. $\mathbf x(t)=(2e^{3t},5e^{-2t})^T$.
5. Nilai eigen 3 dan 1 dengan arah $(1,1)$ dan $(1,-1)$. Nilai awal $3(1,1)+(1,-1)$, sehingga $\mathbf x=3e^{3t}(1,1)^T+e^t(1,-1)^T$.
6. Nilai awal merupakan eigenvektor nilai 1. Solusi $e^{t-2}(1,-1)^T$.
7. $(e^{4t},2e^{4t},3e^{-t})^T$.
8. Nilai eigen empat mempunyai dua vektor eigen bebas linear, sehingga basis eigen lengkap dan sistem terdiagonalkan.
9. $\mathbf x=S\mathbf y$, maka $S\mathbf y'=AS\mathbf y=S\Lambda\mathbf y$, sehingga $\mathbf y'=\Lambda\mathbf y$.
10. $\lambda=1$ dengan vektor $(1,0)^T$, $\lambda=2$ dengan vektor $(1,1)^T$.
11. Nilai awal adalah eigenvektor nilai 2, sehingga $\mathbf x=e^{2t}(1,1)^T$.
12. Diferensiasi memberi $\lambda e^{\lambda(t-t_0)}\mathbf v=Ae^{\lambda(t-t_0)}\mathbf v$. Pada $t=t_0$, faktor eksponensial satu.
13. Nilai eigen 3, dan $(A-3I)\mathbf x=(x_2,0)^T=0$ memaksa $x_2=0$. Eigenspace bentang $\mathbf e_1$.
14. $(A-3I)\mathbf e_2=\mathbf e_1$, $(A-3I)\mathbf e_1=0$. Rantai $(\mathbf e_1,\mathbf e_2)$.
15. $\mathbf x=e^{3t}(t,1)^T$.
16. $\mathbf x=e^{-2t}(1+3t,3)^T$.
17. Turunan $e^{-2t}(1-6t,-6)^T$. Perkalian $A\mathbf x=e^{-2t}(-2(1+3t)+3,-6)^T$ sama.
18. Nilai eigen nol. Mode $\mathbf e_1$, $\mathbf e_2+t\mathbf e_1$, $\mathbf e_3+t\mathbf e_2+t^2\mathbf e_1/2$.
19. $\mathbf x=(1+2t+2t^2,2+4t,4)^T$.
20. Mode $e^{\lambda t}(\mathbf e_4+t\mathbf e_3+t^2\mathbf e_2/2+t^3\mathbf e_1/6)$.
21. Rantai terbesar panjang dua, karena blok $J_2(1)$.
22. Citra $A-I$ hanya bentang $\mathbf e_1$. Vektor $\mathbf e_3$ tidak berada dalam citra, sehingga tidak ada $\mathbf v$ dengan $(A-I)\mathbf v=\mathbf e_3$.
23. Jika kombinasi linear nol, pilih indeks terbesar $r$ dengan koefisien tak nol. Terapkan $(A-\lambda I)^{r-1}$, sehingga tersisa kelipatan bukan nol dari $\mathbf v_1$, kontradiksi.
24. Ukuran $3+2+1=6$. Rantai nilai nol memberi faktor hingga $1,t,t^2/2$, rantai $-2$ panjang dua memberi $e^{-2t}$ dikali faktor 1 atau $t$, dan rantai panjang satu memberi $e^{-2t}$ tanpa faktor polinomial tambahan.
25. $\lambda=\pm3i$.
26. $(\cos3t,\sin3t)^T$.
27. $2\pi/3$, karena frekuensi sudut 3.
28. $\mathbf x(t)=e^{-2t}(2\cos t+\sin t,2\sin t-\cos t)^T$.
29. Tidak. Norma $\sqrt5e^{-2t}$ berubah terhadap waktu dan meluruh menuju nol; lintasan bukan konstan.
30. $e^{pt}(\xi\cos qt-\eta\sin qt)$ dan $e^{pt}(\xi\sin qt+\eta\cos qt)$.
31. $e^t(-\sin2t,\cos2t)^T$.
32. Normanya $e^t$, meningkat.
33. $(\cos t-2\sin t,\sin t+2\cos t,4e^{-3t})^T$.
34. Kombinasi dari $e^{pt}\cos qt$, $e^{pt}\sin qt$, $t e^{pt}\cos qt$, dan $t e^{pt}\sin qt$ dikali vektor real koefisien.
35. Tulis $\mathbf z=\mathbf u+i\mathbf v$. Karena $A$ real, $\mathbf u'+i\mathbf v'=A\mathbf u+iA\mathbf v$. Kesamaan bagian real dan imajiner memberi dua sistem yang sama.
36. Stabil asimtotik; kedua nilai eigen negatif.
37. Stabil tetapi bukan stabil asimtotik; mode nol konstan untuk nilai awal pada arah kedua.
38. Tidak stabil, karena blok Jordan nilai nol panjang dua memberi solusi pertumbuhan linear $t$.
39. Stabil asimtotik. Walau ada faktor $t$, $te^{-t}$ menuju nol dan terbatas.
40. Stabil bukan asimtotik. Semua solusi berotasi dengan norma tetap; solusi bukan nol tidak menuju nol.
41. Jejak $-4\lt 0$, determinan $4+3=7\gt 0$. Stabil asimtotik.
42. Determinan $1-4=-3\lt 0$. Nilai eigen berbeda tanda dan real, sehingga sistem tidak stabil (sadel).
43. Nilai eigen real dengan tanda berlawanan dan bukan nol. Dalam basis eigen, solusi memiliki komponen $c_je^{\lambda_jt}$. Jika periodik dengan periode positif, setiap komponen memerlukan $c_j=0$ karena $e^{\lambda_jT}\ne1$. Maka hanya solusi nol yang periodik dalam arti konstan.
44. Diferensiasi $\|\mathbf x\|^2=\mathbf x^T\mathbf x$ memberi $\mathbf x^T(A^T+A)\mathbf x=0$, sehingga norma kuadrat konstan dan norma juga konstan.
45. $\omega=\sqrt{1+4+4}=3$. Nilai eigen $0,\pm3i$, periode semua solusi nonkonstan $2\pi/3$.
46. Fungsi konstan $\mathbf x=(1,2,2)^T$ karena $A(a,b,c)^T=0$.
47. Matriks real berukuran tiga memiliki polinomial karakteristik real berderajat ganjil, sehingga setidaknya satu akar real. Jika nilainya bukan nol, mode eksponensial tumbuh pada waktu maju atau mundur, bertentangan dengan keterbatasan.
48. $2T=2\pi m$ dan $3T=2\pi n$. Pilih $T=2\pi$, sehingga $m=2,n=3$. Ini juga periode positif bersama terkecil.
49. Tidak. Jika periode bersama ada, rasio frekuensi harus rasional, padahal $1/\sqrt3$ irasional.
50. Ya. Hanya mode frekuensi 1 yang aktif, sehingga periode $2\pi$ bagi solusi bukan nol pada blok pertama.
51. $\Phi(t)=\operatorname{diag}(e^t,e^{-2t})$.
52. $\Phi(t)=\begin{pmatrix}1&t\\0&1\end{pmatrix}$.
53. Determinan selalu satu. Karena bukan nol, matriks invertibel untuk semua waktu.
54. Dari $(X^{-1}X)'=0$, diperoleh $(X^{-1})'X+X^{-1}X'=0$, sehingga $(X^{-1})'=-X^{-1}X'X^{-1}=-X^{-1}A$.
55. Turunan $(X^{-1}\mathbf y)'=-X^{-1}A\mathbf y+X^{-1}A\mathbf y=0$. Jadi vektor konstan.
56. Selisih waktu dua, propagator $\operatorname{diag}(e^{-2},e^6)$. Hasil $(2e^{-2},e^6)^T$.
57. $U(t,s)U(s,r)=X(t)X(s)^{-1}X(s)X(r)^{-1}=X(t)X(r)^{-1}=U(t,r)$.
58. $U(t,s)U(s,t)=U(t,t)=I$, dan urutan sebaliknya juga identitas.
59. $\Phi(t-s)$ memenuhi $d\Phi(t-s)/dt=A\Phi(t-s)$ dan nilainya $I$ saat $t=s$. Ketunggalan IVP matriks kolom demi kolom memberi kesamaan dengan $U(t,s)$.
60. $U(t,s)=\exp(\int_s^t2u\,du)=e^{t^2-s^2}$. Turunan terhadap waktu $t$ adalah $2tU$, dan $U(s,s)=1$.
61. $U(3,2)=e^5$, sedangkan $U(1,0)=e$. Selisih waktu sama tetapi propagator berbeda karena koefisien bergantung pada waktu.
62. $(\mathbf x\cdot\mathbf y)'=\mathbf x^T(A(t)^T+A(t))\mathbf y=0$.
63. Kebebasan linear dan matriks awal invertibel menjamin bahwa untuk setiap nilai awal ada solusi dalam keluarga tersebut. Ketunggalan diperlukan untuk menyimpulkan bahwa tidak ada solusi lain yang memenuhi nilai awal sama di luar keluarga.
64. Untuk $p\lt 0$ dan pangkat tetap $k$, limit $t^ke^{pt}=t^k/e^{|p|t}=0$, misalnya melalui dominasi eksponensial atas polinomial. Faktor sinus dan kosinus terbatas tidak mengubah limit itu.

## Evaluasi mandiri

Setiap soal bernilai empat poin. Dalam persamaan mode, tunjukkan bagaimana nilai eigen atau kondisi rantai menentukan bentuk solusi. Untuk propagator, jangan bergantung pada definisi eksponensial matriks yang belum dibuktikan pada bagian ini.

1. Selesaikan sistem $A=\begin{pmatrix}4&1\\1&4\end{pmatrix}$ dengan nilai awal $(3,5)^T$ menggunakan basis eigen.
2. Selesaikan sistem $A=\begin{pmatrix}-2&1&0\\0&-2&1\\0&0&-2\end{pmatrix}$ dengan nilai awal $(1,2,3)^T$, lalu nyatakan kestabilannya.
3. Buktikan rumus mode rantai Jordan umum $\mathbf x_j(t)=e^{\lambda t}\sum_{k=0}^{j-1}t^k\mathbf v_{j-k}/k!$.
4. Selesaikan sistem $A=\begin{pmatrix}-1&-3\\3&-1\end{pmatrix}$ dengan nilai awal $(2,1)^T$, dan jelaskan perilaku norma.
5. Buktikan bahwa dua mode real dari satu pasangan eigen kompleks adalah bebas linear jika bagian imajiner nilai eigen bukan nol.
6. Untuk sistem real dua dimensi, buktikan $\tau\lt 0,\Delta\gt 0$ mengakibatkan stabil asimtotik, termasuk eigen berulang. Apakah $\tau=0,\Delta\gt 0$ menjamin stabil asimtotik?
7. Pada matriks skew-simetris tiga dimensi dengan $a=2,b=1,c=2$, tentukan periode nonkonstan dan buktikan norma tetap.
8. Buktikan solusi nonkonstan dalam dua blok rotasi frekuensi 1 dan $\sqrt2$ tidak periodik jika kedua blok aktif, tetapi norma tetap terbatas.
9. Andaikan matriks solusi $X(t)$ invertibel dan memenuhi $X'=AX$. Buktikan ketunggalan solusi dari identitas turunan invers, lalu rumuskan solusi IVP.
10. Buktikan sifat komposisi, invers dan translasi waktu propagator sistem konstan. Berikan satu contoh yang menunjukkan translasi waktu tidak berlaku umum bagi koefisien berubah.

## Pembahasan evaluasi

**1.** Nilai eigen 5 dan 3, dengan vektor eigen $(1,1)^T$ dan $(1,-1)^T$. Nilai awal $(3,5)$ memenuhi $c_1+c_2=3$, $c_1-c_2=5$, sehingga $c_1=4,c_2=-1$. Solusi

```math
\mathbf x(t)=4e^{5t}(1,1)^T-e^{3t}(1,-1)^T.
```

**2.** Rantai Jordan panjang tiga untuk nilai eigen -2 adalah basis koordinat standar. Mode berkoefisien awal 1, 2, 3 menghasilkan

```math
\mathbf x(t)=e^{-2t}(1+2t+3t^2/2,\ 2+3t,\ 3)^T.
```

Semua nilai eigen -2; faktor polinomial tumbuh lebih lambat daripada peluruhan eksponensial. Seluruh mode tetap terbatas dan menuju nol untuk waktu maju, jadi stabil asimtotik.

**3.** Dari rantai, $(A-\lambda I)\mathbf v_\ell=\mathbf v_{\ell-1}$ untuk $\ell\ge2$, dan nol pada $\ell=1$. Diferensiasi mode memberi

```math
\mathbf x_j'=\lambda\mathbf x_j+
e^{\lambda t}\sum_{k=1}^{j-1}\frac{t^{k-1}}{(k-1)!}\mathbf v_{j-k}.
```

Di sisi lain, $A\mathbf x_j$ sama dengan $\lambda\mathbf x_j$ ditambah

```math
e^{\lambda t}\sum_{k=0}^{j-2}\frac{t^k}{k!}\mathbf v_{j-k-1}.
```

Kedua jumlah sama setelah pergeseran indeks, sehingga $\mathbf x_j'=A\mathbf x_j$. Pada waktu nol, mode bernilai $\mathbf v_j$.

**4.** Matriks memiliki bentuk blok rotasi dengan $p=-1,q=3$. Solusi

```math
\mathbf x(t)=e^{-t}
\begin{pmatrix}
2\cos3t-\sin3t\\
2\sin3t+\cos3t
\end{pmatrix}.
```

Norma rotasi dari $(2,1)^T$ tetap $\sqrt5$, kemudian dikali $e^{-t}$. Jadi norma $\sqrt5e^{-t}$ meluruh menuju nol.

**5.** Misalkan $\lambda=p+iq$, $q\ne0$, dan eigenvektor $\xi+i\eta$. Jika $\xi,\eta$ bergantung linear atas real, eigenvektor kompleks tersebut merupakan kelipatan kompleks dari satu vektor real bukan nol. Maka vektor real itu memiliki nilai eigen nonreal, mustahil karena $A$ real. Karena keduanya bebas linear, pasangan mode pada setiap waktu didapat dari mereka melalui matriks rotasi berskala $e^{pt}\ne0$, yang invertibel. Jadi kedua mode real bebas linear.

**6.** Polinomial karakteristik $\lambda^2-\tau\lambda+\Delta$. Jika akar real, produk positif berarti tanda sama, jumlah negatif berarti keduanya negatif. Jika konjugat kompleks, bagian real masing-masing $\tau/2\lt 0$. Dengan demikian semua mode, termasuk yang memiliki faktor Jordan $t^k$, meluruh. Kestabilan asimtotik mengikuti dari keterbatasan operator waktu maju dan peluruhan semua mode. Untuk $\tau=0,\Delta\gt 0$, nilai eigen $\pm i\sqrt\Delta$ berbeda dan bagian real nol. Mode osilatori terbatas tetapi tidak menuju nol, sehingga stabil tetapi bukan stabil asimtotik.

**7.** $\omega=\sqrt{2^2+1^2+2^2}=3$. Nilai eigen $0,\pm3i$ sehingga periode solusi nonkonstan $2\pi/3$. Karena $A^T=-A$, diferensiasi norma kuadrat memberi $\mathbf x^T(A^T+A)\mathbf x=0$, maka norma tetap.

**8.** Jika kedua blok aktif, suatu periode $T\gt 0$ harus memenuhi $T=2\pi m$ dan $\sqrt2T=2\pi n$ bagi bilangan bulat $m,n$ positif. Pembagian memberi $\sqrt2=n/m$, bertentangan dengan irasionalitas. Kedua blok adalah rotasi, sehingga normanya tetap dan solusi keseluruhan terbatas walaupun tidak periodik.

**9.** Jika $\mathbf y$ adalah solusi, definisikan $\mathbf c=X^{-1}\mathbf y$. Identitas $(X^{-1})'=-X^{-1}X'X^{-1}=-X^{-1}A$ memberi $\mathbf c'=-X^{-1}A\mathbf y+X^{-1}A\mathbf y=0$. Jadi $\mathbf c$ konstan. Nilai awal $\mathbf y(t_0)=\mathbf w$ menentukan $\mathbf c=X(t_0)^{-1}\mathbf w$. Dengan demikian solusi unik

```math
\mathbf y(t)=X(t)X(t_0)^{-1}\mathbf w.
```

Ekspresi ini juga langsung memenuhi sistem dan nilai awal, sehingga membuktikan eksistensi pada seluruh interval tempat matriks solusi invertibel tersedia.

**10.** Definisikan $U(t,s)=X(t)X(s)^{-1}$. Perkalian langsung memberikan $U(t,s)U(s,r)=U(t,r)$, $U(s,s)=I$ dan $U(t,s)^{-1}=U(s,t)$. Untuk $A$ konstan, $\Phi(t-s)$ memenuhi $d\Phi(t-s)/dt=A\Phi(t-s)$ dengan nilai identitas saat $t=s$. Ketunggalan memberi $U(t,s)=\Phi(t-s)$.

Sebagai contoh koefisien berubah, ambil $x'=t x$. Propagatornya $U(t,s)=e^{(t^2-s^2)/2}$, sehingga $U(2,1)=e^{3/2}$ berbeda dari $U(1,0)=e^{1/2}$ meski selisih waktu sama.

### Kriteria penguasaan

Target minimal $32/40$. Kembali ke rantai Jordan bila soal 2–3 masih keliru. Ulangi bagian pasangan eigen kompleks dan kestabilan jika soal 4–8 belum dikuasai. Pada soal 9–10, bedakan eksistensi konstruksi matriks solusi dari pembuktian ketunggalan dan sifat propagator.

## Referensi dan audit cakupan

R5b Philip Korman, *Lectures on Linear Algebra and its Applications*, revisi 20 Agustus 2023, §§6.1–6.4 hlm. 192–228: solusi mode eigen real, nilai eigen berulang, pasangan eigen kompleks, kestabilan, sistem periodik tiga dimensi, rantai Jordan dan matriks fundamental. Sumber resmi: https://homepages.uc.edu/~kormanp/Text1.pdf.

Pembuktian mode rantai melalui diferensiasi jumlah berhingga, ketunggalan melalui turunan invers, dan perbedaan keterbatasan dengan periodisitas memperjelas dasar argumen. Syarat penting bahwa tidak semua eigenvektor dapat diperpanjang menjadi kepala rantai (meskipun multiplisitas berulang) dibuat eksplisit. Contoh frekuensi tak sebanding dan propagator dua waktu merupakan pengembangan pedagogis. Semua contoh serta latihan baru. Definisi eksponensial matriks melalui deret dan operasi matriks terkait, estimasi norma, serta pembahasan nonhomogen akan dikembangkan di bagian tersendiri.
