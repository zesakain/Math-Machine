# Bab 10.1 D — Evaluasi spektral, SVD dan bentuk kuadratik

Cobalah dahulu tanpa melihat pembahasan. Tuliskan ruang vektor yang digunakan dan hipotesis dari setiap teorema. Di sini, sebuah jawaban yang benar secara numerik tetapi memakai teorema yang tidak berlaku belum dianggap benar.

## 1. Petunjuk

Empat kelompok utama masing-masing memuat enam soal. Kelompok A menguji simetri dan dekomposisi spektral; B menguji SVD dan makna solusi minimum; C menguji bentuk kuadratik dan definiteness; D menguji hasil bagi Rayleigh dan pasangan simetris. Beri empat poin per soal utama: hipotesis, metode, perhitungan/bukti dan pemeriksaan hasil. Tantangan opsional memperdalam alasan di balik teorema.

## 2. Soal utama

### Kelompok A — Simetri dan spektrum

**A1.** Tentukan apakah matriks $A=\begin{pmatrix}2&3\\3&2\end{pmatrix}$ self-adjoint pada produk dalam standar. Temukan dua nilai eigen beserta basis ortonormal dan rumus $A^n$ untuk $n\ge 0$.

**A2.** Pada basis tidak ortonormal dengan matriks Gram $G=\operatorname{diag}(1,4)$, periksa apakah $M=\begin{pmatrix}2&4\\1&2\end{pmatrix}$ mewakili pemetaan self-adjoint. Apakah $M$ simetris biasa?

**A3.** Buktikan bahwa nilai eigen sebuah matriks simetris real selalu real, termasuk jika mula-mula nilai eigen dan vektor eigen dianggap kompleks.

**A4.** Jika $A$ simetris real dan $Au=\lambda u$, $Av=\mu v$ dengan $\lambda\ne\mu$, buktikan $u^Tv=0$. Mengapa hal ini belum cukup untuk membuktikan semua matriks simetris memiliki basis eigen?

**A5.** Untuk $A=\begin{pmatrix}4&0&0\\0&1&3\\0&3&1\end{pmatrix}$, tentukan basis ortonormal eigen, dimensi tiap eigenspace, dan proyektor spektral untuk nilai eigen negatif.

**A6.** Jika subruang $E$ dihasilkan oleh satu vektor eigen satuan matriks simetris $A$, buktikan $E^\perp$ invariant di bawah $A$. Berikan langkah induksi menuju teorema spektral.

### Kelompok B — Singular value decomposition

**B1.** Tentukan nilai singular dari matriks $C=\begin{pmatrix}3&0\\0&4\\0&0\end{pmatrix}$. Tulis SVD ukuran penuh dengan nilai singular menurun.

**B2.** Hitung SVD tereduksi rank-satu dari $C=\begin{pmatrix}1&2\\2&4\\0&0\end{pmatrix}$. Periksa rekonstruksi.

**B3.** Buktikan bahwa jika $C^TCv=\sigma^2v$ dengan $\sigma\gt 0$, $\|v\|=1$, maka $u=Cv/\sigma$ satuan dan $CC^Tu=\sigma^2u$. Apa yang salah apabila $\sigma=0$?

**B4.** Cari seluruh peminimum $\|Cx-b\|$ untuk $C=\begin{pmatrix}1&1\\2&2\\0&0\end{pmatrix}$ dan $b=(2,2,1)^T$. Pilih solusi dengan norma terkecil.

**B5.** Untuk $D=\begin{pmatrix}2&0\\0&0\end{pmatrix}$, gambar secara konseptual citra lingkaran satuan dan bola satuan. Hitung norma operator Euclidean dengan supremum pada vektor satuan. Apakah nilai singular nol selalu berarti vektor input nol?

**B6.** Jelaskan mengapa nilai singular bukan selalu nilai eigen. Gunakan matriks $\begin{pmatrix}0&-2\\2&0\end{pmatrix}$ sebagai contoh dan hitung keduanya.

