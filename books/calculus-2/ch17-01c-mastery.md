# CII 17.1 C — Evaluasi integral berganda dan perubahan koordinat

Integral berganda menambah dimensi akumulasi. Urutan integral, batas region, dan faktor Jacobian adalah bagian dari model, bukan hiasan notasi. Pada perubahan variabel, luas/volume diukur memakai nilai absolut determinant yang sesuai.

## 1. Petunjuk

Empat kelompok, enam soal masing-masing. Gambar atau jelaskan region dan tentukan parameter domain. Untuk improper multiple integral, nyatakan cara mengambil limit atau teorema yang membolehkan perubahan urutan.

## 2. Soal utama

### A — Double integral dan urutan

**A1.** Hitung $\int_0^1\int_0^2(x+2y)\,dy\,dx$.

**A2.** Ulangi A1 dengan urutan integrasi dibalik, dan verifikasi hasil.

**A3.** Hitung $\iint_D(x+y)\,dA$ untuk $D=\{(x,y):0\le x\le1,0\le y\le x\}$.

**A4.** Balik urutan $\int_0^2\int_{x^2}^{4}f(x,y)\,dy\,dx$ menjadi integral dahulu terhadap $x$, lalu $y$.

**A5.** Hitung area region antara $y=x^2$ dan $y=2x$ menggunakan double integral dan tentukan titik potong.

**A6.** Jelaskan mengapa Fubini untuk fungsi kontinu pada rectangle kompak tidak otomatis dapat dipakai untuk semua improper integral signed pada bidang.

### B — Triple integral dan region

**B1.** Hitung $\int_0^1\int_0^2\int_0^3 (x+y+z)\,dz\,dy\,dx$.

**B2.** Hitung volume tetrahedron $x,y,z\ge0$ dengan $x+y+z\le1$ melalui triple integral.

**B3.** Hitung $\iiint_E z\,dV$ di box $0\le x,y\le1$, $0\le z\le2$.

**B4.** Untuk region $0\le z\le1-x^2-y^2$ dan $x^2+y^2\le1$, nyatakan volume sebagai iterated integral Cartesian dan hitung dengan polar pada proyeksi bidang.

**B5.** Hitung massa lamina $\rho(x,y)=x+y$ pada unit square.

**B6.** Untuk integral volume dari B4, apakah memakai batas $0\le x,y\le1$ tanpa pembatas disk memberi region yang sama? Jelaskan.

### C — Jacobian dan koordinat

**C1.** Transformasi $x=2u+v$, $y=u-v$ dari unit square $0\le u,v\le1$. Tentukan area parallelogram image dengan Jacobian.

**C2.** Hitung $\iint_D (x^2+y^2)dA$ pada unit disk menggunakan polar.

**C3.** Hitung area annulus $1\le x^2+y^2\le4$ via polar.

**C4.** Hitung volume cylinder $x^2+y^2\le4$, $0\le z\le3$ via cylindrical coordinates.

**C5.** Hitung volume ball radius $R\gt 0$ via spherical coordinates dengan $\phi$ colatitude.

**C6.** Jelaskan mengapa area factor adalah $|\det J|$ untuk integral volume biasa; beri contoh orientation reversal.

### D — Improper, Gaussian dan density

**D1.** Gunakan polar coordinate untuk menghitung $\iint_{\mathbb R^2} e^{-(x^2+y^2)}dA$ sebagai limit positive disk.

**D2.** Deduksikan $\int_{-\infty}^\infty e^{-x^2}dx=\sqrt\pi$ dari D1 dan Fubini pada rectangles, dengan disk–square squeeze atau positive convergence proof.

**D3.** Deduksikan $\Gamma(1/2)=\sqrt\pi$ melalui substitusi dan hasil Gaussian.

**D4.** Hitung centroid lamina densitas seragam pada segitiga $x,y\ge0,x+y\le1$ menggunakan double integral.

**D5.** Tentukan volume ellipsoid $x^2/a^2+y^2/b^2+z^2/c^2\le1$ melalui transformasi linear dari unit ball.

