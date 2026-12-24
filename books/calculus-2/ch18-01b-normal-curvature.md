# Kelengkungan normal dan kelengkungan utama permukaan

Permukaan dapat memiliki panjang, luas, dan sudut yang sama secara lokal pada arah tertentu, tetapi membengkok berbeda di dalam ruang tiga dimensi.

Bentuk fundamental pertama mengukur geometri tangen. Bentuk fundamental kedua mengukur bagaimana permukaan menyimpang dari bidang singgung. Kita akan menghubungkan kedua bentuk ini dengan kelengkungan utama serta kelengkungan Gaussian.

## 6. Bentuk fundamental kedua

### Definisi dan orientasi

Misalkan $\boldsymbol\sigma:U\subseteq\mathbb R^2\to\mathbb R^3$ merupakan parameterisasi $C^2$ pada lingkungan terbuka, dengan $\boldsymbol\sigma_u,\boldsymbol\sigma_v$ bebas linear pada titik yang dibahas.

Ini disebut parameterisasi reguler. Kedua vektor membentang bidang tangen. Pilih normal satuan

```math
\mathbf n=\frac{\boldsymbol\sigma_u\times\boldsymbol\sigma_v}
{\|\boldsymbol\sigma_u\times\boldsymbol\sigma_v\|}.
```

Orientasi sebaliknya, $-\mathbf n$, juga sah. Pilihan ini harus digunakan secara konsisten.

Matriks bentuk fundamental pertama adalah

```math
B=\begin{pmatrix}E&F\\F&G\end{pmatrix},
\quad
E=\boldsymbol\sigma_u\cdot\boldsymbol\sigma_u,\quad
F=\boldsymbol\sigma_u\cdot\boldsymbol\sigma_v,\quad
G=\boldsymbol\sigma_v\cdot\boldsymbol\sigma_v.
```

Matriks $B$ definit positif karena untuk $\mathbf w=(\xi,\eta)^T\ne0$,

```math
\mathbf w^T B\mathbf w=
\|\xi\boldsymbol\sigma_u+\eta\boldsymbol\sigma_v\|^2>0.
```

Bentuk fundamental kedua memiliki koefisien

```math
L=\boldsymbol\sigma_{uu}\cdot\mathbf n,\qquad
M=\boldsymbol\sigma_{uv}\cdot\mathbf n,\qquad
N=\boldsymbol\sigma_{vv}\cdot\mathbf n.
```

Matriksnya $A=\begin{pmatrix}L&M\\M&N\end{pmatrix}$. Ia simetris karena turunan campuran sama untuk parameterisasi $C^2$.

Bentuk kuadratiknya ialah

```math
\operatorname{II}(\mathbf w,\mathbf w)=L\xi^2+2M\xi\eta+N\eta^2
=\mathbf w^TA\mathbf w.
```

Notasi $N$ huruf besar adalah koefisien bentuk kedua, berbeda dari vektor normal satuan $\mathbf n$.

### Mengapa bentuk kedua mengukur pembengkokan?

Pada parameter $\mathbf p=(u_0,v_0)$, ambil perpindahan kecil $\mathbf h=(h_1,h_2)$.

Ekspansi Taylor dua variabel memberi

```math
\boldsymbol\sigma(\mathbf p+\mathbf h)-\boldsymbol\sigma(\mathbf p)
=D\boldsymbol\sigma(\mathbf p)\mathbf h
+\frac12D^2\boldsymbol\sigma(\mathbf p)[\mathbf h,\mathbf h]
+o(\|\mathbf h\|^2).
```

Semua vektor pada suku linear berada dalam bidang tangen, sehingga hasil kali titik dengan $\mathbf n$ nol.

Proyeksi normal perpindahan menjadi

```math
\mathbf n\cdot(\boldsymbol\sigma(\mathbf p+\mathbf h)-\boldsymbol\sigma(\mathbf p))
=\frac12 \mathbf h^TA\mathbf h+o(\|\mathbf h\|^2).
```

Dengan kata lain, bentuk kedua menentukan bagian penyimpangan normal sampai orde dua, melalui faktor $1/2$. Kita belum mengatakan seluruh permukaan sama dengan polinomial kuadrat.

Jika normal dibalik, semua koefisien $L,M,N$ berubah tanda. Bentuk fundamental pertama tidak berubah karena ia tidak memakai normal.

### Contoh bidang datar

Ambil $\boldsymbol\sigma(u,v)=\mathbf p+u\mathbf a+v\mathbf b$ dengan $\mathbf a,\mathbf b$ bebas linear. Semua turunan kedua nol. Maka $A=0$ dan bentuk fundamental kedua identik nol.

Ini sesuai intuisi: permukaan bidang tidak menyimpang dari bidang singgungnya.

### Contoh grafik fungsi dua variabel

Ambil $\boldsymbol\sigma(u,v)=(u,v,f(u,v))$. Pilih normal ke atas,

```math
\mathbf n=\frac{(-f_u,-f_v,1)}{\sqrt{1+f_u^2+f_v^2}}.
```

Tuliskan $W=\sqrt{1+f_u^2+f_v^2}$. Karena turunan kedua hanya mempunyai komponen vertikal,

```math
A=\frac1W\begin{pmatrix}f_{uu}&f_{uv}\\f_{uv}&f_{vv}\end{pmatrix},\qquad
B=\begin{pmatrix}1+f_u^2&f_uf_v\\f_uf_v&1+f_v^2\end{pmatrix}.
```

Pada titik dengan gradien $f$ nol, $W=1$ dan $B=I$. Jadi bentuk kedua sama dengan matriks Hessian fungsi grafik pada titik tersebut.

Untuk grafik $z=2u^2+3v^2$ di asal, $A=\operatorname{diag}(4,6)$ dan $B=I$. Di titik lain, kita harus tetap memakai faktor $W$ dan matriks metrik $B$; Hessian saja belum menentukan kelengkungan utama.

## 7. Kelengkungan normal dan independensi dari pilihan kurva

### Kurva pada permukaan

Ambil kurva reguler $C^2$ pada permukaan,

```math
\boldsymbol\gamma(t)=\boldsymbol\sigma(u(t),v(t)).
```

Misalkan pada titik yang dikaji kecepatan $\boldsymbol\gamma'(t)\ne0$. Tuliskan koordinat tangen parameternya sebagai $\mathbf w=(u',v')^T$.

Dari aturan rantai,

```math
\boldsymbol\gamma'=\boldsymbol\sigma_u u'+\boldsymbol\sigma_v v'.
```

Kuadrat kecepatan adalah $\|\boldsymbol\gamma'\|^2=\mathbf w^T B\mathbf w$.

Diferensiasi lagi:

```math
\boldsymbol\gamma''=
\boldsymbol\sigma_{uu}(u')^2+2\boldsymbol\sigma_{uv}u'v'
+\boldsymbol\sigma_{vv}(v')^2+
\boldsymbol\sigma_u u''+\boldsymbol\sigma_v v''.
```

Dua suku terakhir tangen ke permukaan. Ketika diproyeksikan pada $\mathbf n$, keduanya hilang.

Maka

```math
\mathbf n\cdot\boldsymbol\gamma''=\mathbf w^T A\mathbf w.
```

### Per satuan panjang busur

Kelengkungan normal didefinisikan sebagai komponen normal dari vektor kelengkungan kurva yang dinormalisasi dengan panjang busur $s$:

