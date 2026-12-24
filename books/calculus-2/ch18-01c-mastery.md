# CII 18.1 C — Evaluasi permukaan, dua bentuk fundamental dan kelengkungan

Sebuah permukaan di ruang dapat dilihat melalui peta koordinat dua variabel. Metrik pada bidang tangent, luas permukaan dan kelengkungan normal tergantung pada turunan peta tersebut. Kita memakai Linear Algebra untuk mengolah bentuk bilinear, tetapi tetap harus memperhatikan regularitas chart serta tanda normal.

## 1. Petunjuk

Empat kelompok, enam soal masing-masing. Nyatakan orientasi unit normal bila menghitung second fundamental form, dan bedakan arah coordinate tangent yang tidak ortonormal dari basis tangent ortonormal. Gunakan formula hanya pada chart regular.

## 2. Soal utama

### A — Chart dan tangent

**A1.** Untuk $\sigma(u,v)=(u,v,u^2+v^2)$, hitung $\sigma_u,\sigma_v$ dan buktikan chart regular.

**A2.** Temukan tangent plane pada $\sigma(1,1)$ dari A1.

**A3.** Untuk cylinder $\sigma(\theta,z)=(R\cos\theta,R\sin\theta,z)$ dengan $R\gt 0$, tentukan unit normal outward.

**A4.** Untuk sphere $\sigma(\theta,\phi)=(R\sin\phi\cos\theta,R\sin\phi\sin\theta,R\cos\phi)$, tentukan kapan chart tidak regular dan mengapa.

**A5.** Parametrisasi $\sigma(u,v)=(u^2,v,0)$ kehilangan rank pada $u=0$. Apakah ini berarti bidang $z=0$ bukan permukaan regular? Jelaskan beda chart dan permukaan.

**A6.** Untuk helicoid $\sigma(u,v)=(u\cos v,u\sin v,v)$, buktikan regular bahkan saat $u=0$.

### B — First fundamental form dan area

**B1.** Untuk graph A1, hitung $E,F,G$ di $(u,v)=(1,0)$ dan tentukan apakah coordinate curves ortogonal di sana.

**B2.** Hitung $E,F,G$ cylinder A3.

**B3.** Hitung panjang kurva pada cylinder A3 dengan parameter $\theta=t,z=ct$, $0\le t\le2\pi$.

**B4.** Untuk sphere A4, hitung elemen area dan luas sphere (abaikan seam/poles yang measure zero).

**B5.** Hitung luas patch graph $\sigma(u,v)=(u,v,2u+3v)$ pada $0\le u,v\le1$.

**B6.** Buktikan bila metric matrix pada chart berbentuk $G=\lambda I$ dengan $\lambda\gt 0$, chart conformal pada titik itu. Apakah ini berarti mempertahankan area?

### C — Second form dan normal curvature

Gunakan konvensi $L=\langle \sigma_{uu},n\rangle$, $M=\langle\sigma_{uv},n\rangle$, $N=\langle\sigma_{vv},n\rangle$, dengan $n$ unit normal terpilih.

**C1.** Pada graph $\sigma(u,v)=(u,v,u^2+v^2)$ di origin, dengan normal upward, hitung first dan second fundamental form.

**C2.** Hitung kedua principal curvatures untuk graph C1.

**C3.** Untuk cylinder radius $R$ dengan normal outward, hitung $L,M,N$ menggunakan parameter $(\theta,z)$ dan tentukan principal curvatures.

**C4.** Jika normal cylinder dibalik, bagaimana first form, second form, principal curvatures dan Gaussian curvature berubah?

**C5.** Jika direction tangent pada graph C1 adalah $\sigma_u+2\sigma_v$, hitung normal curvature dari quotient $\mathrm{II}/\mathrm I$.

**C6.** Buktikan bahwa normal curvature suatu kurva di permukaan pada titik tetap bergantung pada tangent direction, bukan derivative kedua parameter chart dari kurva tersebut.

### D — Principal directions, Euler dan klasifikasi

**D1.** Pada graph $\sigma(u,v)=(u,v,u^2-v^2)$ di origin, normal upward, hitung principal curvatures dan Gaussian curvature. Klasifikasikan titik.

**D2.** Bila dua principal curvatures di titik adalah $k_1=3,k_2=-1$ dengan arah principal ortonormal, hitung normal curvature pada arah sudut $\theta=\pi/3$ terhadap arah pertama.

**D3.** Untuk konvensi C di sphere radius $R$ dengan outward normal, tentukan principal curvatures, mean curvature dan Gaussian curvature.

**D4.** Buktikan $K=(LN-M^2)/(EG-F^2)$ dari generalized eigenproblem symmetric pair.

