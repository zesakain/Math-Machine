# Bab 2.1 A — Matriks dan operasi yang sah

## Apa yang akan kita pelajari?

Dalam bab sebelumnya, kita mempelajari sistem persamaan linear. Sekarang kita ingin menyimpan koefisien sistem dan mengolahnya secara teratur. Matriks memungkinkan kita melakukan hal itu, tetapi ia bukan sekadar cara singkat menulis angka.

Kita akan membangun aturan operasi matriks dari makna setiap entri. Kita akan melihat mengapa sebagian aturan aljabar bilangan masih berlaku, sedangkan aturan lainnya tidak.

Prasyarat: operasi bilangan real, jumlah berhingga, vektor kolom, kombinasi linear, dan persamaan linear. Semua matriks di bab ini berentri real.

## 1. Bentuk, entri, kesamaan, dan penjumlahan (LA02.01)

**Matriks** (*matrix*, dari Latin *matrix*, yakni tempat asal atau wadah) ialah susunan entri yang berbentuk persegi panjang. Kita menulis matriks dengan kurung siku dan menggunakan huruf kapital.

```math
A=\begin{pmatrix}2&-4&7\\0&5&-1\end{pmatrix}.
```

Matriks ini memiliki dua baris dan tiga kolom. Oleh karena itu, ukurannya adalah $2\times3$. Notasi $a_{ij}$ berarti entri pada baris ke-$i$ dan kolom ke-$j$. Di sini $a_{13}=7$, sedangkan $a_{21}=0$.

Secara umum, kita menulis $A=(a_{ij})\in\mathbb R^{m\times n}$, dengan $1\le i\le m$, $1\le j\le n$. Huruf $m,n$ adalah bilangan bulat positif. Matriks berukuran $n\times n$ disebut **matriks persegi**. Vektor kolom dengan $n$ komponen adalah matriks $n\times1$; vektor baris adalah matriks $1\times n$. Matriks $1\times1$ dapat diidentifikasi dengan satu skalar, tetapi bentuk matriksnya tetap penting ketika menentukan operasi yang sah.

Ukuran adalah bagian dari identitas objek. Dua matriks sama jika ukurannya sama **dan** setiap pasangan entri yang bersesuaian sama.

Misalnya, $(2,3)$ sebagai matriks baris dan $(2,3)^T$ sebagai matriks kolom berisi angka yang sama tetapi bukan matriks yang sama.

### Menjumlahkan hanya posisi yang bersesuaian

Untuk $A,B\in\mathbb R^{m\times n}$, penjumlahan didefinisikan oleh

```math
(A+B)_{ij}=a_{ij}+b_{ij}.
```

Pengurangan didefinisikan melalui penjumlahan lawan: $(A-B)_{ij}=a_{ij}-b_{ij}$. Kedua operasi memerlukan ukuran yang sama.

Contoh:

```math
\begin{pmatrix}3&1\\-2&4\end{pmatrix}
+\begin{pmatrix}5&-3\\2&6\end{pmatrix}
=\begin{pmatrix}8&-2\\0&10\end{pmatrix}.
```

Tidak ada hasil penjumlahan standar untuk matriks $2\times3$ dengan matriks $3\times2$, meskipun keduanya memiliki enam entri. Aturan posisi tidak mempunyai pasangan yang sesuai.

**Dasar pengetahuan.** Ukuran, entri, kesamaan, dan penjumlahan adalah definisi. Sifat komutatif dan asosiatif penjumlahan bukan asumsi tambahan: keduanya diwarisi dari penjumlahan bilangan real pada setiap posisi. Sifat-sifat itu dapat dibuktikan langsung.

## 2. Perkalian skalar dan perkalian matriks (LA02.02)

**Skalar** (*scalar*, berkaitan dengan Latin *scala*, tangga atau skala) adalah bilangan dalam medan skalar yang digunakan untuk mengalikan vektor atau matriks. Dalam bab ini skalar adalah bilangan real. Untuk $c\in\mathbb R$, definisi perkalian skalar ialah

```math
(cA)_{ij}=ca_{ij}.
```

Setiap entri dikalikan oleh bilangan yang sama. Sebagai contoh,

```math
-2\begin{pmatrix}1&-3&0\\4&2&-1\end{pmatrix}
=\begin{pmatrix}-2&6&0\\-8&-4&2\end{pmatrix}.
```

Dari sini kita dapat menyelesaikan persamaan yang hanya melibatkan penjumlahan dan skalar. Misalkan

```math
4X+\begin{pmatrix}2&-1\\5&3\end{pmatrix}
=\begin{pmatrix}6&7\\-3&15\end{pmatrix}.
```

Kurangkan matriks yang diketahui pada kedua ruas, kemudian kalikan dengan $1/4$.

```math
X=\frac14\begin{pmatrix}4&8\\-8&12\end{pmatrix}
=\begin{pmatrix}1&2\\-2&3\end{pmatrix}.
```

Hal ini sah karena pembagian yang kita lakukan adalah pembagian **skalar bukan nol**, bukan membagi dengan matriks.

### Mengalikan matriks sebagai kombinasi kolom

Tuliskan $A\in\mathbb R^{m\times n}$ dengan kolom-kolomnya:

```math
A=[\,a_1\ \cdots\ a_n\,].
```

Jika $x\in\mathbb R^n$ adalah vektor kolom, maka

```math
Ax=x_1a_1+\cdots+x_na_n.
```

Dengan demikian, $Ax$ merupakan vektor di $\mathbb R^m$. Ia menggabungkan kolom-kolom $A$ menggunakan komponen $x$ sebagai bobot.

Ambil $B\in\mathbb R^{n\times p}$ dengan kolom $b_1,\ldots,b_p$. Kita mendefinisikan

```math
AB=[\,Ab_1\ \cdots\ Ab_p\,].
```

Setiap kolom $B$ menjadi masukan bagi $A$. Karena hasil tiap kolom memiliki $m$ komponen dan ada $p$ kolom, ukuran $AB$ adalah $m\times p$.

Aturan ukuran dapat dibaca dari

```math
(m\times\boxed n)(\boxed n\times p)=m\times p.
```

Dua ukuran di tengah **harus sama**. Ukuran di luar menentukan hasil. Jangan mengalikan entri yang berdampingan secara sembarang: itu bukan definisi produk matriks.

Contoh pertama:

