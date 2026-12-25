# Bab 16.1 C — Evaluasi kalkulus multivariabel, Jacobian dan optimisasi

Dalam satu variabel, derivative adalah bilangan. Untuk fungsi dari ruang berdimensi lebih tinggi, derivative adalah pemetaan linear yang mendekati perubahan fungsi. Sekumpulan partial derivatives tidak otomatis memberikan derivative total; karena itu semua perhitungan Jacobian harus disertai perhatian terhadap domain dan regularitas.

## 1. Petunjuk

Empat kelompok, enam soal masing-masing. Tentukan apakah pertanyaan menyangkut limit bersama seluruh arah, turunan directional, turunan total (Fréchet), atau transformasi koordinat. Untuk IFT dan optimisasi, nyatakan hipotesisnya.

## 2. Soal utama

### A — Domain, limit dan partial

**A1.** Tentukan domain real $f(x,y)=\sqrt{4-x^2-y^2}+\ln(x-y)$. Apakah domain terbuka? Jelaskan.

**A2.** Tentukan limit $\frac{xy}{x^2+y^2}$ saat $(x,y)\to(0,0)$, atau tunjukkan tidak ada melalui dua lintasan.

**A3.** Buktikan $\frac{x^2y}{x^2+y^2}\to0$ saat $(x,y)\to(0,0)$.

**A4.** Definisikan $f(x,y)=xy/\sqrt{x^2+y^2}$ jika $(x,y)\ne(0,0)$, dan nol di asal. Hitung partial derivatives di asal. Apakah fungsi differentiable di asal?

**A5.** Pada $r(x,y,z)=\sqrt{x^2+y^2+z^2}$, hitung gradient di luar origin dan norma gradient.

**A6.** Konversikan titik Cartesian $(1,\sqrt3,2)$ ke cylindrical $(r,\theta,z)$ dan spherical $(\rho,\theta,\phi)$ dengan $\phi$ sebagai sudut dari sumbu $z$ positif.

### B — Jacobian, chain dan implicit

**B1.** Untuk $F(x,y)=(x^2+xy,y^2-x)$, hitung Jacobian di $(1,2)$ dan turunan total pada perubahan kecil $(h,k)$.

**B2.** Hitung directional derivative dari $f(x,y)=x^2+3xy$ di $(1,2)$ dalam arah unit $(3,4)/5$.

**B3.** Misalkan $z=f(u,v)=u^2+uv$, $u=x+y$, $v=xy$. Tentukan $\partial z/\partial x$ dan $\partial z/\partial y$ di $(1,2)$ menggunakan chain rule.

**B4.** Periksa mixed partial equality dari $f(x,y)=e^{xy}+x^2y^3$. Hitung $f_{xy}$ dan $f_{yx}$.

**B5.** Untuk fungsi $f(x,y)=\ln(x^2+y^2)$ di $(1,1)$, temukan aproksimasi linear perubahan $f(1+h,1+k)-f(1,1)$.

**B6.** Untuk permukaan $z=x^2+2y^2$, tulis tangent plane pada titik $(1,1,3)$.

### C — Inverse/implicit dan optimisasi

**C1.** Diberikan $F(x,y)=(x+y,xy)$. Hitung determinant Jacobian di $(1,2)$ dan $(1,1)$. Apakah inverse function theorem menjamin local inverse di tiap titik?

**C2.** Untuk $F(x,y)=(2x+y,x-y)$, hitung Jacobian inverse secara eksplisit dan cocokkan dengan $(DF)^{-1}$.

**C3.** Persamaan $x^2+y^2+z^2=9$. Di titik $(1,2,2)$, apakah $z$ dapat dinyatakan sebagai fungsi $x,y$ lokal? Hitung $\partial z/\partial x$ dan $\partial z/\partial y$ di titik tersebut.

**C4.** Untuk $f(x,y)=x^2+2xy+3y^2-4x$, tentukan titik stasioner dan Hessian, klasifikasikan.

**C5.** Klasifikasikan titik asal dari $f(x,y)=x^2-y^2$ dengan Hessian dan dengan lintasan.