### Kelompok C — Bentuk kuadratik

**C1.** Bentuk matriks simetris dari $q(x,y,z)=4x^2+6xy+5y^2-2yz+z^2$. Apakah bentuk ini definit positif? Gunakan minor utama terdepan.

**C2.** Klasifikasikan $q(x,y)=2x^2+8xy+8y^2$. Temukan semua vektor yang memberi $q=0$.

**C3.** Berikan bentuk diagonal dari $q(x,y)=x^2+6xy+y^2$ dalam koordinat ortonormal. Tentukan inersia dan tunjukkan dengan dua vektor bahwa bentuknya indefinite.

**C4.** Hitung faktorisasi $LDL^T$ dari

```math
A=\begin{pmatrix}4&2\\2&3\end{pmatrix}.
```

Tunjukkan hubungan pivot $D$ dengan minor utama terdepan dan klasifikasi.

**C5.** Matriks $H\in\mathbb R^{n\times n}$ didefinisikan oleh $H_{ij}=1/(i+j-1)$ untuk $1\le i,j\le n$. Buktikan $H$ definit positif menggunakan integral, bukan hanya menguji $n$ kecil.

**C6.** Mengapa syarat semua minor utama terdepan taknegatif tidak cukup untuk menyimpulkan semidefinit positif? Berikan matriks $2\times2$ dan pemeriksaannya.

### Kelompok D — Hasil bagi dan pasangan simetris

**D1.** Tentukan nilai maksimum dan minimum hasil bagi Rayleigh $x^TAx/(x^Tx)$ jika $A=\operatorname{diag}(7,7,-2)$. Berikan semua vektor nonnol pencapai masing-masing.

**D2.** Hitung eigenpair tergeneralisasi dari $A=\begin{pmatrix}6&0\\0&8\end{pmatrix}$, $B=\begin{pmatrix}2&0\\0&4\end{pmatrix}$ dan pilih basis vektor eigen yang $B$-ortonormal.

**D3.** Untuk $A=\begin{pmatrix}2&3\\3&5\end{pmatrix}$, $B=\operatorname{diag}(1,4)$, tunjukkan $B^{-1}A$ tidak simetris tetapi serupa dengan matriks simetris. Tentukan nilai eigen tergeneralisasi.

**D4.** Buktikan bagi $B$ simetris definit positif dan $A$ simetris, terdapat matriks invertibel $P$ dengan $P^TBP=I$ dan $P^TAP$ diagonal. Sebutkan perbedaan keserupaan dan kongruensi.

**D5.** Apakah $B$ invertibel saja menjamin semua nilai eigen dari $Ax=\lambda Bx$ real? Gunakan $B=\operatorname{diag}(1,-1)$ dan $A=\begin{pmatrix}0&1\\1&0\end{pmatrix}$.

**D6.** Misalkan $\lambda_1\le\cdots\le\lambda_n$ nilai eigen tergeneralisasi dari pasangan simetris dengan $B$ definit positif. Buktikan batas $\lambda_1\le x^TAx/(x^TBx)\le\lambda_n$ untuk semua $x\ne0$. Jelaskan kapan kesamaan tercapai.

## 3. Tantangan opsional

**T1.** Buktikan hukum inersia Sylvester dengan karakterisasi jumlah koefisien positif sebagai dimensi subruang maksimum tempat bentuk kuadratik definit positif. Perlakukan ruang nol.

**T2.** Jika $C=U\Sigma V^T$ dan $C^+=V\Sigma^+U^T$, buktikan $CC^+$ serta $C^+C$ adalah proyektor ortogonal dan $C^+b$ merupakan peminimum least squares dengan norma terkecil.

**T3.** Misalkan $A$ simetris. Buktikan bahwa $A$ mempunyai akar kuadrat simetris real definit positif jika dan hanya jika $A$ definit positif, dan bahwa akar seperti itu unik.