```math
\kappa_n=\mathbf n\cdot\frac{d^2\boldsymbol\gamma}{ds^2}.
```

Jika kecepatan skalar $v_s=ds/dt>0$, dari aturan rantai

```math
\boldsymbol\gamma''(t)=
v_s^2\frac{d^2\boldsymbol\gamma}{ds^2}
+\frac{dv_s}{dt}\frac{d\boldsymbol\gamma}{ds}.
```

Suku kedua adalah tangen, sehingga proyeksi normalnya nol. Gabungkan dengan identitas percepatan sebelumnya:

```math
\boxed{
\kappa_n=\frac{\mathbf w^T A\mathbf w}{\mathbf w^T B\mathbf w}
=\frac{L(u')^2+2Mu'v'+N(v')^2}{E(u')^2+2Fu'v'+G(v')^2}.
}
```

Penyebut positif karena kurva reguler.

Kelengkungan normal bergantung pada titik, orientasi normal dan arah tangen, bukan pada turunan kedua parameter atau bentuk global kurva yang kita pilih. Jika $\mathbf w$ diganti kelipatannya $c\mathbf w$ dengan $c\ne0$, pembilang dan penyebut sama-sama dikali $c^2$; nilai tetap.

Karena setiap arah parameter $\mathbf w\ne0$ dapat diwujudkan oleh kurva garis kecil $\mathbf p+t\mathbf w$ dalam domain terbuka, semua arah tangen bukan nol dapat diuji.

### Kelengkungan normal bukan seluruh kelengkungan kurva

Vektor $\boldsymbol\gamma_{ss}$ tegak lurus arah gerak kurva, tetapi tidak selalu sejajar normal permukaan. Ia dapat memiliki bagian di dalam bidang tangen yang juga tegak lurus arah gerak.

Sebagai contoh, sebuah lingkaran radius 2 yang terletak pada bidang datar mempunyai kelengkungan kurva sebesar $1/2$, tetapi kelengkungan normal terhadap bidang tersebut nol. Seluruh pembelokan kurva berada dalam bidang datar, bukan keluar dari bidang.

Jika kurva tidak reguler pada suatu titik, kecepatan mungkin nol dan rumus di atas tidak dapat dipakai langsung.

### Contoh permukaan putar umum

Misalkan

```math
\boldsymbol\sigma(u,v)=(f(u)\cos v,f(u)\sin v,g(u)),\qquad
f>0,\quad (f')^2+(g')^2=1.
```

Kurva pembangkit $(f(u),g(u))$ berparameter panjang busur. Bentuk pertama memiliki $E=1$, $F=0$, $G=f^2$.

Normal yang diperoleh dari $\boldsymbol\sigma_u\times\boldsymbol\sigma_v$ adalah

```math
\mathbf n=(-g'\cos v,-g'\sin v,f').
```

Dari turunan kedua,

```math
L=f'g''-f''g',\qquad M=0,\qquad N=fg'.
```

Karena $B$ dan $A$ diagonal pada koordinat ini, kelengkungan normal arah meridian $L$, sedangkan kelengkungan normal arah lingkaran lintang $N/G=g'/f$.

Jika kita membalik normal, kedua tanda berubah. Jika parameter pembangkit tidak berkecepatan satu, faktor panjang pada $B$ dan normal harus dihitung ulang.

## 8. Kelengkungan utama melalui masalah eigen umum

### Dari hasil bagi Rayleigh ke masalah eigen

Rumus kelengkungan normal merupakan hasil bagi dua bentuk kuadratik,

```math
\mathcal R(\mathbf w)=\frac{\mathbf w^TA\mathbf w}{\mathbf w^TB\mathbf w},\qquad \mathbf w\ne0.
```

Karena $B$ definit positif, kita dapat menormalkan $\mathbf w$ sehingga $\mathbf w^TB\mathbf w=1$. Himpunan arah ternormalisasi ini adalah elips kompak, dan fungsi kuadratik kontinu di atasnya. Maka minimum dan maksimum ada.

Nilai minimum dan maksimum disebut kelengkungan utama (*principal curvatures*), dengan urutan $k_1\le k_2$.

Kita akan membuktikan bahwa keduanya adalah nilai eigen umum dari pasangan matriks $(A,B)$:

```math
A\mathbf w=kB\mathbf w.
```

### Mengapa masalah eigen umum memiliki solusi real?

Matriks $A$ simetris dan $B$ simetris definit positif. Dari aljabar linear, ada akar kuadrat simetris definit positif $B^{1/2}$ beserta invers $B^{-1/2}$.

Definisikan

```math
C=B^{-1/2}AB^{-1/2}.
```

Matriks ini simetris: transposenya sama karena $A$ dan $B^{-1/2}$ simetris.

Teorema spektral memberi basis ortonormal $\mathbf y_1,\mathbf y_2$ dengan $C\mathbf y_i=k_i\mathbf y_i$, dan $k_i$ real. Letakkan $\mathbf w_i=B^{-1/2}\mathbf y_i$. Maka

```math
A\mathbf w_i=k_iB\mathbf w_i,\qquad
\mathbf w_i^TB\mathbf w_j=\delta_{ij}.
```

Jadi arah parameter eigen umum dapat dipilih ortonormal terhadap hasil kali dalam yang ditentukan oleh $B$.

Meskipun masalah eigen umum juga dapat ditulis $B^{-1}A\mathbf w=k\mathbf w$, matriks $B^{-1}A$ umumnya **bukan** matriks simetris Euclidean. Yang benar, ia self-adjoint terhadap hasil kali dalam $\langle x,y\rangle_B=x^TBy$.

Periksa:

```math
\langle B^{-1}Ax,y\rangle_B=x^TAy
=\langle x,B^{-1}Ay\rangle_B.
```

Contoh:

```math
A=\begin{pmatrix}2&1\\1&0\end{pmatrix},\quad
B=\begin{pmatrix}2&0\\0&1\end{pmatrix}
\quad\Longrightarrow\quad
B^{-1}A=\begin{pmatrix}1&1/2\\1&0\end{pmatrix}.
```

Matriks terakhir tidak simetris, tetapi tetap memiliki basis eigen $B$-ortonormal melalui konstruksi tadi. Determinan $A-kB$ adalah $2k^2-2k-1$, sehingga nilai eigennya $(1\pm\sqrt3)/2$.

### Operator bentuk dan turunan normal

Karena $\mathbf n\cdot\mathbf n=1$, turunan normal pada arah parameter $\mathbf w$ selalu tegak lurus $\mathbf n$, sehingga terletak di bidang tangen. Definisikan operator bentuk $S=-d\mathbf n$ pada ruang tangen.

Dari identitas $\mathbf n\cdot\boldsymbol\sigma_u=0$ dan $\mathbf n\cdot\boldsymbol\sigma_v=0$, diferensiasi memberi

```math
-\mathbf n_u\cdot\boldsymbol\sigma_u=L,\quad
-\mathbf n_u\cdot\boldsymbol\sigma_v=M,\quad
-\mathbf n_v\cdot\boldsymbol\sigma_u=M,\quad
-\mathbf n_v\cdot\boldsymbol\sigma_v=N.
```

Dengan demikian, jika matriks $S$ dalam basis parameter tangen adalah $S_{\rm par}$, identitas hasil kali dalam memberi $BS_{\rm par}=A$. Jadi $S_{\rm par}=B^{-1}A$. Ini menjelaskan secara geometris mengapa operator tersebut self-adjoint terhadap metrik $B$ dan mengapa nilai eigennya adalah kelengkungan utama. Konvensi tanda minus cocok dengan definisi bentuk kedua yang kita gunakan.

