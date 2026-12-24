# Bab 8.1 B — Komplemen ortogonal, alternatif Fredholm dan matriks Gram

Pada unit sebelumnya kita mempelajari ortogonalitas dan proyeksi. Sekarang kita menggunakan keduanya untuk menjawab persoalan yang lebih struktural: mengapa suatu sistem linear inkonsisten, bagaimana ruang baris dan kolom saling berhubungan dengan ruang nol, dan bagaimana mengukur besarnya bangun berdimensi tinggi dari hasil kali titik.

Sepanjang naskah ini kita menggunakan ruang $\mathbb R^n$ dengan hasil kali dalam Euclidean standar $u\cdot v=u^Tv$. Transpose berperan sebagai adjoint untuk hasil kali dalam tersebut. Untuk ruang kompleks atau hasil kali dalam lain, bentuk adjoint perlu disesuaikan.

## 6. Komplemen ortogonal, dekomposisi, hubungan dimensi dan komplemen ganda

### Definisi

Untuk suatu subruang $W\subseteq\mathbb R^n$, definisikan

```math
W^\perp=\{z\in\mathbb R^n:
z\cdot w=0\text{ untuk setiap }w\in W\}.
```

Simbol $\perp$ berarti tegak lurus atau ortogonal. Kata komplemen berarti pelengkap. Komplemen ortogonal bukan komplemen himpunan biasa: komplemen himpunan $\mathbb R^n\setminus W$ terdiri dari titik yang tidak berada dalam $W$, sedangkan komplemen ortogonal terdiri dari semua vektor yang tegak lurus pada setiap anggota $W$.

Sebagai contoh pada bidang, jika $W$ sumbu horizontal, maka $W^\perp$ adalah sumbu vertikal. Namun komplemen himpunan $W$ adalah seluruh bidang kecuali sumbu horizontal, bukan hanya sumbu vertikal.

Vektor nol berada di $W$ maupun $W^\perp$. Jadi kedua subruang tidak terpisah sebagai himpunan, tetapi irisannya minimal.

### Komplemen ortogonal adalah subruang

Ambil $z_1,z_2\in W^\perp$ dan skalar $\alpha,\beta\in\mathbb R$. Untuk setiap $w\in W$,

```math
(\alpha z_1+\beta z_2)\cdot w
=\alpha(z_1\cdot w)+\beta(z_2\cdot w)=0.
```

Jadi $\alpha z_1+\beta z_2\in W^\perp$. Karena nol juga anggota, $W^\perp$ adalah subruang.

Perhatikan bahwa definisi memuat syarat "untuk setiap $w$". Tegak lurus terhadap satu vektor yang kebetulan berada di $W$ belum cukup untuk menyatakan tegak lurus terhadap seluruh $W$.

### Cukup memeriksa pembangun atau basis

Jika $W=\operatorname{span}(w_1,\ldots,w_k)$, maka

```math
z\in W^\perp
\quad\Longleftrightarrow\quad
z\cdot w_i=0\text{ untuk semua }i.
```

Arah pertama segera benar karena setiap $w_i$ anggota $W$.

Arah sebaliknya: ambil $w$ sembarang dalam $W$. Ada skalar $c_i$ dengan $w=\sum_i c_iw_i$. Maka

```math
z\cdot w=\sum_i c_i(z\cdot w_i)=0.
```

Tidak diperlukan pembangun yang ortogonal atau independen untuk pengujian ini. Jika ada pembangun redundan, persamaan terkait mungkin juga redundan.

### Menghitung $W^\perp$ melalui sistem homogen

Ambil $W=\operatorname{span}((1,1,0,2),(0,1,-1,1))$ dalam $\mathbb R^4$.

Vektor $z=(z_1,z_2,z_3,z_4)$ berada di $W^\perp$ tepat bila

```math
z_1+z_2+2z_4=0,\qquad z_2-z_3+z_4=0.
```

Pilih $z_3=s,z_4=t$. Persamaan kedua memberi $z_2=s-t$. Persamaan pertama memberi $z_1=-s-t$.

Maka

```math
W^\perp=\operatorname{span}\{(-1,1,1,0),(-1,-1,0,1)\}.
```

Kedua vektor pembangun independen karena komponen ketiga dan keempat membentuk pasangan standar. Maka dimensi $W^\perp$ adalah 2.

W mempunyai dimensi 2 karena dua pembangun awal independen (komponen pertama berbeda). Hasil sesuai dengan teorema dimensi yang akan dibuktikan segera.

### Irisan trivial

Jika $w\in W\cap W^\perp$, karena $w$ sendiri anggota $W$, definisi $W^\perp$ memberi

```math
w\cdot w=0.
```

Norma Euclidean bersifat definit positif, sehingga $w=0$. Jadi

```math
W\cap W^\perp=\{0\}.
```

Sifat hasil kali dalam definit positif penting. Pada bentuk bilinear tak definit, suatu vektor bukan nol dapat memiliki hasil kali dengan dirinya nol, sehingga argumen ini tidak berlaku tanpa syarat.

### Lemma keberadaan basis ortonormal

Untuk membuktikan dekomposisi, kita perlu mengetahui bahwa setiap subruang berdimensi berhingga mempunyai basis ortonormal. Berikut bukti keberadaan singkat (algoritma Gram–Schmidt penuh dan analisisnya menyusul pada unit berikutnya).

Ambil basis $a_1,\ldots,a_k$ dari $W$ dengan $k\gt 0$. Normalisasi $a_1$ untuk mendapat $q_1$.

Andaikan telah diperoleh $q_1,\ldots,q_j$ ortonormal dengan span sama dengan $a_1,\ldots,a_j$. Bentuk

```math
v=a_{j+1}-\sum_{i=1}^j(a_{j+1}\cdot q_i)q_i.
```

Dari ortonormalitas, dot product $v$ dengan setiap $q_i$ adalah nol. Vektor $v$ tidak nol, karena jika nol, $a_{j+1}$ merupakan kombinasi pembangun terdahulu, bertentangan dengan independensi basis.

Maka $q_{j+1}=v/\|v\|$ terdefinisi, ortonormal terhadap vektor terdahulu, dan menambah span tepat sebesar satu arah baru. Induksi berhingga menyelesaikan bukti.

Untuk $W=\{0\}$, basisnya kosong. Klaim ini tetap benar dengan penjumlahan kosong bernilai nol.

### Teorema dekomposisi ortogonal

Untuk setiap $W\subseteq\mathbb R^n$ subruang, berlaku

```math
\mathbb R^n=W\oplus W^\perp.
```

Artinya setiap $x\in\mathbb R^n$ dapat ditulis secara unik sebagai

```math
x=p+r,\qquad p\in W,\quad r\in W^\perp.
```

**Keberadaan.** Ambil basis ortonormal $q_1,\ldots,q_k$ dari $W$. Tentukan

```math
p=\sum_{i=1}^k(x\cdot q_i)q_i,\qquad r=x-p.
```

Jelas $p\in W$. Untuk setiap $j$,

```math
r\cdot q_j=x\cdot q_j-(x\cdot q_j)=0.
```

Karena basis membangun $W$, $r\in W^\perp$.

**Keunikan.** Jika $x=p_1+r_1=p_2+r_2$, maka $p_1-p_2=r_2-r_1$. Ruas kiri anggota $W$, ruas kanan anggota $W^\perp$. Irisan kedua subruang hanya nol. Maka masing-masing komponen sama.

Vektor $p$ adalah proyeksi ortogonal $x$ pada $W$. Vektor $r$ adalah proyeksi ortogonal $x$ pada $W^\perp$. Ini bukan dua proyeksi yang dihitung dengan aturan arbitrer; keduanya harus berjumlah $x$ karena dekomposisi unik.

### Dimensi dan komplemen ganda

