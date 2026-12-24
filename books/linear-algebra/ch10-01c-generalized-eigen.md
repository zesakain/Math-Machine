# Bab 10.1 C — Rayleigh, diagonalisasi serentak, dan masalah nilai eigen tergeneralisasi

## Dari bentuk kuadrat menuju perbandingan dua ukuran

Kita telah melihat bahwa sebuah matriks simetris real dapat didiagonalkan memakai basis ortonormal. Ini menyederhanakan bentuk kuadrat $x^TAx$ menjadi jumlah kuadrat yang berbobot.

Sekarang kita menggunakan penyederhanaan tersebut untuk menjawab tiga pertanyaan:

1. Berapa nilai terkecil dan terbesar dari bentuk kuadrat ketika panjang vektor ditetapkan?
2. Apakah dua bentuk kuadrat dapat disederhanakan sekaligus dengan satu perubahan variabel?
3. Bagaimana jika ukuran panjang bukan lagi $x^Tx$, melainkan bentuk positif $x^TBx$?

Jawabannya akan membawa kita pada hasil bagi Rayleigh, diagonalisasi serentak melalui kongruensi, serta masalah nilai eigen tergeneralisasi. Kita menggunakan matriks real; apabila tidak dikatakan sebaliknya, matriks dalam bagian ini persegi dengan ukuran sama.

## 1. Hasil bagi Rayleigh dan nilai ekstrem (LA10.12)

Misalkan $A=A^T\in\mathbb R^{n\times n}$ dan $n\ge1$. Untuk setiap vektor $x\ne0$, definisikan

```math
\mathcal R_A(x)=\frac{x^TAx}{x^Tx}.
```

Ini disebut **hasil bagi Rayleigh** (*Rayleigh quotient*), dinamai menurut John William Strutt, Lord Rayleigh. Kata hasil bagi menunjukkan bahwa kita tidak hanya memeriksa nilai bentuk kuadrat; kita membaginya dengan kuadrat panjang masukan.

Mengapa pembagian ini diperlukan? Jika $x$ dikalikan dengan skalar $c$, nilai $x^TAx$ berubah dengan faktor $c^2$. Kuadrat panjang juga berubah dengan faktor yang sama. Jadi untuk $c\ne0$,

```math
\mathcal R_A(cx)=
\frac{c^2x^TAx}{c^2x^Tx}
=\mathcal R_A(x).
```

Artinya, hasil bagi ini hanya bergantung pada arah garis yang ditentukan oleh $x$, bukan panjangnya atau pilihan arah tanda. Ia tidak terdefinisi pada $x=0$, karena penyebut nol.

### Mengurangi pencarian pada vektor satuan

Ambil $u=x/\|x\|$ untuk $x\ne0$. Maka $\|u\|=1$, dan

```math
\mathcal R_A(x)=u^TAu.
```

Oleh karena itu, mencari minimum atau maksimum hasil bagi pada semua vektor bukan nol sama dengan mencari ekstrem bentuk kuadrat pada **permukaan bola satuan** (*unit sphere*) $\{u:\|u\|=1\}$.

Jangan mencampur permukaan satuan dengan bola tertutup $\{u:\|u\|\le1\}$. Pada bola tertutup, titik nol tersedia dan dapat mengubah nilai minimum atau maksimum. Misalnya, jika $A$ positif definit, nilai minimum bentuk kuadrat pada bola tertutup adalah nol di pusat; pada permukaan satuan minimum justru positif.

### Teorema ekstrem Rayleigh

Karena $A$ simetris real, teorema spektral menyediakan basis ortonormal $q_1,\ldots,q_n$ dari vektor-vektor eigen. Urutkan nilai eigennya dengan memperhitungkan pengulangan:

```math
\lambda_1\le\lambda_2\le\cdots\le\lambda_n.
```

Setiap $x\in\mathbb R^n$ dapat ditulis sebagai kombinasi basis eigen,

```math
x=\sum_{i=1}^{n}c_iq_i.
```

Ortonormalitas memberi

```math
x^Tx=\sum_{i=1}^{n}c_i^2.
```

Karena $Aq_i=\lambda_iq_i$,

```math
\begin{aligned}
x^TAx
&=\left(\sum_i c_iq_i\right)^T
\left(\sum_j c_j\lambda_jq_j\right)\\
&=\sum_{i=1}^{n}\lambda_i c_i^2.
\end{aligned}
```

Semua suku silang lenyap karena ortogonalitas. Oleh sebab itu, untuk $x\ne0$,

```math
\mathcal R_A(x)=
\frac{\sum_{i=1}^{n}\lambda_i c_i^2}
{\sum_{i=1}^{n}c_i^2}.
```

Tuliskan $\omega_i=c_i^2/\sum_jc_j^2$. Setiap $\omega_i\ge0$ dan $\sum_i\omega_i=1$. Maka

```math
\mathcal R_A(x)=\sum_i\omega_i\lambda_i.
```

Hasil bagi Rayleigh merupakan **rata-rata berbobot** nilai eigen. Sebuah rata-rata dengan bobot tidak negatif dan berjumlah satu tidak dapat lebih kecil dari nilai terkecil ataupun lebih besar dari nilai terbesar. Secara eksplisit,

```math
\lambda_1\le\mathcal R_A(x)\le\lambda_n
\quad\text{untuk setiap }x\ne0.
```

Batas bawah dapat dicapai dengan mengambil $x=q_1$, dan batas atas dengan $x=q_n$. Oleh karena itu,

```math
\boxed{\min_{x\ne0}\mathcal R_A(x)=\lambda_1,\qquad
\max_{x\ne0}\mathcal R_A(x)=\lambda_n.}
```

Kita tidak hanya menemukan batas teoretis; kita menunjukkan dua vektor yang benar-benar mencapai batas tersebut. Maka minimum dan maksimum ada.

### Syarat kesamaan yang lengkap

Andaikan $\mathcal R_A(x)=\lambda_1$. Dari rumus spektral,

```math
0=\sum_{i=1}^{n}(\lambda_i-\lambda_1)c_i^2.
```

Masing-masing suku tidak negatif. Agar jumlah nol, setiap suku harus nol. Untuk indeks dengan $\lambda_i\gt \lambda_1$, ini memaksa $c_i=0$. Jadi $x$ hanya dapat memiliki komponen pada ruang eigen $\lambda_1$.

Sebaliknya, jika $x\ne0$ berada pada ruang eigen $\lambda_1$, maka $Ax=\lambda_1x$, sehingga $\mathcal R_A(x)=\lambda_1$. Jadi

```math
\mathcal R_A(x)=\lambda_1
\Longleftrightarrow
x\in E_{\lambda_1}\setminus\{0\}.
```

Argumen yang sama dengan jumlah $\sum_i(\lambda_n-\lambda_i)c_i^2$ menunjukkan bahwa maksimum tercapai tepat pada vektor bukan nol di ruang eigen $\lambda_n$.

Jika nilai eigen ekstrem sederhana, ruang eigennya satu dimensi, dan seluruh pencapai ekstrem adalah kelipatan tak nol dari satu vektor eigen. Jika nilai eigen ekstrem berulang, ruang pencapainya dapat mempunyai dimensi lebih besar. Tidak tepat mengatakan bahwa satu vektor eigen yang telah dipilih adalah satu-satunya pencapai.

Pada kasus $A=cI$, semua nilai eigen sama dengan $c$. Semua vektor bukan nol mencapai sekaligus minimum dan maksimum yang sama.

### Contoh dengan sumbu yang berotasi

Ambil

```math
A=\begin{pmatrix}4&1\\1&4\end{pmatrix}.
```

Vektor $q_1=(1,-1)^T/\sqrt2$ mempunyai nilai eigen 3 dan $q_2=(1,1)^T/\sqrt2$ mempunyai nilai eigen 5.

Maka hasil bagi Rayleigh ialah

```math
\mathcal R_A(x_1,x_2)
=\frac{4x_1^2+2x_1x_2+4x_2^2}
{x_1^2+x_2^2}.
```

Nilai terkecil 3 dicapai tepat ketika $x_2=-x_1$ dengan $x_1\ne0$. Nilai terbesar 5 dicapai tepat ketika $x_2=x_1$ dengan $x_1\ne0$.

Untuk $x=(2,1)^T$, pembilang $4(4)+2(2)(1)+4(1)=24$, penyebut 5. Hasil bagi $24/5=4.8$, berada di antara 3 dan 5. Nilai 4.8 tidak harus merupakan nilai eigen.

### Contoh nilai eigen berulang

Ambil $A=\operatorname{diag}(-2,-2,5)$. Maka