**C6.** Bandingkan $f(x,y)=x^4+y^4$ dan $g(x,y)=x^4-y^4$ di asal. Jelaskan mengapa Hessian nol tidak cukup untuk klasifikasi.

### D — Taylor multivariat dan constraints

**D1.** Tuliskan Taylor polynomial orde dua $f(x,y)=e^{x+y}$ berpusat di $(0,0)$.

**D2.** Tuliskan Taylor polynomial orde dua $f(x,y)=\ln(1+x+y^2)$ dekat $(0,0)$, dengan domain positif log.

**D3.** Maksimalkan $xy$ dengan $x,y\ge0$ dan $x+y=10$ melalui constraint elimination atau Lagrange multiplier, dan periksa boundary.

**D4.** Cari titik maksimum dan minimum $f(x,y)=x+2y$ pada lingkaran $x^2+y^2=5$ dengan Lagrange multiplier.

**D5.** Berikan fungsi real dua variabel yang memiliki satu titik stasioner, local minimum ketat, tetapi bukan global minimum pada domain yang diberikan. Jika menggunakan domain terputus, jelaskan peran domain; atau pilih counterexample pada domain terhubung bila tersedia.

**D6.** Buktikan jika Hessian $H_f(a)$ definit positif dan $\nabla f(a)=0$ untuk fungsi $C^2$ dekat $a$, maka $a$ local minimum ketat.

## 3. Tantangan opsional

**T1.** Buktikan chain rule total untuk $F:\mathbb R^n\to\mathbb R^m$ differentiable di $a$ dan $G:\mathbb R^m\to\mathbb R^p$ differentiable di $F(a)$ lewat definisi remainder $o(\|h\|)$.

**T2.** Buktikan jika semua first partial derivatives kontinu di lingkungan $a$, maka fungsi scalar differentiable di $a$ melalui telescoping coordinate increments dan MVT.

**T3.** Berikan outline proof inverse function theorem lokal dengan continuous Jacobian nonsingular, menggunakan contraction fixed point. Jelaskan mengapa Jacobian singular tidak selalu berarti fungsi tidak locally one-to-one.

**T4.** Turunkan Lagrange multiplier condition untuk regular constraint $g(x)=c$ dari arah tangent dan linear algebra, serta jelaskan mengapa kandidat masih perlu diuji.

## 4. Pembahasan A

**A1.** Akar memerlukan $x^2+y^2\le4$ dan log memerlukan $x-y\gt 0$. Domain adalah disk tertutup radius dua yang dipotong half-plane terbuka. Domain tidak terbuka karena memuat sebagian boundary lingkaran dengan $x\gt y$, dan tidak seluruhnya tertutup karena mengecualikan garis $x=y$.

**A2.** Pada $y=x$ dengan $x\ne0$, nilai $1/2$. Pada $y=-x$, nilai $-1/2$. Limit bersama tidak ada.

**A3.** Karena $x^2/(x^2+y^2)\le1$, magnitude fungsi paling tinggi $|y|\le\sqrt{x^2+y^2}\to0$. Teorema apit membuktikan limit nol di seluruh arah, bukan hanya garis tertentu.

**A4.** Pada sumbu $x$ dan $y$, fungsi nol. Jadi kedua partial derivative di asal nol. Jika differentiable, derivative linear mesti nol. Tetapi pada lintasan $(t,t)$ dengan $t\gt 0$, $f(t,t)=t/\sqrt2$, sehingga ratio terhadap $\|(t,t)\|=\sqrt2t$ sama $1/2$, tidak menuju nol. Maka fungsi tidak differentiable di asal walaupun semua partial tersedia.

**A5.** Dengan $r\gt 0$,

```math
\nabla r=(x/r,y/r,z/r)^T,
\qquad \|\nabla r\|=1.
```

Di origin, gradient tidak diberikan formula ini; fungsi norma Euclidean tidak differentiable real total di origin.

**A6.** $r=\sqrt{1+3}=2$, $\theta=\pi/3$ karena kuadran pertama, $z=2$. Spherical radius $\rho=\sqrt{r^2+z^2}=\sqrt8=2\sqrt2$, $\cos\phi=z/\rho=1/\sqrt2$ sehingga $\phi=\pi/4$. Azimuth tetap $\pi/3$.

