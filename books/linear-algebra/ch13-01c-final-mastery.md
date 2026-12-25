# Bab 13.1 C — Gerbang akhir Linear Algebra

Ini adalah ujian integratif terhadap tiga belas bab LA-v1. Tujuannya menguji kemampuan memilih teorema yang tepat, menghitung dengan verifikasi, dan menjelaskan mengapa suatu hipotesis diperlukan.

Evaluasi berisi 52 soal utama dan empat tantangan. Setiap kelompok berkaitan dengan satu bab. Jangan lompati seluruh kelompok yang sulit: beri tanda bagian yang memerlukan pengulangan.

## 1. Petunjuk dan penilaian

Setiap soal utama bernilai empat poin: satu poin untuk menyatakan objek dan hipotesis, satu untuk metode, satu untuk perhitungan/bukti, dan satu untuk verifikasi. Skor utama maksimum 208. Target minimal 167/208 dan minimal 11/16 pada setiap kelompok; bila gagal satu kelompok, ulangi materi yang sesuai meskipun total cukup.

Tantangan opsional bukan pengganti soal dasar. Coba setelah selesai soal utama. Gunakan notasi yang telah disepakati, dan jangan gunakan kalkulasi komputer sebagai pengganti argumentasi.

## 2. Soal utama

### Kelompok 1 — Sistem linear

**1.1.** Selesaikan $x+2y-z=3$, $2x+3y+z=7$, $3x+5y=10$. Tulis seluruh keluarga solusi.

**1.2.** Uji konsistensi $x+y+z=2$, $2x+2y+2z=5$. Gunakan operasi baris.

**1.3.** Tentukan kernel dari $A=\begin{pmatrix}1&0&2\\0&1&-1\end{pmatrix}$. Apakah $Ax=b$ selalu konsisten untuk $b\in\mathbb R^2$?

**1.4.** Mengapa menukar dua baris pada $A$ tetapi tidak menukar entri $b$ dapat mengubah solusi? Buat counterexample.

### Kelompok 2 — Aljabar matriks

**2.1.** Untuk $A=\begin{pmatrix}2&1\\1&1\end{pmatrix}$, hitung invers dan periksa kedua produk.

**2.2.** Ambil $B=\begin{pmatrix}1&2&0\\0&1&1\end{pmatrix}$, $C=\begin{pmatrix}1&0\\2&1\\0&3\end{pmatrix}$. Hitung $BC$ dan $CB$; apakah dapat disamakan?

**2.3.** Jika $N^3=0$, buktikan $(I-N)^{-1}=I+N+N^2$.

**2.4.** Untuk $A,B$ invertibel berukuran sama, buktikan formula invers $AB$ dan berikan contoh mengapa urutan penting.

### Kelompok 3 — Faktorisasi

**3.1.** Temukan LU tanpa pivot dari $A=\begin{pmatrix}2&1\\6&5\end{pmatrix}$ dengan $L$ diagonal satu.

**3.2.** Matriks $A=\begin{pmatrix}0&2\\3&4\end{pmatrix}$. Tentukan $P,L,U$ dengan $PA=LU$.

**3.3.** Hitung $LDL^T$ dari $A=\begin{pmatrix}9&3\\3&2\end{pmatrix}$.

**3.4.** Mengapa faktorisasi berulang tidak diperlukan untuk banyak ruas kanan dengan matriks koefisien sama? Tulis urutan penyelesaian dengan $PA=LU$.

### Kelompok 4 — Subruang, basis dan rank

**4.1.** Periksa apakah $W=\{(x,y,z):x+2y-z=0\}$ subruang. Berikan basis dan dimensi.

**4.2.** Dalam $\mathbb R^3$, tentukan rank dari keluarga $(1,1,0),(2,2,0),(0,1,1)$ dan basis span.

**4.3.** Untuk $A=\begin{pmatrix}1&2&3\\2&4&6\\0&1&1\end{pmatrix}$, tentukan rank, basis kernel dan basis ruang kolom dari kolom asli.

**4.4.** Buktikan $\dim(U+W)=\dim U+\dim W-\dim(U\cap W)$ untuk dua subruang berdimensi berhingga dengan memilih basis.

### Kelompok 5 — Determinan dan orientasi

**5.1.** Hitung determinan $A=\begin{pmatrix}2&1&0\\1&2&1\\0&1&2\end{pmatrix}$.

