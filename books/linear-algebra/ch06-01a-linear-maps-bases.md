# Bab 6.1 A — Pemetaan linear, representasi matriks, dan perubahan basis

## Matriks sebagai cara menulis sebuah pemetaan

Matriks tidak harus dipahami hanya sebagai susunan bilangan. Matriks dapat menyatakan suatu aturan yang mengubah vektor masukan menjadi vektor keluaran. Jika aturan itu linear, seluruh tindakannya dapat dicatat dalam jumlah informasi yang berhingga: cukup mengetahui keluaran dari setiap vektor basis.

Dalam bab ini kita akan membedakan tiga hal yang sering tercampur:

- Vektor sebagai objek dalam ruang.
- Pemetaan yang mengubah vektor menjadi vektor lain.
- Matriks yang menyatakan pemetaan tersebut dalam basis tertentu.

Pembedaan ini penting karena matriks suatu pemetaan dapat berubah ketika basis berubah, meskipun pemetaannya sendiri tidak berubah.

## 1. Definisi pemetaan linear (LA06.01)

**Pemetaan** (*map*) atau **transformasi** (*transformation*, dari Latin *transformare*, mengubah bentuk) adalah fungsi yang memasangkan setiap objek dalam domain dengan tepat satu objek dalam kodomain. Domain adalah himpunan masukan; kodomain adalah himpunan tempat keluaran ditetapkan. Citra adalah himpunan keluaran yang benar-benar tercapai.

Kita mulai dari ruang vektor real berdimensi hingga, khususnya subruang dari $\mathbb R^n$. Tuliskan $T:V\to W$ untuk suatu fungsi dari ruang vektor $V$ menuju ruang vektor $W$.

Pemetaan $T$ disebut **linear** (*linear*, berkaitan dengan Latin *linea*, garis) apabila untuk setiap $u,v\in V$ dan setiap $c\in\mathbb R$ memenuhi dua syarat:

```math
T(u+v)=T(u)+T(v),
\qquad T(cu)=cT(u).
```

Syarat pertama disebut **aditivitas**, dari gagasan menambahkan. Syarat kedua disebut **homogenitas skalar**, dari Yunani *homogenēs*, berjenis sama. Di sini maknanya spesifik: penskalaan masukan oleh bilangan real $c$ harus menghasilkan penskalaan keluaran oleh bilangan yang sama.

Kita dapat menguji kedua syarat itu sekaligus dengan identitas

```math
T(au+bv)=aT(u)+bT(v),
\qquad a,b\in\mathbb R.
```

Jika $T$ aditif dan homogen, identitas ini diperoleh dengan menggunakan kedua syarat satu per satu. Sebaliknya jika identitas tersebut berlaku untuk semua masukan dan skalar, ambil $a=b=1$ untuk memperoleh aditivitas; ambil $b=0$ untuk memperoleh homogenitas.

Karena penjumlahan berhingga dapat dikelompokkan, induksi memperluasnya ke sembarang kombinasi linear berhingga:

```math
T\left(\sum_{i=1}^{k}c_i v_i\right)
=\sum_{i=1}^{k}c_iT(v_i).
```

Inilah inti kata linear. Pemetaan tidak harus menjaga panjang, sudut, ataupun dimensi. Ia harus menjaga operasi linear.

### Contoh: pemetaan yang linear

Ambil $T:\mathbb R^3\to\mathbb R^2$ dengan

```math
T(x_1,x_2,x_3)=(2x_1-x_3,\ x_2+3x_3).
```

Setiap komponen keluaran adalah kombinasi linear komponen masukan. Misalkan $u=(u_1,u_2,u_3)^T$ dan $v=(v_1,v_2,v_3)^T$. Untuk $a,b\in\mathbb R$, komponen pertama dari $T(au+bv)$ adalah

```math
2(au_1+bv_1)-(au_3+bv_3)
=a(2u_1-u_3)+b(2v_1-v_3).
```

Komponen kedua dapat dipisah dengan cara yang sama. Jadi $T(au+bv)=aT(u)+bT(v)$ dan $T$ linear.

Contoh lain adalah fungsi bernilai skalar $L:\mathbb R^3\to\mathbb R$:

```math
L(x_1,x_2,x_3)=4x_1-2x_2+x_3.
```

Pemetaan linear dari ruang vektor ke medan skalarnya disebut **fungsional linear** (*linear functional*). Keluaran hanya satu bilangan, tetapi tetap memenuhi definisi linearitas.

### Syarat yang perlu: vektor nol

Ambil sembarang $u\in V$ dan tetapkan skalar $c=0$. Karena linearitas,

```math
T(0)=T(0u)=0T(u)=0.
```

Nol di kiri adalah nol dalam domain; nol di kanan adalah nol dalam kodomain. Tidak harus memiliki jumlah komponen sama.

Akibatnya, jika $T(0)\ne0$, kita segera mengetahui pemetaan tidak linear. Misalnya,

```math
F(x,y)=(3x-y,\ x+y+2)
```

memiliki $F(0,0)=(0,2)$, sehingga tidak linear. Pemetaan $F(x)=Ax+b$ dengan $b$ tetap disebut **pemetaan afin** (*affine*, dari Latin *affinis*, bertetangga atau terkait). Ia merupakan gabungan suatu pemetaan linear dan translasi. Pemetaan afin tepat linear ketika $b=0$.

Namun syarat $T(0)=0$ saja tidak cukup. Contoh:

```math
H:\mathbb R^2\to\mathbb R,\qquad H(x,y)=xy.
```

Nol dipetakan ke nol. Tetapi $H(1,0)=0$ dan $H(0,1)=0$, sedangkan $H(1,1)=1$. Aditivitas gagal karena

```math
H((1,0)+(0,1))\ne H(1,0)+H(0,1).
```

Contoh lain $G(x)=x^2$ pada $\mathbb R$ memberi $G(2)=4$ tetapi $2G(1)=2$. Homogenitas gagal. Pengujian beberapa masukan dapat menemukan noncontoh, tetapi tidak membuktikan linearitas untuk semua masukan. Untuk membuktikan linearitas diperlukan argumen umum.

### Pemetaan linear tidak harus bijektif

Pemetaan nol $T(x)=0$ untuk semua $x\in V$ linear. Pemetaan identitas $I_V(x)=x$ juga linear. Kedua pemetaan ini memiliki perilaku geometris yang sangat berbeda.

Proyeksi koordinat $(x,y,z)\mapsto(x,y)$ juga linear. Ia menghilangkan informasi komponen ketiga. Jadi linearitas tidak berarti bahwa transformasi dapat dibalik atau tidak kehilangan informasi.

**Dasar pengetahuan.** Linearitas adalah definisi yang berlaku secara universal untuk semua kombinasi linear. Satu noncontoh cukup untuk membantahnya. Bentuk yang terlihat seperti garis, atau pemetaan yang menjaga nol saja, belum menjadi bukti linearitas.

## 2. Representasi standar dan pemetaan ditentukan oleh basis (LA06.02)

Ambil $A\in\mathbb R^{m\times n}$ dan definisikan $T_A:\mathbb R^n\to\mathbb R^m$ dengan

```math
T_A(x)=Ax.
```

Identitas operasi matriks memberi

```math
T_A(au+bv)=A(au+bv)=aAu+bAv
=aT_A(u)+bT_A(v).
```