Jika dimensi $W=k$, ambil basis $\mathcal B$ dari $W$ dan basis $\mathcal D$ dari $W^\perp$. Karena ruang merupakan jumlah langsung, gabungan basis tersebut membangun seluruh ruang dan independen: jika kombinasi keduanya nol, perpindahkan satu kombinasi ke sisi lain, sehingga berada dalam irisan nol. Independensi masing-masing basis kemudian membuat semua koefisien nol.

Maka jumlah kardinalitas kedua basis adalah $n$:

```math
\dim W+\dim W^\perp=n.
```

Karena simetri dot product, setiap $w\in W$ ortogonal terhadap setiap anggota $W^\perp$. Jadi $W\subseteq(W^\perp)^\perp$. Dari teorema dimensi,

```math
\dim(W^\perp)^\perp=n-\dim W^\perp=\dim W.
```

Dua subruang berhingga dengan relasi inklusi dan dimensi sama harus identik. Maka

```math
(W^\perp)^\perp=W.
```

Komplemen ganda bekerja seperti mengambil pelengkap dua kali, tetapi buktinya berasal dari ortogonalitas dan dimensi, bukan aturan komplemen himpunan biasa.

### Kasus batas dan keterbalikan inklusi

Jika $W=\{0\}$, semua vektor ortogonal terhadap nol, sehingga $W^\perp=\mathbb R^n$. Jika $W=\mathbb R^n$, vektor yang ortogonal terhadap seluruh ruang harus ortogonal terhadap dirinya, sehingga $W^\perp=\{0\}$.

Jika $U\subseteq W$, setiap vektor yang ortogonal terhadap seluruh $W$ pasti ortogonal terhadap seluruh $U$. Maka $W^\perp\subseteq U^\perp$.

Perlu diperhatikan bahwa arah inklusi terbalik. Semakin banyak arah yang harus ditegaklurusi, semakin kecil ruang vektor yang memenuhi syarat.

Secara langsung,

```math
(U+W)^\perp=U^\perp\cap W^\perp.
```

Sebab $z$ ortogonal terhadap semua jumlah $u+w$ tepat bila ia ortogonal masing-masing terhadap semua $u$ dan $w$ (ambil salah satu komponen nol untuk arah pertama).

Ambil komplemen ganda untuk memperoleh

```math
(U\cap W)^\perp=U^\perp+W^\perp.
```

Jumlah pada ruas kanan tidak harus langsung. Misalnya jika $U=W$, kedua komplemen sama dan irisannya dapat bukan nol.

### Contoh dekomposisi dan jarak

Ambil bidang $W=\{x\in\mathbb R^3:x_1+x_2+x_3=0\}$, sehingga $W^\perp=\operatorname{span}((1,1,1))$.

Untuk $b=(3,2,1)$, proyeksi ke garis normal adalah

```math
r=\frac{3+2+1}{3}(1,1,1)=(2,2,2).
```

Proyeksi pada bidang adalah $p=b-r=(1,0,-1)$, yang memang memenuhi persamaan bidang. Jarak $b$ ke bidang adalah $\|r\|=2\sqrt3$.

Untuk $w\in W$ sembarang, kita memiliki

```math
\|b-w\|^2=\|(b-p)+(p-w)\|^2
=\|b-p\|^2+\|p-w\|^2.
```

Kedua suku ortogonal karena yang pertama dalam $W^\perp$ dan kedua dalam $W$. Maka $p$ adalah titik terdekat yang **unik**, tidak hanya salah satu titik yang jaraknya minimum.

## 7. Hubungan ruang kolom, kernel transpose, dan rank baris

### Empat subruang yang perlu dibedakan

Untuk matriks $A$ berukuran $m\times n$:

| Subruang | Ruang tempat ia berada |
| --- | --- |
| Ruang kolom $C(A)$ | $\mathbb R^m$ |
| Kernel $N(A)$ | $\mathbb R^n$ |
| Ruang kolom $C(A^T)$, setara ruang baris $A$ | $\mathbb R^n$ |
| Kernel transpose $N(A^T)$ | $\mathbb R^m$ |

Ruang kolom mengandung semua vektor keluaran $Ax$. Kernel mengandung semua input yang dipetakan ke nol. Kernel transpose sering disebut *left null space* atau ruang nol kiri karena $A^Tz=0$ ekuivalen dengan $z^TA=0$.

Jangan menyamakan kernel $A$ dengan kernel $A^T$. Jika $m\ne n$, keduanya bahkan berada di ruang yang berbeda.

### Teorema ruang kolom

**Teorema.**

```math
C(A)^\perp=N(A^T).
```

Bukti menggunakan dua inklusi.

**Arah pertama.** Misalkan $z\in C(A)^\perp$. Setiap $Ax$ adalah anggota $C(A)$, sehingga untuk semua $x\in\mathbb R^n$,

```math
0=z\cdot Ax=z^TAx=(A^Tz)^Tx.
```

Pilih $x=A^Tz\in\mathbb R^n$. Maka $\|A^Tz\|^2=0$, sehingga $A^Tz=0$. Jadi $z\in N(A^T)$.

**Arah sebaliknya.** Jika $z\in N(A^T)$, untuk setiap $x$ berlaku

```math
z\cdot Ax=(A^Tz)^Tx=0.
```

Maka $z$ tegak lurus terhadap semua keluaran $Ax$, yaitu seluruh ruang kolom. Jadi $z\in C(A)^\perp$.

Teorema terbukti untuk matriks ukuran sembarang.

Dengan komplemen ganda diperoleh

```math
C(A)=N(A^T)^\perp.
```

Mengganti $A$ dengan $A^T$ dalam teorema pertama memberi

```math
C(A^T)^\perp=N(A),\qquad
C(A^T)=N(A)^\perp.
```

Kita memperoleh dekomposisi ortogonal pada domain dan kodomain:

```math
\mathbb R^n=C(A^T)\oplus N(A),
\qquad
\mathbb R^m=C(A)\oplus N(A^T).
```

### Rank baris sama dengan rank kolom

Dengan $C(A^T)=N(A)^\perp$, teorema dimensi memberi

```math
\dim C(A^T)=n-\dim N(A).
```

Rank-nullity yang telah dibuktikan sebelumnya memberi $n-\dim N(A)=\operatorname{rank}A=\dim C(A)$. Maka

```math
\operatorname{rank}A^T=\operatorname{rank}A.
```

Karena ruang kolom $A^T$ merupakan ruang baris $A$ (baris diperlakukan sebagai vektor kolom transposenya), rank baris sama dengan rank kolom. Ini pembuktian geometris terhadap hasil yang sebelumnya dapat diperoleh dari eliminasi.

Jika $r=\operatorname{rank}A$, maka

```math
\dim N(A)=n-r,\qquad
\dim N(A^T)=m-r.
```

Jumlah dimensi keempat subruang adalah $r+r+(n-r)+(m-r)=m+n$. Ini bukan klaim bahwa empat subruang berada bersama dalam satu ruang berdimensi $m+n$; terdapat dua dekomposisi yang berbeda, satu pada domain dan satu pada kodomain.

### Contoh matriks persegi panjang

Ambil

```math
A=\begin{bmatrix}
1&2&0\\
0&1&1\\
1&3&1\\
2&4&0
\end{bmatrix}.
```

Baris ketiga adalah jumlah baris pertama dan kedua; baris keempat dua kali baris pertama. Dua baris pertama independen, jadi rank 2.

Untuk kernel, persamaan bebas redundansi adalah $x_1+2x_2=0$ dan $x_2+x_3=0$. Ambil $x_2=t$, maka

```math
N(A)=\operatorname{span}\{(-2,1,-1)\}.
```

Ruang baris

```math
C(A^T)=\operatorname{span}\{(1,2,0),(0,1,1)\}.
```

Ruang kolom mempunyai basis kolom 1 dan 2:

```math
c_1=(1,0,1,2)^T,\qquad c_2=(2,1,3,4)^T.
```