```math
\mathcal R_A(x)=
\frac{-2x_1^2-2x_2^2+5x_3^2}
{x_1^2+x_2^2+x_3^2}.
```

Minimum $-2$ dicapai pada semua vektor bukan nol dengan $x_3=0$. Himpunan ini merupakan bidang tanpa titik asal. Maksimum 5 dicapai pada semua vektor bukan nol dengan $x_1=x_2=0$, yaitu garis sumbu ketiga tanpa titik asal.

Jadi dimensi pencapai minimum bergantung pada multiplisitas nilai eigen, bukan hanya pada jumlah variabel.

### Batas bentuk kuadrat yang langsung berguna

Kalikan batas Rayleigh dengan $x^Tx=\|x\|^2\gt 0$. Kita memperoleh

```math
\lambda_1\|x\|^2\le x^TAx\le\lambda_n\|x\|^2.
```

Pernyataan ini juga benar untuk $x=0$ karena ketiga nilai nol. Jika $A$ positif definit, maka $\lambda_1\gt 0$, dan batas bawah memberi pengendalian kuadratik yang seragam pada semua arah.

Sebagai contoh, untuk $A$ di contoh pertama,

```math
3\|x\|^2\le x^TAx\le5\|x\|^2.
```

Jika $\lambda_1\lt 0\lt \lambda_n$, terdapat arah yang menghasilkan nilai bentuk kuadrat negatif dan arah lain yang menghasilkan nilai positif. Kita dapat menemukannya langsung dengan vektor eigen ekstrem.

Lebih jauh, setiap nilai di antara $\lambda_1$ dan $\lambda_n$ benar-benar tercapai sebagai hasil bagi. Jika kedua nilai berbeda, ambil $u=\sqrt{1-t}\,q_1+\sqrt t\,q_n$ untuk $0\le t\le1$. Vektor ini bernorma satu, dan Rayleigh-nya $(1-t)\lambda_1+t\lambda_n$. Dengan mengubah $t$, kita menelusuri seluruh interval.

### Mengapa simetri penting?

Untuk matriks tidak simetris, bentuk kuadrat $x^TAx$ hanya bergantung pada bagian simetris $S=(A+A^T)/2$. Karena bagian antisimetris $K=(A-A^T)/2$ memenuhi $K^T=-K$, skalar $x^TKx$ sama dengan negatifnya sendiri sehingga nol.

Contoh $A=\begin{pmatrix}0&-1\\1&0\end{pmatrix}$ mempunyai $x^TAx=0$ untuk setiap $x$, sehingga hasil bagi selalu nol. Namun nilai eigen $A$ adalah $i,-i$, bukan nol. Kesimpulan ekstrem Rayleigh tentang nilai eigen **matriks $A$** memerlukan struktur simetris real (atau kelak struktur Hermitian dalam ruang kompleks).

**Dasar pengetahuan.** Teorema ekstrem dibuktikan dengan teorema spektral dan rata-rata berbobot. Kesamaan menyatakan ruang eigen ekstrem yang lengkap, bukan sekadar contoh satu vektor. Kita tidak mengandalkan pencarian numerik untuk memastikan nilai minimum atau maksimum.

## 2. Diagonalisasi serentak melalui kongruensi (LA10.13)

Kita ingin menganalisis dua bentuk kuadrat

```math
q_A(x)=x^TAx,\qquad q_B(x)=x^TBx,
```

dengan $A=A^T$ dan $B=B^T$. Masing-masing dapat didiagonalkan secara ortogonal. Permasalahan baru: dapatkah kita menggunakan **satu perubahan variabel yang sama** untuk membuat keduanya diagonal?

Ingat perbedaan antara keserupaan dan kongruensi:

```math
S^{-1}AS\quad\text{(keserupaan)},
\qquad
S^TAS\quad\text{(kongruensi)}.
```

**Kongruensi** (*congruence*, dari Latin *congruere*, bersesuaian) di sini merujuk pada perubahan koordinat bentuk kuadrat. Jika $x=Sy$ dengan $S$ invertibel,

```math
x^TAx=y^T(S^TAS)y.
```

Kongruensi tidak menjamin nilai eigen biasa suatu matriks tetap sama. Keserupaan melestarikan nilai eigen. Kedua konsep bersesuaian ketika $S$ ortogonal karena $S^{-1}=S^T$, tetapi pada perubahan koordinat umum kita harus membedakannya.

### Asumsi penting: salah satu bentuk positif definit

Tanpa kehilangan keumuman, ambil $B$ simetris positif definit (SPD, *symmetric positive definite*). Jadi $x^TBx\gt 0$ untuk setiap $x\ne0$.

Teorema spektral memberi

```math
B=U D U^T,
\quad U^TU=I,\quad D=\operatorname{diag}(d_1,\ldots,d_n),
\quad d_i\gt 0.
```

Definisikan akar kuadrat positif definit dan inversnya:

```math
B^{1/2}=U\operatorname{diag}(\sqrt{d_1},\ldots,\sqrt{d_n})U^T,
\quad
B^{-1/2}=U\operatorname{diag}(1/\sqrt{d_1},\ldots,1/\sqrt{d_n})U^T.
```

Keduanya simetris dan invertibel. Periksa melalui perkalian bahwa $(B^{1/2})^2=B$ dan $B^{-1/2}$ memang invers $B^{1/2}$.

### Langkah pertama: normalkan bentuk $B$

Ambil perubahan koordinat

```math
x=B^{-1/2}z.
```

Maka

```math
x^TBx=z^TB^{-1/2}BB^{-1/2}z=z^Tz.
```

Dengan kata lain, kita telah mengubah bentuk kuadrat positif menjadi norma Euclidean kuadrat.

Operasi ini sering disebut **whitening** atau pemutihan, dalam arti menormalkan bentuk positif sehingga matriksnya menjadi identitas. Kita tidak perlu memakai interpretasi statistik istilah itu; di sini ia hanya operasi perubahan variabel aljabar yang jelas.

Di koordinat yang sama, bentuk $A$ menjadi

```math
x^TAx=z^TCz,
\qquad C=B^{-1/2}AB^{-1/2}.
```

Penting: $C$ simetris. Buktinya

```math
C^T=(B^{-1/2}AB^{-1/2})^T
=B^{-1/2}A^TB^{-1/2}=C.
```

### Langkah kedua: diagonalikan $C$ secara ortogonal

Gunakan teorema spektral pada $C$. Ada matriks ortogonal $V$ dan diagonal $\Lambda$ sehingga

```math
V^TCV=\Lambda.
```

Ambil $z=Vy$. Karena $V^TV=I$,

```math
z^Tz=y^Ty,\qquad z^TCz=y^T\Lambda y.
```

Gabungkan kedua perubahan variabel:

```math
x=Sy,\qquad S=B^{-1/2}V.
```

Matriks $S$ invertibel. Kita memperoleh teorema diagonalisasi serentak melalui kongruensi:

```math
\boxed{S^TBS=I,\qquad S^TAS=\Lambda.}
```

Keduanya disederhanakan dengan satu matriks $S$. Matriks $S$ umumnya **bukan** ortogonal dalam produk dalam Euclidean. Ia menormalkan ukuran yang ditentukan oleh $B$, yang mungkin berbeda dari ukuran Euclidean.

Syarat $B$ positif definit memastikan akar dan invers akar dapat dibentuk secara real dan nonsingular. Jika $A$ yang positif definit, tukarkan peran kedua bentuk untuk menerapkan teorema yang sama. Tidak perlu menyaratkan keduanya positif definit.

### Contoh: dua bentuk yang tidak berkomutasi

Ambil

```math
B=\begin{pmatrix}4&0\\0&1\end{pmatrix},\qquad
A=\begin{pmatrix}8&2\\2&2\end{pmatrix}.
```

B positif definit karena kedua diagonalnya positif. Ambil

```math
B^{-1/2}=\begin{pmatrix}1/2&0\\0&1\end{pmatrix}.
```

Hitung matriks $C$:

```math
C=B^{-1/2}AB^{-1/2}
=\begin{pmatrix}2&1\\1&2\end{pmatrix}.
```

Matriks $C$ memiliki nilai eigen 1 dan 3 dengan vektor-vektor eigen satuan $(1,-1)^T/\sqrt2$ dan $(1,1)^T/\sqrt2$. Ambil

```math
V=\frac1{\sqrt2}\begin{pmatrix}1&1\\-1&1\end{pmatrix},
\quad
\Lambda=\operatorname{diag}(1,3).
```

Maka

```math
S=B^{-1/2}V
=\frac1{\sqrt2}\begin{pmatrix}1/2&1/2\\-1&1\end{pmatrix}.
```