Jadi setiap matriks menentukan suatu pemetaan linear.

Pertanyaan sebaliknya: apakah setiap pemetaan linear di antara kedua ruang tersebut mempunyai representasi matriks?

### Teorema representasi standar

Ambil basis standar $E=(e_1,\ldots,e_n)$ di $\mathbb R^n$. Setiap $x=(x_1,\ldots,x_n)^T$ memiliki representasi

```math
x=x_1e_1+\cdots+x_ne_n.
```

Karena $T$ linear,

```math
T(x)=x_1T(e_1)+\cdots+x_nT(e_n).
```

Bentuk matriks $A$ dengan menggunakan keluaran $T(e_j)$ sebagai kolom ke-$j$ dalam koordinat standar $\mathbb R^m$:

```math
A=[\,T(e_1)\ T(e_2)\ \cdots\ T(e_n)\,].
```

Kita memperoleh $T(x)=Ax$. Matriks ini berukuran $m\times n$, karena tiap keluaran mempunyai $m$ komponen dan ada $n$ vektor basis standar domain.

Matriks representasi standar ini tunggal. Jika $A'$ juga memenuhi $T(x)=A'x$ untuk setiap $x$, ambil $x=e_j$. Kita peroleh $Ae_j=A'e_j$, artinya kolom ke-$j$ kedua matriks sama. Karena hal itu berlaku untuk semua $j$, $A=A'$.

### Contoh: membangun matriks dari rumus

Untuk pemetaan

```math
T(x,y,z)=(2x-y+z,\ -x+4z),
```

kita hitung $T(e_1)=(2,-1)^T$, $T(e_2)=(-1,0)^T$, dan $T(e_3)=(1,4)^T$.

Susun sebagai kolom:

```math
A=\begin{pmatrix}2&-1&1\\-1&0&4\end{pmatrix}.
```

Sebagai pemeriksaan, $T(2,1,-1)=(2,-6)^T$, dan perkalian matriks memberi hasil yang sama. Matriks ini tidak persegi, karena domain memiliki tiga komponen dan kodomain dua komponen.

Untuk fungsional $L(x,y,z)=4x-2y+z$, matriks representasi standar hanyalah baris $\begin{pmatrix}4&-2&1\end{pmatrix}$ berukuran $1\times3$.

### Contoh: membaca keluaran basis geometris

Misalkan $T:\mathbb R^3\to\mathbb R^3$ mengirim $(x,y,z)$ ke $(x,z,y)$. Jadi $T$ menukar komponen kedua dan ketiga.

```math
T(e_1)=e_1,\qquad T(e_2)=e_3,\qquad T(e_3)=e_2.
```

Matriksnya

```math
A=\begin{pmatrix}1&0&0\\0&0&1\\0&1&0\end{pmatrix}.
```

Untuk rotasi planar terhadap titik asal, hasil rotasi vektor basis standar dapat dibaca dari geometri lingkaran satuan. Pada sudut $\theta$, $e_1$ berubah menjadi $(\cos\theta,\sin\theta)^T$ dan $e_2$ berubah menjadi $(-\sin\theta,\cos\theta)^T$. Matriks standar yang dihasilkan ialah

```math
R_\theta=\begin{pmatrix}\cos\theta&-\sin\theta\\
\sin\theta&\cos\theta\end{pmatrix}.
```

Sifat linearitas rotasi dapat diturunkan secara aljabar dari aksi matriks ini pada setiap vektor, misalnya dari rumus penjumlahan sudut bagi koordinat polar (termasuk vektor nol). Pembahasan lebih lanjut tentang rotasi, refleksi, proyeksi, serta komposisinya disediakan di bagian sesudahnya.

### Teorema pemetaan ditentukan oleh basis mana pun

Misalkan $(v_1,\ldots,v_n)$ basis dari $V$. Tentukan sembarang vektor $w_1,\ldots,w_n$ dalam $W$. Tidak perlu menyaratkan bahwa $w_i$ bebas linear atau basis.

Definisikan

```math
T\left(\sum_{i=1}^{n}c_i v_i\right)
=\sum_{i=1}^{n}c_i w_i.
```

Karena koordinat masukan terhadap basis $V$ unik, aturan itu mempunyai tepat satu keluaran untuk setiap masukan; dengan demikian ia merupakan fungsi yang terdefinisi baik. Aditivitas dan homogenitas mengikuti dari penjumlahan serta penskalaan koefisien basis. Maka $T$ linear.

Selain itu $T(v_i)=w_i$. Jika pemetaan linear lain juga memiliki nilai sama pada semua vektor basis, tindakan keduanya pada setiap kombinasi basis sama. Jadi hanya ada satu pemetaan linear seperti itu.

Contoh: andaikan basis domain $\mathbb R^2$ ialah $v_1=(2,1)^T$, $v_2=(1,1)^T$. Kita diberi

```math
T(v_1)=(2,0,1)^T,\qquad T(v_2)=(1,-1,3)^T.
```

Kita belum diberikan rumus $T(x,y)$, tetapi nilai tersebut memadai. Untuk $(x,y)^T=c_1v_1+c_2v_2$,

```math
2c_1+c_2=x,\qquad c_1+c_2=y.
```

Maka $c_1=x-y$, $c_2=2y-x$. Gunakan linearitas:

```math
\begin{aligned}
T(x,y)&=(x-y)(2,0,1)^T+(2y-x)(1,-1,3)^T\\
&=(x,\ x-2y,\ -2x+5y)^T.
\end{aligned}
```

Standar matriksnya ialah

```math
A=\begin{pmatrix}1&0\\1&-2\\-2&5\end{pmatrix}.
```

Ini juga menunjukkan mengapa kita tidak dapat menetapkan keluaran secara bebas pada daftar masukan yang tergantung linear. Jika $v_3=v_1+v_2$, linearitas mengharuskan $T(v_3)=T(v_1)+T(v_2)$. Memberi nilai lain akan membuat data tidak konsisten.

**Dasar pengetahuan.** Eksistensi dan ketunggalan representasi matriks berasal dari eksistensi dan ketunggalan koordinat basis. Matriks menyimpan tindakan pemetaan pada basis; ia tidak diperoleh dengan memeriksa beberapa masukan acak.

## 3. Kernel, citra, rank dan invers pemetaan (LA06.03)

Sekarang kita mendefinisikan konsep yang sebelumnya telah dipelajari untuk matriks langsung pada pemetaan linear $T:V\to W$.

**Kernel** ($\ker T$) adalah semua masukan yang menghasilkan vektor nol. **Citra** ($\operatorname{im}T$) adalah semua keluaran yang dapat dicapai.

```math
\ker T=\{v\in V:T(v)=0\},
\qquad
\operatorname{im}T=\{T(v):v\in V\}.
```

Kernel adalah subruang dari $V$. Jika $T(u)=T(v)=0$, maka $T(au+bv)=aT(u)+bT(v)=0$. Nol juga termasuk kernel.

Citra adalah subruang dari $W$. Jika $y_1=T(u_1)$ dan $y_2=T(u_2)$, setiap kombinasi $ay_1+by_2=T(au_1+bu_2)$ masih keluaran yang dapat dicapai. Nol berada di dalam citra melalui $T(0)=0$.