**5.2.** Tentukan orientasi dan luas paralelogram dari $u=(2,1)^T$, $v=(-1,3)^T$.

**5.3.** Hitung $u\times v$ untuk $u=(1,2,0)^T$, $v=(0,1,3)^T$. Verifikasi ortogonal terhadap keduanya.

**5.4.** Bentuk blok $\begin{pmatrix}A&B\\C&D\end{pmatrix}$ dengan $A=\operatorname{diag}(2,1)$, $B=C=I_2$, $D=3I_2$. Gunakan Schur complement untuk determinan.

### Kelompok 6 — Transformasi dan basis

**6.1.** Pemetaan $T(x,y)=(x+2y,3x-y)$; tentukan matriks standar, kernel, dan apakah bijective.

**6.2.** Untuk $A=\operatorname{diag}(2,5)$, basis $B=((1,1)^T,(1,-1)^T)$. Temukan representasi $A$ dalam basis $B$.

**6.3.** Tentukan matriks proyeksi miring $P$ ke sumbu $x$ sepanjang garis $\operatorname{span}\{(1,1)^T\}$. Periksa idempotent dan apakah ortogonal.

**6.4.** Tulis matriks homogen untuk transformasi bidang $x\mapsto Rx+t$, dengan $R$ rotasi $90^\circ$ positif dan $t=(2,-1)^T$. Bedakan transformasi titik $(1,0)$ dan arah $(1,0)$.

### Kelompok 7 — Eigen dan diagonalization

**7.1.** Tentukan polinomial karakteristik dan basis eigenspace $A=\begin{pmatrix}4&2\\1&3\end{pmatrix}$.

**7.2.** Untuk $A=\begin{pmatrix}2&0&0\\0&2&1\\0&0&2\end{pmatrix}$, tentukan multiplicity aljabar/geometris dan apakah diagonalizable.

**7.3.** Hitung $A^5$ untuk $A=\begin{pmatrix}1&2\\0&3\end{pmatrix}$ melalui diagonalization atau rekonstruksi polinomial.

**7.4.** Buktikan similarity mempertahankan polinomial karakteristik, trace dan determinan.

### Kelompok 8 — Produk dalam dan proyeksi

**8.1.** Hitung sudut antara $u=(1,1,0)^T$, $v=(1,0,1)^T$.

**8.2.** Proyeksikan $b=(2,0,3)^T$ pada $u=(1,2,1)^T$ dan periksa residual.

**8.3.** Tentukan komplemen ortogonal dari $W=\operatorname{span}\{(1,1,0),(0,1,1)\}$.

**8.4.** Gunakan Fredholm untuk menentukan apakah $Ax=(1,1,0)^T$ konsisten bagi $A=\begin{pmatrix}1&0\\1&0\\0&1\end{pmatrix}$. Berikan solusi.

### Kelompok 9 — QR dan least squares

**9.1.** Ortonormalisasi $(1,0,1)^T,(1,2,1)^T$ dengan Gram–Schmidt.

**9.2.** Hitung QR tereduksi dari $A$ dengan kolom pada 9.1, pilih diagonal $R$ positif.

**9.3.** Cari least squares untuk $A=\begin{pmatrix}1&0\\1&1\\1&2\end{pmatrix}$, $b=(1,3,4)^T$. Hitung residual.

**9.4.** Buktikan ketaksamaan Hadamard bagi matriks persegi dengan kolom bebas linear dari QR, dan jelaskan kasus equality serta kolom dependent.

### Kelompok 10 — Spektral, SVD dan bentuk kuadratik

**10.1.** Diagonalisasikan secara ortogonal $A=\begin{pmatrix}2&1\\1&2\end{pmatrix}$.

**10.2.** Hitung nilai singular dari $C=\begin{pmatrix}2&1\\0&0\\0&0\end{pmatrix}$ dan berikan rank-satu SVD.

**10.3.** Klasifikasikan $q(x,y)=3x^2+4xy+2y^2$ dengan Sylvester, lalu tentukan inersia.

**10.4.** Tentukan nilai eigen tergeneralisasi dan basis $B$-ortonormal bagi $A=\operatorname{diag}(9,4)$ dan $B=\operatorname{diag}(3,2)$.

### Kelompok 11 — Ruang abstrak dan Legendre

**11.1.** Tuliskan basis ruang matriks anti-simetris $3\times3$ real dan dimensinya.