**T4.** Sebuah matriks Gram $G$ berasal dari basis nonortonormal. Jika $M^TG=GM$, buktikan bahwa $M$ memiliki basis eigen $G$-ortonormal. Jelaskan perbedaannya dari vektor eigen ortonormal standar.

## 4. Pembahasan A

**A1.** Karena $A^T=A$, pemetaan self-adjoint pada produk dalam standar. Vektor $(1,1)^T$ dan $(1,-1)^T$ adalah eigenvector, dengan nilai eigen $5$ dan $-1$. Setelah normalisasi, definisikan

```math
Q=\frac1{\sqrt2}\begin{pmatrix}1&1\\1&-1\end{pmatrix},
\qquad D=\operatorname{diag}(5,-1).
```

Kita memperoleh $A=QDQ^T$ dan $A^n=QD^nQ^T$. Secara eksplisit,

```math
A^n=\frac12
\begin{pmatrix}
5^n+(-1)^n&5^n-(-1)^n\\
5^n-(-1)^n&5^n+(-1)^n
\end{pmatrix}.
```

Pada $n=0$ hasilnya identitas, sesuai definisi pangkat nol.

**A2.** Uji self-adjoint dalam koordinat menggunakan matriks Gram, bukan sekadar transpose.

```math
GM=\begin{pmatrix}2&4\\4&8\end{pmatrix}
=M^TG.
```

Jadi pemetaannya self-adjoint. Matriks $M$ sendiri tidak simetris standar karena $m_{12}=4\ne1=m_{21}$. Koordinat basis yang miring atau berbeda skala mengubah ekspresi produk dalam.

**A3.** Ambil $Av=\lambda v$, $v\in\mathbb C^n$ nonnol. Oleh karena $A$ real simetris, $A^*=A$, dengan bintang berarti transpose konjugat. Maka

```math
\lambda(v^*v)=v^*Av
=\overline{v^*Av}.
```

Besaran di kanan real, sedangkan $v^*v\gt 0$ real. Pembagian memberi $\lambda\in\mathbb R$. Karena koefisien $A-\lambda I$ real, bagian real dan imajiner dari $v$ masing-masing memenuhi sistem real, dan sedikitnya salah satunya nonnol.

**A4.** Gunakan sifat self-adjoint.

```math
\lambda u^Tv=(Au)^Tv=u^TAv=\mu u^Tv.
```

Karena $\lambda-\mu\ne0$, maka $u^Tv=0$. Ini membuktikan ortogonalitas ruang eigen yang berlainan, bukan keberadaan cukup banyak vektor eigen. Nilai eigen berulang memerlukan pembuktian ruang eigen yang cukup besar; langkah invariant orthogonal complement akan menangani hal itu.

**A5.** Vektor $e_1=(1,0,0)^T$ bernilai eigen $4$. Blok kanan bawah memberi eigenvector $e_+=(0,1,1)^T/\sqrt2$ dengan nilai $4$ dan $e_-=(0,1,-1)^T/\sqrt2$ dengan nilai $-2$. Ketiganya ortonormal. Dimensi ruang eigen $4$ adalah dua; ruang eigen $-2$ berdimensi satu. Proyektor pada ruang negatif:

```math
P_-=e_-e_-^T=
\frac12\begin{pmatrix}0&0&0\\0&1&-1\\0&-1&1\end{pmatrix}.
```

Periksa $P_-^2=P_-$ dan $AP_-=-2P_-$.

**A6.** Jika $E=\operatorname{span}\{u\}$, $Au=\lambda u$, ambil $v\in E^\perp$. Maka

```math
u^TAv=(Au)^Tv=\lambda u^Tv=0.
```

Jadi $Av$ tetap dalam $E^\perp$. Restriksi pemetaan ke $E^\perp$ masih self-adjoint, dalam produk dalam warisan. Eksistensi eigenvalue dari polinomial karakteristik kompleks dan hasil A3 memberi satu eigenvector real. Pada dimensi satu hasil langsung. Untuk dimensi lebih besar, normalisasi satu eigenvector, terapkan hipotesis induksi pada restriksi berdimensi satu lebih kecil, lalu gabungkan kedua keluarga ortonormal. Ini menghasilkan basis penuh tanpa asumsi semua eigenvalue berlainan.

