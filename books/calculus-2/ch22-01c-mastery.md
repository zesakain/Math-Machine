# Bab 22.1 C — Evaluasi sistem diferensial linear homogen

Sistem linear homogen dengan matriks konstan mengubah persoalan turunan menjadi operasi pada ruang vektor. Namun hubungan ini baru sah setelah eksponensial matriks didefinisikan melalui deret yang konvergen, dibuktikan dapat diturunkan, dan dipakai membangun solusi untuk data awal.

## 1. Petunjuk

Untuk setiap contoh, nyatakan matriks, basis mode apabila diperlukan, domain waktu, dan makna stabilitas yang dibahas. Bedakan solusi terbatas untuk semua waktu dari solusi terbatas ke arah waktu positif, serta konvergensi ke nol dari stabilitas Lyapunov.

## 2. Soal utama

### A — Mode eigen dan solusi real

**A1.** Selesaikan $x'=Ax$ dengan $A=\operatorname{diag}(2,-3)$ dan $x(0)=(1,4)^T$.

**A2.** Selesaikan $x'=Ax$, $A=\begin{pmatrix}2&1\\0&2\end{pmatrix}$ dan $x(0)=(0,1)^T$ menggunakan rantai Jordan.

**A3.** Untuk $A=\begin{pmatrix}0&-2\\2&0\end{pmatrix}$, tentukan solusi dengan $x(0)=(1,0)^T$. Jelaskan lintasannya.

**A4.** Untuk $A=\begin{pmatrix}1&-3\\3&1\end{pmatrix}$, tentukan mode real dan solusi data awal $(0,2)^T$.

**A5.** Klasifikasikan kestabilan kesetimbangan nol untuk sistem $A=\operatorname{diag}(-1,0)$.

**A6.** Buktikan bagi nilai eigen kompleks $\lambda=a+ib$ dari matriks real, vektor eigen $v=p+iq$ memberikan dua solusi real melalui bagian real dan imajiner $e^{\lambda t}v$.

### B — Eksponensial matriks

**B1.** Hitung $e^{tA}$ untuk $A=\begin{pmatrix}0&1\\0&0\end{pmatrix}$.

**B2.** Hitung eksponensial matriks $A=\begin{pmatrix}0&1\\1&0\end{pmatrix}$ menggunakan $A^2=I$.

**B3.** Buktikan $e^{tA}$ invertibel untuk semua $t$ dan inversnya $e^{-tA}$.

**B4.** Ambil $A=\begin{pmatrix}0&1\\0&0\end{pmatrix}$ dan $B=\begin{pmatrix}0&0\\1&0\end{pmatrix}$. Hitung $e^A e^B$ dan bandingkan dengan $e^{A+B}$.

**B5.** Untuk matriks simetris real $A$, buktikan $e^{tA}$ simetris positif definit untuk setiap $t\in\mathbb R$.

**B6.** Jika matriks real $S$ memenuhi $S^T=-S$, buktikan $e^{tS}$ ortogonal untuk setiap $t$.

### C — Jordan, determinan, stabilitas

**C1.** Untuk blok $J=\lambda I+N$ berukuran tiga, dengan $N$ mempunyai angka satu di superdiagonal, hitung $e^{tJ}$.

**C2.** Berikan contoh matriks dengan semua nilai eigen nol tetapi solusi tertentu tidak terbatas ke arah waktu positif.

**C3.** Jika nilai eigen matriks real $A$ adalah $-2,1+3i,1-3i$, hitung $\det e^{tA}$ dan tentukan apakah seluruh solusi menuju nol.

**C4.** Untuk blok Jordan dengan $\operatorname{Re}\lambda\lt0$, buktikan bahwa faktor polinomial dalam $t$ tidak mencegah solusi meluruh menuju nol pada $t\to+\infty$.

**C5.** Misalkan $A=\operatorname{diag}(J_2,\sqrt2 J_2)$ dengan $J_2=\begin{pmatrix}0&-1\\1&0\end{pmatrix}$. Apakah setiap solusi periodik? Apakah semuanya terbatas?

**C6.** Nyatakan syarat spektral untuk setiap solusi sistem homogen ini terbatas pada seluruh garis waktu, dan jelaskan peran blok Jordan.

### D — Data awal dan matriks fundamental

**D1.** Untuk $x'=Ax$, buktikan solusi data awal $x(t_0)=x_0$ adalah $e^{A(t-t_0)}x_0$.

**D2.** Buktikan keunikan solusi D1 dengan mendiferensialkan $e^{-tA}x(t)$.

**D3.** Jika $X(t)=e^{tA}C$ dengan $C$ matriks konstan invertibel, tunjukkan bahwa propagator $X(t)X(s)^{-1}$ tidak bergantung pada $C$.