### Pembuktian ortogonalitas langsung

Jika $A\mathbf w_1=k_1B\mathbf w_1$ dan $A\mathbf w_2=k_2B\mathbf w_2$, simetri $A$ memberi

```math
k_1\mathbf w_2^TB\mathbf w_1
=\mathbf w_2^TA\mathbf w_1
=\mathbf w_1^TA\mathbf w_2
=k_2\mathbf w_1^TB\mathbf w_2.
```

Karena $B$ simetris, jika $k_1\ne k_2$, diperoleh $\mathbf w_1^TB\mathbf w_2=0$.

Untuk normalisasi, bagi vektor bukan nol $\mathbf w$ dengan $\sqrt{\mathbf w^TB\mathbf w}$. Setiap kumpulan vektor bukan nol yang saling $B$-ortogonal bebas linear: jika kombinasi linearnya nol, ambil hasil kali dalam terhadap setiap vektor untuk memaksa koefisiennya nol.

Jika kedua nilai eigen sama, $C=kI$ dan $A=kB$. Setiap arah tangen mempunyai kelengkungan normal sama. Kita dapat memilih sembarang basis $B$-ortonormal.

### Ekstrem hasil bagi

Tulis vektor parameter $\mathbf w=c_1\mathbf w_1+c_2\mathbf w_2$, dengan basis $B$-ortonormal.

```math
\mathbf w^TB\mathbf w=c_1^2+c_2^2,\qquad
\mathbf w^TA\mathbf w=k_1c_1^2+k_2c_2^2.
```

Maka

```math
k_1\le\frac{k_1c_1^2+k_2c_2^2}{c_1^2+c_2^2}\le k_2.
```

Batas kiri dicapai pada arah $\mathbf w_1$, batas kanan pada arah $\mathbf w_2$. Ini membuktikan hubungan dengan kelengkungan minimum dan maksimum.

Argumen transformasi simetris berlaku dalam dimensi lebih tinggi untuk sepasang matriks simetris dan definit positif. Dalam geometri permukaan dua dimensi, kita memerlukan dua nilai eigen.

## 9. Arah utama dan rumus Euler

### Dari koordinat parameter ke arah fisik

Jika $\mathbf w_i=(\xi_i,\eta_i)^T$ eigen umum ternormalisasi, vektor fisik di bidang tangen ialah

```math
\mathbf t_i=\xi_i\boldsymbol\sigma_u+\eta_i\boldsymbol\sigma_v.
```

Karena

```math
\mathbf t_i\cdot\mathbf t_j=\mathbf w_i^TB\mathbf w_j=\delta_{ij},
```

kedua arah utama merupakan vektor satuan yang tegak lurus dalam ruang fisik.

Koordinat vektor eigen itu sendiri tidak selalu tegak lurus dengan hasil kali titik biasa pada $\mathbb R^2$; ortogonalitas yang benar menggunakan $B$.

### Rumus Euler

Ambil sembarang arah tangen satuan $\mathbf t$. Terhadap basis ortonormal fisik $\mathbf t_1,\mathbf t_2$, ada sudut $\theta$ sehingga

```math
\mathbf t=\cos\theta\,\mathbf t_1+\sin\theta\,\mathbf t_2.
```

Koordinat parameternya $\mathbf w=\cos\theta\,\mathbf w_1+\sin\theta\,\mathbf w_2$. Karena $\mathbf w^TB\mathbf w=1$, rumus hasil bagi memberi

```math
\boxed{\kappa_n(\theta)=k_1\cos^2\theta+k_2\sin^2\theta.}
```

Ini rumus Euler untuk kelengkungan normal, merujuk pada Leonhard Euler.

Jika $k_1=-2$ dan $k_2=6$, maka pada sudut $\pi/4$ terhadap arah utama pertama, kelengkungan normal adalah $-1+3=2$.

Jika kedua kelengkungan bertanda berbeda, ada arah kelengkungan normal nol. Sebagai contoh, untuk $k_1=-2$, $k_2=6$, syarat $-2\cos^2\theta+6\sin^2\theta=0$ memberi $\tan^2\theta=1/3$. Arah tersebut disebut arah asimtotik.

Arah asimtotik bukan bukti bahwa kurva di sepanjang arah itu adalah garis lurus pada seluruh permukaan; hanya kelengkungan normal pada titik tersebut nol.

Jika $k_1=k_2$, rumus Euler konstan pada semua sudut. Titik tersebut disebut umbilic, dari Latin *umbilicus*, pusar. Umbilic tetap dapat memiliki kelengkungan bukan nol, seperti pada bola.

## 10. Kelengkungan Gaussian dan perubahan koordinat

### Definisi dan rumus determinan

Kelengkungan Gaussian $K$ didefinisikan sebagai produk kedua kelengkungan utama:

```math
K=k_1k_2.
```

Karena $k_1,k_2$ merupakan nilai eigen dari $B^{-1}A$, hasil kali keduanya adalah determinan matriks tersebut.

```math
\boxed{K=\frac{\det A}{\det B}
=\frac{LN-M^2}{EG-F^2}.}
```

Penyebut positif pada setiap titik reguler.

Kelengkungan rata-rata, yang juga sering berguna, didefinisikan sebagai $H=(k_1+k_2)/2$. Dengan jejak matriks,

```math
H=\frac{LG-2MF+NE}{2(EG-F^2)}.
```

Kelengkungan Gaussian memiliki satuan panjang pangkat negatif dua, sedangkan kelengkungan utama dan rata-rata memiliki satuan panjang pangkat negatif satu.

Jika normal dibalik, setiap kelengkungan bertanda berubah tanda. Produk $K$ tidak berubah, tetapi $H$ berubah tanda.

Nama Gaussian merujuk pada Carl Friedrich Gauss. Kita membuktikan bahwa rumusnya tidak bergantung pada pilihan koordinat reguler maupun orientasi normal. Teorema Gauss yang lebih dalam mengenai keterkaitan $K$ dengan metrik intrinsik tidak dibuktikan secara penuh di sini.

### Invariansi terhadap reparameterisasi

Misalkan $\boldsymbol\sigma$ ditulis ulang dengan parameter baru $\mathbf q$ melalui perubahan koordinat reguler $\mathbf p=\mathbf p(\mathbf q)$. Misalkan $J=D_{\mathbf q}\mathbf p$ invertibel.

Aturan rantai memberi Jacobian permukaan baru $D\boldsymbol\sigma\,J$. Karena itu matriks bentuk pertama berubah menjadi $\widetilde B=J^TBJ$.

Dalam turunan kedua, ada dua jenis suku: turunan kedua permukaan lama dikombinasikan dengan turunan pertama perubahan parameter, serta turunan pertama permukaan lama dikombinasikan dengan turunan kedua perubahan parameter. Jenis kedua seluruhnya berada dalam bidang tangen, sehingga hilang ketika diproyeksikan pada normal yang sama.

Maka

```math
\widetilde A=J^TAJ.
```

Jika perubahan parameter membalik orientasi, kita perlu mempertahankan normal yang dipilih secara eksplisit, atau jika normal diubah, tambahkan tanda minus pada $\widetilde A$.

Untuk normal tetap,