Kolom 3 adalah $c_2-2c_1$. Maka kernel transpose diperoleh dari syarat $z\cdot c_1=z\cdot c_2=0$:

```math
z_1+z_3+2z_4=0,\qquad
2z_1+z_2+3z_3+4z_4=0.
```

Pilih $z_3=s,z_4=t$, lalu $z_1=-s-2t$, $z_2=-s$. Sehingga

```math
N(A^T)=\operatorname{span}\{(-1,-1,1,0),(-2,0,0,1)\}.
```

Periksa: dimensi ruang kodomain 4, rank 2 dan nullity transpose 2; dimensi domain 3, rank 2 dan nullity 1.

### Mengapa hasil ini berguna untuk mendeskripsikan kendala?

Setiap vektor dalam kernel transpose memberikan satu relasi linear yang harus dipenuhi semua keluaran $b=Ax$:

```math
z^Tb=z^TAx=0.
```

Untuk contoh di atas, dua basis kernel kiri memberi

```math
-b_1-b_2+b_3=0,\qquad-2b_1+b_4=0.
```

Jadi setiap keluaran harus memiliki $b_3=b_1+b_2$ dan $b_4=2b_1$. Karena komplemen ganda telah dibuktikan, syarat ini bukan hanya perlu, melainkan juga cukup. Bagian selanjutnya menempatkan fakta ini dalam teorema alternatif Fredholm.

## 8. Alternatif Fredholm dimensi berhingga, persegi dan persegi panjang

Alternatif Fredholm berasal dari nama matematikawan Erik Ivar Fredholm, yang mengembangkan teori persamaan integral. Kita mempelajari versi matriks berhingga, bukan teori operator integral tak berhingga dimensi.

Kata alternatif menunjukkan bahwa struktur solusi terpecah ke beberapa kemungkinan bergantung pada kernel dan kendala terhadap ruas kanan.

### Kriteria kesesuaian yang lengkap

Untuk $A$ berukuran $m\times n$ dan $b\in\mathbb R^m$, sistem $Ax=b$ konsisten tepat jika

```math
b\perp N(A^T),
```

yaitu $z^Tb=0$ untuk setiap $z$ yang memenuhi $A^Tz=0$.

**Bukti.** Sistem konsisten tepat bila $b\in C(A)$. Dari teorema sebelumnya,

```math
C(A)=N(A^T)^\perp.
```

Kedua kondisi itu sama. Selesai.

Ini berlaku bahkan jika matriks nol, persegi panjang, singular atau rank penuh. Tidak ada asumsi bahwa invers matriks persegi tersedia.

Sebagai pemeriksaan, bila $z_1,\ldots,z_k$ basis kernel transpose, cukup memeriksa $z_i^Tb=0$ untuk setiap $i$ karena setiap $z$ merupakan kombinasi linear basis tersebut.

### Sertifikat inkonsistensi

Jika kita dapat menemukan $z$ dengan

```math
A^Tz=0,\qquad z^Tb\ne0,
```

maka sistem inkonsisten. Bukti tanpa eliminasi lanjut: bila $Ax=b$ mempunyai solusi, maka

```math
z^Tb=z^TAx=(A^Tz)^Tx=0,
```

kontradiksi.

Sebaliknya, jika sistem inkonsisten, karena $b\notin N(A^T)^\perp$, ada anggota kernel transpose yang dot product-nya dengan $b$ bukan nol. Jadi selalu ada sertifikat semacam itu dalam ruang berhingga.

Satu pilihan kanonik adalah residu ortogonal: tulis $b=p+r$, $p\in C(A)$, $r\in N(A^T)$. Jika tidak konsisten, $r\ne0$, dan

```math
r^Tb=r^T(p+r)=\|r\|^2\gt 0.
```

Sertifikat berbeda dari solusi; ia adalah bukti bahwa solusi tidak mungkin.

### Seluruh keluarga solusi

Jika ada solusi khusus $x_0$ dari $Ax=b$, maka untuk setiap $h\in N(A)$,

```math
A(x_0+h)=b.
```

Sebaliknya, jika $x$ merupakan solusi, $A(x-x_0)=0$, sehingga $x-x_0\in N(A)$. Jadi

```math
\{x:Ax=b\}=x_0+N(A).
```

Jika kernel trivial, solusi yang ada unik. Jika kernel tidak trivial dan sistem konsisten, ada tak berhingga solusi real yang berbeda.

Perhatikan bahwa formula ini memerlukan **keluarga seluruh kernel**, bukan hanya sebuah vektor homogen tetap apabila dimensi kernel lebih dari satu. Untuk basis $h_1,\ldots,h_s$ dari kernel, bentuk lengkapnya

```math
x=x_0+t_1h_1+\cdots+t_sh_s,\qquad
t_i\in\mathbb R.
```

### Kasus persegi: formulasi Fredholm klasik

Jika $A$ berukuran $n\times n$, terdapat dua kemungkinan struktural:

1. $A$ invertibel. Kedua kernel trivial dan setiap $b$ mempunyai solusi unik.
2. $A$ singular. Kedua kernel mempunyai dimensi sama yang positif karena rank $A$ sama dengan rank $A^T$. Sistem hanya konsisten untuk $b\perp N(A^T)$, dan ketika konsisten terdapat tak berhingga solusi.

Kondisi $b\perp N(A^T)$ berbeda dari $b\perp N(A)$ walaupun kedua kernel mempunyai dimensi sama. Mereka tidak harus merupakan subruang yang sama.

### Contoh persegi singular tidak simetris

Ambil

```math
A=\begin{bmatrix}1&2\\3&6\end{bmatrix}.
```

Kernel kanan:

```math
N(A)=\operatorname{span}\{(-2,1)\}.
```

Kernel kiri:

```math
N(A^T)=\operatorname{span}\{(-3,1)\}.
```

Syarat konsistensi adalah $-3b_1+b_2=0$, yakni $b_2=3b_1$.

Untuk $b=(2,6)$, pilih $x_0=(2,0)$. Semua solusi

```math
x=(2,0)+t(-2,1).
```

Untuk $b=(2,4)$, kondisi kernel kanan kebetulan terpenuhi karena $(-2,1)\cdot(2,4)=0$, tetapi kondisi kernel kiri tidak terpenuhi: $(-3,1)\cdot(2,4)=-2$. Sistem inkonsisten.

Contoh ini memperlihatkan mengapa transpose dalam alternatif Fredholm tidak boleh dihilangkan.

### Kasus persegi panjang

Ambil rank $r$ dari matriks $m\times n$.

| Kondisi | Kesimpulan |
| --- | --- |
| $r=m$ | Semua $b\in\mathbb R^m$ tercapai (surjektif) |
| $r\lt m$ | Hanya $b\perp N(A^T)$ yang tercapai |
| $r=n$ | Setiap $b$ yang tercapai memiliki solusi unik |
| $r\lt n$ | Setiap $b$ yang tercapai memiliki tak berhingga solusi |

Kedua pasangan kondisi berdiri sendiri: rank penuh baris menentukan keberadaan untuk **semua** $b$, rank penuh kolom menentukan keunikan **jika** solusi ada.

Untuk matriks tinggi $m\gt n$ dengan rank penuh kolom, kernel kanan trivial tetapi kernel kiri tidak trivial. Artinya beberapa $b$ tidak dapat dicapai, tetapi jika dapat dicapai solusi unik.

Untuk matriks lebar $n\gt m$ dengan rank penuh baris, kernel kiri trivial tetapi kernel kanan tidak trivial. Semua $b$ dapat dicapai, tetapi tak berhingga solusi masing-masing.

Matriks persegi adalah kasus khusus ketika kedua kondisi rank penuh terjadi bersamaan.

### Contoh matriks tinggi

Ambil $A$ berukuran $3\times2$:

```math
A=\begin{bmatrix}1&0\\0&1\\2&-1\end{bmatrix}.
```