**D4.** Jika $A=\operatorname{diag}(1,-1)$, hitung propagator dari $s=2$ ke $t=5$.

**D5.** Jika $A(t)$ kontinu dan skew-symmetric untuk setiap $t$, buktikan norma Euclidean solusi $x'=A(t)x$ konstan. Apakah rumus $e^{tA(t)}$ otomatis memberi solusi?

**D6.** Jelaskan mengapa matriks fundamental tidak harus ortogonal walaupun $A$ diagonalizable, dan berikan contoh.

## 3. Tantangan opsional

**T1.** Buktikan deret eksponensial matriks konvergen mutlak dan seragam pada interval waktu kompak bagi matriks tetap $A$. Turunkan termwise dengan batas mayoran yang sesuai.

**T2.** Buktikan $\det e^{tA}=e^{t\operatorname{tr}A}$ menggunakan bentuk Jordan kompleks, tanpa mengasumsikan matriks dapat didiagonalkan.

**T3.** Buktikan bahwa semua solusi $x'=Ax$ terbatas pada $[0,\infty)$ tepat ketika setiap nilai eigen memiliki bagian real nonpositif dan blok dengan bagian real nol semuanya berukuran satu.

**T4.** Pada sistem tiga dimensi $x'=\omega\times x$ dengan vektor tetap $\omega\ne0$, uraikan gerak sejajar dan tegak lurus $\omega$. Buktikan solusi periodik atau konstan dengan periode yang dapat dipilih bersama.

## 4. Pembahasan A

**A1.** Komponen tidak saling bergantung. Maka $x_1'=2x_1$ dan $x_2'=-3x_2$. Hasilnya

```math
x(t)=\begin{pmatrix}e^{2t}\\4e^{-3t}\end{pmatrix}.
```

**A2.** Tulis $A=2I+N$ dengan $N^2=0$. Maka $e^{tA}=e^{2t}(I+tN)$, sehingga

```math
x(t)=e^{2t}\begin{pmatrix}t\\1\end{pmatrix}.
```

Faktor $t$ muncul dari mode eigen umum, bukan dari pemaksaan luar.

**A3.** Matriks menghasilkan rotasi dengan laju sudut dua. Solusi

```math
x(t)=\begin{pmatrix}\cos2t\\\sin2t\end{pmatrix}
```

bergerak pada lingkaran satuan, dengan periode $\pi$.

**A4.** Pisahkan $A=I+3J_2$. Eksponensial $e^t$ mengalikan matriks rotasi sudut $3t$. Maka solusi data awal ialah

```math
x(t)=e^t\begin{pmatrix}-2\sin3t\\2\cos3t\end{pmatrix}.
```

Lintasan membentuk spiral menjauhi origin saat waktu positif.

**A5.** Solusi berbentuk $(a e^{-t},b)$. Untuk $t\ge0$, normanya tidak melebihi norma awal. Origin stabil dalam arti Lyapunov, tetapi bukan stabil asimtotik karena komponen $b$ tidak menuju nol jika $b\ne0$. Pada waktu negatif, mode pertama dapat tidak terbatas.

**A6.** Karena matriks real, operasi bagian real dan imajiner komutatif dengan perkalian matriks dan turunan waktu. Jika $Av=\lambda v$, maka $e^{\lambda t}v$ adalah solusi kompleks. Bagian real dan imajiner karenanya memenuhi sistem real:

```math
e^{at}(p\cos bt-q\sin bt),\qquad
e^{at}(p\sin bt+q\cos bt).
```

Jika $b\ne0$ dan $v\ne0$, kedua vektor real ini memberikan pasangan mode independen. Sebab jika $p,q$ bergantung real, $v$ akan kelipatan kompleks dari vektor real bukan nol yang merupakan eigenvector untuk eigenvalue tak real; itu mustahil untuk matriks real.

## 5. Pembahasan B

**B1.** Karena $A^2=0$, semua suku mulai orde dua hilang. Jadi

```math
e^{tA}=I+tA=\begin{pmatrix}1&t\\0&1\end{pmatrix}.
```

**B2.** Pangkat genap $A^{2n}=I$ dan pangkat ganjil $A^{2n+1}=A$. Kelompokkan deret absolut.

```math
e^{tA}=\cosh(t)I+\sinh(t)A
=\begin{pmatrix}\cosh t&\sinh t\\\sinh t&\cosh t\end{pmatrix}.
```

**B3.** Matriks $tA$ dan $-tA$ komutatif. Cauchy product deret eksponensial memberi $e^{tA}e^{-tA}=e^0=I$. Urutan terbalik memberi identitas juga.

**B4.** Nilpotensi memberi $e^A=I+A,e^B=I+B$. Maka

```math
e^Ae^B=\begin{pmatrix}2&1\\1&1\end{pmatrix}.
```

Sementara $A+B$ ialah matriks dari B2, sehingga

