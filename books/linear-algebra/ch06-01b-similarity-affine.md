# Bab 6.1 B — Similaritas matriks, transformasi geometri dan koordinat homogen

Satu transformasi dapat mempunyai banyak matriks representasi. Untuk memahami perbedaan tersebut, kita harus memisahkan vektor geometris, koordinat vektor terhadap suatu basis, dan aturan yang mengubah vektor itu.

Bab ini menghubungkan teori koordinat dengan translasi, rotasi, refleksi dan proyeksi. Koordinat homogen kemudian diturunkan sebagai cara representasi matematis transformasi affine, bukan sebagai resep dari suatu perangkat lunak.

## 6. Similaritas: transformasi yang sama dalam basis yang berbeda

### Basis dan matriks koordinat

Misalkan $\mathcal B=(b_1,\ldots,b_n)$ adalah basis berurutan dari $\mathbb R^n$. Definisikan matriks

```math
P_{\mathcal B}=[\,b_1\ \cdots\ b_n\,],
```

dengan kolom ditulis dalam koordinat standar.

Untuk vektor geometris $x$, koordinat terhadap basis $\mathcal B$ ditulis $[x]_{\mathcal B}$. Definisi koordinat memberi

```math
x=P_{\mathcal B}[x]_{\mathcal B},
\qquad [x]_{\mathcal B}=P_{\mathcal B}^{-1}x.
```

Matriks $P_{\mathcal B}$ invertibel karena kolom-kolomnya basis. Vektor $x$ tidak berubah ketika kita mengganti cara mendeskripsikannya.

Misalkan $\mathcal C$ adalah basis lain. Maka

```math
[x]_{\mathcal C}
=P_{\mathcal C}^{-1}P_{\mathcal B}[x]_{\mathcal B}.
```

Arah transformasi koordinat penting: matriks kolom $\mathcal B$ mengubah koordinat $\mathcal B$ menjadi standar, sedangkan invers matriks kolom $\mathcal C$ mengubah standar menjadi koordinat $\mathcal C$.

### Matriks transformasi antara dua ruang

Ambil transformasi linear $T:\mathbb R^n\to\mathbb R^m$ dengan matriks standar $A$. Pilih basis $\mathcal B$ pada domain dan $\mathcal C$ pada kodomain. Definisikan

```math
[T]_{\mathcal C\leftarrow\mathcal B}
=P_{\mathcal C}^{-1}AP_{\mathcal B}.
```

Hubungan ini berasal dari perhitungan

```math
[T(x)]_{\mathcal C}
=P_{\mathcal C}^{-1}T(x)
=P_{\mathcal C}^{-1}AP_{\mathcal B}[x]_{\mathcal B}.
```

Kolom ke-$j$ matriks baru adalah $[T(b_j)]_{\mathcal C}$, yaitu koordinat hasil transformasi vektor basis domain terhadap basis kodomain.

Jika hanya basis domain diganti sedangkan kodomain tetap basis standar, matriks baru $AP_{\mathcal B}$. Ini representasi yang sah tetapi **bukan** similaritas dalam arti dua matriks persegi untuk transformasi pada basis sama bagi input dan output.

### Transformasi pada ruang yang sama

Untuk $T:\mathbb R^n\to\mathbb R^n$, gunakan basis $\mathcal B$ yang sama untuk input dan output:

```math
B=P_{\mathcal B}^{-1}AP_{\mathcal B}.
```

Dua matriks persegi disebut similar (*similar*) jika terdapat matriks invertibel $P$ sehingga $B=P^{-1}AP$. Kata similarity berasal dari Latin *similis*, serupa. Dalam aljabar linear artinya bukan sekadar kemiripan bentuk atau kesamaan sebagian entri, melainkan hubungan konjugasi tersebut.

Similaritas adalah relasi ekuivalensi:

- refleksif: $A=I^{-1}AI$;
- simetris: jika $B=P^{-1}AP$, maka $A=PBP^{-1}$;
- transitif: jika $C=Q^{-1}BQ$, maka $C=(PQ)^{-1}A(PQ)$.

Dua matriks similar dapat mewakili transformasi geometris yang sama dalam basis berbeda.

### Contoh basis nonstandar

Ambil transformasi $T(x_1,x_2)=(2x_1,3x_2)$ dengan matriks standar $A=\operatorname{diag}(2,3)$.

Pilih basis $b_1=(1,1)$, $b_2=(1,0)$. Maka

```math
P=\begin{bmatrix}1&1\\1&0\end{bmatrix},
\qquad P^{-1}=\begin{bmatrix}0&1\\1&-1\end{bmatrix}.
```

Diperoleh

```math
B=P^{-1}AP=\begin{bmatrix}3&0\\-1&2\end{bmatrix}.
```

Periksa pertama dengan geometri. $T(b_1)=(2,3)=3b_1-b_2$, sehingga kolom pertama $B$ adalah $(3,-1)^T$. $T(b_2)=(2,0)=2b_2$, sehingga kolom kedua $(0,2)^T$.

Ambil $x=(4,1)$ standar. Koordinat basis baru $[x]_{\mathcal B}=(1,3)^T$. Hasil transformasi melalui $B$:

```math
[T(x)]_{\mathcal B}=B(1,3)^T=(3,5)^T.
```

Kembalikan koordinat tersebut ke standar: $3b_1+5b_2=(8,3)$, tepat sama dengan $Ax$.

### Invarian similaritas

Invarian adalah sifat yang tidak berubah ketika representasi tertentu diganti. Dalam similaritas, beberapa invarian penting adalah rank, trace, determinan, dan polinomial karakteristik.

**Rank.** Jika $B=P^{-1}AP$ dengan $P$ invertibel, himpunan citra $AP$ sama dengan citra $A$ karena $P$ mencapai seluruh $\mathbb R^n$. Jadi

```math
\operatorname{im}B=P^{-1}(\operatorname{im}A).
```

Pemetaan invertibel mempertahankan independensi linear dan dimensi. Maka $\operatorname{rank}B=\operatorname{rank}A$. Lebih jauh, $\ker B=P^{-1}(\ker A)$.

**Trace.** Trace atau jejak matriks persegi adalah jumlah entri diagonalnya:

```math
\operatorname{tr}A=\sum_{i=1}^n a_{ii}.
```

Untuk $U$ berukuran $m\times n$ dan $V$ berukuran $n\times m$, perkalian $UV$ dan $VU$ sama-sama persegi, meskipun ukurannya mungkin berbeda. Dengan menjumlahkan entri diagonal,

```math
\operatorname{tr}(UV)=\sum_{i=1}^m\sum_{j=1}^n u_{ij}v_{ji}
=\sum_{j=1}^n\sum_{i=1}^m v_{ji}u_{ij}
=\operatorname{tr}(VU).
```

Faktor-faktor skalar komutatif dan penjumlahan berhingga dapat diurutkan ulang. Akibatnya

```math
\operatorname{tr}(P^{-1}AP)
=\operatorname{tr}(AP P^{-1})=\operatorname{tr}A.
```

Perhatikan trace hasil kali dapat diputar secara siklis, tetapi tidak boleh secara sembarangan menukar posisi faktor. Matriks sendiri juga tidak mesti komutatif.

Contoh akibat langsung: persamaan $AB-BA=I_n$ tidak mempunyai solusi real untuk $n\ge1$, karena trace ruas kiri nol dan trace ruas kanan $n$.

Jika $A$ invertibel, persamaan $AB-BA=A$ juga mustahil: kalikan dari kiri dengan $A^{-1}$ untuk memperoleh $B-A^{-1}BA=I_n$. Trace ruas kiri nol karena similaritas, kontradiksi.

**Determinan.** Dari sifat hasil kali,

```math
\det(P^{-1}AP)=\det(P^{-1})\det A\det P
=\det A.
```

**Polinomial karakteristik.** Menggunakan $P^{-1}P=I$,

```math
\det(B-\lambda I)
=\det[P^{-1}(A-\lambda I)P]
=\det(A-\lambda I).
```

Jadi similaritas mempertahankan eigenvalue beserta multiplisitas aljabarnya, di atas medan yang sesuai. Jika matriks real mempunyai eigenvalue kompleks, kesamaan polinomial tetap berlaku. Kita tidak menyimpulkan bahwa semua akar polinomial harus real.

Eigenvektor berganti koordinat: jika $Au=\lambda u$, letakkan $w=P^{-1}u$. Maka $Bw=\lambda w$, dan $w\ne0$ karena $P$ invertibel. Sebaliknya, eigenvektor $w$ dari $B$ dipetakan menjadi $Pw$ untuk $A$.

### Invarian bukan karakterisasi lengkap

Periksa

```math
A=\begin{bmatrix}1&0\\0&1\end{bmatrix},
\qquad B=\begin{bmatrix}1&1\\0&1\end{bmatrix}.
```

