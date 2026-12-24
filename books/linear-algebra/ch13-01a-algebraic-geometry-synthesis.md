# Bab 13.1 A — Sintesis aljabar linear dan geometri

Pada akhir domain aljabar linear, kita kembali ke persoalan awal: bagaimana mengekspresikan titik, arah, jarak, dan perubahan bentuk dengan aljabar?

Bab ini menghubungkan basis, rank, determinan, transformasi, hasil kali dalam, dan nilai eigen. Tujuan kita adalah melihat bagaimana konsep-konsep yang sebelumnya dipelajari secara terpisah menjadi satu sistem pengetahuan.

**Rujukan:** R5a, Philip Korman, *Lectures on Linear Algebra and its Applications*, revisi 15 Agustus 2023, khususnya §§2.4–2.5, 3.2–3.3.1, 4.3, 5.3.2, 5.4–5.6, yang telah diaudit pada bab terkait. R5b, revisi lengkap 20 Agustus 2023 [naskah penulis](https://homepages.uc.edu/~kormanp/Text1.pdf), §7.1 halaman cetak 254–263 dan §§7.5–7.6 halaman 284–296 (PDF fisik 260–269 dan 290–302), dibaca untuk hubungan aljabar dengan Hessian, metrik tangen dan kelengkungan utama. R8, Serge Lang dan Gene Murrow, *Geometry: A High School Course*, edisi kedua (1988), Bab 10–12, menghubungkan kembali vektor, proyeksi, transformasi, dan isometri yang telah dipelajari di Basic Math. Pembahasan kalkulus multivariabel tentang Hessian dan permukaan merupakan jembatan konseptual menuju Calculus II, bukan klaim bahwa teori tersebut sudah dibuktikan lengkap di sini.

## LA13.01 — Kerangka koordinat, rank, orientasi, dan transformasi

### Vektor bukan daftar angka yang mutlak

Di $\mathbb R^n$, suatu basis berurutan $\mathcal B=(b_1,\ldots,b_n)$ memberikan koordinat bagi setiap vektor. Jika $B=[b_1\ \cdots\ b_n]$, koordinat $c=[v]_{\mathcal B}$ memenuhi

```math
v=Bc,\qquad c=B^{-1}v.
```

Di sini $v$ dituliskan dalam koordinat standar. Basis harus independen dan menjangkau ruang agar $B^{-1}$ ada.

Kita dapat memahami **kerangka** atau *frame* afin dengan menambahkan titik asal $o$ yang mungkin tidak sama dengan titik nol standar. Jika suatu titik $p$ memiliki koordinat lokal $c$ pada kerangka $(o,\mathcal B)$, artinya

```math
p=o+Bc.
```

Sebaliknya $c=B^{-1}(p-o)$.

Jika dua titik $p,q$ ditulis dalam kerangka yang sama, selisihnya adalah $p-q=B(c_p-c_q)$. Titik asal hilang ketika kita mengambil perpindahan. Karena itu transformasi titik dan transformasi vektor arah harus dibedakan.

Contoh kerangka bidang dengan asal $o=(2,-1)^T$, basis $b_1=(1,1)^T$, $b_2=(0,2)^T$.

Titik berkoordinat lokal $(3,2)^T$ memiliki posisi standar

```math
p=(2,-1)^T+3(1,1)^T+2(0,2)^T=(5,6)^T.
```

Namun vektor dengan koordinat lokal yang sama berpindah sebanyak $(3,7)^T$; ia tidak ditambah titik asal.

### Berpindah antara dua kerangka

Misalkan kerangka pertama $(o,B)$ dan kerangka kedua $(\widetilde o,\widetilde B)$, dengan kedua matriks basis invertibel.

Jika koordinat titik yang sama pada kerangka pertama adalah $c$ dan pada kerangka kedua $\widetilde c$, maka

```math
o+Bc=\widetilde o+\widetilde B\widetilde c.
```

Selesaikan:

```math
\widetilde c=\widetilde B^{-1}Bc+\widetilde B^{-1}(o-\widetilde o).
```

Untuk vektor arah, yang berubah hanya komponen linear $\widetilde B^{-1}B$.

Ini adalah **perubahan koordinat pasif**: titik geometris tidak dipindahkan, yang berubah adalah deskripsi angkanya. Transformasi aktif, sebaliknya, benar-benar memetakan titik atau vektor ke objek lain.

Sebagai contoh, roda koordinat diputar sementara sebuah titik tetap diam adalah perubahan pasif. Memutar titik relatif terhadap kerangka tetap adalah transformasi aktif. Rumus keduanya dapat melibatkan matriks invers satu sama lain, sehingga perlu menyatakan arah hubungan dengan jelas.

### Representasi transformasi dalam kerangka

Jika $T:\mathbb R^n\to\mathbb R^m$ linear dengan matriks standar $A$, dan basis masukan serta keluaran memiliki matriks $B$ dan $C$, maka

```math
[T(v)]_{\mathcal C}=C^{-1}AB[v]_{\mathcal B}.
```

Matriks representasi adalah $C^{-1}AB$. Jika masukan dan keluaran merupakan ruang sama dengan basis sama, maka $B^{-1}AB$ adalah keserupaan, sebagaimana LA07.

Jika $C$ hanya terdiri dari $r$ vektor independen di $\mathbb R^m$ dengan $r\lt m$, ia bukan matriks basis seluruh ruang, sehingga $C^{-1}$ biasa tidak ada. Namun setiap vektor dalam span kolom $C$ masih memiliki koordinat unik; koordinat dapat dicari melalui sistem $Cc=y$.

### Komposisi transformasi

Untuk transformasi linear $T(x)=Ax$ dan $S(y)=By$ dengan ukuran yang sesuai,

```math
(S\circ T)(x)=B(Ax)=(BA)x.
```

Matriks transformasi yang dilakukan pertama berada paling dekat dengan vektor.

Jika transformasi mengandung translasi, ia berbentuk afin

```math
F(x)=Ax+a,\qquad G(y)=By+b.
```

Kata **afin** berasal dari Latin *affinis*, berkaitan atau bertetangga. Transformasi afin mempertahankan kombinasi yang koefisiennya berjumlah satu, tetapi umumnya tidak mempertahankan titik asal.

Komposisi memberi

```math
(G\circ F)(x)=BAx+(Ba+b).
```

Contoh di bidang, pertama putar 90 derajat berlawanan jarum jam dengan $R=\begin{bmatrix}0&-1\\1&0\end{bmatrix}$, lalu translasi $a=(2,1)^T$. Transformasi total $F(x)=Rx+a$.

Untuk $p=(3,0)^T$, hasilnya $(2,4)^T$. Jika urutan dibalik, $R(p+a)=R(5,1)^T=(-1,5)^T$. Kedua hasil berbeda.

Sebagai representasi aljabar, kita dapat menggabungkan translasi dan bagian linear dengan menambah satu koordinat tetap satu:

```math
\begin{bmatrix}A&a\\0&1\end{bmatrix}
\begin{bmatrix}x\\1\end{bmatrix}
=\begin{bmatrix}Ax+a\\1\end{bmatrix}.
```

Ini koordinat homogen afin, berbeda dari representasi titik projektif umum yang sudah diperkenalkan dalam geometri. Untuk vektor perpindahan, koordinat tambahan nol menghasilkan $(Ax,0)^T$ sehingga translasi tidak ikut memengaruhi arah.

### Invers dan rank: apakah transformasi dapat dipulihkan?

Jika transformasi afin $F(x)=Ax+a$ dengan $A$ persegi invertibel, inversnya

```math
F^{-1}(y)=A^{-1}(y-a).
```

Periksa kedua arah: $F^{-1}(F(x))=x$ dan $F(F^{-1}(y))=y$.

Jika $A$ singular, tidak ada invers dua sisi. Ambil $v\ne0$ dalam kernel $A$. Maka $F(x+v)=F(x)$, sehingga dua titik berbeda dipetakan ke titik sama.

Rank menyatakan dimensi ruang jangkauan bagian linear. Citra transformasi afin adalah $a+C(A)$, translasi ruang kolom. Jika rank $A=r$, citra tersebut berdimensi afin $r$.

Untuk $A$ persegi panjang $m\times n$, transformasi linear injektif tepat jika rank $n$, dan surjektif tepat jika rank $m$. Jika $n\gt m$, injektivitas tidak mungkin. Jika $m\gt n$, surjektivitas tidak mungkin.

Contoh proyeksi $\mathbb R^3\to\mathbb R^2$ yang menghapus koordinat ketiga mempunyai rank dua, kernel span $(0,0,1)^T$. Semua titik yang hanya berbeda koordinat ketiga mempunyai gambar sama. Tidak ada cara membangun invers yang menentukan koordinat hilang tanpa informasi tambahan.

### Orientasi dan determinan

Untuk basis berurutan di $\mathbb R^n$, tanda $\det B$ menentukan orientasi relatif terhadap basis standar. **Orientasi** berasal dari Latin *oriens*, arah terbit; dalam aljabar, ia membedakan dua kelas susunan basis menurut tanda determinan.

- $\det B\gt 0$: orientasi sama dengan standar.
- $\det B\lt 0$: orientasi terbalik.
- $\det B=0$: daftar kolom bukan basis, sehingga tidak menentukan orientasi ruang penuh.

Untuk transformasi linear invertibel $A$, determinan dari basis yang ditransformasi adalah

```math
\det(AB)=\det A\,\det B.
```

Maka tanda $\det A$ menunjukkan apakah orientasi dipertahankan atau dibalik. Nilai mutlak $|\det A|$ adalah faktor perubahan volume berdimensi sama, sebagaimana geometri determinan dan produk rangkap pada bab sebelumnya.

Di bidang, determinan dua vektor sisi $u,v$ adalah luas berarah jajaran genjang; tanda menunjukkan urutan orientasi. Di ruang tiga dimensi, $\det[u\ v\ w]=u\cdot(v\times w)$ merupakan volume berarah. Jika tanda nol, ketiga vektor dependen dan volume ruang hilang.

Untuk komposisi $BA$, tanda determinan adalah produk tanda. Dua transformasi pembalik orientasi menghasilkan transformasi yang mempertahankannya, jika keduanya invertibel.

Contoh refleksi terhadap sumbu horizontal $F=\operatorname{diag}(1,-1)$ dan rotasi $R$ sama-sama ortogonal. Refleksi $\det F=-1$, rotasi $\det R=1$; komposisi $RF$ memiliki determinan minus satu.

### Metrik di basis nonortonormal

Jika $v=Bc$ dan $w=Bd$, maka

```math
v\cdot w=c^TB^TBd.
```

Matriks $G=B^TB$ adalah matriks Gram basis. Ia menentukan cara menghitung panjang dan sudut dari koordinat yang mungkin bukan ortonormal.

Untuk basis $b_1=(2,0)^T$, $b_2=(1,1)^T$,

```math
B=\begin{bmatrix}2&1\\0&1\end{bmatrix},\qquad
G=\begin{bmatrix}4&2\\2&2\end{bmatrix}.
```

Koordinat $c=(1,1)^T$ mewakili vektor fisik $(3,1)^T$. Norma kuadratnya adalah $c^TGc=10$, bukan $c^Tc=2$.

Jika $M$ matriks transformasi dalam basis yang sama, syarat mempertahankan hasil kali dalam adalah

```math
M^TGM=G.
```

Buktinya: sesudah transformasi, hasil kali dalam koordinat menjadi $(Mc)^TG(Md)=c^TM^TGMd$. Kesamaan untuk setiap $c,d$ ekuivalen dengan kondisi tersebut.

Jika basis ortonormal, $G=I$ dan kita mendapat syarat biasa $M^TM=I$.

Analog untuk self-adjoint adalah $M^TG=GM$, sebagaimana LA10.01. Perbedaan antara isometri dan self-adjoint penting: persamaan pertama memuat perkalian dengan $M$ di kedua sisi metrik, persamaan kedua hanya menyatakan operator dan adjointnya sama.

### Arah normal berubah dengan aturan berbeda

Misalkan bidang atau garis melalui suatu titik memiliki vektor normal $n\ne0$. Setiap arah tangen $v$ memenuhi $n^Tv=0$.

Jika kita menerapkan transformasi linear invertibel $A$, arah tangen baru adalah $Av$. Agar tetap tegak lurus, normal baru dapat dipilih

```math
\widetilde n=A^{-T}n.
```

Periksa:

```math
\widetilde n^T(Av)=n^TA^{-1}Av=n^Tv=0.
```

Normal dapat dinormalisasi jika diperlukan. Transformasi normal secara umum bukan $An$, kecuali dalam keadaan khusus seperti transformasi ortogonal (ketika $A^{-T}=A$), atau ketika keduanya sejajar.

Untuk persamaan bidang $n^Tx=d$ dan transformasi afin $y=Ax+a$, gunakan $x=A^{-1}(y-a)$:

```math
(A^{-T}n)^Ty=d+(A^{-T}n)^Ta.
```

Jika $A$ singular, aturan invers transpose tidak berlaku. Kita harus menganalisis citra bidang sebagai subruang atau ruang afin baru; dimensinya bisa menurun.

Contoh $A=\operatorname{diag}(2,1)$ dan garis $x+y=1$. Normal asal $(1,1)^T$. Normal baru $(1/2,1)^T$, sehingga persamaan gambar garis adalah $y_1/2+y_2=1$. Arah awal $(1,-1)^T$ berubah menjadi $(2,-1)^T$, benar-benar tegak lurus normal baru.

Pengetahuan ini menyatukan rank, sistem persamaan, transformasi, hasil kali dalam, dan determinan. Semua dibuktikan secara aljabar tanpa mengandalkan perangkat lunak atau prosedur grafis tertentu.

## LA13.02 — Bentuk kuadrat, metrik tangen, dan arah utama

### Bentuk kuadrat sebagai deskripsi lokal

Bentuk kuadrat $x^TAx$ dengan $A$ simetris menggambarkan bagaimana suatu besaran berubah secara kuadratik terhadap arah $x$.

Dalam geometri elips, bentuk $x^TAx=1$ untuk $A$ PD mendefinisikan kurva atau permukaan elipsoid. Diagonalisasi ortogonal memilih sumbu yang menghilangkan suku silang. Arah eigen menunjukkan arah utama dan nilai eigen menentukan skala.

Contoh $A=\begin{bmatrix}5&2\\2&5\end{bmatrix}$ mempunyai nilai eigen $7$ pada $(1,1)^T$, dan $3$ pada $(1,-1)^T$. Elips $x^TAx=1$ mempunyai semisumbu $1/\sqrt7$ dan $1/\sqrt3$ sepanjang arah satuan tersebut.

Namun jika kita memakai sebuah basis nonortonormal, panjang fisik direpresentasikan oleh bentuk kuadrat $x^TBx$ dengan $B$ PD, bukan selalu $x^Tx$.

Pertanyaan arah dengan nilai terbesar dari $x^TAx$ per panjang kuadrat fisik menjadi

```math
\mathcal R_{A,B}(x)=\frac{x^TAx}{x^TBx},
\qquad x\ne0,\quad A=A^T,\ B=B^T\gt 0.
```

Ini adalah hasil bagi Rayleigh tergeneralisasi yang telah dibahas sebelumnya. Kita akan menerapkannya pada kerangka geometri.

### Nilai eigen tergeneralisasi dan koreksi metrik

Arah yang menjadi ekstrem hasil bagi tersebut dapat ditentukan melalui

```math
Ax=\lambda Bx,\qquad x\ne0.
```

Karena $B$ invertibel, ini ekuivalen dengan $B^{-1}Ax=\lambda x$.

Namun $B^{-1}A$ tidak harus simetris dalam koordinat standar, meskipun $A,B$ simetris. Contoh $B=\operatorname{diag}(2,1)$ dan $A=\begin{bmatrix}0&1\\1&0\end{bmatrix}$:

```math
B^{-1}A=\begin{bmatrix}0&1/2\\1&0\end{bmatrix}.
```

Matriks ini tidak simetris. R5b p288 menggunakan simetri $B^{-1}A$ dalam alasan nilai eigen real; rumusan yang benar ialah $B^{-1}A$ self-adjoint terhadap metrik $B$ karena $(B^{-1}A)^TB=B(B^{-1}A)=A$.

Untuk memperoleh matriks simetris dalam koordinat Euclidean, ambil akar kuadrat PD dari $B$. Gunakan $y=B^{1/2}x$. Maka

```math
B^{-1/2}AB^{-1/2}y=\lambda y.
```

Matriks $C=B^{-1/2}AB^{-1/2}$ real simetris. Teorema spektral menjamin nilai eigen real dan basis ortonormal $y_i$. Vektor $x_i=B^{-1/2}y_i$ menjadi basis $B$-ortonormal karena

```math
x_i^TBx_j=y_i^Ty_j=\delta_{ij}.
```

Dalam basis ini, kedua bentuk kuadrat sederhana sekaligus:

```math
x=\sum_i c_ix_i
\quad\Longrightarrow\quad
x^TBx=\sum_i c_i^2,\qquad
x^TAx=\sum_i\lambda_i c_i^2.
```

Hasil bagi merupakan rata-rata berbobot nilai eigen. Minimumnya nilai eigen terkecil, maksimumnya nilai terbesar, dan semua arah dalam ruang eigen ekstrem yang bersesuaian mencapai hasil tersebut. Jika nilai ekstrem berulang, arah ekstrem tidak tunggal.

### Contoh aljabar dengan metrik nonstandar

Ambil

```math
A=\begin{bmatrix}4&2\\2&2\end{bmatrix},\qquad
B=\begin{bmatrix}4&0\\0&1\end{bmatrix}.
```

Akar positif $B^{1/2}=\operatorname{diag}(2,1)$. Matriks simetris tereduksi

```math
C=B^{-1/2}AB^{-1/2}
=\begin{bmatrix}1&1\\1&2\end{bmatrix}.
```

Polinomial karakteristik $t^2-3t+1$ memberi $\lambda_\pm=(3\pm\sqrt5)/2$.

Untuk tiap nilai eigen $\lambda$, persamaan $(1-\lambda)y_1+y_2=0$ memberi arah $y=(1,\lambda-1)^T$, sehingga arah koordinat awal $x=(1/2,\lambda-1)^T$.

Dalam metrik $B$, panjang kuadrat arah ini adalah $4(1/2)^2+(\lambda-1)^2=1+(\lambda-1)^2$. Ia dapat dinormalisasi dengan membagi akar bilangan tersebut.

Nilai ekstrem hasil bagi adalah $\lambda_-,\lambda_+$. Menghitung nilai eigen biasa dari $A$ saja akan memberi angka berbeda karena penyebut bukan metrik identitas.

### Tangent plane sebagai ruang koordinat lokal

Untuk geometri permukaan, bayangkan sebuah permukaan halus dengan parameter lokal $u,v$. Pada satu titik, tersedia dua vektor tangen independen $p,q$ di $\mathbb R^3$. Kalkulus multivariabel biasanya menuliskan $p=\sigma_u$, $q=\sigma_v$ dari parameterisasi $\sigma(u,v)$. Di sini kita anggap kedua vektor tersebut sudah diberikan.

Setiap vektor dalam bidang tangen dapat ditulis $t=p\xi+q\eta$. Namakan $T=[p\ q]$ (ukuran $3\times2$) dan $x=(\xi,\eta)^T$, sehingga $t=Tx$.

Hasil kali titik fisik antara dua vektor tangen $Tx,Ty$ adalah

```math
(Tx)\cdot(Ty)=x^T(T^TT)y.
```

Maka matriks Gram lokal

```math
B=T^TT=\begin{bmatrix}p\cdot p&p\cdot q\\p\cdot q&q\cdot q\end{bmatrix}
=\begin{bmatrix}E&F\\F&G\end{bmatrix}
```

disebut matriks **bentuk fundamental pertama** (*first fundamental form*).

Istilah fundamental menunjuk struktur dasar; bentuk pertama mengukur jarak, sudut, dan luas infinitesimal dalam koordinat permukaan. Pada tingkat aljabar, ia adalah metrik Gram untuk basis tangen.

Karena $p,q$ independen, rank $T=2$ dan $Tx\ne0$ untuk $x\ne0$. Maka $x^TBx=\|Tx\|^2\gt 0$. Jadi $B$ PD dan $EG-F^2\gt 0$.

Lebih jauh, identitas Lagrange untuk hasil kali silang memberi

```math
EG-F^2=\|p\times q\|^2.
```

Jika $p,q$ dependen, $B$ singular dan tidak dapat berfungsi sebagai metrik PD pada pasangan koordinat itu. Inilah alasan aljabar bahwa sebuah parameterisasi permukaan memerlukan rank dua pada titik reguler.

Contoh $p=(1,0,0)^T$, $q=(1,2,0)^T$.

```math
T=\begin{bmatrix}1&1\\0&2\\0&0\end{bmatrix},\qquad
B=\begin{bmatrix}1&1\\1&5\end{bmatrix}.
```

Untuk $x=(1,1)^T$, vektor fisik $p+q=(2,2,0)^T$. Panjang kuadratnya delapan, sama dengan $x^TBx=8$. Koordinat $(1,1)$ sendiri memiliki panjang Euclidean kuadrat dua, tetapi panjang fisiknya berbeda karena basis tangen miring.

### Bentuk fundamental kedua sebagai data simetris

Kalkulus II akan menjelaskan bagaimana permukaan melengkung keluar dari bidang tangennya. Jika vektor normal satuan $n$ telah dipilih, bentuk fundamental kedua dibentuk dari komponen normal turunan kedua parameterisasi.

Nama koefisien yang umum adalah

```math
L=n\cdot\sigma_{uu},\qquad
M=n\cdot\sigma_{uv},\qquad
N=n\cdot\sigma_{vv}.
```

Untuk saat ini, anggap $L,M,N$ merupakan data real yang telah diberikan. Matriksnya

```math
A=\begin{bmatrix}L&M\\M&N\end{bmatrix}.
```

Matriks ini simetris. Jika normal dipilih berlawanan, $n$ menjadi $-n$, maka seluruh koefisien $A$ berubah tanda, sedangkan metrik $B$ tetap.

Dalam kalkulus permukaan, kelengkungan normal sepanjang arah tangen $Tx$ diberikan oleh

```math
\kappa_n(x)=\frac{x^TAx}{x^TBx},
\qquad x\ne0.
```

Persamaan ini di sini adalah jembatan dari data permukaan, bukan derivasi kalkulus lengkap. Penyebut positif berasal dari panjang kuadrat arah, sehingga hasil bagi tidak bergantung skala parameter arah.

### Operator kelengkungan dan arah utama

Matriks representasi operator yang bersangkutan di basis tangen adalah

```math
W=B^{-1}A.
```

Walaupun $W$ dapat nonsimetris dalam koordinat biasa, ia self-adjoint terhadap metrik $B$, sehingga memiliki basis eigen $B$-ortonormal.

Nilai eigen pasangan $(A,B)$ disebut kelengkungan utama (*principal curvatures*) $k_1,k_2$ (untuk normal dan konvensi tanda yang telah dipilih).

Jika $Ax_i=k_iBx_i$, arah utama fisik adalah $t_i=Tx_i$. Karena $x_1,x_2$ dapat dipilih $B$-ortonormal,

```math
t_i\cdot t_j=x_i^TBx_j=\delta_{ij}.
```

Maka kedua arah tangen fisik benar-benar satuan dan saling tegak lurus, meskipun koordinat $x_1,x_2$ sendiri tidak tampak ortogonal dengan hasil kali titik standar.

Jika $k_1=k_2=k$, karena operator dapat didiagonalisasi, $W=kI$, jadi $A=kB$. Hasil bagi kelengkungan bernilai $k$ pada semua arah tak nol; tidak ada sepasang arah utama unik. Titik permukaan seperti itu sering disebut *umbilic*; pembahasan geometri lebih luas menyusul.

### Contoh dengan metrik miring

Gunakan $T$ dan $B$ dari contoh basis tangen sebelumnya:

```math
T=\begin{bmatrix}1&1\\0&2\\0&0\end{bmatrix},\quad
B=\begin{bmatrix}1&1\\1&5\end{bmatrix}.
```

Misalkan data bentuk kedua adalah $A=\begin{bmatrix}2&2\\2&14\end{bmatrix}$. Maka

```math
\det(A-kB)=
(2-k)(14-5k)-(2-k)^2
=4(2-k)(3-k).
```

Kelengkungan utama adalah dua dan tiga.

Untuk $k_1=2$, matriks $A-2B=\begin{bmatrix}0&0\\0&4\end{bmatrix}$, sehingga pilih $x_1=(1,0)^T$, yang sudah $B$-unit.

Untuk $k_2=3$, $A-3B=\begin{bmatrix}-1&-1\\-1&-1\end{bmatrix}$, sehingga pilih $x_2=(-1/2,1/2)^T$. Norma $B$-nya satu dan $x_1^TBx_2=0$.

Arah fisik $Tx_1=(1,0,0)^T$ dan $Tx_2=(0,1,0)^T$. Kedua arah ortonormal fisik, padahal koordinat $x_1,x_2$ memiliki hasil kali titik biasa $-1/2$.

### Kelengkungan Euler dan invarian

Jika $t_1,t_2$ adalah arah utama satuan, sebuah arah tangen satuan dapat ditulis

```math
t=t_1\cos\theta+t_2\sin\theta
```

untuk sudut berarah $\theta$. Karena koordinatnya $x=x_1\cos\theta+x_2\sin\theta$, kita memperoleh

```math
\kappa_n(\theta)=k_1\cos^2\theta+k_2\sin^2\theta.
```

Pembuktiannya murni aljabar setelah data $A,B$ diberikan: penyebut satu oleh $B$-ortonormalitas, suku silang pembilang nol karena $Ax_i=k_iBx_i$.

Hasil ini adalah bagian aljabar dari rumus kelengkungan normal Euler. Ia menyatakan bahwa kelengkungan arah lain berada di antara kedua kelengkungan utama.

Kelengkungan Gaussian didefinisikan $K=k_1k_2$, dan kelengkungan rata-rata dengan konvensi biasa $H=(k_1+k_2)/2$. Dari trace dan determinan operator $W=B^{-1}A$,

```math
K=\det W=\frac{\det A}{\det B}
=\frac{LN-M^2}{EG-F^2},\qquad
H=\frac12\operatorname{tr}W.
```

Jika normal dibalik, $W$ berubah ke $-W$, sehingga kedua kelengkungan individu berbalik tanda (dan urutannya bertukar), $K$ tetap, sedangkan $H$ berganti tanda.

Jika basis tangen diganti $T'=TS$ dengan $S$ invertibel, bentuk pertama dan kedua berubah melalui kongruensi

```math
B'=S^TBS,\qquad A'=S^TAS.
```

Operator baru memenuhi

```math
(B')^{-1}A'=S^{-1}B^{-1}AS=S^{-1}WS.
```

Jadi nilai eigen, trace, dan determinan operator tetap. Koordinat arah berubah menjadi $x'=S^{-1}x$, sedangkan arah fisik tetap $T'x'=Tx$.

### Contoh data geometris yang akan diturunkan kelak

Berikut beberapa bentuk yang sudah mempunyai data fundamental, sehingga kita dapat memeriksa konsekuensi aljabarnya tanpa menghitung turunan permukaan sekarang.

**Bidang datar:** jika $A=0$ dan $B$ sembarang PD, $W=0$. Kedua kelengkungan utama nol.

**Bola jejari $R\gt 0$:** untuk pilihan normal dengan bentuk kedua $A=B/R$, maka $W=I/R$. Kedua kelengkungan utama $1/R$, sehingga semua arah mempunyai kelengkungan sama. Jika normal dibalik, keduanya menjadi $-1/R$. Kelengkungan Gaussian selalu $1/R^2$.

**Silinder berjari-jari $R$:** pada koordinat panjang sepanjang sumbu dan sudut keliling, data $B=\operatorname{diag}(1,R^2)$ dan $A=\operatorname{diag}(0,R)$ untuk salah satu pilihan normal menghasilkan $k_1=0,k_2=1/R$. Arah sumbu datar, arah keliling melengkung; produk Gaussian nol. Konvensi normal berlawanan membalik tanda $1/R$.

**Torus:** sebagai jembatan ke latihan R5b p296, dengan radius besar $a\gt b\gt 0$, diberikan

```math
B=\operatorname{diag}\left(b^2,(a+b\cos\theta)^2\right),\qquad
A=\operatorname{diag}\left(b,(a+b\cos\theta)\cos\theta\right).
```

Karena $a\gt b$, setiap entri diagonal $B$ positif. Operator $W$ diagonal dengan nilai

```math
k_u=\frac1b,\qquad
k_v=\frac{\cos\theta}{a+b\cos\theta}.
```

Keduanya bukan selalu terurut sebagai minimum dan maksimum; urutkan bila diperlukan. Produk Gaussian adalah $\cos\theta/[b(a+b\cos\theta)]$. Jika $\cos\theta\gt 0$, kedua nilai bertanda sama; jika $\cos\theta\lt 0$, bertanda berlawanan; jika $\cos\theta=0$, satu nilai nol.

Perhitungan ini tidak membuktikan bahwa parameterisasi torus menghasilkan data $A,B$ tersebut. Penurunan melalui turunan, normal, dan parameterisasi adalah materi kalkulus yang akan dipelajari kemudian.

### Hessian sebagai jembatan ke Calculus II

Untuk fungsi halus banyak variabel $f$, kalkulus multivariabel mendefinisikan Hessian sebagai matriks turunan parsial kedua. Nama **Hessian** merujuk pada Ludwig Otto Hesse.

Jika fungsi memiliki turunan kedua kontinu, Hessian simetris. Pada titik kritis, bagian kuadratik dari pendekatan Taylor berbentuk

```math
f(p+h)\approx f(p)+\frac12h^TH(p)h.
```

Tanda $\approx$ disengaja: kedekatan orde dua tidak berarti kedua fungsi sama pada seluruh lingkungan.

Aljabar linear mengklasifikasikan matriks $H$.

- Jika PD, bagian kuadratik positif ketat pada setiap arah tak nol.
- Jika negatif definit, bagian kuadratik negatif ketat.
- Jika indefinit, terdapat dua arah dengan tanda berlawanan.
- Jika semidefinit singular, arah tertentu bisa mempunyai suku kuadratik nol, sehingga suku orde tinggi menjadi penting.

Ketika teori Taylor multivariabel menyediakan galat $o(\|h\|^2)$ yang sesuai, klasifikasi ketat pertama mendasari uji minimum lokal, maksimum lokal, dan titik pelana. Bagian semidefinit saja tidak memberikan kesimpulan pasti; contoh fungsi dengan orde lebih tinggi diperlukan.

Jangan menyatakan minimum lokal otomatis global hanya karena satu titik kritis ditemukan. Kesimpulan global memerlukan syarat tambahan seperti bentuk kuadrat PD secara global atau konveksitas yang cocok beserta domain.

Jika permukaan merupakan grafik $z=f(x,y)$ dan pada titik yang diperiksa gradiennya nol, basis tangen standar pada bidang horizontal memiliki $B=I$. Dengan normal ke atas, bentuk kedua pada titik tersebut adalah Hessian $H$. Maka nilai eigen Hessian memberi kelengkungan utama pada keadaan khusus ini.

Untuk permukaan reguler umum dengan $B\ne I$, nilai eigen biasa dari Hessian atau matriks bentuk kedua tidak langsung memberikan kelengkungan utama. Persamaan yang sesuai tetap $Ax=\lambda Bx$.

Secara konseptual, pemilihan arah utama menyederhanakan bagian kuadratik dalam koordinat tangen ortonormal menjadi

```math
z\approx\frac12(k_1x^2+k_2y^2).
```

Jika kedua nilai bertanda sama dan tak nol, bentuk orde dua terlihat eliptik; jika bertanda berlawanan, berbentuk pelana. Jika salah satu nol, klasifikasi orde dua tidak lengkap. R5b p295 menggunakan ungkapan bahwa permukaan berimpit dengan kuadrik setelah meniadakan suku orde tinggi; yang tepat adalah **aproksimasi orde dua**, bukan kesamaan eksak suatu lingkungan.

Dengan demikian aljabar linear telah memberikan bahasa untuk membandingkan arah, mengukur panjang, memilih basis terbaik, dan mengklasifikasikan bentuk. Calculus II akan menjelaskan dari mana operator lokal itu berasal dan bagaimana ia berubah dari titik ke titik.

## Latihan sintesis

### A — Kerangka, komposisi, rank, orientasi

1. Kerangka bidang memiliki asal $o=(1,2)^T$, basis $b_1=(2,0)^T$, $b_2=(1,1)^T$. Tentukan titik standar dengan koordinat lokal $(3,-1)^T$.
2. Untuk kerangka soal 1, tentukan koordinat lokal titik standar $(4,5)^T$.
3. Di kerangka soal 1, beri posisi standar titik $p$ berkoordinat lokal $(1,2)^T$ dan vektor perpindahan yang memiliki koordinat sama. Jelaskan selisihnya.
4. Ambil kerangka pertama asal nol dan basis standar; kerangka kedua asal $(3,-1)^T$ dengan basis $(1,1)^T,(1,-1)^T$. Tentukan koordinat lokal titik $(5,2)^T$ pada kerangka kedua.
5. Untuk kerangka kedua pada soal 4, tentukan koordinat arah standar $(5,2)^T$ tanpa translasi.
6. Jika $A=\begin{bmatrix}2&1\\0&1\end{bmatrix}$ dan basis masukan serta keluaran sama dengan $B=\begin{bmatrix}1&1\\0&1\end{bmatrix}$, hitung representasi transformasi dalam basis baru.
7. Untuk $F(x)=Ax+a$ dengan $A=\operatorname{diag}(2,3)$, $a=(1,2)^T$, dan $G(y)=Ry+b$ dengan $R=\begin{bmatrix}0&-1\\1&0\end{bmatrix}$, $b=(0,1)^T$, tentukan $G\circ F$.
8. Untuk transformasi $F$ soal 7, hitung inversnya dan pulihkan titik awal dari $F(3,4)^T$.
9. Beri representasi homogen afin $F$ soal 7.
10. Apakah transformasi $F(x,y,z)=(x+y,z)$ injektif? Apakah surjektif? Cari rank dan kernel.
11. Berikan dua masukan berbeda yang memiliki keluaran sama untuk soal 10.
12. Jika suatu matriks $4\times3$ ber-rank tiga, apakah transformasi injektif dan/atau surjektif?
13. Tentukan orientasi basis $b_1=(1,2)^T,b_2=(3,1)^T$.
14. Jika transformasi $A$ memiliki determinan $-3$ dan $B$ determinan $2$, tentukan faktor luas absolut dan orientasi komposisi.
15. Berikan contoh dua refleksi bidang yang komposisinya mempertahankan orientasi.
16. Jika tiga vektor sisi memiliki hasil kali rangkap skalar nol, apa yang dapat disimpulkan tentang rank matriks sisinya?
17. Misalkan basis miring $u=(2,1)^T,v=(1,2)^T$. Cari matriks Gram dan panjang kuadrat vektor berkoordinat $(1,-1)^T$.
18. Untuk $G=\operatorname{diag}(4,1)$ dan $M=\operatorname{diag}(-1,1)$, uji apakah $M$ isometri relatif terhadap metrik $G$.
19. Buktikan aturan transformasi normal $A^{-T}n$.
20. Garis $2x+y=3$ dikenai $A=\operatorname{diag}(2,3)$ lalu translasi $(1,0)^T$. Tentukan persamaan hasil.

### B — Bentuk kuadrat dan metrik tangen

21. Untuk elips $4x^2+2xy+4y^2=1$, tentukan arah sumbu serta panjang semisumbu.
22. Untuk $A=\operatorname{diag}(3,8)$ dan $B=\operatorname{diag}(1,4)$, tentukan nilai eigen tergeneralisasi dan arah ekstrem.
23. Dengan $A=\begin{bmatrix}0&2\\2&0\end{bmatrix}$ dan $B=\operatorname{diag}(4,1)$, selesaikan masalah $Ax=\lambda Bx$. Berikan vektor $B$-unit.
24. Berikan contoh $A$ simetris dan $B$ PD sehingga $B^{-1}A$ tidak simetris, serta jelaskan alasan nilai eigennya tetap real.
25. Jika $A,B$ memenuhi syarat simetris dan PD sebagaimana materi, buktikan vektor eigen tergeneralisasi dengan nilai berbeda $B$-ortogonal.
26. Untuk $p=(1,1,0)^T,q=(0,1,1)^T$, hitung matriks Gram tangen $B$ dan $\det B$.
27. Pada soal 26, hitung panjang kuadrat vektor tangen $t=2p-q$.
28. Jika dua vektor tangen $p,q$ dependen, mengapa $B=T^TT$ tidak PD?
29. Diberikan $B=\begin{bmatrix}1&1\\1&5\end{bmatrix}$ dan $A=\begin{bmatrix}2&2\\2&14\end{bmatrix}$, hitung kelengkungan utama sebagai nilai eigen tergeneralisasi, serta Gaussian dan rata-rata.
30. Pada soal 29 dengan $T=\begin{bmatrix}1&1\\0&2\\0&0\end{bmatrix}$, verifikasi bahwa $x_1=(1,0)^T$ dan $x_2=(-1/2,1/2)^T$ memberikan arah tangen ortonormal.
31. Jika bentuk kedua $A=0$ dan $B$ PD, tentukan kelengkungan utama dan Gaussian.
32. Jika $A=-2B$, tentukan semua kelengkungan normal dan apakah arah utama unik.
33. Jika kelengkungan utama $k_1=-1,k_2=3$, hitung kelengkungan normal pada sudut $\pi/4$ relatif terhadap arah pertama.
34. Diberikan data silinder $B=\operatorname{diag}(1,9)$, $A=\operatorname{diag}(0,3)$, tentukan nilai eigen tergeneralisasi dan Gaussian.
35. Diberikan data torus $a=4,b=1,\theta=\pi$, tentukan $k_u,k_v$ serta tanda Gaussian.
36. Jika data permukaan dalam basis baru memenuhi $A'=S^TAS,B'=S^TBS$, buktikan operator kelengkungan baru serupa dengan yang lama. Jelaskan perubahan jika normal dibalik.

## Evaluasi mandiri

E1. Suatu kerangka bidang memiliki asal $o=(2,1)^T$, basis $b_1=(1,2)^T,b_2=(2,1)^T$. Temukan koordinat lokal dari titik standar $(6,6)^T$, dan tentukan orientasi kerangka.

E2. Ambil $F(x)=Ax+a$ dengan $A=\begin{bmatrix}1&2\\0&1\end{bmatrix}$, $a=(3,1)^T$. Ambil $G(y)=\operatorname{diag}(-1,1)y$. Hitung komposisi $G\circ F$, inversnya, dan tanda orientasi.

E3. Garis $x+2y=4$ dipetakan oleh $y'=Ax$ (di sini $x$ adalah vektor titik) dengan $A=\operatorname{diag}(2,1/2)$. Tentukan persamaan garis baru melalui transformasi normal, dan verifikasi satu titik.

E4. Buktikan bahwa jika $T$ mempunyai kolom basis tangen independen, maka $B=T^TT$ PD dan koordinat $B$-ortonormal menghasilkan arah tangen fisik ortonormal.

E5. Buktikan nilai eigen dari $Ax=\lambda Bx$ real dan terdapat basis $B$-ortonormal untuk $A$ simetris, $B$ PD, tanpa mengasumsikan $B^{-1}A$ simetris.

E6. Untuk $A=\begin{bmatrix}4&0\\0&-3\end{bmatrix}$ dan $B=\begin{bmatrix}2&0\\0&3\end{bmatrix}$, tentukan nilai ekstrem Rayleigh tergeneralisasi, arah $B$-unit, dan nilai hasil bagi pada kombinasi arah bersudut $\pi/3$ dari arah nilai terkecil.

E7. Diberikan $T=\begin{bmatrix}2&1\\0&1\\0&0\end{bmatrix}$ dan $A=\begin{bmatrix}8&4\\4&5\end{bmatrix}$. Hitung $B=T^TT$, nilai utama, Gaussian, arah utama fisik satuan, serta jelaskan apa yang berubah jika normal dibalik.

E8. Jelaskan mengapa Hessian semidefinit tidak cukup untuk memutuskan ekstrem dan mengapa nilai eigen biasa matriks bentuk fundamental kedua tidak selalu merupakan kelengkungan utama.

## Pembahasan latihan

### A

1. $p=o+3b_1-b_2=(1,2)+(6,0)-(1,1)=(6,1)^T$.
2. $p-o=(3,3)^T$. Persamaan $2c_1+c_2=3,c_2=3$ memberi $(0,3)^T$.
3. Perpindahan adalah $b_1+2b_2=(4,2)^T$. Posisi titik $o+(4,2)^T=(5,4)^T$. Selisihnya titik asal.
4. Kurangi asal kedua: $(5,2)-(3,-1)=(2,3)$. Dari $a+b=2,a-b=3$, diperoleh $a=5/2,b=-1/2$.
5. Untuk arah, langsung selesaikan $a+b=5,a-b=2$, memberi $(7/2,3/2)^T$.
6. $B^{-1}=\begin{bmatrix}1&-1\\0&1\end{bmatrix}$. Perkalian $AB=\begin{bmatrix}2&3\\0&1\end{bmatrix}$ dan $B^{-1}AB=\begin{bmatrix}2&2\\0&1\end{bmatrix}$.
7. $RA=\begin{bmatrix}0&-3\\2&0\end{bmatrix}$ dan $Ra+b=(-2,2)^T$. Komposisi $(G\circ F)(x)=RAx+(-2,2)^T$.
8. $F^{-1}(y)=\operatorname{diag}(1/2,1/3)(y-(1,2)^T)$. $F(3,4)^T=(7,14)^T$, inversnya mengembalikan $(3,4)^T$.
9. $\begin{bmatrix}2&0&1\\0&3&2\\0&0&1\end{bmatrix}$.
10. Matriks $\begin{bmatrix}1&1&0\\0&0&1\end{bmatrix}$ memiliki rank dua. Kernel span $(1,-1,0)^T$. Tidak injektif, tetapi surjektif ke $\mathbb R^2$.
11. $(0,0,0)^T$ dan $(1,-1,0)^T$ sama-sama dikirim ke nol.
12. Injektif karena rank sama dengan dimensi domain tiga. Tidak surjektif karena keluaran berdimensi empat sedangkan rank tiga.
13. Determinan $1\cdot1-3\cdot2=-5$, orientasi terbalik.
14. $\det(BA)=2(-3)=-6$. Faktor luas atau volume absolut enam, orientasi terbalik.
15. Refleksi kedua sumbu: $\operatorname{diag}(1,-1)$ dan $\operatorname{diag}(-1,1)$. Komposisi $-I_2$ memiliki determinan positif satu.
16. Determinan tiga kolom nol, sehingga rank kurang dari tiga; volume ruang penuh menghilang.
17. $G=\begin{bmatrix}5&4\\4&5\end{bmatrix}$. Untuk $c=(1,-1)^T$, $c^TGc=5-4-4+5=2$. Vektor fisik $(1,-1)^T$ juga bernorma kuadrat dua.
18. $M^TGM=\operatorname{diag}((-1)^2 4,1)=G$. Ya.
19. Jika $n^Tv=0$, maka $(A^{-T}n)^T(Av)=n^TA^{-1}Av=n^Tv=0$. Ini memerlukan $A$ invertibel.
20. Normal baru $A^{-T}(2,1)^T=(1,1/3)^T$. Karena translasi $a=(1,0)^T$, ruas kanan menjadi $3+1=4$. Persamaan hasil $y_1+y_2/3=4$.

### B

21. Matriks $\begin{bmatrix}4&1\\1&4\end{bmatrix}$ memiliki nilai lima dan tiga dengan arah $(1,1)^T/\sqrt2$ dan $(1,-1)^T/\sqrt2$. Semisumbu $1/\sqrt5$ dan $1/\sqrt3$.
22. $B^{-1}A=\operatorname{diag}(3,2)$. Nilai minimum dua pada arah $e_2$, maksimum tiga pada $e_1$.
23. $C=B^{-1/2}AB^{-1/2}=\begin{bmatrix}0&1\\1&0\end{bmatrix}$. Nilai $-1,1$, dengan $y_\pm=(1,\pm1)^T/\sqrt2$. Vektor $x_\pm=(1/(2\sqrt2),\pm1/\sqrt2)^T$ merupakan $B$-unit dan memenuhi persamaan.
24. $A=\begin{bmatrix}0&1\\1&0\end{bmatrix}$, $B=\operatorname{diag}(3,1)$. $B^{-1}A=\begin{bmatrix}0&1/3\\1&0\end{bmatrix}$ tidak simetris. Ia serupa dengan $B^{-1/2}AB^{-1/2}$ yang simetris, sehingga semua nilai eigen real.
25. $x^TAy=\mu x^TBy$ dan $(Ax)^Ty=\lambda x^TBy$. Karena $A$ simetris, kedua ruas kiri sama. Maka $(\lambda-\mu)x^TBy=0$, sehingga $x^TBy=0$ jika nilai berbeda.
26. $p\cdot p=2,q\cdot q=2,p\cdot q=1$. Jadi $B=\begin{bmatrix}2&1\\1&2\end{bmatrix}$ dan determinan tiga.
27. Dengan koordinat $(2,-1)$, bentuk $2(4)+2(2)(-1)+2(1)=6$. Vektor tangen fisik $(2,1,-1)$ juga mempunyai norma kuadrat enam.
28. Jika kolom $T$ dependen, terdapat $x\ne0$ dengan $Tx=0$. Maka $x^TBx=\|Tx\|^2=0$, sehingga tidak PD.
29. Determinan pensil $(2-k)(14-5k)-(2-k)^2=4(2-k)(3-k)$, jadi nilai dua dan tiga. Gaussian enam, rata-rata $5/2$.
30. $Tx_1=(1,0,0)^T$, $Tx_2=(0,1,0)^T$. Keduanya satuan dan hasil kali titik nol; koordinat normalisasi harus memakai metrik $B$.
31. $B^{-1}A=0$, kedua nilai nol, Gaussian nol.
32. $B^{-1}A=-2I$. Hasil bagi setiap arah sama dengan minus dua; setiap arah menjadi arah eigen, tidak ada sumbu utama yang unik.
33. $-1\cos^2(\pi/4)+3\sin^2(\pi/4)=(-1+3)/2=1$.
34. $B^{-1}A=\operatorname{diag}(0,1/3)$. Kelengkungan nol dan $1/3$, Gaussian nol.
35. $\cos\pi=-1$. $k_u=1$, $k_v=-1/(4-1)=-1/3$. Gaussian negatif $-1/3$ (tipe hiperbolik).
36. $(S^TBS)^{-1}(S^TAS)=S^{-1}B^{-1}AS$, keserupaan. Jika normal dibalik, $A$ dan $W$ menjadi negatifnya, sehingga kedua nilai eigen berganti tanda, Gaussian tetap, rata-rata berganti tanda.

## Pembahasan evaluasi

E1. $p-o=(4,5)^T$. Persamaan $c_1+2c_2=4,\ 2c_1+c_2=5$ memberi $c_2=1,c_1=2$. Determinan basis $1\cdot1-2\cdot2=-3$, orientasi terbalik.

E2. Matriks komposisi $M=\operatorname{diag}(-1,1)A=\begin{bmatrix}-1&-2\\0&1\end{bmatrix}$ dan translasi $d=(-3,1)^T$, sehingga hasil $Mx+d$. Karena $M^2=I$, $M^{-1}=M$. Invers memetakan $z\mapsto M(z-d)$, yakni $M(z+(3,-1)^T)$. Determinan $M=-1$, orientasi dibalik.

E3. Normal awal $n=(1,2)^T$, normal baru $A^{-T}n=(1/2,4)^T$. Garis baru $y_1/2+4y_2=4$. Titik asal $(0,2)^T$ terletak pada garis lama; gambarnya $(0,1)^T$ memenuhi $0+4=4$.

E4. Untuk setiap $x\ne0$, independensi kolom membuat $Tx\ne0$, sehingga $x^T(T^TT)x=\|Tx\|^2\gt 0$. Matriks $B$ simetris PD. Jika $x_i^TBx_j=\delta_{ij}$, maka $(Tx_i)\cdot(Tx_j)=x_i^TBx_j=\delta_{ij}$. Arah fisik ortonormal.

E5. Karena $B$ PD, akar $B^{1/2}$ simetris invertibel tersedia. Substitusi $y=B^{1/2}x$ memberi $Cy=\lambda y$ dengan $C=B^{-1/2}AB^{-1/2}$ simetris real. Teorema spektral memberi nilai real dan basis ortonormal $y_i$. Tetapkan $x_i=B^{-1/2}y_i$; ini basis karena pemetaan invertibel, dan $x_i^TBx_j=y_i^Ty_j=\delta_{ij}$.

E6. Nilai eigen $2,-1$. Arah $B$-unit untuk minimum minus satu adalah $v_1=(0,1/\sqrt3)^T$; untuk maksimum dua adalah $v_2=(1/\sqrt2,0)^T$. Pada kombinasi $v_1\cos(\pi/3)+v_2\sin(\pi/3)$, hasil bagi $-1(1/4)+2(3/4)=5/4$.

E7. $B=\begin{bmatrix}4&2\\2&2\end{bmatrix}$. Determinan pensil

```math
\det(A-kB)=(8-4k)(5-2k)-(4-2k)^2
=4(2-k)(3-k).
```

Nilai utama dua dan tiga, Gaussian enam. Untuk dua, kernel memaksa $x_2=0$; pilih $x_1=(1/2,0)^T$. Untuk tiga, persamaan $-4x-2y=0$; pilih $x_2=(-1/2,1)^T$. Keduanya $B$-unit, dan $Tx_1=(1,0,0)^T$, $Tx_2=(0,1,0)^T$. Jika normal dibalik, kedua nilai menjadi minus dua dan minus tiga, arah utama sebagai garis tetap, dan Gaussian enam tetap.

E8. Hessian semidefinit dapat bernilai nol pada arah nonnol. Pada arah tersebut suku kuadratik tidak menentukan tanda perubahan fungsi; suku orde lebih tinggi dapat menentukan hasil yang berbeda. Selain itu matriks bentuk fundamental kedua $A$ mengukur bentuk normal dalam koordinat tangen, sedangkan panjang arah diukur oleh $B$. Karena itu kelengkungan normal adalah $x^TAx/(x^TBx)$, dan arah ekstrem adalah solusi $Ax=\lambda Bx$. Nilai eigen biasa $A$ saja tepat jika $B=I$ (atau jika kasus khusus memberikan kesamaan secara kebetulan). Kalkulus II akan memberikan semua syarat regularitas dan pembuktian diferensial yang mendasari interpretasi ini.

## Cek penguasaan akhir

Jika Anda dapat menjelaskan perbedaan representasi koordinat dengan transformasi fisik, menentukan kapan informasi arah hilang melalui rank, dan menghubungkan metrik Gram dengan masalah nilai eigen tergeneralisasi, maka fondasi aljabar linear untuk tahap kalkulus berikutnya telah terbentuk.

Jangan melompati batas antara bukti aljabar yang kita selesaikan di sini dan teorema kalkulus yang masih harus dibuktikan. Kekuatannya justru terletak pada pemisahan yang jelas: kita sudah mengetahui bagaimana mengolah data matriks lokal, sebelum mempelajari bagaimana turunan menghasilkan data tersebut dari suatu fungsi atau permukaan.