**11.2.** Untuk $D:\mathcal P_2\to\mathcal P_1$, $D(p)=p'$, tulis matriks terhadap basis domain $(1,1+x,1+x+x^2)$ dan codomain $(1,x)$.

**11.3.** Proyeksikan $f=x^3$ pada $\mathcal P_1$ menggunakan produk dalam integral di $[-1,1]$.

**11.4.** Derivasikan $P_2$ dengan Rodrigues dan hitung normanya pada $[-1,1]$.

### Kelompok 12 — Jordan dan dinamika

**12.1.** Untuk $A=J_3(2)$, hitung nullity $(A-2I)^k$ untuk $k=1,2,3$ serta $A^3$.

**12.2.** Matriks $A$ diagonalizable dengan eigenvalue $-1$, $1/2$, $1$. Apakah semua orbit $x_{k+1}=Ax_k$ bounded? Apakah semuanya converge?

**12.3.** Matriks Markov $P=\begin{pmatrix}2/3&1/3\\1/3&2/3\end{pmatrix}$. Tentukan distribusi stasioner dan limit dari $p_0=(1,0)^T$.

**12.4.** Untuk $J=\begin{pmatrix}-2&1\\0&-2\end{pmatrix}$, tulis fundamental matrix hingga $E(t)$ dengan $E(0)=I$, dan limit $t\to+\infty$.

### Kelompok 13 — Sintesis geometris dan audit

**13.1.** Dalam $\mathbb R^3$, koordinat sebuah vektor terhadap frame ortonormal $(e_2,-e_1,e_3)$ ialah $(2,3,1)^T$. Tentukan koordinat standar dan orientasi frame.

**13.2.** Elips $x^TAx=1$ dengan $A=\begin{pmatrix}5&3\\3&5\end{pmatrix}$. Tentukan arah sumbu utama dan panjang semisumbu.

**13.3.** Pilih mana yang benar, lalu koreksi lainnya: (a) similarity menjaga inersia matriks simetris lewat eigenvalue; (b) kongruensi invertibel menjaga seluruh eigenvalue tiap matriks; (c) $B^{-1}A$ harus simetris bila $A,B$ simetris dan $B$ SPD.

**13.4.** Jelaskan, dengan hipotesis yang tepat, perbedaan antara proyeksi ortogonal, least squares, dan generalized Rayleigh. Apa informasi yang mereka optimalkan?

## 3. Tantangan opsional

**T1.** Buktikan teorema empat subruang fundamental: $C(A)^\perp=N(A^T)$, $C(A^T)^\perp=N(A)$, dan kedua dekomposisi ortogonal pada domain dan codomain. Tunjukkan bagaimana keduanya menjelaskan rank baris sama dengan rank kolom.

**T2.** Buktikan bahwa untuk matriks real simetris SPD, teorema spektral memberikan akar definit positif unik, lalu turunkan whitening untuk generalized eigenproblem. Bedakan similarity dari congruence.

**T3.** Buktikan klasifikasi boundedness semua orbit diskret memakai Jordan: $\rho(A)\le1$ dan semua blok pada unit modulus berukuran satu.

**T4.** Misalkan $u,v$ dua vektor real bebas linear. Buktikan kuadrat luas paralelogram $\det G$, dengan $G$ matriks Gram. Kemudian jelaskan hubungan antara Gram dan metric dalam koordinat basis, serta syarat yang membuat arah utama generalized eigen real.

## 4. Pembahasan kelompok 1–3

**1.1.** Persamaan ketiga adalah jumlah dua pertama, sehingga redundant. Kurangkan dua kali pertama dari kedua: $-y+3z=1$, atau $y=3z-1$. Substitusi memberi $x=5-5z$. Seluruh solusi $(x,y,z)=(5-5t,3t-1,t)$ untuk $t$ real. Ketiga persamaan dapat diperiksa melalui substitusi.

**1.2.** Kurangkan dua kali baris pertama dari baris kedua pada augmented matrix: $0=1$. Tidak konsisten.

**1.3.** Persamaan homogen memberi $x_1=-2x_3,x_2=x_3$. Kernel $\operatorname{span}\{(-2,1,1)^T\}$. Karena dua kolom pertama identitas ukuran dua, untuk setiap $(b_1,b_2)^T$ ambil $x=(b_1,b_2,0)^T$; selalu konsisten.