Keduanya mempunyai rank 2, trace 2, determinan 1 dan polinomial karakteristik $(1-\lambda)^2$. Namun mereka tidak similar: setiap $P^{-1}IP=I$, tidak mungkin sama dengan $B$ yang bukan identitas.

Ini contoh penting bahwa daftar invarian berguna untuk menyangkal similaritas, tetapi kesamaan beberapa invarian belum tentu membuktikan similaritas.

### Koreksi pertukaran basis pada rotasi

Untuk rotasi standar

```math
R_\theta=\begin{bmatrix}c&-s\\s&c\end{bmatrix},
\quad c=\cos\theta,\quad s=\sin\theta,
```

pertukarkan basis standar menjadi $(e_2,e_1)$. Matriks perubahan basis $P=\begin{bmatrix}0&1\\1&0\end{bmatrix}$ dan $P^{-1}=P$.

Jika hanya basis masukan ditukar, matriks $R_\theta P=\begin{bmatrix}-s&c\\c&s\end{bmatrix}$. Jika basis masukan **dan keluaran** ditukar, representasi dalam satu basis baru adalah

```math
P^{-1}R_\theta P=
\begin{bmatrix}c&s\\-s&c\end{bmatrix}.
```

Keduanya berbeda makna. Pada hlm. 157 sumber Korman, susunan kolom hasil transformasi memberikan matriks untuk basis masukan baru dengan keluaran masih standar; jika dimaksudkan kedua sisi memakai basis baru yang sama, faktor $P^{-1}$ di depan harus disertakan.

Sebagai jembatan ke diagonalization, andaikan sebuah transformasi memiliki basis yang setiap vektornya dipetakan ke kelipatan dirinya. Dalam basis itu, setiap kolom matriks hanya mempunyai satu entri yang mungkin bukan nol, yaitu kelipatan pada diagonal. Inilah hubungan antara eigenbasis dan matriks diagonal, yang akan dikembangkan pada unit eigenvalue berikutnya.

## 7. Dilatasi, refleksi, rotasi, proyeksi, dan urutan komposisi

### Definisi linearitas

Transformasi adalah fungsi yang memetakan setiap input ke tepat satu output. Sebuah transformasi $T$ antara ruang vektor disebut linear jika

```math
T(u+v)=T(u)+T(v),\qquad T(cu)=cT(u)
```

untuk semua input dan semua skalar $c$. Sifat pertama disebut aditif dan sifat kedua homogen.

Dengan mengambil $c=0$, setiap transformasi linear memenuhi $T(0)=0$. Kebalikannya tidak selalu benar. Contoh $T(x,y)=(x^2,y)$ memenuhi $T(0)=0$, tetapi $T(2,0)=(4,0)$ bukan $2T(1,0)=(2,0)$.

Setiap matriks $A$ berukuran $m\times n$ menentukan transformasi linear $T(x)=Ax$ dari $\mathbb R^n$ ke $\mathbb R^m$.

Sebaliknya setiap transformasi linear dalam ruang koordinat berdimensi berhingga mempunyai matriks unik dalam basis yang ditentukan, karena gambar vektor basis menentukan semua gambar melalui linearitas.

### Dilatasi terhadap titik asal

Dilatasi (*dilation*, perluasan atau penyusutan) dengan faktor $k$ terhadap asal dinyatakan $T(x)=kx$. Matriksnya $kI$.

Untuk $k\gt 0$, arah vektor bukan nol dipertahankan. Untuk $k\lt 0$, arah dibalik sekaligus panjang dikalikan $|k|$. Jika $k=0$, semua vektor dipetakan ke nol. Hasil kali skalar ini linear untuk setiap $k$ real.

Di beberapa konteks geometri, istilah dilatasi disediakan hanya untuk faktor positif; faktor negatif kemudian dipahami sebagai dilatasi positif dikomposisikan dengan pencerminan terhadap asal. Struktur aljabarnya tetap sama.

Panjang dikalikan $|k|$, dan untuk ruang $\mathbb R^n$, determinannya $k^n$. Jika $k\ne0$, transformasi invertibel dengan invers $(1/k)I$.

Ada juga skala yang berbeda menurut sumbu, misalnya $\operatorname{diag}(2,1/2,3)$ di ruang. Panjang vektor tidak semuanya dikalikan faktor yang sama, sehingga transformasi ini bukan dilatasi seragam. Ia tetap linear.

### Refleksi melalui subruang koordinat

Refleksi berarti pencerminan. Pada bidang, pencerminan terhadap sumbu horizontal:

```math
F_x=\begin{bmatrix}1&0\\0&-1\end{bmatrix},
\qquad F_x(x,y)=(x,-y).
```

Pencerminan terhadap sumbu vertikal:

```math
F_y=\begin{bmatrix}-1&0\\0&1\end{bmatrix}.
```

Di ruang, pencerminan terhadap bidang $xz$ punya matriks $\operatorname{diag}(1,-1,1)$. Titik-titik pada bidang tetap; komponen normal berubah tanda.

Pencerminan terhadap asal adalah $-I$. Pada bidang, ia juga rotasi sudut $\pi$. Namun dalam tiga dimensi $-I_3$ mempunyai determinan -1 dan bukan rotasi proper di sekitar suatu sumbu.

### Rotasi bidang melalui gambar basis

Rotasi berlawanan arah jarum jam sebesar sudut $\theta$ terhadap asal memetakan

```math
e_1\mapsto(\cos\theta,\sin\theta),\qquad
e_2\mapsto(-\sin\theta,\cos\theta).
```

Rotasi yang memetakan vektor dengan rumus tersebut linear. Matriksnya

```math
R_\theta=\begin{bmatrix}\cos\theta&-\sin\theta\\
\sin\theta&\cos\theta\end{bmatrix}.
```

Identitas trigonometri memberikan $R_\theta^TR_\theta=I$ dan $\det R_\theta=1$. Dengan demikian ia mempertahankan panjang, dot product, sudut, dan orientasi. Inversnya $R_{-\theta}$.

Rotasi sudut $90^\circ$ memberi $(x,y)\mapsto(-y,x)$. Tidak perlu mengasumsikan gambar $e_2$ selalu berada di kuadran kedua; hal itu hanya berlaku untuk rentang sudut tertentu. Rumus koordinat tetap berlaku untuk setiap $\theta$.

### Rotasi ruang sekitar sumbu

Rotasi sekitar sumbu $z$ dengan konvensi tangan kanan mempunyai matriks

```math
R_z(\theta)=\begin{bmatrix}
\cos\theta&-\sin\theta&0\\
\sin\theta&\cos\theta&0\\
0&0&1
\end{bmatrix}.
```

Rotasi serupa terhadap sumbu $x$ dan $y$ menggunakan bidang koordinat yang sesuai. Untuk sumbu $x$, bidang $yz$ berputar dari $e_2$ menuju $e_3$. Untuk sumbu $y$, bidang $zx$ berputar dari $e_3$ menuju $e_1$.

Secara umum, untuk sumbu dengan arah unit $n$ melalui asal, dekomposisi $x=x_\parallel+x_\perp$ memberi

```math
x_\parallel=(n\cdot x)n,\qquad x_\perp=x-(n\cdot x)n.
```

Vektor $x_\perp$ dan $n\times x_\perp$ tegak lurus dengan panjang sama. Rotasi pada bidang tegak lurus sumbu adalah kombinasi kosinus dan sinus:

```math
R(x)=x_\parallel+\cos\theta\,x_\perp+
\sin\theta\,(n\times x_\perp).
```

Setiap suku merupakan transformasi linear; komponen paralel tetap dan komponen tegak lurus berotasi. Dengan $n\times x_\perp=n\times x$ kita juga memperoleh

```math
R(x)=\cos\theta\,x+(1-\cos\theta)(n\cdot x)n
+\sin\theta(n\times x).
```

Ini adalah bentuk Rodrigues untuk rotasi sekitar sumbu yang melewati asal. Kita hanya memerlukan hasil kali silang dan dot product yang telah dipelajari.

### Proyeksi ortogonal pada garis

Untuk vektor tetap $a\ne0$, kita ingin bayangan $x$ pada garis $\operatorname{span}(a)$ dengan residu tegak lurus terhadap $a$.

Misalkan $y=ta$. Syarat $(x-ta)\cdot a=0$ memberi

```math
t=\frac{x\cdot a}{a\cdot a}.
```

Maka

```math
P(x)=\frac{a\cdot x}{a\cdot a}a
=\left(\frac{aa^T}{a^Ta}\right)x.
```

Matriks $P=aa^T/(a^Ta)$. Ia tidak memerlukan $a$ satuan; mengganti $a$ dengan kelipatan tak nol tidak mengubah $P$. Untuk $a=0$, rumus tidak terdefinisi. Proyeksi pada subruang nol tetap dapat didefinisikan sebagai peta nol.