Jika $A$ adalah matriks standar dari $T:\mathbb R^n\to\mathbb R^m$, maka $\ker T=N(A)$ dan $\operatorname{im}T=C(A)$. Definisi langsung pada pemetaan ini juga bekerja saat domain atau kodomain merupakan subruang, bukan seluruh $\mathbb R^n$.

Contoh:

```math
T:\mathbb R^3\to\mathbb R^2,\qquad
T(x,y,z)=(x+2z,\ y-z).
```

Kernel diperoleh dari $x+2z=0$ dan $y-z=0$, jadi

```math
\ker T=\operatorname{span}\{(-2,1,1)^T\}.
```

Untuk sembarang $(a,b)^T\in\mathbb R^2$, $T(a,b,0)=(a,b)^T$. Maka $\operatorname{im}T=\mathbb R^2$.

Rank transformasi adalah dimensi citranya, sedangkan nullitas adalah dimensi kernelnya. Di sini rank 2 dan nullitas 1.

### Teorema dimensi bagi pemetaan linear

Untuk $V$ berdimensi hingga $n$, kita punya

```math
\dim V=\dim(\ker T)+\dim(\operatorname{im}T).
```

Bukti berikut menjelaskan mengapa rumus ini tidak bergantung pada koordinat standar.

Ambil basis $(k_1,\ldots,k_s)$ dari $\ker T$. Perluas menjadi basis $(k_1,\ldots,k_s,v_1,\ldots,v_r)$ dari $V$. Jadi $n=s+r$. Jika suatu vektor $x$ dituliskan menggunakan basis ini, linearitas meniadakan bagian kernel dan menyisakan kombinasi dari $T(v_1),\ldots,T(v_r)$.

Maka vektor $T(v_i)$ membentang citra. Untuk membuktikan bebas linear, andaikan

```math
\sum_{i=1}^{r}c_iT(v_i)=0.
```

Berarti $\sum_i c_iv_i$ berada di $\ker T$, dan oleh sebab itu merupakan kombinasi dari $k_j$. Pindahkan kombinasi tersebut ke ruas lain: kita memperoleh relasi linear dari basis lengkap $V$. Kebebasan basis memaksa semua $c_i=0$. Jadi keluaran dari vektor tambahan merupakan basis citra, sehingga $\dim\operatorname{im}T=r$.

Teorema ini ialah bentuk koordinat-bebas dari rank-nullity yang sudah kita buktikan dengan pivot.

### Injektif, surjektif, bijektif

Pemetaan $T$ injektif jika $T(u)=T(v)$ mengharuskan $u=v$. Untuk pemetaan linear, ini setara dengan $\ker T=\{0\}$. Sebab $T(u)=T(v)$ ekuivalen dengan $T(u-v)=0$. Sebaliknya, jika $T$ injektif, $T(v)=0=T(0)$ mengharuskan $v=0$.

Pemetaan $T:V\to W$ surjektif jika $\operatorname{im}T=W$. Dengan dimensi hingga, ini ekuivalen dengan $\dim\operatorname{im}T=\dim W$. Jika $\dim V\gt \dim W$, teorema dimensi memaksa kernel bukan nol sehingga injektivitas tidak mungkin. Jika $\dim V\lt \dim W$, rank tidak dapat mencapai dimensi kodomain sehingga surjektivitas tidak mungkin.

Pemetaan **bijektif** menggabungkan injektivitas dan surjektivitas. Artinya setiap $y\in W$ berasal dari tepat satu $x\in V$.

### Invers dari pemetaan linear bijektif tetap linear

Misalkan $T:V\to W$ linear dan bijektif. Definisikan $T^{-1}:W\to V$ dengan mengambil masukan unik dari setiap keluaran.

Ambil $y_1,y_2\in W$. Tulis $x_i=T^{-1}(y_i)$. Untuk $a,b\in\mathbb R$,

```math
T(ax_1+bx_2)=ay_1+by_2.
```

Karena masukan yang menghasilkan $ay_1+by_2$ unik, kita memperoleh

```math
T^{-1}(ay_1+by_2)
=ax_1+bx_2
=aT^{-1}(y_1)+bT^{-1}(y_2).
```

Jadi invers linear. Dalam koordinat standar, jika $A$ merupakan matriks invertibel dari $T$, representasi $T^{-1}$ adalah $A^{-1}$.

Contoh: untuk $T(x,y)=(x+2y,3y)$, setiap keluaran $(a,b)$ memberi $y=b/3$ dan $x=a-2b/3$, sehingga

```math
T^{-1}(a,b)=(a-2b/3,\ b/3).
```

Pemetaan ini linear. Sebaliknya, proyeksi $(x,y)\mapsto x$ tidak memiliki invers dua sisi karena kehilangan komponen $y$.

**Dasar pengetahuan.** Keberadaan invers memerlukan ketunggalan dan ketercapaian untuk semua keluaran. Linearitas saja tidak mengimplikasikan bijektivitas. Teorema dimensi menjelaskan batas-batas keberadaan itu tanpa menghitung matriks tertentu.

## 4. Matriks pemetaan antara dua basis (LA06.04)

Pada bagian sebelumnya, matriks standar menggunakan basis standar domain dan basis standar kodomain. Mari sekarang izinkan kedua ruang memakai basis yang berbeda.

Ambil $T:V\to W$ dengan basis terurut

```math
B=(v_1,\ldots,v_n),\qquad
C=(w_1,\ldots,w_m).
```

Untuk $x\in V$ dan $y\in W$, koordinat $[x]_B\in\mathbb R^n$ dan $[y]_C\in\mathbb R^m$ merupakan vektor bilangan yang menyatakan koefisien pada basis masing-masing.

Kita ingin membuat matriks $M$ yang memenuhi hubungan

```math
[T(x)]_C=M[x]_B.
```

### Koordinat menjaga kombinasi linear

Sebelum membuat matriks itu, buktikan sifat koordinat. Jika $x=\sum_i c_i v_i$ dan $z=\sum_i d_i v_i$, maka

```math
ax+bz=\sum_i(ac_i+bd_i)v_i.
```

Ketunggalan koordinat memberi $[ax+bz]_B=a[x]_B+b[z]_B$. Jadi fungsi yang mengubah vektor menjadi koordinat basis adalah pemetaan linear. Ia juga bijektif dari $V$ menuju $\mathbb R^n$: setiap daftar koefisien dapat dipakai untuk membentuk satu vektor, dan setiap vektor memiliki daftar koefisien tunggal.

### Derivasi matriks relatif

Tuliskan $[x]_B=(c_1,\ldots,c_n)^T$. Maka $x=\sum_i c_i v_i$. Karena $T$ linear,

```math
[T(x)]_C=\left[\sum_i c_iT(v_i)\right]_C
=\sum_i c_i[T(v_i)]_C.
```

Rumus ini sama dengan produk matriks dengan kolom-kolom koordinat $[T(v_i)]_C$. Definisikan

```math
[T]_{C\leftarrow B}
=\bigl[\,[T(v_1)]_C\ \cdots\ [T(v_n)]_C\,\bigr].
```

Lalu

```math
[T(x)]_C=[T]_{C\leftarrow B}[x]_B.
```

Tanda panah dalam indeks sengaja menunjukkan arah aliran koordinat: basis $B$ adalah bahasa masukan, basis $C$ adalah bahasa keluaran. Matriks berukuran $m\times n$, karena kolom berjumlah $n$ dan setiap kolom mempunyai $m$ koordinat.