```math
\frac{\det\widetilde A}{\det\widetilde B}
=\frac{(\det J)^2\det A}{(\det J)^2\det B}=K.
```

Masalah eigen umum juga mempertahankan nilai: $\widetilde A\widetilde{\mathbf w}=k\widetilde B\widetilde{\mathbf w}$ ekuivalen dengan $A(J\widetilde{\mathbf w})=kB(J\widetilde{\mathbf w})$.

Jadi kelengkungan utama bukan artefak dari skala atau kemiringan koordinat parameter.

### Rumus untuk grafik

Pada permukaan grafik $z=f(x,y)$ dengan normal ke atas, gunakan $A$ dan $B$ dari bagian 6. Kita mempunyai

```math
\det B=1+f_x^2+f_y^2=W^2,\qquad
\det A=\frac{f_{xx}f_{yy}-f_{xy}^2}{W^2}.
```

Maka

```math
\boxed{
K=\frac{f_{xx}f_{yy}-f_{xy}^2}{(1+f_x^2+f_y^2)^2}.
}
```

Jika $f(x,y)=xy$, pembilang $-1$ dan penyebut positif. Jadi $K$ negatif di setiap titik grafik, bukan hanya di asal.

Untuk $f(x,y)=x^2+y^2$, $K=4/(1+4x^2+4y^2)^2>0$.

## 11. Contoh permukaan dan klasifikasi lokal

### Bola dan silinder

Pada bola radius $R>0$, normal keluar adalah $\mathbf n=\boldsymbol\sigma/R$. Diferensiasi identitas $\boldsymbol\sigma\cdot\boldsymbol\sigma=R^2$ memberi $\boldsymbol\sigma_u\cdot\boldsymbol\sigma=0$. Turunkan terhadap $u$ sekali lagi:

```math
\boldsymbol\sigma_{uu}\cdot\boldsymbol\sigma
=-\boldsymbol\sigma_u\cdot\boldsymbol\sigma_u=-E.
```

Dengan cara sama, $\boldsymbol\sigma_{uv}\cdot\boldsymbol\sigma=-F$ dan $\boldsymbol\sigma_{vv}\cdot\boldsymbol\sigma=-G$. Maka $A=-B/R$.

Semua arah memiliki kelengkungan normal $-1/R$ untuk normal keluar. Dengan normal masuk, tanda berbalik. Gaussian tetap $1/R^2$ pada setiap titik bola.

Untuk silinder radius $R$ dengan parameter $\boldsymbol\sigma(u,v)=(R\cos v,R\sin v,u)$, pilih normal keluar $\mathbf n=(\cos v,\sin v,0)$. Maka

```math
B=\begin{pmatrix}1&0\\0&R^2\end{pmatrix},\qquad
A=\begin{pmatrix}0&0\\0&-R\end{pmatrix}.
```

Kelengkungan utama $0$ dan $-1/R$. Arah aksial mempunyai kelengkungan nol; arah lingkaran membengkok ke dalam. Produk Gaussian nol walaupun silinder bukan bidang datar secara bentuk ruang.

### Sadel

Ambil $z=2x^2-y^2$. Pada asal, gradien fungsi nol dan Hessian $\operatorname{diag}(4,-2)$. Dengan normal ke atas, $B=I$, $A=\operatorname{diag}(4,-2)$. Kelengkungan utama $-2,4$ dan $K=-8$.

Pada arah sumbu $x$, permukaan berada di atas bidang singgung dekat asal. Pada arah sumbu $y$, berada di bawah. Ini merupakan bentuk sadel atau pelana.

### Torus

Parameterisasikan torus dengan radius mayor $R>r>0$ dan radius minor $r$:

```math
\boldsymbol\sigma(\theta,\varphi)
=((R+r\cos\theta)\cos\varphi,
(R+r\cos\theta)\sin\varphi,r\sin\theta).
```

Tuliskan $d=R+r\cos\theta>0$. Dari turunan parsial, didapat

```math
E=r^2,\quad F=0,\quad G=d^2.
```

Untuk normal keluar $\mathbf n=(\cos\theta\cos\varphi,\cos\theta\sin\varphi,\sin\theta)$, turunan kedua memberikan

```math
L=-r,\qquad M=0,\qquad N=-d\cos\theta.
```

Normal yang berasal dari urutan $\boldsymbol\sigma_\theta\times\boldsymbol\sigma_\varphi$ justru mengarah masuk; kita sengaja memilih normal keluar. Kedua konvensi sah jika semua tanda konsisten.

Arah parameter meridian dan azimut sudah merupakan arah utama karena matriks $A,B$ diagonal. Dua kelengkungan utama tanpa pengurutan ialah

```math
k_{\rm meridian}=-\frac1r,\qquad
k_{\rm azimut}=-\frac{\cos\theta}{R+r\cos\theta}.
```

Kelengkungan Gaussian

```math
K(\theta,\varphi)=\frac{\cos\theta}{r(R+r\cos\theta)}.
```

Penyebut positif, sehingga tanda $K$ ditentukan oleh $\cos\theta$.

Pada luar torus ($\cos\theta>0$), $K>0$. Pada sisi dalam ($\cos\theta<0$), $K<0$. Pada lingkaran atas dan bawah ($\cos\theta=0$), $K=0$ tetapi kelengkungan meridian masih bukan nol.

### Mengapa bentuk lokal dapat ditulis sebagai grafik?

Tetapkan titik reguler $P=\boldsymbol\sigma(\mathbf p)$. Pilih basis ortonormal fisik tiga dimensi $(\mathbf t_1,\mathbf t_2,\mathbf n)$ dengan $\mathbf t_i$ arah utama.

Definisikan koordinat proyeksi ke bidang singgung

```math
X(u,v)=(\boldsymbol\sigma(u,v)-P)\cdot\mathbf t_1,\qquad
Y(u,v)=(\boldsymbol\sigma(u,v)-P)\cdot\mathbf t_2.
```

Turunan pemetaan $(u,v)\mapsto(X,Y)$ pada $\mathbf p$ invertibel, sebab $\boldsymbol\sigma_u,\boldsymbol\sigma_v$ adalah basis bidang singgung dan proyeksi terhadap basis ortonormal tidak merusak kebebasan linear.

Teorema fungsi invers menjamin bahwa dekat $\mathbf p$, $(X,Y)$ dapat dijadikan koordinat lokal yang benar-benar membalik parameter.

Maka permukaan lokal dapat ditulis sebagai grafik $Z=g(X,Y)$ atas bidang singgung, dengan $g(0,0)=0$ dan gradien nol di asal, sebab bidang singgung mendatar dalam koordinat yang baru.

Pada asal, bentuk pertama adalah identitas. Karena arah koordinat $X,Y$ dipilih sebagai arah utama, Hessian grafik adalah $\operatorname{diag}(k_1,k_2)$. Taylor memberi

```math
\boxed{g(X,Y)=\frac12(k_1X^2+k_2Y^2)+o(X^2+Y^2).}
```

Ini pernyataan pendekatan lokal hingga orde dua, bukan kesamaan eksak permukaan dengan kuadrik.

Jangan mengasumsikan koordinat proyeksi asli sama persis dengan kombinasi linear dari parameter $u,v$ pada seluruh lingkungan. Kesamaannya hanya hingga orde pertama pada titik. Peta invers lokal di atas menyelesaikan persoalan itu secara benar.

### Klasifikasi titik