Kolom independen. Kernel transpose adalah span dari $z=(-2,1,1)$, karena $A^Tz=(0,0)^T$.

Kriteria $-2b_1+b_2+b_3=0$, yakni $b_3=2b_1-b_2$. Untuk $b=(3,1,5)$ sistem konsisten dan solusi unik $(3,1)$. Untuk $b=(3,1,4)$ tidak konsisten; $z^Tb=-1$ menjadi sertifikat.

### Contoh matriks lebar

Ambil

```math
A=\begin{bmatrix}1&2&1\\0&1&-1\end{bmatrix}.
```

Rank 2, sama dengan jumlah baris. Maka setiap $b$ dapat dicapai. Kernel kanan dari $x_2-x_3=0$ dan $x_1+2x_2+x_3=0$ ialah $\operatorname{span}((-3,1,1))$.

Untuk $b=(4,2)$, pilih $x_3=0$, sehingga $x_2=2,x_1=0$. Keluarga

```math
x=(0,2,0)+t(-3,1,1).
```

Kernel kiri trivial karena rank penuh baris, sehingga tidak terdapat kendala ruas kanan nontrivial.

### Model dengan persamaan yang berkaitan

Misalnya pengukuran ideal memenuhi

```math
x+y=b_1,\qquad x-y=b_2,\qquad 2x=b_3.
```

Baris ketiga adalah jumlah baris pertama dan kedua. Maka setiap pembacaan yang kompatibel harus memenuhi $b_3=b_1+b_2$.

Vektor $z=(-1,-1,1)$ berada di kernel transpose dan memuat kendala tersebut. Jika data pengukuran $(3,1,5)$, misalnya, tidak ada solusi tepat.

Mengetahui sistem inkonsisten tidak berarti perhitungannya rusak. Bisa jadi data atau model tidak memungkinkan semua syarat dipenuhi bersama. Pada pembahasan kuadrat terkecil nanti, kita akan mencari keluaran terbaik yang dapat dicapai melalui proyeksi, tetapi metode itu bukan solusi tepat terhadap sistem inkonsisten.

## 9. Matriks Gram, definit positif, determinan Gram dan volume

### Definisi

Untuk vektor $a_1,\ldots,a_k$ di $\mathbb R^m$, definisikan matriks Gram

```math
G=(a_i\cdot a_j)_{i,j=1}^k.
```

Nama ini berasal dari matematikawan Jørgen Pedersen Gram. Matriks tersebut mencatat semua hasil kali titik antara vektor-vektor yang diberikan. Jika $A=[a_1\ \cdots\ a_k]$ berukuran $m\times k$, maka

```math
G=A^TA.
```

Entri $(i,j)$ dari hasil kali itu memang $a_i^Ta_j$. Matriks Gram berukuran $k\times k$, bukan $m\times m$, dan selalu simetris.

Contoh, $a=(1,2,0)$ dan $b=(2,1,2)$ memberi $a\cdot a=5$, $b\cdot b=9$, $a\cdot b=4$. Maka

```math
G=\begin{bmatrix}5&4\\4&9\end{bmatrix}.
```

### Semidefinit dan definit positif

Matriks real simetris $G$ disebut semidefinit positif (*positive semidefinite*, PSD) jika $x^TGx\ge0$ untuk semua $x$. Ia disebut definit positif (*positive definite*, PD) jika $x^TGx\gt 0$ untuk setiap $x\ne0$.

Kata definit menunjukkan ketegasan tanda bentuk kuadratik; "semi" mengizinkan nilai nol pada vektor bukan nol.

Matriks Gram selalu PSD, karena

```math
x^TGx=x^TA^TAx=\|Ax\|^2\ge0.
```

Ini juga membuktikan $G$ definit positif jika dan hanya jika kolom-kolom $A$ independen.

- Jika kolom independen, $Ax\ne0$ untuk $x\ne0$, jadi kuadrat norma positif.
- Jika kolom dependen, ada $x\ne0$ dengan $Ax=0$, sehingga $x^TGx=0$ dan syarat definit positif gagal.

### Kernel Gram

Kita memiliki identitas

```math
N(A^TA)=N(A).
```

Jika $Ax=0$, tentu $A^TAx=0$. Jika $A^TAx=0$, kalikan dari kiri dengan $x^T$. Hasilnya $\|Ax\|^2=0$, sehingga $Ax=0$.

Dengan demikian $A^TA$ invertibel tepat jika kolom $A$ independen. Dari rank-nullity pada domain sama,

```math
\operatorname{rank}(A^TA)=\operatorname{rank}A.
```

Bahkan $C(A^TA)=C(A^T)$: kedua ruang adalah komplemen ortogonal dari kernel yang sama, menggunakan teorema ruang kolom dan fakta Gram simetris.

### Determinan Gram

Determinan $\det G$ disebut determinan Gram atau Gramian. Beberapa buku memakai *Gramian* sebagai nama matriks $G$ sendiri; di sini kita membedakan matriks Gram ($G$) dan determinan Gram ($\det G$).

Karena $G$ selalu persegi, determinannya nol tepat jika $G$ singular, yaitu tepat jika kolom-kolom $A$ dependen. Kita akan membuktikan makna geometrisnya, tanpa mengasumsikan teorema faktorisasi QR penuh.

### Volume dua vektor

Untuk dua vektor $a,b$ dalam ruang Euclidean, luas jajargenjang yang dibangunnya adalah panjang alas $\|a\|$ dikali tinggi tegak lurus. Jika $a\ne0$, tinggi adalah norma residu setelah memproyeksikan $b$ pada $a$:

```math
h=b-\frac{a\cdot b}{a\cdot a}a.
```

Kuadrat luas:

```math
\|a\|^2\|h\|^2
=\|a\|^2\|b\|^2-(a\cdot b)^2
=\det\begin{bmatrix}a\cdot a&a\cdot b\\b\cdot a&b\cdot b\end{bmatrix}.
```

Jika $a=0$, luas dan determinan Gram keduanya nol, sehingga rumus tetap benar tanpa menggunakan proyeksi yang membagi dengan nol. Ini berlaku di $\mathbb R^m$ untuk semua $m$, bukan hanya tiga dimensi.

Untuk contoh $a=(1,2,0),b=(2,1,2)$, determinan Gram $45-16=29$. Luas $\sqrt{29}$.

### Volume umum melalui ortogonalitas

Untuk $k$ vektor independen di $\mathbb R^m$, dengan $k\le m$, volume $k$-dimensi dari paralelotop (*parallelotope*) yang dibentangnya didefinisikan sebagai hasil kali panjang alas dan tinggi-tinggi berturut-turut dalam subruang yang dibangun.

Uraian keberadaan basis ortonormal dari bagian 6 menghasilkan vektor ortogonal bukan nol $v_i$ dengan

```math
v_1=a_1,\qquad
v_j=a_j-\sum_{i\lt j}
\frac{a_j\cdot v_i}{v_i\cdot v_i}v_i.
```

Setiap $v_j$ adalah residu tegak lurus dari sisi ke-$j$ terhadap span sisi sebelumnya. Panjang $\|v_j\|$ adalah tinggi untuk langkah dimensi ke-$j$.

Maka

```math
\operatorname{Vol}_k=\prod_{j=1}^k\|v_j\|.
```

Persamaan konstruksi dapat disusun $A=VT$, dengan $V=[v_1\ \cdots\ v_k]$ dan $T$ segitiga atas satuan: setiap $a_j$ sama dengan $v_j$ ditambah kombinasi $v_i$ sebelumnya. Diagonal $T$ semuanya 1.

Karena kolom $V$ ortogonal,

```math
V^TV=\operatorname{diag}(\|v_1\|^2,\ldots,\|v_k\|^2).
```

Maka