**1.4.** Ambil $A=I_2$, $b=(1,0)^T$. Solusi awal $(1,0)^T$. Jika hanya tukar baris $A$, persamaan baru memberi $(0,1)^T$. Operasi ekuivalen harus mengubah kedua sisi bersama.

**2.1.** Determinan $2-1=1$, maka

```math
A^{-1}=\begin{pmatrix}1&-1\\-1&2\end{pmatrix}.
```

Kedua produk menghasilkan identitas, melalui perkalian langsung.

**2.2.** Hasil kali dalam urutan berbeda:

```math
BC=\begin{pmatrix}5&2\\2&4\end{pmatrix},
\qquad
CB=\begin{pmatrix}1&2&0\\2&5&1\\0&3&3\end{pmatrix}.
```

Ukuran berbeda, jadi tidak bisa disamakan.

**2.3.** $(I-N)(I+N+N^2)=I-N^3=I$. Karena semua suku polinomial dalam satu matriks, urutan dapat dibalik dan hasil sama. Jadi invers dua sisi.

**2.4.** $(AB)(B^{-1}A^{-1})=I$ dan $(B^{-1}A^{-1})(AB)=I$. Sebagai contoh, ambil $A=\begin{pmatrix}1&1\\0&1\end{pmatrix}$, $B=\operatorname{diag}(2,1)$. Keduanya tidak commute; $A^{-1}B^{-1}$ dan $B^{-1}A^{-1}$ berbeda entri kanan atas. Invers benar membalik urutan.

**3.1.** Multiplier $6/2=3$.

```math
L=\begin{pmatrix}1&0\\3&1\end{pmatrix},\qquad
U=\begin{pmatrix}2&1\\0&2\end{pmatrix}.
```

Perkalian memberi matriks asli.

**3.2.** Tukar kedua baris memakai $P=\begin{pmatrix}0&1\\1&0\end{pmatrix}$. Kemudian $PA=\begin{pmatrix}3&4\\0&2\end{pmatrix}$ sudah segitiga atas. Pilih $L=I_2$, $U=PA$.

**3.3.** Pivot pertama sembilan, multiplier $1/3$, pivot kedua $2-3(1/3)=1$. Maka

```math
L=\begin{pmatrix}1&0\\1/3&1\end{pmatrix},\qquad
D=\operatorname{diag}(9,1).
```

Perkalian $LDL^T=A$.

**3.4.** Faktorisasi tergantung $A$, bukan $b$. Dari $PA=LU$ dan $Ax=b$, diperoleh $LUx=Pb$. Pertama selesaikan $Ly=Pb$ dengan substitusi maju, kemudian $Ux=y$ dengan substitusi mundur. Untuk $b$ lain, gunakan $P,L,U$ yang sama. Jika pivot taknol, kedua substitusi unik.

## 5. Pembahasan kelompok 4–6

**4.1.** Persamaan homogen linear, sehingga kernel suatu pemetaan; subruang. Tulis $z=x+2y$. Basis $(1,0,1),(0,1,2)$, dimensi dua.

**4.2.** Vektor kedua dua kali pertama. Vektor pertama dan ketiga independen karena komponen pertama berbeda pola dan ketiga tidak kelipatan pertama. Rank dua, basis dari dua vektor tersebut.

**4.3.** Baris kedua dua kali pertama; baris ketiga independen dari pertama. Rank dua. Kolom asli pertama $(1,2,0)$ dan kedua $(2,4,1)$ independen. Ketiga adalah jumlah pertama dan kedua. Dari $x_2+x_3=0$ dan $x_1+2x_2+3x_3=0$, diperoleh $x_1=-x_3$. Kernel $\operatorname{span}\{(-1,-1,1)^T\}$.

**4.4.** Ambil basis $(a_1,\ldots,a_r)$ untuk $U\cap W$. Lengkapi menjadi basis $U$ dengan tambahan $u_1,\ldots,u_p$ dan basis $W$ dengan tambahan $w_1,\ldots,w_q$. Daftar gabungan membentang jumlah. Jika ada kombinasi nol, kombinasi $u$ dapat dipindah sebagai unsur di $U\cap W$ (bersama suku $a$, $w$), sehingga independensi basis $U$ memaksa koefisien tambahan $u$ nol. Hal sama untuk $w$, lalu $a$. Maka daftar gabungan basis, dengan dimensi $r+p+q=(r+p)+(r+q)-r$.