## 5. Pembahasan B

**B1.** Matriks $C^TC=\operatorname{diag}(9,16)$. Nilai singular positif berurutan $4,3$. Pilih

```math
V=\begin{pmatrix}0&1\\1&0\end{pmatrix},\qquad
U=\begin{pmatrix}0&1&0\\1&0&0\\0&0&1\end{pmatrix},\qquad
\Sigma=\begin{pmatrix}4&0\\0&3\\0&0\end{pmatrix}.
```

Keduanya $U,V$ ortogonal dan $U\Sigma V^T=C$. Matriks persegi panjang $\Sigma$ memiliki ukuran yang sama dengan $C$.

**B2.** Tulis $C=ab^T$ dengan $a=(1,2,0)^T$, $b=(1,2)^T$. Norma masing-masing $\sqrt5$. Maka

```math
u=\frac1{\sqrt5}(1,2,0)^T,\quad
v=\frac1{\sqrt5}(1,2)^T,\quad \sigma=5.
```

Rekonstruksi $\sigma uv^T=ab^T=C$, jadi ini SVD rank-satu. Pada dekomposisi penuh, tambahkan basis ortonormal komplemen; arah tambahan memiliki nilai singular nol.

**B3.** Hitung

```math
\|u\|^2
=\frac{v^TC^TCv}{\sigma^2}
=v^Tv=1.
```

Selanjutnya $CC^Tu=C(C^TCv)/\sigma=\sigma^2u$. Untuk $\sigma=0$, normanya menunjukkan $Cv=0$. Pembagian dengan nol tidak sah; vektor singular kiri nol tidak berarti sebuah vektor satuan. Lengkapi basis ortonormal kiri secara terpisah.

**B4.** Tulis $t=x_1+x_2$. Maka

```math
\|Cx-b\|^2=(t-2)^2+(2t-2)^2+1.
```

Lengkapkan kuadrat atau gunakan proyeksi kolom $(1,2,0)^T$.

```math
t=\frac{(1,2,0)\cdot(2,2,1)}{5}=\frac65.
```

Semua peminimum memenuhi $x_1+x_2=6/5$. Normanya minimum ketika $x_1=x_2=3/5$, sebab perubahan dari vektor $(3/5,3/5)^T$ berada pada kernel $\operatorname{span}\{(1,-1)^T\}$ yang tegak lurus padanya. Residual $b-Cx=(4/5,-2/5,1)^T$ ortogonal terhadap kedua kolom.

**B5.** Vektor satuan $(\cos t,\sin t)$ dipetakan ke $(2\cos t,0)$. Citra lingkaran dan bola satuan keduanya berupa ruas dari $(-2,0)$ ke $(2,0)$; pemetaan tidak injective. Norma operator Euclidean adalah $2$, dicapai pada $(1,0)$ atau $(-1,0)$. Nilai singular nol berhubungan dengan arah kernel, misalnya input $(0,1)$ yang nonnol dipetakan ke nol.

**B6.** Untuk $C=\begin{pmatrix}0&-2\\2&0\end{pmatrix}$, $C^TC=4I$, jadi kedua nilai singular adalah $2$. Polinomial karakteristiknya $\lambda^2+4$, sehingga nilai eigen adalah $2i$ dan $-2i$. Nilai singular mengukur perubahan panjang; nilai eigen mengukur perubahan skalar pada arah eigen (yang dapat kompleks). Keduanya tidak identik.

## 6. Pembahasan C

**C1.** Koefisien silang dibagi dua pada posisi simetris.

```math
A=\begin{pmatrix}4&3&0\\3&5&-1\\0&-1&1\end{pmatrix}.
```

