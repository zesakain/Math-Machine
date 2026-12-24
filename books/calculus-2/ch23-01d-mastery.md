# CII 23.1 D — Evaluasi sistem linear tak homogen, periodik dan Hamiltonian

Ketika koefisien berubah atau ada gaya paksa, metode eksponensial matriks konstan tidak lagi dapat dipindahkan tanpa syarat. Kita mengandalkan matriks fundamental, propagator, dan hubungan antara solusi homogen dan tak homogen. Sistem periodik memerlukan pemeriksaan peta satu periode; sistem Hamiltonian memberi struktur lain berupa invariansi simplektik.

## 1. Petunjuk

Pisahkan masalah keberadaan dan keunikan dari pencarian rumus solusi. Saat membahas periodisitas, nyatakan periode dan fase awal. Untuk sistem Hamiltonian, tentukan konvensi matriks simplektik sebelum menggunakan identitas determinan atau spektrum.

## 2. Soal utama

### A — Sistem tak homogen dan propagator

**A1.** Selesaikan $x'=Ax+f(t)$ dengan $A=\operatorname{diag}(-1,2)$, $f(t)=(1,0)^T$, $x(0)=(0,3)^T$.

**A2.** Untuk $x'=Ax+e^{2t}b$, dengan $A=\operatorname{diag}(2,-1)$ dan $b=(1,3)^T$, cari solusi khusus. Tunjukkan resonansi komponen pertama.

**A3.** Selesaikan sistem $x'=N x+(0,1)^T$ dengan $N=\begin{pmatrix}0&1\\0&0\end{pmatrix}$ dan $x(0)=0$.

**A4.** Buktikan bahwa selisih dua solusi dari sistem tak homogen yang sama memenuhi sistem homogen.

**A5.** Pada interval kompak, andaikan $A(t)$ dan $f(t)$ kontinu. Jelaskan peran bound faktorial dalam konvergensi Picard untuk sistem linear, dan mengapa teorema dapat diperluas ke seluruh interval koefisien kontinu.

**A6.** Turunkan rumus variasi parameter memakai matriks fundamental invertibel $X(t)$.

### B — Wronskian dan adjoint

**B1.** Jika $X'=A(t)X$ dan $\operatorname{tr}A(t)=2t$, dengan $X(0)=I$, hitung $\det X(t)$.

**B2.** Bila $A(t)$ kontinu dan $X(t_0)$ invertibel, buktikan $X(t)$ tetap invertibel pada seluruh interval.

**B3.** Untuk $A=\operatorname{diag}(2,-1)$, tulis sistem adjoint dan solusi dengan $z(0)=(3,4)^T$.

**B4.** Jika $x'=Ax$ dan $z'=-A^Tz$, buktikan $z^Tx$ konstan.

**B5.** Jika sistem asli tak homogen $x'=Ax+f$, hitung turunan pairing $z^Tx$ dengan $z$ solusi adjoint homogen.

**B6.** Buktikan bahwa $X(t)^{-T}$ adalah matriks fundamental untuk sistem adjoint jika $X(t)$ adalah matriks fundamental sistem asli.

### C — Periodisitas dan Floquet

**C1.** Untuk $y'=ay+1$ dengan $a\ne0$ real konstan, tentukan satu-satunya solusi periodik untuk periode $T\gt 0$.

**C2.** Untuk $y'=\sin t$, tentukan keluarga solusi berperiode $2\pi$.

**C3.** Untuk $y'=1+\sin t$, buktikan tidak ada solusi berperiode $2\pi$. Hubungkan dengan kondisi kompatibilitas forcing.

**C4.** Jika sistem homogen periodik memiliki monodromy $M=\operatorname{diag}(1/2,2)$, klasifikasikan perilaku dua mode pada waktu $nT$.

**C5.** Jika monodromy $M=\begin{pmatrix}1&1\\0&1\end{pmatrix}$, tunjukkan multiplier satu tidak cukup menjamin semua solusi terbatas.

**C6.** Untuk sistem periodik tak homogen dengan peta satu periode $x\mapsto Mx+b$, turunkan kondisi keberadaan solusi periodik. Apa syarat yang menjamin solusi periodik unik?

### D — Struktur Hamiltonian

Gunakan bentuk $J=\begin{pmatrix}0&I\\-I&0\end{pmatrix}$ dan $x=(q,p)^T$.

**D1.** Untuk $H(q,p)=\tfrac12p^2+\tfrac12\omega^2q^2$, turunkan persamaan Hamilton dan hubungkan dengan osilator harmonik.

**D2.** Buktikan energi $H$ dipertahankan dalam sistem Hamilton otonom $x'=J\nabla H$.