- **Eliptik:** $K>0$. Kedua kelengkungan utama bukan nol dan bertanda sama. Bentuk kuadrat definit, sehingga permukaan dekat titik berada pada satu sisi bidang singgung, kecuali titik itu sendiri.
- **Hiperbolik:** $K<0$. Kelengkungan utama bertanda berlawanan. Terdapat perpindahan kecil pada kedua sisi bidang singgung; bentuk lokal pelana.
- **Parabolik:** satu kelengkungan utama nol dan yang lain bukan nol. Bentuk kuadrat semidefinit dan tidak menentukan seluruh perilaku pada arah nol. Contoh titik atas/bawah torus.
- **Datar pada titik:** kedua kelengkungan utama nol. Bentuk kedua nol di titik itu, tetapi permukaan dapat membengkok pada orde lebih tinggi.

Contoh $g(X,Y)=X^4+Y^2$ dan $g(X,Y)=-X^4+Y^2$ memiliki Hessian sama pada asal: $\operatorname{diag}(0,2)$. Yang pertama berada di satu sisi bidang singgung, yang kedua memiliki titik pada kedua sisi. Jadi kelengkungan parabolik saja tidak cukup untuk menyimpulkan perilaku tanda seluruh lingkungan.

Grafik $g(X,Y)=X^4+Y^4$ memiliki kedua kelengkungan utama nol di asal namun bukan bidang.

Dari sudut epistemologi, yaitu kajian tentang dasar pengetahuan yang sah, geometri diferensial membedakan fakta koordinat, fakta arah fisik, dan pendekatan Taylor. Matriks representasi dapat berubah ketika koordinat diubah; kelengkungan yang diukur tetap, selama parameterisasi reguler dan orientasi normal dipertahankan. Klasifikasi lokal hanya boleh menggunakan informasi yang benar-benar dijamin oleh orde pendekatan.

## Latihan bertahap

Nyatakan orientasi normal yang dipilih. Kelengkungan utama dapat berubah tanda bila normal dibalik, tetapi kelengkungan Gaussian tetap.


1. Untuk bidang $\sigma(u,v)=(u,2v,u+v)$, hitung $E,F,G$ serta $L,M,N$.
2. Jelaskan mengapa $EG-F^2>0$ untuk parameterisasi reguler.
3. Hitung normal ke atas grafik $z=x^2+2y^2$ di $(x,y)=(1,0)$.
4. Hitung bentuk kedua grafik soal 3 pada titik tersebut.
5. Hitung $A$ dan $B$ untuk grafik $z=x^2+2y^2$ di asal.
6. Hitung $A$ dan $B$ untuk grafik $z=xy$ di asal.
7. Untuk grafik $z=3x^2-2y^2$, tentukan komponen normal pendekatan orde dua di asal.
8. Nyatakan perubahan koefisien bentuk pertama dan kedua bila normal dibalik.
9. Bukti $\sigma_{uv}=\sigma_{vu}$ cukup bila koordinat permukaan $C^2$. Mengapa regularitas saja belum menjamin itu?
10. Untuk permukaan $\sigma(u,v)=(u,v,u^2+v^2)$, hitung $A$ dan $B$ pada $(1,0)$ dengan normal ke atas.
11. Hitung kelengkungan normal arah parameter $(1,0)$ pada soal 10.
12. Hitung kelengkungan normal arah parameter $(0,1)$ pada soal 10.
13. Hitung kelengkungan normal arah parameter $(1,1)$ pada soal 10.
14. Buktikan kelengkungan normal tidak berubah jika arah parameter dikalikan konstanta bukan nol.
15. Pada bidang datar, pilih lingkaran radius 3 yang seluruhnya terletak di bidang. Bandingkan kelengkungan kurva dan kelengkungan normal.
16. Untuk permukaan putar dengan pembangkit $f(u)=R,\ g(u)=u$, hitung $L,M,N$ menurut normal dari hasil kali silang parameter.
17. Untuk bola pembangkit $f(u)=R\cos(u/R)$, $g(u)=R\sin(u/R)$ pada $f>0$, hitung $L,M,N$ menurut pilihan normal bagian 7.
18. Jelaskan mengapa suku $\sigma_uu''$ dan $\sigma_vv''$ pada percepatan kurva tidak ikut dalam kelengkungan normal.
19. Untuk $A=\operatorname{diag}(-3,8)$ dan $B=\operatorname{diag}(3,4)$, tentukan nilai eigen umum.
20. Temukan basis eigen $B$-ortonormal pada soal 19.
21. Untuk $A=\begin{pmatrix}4&1\\1&2\end{pmatrix}$ dan $B=\begin{pmatrix}2&0\\0&1\end{pmatrix}$, hitung $B^{-1}A$ dan periksa apakah simetris.
22. Hitung nilai eigen umum untuk soal 21.
23. Jika $A=3B$ dan $B$ definit positif, tentukan semua nilai hasil bagi Rayleigh umum.
24. Untuk $B=\begin{pmatrix}2&1\\1&2\end{pmatrix}$, normalkan $\mathbf w=(1,1)^T$ terhadap $B$.
25. Untuk matriks $B$ soal 24, periksa apakah $(1,1)^T$ dan $(1,-1)^T$ saling $B$-ortogonal.
26. Buktikan kumpulan vektor bukan nol yang saling $B$-ortogonal dengan $B$ definit positif bebas linear.
27. Untuk $A=\begin{pmatrix}3&2\\2&3\end{pmatrix}$ dan $B=\begin{pmatrix}2&1\\1&2\end{pmatrix}$, tentukan nilai eigen umum dan arah koordinatnya.
28. Untuk $A=\operatorname{diag}(2,3,8)$ dan $B=\operatorname{diag}(2,1,4)$, tentukan tiga nilai eigen umum; tunjukkan rumus berlaku lebih dari dua dimensi.
29. Jika $A,B$ invertibel, jelaskan mengapa nilai eigen umum dari $B^{-1}\mathbf w=\lambda A^{-1}\mathbf w$ adalah kebalikan nilai eigen matriks $BA^{-1}$.
30. Buktikan hasil bagi Rayleigh umum berada di antara dua nilai eigen ekstrem.
31. Jika $k_1=-4,k_2=2$, hitung $\kappa_n$ pada $\theta=\pi/4$.
32. Jika $k_1=1,k_2=5$, hitung $\kappa_n$ pada $\theta=\pi/3$.
33. Jika $k_1=-3,k_2=3$, tentukan sudut arah asimtotik modulo $\pi$.
34. Jika $k_1=2,k_2=2$, berapa kelengkungan normal pada sembarang sudut? Jenis titik apa ini?
35. Jika $k_1=-1,k_2=7$, dapatkah kelengkungan normal bernilai 9? Jelaskan.
36. Untuk $L=2,M=1,N=3$ serta $E=2,F=0,G=1$, hitung $K$.
37. Hitung $H$ pada soal 36.
38. Jika kedua bentuk dipindahkan oleh perubahan parameter dengan determinan $-3$ dan normal tetap, berapa perubahan masing-masing determinannya? Apakah $K$ berubah?
39. Hitung $K$ grafik $z=2xy$ di asal dan di $(1,0)$.
40. Hitung $K$ grafik $z=x^2+3y^2$ di asal.
41. Hitung kelengkungan utama dan Gaussian bola radius 5 dengan normal keluar.
42. Hitung kelengkungan utama, $K$ dan $H$ silinder radius 4 dengan normal keluar.
43. Hitung kelengkungan utama dan $K$ grafik $z=3x^2-4y^2$ di asal, normal ke atas.
44. Untuk torus $R=5,r=2$, hitung kelengkungan meridian, azimut, dan Gaussian pada $\theta=0$ dengan normal keluar.
45. Hitung besaran yang sama pada $\theta=\pi$ untuk soal 44.
46. Hitung besaran yang sama pada $\theta=\pi/2$ untuk soal 44, dan klasifikasikan titik.
47. Pada torus, jelaskan mengapa $K$ tidak bergantung pada sudut azimut $\varphi$.
48. Berikan contoh permukaan bukan bidang yang memiliki kedua kelengkungan utama nol di satu titik.
49. Berikan dua grafik yang memiliki Hessian sama di asal dengan kelengkungan parabolik, tetapi perilaku tanda berbeda relatif terhadap bidang singgung.
50. Jelaskan bagaimana teorema fungsi invers memungkinkan pemakaian koordinat bidang singgung fisik $(X,Y)$ sebagai koordinat lokal.
51. Jika $k_1<0<k_2$, gunakan Taylor graf lokal untuk menunjukkan adanya titik dekat asal di kedua sisi bidang singgung.
52. Jelaskan mengapa $g(X,Y)=\frac12(k_1X^2+k_2Y^2)+o(X^2+Y^2)$ tidak berarti permukaan adalah kuadrik eksak.
53. Hitung $\kappa_n$ untuk grafik $z=x^2-3y^2$ di asal searah $(1,2)^T$.
54. Untuk permukaan yang bentuk keduanya nol pada sebuah titik, apakah semua kurva pada permukaan mempunyai kelengkungan total nol di titik itu? Jelaskan.
55. Jelaskan apakah tanda $K$ dan tipe eliptik/hiperbolik berubah saat normal dibalik.
56. Apa yang gagal pada rumus kelengkungan normal jika $\sigma(u,v)=(u^2,v,0)$ di $u=0$?
57. Buktikan $K=\det(B^{-1}A)$ dan bahwa produk nilai eigen umum sama dengan $K$.
58. Jika $A=\begin{pmatrix}1&0\\0&2\end{pmatrix}$ dan $B=I$, lalu koordinat diubah dengan $J=\begin{pmatrix}2&1\\0&1\end{pmatrix}$, hitung $\widetilde A,\widetilde B$ serta nilai $K$ sebelum dan sesudah.