```math
A=\begin{pmatrix}1&2&-1\\3&0&4\end{pmatrix},
\qquad
B=\begin{pmatrix}2&-3\\1&4\\0&2\end{pmatrix}.
```

Kolom pertama hasil adalah

```math
2\begin{pmatrix}1\\3\end{pmatrix}
+\begin{pmatrix}2\\0\end{pmatrix}
+0\begin{pmatrix}-1\\4\end{pmatrix}
=\begin{pmatrix}4\\6\end{pmatrix}.
```

Kolom kedua adalah

```math
-3\begin{pmatrix}1\\3\end{pmatrix}
+4\begin{pmatrix}2\\0\end{pmatrix}
+2\begin{pmatrix}-1\\4\end{pmatrix}
=\begin{pmatrix}3\\-1\end{pmatrix}.
```

Jadi

```math
AB=\begin{pmatrix}4&3\\6&-1\end{pmatrix}.
```

Produk $BA$ juga ada, tetapi berukuran $3\times3$. Dua produk ini tidak mungkin sama karena bentuknya berbeda.

### Menghitung entri dengan baris kali kolom

Definisi kolom menghasilkan rumus yang lebih praktis untuk mencari satu entri:

```math
(AB)_{ij}=\sum_{k=1}^{n}a_{ik}b_{kj}.
```

Caranya: ambil **baris ke-$i$ dari kiri**, ambil **kolom ke-$j$ dari kanan**, kalikan setiap pasangan, lalu jumlahkan. Indeks $k$ berjalan sepanjang ukuran dalam yang cocok.

Sebagai contoh, entri $(2,1)$ pada produk di atas ialah

```math
(AB)_{21}=3\cdot2+0\cdot1+4\cdot0=6.
```

Misalkan $r=\begin{pmatrix}2&-1&3\end{pmatrix}$ dan $v=\begin{pmatrix}4\\5\\-2\end{pmatrix}$. Hasil baris kali kolom adalah skalar $rv=8-5-6=-3$ sebagai matriks $1\times1$. Sebaliknya, hasil kolom kali baris $vr$ adalah matriks $3\times3$; setiap barisnya merupakan kelipatan $r$.

### Mengapa urutan tersebut dipilih?

Bayangkan $B$ adalah transformasi yang menerima $x\in\mathbb R^p$ dan menghasilkan $Bx\in\mathbb R^n$. Selanjutnya $A$ menerima hasil itu dan memetakannya ke $\mathbb R^m$.

Produk $AB$ mewakili penerapan $B$ **dahulu**, baru $A$. Rumus kolom memastikan bahwa $(AB)x=A(Bx)$ untuk setiap masukan. Kita akan membuktikannya lewat sifat asosiatif berikutnya.

Contoh terapan sederhana: sebuah kelompok mencatat jumlah dua jenis bahan di tiga tempat dalam satu vektor. Matriks pertama dapat mengubah satuan atau mengelompokkan data, dan matriks kedua dapat menghitung total kategori. Menyatukan keduanya menyimpan proses berurutan sebagai satu operasi linear. Tidak ada alasan hasil akan sama jika urutannya dibalik.

**Dasar pengetahuan.** Produk matriks adalah definisi yang dipilih karena mewakili komposisi transformasi linear. Rumus baris-kolom diturunkan dari definisi tersebut, bukan aturan perkalian lain yang kebetulan memberikan hasil sama.

## 3. Sifat operasi, identitas, dan nol (LA02.03)

**Asosiatif** (*associative*, dari Latin *associare*, menggabungkan) berarti pengelompokan operasi boleh berubah selama urutan faktor dipertahankan. **Distributif** (*distributive*, dari Latin *distribuere*, membagi atau menyebarkan) berarti perkalian menyebar terhadap penjumlahan.

### Bukti asosiativitas perkalian

Ambil $A$ berukuran $m\times n$, $B$ berukuran $n\times p$, dan $C$ berukuran $p\times q$. Kedua produk $A(BC)$ dan $(AB)C$ berukuran $m\times q$.

Untuk entri $(i,j)$,

```math
\bigl(A(BC)\bigr)_{ij}
=\sum_{k=1}^n a_{ik}\left(\sum_{\ell=1}^p b_{k\ell}c_{\ell j}\right).
```

Sebarkan perkalian skalar, kemudian tukar urutan penjumlahan berhingga.

```math
\begin{aligned}
\bigl(A(BC)\bigr)_{ij}
&=\sum_{k=1}^n\sum_{\ell=1}^p a_{ik}b_{k\ell}c_{\ell j}\\
&=\sum_{\ell=1}^p\left(\sum_{k=1}^n a_{ik}b_{k\ell}\right)c_{\ell j}\\
&=\bigl((AB)C\bigr)_{ij}.
\end{aligned}
```

Karena semua entri sama, maka $A(BC)=(AB)C$. Bukti ini menggunakan sifat bilangan real, khususnya distributivitas dan penataan ulang jumlah berhingga. Urutan faktor matriks tidak ditukar.

### Bukti distributivitas

Jika $B$ dan $C$ berukuran sama dan $AB$ sah, maka

```math
\begin{aligned}
(A(B+C))_{ij}
&=\sum_k a_{ik}(b_{kj}+c_{kj})\\
&=\sum_k a_{ik}b_{kj}+\sum_k a_{ik}c_{kj}\\
&=(AB+AC)_{ij}.
\end{aligned}
```

Dengan bukti serupa $(A+B)C=AC+BC$ apabila semua ukuran sesuai. Perkalian skalar juga dapat dikeluarkan: $(rA)(sB)=rs(AB)$. Untuk membuktikan ini, gunakan bahwa $\sum_k (ra_{ik})(sb_{kj})=rs\sum_k a_{ik}b_{kj}$.

### Identitas dan nol memiliki ukuran

**Matriks identitas** (*identity*, dari Latin *idem*, sama) berukuran $n\times n$ dengan diagonal utama bernilai satu dan semua entri lain nol. Kita menulis $I_n$.

```math
I_3=\begin{pmatrix}1&0&0\\0&1&0\\0&0&1\end{pmatrix}.
```

Untuk $A\in\mathbb R^{m\times n}$,

```math
I_mA=A,\qquad AI_n=A.
```