**D3.** Jika $H=H(t,x)$ bergantung waktu, hitung laju perubahan energi sepanjang solusi. Berikan contoh yang tidak konstan.

**D4.** Untuk Hessian simetris $S$, tunjukkan $A=JS$ memenuhi $A^T J+JA=0$.

**D5.** Jika $A=JS$ dengan $S=S^T$, buktikan $X(t)=e^{tA}$ simplektik dan $\det X(t)=1$.

**D6.** Untuk $H(q,p)=\tfrac12(p^2-q^2)$, tentukan nilai eigen matriks linear Hamilton dan jelaskan mengapa struktur simplektik tidak menjamin kestabilan.

## 3. Tantangan opsional

**T1.** Buktikan rumus Wronskian–Liouville secara langsung memakai multilinearitas determinan dan $X'=AX$, tanpa lebih dulu mengasumsikan $X$ invertibel.

**T2.** Untuk sistem periode $T$ dengan matriks fundamental $X(0)=I$ dan forcing $f(t)$ kontinu periodik, buktikan kondisi keberadaan solusi periodik setara dengan

```math
\int_0^T z(t)^T f(t)\,dt=0
```

untuk semua solusi periodik sistem adjoint homogen. Jelaskan kasus singular.

**T3.** Jika $X(t)$ matriks fundamental ternormalisasi untuk sistem periodik dan $M=X(T)$, misalkan matriks kompleks $B$ memenuhi $e^{TB}=M$. Buktikan $P(t)=X(t)e^{-tB}$ periodik. Mengapa keberadaan $B$ real tidak boleh diasumsikan?

**T4.** Buktikan bahwa matriks simplektik real invertibel $P$ memiliki spektrum resiprok dan konjugat, dengan multiplicity aljabar. Jelaskan implikasi adanya nilai eigen di luar lingkaran satuan.

## 4. Pembahasan A

**A1.** Komponen pertama memenuhi $x_1'=-x_1+1$, data nol, sehingga $x_1=1-e^{-t}$. Komponen kedua memenuhi $x_2'=2x_2$, data tiga, sehingga $x_2=3e^{2t}$.

**A2.** Komponen pertama memenuhi $x_1'-2x_1=e^{2t}$. Faktor integrasi $e^{-2t}$ memberi $(e^{-2t}x_1)'=1$, sehingga fungsi khusus $te^{2t}$. Komponen kedua $x_2'+x_2=3e^{2t}$ memiliki fungsi khusus $e^{2t}$. Maka pasangan khusus ialah $(te^{2t},e^{2t})^T$.

**A3.** Persamaan komponen kedua $x_2'=1$ memberi $x_2=t$. Komponen pertama $x_1'=x_2=t$ memberi $x_1=t^2/2$. Kedua konstanta awal nol. Ini dapat juga ditemukan dari integral Duhamel karena $e^{sN}=I+sN$.

**A4.** Kurangkan dua persamaan. Jika $x_1'=Ax_1+f$ dan $x_2'=Ax_2+f$, maka $(x_1-x_2)'=A(x_1-x_2)$. Sebaliknya menambahkan sembarang solusi homogen ke satu solusi khusus memberi solusi tak homogen baru.

**A5.** Pada interval kompak panjang $L$, norma matriks dibatasi $M$. Dalam iterasi integral berulang, setiap selisih iterasi diintegrasikan satu kali lagi; ukuran wilayah urutan waktu menghasilkan faktor $L^n/n!$. Maka galat berturut-turut dikontrol oleh deret eksponensial konvergen. Limit seragam memenuhi persamaan integral, lalu diferensiasi memberi solusi.

Untuk interval terbuka yang lebih besar, pilih interval kompak yang memuat titik awal dan titik mana pun yang dituju. Koefisien kontinu terbatas pada setiap interval tersebut; keunikan memastikan solusi pada interval-interval tumpang tindih sama. Ini menghasilkan solusi sepanjang interval koefisien kontinu, tanpa menuntut koefisien terbatas global.

**A6.** Tulis $x(t)=X(t)c(t)$. Karena $X'=AX$,

```math
x'=AXc+Xc'=Ax+f.
```

Maka $c'=X^{-1}f$. Integrasikan dari $t_0$ ke $t$ dan cocokkan data $x_0$.

```math
x(t)=X(t)X(t_0)^{-1}x_0+
\int_{t_0}^t X(t)X(s)^{-1} f(s)\,ds.
```

Ini rumus variasi parameter atau Duhamel.

## 5. Pembahasan B

**B1.** Liouville memberi

```math
\det X(t)=\det X(0)\exp\left(\int_0^t2s\,ds\right)=e^{t^2}.
```