## Pembahasan latihan

1. $\sigma_u=(1,0,1)$ dan $\sigma_v=(0,2,1)$. Maka $E=2,F=1,G=5$. Semua turunan kedua nol sehingga $L=M=N=0$.
2. $EG-F^2=\|\sigma_u\times\sigma_v\|^2>0$ karena kedua vektor bebas linear.
3. $f_x=2,f_y=0$, jadi normal ke atas $(-2,0,1)/\sqrt5$.
4. Hessian $\operatorname{diag}(2,4)$ dan $W=\sqrt5$. Maka $A=\operatorname{diag}(2/\sqrt5,4/\sqrt5)$.
5. Gradien nol, $B=I$, $A=\operatorname{diag}(2,4)$.
6. Gradien nol, $B=I$, $A=\begin{pmatrix}0&1\\1&0\end{pmatrix}$.
7. Bentuk kedua di asal $\operatorname{diag}(6,-4)$. Komponen perpindahan normal sampai orde dua $3h_1^2-2h_2^2$.
8. $E,F,G$ tidak berubah; $L,M,N$ seluruhnya berubah tanda.
9. Turunan campuran sama jika turunan kedua kontinu pada lingkungan. Regularitas hanya menjamin rank turunan pertama dua, tidak menjamin eksistensi atau kontinuitas orde dua.
10. Gradien $(2,0)$, $W=\sqrt5$, sehingga $A=(2/\sqrt5)I$ dan $B=\operatorname{diag}(5,1)$.
11. Pembilang $2/\sqrt5$, penyebut 5, hasil $2/(5\sqrt5)$.
12. Pembilang $2/\sqrt5$, penyebut 1, hasil $2/\sqrt5$.
13. Pembilang $4/\sqrt5$, penyebut 6, hasil $2/(3\sqrt5)$.
14. Pembilang dan penyebut sama-sama kuadratik homogen, sehingga penggantian $\mathbf w$ menjadi $c\mathbf w$ mengalikan keduanya dengan $c^2$, yang membatalkan.
15. Kelengkungan kurva $1/3$. Kelengkungan normal nol karena vektor kelengkungan sepenuhnya berada pada bidang tangen.
16. $f'=f''=0$, $g'=1,g''=0$. Hasil $L=M=0,N=R$ untuk normal masuk dari urutan parameter tersebut.
17. $f'=-\sin(u/R)$, $g'=\cos(u/R)$, $f''=-\cos(u/R)/R$, $g''=-\sin(u/R)/R$. Maka $L=(\sin^2+\cos^2)/R=1/R$, $M=0$, $N=R\cos^2(u/R)$. Normal masuk.
18. Kedua suku adalah kelipatan vektor basis bidang tangen, yang masing-masing ortogonal terhadap normal. Proyeksi normal nol.
19. Matriks diagonal memberi nilai $-3/3=-1$ dan $8/4=2$.
20. Arah ternormalisasi $(1/\sqrt3,0)^T$ dan $(0,1/2)^T$.
21. $B^{-1}A=\begin{pmatrix}2&1/2\\1&2\end{pmatrix}$. Entri luar diagonal berbeda, sehingga tidak simetris Euclidean.
22. Persamaan $(4-2k)(2-k)-1=0$ adalah $2(2-k)^2-1=0$. Nilai $2\pm1/\sqrt2$.
23. Untuk setiap arah bukan nol, rasio $3\mathbf w^TB\mathbf w/(\mathbf w^TB\mathbf w)=3$. Kedua nilai eigen sama dengan tiga.
24. $\mathbf w^TB\mathbf w=6$. Vektor hasil $(1,1)^T/\sqrt6$.
25. $B(1,1)^T=(3,3)^T$, hasil kali titik dengan $(1,-1)$ nol, sehingga ortogonal terhadap $B$.
26. Jika $\sum c_i\mathbf w_i=0$, kalikan dari kiri dengan $\mathbf w_j^TB$. Semua suku silang hilang dan $c_j\mathbf w_j^TB\mathbf w_j=0$. Definit positif memberi faktor kedua positif, sehingga $c_j=0$ untuk setiap $j$.
27. Pada $(1,1)$, $A\mathbf w=5\mathbf w$, $B\mathbf w=3\mathbf w$, sehingga $k=5/3$. Pada $(1,-1)$, $A\mathbf w=\mathbf w$, $B\mathbf w=\mathbf w$, sehingga $k=1$. Dua arah bebas linear memberi kedua nilai.
28. Nilai diagonal umum $2/2=1$, $3/1=3$, $8/4=2$. Ketiga vektor basis koordinat adalah eigen umum. Transformasi ke matriks simetris tetap sah untuk ukuran tiga.
29. Kalikan persamaan eigen umum dengan $A$: $AB^{-1}\mathbf w=\lambda\mathbf w$. Matriks $AB^{-1}$ adalah invers dari $BA^{-1}$. Karena $A,B$ invertibel, semua eigen bukan nol dan nilai eigen matriks invers adalah kebalikannya.
30. Pakai basis eigen $B$-ortonormal. Rasio menjadi $(k_1c_1^2+k_2c_2^2)/(c_1^2+c_2^2)$. Ia rata-rata berbobot nonnegatif dari $k_1,k_2$, dengan total bobot satu.
31. $-4/2+2/2=-1$.
32. $1(1/4)+5(3/4)=4$.
33. $-3\cos^2\theta+3\sin^2\theta=0$, yaitu $\theta=\pi/4$ atau $3\pi/4$ modulo $\pi$.
34. Selalu 2. Titik umbilic karena semua arah tangen menghasilkan nilai sama.
35. Tidak. Rumus Euler membatasi kelengkungan normal antara -1 dan 7.
36. $(LN-M^2)/(EG-F^2)=(6-1)/2=5/2$.
37. $(LG-2MF+NE)/(2(EG-F^2))=(2+6)/4=2$.
38. Kedua determinan masing-masing dikalikan $(-3)^2=9$. Rasio tidak berubah, sehingga $K$ tetap.
39. Hessian mempunyai determinan $-4$, gradien $(2y,2x)$. Di asal $K=-4$. Pada $(1,0)$ penyebut $(1+4)^2=25$, hasil $-4/25$.
40. Hessian $\operatorname{diag}(2,6)$, gradien nol, $K=12$.
41. Kedua kelengkungan $-1/5$; $K=1/25$.
42. Kelengkungan utama $-1/4,0$; $K=0$, $H=-1/8$.
43. Hessian $\operatorname{diag}(6,-8)$; kelengkungan utama $-8,6$ dan $K=-48$.
44. $\cos0=1$, $d=7$. Kelengkungan meridian $-1/2$, azimut $-1/7$, $K=1/14$.
45. $\cos\pi=-1$, $d=3$. Kelengkungan meridian $-1/2$, azimut $1/3$, $K=-1/6$.
46. $\cos(\pi/2)=0$, meridian $-1/2$, azimut nol, $K=0$. Titik parabolik.
47. Koefisien bentuk pertama dan kedua ditentukan oleh $\theta$ saja pada torus rotasi; produk kelengkungan utama juga hanya bergantung pada $\theta$.
48. Grafik $z=x^4+y^4$ memiliki gradien dan Hessian nol di asal, tetapi bukan bidang.
49. $z=x^4+y^2$ dan $z=-x^4+y^2$ memiliki Hessian $\operatorname{diag}(0,2)$ di asal. Yang pertama tidak negatif di seluruh bidang, yang kedua memiliki nilai positif dan negatif di sekitar asal.
50. Proyeksi koordinat ke basis ortonormal bidang singgung memiliki Jacobian invertibel pada parameter reguler karena vektor basis parameter bebas linear. Teorema fungsi invers memberi invers mulus lokal, sehingga koordinat proyeksi menjadi koordinat fisik yang sah.
51. Taylor memberi $g(X,0)=k_1X^2/2+o(X^2)<0$ untuk $X\ne0$ cukup kecil, dan $g(0,Y)=k_2Y^2/2+o(Y^2)>0$ untuk $Y\ne0$ cukup kecil. Keduanya berada di sisi berbeda.
52. Suku sisa orde lebih tinggi dapat tidak nol. Misalnya $g(X,Y)=X^2+Y^2+X^3$ memiliki bagian kuadrat yang sama dengan paraboloid, tetapi berbeda pada bagian kubik.
53. Di asal, $B=I$ dan $A=\operatorname{diag}(2,-6)$. Rasio $(2-6(4))/(1+4)=-22/5$.
54. Tidak. Bentuk kedua nol hanya memaksa komponen kelengkungan normal nol di titik itu. Kurva pada bidang dapat tetap melengkung secara tangen, seperti lingkaran.
55. Tidak. Masing-masing kelengkungan bertanda berubah tanda, tetapi produk $K$ tetap sama, sehingga tipe berdasarkan tanda Gaussian tetap.
56. Pada $u=0$, $\sigma_u=0$, sehingga rank turun, normal dari hasil kali silang tidak terdefinisi, dan $B$ bukan definit positif. Rasio kelengkungan normal tidak dapat dipakai langsung pada parameter singular tersebut.
57. Nilai eigen umum menyelesaikan $A\mathbf w=kB\mathbf w$, ekuivalen dengan masalah eigen untuk $B^{-1}A$. Jadi hasil kali nilai eigen adalah determinannya, sama dengan $\det A/\det B=(LN-M^2)/(EG-F^2)=K$.
58. $\widetilde A=J^TAJ=\begin{pmatrix}4&2\\2&3\end{pmatrix}$ dan $\widetilde B=J^TBJ=\begin{pmatrix}4&2\\2&2\end{pmatrix}$. Determinan masing-masing 8 dan 4, sehingga $K=2$, sama dengan rasio awal $\det A/\det I=2$.