```math
e^{A+B}=\begin{pmatrix}\cosh1&\sinh1\\\sinh1&\cosh1\end{pmatrix}.
```

Diagonal pertama dan kedua pada matriks kedua sama, tetapi pada matriks pertama berbeda. Jadi keduanya tidak sama; syarat komutatif tidak boleh dibuang dari hukum eksponensial.

**B5.** Teorema spektral memberi $A=QDQ^T$, dengan $Q$ ortogonal dan $D$ diagonal real. Dari deret,

```math
e^{tA}=Q\operatorname{diag}(e^{t\lambda_j})Q^T.
```

Matriks ini simetris dan untuk setiap $v\ne0$, bentuk kuadrat menjadi $\sum_j e^{t\lambda_j}(Q^Tv)_j^2\gt0$. Jadi positif definit, terlepas dari tanda nilai eigen $A$.

**B6.** Transpose komutatif dengan deret, sehingga $(e^{tS})^T=e^{tS^T}=e^{-tS}$. Hasil kali $(e^{tS})^Te^{tS}=I$ menunjukkan ortogonalitas.

## 6. Pembahasan C

**C1.** Karena $N^3=0$,

```math
e^{tJ}=e^{\lambda t}\left(I+tN+\frac{t^2}{2}N^2\right)
=e^{\lambda t}\begin{pmatrix}1&t&t^2/2\\0&1&t\\0&0&1\end{pmatrix}.
```

**C2.** Matriks B1 memiliki nilai eigen nol semua. Solusi data awal $(0,1)$ adalah $(t,1)$, yang tak terbatas. Penyebabnya blok Jordan berukuran dua di nilai eigen nol.

**C3.** Trace adalah jumlah nilai eigen, yakni nol. Maka $\det e^{tA}=1$. Akan tetapi pasangan $1\pm3i$ memiliki bagian real positif dan menghasilkan mode tumbuh. Determinan satu bukan jaminan bahwa seluruh solusi meluruh: volume dipertahankan sementara panjang arah tertentu dapat bertambah.

**C4.** Setiap komponen Jordan merupakan jumlah berhingga suku $t^k e^{\lambda t}$. Modulus tidak melebihi $t^k e^{-at}$ untuk $a=-\operatorname{Re}\lambda\gt0$. Karena eksponensial tumbuh lebih cepat daripada polinomial, limitnya nol. Misalnya dari deret $e^{at}\ge(at)^{k+1}/(k+1)!$ untuk $t\gt 0$.

**C5.** Setiap blok adalah rotasi ortogonal, sehingga semua solusi terbatas. Jika kedua komponen blok awal bukan nol, suatu periode $T\gt 0$ harus memenuhi $T=2\pi m$ dan $\sqrt2T=2\pi n$ bagi bilangan bulat positif $m,n$. Ini memaksa $\sqrt2=n/m$, mustahil. Jadi solusi dengan dua frekuensi aktif tidak periodik, meskipun terbatas. Solusi yang hanya memakai satu blok periodik.

**C6.** Untuk seluruh garis waktu, setiap nilai eigen harus punya bagian real nol; nilai eigen dengan bagian real positif tumbuh ke masa depan, yang negatif tumbuh ke masa lalu. Blok Jordan juga harus berukuran satu, karena faktor $t^k$ dengan $k\ge1$ tidak terbatas walau modulus eksponensial satu. Jika syarat dipenuhi, masing-masing mode mempunyai modulus konstan; kombinasi berhingga tetap terbatas.

## 7. Pembahasan D

**D1.** Deret eksponensial matriks memberi

```math
\frac{d}{dt}e^{A(t-t_0)}=Ae^{A(t-t_0)}.
```

Maka $e^{A(t-t_0)}x_0$ memenuhi sistem, dan pada $t=t_0$ bernilai $Ix_0=x_0$.

**D2.** Misalkan $x(t)$ solusi. Gunakan aturan hasil kali dan komutasi $A$ dengan eksponensialnya.

```math
\frac{d}{dt}\big(e^{-tA}x(t)\big)
=-Ae^{-tA}x(t)+e^{-tA}Ax(t)=0.
```

Jadi $e^{-tA}x(t)=e^{-t_0A}x_0$ tetap. Kalikan $e^{tA}$ dan gunakan hukum semigroup untuk memperoleh D1. Ini membuktikan keunikan.

**D3.** Invers $X(s)^{-1}=C^{-1}e^{-sA}$. Maka

```math
X(t)X(s)^{-1}=e^{tA}CC^{-1}e^{-sA}=e^{(t-s)A}.
```

Pemilihan basis solusi melalui $C$ tidak mengubah peta fisik data awal ke waktu berikutnya.

**D4.** Selisih waktu $3$, sehingga propagatornya $\operatorname{diag}(e^3,e^{-3})$.