Bukti ruas kanan: pada $(AI_n)_{ij}=\sum_k a_{ik}(I_n)_{kj}$, satu-satunya suku bukan nol terjadi ketika $k=j$. Maka hasilnya $a_{ij}$. Ruas kiri serupa.

Matriks identitas di kiri berukuran $m\times m$, bukan selalu $n\times n$. Ini penting pada matriks persegi panjang.

Matriks nol, ditulis $O_{m\times n}$, memiliki semua entri nol. Untuk $A$ berukuran $m\times n$,

```math
A+O_{m\times n}=A,\quad
AO_{n\times p}=O_{m\times p},\quad
O_{q\times m}A=O_{q\times n}.
```

Semua pernyataan di atas dapat diperiksa pada entri. Produk dengan nol tidak mengubah aturan ukuran: $AO$ bisa menghasilkan matriks nol yang bentuknya berbeda dari $A$.

**Dasar pengetahuan.** Identitas dan nol didefinisikan lewat entrinya. Hukum netral dan penyerapan adalah teorema yang diperoleh dari definisi produk. Kita tidak boleh memakai analogi bilangan untuk mengabaikan ukuran.

## 4. Bentuk khusus dan pengaruh sisi perkalian (LA02.04)

**Diagonal** berasal dari Yunani *diagōnios*, melintasi sudut. Diagonal utama berisi entri $a_{ii}$. Matriks diagonal adalah matriks persegi dengan $a_{ij}=0$ untuk $i\ne j$.

Tuliskan $D=\operatorname{diag}(d_1,\ldots,d_m)$. Untuk $A\in\mathbb R^{m\times n}$,

```math
(DA)_{ij}=d_i a_{ij}.
```

Artinya, perkalian kiri oleh $D$ mengalikan tiap **baris** $i$ dengan $d_i$. Jika $E=\operatorname{diag}(e_1,\ldots,e_n)$, maka

```math
(AE)_{ij}=a_{ij}e_j.
```

Perkalian kanan mengalikan tiap **kolom** $j$ dengan $e_j$. Angka nol pada diagonal akan meniadakan baris atau kolom yang bersangkutan. Dua matriks diagonal berukuran sama berkomutasi, karena entri diagonal produknya adalah perkalian skalar.

Contoh:

```math
A=\begin{pmatrix}2&-1&3\\4&5&-2\end{pmatrix},
\qquad D=\operatorname{diag}(3,-2),\quad E=\operatorname{diag}(0,2,-1).
```

Maka

```math
DA=\begin{pmatrix}6&-3&9\\-8&-10&4\end{pmatrix},
\qquad
AE=\begin{pmatrix}0&-2&-3\\0&10&2\end{pmatrix}.
```

### Bentuk diagonal, simetris, dan segitiga

**Simetris** (*symmetric*, dari Yunani *symmetria*, kesepadanan ukuran) berarti suatu matriks persegi memiliki $a_{ij}=a_{ji}$ pada semua posisi. Diagonal tidak dibatasi nilainya. Sebagai contoh, matriks berikut simetris:

```math
S=\begin{pmatrix}2&-3\\-3&0\end{pmatrix}.
```

Namun, matriks persegi biasa tidak selalu simetris. Matriks diagonal selalu simetris, tetapi matriks simetris tidak harus diagonal.

Matriks **segitiga atas** memenuhi $a_{ij}=0$ jika $i\gt j$. Matriks **segitiga bawah** memenuhi $a_{ij}=0$ jika $i\lt j$. Kedua bentuk dapat memiliki diagonal bernilai nol. Matriks diagonal memenuhi keduanya.

Hasil kali dua matriks segitiga atas berukuran sama juga segitiga atas. Untuk $i\gt j$, agar $a_{ik}b_{kj}$ bukan nol kita perlu sekaligus $i\le k$ dan $k\le j$. Ini mustahil bila $i\gt j$. Jadi semua suku di bawah diagonal nol. Bukti segitiga bawah terbalik serupa.

Entri diagonal produk dua matriks segitiga atas adalah $a_{ii}b_{ii}$, karena hanya indeks $k=i$ yang mungkin memenuhi kedua ketaksamaan.

### Permutasi: menata ulang tanpa mengubah angka

**Permutasi** (*permutation*, dari Latin *permutare*, menukar) adalah penataan ulang posisi. Matriks permutasi diperoleh dengan menata ulang baris matriks identitas. Setiap baris dan setiap kolom memiliki tepat satu entri satu, sisanya nol.

Untuk matriks berikut,

```math
P=\begin{pmatrix}0&0&1\\1&0&0\\0&1&0\end{pmatrix},
```

$PA$ mengambil baris lama ketiga sebagai baris baru pertama, baris lama pertama sebagai baris baru kedua, dan baris lama kedua sebagai baris baru ketiga.

Sekarang jika $B$ memiliki tiga kolom, $BP$ memilih kolom lama kedua, ketiga, lalu pertama sebagai kolom-kolom baru. Perhatikan bahwa perubahan urutan tidak persis sama seperti baris di kiri. Lihat entri satu pada tiap kolom $P$ untuk menentukan kolom yang diambil.

```math
P^2=\begin{pmatrix}0&1&0\\0&0&1\\1&0&0\end{pmatrix},
\qquad P^3=I_3.
```

Tidak setiap permutasi mempunyai $P^2=I$. Pertukaran dua baris saja memang menghasilkan matriks yang kuadratnya identitas; siklus tiga baris di atas merupakan noncontoh.

Secara umum jika $P_{i,\pi(i)}=1$, maka $(PA)_{ij}=a_{\pi(i),j}$ dan $(BP)_{ij}=b_{i,\pi^{-1}(j)}$. Notasi $\pi^{-1}$ di sini berarti permutasi terbalik. Dengan membaca posisi satu pada matriks, kita dapat menghitung tanpa menghafal rumus.

### Tambahan: blok diagonal

Matriks blok diagonal mengelompokkan matriks persegi yang lebih kecil pada diagonal, dengan blok lainnya nol. Contoh:

```math
M=\begin{pmatrix}U&O\\O&W\end{pmatrix}.
```

Jika $U$ berukuran $r\times r$ dan $W$ berukuran $s\times s$, blok nol kanan atas berukuran $r\times s$, dan blok nol kiri bawah berukuran $s\times r$. Dua matriks blok diagonal dengan pembagian blok yang sama dikalikan dengan mengalikan blok diagonal yang bersesuaian. Invers blok akan dipelajari di bab tersendiri.