**D5.** Jika $k_1=k_2=0$, apakah dapat menyimpulkan permukaan merupakan bidang pada seluruh lingkungan? Beri counterexample.

**D6.** Untuk torus radius mayor $R\gt r\gt 0$ dan radius minor $r$, gunakan formula principal curvatures yang parameterisasi regulernya diketahui, dan jelaskan tanda Gaussian curvature pada sisi luar, sisi dalam dan garis tempat $\cos\phi=0$.

## 3. Tantangan opsional

**T1.** Buktikan metric $I=D\sigma^TD\sigma$ definit positif jika chart rank dua. Buktikan elemen area $\sqrt{EG-F^2}=\|\sigma_u\times\sigma_v\|$.

**T2.** Derivasikan generalized symmetric eigen directions sebagai extreme normal curvatures pada unit tangent sphere, dan buktikan Euler formula.

**T3.** Derive first and second fundamental form sphere dari parameterisasi, normal outward; buktikan Gaussian curvature $1/R^2$ dan area $4\pi R^2$.

**T4.** Untuk torus $\sigma(\theta,\phi)=((R+r\cos\phi)\cos\theta,(R+r\cos\phi)\sin\theta,r\sin\phi)$, dengan $R\gt r\gt 0$, derive metric, outward normal, kedua principal curvatures dan Gaussian curvature, lengkap dengan batas tanda dan regularity.

## 4. Pembahasan A

**A1.** $\sigma_u=(1,0,2u)$, $\sigma_v=(0,1,2v)$. Cross product $(-2u,-2v,1)$ tidak pernah nol, karena komponen ketiga satu. Jadi rank dua pada semua parameter.

**A2.** Titik $(1,1,2)$, normal $(-2,-2,1)$. Tangent plane

```math
-2(x-1)-2(y-1)+(z-2)=0
```

atau $z-2=2(x-1)+2(y-1)$.

**A3.** $\sigma_\theta=(-R\sin\theta,R\cos\theta,0)$ dan $\sigma_z=(0,0,1)$. Cross product $(R\cos\theta,R\sin\theta,0)$, magnitude $R$. Unit outward normal $(\cos\theta,\sin\theta,0)$.

**A4.** Pada pole $\phi=0,\pi$, derivative terhadap $\theta$ nol, sehingga rank kurang. Di interior $0\lt \phi\lt \pi$, kedua partial independent karena masing-masing punya norm positif dan orthogonal. Seam $\theta=0,2\pi$ terkait representasi berulang dan perlu chart domain yang tepat; rank sendiri tidak hilang di seam biasa.

**A5.** Tidak. Chart tertentu memiliki $\sigma_u=(2u,0,0)$ nol pada $u=0$. Bidang itu sendiri memiliki chart regular lain $\tau(s,t)=(s,t,0)$ dengan rank dua seluruhnya. Kegagalan parameter tidak otomatis singularitas intrinsik permukaan.

**A6.** Derivatives $\sigma_u=(\cos v,\sin v,0)$ dan $\sigma_v=(-u\sin v,u\cos v,1)$. Vektor pertama norm satu, kedua norm $\sqrt{u^2+1}$, keduanya ortogonal. Jadi bebas linear, termasuk $u=0$.

## 5. Pembahasan B

**B1.** Di $(1,0)$, $\sigma_u=(1,0,2)$, $\sigma_v=(0,1,0)$. Maka $E=5,F=0,G=1$. Coordinate tangent orthogonal pada titik ini karena $F=0$.

**B2.** Cylinder memberi $E=R^2$, $F=0$, $G=1$. Sehingga $ds^2=R^2 d\theta^2+dz^2$ pada chart.

**B3.** Parameter $\theta=t,z=ct$, sehingga speed $\sqrt{E+2Fc+Gc^2}=\sqrt{R^2+c^2}$. Panjang $2\pi\sqrt{R^2+c^2}$.

**B4.** Sphere dengan $(\theta,\phi)$ memberi $E=R^2\sin^2\phi$, $F=0$, $G=R^2$. Elemen area $R^2\sin\phi\,d\theta d\phi$ pada interior. Integralkan:

```math
A=\int_0^{2\pi}\int_0^\pi R^2\sin\phi\,d\phi d\theta=4\pi R^2.
```

Poles/seam adalah lower-dimensional boundary yang tidak mengubah area.

**B5.** Tangent $(1,0,2),(0,1,3)$, cross $(-2,-3,1)$. Magnitude $\sqrt{14}$ tetap. Domain unit square area satu, sehingga patch area $\sqrt{14}$.