## 5. Pembahasan B

**B1.** Jacobian

```math
DF(x,y)=\begin{pmatrix}2x+y&x\\-1&2y\end{pmatrix}.
```

Di $(1,2)$ menjadi $\begin{pmatrix}4&1\\-1&4\end{pmatrix}$. Linear change adalah $(4h+k,-h+4k)^T$. Sisa berdegree dua: $(h^2+hk,k^2)^T$, yang $o(\sqrt{h^2+k^2})$ saat mendekati nol.

**B2.** Gradient $(2x+3y,3x)$ di $(1,2)$ ialah $(8,3)$. Dot dengan $(3/5,4/5)$ memberi $24/5+12/5=36/5$.

**B3.** $f_u=2u+v$, $f_v=u$. Di $(1,2)$, $u=3,v=2$, sehingga $f_u=8,f_v=3$. Derivative $u_x=u_y=1$, $v_x=y=2$, $v_y=x=1$. Maka $z_x=8+6=14$, $z_y=8+3=11$.

**B4.** Untuk $e^{xy}$, $\partial_x=ye^{xy}$ kemudian $\partial_y=e^{xy}+xye^{xy}$. Untuk $x^2y^3$, mixed derivative $6xy^2$. Kedua urutan sama karena fungsi smooth, hasil $(1+xy)e^{xy}+6xy^2$.

**B5.** Gradient $(2x/(x^2+y^2),2y/(x^2+y^2))$ bernilai $(1,1)$ di $(1,1)$. Perubahan linear $h+k$, jadi

```math
f(1+h,1+k)=\ln2+h+k+o(\sqrt{h^2+k^2}).
```

**B6.** Gradient $z_x=2x,z_y=4y$. Tangent plane di titik diberikan adalah $z-3=2(x-1)+4(y-1)$.

## 6. Pembahasan C

**C1.** Jacobian $DF=\begin{pmatrix}1&1\\y&x\end{pmatrix}$, determinant $x-y$. Di $(1,2)$ determinant minus satu, nonnol; fungsi $C^1$, IFT memberi local differentiable inverse. Di $(1,1)$ determinant nol, IFT tidak berlaku. Bahkan fungsi tidak locally injective di titik itu karena $(1+h,1-h)$ dan $(1-h,1+h)$ menghasilkan keluaran sama dan keduanya dapat seterdekat yang diinginkan.

**C2.** Dengan $u=2x+y$, $v=x-y$, peroleh $x=(u+v)/3$, $y=(u-2v)/3$. Jacobian inverse $\begin{pmatrix}1/3&1/3\\1/3&-2/3\end{pmatrix}$. Perkalian dengan $DF=\begin{pmatrix}2&1\\1&-1\end{pmatrix}$ menghasilkan identitas.

**C3.** Definisikan $G=x^2+y^2+z^2-9$. Di titik, $G_z=2z=4\ne0$, sehingga implicit function theorem memberi fungsi lokal $z(x,y)$. Derive $G_x+G_zz_x=0$ dan analog $y$:

```math
z_x=-x/z=-1/2,\qquad z_y=-y/z=-1.
```

**C4.** Gradient $(2x+2y-4,2x+6y)$. Dari $x+y=2$ dan $x+3y=0$, dapat $y=-1,x=3$. Hessian $\begin{pmatrix}2&2\\2&6\end{pmatrix}$, leading minors $2,8$ positif, SPD. Maka titik stasioner local minimum ketat. Bahkan global minimum karena fungsi quadratic dengan Hessian konstan SPD.

**C5.** Hessian $\operatorname{diag}(2,-2)$ indefinite, jadi saddle. Pada sumbu $x$ fungsi positif untuk $x\ne0$, pada sumbu $y$ fungsi negatif untuk $y\ne0$; nilai asal nol berada di tengah.