**Dasar pengetahuan.** Semua ciri bentuk khusus adalah definisi. Efek skala dan permutasi diperoleh dari rumus entri; keduanya bukan aturan tersendiri yang berlaku tanpa syarat ukuran. 

## 5. Transpos, pangkat, dan matriks Gram (LA02.05)

**Transpos** (*transpose*, dari Latin *transponere*, memindahkan posisi) menukar peran baris dan kolom. Definisi transpos ialah

```math
(A^T)_{ji}=a_{ij}.
```

Jika $A$ berukuran $m\times n$, maka $A^T$ berukuran $n\times m$.

```math
\begin{pmatrix}2&1&-3\\0&4&5\end{pmatrix}^{T}
=\begin{pmatrix}2&0\\1&4\\-3&5\end{pmatrix}.
```

Menukar dua kali mengembalikan susunan awal: $(A^T)^T=A$. Selain itu $(A+B)^T=A^T+B^T$ dan $(cA)^T=cA^T$ karena penjumlahan dan perkalian skalar dilakukan per entri.

Pada matriks persegi, transpos tidak mengubah diagonal utama, tetapi menukar $a_{ij}$ dan $a_{ji}$. Jadi $A$ simetris tepat ketika $A^T=A$. Matriks segitiga atas berubah menjadi segitiga bawah.

### Transpos produk membalik urutan

Untuk $A$ berukuran $m\times n$ dan $B$ berukuran $n\times p$, $(AB)^T$ berukuran $p\times m$. Produk $B^TA^T$ juga berukuran $p\times m$.

Pada entri $(j,i)$,

```math
\begin{aligned}
((AB)^T)_{ji}
&=(AB)_{ij}\\
&=\sum_{k=1}^{n}a_{ik}b_{kj}\\
&=\sum_{k=1}^{n}(B^T)_{jk}(A^T)_{ki}\\
&=(B^TA^T)_{ji}.
\end{aligned}
```

Karena perkalian skalar komutatif, kita dapat menata ulang kedua bilangan dalam setiap suku. Hasilnya adalah

```math
(AB)^T=B^TA^T.
```

Untuk tiga faktor, gunakan hukum tersebut dua kali: $(ABC)^T=C^TB^TA^T$. Urutan harus dibalik seluruhnya, bukan hanya dua faktor terakhir.

### Pangkat matriks

Matriks persegi $A\in\mathbb R^{n\times n}$ memiliki pangkat bilangan bulat tak negatif:

```math
A^0=I_n,\qquad A^{k+1}=A^kA.
```

Asosiativitas menjamin bahwa $A^kA^\ell=A^{k+\ell}$ dan $(A^k)^\ell=A^{k\ell}$, dengan $k,\ell\ge0$. Kita tidak mendefinisikan $A^{-1}$ hanya dengan menulis simbol pangkat negatif: invers memiliki syarat yang dibahas di bab berikutnya.

Untuk pangkat nol, $(A^0)^T=I_n=(A^T)^0$. Jika $(A^k)^T=(A^T)^k$, maka

```math
(A^{k+1})^T=(A^kA)^T=A^T(A^k)^T=(A^T)^{k+1}.
```

Ini adalah bukti induksi bahwa $(A^k)^T=(A^T)^k$ untuk semua $k\ge0$.

Contoh sederhana: untuk $D=\operatorname{diag}(2,-3)$,

```math
D^2=\operatorname{diag}(4,9),\quad D^3=\operatorname{diag}(8,-27).
```

Pangkat matriks diagonal tidak memerlukan perkalian seluruh entri karena diagonal-diagonal dikalikan secara langsung.

### Produk transpos dan sifat nonnegatif

Jika $B$ berukuran $m\times n$, maka $B^TB$ berukuran $n\times n$ dan $BB^T$ berukuran $m\times m$. Keduanya simetris:

```math
(B^TB)^T=B^T(B^T)^T=B^TB.
```

Entri $(i,j)$ dari $B^TB$ adalah produk titik kolom ke-$i$ dan kolom ke-$j$ dari $B$. Matriks seperti ini disebut **matriks Gram**, dinamai menurut matematikawan Jørgen Pedersen Gram. Produk $BB^T$ mencatat produk titik baris.

Untuk vektor kolom $x\in\mathbb R^n$,

```math
x^Tx=\sum_{i=1}^{n}x_i^2.
```

Setiap kuadrat nonnegatif, dan sedikitnya satu kuadrat positif apabila $x\ne0$. Maka $x^Tx\gt 0$ untuk $x\ne0$.

Asosiativitas dan sifat transpos menghasilkan

```math
x^TB^TBx=(Bx)^T(Bx)=\sum_{i=1}^{m}(Bx)_i^2\ge0.
```

Inilah sifat **semidefinit positif**: bentuk kuadratiknya tidak pernah negatif. Ini tidak berarti semua entri matriks harus nonnegatif. Positif definit berarti bentuk kuadratik $\gt 0$ untuk setiap $x\ne0$, dan akan terjadi tepat ketika $Bx=0$ hanya memiliki solusi nol. Bukti kesetaraan itu langsung dari jumlah kuadrat di atas.

Contoh:

```math
B=\begin{pmatrix}2&-1\\4&-2\end{pmatrix},
\qquad
B^TB=\begin{pmatrix}20&-10\\-10&5\end{pmatrix}.
```

Untuk $x=\begin{pmatrix}1\\2\end{pmatrix}$, kita memperoleh $Bx=0$ meskipun $x\ne0$. Jadi matriks Gram ini semidefinit positif tetapi bukan definit positif. Entri negatifnya tidak bertentangan dengan definisi.

Dengan mengganti $B$ oleh $B^T$, kita memperoleh $y^TBB^Ty=\|B^Ty\|^2\ge0$ untuk $y\in\mathbb R^m$.

**Dasar pengetahuan.** Ini teorema aljabar real, bukan hasil uji beberapa vektor. Bukti berfungsi untuk semua vektor dengan ukuran yang sesuai. Pembahasan mendalam tentang definit positif dan norma menyusul setelah konsep ruang vektor dan ortogonalitas.

## 6. Ketika aturan bilangan tidak lagi berlaku (LA02.06)