```math
\begin{aligned}
\det(A^TA)
&=\det(T^TV^TVT)\\
&=\det(T^T)\det(V^TV)\det(T)\\
&=\prod_{j=1}^k\|v_j\|^2
=\operatorname{Vol}_k^2.
\end{aligned}
```

Kedua determinan $T$ dan $T^T$ bernilai 1. Jadi

```math
\boxed{\operatorname{Vol}_k=\sqrt{\det G}}.
```

Jika vektor dependen, bangun terletak pada subruang berdimensi kurang dari $k$ sehingga volume $k$-dimensi nol. Determinan Gram juga nol. Tidak perlu membagi dengan residu nol untuk menangani kasus ini.

Jika $k\gt m$, vektor selalu dependen, jadi volume $k$-dimensi yang dimaksud nol. Jika $k=1$, matriks Gram $[\|a_1\|^2]$ dan formulanya memberi panjang $\|a_1\|$. Untuk koleksi kosong, konvensi determinan matriks $0\times0$ dan hasil kali kosong bernilai 1 memberi volume nol dimensi 1; ini konvensi aljabar-geometri yang konsisten, bukan panjang atau luas fisik biasa.

### Relasi dengan determinan persegi

Jika $m=k$ dan $A$ persegi, maka

```math
\det(A^TA)=(\det A)^2,
```

sehingga $\operatorname{Vol}_m=|\det A|$, sesuai rumus sebelumnya. Untuk $m\gt k$, determinan $A$ biasa tidak terdefinisi, tetapi Gram tetap persegi dan mengukur volume dalam subruang yang dibentang.

Contoh tiga vektor di $\mathbb R^4$:

```math
a_1=(1,1,0,0),\quad
a_2=(1,0,1,0),\quad
a_3=(0,1,1,1).
```

Matriks Gram

```math
G=\begin{bmatrix}2&1&1\\1&2&1\\1&1&3\end{bmatrix}.
```

Determinan $2(6-1)-(3-1)+(1-2)=10-2-1=7$. Volume tiga dimensi $\sqrt7$, meskipun vektor berada dalam ruang empat dimensi.

### Akibat untuk perubahan pembangun

Jika kita mengganti kumpulan kolom dengan $A'=AS$ untuk matriks $S$ persegi berukuran $k$ invertibel, Gram baru

```math
G'=(AS)^TAS=S^TGS.
```

Jadi $\det G'=(\det S)^2\det G$. Volume dikalikan $|\det S|$. Jika transformasi ruang sekitar adalah ortogonal $Q$ dengan $Q^TQ=I$, maka $(QA)^T(QA)=G$. Jadi panjang, sudut, semua entri Gram dan volume dipertahankan.

Ini berbeda dari similaritas $S^{-1}GS$; perubahan Gram menggunakan transpose pada satu sisi, karena matriks Gram merepresentasikan hasil kali dalam antara pembangun, bukan matriks transformasi linear dari satu basis ke basis yang sama.

### Batas perhitungan praktis

Matriks $A^TA$ sangat berguna untuk menyelidiki independensi kolom. Akan tetapi, dalam aritmetika floating-point, kolom yang hampir dependen dapat membuat Gram dekat singular. Membentuk Gram secara eksplisit tidak selalu pilihan numerik terbaik untuk menyelesaikan sistem aproksimasi.

Unit berikutnya akan membangun Gram–Schmidt dan faktorisasi QR secara penuh, kemudian kuadrat terkecil. Bukti volume di sini hanya memerlukan lemma ortogonalisasi berhingga yang telah dijelaskan dan identitas determinan.


## Latihan bertahap

### A. Komplemen ortogonal dan dekomposisi

1. Tentukan komplemen ortogonal dari sumbu $x$ dalam $\mathbb R^2$.
2. Tentukan komplemen ortogonal dari bidang $x_3=0$ dalam $\mathbb R^3$.
3. Buktikan bahwa $W^\perp$ adalah subruang.
4. Jika $W=\operatorname{span}((1,2,3))$ pada $\mathbb R^3$, apakah $(2,-1,0)$ anggota $W^\perp$? Bagaimana dengan $(1,0,-1)$?
5. Tentukan basis $W^\perp$ untuk $W=\operatorname{span}((1,2,3))$.
6. Tentukan basis $W^\perp$ untuk $W=\operatorname{span}((1,0,1),(0,1,1))$.
7. Tentukan basis $W^\perp$ untuk $W=\operatorname{span}((1,0,1,0),(0,2,0,1))$ di $\mathbb R^4$.
8. Misalkan $W=\operatorname{span}(w_1,w_2,w_1+w_2)$. Mengapa cukup memeriksa ortogonalitas terhadap dua pembangun pertama?
9. Buktikan $W\cap W^\perp=\{0\}$.
10. Buktikan bahwa jika $x=p+r$ dan $x=q+s$, dengan $p,q\in W$ dan $r,s\in W^\perp$, maka $p=q,r=s$.
11. Jika $W\subseteq\mathbb R^7$ berdimensi 3, berapa dimensi $W^\perp$?
12. Tentukan $(W^\perp)^\perp$ untuk $W=\operatorname{span}((1,1,0))$ tanpa menghitung dua komplemen secara terpisah.
13. Untuk $W=\{x\in\mathbb R^3:2x_1-x_2+x_3=0\}$, dekomposisikan $b=(3,1,1)$ ke dalam $W$ dan $W^\perp$.
14. Hitung jarak $b$ ke $W$ pada soal 13 dan jelaskan keunikan titik terdekat.
15. Buktikan jika $U\subseteq W$ maka $W^\perp\subseteq U^\perp$.
16. Tentukan $(U+W)^\perp$ untuk $U=\operatorname{span}(e_1)$, $W=\operatorname{span}(e_2)$ di $\mathbb R^3$.
17. Buktikan $(U+W)^\perp=U^\perp\cap W^\perp$.
18. Jika sebuah subruang $W$ berdimensi 0, tentukan $W$ dan komplemennya.

### B. Ruang kolom dan kernel transpose

19. Untuk matriks $A$ ukuran $5\times3$ dengan rank 2, tentukan dimensi $C(A),N(A),C(A^T),N(A^T)$.
20. Untuk matriks $A$ ukuran $3\times6$ rank 3, tentukan empat dimensi tersebut.
21. Buktikan satu arah $z\in C(A)^\perp\Rightarrow A^Tz=0$ melalui hasil kali titik.
22. Buktikan arah balik.
23. Turunkan $N(A)=C(A^T)^\perp$ tanpa mengulang bukti dari awal.
24. Untuk

```math
A=\begin{bmatrix}
1&0\\
2&1\\
3&1
\end{bmatrix},
```

tentukan kedua kernel dan ruang kolom.
25. Untuk

```math
A=\begin{bmatrix}
1&2&0\\
2&4&0\\
0&0&1
\end{bmatrix},
```

tentukan kedua kernel serta basis ruang baris dan ruang kolom.
26. Untuk

```math
A=\begin{bmatrix}1&0&2\\0&1&-1\end{bmatrix},
```

tentukan $N(A)$, $N(A^T)$, dan dimensi kedua ruang kolom.
27. Buktikan rank baris sama dengan rank kolom melalui teorema komplemen dan rank-nullity.
28. Jika $A$ matriks nol berukuran $4\times2$, tentukan empat subruangnya.
29. Berikan contoh matriks persegi dengan $N(A)$ dan $N(A^T)$ berdimensi sama tetapi tidak identik.

### C. Fredholm dan konsistensi

30. Untuk $A=\begin{bmatrix}1&3\\2&6\end{bmatrix}$, tentukan kondisi pada $b=(b_1,b_2)$ agar sistem konsisten.
31. Gunakan soal 30 untuk mengklasifikasikan $b=(1,2)$ dan $b=(1,3)$; jika konsisten, tulis seluruh solusi.
32. Temukan sertifikat inkonsistensi bagi sistem soal 30 dengan $b=(1,3)$.
33. Untuk

