# Bab 23.1 B — Sistem periodik, monodromi, dan teori Floquet

**Cakupan:** CII23.06–08. Prasyarat: sistem linear berkoefisien kontinu, matriks fundamental, variasi konstanta, determinan, alternatif Fredholm dimensi hingga, bentuk Jordan, dan eksponensial matriks.

**Sumber:** R5b, Philip Korman, *Lectures on Linear Algebra and its Applications*, revisi resmi 20 Agustus 2023, [naskah penulis](https://homepages.uc.edu/~kormanp/Text1.pdf), §6.5 hlm. 233–236, Teorema 6.5.1–2 dan Proposisi 6.5.1, serta latihan 5(a–d) hlm. 242–243. Pembuktian interpolasi waktu kontinu, keserupaan monodromi pada fase berbeda, kriteria blok Jordan marginal, dan faktorisasi Floquet kompleks dikembangkan sebagai perluasan dari hasil aljabar dan analisis sebelumnya. Sistem Hamiltonian dan struktur simplektik (hlm. 237–240) dibahas sesudah bagian ini. Semua contoh dan latihan berikut disusun baru.

## CII23.06 — Persamaan periodik sebagai peta setelah satu putaran

### Dari waktu kontinu ke satu periode

Pertimbangkan persamaan sistem linear

```math
x'(t)=A(t)x(t)+f(t),
\qquad x(t)\in\mathbb R^d.
```

Asumsikan entri $A(t)$ dan $f(t)$ kontinu untuk semua waktu real, dengan suatu periode bersama $T\gt 0$:

```math
A(t+T)=A(t),\qquad f(t+T)=f(t).
```

*Periodik* berasal dari Yunani *periodos*, perjalanan melingkar atau putaran. Periode bersama tidak harus merupakan periode positif terkecil untuk masing-masing fungsi.

Sistem homogen yang berkaitan ialah $x'=A(t)x$. Ambil matriks fundamental ternormalisasi $X(0)=I$. Artinya $X'=A(t)X$ dan $X(t)$ invertibel untuk setiap $t$, sebagaimana dibuktikan oleh eksistensi dan keunikan sistem linear.

Rumus variasi konstanta untuk persamaan paksa adalah

```math
x(t;x_0)=X(t)x_0+X(t)\int_0^tX(s)^{-1}f(s)\,ds.
```

Definisikan dua objek:

```math
M=X(T),\qquad b=X(T)\int_0^T X(s)^{-1}f(s)\,ds.
```

Maka setelah satu periode,

```math
x(T;x_0)=Mx_0+b.
```

Matriks $M$ disebut matriks monodromi. Istilah *monodromi* berasal dari Yunani *monos* (satu) dan *dromos* (lintasan). Ia merekam perubahan solusi setelah satu lintasan lengkap melalui satu periode koefisien.

Peta $P(x)=Mx+b$ disebut peta periode, atau peta Poincaré pada fase tetap. Ia affine karena gabungan peta linear dan translasi.

**Makna pengetahuan.** Kita mengubah sebuah pertanyaan tak hingga waktu menjadi masalah aljabar linear dimensi hingga. Tetapi informasi di antara dua waktu sampel tetap perlu digunakan saat menarik kesimpulan kontinuitas dan batas solusi.

### Identitas pergeseran matriks fundamental

Matriks $Y(t)=X(t+T)$ memenuhi persamaan

```math
Y'(t)=A(t+T)X(t+T)=A(t)Y(t).
```

Pada $t=0$, $Y(0)=M$. Matriks $X(t)M$ juga memenuhi sistem tersebut dengan data sama, sehingga keunikan memberi

```math
X(t+T)=X(t)M.
```

Urutan perkalian penting: hasilnya $X(t)M$, bukan selalu $MX(t)$. Karena matriks dapat tidak komutatif, jangan menukar urutan sembarangan.

Secara induktif, untuk bilangan bulat $n$,

```math
X(t+nT)=X(t)M^n.
```

Untuk $n\lt 0$, gunakan $X(t)=X(t-T)M$ dan kebalikan $M$.

Pada fase awal $s$, matriks transisi dari $s$ menuju $t$ adalah $\Phi(t,s)=X(t)X(s)^{-1}$. Monodromi pada fase $s$ ialah

```math
M_s=\Phi(s+T,s)=X(s)MX(s)^{-1}.
```

Jadi semua monodromi fase berbeda saling serupa. Eigenvalue dan ukuran blok Jordan mereka sama.

Bila menggunakan matriks fundamental tak ternormalisasi $Y(t)=X(t)C$ dengan $C$ invertibel, evolusi dalam koordinat awal $C$ direpresentasikan oleh $C^{-1}MC=Y(0)^{-1}Y(T)$. Evolusi fisik dari waktu nol ke $T$ ialah $Y(T)Y(0)^{-1}=M$. Dua pernyataan ini berbeda basis, tetapi spektrumnya sama.

### Periodisitas tepat sebagai titik tetap

Solusi $x(t)$ periodik dengan periode $T$ tepat ketika $x(T)=x(0)$.

Satu arah langsung dari definisi. Sebaliknya, $y(t)=x(t+T)$ memenuhi persamaan yang sama karena koefisien dan forcing periodik. Jika $x(T)=x(0)$, kedua solusi mempunyai data awal sama pada nol. Keunikan memberi $y(t)=x(t)$ untuk semua $t$. Tanpa periode koefisien dan keunikan, mengulang satu titik saja tidak cukup.

Maka persamaan solusi periodik adalah

```math
(I-M)x_0=b.
```

Dalam kasus homogen ($b=0$), solusi nol selalu periodik, sehingga pertanyaan mengenai eigenvalue satu harus dinyatakan untuk solusi periodik **nontrivial**. Solusi homogen nontrivial periodik dengan periode $T$ ada tepat ketika $1$ eigenvalue $M$. Jumlah dimensi ruang data periodik adalah $\dim\ker(I-M)$.

**Contoh skalar berkoefisien berubah.** Untuk $x'=(1+\cos t)x$ dengan $T=2\pi$,

```math
X(t)=e^{t+\sin t},\qquad M=e^{2\pi}.
```

Karena $M\ne1$, hanya solusi nol yang periodik. Meskipun koefisien periodik, semua solusi nonnol bertumbuh pada waktu sampel.

Untuk $x'=\cos t\,x$, $X(t)=e^{\sin t}$ dan $M=1$. Semua solusi $Ce^{\sin t}$ periodik. Kedua contoh menunjukkan bahwa periodisitas koefisien bukan jaminan periodisitas semua solusi.

### Bentuk affine pada fase berbeda

Jika $P_s$ memetakan data pada waktu $s$ menuju $s+T$, evolusi penuh dari nol ke $s$ adalah peta affine $Q_s(x)=X(s)x+c(s)$ dengan $c(s)=X(s)\int_0^sX(r)^{-1}f(r)\,dr$.

Karena $X(s)$ invertibel, $Q_s$ invertibel sebagai peta affine. Dari periodisitas dan keunikan, menjalani satu periode lalu berjalan dari $T$ ke $T+s$ sama dengan menjalani fase $s$ lalu periode berikutnya. Maka

```math
P_s Q_s=Q_s P,\qquad P_s=Q_s P Q_s^{-1}.
```

Akibatnya keberadaan titik tetap tidak bergantung pada pilihan fase. Titik tetap fase nol dipindahkan oleh $Q_s$ menjadi titik tetap fase $s$.

### Tiga kasus aljabar

1. Jika $I-M$ invertibel, terdapat tepat satu data awal periodik $(I-M)^{-1}b$, sehingga tepat satu solusi periodik.
2. Jika $I-M$ singular tetapi $b\in\operatorname{im}(I-M)$, terdapat tak hingga data periodik. Himpunannya $x_*+\ker(I-M)$ untuk salah satu solusi khusus $x_*$.
3. Jika $I-M$ singular dan $b\notin\operatorname{im}(I-M)$, tidak ada solusi periodik.

Contoh: misalkan $M=\operatorname{diag}(1,2)$ dan $b=(0,3)^T$. Syarat titik tetap memberi $0x_1=0$ dan $-x_2=3$, sehingga semua $(c,-3)^T$ merupakan data periodik. Jika $b$ diganti $(1,3)^T$, persamaan pertama menjadi $0=1$; tidak ada data periodik.

Kedua matriks $M$ tersebut invertibel, seperti halnya monodromi setiap sistem fundamental.

### Contoh forcing yang mencapai resonansi

Ambil sistem skalar $x'=1+\sin t$, periode $T=2\pi$. $X(t)=1$, $M=1$, dan

```math
b=\int_0^{2\pi}(1+\sin s)\,ds=2\pi.
```

Syarat titik tetap adalah $0\cdot x_0=2\pi$, tidak mungkin. Solusi $x(t)=x_0+t+1-\cos t$ mengandung pertumbuhan sekuler $t$. Kata *sekuler* di sini menunjuk pada komponen pertumbuhan jangka panjang, bukan istilah agama.

Jika forcing diganti $\sin t$, $b=0$. Setiap solusi $x_0+1-\cos t$ periodik.

Contoh dua dimensi dengan osilasi: ambil $J=\begin{pmatrix}0&-1\\1&0\end{pmatrix}$, $A=J$, $T=2\pi$, sehingga $M=I$. Forcing $f(t)=e^{Jt}v$ dengan $v=(1,0)^T$ periodik. Maka $X(s)^{-1}f(s)=v$, sehingga $b=2\pi v\ne0$. Solusi

```math
x(t)=e^{Jt}(x_0+tv).
```

Rotasi ortogonal mempertahankan norma, sementara faktor $x_0+tv$ bertumbuh. Tidak ada solusi periodik, meskipun forcing dan seluruh solusi homogen periodik.

## CII23.07 — Sistem adjoint, kompatibilitas Fredholm, dan teorema Massera

### Adjoint sebagai sistem penguji

Untuk sistem homogen $x'=A(t)x$, definisikan sistem adjoint real

```math
z'=-A(t)^Tz.
```

Istilah *adjoint* berasal dari Latin *adjungere*, menghubungkan atau memasangkan. Adjoint di sini dipasangkan dengan sistem asli melalui produk titik.

Jika $x'=Ax$ dan $z'=-A^Tz$,

```math
(z^Tx)'=(-A^Tz)^Tx+z^TAx=-z^TAx+z^TAx=0.
```

Jadi kuantitas $z^Tx$ konstan.

Bila $x'=Ax+f$, maka

```math
(z^Tx)'=z^Tf.
```

Ini adalah identitas dasar untuk kondisi kompatibilitas.

### Matriks fundamental adjoint

Diferensiasi identitas $Y^{-1}Y=I$ memberi

```math
(Y^{-1})'=-Y^{-1}Y'Y^{-1}.
```

Gunakan $Z(t)=X(t)^{-T}$, dengan notasi $X^{-T}=(X^{-1})^T$. Karena $(X^T)'=X^TA^T$,

```math
Z'=-(X^T)^{-1}(X^T)'(X^T)^{-1}
=-A^TZ.
```

Pada nol, $Z(0)=I$, sehingga $Z$ adalah matriks fundamental ternormalisasi adjoint. Monodromi adjoint $Z(T)=M^{-T}$.

Sebuah data $v$ memberikan solusi adjoint periodik jika $M^{-T}v=v$, ekuivalen dengan $M^Tv=v$. Jadi ruang data awal adjoint periodik adalah $\ker(I-M^T)$.

Untuk matriks persegi $I-M$, dimensi kernel sama dengan dimensi kernel transposenya, karena rank matriks dan transpose sama. Akibatnya ada solusi homogen nontrivial periodik jika dan hanya jika ada solusi adjoint nontrivial periodik. Ruang kedua kelompok dapat berbeda, namun dimensinya sama.

### Alternatif Fredholm dalam dimensi hingga

Untuk matriks real $B$, berlaku

```math
\operatorname{im}B=(\ker B^T)^\perp.
```

Bukti: jika $y=Bx$ dan $B^Tv=0$, maka $v^Ty=v^TBx=0$. Jadi citra terkandung di komplemen ortogonal kernel transpose. Kedua ruang berdimensi $\operatorname{rank}B$ (teorema rank-nullity dan kesamaan rank transpose), sehingga sama.

Nama Fredholm menghormati Erik Ivar Fredholm (1866–1927). Kita hanya menggunakan alternatif Fredholm dalam aljabar linear dimensi hingga, bukan versi operator integral tak hingga dimensi.

Dengan $B=I-M$, persamaan periodik solvable tepat ketika

```math
v^Tb=0\quad\text{untuk semua }v\in\ker(I-M^T).
```

Tulis $b=M\int_0^T X^{-1}(s)f(s)\,ds$. Untuk $v$ dalam kernel tadi, $v^TM=v^T$. Maka

```math
v^Tb=\int_0^T v^TX(s)^{-1}f(s)\,ds
=\int_0^T z(s)^Tf(s)\,ds,
```

dengan $z(s)=X(s)^{-T}v$, yaitu solusi adjoint periodik.

Jadi kondisi kompatibilitas yang tepat adalah

```math
\int_0^T z(s)^Tf(s)\,ds=0
\quad\text{untuk setiap solusi adjoint periodik }z.
```

Necessity juga langsung dari identitas $(z^Tx)'=z^Tf$: jika keduanya periodik, nilai produk titik pada awal dan akhir sama, sehingga integral nol. Sufficiency memerlukan alternatif Fredholm di atas.

Jika tidak ada solusi adjoint nontrivial periodik, syarat integral otomatis dipenuhi dan $I-M$ invertibel. Jika ada beberapa solusi adjoint independen, cukup memeriksa sebuah basis ruang data adjoint karena integral linear.

**Contoh.** Untuk $A=\operatorname{diag}(0,-2)$ dan $T=2\pi$,

```math
M=\operatorname{diag}(1,e^{-4\pi}),\qquad
M^{-T}=\operatorname{diag}(1,e^{4\pi}).
```

Solusi adjoint periodik hanya $z(t)=(c,0)^T$. Untuk forcing $f(t)=(\sin t+q,\cos t)^T$, syarat kompatibilitas

```math
\int_0^{2\pi}(\sin s+q)\,ds=2\pi q=0.
```

Jadi solusi periodik ada tepat ketika $q=0$. Ketika demikian, komponen pertama $x_1=C+1-\cos t$ bebas konstanta; komponen kedua mempunyai satu solusi periodik.

Untuk memperoleh komponen kedua, coba $x_2=a\cos t+b\sin t$. Dari $x_2'=-2x_2+\cos t$, koefisien memberi $b=-2a+1$ dan $-a=-2b$, sehingga $a=2/5$, $b=1/5$. Semua solusi periodik:

```math
x(t)=\begin{pmatrix}C+1-\cos t\\(2\cos t+\sin t)/5\end{pmatrix}.
```

### Jika tidak ada solusi periodik, semua solusi tak terbatas

Karena koefisien periodik, setiap langkah periode mengikuti peta affine yang sama. Untuk $x_n=x(nT)$,

```math
x_{n+1}=Mx_n+b,\qquad
x_n=M^nx_0+\sum_{k=0}^{n-1}M^kb.
```

Jika tidak ada titik tetap, $b\notin\operatorname{im}(I-M)$. Alternatif Fredholm memberi $v\in\ker(I-M^T)$ dengan $v^Tb\ne0$. Maka

```math
v^Tx_{n+1}=v^TMx_n+v^Tb=v^Tx_n+v^Tb,
```

sehingga

```math
v^Tx_n=v^Tx_0+n\,v^Tb.
```

Nilai absolut ruas kanan menuju tak hingga, baik $v^Tb$ positif maupun negatif. Dari Cauchy–Schwarz,

```math
\|x_n\|_2\ge\frac{|v^Tx_n|}{\|v\|_2}\to\infty.
```

Jadi setiap solusi tak terbatas, bahkan normanya pada waktu sampel $nT$ menuju tak hingga.

Kita dapat memperkuat ke waktu kontinu. Untuk $0\le s\le T$, tulis

```math
x(nT+s)=X(s)x_n+c(s).
```

Pada interval kompak itu, $\|X(s)^{-1}\|_2$ terbatas oleh suatu $C\gt 0$ dan $\|c(s)\|_2\le D$. Maka

```math
\|x(nT+s)\|_2\ge \frac{\|x_n\|_2}{C}-D.
```

Ruas kanan menuju tak hingga seragam terhadap $s$. Jadi dalam kasus ketidakcocokan titik tetap ini, norma seluruh lintasan menuju tak hingga.

### Teorema Massera (versi linear dimensi hingga)

**Pernyataan.** Untuk sistem linear $x'=A(t)x+f(t)$ dengan $A,f$ kontinu dan periodik berperiode bersama $T\gt 0$, jika ada satu solusi terbatas ketika $t\to+\infty$, maka ada solusi periodik berperiode $T$.

Bukti kontraposisi: bila tidak ada solusi periodik, tidak ada titik tetap peta affine; argumen Fredholm tadi memberi pertumbuhan linear proyeksi setiap solusi dan ketakterbatasan. Kontradiksi dengan adanya solusi terbatas.

Arah sebaliknya juga benar pada sistem ini: jika ada solusi periodik kontinu, ia terbatas karena interval satu periode kompak. Maka eksistensi solusi terbatas dan eksistensi solusi periodik ekuivalen dalam asumsi tersebut.

Ini dinamai dari José Luis Massera. Jangan memperluas bukti ini ke sistem nonlinear sembarang: argumen menggunakan peta periode affine dan ruang range/kernel matriks.

Contoh mengapa satu solusi terbatas tidak berarti semua solusi terbatas: $x'=x+1$. Koefisien dan forcing konstan, sehingga periodik dengan setiap $T\gt 0$. Solusi khusus $x=-1$ konstan. Solusi lain $x=-1+Ce^t$ tak terbatas bagi $C\ne0$.

### Resonansi dengan dan tanpa kompatibilitas

Jika $1$ adalah eigenvalue monodromi dan forcing memenuhi kompatibilitas, terdapat banyak solusi periodik. Namun solusi nonperiodik dapat tak terbatas.

Penyebabnya adalah dinamika homogen. Setelah memilih solusi periodik $x_*(t)$, seluruh solusi paksa adalah

```math
x(t)=x_*(t)+X(t)(x_0-x_*(0)).
```

Jadi selisih dua solusi mengikuti sistem homogen. Bila terdapat multiplier bermodulus lebih dari satu, ada solusi homogen bertumbuh. Jika eigenvector kompleks, tulis sebagai $p+iq$; jika kedua solusi real dari $p,q$ terbatas, solusi kompleksnya juga terbatas, bertentangan dengan pertumbuhan modulus. Maka sedikitnya satu solusi real tak terbatas.

Blok Jordan tidak semisederhana pada modulus satu juga dapat menghasilkan ketakterbatasan. Jadi mengetahui ada eigenvalue satu saja tidak menjawab semua pertanyaan stabilitas.

**Koreksi pembacaan R5b.** Hlm. 234–236 harus dipahami menggunakan solusi periodik homogen *nontrivial*, sebab solusi nol selalu periodik. Pernyataan pada hlm. 235 bahwa proyeksi $v^Tx_n\to+\infty$ memerlukan pemilihan tanda $v$; tanpa memilih tanda, proyeksi bisa menuju $-\infty$, tetapi modulus tetap tak terbatas. Apabila eigenvalue tak stabil kompleks, argumen pertumbuhan real di atas diperlukan.

## CII23.08 — Multiplier Floquet, stabilitas, dan faktorisasi kompleks

### Multiplier dan eksponen

Eigenvalue $M$ disebut *Floquet multipliers*, dinamai dari Gaston Floquet (1847–1920).

Karena $M=X(T)$ invertibel, multiplier tidak pernah nol. Nilai satu berarti terdapat solusi homogen nontrivial yang kembali ke data sama setelah satu periode.

Jika $Mv=\rho v$ dengan vektor eigen kompleks, maka

```math
X(t+nT)v=X(t)M^nv=\rho^nX(t)v.
```

Multiplier adalah faktor pertumbuhan per satu periode, bukan eigenvalue instan $A(t)$ pada satu waktu.

Misalnya sistem skalar $x'=a(t)x$ memiliki multiplier

```math
\rho=\exp\left(\int_0^Ta(s)\,ds\right).
```

Ia bergantung pada integral koefisien, bukan nilai $a(0)$ saja.

### Interpolasi kompak: dari sampel ke semua waktu

Untuk $t=nT+s$, $n\ge0$, $0\le s\lt T$, identitas pergeseran memberi $X(t)=X(s)M^n$.

Karena $X$ dan $X^{-1}$ kontinu pada $[0,T]$, ambil konstanta positif $C_1,C_2$ dengan $\|X(s)\|_2\le C_1$ dan $\|X(s)^{-1}\|_2\le C_2$. Maka bagi setiap $v$,

```math
\frac{\|M^nv\|_2}{C_2}\le\|X(nT+s)v\|_2\le C_1\|M^nv\|_2.
```

Ini menjembatani perilaku sampel dan seluruh waktu, dengan faktor terbatas dari lintasan satu periode.

Kesimpulan berikut berasal dari bentuk Jordan $M$:

- Semua solusi homogen menuju nol tepat ketika semua multiplier $|\rho|\lt 1$.
- Semua solusi homogen terbatas untuk $t\ge0$ tepat ketika semua $|\rho|\le1$, dan setiap blok Jordan bagi multiplier bermodulus satu berukuran satu (semisederhana).
- Jika ada $|\rho|\gt 1$ atau blok Jordan ukuran lebih dari satu pada $|\rho|=1$, terdapat solusi tak terbatas.

**Istilah.** *Semisederhana* (semisimple) untuk eigenvalue berarti multiplicity geometri sama dengan multiplicity aljabarnya, atau seluruh blok Jordan untuk nilai itu berukuran satu. Bukan berarti seluruh matriks harus diagonalizable.

Bukti: pangkat blok Jordan $J=\rho I+N$ adalah $\sum_{k=0}^{\min(n,m-1)}\binom nk\rho^{n-k}N^k$. Untuk modulus kurang dari satu, faktor eksponensial mendominasi pangkat $n$. Untuk modulus satu, blok ukuran satu tetap terbatas; bila ukuran lebih dari satu, sebuah vektor rantai tertinggi memiliki koefisien yang bertumbuh seperti binomial $n$ (atau pangkat lebih tinggi), sehingga tidak terbatas dalam koordinat basis. Untuk modulus lebih dari satu, aksi pada eigenvector bertumbuh. Keserupaan tetap tidak mengubah sifat terbatas atau menuju nol, lalu gunakan interpolasi kompak.

### Asimtotik, eksponensial, dan stabilitas

Untuk sistem linear homogen, stabilitas Lyapunov nol (bagi waktu awal tetap nol) berarti: setiap toleransi $\varepsilon\gt 0$ memiliki $\delta\gt 0$ sehingga $\|x_0\|_2\lt \delta$ mengakibatkan $\|x(t)\|_2\lt \varepsilon$ untuk semua $t\ge0$.

Jika $\sup_t\|X(t)\|_2\lt \infty$, cukup pilih $\delta$ sebagai toleransi dibagi batas ini. Sebaliknya, stabilitas dengan $\varepsilon=1$ memberi suatu $\delta\gt 0$; untuk setiap vektor unit $v$, data $\delta v/2$ menghasilkan $\|X(t)v\|_2\lt 2/\delta$, sehingga norma operator dibatasi. Jadi stabilitas ekuivalen dengan syarat semua multiplier pada atau di dalam lingkaran unit, dengan semisederhana di batas.

Stabilitas asimtotik berarti stabil dan semua solusi dari lingkungan awal menuju nol. Linearitas memperluas konvergensi lokal menjadi semua data; ekuivalen dengan semua multiplier di interior lingkaran unit.

Bahkan ada peluruhan eksponensial. Pilih $q$ antara $\max|\rho|$ dan satu. Untuk setiap blok dengan $|\rho|\lt q$, faktor $n^k|\rho|^n$ dibatasi oleh suatu konstanta kali $q^n$; ini mengikuti karena $n^k(|\rho|/q)^n$ terbatas. Ada batas $\|M^n\|_2\le Cq^n$, dan interpolasi memberi

```math
\|X(t)\|_2\le C'e^{-\gamma t},
\qquad \gamma=-\frac{\ln q}{T}\gt 0.
```

Karena $t=nT+s$, $q^n=e^{-\gamma t}e^{\gamma s}\le e^{\gamma T}e^{-\gamma t}$. Faktor ini terserap dalam konstanta $C'$.

**Contoh marginal.** Sistem $x'=Jx$ dengan $J$ rotasi dan $T=2\pi$ mempunyai $M=I$, sehingga stabil tetapi tidak menuju nol untuk data nonnol. Sistem $x'=Nx$ dengan $N=\begin{pmatrix}0&1\\0&0\end{pmatrix}$ mempunyai $M=I+TN$, semua eigenvalue satu, namun blok Jordan ukuran dua. Solusi dengan data $(0,1)^T$ adalah $(t,1)^T$, tak terbatas.

**Contoh forcing dengan solusi periodik unik tetapi tidak stabil.** Persamaan $x'=2x+\cos t$ mempunyai $T=2\pi$ dan multiplier $e^{4\pi}\gt 1\ne1$. Maka terdapat satu solusi periodik. Dengan menebak $x=a\cos t+b\sin t$, didapat $b=2a+1$, $-a=2b$, sehingga $a=-2/5$, $b=1/5$. Solusi lain adalah $(-2\cos t+\sin t)/5+Ce^{2t}$, tak terbatas jika $C\ne0$.

### Faktorisasi Floquet melalui logaritma matriks kompleks

Kita tambahkan bentuk yang lebih kuat: $X(t)$ dapat dinyatakan sebagai hasil kali faktor periodik dan eksponensial matriks konstan di atas $\mathbb C$.

Buktikan dahulu setiap matriks invertibel kompleks $M$ memiliki logaritma matriks kompleks $L$ dengan $e^L=M$.

Ambil bentuk Jordan $M=SJS^{-1}$. Untuk sebuah blok $J_\rho=\rho I+N$ ukuran $m$, dengan $\rho\ne0$ dan $N^m=0$, tulis $J_\rho=\rho(I+U)$ dengan $U=N/\rho$. Pilih satu logaritma kompleks skalar $\ell$ dari $\rho$ (sehingga $e^\ell=\rho$).

Definisikan

```math
L_\rho=\ell I+\sum_{k=1}^{m-1}\frac{(-1)^{k+1}}{k}U^k.
```

Bagian jumlah berhingga adalah polinom logaritma $I+U$. Identitas $\exp(\log(1+z))=1+z$ berlaku bagi deret skalar lokal di nol. Identitas koefisien hingga pangkat $m-1$ dapat dievaluasi pada $U$ karena $U^m=0$; suku yang lebih tinggi lenyap. Dengan demikian eksponensial polinom nilpoten ini persis $I+U$. Karena $\ell I$ komutatif dengan polinom itu, $e^{L_\rho}=\rho(I+U)=J_\rho$.

Gabungkan blok-blok $L_\rho$ dan ubah basis dengan $S$. Ini menghasilkan $L$ dengan $e^L=M$. Pilihan logaritma skalar berbeda dapat menghasilkan $L$ berbeda.

Ambil $B=L/T$, sehingga $e^{TB}=M$. Definisikan

```math
Q(t)=X(t)e^{-tB}.
```

Maka

```math
Q(t+T)=X(t)M e^{-(t+T)B}
=X(t)e^{-tB}=Q(t),
```

karena $M=e^{TB}$ komutatif dengan setiap eksponensial dari $B$. $Q(t)$ invertibel. Jadi

```math
X(t)=Q(t)e^{tB},\qquad Q(t+T)=Q(t).
```

Inilah faktorisasi Floquet kompleks. Eigenvalue $B$ dapat disebut eksponen Floquet; nilai $\lambda$ yang terkait dengan multiplier $\rho$ memenuhi $e^{T\lambda}=\rho$. Bagian real $\operatorname{Re}\lambda=\ln|\rho|/T$ tidak bergantung pada pilihan argumen, sedangkan bagian imajiner boleh berubah sebanyak kelipatan $2\pi/T$.

Untuk data real, walaupun faktor kompleks dipakai, produk $X(t)$ yang semula dibangun adalah real. Tidak boleh mengklaim selalu ada pilihan $B$ real dengan periode $T$. Sebagai contoh, $M=\operatorname{diag}(-2,-3)$ mempunyai determinan positif, tetapi tidak memiliki logaritma real. Jika $B$ real dan $e^B=M$, maka $B$ komutatif dengan $M$ (karena $B$ komutatif dengan deret eksponensialnya). Komutasi dengan diagonal yang entri berbeda memaksa $B$ diagonal. Eksponensial matriks diagonal real memiliki diagonal positif, kontradiksi. Jadi determinan positif saja tidak cukup.

Monodromi demikian dapat terjadi bagi sistem real periodik: buat lintasan invertibel dari $I$ ke $M$ sebagai produk rotasi dari sudut nol ke $\pi$ dan penskalaan positif $(2,3)$, dengan perubahan halus yang datar di ujung. Definisikan $A=X'X^{-1}$ sepanjang satu periode dan ulangi $A$ periodik. Karena $A=0$ di sekitar ujung, perpanjangan kontinu. Matriks fundamental memiliki monodromi $M$. Ini menjelaskan bahwa caveat logaritma real bukan sekadar contoh matriks yang mustahil menjadi monodromi.

Faktorisasi khusus ini membantu memahami skala eksponensial dan faktor periodik, tetapi kriteria stabilitas sudah dibuktikan tanpa mengambil logaritma matriks. Tidak perlu memaksakan bentuk logaritma real pada sistem yang tidak mendukungnya.

## Latihan bertahap

### A — Peta periode dan titik tetap (1–18)

1. Tentukan monodromi skalar $x'=(2+\cos t)x$ untuk $T=2\pi$.
2. Tentukan monodromi skalar $x'=3\sin t\,x$ untuk $T=2\pi$.
3. Selesaikan data awal periodik jika $M=\operatorname{diag}(2,1/2)$, $b=(4,3)^T$.
4. Tentukan semua titik tetap bila $M=\operatorname{diag}(1,3)$, $b=(0,8)^T$.
5. Apakah ada titik tetap jika $M=\operatorname{diag}(1,3)$, $b=(2,8)^T$?
6. Untuk $M=\begin{pmatrix}1&2\\0&1\end{pmatrix}$ dan $b=(6,0)^T$, tentukan titik tetap.
7. Untuk matriks soal 6, bagaimana bila $b=(0,1)^T$?
8. Jika $x'=2x$ dan periode yang dipilih $T=1$, tentukan $M$, lalu periode $T=2$.
9. Jika $M=X(T)$, buktikan $X(3T)=M^3$.
10. Buktikan $X(-T)=M^{-1}$.
11. Jika $M_s=S M S^{-1}$ dengan $S=\operatorname{diag}(2,1)$ dan $M=\begin{pmatrix}1&1\\0&1\end{pmatrix}$, hitung $M_s$.
12. Jika matriks fundamental tak ternormalisasi $Y(t)=X(t)C$, hitung $Y(0)^{-1}Y(T)$.
13. Untuk $x'=\cos t$, tentukan seluruh solusi $2\pi$-periodik.
14. Untuk $x'=2+\cos t$, buktikan tidak ada solusi $2\pi$-periodik.
15. Untuk $x'=-x+2$, $T=1$, tentukan $M,b$, dan titik tetap.
16. Untuk rotasi $J=\begin{pmatrix}0&-1\\1&0\end{pmatrix}$ dengan periode yang dipilih $T=\pi$, tentukan monodromi dan solusi homogen $\pi$-periodik.
17. Untuk sistem soal 16, apakah ada solusi homogen nontrivial $2\pi$-periodik?
18. Jika $P(x)=Mx+b$ memiliki titik tetap $w$ dan $Q(x)=Sx+c$ invertibel affine, tunjukkan $Q(w)$ adalah titik tetap $QPQ^{-1}$.

### B — Adjoint dan kompatibilitas (19–34)

19. Jika $A(t)=\operatorname{diag}(\sin t,-1)$, tulis sistem adjoint.
20. Untuk $M=\operatorname{diag}(1,4)$, tentukan $M^{-T}$.
21. Tentukan ruang data adjoint periodik pada soal 20.
22. Jika $f(t)=(3\cos t+1,\sin t)^T$ dan $A=\operatorname{diag}(0,-1)$ dengan $T=2\pi$, periksa kompatibilitas.
23. Ulangi soal 22 dengan $f(t)=(3\cos t,\sin t)^T$.
24. Untuk soal 23, temukan solusi periodik komponen kedua.
25. Jika $M=\begin{pmatrix}1&1\\0&1\end{pmatrix}$, tentukan $\ker(I-M^T)$.
26. Untuk monodromi soal 25, periksa kompatibilitas $b=(2,0)^T$ dan $b=(0,2)^T$.
27. Buktikan jika $Y(t)$ invertibel, $(Y^{-1})'=-Y^{-1}Y'Y^{-1}$.
28. Jika $x'=Ax+f$ dan $z'=-A^Tz$, buktikan $(z^Tx)'=z^Tf$.
29. Buktikan kebutuhan kondisi integral adjoint jika $x,z$ periodik.
30. Untuk $x'=\cos t\,x+f(t)$, temukan semua solusi adjoint $2\pi$-periodik dan syarat integral kompatibilitas.
31. Pada soal 30, apakah $f(t)=\cos t\,e^{\sin t}$ memenuhi kondisi?
32. Pada soal 30, apakah $f(t)=e^{\sin t}$ memenuhi kondisi?
33. Untuk peta $P(x)=\operatorname{diag}(1,1/2)x+(2,0)^T$, hitung $x_n$ jika $x_0=(1,4)^T$, dan jelaskan ketakterbatasan.
34. Buktikan jika $b$ tidak berada dalam range $I-M$, ada vektor $v$ dengan $M^Tv=v$ dan $v^Tb\ne0$.

### C — Stabilitas dan Floquet (35–50)

35. Klasifikasikan stabilitas homogen jika semua multiplier adalah $1/2$, $-1/3$ dan $i/2$.
36. Klasifikasikan stabilitas jika $M=\operatorname{diag}(1,1/2)$.
37. Klasifikasikan stabilitas jika $M=\begin{pmatrix}1&1\\0&1\end{pmatrix}$.
38. Klasifikasikan stabilitas jika $M=\begin{pmatrix}-1&1\\0&-1\end{pmatrix}$.
39. Klasifikasikan stabilitas jika $M$ memiliki multiplier $2$ dan $1/4$.
40. Buktikan jika $M$ diagonalizable dan semua $|\rho|\le1$, maka $M^n$ terbatas.
41. Jika $x'=(\cos t-1)x$, hitung multiplier dan klasifikasi.
42. Jika $x'=(\sin t+1)x$, hitung multiplier dan klasifikasi.
43. Jika solusi periodik $x_*(t)$ ada, buktikan selisih solusi paksa dari $x_*$ memenuhi sistem homogen.
44. Bila semua multiplier bermodulus kurang dari satu, jelaskan mengapa solusi paksa periodik unik dan menarik semua solusi.
45. Bila $M=I$ dan $b=0$, apakah semua solusi paksa periodik?
46. Jika $M=I$ dan $b\ne0$, tunjukkan pertumbuhan waktu sampel.
47. Untuk $\rho=4i$ dan $T=2$, temukan seluruh kemungkinan eksponen skalar Floquet.
48. Untuk $M=\begin{pmatrix}2&1\\0&2\end{pmatrix}$, temukan logaritma real menggunakan bagian nilpoten.
49. Untuk $M=\operatorname{diag}(-4,-5)$, berikan logaritma kompleks dan buktikan tidak ada logaritma real.
50. Jika $M=e^{TB}$ dan $Q(t)=X(t)e^{-tB}$, buktikan periodisitas $Q$.

## Pembahasan latihan

### A

1. $X(t)=e^{2t+\sin t}$. Maka $M=e^{4\pi}$.
2. $X(t)=e^{3(1-\cos t)}$, jadi $M=1$.
3. $I-M=\operatorname{diag}(-1,1/2)$, sehingga $x_1=-4,x_2=6$.
4. Syarat $0x_1=0$ dan $-2x_2=8$. Titik tetap $(c,-4)^T$.
5. Tidak. Syarat pertama $0x_1=2$ mustahil.
6. $(I-M)x=(-2x_2,0)^T=(6,0)^T$. Titik tetap $(c,-3)^T$.
7. Tidak. Komponen kedua citra selalu nol, sedangkan $b_2=1$.
8. $X(t)=e^{2t}$. Monodromi untuk $T=1$ adalah $e^2$; untuk $T=2$ adalah $e^4$.
9. $X(t+T)=X(t)M$. Berturut-turut $X(2T)=M^2$ dan $X(3T)=M^3$.
10. $I=X(0)=X(-T+T)=X(-T)M$. Kalikan dengan $M^{-1}$.
11. Perkalian memberi $\begin{pmatrix}1&2\\0&1\end{pmatrix}$.
12. $Y(0)=C$, $Y(T)=MC$, sehingga hasil $C^{-1}MC$.
13. Integrasi memberi $x=x_0+\sin t$ untuk $x_0$ real sembarang, semuanya periodik.
14. $x=x_0+2t+\sin t$, maka $x(2\pi)-x(0)=4\pi\ne0$.
15. $X(t)=e^{-t}$, $M=e^{-1}$, dan $b=X(1)\int_0^1 e^s2\,ds=2(1-e^{-1})$. Titik tetap dua.
16. $X(t)$ rotasi sudut $t$, sehingga $M=-I$ untuk $T=\pi$. Syarat $2x_0=0$ memberi hanya solusi nol.
17. Ya. Monodromi untuk $2\pi$ adalah $I$, jadi setiap solusi homogen $2\pi$-periodik.
18. $(QPQ^{-1})(Q(w))=Q(P(w))=Q(w)$.

### B

19. $z_1'=-(\sin t)z_1$, $z_2'=z_2$.
20. $M^{-T}=\operatorname{diag}(1,1/4)$.
21. Data periodik memenuhi $M^Tv=v$, sehingga $v_2=0$; ruang $(c,0)^T$.
22. Solusi adjoint periodik $z=(c,0)^T$. Integral kompatibilitas $c\int_0^{2\pi}(3\cos t+1)\,dt=2\pi c$, tidak selalu nol. Tidak ada solusi periodik.
23. Integral $3c\int_0^{2\pi}\cos t\,dt=0$, jadi ada solusi periodik.
24. $x_2'=-x_2+\sin t$. Misalkan $x_2=a\cos t+b\sin t$. Maka $b=-a$ dan $-a=-b+1$, sehingga $a=-1/2$, $b=1/2$. Solusi $(\sin t-\cos t)/2$.
25. $I-M^T=\begin{pmatrix}0&0\\-1&0\end{pmatrix}$. Kernel $(0,c)^T$.
26. Syarat $v^Tb=0$ bagi semua $v=(0,c)^T$ berarti komponen kedua $b$ nol. Jadi $(2,0)^T$ kompatibel, $(0,2)^T$ tidak.
27. $(Y^{-1})'Y+Y^{-1}Y'=0$. Kalikan di kanan dengan $Y^{-1}$.
28. Aturan produk memberi $(-A^Tz)^Tx+z^T(Ax+f)=z^Tf$.
29. Integrasikan identitas pada soal 28 dari nol ke $T$. Produk pada kedua ujung sama oleh periodisitas, jadi integral forcing dengan adjoint nol.
30. $z'=-\cos t\,z$, sehingga $z(t)=c e^{-\sin t}$, semua periodik. Syarat $\int_0^{2\pi}e^{-\sin t}f(t)\,dt=0$.
31. Integran menjadi $\cos t$, integral nol; kompatibel.
32. Integran menjadi satu dan integral $2\pi$, tidak kompatibel.
33. Komponen pertama bertambah dua setiap langkah dan komponen kedua dibagi dua. $x_n=(1+2n,4/2^n)^T$, normanya tidak terbatas.
34. $\operatorname{im}(I-M)=(\ker(I-M^T))^\perp$. Bila $b$ tidak di range, ia tidak ortogonal terhadap seluruh kernel transpose. Maka terdapat $v$ dalam kernel tersebut dengan $v^Tb\ne0$, dan $M^Tv=v$.

### C

35. Semua modulus kurang dari satu, jadi stabil asimtotik dengan peluruhan eksponensial. Jika diasumsikan matriks real dengan eigenvalue kompleks, pasangan konjugat $-i/2$ juga harus ada.
36. Modulus satu semisederhana, semua lainnya kurang dari satu. Stabil tetapi tidak asimtotik.
37. Eigenvalue satu dengan blok panjang dua, pangkat $I+nN$ tidak terbatas. Tidak stabil.
38. Tulis $M=-I+N$ dengan $N^2=0$. $M^n=(-1)^n(I-nN)$; tak terbatas. Tidak stabil.
39. Multiplier dua lebih dari satu; ada solusi bertumbuh, sistem tidak stabil.
40. $M=SDS^{-1}$, $D^n$ diagonal dengan modulus entri paling besar satu. Maka $\|M^n\|_2\le\|S\|_2\|S^{-1}\|_2$.
41. $X(t)=e^{\sin t-t}$, multiplier $e^{-2\pi}\lt 1$, stabil asimtotik.
42. $X(t)=e^{1-\cos t+t}$, multiplier $e^{2\pi}\gt 1$, tidak stabil.
43. $(x-x_*)'=A(x-x_*)$ karena forcing yang sama saling menghapus.
44. Tidak ada multiplier satu, maka $I-M$ invertibel dan titik tetap unik. Selisih dari solusi periodik memenuhi sistem homogen, yang meluruh eksponensial. Jadi semua solusi mendekati lintasan periodik tersebut.
45. Ya. $P(x)=x$, semua data awal kembali tepat setelah satu periode; keunikan memberi periodisitas.
46. $x_{n+1}=x_n+b$ sehingga $x_n=x_0+nb$. Bila $b\ne0$, $\|x_n\|_2\ge n\|b\|_2-\|x_0\|_2\to\infty$.
47. $e^{2\lambda}=4i$. Maka $2\lambda=\ln4+i(\pi/2+2\pi k)$; semua eksponen $\lambda=\ln2+i(\pi/4+\pi k)$.
48. $M=2(I+U)$ dengan $U=\begin{pmatrix}0&1/2\\0&0\end{pmatrix}$ dan $U^2=0$. Logaritma $(\ln2)I+U$; eksponensialnya $2(I+U)$.
49. $L=\operatorname{diag}(\ln4+i\pi,\ln5+i\pi)$. Jika $L$ real dan $e^L=M$, maka $L$ komutatif dengan $M$ sehingga diagonal karena diagonal $M$ berbeda. Eksponensial diagonal real selalu positif, kontradiksi.
50. $Q(t+T)=X(t)M e^{-(t+T)B}=X(t)e^{TB}e^{-TB}e^{-tB}=Q(t)$.

## Evaluasi penguasaan

Total 40 poin; masing-masing 4 poin. Sasaran 32.

1. Dari keunikan sistem, buktikan $X(t+T)=X(t)M$, dan turunkan monodromi fase $s$.
2. Buktikan bahwa solusi paksa periodik tepat ketika $(I-M)x_0=b$, dan klasifikasikan semua kemungkinan banyaknya solusi.
3. Untuk $M=\begin{pmatrix}1&3\\0&1\end{pmatrix}$, $b=(9,0)^T$, tentukan data periodik. Apakah semua solusi paksa terbatas? Jelaskan.
4. Buktikan matriks fundamental adjoint adalah $X^{-T}(t)$, kemudian buktikan kondisi integral kompatibilitas perlu dan cukup.
5. Untuk $x'=\operatorname{diag}(0,-3)x+(\cos t,2\sin t)^T$, $T=2\pi$, tentukan seluruh solusi periodik dan apakah mereka menarik semua solusi.
6. Buktikan teorema Massera untuk sistem linear periodik dimensi hingga. Sebutkan kondisi yang membuat bukti ini tidak bisa diterapkan langsung ke sistem nonlinear.
7. Buktikan bahwa semua solusi homogen terbatas waktu kontinu tepat ketika semua multiplier bermodulus paling besar satu dan setiap blok Jordan pada lingkaran unit berukuran satu.
8. Buktikan peluruhan eksponensial seluruh sistem bila semua multiplier interior lingkaran unit, memakai pembagian waktu $nT+s$.
9. Untuk blok matriks $\begin{pmatrix}-2&1\\0&-2\end{pmatrix}$, konstruksikan logaritma kompleks dengan polinom nilpoten dan verifikasi eksponensialnya.
10. Tunjukkan bahwa setiap matriks monodromi invertibel kompleks memiliki faktorisasi Floquet; mengapa logaritma real tidak dijamin hanya dari monodromi real dengan determinan positif?

### Kunci evaluasi

1. $Y(t)=X(t+T)$ dan $X(t)M$ memenuhi $Y'=A(t)Y$ dengan data awal $M$. Keunikan menghasilkan kesamaan. Transisi fase $s$ adalah $\Phi(s+T,s)=X(s+T)X(s)^{-1}=X(s)MX(s)^{-1}$, sehingga monodromi semua fase serupa.
2. Variasi konstanta memberi $x(T)=Mx_0+b$. Syarat $x(T)=x(0)=x_0$ setara dengan $(I-M)x_0=b$. Periodisitas koefisien dan keunikan membuat kesamaan awal–akhir cukup untuk seluruh lintasan periodik. Jika $I-M$ invertibel, solusi satu; jika singular dan $b$ di citra, himpunan data affine $x_*+\ker(I-M)$ tak hingga; jika tidak di citra, tidak ada.
3. Persamaan pertama $-3x_2=9$, kedua nol. Data periodik $(c,-3)^T$. Himpunan titik tetap ada, tetapi selisih solusi paksa dengan solusi periodik evolusinya $M^nv$ pada waktu sampel. Karena $M^n=\begin{pmatrix}1&3n\\0&1\end{pmatrix}$, $v=(0,1)^T$ menghasilkan pertumbuhan linear. Tidak semua solusi terbatas.
4. $(X^T)'=X^TA^T$ dan rumus turunan invers memberi $(X^{-T})'=-A^TX^{-T}$ serta nilai identitas pada nol. Data adjoint periodik memenuhi $M^Tv=v$. Untuk $z=X^{-T}v$, integral $z^Tf$ sama dengan $v^T\int_0^T X^{-1}f=v^Tb$, karena $v^TM=v^T$. Alternatif Fredholm mengatakan $b\in\operatorname{im}(I-M)$ tepat ketika seluruh produk tersebut nol. Ini membuktikan kedua arah.
5. $x_1'= \cos t$, jadi $x_1=C+\sin t$ periodik. Untuk $x_2'=-3x_2+2\sin t$, ambil $x_2=a\cos t+b\sin t$; $b=-3a$, $-a=-3b+2$, sehingga $a=-1/5$, $b=3/5$. Solusi periodik seluruhnya $(C+\sin t,(-\cos t+3\sin t)/5)^T$. Setiap solusi mendekati suatu anggota keluarga ini berdasarkan nilai $x_1(0)$; tidak semua data mendekati satu anggota yang telah dipilih, karena selisih komponen pertama tetap.
6. Jika tidak ada solusi periodik, maka $b\notin\operatorname{im}(I-M)$. Ada $v$ dengan $M^Tv=v$ dan $v^Tb\ne0$. Dari rekursi periode $x_{n+1}=Mx_n+b$, $v^Tx_n=v^Tx_0+n v^Tb$. Modulusnya menuju tak hingga. Maka tidak ada solusi terbatas, membuktikan kontraposisi. Argumen memakai peta periode affine dan alternatif Fredholm; untuk sistem nonlinear peta ini tidak harus affine, sehingga bukti tidak berlaku langsung.
7. Tulis $X(nT+s)=X(s)M^n$. Norma $X(s)$ dan inversnya terbatas pada satu periode, sehingga seluruh lintasan terbatas tepat bila orbit sampel terbatas. Bentuk Jordan: $|\rho|\lt 1$ memberi peluruhan walaupun ada faktor polinomial; $|\rho|=1$ blok panjang satu terbatas; blok panjang lebih dari satu memiliki suku binomial tak terbatas; $|\rho|\gt 1$ memberi pertumbuhan pada eigenvector. Ini membuktikan syarat perlu dan cukup, termasuk mengambil bagian real atau imajiner bila eigenvector kompleks.
8. Pilih $q$ dengan $\max|\rho|\lt q\lt 1$. Setiap blok Jordan memberi batas konstanta kali $q^n$ karena faktor $n^k(|\rho|/q)^n$ terbatas (bila $\rho=0$, pangkat blok akhirnya nol). Setelah keserupaan, $\|M^n\|_2\le Cq^n$. Untuk $0\le s\lt T$, $\|X(s)\|_2$ terikat oleh $D$. Maka $\|X(t)\|_2\le DCq^n\le DCe^{\gamma T}e^{-\gamma t}$, dengan $\gamma=-\ln q/T$.
9. Tulis $M=-2(I+U)$ dengan $U=\begin{pmatrix}0&-1/2\\0&0\end{pmatrix}$. Karena $U^2=0$, ambil $L=(\ln2+i\pi)I+U$. Eksponensial $e^L=e^{\ln2+i\pi}(I+U)=-2(I+U)=M$. Ini adalah konstruksi kompleks; pertanyaan keberadaan logaritma real tidak boleh dijawab dari formula ini saja.
10. Untuk setiap blok Jordan $J_\rho=\rho(I+U)$ dengan $U$ nilpoten, ambil $\ell$ dengan $e^\ell=\rho$ dan $L_\rho=\ell I+\sum_{k=1}^{m-1}(-1)^{k+1}U^k/k$. Identitas koefisien formal logaritma–eksponensial sampai pangkat $m-1$ memberikan $e^{L_\rho}=J_\rho$. Gabungkan melalui keserupaan menjadi $L$ dengan $e^L=M$. Pilih $B=L/T$ dan $Q(t)=X(t)e^{-tB}$; dari identitas pergeseran dan $M=e^{TB}$, $Q(t+T)=Q(t)$. Jadi $X(t)=Q(t)e^{tB}$. Untuk real, $M=\operatorname{diag}(-2,-3)$ memiliki determinan enam positif tetapi tidak memiliki logaritma real: logaritma real harus komutatif dengan $M$ sehingga diagonal; eksponensial diagonal real positif. Kontradiksi.

## Daftar periksa

- Saya dapat membedakan periode koefisien dari periode suatu solusi.
- Saya memahami bagaimana monodromi berubah ketika fase dan basis awal berubah.
- Saya dapat mengubah pertanyaan solusi periodik menjadi titik tetap affine, termasuk kasus singular.
- Saya dapat menurunkan sistem adjoint dan membuktikan kompatibilitas forcing.
- Saya dapat membuktikan versi linear teorema Massera dan menyebutkan batas penerapannya.
- Saya dapat menilai stabilitas berdasarkan modulus multiplier dan ukuran blok Jordan marginal, dengan penghubung waktu kontinu yang sah.
- Saya memahami bagaimana faktorisasi kompleks Floquet dibuat dan mengapa faktor real berperiode sama tidak selalu tersedia.