**Komutatif** (*commutative*, dari Latin *commutare*, menukar) berarti hasil tetap ketika urutan faktor ditukar. Perkalian matriks pada umumnya tidak komutatif. Bahkan ketika $AB$ dan $BA$ sama-sama terdefinisi, keduanya mungkin berbeda ukuran atau berbeda entri.

Gunakan contoh

```math
U=\begin{pmatrix}0&2\\0&0\end{pmatrix},
\qquad V=\begin{pmatrix}0&0\\3&0\end{pmatrix}.
```

Maka

```math
UV=\begin{pmatrix}6&0\\0&0\end{pmatrix},
\qquad
VU=\begin{pmatrix}0&0\\0&6\end{pmatrix}.
```

Keduanya sah tetapi berbeda. Hal ini cukup sebagai noncontoh terhadap pernyataan universal $AB=BA$.

### Binomial tanpa menukar faktor

Dengan menggunakan distributivitas dua kali kita memperoleh

```math
(A+B)^2=A^2+AB+BA+B^2.
```

Apabila $AB=BA$, dua suku tengah dapat digabung menjadi $2AB$. Tanpa syarat itu, penggabungan tidak sah.

Demikian pula,

```math
(A-B)(A+B)=A^2+AB-BA-B^2.
```

Ruas ini sama dengan $A^2-B^2$ tepat ketika $AB=BA$. Untuk produk kuadrat, $(AB)^2=ABAB$, bukan otomatis $A^2B^2$. Jika $A$ dan $B$ berkomutasi, kita dapat menukar faktor tengah $BA$ menjadi $AB$ dan mendapatkan kesamaan.

Sebagai bukti penting, pada contoh $U,V$, kita memiliki $U^2=V^2=O$. Akan tetapi,

```math
(UV)^2=\begin{pmatrix}36&0\\0&0\end{pmatrix}\ne U^2V^2.
```

### Pembagi nol dan kegagalan pencoretan

Pada bilangan real, jika $ab=0$ maka salah satu faktor nol. Untuk matriks, hal ini tidak berlaku. Sebagai contoh,

```math
A=\begin{pmatrix}1&0\\2&0\end{pmatrix},
\qquad B=\begin{pmatrix}0&0\\5&1\end{pmatrix}.
```

Kedua matriks bukan nol, tetapi $AB=O$. Matriks bukan nol yang dapat menghasilkan produk nol dengan suatu matriks bukan nol disebut **pembagi nol** (*zero divisor*). Nama itu tidak menyatakan bahwa pembagian oleh nol diperbolehkan.

Dari $AB=AC$ kita hanya dapat menyimpulkan $A(B-C)=O$. Tanpa syarat tambahan, tidak boleh menyimpulkan $B=C$. Misalnya, pada contoh tadi ambil $C=O_{2\times2}$. Maka $AB=AC$, tetapi $B\ne C$.

Jika $A$ memiliki invers dua sisi, kita dapat mengalikan kedua ruas dari kiri dengan $A^{-1}$ dan menyimpulkan $B=C$. Untuk $BA=CA$ pencoretan dilakukan dari kanan dengan invers. Pada matriks persegi panjang ada kondisi yang lebih umum, misalnya invers kiri atau kanan, tetapi pembahasannya akan dilakukan kemudian.

Perhatikan juga bahwa $\alpha A=\alpha B$ untuk skalar $\alpha\ne0$ tetap mengimplikasikan $A=B$, sebab pembagian skalar berlangsung per entri.

### Nilpotensi dan jumlah geometri berhingga

**Nilpoten** (*nilpotent*, dari Latin *nil*, tidak ada, dan *potens*, berdaya) berarti ada bilangan bulat positif $k$ sehingga $N^k=O$. Ini bukan pernyataan bahwa $N=O$.

Ambil

```math
N=\begin{pmatrix}0&2&0\\0&0&3\\0&0&0\end{pmatrix}.
```

Perkalian memberikan

```math
N^2=\begin{pmatrix}0&0&6\\0&0&0\\0&0&0\end{pmatrix},\qquad N^3=O.
```

Matriks ini nilpoten dengan indeks nilpotensi 3, yaitu pangkat positif terkecil yang menghasilkan nol. Setelah $N^3=O$, semua pangkat berikutnya juga nol melalui perkalian oleh $N$.

Jika $N^k=O$, maka produk berhingga berikut dapat dihitung lewat pembatalan suku berurutan:

```math
\begin{aligned}
(I-N)(I+N+\cdots+N^{k-1})
&=I-N^k\\
&=I.
\end{aligned}
```

Karena semua faktor adalah polinomial dalam matriks yang sama, mereka berkomutasi. Maka produk dengan urutan terbalik juga identitas. Jadi $I+N+\cdots+N^{k-1}$ adalah invers dua sisi dari $I-N$. Ini adalah identitas berhingga; tidak membutuhkan teori deret tak hingga.

Pada contoh $N$ di atas,

```math
I+N+N^2=\begin{pmatrix}1&2&6\\0&1&3\\0&0&1\end{pmatrix}.
```

Kita akan kembali ke pola ini saat membahas invers dan bentuk Jordan. Untuk sekarang, kita sudah dapat membuktikannya tanpa mengandalkan istilah yang belum dipelajari.

## 7. Latihan bertingkat

Kerjakan latihan pertama dengan menuliskan ukuran sebelum menghitung. Latihan 1–12 melatih notasi, 13–25 operasi, dan 26–42 pembuktian serta pembatasan aturan.