**D6.** Mengapa polar domain $0\le r\le1,0\le\theta\le4\pi$ menghitung unit disk dua kali untuk integral nonnegatif, walaupun Jacobian benar?

## 3. Tantangan opsional

**T1.** Buktikan continuous Fubini pada rectangle menggunakan Riemann partitions dan uniform continuity, sehingga double Riemann sum mendekati kedua iterated integrals.

**T2.** Turunkan Jacobian polar dan spherical melalui determinant derivative. Jelaskan boundary singularity dan syarat pemakaian change of variables.

**T3.** Buktikan Gaussian integral dengan hanya finite square/disk inequalities, local Fubini, dan limit positive.

**T4.** Hitung volume intersection tiga cylinder unit radius yang sumbunya masing-masing koordinat $x,y,z$, yaitu $x^2+y^2\le1$, $x^2+z^2\le1$, $y^2+z^2\le1$. Gunakan simetri dan integrasi region pada octant pertama.

## 4. Pembahasan A

**A1.** Integral inner $[xy+y^2]_0^2=2x+4$. Outer $\int_0^1(2x+4)dx=5$.

**A2.** Dengan urutan dibalik, inner $\int_0^1(x+2y)dx=1/2+2y$. Outer dari nol sampai dua memberi satu ditambah empat, total lima.

**A3.** Inner $\int_0^x(x+y)dy=x^2+x^2/2=3x^2/2$. Outer $\int_0^1 3x^2/2\,dx=1/2$.

**A4.** Region memenuhi $0\le y\le4$ dan $0\le x\le\sqrt y$. Maka

```math
\int_0^4\int_0^{\sqrt y}f(x,y)\,dx\,dy.
```

Kesetaraan berlaku ketika regularitas/integrabilitas region dan fungsi memadai.

**A5.** Titik potong $x^2=2x$ memberi $x=0$ atau $2$. Region $0\le x\le2$, $x^2\le y\le2x$. Area

```math
\int_0^2\int_{x^2}^{2x}1\,dy\,dx
=\int_0^2(2x-x^2)dx=\frac43.
```

**A6.** Kontinuitas pada rectangle kompak memberi boundedness dan integrability yang dibutuhkan proof Riemann/Fubini. Pada improper signed integral, kontribusi positif dan negatif bisa tidak integrable absolut; berbagai exhaustion dan urutan limit dapat memberi hasil berbeda atau tidak ada. Perlu hipotesis absolute integrability atau theorem khusus (misalnya nonnegative integration dengan definisi yang sesuai), bukan hanya menukar simbol integral.

## 5. Pembahasan B

**B1.** Integral $z$ terlebih dahulu memberi $3x+3y+9/2$. Integrasi $y$ dari nol ke dua memberi $6x+6+9=6x+15$. Integral $x$ dari nol ke satu ialah 18.

**B2.** Pilih $0\le x\le1$, $0\le y\le1-x$, $0\le z\le1-x-y$. Volume

```math
\int_0^1\int_0^{1-x}(1-x-y)\,dy\,dx
=\int_0^1\frac{(1-x)^2}{2}dx=\frac16.
```

**B3.** Integral $z$ dari nol ke dua ialah dua. Area proyeksi unit square satu. Total dua.

**B4.** Kartesian:

```math
V=\int_{-1}^1\int_{-\sqrt{1-x^2}}^{\sqrt{1-x^2}}
  (1-x^2-y^2)\,dy\,dx.
```

Polar memberi $2\pi\int_0^1(1-r^2)r\,dr=2\pi(1/2-1/4)=\pi/2$.

**B5.** Massa $\int_0^1\int_0^1(x+y)dy dx=\int_0^1(x+1/2)dx=1$.

**B6.** Tidak. Batas $[0,1]^2$ hanya meliputi square kuadran pertama dan bahkan mencakup titik di luar unit disk. Region projection yang benar adalah disk lengkap; perubahan ke polar menyederhanakan batas menjadi $r\in[0,1]$, $\theta\in[0,2\pi]$.

## 6. Pembahasan C

**C1.** Jacobian $\begin{pmatrix}2&1\\1&-1\end{pmatrix}$ memiliki determinant $-3$. Area factor tiga. Unit square area satu, sehingga image area tiga.