**Kesalahan umum:** cukup menghitung $T(v_i)$ lalu menaruhnya sebagai kolom tanpa mengubah keluaran ke koordinat $C$. Cara itu benar hanya jika $C$ adalah basis standar di ruang keluaran yang bersangkutan.

### Contoh lengkap dengan domain dan kodomain berbeda dimensi

Ambil $T:\mathbb R^2\to\mathbb R^3$ dengan rumus standar

```math
T(x,y)=(2x+y,\ -x+3y,\ 4x).
```

Gunakan basis domain

```math
B=(v_1,v_2),\qquad
v_1=(1,1)^T,\quad v_2=(1,-1)^T.
```

Gunakan basis kodomain

```math
C=(w_1,w_2,w_3),\qquad
w_1=(1,0,0)^T,\ w_2=(0,1,0)^T,\ w_3=(1,1,1)^T.
```

Kedua daftar adalah basis: matriks kolom basis pertama memiliki determinan $-2$, dan matriks kolom basis kedua segitiga dengan diagonal satu.

Mula-mula hitung gambar setiap vektor domain:

```math
T(v_1)=(3,2,4)^T,\qquad
T(v_2)=(1,-4,4)^T.
```

Sekarang cari koordinat keluaran terhadap $C$. Jika $(a,b,c)^T=pw_1+qw_2+rw_3$, maka

```math
p+r=a,\quad q+r=b,\quad r=c.
```

Jadi koordinat relatif adalah $(a-c,b-c,c)^T$. Terapkan pada kedua gambar:

```math
[T(v_1)]_C=(-1,-2,4)^T,\qquad
[T(v_2)]_C=(-3,-8,4)^T.
```

Matriks relatif kemudian

```math
[T]_{C\leftarrow B}
=\begin{pmatrix}-1&-3\\-2&-8\\4&4\end{pmatrix}.
```

Uji dengan $[x]_B=(2,-1)^T$. Vektor aslinya ialah $x=2v_1-v_2=(1,3)^T$. Pemetaan standar memberi

```math
T(1,3)=(5,8,4)^T.
```

Koordinat terhadap $C$ adalah $(1,4,4)^T$. Perkalian matriks relatif juga memberi

```math
\begin{pmatrix}-1&-3\\-2&-8\\4&4\end{pmatrix}
\begin{pmatrix}2\\-1\end{pmatrix}
=\begin{pmatrix}1\\4\\4\end{pmatrix}.
```

Perhatikan: $(1,4,4)^T$ bukan vektor keluaran standar $(5,8,4)^T$. Ia merupakan daftar koefisien yang merekonstruksi keluaran tersebut di basis $C$.

### Domain dan kodomain subruang

Definisi ini juga berlaku jika $V,W$ merupakan subruang dari ruang lebih besar. Contoh $V=\{(x,y,0)^T:x,y\in\mathbb R\}$ dan $W=\operatorname{span}\{(1,1,1)^T\}$, sehingga $\dim V=2$, $\dim W=1$.

Pemetaan $T(x,y,0)=(x-y)(1,1,1)^T$ mempunyai representasi relatif $\begin{pmatrix}1&-1\end{pmatrix}$ jika basis domain $(e_1,e_2)$ dan basis kodomain $(1,1,1)^T$. Meskipun vektor fisik masukan serta keluaran sama-sama mempunyai tiga komponen standar, matriks relatif berukuran $1\times2$ karena menggunakan dimensi subruang masing-masing.

**Dasar pengetahuan.** Matriks relatif diturunkan dari linearitas pemetaan dan linearitas koordinat. Basis masukan dan keluaran harus disebutkan; tanpa keduanya, simbol matriks belum menjelaskan arti koordinat.

## 5. Matriks transisi dan perubahan basis (LA06.05)

**Transisi** (*transition*, dari Latin *transire*, melintas atau berpindah) dalam konteks ini menyatakan konversi daftar koordinat dari satu basis menuju basis lain. Vektornya tetap sama; bahasa koordinatnya yang berubah.

Misalkan $B=(v_1,\ldots,v_n)$ dan $D=(u_1,\ldots,u_n)$ adalah basis terurut dari ruang yang sama $V$.

### Matriks transisi langsung

Peta identitas $I_V$ mengirim setiap vektor kepada dirinya sendiri. Matriks relatif dari identitas dengan basis awal $B$ dan basis akhir $D$ adalah

```math
P_{D\leftarrow B}=
\bigl[\,[v_1]_D\ \cdots\ [v_n]_D\,\bigr].
```

Dengan demikian,

```math
[x]_D=P_{D\leftarrow B}[x]_B.
```

Matriks transisi adalah invertibel, karena peta koordinat terhadap setiap basis bijektif. Inversnya adalah matriks transisi ke arah sebaliknya:

```math
P_{D\leftarrow B}^{-1}=P_{B\leftarrow D}.
```

Jika ada basis ketiga $F$, konversi dari $B$ ke $D$ lalu $D$ ke $F$ memberi

```math
P_{F\leftarrow B}=P_{F\leftarrow D}P_{D\leftarrow B}.
```

Persamaan ini berlaku karena kedua ruas menghasilkan koordinat $[x]_F$ yang sama untuk semua koordinat masukan dalam basis $B$.

### Bentuk matriks transisi pada ruang penuh

Misalkan $V=\mathbb R^n$. Bentuk matriks kolom standar $P_B=[v_1\ \cdots\ v_n]$ dan $P_D=[u_1\ \cdots\ u_n]$. Kedua matriks invertibel karena masing-masing kolom merupakan basis.

Vektor standar $x$ dapat dipulihkan dari koordinat dalam basis $B$ atau basis $D$.

```math
x=P_B[x]_B=P_D[x]_D.
```

Kalikan dari kiri dengan $P_D^{-1}$:

```math
[x]_D=P_D^{-1}P_B[x]_B.
```

Maka $P_{D\leftarrow B}=P_D^{-1}P_B$. Jika $V$ merupakan subruang dengan basis lebih sedikit daripada dimensi ruang ambient, matriks kolom standar dapat persegi panjang dan tidak mempunyai invers dua sisi. Dalam keadaan itu, hitung kolom koordinat relatif secara langsung atau gunakan basis acuan dari $V$ sendiri.

Contoh perubahan antara dua basis $\mathbb R^2$:

```math
P_B=\begin{pmatrix}1&1\\1&-1\end{pmatrix},
\qquad P_D=\begin{pmatrix}2&1\\1&1\end{pmatrix}.
```

Matriks invers $P_D$ adalah $\begin{pmatrix}1&-1\\-1&2\end{pmatrix}$, sehingga

```math
P_{D\leftarrow B}=P_D^{-1}P_B
=\begin{pmatrix}0&2\\1&-3\end{pmatrix}.
```

Jika $[x]_B=(3,1)^T$, maka $[x]_D=(2,0)^T$. Kedua representasi memberi vektor standar yang sama:

```math
P_B(3,1)^T=(4,2)^T=P_D(2,0)^T.
```

### Representasi matriks ketika dua basis berubah

Ambil $T:\mathbb R^n\to\mathbb R^m$ dengan matriks standar $A$. Misalkan $P=[v_1\ \cdots\ v_n]$ adalah matriks basis domain dan $Q=[w_1\ \cdots\ w_m]$ matriks basis kodomain. Keduanya persegi dan invertibel karena masing-masing merupakan basis penuh.