Minor utama terdepan ialah $\Delta_1=4$, $\Delta_2=20-9=11$, dan $\Delta_3=4(5-1)-9=7$. Semua positif. Berdasarkan kriteria Sylvester untuk matriks simetris, $A$ definit positif.

**C2.** Faktorkan

```math
q(x,y)=2(x+2y)^2.
```

Bentuk ini taknegatif, tetapi nol pada setiap $(x,y)=(-2t,t)$. Jadi semidefinit positif, bukan definit positif.

**C3.** Matriks bentuknya $A=\begin{pmatrix}1&3\\3&1\end{pmatrix}$. Gunakan koordinat $s=(x+y)/\sqrt2$, $t=(x-y)/\sqrt2$.

```math
q=4s^2-2t^2.
```

Inersia (positif, negatif, nol) adalah $(1,1,0)$. Vektor $(1,1)$ memberi $q=8$; $(1,-1)$ memberi $q=-4$. Maka bentuk indefinite.

**C4.** Eliminasi simetris memberi multiplier $2/4=1/2$.

```math
L=\begin{pmatrix}1&0\\1/2&1\end{pmatrix},\qquad
D=\operatorname{diag}(4,2),\qquad
A=LDL^T.
```

Minor terdepan $\Delta_1=4,\Delta_2=8$, sehingga $d_1=\Delta_1=4$ dan $d_2=\Delta_2/\Delta_1=2$. Karena $L^T$ invertibel, $x^TAx=(L^Tx)^TD(L^Tx)$ positif untuk setiap $x\ne0$.

**C5.** Untuk $c=(c_1,\ldots,c_n)^T$,

```math
c^THc
=\int_0^1\left(\sum_{i=1}^n c_i t^{i-1}\right)^2dt.
```

Ini mengikuti ekspansi kuadrat dan $\int_0^1t^{i+j-2}dt=1/(i+j-1)$. Jika $c\ne0$, polinomial tidak identik nol. Ada titik di $[0,1]$ tempat nilainya nonnol; kekontinuan memberi interval dengan kuadrat positif. Integral positif. Jadi seluruh $n$ memberikan definit positif, tanpa mengandalkan pola numerik.

**C6.** Pilih $A=\operatorname{diag}(0,-1)$. Minor utama terdepan pertama dan kedua nol, sehingga keduanya taknegatif. Namun $e_2^TAe_2=-1$. Untuk semidefinit positif, semua minor utama (bukan hanya yang terdepan) harus taknegatif. Untuk definit positif, kriteria minor terdepan positif tetap benar dengan simetri.

## 7. Pembahasan D

**D1.** Hasil bagi Rayleigh adalah

```math
R_A(x)=\frac{7x_1^2+7x_2^2-2x_3^2}{x_1^2+x_2^2+x_3^2}.
```

Ini rata-rata berbobot dari $7$ dan $-2$, dengan bobot nonnegatif berjumlah satu. Maksimum $7$ pada semua $(x_1,x_2,0)\ne0$; minimum $-2$ pada semua $(0,0,x_3)\ne0$. Eigenvalue berulang memperluas keluarga pencapai ekstremum.

**D2.** Persamaan $(A-\lambda B)x=0$ memberi $6-2\lambda=0$ atau $8-4\lambda=0$. Nilai eigen $\lambda_1=3,\lambda_2=2$. Normalisasikan terhadap produk dalam $B$:

```math
p_1=(1/\sqrt2,0)^T,\qquad p_2=(0,1/2)^T.
```

Keduanya memenuhi $p_i^TBp_j=\delta_{ij}$ dan $Ap_i=\lambda_iBp_i$. Untuk bentuk $P=[p_1\ p_2]$, $P^TAP=\operatorname{diag}(3,2)$.

**D3.** Hitung

```math
B^{-1}A=\begin{pmatrix}2&3\\3/4&5/4\end{pmatrix},
\quad
C=B^{-1/2}AB^{-1/2}
=\begin{pmatrix}2&3/2\\3/2&5/4\end{pmatrix}.
```