**C6.** Hessian kedua fungsi di asal matriks nol. Namun $f=x^4+y^4\ge0$ dengan equality hanya asal, jadi strict minimum. $g=x^4-y^4$ memiliki tanda positif pada sumbu $x$ dan negatif pada sumbu $y$; saddle. Hessian semidefinite/nol tidak cukup untuk menentukan klasifikasi.

## 7. Pembahasan D

**D1.** $e^{x+y}=1+(x+y)+(x+y)^2/2+o(x^2+y^2)$. Maka polinomial orde dua $1+x+y+x^2/2+xy+y^2/2$.

**D2.** Gunakan $\ln(1+u)=u-u^2/2+O(u^3)$ dengan $u=x+y^2$. Simpan degree paling tinggi dua:

```math
P_2=x+y^2-\frac{x^2}{2}.
```

Suku $xy^2$ dan $y^4$ berdegree lebih tinggi. Karena $1+x+y^2$ dekat satu, domain log positif di lingkungan cukup kecil.

**D3.** Substitusi $y=10-x$, $0\le x\le10$. Produk $10x-x^2=25-(x-5)^2$ maksimum 25 pada $(5,5)$. Boundary $x=0$ atau $10$ memberi nol; tidak mengalahkan kandidat interior.

**D4.** $\nabla f=(1,2)$, $\nabla g=(2x,2y)$ nonnol pada lingkaran. Lagrange memberi $(1,2)=2\lambda(x,y)$, sehingga vektor $(x,y)$ searah atau berlawanan dengan $(1,2)$. Karena norm constraint $\sqrt5$, kandidat $(1,2)$ dan $(-1,-2)$. Nilai $5$ dan $-5$. Compactness lingkaran dan regularitas constraint menjamin extreme points termasuk kandidat. Bisa juga langsung Cauchy–Schwarz.

**D5.** Ambil $f(x,y)=x^2+(1-x)y^2$ pada domain terbuka terhubung $D=\mathbb R^2\setminus\{(1,\sqrt2),(1,-\sqrt2)\}$. Gradien ialah $(2x-y^2,2(1-x)y)$. Jika gradien nol, $y=0$ memberi $x=0$, sedangkan $x=1$ memberi $y=\pm\sqrt2$, dua titik yang telah dikeluarkan dari domain. Jadi hanya asal stasioner di $D$. Di dekat asal, $1-x\gt 0$, sehingga local minimum ketat bernilai nol. Namun $f(2,3)=4-9=-5\lt 0$, jadi bukan global minimum. Domain terhubung saja tidak menjamin kesimpulan global; convexity merupakan hipotesis yang berbeda.

**D6.** Dengan $f\in C^2$, Taylor multivariat memberi

```math
f(a+h)-f(a)=\nabla f(a)^Th+\frac12h^TH_f(a)h+o(\|h\|^2).
```

Gradient nol. Karena Hessian SPD, terdapat $\lambda_{\min}\gt 0$ dengan $h^THh\ge\lambda_{\min}\|h\|^2$. Untuk $h$ cukup kecil, absolute remainder kurang dari $\lambda_{\min}\|h\|^2/4$. Maka bagi $h\ne0$ kecil,

```math
f(a+h)-f(a)\ge\frac{\lambda_{\min}}4\|h\|^2\gt 0.
```

Jadi strict local minimum.

## 8. Pembahasan tantangan

**T1.** Definisi differentiability memberi $F(a+h)=F(a)+Ah+r(h)$ dengan $A=DF(a)$ dan $\|r(h)\|/\|h\|\to0$. Tulis $k=Ah+r(h)$. Karena $A$ linear berhingga dimensi bounded, $k=O(\|h\|)$ dan $k\to0$. Untuk $G$,

```math
G(F(a)+k)=G(F(a))+Bk+s(k)
```

dengan $B=DG(F(a))$ dan $s(k)=o(\|k\|)$. Substitusi:

```math
G(F(a+h))=G(F(a))+BAh+Br(h)+s(k).
```

$Br(h)=o(\|h\|)$ dan $s(k)=o(\|h\|)$ karena $k=O(\|h\|)$ (jika $k=0$, remainder nol). Jadi derivative composition $BA$. Ini alasan Jacobian dikalikan dalam urutan chain yang benar.