Untuk masukan koordinat $c=[x]_B$, vektor standar $x=Pc$. Keluaran standar adalah $Ax=APc$. Lalu koordinat keluaran dalam basis $C$ memenuhi $[T(x)]_C=Q^{-1}Ax$.

Oleh karena itu,

```math
[T]_{C\leftarrow B}=Q^{-1}AP.
```

Urutan faktor penting. Aliran dari kanan ke kiri ialah

1. $P$: koordinat masukan di basis $B$ menjadi vektor standar.
2. $A$: melakukan pemetaan yang sebenarnya dalam koordinat standar.
3. $Q^{-1}$: keluaran standar dikonversi ke koordinat basis $C$.

Jika hanya basis masukan berubah, sedangkan basis keluaran tetap standar, maka $Q=I_m$ dan matriks baru $AP$. Jika hanya basis keluaran berubah, matriksnya $Q^{-1}A$.

Pada contoh bagian 4, kita mempunyai

```math
A=\begin{pmatrix}2&1\\-1&3\\4&0\end{pmatrix},\quad
P=\begin{pmatrix}1&1\\1&-1\end{pmatrix},\quad
Q=\begin{pmatrix}1&0&1\\0&1&1\\0&0&1\end{pmatrix}.
```

Perkalian $AP$ memberikan

```math
AP=\begin{pmatrix}3&1\\2&-4\\4&4\end{pmatrix},
```

yaitu keluaran standar dari kedua vektor basis input. Lalu

```math
Q^{-1}AP
=\begin{pmatrix}1&0&-1\\0&1&-1\\0&0&1\end{pmatrix}
\begin{pmatrix}3&1\\2&-4\\4&4\end{pmatrix}
=\begin{pmatrix}-1&-3\\-2&-8\\4&4\end{pmatrix}.
```

Hasilnya sama dengan metode menghitung setiap kolom relatif satu per satu.

### Keserupaan matriks: pemetaan yang sama dalam satu basis baru

Khusus ketika $T:\mathbb R^n\to\mathbb R^n$, dan kita memakai basis baru yang sama untuk masukan dan keluaran, $Q=P$.

```math
A'=P^{-1}AP.
```

Matriks $A$ dan $A'$ disebut **serupa** (*similar*, dari Latin *similis*, serupa). Mereka merepresentasikan pemetaan linear yang sama dalam dua sistem koordinat, secara tepat untuk basis dan konvensi yang sedang dipakai. Matriks serupa tidak harus memiliki entri sama.

Contoh: ambil pemetaan $T(x,y)=(2x,3y)$ dan basis baru yang menukar $e_1$ dengan $e_2$.

```math
A=\begin{pmatrix}2&0\\0&3\end{pmatrix},
\quad P=\begin{pmatrix}0&1\\1&0\end{pmatrix}=P^{-1}.
```

Jika basis masukan saja ditukar, representasinya

```math
AP=\begin{pmatrix}0&2\\3&0\end{pmatrix}.
```

Jika basis masukan **dan** keluaran ditukar, representasinya

```math
P^{-1}AP=\begin{pmatrix}3&0\\0&2\end{pmatrix}.
```

Kedua hasil benar tetapi menjawab dua pertanyaan berbeda. Menggunakan $AP$ untuk kedua basis berubah akan salah.

Contoh rotasi memperjelas perbedaan. Pada basis standar, matriks rotasi adalah

```math
A=\begin{pmatrix}c&-s\\s&c\end{pmatrix},
\qquad c=\cos\theta,\ s=\sin\theta.
```

Tukar urutan basis menjadi $(e_2,e_1)$ dengan matriks $P$ di atas. Mengambil nilai $T(e_2),T(e_1)$ sebagai kolom standar menghasilkan

```math
AP=\begin{pmatrix}-s&c\\c&s\end{pmatrix}.
```

Hasil tersebut memakai bahasa masukan baru dan bahasa keluaran lama. Jika kita menghendaki satu basis baru yang sama pada kedua sisi, perlu konversi keluaran:

```math
P^{-1}AP=\begin{pmatrix}c&s\\-s&c\end{pmatrix}.
```

Meskipun tampilan matriks terbaru menyerupai rotasi sebesar $-\theta$ dalam koordinat standar, pemetaan yang direpresentasikan masih rotasi geometris semula. Perubahan basis telah menukar orientasi koordinat.

### Rumus koordinat yang lebih umum

Jika $M=[T]_{C\leftarrow B}$ sudah diberikan dalam basis awal $B,C$, tetapi kita hendak memakai basis baru $D,F$, maka

```math
[T]_{F\leftarrow D}
=P_{F\leftarrow C}\,M\,P_{B\leftarrow D}.
```

Baca dari kanan: ubah dahulu koordinat domain baru menjadi domain lama; terapkan matriks lama; ubah koordinat kodomain lama ke kodomain baru.

Kita tidak perlu menebak formula. Tulis aliran koordinat dengan basis yang disebutkan di setiap langkah agar arah inverse tidak tertukar.

### Invarian dan hal yang belum boleh disimpulkan

Perubahan basis tidak mengubah kernel sebagai himpunan vektor abstrak, maupun citra sebagai himpunan vektor keluaran. Yang berubah hanyalah koordinat dari vektor-vektor tersebut.

Secara matriks, $A'=Q^{-1}AP$ memiliki rank yang sama dengan $A$ karena perkalian kiri dan kanan oleh matriks invertibel mempertahankan rank. Jika $A'c=0$ maka $APc=0$, sehingga $x=Pc$ ialah anggota kernel geometris. Hubungan kernel koordinat ini harus dibedakan dari kesamaan literal himpunan koordinat.

Untuk **endomorfisme** (*endomorphism*, dari Yunani *endon*, di dalam, dan *morphē*, bentuk; pemetaan linear dari suatu ruang ke dirinya sendiri), keserupaan juga mempertahankan nilai eigen. Jika $T(v)=\lambda v$ dan $v\ne0$, dalam basis $B$ persamaan yang tepat adalah

```math
[T]_{B\leftarrow B}[v]_B=\lambda[v]_B.
```

Dengan kata lain, vektor koordinat $[v]_B$ menjadi vektor eigen matriks relatif. Kita tidak boleh menganggap daftar koordinat standar $v$ otomatis merupakan vektor eigen yang sama untuk matriks relatif baru. Teori nilai eigen dan pembuktiannya diperdalam pada bab berikutnya.

**Dasar pengetahuan.** Semua formula perubahan basis adalah hasil dari persamaan koordinat yang diturunkan dan komposisi pemetaan. Keserupaan membutuhkan basis yang sama pada domain dan kodomain dari endomorfisme. Produk $Q^{-1}AP$ dengan dua basis independen bukan otomatis keserupaan, bahkan ketika ukuran matriks persegi.

## 6. Latihan bertingkat

### Definisi dan representasi standar