$C=B^{1/2}(B^{-1}A)B^{-1/2}$, jadi serupa dan memiliki nilai eigen sama. Dari determinan $A-\lambda B$,

```math
(2-\lambda)(5-4\lambda)-9
=4\lambda^2-13\lambda+1.
```

Maka $\lambda=(13\pm\sqrt{153})/8=(13\pm3\sqrt{17})/8$, keduanya real.

**D4.** Karena $B$ simetris definit positif, teorema spektral membentuk akar kuadrat $B^{1/2}$ invertibel dan simetris, serta inversnya. Matriks $C=B^{-1/2}AB^{-1/2}$ simetris, sehingga ada $Q$ ortogonal dengan $Q^TCQ=D$ diagonal.

Pilih $P=B^{-1/2}Q$. Maka

```math
P^TBP=Q^TIQ=I,\qquad P^TAP=Q^TCQ=D.
```

Keserupaan $S^{-1}AS$ menyatakan pemetaan yang sama dalam basis berbeda. Kongruensi $P^TAP$ menyatakan perubahan koordinat suatu bentuk bilinear atau kuadratik. Untuk $P$ ortogonal kedua rumus berimpit secara aljabar, tetapi secara umum tidak.

**D5.** $B$ invertibel tetapi indefinite. Karena $B^{-1}=B$,

```math
B^{-1}A=\begin{pmatrix}0&1\\-1&0\end{pmatrix}.
```

Polinomial karakteristiknya $\lambda^2+1$, jadi $\lambda=\pm i$. Ini adalah counterexample; definit positif merupakan hipotesis penting untuk teorema real generalized symmetric eigenproblem.

**D6.** Gunakan matriks $P$ dari D4, dengan kolom $B$-ortonormal, dan tulis $x=Py$ sehingga $y\ne0$. Kita memperoleh

```math
\frac{x^TAx}{x^TBx}
=\frac{\sum_{i=1}^n\lambda_i y_i^2}{\sum_{i=1}^n y_i^2}.
```

Bobot $y_i^2/\sum_j y_j^2$ nonnegatif dan berjumlah satu. Karena itu nilai berada di antara eigenvalue terkecil dan terbesar. Kesamaan di ujung bawah jika semua koordinat dengan $\lambda_i\gt \lambda_1$ nol; analog untuk ujung atas. Hubungan ini menunjukkan pencapai ekstremum tepat ruang eigen tergeneralisasi yang sesuai, tanpa vektor nol.

## 8. Pembahasan tantangan

**T1.** Teorema spektral pada matriks simetris menghasilkan koordinat ortonormal yang memisahkan positif, negatif dan nol. Perubahan skala koordinat nonnol mengubah bentuk menjadi penjumlahan $p$ kuadrat dikurangi $q$ kuadrat, dengan $r$ koordinat nol. Ruang dari $p$ arah positif memberikan subruang definit positif berdimensi $p$.

Jika suatu subruang $W$ berdimensi lebih dari $p$, proyeksikan $W$ ke $p$ koordinat positif. Rank-nullity memberi vektor nonnol $w\in W$ yang semua koordinat positifnya nol. Bentuk pada $w$ kemudian takpositif, bertentangan dengan definit positif pada $W$. Jadi $p$ adalah dimensi maksimum tersebut. Dengan tanda terbalik, $q$ menjadi dimensi maksimum subruang definit negatif. Perubahan koordinat invertibel mempertahankan dimensi dan tanda pada subruang, sehingga $p,q$ invariant terhadap kongruensi; $r=n-p-q$ juga invariant. Ini membuktikan hukum inersia.

**T2.** Ambil SVD penuh $C=U\Sigma V^T$, dengan $r$ nilai singular positif. Karena $\Sigma\Sigma^+$ dan $\Sigma^+\Sigma$ diagonal persegi pada ukuran yang tepat, masing-masing mempunyai $r$ entri satu dan sisanya nol.

```math
CC^+=U(\Sigma\Sigma^+)U^T,\qquad
C^+C=V(\Sigma^+\Sigma)V^T.
```