```math
A=\begin{bmatrix}1&0\\0&1\\1&2\end{bmatrix},
\qquad b=\begin{bmatrix}2\\3\\8\end{bmatrix},
```

periksa konsistensi menggunakan kernel transpose dan cari solusi.
34. Ganti $b$ pada soal 33 menjadi $(2,3,9)^T$. Temukan sertifikat inkonsistensi.
35. Untuk

```math
A=\begin{bmatrix}
1&1&0&2\\
0&1&1&-1
\end{bmatrix},
\qquad
b=\begin{bmatrix}3\\2\end{bmatrix},
```

tentukan apakah setiap ruas kanan tercapai, lalu tulis seluruh solusi sistem yang diberikan.
36. Untuk matriks ukuran $6\times2$ dengan rank 2, jelaskan apakah solusi untuk setiap ruas kanan pasti ada dan apakah khusus yang konsisten unik.
37. Untuk matriks ukuran $2\times6$ dengan rank 2, jelaskan apakah setiap ruas kanan tercapai dan dimensi keluarga solusi.
38. Untuk matriks persegi berukuran 5 rank 3, berapa jumlah kendala independen pada $b$? Berapa jumlah parameter bebas jika konsisten?
39. Buktikan jika $Ax=b$ konsisten dengan solusi $x_0$, semua solusi tepat $x_0+N(A)$.
40. Jika $A^Tz=0$ dan $z^Tb=3$, buktikan bahwa tidak ada solusi.
41. Buktikan jika $b$ tidak berada di ruang kolom, residu $r=b-\operatorname{Proj}_{C(A)}b$ memberikan sertifikat inkonsistensi.

### D. Gram dan volume

42. Untuk $a=(2,1,0)$ dan $b=(1,0,3)$, hitung matriks Gram.
43. Tentukan determinan Gram pada soal 42, apakah kedua vektor independen, serta luas jajargenjang.
44. Hitung Gram untuk $a=(1,2),b=(2,4)$ dan jelaskan singularitas.
45. Untuk

```math
A=\begin{bmatrix}
2&0\\
1&1\\
0&2
\end{bmatrix},
```

hitung $A^TA$ dan tentukan apakah definit positif.
46. Buktikan $N(A^TA)=N(A)$ menggunakan kuadrat norma.
47. Jika $A$ berukuran $7\times4$ dengan rank 3, tentukan ukuran dan rank matriks Gram. Apakah invertibel?
48. Buktikan jika $A$ persegi, volume yang ditentukan kolomnya sama dengan akar determinan Gram dan dengan $|\det A|$.
49. Hitung volume tiga dimensi dari vektor $(1,0,0,1)$, $(0,1,0,1)$, dan $(0,0,1,1)$.
50. Hitung determinan Gram untuk $a=(1,0,0)$, $b=(1,1,0)$, $c=(2,1,0)$. Mengapa volume tiga dimensinya nol?
51. Jika $G$ Gram dua pembangun independen dan $\det G=16$, berapa luas jajargenjang? Jika pembangun pertama dikali 3 dan kedua dikali -2, berapa luas baru?
52. Jika $Q$ ortogonal, buktikan Gram dari kolom-kolom $QA$ sama dengan Gram kolom-kolom $A$.
53. Untuk satu vektor nol saja, tentukan Gram, determinan dan panjang yang dihasilkan. Jelaskan konvensi untuk kumpulan kosong.
54. Buktikan jika $m\lt k$ maka Gram dari $k$ vektor di $\mathbb R^m$ singular.

## Pembahasan latihan

### A. Komplemen ortogonal dan dekomposisi

1. Sumbu $y$, yaitu $\operatorname{span}((0,1))$.

2. Sumbu $z$, yaitu $\operatorname{span}((0,0,1))$.

3. Nol ortogonal terhadap semua $w$. Jika $z_1,z_2$ ortogonal terhadap semua $w$, maka $(\alpha z_1+\beta z_2)\cdot w=\alpha z_1\cdot w+\beta z_2\cdot w=0$. Jadi tertutup terhadap kombinasi linear.

4. $(2,-1,0)\cdot(1,2,3)=2-2+0=0$, jadi anggota. $(1,0,-1)$ memberi dot $1-3=-2$, bukan anggota.

5. Syarat $z_1+2z_2+3z_3=0$. Set $z_2=s,z_3=t$, maka basis $(-2,1,0)$ dan $(-3,0,1)$.

6. Syarat $z_1+z_3=0$ dan $z_2+z_3=0$. Set $z_3=t$; basis $(-1,-1,1)$.

7. Syarat $z_1+z_3=0$, $2z_2+z_4=0$. Pilih $z_3=s,z_2=t$, menghasilkan basis $(-1,0,1,0)$ dan $(0,1,0,-2)$.

8. Jika $z\cdot w_1=z\cdot w_2=0$, maka $z\cdot(w_1+w_2)=0$ melalui linearitas. Setiap anggota span merupakan kombinasi keduanya, sehingga syarat cukup.

9. Untuk $x$ dalam irisan, ia anggota $W$ sekaligus ortogonal terhadap seluruh $W$, termasuk dirinya. Maka $\|x\|^2=0$, sehingga $x=0$.

10. Selisih $p-q=s-r$ berada dalam irisan karena kedua subruang tertutup terhadap pengurangan. Irisan trivial, jadi $p=q,r=s$.

11. Dimensinya $7-3=4$.

12. Komplemen ganda sama dengan $W=\operatorname{span}((1,1,0))$.

13. Normal $n=(2,-1,1)$, $n\cdot b=6-1+1=6$ dan $n\cdot n=6$. Maka $r=n=(2,-1,1)$, dan $p=b-r=(1,2,0)$. Periksa $2(1)-2+0=0$.

14. Jarak $\|r\|=\sqrt6$. Untuk setiap $w\in W$, $\|b-w\|^2=\|r\|^2+\|p-w\|^2$. Kesamaan minimal tercapai hanya jika $w=p$.

15. Setiap anggota $W^\perp$ ortogonal terhadap semua $W$, termasuk setiap anggota $U$. Jadi ia anggota $U^\perp$.

16. $U+W$ adalah bidang $xy$, komplemennya sumbu $z=\operatorname{span}(e_3)$.

17. Jika $z$ ortogonal terhadap $U+W$, ambil $u+0$ dan $0+w$ untuk mendapat ortogonalitas terhadap kedua subruang. Sebaliknya jika $z$ ortogonal terhadap keduanya, $z\cdot(u+w)=0$ untuk setiap $u,w$.

18. Subruang dimensi nol hanya $\{0\}$; komplemennya seluruh ruang ambient.

### B. Ruang kolom dan kernel transpose

19. Rank 2. Dimensi ruang kolom $A$ adalah 2, kernel $n-r=1$, ruang kolom $A^T$ adalah 2, dan kernel transpose $m-r=3$.

20. Dimensi berturut-turut 3,3,3,0.

21. Untuk semua $x$, $Ax\in C(A)$, sehingga $0=z^TAx=(A^Tz)^Tx$. Pilih $x=A^Tz$. Kuadrat normanya nol, jadi $A^Tz=0$.

22. Jika $A^Tz=0$, untuk semua $x$, $z^TAx=(A^Tz)^Tx=0$. Setiap anggota ruang kolom berbentuk $Ax$, maka $z$ ortogonal terhadap ruang kolom.

23. Ganti $A$ dengan $A^T$ dalam $C(A)^\perp=N(A^T)$. Karena $(A^T)^T=A$, hasilnya $C(A^T)^\perp=N(A)$.

24. Kolom $c_1=(1,2,3)^T,c_2=(0,1,1)^T$ independen. Jadi $N(A)=\{0\}$, ruang kolom span kedua kolom tersebut. Kernel transpose memenuhi $z_1+2z_2+3z_3=0$, $z_2+z_3=0$. Set $z_3=t$, $z_2=-t$, $z_1=-t$. Basis $(-1,-1,1)^T$.