**B2.** Rumus Liouville sah juga sebelum keberadaan invers diasumsikan (lihat T1). Faktor eksponensial tidak nol pada interval, sehingga determinan tidak dapat berubah menjadi nol jika awalnya bukan nol.

**B3.** Sistem adjoint $z'=\operatorname{diag}(-2,1)z$. Data awal memberi $z=(3e^{-2t},4e^t)^T$.

**B4.** Diferensiasi:

```math
\frac{d}{dt}(z^Tx)=(-A^Tz)^Tx+z^TAx=0.
```

Pairing terjaga walaupun norma masing-masing solusi dapat berubah.

**B5.** Dengan tambahan forcing,

```math
\frac{d}{dt}(z^Tx)=z^Tf.
```

Ini identitas yang menghubungkan pemaksaan sistem asli dengan kondisi periodik adjoint.

**B6.** Dari $XX^{-1}=I$ dan $X'=AX$, diferensiasi memberi $(X^{-1})'=-X^{-1}A$. Transpose persamaan tersebut:

```math
(X^{-T})'=-A^TX^{-T}.
```

Matriks ini invertibel untuk semua waktu, sehingga fundamental bagi adjoint.

## 6. Pembahasan C

**C1.** Solusi umum $y=-1/a+Ce^{at}$. Agar $y(T)=y(0)$, perlu $C(e^{aT}-1)=0$. Karena $a$ real bukan nol dan $T\gt 0$, faktor eksponensial tidak satu. Jadi $C=0$, dan satu-satunya solusi periodik ialah konstanta $-1/a$.

**C2.** Integrasi memberi $y=-\cos t+C$. Semua anggota berperiode $2\pi$.

**C3.** Untuk solusi periodik, integral $y'$ selama satu periode harus nol. Tetapi

```math
\int_0^{2\pi}(1+\sin t)\,dt=2\pi.
```

Kontradiksi. Pada peta satu periode, bagian affine memiliki $M=1$ dan $b=2\pi$, sehingga persamaan fixed point $(1-M)y=b$ tidak dapat dipenuhi.

**C4.** Setelah $n$ periode, mode pertama dikalikan $(1/2)^n$ dan meluruh. Mode kedua dikalikan $2^n$ dan tumbuh. Kestabilan seluruh sistem gagal karena mode kedua.

**C5.** Pangkat matriks adalah

```math
M^n=\begin{pmatrix}1&n\\0&1\end{pmatrix}.
```

Untuk data awal $(0,1)$, nilai saat $nT$ ialah $(n,1)$. Kedua multiplier sama satu, tetapi blok Jordan tidak semisimple. Pertumbuhan polinomial tetap terjadi.

**C6.** Solusi periodik jika dan hanya jika $x(0)$ merupakan titik tetap peta satu periode, sebab keunikan dan periodisitas koefisien mengulang solusi. Kondisinya

```math
(I-M)x(0)=b.
```

Solusi ada jika $b$ berada dalam image $I-M$. Jika $I-M$ invertibel, solusi periodik unik. Jika singular dan konsisten, biasanya terdapat keluarga affine dengan arah $\ker(I-M)$ yang tidak nol.

## 7. Pembahasan D

**D1.** Hamilton memberi $q'=H_p=p$, $p'=-H_q=-\omega^2q$. Maka $q''=-\omega^2q$, osilator harmonik. Variabel $p$ adalah momentum dengan massa dinormalisasi satu.

**D2.** Karena $J^T=-J$,

```math
\frac{dH}{dt}=(\nabla H)^T J\nabla H=0.
```

Bentuk kuadrat dari matriks skew-symmetric selalu nol.

**D3.** Aturan rantai memberi $dH/dt=\partial H/\partial t+(\nabla_x H)^TJ\nabla_x H=\partial H/\partial t$. Ambil $H(t,q,p)=p^2/2+t$. Persamaan gerak $q'=p,p'=0$, sehingga sepanjang solusi $H=p_0^2/2+t$, tidak konstan.

**D4.** Karena $J^2=-I$ dan $S^T=S$,

```math
A^T J+JA=(JS)^TJ+J(JS)=-SJ^2+J^2S=S-S=0.
```

**D5.** Diferensiasi $X^T J X$:

```math
\frac{d}{dt}(X^TJX)=X^T(A^TJ+JA)X=0.
```

Pada $t=0$, $X=I$, sehingga $X^TJX=J$. Determinan kedua ruas menunjukkan $(\det X)^2=1$. Karena determinan kontinu dan bernilai satu pada nol, ia tetap satu untuk semua waktu.