1. Tentukan domain dan kodomain yang sesuai untuk $T(x,y,z)=(x-y,2z)$ sebagai peta dari $\mathbb R^3$.
2. Tunjukkan $T(x,y)=(3x,-2y,x+y)$ linear melalui kombinasi dua masukan.
3. Apakah $F(x,y)=(x+y,2x-1)$ linear? Jelaskan dengan nilai pada nol.
4. Apakah $F(x,y)=(xy,y)$ linear? Tunjukkan kegagalan aditivitas.
5. Apakah $g:\mathbb R\to\mathbb R$, $g(t)=\lvert t\rvert$, linear? Gunakan homogenitas.
6. Apakah $G(x,y)=(0,0,0)$ merupakan pemetaan linear dari $\mathbb R^2$ ke $\mathbb R^3$?
7. Buktikan $T(-u)=-T(u)$ untuk pemetaan linear.
8. Jika $T$ linear dengan $T(u)=(2,1)^T$ dan $T(v)=(1,3)^T$, hitung $T(2u-3v)$.
9. Jika $T$ linear dan $w=3u-v$, tetapi data menyatakan $T(u)=1$, $T(v)=2$, $T(w)=7$, apakah data konsisten?
10. Temukan matriks standar $T(x,y,z)=(3x+z,-y+2z)$.
11. Temukan matriks standar $L(x,y,z)=2x+5y-4z$.
12. Temukan matriks standar $T(x,y,z,w)=(w,x,z,y)$.
13. Temukan matriks standar dari refleksi pada bidang $yz$ di $\mathbb R^3$.
14. Pemetaan linear $T:\mathbb R^2\to\mathbb R^3$ memenuhi $T(e_1)=(1,2,0)^T$ dan $T(e_2)=(-1,1,3)^T$. Cari $T(3,-2)$.
15. Jika $T(1,1)=(2,3)^T$ dan $T(1,-1)=(4,1)^T$, cari $T(e_1)$ dan $T(e_2)$ dengan asumsi linearitas.
16. Pemetaan linear $T,S:\mathbb R^4\to\mathbb R^3$ bersepakat pada keempat vektor basis standar. Buktikan $T=S$.

### Kernel, citra, dan invers

17. Cari kernel dan citra $T(x,y,z)=(x+z,y+2z)$.
18. Cari rank dan nullitas dari nomor 17.
19. Apakah pemetaan nomor 17 injektif? Apakah surjektif?
20. Cari kernel dan citra $T(x,y)=(x,y,x-y)$.
21. Apakah pemetaan nomor 20 injektif dan surjektif?
22. Untuk $T:\mathbb R^5\to\mathbb R^3$ yang surjektif, tentukan nullitas.
23. Untuk $T:\mathbb R^2\to\mathbb R^4$ yang injektif, tentukan rank dan apakah surjektif.
24. Pemetaan $T:\mathbb R^3\to\mathbb R^3$ memiliki kernel berdimensi nol. Buktikan ia bijektif.
25. Cari invers pemetaan $T(x,y)=(2x+y,3y)$ dan periksa komposisi kedua arahnya.
26. Buktikan kernel pemetaan linear nol dari $V$ menuju $W$ adalah seluruh $V$.
27. Berikan noncontoh terhadap pernyataan bahwa semua pemetaan linear memiliki invers.
28. Misalkan $\dim V=5$, $\dim W=6$, dan $\dim\ker T=2$. Berapa rank $T$?
29. Buktikan bahwa jika $T$ linear dan $y_0=T(x_0)$, semua pra-citra $y_0$ adalah $x_0+\ker T$.
30. Cari citra $T:\mathbb R^2\to\mathbb R^3$, $T(x,y)=(x+y,2x+2y,-x-y)$ dan berikan basisnya.

### Koordinat dan perubahan basis

31. Gunakan notasi $[T]_{C\leftarrow B}$. Jelaskan dimensi matriks jika $B$ memiliki 3 anggota dan $C$ memiliki 5 anggota.
32. Untuk $T(x,y)=(3x+y,x-y)$ dan basis domain $B=((1,1)^T,(0,1)^T)$, cari matriks pemetaan jika basis keluaran standar.
33. Gunakan pemetaan nomor 32, tetapi basis domain standar dan basis keluaran $C=((1,1)^T,(0,1)^T)$. Cari matriks relatif.
34. Gunakan pemetaan nomor 32 dan pakai basis $B$ tersebut pada kedua sisi. Temukan matriks representasi baru.
35. Untuk basis $B=((1,1)^T,(1,-1)^T)$, ubah $[x]_B=(4,1)^T$ ke koordinat standar.
36. Dengan basis nomor 35, cari $[x]_B$ jika koordinat standar $x=(6,2)^T$.
37. Untuk $B=((1,2)^T,(0,1)^T)$ dan $C=((1,0)^T,(1,1)^T)$, cari $P_{C\leftarrow B}$.
38. Periksa matriks transisi nomor 37 pada $[x]_B=(2,-1)^T$ dengan membentuk vektor standar melalui kedua basis.
39. Untuk $T(x,y,z)=(x-y,2z)$, gunakan basis domain standar dan basis keluaran $C=((1,1)^T,(0,1)^T)$. Temukan matriks relatif.
40. Gunakan $T:\mathbb R^2\to\mathbb R^3$ dengan $T(e_1)=(1,2,3)^T$ dan $T(e_2)=(0,-1,2)^T$. Gunakan basis domain $B=((1,1)^T,(0,1)^T)$ dan kodomain standar. Cari matriks relatif.
41. Jika $A$ mempunyai ukuran $4\times2$, apa ukuran $P,Q$ pada $Q^{-1}AP$ ketika basis domain dan kodomain penuh diubah?
42. Untuk $A=\operatorname{diag}(4,1)$ dan $P=\begin{pmatrix}0&1\\1&0\end{pmatrix}$, hitung $AP$ dan $P^{-1}AP$. Jelaskan bedanya.
43. Buktikan matriks transisi dari suatu basis ke basis yang sama adalah identitas.
44. Buktikan $P_{B\leftarrow C}P_{C\leftarrow B}=I$.
45. Jika $A'=Q^{-1}AP$ dengan $P,Q$ invertibel, buktikan rank kedua matriks sama.

## 7. Pembahasan latihan