Contoh $a=(1,2)^T$, $x=(4,3)^T$. Maka $a^Tx=10$, $a^Ta=5$ dan $P(x)=(2,4)^T$. Residu $x-P(x)=(2,-1)^T$ memiliki dot product nol dengan $a$.

### Komposisi dan urutan

Untuk $T_1(x)=Ax$ dan $T_2(y)=By$, komposisi

```math
(T_2\circ T_1)(x)=B(Ax)=(BA)x.
```

Faktor kanan bekerja lebih dahulu. Kedua transformasi harus mempunyai domain dan kodomain yang cocok.

Misalkan $a=(2,1)$, $F_x$ refleksi horizontal dan $R$ rotasi $90^\circ$. Jika refleksi dulu kemudian rotasi, hasil

```math
RF_xa=R(2,-1)=(1,2).
```

Jika rotasi dulu kemudian refleksi, hasil

```math
F_xRa=F_x(-1,2)=(-1,-2).
```

Berbeda. Matriks transformasi geometris tidak otomatis komutatif.

Secara aljabar,

```math
F_xR_\theta=\begin{bmatrix}c&-s\\-s&-c\end{bmatrix},
\qquad
R_\theta F_x=\begin{bmatrix}c&s\\s&-c\end{bmatrix}.
```

Keduanya refleksi dengan sumbu yang berbeda pada umumnya. Untuk $F_xR_\theta$, garis tetap membentuk sudut $-\theta/2$ dengan horizontal; untuk $R_\theta F_x$, garis tetap membentuk sudut $\theta/2$. Ini dapat dibuktikan dengan mengevaluasi vektor unit pada kedua sudut dan memperhatikan vektor tegak lurusnya berubah tanda.

### Injektif, surjektif, invers, dan informasi yang hilang

Transformasi injektif (*one-to-one*) tidak memetakan dua input berbeda ke output yang sama. Transformasi surjektif (*onto*) mencapai seluruh kodomain.

Untuk $T(x)=Ax$, injektif ekuivalen dengan $\ker A=\{0\}$: jika $T(u)=T(v)$, maka $A(u-v)=0$. Surjektif ekuivalen dengan $\operatorname{rank}A=m$ jika kodomain $\mathbb R^m$.

Rotasi, refleksi dan dilatasi faktor bukan nol pada ruang yang sama memiliki invers. Proyeksi pada garis dalam bidang tidak injektif dan tidak surjektif terhadap seluruh bidang, meskipun surjektif bila kodomain dibatasi hanya garis tersebut. Informasi komponen normal hilang: kita tidak dapat memulihkannya dari hasil proyeksi saja.

Untuk matriks $m\times n$, jika $n\gt m$ peta linear tidak dapat injektif, karena nullity minimal $n-m\gt 0$. Jika $m\gt n$, ia tidak dapat surjektif karena rank maksimal $n\lt m$.

Jika peta linear persegi bijektif (injektif dan surjektif), inversnya linear: untuk $u=T(x),v=T(y)$, berlaku $T^{-1}(u+v)=x+y$ dan $T^{-1}(cu)=cx$. Representasinya adalah invers matriks.

## 8. Idempotensi, dekomposisi citra-kernel, proyeksi miring dan refleksi involutif

### Apa yang disebut proyeksi secara aljabar?

Sebuah transformasi linear $P:V\to V$ disebut proyeksi jika

```math
P^2=P.
```

Sifat ini dikenal sebagai idempotensi, dari Latin *idem* (sama) dan *potens* (berdaya). Menerapkan proyeksi untuk kedua kali tidak mengubah hasil proyeksi pertama.

Untuk proyeksi ortogonal pada garis di bagian 7,

```math
P^2=\frac{aa^Taa^T}{(a^Ta)^2}
=\frac{a(a^Ta)a^T}{(a^Ta)^2}=P.
```

Matriks $P$ tersebut juga simetris: $P^T=P$.

Tetapi persamaan $P^2=P$ tidak menyatakan bahwa proyeksi tersebut ortogonal. Ia hanya menyatakan struktur aljabar peta.

### Teorema dekomposisi langsung

Jika $P^2=P$, maka

```math
V=\operatorname{im}P\oplus\ker P.
```

Simbol $\oplus$ adalah jumlah langsung: setiap $x\in V$ dapat ditulis unik sebagai $u+v$ dengan $u$ dalam subruang pertama dan $v$ dalam subruang kedua.

**Keberadaan.** Definisikan $u=P(x)$ dan $v=x-P(x)$. Tentu $u$ anggota citra $P$. Lalu

```math
P(v)=P(x)-P^2(x)=0,
```

sehingga $v\in\ker P$. Maka $x=u+v$.

**Irisan trivial.** Jika $w$ berada di citra sekaligus kernel, ada $z$ dengan $w=P(z)$. Karena $P(w)=P^2(z)=P(z)=w$, sedangkan dari kernel $P(w)=0$, diperoleh $w=0$.

**Keunikan.** Jika $x=u_1+v_1=u_2+v_2$ adalah dua dekomposisi, maka $u_1-u_2=v_2-v_1$ berada di irisan. Irisan hanya nol, sehingga kedua komponen sama.

Sebaliknya, jika $V=U\oplus W$, definisikan $P(u+w)=u$. Keunikan dekomposisi membuat fungsi terdefinisi dengan baik. Linearitas mengikuti karena penjumlahan dan perkalian skalar mempertahankan kedua subruang. Juga $P^2(u+w)=P(u)=u$, jadi proyeksi. Citra tepat $U$ dan kernel tepat $W$.

Proyeksi merupakan pemisahan vektor menjadi bagian yang dipertahankan dan bagian yang dibuang.

### Proyeksi miring

Jika $U$ dan $W$ tidak saling tegak lurus, proyeksi sepanjang $W$ menuju $U$ disebut proyeksi miring (*oblique projection*).

Contoh di bidang:

```math
P=\begin{bmatrix}1&2\\0&0\end{bmatrix}.
```

Perkalian memberi $P^2=P$, sehingga proyeksi.

Citra adalah sumbu horizontal karena $P(x,y)=(x+2y,0)$. Kernel memenuhi $x+2y=0$, yaitu $\operatorname{span}((-2,1))$. Kernel ini tidak tegak lurus terhadap sumbu horizontal, dan matriks tidak simetris.

Untuk $x=(1,3)^T$, proyeksi $P(x)=(7,0)^T$. Residu $x-P(x)=(-6,3)^T=3(-2,1)^T$ berada pada kernel. Jarak $P(x)$ dari asal bahkan lebih besar daripada jarak $x$ dari asal; proyeksi miring tidak harus memendekkan norma.

Sebaliknya proyeksi ortogonal pada sumbu horizontal memberi $(1,0)^T$.

### Proyeksi ke hiperdatar sepanjang arah yang diberikan

Misalkan $n\ne0$ adalah vektor normal suatu hiperdatar $U=\{x:n^Tx=0\}$. Ambil sebuah arah $d$ dengan $n^Td\ne0$. Kita ingin memproyeksikan sepanjang garis berarah $d$ menuju $U$.

Bentuk $P(x)=x-\alpha d$. Syarat $n^TP(x)=0$ memberi

```math
\alpha=\frac{n^Tx}{n^Td}.
```

Jadi

```math
P=I-\frac{dn^T}{n^Td}.
```

Citranya hiperdatar $U$, karena $n^TP(x)=0$ dan setiap $x\in U$ dipertahankan. Kernelnya garis $\operatorname{span}(d)$, karena jika $P(x)=0$ maka $x$ kelipatan $d$, dan $P(d)=0$.

Jika $d$ sejajar $n$, proyeksi itu ortogonal. Jika $n^Td=0$, arah $d$ terletak dalam hiperdatar sehingga tidak dapat digunakan untuk mencapai hiperdatar dari setiap titik; penyebut nol bukan kelalaian hitung, tetapi menunjukkan konstruksi tidak valid.

### Kriteria simetri bagi proyeksi ortogonal

Pada ruang Euclidean real, proyeksi $P^2=P$ adalah ortogonal tepat jika $P^T=P$.

Jika simetris, untuk $u=Pz$ di citra dan $v$ di kernel,

```math
u\cdot v=(Pz)^Tv=z^TP^Tv=z^TPv=0.
```

Jadi citra tegak lurus kernel. Sebaliknya jika citra dan kernel tegak lurus, dekomposisikan $x=u+v$, $y=u'+v'$. Maka

```math
(Px)\cdot y=u\cdot u'=x\cdot(Py).
```

Ini berlaku untuk semua $x,y$, sehingga $x^T(P^T-P)y=0$ untuk semua $x,y$. Pilih vektor basis standar mendapatkan setiap entri $P^T-P$ nol.

Dengan demikian hanya persamaan $P^2=P$ belum cukup; perlu ortogonalitas atau simetri.