1. Nyatakan bentuk matriks $\begin{pmatrix}5&0&-1\\2&4&6\end{pmatrix}$ dan entri $a_{23}$.
2. Tuliskan matriks $A$ berukuran $2\times3$ dengan $a_{ij}=2i-j$.
3. Tentukan $u,v$ agar $\begin{pmatrix}u&4\\2&v+1\end{pmatrix}=\begin{pmatrix}-3&4\\2&6\end{pmatrix}$.
4. Apakah vektor baris $(1,0)$ sama dengan vektor kolom yang komponennya 1 dan 0? Jelaskan.
5. Hitung $\begin{pmatrix}1&-2\\3&0\end{pmatrix}+\begin{pmatrix}0&4\\-5&2\end{pmatrix}$.
6. Hitung $\begin{pmatrix}8&2&0\end{pmatrix}-\begin{pmatrix}3&-4&1\end{pmatrix}$.
7. Hitung $-3\begin{pmatrix}2&-1\\0&5\end{pmatrix}$.
8. Jelaskan mengapa matriks $3\times4$ tidak dapat dijumlahkan dengan matriks $4\times3$.
9. Cari $X$ dari $2X=\begin{pmatrix}6&-4\\0&8\end{pmatrix}$.
10. Cari $X$ dari $3X+I_2=O_{2\times2}$.
11. Jika $A$ berukuran $4\times2$ dan $B$ berukuran $2\times5$, tentukan bentuk $AB$ dan apakah $BA$ sah.
12. Jika $A$ berukuran $2\times4$ dan $B$ berukuran $4\times2$, tentukan bentuk kedua produk.
13. Hitung $Ax$ untuk $A=\begin{pmatrix}2&1\\-1&3\end{pmatrix}$ dan $x=\begin{pmatrix}4\\-2\end{pmatrix}$ sebagai kombinasi kolom.
14. Hitung $\begin{pmatrix}1&3&-2\end{pmatrix}\begin{pmatrix}5\\-1\\4\end{pmatrix}$.
15. Hitung produk terbalik dari nomor 14 dan tentukan ukurannya.
16. Hitung $\begin{pmatrix}2&-1\\4&3\end{pmatrix}\begin{pmatrix}1&5\\0&-2\end{pmatrix}$.
17. Hitung $\begin{pmatrix}1&0&2\\-1&4&3\end{pmatrix}\begin{pmatrix}3\\2\\-1\end{pmatrix}$ menggunakan rumus baris-kolom.
18. Hitung entri $(2,3)$ dari $\begin{pmatrix}2&1\\0&-3\end{pmatrix}\begin{pmatrix}1&4&5\\0&3&-2\end{pmatrix}$ tanpa menghitung semua hasil.
19. Untuk $A=\begin{pmatrix}2&3\\-1&4\end{pmatrix}$, hitung $3A$ dan $AI_2$, lalu jelaskan mengapa berbeda.
20. Tentukan ukuran identitas kiri dan kanan untuk matriks $6\times2$.
21. Jika $A$ berukuran $2\times3$, apa ukuran $AO_{3\times4}$?
22. Untuk $A=\begin{pmatrix}1&2\\-3&4\\0&5\end{pmatrix}$, hitung $\operatorname{diag}(2,-1,0)A$.
23. Dengan matriks dari nomor 22, hitung $A\operatorname{diag}(-2,3)$.
24. Hitung $\operatorname{diag}(2,-1,4)\operatorname{diag}(3,5,0)$.
25. Jika $A=\begin{pmatrix}4&1&-2\\2&0&3\end{pmatrix}$, hitung $A^T$.
26. Tentukan apakah $\begin{pmatrix}1&4\\4&-3\end{pmatrix}$ simetris, diagonal, atau segitiga.
27. Berikan matriks segitiga atas bukan diagonal dan buktikan bahwa transposnya segitiga bawah.
28. Untuk $P=\begin{pmatrix}0&1\\1&0\end{pmatrix}$ dan $A=\begin{pmatrix}2&5\\1&-3\end{pmatrix}$, hitung $PA$ dan $AP$.
29. Buktikan $P^TP=PP^T=I$ untuk setiap matriks permutasi.
30. Hitung $(\operatorname{diag}(-1,2,3))^4$.
31. Apakah $A^2$ sama dengan $AA^T$ untuk semua matriks persegi? Berikan noncontoh.
32. Hitung kedua urutan produk jika $A=\begin{pmatrix}1&2\\0&1\end{pmatrix}$ dan $B=\begin{pmatrix}2&0\\3&1\end{pmatrix}$.
33. Perluas $(A-2B)^2$ tanpa asumsi komutativitas.
34. Buktikan $(A+B)(A-B)=A^2-B^2$ tepat ketika $AB=BA$.
35. Berikan contoh $A,B$ bukan nol dengan $AB=O$ tetapi $BA\ne O$.
36. Buktikan bahwa pencoretan skalar $cA=cB$ sah untuk $c\ne0$.
37. Untuk $M=\begin{pmatrix}0&4\\0&0\end{pmatrix}$, tentukan indeks nilpotensi dan invers dua sisi $I-M$.
38. Buktikan bahwa $N^k=O$ mengakibatkan $N^{k+j}=O$ untuk setiap $j\ge0$.
39. Untuk $B=\begin{pmatrix}1&-2\\3&0\\0&4\end{pmatrix}$, hitung $B^TB$ dan ukuran $BB^T$.
40. Dengan $B$ nomor 39 dan $x=\begin{pmatrix}2\\1\end{pmatrix}$, verifikasi $x^TB^TBx=(Bx)^T(Bx)$.
41. Buktikan $(A+B)^T=A^T+B^T$ melalui indeks entri.
42. Buktikan diagonal hasil kali dua matriks segitiga bawah berukuran sama adalah produk diagonal kedua faktor.

## 8. Pembahasan latihan