**5.1.** Ekspansi baris pertama memberi $2(4-1)-1(2)=4$.

**5.2.** Determinan kolom $[u\ v]$ adalah $2\cdot3-1(-1)=7$. Orientasi positif dan luas tujuh.

**5.3.** Cross product

```math
u\times v=(6,-3,1)^T.
```

Produk titik dengan $u$: $6-6=0$. Dengan $v$: $-3+3=0$.

**5.4.** $A$ invertibel dan $\det A=2$. Komplemen Schur $D-CA^{-1}B=\operatorname{diag}(5/2,2)$. Determinannya lima, sehingga determinan matriks blok sepuluh.

**6.1.** Matriks $A=\begin{pmatrix}1&2\\3&-1\end{pmatrix}$, determinan $-7\ne0$. Kernel nol dan karena persegi, bijective.

**6.2.** $P=[(1,1)^T\ (1,-1)^T]$, $P^{-1}=P/2$. Maka

```math
P^{-1}AP=\frac12\begin{pmatrix}7&-3\\-3&7\end{pmatrix}.
```

Periksa melalui $A P=P(P^{-1}AP)$.

**6.3.** Pecah $(a,b)=(a-b,0)+(b,b)$. Jadi $P(a,b)=(a-b,0)$ dan

```math
P=\begin{pmatrix}1&-1\\0&0\end{pmatrix}.
```

Perkalian memberi $P^2=P$. Namun $P^T\ne P$, sehingga bukan proyeksi ortogonal pada produk titik standar.

**6.4.** Rotasi $R=\begin{pmatrix}0&-1\\1&0\end{pmatrix}$. Matriks homogen

```math
H=\begin{pmatrix}0&-1&2\\1&0&-1\\0&0&1\end{pmatrix}.
```

Titik $(1,0,1)^T$ dipetakan ke $(2,0,1)^T$. Arah $(1,0,0)^T$ dipetakan ke $(0,1,0)^T$. Translasi hanya memengaruhi titik dengan koordinat homogen satu.

## 6. Pembahasan kelompok 7–9

**7.1.** Polinomial $(4-\lambda)(3-\lambda)-2=\lambda^2-7\lambda+10=(\lambda-5)(\lambda-2)$. Untuk $\lambda=5$, $-x+2y=0$, basis $(2,1)^T$. Untuk $\lambda=2$, $2x+2y=0$, basis $(-1,1)^T$. Verifikasi dengan perkalian.

**7.2.** Polinomial karakteristik sampai tanda konvensi adalah $(\lambda-2)^3$. Kernel $A-2I$ berisi $x_3=0$, berdimensi dua. Multiplicity aljabar tiga, geometris dua; tidak diagonalizable.

**7.3.** Vektor eigen $(1,0)^T$ untuk satu, dan $(1,1)^T$ untuk tiga. Dengan $P=\begin{pmatrix}1&1\\0&1\end{pmatrix}$,

```math
A^5=P\operatorname{diag}(1,243)P^{-1}
=\begin{pmatrix}1&242\\0&243\end{pmatrix}.
```

**7.4.** Jika $B=P^{-1}AP$, maka $B-\lambda I=P^{-1}(A-\lambda I)P$. Determinan produk membatalkan $\det P$ dan inversnya, sehingga polinomial karakteristik sama. Trace siklik memberi $\operatorname{tr}(P^{-1}AP)=\operatorname{tr}(A)$. Determinan juga sama dengan memilih $\lambda=0$.

**8.1.** Produk titik satu dan masing-masing norma $\sqrt2$, sehingga $\cos\theta=1/2$. Sudut $\pi/3$.

**8.2.** $b^Tu=5$, $u^Tu=6$. Proyeksi $(5/6)u=(5/6,10/6,5/6)^T$. Residual $(7/6,-10/6,13/6)^T$; produk titik dengan $u$ adalah $(7-20+13)/6=0$.

**8.3.** Persamaan $x+y=0$, $y+z=0$. Maka $W^\perp=\operatorname{span}\{(1,-1,1)\}$.

**8.4.** $N(A^T)=\operatorname{span}\{(1,-1,0)^T\}$. Vektor ruas kanan ortogonal terhadap kernel transpose, jadi konsisten menurut Fredholm. Dari baris, $x_1=1,x_2=0$; unik karena kolom bebas.