### Refleksi sebagai involusi

Involusi adalah transformasi yang jika diterapkan dua kali menghasilkan identitas: $R^2=I$. Kata ini berhubungan dengan Latin *involutio*, menggulung atau membalik.

Setiap refleksi Euclidean terhadap subruang linear adalah involusi. Jika $P$ proyeksi ortogonal pada subruang tersebut,

```math
R=2P-I.
```

Karena $P^2=P$,

```math
R^2=4P^2-4P+I=I.
```

Pada citra $P$, $Ru=2u-u=u$; pada kernel, $Rv=-v$. Jika proyeksi ortogonal, kedua subruang tegak lurus sehingga refleksi mempertahankan panjang.

Bila $P$ miring, $R=2P-I$ tetap involusi, tetapi tidak mesti isometri. Contoh $P$ miring sebelumnya menghasilkan

```math
R=\begin{bmatrix}1&4\\0&-1\end{bmatrix}.
```

Ia mengubah $(0,1)$ menjadi $(4,-1)$, dengan panjang berubah dari 1 menjadi $\sqrt{17}$. Jadi involusi tidak selalu refleksi Euclidean.

Sebaliknya jika $R^2=I$, definisikan $P=(I+R)/2$. Maka $P^2=P$. Perhatikan

```math
V=\ker(R-I)\oplus\ker(R+I),
```

karena citra $P$ adalah himpunan vektor tetap $R$, sedangkan kernelnya himpunan yang dibalik tanda oleh $R$. Bukti langsung: $R P=(R+I)/2=P$; jika $Rx=x$, maka $Px=x$. Juga $Px=0$ tepat bila $Rx=-x$.

Untuk proyeksi, persamaan eigenvalue memberi $\lambda^2=\lambda$ sehingga hanya 0 atau 1 yang mungkin. Untuk involusi, $\lambda^2=1$ sehingga hanya 1 atau -1. Dekomposisi di atas menjelaskan mengapa kedua jenis peta memiliki basis dari vektor-vektor eigennya tanpa harus menyelesaikan polinomial karakteristik secara eksplisit.

### Rank dan kebebasan

Proyeksi miring dan ortogonal pada subruang yang sama mempunyai rank sama, yaitu dimensi citranya. Kernel mungkin berbeda, demikian pula relasi simetri dan perubahan panjangnya.

Pada ruang berdimensi $n$, jika citra berdimensi $r$, kernel berdimensi $n-r$. Ini adalah rank-nullity; dekomposisi langsung memberi interpretasi yang konkret.

## 9. Transformasi affine dan koordinat homogen dari prinsip dasar

### Translasi bukan transformasi linear

Translasi menggeser setiap titik dengan vektor perpindahan tetap $t$:

```math
F(x)=x+t.
```

Jika $t\ne0$, maka $F(0)=t$, sehingga bukan transformasi linear. Namun selisih antara dua titik tidak berubah: $F(x)-F(y)=x-y$.

Transformasi affine (*affine*, Latin *affinis*, berhubungan atau berdekatan) memiliki bentuk

```math
F(x)=Ax+t.
```

Bagian $A$ disebut bagian linear dan $t$ bagian translasi. Matriks $A$ boleh singular untuk peta affine umum.

Ia mempertahankan kombinasi affine, yaitu kombinasi dengan jumlah koefisien 1. Untuk $\sum_i\alpha_i=1$,

```math
F\left(\sum_i\alpha_i x_i\right)
=A\sum_i\alpha_i x_i+t
=\sum_i\alpha_i(Ax_i+t).
```

Ini menjelaskan pemeliharaan titik tengah, pembagian ruas dalam rasio tetap, dan kolinearitas. Jika arah garis dipetakan menjadi nol, seluruh garis dapat runtuh menjadi titik. Jika $A$ invertibel, garis sejajar berbeda tetap berupa garis sejajar berbeda.

Kebalikannya: bila sebuah fungsi $F$ mempertahankan semua kombinasi affine real, definisikan $t=F(0)$ dan $L(x)=F(x)-t$. Maka $L(0)=0$. Gunakan kombinasi $\alpha x+(1-\alpha)0$ untuk membuktikan $L(\alpha x)=\alpha L(x)$. Gunakan kombinasi $x+y-0$ (koefisien 1,1,-1 yang berjumlah 1) untuk memperoleh $L(x+y)=L(x)+L(y)$. Jadi $L$ linear dan $F=Ax+t$.

### Titik, vektor posisi, dan vektor perpindahan

Sebuah titik $P$ mendapat koordinat setelah kita memilih asal. Vektor posisi $p$ menunjukkan perpindahan dari asal menuju $P$. Untuk dua titik $P,Q$, perpindahan dari $P$ ke $Q$ adalah $q-p$.

Jika kedua titik digeser dengan translasi yang sama, perpindahan tidak berubah. Untuk peta affine $F$,

```math
F(q)-F(p)=A(q-p).
```

Jadi perpindahan mengalami bagian linear saja.

Contoh peta $F(x,y)=(2x+3,y-1)$. Titik $P=(1,2)$ menjadi $(5,1)$, titik $Q=(3,4)$ menjadi $(9,3)$. Perpindahan semula $(2,2)$ menjadi $(4,2)$, bukan $(7,1)$ yang akan muncul jika memperlakukan perpindahan sebagai titik.

### Transformasi terhadap pusat yang tidak berada di asal

Rotasi terhadap pusat $c$ bukan nol mempunyai bentuk

```math
F(x)=c+R_\theta(x-c)
=R_\theta x+(I-R_\theta)c.
```

Ini affine. Langkah pertama menggeser pusat ke asal, langkah kedua menerapkan rotasi, dan langkah ketiga mengembalikan posisi pusat.

Untuk rotasi $90^\circ$ tentang $c=(2,1)$, gunakan

```math
R=\begin{bmatrix}0&-1\\1&0\end{bmatrix},
\qquad (I-R)c=(3,-1).
```

Peta $(x,y)\mapsto(3-y,x-1)$. Titik pusat sendiri tetap: $(2,1)$ menjadi $(2,1)$.

Refleksi terhadap garis affine melalui titik $c$ dengan arah $a\ne0$ dapat ditulis

```math
F(x)=c+(2P_a-I)(x-c),
```

dengan $P_a=aa^T/(a^Ta)$. Dilatasi tentang $c$ dengan faktor $k$ serupa:

```math
F(x)=c+k(x-c)=kx+(1-k)c.
```

Semua bentuk tersebut diturunkan dari translasi ke asal, transformasi linear, dan translasi kembali.

### Koordinat homogen: menambah satu komponen

Istilah homogen di sini berkaitan dengan keseragaman bentuk representasi, bukan sekadar linearitas homogen $T(cx)=cT(x)$ dalam ruang semula.

Kita ingin menulis transformasi affine sebagai satu perkalian matriks. Tambahkan komponen terakhir.

Untuk titik $x\in\mathbb R^n$, gunakan kolom diperluas

```math
\widetilde x=\begin{bmatrix}x\\1\end{bmatrix}.
```

Definisikan matriks homogen affine

```math
H=\begin{bmatrix}
A&t\\
0_{1\times n}&1
\end{bmatrix}.
```

Perkalian memberikan

```math
H\begin{bmatrix}x\\1\end{bmatrix}
=\begin{bmatrix}Ax+t\\1\end{bmatrix}.
```

Ini membuktikan representasi, bukan sekadar menyatakan konvensi.

Untuk perpindahan $v$, gunakan $\widetilde v=(v,0)^T$. Maka

```math
H\begin{bmatrix}v\\0\end{bmatrix}
=\begin{bmatrix}Av\\0\end{bmatrix}.
```

Komponen terakhir membedakan perilaku translasi: $w=1$ untuk titik, $w=0$ untuk perpindahan atau arah. Secara khusus selisih dua titik diperluas $(q,1)^T-(p,1)^T=(q-p,0)^T$.

Representasi ini bekerja dalam ruang homogen $\mathbb R^{n+1}$ yang linear, walaupun peta asli affine pada $\mathbb R^n$.

### Normalisasi komponen terakhir

Untuk sembarang $w\ne0$, kolom $(u,w)^T$ dapat mewakili titik $x=u/w$. Mengalikan seluruh kolom dengan konstanta tak nol tidak mengubah titik yang diwakili. Bukti:

```math
\frac{\gamma u}{\gamma w}=\frac uw,\quad \gamma\ne0.
```

Transformasi homogen affine mempertahankan komponen terakhir:

```math
H\begin{bmatrix}u\\w\end{bmatrix}
=\begin{bmatrix}Au+tw\\w\end{bmatrix}.
```

Jika $w\ne0$, normalisasi keluaran memberi $A(u/w)+t$. Jika $w=0$, kita tidak membagi dengan nol; kolom tersebut merepresentasikan perpindahan dalam konvensi affine kita.