**B6.** Untuk dua parameter vectors $a,b$, produk actual tangent $\langle D\sigma a,D\sigma b\rangle=a^TGb=\lambda a^Tb$, norm masing-masing $\sqrt\lambda\|a\|$ dan $\sqrt\lambda\|b\|$. Dalam rumus cosine sudut, faktor $\lambda$ membatalkan, sehingga sudut terjaga. Area factor $\sqrt{\det G}=\lambda$, yang tidak selalu satu.

## 6. Pembahasan C

**C1.** Di origin, tangent standard $(1,0,0),(0,1,0)$, normal upward $(0,0,1)$. Jadi $I=\operatorname{diag}(1,1)$. Derivatives orde dua $\sigma_{uu}=(0,0,2)$, mixed nol, $\sigma_{vv}=(0,0,2)$. Maka $\mathrm{II}=\operatorname{diag}(2,2)$ untuk konvensi C.

**C2.** Generalized eigen $\mathrm{II}a=kIa$ memberi principal curvatures dua dan dua. Semua unit directions mempunyai curvature dua; asal umbilic.

**C3.** $\sigma_{\theta\theta}=(-R\cos\theta,-R\sin\theta,0)$. Dot dengan outward normal memberi $L=-R$. Mixed dan $zz$ zero, jadi $M=N=0$. First form diag$(R^2,1)$. Principal values $-1/R$ pada circumferential direction dan nol pada axial direction.

**C4.** First form tergantung tangent dot products, tidak berubah. Second form berubah tanda karena normal dibalik; principal values keduanya berubah tanda, tetapi product Gaussian curvature tetap sama. Mean curvature dengan konvensi half-sum berubah tanda.

**C5.** Parameter direction $a=(1,2)^T$. Quotient

```math
\frac{a^T(2I)a}{a^TIa}=2.
```

Menyatakan semua arah mempunyai normal curvature sama.

**C6.** Untuk kurva pada surface $\gamma(t)=\sigma(u(t),v(t))$,

```math
\gamma''=
\sigma_{uu}u'^2+2\sigma_{uv}u'v'+\sigma_{vv}v'^2
+\sigma_u u''+\sigma_v v''.
```

Dot dengan unit normal menghapus dua suku terakhir karena keduanya tangent. Jadi $\langle\gamma'',n\rangle=\mathrm{II}(a,a)$, dengan $a=(u',v')$. Norma kuadrat velocity $\|\gamma'\|^2=\mathrm I(a,a)$. Normal curvature adalah ratio dua bentuk tersebut (untuk arbitrary regular parameter); faktor scale pada $a$ membatalkan, dan derivative kedua parameter tidak muncul. Maka hanya arah tangent yang menentukan.

## 7. Pembahasan D

**D1.** Di origin, first form identitas. Dengan normal upward, second form $\operatorname{diag}(2,-2)$. Principal curvatures dua dan minus dua; Gaussian $K=-4\lt 0$. Titik hyperbolic (saddle local quadratic form).

**D2.** Euler formula:

```math
k_n=3\cos^2(\pi/3)-\sin^2(\pi/3)
=3(1/4)-3/4=0.
```

Arah ini memiliki normal curvature nol, meskipun kedua principal values tidak nol.

**D3.** Untuk sphere radius $R$, outward normal $\sigma/R$. Karena $\|\sigma\|^2=R^2$, diferensiasi dua kali memberi $\langle\sigma_{ij},\sigma\rangle=-\langle\sigma_i,\sigma_j\rangle$. Maka $\mathrm{II}=-(1/R)\mathrm I$. Kedua principal curvatures $-1/R$, mean $-1/R$, Gaussian $1/R^2$ dengan konvensi C. Bila sumber memakai definisi second form dengan tanda terbalik, mean/principal berubah tanda, Gaussian sama.

**D4.** Generalized eigen $\mathrm{II}a=k\,\mathrm I a$. Karena first form SPD, kedua eigenvalue real dan membentuk basis. Product eigenvalues = determinant dari $\mathrm I^{-1}\mathrm{II}$, yakni $\det\mathrm{II}/\det\mathrm I=(LN-M^2)/(EG-F^2)$.

**D5.** Tidak. Graph $z=u^4+v^4$ pada origin memiliki gradient nol dan Hessian nol, sehingga principal curvatures nol di titik itu. Namun nilai fungsi meningkat menjauhi origin, tidak merupakan bidang pada setiap lingkungan. Informasi second-order di satu titik tidak menentukan seluruh higher-order shape.

**D6.** Untuk torus berorientasi outward dengan konvensi C, principal curvatures $-1/r$ dan $-\cos\phi/(R+r\cos\phi)$. Maka

```math
K=\frac{\cos\phi}{r(R+r\cos\phi)}.
```

Denominator selalu positif karena $R\gt r$. Sisi luar ($\cos\phi\gt 0$) elliptic $K\gt 0$, sisi dalam ($\cos\phi\lt 0$) hyperbolic $K\lt 0$, dan garis $\cos\phi=0$ parabolic dengan satu principal curvature nol.