25. Kernel memenuhi $x_1+2x_2=0,x_3=0$, sehingga $N(A)=\operatorname{span}((-2,1,0))$. Kernel transpose memenuhi $z_1+2z_2=0,z_3=0$ juga, sehingga sama pada contoh ini. Ruang baris dibangun oleh $(1,2,0),(0,0,1)$. Ruang kolom dibangun oleh $(1,2,0),(0,0,1)$ karena kolom kedua dua kali pertama.

26. Dari $x_1=-2x_3,x_2=x_3$, diperoleh $N(A)=\operatorname{span}((-2,1,1))$. Rank 2, sehingga $N(A^T)=\{0\}$. Kedua ruang kolom memiliki dimensi 2.

27. $C(A^T)=N(A)^\perp$. Jadi $\dim C(A^T)=n-\dim N(A)=\operatorname{rank}A$ menurut rank-nullity. Ini membuktikan kesamaan rank.

28. $C(A)=\{0\}\subseteq\mathbb R^4$, $N(A)=\mathbb R^2$, $C(A^T)=\{0\}\subseteq\mathbb R^2$, $N(A^T)=\mathbb R^4$.

29. Ambil $A=\begin{bmatrix}1&0\\2&0\end{bmatrix}$. Kernel kanan span $(0,1)$, kernel kiri span $(-2,1)$. Keduanya berdimensi 1 tetapi berbeda.

### C. Fredholm dan konsistensi

30. Kernel transpose adalah span $(-2,1)$, sehingga kondisi $-2b_1+b_2=0$ atau $b_2=2b_1$.

31. Untuk $(1,2)$ konsisten. Persamaan $x_1+3x_2=1$ memberi solusi $(1-3t,t)$. Untuk $(1,3)$ inkonsisten.

32. Ambil $z=(-2,1)^T$. $A^Tz=(0,0)^T$ dan $z^Tb=1\ne0$, sehingga sertifikat terbukti.

33. Kernel transpose span $(-1,-2,1)$, karena $A^Tz=(z_1+z_3,z_2+2z_3)^T$. Dot product dengan $b$ adalah $-2-6+8=0$, jadi konsisten. Kolom independen dan dua baris atas langsung memberi $x=(2,3)$.

34. Untuk vektor $z$ sama, $z^Tb=-2-6+9=1\ne0$; sertifikat inkonsistensi.

35. Rank penuh baris, karena kolom pertama dan ketiga independen, sehingga setiap ruas kanan dicapai. Pilih $x_3=s,x_4=t$. Baris kedua memberi $x_2=2-s+t$. Baris pertama memberi $x_1=3-x_2-2t=1+s-3t$. Jadi $(1+s-3t,2-s+t,s,t)$.

36. Rank penuh kolom, kernel kanan trivial, sehingga setiap sistem konsisten mempunyai tepat satu solusi. Namun rank 2 kurang dari dimensi kodomain 6, sehingga beberapa ruas kanan tidak tercapai.

37. Rank penuh baris sehingga seluruh ruas kanan tercapai. Nullity $6-2=4$, sehingga setiap keluarga solusi memiliki empat parameter bebas.

38. Dimensi kernel transpose $5-3=2$, sehingga dua syarat ortogonalitas independen pada $b$. Nullity juga 2, jadi keluarga konsisten mempunyai dua parameter.

39. Jika $x=x_0+h$ dengan $Ah=0$, maka $Ax=b$. Sebaliknya, jika $Ax=b$, maka $A(x-x_0)=b-b=0$. Jadi $h=x-x_0$ berada di kernel. Kedua inklusi terbukti.

40. Jika ada solusi $x$, maka $3=z^Tb=z^TAx=(A^Tz)^Tx=0$, kontradiksi.

41. Residunya ortogonal terhadap $C(A)$, sehingga $A^Tr=0$. Karena $b$ di luar ruang kolom, $r\ne0$. Dengan $b=p+r$ dan $r\perp p$, didapat $r^Tb=\|r\|^2\gt 0$, memenuhi syarat sertifikat.

### D. Gram dan volume

42. $a\cdot a=5$, $a\cdot b=2$, $b\cdot b=10$. Gram $\begin{bmatrix}5&2\\2&10\end{bmatrix}$.

43. Determinan $50-4=46\gt 0$. Kedua pembangun independen. Luas $\sqrt{46}$.

44. Gram $\begin{bmatrix}5&10\\10&20\end{bmatrix}$ dengan determinan nol. Karena $b=2a$, kedua vektor dependen; Gram singular.

45. Gram $\begin{bmatrix}5&1\\1&5\end{bmatrix}$. Kolom $A$ independen, misalnya komponen pertama memaksa koefisien kolom pertama nol dalam kombinasi homogen; komponen ketiga kemudian memaksa koefisien kedua nol. Maka Gram PD.

46. $Ax=0$ mengimplikasikan $A^TAx=0$. Jika $A^TAx=0$, kalikan kiri dengan $x^T$, sehingga $\|Ax\|^2=0$. Maka $Ax=0$. Kedua kernel sama.

47. Gram berukuran $4\times4$, rank sama dengan rank $A$, yaitu 3. Tidak invertibel karena rank kurang dari 4.

48. Untuk $A$ persegi, $\det(A^TA)=\det A^T\det A=(\det A)^2$. Teorema volume Gram memberi akar nonnegatif $|\det A|$. Jika singular, kedua volume nol.

49. Matriks Gram memiliki diagonal 2 dan entri luar diagonal 1:

```math
G=\begin{bmatrix}2&1&1\\1&2&1\\1&1&2\end{bmatrix}.
```

Determinan $2(4-1)-(2-1)+(1-2)=6-1-1=4$. Volume 2.

50. Gram $\begin{bmatrix}1&1&2\\1&2&3\\2&3&5\end{bmatrix}$. Kolom ketiga adalah jumlah dua pertama karena $c=a+b$. Determinan nol; ketiga vektor berada di bidang, sehingga volume tiga dimensi nol.

51. Luas awal $\sqrt{16}=4$. Transformasi pembangun $S=\operatorname{diag}(3,-2)$ berdeterminan -6, sehingga luas dikali 6. Hasil 24.

52. $(QA)^T(QA)=A^TQ^TQA=A^TA$ karena $Q^TQ=I$.

53. Gram $[0]$, determinan nol, panjang nol. Untuk koleksi kosong, Gram berukuran $0\times0$ dengan determinan 1 (produk kosong), sehingga volume nol dimensi didefinisikan 1. Koleksi kosong berbeda dari koleksi dengan satu vektor nol.

54. Jika $k\gt m$, kolom $A$ tidak dapat semuanya independen karena rank maksimal $m$. Maka $N(A)$ tidak trivial; identitas kernel Gram menunjukkan $A^TA$ singular.

## Evaluasi mandiri

Maksimum 40, masing-masing 4 poin. Target penguasaan 32/40. Cantumkan ruang ambient dan syarat ortogonalitas, terutama pada sistem persegi panjang.

1. Untuk $W=\operatorname{span}((1,-1,2,0),(0,1,0,1))$ di $\mathbb R^4$, tentukan basis $W^\perp$ dan dimensi kedua subruang.
2. Buktikan dekomposisi langsung $\mathbb R^n=W\oplus W^\perp$ serta identitas $(W^\perp)^\perp=W$; jelaskan syarat definit positif.
3. Dekomposisikan $b=(2,3,-1)$ terhadap $W=\{x:x_1-2x_2+x_3=0\}$ dan hitung jaraknya dari $W$.
4. Untuk matriks

```math
A=\begin{bmatrix}
1&0&1\\
2&1&3\\
0&1&1\\
1&1&2
\end{bmatrix}
```