Vektor diperluas nol $(0,0)^T$ sah sebagai perpindahan nol, tetapi bukan koordinat homogen sebuah titik biasa. Dalam geometri projective, kelas arah nonnol dengan $w=0$ mempunyai interpretasi tambahan; teori itu tidak dikembangkan di sini.

### Contoh dua dimensi dan tiga dimensi

Peta bidang $F(x,y)=(2x+3,y-1)$ direpresentasikan

```math
H=\begin{bmatrix}2&0&3\\0&1&-1\\0&0&1\end{bmatrix}.
```

Titik $(1,2,1)^T$ dipetakan ke $(5,1,1)^T$. Perpindahan $(1,2,0)^T$ dipetakan ke $(2,2,0)^T$.

Di ruang tiga dimensi, translasi $(1,-2,3)$ setelah rotasi sebesar $90^\circ$ sekitar sumbu $z$ direpresentasikan

```math
H=\begin{bmatrix}
0&-1&0&1\\
1&0&0&-2\\
0&0&1&3\\
0&0&0&1
\end{bmatrix}.
```

Titik $(2,1,-1)$ diputar menjadi $(-1,2,-1)$, lalu digeser menjadi $(0,0,2)$. Perkalian $H(2,1,-1,1)^T$ memberikan hasil diperluas $(0,0,2,1)^T$.

Sebaliknya vektor perpindahan $(2,1,-1)$ menghasilkan $(-1,2,-1)$ setelah transformasi, tanpa translasi.

### Komposisi affine

Misalkan $F_1(x)=A_1x+t_1$ dan $F_2(x)=A_2x+t_2$. Komposisinya

```math
F_2(F_1(x))=A_2A_1x+A_2t_1+t_2.
```

Jadi bukan hanya menjumlahkan kedua translasi. Translasi pertama ikut dipengaruhi bagian linear transformasi kedua.

Perkalian matriks homogen memberi

```math
\begin{bmatrix}A_2&t_2\\0&1\end{bmatrix}
\begin{bmatrix}A_1&t_1\\0&1\end{bmatrix}
=\begin{bmatrix}A_2A_1&A_2t_1+t_2\\0&1\end{bmatrix}.
```

Rumus cocok persis dengan komposisi affine; faktor kanan bekerja terlebih dahulu.

Sebagai contoh translasi $(1,0)$ diikuti rotasi $90^\circ$ memberi translasi efektif $(0,1)$ setelah rotasi. Jika rotasi dilakukan terlebih dahulu baru translasi, translasi efektif tetap $(1,0)$. Urutan tidak komutatif.

### Invers dan titik tetap

Jika $A$ invertibel, persamaan $y=Ax+t$ dapat diselesaikan unik:

```math
F^{-1}(y)=A^{-1}(y-t).
```

Matriks homogen invers

```math
H^{-1}=\begin{bmatrix}A^{-1}&-A^{-1}t\\0&1\end{bmatrix}.
```

Jika $A$ singular, terdapat $v\ne0$ dengan $Av=0$. Maka $F(x+v)=F(x)$, sehingga peta affine pada ruang yang sama tidak injektif dan tidak memiliki invers. Determinan $H$ sama dengan $\det A$ dari aturan blok segitiga.

Titik tetap $x_*$ memenuhi

```math
x_*=Ax_*+t
\iff (I-A)x_*=t.
```

Ia unik jika $I-A$ invertibel. Bila $I-A$ singular, dapat tidak ada titik tetap atau tak berhingga titik tetap. Ini berbeda dari invertibilitas peta affine itu sendiri: translasi bukan nol invertibel tetapi tidak mempunyai titik tetap.

### Isometri affine

Suatu isometri adalah transformasi yang mempertahankan jarak antar setiap pasangan titik. Peta affine $F(x)=Ax+t$ dengan $A^TA=I$ adalah isometri, sebab

```math
\|F(x)-F(y)\|^2=(x-y)^TA^TA(x-y)=\|x-y\|^2.
```

Konversenya untuk isometri dari $\mathbb R^n$ ke dirinya sendiri juga dapat ditunjukkan tanpa mengasumsikan bahwa peta tersebut sudah affine.

Tetapkan $t=F(0)$ dan $G(x)=F(x)-t$. Maka $G(0)=0$, dan $G$ tetap mempertahankan jarak. Karena $\|G(x)\|=\|x\|$ dan $\|G(x)-G(y)\|=\|x-y\|$, identitas

```math
2x\cdot y=\|x\|^2+\|y\|^2-\|x-y\|^2
```

memberi $G(x)\cdot G(y)=x\cdot y$.

Jadi $G(e_1),\ldots,G(e_n)$ saling ortonormal. Mereka membentuk basis $\mathbb R^n$; koordinat $G(x)$ terhadap basis itu adalah $G(x)\cdot G(e_i)=x_i$. Maka

```math
G(x)=\sum_i x_iG(e_i)=Ax
```

dengan $A$ matriks yang kolom-kolomnya $G(e_i)$. Karena kolom-kolom itu ortonormal, $A^TA=I$.

Dengan demikian setiap isometri Euclidean pada ruang penuh adalah affine dengan bagian linear ortogonal. Translasi bebas tidak harus membuat asal menjadi titik tetap. Hasil ini memperkuat pembahasan isometri dari geometri dasar melalui teori basis dan matriks.

### Batas cakupan

Koordinat homogen bisa diperluas untuk transformasi lain yang tidak mempertahankan komponen terakhir. Jika baris terakhir bukan $(0,\ldots,0,1)$, normalisasi keluaran mungkin menghasilkan fungsi rasional, bukan affine biasa. Teori projective dan penerapan komputasi grafika berada di luar pembahasan saat ini.


## Latihan bertahap

### A. Koordinat dan similaritas

1. Untuk basis $\mathcal B=((2,1),(1,1))$, tentukan $P_{\mathcal B}$ dan koordinat $(5,3)$ terhadap $\mathcal B$.
2. Jika $[x]_{\mathcal B}=(-2,4)^T$ untuk basis soal 1, tentukan koordinat standar $x$.
3. Ambil $\mathcal C=((1,0),(1,2))$. Tentukan matriks perubahan koordinat dari $\mathcal B$ pada soal 1 menuju $\mathcal C$.
4. Untuk $A=\operatorname{diag}(2,5)$ dan $P=\begin{bmatrix}1&1\\0&1\end{bmatrix}$, hitung $P^{-1}AP$.
5. Pada soal 4, tentukan matriks transformasi bila basis input diganti menjadi kolom $P$, tetapi basis output tetap standar. Bandingkan.
6. Untuk $T:\mathbb R^2\to\mathbb R^3$, $T(x,y)=(x+y,2x-y,y)$, pilih basis input $\mathcal B=((1,1),(0,1))$ dan output standar. Hitung matriks.
7. Buktikan relasi similaritas simetris.
8. Buktikan relasi similaritas transitif.
9. Hitung trace $UV$ dan $VU$ untuk

```math
U=\begin{bmatrix}1&2&0\\3&1&1\end{bmatrix},
\qquad
V=\begin{bmatrix}2&0\\1&4\\0&-1\end{bmatrix}.
```

10. Jika $A,B$ similar dan $\operatorname{tr}A=7,\det A=-6$, tentukan trace dan determinan $B$.
11. Buktikan jika $B=P^{-1}AP$, maka kernel $B=P^{-1}\ker A$.
12. Jika $Au=3u$ dan $B=P^{-1}AP$, dengan $u=(2,1)^T$, $P=\begin{bmatrix}1&1\\0&1\end{bmatrix}$, tentukan eigenvektor $B$ yang bersesuaian.
13. Apakah matriks $\begin{bmatrix}2&0\\0&2\end{bmatrix}$ dan $\begin{bmatrix}2&4\\0&2\end{bmatrix}$ similar? Jelaskan meski invarian dasar sama.
14. Buktikan persamaan $AB-BA=I$ tidak mungkin untuk matriks persegi real ukuran positif.

### B. Transformasi linear