## 8. Pembahasan tantangan

**T1.** Untuk parameter tangent $a\in\mathbb R^2$ nonnol, $D\sigma a\ne0$ karena rank dua. Maka

```math
a^T(D\sigma^TD\sigma)a=\|D\sigma a\|^2\gt 0.
```

Jadi metric SPD. Jika $u=\sigma_u,v=\sigma_v$, maka $E=\|u\|^2,F=u\cdot v,G=\|v\|^2$. Identitas Gram/cross product memberi $\|u\times v\|^2=\|u\|^2\|v\|^2-(u\cdot v)^2=EG-F^2$. Ambil akar nonnegative. Karena rank dua, akar positif.

**T2.** Normal curvature pada direction $a\ne0$ adalah Rayleigh quotient $a^T\mathrm{II}a/(a^T\mathrm I a)$. Dengan $\mathrm I$ SPD, whitening dari LA10 memberi basis generalized eigen $p_1,p_2$ yang $\mathrm I$-ortonormal. Maka vectors actual $D\sigma p_1,D\sigma p_2$ ortonormal dalam bidang tangent. Setiap unit direction memiliki koefisien $\cos\theta,\sin\theta$ di basis tersebut. Karena second form diagonal dalam basis ini,

```math
k_n=k_1\cos^2\theta+k_2\sin^2\theta.
```

Minimum dan maksimum ialah eigenvalues terkecil dan terbesar, dicapai pada arah principal (atau semua arah jika keduanya sama). Proof ini menjelaskan kenapa generalized eigenproblem, bukan sekadar ordinary eigen dari matrix second form, digunakan pada chart miring.

**T3.** Parameterisasi sphere A4 memiliki first form $I=\operatorname{diag}(R^2\sin^2\phi,R^2)$. Karena $\sigma\cdot\sigma=R^2$, $\sigma_i\cdot\sigma=0$ dan $\sigma_{ij}\cdot\sigma=-\sigma_i\cdot\sigma_j$. Dengan $n=\sigma/R$, second form $-\mathrm I/R$. Maka generalized eigenvalues $-1/R$, Gaussian $1/R^2$. Area element $R^2\sin\phi$; integralkan $\theta\in[0,2\pi]$, $\phi\in[0,\pi]$ menghasilkan $4\pi R^2$. Seams dan poles harus diperlakukan sebagai chart boundary, bukan rank failure dari sphere itu sendiri.

**T4.** Ambil $A=R+r\cos\phi\gt 0$. Derivatives

```math
\sigma_\theta=(-A\sin\theta,A\cos\theta,0),\quad
\sigma_\phi=(-r\sin\phi\cos\theta,-r\sin\phi\sin\theta,r\cos\phi).
```

Keduanya orthogonal, norms $A$ dan $r$, sehingga $I=\operatorname{diag}(A^2,r^2)$, regular karena keduanya positif. Outward normal dari tube center:

```math
n=(\cos\phi\cos\theta,\cos\phi\sin\theta,\sin\phi).
```

Hitung $\langle\sigma_{\theta\theta},n\rangle=-A\cos\phi$, mixed inner product nol, dan $\langle\sigma_{\phi\phi},n\rangle=-r$. Maka $\mathrm{II}=\operatorname{diag}(-A\cos\phi,-r)$. Generalized eigenvalues $k_\theta=-\cos\phi/A$, $k_\phi=-1/r$. Gaussian $K=\cos\phi/(rA)$. Denominator positif, sehingga sign seperti D6. Parameter periodic $\theta,\phi$ mempunyai seam, tetapi chart local regular di setiap nilai; jangan menginterpretasikan global map $[0,2\pi]^2$ sebagai one-to-one pada boundary.

## 9. Gerbang penguasaan dan sumber

Target 77/96 poin dan minimal 17/24 tiap kelompok. Jika principal curvature salah tanda, periksa pilihan normal. Jika menghitung ordinary eigenvalues dari second form tanpa memeriksa metric, kembali ke generalized eigenproblem Linear Algebra.

Kredit R5b Philip Korman, *Lectures on Linear Algebra and its Applications*, manuskrip lengkap resmi 20 Agustus 2023 §§7.3–7.6 hlm.268–296, dengan LA13 sebagai prasyarat geometrics dan CII16–17 derivative/integration. Seluruh soal dan pembahasan orisinal. Kesalahan source terkait sign normal, metric coordinates dan $B^{-1}A$ bukan simetris standar ditangani. Tidak mengklaim teori differential geometry seluruhnya, hanya regular surfaces, fundamental forms dan principal/Gaussian curvature yang dipetakan sumber.