## Evaluasi mandiri

Setiap soal bernilai empat poin. Nyatakan orientasi normal, serta perbedaan koordinat parameter dengan vektor tangen fisik.

1. Untuk grafik $z=2x^2+y^2$, hitung $A,B$ di $(0,1)$ dengan normal ke atas, dan kelengkungan normal pada kedua arah parameter koordinat.
2. Buktikan bahwa komponen normal percepatan kurva pada permukaan tidak bergantung pada turunan kedua parameternya. Turunkan rasio kelengkungan normal.
3. Untuk $A=\begin{pmatrix}3&1\\1&1\end{pmatrix}$ dan $B=\operatorname{diag}(3,1)$, hitung $B^{-1}A$, nilai eigen umumnya, dan jelaskan mengapa hasilnya real meskipun $B^{-1}A$ tidak simetris Euclidean.
4. Buktikan ortogonalitas fisik arah utama serta rumus Euler menggunakan basis eigen umum $B$-ortonormal, termasuk kasus nilai eigen berulang.
5. Untuk $k_1=-2,k_2=8$, tentukan $K$, $H$, jenis titik dan semua sudut arah asimtotik modulo $\pi$.
6. Hitung $K$ grafik $z=x^2-2y^2$ pada $(1,0)$ dengan rumus grafik. Jelaskan tanda geometrisnya.
7. Turunkan kelengkungan utama bola radius $R$ dari identitas $\sigma\cdot\sigma=R^2$ dengan normal keluar, lalu tentukan $K$.
8. Untuk torus $R=7,r=3$, hitung dua kelengkungan meridian dan azimut serta $K$ pada $\theta=0$, $\pi$, dan $\pi/2$.
9. Buktikan invariansi Gaussian di bawah reparameterisasi reguler melalui transformasi kedua matriks bentuk fundamental.
10. Buktikan pendekatan grafik lokal terhadap bidang singgung menggunakan teorema fungsi invers dan Taylor; jelaskan perbedaan kesimpulan eliptik, hiperbolik, parabolik dan datar.

## Pembahasan evaluasi

**1.** Di $(0,1)$, gradien $(0,2)$, sehingga $W=\sqrt5$, Hessian $\operatorname{diag}(4,2)$.

```math
A=\begin{pmatrix}4/\sqrt5&0\\0&2/\sqrt5\end{pmatrix},
\qquad B=\begin{pmatrix}1&0\\0&5\end{pmatrix}.
```

Untuk arah $(1,0)$, rasio $4/\sqrt5$. Untuk $(0,1)$, rasio $2/(5\sqrt5)$. Kedua arah merupakan arah utama karena kedua matriks diagonal.