Matriks ini memenuhi $S^TBS=I_2$ dan $S^TAS=\operatorname{diag}(1,3)$. Ini dapat dicek langsung atau dengan langkah konstruksi yang menghasilkan $S$.

Perhatikan $AB\ne BA$. Misalnya,

```math
AB=\begin{pmatrix}32&2\\8&2\end{pmatrix},
\qquad BA=\begin{pmatrix}32&8\\2&2\end{pmatrix}.
```

Meski kedua matriks tidak berkomutasi, diagonal serentak **kongruen** tetap berhasil, karena perubahan $S$ tidak diwajibkan ortogonal.

### Kapan diagonalisasi serentak bisa ortogonal?

Untuk dua matriks simetris real $A,B$, terdapat matriks ortogonal yang sekaligus mendiagonalkan keduanya tepat ketika $AB=BA$.

Bukti arah pertama: andaikan $Q$ ortogonal dan $Q^TAQ=D_A$, $Q^TBQ=D_B$ diagonal. Maka $A=QD_AQ^T$ dan $B=QD_BQ^T$.

```math
AB=QD_AD_BQ^T=QD_BD_AQ^T=BA.
```

Bukti sebaliknya: andaikan $AB=BA$. Jika $x$ ruang eigen $A$ dengan $Ax=\lambda x$, maka $A(Bx)=B(Ax)=\lambda Bx$. Jadi setiap ruang eigen $A$ merupakan subruang invarian bagi $B$.

Ruang-ruang eigennya saling ortogonal dan membentang seluruh ruang karena $A$ simetris. Pembatasan $B$ ke masing-masing ruang eigen tersebut masih simetris terhadap produk dalam yang diwarisinya. Pilih basis ortonormal dari vektor eigen pembatasan $B$ dalam setiap ruang eigen. Gabungkan basis-basis itu. Hasilnya basis ortonormal yang sekaligus terdiri dari vektor eigen $A$ dan $B$. Matriks yang memiliki basis tersebut sebagai kolom mendiagonalkan keduanya.

Ini menjelaskan perbedaan asumsi:

- Kongruensi serentak dijamin jika salah satu bentuk SPD, tanpa komutativitas.
- Diagonalisasi ortogonal serentak dijamin untuk pasangan simetris yang berkomutasi, tanpa asumsi definit positif.

### Apa yang gagal tanpa SPD?

Tidak benar bahwa sembarang pasangan matriks simetris dapat didiagonalkan secara kongruen oleh satu perubahan variabel real. Salah satu noncontoh ialah

```math
A=\begin{pmatrix}0&1\\1&0\end{pmatrix},
\qquad B=\begin{pmatrix}1&0\\0&-1\end{pmatrix}.
```

Kedua matriks simetris, tetapi $B$ tidak positif definit. Jika ada $S$ invertibel real yang membuat kedua $S^TAS$ dan $S^TBS$ diagonal, maka karena $B$ invertibel, matriks $B^{-1}A$ akan serupa dengan matriks diagonal real:

```math
(S^TBS)^{-1}(S^TAS)=S^{-1}B^{-1}AS.
```

Namun $B^{-1}A=\begin{pmatrix}0&1\\-1&0\end{pmatrix}$ memiliki nilai eigen $i,-i$, tidak serupa dengan matriks diagonal real. Maka tidak ada $S$ seperti itu.

Teorema SPD adalah kondisi cukup kuat yang memastikan keberhasilan. Ia bukan syarat perlu setiap kasus: ada pasangan tidak SPD yang sudah diagonal, sehingga diagonal serentak jelas mungkin.

Jika $B$ hanya semidefinit positif, beberapa $d_i=0$ dan $B^{-1/2}$ tidak didefinisikan sebagai invers. Kita tidak boleh menerapkan prosedur di atas tanpa membatasi ruang atau memakai teori tambahan.

**Dasar pengetahuan.** Diagonalisasi serentak adalah hasil konstruksi dua perubahan koordinat. Normalisasi bentuk SPD menjadi identitas menjadi kunci, karena setelah itu perubahan ortogonal kedua tidak mengganggu bentuk yang pertama. Perbedaan kongruensi dan keserupaan mengatur asumsi dan menjaga kita dari klaim yang lebih luas daripada teorema.

## 3. Masalah nilai eigen tergeneralisasi simetris (LA10.14)

Masalah nilai eigen biasa mencari bilangan $\lambda$ dan vektor $x\ne0$ yang memenuhi

```math
Ax=\lambda x.
```

Pada masalah nilai eigen **tergeneralisasi** (*generalized eigenvalue problem*), kita mencari pasangan $\lambda,x\ne0$ sehingga

```math
\boxed{Ax=\lambda Bx}.
```

Kata tergeneralisasi berarti bentuk masalah biasa diperluas dengan mengganti identitas pada ruas kanan menjadi matriks $B$. Jika $B=I$, kita kembali pada masalah nilai eigen biasa.

Penting untuk membedakan istilah ini dari *generalized eigenvector* pada rantai Jordan, yaitu vektor yang memenuhi kondisi seperti $(A-\lambda I)^kx=0$ untuk pangkat tertentu. Di sini $x$ adalah vektor eigen dari **pasangan matriks** $(A,B)$, bukan rantai Jordan suatu matriks.

Kita akan memusatkan teorema pada kasus $A$ simetris real dan $B$ SPD. Itu adalah pasangan simetris definit yang memiliki struktur paling baik dan mendukung penggunaan hasil bagi sebagai perbandingan dua bentuk kuadrat.

### Persamaan karakteristik pasangan

Persamaan nilai eigen tergeneralisasi ekuivalen dengan

```math
(A-\lambda B)x=0,\qquad x\ne0.
```

Untuk matriks persegi, sistem homogen mempunyai solusi bukan nol tepat ketika matriks koefisien singular. Maka kandidat nilai eigen dapat dicari dari

```math
\det(A-\lambda B)=0.
```

Jika $B$ invertibel, kita juga punya

```math
B^{-1}Ax=\lambda x.
```

Namun ada jebakan: meskipun $A$ dan $B$ simetris, matriks $B^{-1}A$ **tidak harus simetris**. Memang

```math
(B^{-1}A)^T=AB^{-1},
```

yang sama dengan $B^{-1}A$ hanya ketika $A$ dan $B^{-1}$ berkomutasi. Pada contoh bagian 2,

```math
B^{-1}A=\begin{pmatrix}2&1/2\\2&2\end{pmatrix},
```

jelas tidak simetris karena dua entri di luar diagonal berbeda.

Apakah kita kehilangan kepastian nilai eigen real? Tidak, karena ada argumen yang lebih tepat.

### Reduksi ke matriks simetris

Misalkan $B$ SPD. Bentuk $C=B^{-1/2}AB^{-1/2}$, yang terbukti simetris pada bagian sebelumnya. Lakukan perubahan $z=B^{1/2}x$ atau $x=B^{-1/2}z$.

Dari $Ax=\lambda Bx$, substitusikan $x=B^{-1/2}z$:

```math
AB^{-1/2}z=\lambda B^{1/2}z.
```

Kalikan dari kiri dengan $B^{-1/2}$:

```math
Cz=\lambda z.
```

Karena $B^{1/2}$ invertibel, $x\ne0$ ekuivalen dengan $z\ne0$. Jadi setiap pasangan eigen tergeneralisasi berkaitan satu-satu dengan pasangan eigen biasa dari matriks simetris $C$.

Dengan teorema spektral, seluruh nilai eigen $C$ real dan terdapat basis lengkap vektor eigen ortonormal. Hal ini juga menjelaskan keserupaan

```math
B^{-1}A=B^{-1/2}CB^{1/2}.
```

Jadi $B^{-1}A$ serupa dengan matriks simetris $C$, **bukan** otomatis simetris. Keserupaan cukup untuk memindahkan fakta tentang nilai eigen dan diagonalizabilitas.

Karena $B$ invertibel, polinomial $\det(A-\lambda B)$ memiliki derajat $n$ dan akar-akar yang sama dengan polinomial karakteristik matriks $C$ hingga faktor tak nol. Dalam kasus ini, seluruh $n$ nilai eigen, dihitung menurut multiplisitas aljabarnya, real.

### Produk dalam berbobot $B$

Definisikan

```math
\langle x,y\rangle_B=x^TBy.
```

Karena $B$ simetris, produk ini simetris. Bilinearitas mengikuti dari operasi matriks. Definit positif berasal dari asumsi $B$ SPD. Jadi ia merupakan produk dalam pada $\mathbb R^n$.

Norma yang bersesuaian adalah

```math
\|x\|_B=\sqrt{x^TBx}.
```