15. Apakah $T(x,y)=(2x-y,x+y)$ linear? Tentukan matriksnya.
16. Apakah $T(x,y)=(x^2,y)$ linear? Beri kontracontoh meskipun $T(0)=0$.
17. Apakah $T(x,y,z)=(x-z,2y+1)$ linear?
18. Jika $T(e_1)=(1,2,3)^T$ dan $T(e_2)=(-1,0,2)^T$, hitung $T(3,-2)$ dan matriks.
19. Tentukan matriks dilatasi seragam faktor -3 di bidang dan determinannya. Apa yang terjadi pada orientasi?
20. Tentukan matriks refleksi terhadap bidang $yz$ di ruang.
21. Hitung hasil rotasi $(3,2)$ sebesar $90^\circ$ berlawanan arah jarum jam.
22. Hitung hasil rotasi $(2,1,5)$ sebesar $90^\circ$ sekitar sumbu $z$.
23. Hitung rotasi $(2,3,4)$ sebesar $90^\circ$ sekitar sumbu $x$.
24. Proyeksikan $x=(3,1)$ pada garis berarah $a=(2,1)$ secara ortogonal.
25. Tentukan matriks proyeksi ortogonal pada garis $\operatorname{span}((1,-1,2))$.
26. Untuk $F_x$ refleksi horizontal dan $R_{\pi/2}$, hitung $F_xR_{\pi/2}$ serta $R_{\pi/2}F_x$ dan jelaskan perbedaan.
27. Buktikan komposisi dua peta linear linear, dan urutan matriksnya.
28. Suatu transformasi memproyeksikan ruang tiga dimensi ke bidang $xy$, kemudian mencerminkan hasil terhadap asal, lalu mengalikan panjang dengan 4. Tentukan matriks.
29. Untuk $T:\mathbb R^3\to\mathbb R^2$ dengan matriks $\begin{bmatrix}1&0&0\\0&1&0\end{bmatrix}$, apakah injektif dan surjektif? Jelaskan.

### C. Proyeksi dan involusi

30. Tunjukkan $P=\begin{bmatrix}1&3\\0&0\end{bmatrix}$ idempoten. Tentukan citra dan kernel.
31. Apakah $P$ pada soal 30 merupakan proyeksi ortogonal? Gunakan dua cara.
32. Dekomposisikan $(2,4)^T$ menjadi citra dan kernel dari $P$ soal 30.
33. Buktikan untuk peta idempoten, $P$ berlaku identitas pada citranya.
34. Buktikan $\operatorname{im}P\cap\ker P=\{0\}$ untuk $P^2=P$.
35. Untuk $P=\begin{bmatrix}0&0\\0&1\end{bmatrix}$, hitung $R=2P-I$ dan interpretasi geometri.
36. Tentukan $P=(I+R)/2$ untuk $R=\begin{bmatrix}0&1\\1&0\end{bmatrix}$. Periksa idempotensi dan citra.
37. Buktikan bahwa jika $R^2=I$, maka $R$ invertibel dan $R^{-1}=R$.
38. Proyeksikan $x=(5,4)$ ke garis $2x_1+x_2=0$ sepanjang arah $d=(1,0)$. Tentukan matriks proyeksi.
39. Jika $n=(2,1)$ dan $d=(1,-2)$, jelaskan mengapa formula proyeksi sepanjang $d$ ke hiperdatar $n^Tx=0$ tidak berlaku.
40. Buktikan bahwa suatu proyeksi ortogonal pada ruang real memiliki matriks simetris, menggunakan dekomposisi citra dan kernel.

### D. Affine dan homogen

41. Tentukan apakah $F(x,y)=(x+y+1,2y-3)$ affine dan apakah linear. Beri matriks $A$ serta translasi $t$.
42. Buat matriks homogen peta soal 41, lalu transformasikan titik $(2,3)$ dan perpindahan $(2,3)$.
43. Rotasi $90^\circ$ berlawanan arah jarum jam sekitar pusat $(1,2)$: turunkan peta affine dan gambar titik $(3,2)$.
44. Dilatasi faktor 3 terhadap pusat $(2,1)$: tentukan peta affine dan gambar titik $(1,4)$.
45. Refleksikan $(4,1)$ terhadap garis horizontal $y=3$. Tulis bagian linear dan translasi.
46. Untuk $F_1(x)=x+(2,1)$ serta $F_2(x)=Rx$ dengan $R$ rotasi $90^\circ$, hitung kedua komposisi $F_2\circ F_1$ dan $F_1\circ F_2$ dalam bentuk affine.
47. Cari invers affine $F(x,y)=(2x+1,3y-2)$. Buat matriks homogen invers.
48. Apakah $F(x,y)=(x+2y+5,0)$ invertibel? Beri dua input berbeda dengan output sama.
49. Tentukan titik tetap $F(x,y)=(2x+1,y-2)$. Jelaskan mengapa hasil tidak mengharuskan peta tidak invertibel.
50. Tentukan titik tetap peta $F(x,y)=(2x+1,3y-4)$.
51. Normalisasikan kolom homogen $(6,9,3)^T$ menjadi titik affine dan transformasikan dengan $F(x,y)=(x+2,2y)$.
52. Buktikan bahwa untuk setiap matriks homogen affine, selisih hasil dua titik adalah hasil transformasi perpindahan di antara kedua titik.
53. Sebuah peta ruang tiga dimensi melakukan skala $(2,1,3)$ lalu translasi $(4,-1,2)$. Buat matriks homogen berukuran 4 dan transformasikan titik $(1,2,3)$.
54. Buktikan peta affine dengan $A$ ortogonal merupakan isometri. Berikan contoh isometri affine yang bukan linear.

## Pembahasan latihan

### A. Koordinat dan similaritas

1. $P_{\mathcal B}=\begin{bmatrix}2&1\\1&1\end{bmatrix}$. Selesaikan $2s+t=5,s+t=3$; $s=2,t=1$. Jadi $[x]_{\mathcal B}=(2,1)^T$.

2. $x=-2(2,1)+4(1,1)=(0,2)$.

3. $P_{\mathcal C}=\begin{bmatrix}1&1\\0&2\end{bmatrix}$, invers $\begin{bmatrix}1&-1/2\\0&1/2\end{bmatrix}$. Matriks arah $\mathcal B$ ke $\mathcal C$:

```math
P_{\mathcal C}^{-1}P_{\mathcal B}
=\begin{bmatrix}3/2&1/2\\1/2&1/2\end{bmatrix}.
```

4. $P^{-1}=\begin{bmatrix}1&-1\\0&1\end{bmatrix}$. Hasil

```math
P^{-1}AP=\begin{bmatrix}2&-3\\0&5\end{bmatrix}.
```

5. Matriks basis input baru dan output standar adalah $AP=\begin{bmatrix}2&2\\0&5\end{bmatrix}$. Berbeda dengan similaritas karena output belum dikonversi ke basis kolom $P$.

6. Gambar $(1,1)$ adalah $(2,1,1)$; gambar $(0,1)$ adalah $(1,-1,1)$. Matriksnya $\begin{bmatrix}2&1\\1&-1\\1&1\end{bmatrix}$.

7. Jika $B=P^{-1}AP$, maka $A=PBP^{-1}=(P^{-1})^{-1}B(P^{-1})$. Karena $P^{-1}$ invertibel, arah balik berlaku.

8. Jika $B=P^{-1}AP$ dan $C=Q^{-1}BQ$, maka $C=(PQ)^{-1}A(PQ)$, dengan $PQ$ invertibel.

9. $UV=\begin{bmatrix}4&8\\7&3\end{bmatrix}$; $VU=\begin{bmatrix}2&4&0\\13&6&4\\-3&-1&-1\end{bmatrix}$. Kedua trace 7.

10. Trace 7 dan determinan -6 karena keduanya invarian similaritas.

11. Jika $x\in\ker B$, $P^{-1}APx=0$, sehingga $A(Px)=0$ dan $Px\in\ker A$. Jadi $x\in P^{-1}\ker A$. Sebaliknya jika $x=P^{-1}z$ bagi $z\in\ker A$, maka $Bx=P^{-1}Az=0$.

12. $w=P^{-1}u=(1,1)^T$. Ia bukan nol dan $Bw=P^{-1}Au=3w$.

13. Tidak. Matriks pertama $2I$ hanya similar terhadap dirinya: $P^{-1}(2I)P=2I$. Matriks kedua berbeda.

14. Trace ruas kiri $\operatorname{tr}(AB)-\operatorname{tr}(BA)=0$, tetapi trace identitas adalah $n\gt 0$. Kontradiksi.

### B. Transformasi linear

15. Ya, $T(x)=Ax$ dengan $A=\begin{bmatrix}2&-1\\1&1\end{bmatrix}$.

16. $T(2,0)=(4,0)$, tetapi $2T(1,0)=(2,0)$. Gagal homogenitas.

17. Tidak. $T(0,0,0)=(0,1)\ne(0,0)$.

18. $T(3,-2)=3(1,2,3)-2(-1,0,2)=(5,6,5)$. Matriks $\begin{bmatrix}1&-1\\2&0\\3&2\end{bmatrix}$.

19. Matriks $-3I_2$, determinannya 9. Orientasi bidang dipertahankan, karena dilatasi negatif di dua dimensi setara rotasi $180^\circ$ lalu skala positif 3.

20. $\operatorname{diag}(-1,1,1)$. Komponen normal bidang $yz$ adalah komponen $x$, yang berubah tanda.

21. $(x,y)\mapsto(-y,x)$, sehingga hasil $(-2,3)$.

22. Komponen bidang $xy$ menjadi $(-1,2)$ dan $z$ tetap 5. Hasil $(-1,2,5)$.