Keduanya simetris dan idempotent; pertama proyeksi ortogonal pada citra $C$, kedua pada $N(C)^\perp$. Maka $C(C^+b)$ adalah proyeksi $b$ ke citra. Semua peminimum menghasilkan citra ini, sehingga berbeda dari $C^+b$ melalui sebuah vektor kernel. Vektor $C^+b$ terletak di $N(C)^\perp$. Dengan Pythagoras, ia mempunyai norma terkecil dan unik di antara peminimum, sekalipun $C$ tidak rank penuh.

**T3.** Jika $A=S^2$ dengan $S$ simetris definit positif, maka $x^TAx=\|Sx\|^2\gt 0$ untuk $x\ne0$, sebab $S$ invertibel. Sebaliknya, $A=Q\Lambda Q^T$ dengan seluruh $\lambda_i\gt 0$. Definisikan $S=Q\Lambda^{1/2}Q^T$, sehingga $S^2=A$ dan $S$ definit positif.

Untuk keunikan, misalkan $T$ akar lain yang juga simetris definit positif. Karena $T$ commute dengan $A=T^2$, setiap ruang eigen $E_\lambda(A)$ invariant di bawah $T$. Pada ruang tersebut, $T^2=\lambda I$. Restriksi $T$ simetris definit positif, sehingga nilai eigen positifnya hanya $\sqrt\lambda$. Teorema spektral kemudian menyatakan $T=\sqrt\lambda I$ pada seluruh ruang itu. Semua ruang eigen $A$ membentuk jumlah langsung ortogonal, sehingga $T=S$ pada seluruh ruang. Akar yang tidak definit positif tidak harus unik.

**T4.** Karena $G$ Gram basis, ia definit positif. Bentuk

```math
C=G^{1/2}MG^{-1/2}.
```

Dari $M^TG=GM$, kita mendapat

```math
C^T=G^{-1/2}M^TG^{1/2}
=G^{1/2}MG^{-1/2}=C.
```

Teorema spektral memberi $C=QDQ^T$. Dengan $P=G^{-1/2}Q$ maka $MP=PD$ dan $P^TGP=I$. Kolom $P$ basis eigen $G$-ortonormal; tidak harus ortonormal pada produk titik standar. Kesalahan umum adalah menguji $P^TP=I$, padahal koordinat ini menggunakan $G$.

## 9. Gerbang penguasaan dan sumber

Target evaluasi: minimal 77 dari 96 poin serta minimal 17 dari 24 pada masing-masing kelompok. Gunakan tantangan untuk memperbaiki satu pembuktian yang belum mandiri. Jika hanya hafal rumus, kembali ke definisi self-adjoint atau proyeksi.

- Anda harus dapat menjelaskan mengapa matriks yang tidak simetris biasa dapat tetap mewakili pemetaan self-adjoint.
- Anda harus dapat membedakan nilai eigen, nilai singular, dan nilai eigen tergeneralisasi.
- Anda harus dapat menyatakan syarat simetri dan definit positif sebelum menggunakan kriteria atau hasil ekstremum.
- Anda harus dapat menunjukkan invariant yang dipertahankan oleh keserupaan, kongruensi dan transformasi ortogonal.

Kredit sumber: R5a Philip Korman, *Lectures on Linear Algebra and its Applications* (15 Agustus 2023), §§5.5–5.6 hlm. 162–184; R5b manuskrip lengkap 20 Agustus 2023, §7.1 hlm. 254–263, §7.5 hlm. 288–291. Sumber tersebut menyediakan teori spektral, bentuk kuadratik, faktorisasi simetrik dan masalah eigen tergeneralisasi. Semua soal serta rangkaian pembuktian dalam evaluasi ini orisinal, dengan koreksi hipotesis terhadap sumber. Pseudoinvers dan bukti keunikan akar definit positif merupakan pengayaan yang diturunkan dari teori spektral dan SVD yang sudah dibangun.