Kita mengatakan bahwa $x,y$ **$B$-ortogonal** jika $x^TBy=0$. Vektor $x$ disebut satuan-$B$ apabila $x^TBx=1$. Untuk $x\ne0$, normalisasi berbobot

```math
\widehat x=\frac{x}{\sqrt{x^TBx}}
```

memiliki norma-$B$ satu.

Keluarga vektor bukan nol yang saling $B$-ortogonal pasti bebas linear. Buktinya sama seperti pada produk dalam Euclidean: jika $\sum_i c_i x_i=0$, ambil produk dalam berbobot dengan $x_j$, sehingga $c_j x_j^TBx_j=0$. Karena penyebut positif, $c_j=0$.

Syarat bukan nol wajib. Vektor nol ortogonal dalam produk dalam apa pun, tetapi daftar yang memuat nol tidak bebas linear.

### Ortogonalitas vektor eigen pasangan

Andaikan $Ax=\lambda Bx$ dan $Ay=\mu By$, dengan $\lambda\ne\mu$. Karena $A,B$ simetris,

```math
\begin{aligned}
y^TAx&=\lambda y^TBx=\lambda x^TBy,\\
x^TAy&=\mu x^TBy.
\end{aligned}
```

Ruas kiri kedua baris sama karena $A=A^T$. Setelah mengurangkan,

```math
(\lambda-\mu)x^TBy=0.
```

Karena kedua nilai eigen berbeda, $x^TBy=0$. Itulah bentuk ortogonalitas yang tepat. Kita tidak boleh mengasumsikan $x^Ty=0$ jika produk dalam berbobot $B$ yang menentukan struktur pasangan.

Lebih jauh, kita dapat membangun basis lengkap $B$-ortonormal. Ambil basis eigen ortonormal $v_i$ dari $C$, lalu definisikan

```math
x_i=B^{-1/2}v_i.
```

Setiap $x_i$ memenuhi $Ax_i=\lambda_i Bx_i$ dari reduksi tadi. Karena $B^{-1/2}$ invertibel, daftar $x_i$ adalah basis. Selain itu,

```math
x_i^TBx_j
=v_i^TB^{-1/2}BB^{-1/2}v_j
=v_i^Tv_j
=\delta_{ij}.
```

Simbol $\delta_{ij}$ bernilai satu bila $i=j$ dan nol bila berbeda. Inilah basis $B$-ortonormal, termasuk saat beberapa nilai eigen berulang.

Jika matriks $X$ memiliki kolom $x_i$, maka

```math
AX=BX\Lambda,\qquad X^TBX=I,\qquad X^TAX=\Lambda.
```

Persamaan terakhir mengikuti dengan mengalikan persamaan eigen dari kiri dengan $X^T$. Hasil itu menunjukkan bahwa basis eigen tergeneralisasi justru menghasilkan diagonalisasi serentak melalui kongruensi yang telah dibangun.

### Contoh menyelesaikan nilai eigen tanpa akar matriks

Ambil $A,B$ pada bagian 2:

```math
A=\begin{pmatrix}8&2\\2&2\end{pmatrix},\quad
B=\begin{pmatrix}4&0\\0&1\end{pmatrix}.
```

Persamaan karakteristiknya

```math
\begin{aligned}
\det(A-\lambda B)
&=(8-4\lambda)(2-\lambda)-4\\
&=4(\lambda-1)(\lambda-3).
\end{aligned}
```

Jadi $\lambda_1=1$, $\lambda_2=3$. Untuk $\lambda_1=1$,

```math
(A-B)x=\begin{pmatrix}4&2\\2&1\end{pmatrix}x=0.
```

Maka $x_2=-2x_1$, pilih $x_1=1$ sehingga salah satu vektor eigen adalah $u_1=(1,-2)^T$.

Untuk $\lambda_2=3$,

```math
(A-3B)x=\begin{pmatrix}-4&2\\2&-1\end{pmatrix}x=0.
```

Maka $x_2=2x_1$, pilih $u_2=(1,2)^T$.

Produk dalam berbobotnya:

```math
u_1^TB u_2=(1,-2)\begin{pmatrix}4\\2\end{pmatrix}=0.
```

Namun produk titik biasa $u_1^Tu_2=1-4=-3$, tidak nol. Jadi contoh ini benar-benar memperlihatkan kebutuhan membedakan dua ortogonalitas.

Kedua norma-$B$ adalah $\sqrt{4+4}=2\sqrt2$. Dengan menormalkan kedua vektor itu, kita mendapatkan basis $B$-ortonormal

```math
x_1=\frac{(1,-2)^T}{2\sqrt2},\qquad
x_2=\frac{(1,2)^T}{2\sqrt2}.
```

Hasil ini sama dengan kolom matriks $S$ pada contoh diagonalisasi serentak sebelumnya.

### Hasil bagi Rayleigh tergeneralisasi

Untuk $A$ simetris dan $B$ SPD, definisikan

```math
\mathcal R_{A,B}(x)=\frac{x^TAx}{x^TBx},
\qquad x\ne0.
```

Penyebut selalu positif, sehingga hasil bagi terdefinisi untuk semua vektor bukan nol. Ia tidak berubah jika $x$ dikalikan skalar bukan nol.

Dengan basis eigen pasangan $B$-ortonormal $x_1,\ldots,x_n$, tulis $x=\sum_i c_i x_i$. Kita mempunyai

```math
x^TBx=\sum_i c_i^2,\qquad
x^TAx=\sum_i\lambda_i c_i^2.
```

Maka

```math
\mathcal R_{A,B}(x)=
\frac{\sum_i\lambda_i c_i^2}{\sum_i c_i^2}.
```

Ini struktur rata-rata berbobot yang sama seperti Rayleigh biasa. Jadi, jika $\lambda_1\le\cdots\le\lambda_n$ adalah nilai eigen pasangan,

```math
\boxed{\min_{x\ne0}\mathcal R_{A,B}(x)=\lambda_1,\qquad
\max_{x\ne0}\mathcal R_{A,B}(x)=\lambda_n.}
```

Seluruh pencapai minimum adalah vektor bukan nol yang berada pada ruang eigen pasangan $\lambda_1$, dan seluruh pencapai maksimum adalah vektor bukan nol di ruang eigen pasangan $\lambda_n$. Bukti kesamaan identik dengan kasus sebelumnya: semua suku berbobot selisih nilai eigen mempunyai tanda yang sama.

Secara ekuivalen, dengan perubahan variabel $z=B^{1/2}x$,

```math
\mathcal R_{A,B}(x)
=\frac{z^TCz}{z^Tz}
=\mathcal R_C(z).
```

Karena $B^{1/2}$ bijektif, pencarian ekstrem pada $x\ne0$ setara dengan pencarian pada $z\ne0$.

Pada contoh pasangan $A,B$ di atas,

```math
\mathcal R_{A,B}(s,t)=
\frac{8s^2+4st+2t^2}{4s^2+t^2}.
```

Nilai minimum 1 dicapai pada $t=-2s$ dengan $s\ne0$; maksimum 3 dicapai ketika $t=2s$ dengan $s\ne0$. Jika $x=(1,1)^T$, hasil bagi $14/5=2.8$, berada di interval $[1,3]$.

### Contoh berdimensi tiga dan nilai berulang

Ambil

```math
A=\operatorname{diag}(-2,-8,9),\qquad
B=\operatorname{diag}(1,4,3).
```

Karena kedua matriks diagonal dan diagonal $B$ positif, nilai eigen pasangan pada arah koordinat diperoleh dengan membagi diagonal:

```math
\lambda_1=-2,\qquad \lambda_2=-2,\qquad \lambda_3=3.
```

Basis $B$-ortonormalnya

```math
x_1=e_1,\qquad x_2=e_2/2,\qquad x_3=e_3/\sqrt3.
```

Minimum Rayleigh pasangan $-2$ dicapai pada semua vektor bukan nol dalam bidang $x_3=0$. Maksimum 3 dicapai pada garis sumbu ketiga tanpa nol.

Jadi generalisasi dimensi $n$ bukan hanya menyalin argumen dua dimensi: ia didasarkan pada keberadaan basis lengkap $B$-ortonormal dari reduksi ke matriks simetris, sehingga berlaku juga untuk nilai eigen berulang.

### Hubungan dengan invers: mana yang menjadi resiprokal?

**Resiprokal** (*reciprocal*, dari Latin *reciprocus*, kembali berlawanan arah) di sini berarti nilai kebalikan $1/\lambda$ untuk $\lambda\ne0$.