**D6.** Hamilton memberi $q'=p,p'=q$. Matriks $A=\begin{pmatrix}0&1\\1&0\end{pmatrix}$ memiliki eigenvalue $1,-1$. Mode eigenvalue positif tumbuh. Aliran tetap simplektik, tetapi kesetimbangan origin tidak stabil. Struktur simplektik mengikat volume dan spektrum, bukan melarang ekspansi suatu arah.

## 8. Pembahasan tantangan

**T1.** Tulis baris-baris $X$ sebagai $r_1,\ldots,r_n$. Persamaan $X'=AX$ memberi $r_i'=\sum_j a_{ij}r_j$. Turunan determinan adalah jumlah determinan dengan satu baris diganti turunannya. Di setiap suku, jika $j\ne i$, muncul dua baris yang sama, sehingga determinan nol. Hanya $j=i$ bertahan.

```math
(\det X)'=\sum_i a_{ii}\det X=(\operatorname{tr}A)\det X.
```

Ini persamaan linear skalar yang diselesaikan dengan faktor integrasi:

```math
\det X(t)=\det X(t_0)\exp\left(\int_{t_0}^t\operatorname{tr}A(s)\,ds\right).
```

Tidak ada asumsi invertibilitas dalam langkah multilinearitas.

**T2.** Dengan $X(0)=I$, variasi parameter memberi $x(T)=Mx(0)+b$, dengan $b=M\int_0^T X(s)^{-1}f(s)\,ds$. Periodisitas berarti $(I-M)x(0)=b$. Oleh identitas ortogonal image dan kernel, persamaan ini konsisten tepat ketika $v^Tb=0$ untuk semua $v$ yang memenuhi $(I-M)^Tv=0$, yaitu $M^Tv=v$.

Solusi adjoint dengan $z(0)=v$ ialah $z(s)=X(s)^{-T}v$. Ia periodik jika $M^{-T}v=v$, ekuivalen $M^Tv=v$. Untuk vektor tersebut,

```math
v^Tb=v^TM\int_0^T X(s)^{-1}f(s)\,ds
=\int_0^T z(s)^Tf(s)\,ds.
```

Maka kondisi integral adalah tepat, baik pada kasus reguler maupun singular. Jika singular dan tidak konsisten, tidak ada solusi periodik; bila konsisten, kernel memberi derajat kebebasan.

**T3.** Keunikan sistem dengan koefisien periodik memberi $X(t+T)=X(t)M$. Karena $M=e^{TB}$, ia komutatif dengan $e^{-tB}$. Maka

```math
P(t+T)=X(t)M e^{-(t+T)B}
=X(t)e^{-tB}=P(t).
```

Matriks kompleks invertibel memiliki logaritma kompleks melalui bentuk Jordan dan pilihan log bagi eigenvalue bukan nol. Logaritma real memerlukan kondisi tambahan pada blok yang berhubungan dengan eigenvalue real negatif, sehingga tidak dapat diasumsikan begitu saja. Bentuk kompleks di atas sah sesuai asumsi adanya $B$.

**T4.** Dari $P^TJP=J$,

```math
P^{-1}=J^{-1}P^TJ.
```

Jadi $P^{-1}$ serupa dengan $P^T$, dan transpose mempunyai polinomial karakteristik sama dengan $P$. Eigenvalue $P^{-1}$ diperoleh dari eigenvalue bukan nol $P$ dengan membaliknya, beserta multiplicity. Karena $P$ real, polinomial karakteristik berkoefisien real, sehingga akar nonreal hadir bersama konjugatnya. Maka spektrum invariant terhadap pembalikan dan konjugasi.

Jika ada eigenvalue $|\lambda|\gt 1$, mode terkait tumbuh dalam iterasi $P^n$. Mode resiprok ber-modulus kurang dari satu menyusut. Untuk matriks monodromy sistem Hamilton periodik, ini menghasilkan ketidakstabilan dari mode tumbuh walaupun struktur simplektik dipertahankan.

## 9. Gerbang penguasaan dan sumber

Lulus bila pembaca dapat membuktikan variasi parameter, Liouville tanpa sirkularitas, pairing adjoint, konsistensi periodik/Fredholm, hubungan multiplier dan blok Jordan, serta invariansi simplektik dan batas konservasi energi. Jangan menyamakan keberadaan solusi periodik dengan stabilitas atau seluruh solusi periodik.

Rujukan akademik: Philip Korman, *Lectures on Linear Algebra and its Applications*, manuskrip resmi penulis, §6.5 hlm.228–243. Bukti Picard dan faktorisasi Floquet kompleks dinyatakan sebagai pengayaan yang membuat hipotesis eksplisit. Seluruh soal dan pembahasan disusun orisinal.