tentukan rank, basis kernel $A$ dan kernel transpose, serta dimensi ruang baris dan kolom.
5. Gunakan matriks soal 4 untuk menentukan apakah $b=(1,4,2,3)^T$ konsisten, lalu cari seluruh solusi.
6. Gunakan matriks soal 4 untuk menemukan sertifikat inkonsistensi bagi $b=(1,5,2,3)^T$.
7. Buktikan bahwa kondisi $b\perp N(A^T)$ ekuivalen dengan konsistensi untuk matriks persegi panjang. Jelaskan perbedaan rank penuh baris dan rank penuh kolom bagi keberadaan dan keunikan solusi.
8. Hitung Gram untuk $a=(2,0,1)$, $b=(1,1,0)$, $c=(0,1,2)$. Tentukan apakah PD, dan volume tiga dimensi.
9. Buktikan Gram PSD, $N(A^TA)=N(A)$, dan determinan Gram nol tepat jika kolom dependen.
10. Buktikan rumus volume Gram melalui vektor residu ortogonal $v_i$ serta bentuk $A=VT$, termasuk apa yang terjadi bila pembangun dependen atau koleksinya kosong.

## Pembahasan evaluasi

1. Syarat $z_1-z_2+2z_3=0$, $z_2+z_4=0$. Ambil $z_3=s,z_4=t$. Maka $z_2=-t,z_1=-2s-t$. Basis $(-2,0,1,0)$ dan $(-1,-1,0,1)$. Kedua ruang berdimensi 2.

2. Ambil basis ortonormal $q_i$ dari $W$, yang ada menurut lemma keberadaan. Untuk sembarang $x$, letakkan $p=\sum_i(x\cdot q_i)q_i$ dan $r=x-p$. Maka $p\in W$, $r$ ortogonal semua basis sehingga $r\in W^\perp$. Jika $z$ berada di kedua subruang, $z\cdot z=0$ sehingga $z=0$ karena definit positif. Ini menjamin keunikan dekomposisi. Gabungan basis menunjukkan $\dim W+\dim W^\perp=n$. Inklusi $W\subseteq(W^\perp)^\perp$ mengikuti simetri dot product, dan dimensi keduanya sama; maka identik.

3. Normal $n=(1,-2,1)$, $n^Tb=2-6-1=-5$, $\|n\|^2=6$. Jadi

```math
r=-\frac56(1,-2,1)
=\left(-\frac56,\frac53,-\frac56\right),
\quad
p=\left(\frac{17}6,\frac43,-\frac16\right).
```

Periksa $n\cdot p=(17-16-1)/6=0$. Jarak $\|r\|=5/\sqrt6$.

4. Kolom ketiga adalah jumlah kolom pertama dan kedua; dua kolom pertama independen. Maka rank 2, dan $N(A)=\operatorname{span}((-1,-1,1))$. Kernel transpose memenuhi

```math
z_1+2z_2+z_4=0,\qquad z_2+z_3+z_4=0.
```

Ambil $z_2=s,z_4=t$. Maka $z_1=-2s-t$, $z_3=-s-t$. Basis $(-2,1,-1,0)$ dan $(-1,0,-1,1)$. Ruang kolom dan ruang baris keduanya berdimensi 2.

5. Uji dot product $(-2,1,-1,0)\cdot b=-2+4-2=0$ dan $(-1,0,-1,1)\cdot b=-1-2+3=0$. Konsisten. Pilih solusi khusus $x_0=(1,2,0)$ dari dua kolom pertama. Seluruh solusi

```math
x=(1,2,0)+t(-1,-1,1),\qquad t\in\mathbb R.
```

6. Ambil $z=(-2,1,-1,0)$. Vektor ini anggota kernel transpose, sedangkan $z^Tb=-2+5-2=1\ne0$. Kontradiksi jika $Ax=b$ dianggap memiliki solusi.

7. Sistem konsisten tepat bila $b\in C(A)$. Teorema ruang kolom $C(A)^\perp=N(A^T)$, lalu komplemen ganda, memberi $C(A)=N(A^T)^\perp$. Jadi kondisi Fredholm tepat. Rank penuh baris ($r=m$) berarti semua ruas kanan tercapai. Rank penuh kolom ($r=n$) berarti kernel trivial, sehingga setiap sistem yang konsisten memiliki solusi unik. Untuk matriks persegi panjang, kedua kondisi dapat berbeda.

8. Matriks Gram

```math
G=\begin{bmatrix}5&2&2\\2&2&1\\2&1&5\end{bmatrix}.
```

Determinan $5(10-1)-2(10-2)+2(2-4)=45-16-4=25$. Karena determinan positif dan Gram selalu PSD, ia invertibel dan karena itu PD (kolom independen). Volume 5.

9. Untuk setiap $x$, $x^TA^TAx=\|Ax\|^2\ge0$, maka PSD. Jika $Ax=0$, tentu $A^TAx=0$. Sebaliknya $A^TAx=0$ memberi $\|Ax\|^2=0$ sehingga $Ax=0$. Jadi kernel sama. Determinan Gram nol tepat bila kernel Gram tak trivial, ekuivalen dengan kernel $A$ tak trivial, yakni adanya relasi kolom dependen.

10. Jika pembangun independen, kurangi masing-masing proyeksi pada span pembangun sebelumnya untuk menghasilkan residu ortogonal bukan nol $v_i$. Panjang residu ini adalah tinggi berturut-turut, sehingga volume adalah produk normanya. Susun $A=VT$ dengan $T$ segitiga atas satuan, karena setiap $a_i$ sama dengan $v_i$ ditambah kombinasi residu sebelumnya. Maka

```math
\det(A^TA)=\det(T^TV^TVT)
=\prod_i\|v_i\|^2.
```

Akar nonnegatifnya volume. Jika pembangun dependen, bangun mempunyai dimensi lebih rendah dan volume sesuai jumlah pembangun nol. Gram singular, sehingga determinannya nol. Untuk kumpulan kosong, produk kosong dan determinan matriks $0\times0$ didefinisikan satu, menghasilkan volume nol dimensi satu.

### Remediasi

- Soal 1–3 salah: ulangi pemeriksaan ortogonalitas pada pembangun dan bukti jumlah langsung.
- Soal 4–7 salah: pastikan ruang ambient yang benar, terutama perbedaan $N(A)$ dengan $N(A^T)$, serta rank penuh baris vs kolom.
- Soal 8–10 salah: ulangi bentuk kuadrat $x^TGx$, bukti kernel, dan beda volume dengan kuadrat volume.

## Kredit sumber dan batas cakupan

R5a Philip Korman, *Lectures on Linear Algebra and its Applications*, 15 Agustus 2023, Bab 5 §5.2 hlm. cetak 134–143 (PDF 140–149). Hlm. 134–137: basis ortogonal, proyeksi, ortogonalitas pada basis dan komplemen; hlm. 138–139: dua inklusi teorema ruang kolom dan alternatif Fredholm persegi; hlm. 140: identitas Gram dalam persamaan normal yang dikembangkan lebih jauh pada kuadrat terkecil; hlm. 142–143: latihan dimensi komplemen, komplemen ganda, jarak minimum, independensi, invertibilitas Gram dan determinan Gram.

Naskah ini memperkuat hasil sumber dengan bukti keberadaan basis ortonormal secara berhingga, kelengkapan dan keunikan dekomposisi, perluasan alternatif Fredholm ke matriks persegi panjang, sertifikat inkonsistensi, serta keluarga solusi penuh $x_0+N(A)$ (bukan hanya satu arah homogen yang dipilih tetap). Bukti volume Gram melalui residu merupakan perluasan matematis dari latihan determinan Gram, tanpa mengklaim penyelesaian algoritma Gram–Schmidt/QR penuh.

Seluruh contoh dan latihan disusun secara orisinal. Cakupan LA08.06–LA08.09. Gram–Schmidt secara algoritmik, QR, kuadrat terkecil dan pembahasan stabilitas numerik merupakan materi lanjutan.