Jika $Ax=\lambda Bx$ dengan $\lambda\ne0$, tukar peran matriks untuk memperoleh $Bx=(1/\lambda)Ax$. Jadi menukar pasangan $(A,B)$ menjadi $(B,A)$ membalik nilai eigen bukan nol. Jika $A$ singular, nilai nol pada pasangan awal tidak bisa dibalik menjadi bilangan real berhingga; struktur pasangan baru memerlukan analisis lebih lanjut.

Jika kedua matriks invertibel, persamaan $Ax=\lambda Bx$ ekuivalen dengan nilai eigen $\lambda$ dari $B^{-1}A$. Invers matriks itu adalah $A^{-1}B$, dengan nilai eigen $1/\lambda$. Matriks $BA^{-1}$ serupa dengan $A^{-1}B$, sebab

```math
B(A^{-1}B)B^{-1}=BA^{-1}.
```

Oleh karena itu, nilai eigen $BA^{-1}$ merupakan resiprokal nilai eigen pasangan awal.

Sekarang perhatikan pasangan invers dengan urutan yang tidak sama: persamaan $B^{-1}y=\mu A^{-1}y$ memberikan

```math
AB^{-1}y=\mu y.
```

Karena $AB^{-1}=(BA^{-1})^{-1}$, nilai eigen $\mu$ ialah resiprokal nilai eigen $BA^{-1}$. Tetapi $BA^{-1}$ sendiri telah mempunyai nilai eigen resiprokal terhadap pasangan awal. Jadi pasangan $(B^{-1},A^{-1})$ justru mempunyai spektrum yang sama dengan $(A,B)$ ketika keduanya invertibel.

Sebaliknya pasangan $(A^{-1},B^{-1})$ memberikan $BA^{-1}$ sebagai matriks eigen biasa, sehingga nilai eigennya resiprokal terhadap pasangan awal. Inilah mengapa urutan invers dan urutan pasangan harus disebutkan secara eksplisit.

Contoh $A=\operatorname{diag}(6,2)$ dan $B=\operatorname{diag}(2,4)$. Pasangan $(A,B)$ memiliki nilai eigen 3 dan $1/2$.

- Pasangan $(B,A)$ memiliki nilai eigen $1/3$ dan 2.
- Pasangan $(A^{-1},B^{-1})$ memiliki nilai eigen $1/3$ dan 2.
- Pasangan $(B^{-1},A^{-1})$ memiliki nilai eigen 3 dan $1/2$.

Ketiga hasil tidak dapat disamakan tanpa memeriksa urutan.

### Batas teorema jika $B$ tidak positif definit

Jika $B$ simetris tetapi indefinit (memiliki arah positif dan negatif), penyebut $x^TBx$ dapat negatif atau nol untuk $x\ne0$. Karena itu hasil bagi tidak lagi terdefinisi pada seluruh ruang bukan nol.

Contoh pasangan pada akhir bagian 2,

```math
A=\begin{pmatrix}0&1\\1&0\end{pmatrix},\quad
B=\operatorname{diag}(1,-1)
```

memiliki persamaan karakteristik $-\lambda^2-1=0$. Tidak terdapat nilai eigen real. Jadi asumsi simetri pada kedua matriks saja tidak menjamin kesimpulan teorema SPD.

Jika $B$ singular, masalah nilai eigen pasangan bahkan dapat mempunyai derajat karakteristik kurang dari $n$, atau determinan pasangan dapat identik nol. Contoh $A=I_2$, $B=\operatorname{diag}(1,0)$ memberi $\det(A-\lambda B)=1-\lambda$, bukan polinomial derajat dua. Kita tidak memakai $\det(A-\lambda B)=0$ untuk mengklaim jumlah nilai eigen berhingga sebanyak $n$ tanpa asumsi yang tepat.

### Makna sebagai perbandingan dua ukuran

Hasil bagi tergeneralisasi membandingkan dua bentuk kuadrat pada arah yang sama. Jika kita menetapkan $x^TBx=1$, bentuk $A$ mempunyai ekstrem $\lambda_1,\lambda_n$. Secara geometris batas tersebut berada pada elipsoid satuan yang diberikan oleh $B$, bukan harus bola satuan Euclidean.

Bentuk ini muncul antara lain ketika membandingkan ukuran dua energi kuadratik atau dalam pembahasan kelengkungan permukaan. Korman menggunakannya dalam geometri diferensial untuk menghubungkan bentuk fundamental pertama dan kedua. Pembuktian sifat geometri tersebut memerlukan kalkulus multivariabel dan regularitas permukaan, sehingga diteruskan pada jembatan kalkulus yang sesuai. Hasil aljabar yang kita buktikan di sini sudah dapat dipakai tanpa mengasumsikan teori geometri tersebut.

**Dasar pengetahuan.** Kesimpulan nilai eigen real dan basis lengkap berasal dari reduksi simetris dengan $B^{1/2}$. Ortogonalitas dan nilai ekstrem dibuktikan melalui produk dalam berbobot serta teorema spektral. Syarat SPD tidak dihapus hanya karena rumus determinan tetap dapat ditulis untuk pasangan matriks lain.

## 4. Latihan bertingkat

### Rayleigh biasa

1. Hitung $\mathcal R_A(x)$ untuk $A=\operatorname{diag}(2,5)$ dan $x=(1,2)^T$.
2. Dengan $A$ nomor 1, hitung hasil bagi pada $x=(3,6)^T$ dan bandingkan.
3. Untuk $A=\operatorname{diag}(-3,4)$, tentukan ekstrem Rayleigh dan semua arah pencapainya.
4. Untuk $A=\operatorname{diag}(2,2,7)$, tentukan himpunan vektor bukan nol yang mencapai minimum.
5. Jika $A=-4I_3$, berapa hasil bagi Rayleigh setiap vektor bukan nol?
6. Mengapa $x=0$ harus dikecualikan dari domain hasil bagi?
7. Untuk $A=\begin{pmatrix}5&2\\2&5\end{pmatrix}$, cari nilai eigen, minimum, maksimum dan garis pencapai ekstrem.
8. Dengan $A$ nomor 7, hitung hasil bagi pada $x=(2,-1)^T$.
9. Jika nilai eigen terkecil 1 dan terbesar 6 pada matriks simetris, berikan batas bagi $x^TAx$ untuk $\|x\|=4$.
10. Jika $Ax=\lambda x$, $x\ne0$, buktikan $\mathcal R_A(x)=\lambda$.
11. Apakah $\mathcal R_A(x)=\lambda$ menjamin $x$ merupakan vektor eigen untuk setiap $\lambda$? Berikan noncontoh dengan nilai eigen yang bukan ekstrem.
12. Buktikan bahwa jika $\mathcal R_A(x)=\lambda_{\max}$, semua komponen $x$ di ruang eigen dengan nilai lebih kecil harus nol.
13. Untuk $A=\operatorname{diag}(0,3)$, bandingkan minimum dan maksimum Rayleigh pada vektor bukan nol dengan ekstrem bentuk kuadrat pada bola tertutup satuan.
14. Untuk $A=2I_2$, bandingkan minimum bentuk kuadrat pada bola tertutup satuan dan pada permukaan satuan.
15. Hitung hasil bagi untuk matriks antisimetris $A=\begin{pmatrix}0&2\\-2&0\end{pmatrix}$ dan jelaskan mengapa teorema ekstrem nilai eigen tidak berlaku.

### Diagonalisasi serentak

16. Untuk $B=\operatorname{diag}(9,4)$, tentukan $B^{1/2}$ dan $B^{-1/2}$.
17. Dengan $B$ nomor 16 dan $A=\operatorname{diag}(18,12)$, hitung $C=B^{-1/2}AB^{-1/2}$. Berikan $S$ yang membuat $S^TBS=I$ dan $S^TAS$ diagonal.
18. Untuk $B=\operatorname{diag}(1,4)$, $A=\begin{pmatrix}3&2\\2&12\end{pmatrix}$, hitung $C$ dan diagonalikan secara ortogonal.
19. Dengan pasangan nomor 18, bentuk $S=B^{-1/2}V$ dan sebutkan kedua diagonal hasil kongruensi.
20. Jelaskan mengapa $B^{-1/2}AB^{-1/2}$ simetris ketika $A$ simetris dan $B$ SPD.
21. Apakah matriks $S$ pada diagonalisasi serentak kongruen selalu ortogonal? Gunakan $A=I_2$, $B=\operatorname{diag}(4,1)$ sebagai noncontoh.
22. Buktikan bahwa jika dua matriks simetris dapat didiagonalkan oleh matriks ortogonal yang sama, maka keduanya berkomutasi.
23. Untuk $A=\operatorname{diag}(1,2)$ dan $B=\begin{pmatrix}2&1\\1&2\end{pmatrix}$, periksa apakah $AB=BA$. Apakah pasangan ini memiliki diagonal serentak ortogonal?
24. Pada pasangan nomor 23, apakah teorema diagonalisasi serentak kongruen dapat diterapkan? Jelaskan.
25. Berikan contoh dua matriks tidak SPD yang tetap diagonal secara serentak.
26. Mengapa $B=\operatorname{diag}(1,0)$ tidak dapat diputihkan dengan transformasi invertibel menjadi identitas?
27. Untuk $A=\begin{pmatrix}0&2\\2&0\end{pmatrix}$ dan $B=\operatorname{diag}(1,-1)$, jelaskan mengapa keduanya tidak dapat didiagonalkan secara kongruen serentak oleh matriks invertibel real.
28. Jika $AB=BA$ dan $Ax=\lambda x$, buktikan $Bx$ berada pada ruang eigen $\lambda$ (mengizinkan vektor nol).
29. Untuk $B=2I_3$, bagaimana cara menyederhanakan sebarang matriks simetris $A$ secara serentak dengan $B$?

