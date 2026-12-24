# Bab 22.1 B — Eksponensial matriks dan sistem dengan akar berulang

**Cakupan:** CII22.05–08. Prasyarat: Aljabar Linear (norma, keserupaan, determinan, bentuk Jordan), deret pangkat, bilangan kompleks, serta sistem linear homogen sebelumnya.

**Sumber:** R5b, Philip Korman, *Lectures on Linear Algebra and its Applications*, revisi resmi 20 Agustus 2023, [naskah penulis](https://homepages.uc.edu/~kormanp/Text1.pdf), §6.3 hlm. 207–213 dan §6.4 hlm. 214–228. R4 Spivak, *Calculus*, edisi 4, Bab 24 dan 27 sebagai landasan analisis deret pangkat real dan kompleks yang telah dibahas. Hasil aljabar Jordan (termasuk keberadaan rantai yang kompatibel) dibuktikan di domain Aljabar Linear; di sini kita menggunakannya untuk memecahkan sistem diferensial. Seluruh contoh dan soal berikut dikembangkan secara mandiri.

## CII22.05 — Definisi eksponensial matriks dan pembuktian konvergensi

### Mengapa bukan eksponensial setiap elemen?

Pada persamaan skalar $x'=ax$ dengan $x(0)=x_0$, solusi adalah $e^{at}x_0$.

Untuk sistem $x'=Ax$, vektor $x(t)$ memiliki $d$ komponen dan $A$ matriks persegi $d\times d$. Kita ingin formula yang sejenis, tetapi perkalian $A$ dengan $x$ menggabungkan banyak komponen sekaligus.

Definisi yang tepat menggunakan deret pangkat:

```math
e^{At}=\exp(tA)=\sum_{k=0}^\infty\frac{t^kA^k}{k!}.
```

Di sini $A^0=I_d$, identitas, dan $A^k$ adalah perkalian matriks berulang, bukan pemangkatan setiap entri.

Untuk matriks nol $O$, semua pangkat positif nol, sehingga $e^O=I_d$. Jika kita mengambil eksponensial setiap entri nol, hasilnya matriks penuh angka satu, berbeda dari identitas. Ini menunjukkan bahwa dua operasi tersebut berbeda secara mendasar.

**Istilah.** *Eksponensial* berkaitan dengan eksponen, dari Latin *exponere* (menempatkan atau mengungkapkan). *Deret matriks* merupakan deret dalam ruang vektor matriks. Kita tetap harus membuktikan bahwa limit ada, seperti saat mendefinisikan eksponensial skalar.

### Norma Frobenius

Untuk matriks real atau kompleks $A=(a_{ij})$,

```math
\|A\|_F=\left(\sum_{i,j}|a_{ij}|^2\right)^{1/2}.
```

Norma ini adalah panjang Euclidean ketika seluruh entri matriks dibaca sebagai satu vektor. Nama Frobenius menghormati Ferdinand Georg Frobenius (1849–1917).

Sifat segitiga mengikuti ketaksamaan Cauchy–Schwarz pada vektor entri. Untuk setiap $x$, Cauchy–Schwarz per baris memberi

```math
\|Ax\|_2^2
=\sum_i\left|\sum_j a_{ij}x_j\right|^2
\le\sum_i\sum_j|a_{ij}|^2\,\|x\|_2^2
=\|A\|_F^2\|x\|_2^2.
```

Untuk matriks $B$ dengan kolom $b_j$, maka

```math
\|AB\|_F^2=\sum_j\|Ab_j\|_2^2
\le\|A\|_F^2\sum_j\|b_j\|_2^2
=\|A\|_F^2\|B\|_F^2.
```

Jadi $\|AB\|_F\le\|A\|_F\|B\|_F$; sifat ini disebut submultiplikatif.

Namun $\|I_d\|_F=\sqrt d$, bukan satu kecuali $d=1$. Ini penting untuk suku konstan deret.

Norma operator Euclidean didefinisikan sebagai

```math
\|A\|_2=\sup_{\|x\|_2=1}\|Ax\|_2.
```

Definisi memberi $\|Ax\|_2\le\|A\|_2\|x\|_2$; penerapan dua kali memberi submultiplikativitas. Untuk identitas, $\|I_d\|_2=1$.

Dua norma ini tidak identik. Dari pembuktian tadi, $\|A\|_2\le\|A\|_F$.

### Konvergensi, termasuk satu koreksi sumber

Untuk $k\ge1$, submultiplikativitas Frobenius memberi $\|A^k\|_F\le\|A\|_F^k$. Maka

```math
\sum_{k=0}^\infty\left\|\frac{t^kA^k}{k!}\right\|_F
\le\sqrt d+\sum_{k=1}^\infty\frac{(|t|\|A\|_F)^k}{k!}
=\sqrt d+e^{|t|\|A\|_F}-1.
```

Jumlah kanan hingga bagi setiap $t$ real atau kompleks.

Setiap entri mempunyai modulus dibatasi norma Frobenius. Dengan pembandingan, setiap deret entri konvergen mutlak. Karena hanya ada $d^2$ entri, limit entri juga memberi limit dalam norma Frobenius.

**Koreksi R5b hlm. 211 dan 213, khususnya latihan 11:** ketaksamaan $\|e^A\|_F\le e^{\|A\|_F}$ tidak benar untuk semua matriks, sebab untuk $A=O$ dan $d\gt 1$, ruas kiri $\sqrt d$ dan ruas kanan satu. Ketaksamaan yang benar adalah bentuk $\sqrt d+e^{\|A\|_F}-1$ di atas. Bila menggunakan norma operator, kita boleh menulis

```math
\|e^{At}\|_2\le e^{|t|\|A\|_2},
```

karena suku identitas sekarang memiliki norma satu.

### Konvergensi seragam pada interval kompak

Pada $|t|\le T$, batas norma suku untuk $k\ge1$ adalah $(T\|A\|_F)^k/k!$. Deret batas konvergen dan tidak bergantung pada $t$. Maka ekor deret matriks mengecil seragam pada interval ini (uji M Weierstrass per entri atau estimasi langsung).

Deret calon turunan memiliki suku

```math
\frac{t^{k-1}A^k}{(k-1)!},\qquad k\ge1,
```

dan normanya paling besar $\|A\|_F(T\|A\|_F)^{k-1}/(k-1)!$ pada interval tersebut. Deret turunan juga seragam konvergen.

Bukti termwise: jumlah parsial $S_n(t)$ polinom matriks memenuhi $S_n(t)=I+\int_0^t S_n'(s)\,ds$. Karena $S_n'$ menuju fungsi kontinu $H$ seragam pada interval kompak, integralnya menuju integral $H$, dengan galat dibatasi panjang interval kali galat seragam. Ambil limit dan gunakan teorema dasar kalkulus. Jadi $E(t)=e^{At}$ terdiferensialkan dan

```math
E'(t)=\sum_{k=1}^\infty\frac{t^{k-1}A^k}{(k-1)!}=Ae^{At}=e^{At}A.
```

Kesamaan terakhir karena setiap pangkat $A$ komutatif dengan $A$ sendiri. Dengan mengulangi, $E^{(j)}(t)=A^je^{At}$.

**Makna pengetahuan.** Tanpa konvergensi seragam atau estimasi turunan yang sesuai, memindah turunan ke dalam deret tak hingga bukan aturan otomatis. Di sini kita telah menunjukkan batas yang membenarkan perpindahan.

## CII22.06 — Hukum eksponensial, sistem awal, dan komutasi

### Matriks yang saling komutatif

Dua matriks berukuran sama komutatif bila $AB=BA$. Istilah *komutatif* dari Latin *commutare*, menukar.

Jika $A$ dan $B$ komutatif, identitas binomial $(A+B)^n=\sum_{k=0}^n\binom nkA^kB^{n-k}$ berlaku melalui induksi, karena faktor boleh ditukar.

Perkalian dua deret eksponensial menghasilkan jumlah ganda yang mutlak konvergen dalam norma (gunakan submultiplikativitas dan hasil konvergensi). Kelompokkan menurut jumlah indeks:

```math
e^Ae^B=\sum_{n=0}^\infty\sum_{k=0}^n\frac{A^kB^{n-k}}{k!(n-k)!}
=\sum_{n=0}^\infty\frac{(A+B)^n}{n!}=e^{A+B}.
```

Ini membuktikan $e^{A+B}=e^Ae^B=e^Be^A$ jika $AB=BA$. Tidak berarti syarat komutasi diperlukan untuk setiap kesamaan kebetulan pada satu nilai parameter, tetapi tanpa syarat itu identitas tidak terjamin.

**Contoh nonkomutatif.** Ambil

```math
A=\begin{pmatrix}0&2\\0&0\end{pmatrix},
\qquad B=\begin{pmatrix}0&0\\1&0\end{pmatrix}.
```

Karena $A^2=B^2=O$,

```math
e^A=I+A,\qquad e^B=I+B,\qquad
e^Ae^B=\begin{pmatrix}3&2\\1&1\end{pmatrix}.
```

Tetapi $C=A+B$ memenuhi $C^2=2I$. Pemisahan suku genap dan ganjil memberi

```math
e^C=\cosh(\sqrt2)I+\frac{\sinh(\sqrt2)}{\sqrt2}C.
```

Kedua entri diagonal $e^C$ sama; entri diagonal $e^Ae^B$ adalah tiga dan satu. Jadi kedua hasil berbeda.

### Identitas, kebalikan, kelompok satu parameter

Karena $A$ dan $-A$ komutatif, $e^Ae^{-A}=I$. Dengan demikian $e^A$ invertibel untuk setiap matriks persegi $A$, walaupun $A$ sendiri singular.

Secara khusus,

```math
(e^{At})^{-1}=e^{-At},\qquad
e^{At}e^{As}=e^{A(t+s)}.
```

Fungsi waktu $E(t)=e^{At}$ mempunyai sifat kelompok satu parameter: $E(0)=I$, $E(s+t)=E(s)E(t)$, dan $E(-t)=E(t)^{-1}$. Untuk $t\ge0$ saja, kita menyebut keluarga ini semikelompok.

Untuk bilangan bulat $m$, $(e^A)^m=e^{mA}$ termasuk $m=0$ dan bilangan negatif, dari identitas tersebut.

### Solusi sistem dan keunikan

Untuk matriks konstan $A$ dan data awal $x(t_0)=x_0$,

```math
x(t)=e^{A(t-t_0)}x_0
```

memenuhi $x'=Ax$ dan data awal karena $E'=AE$ serta $E(0)=I$.

Buktikan tidak ada solusi lain. Untuk solusi apa pun $x(t)$ pada interval yang memuat $t_0$, definisikan $v(t)=e^{-A(t-t_0)}x(t)$.

```math
v'=-Ae^{-A(t-t_0)}x+e^{-A(t-t_0)}Ax=0.
```

Maka $v(t)$ konstan sama dengan $x_0$. Kalikan kembali dengan $e^{A(t-t_0)}$ untuk memperoleh formula tadi.

Ini pembuktian eksistensi dan keunikan khusus sistem linear homogen berkoefisien konstan. Untuk $A=A(t)$ yang berubah, pada umumnya $\exp(\int A(t)\,dt)$ tidak langsung memberikan solusi; matriks pada waktu berbeda mungkin tidak komutatif.

**Matriks fundamental.** Kolom dari $E(t)$ adalah solusi dengan data awal masing-masing vektor standar. Matriksnya invertibel, sehingga kolom independen pada setiap waktu. Kita menyebut $E(t)$ matriks fundamental ternormalisasi pada nol. Sebuah matriks fundamental lain dapat ditulis $E(t)C$ dengan $C$ konstan invertibel; ia tidak harus sama dengan identitas pada nol.

### Contoh terhitung: diagonal, rotasi, dan proyektor

Jika $D=\operatorname{diag}(2,-3,0)$,

```math
e^{Dt}=\operatorname{diag}(e^{2t},e^{-3t},1).
```

Jika $J=\begin{pmatrix}0&-1\\1&0\end{pmatrix}$, maka $J^2=-I$. Pisahkan suku genap dan ganjil:

```math
e^{\theta J}=\cos\theta\,I+\sin\theta\,J
=\begin{pmatrix}\cos\theta&-\sin\theta\\\sin\theta&\cos\theta\end{pmatrix}.
```

Jadi eksponensial matriks dapat merupakan rotasi, bukan pertumbuhan.

Jika $P^2=P$ (proyektor idempoten), pangkat positif semua $P$, sehingga

```math
e^{tP}=I+(e^t-1)P.
```

Pada citra $P$, faktor skala $e^t$; pada kernel $P$, faktor satu. Perhatikan bahwa $\exp(tP)$ sendiri bukan proyektor pada umumnya.

## CII22.07 — Keserupaan, spektrum, determinan, simetri, dan sinus matriks

### Keserupaan dan vektor eigen

Jika $A=SBS^{-1}$ dengan $S$ invertibel, induksi memberi $A^k=SB^kS^{-1}$, termasuk $k=0$. Karena perkalian matriks tetap kontinu dalam norma, mengambil limit memberi

```math
e^{At}=Se^{Bt}S^{-1}.
```

Khususnya untuk diagonalizable $A=SDS^{-1}$, kita menghitung eksponensial diagonal $D$ lalu mengubah basis kembali.

Jika $Av=\lambda v$, $v\ne0$, maka $A^kv=\lambda^kv$, sehingga $e^{At}v=e^{t\lambda}v$. Setiap vektor eigen $A$ juga vektor eigen $e^{At}$.

Arah kebalikannya tidak otomatis. Sebagai contoh, rotasi $J$ dengan $J^2=-I$ memenuhi $e^{2\pi J}=I$. Setiap vektor nonnol merupakan vektor eigen eksponensial tersebut, tetapi tidak setiap vektor merupakan vektor eigen $J$ (bahkan tidak ada vektor eigen real nonnol).

Untuk menyatakan seluruh spektrum, termasuk multiplicity, gunakan bentuk segitiga atas atas $\mathbb C$ (atau bentuk Jordan dari Aljabar Linear). Jika entri diagonal $B$ adalah $\lambda_j$, maka semua $B^k$ segitiga atas dengan diagonal $\lambda_j^k$. Jadi $e^B$ segitiga atas dengan entri diagonal $e^{\lambda_j}$. Spektrum eksponensial persis keluarga tersebut, dihitung dengan multiplicity, meskipun beberapa nilai dapat berimpit.

### Determinan dan trace

*Trace* atau jejak matriks ialah jumlah entri diagonal. Trace invarian terhadap keserupaan.

Dengan bentuk segitiga atas tadi,

```math
\det(e^{At})=\prod_{j=1}^d e^{t\lambda_j}
=e^{t\sum_j\lambda_j}
=e^{t\operatorname{tr}A}.
```

Pembuktian ini tidak memerlukan $A$ diagonalizable. Untuk real $A$ dan $t$ real, determinan selalu positif.

Contoh $A=\begin{pmatrix}2&1\\0&-5\end{pmatrix}$ memiliki trace $-3$. Maka $\det(e^{At})=e^{-3t}$, walaupun kita belum menghitung entri luar diagonal. Ini dapat menjadi pemeriksaan independen.

### Transpose, simetris dan skew-simetris

Karena $(A^k)^T=(A^T)^k$, transposisi per suku memberi

```math
(e^A)^T=e^{A^T}.
```

Untuk matriks real simetris $A^T=A$, eksponensial juga simetris. Ia positif definit untuk semua $t$ real:

```math
x^Te^{At}x
=x^T(e^{At/2})^Te^{At/2}x
=\|e^{At/2}x\|_2^2\gt 0\qquad(x\ne0).
```

Ketaksamaan ketat mengikuti invertibilitas eksponensial.

Untuk real skew-simetris, $A^T=-A$, maka

```math
(e^{At})^Te^{At}=e^{-At}e^{At}=I.
```

Jadi eksponensial ortogonal. Selain itu trace $A=0$ karena diagonal skew-simetris nol, maka determinan eksponensial satu. Untuk solusi $x'=Ax$ dengan $A$ demikian, panjang dan produk titik dua solusi dipertahankan.

Bahkan jika $A=A(t)$ skew-simetris setiap waktu dan kontinu, kita dapat membuktikan konservasi produk titik tanpa formula eksponensial:

```math
\frac{d}{dt}(x^Ty)=x^T(A(t)^T+A(t))y=0.
```

Matriks fundamental yang identitas pada awal memiliki kolom ortonormal sepanjang waktu. Matriks fundamental sembarang dengan kolom awal tidak ortonormal tidak wajib ortogonal; normalisasi adalah hipotesis penting.

### Fungsi trigonometrik matriks

Definisikan

```math
\sin A=\sum_{k=0}^\infty\frac{(-1)^kA^{2k+1}}{(2k+1)!},\qquad
\cos A=\sum_{k=0}^\infty\frac{(-1)^kA^{2k}}{(2k)!}.
```

Kedua deret mutlak konvergen melalui batas norma eksponensial, dengan suku identitas terpisah untuk norma Frobenius.

Semua pangkat matriks yang sama komutatif, sehingga Euler matriks berlaku:

```math
e^{iA}=\cos A+i\sin A.
```

Kita juga memperoleh $\sin^2A+\cos^2A=I$ dengan formula eksponensial dan $e^{iA}e^{-iA}=I$.

Diferensiasi terhadap skalar $t$ memberi

```math
\frac{d}{dt}\sin(tA)=A\cos(tA),\qquad
\frac{d}{dt}\cos(tA)=-A\sin(tA).
```

Pembuktian batas seragam sama dengan deret eksponensial.

**Contoh nilpoten.** Jika $K^4=O$, maka $\sin(tK)=tK-t^3K^3/6$ dan $\cos(tK)=I-t^2K^2/2$. Untuk matriks nilpoten tidak perlu menghitung ekor tak hingga karena semua pangkat berikutnya nol.

Jangan menggunakan batas skalar real $|\sin t|\le1$ sebagai batas universal norma sinus matriks. Untuk $J$ rotasi di atas, $\sin(tJ)=\sinh(t)J$, yang normanya tumbuh ketika $t$ membesar.

## CII22.08 — Rantai Jordan, realifikasi, dan dua konsep peluruhan

### Rantai vektor eigen diperumum

Jika akar $\lambda$ berulang, eigenspace dapat memiliki dimensi kurang dari multiplicity aljabar. Di sini hasil Aljabar Linear tentang basis rantai Jordan diperlukan.

Tetapkan $N=A-\lambda I$. Sebuah vektor $w_m$ berperingkat generalisasi $m$ berarti

```math
N^m w_m=0,\qquad N^{m-1}w_m\ne0.
```

Tetapkan $w_{m-1}=Nw_m,\ldots,w_1=N^{m-1}w_m$. Dengan demikian $Nw_1=0$ dan $Nw_j=w_{j-1}$ untuk $j\ge2$.

Rantai independen: bila $\sum_{j=1}^m c_jw_j=0$, aplikasikan $N^{m-1}$ untuk memperoleh $c_mw_1=0$ sehingga $c_m=0$. Setelah menghapus suku itu, aplikasikan $N^{m-2}$ untuk mendapat $c_{m-1}=0$. Ulangi. Semua koefisien nol.

Dalam basis rantai yang urut dari eigenvector ke vektor generalisasi tertinggi, pembatasan $A$ mempunyai blok Jordan $J_\lambda=\lambda I+K_m$, dengan $K_m$ bernilai satu pada superdiagonal dan nol di tempat lain. Karena $K_m^m=O$,

```math
e^{J_\lambda t}
=e^{\lambda t}\sum_{k=0}^{m-1}\frac{t^kK_m^k}{k!}.
```

Untuk vektor rantai ke-$j$:

```math
e^{At}w_j=e^{\lambda t}
\sum_{k=0}^{j-1}\frac{t^k}{k!}w_{j-k}.
```

Buktinya: $\lambda I$ komutatif dengan $N$, jadi faktorkan eksponensial. Pada $w_j$, pangkat $N^k$ menghasilkan $w_{j-k}$ sampai $k=j-1$ dan nol setelahnya.

Dari setiap rantai independen didapat keluarga solusi independen, sebab mengevaluasi pada $t=0$ mengembalikan vektor awal. Untuk semua rantai dari basis Jordan yang kompatibel, keluarga ini memberi seluruh ruang solusi.

**Peringatan sumber.** R5b §6.4 menggunakan konstruksi rantai. Tidak boleh memilih basis eigenspace sembarang kemudian menganggap semua vektornya dapat diperpanjang menjadi rantai dengan panjang yang diinginkan. Basis harus kompatibel dengan filtrasi kernel pangkat $N$; bukti keberadaan telah diberikan di Aljabar Linear. Rumus eksponensial ini tidak bergantung pada pilihan rantai tertentu yang tidak sah.

### Rantai panjang tiga dan empat

Contoh pertama:

```math
A=\begin{pmatrix}-1&2&0\\0&-1&2\\0&0&-1\end{pmatrix}.
```

Tuliskan $A=-I+N$, dengan superdiagonal dua. $N^3=0$. Maka

```math
e^{At}=e^{-t}\begin{pmatrix}1&2t&2t^2\\0&1&2t\\0&0&1\end{pmatrix}.
```

Untuk data awal $x(0)=(0,1,2)^T$, hasilnya $e^{-t}(2t+4t^2,1+4t,2)^T$. Cek waktu nol dan turunan langsung.

Contoh rantai panjang empat yang tidak mengikuti urutan standar: definisikan $N$ dengan $Ne_1=e_4$, $Ne_4=e_2$, $Ne_2=e_3$, $Ne_3=0$. Maka $w_4=e_1,w_3=e_4,w_2=e_2,w_1=e_3$. Untuk $A=-2I+N$,

```math
e^{At}e_1=e^{-2t}\left(e_1+te_4+\frac{t^2}{2}e_2+\frac{t^3}{6}e_3\right).
```

Vektor basis lain mengikuti panjang rantainya masing-masing. Ini menunjukkan bahwa rantai adalah hubungan aksi operator, bukan urutan nomor koordinat.

### Akar kompleks dan realifikasi

Untuk matriks real, setiap rantai bagi $\lambda=\alpha+i\beta$ memiliki rantai konjugat bagi $\overline\lambda$, dengan $\beta\ne0$.

Jika $w_j=p_j+iq_j$ dengan $p_j,q_j$ real, solusi kompleks $z_j(t)=e^{At}w_j$ menghasilkan dua solusi real $\operatorname{Re}z_j(t)$ dan $\operatorname{Im}z_j(t)$, karena $A$ real.

Tulis

```math
P_j(t)=\sum_{k=0}^{j-1}\frac{t^k}{k!}p_{j-k},\qquad
Q_j(t)=\sum_{k=0}^{j-1}\frac{t^k}{k!}q_{j-k}.
```

Dengan Euler, kedua solusi real adalah

```math
e^{\alpha t}\left(\cos\beta t\,P_j(t)-\sin\beta t\,Q_j(t)\right),
```

```math
e^{\alpha t}\left(\sin\beta t\,P_j(t)+\cos\beta t\,Q_j(t)\right).
```

Independensi: rantai untuk $\lambda$ dan $\overline\lambda$ berada di eigenspace diperumum yang berbeda dan independen. Jika kombinasi real dari $p_j,q_j$ nol, tuliskan $p_j=(w_j+\overline w_j)/2$ dan $q_j=(w_j-\overline w_j)/(2i)$. Independensi gabungan rantai kompleks memaksa semua koefisien nol. Jadi sepasang rantai panjang $m$ menghasilkan $2m$ solusi real independen.

Contoh blok real ukuran empat: dengan $R=\begin{pmatrix}-2&-3\\3&-2\end{pmatrix}$, ambil

```math
A=\begin{pmatrix}R&I_2\\O&R\end{pmatrix}.
```

Pisahkan diagonal blok $\operatorname{diag}(R,R)$ dan blok nilpoten dengan $I_2$ pada kanan atas. Keduanya komutatif, sehingga

```math
e^{At}=\begin{pmatrix}e^{Rt}&te^{Rt}\\O&e^{Rt}\end{pmatrix},
\qquad e^{Rt}=e^{-2t}\begin{pmatrix}\cos3t&-\sin3t\\\sin3t&\cos3t\end{pmatrix}.
```

Ini versi real dari pasangan rantai kompleks panjang dua.

### Peluruhan waktu kontinu

Setiap blok Jordan menghasilkan istilah $t^ke^{\lambda t}$. Jika $\operatorname{Re}\lambda\lt 0$, semua istilah ini menuju nol saat $t\to+\infty$: eksponensial peluruhan mengalahkan pangkat tetap (Bab deret dan eksponensial).

Karena jumlah blok berhingga dan keserupaan kontinu, $e^{At}\to O$ jika semua bagian real eigenvalue negatif.

Sebaliknya, jika $e^{At}\to O$, ambil eigenvector kompleks $v$. $e^{At}v=e^{t\lambda}v\to0$ mengharuskan $e^{t\operatorname{Re}\lambda}\to0$, sehingga bagian real semua eigenvalue negatif. Jadi syarat ini perlu dan cukup.

Bila bagian real sebuah eigenvalue nol, eigenvector sendiri tidak meluruh, dan rantai panjang lebih dari satu dapat memberi pertumbuhan polinomial. Bila ada bagian real positif, terdapat mode yang tumbuh. Jika semua bagian real tidak positif dan semua blok untuk bagian real nol berukuran satu, seluruh $e^{At}$ terbatas untuk $t\ge0$. Jika blok pada bagian real nol berukuran lebih dari satu, ambil vektor tertinggi rantai; suku pangkat tertinggi tidak dapat dibatalkan dalam koordinat basis, sehingga eksponensial tidak terbatas.

Semua bagian real negatif menjamin peluruhan asimtotik, bukan norma solusi mesti monoton. Contoh $A=\begin{pmatrix}-1&100\\0&-1\end{pmatrix}$ memberi $e^{At}=e^{-t}\begin{pmatrix}1&100t\\0&1\end{pmatrix}$. Untuk data $(0,1)^T$ dan $t=1$, norma solusi $\sqrt{10001}/e\gt 1$ meskipun akhirnya turun menuju nol.

### Peluruhan iterasi diskret

Untuk sistem diskret $x_{n+1}=Ax_n$, solusi $A^nx_0$. Syarat peluruhan adalah $|\lambda|\lt 1$, bukan bagian real negatif.

Untuk blok $J_\lambda=\lambda I+K_m$, binomial memberi

```math
J_\lambda^n=\sum_{k=0}^{\min(n,m-1)}
\binom nk\lambda^{n-k}K_m^k.
```

Batas atas indeks menghindari pangkat negatif ketika $n$ kecil. Jika $\lambda=0$, blok nilpoten dan $J_0^n=O$ untuk $n\ge m$; gunakan $0^0=1$ hanya pada suku binomial dengan eksponen nol.

Untuk $0\lt |\lambda|\lt 1$, setiap istilah dibatasi konstanta kali $n^k|\lambda|^{n-k}$, yang menuju nol dan bahkan dijumlahkan mutlak terhadap $n$, melalui uji rasio untuk $n^k|\lambda|^n$. Maka bila setiap eigenvalue bermodulus kurang dari satu, $A^n\to O$ dan $\sum A^n$ konvergen.

Identitas berhingga

```math
(I-A)\sum_{n=0}^NA^n=I-A^{N+1}
```

setelah limit memberi $(I-A)\sum_{n=0}^\infty A^n=I$. Matriks $I-A$ invertibel karena satu bukan eigenvalue $A$. Jadi

```math
\sum_{n=0}^\infty A^n=(I-A)^{-1}.
```

Sebaliknya, $A^n\to0$ mengharuskan setiap $|\lambda|\lt 1$ dari aksi pada eigenvector. Jika deret matriks konvergen, sukunya harus menuju nol, sehingga syarat yang sama perlu.

Untuk diagonalizable $A=SDS^{-1}$, bahkan $\|A^n\|_F\le\|S\|_F\|S^{-1}\|_F\sqrt d\,\rho(A)^n$ bagi $n\ge1$, dengan $\rho(A)=\max|\lambda_i|$; ini langsung dari diagonal. Pada blok tak diagonalizable, faktor polinomial perlu dipertimbangkan.

**Hubungan kedua model.** Jika mengambil sampel solusi kontinu setiap $\Delta\gt 0$, evolusinya menjadi $x_{n+1}=Bx_n$ dengan $B=e^{\Delta A}$. Eigenvalue $B$ adalah $e^{\Delta\lambda}$. Modulusnya kurang dari satu tepat ketika $\operatorname{Re}\lambda\lt 0$. Ini bukan alasan memakai $|\lambda(A)|\lt 1$ langsung pada model kontinu.

**Pemeriksaan sumber tambahan.** R5b §6.4 hlm. 223 merujuk rantai eigenvalue pertama contoh sembilan dimensi sebagai $2$ padahal pada matriks blok dan rumus solusi sebelumnya ia $-2$. Pada hlm. 226 latihan 1(d), sistem pertukaran koordinat pertama dan ketiga dengan data $(1,2,3)^T$ harus memiliki komponen tengah $2e^t$; komponen ketiga $2e^t+e^{-t}$. Urutan dua komponen terakhir pada jawaban cetak perlu diperbaiki. Latihan 7 hlm. 228 memberi binomial Jordan diskret; batas indeks yang eksplisit di sini menangani $n$ kecil dan $\lambda=0$.

## Latihan bertahap

### A — Norma dan definisi (1–12)

1. Hitung $\|\operatorname{diag}(3,-4)\|_F$.
2. Hitung $\|I_5\|_F$ dan $\|I_5\|_2$.
3. Hitung norma Frobenius matriks $\begin{pmatrix}1&i\\2&-i\end{pmatrix}$.
4. Buktikan setiap entri matriks memiliki modulus tidak lebih dari norma Frobenius.
5. Hitung $e^{tO}$ untuk matriks nol ukuran tiga.
6. Hitung $e^{t\operatorname{diag}(1,0,-2)}$.
7. Jika $A^2=O$, tentukan eksponensial dan turunannya.
8. Jika $A^3=O$, tentukan eksponensial hingga bentuk berhingga.
9. Untuk matriks ukuran empat dengan $\|A\|_F=2$, berikan batas Frobenius $\|e^A\|_F$ yang sah.
10. Untuk matriks ukuran empat dengan $\|A\|_2=2$, berikan batas operator $\|e^{3A}\|_2$.
11. Buktikan deret $\sum t^kA^k/k!$ konvergen seragam pada $|t|\le5$.
12. Buktikan $d^3e^{At}/dt^3=A^3e^{At}$.

### B — Komutasi, invers, dan solusi (13–25)

13. Jika $A$ adalah matriks persegi, buktikan $e^{A+4I}=e^4e^A$.
14. Hitung $(e^{2A})^{-3}$.
15. Buktikan $e^{A^2}e^{3A}=e^{A^2+3A}$.
16. Untuk $A=\begin{pmatrix}0&3\\0&0\end{pmatrix}$, $B=\begin{pmatrix}0&0\\2&0\end{pmatrix}$, hitung $e^Ae^B$ dan $e^Be^A$.
17. Dengan $A,B$ soal 16, jelaskan apakah $e^{A+B}=e^Ae^B$.
18. Selesaikan $x'=\operatorname{diag}(-2,3)x$ dengan $x(0)=(4,5)^T$.
19. Selesaikan $x'=\begin{pmatrix}0&2\\0&0\end{pmatrix}x$, $x(1)=(1,3)^T$.
20. Hitung $e^{tA}$ bila $A=\begin{pmatrix}0&-2\\2&0\end{pmatrix}$.
21. Gunakan soal 20 untuk menentukan posisi pada waktu $\pi/4$ jika posisi awal $(1,2)^T$.
22. Jika $P^2=P$, buktikan $e^{tP}x=x$ bagi $x\in\ker P$.
23. Jika $P^2=P$ dan $x\in\operatorname{im}P$, tentukan $e^{tP}x$.
24. Buktikan $(e^{At})^{-1}=e^{-At}$, termasuk ketika $A$ singular.
25. Jika $X(t)=e^{At}C$ dengan $C$ invertibel, buktikan $X$ matriks fundamental dan tentukan $X(0)$.

### C — Spektrum, simetri, dan sinus (26–37)

26. Jika $Av=-2v$, tentukan $e^{3A}v$.
27. Jika $A$ real segitiga atas dengan diagonal $1,-2,4$, hitung $\det(e^{At})$.
28. Untuk $A=\begin{pmatrix}-3&1\\0&-3\end{pmatrix}$, tentukan spektrum $e^A$ dengan multiplicity.
29. Jika $A^T=A$, buktikan $e^A$ simetris.
30. Jika $A$ simetris real, buktikan $x^Te^{tA}x\gt 0$ untuk $x\ne0$.
31. Jika $A^T=-A$ real, hitung determinan $e^{At}$.
32. Jika $A(t)^T=-A(t)$ kontinu real, buktikan panjang suatu solusi $x'=A(t)x$ tetap.
33. Hitung $\sin(tA)$ bila $A^2=O$.
34. Hitung $\cos(tA)$ bila $A^3=O$.
35. Jika $A^4=O$, tentukan $\sin^2(tA)+\cos^2(tA)$ dengan perkalian polinom.
36. Jika $A^2=-4I$, tentukan $\sin(tA)$ dan $\cos(tA)$.
37. Untuk $A^2=-I$, jelaskan mengapa norma $\sin(tA)$ tidak dibatasi satu pada semua $t$ real.

### D — Jordan dan peluruhan (38–50)

38. Tentukan $e^{At}$ untuk $A=\begin{pmatrix}5&3\\0&5\end{pmatrix}$.
39. Tentukan $e^{At}$ untuk $A=\begin{pmatrix}-2&1&0\\0&-2&1\\0&0&-2\end{pmatrix}$.
40. Untuk soal 39, selesaikan $x'=Ax$, $x(0)=(2,1,4)^T$.
41. Definisikan $Ne_2=e_1$, $Ne_3=e_2$, $Ne_4=e_3$, $Ne_1=0$. Untuk $A=3I+N$, hitung $e^{At}e_4$.
42. Jika $w_3$ memenuhi $(A+2I)^3w_3=0$ dan $(A+2I)^2w_3\ne0$, tulis solusi dengan data awal $w_3$ memakai dua vektor rantai berikutnya.
43. Bila sebuah matriks kompleks mempunyai rantai panjang $3$ dan $2$ pada $\lambda=1+i$ serta rantai konjugat yang sama, berapa dimensi ruang solusi real terkait untuk matriks real?
44. Jika $R=\begin{pmatrix}-1&-4\\4&-1\end{pmatrix}$, tentukan $e^{Rt}$.
45. Tentukan apakah $e^{At}\to O$ untuk matriks dengan eigenvalue $-2, -3+4i,-3-4i$.
46. Tentukan apakah $A^n\to O$ untuk matriks dengan eigenvalue pada soal 45.
47. Jika $A=J_3(1/2)$ (blok Jordan panjang tiga, superdiagonal satu), hitung $A^2$ dan jelaskan mengapa $A^n\to O$.
48. Jika $A=J_4(0)$, tentukan kapan $A^n$ pasti nol.
49. Hitung $\sum_{n=0}^\infty A^n$ bila $A=\begin{pmatrix}1/2&1\\0&1/2\end{pmatrix}$.
50. Beri contoh matriks dengan semua eigenvalue bagian real negatif tetapi beberapa solusi $\|x(t)\|_2$ mula-mula bertambah.

## Pembahasan latihan

### A

1. $\sqrt{9+16}=5$.
2. $\|I_5\|_F=\sqrt5$, $\|I_5\|_2=1$.
3. Jumlah kuadrat modulus $1+1+4+1=7$, norma $\sqrt7$.
4. $\sum_{i,j}|a_{ij}|^2\ge |a_{pq}|^2$ bagi setiap $p,q$. Ambil akar.
5. $I_3$ karena semua suku pangkat positif nol.
6. $\operatorname{diag}(e^t,1,e^{-2t})$.
7. $E(t)=I+tA$ dan $E'=A=AE(t)$ karena $A^2=O$.
8. $I+tA+t^2A^2/2$.
9. $\|e^A\|_F\le\sqrt4+e^2-1=1+e^2$.
10. $\|e^{3A}\|_2\le e^{3\|A\|_2}=e^6$.
11. Untuk $k\ge1$, norma suku $\le(5\|A\|_F)^k/k!$; jumlah batas konvergen. Suku nol konstan. Jadi ekor seragam kecil.
12. $E'=AE$, kemudian $E''=AE'=A^2E$, dan $E'''=A^2E'=A^3E$.

### B

13. $4I$ komutatif dengan $A$, sehingga $e^{A+4I}=e^Ae^{4I}=e^4e^A$.
14. Invers $e^{-2A}$, pangkat tiga $e^{-6A}$.
15. $A^2(3A)=3A^3=(3A)A^2$; hukum komutatif berlaku.
16. $A^2=B^2=0$. Maka $e^Ae^B=(I+A)(I+B)=\begin{pmatrix}7&3\\2&1\end{pmatrix}$ dan $e^Be^A=\begin{pmatrix}1&3\\2&7\end{pmatrix}$.
17. $C=A+B$ memenuhi $C^2=6I$, sehingga $e^C=\cosh\sqrt6\,I+(\sinh\sqrt6/\sqrt6)C$. Diagonal pertama dan kedua sama, berbeda dari hasil soal 16.
18. $x(t)=(4e^{-2t},5e^{3t})^T$.
19. $A^2=O$. $e^{A(t-1)}x(1)=(I+(t-1)A)(1,3)^T=(1+6(t-1),3)^T$.
20. $A=2J$, dengan $J^2=-I$. Maka $e^{At}=\begin{pmatrix}\cos2t&-\sin2t\\\sin2t&\cos2t\end{pmatrix}$.
21. Rotasi sebesar $2(\pi/4)=\pi/2$, menghasilkan $(-2,1)^T$.
22. $P x=0$, maka semua pangkat positif menghasilkan nol. Suku identitas tetap $x$.
23. Terdapat $y$ dengan $x=Py$; maka $Px=P^2y=Py=x$. Semua pangkat positif memberi $x$; hasil $e^tx$.
24. $At$ komutatif dengan $-At$. Hasil kali eksponensialnya $e^O=I$ pada kedua urutan. Tidak memerlukan $A^{-1}$.
25. $X'=Ae^{At}C=AX$, dan determinan $X$ tidak nol karena kedua faktor invertibel. $X(0)=C$.

### C

26. Dari aksi eksponensial pada eigenvector, $e^{3A}v=e^{-6}v$.
27. Trace $1-2+4=3$, jadi $e^{3t}$.
28. Eksponensial segitiga atas dengan diagonal $e^{-3},e^{-3}$, sehingga eigenvalue $e^{-3}$ multiplicity aljabar dua.
29. Transpose setiap pangkat memberi $(A^k)^T=(A^T)^k=A^k$. Ambil limit.
30. Karena $A^T=A$, $e^{tA/2}$ simetris, maka $x^Te^{tA}x=\|e^{tA/2}x\|_2^2\gt 0$ oleh invertibilitas.
31. Diagonal skew-simetris real nol, trace nol. Determinan eksponensial $e^0=1$.
32. $(x^Tx)'=x^T(A^T+A)x=0$, sehingga norma kuadrat tetap. Tidak perlu matriks $A(t)$ saling komutatif antarwaktu.
33. $tA$ karena semua pangkat tiga dan seterusnya nol.
34. $I-t^2A^2/2$ karena semua pangkat empat dan seterusnya nol.
35. $\sin(tA)=tA-t^3A^3/6$; kuadratnya $t^2A^2$ sebab pangkat empat dan enam nol. $\cos^2(tA)=(I-t^2A^2/2)^2=I-t^2A^2$. Jumlah $I$.
36. $A^{2k}=(-4)^kI$ dan $A^{2k+1}=(-4)^kA$. Jadi $\cos(tA)=\cosh(2t)I$, $\sin(tA)=(\sinh(2t)/2)A$.
37. Deret memberi $\sin(tA)=\sinh t\,A$. Karena $A^2=-I$, $A\ne O$ dan normanya positif. Faktor $|\sinh t|$ tidak terbatas.

### D

38. $A=5I+N$, $N^2=O$. $e^{At}=e^{5t}\begin{pmatrix}1&3t\\0&1\end{pmatrix}$.
39. $A=-2I+K_3$, sehingga
```math
e^{At}=e^{-2t}\begin{pmatrix}1&t&t^2/2\\0&1&t\\0&0&1\end{pmatrix}.
```
40. Perkalian dengan data awal memberi $x=e^{-2t}(2+t+2t^2,1+4t,4)^T$.
41. $e^{At}e_4=e^{3t}(e_4+te_3+t^2e_2/2+t^3e_1/6)$.
42. Definisikan $w_2=(A+2I)w_3$ dan $w_1=(A+2I)w_2$. Solusi $e^{-2t}(w_3+tw_2+t^2w_1/2)$.
43. Sepasang rantai konjugat panjang tiga memberi enam solusi real, pasangan panjang dua memberi empat. Total sepuluh dimensi.
44. $R=-I+4J$ dengan $J^2=-I$. Maka $e^{Rt}=e^{-t}\begin{pmatrix}\cos4t&-\sin4t\\\sin4t&\cos4t\end{pmatrix}$.
45. Ya. Semua bagian real negatif, termasuk bila ada blok Jordan tak diagonalizable.
46. Tidak. Modulus eigenvalue adalah dua dan lima, lebih dari satu.
47. $A^2=\begin{pmatrix}1/4&1&1\\0&1/4&1\\0&0&1/4\end{pmatrix}$. Semua suku binomial pangkat umum berupa pangkat paling tinggi kuadrat dalam $n$ dikalikan $(1/2)^{n-k}$ dengan $k\le2$, menuju nol.
48. $A^4=O$ dan semua $A^n=O$ untuk $n\ge4$. Untuk $n=0,1,2,3$, matriks belum nol.
49. Radius spektral $1/2\lt 1$. $I-A=\begin{pmatrix}1/2&-1\\0&1/2\end{pmatrix}$, jadi jumlah $(I-A)^{-1}=\begin{pmatrix}2&4\\0&2\end{pmatrix}$.
50. Ambil $A=\begin{pmatrix}-1&5\\0&-1\end{pmatrix}$ dan $x_0=(1,1)^T$. Turunan norma kuadrat pada nol adalah $2x_0^TAx_0=2(4-1)=6\gt 0$. Jadi norma mula-mula meningkat. Namun kedua eigenvalue $-1$, maka semua solusi akhirnya meluruh.

## Evaluasi penguasaan

Total 40 poin, masing-masing 4 poin. Sasaran 32 poin.

1. Buktikan sifat submultiplikatif norma Frobenius menggunakan aksi pada vektor dan kolom. Jelaskan mengapa batas eksponensial dalam norma Frobenius harus menangani suku identitas terpisah.
2. Buktikan diferensiasi per suku untuk $e^{At}$ dengan batas pada interval $[-T,T]$. Sertakan alasan integral dari jumlah parsial.
3. Buktikan hukum $e^{A+B}=e^Ae^B$ bila $AB=BA$; berikan contoh nonkomutatif yang menggagalkan hukum tersebut.
4. Buktikan keunikan solusi sistem $x'=Ax$, $x(t_0)=w$, tanpa mengasumsikan $A$ diagonalizable.
5. Buktikan $\det(e^A)=e^{\operatorname{tr}A}$, termasuk matriks dengan rantai Jordan panjang lebih dari satu.
6. Untuk $A^T=-A$ real dan $B^T=B$ real, tunjukkan $e^{At}$ ortogonal dengan determinan satu, sedangkan $e^{Bt}$ positif definit.
7. Untuk $A=-3I+N$ dengan $Ne_1=0$, $Ne_2=2e_1$, $Ne_3=3e_2$, $Ne_4=4e_3$, hitung $e^{At}e_4$ dan buktikan data awal.
8. Tunjukkan cara membentuk dua solusi real dari setiap solusi rantai kompleks. Buktikan independensinya untuk satu pasang rantai yang lengkap.
9. Berikan syarat perlu dan cukup agar $e^{At}\to O$ pada $t\to+\infty$ dan buktikan kedua arah. Beri contoh yang memenuhi syarat ini tetapi gagal pada $A^n\to O$.
10. Buktikan bila semua eigenvalue $A$ memenuhi $|\lambda|\lt 1$, maka $\sum A^n=(I-A)^{-1}$, menangani juga blok Jordan pada $\lambda=0$.

### Kunci evaluasi

1. Cauchy–Schwarz per baris memberi $\|Ax\|_2\le\|A\|_F\|x\|_2$. Dengan $b_j$ kolom $B$,
```math
\|AB\|_F^2=\sum_j\|Ab_j\|_2^2
\le\|A\|_F^2\sum_j\|b_j\|_2^2=\|A\|_F^2\|B\|_F^2.
```
   Ambil akar. Untuk pangkat positif $\|A^k\|_F\le\|A\|_F^k$; pada $k=0$, norma identitas $\sqrt d$, bukan satu. Jadi jumlah norma dibatasi $\sqrt d+e^{|t|\|A\|_F}-1$.
2. Norma suku turunan ke-$k$ dibatasi $\|A\|_F(T\|A\|_F)^{k-1}/(k-1)!$, deret konvergen. Deret asli juga seragam konvergen dengan batas eksponensial. Jumlah parsial $S_n$ memenuhi $S_n(t)=I+\int_0^tS_n'(s)\,ds$. Konvergensi seragam membolehkan limit di dalam integral; teorema dasar kalkulus memberi turunan limit sama dengan limit turunan, yaitu $Ae^{At}$.
3. Dengan $AB=BA$, binomial berlaku. Jumlah ganda modulus produk dibatasi produk jumlah norma eksponensial, sehingga pengelompokan sah dan menghasilkan $\sum(A+B)^n/n!$. Kontra-contoh $A=\begin{pmatrix}0&1\\0&0\end{pmatrix}$, $B=A^T$. $e^Ae^B=\begin{pmatrix}2&1\\1&1\end{pmatrix}$, tetapi $(A+B)^2=I$, sehingga diagonal $e^{A+B}$ keduanya $\cosh1$.
4. Eksponensial memberi solusi melalui turunan dan data awal. Jika $x$ solusi apa pun, $v=e^{-A(t-t_0)}x$ memiliki turunan nol karena $A$ komutatif dengan eksponensialnya. $v=w$ sepanjang interval, dan perkalian dengan kebalikan eksponensial memberi $x=e^{A(t-t_0)}w$. Tidak diperlukan basis eigen.
5. Pilih bentuk segitiga atas $T=S^{-1}AS$ atas $\mathbb C$. Diagonal $T^k$ terdiri dari pangkat $\lambda_j^k$, maka diagonal $e^T$ adalah $e^{\lambda_j}$. Determinan eksponensial adalah produk diagonal $e^{\sum\lambda_j}$ dan $\sum\lambda_j=\operatorname{tr}A$. Keserupaan mempertahankan determinan. Blok Jordan termasuk kasus segitiga atas.
6. Untuk skew-simetris, $(e^{At})^T=e^{-At}=(e^{At})^{-1}$, sehingga ortogonal. Trace nol memberi determinan satu. Untuk simetris, $(e^{Bt/2})^T=e^{Bt/2}$ dan $e^{Bt}$ simetris. Bagi $x\ne0$, $x^Te^{Bt}x=\|e^{Bt/2}x\|_2^2\gt 0$.
7. $Ne_4=4e_3$, $N^2e_4=12e_2$, $N^3e_4=24e_1$, $N^4e_4=0$. Jadi
```math
e^{At}e_4=e^{-3t}(e_4+4te_3+6t^2e_2+4t^3e_1).
```
   Pada $t=0$ hasil $e_4$. Diferensiasi polynomial dalam kurung menghasilkan $4e_3+12te_2+12t^2e_1$, tepat sama dengan $N$ kali polinom tersebut. Gabungan turunan eksponensial memberi $Ax$.
8. Bila $w_j=p_j+iq_j$ adalah rantai dengan eigenvalue nonreal, $e^{At}w_j$ solusi kompleks. Karena $A$ real, pemisahan koordinat real dan imajiner memberi dua solusi real. Pada awal, kedua solusi bernilai $p_j,q_j$. Jika kombinasi real semua vektor ini nol, ekspresikan $p_j=(w_j+\overline w_j)/2$ dan $q_j=(w_j-\overline w_j)/(2i)$. Independensi rantai kompleks untuk pasangan eigenvalue berbeda memaksa semua koefisien real nol. Jadi independen sebagai solusi.
9. Syarat tepat $\operatorname{Re}\lambda_j\lt 0$ untuk semua $j$. Arah cukup: setiap blok Jordan menghasilkan kombinasi berhingga $t^ke^{t\lambda_j}$, semua menuju nol. Arah perlu: bagi eigenvector $v\ne0$, $e^{At}v=e^{t\lambda}v$; limit nol memaksa bagian real negatif. Contoh $A=[-2]$, $e^{-2t}\to0$ tetapi $(-2)^n$ tidak menuju nol.
10. Uraikan ke bentuk Jordan. Untuk blok dengan $0\lt |\lambda|\lt 1$, pangkatnya jumlah berhingga $\binom nk\lambda^{n-k}K^k$, $k\le\min(n,m-1)$. Untuk setiap $k$ tetap, norma didominasi konstanta kali $n^k|\lambda|^n$, yang terjumlahkan berdasarkan uji rasio. Untuk $\lambda=0$, blok nilpoten dan deret berhingga. Karena blok berhingga serta keserupaan kontinu, deret matriks konvergen dan $A^n\to O$. Kalikan jumlah parsial dengan $I-A$, hasil $I-A^{N+1}$. Ambil limit, lalu kalikan dengan $(I-A)^{-1}$ (invertibel karena satu bukan eigenvalue).

## Daftar periksa

- Saya dapat membedakan eksponensial matriks dari eksponensial per entri.
- Saya dapat membuktikan konvergensi, termasuk membedakan norma Frobenius dan norma operator.
- Saya dapat menjelaskan kapan hukum penjumlahan eksponensial berlaku dan mengapa invers selalu ada.
- Saya dapat menyelesaikan sistem homogen konstan dan membuktikan keunikan melalui eksponensial.
- Saya dapat menghitung determinan eksponensial tanpa mengasumsikan diagonalizable.
- Saya memahami simetri, rotasi, dan deret trigonometrik matriks.
- Saya dapat menggunakan rantai Jordan dan pasangan kompleks untuk menulis solusi, termasuk panjang rantai lebih dari dua.
- Saya tidak mencampur syarat peluruhan kontinu dengan syarat peluruhan diskret.