1. Ukuran $2\times3$, dan $a_{23}=6$ karena berada di baris kedua, kolom ketiga.
2. Substitusikan $i=1,2$ dan $j=1,2,3$. Hasilnya $\begin{pmatrix}1&0&-1\\3&2&1\end{pmatrix}$.
3. Kesamaan entri memberi $u=-3$ dan $v+1=6$, sehingga $v=5$.
4. Tidak. Matriks pertama $1\times2$, kedua $2\times1$; ukuran berbeda.
5. Jumlahkan per posisi: $\begin{pmatrix}1&2\\-2&2\end{pmatrix}$.
6. Kurangkan posisi bersesuaian: $\begin{pmatrix}5&6&-1\end{pmatrix}$.
7. Kalikan setiap entri dengan $-3$: $\begin{pmatrix}-6&3\\0&-15\end{pmatrix}$.
8. Ukuran berbeda, sehingga tidak ada pasangan posisi yang meliputi semua entri menurut definisi penjumlahan.
9. Kalikan kedua ruas dengan skalar $1/2$: $X=\begin{pmatrix}3&-2\\0&4\end{pmatrix}$.
10. Kurangkan $I_2$, lalu kalikan $1/3$: $X=\operatorname{diag}(-1/3,-1/3)$.
11. $AB$ berukuran $4\times5$; $BA$ tidak sah karena ukuran dalam 5 dan 4 berbeda.
12. $AB$ berukuran $2\times2$, sedangkan $BA$ berukuran $4\times4$.
13. $4(2,-1)^T-2(1,3)^T=(6,-10)^T$.
14. $1\cdot5+3(-1)+(-2)4=-6$, berbentuk $1\times1$.
15. Setiap baris adalah kelipatan dari baris semula. Hasilnya $\begin{pmatrix}5&15&-10\\-1&-3&2\\4&12&-8\end{pmatrix}$ dengan ukuran $3\times3$.
16. Baris kali kolom menghasilkan $\begin{pmatrix}2&12\\4&14\end{pmatrix}$.
17. Baris pertama $3+0-2=1$, baris kedua $-3+8-3=2$. Jadi hasilnya $(1,2)^T$.
18. Entri tersebut adalah $0\cdot5+(-3)(-2)=6$.
19. $3A=\begin{pmatrix}6&9\\-3&12\end{pmatrix}$, sedangkan $AI_2=A$. Identitas tidak mengalikan entri dengan tiga.
20. Identitas kiri $I_6$; identitas kanan $I_2$.
21. Ukuran hasil adalah $2\times4$, semua entri nol.
22. Skalakan baris pertama dengan dua, kedua dengan minus satu, ketiga dengan nol: $\begin{pmatrix}2&4\\3&-4\\0&0\end{pmatrix}$.
23. Skalakan kolom pertama dengan minus dua, kedua dengan tiga: $\begin{pmatrix}-2&6\\6&12\\0&15\end{pmatrix}$.
24. Produk diagonal adalah $\operatorname{diag}(6,-5,0)$.
25. Baris menjadi kolom: $\begin{pmatrix}4&2\\1&0\\-2&3\end{pmatrix}$.
26. Simetris karena kedua entri di luar diagonal sama; bukan diagonal dan bukan segitiga atas maupun bawah karena kedua entri tersebut tidak nol.
27. Misalnya $A=\begin{pmatrix}3&2\\0&1\end{pmatrix}$. Entri bawah diagonal nol. Transposnya $\begin{pmatrix}3&0\\2&1\end{pmatrix}$, sehingga entri di atas diagonal nol.
28. $PA=\begin{pmatrix}1&-3\\2&5\end{pmatrix}$ menukar baris, sedangkan $AP=\begin{pmatrix}5&2\\-3&1\end{pmatrix}$ menukar kolom.
29. Setiap kolom $P$ merupakan vektor koordinat yang berbeda, sehingga produk titik kolom bernilai satu untuk kolom yang sama, nol untuk kolom berbeda. Jadi $P^TP=I$. Argumen identik untuk baris membuktikan $PP^T=I$.
30. Pangkatkan entri diagonal: $\operatorname{diag}(1,16,81)$.
31. Tidak. Ambil $A=\begin{pmatrix}0&1\\0&0\end{pmatrix}$. Maka $A^2=O$, tetapi $AA^T=\operatorname{diag}(1,0)$.
32. $AB=\begin{pmatrix}8&2\\3&1\end{pmatrix}$, $BA=\begin{pmatrix}2&4\\3&7\end{pmatrix}$. Mereka tidak berkomutasi.
33. Distributivitas memberi $A^2-2AB-2BA+4B^2$.
34. Produk ialah $A^2-AB+BA-B^2$. Kesamaan dengan $A^2-B^2$ ekuivalen dengan $-AB+BA=O$, yaitu $AB=BA$.
35. Ambil $A=\begin{pmatrix}1&0\\0&0\end{pmatrix}$, $B=\begin{pmatrix}0&0\\1&0\end{pmatrix}$. Maka $AB=O$ sedangkan $BA=B\ne O$.
36. Dari $(cA)_{ij}=(cB)_{ij}$ didapat $ca_{ij}=cb_{ij}$; pembagian dengan skalar bukan nol memberi $a_{ij}=b_{ij}$ untuk semua entri.
37. $M^2=O$ dan $M\ne O$, maka indeksnya dua. Produk $(I-M)(I+M)$ dan urutan terbalik sama dengan $I-M^2=I$. Inversnya $\begin{pmatrix}1&4\\0&1\end{pmatrix}$.
38. Dengan hukum pangkat, $N^{k+j}=N^kN^j=ON^j=O$.
39. Produk titik kolom memberi $B^TB=\begin{pmatrix}10&-2\\-2&20\end{pmatrix}$. Produk $BB^T$ berukuran $3\times3$.
40. $Bx=(0,6,4)^T$, jadi norma kuadrat $0+36+16=52$. Ruas kiri adalah $(2,1)\begin{pmatrix}18\\16\end{pmatrix}=52$.
41. Entri $(j,i)$ ruas kiri adalah $a_{ij}+b_{ij}$, sama dengan entri $(j,i)$ ruas kanan. Ukuran kedua ruas juga sama.
42. Pada entri diagonal $\sum_k a_{ik}b_{ki}$, syarat segitiga bawah memaksa $k\le i$ untuk faktor pertama dan $k\ge i$ untuk kedua. Hanya $k=i$ yang mungkin, sehingga hasilnya $a_{ii}b_{ii}$.

## 9. Evaluasi mandiri

Tutup pembahasan sebelum mengerjakan. Gunakan bentuk matriks dalam setiap langkah, bukan sekadar angka hasil.

E1. Jika $A$ berukuran $3\times2$, $B$ berukuran $2\times4$, dan $C$ berukuran $4\times1$, tentukan bentuk $ABC$. Apakah $AC$ sah?

E2. Tentukan $X$ dari $-2X+\begin{pmatrix}1&4\\3&0\end{pmatrix}=\begin{pmatrix}5&-2\\1&8\end{pmatrix}$.

E3. Hitung $\begin{pmatrix}2&-1&0\\0&1&3\end{pmatrix}\begin{pmatrix}4&1\\2&-3\\1&2\end{pmatrix}$ menggunakan definisi kolom.

E4. Buktikan $(AB)^T=B^TA^T$ dengan menyebutkan ukuran kedua ruas dan entri umum.

E5. Untuk $P=\begin{pmatrix}0&0&1\\1&0&0\\0&1&0\end{pmatrix}$ dan $A=\begin{pmatrix}5\\2\\-1\end{pmatrix}$, hitung $PA,P^2A,P^3A$ serta jelaskan urutan barisnya.