### Pasangan eigen tergeneralisasi

30. Temukan nilai eigen pasangan $A=\operatorname{diag}(4,-3)$, $B=\operatorname{diag}(2,6)$.
31. Dengan pasangan nomor 30, berikan vektor eigen yang mempunyai norma-$B$ satu.
32. Untuk $A=\begin{pmatrix}3&2\\2&3\end{pmatrix}$ dan $B=\begin{pmatrix}2&1\\1&2\end{pmatrix}$, temukan nilai eigen pasangan dengan memakai vektor $(1,1)^T$ dan $(1,-1)^T$.
33. Berikan basis $B$-ortonormal untuk pasangan nomor 32.
34. Untuk $B=\operatorname{diag}(9,1)$, normalkan $x=(1,2)^T$ terhadap produk dalam berbobot $B$.
35. Buktikan bahwa daftar vektor bukan nol yang saling $B$-ortogonal bebas linear.
36. Untuk $A=\begin{pmatrix}5&1\\1&2\end{pmatrix}$, $B=\operatorname{diag}(2,1)$, periksa apakah $B^{-1}A$ simetris. Apakah nilai eigennya tetap real?
37. Untuk pasangan pada nomor 36, hitung $\det(A-\lambda B)$, lalu tentukan nilai eigen pasangan.
38. Jika vektor eigen pasangan $x,y$ mempunyai nilai eigen $\lambda,\mu$ berbeda, buktikan $x^TBy=0$.
39. Untuk $A=\operatorname{diag}(8,3)$, $B=\operatorname{diag}(2,3)$, tentukan ekstrem Rayleigh tergeneralisasi beserta semua pencapainya.
40. Dengan pasangan nomor 39, hitung hasil bagi pada $x=(1,2)^T$.
41. Untuk $A=\operatorname{diag}(3,6,1)$ dan $B=\operatorname{diag}(1,2,1)$, tentukan ekstrem Rayleigh tergeneralisasi serta dimensi ruang pencapai maksimumnya.
42. Untuk $A=\operatorname{diag}(10,4)$ dan $B=\operatorname{diag}(2,8)$, tentukan spektrum pasangan awal, pasangan tertukar $(B,A)$, pasangan invers $(A^{-1},B^{-1})$, dan pasangan invers-tertukar $(B^{-1},A^{-1})$.
43. Apakah rumus resiprokal berlaku untuk nilai eigen nol? Gunakan $A=\operatorname{diag}(0,3)$, $B=I_2$ untuk menjelaskan.
44. Untuk $A=I_2$, $B=\operatorname{diag}(1,0)$, hitung derajat $\det(A-\lambda B)$ dan jelaskan batas teori SPD.
45. Buktikan bahwa jika $B$ SPD dan $C=B^{-1/2}AB^{-1/2}$, setiap vektor eigen $z$ dari $C$ menghasilkan vektor eigen tergeneralisasi $x=B^{-1/2}z$.
46. Jelaskan mengapa hasil bagi $\mathcal R_{A,B}$ tidak dijamin memiliki ekstrem real berhingga bila $B$ indefinit; berikan contoh penyebut nol pada vektor bukan nol.

## 5. Pembahasan latihan