**D5.** Gunakan norma kuadrat.

```math
\frac{d}{dt}(x^Tx)=x^T(A(t)^T+A(t))x=0.
```

Namun $e^{tA(t)}$ bukan rumus solusi umum. Bahkan untuk matriks skalar $a(t)$, turunan $e^{ta(t)}$ mengandung faktor $a(t)+ta'(t)$, padahal persamaan meminta faktor $a(t)$. Sistem koefisien berubah membutuhkan matriks fundamental yang benar.

**D6.** Ambil $A=\operatorname{diag}(1,2)$. Ia diagonal dan simetris, tetapi $X(t)=\operatorname{diag}(e^t,e^{2t})$ tidak ortogonal kecuali $t=0$. Diagonalizability memberi deskripsi mode; ortogonalitas eksponensial pada waktu real memerlukan struktur lain seperti $A$ skew-symmetric.

## 8. Pembahasan tantangan

**T1.** Gunakan norma matriks operator yang submultiplikatif. Pada $|t|\le T$, setiap suku deret memenuhi

```math
\left\|\frac{t^n A^n}{n!}\right\|\le\frac{T^n\|A\|^n}{n!}.
```

Deret mayoran eksponensial konvergen. M-test memberi konvergensi mutlak dan seragam pada interval. Deret turunan termwise mempunyai mayoran

```math
\left\|\frac{t^{n-1}A^n}{(n-1)!}\right\|
\le \|A\|\frac{(T\|A\|)^{n-1}}{(n-1)!}.
```

Majoran juga konvergen, sehingga pertukaran turunan sah. Indeks dapat digeser untuk mendapatkan $d(e^{tA})/dt=Ae^{tA}$.

**T2.** Setiap matriks kompleks memiliki bentuk Jordan $A=PJP^{-1}$. Eksponensial serupa dengan $e^{tJ}$, yang segitiga atas dengan diagonal $e^{t\lambda_j}$, termasuk multiplicity aljabar. Maka

```math
\det e^{tA}=\det e^{tJ}=\prod_j e^{t\lambda_j}
=e^{t\sum_j\lambda_j}=e^{t\operatorname{tr}A}.
```

Untuk matriks real, identitas sama berlaku karena perhitungan kompleks konsisten dengan det dan trace real.

**T3.** Jika bagian real setiap eigenvalue negatif atau nol, dan blok dengan bagian real nol berukuran satu, hasil C4 dan C6 menunjukkan setiap mode terbatas pada waktu positif. Perubahan basis tetap tidak mengubah keterbatasan.

Sebaliknya, bila terdapat nilai eigen dengan bagian real positif, pilih eigenvector kompleks dan ambil bagian real/imajiner solusi bila matriks real. Setidaknya satu solusi real tidak terbatas. Jika terdapat blok dengan bagian real nol berukuran lebih dari satu, pilih vektor pada ujung rantai Jordan; komponen terdepan mengandung $t^k e^{\lambda t}$ dengan $k\ge1$. Dalam basis kompleks, modulusnya tak terbatas, dan untuk matriks real minimal salah satu dari bagian real/imajiner juga tak terbatas. Kedua pelanggaran meniadakan sifat seluruh solusi terbatas.

**T4.** Ambil vektor unit $n=\omega/\|\omega\|$. Uraikan $x=x_\parallel+x_\perp$, dengan $x_\parallel=(x\cdot n)n$. Dot product $x'\cdot n=(\omega\times x)\cdot n=0$ membuat bagian sejajar konstan.

Pada bidang tegak lurus $n$, pilih basis ortonormal berorientasi $(u,v)$ dengan $v=n\times u$. Jika $x_\perp=a u+b v$, sistem menjadi $a'=-\|\omega\|b$ dan $b'=\|\omega\|a$. Ini rotasi dengan frekuensi sudut $\|\omega\|$. Periode $2\pi/\|\omega\|$ berlaku bagi semua solusi; bila bagian tegak lurus nol, solusi konstan dan setiap waktu positif dapat dianggap periode.

## 9. Gerbang penguasaan dan sumber

Lulus bila pembaca dapat membuktikan eksponensial matriks dari deret, mengenali mode Jordan dan mode real, membedakan pole/decay dari stabilitas yang tepat, membuktikan determinant dan norma, serta menghubungkan matriks fundamental dengan propagator. Jangan menggunakan eigenvalue saja bila blok Jordan mengubah perilaku.

Rujukan: Philip Korman, *Lectures on Linear Algebra and its Applications*, manuskrip resmi penulis edisi revisi 20 Agustus, §§6.1–6.4 hlm.192–228. Bagian LA12 menjadi prasyarat aljabar, sedangkan analisis deret dan solusi waktu kontinu dikembangkan pada CII22. Seluruh soal dan jawaban disusun orisinal.