1. Domain $\mathbb R^3$, kodomain $\mathbb R^2$ karena ada dua komponen keluaran.
2. Tiap komponen memenuhi $T(au+bv)=aT(u)+bT(v)$ melalui distributivitas bilangan real. Komponen ketiga, misalnya, menjadi $a(u_1+u_2)+b(v_1+v_2)$.
3. Tidak. $F(0,0)=(0,-1)\ne(0,0)$.
4. Ambil $u=(1,0)$ dan $v=(0,1)$. $F(u)+F(v)=(0,1)$, sedangkan $F(u+v)=(1,1)$.
5. Tidak. $g(-1)=1$ sedangkan $-g(1)=-1$.
6. Ya; setiap masukan dan setiap kombinasi linear menghasilkan nol, memenuhi definisi.
7. Homogenitas dengan skalar $-1$ memberi $T(-u)=(-1)T(u)$.
8. $2(2,1)^T-3(1,3)^T=(1,-7)^T$.
9. Tidak. Linearitas mengharuskan $T(w)=3(1)-2=1$, bukan 7.
10. Matriks standar $\begin{pmatrix}3&0&1\\0&-1&2\end{pmatrix}$.
11. Matriks baris $\begin{pmatrix}2&5&-4\end{pmatrix}$.
12. Matriks $\begin{pmatrix}0&0&0&1\\1&0&0&0\\0&0&1&0\\0&1&0&0\end{pmatrix}$.
13. Refleksi $(x,y,z)\mapsto(-x,y,z)$ mempunyai matriks $\operatorname{diag}(-1,1,1)$.
14. $3(1,2,0)^T-2(-1,1,3)^T=(5,4,-6)^T$.
15. $e_1=\frac12[(1,1)^T+(1,-1)^T]$ sehingga $T(e_1)=(3,2)^T$. $e_2=\frac12[(1,1)^T-(1,-1)^T]$ sehingga $T(e_2)=(-1,1)^T$.
16. Setiap $x$ merupakan kombinasi keempat basis. Kedua pemetaan memberi kombinasi sama dari hasil yang sama; maka $T(x)=S(x)$.
17. Persamaan kernel $x=-z$, $y=-2z$ memberi $\ker T=\operatorname{span}\{(-1,-2,1)^T\}$. Setiap keluaran $(a,b)$ dicapai dari $(a,b,0)$; citra $\mathbb R^2$.
18. Rank 2, nullitas 1.
19. Tidak injektif karena kernel berdimensi satu; surjektif karena citra seluruh kodomain.
20. Kernel nol karena dua komponen pertama langsung menentukan masukan. Citra membentang $(1,0,1)^T$ dan $(0,1,-1)^T$.
21. Injektif karena kernel nol; tidak surjektif karena rank 2 sementara kodomain berdimensi 3.
22. Rank 3, sehingga nullitas $5-3=2$.
23. Rank 2 (kernel nol); tidak surjektif karena dimensi kodomain 4.
24. Rank $3-0=3$. Kernel nol memberi injektivitas dan rank sama dengan dimensi kodomain memberi surjektivitas.
25. Jika $a=2x+y$ dan $b=3y$, maka $y=b/3$, $x=a/2-b/6$. Jadi $T^{-1}(a,b)=(a/2-b/6,b/3)$. Substitusi ke $T$ memberi $(a,b)$; substitusi $a=2x+y,b=3y$ ke invers memberi $(x,y)$.
26. Untuk setiap $v\in V$, $T(v)=0_W$, sehingga semua anggota $V$ ada dalam kernel.
27. Proyeksi $(x,y)\mapsto x$ linear tetapi berbeda masukan seperti $(1,0)$ dan $(1,1)$ mempunyai keluaran sama.
28. Rank $5-2=3$.
29. Jika $T(x)=y_0$, maka $T(x-x_0)=0$, yaitu $x-x_0\in\ker T$. Sebaliknya setiap $x_0+z$ untuk $z\in\ker T$ dipetakan ke $y_0$.
30. $T(x,y)=(x+y)(1,2,-1)^T$. Karena $x+y$ dapat menjadi bilangan real apa saja, citra ialah $\operatorname{span}\{(1,2,-1)^T\}$ dan basis terdiri dari vektor itu.
31. Ukuran $5\times3$, karena tiap kolom menyimpan lima koordinat keluaran untuk satu dari tiga basis masukan.
32. $T(1,1)=(4,0)^T$ dan $T(0,1)=(1,-1)^T$. Basis keluaran standar, jadi matriks $\begin{pmatrix}4&1\\0&-1\end{pmatrix}$.
33. Koordinat suatu $(a,b)^T$ terhadap $C$ adalah $(a,b-a)^T$. $T(e_1)=(3,1)^T$ dan $T(e_2)=(1,-1)^T$ memberi kolom $(3,-2)^T,(1,-2)^T$. Matriks $\begin{pmatrix}3&1\\-2&-2\end{pmatrix}$.
34. Konversikan kolom nomor 32 ke koordinat $B$: $(4,0)^T$ menjadi $(4,-4)^T$ dan $(1,-1)^T$ menjadi $(1,-2)^T$. Jadi $\begin{pmatrix}4&1\\-4&-2\end{pmatrix}$.
35. $4(1,1)^T+(1,-1)^T=(5,3)^T$.
36. Dari $c_1+c_2=6$ dan $c_1-c_2=2$, kita memperoleh $c_1=4,c_2=2$.
37. Koordinat $(a,b)^T$ dalam $C$ ialah $(a-b,b)^T$. Basis pertama $B$ menghasilkan $(-1,2)^T$, kedua $(-1,1)^T$. Jadi $P_{C\leftarrow B}=\begin{pmatrix}-1&-1\\2&1\end{pmatrix}$.
38. Matriks transisi memberi $[x]_C=(-1,3)^T$. Dari basis $B$, vektor standar $2(1,2)^T-(0,1)^T=(2,3)^T$. Dari basis $C$, $-(1,0)^T+3(1,1)^T=(2,3)^T$.
39. Dalam $C$, $(a,b)$ memiliki koordinat $(a,b-a)$. Tiga kolom standar $T$ adalah $(1,0),(-1,0),(0,2)$. Jadi matriks relatif $\begin{pmatrix}1&-1&0\\-1&1&2\end{pmatrix}$.
40. Gambar basis masukan ialah $T(1,1)=(1,1,5)^T$ dan $T(0,1)=(0,-1,2)^T$. Matriks relatif $\begin{pmatrix}1&0\\1&-1\\5&2\end{pmatrix}$.
41. $P$ ukuran $2\times2$, $Q$ ukuran $4\times4$; hasil tetap $4\times2$.
42. $AP=\begin{pmatrix}0&4\\1&0\end{pmatrix}$ mengubah basis masukan saja. $P^{-1}AP=\operatorname{diag}(1,4)$ mengubah kedua basis menjadi basis tertukar.
43. $P_{B\leftarrow B}[x]_B=[x]_B$ untuk setiap koordinat; karena itu matriksnya identitas.
44. Mengubah koordinat dari $B$ ke $C$, lalu kembali ke $B$, mengembalikan daftar koordinat awal bagi setiap vektor. Jadi produk kedua matriks adalah identitas.
45. Perkalian kiri oleh $Q^{-1}$, yang invertibel, tidak menghilangkan kebebasan kolom. Perkalian kanan oleh $P$, yang juga invertibel, tidak mempersempit ruang masukan. Jadi dimensi citra sama. Secara ekuivalen, rank tidak berubah oleh setiap perkalian invertibel pada kedua sisi.

## 8. Evaluasi mandiri

E1. Apakah $T(x,y,z)=(x-y,\ x+y+z^2)$ linear? Temukan salah satu syarat yang gagal.

E2. Tentukan matriks standar pemetaan $T:\mathbb R^3\to\mathbb R^2$ yang memenuhi $T(e_1)=(2,-1)^T$, $T(e_2)=(-3,4)^T$, $T(e_3)=(1,0)^T$. Hitung $T(1,-2,3)$.

E3. Suatu pemetaan linear $T:\mathbb R^2\to\mathbb R$ memiliki $T(2,1)=5$ dan $T(1,1)=3$. Cari rumus $T(x,y)$ dengan memanfaatkan bahwa kedua masukan tersebut basis.

E4. Buktikan $\ker T=\{0\}$ tepat ketika pemetaan linear $T$ injektif.

E5. Untuk $T(x,y,z)=(x+2y,2x+4y,z)$ sebagai peta $\mathbb R^3\to\mathbb R^3$, cari basis kernel dan citra, rank, nullitas, dan tentukan kedua sifat injektif/surjektif.

E6. Buktikan invers pemetaan linear bijektif juga linear.