1. Pembilang $2(1)^2+5(2)^2=22$, penyebut $1+4=5$. Hasil bagi $22/5$.
2. Pembilang dan penyebut sama-sama berpangkat dua dari skala 3, berubah dengan faktor 9. Hasilnya tetap $22/5$.
3. Minimum $-3$ pada semua vektor $(c,0)^T$ dengan $c\ne0$; maksimum 4 pada semua $(0,c)^T$ dengan $c\ne0$.
4. Nilai eigen minimum 2 berulang pada ruang eigen yang dibentang $e_1,e_2$. Jadi pencapai minimum adalah seluruh vektor bukan nol $(x_1,x_2,0)^T$.
5. $\mathcal R_A(x)=-4x^Tx/(x^Tx)=-4$. Minimum dan maksimum sama, semua arah mencapainya.
6. Penyebut $x^Tx$ nol tepat ketika $x=0$, sehingga pecahan tidak didefinisikan.
7. Vektor $(1,-1)^T$ memiliki nilai eigen 3, sedangkan $(1,1)^T$ memiliki nilai eigen 7. Minimum 3 pada garis $x_2=-x_1$ tanpa nol; maksimum 7 pada garis $x_2=x_1$ tanpa nol.
8. Pembilang $5(4)+4(2)(-1)+5(1)=17$, penyebut 5. Hasil bagi $17/5$.
9. Dari batas Rayleigh, $1\|x\|^2\le x^TAx\le6\|x\|^2$. Dengan norma 4, batasnya $16\le x^TAx\le96$.
10. $x^TAx=x^T(\lambda x)=\lambda x^Tx$. Bagi penyebut yang positif.
11. Tidak. Ambil $A=\operatorname{diag}(1,2,3)$ dan $x=(1,0,1)^T$. Hasil bagi $(1+3)/2=2$, nilai eigen tengah, tetapi $Ax=(1,0,3)^T$ bukan kelipatan dari $x$.
12. Dekomposisi basis eigen ortonormal memberi $0=\sum_i(\lambda_{\max}-\lambda_i)c_i^2$. Semua suku tidak negatif. Jika $\lambda_i\lt \lambda_{\max}$, maka $c_i=0$.
13. Rayleigh minimum 0 dan maksimum 3. Pada bola tertutup, nilai bentuk kuadrat $3x_2^2$ berkisar dari 0 sampai 3 juga, tetapi pencapai minimum termasuk nol; hasil bagi tidak terdefinisi di nol.
14. Bentuknya $2\|x\|^2$. Pada bola tertutup, minimum nol di asal; pada permukaan satuan, minimum 2 di semua titik.
15. $x^TAx=2x_1x_2-2x_2x_1=0$. Hasil bagi selalu nol. Matriks tidak simetris dan nilai eigen biasa $\pm2i$ tidak sama dengan ekstrem real tersebut.
16. $B^{1/2}=\operatorname{diag}(3,2)$, $B^{-1/2}=\operatorname{diag}(1/3,1/2)$.
17. $C=\operatorname{diag}(18/9,12/4)=\operatorname{diag}(2,3)$. Sudah diagonal, pilih $V=I$ dan $S=B^{-1/2}$. Maka $S^TBS=I$, $S^TAS=C$.
18. $B^{-1/2}=\operatorname{diag}(1,1/2)$. Maka $C=\begin{pmatrix}3&1\\1&3\end{pmatrix}$. Vektor eigen satuan $(1,-1)^T/\sqrt2$ dan $(1,1)^T/\sqrt2$ memiliki nilai eigen 2 dan 4. Ambil $V$ menggunakan kedua kolom tersebut.
19. $S=\frac1{\sqrt2}\begin{pmatrix}1&1\\-1/2&1/2\end{pmatrix}$. Konstruksinya memberi $S^TBS=I_2$ dan $S^TAS=\operatorname{diag}(2,4)$.
20. Karena $B^{-1/2}$ simetris dan $A^T=A$, transpos dari produk tersebut sama dengan $B^{-1/2}A^TB^{-1/2}=B^{-1/2}AB^{-1/2}$.
21. Tidak. Pilih $S=\operatorname{diag}(1/2,1)$ sehingga $S^TBS=I$ dan $S^TAS=\operatorname{diag}(1/4,1)$. Tetapi $S^TS\ne I$, jadi bukan ortogonal. Bahkan $B$ tidak dapat berubah menjadi identitas melalui kongruensi ortogonal karena nilai eigennya 4 dan 1.
22. Jika $A=QD_AQ^T$ dan $B=QD_BQ^T$, maka $AB=QD_AD_BQ^T=QD_BD_AQ^T=BA$ karena kedua diagonal berkomutasi.
23. $AB=\begin{pmatrix}2&1\\2&4\end{pmatrix}$, $BA=\begin{pmatrix}2&2\\1&4\end{pmatrix}$. Berbeda, sehingga tidak dapat didiagonalkan oleh matriks ortogonal yang sama.
24. Ya. $A$ SPD dengan nilai eigen 1 dan 2. $B$ juga SPD dengan nilai eigen 1 dan 3. Salah satunya saja sudah cukup untuk teorema kongruensi.
25. Misalnya $A=\operatorname{diag}(1,-1)$ dan $B=\operatorname{diag}(-2,0)$; keduanya sudah diagonal, tidak satu pun SPD.
26. Kongruensi memakai $S$ invertibel mempertahankan rank, sehingga rank $S^TBS$ tetap 1. Sedangkan rank $I_2=2$. Jadi mustahil.
27. $B^{-1}A=\begin{pmatrix}0&2\\-2&0\end{pmatrix}$ mempunyai nilai eigen $\pm2i$. Jika kedua bentuk dapat didiagonalkan dengan satu $S$ invertibel, maka $(S^TBS)^{-1}(S^TAS)$ adalah matriks diagonal real yang serupa dengan $B^{-1}A$. Kontradiksi.
28. $A(Bx)=B(Ax)=\lambda Bx$. Ini adalah kondisi keanggotaan ruang eigen, yang mencakup nol.
29. Karena $B=2I$, pilih $S=(1/\sqrt2)V$ dengan $V$ ortogonal yang mendiagonalkan $A$. Maka $S^TBS=I$ dan $S^TAS=\frac12V^TAV$ diagonal. Alternatifnya, gunakan $V$ saja untuk membuat kedua bentuk diagonal.
30. Rasio diagonal masing-masing $4/2=2$ dan $-3/6=-1/2$. Vektor eigen berkaitan dengan $e_1$ dan $e_2$.
31. Untuk $e_1$, norma-$B=\sqrt2$; untuk $e_2$, norma-$B=\sqrt6$. Hasil $e_1/\sqrt2$ dan $e_2/\sqrt6$.
32. Jika $u=(1,1)^T$, maka $Au=5u$, $Bu=3u$, sehingga $\lambda=5/3$. Untuk $v=(1,-1)^T$, $Av=v$, $Bv=v$, sehingga $\lambda=1$.
33. $u^TBu=3u^Tu=6$ dan $v^TBv=2$. Basis $B$-ortonormal $u/\sqrt6,v/\sqrt2$.
34. $x^TBx=9(1)^2+(2)^2=13$. Hasilnya $(1,2)^T/\sqrt{13}$.
35. Jika $\sum_i c_ix_i=0$, ambil produk dalam-$B$ dengan $x_j$. Semua suku silang hilang, memberi $c_jx_j^TBx_j=0$. Karena $x_j\ne0$ dan $B$ SPD, $c_j=0$.
36. $B^{-1}A=\begin{pmatrix}5/2&1/2\\1&2\end{pmatrix}$, tidak simetris. Nilai eigennya tetap real karena serupa dengan $B^{-1/2}AB^{-1/2}$ yang simetris.
37. $\det(A-\lambda B)=(5-2\lambda)(2-\lambda)-1=2\lambda^2-9\lambda+9$. Akar $\lambda=(9\pm\sqrt9)/4$, yaitu $3/2$ dan 3.
38. Simetri $A,B$ memberi $y^TAx=x^TAy$, sedangkan persamaan eigen menyatakan kedua ruas masing-masing $\lambda x^TBy$ dan $\mu x^TBy$. Jadi $(\lambda-\mu)x^TBy=0$. Karena nilainya berbeda, ortogonalitas berbobot mengikuti.
39. Rasio diagonal 4 dan 1. Minimum 1 di arah $e_2$, maksimum 4 di arah $e_1$; semua kelipatan bukan nol mencapai ekstrem terkait.
40. Pembilang $8+3(4)=20$, penyebut $2+3(4)=14$, hasil $10/7$.
41. Rasio diagonal 3, 3, 1. Minimum 1 pada garis $e_3$ tanpa nol; maksimum 3 pada bidang $x_3=0$ tanpa nol, berdimensi dua.
42. Pasangan awal mempunyai spektrum $\{5,1/2\}$. Pasangan tertukar mempunyai $\{1/5,2\}$. Pasangan $(A^{-1},B^{-1})$ juga $\{1/5,2\}$, sedangkan $(B^{-1},A^{-1})$ mempunyai $\{5,1/2\}$.
43. Tidak. Pada pasangan awal, 0 adalah nilai eigen dan $1/0$ tidak terdefinisi. Setelah pertukaran, $Ix=\mu Ax$ memberi $x_1=0$ dan untuk solusi bukan nol $\mu=1/3$. Tidak ada kebalikan nol sebagai nilai berhingga.
44. $\det(A-\lambda B)=1-\lambda$, berderajat satu, bukan dua. Karena $B$ singular, ia bukan SPD; tidak ada $B^{-1/2}$ sebagai invers real nonsingular dan pembuktian lengkap spektrum $n$ nilai real dari teorema definit tidak dapat diterapkan.
45. Jika $Cz=\lambda z$, kalikan dengan $B^{1/2}$ dari kiri: $AB^{-1/2}z=\lambda B^{1/2}z=\lambda B(B^{-1/2}z)$. Definisikan $x=B^{-1/2}z\ne0$; ini tepat persamaan pasangan.
46. Misalnya $B=\operatorname{diag}(1,-1)$ dan $x=(1,1)^T\ne0$. Penyebut $x^TBx=0$. Jika $A=I_2$, pembilang 2, sehingga hasil bagi tak terdefinisi pada $x$. Pada arah yang mendekati garis tersebut dari sisi dengan penyebut positif atau negatif, hasil bagi dapat menuju tak hingga positif atau negatif. Jadi teorema ekstrem berhingga tidak berlaku umum.

## 6. Evaluasi mandiri

E1. Untuk $A=\begin{pmatrix}6&-2\\-2&6\end{pmatrix}$, cari ekstrem Rayleigh serta semua pencapainya. Hitung pula $\mathcal R_A(3,-1)$.

E2. Misalkan $A=A^T$ mempunyai nilai eigen $-1,-1,4,4$. Buktikan batas $-\|x\|^2\le x^TAx\le4\|x\|^2$ dan tentukan dimensi ruang pencapai minimum dan maksimum Rayleigh.

E3. Buktikan bahwa ekstrem Rayleigh pada vektor bukan nol setara dengan ekstrem bentuk kuadrat pada permukaan satuan. Jelaskan perbedaan dengan bola tertutup untuk $A$ negatif definit.

E4. Untuk $B=\operatorname{diag}(4,9)$, $A=\begin{pmatrix}8&6\\6&18\end{pmatrix}$, hitung $C$, diagonalikan secara ortogonal, dan tentukan $S$ yang memberi $S^TBS=I$, $S^TAS$ diagonal.

E5. Buktikan teorema diagonalisasi serentak melalui kongruensi untuk pasangan simetris jika salah satu SPD. Mengapa matriks perubahan koordinat tidak harus ortogonal?

E6. Untuk $A=\begin{pmatrix}12&4\\4&3\end{pmatrix}$, $B=\operatorname{diag}(4,1)$, hitung persamaan karakteristik pasangan, nilai eigen, dan basis $B$-ortonormal.

E7. Gunakan pasangan E6 untuk menentukan ekstrem Rayleigh tergeneralisasi dan semua pencapainya; hitung hasil bagi pada $x=(1,1)^T$.

E8. Buktikan bahwa $B^{-1}A$ serupa dengan $B^{-1/2}AB^{-1/2}$ ketika $A$ simetris dan $B$ SPD. Jelaskan mengapa ini cukup untuk menjamin nilai eigen real dan diagonalizabilitas, walaupun $B^{-1}A$ tidak harus simetris.

E9. Untuk $A=\operatorname{diag}(1,6,-3)$ dan $B=\operatorname{diag}(2,2,3)$, tulis spektrum pasangan awal, pasangan invers yang tidak ditukar, dan pasangan invers yang ditukar.

E10. Jelaskan lengkap syarat kesamaan ekstrem Rayleigh tergeneralisasi ketika nilai eigen minimum berulang. Mengapa memilih satu vektor eigen untuk nilai eigen minimum tidak mencakup seluruh pencapai?

## 7. Pembahasan evaluasi