**9.1.** $q_1=(1,0,1)^T/\sqrt2$. Proyeksi kolom kedua pada $q_1$ menghasilkan $(1,0,1)^T$. Residu $(0,2,0)^T$ sehingga $q_2=e_2$. Kedua vektor ortonormal.

**9.2.** Kolom $Q$ adalah $q_1,q_2$ di atas. Koefisien

```math
R=\begin{pmatrix}\sqrt2&\sqrt2\\0&2\end{pmatrix}.
```

Diagonal positif dan perkalian $QR$ merekonstruksi kedua kolom.

**9.3.** Persamaan normal:

```math
\begin{pmatrix}3&3\\3&5\end{pmatrix}
\begin{pmatrix}a\\b_1\end{pmatrix}
=\begin{pmatrix}8\\11\end{pmatrix}.
```

Selisih dua persamaan memberi $2b_1=3$, sehingga $b_1=3/2$, $a=8/3-3/2=7/6$. Prediksi $(7/6,8/3,25/6)^T$; residual asli dikurangi prediksi adalah $(-1/6,1/3,-1/6)^T$. Kedua produk titik dengan kolom nol.

**9.4.** QR penuh pada kolom bebas memberi $|\det A|=|\det Q|\prod_i |r_{ii}|=\prod_i\|w_i\|$, dengan $w_i$ residu Gram–Schmidt. Pythagoras memberi $\|w_i\|\le\|a_i\|$, sehingga $|\det A|\le\prod_i\|a_i\|$. Equality untuk kolom bebas berarti setiap proyeksi sebelumnya nol, yakni kolom pairwise orthogonal. Jika dependent, determinan nol; inequality tetap. Equality pada kasus dependent terjadi jika setidaknya satu kolom nol (sehingga produk norma nol), walaupun kolom lain tidak saling ortogonal.

## 7. Pembahasan kelompok 10–13

**10.1.** Eigenvalue tiga pada $(1,1)^T$, satu pada $(1,-1)^T$. Dengan $Q=\frac1{\sqrt2}\begin{pmatrix}1&1\\1&-1\end{pmatrix}$, $Q^TAQ=\operatorname{diag}(3,1)$.

**10.2.** $C=e_1(2,1)$, sehingga $u=e_1$, $v=(2,1)^T/\sqrt5$, nilai singular positif $\sqrt5$, dan satu nilai singular lain nol. Rekonstruksi $C=\sqrt5uv^T$.

**10.3.** Matriks bentuk $A=\begin{pmatrix}3&2\\2&2\end{pmatrix}$. Leading minors $3,2$ positif, sehingga SPD. Inersia $(2,0,0)$.

**10.4.** Nilai eigen $9/3=3$ dan $4/2=2$. Basis $B$-ortonormal $(1/\sqrt3,0)^T$ dan $(0,1/\sqrt2)^T$. Syarat $Ap_i=\lambda_iBp_i$ serta $p_i^TBp_j=\delta_{ij}$ terpenuhi.

**11.1.** Matriks anti-simetris $A^T=-A$ memiliki diagonal nol dan tiga entri bebas di atas diagonal. Basis $E_{12}-E_{21}$, $E_{13}-E_{31}$, $E_{23}-E_{32}$. Dimensi tiga.

**11.2.** Turunan basis: nol, satu, $1+2x$. Kolom koordinat dalam basis $(1,x)$ memberi

```math
[D]=\begin{pmatrix}0&1&1\\0&0&2\end{pmatrix}.
```

**11.3.** Karena $x^3$ ganjil, komponen pada $1$ nol. Koefisien pada $x$ ialah $(2/5)/(2/3)=3/5$. Proyeksi $(3/5)x$.

**11.4.** Rodrigues $\frac18\frac{d^2}{dx^2}(x^2-1)^2=(3x^2-1)/2$. Norma kuadrat $\int_{-1}^1(9x^4-6x^2+1)/4\,dx=2/5$. Norma $\sqrt{2/5}$.

**12.1.** $N=A-2I=J_3(0)$, nullity $1,2,3$. Binomial hingga memberi

```math
A^3=8I+12N+6N^2
=\begin{pmatrix}8&12&6\\0&8&12\\0&0&8\end{pmatrix}.
```