**C2.** Dalam polar, $x^2+y^2=r^2$, elemen area $r\,dr\,d\theta$. Maka

```math
\iint_Dr^2\,dA=\int_0^{2\pi}\int_0^1r^3\,dr\,d\theta=\frac{\pi}{2}.
```

**C3.** Radius dari satu ke dua. Area $\int_0^{2\pi}\int_1^2 r\,dr\,d\theta=2\pi(3/2)=3\pi$.

**C4.** Jacobian cylindrical $r$. Volume $\int_0^3dz\int_0^{2\pi}d\theta\int_0^2r\,dr=3\cdot2\pi\cdot2=12\pi$.

**C5.** Spherical domain $\rho\in[0,R]$, $\phi\in[0,\pi]$, $\theta\in[0,2\pi]$. Jacobian magnitude $\rho^2\sin\phi$. Maka

```math
V=\int_0^R\rho^2d\rho\int_0^\pi\sin\phi\,d\phi\int_0^{2\pi}d\theta
=\frac43\pi R^3.
```

**C6.** Determinant signed dari linear map memuat orientasi, sedangkan volume geometris nonnegative. Map $(u,v)\mapsto(u,-v)$ memiliki determinant minus satu, tetapi area dipertahankan, bukan menjadi negatif. Karena itu gunakan absolute determinant dalam integrasi atas volume/area tidak berorientasi.

## 7. Pembahasan D

**D1.** Pada disk radius $R$, integrand $e^{-r^2}$. Integral

```math
2\pi\int_0^R e^{-r^2}r\,dr=\pi(1-e^{-R^2}).
```

Limit $R\to\infty$ adalah $\pi$. Karena fungsi nonnegatif, disk exhaustion memberi nilai finite dan stabil terhadap exhaustion yang proper; D2 memberi pembuktian squeeze konkret.

**D2.** Pada square $[-R,R]^2$, local Fubini memberi

```math
\iint_{[-R,R]^2}e^{-(x^2+y^2)}dA
=\left(\int_{-R}^R e^{-x^2}dx\right)^2.
```

Disk radius $R$ masuk square, square masuk disk radius $\sqrt2R$. Karena integrand nonnegative, nilai square dikurung dua nilai disk yang keduanya menuju $\pi$. Maka kuadrat integral satu dimensi menuju $\pi$. Nilai integral finite positif (symmetry and monotone limit), sehingga menuju $\sqrt\pi$.

**D3.** Substitusi $t=x^2$ pada $x\gt 0$ memberi

```math
\Gamma(1/2)=\int_0^\infty t^{-1/2}e^{-t}dt
=2\int_0^\infty e^{-x^2}dx
=\sqrt\pi.
```

Lakukan substitution pada endpoint finite positif dahulu lalu ambil limit; integrals positif converge.

**D4.** Area $\int_0^1(1-x)dx=1/2$. Momen terhadap sumbu $y$ ialah $\int_0^1x(1-x)dx=1/6$. Symmetry $x\leftrightarrow y$ memberi momen lainnya sama. Centroid $(1/3,1/3)$.

**D5.** Transformasi $(u,v,w)\mapsto(au,bv,cw)$ mengirim unit ball ke ellipsoid, determinant $abc\gt 0$. Volume $\frac43\pi abc$.

**D6.** Setiap interior point selain origin dipetakan dua kali karena θ range mencakup dua revolution; integral $r\,dr\,d\theta$ menjadi $2\pi$ alih-alih $\pi$. Change of variables memerlukan injectivity hampir di mana-mana/partition atau multiplicity yang memang dimaksud. Jacobian correct tidak menggantikan syarat domain.

## 8. Pembahasan tantangan

**T1.** Jika $f$ kontinu pada rectangle, ia uniformly continuous. Ambil partisi sumbu $x$ dan $y$ dengan mesh kecil. Double sum

```math
S=\sum_{i,j}f(\xi_i,\eta_j)\Delta x_i\Delta y_j
```