23. Rotasi sumbu $x$ memetakan $(x,y,z)\mapsto(x,-z,y)$. Hasil $(2,-4,3)$.

24. $a^Tx=7$, $a^Ta=5$. Proyeksi $(7/5)(2,1)=(14/5,7/5)$.

25. $a^Ta=6$. Matriks

```math
P=\frac16\begin{bmatrix}1&-1&2\\-1&1&-2\\2&-2&4\end{bmatrix}.
```

26. Dengan $R=\begin{bmatrix}0&-1\\1&0\end{bmatrix}$, diperoleh $F_xR=\begin{bmatrix}0&-1\\-1&0\end{bmatrix}$ dan $RF_x=\begin{bmatrix}0&1\\1&0\end{bmatrix}$. Yang pertama refleksi pada garis $y=-x$, yang kedua pada $y=x$.

27. Untuk $T_2\circ T_1$, aditivitas berasal dari $T_2(T_1(u+v))=T_2(T_1(u)+T_1(v))=T_2(T_1(u))+T_2(T_1(v))$. Homogenitas diperoleh dengan argumen sama. Jika matriks masing-masing $A,B$, komposisi $B(Ax)=(BA)x$.

28. Proyeksi ke bidang $xy$ adalah $\operatorname{diag}(1,1,0)$. Kalikan dengan $-I_3$ dan kemudian $4I_3$. Hasil $\operatorname{diag}(-4,-4,0)$.

29. Kernel mencakup semua $(0,0,z)$, sehingga tidak injektif. Citra semua $\mathbb R^2$ karena $(u,v)=T(u,v,0)$, sehingga surjektif.

### C. Proyeksi dan involusi

30. Perkalian langsung $P^2=P$. Citra $\operatorname{span}((1,0))$, kernel $\operatorname{span}((-3,1))$.

31. Tidak ortogonal: matriks tidak simetris, dan kernel dengan arah $(-3,1)$ tidak tegak lurus citra horizontal karena dot product dengan $(1,0)$ adalah -3.

32. $u=P(2,4)=(14,0)$. $v=(2,4)-(14,0)=(-12,4)$, yaitu $4(-3,1)$ anggota kernel.

33. Ambil $u=Pz$ anggota citra. Maka $Pu=P^2z=Pz=u$.

34. Jika $w$ ada di citra dan kernel, dari citra $Pw=w$, dari kernel $Pw=0$, maka $w=0$.

35. $R=\operatorname{diag}(-1,1)$, pencerminan terhadap sumbu vertikal.

36. $P=\frac12\begin{bmatrix}1&1\\1&1\end{bmatrix}$. Kuadratnya sama dengan dirinya. Citra garis dengan arah $(1,1)$, kernel garis dengan arah $(1,-1)$.

37. Persamaan $R^2=I$ berarti $RR=I$ dan $RR=I$ juga untuk urutan balik yang sama. Maka $R$ memiliki invers yaitu dirinya sendiri.

38. $n=(2,1)$, $n^Td=2$. Matriks

```math
P=I-\frac12\begin{bmatrix}2&1\\0&0\end{bmatrix}
=\begin{bmatrix}0&-1/2\\0&1\end{bmatrix}.
```

Hasil $P(5,4)=(-2,4)$, yang memenuhi $2(-2)+4=0$.

39. $n^Td=2-2=0$. Bergerak sepanjang $d$ tidak mengubah nilai $n^Tx$, sehingga titik di luar hiperdatar tidak dapat mencapai hiperdatar dengan perpindahan sepanjang arah tersebut.

40. Jika $x=u+v,y=u'+v'$ dengan komponen pertama di citra dan kedua di kernel, proyeksi ortogonal berarti kedua subruang tegak lurus. Maka $(Px)\cdot y=u\cdot u'=x\cdot(Py)$. Berlaku untuk semua $x,y$, khususnya masing-masing vektor standar. Jadi setiap entri $P^T-P$ nol.

### D. Affine dan homogen

41. Affine dengan $A=\begin{bmatrix}1&1\\0&2\end{bmatrix}$ dan $t=(1,-3)^T$. Bukan linear karena $F(0)=t\ne0$.

42. Matriks homogen

```math
H=\begin{bmatrix}1&1&1\\0&2&-3\\0&0&1\end{bmatrix}.
```

Titik menjadi $(6,3)$; perpindahan menjadi $(5,6)$.

43. Dengan $c=(1,2)$ dan $R$ rotasi $90^\circ$, $Rc=(-2,1)$ sehingga $t=c-Rc=(3,1)$. Peta $(x,y)\mapsto(3-y,x+1)$. Titik $(3,2)$ menjadi $(1,4)$.

44. $F(x)=3x+(1-3)c=3x-2c$. Peta $(x,y)\mapsto(3x-4,3y-2)$. Gambar $(1,4)$ adalah $(-1,10)$.

45. Refleksi terhadap $y=3$ memetakan $y$ menjadi $6-y$, sedangkan $x$ tetap. Bagian linear $\operatorname{diag}(1,-1)$ dan translasi $(0,6)$. Titik menjadi $(4,5)$.

46. $F_2\circ F_1=Rx+R(2,1)=Rx+(-1,2)$. $F_1\circ F_2=Rx+(2,1)$. Bagian linear sama tetapi translasi berbeda.

47. Dari keluaran $(u,v)$, input $x=(u-1)/2$, $y=(v+2)/3$. Matriks homogen invers

```math
\begin{bmatrix}1/2&0&-1/2\\0&1/3&2/3\\0&0&1\end{bmatrix}.
```

48. Tidak. Bagian linear singular, dengan kernel memuat $(-2,1)$. Input $(0,0)$ dan $(-2,1)$ keduanya dipetakan ke $(5,0)$.

49. Titik tetap mengharuskan $x=2x+1$ dan $y=y-2$. Persamaan kedua mustahil. Namun bagian linear $\operatorname{diag}(2,1)$ invertibel, sehingga peta invertibel. Titik tetap berkaitan dengan $I-A$, bukan $A$ saja.

50. $x=2x+1$ memberi $x=-1$. $y=3y-4$ memberi $y=2$. Titik tetap unik $(-1,2)$.

51. Normalisasi $(6/3,9/3)=(2,3)$. Transformasi menghasilkan $(4,6)$. Melalui matriks homogen, $(6,9,3)$ menjadi $(12,18,3)$ yang kembali dinormalisasi menjadi $(4,6)$.

52. $H$ linear pada ruang diperluas. Maka

```math
H\left(\begin{bmatrix}q\\1\end{bmatrix}
-\begin{bmatrix}p\\1\end{bmatrix}\right)
=H\begin{bmatrix}q-p\\0\end{bmatrix}
=\begin{bmatrix}A(q-p)\\0\end{bmatrix}.
```

Hasil selisih dua titik yang ditransformasi memiliki komponen atas $A(q-p)$ dan komponen terakhir nol. Translasi hilang.

53. Matriks homogen

```math
\begin{bmatrix}
2&0&0&4\\0&1&0&-1\\0&0&3&2\\0&0&0&1
\end{bmatrix}.
```

Gambar titik $(1,2,3)$ ialah $(6,1,11)$.

54. $\|F(x)-F(y)\|^2=\|A(x-y)\|^2=(x-y)^TA^TA(x-y)=\|x-y\|^2$. Contoh isometri tidak linear adalah translasi $(x,y)\mapsto(x+1,y)$.

## Evaluasi mandiri

Maksimum 40 poin, masing-masing 4. Target 32/40. Perhatikan basis input-output, tanda, urutan komposisi, dan pembedaan titik dari perpindahan.

1. Ambil $A=\begin{bmatrix}3&0\\0&1\end{bmatrix}$ dan basis $\mathcal B=((1,1),(1,-1))$. Hitung matriks representasi dalam basis $\mathcal B$ dan periksa trace, determinan dan hasil pada basis pertama.
2. Buktikan secara simbolik rank, trace, determinan, serta polinomial karakteristik invariant terhadap similaritas. Jelaskan apakah kesamaan keempat invarian tersebut cukup untuk membuktikan similaritas.
3. Tentukan matriks rotasi $90^\circ$ tentang sumbu $z$ lalu refleksi pada bidang $xz$. Hitung hasil pada $(2,1,3)$, dan bandingkan jika urutan dibalik.
4. Tentukan matriks proyeksi ortogonal pada garis berarah $a=(2,-1,2)$, lalu proyeksikan $x=(3,0,1)$ dan periksa residu tegak lurus $a$.
5. Untuk $P=\begin{bmatrix}1&-2\\0&0\end{bmatrix}$, buktikan idempotensi, tentukan citra dan kernel, dan dekomposisikan $(3,1)$.
6. Untuk involusi $R=\begin{bmatrix}1&2\\0&-1\end{bmatrix}$, temukan proyeksi $(I+R)/2$ dan jelaskan apakah $R$ refleksi ortogonal.
7. Peta bidang memutar $90^\circ$ di sekitar pusat $(3,1)$, lalu mentranslasi sebesar $(-1,2)$. Buat matriks homogen, transformasikan titik $(4,2)$ dan perpindahan $(4,2)$.
8. Untuk $F(x,y,z)=(x+y+2,2y-1,z+3)$, buat matriks homogen invers dan verifikasi dengan perkalian atau substitusi.
9. Buktikan setiap peta affine mempertahankan kombinasi dengan jumlah koefisien 1. Jelaskan mengapa kombinasi linear sembarang dengan jumlah koefisien bukan 1 belum tentu dipertahankan.
10. Buktikan bahwa jika $F$ merupakan isometri $\mathbb R^n\to\mathbb R^n$, maka $F(x)=Ax+t$ dengan $A^TA=I$, memakai sifat jarak dan dot product.