E6. Untuk $B=\begin{pmatrix}1&2\\2&4\end{pmatrix}$, hitung $B^TB$. Temukan vektor bukan nol yang menunjukkan bahwa bentuk kuadratiknya bukan definit positif.

E7. Berikan dua matriks persegi yang tidak berkomutasi dan tunjukkan langsung kegagalan rumus $(A+B)^2=A^2+2AB+B^2$.

E8. Jika $A$ berukuran $m\times n$, buktikan $(I_mA)^T=A^TI_m$ dan jelaskan mengapa identitas di kanan tersebut bukan $I_n$.

E9. Ambil $N=\begin{pmatrix}0&1&2\\0&0&3\\0&0&0\end{pmatrix}$. Hitung $N^2$, $N^3$, dan invers dua sisi $I-N$.

E10. Misalkan $A(B-C)=O$. Apa syarat cukup agar $B=C$? Berikan contoh kegagalan ketika syarat tersebut tidak dipenuhi.

## 10. Pembahasan evaluasi

E1. $(AB)$ berukuran $3\times4$, maka $(AB)C$ berukuran $3\times1$. $AC$ tidak sah karena ukuran dalam 2 dan 4 berbeda.

E2. Kurangkan matriks yang diketahui dari kedua ruas, lalu kalikan dengan $-1/2$.

```math
X=-\frac12\begin{pmatrix}4&-6\\-2&8\end{pmatrix}
=\begin{pmatrix}-2&3\\1&-4\end{pmatrix}.
```

E3. Kolom pertama adalah $4(2,0)^T+2(-1,1)^T+(0,3)^T=(6,5)^T$. Kolom kedua adalah $(2,0)^T-3(-1,1)^T+2(0,3)^T=(5,3)^T$. Jadi hasilnya $\begin{pmatrix}6&5\\5&3\end{pmatrix}$.

E4. Jika $A$ berukuran $m\times n$, $B$ berukuran $n\times p$, kedua ruas memiliki ukuran $p\times m$. Entri $(j,i)$ ruas kiri adalah $\sum_{k=1}^na_{ik}b_{kj}$. Entri yang sama di ruas kanan ialah $\sum_{k=1}^n b_{kj}a_{ik}$. Kedua jumlah identik karena komutativitas perkalian bilangan real.

E5. Pembacaan posisi satu pada tiap baris menghasilkan $PA=(-1,5,2)^T$, $P^2A=(2,-1,5)^T$, dan $P^3A=(5,2,-1)^T=A$. Setiap perkalian memindahkan baris ketiga ke pertama, pertama ke kedua, kedua ke ketiga.

E6. $B^TB=\begin{pmatrix}5&10\\10&20\end{pmatrix}$. Ambil $x=(-2,1)^T$: $Bx=0$ dan $x\ne0$. Maka $x^TB^TBx=0$, sehingga bukan definit positif.

E7. Ambil $A=\begin{pmatrix}0&1\\0&0\end{pmatrix}$, $B=\begin{pmatrix}0&0\\2&0\end{pmatrix}$. Maka $AB=\operatorname{diag}(2,0)$, $BA=\operatorname{diag}(0,2)$ berbeda. $(A+B)^2=\operatorname{diag}(2,2)$, sedangkan $A^2+2AB+B^2=\operatorname{diag}(4,0)$.

E8. Gunakan hukum transpos produk: $(I_mA)^T=A^TI_m^T=A^TI_m$. Matriks $A^T$ memiliki $m$ kolom; identitas kanan harus memiliki $m$ baris dan kolom. $I_n$ tidak cocok bila $m\ne n$.

E9. $N^2$ hanya berentri 3 pada posisi $(1,3)$, dan $N^3=O$. Oleh sebab itu,

```math
(I-N)^{-1}=I+N+N^2
=\begin{pmatrix}1&1&5\\0&1&3\\0&0&1\end{pmatrix}.
```

Periksa produk pada kedua sisi: suku-suku berpangkat bersebelahan saling menghilangkan, menyisakan $I-N^3=I$.

E10. Syarat cukup ialah $A$ mempunyai invers kiri, yakni matriks $L$ dengan $LA=I$. Kalikan persamaan dari kiri dengan $L$ sehingga $B-C=O$. Untuk noncontoh, ambil $A=\operatorname{diag}(1,0)$, $B=\operatorname{diag}(0,3)$, dan $C=O_{2\times2}$. Maka $A(B-C)=O$ tetapi $B\ne C$.

## 11. Gerbang penguasaan dan kredit

Sebelum melanjutkan, pastikan Anda mampu:

- Menentukan ukuran operasi sebelum menghitung, lalu menjelaskan mengapa operasi yang tidak sah gagal.
- Menurunkan aturan asosiatif, distributif, dan transpos dari rumus entri.
- Membedakan perkalian kiri dan kanan, termasuk penskalaan dan permutasi.
- Menjelaskan mengapa $B^TB$ semidefinit positif tanpa menganggap semua entrinya nonnegatif.
- Menghasilkan noncontoh komutativitas, pencoretan, dan identitas binomial, serta membuktikan identitas geometri berhingga pada matriks nilpoten.

Jika belum dapat menjelaskan alasan, ulangi definisi atau contoh pembandingnya. Menghafal angka di kunci jawaban bukan tanda penguasaan.

**Sumber pokok.** Philip Korman, *Lectures on Linear Algebra and Its Applications*, manuskrip 15 Agustus 2023 yang diunggah pengguna (R5a), §2.1, halaman cetak 39–46: operasi, produk kolom/baris, hukum operasi, diagonal, transpos, nol, pangkat, komutativitas dan seluruh keluarga latihan 1–10. §2.2 halaman 48–49, 51–55 mendukung penskalaan baris, pertukaran baris, diagonal/blok diagonal, matriks permutasi dan identitas nilpoten. Materi invers lengkap, eliminasi dengan matriks elementer dan dekomposisi belum ditutup di sini; pembahasannya dilanjutkan pada bagian tersendiri. Bukti indeks, perluasan sifat Gram, pembatasan pencoretan dan latihan disusun orisinal sebagai pendalaman. Istilah dijelaskan sesuai makna matematis; semua hasil utama di atas diturunkan dari aksioma bilangan real dan definisi operasi matriks, bukan dari pengukuran atau pengamatan numerik.