E7. Tentukan matriks relatif dari $T(x,y)=(2x-y,x+y,3y)$ dengan basis masukan $B=((1,0)^T,(1,1)^T)$ dan basis keluaran $C=((1,0,0)^T,(0,1,0)^T,(1,0,1)^T)$.

E8. Pada basis nomor E7, hitung keluaran apabila $[x]_B=(2,-1)^T$. Bedakan koordinat keluaran di $C$ dan vektor standar keluaran.

E9. Untuk $A=\begin{pmatrix}2&1\\0&3\end{pmatrix}$ dan $P=\begin{pmatrix}1&1\\0&1\end{pmatrix}$, hitung $AP$ dan $P^{-1}AP$. Jelaskan bagaimana keduanya dapat mewakili pemetaan yang sama.

E10. Jika $v\ne0$ memenuhi $Tv=\lambda v$, jelaskan hubungan antara vektor standar, vektor koordinat $[v]_B$, serta matriks representasi pemetaan dalam basis $B$ yang sama pada kedua sisi.

## 9. Pembahasan evaluasi

E1. Tidak. Ambil $(0,0,1)$ dan skalar 2. Keluaran $T(0,0,2)=(0,4)^T$, sedangkan $2T(0,0,1)=(0,2)^T$. Homogenitas gagal.

E2. Susun keluaran basis sebagai kolom:

```math
A=\begin{pmatrix}2&-3&1\\-1&4&0\end{pmatrix}.
```

Maka $T(1,-2,3)=1(2,-1)^T-2(-3,4)^T+3(1,0)^T=(11,-9)^T$.

E3. Tulis $(x,y)=a(2,1)+b(1,1)$, sehingga $a=x-y$ dan $b=2y-x$. Maka

```math
T(x,y)=5a+3b=5(x-y)+3(2y-x)=2x+y.
```

Kedua masukan membentuk basis karena determinan matriksnya 1.

E4. Jika $T$ injektif dan $T(v)=0=T(0)$, maka $v=0$ sehingga kernel nol. Jika kernel nol dan $T(u)=T(v)$, maka $T(u-v)=0$, sehingga $u-v=0$ dan $u=v$.

E5. Kernel memenuhi $x=-2y,z=0$, jadi basis $\{(-2,1,0)^T\}$ dan dimensi satu. Citra terdiri dari $(u,2u,z)$, sehingga basis $\{(1,2,0)^T,(0,0,1)^T\}$ dan rank dua. Tidak injektif (kernel bukan nol), serta tidak surjektif (rank kurang dari 3).

E6. Untuk $y_1,y_2$ dalam kodomain, tulis $x_i=T^{-1}(y_i)$. Linearitas $T$ memberi $T(ax_1+bx_2)=ay_1+by_2$. Karena masukan unik, $T^{-1}(ay_1+by_2)=aT^{-1}(y_1)+bT^{-1}(y_2)$.

E7. $T(1,0)=(2,1,0)^T$, $T(1,1)=(1,2,3)^T$. Vektor $(a,b,c)^T$ memiliki koordinat $(a-c,b,c)^T$ dalam basis $C$. Maka kolom relatif adalah $(2,1,0)^T$ dan $(-2,2,3)^T$, sehingga

```math
M=\begin{pmatrix}2&-2\\1&2\\0&3\end{pmatrix}.
```

E8. Vektor masukan standar ialah $2(1,0)^T-(1,1)^T=(1,-1)^T$. Koordinat keluaran dalam $C$ adalah $M(2,-1)^T=(6,0,-3)^T$. Rekonstruksi dengan basis $C$ memberi $6(1,0,0)^T-3(1,0,1)^T=(3,0,-3)^T$, yang sama dengan $T(1,-1)$.

E9. Matriks $P^{-1}=\begin{pmatrix}1&-1\\0&1\end{pmatrix}$. Kalikan:

```math
AP=\begin{pmatrix}2&3\\0&3\end{pmatrix},
\qquad P^{-1}AP=\begin{pmatrix}2&0\\0&3\end{pmatrix}.
```

$AP$ menerima koordinat masukan dalam basis kolom $P$ dan memberi keluaran standar. $P^{-1}AP$ menerima koordinat masukan dalam basis baru sekaligus memberi keluaran dalam basis baru. Keduanya menyatakan aturan geometris yang sama tetapi dengan bahasa masukan/keluaran berbeda.

E10. Karena $T(v)=\lambda v$ dan koordinat linear, $[T(v)]_B=\lambda[v]_B$. Berdasarkan definisi matriks relatif, ruas kiri juga $[T]_{B\leftarrow B}[v]_B$. Maka vektor koordinat $[v]_B\ne0$ memenuhi persamaan eigen matriks relatif dengan nilai sama. Vektor standar $v$ hanya dapat dipakai langsung sebagai daftar angka dalam representasi standar; pada basis lain koordinatnya wajib disesuaikan.

## 10. Gerbang penguasaan dan kredit

Sebelum melanjutkan, pastikan Anda mampu membedakan fungsi linear dan fungsi yang hanya memetakan nol ke nol; memperoleh matriks dari gambar basis; menemukan kernel, citra, rank, dan nullitas; dan membuktikan hubungan bijektif dengan invers linear.

Untuk perubahan basis, mulailah dari vektor dan koordinat. Anda harus dapat menjelaskan mengapa kolom matriks relatif diisi dengan koordinat keluaran terhadap basis kodomain. Anda juga harus membedakan perubahan masukan saja $AP$, perubahan keluaran $Q^{-1}A$, dan perubahan dua sisi $Q^{-1}AP$. Jika kedua ruang sama dan basis baru sama, jelaskan mengapa $P^{-1}AP$ adalah keserupaan, sedangkan $AP$ bukan formula keserupaan.

**Sumber utama.** Philip Korman, *Lectures on Linear Algebra and Its Applications*, manuskrip pengguna 15 Agustus 2023 (R5a), §5.4 hlm. cetak 155–162: definisi linear, representasi standar, contoh refleksi/rotasi/proyeksi, eigenvektor, komposisi, latihan mengenali pemetaan, matriks, injektivitas, surjektivitas serta invers. Bagian ini menutup materi definisi, representasi, kernel/citra dan perubahan basis; pendalaman proyeksi, rotasi, refleksi dan komposisi disusun pada bagian berikutnya, sedangkan teori nilai eigen dibahas kemudian. §1.3 hlm. 18–26 mendukung produk matriks-vektor dan kombinasi linear. §§2.4–2.5 hlm. 62–76 mendukung basis, koordinat, kernel, ruang kolom dan rank-nullitas. §5.7 hlm. 187–189 mendukung representasi antara dua basis ruang vektor yang berbeda; pada rumus hlm. 188, vektor basis domain yang digunakan harus $w_i$ sesuai notasi definisi sumber, bukan otomatis $e_i$.

Pada R5a hlm. 157, pertukaran urutan basis dituliskan dengan kolom $T(e_2),T(e_1)$ dalam koordinat standar. Itu tepat sebagai perubahan **basis masukan saja** ($AP$), tetapi untuk endomorfisme dengan basis baru sama di kedua sisi representasinya $P^{-1}AP$, yang dijelaskan dan diperiksa di sini. Pernyataan tentang eigenvektor pada hlm. 158 juga dibuat eksplisit dengan koordinat $[v]_B$ pada representasi relatif. Bukti umum, contoh, dan latihan merupakan penulisan orisinal.