E1. $A(1,1)^T=4(1,1)^T$ dan $A(1,-1)^T=8(1,-1)^T$. Minimum 4 pada garis $x_2=x_1$ tanpa nol, maksimum 8 pada garis $x_2=-x_1$ tanpa nol. Untuk $(3,-1)^T$, pembilang $6(9)-4(3)(-1)+6=72$, penyebut 10, sehingga hasil bagi $36/5$.

E2. Dekomposisi $x$ dalam basis eigen ortonormal menghasilkan $x^TAx=\sum_i\lambda_i c_i^2$ dan $\|x\|^2=\sum_i c_i^2$. Karena semua $\lambda_i$ berada di $[-1,4]$, batas mengikuti dengan mengalikan setiap $\lambda_i$ oleh bobot nonnegatif $c_i^2$. Ruang pencapai minimum adalah ruang eigen $-1$ berdimensi 2; maksimum ruang eigen 4 juga berdimensi 2. Tolak vektor nol dari himpunan pencapai hasil bagi.

E3. Untuk $x\ne0$, ambil $u=x/\|x\|$. Hasil bagi $\mathcal R_A(x)=u^TAu$, dan setiap vektor satuan memang muncul dalam normalisasi ini. Jika $A$ negatif definit, maksimum pada permukaan satuan adalah nilai eigen terbesar yang masih negatif. Pada bola tertutup satuan, nilai nol di asal menjadi maksimum.

E4. $B^{-1/2}=\operatorname{diag}(1/2,1/3)$, sehingga

```math
C=\begin{pmatrix}2&1\\1&2\end{pmatrix}.
```

Nilai eigen $1,3$, dengan kolom vektor eigen satuan $(1,-1)^T/\sqrt2$, $(1,1)^T/\sqrt2$. Ambil

```math
S=\frac1{\sqrt2}\begin{pmatrix}1/2&1/2\\-1/3&1/3\end{pmatrix}.
```

Dari konstruksi, $S^TBS=I_2$ dan $S^TAS=\operatorname{diag}(1,3)$.

E5. Anggap $B$ SPD. Teorema spektral membentuk $B^{-1/2}$ real simetris invertibel, dengan $B^{-1/2}BB^{-1/2}=I$. Bentuk $C=B^{-1/2}AB^{-1/2}$ simetris. Ada $V$ ortogonal sehingga $V^TCV$ diagonal. Tetapkan $S=B^{-1/2}V$; maka $S^TBS=I$ dan $S^TAS=V^TCV$ diagonal. Jika $A$ yang SPD, tukarkan perannya. Matriks $B^{-1/2}$ umumnya tidak ortogonal karena ia mengubah skala sepanjang arah eigen $B$, sehingga $S$ juga tidak harus ortogonal.

E6. Persamaan karakteristik

```math
(12-4\lambda)(3-\lambda)-16
=4(\lambda-1)(\lambda-5)=0.
```

Nilai eigen 1 dan 5. Untuk $\lambda=1$, persamaan $(A-B)x=0$ memberi $8x_1+4x_2=0$, jadi $x_2=-2x_1$. Untuk $\lambda=5$, persamaan $(A-5B)x=0$ memberi $-8x_1+4x_2=0$, jadi $x_2=2x_1$. Pilih $u_1=(1,-2)^T$, $u_2=(1,2)^T$. Masing-masing mempunyai norma-$B$ $2\sqrt2$, sehingga basis $B$-ortonormal $u_1/(2\sqrt2),u_2/(2\sqrt2)$. Produk dalam berbobotnya nol.

E7. Minimum 1 pada semua vektor bukan nol $(s,-2s)^T$, maksimum 5 pada semua $(s,2s)^T$. Untuk $(1,1)^T$, pembilang $12+8+3=23$, penyebut $4+1=5$. Hasil bagi $23/5$, terletak di interval $[1,5]$.

E8. Tulis $C=B^{-1/2}AB^{-1/2}$. Kalikan $B^{-1/2}$ dari kiri dan $B^{1/2}$ dari kanan. Hasilnya $B^{-1/2}CB^{1/2}=B^{-1}A$. Ini keserupaan melalui transformasi invertibel. Karena $C=C^T$ simetris real, teorema spektral memberi semua nilai eigen real dan basis lengkap. Keserupaan memelihara nilai eigen dan membawa basis eigen melalui transformasi invertibel; maka $B^{-1}A$ juga diagonalizable atas real meskipun tidak selalu simetris.

E9. Pasangan awal memiliki rasio diagonal $\{1/2,3,-1\}$. Semua matriks invertibel. Pasangan invers $(A^{-1},B^{-1})$ memiliki spektrum resiprokal $\{2,1/3,-1\}$. Pasangan invers-tertukar $(B^{-1},A^{-1})$ memiliki spektrum sama seperti awal $\{1/2,3,-1\}$.

E10. Tulis $x=\sum_i c_i x_i$ dalam basis eigen pasangan $B$-ortonormal. Jika hasil bagi sama dengan nilai minimum $\lambda_{\min}$, maka $\sum_i(\lambda_i-\lambda_{\min})c_i^2=0$. Semua suku tidak negatif, sehingga koefisien dengan nilai eigen lebih besar harus nol. Koefisien pada nilai eigen minimum boleh sembarang asalkan tidak semuanya nol. Karena ruang eigen minimum dapat berdimensi lebih dari satu, pencapainya adalah semua vektor bukan nol dalam ruang eigen itu, tidak hanya kelipatan satu vektor yang dipilih.

## 8. Gerbang penguasaan dan kredit

Sebelum melanjutkan, Anda harus dapat:

- Membuktikan batas Rayleigh beserta kondisi kesamaan lengkap, termasuk nilai eigen ekstrem berulang serta larangan vektor nol.
- Menyatakan perbedaan kongruensi, keserupaan, dan diagonalisasi ortogonal serentak.
- Menjelaskan mengapa satu bentuk SPD dapat dinormalisasi menjadi identitas dengan $B^{-1/2}$, lalu kedua bentuk dapat didiagonalkan serentak.
- Membedakan $B^{-1}A$ yang belum tentu simetris dari $B^{-1/2}AB^{-1/2}$ yang simetris.
- Membuktikan ortogonalitas berbobot dan keberadaan basis lengkap $B$-ortonormal, serta ekstrem Rayleigh pasangan.
- Membedakan penukaran pasangan dan pembalikan matriks ketika membahas resiprokal, serta menyebutkan kapan syarat invertibilitas dan SPD dibutuhkan.

**Kredit sumber.** Philip Korman, *Lectures on Linear Algebra and Its Applications*, manuskrip pengguna 15 Agustus 2023 (R5a), §5.6 hlm. cetak 173–184 diperiksa lengkap. Dasar kongruensi hlm. 175–177 dan diagonalisasi serentak hlm. 177–178 mendukung bagian 2; hasil bagi Rayleigh hlm. 179–181 mendukung bagian 1. Pembahasan representasi bentuk kuadrat, inersia, serta Hilbert dan keluarga latihan bentuk kuadrat dasar telah diletakkan pada bagian sebelumnya. Di sini sumber hlm. 179 menyebut permukaan satuan sebagai bola satuan; kita membuat syarat $\|x\|=1$ eksplisit. Hlm. 181 juga ditulis dengan $x\ne0$ dan kondisi kesamaan diperluas menjadi seluruh ruang eigen ekstrem.

Philip Korman, manuskrip lengkap 20 Agustus 2023 (R5b), §7.5 hlm. cetak 288–291, [naskah resmi penulis](https://homepages.uc.edu/~kormanp/Text1.pdf), diperiksa bersama bagian dan latihan yang relevan. Sumber pada hlm. 288 menyatakan $B^{-1}A$ simetris, padahal tidak selalu; bukti di sini memakai matriks simetris yang serupa $B^{-1/2}AB^{-1/2}$. Hlm. 289–290 membahas Rayleigh tergeneralisasi dalam dimensi dua dengan nilai eigen berbeda; perluasan pada semua dimensi hingga dan nilai berulang dibuktikan secara eksplisit dengan basis lengkap $B$-ortonormal. Hlm. 291 latihan 3 perlu menyebut vektor tak nol pada keluarga $B$-ortogonal, dan latihan 4 mengenai persamaan $B^{-1}x=\lambda A^{-1}x$ dikaitkan dengan resiprokal spektrum $BA^{-1}$ dengan kedua matriks invertibel, bukan disamakan dengan resiprokal spektrum pasangan $(A,B)$. Materi permukaan dan kelengkungan pada hlm. 284–291 tidak dianggap selesai; aplikasi itu memerlukan prasyarat diferensial multivariabel yang ditempatkan pada jembatan kalkulus. Semua contoh dan latihan dirancang baru, dengan bukti aljabar dan pemeriksaan eksak.