**12.2.** Semua orbit bounded karena eigenvalue bermodulus tidak lebih dari satu dan basis eigen penuh. Namun tidak semua converge: orbit dari eigenvector $\lambda=-1$ bergantian tanda tanpa limit. Komponen $\lambda=1$ tetap, komponen $1/2$ lenyap.

**12.3.** $p_*=(1/2,1/2)^T$. Eigenvector $(1,-1)^T$ memiliki eigenvalue $1/3$. Dari $(1,0)^T=p_*+\frac12(1,-1)^T$, maka $p_k=p_*+\frac12(1/3)^k(1,-1)^T$. Limit $p_*$.

**12.4.** $J=-2I+N$, $N^2=0$. Jadi

```math
E(t)=e^{-2t}\begin{pmatrix}1&t\\0&1\end{pmatrix}.
```

$E(0)=I$ dan $E'=JE$ dengan aturan produk. Saat $t\to+\infty$, $e^{-2t}$ dan $te^{-2t}$ menuju nol.

**13.1.** Vektor standar $2e_2+3(-e_1)+e_3=(-3,2,1)^T$. Matriks frame

```math
P=\begin{pmatrix}0&-1&0\\1&0&0\\0&0&1\end{pmatrix}
```

memiliki determinan positif satu, sehingga orientasi frame sama dengan standar.

**13.2.** Eigenvalue $8$ pada arah $(1,1)^T/\sqrt2$ dan $2$ pada arah $(1,-1)^T/\sqrt2$. Dalam basis ortonormal tersebut, $8s^2+2t^2=1$. Semisumbu masing-masing $1/\sqrt8$ dan $1/\sqrt2$. Arah dengan eigenvalue lebih besar mempunyai semisumbu lebih pendek.

**13.3.** (a) benar untuk kedua matriks yang simetris: keserupaan mempertahankan eigenvalue beserta multiplicity, sehingga jumlah masing-masing tanda tetap. (b) salah: $A=I_2$, $P=2I_2$ menghasilkan $P^TAP=4I_2$, nilai eigen berubah. (c) salah: ambil $B=\operatorname{diag}(1,2)$, $A=\begin{pmatrix}1&1\\1&1\end{pmatrix}$. $B^{-1}A=\begin{pmatrix}1&1\\1/2&1/2\end{pmatrix}$ tidak simetris. Koreksi: ia serupa dengan matriks simetris $B^{-1/2}AB^{-1/2}$.

**13.4.** Proyeksi ortogonal pada subruang berhingga memilih vektor dalam subruang yang meminimumkan jarak norma terhadap target. Least squares memilih parameter $x$ yang meminimumkan $\|Ax-b\|^2$; prediksi $Ax$ adalah proyeksi $b$ ke ruang kolom. Parameter unik jika rank kolom penuh, tetapi prediksi selalu unik. Generalized Rayleigh untuk $A$ simetris dan $B$ SPD mencari ekstremum $x^TAx/(x^TBx)$ pada arah nonnol, setara dengan bentuk $A$ pada $B$-unit sphere. Ini bukan masalah mencari titik terdekat pada suatu target.

## 8. Pembahasan tantangan

**T1.** Jika $y\in C(A)^\perp$, ia ortogonal terhadap setiap kolom $A$, ekuivalen dengan $A^Ty=0$. Sebaliknya, $A^Ty=0$ berarti $y^TAx=0$ untuk setiap $x$, jadi ortogonal pada seluruh citra. Maka $C(A)^\perp=N(A^T)$. Terapkan argumen yang sama terhadap $A^T$ untuk $C(A^T)^\perp=N(A)$. Pada ruang Euclidean berdimensi berhingga, komplemen ortogonal memberi

```math
\mathbb R^m=C(A)\oplus N(A^T),\qquad
\mathbb R^n=C(A^T)\oplus N(A).
```

Dari kedua dekomposisi, $\dim C(A^T)=n-\dim N(A)$. Rank-nullity untuk $A$ memberi $\dim C(A)=n-\dim N(A)$. Jadi rank baris dan kolom sama.

**T2.** Jika $B$ SPD, teorema spektral memberi $B=QDQ^T$ dengan $D$ diagonal positif. $S=QD^{1/2}Q^T$ SPD dan $S^2=B$. Jika $T$ akar SPD lain, ia commute dengan $B=T^2$. Pada setiap eigenspace $E_\mu(B)$, restriksi $T$ simetris SPD dan $T^2=\mu I$, sehingga seluruh eigenvalue restriksi harus $\sqrt\mu$. Teorema spektral pada restriksi memaksa $T|_{E_\mu}=\sqrt\mu I$. Maka $T=S$.