## Pembahasan evaluasi

1. Matriks perubahan basis $P=\begin{bmatrix}1&1\\1&-1\end{bmatrix}$, invers $P/2$. Diperoleh

```math
B=P^{-1}AP=\begin{bmatrix}2&1\\1&2\end{bmatrix}.
```

Trace 4 dan determinan 3 sama dengan $A$. Gambar vektor basis pertama $A(1,1)=(3,1)=2(1,1)+1(1,-1)$, persis kolom pertama $B$.

2. Untuk $B=P^{-1}AP$, citra $B=P^{-1}\operatorname{im}A$, sehingga dimensi sama. Trace invariant dari $\operatorname{tr}(UV)=\operatorname{tr}(VU)$; substitusi $U=P^{-1}$, $V=AP$ memberi $\operatorname{tr}B=\operatorname{tr}A$. Determinan invariant dari sifat hasil kali dan $\det P^{-1}\det P=1$. Polinomial karakteristik invariant karena $B-\lambda I=P^{-1}(A-\lambda I)P$. Keempat invarian saja tidak cukup; identitas ukuran dua dan $\begin{bmatrix}1&1\\0&1\end{bmatrix}$ adalah kontracontoh.

3. Rotasi memberi $(x,y,z)\mapsto(-y,x,z)$. Kemudian refleksi bidang $xz$ memberi $(-y,-x,z)$, matriks

```math
\begin{bmatrix}0&-1&0\\-1&0&0\\0&0&1\end{bmatrix}.
```

Hasil $(-1,-2,3)$. Urutan sebaliknya memberi $(y,x,z)$, hasil $(1,2,3)$. Keduanya berbeda.

4. $a^Ta=9$, sehingga

```math
P=\frac19\begin{bmatrix}4&-2&4\\-2&1&-2\\4&-2&4\end{bmatrix}.
```

$a\cdot x=8$, jadi $Px=(16,-8,16)/9$. Residu $x-Px=(11,8,-7)/9$. Dot product residu dengan $a$ sama dengan $(22-8-14)/9=0$.

5. $P^2=P$ melalui perkalian. Citra sumbu horizontal, kernel $x-2y=0$ yaitu garis $\operatorname{span}((2,1))$. $P(3,1)=(1,0)$, residunya $(2,1)$ yang berada dalam kernel. Dekomposisi $(3,1)=(1,0)+(2,1)$.

6. $R^2=I$ dan

```math
P=\frac{I+R}2=\begin{bmatrix}1&1\\0&0\end{bmatrix}.
```

Proyeksi miring, bukan simetris. $R$ bukan refleksi ortogonal karena $R(0,1)=(2,-1)$ mempunyai panjang $\sqrt5$ sedangkan input panjang 1. Namun $R$ involusi yang tetap pada citra proyeksi dan membalik tanda kernel.

7. Rotasi $90^\circ$ dengan $c=(3,1)$ memiliki $Rc=(-1,3)$, sehingga translasi pusat $(I-R)c=(4,-2)$. Tambahkan translasi terakhir $(-1,2)$, hasil translasi total $(3,0)$. Maka

```math
H=\begin{bmatrix}0&-1&3\\1&0&0\\0&0&1\end{bmatrix}.
```

Gambar titik $(4,2)$ menjadi $(1,4)$, perpindahan $(4,2)$ menjadi $(-2,4)$.

8. Untuk keluaran $(u,v,w)$, hitung $y=(v+1)/2$, $z=w-3$, dan $x=u-y-2=u-v/2-5/2$. Matriks homogen invers

```math
H^{-1}=\begin{bmatrix}
1&-1/2&0&-5/2\\
0&1/2&0&1/2\\
0&0&1&-3\\
0&0&0&1
\end{bmatrix}.
```

Substitusi ke $F$ mengembalikan $(u,v,w)$, dan substitusi terbalik juga mengembalikan input.

9. Jika $\sum_i\alpha_i=1$,

```math
F\left(\sum_i\alpha_ix_i\right)
=A\sum_i\alpha_ix_i+t
=\sum_i\alpha_i(Ax_i+t)=\sum_i\alpha_iF(x_i).
```

Jika jumlah koefisien berbeda dari 1, suku translasi pada kedua ruas berbeda sebesar $(\sum_i\alpha_i-1)t$. Contoh $F(x)=x+1$: $F(2x)=2x+1$, sedangkan $2F(x)=2x+2$.

10. Tetapkan $t=F(0)$ dan $G(x)=F(x)-t$. Peta $G$ mempertahankan jarak dan asal. Identitas dot product dari kuadrat jarak memberi $G(x)\cdot G(y)=x\cdot y$. Maka gambar vektor basis standar merupakan basis ortonormal. Koordinat $G(x)$ pada basis ini adalah $G(x)\cdot G(e_i)=x_i$. Jadi $G(x)=\sum_i x_iG(e_i)=Ax$ dengan kolom-kolom $A$ berupa gambar basis. Kolom-kolom ortonormal membuat $A^TA=I$. Dengan demikian $F(x)=Ax+t$.

### Remediasi

- Soal 1–2: ulangi arah perubahan koordinat dan perbedaan representasi basis dengan penggantian transformasi.
- Soal 3–4: hitung gambar vektor basis dan tentukan urutan komposisi sebelum mengalikan matriks.
- Soal 5–6: gunakan $P^2=P$, citra dan kernel; jangan menyimpulkan ortogonal hanya dari idempotensi.
- Soal 7–10: perhatikan pusat transformasi, komponen homogen terakhir dan kondisi invers atau jarak.

## Kredit sumber dan batas cakupan

- R5a Philip Korman, *Lectures on Linear Algebra and its Applications*, Agustus 2023, §4.1.1 hlm. cetak 107–113 (PDF 113–119): similaritas, invariansi polinomial karakteristik/spektrum, trace siklis dan akibatnya. §4.3 hlm. 121–128 (PDF 127–134): hubungan basis, representasi diagonal dan similaritas. Pembuktian diagonalization penuh, pangkat, polinomial matriks, dan keserupaan simultan dibahas di unit eigenvalue berikut; frasa sumber hlm. 125 mengenai “set eigenvektor yang sama” harus dibaca sebagai keberadaan **basis eigenvektor bersama**, bukan keharusan seluruh himpunan eigenvektor identik.
- R5a §5.4 hlm. cetak 155–161 berikut soal lanjutan pada hlm. 162 (PDF 161–168): linearitas, matriks dari gambar basis, rotasi bidang/ruang, proyeksi, komposisi, injektif-surjektif, invers, dan refleksi melalui komposisi. Koreksi perubahan basis rotasi hlm. 157 dijelaskan di unit 6. Rotasi vektor basis kedua tidak harus berada dalam kuadran kedua untuk sudut sembarang; rumus koordinat berlaku secara umum.
- R8 Serge Lang dan Gene Murrow, *Geometry: A High School Course*, edisi kedua (1988), Bab 11 §§1–8 hlm. cetak 321–355 dan Bab 12 §§1–3, 6 hlm. 356–376, 384–390: konsep transformasi, refleksi, rotasi, translasi, koordinat, isometri dan komposisi refleksi (sudah diaudit pada domain Basic Math). R8 Bab 10 §§4,6–7 hlm. 309–320 juga menjadi fondasi geometri proyeksi. Naskah sekarang tidak menyalin ulang materi dasar tersebut, tetapi menurunkan representasi linear dan affine, komposisi blok serta pemisahan titik/perpindahan secara aljabar.

Dekomposisi idempoten, kondisi simetri proyeksi, proyeksi miring umum, derivasi koordinat homogen serta pembuktian isometri affine adalah penguatan orisinal berdasarkan teori linear dan geometri yang tersedia. Tidak ada asumsi penggunaan perangkat lunak atau sistem grafis khusus. Seluruh contoh, latihan, dan evaluasi dibuat baru. Cakupan LA06.06–LA06.09.