mendekati double integral karena oscillation pada setiap small rectangle uniformly kecil. Tetap pada setiap $\xi_i$, inner Riemann sum $\sum_j f(\xi_i,\eta_j)\Delta y_j$ mendekati $\int f(\xi_i,y)dy$ dengan error bound yang seragam terhadap $\xi_i$, oleh uniform continuity. Setelah dikalikan $\Delta x_i$ dan dijumlahkan, error total dikontrol. Outer Riemann sum dari fungsi $g(x)=\int f(x,y)dy$ menuju $\int g(x)dx$, karena $g$ kontinu (uniform continuity $f$ memberi bound integral change). Maka double sum menuju iterated integral urutan pertama. Argumen simetris untuk urutan lain. Semua sama.

**T2.** Polar derivative matrix

```math
J=\begin{pmatrix}
\cos\theta&-r\sin\theta\\
\sin\theta&r\cos\theta
\end{pmatrix},
\qquad \det J=r.
```

Untuk spherical $c(\rho,\phi,\theta)=(\rho\sin\phi\cos\theta,\rho\sin\phi\sin\theta,\rho\cos\phi)$, tiga partial derivative pada parameter interior saling ortogonal; norms $\|\partial_\rho c\|=1$, $\|\partial_\phi c\|=\rho$, $\|\partial_\theta c\|=\rho\sin\phi$. Maka absolute determinant produk ketiga norms, yaitu $\rho^2\sin\phi$. Determinant nol di $\rho=0$ dan poles $\sin\phi=0$; koordinat tidak invertible di sana. Pada integration region reguler, titik/axis/seam ini punya volume nol, sehingga dapat menangani melalui pemisahan dan limit. Jangan memaksakan global differentiable inverse pada titik singular.

**T3.** Definisikan $I_R=\int_{-R}^Re^{-x^2}dx\gt 0$. Pada square, Fubini continuous memberi $I_R^2$ exact. Dari disk-sandwich pada D2,

```math
\pi(1-e^{-R^2})\le I_R^2\le\pi(1-e^{-2R^2}).
```

Keduanya mendekati $\pi$; squeeze memberi $I_R\to\sqrt\pi$. Ini proof tanpa menukar dua improper limit signed yang tidak terkendali.

**T4.** Oleh symmetry terhadap tanda, cukup octant positif lalu kali delapan. Pada proyeksi $xy$, $x,y\ge0$ dan $x^2+y^2\le1$. Batas atas $z$ adalah minimum $\sqrt{1-x^2}$ dan $\sqrt{1-y^2}$, yakni $\sqrt{1-\max(x,y)^2}$. Proyeksi simetri tukar $x,y$ memberi dua kali bagian dengan $0\le y\le x$. Maka

```math
V=16\left(
\int_0^{1/\sqrt2} x\sqrt{1-x^2}\,dx+
\int_{1/\sqrt2}^1 (1-x^2)\,dx
\right).
```

Integral pertama $(1-(1/2)^{3/2})/3=1/3-1/(6\sqrt2)$. Kedua $[x-x^3/3]_{1/\sqrt2}^1=2/3-5/(6\sqrt2)$. Jumlah $1-1/\sqrt2$. Maka

```math
V=16-8\sqrt2=8(2-\sqrt2).
```

Region split penting; jika mengabaikan minimum kedua batas, volume berbeda.

## 9. Gerbang penguasaan dan sumber

Target 77/96 utama serta 17/24 pada tiap kelompok. Jika gagal region atau Jacobian, ulangi penentuan coordinate chart dan bentuk domain, kemudian lakukan pengecekan unit dan tanda. Gaussian integral di sini menutup pending $\Gamma(1/2)$ dari improper integral.

Kredit R6 Zegarelli Bab14 hlm.323–326, R5b Korman §7.2 hlm.263–268, R4 Spivak Ch19 hlm.388–408, dan R3 Gardner Appendix hlm.315–321 untuk crossed cylinders (extended case). Seluruh latihan dan solusi orisinal; proof Fubini continuum dan change of variables dilengkapi hipotesis reguler. Surface metric, curvature dan integral permukaan dibahas berikutnya.