Sekarang $C=S^{-1}AS^{-1}$ simetris; pilih $U$ ortogonal dengan $U^TCU=\Lambda$. Dengan $P=S^{-1}U$,

```math
P^TBP=I,\qquad P^TAP=\Lambda.
```

Ini kongruensi untuk bentuk kuadratik, sedangkan $B^{-1}A$ serupa dengan $C$ melalui $S(B^{-1}A)S^{-1}=C$. Keduanya berperan; tidak dapat dipertukarkan sepintas.

**T3.** Pada setiap Jordan block $J=\lambda I+N$ dengan $N^m=0$, pangkat $J^k$ untuk $\lambda\ne0$ mengandung koefisien $\binom{k}{j}\lambda^{k-j}$. Jika $|\lambda|\lt 1$, semua suku menuju nol. Jika $|\lambda|=1$ dan $m=1$, pangkat bounded. Jika $|\lambda|\gt 1$, eigenvector menghasilkan orbit takbounded. Jika $|\lambda|=1$ dan $m\gt 1$, ambil vektor kedua dari rantai, sehingga

```math
J^kv_2=\lambda^kv_2+k\lambda^{k-1}v_1.
```

Norma menuju takhingga melalui reverse triangle inequality. Untuk pasangan kompleks pada matriks real, boundedness semua orbit real ekuivalen boundedness orbit kompleks, karena setiap vektor kompleks merupakan jumlah bagian real dan $i$ kali bagian imajiner; jadi counterexample kompleks juga menolak klaim seluruh orbit real bounded. Dengan keserupaan tetap, klasifikasi blok berpindah ke matriks asli.

**T4.** Gram

```math
G=\begin{pmatrix}u^Tu&u^Tv\\v^Tu&v^Tv\end{pmatrix}.
```

Tuliskan tinggi ortogonal $v_\perp=v-\frac{u^Tv}{u^Tu}u$. Kuadrat luas adalah alas kuadrat kali tinggi kuadrat:

```math
\|u\|^2\|v_\perp\|^2
=\|u\|^2\|v\|^2-(u^Tv)^2=\det G.
```

Dalam koordinat relatif basis $(u,v)$, produk dalam dua vektor koefisien $a,b$ adalah $a^TGb$. Karena basis independen, $G$ SPD dan memberi metric valid. Bentuk kuadratik simetris $A$ pada ruang koordinat itu dapat dibandingkan dengan norma $G$ melalui quotient $a^TAa/(a^TGa)$. Whitening dengan $G^{1/2}$ menjamin arah eigen tergeneralisasi real dan basis $G$-ortonormal. Ini aljabar dari arah utama, tidak menggunakan teori turunan multivariabel atau kurvatur.

## 9. Gerbang penguasaan dan sumber

Jika gagal pada kelompok tertentu, kembali ke bab yang namanya sama. Setelah ulang, buat satu contoh baru yang berbeda angka dan satu counterexample yang menolak penggunaan teorema tanpa hipotesis. Jawaban yang sudah pernah dibaca tidak membuktikan bahwa Anda mampu menghasilkan metode secara mandiri.

Cakupan LA-v1 memiliki 147 unit berdasarkan peta yang ditetapkan. Evaluasi ini menilai pengetahuan melalui rentang masalah; hasil evaluasi pribadi baru diketahui setelah Anda mengerjakannya. Naskah terbit dan ledger lengkap bukan klaim bahwa pembaca sudah lulus.

Kredit: R5a Korman, *Lectures on Linear Algebra and its Applications*, versi pengguna 15 Agustus 2023 Ch1–5 hlm.1–191; R5b manuskrip lengkap resmi 20 Agustus 2023 Ch6 §§6.4,6.6 hlm.214–228,244–253, Ch7 §§7.1,7.5 hlm.254–263,288–291; R8 Lang–Murrow geometri sebagai prasyarat dan R5c koreksi sumber. Semua soal, angka dan pembahasan adalah orisinal. Bab pertama Calculus II akan memulai tahap berikutnya dari sumber pengguna dan jembatan yang telah dipetakan; tidak ada materi komputasi yang ditambahkan di domain ini.