**2.** Dari $\gamma=\sigma(u(t),v(t))$, percepatan terdiri dari suku $\sigma_{uu}u'^2+2\sigma_{uv}u'v'+\sigma_{vv}v'^2$ dan suku $\sigma_u u''+\sigma_v v''$. Dua suku terakhir berada pada bidang tangen sehingga hasil kali titik dengan normal nol. Maka $\gamma''\cdot\mathbf n=\mathbf w^TA\mathbf w$ dengan $\mathbf w=(u',v')^T$. Hubungan percepatan parameter biasa dengan panjang busur memberi $\kappa_n=(\gamma''\cdot\mathbf n)/\|\gamma'\|^2$. Karena $\|\gamma'\|^2=\mathbf w^TB\mathbf w$, hasilnya

```math
\kappa_n=\frac{\mathbf w^TA\mathbf w}{\mathbf w^TB\mathbf w}.
```

**3.** $B^{-1}A=\begin{pmatrix}1&1/3\\1&1\end{pmatrix}$, tidak simetris. Persamaan determinan $A-kB$ adalah $3(1-k)^2-1=0$, sehingga nilai eigen umum $1\pm1/\sqrt3$. Keduanya real karena $B$ definit positif membuat $B^{-1}A$ serupa dengan matriks simetris $B^{-1/2}AB^{-1/2}$.

**4.** Pilih eigen umum $\mathbf w_i$ dengan $\mathbf w_i^TB\mathbf w_j=\delta_{ij}$. Arah fisik $\mathbf t_i=\xi_i\sigma_u+\eta_i\sigma_v$ memenuhi $\mathbf t_i\cdot\mathbf t_j=\mathbf w_i^TB\mathbf w_j$. Jadi mereka ortonormal. Setiap arah satuan $\mathbf t=\cos\theta\,\mathbf t_1+\sin\theta\,\mathbf t_2$ memiliki koordinat $\mathbf w=\cos\theta\,\mathbf w_1+\sin\theta\,\mathbf w_2$. Pembilang rasio bentuk kuadratik menjadi $k_1\cos^2\theta+k_2\sin^2\theta$, penyebut satu. Jika nilai eigen sama, $A=kB$ dan rasio konstan $k$; sembarang basis $B$-ortonormal memberi rumus sama.

**5.** $K=(-2)(8)=-16$, $H=(-2+8)/2=3$. Titik hiperbolik. Kelengkungan normal nol jika $-2\cos^2\theta+8\sin^2\theta=0$, sehingga $\tan^2\theta=1/4$. Sudut modulo $\pi$ adalah $\theta=\arctan(1/2)$ atau $\theta=-\arctan(1/2)$.

**6.** Hessian $\operatorname{diag}(2,-4)$, gradien pada $(1,0)$ ialah $(2,0)$. Rumus grafik memberi

```math
K=\frac{-8}{(1+4)^2}=-\frac8{25}.
```

Tanda negatif menunjukkan kelengkungan utama berbeda tanda; titik hiperbolik, sehingga pendekatan kuadrat terhadap bidang singgung memiliki arah melengkung pada kedua sisi.

**7.** Dari $\sigma\cdot\sigma=R^2$, turunan pertama memberikan $\sigma_u\cdot\sigma=\sigma_v\cdot\sigma=0$. Turunkan terhadap $u,v$ lagi: $\sigma_{uu}\cdot\sigma=-E$, $\sigma_{uv}\cdot\sigma=-F$, dan $\sigma_{vv}\cdot\sigma=-G$. Normal keluar $\mathbf n=\sigma/R$, maka $A=-B/R$. Semua nilai eigen umum sama $-1/R$, sehingga $K=1/R^2$.

**8.** Kelengkungan meridian selalu $-1/3$. Pada $\theta=0$, $d=10$ dan azimut $-1/10$, sehingga $K=1/30$. Pada $\theta=\pi$, $d=4$, azimut $1/4$, sehingga $K=-1/12$. Pada $\theta=\pi/2$, azimut nol dan $K=0$. Tipe berturut-turut eliptik, hiperbolik, dan parabolik.

**9.** Perubahan koordinat dengan Jacobian invertibel $J$ memberi $\widetilde B=J^TBJ$. Dalam turunan kedua permukaan baru, suku yang berasal dari turunan kedua perubahan parameter dikalikan turunan pertama permukaan lama; suku itu berada dalam bidang tangen dan hilang dalam proyeksi normal. Maka untuk normal tetap $\widetilde A=J^TAJ$. Oleh aturan determinan,

```math
\frac{\det\widetilde A}{\det\widetilde B}=
\frac{(\det J)^2\det A}{(\det J)^2\det B}
=\frac{\det A}{\det B}=K.
```

Jika normal dibalik, kedua nilai eigen bertanda balik dan produk tetap.

**10.** Di titik reguler, pilih basis ortonormal fisik arah utama $\mathbf t_1,\mathbf t_2$ dan normal $\mathbf n$. Pemetaan parameter menuju dua proyeksi posisi pada $\mathbf t_1,\mathbf t_2$ memiliki turunan invertibel karena kedua basis parameter bebas linear. Teorema fungsi invers memberi koordinat lokal $(X,Y)$ yang sah. Dalam koordinat itu permukaan berupa $Z=g(X,Y)$, gradien di asal nol dan Hessian diagonal dengan nilai $k_1,k_2$.

```math
g(X,Y)=\frac12(k_1X^2+k_2Y^2)+o(X^2+Y^2).
```

Bila $K>0$, bentuk kuadrat definit, sehingga lokal satu sisi bidang singgung. Bila $K<0$, ada arah di kedua sisi. Bila satu kelengkungan nol, bentuk semidefinit dan suku lebih tinggi dapat menentukan tanda pada arah nol. Bila keduanya nol, bentuk kuadrat nol, tetapi suku orde tinggi masih dapat membuat permukaan bukan bidang.

### Kriteria penguasaan

Target minimal $32/40$. Bila soal 1–4 belum dikuasai, periksa kembali peran kedua matriks bentuk fundamental dan ortogonalitas terhadap $B$. Bila soal 5–10 masih keliru, ulangi perbedaan tanda kelengkungan utama, invariansi Gaussian, serta pendekatan kuadratik yang tidak eksak.

## Referensi dan audit cakupan

R5b Philip Korman, *Lectures on Linear Algebra and its Applications*, revisi 20 Agustus 2023, §7.5 hlm. 284–291 dan §7.6 hlm. 291–296. Sumber resmi: https://homepages.uc.edu/~kormanp/Text1.pdf. Cakupan mencakup bentuk fundamental kedua, proyeksi percepatan normal, hasil bagi Rayleigh umum, pasangan eigen umum, ortogonalitas, kelengkungan utama, klasifikasi lokal dan torus. Prasyarat dari bentuk fundamental pertama dan Jacobian telah dibahas pada bagian sebelumnya.

Dua ketelitian penting diperjelas dibandingkan pembacaan singkat sumber: $B^{-1}A$ pada hlm. 288 bukan otomatis simetris Euclidean, tetapi self-adjoint dalam hasil kali dalam $B$ dan serupa dengan matriks simetris; dan gambaran kuadrik lokal pada hlm. 294–295 merupakan pendekatan orde dua, bukan kesamaan eksak. Normal masuk pada contoh sumber dibedakan dari konvensi normal keluar yang digunakan di sini. Seluruh latihan disusun baru.