**T2.** Untuk $h=(h_1,\ldots,h_n)$ kecil, ubah koordinat satu per satu. Tulis intermediate points $a^{(i)}=a+(h_1,\ldots,h_i,0,\ldots,0)$. Selisih $f(a+h)-f(a)$ ialah jumlah $f(a^{(i)})-f(a^{(i-1)})$. MVT satu dimensi di tiap segment memberi $\partial_i f$ pada titik perantara $p_i$ dikali $h_i$. Maka beda dari $\sum_i\partial_i f(a)h_i$ adalah

```math
\sum_i\big(\partial_i f(p_i)-\partial_i f(a)\big)h_i.
```

Karena $p_i\to a$ dan partials kontinu, masing-masing selisih menuju nol. Absolute remainder dibatasi maksimum selisih kali $\sum_i|h_i|\le\sqrt n\|h\|$. Jadi $o(\|h\|)$ dan derivative total ialah gradient sebagai linear functional.

**T3.** Letakkan $A=DF(a)$ invertibel. Setelah menggeser $a,F(a)$ ke nol dan memperkalikan dengan $A^{-1}$, kita dapat mengasumsikan $F(0)=0,DF(0)=I$. Continuity of derivative memberi ball kecil dengan $\|I-DF(x)\|\le q\lt 1$. Untuk target $y$ kecil, fixed-point map $T_y(x)=x-F(x)+y$ merupakan contraction pada ball (gunakan integral sepanjang segment untuk Lipschitz bound). Karena $\|T_y(x)\|\le q\|x\|+\|y\|$, map membawa closed ball radius $r$ ke dirinya jika $\|y\|\le (1-q)r$. Contraction theorem memberi solusi unik dalam ball untuk $F(x)=y$. Estimasi inverse Lipschitz dari $\|F(x)-F(z)\|\ge(1-q)\|x-z\|$ memberi continuity; differentiability inverse mengikuti expansion derivative $F$ dan kontrol remainders, dengan $D(F^{-1})(y)=[DF(x)]^{-1}$ karena derivative tetap dekat identitas. Untuk kembali ke koordinat awal, batalkan transformasi. Singular Jacobian tidak memastikan noninjective: $f(x)=x^3$ one-to-one di dekat nol meski derivative nol; inverse tidak differentiable di nol.

**T4.** Pada titik ekstrem constrained $g=c$ yang regular ($\nabla g\ne0$), implicit function theorem memberi manifold lokal dengan tangent space $W=\{v:\nabla g\cdot v=0\}$. Untuk setiap tangent $v$ ada kurva lokal pada constraint dengan velocity $v$. Derivatif $f$ sepanjang kurva pada ekstrem nol, jadi $\nabla f\cdot v=0$ untuk semua $v\in W$. Oleh aljabar komplemen ortogonal, $W^\perp=\operatorname{span}\{\nabla g\}$, sehingga $\nabla f=\lambda\nabla g$. Ini kondisi necessary, bukan sufficient; kandidat dapat maksimum/minimum/saddle relatif constraint, dan boundary/singular constraint memerlukan analisis terpisah. Compactness dapat menjamin existence global, tetapi klasifikasi kandidat tetap dibutuhkan.

## 9. Gerbang penguasaan dan sumber

Target minimal 77/96 poin dan 17/24 pada tiap kelompok. Jika masih menganggap directional/partial derivatives selalu cukup untuk differentiability, ulangi A4 dan proof T2. Jika gagal IFT, tuliskan determinant/rank dan domain lokal sebelum menggunakan inverse. Untuk extremum, periksa constraint, regularity dan boundary.

Kredit R6 Zegarelli Bab 14 hlm.307–323; R3 Thompson–Gardner XVI hlm.184–190; R5b Korman §§7.1–7.2 hlm.254–268, serta fondasi aljabar LA10 dan completeness CII09. Uraian IFT/implicit/total derivative rigorous dan Lagrange adalah pendalaman dari sumber. Seluruh latihan dan pembahasan orisinal, tanpa menyatakan seluruh kalkulus multivariabel atau geometri diferensial selesai hanya melalui pengantar ini.
