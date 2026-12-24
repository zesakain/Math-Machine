# Bab 5.1 B — Adjugat, aturan Cramer, hasil kali silang, dan determinan blok

Kita telah membuktikan sifat dasar determinan: multilinearitas, sifat berganti tanda ketika dua baris atau kolom ditukar, aturan determinan hasil kali, serta hubungan determinan dengan matriks invertibel. Sekarang kita menggunakan sifat tersebut untuk membangun beberapa rumus baru, dengan syarat penerapan yang eksplisit.

## 8. Adjugat, transpose kofaktor dan rumus invers

### Kofaktor dan adjugat bukan hal yang sama

Untuk $A=(a_{ij})$ persegi berukuran $n$, tulis $M_{ij}$ untuk submatriks yang diperoleh dengan menghapus baris $i$ dan kolom $j$. Definisikan kofaktor

```math
C_{ij}=(-1)^{i+j}\det M_{ij}.
```

Kata kofaktor berhubungan dengan *co-* (bersama) dan faktor: bilangan yang menyertai suatu entri dalam ekspansi determinan. Matriks kofaktor adalah $C=(C_{ij})$.

Adjugat (*adjugate*, dari Latin yang berkaitan dengan menghubungkan atau memasangkan) didefinisikan sebagai transpose matriks kofaktor:

```math
\operatorname{adj}A=C^T,\qquad
(\operatorname{adj}A)_{ij}=C_{ji}.
```

Transpose adalah bagian dari definisi, bukan langkah opsional. Jangan mencampur adjugat dengan adjoint dalam pembahasan ruang hasil kali dalam yang akan datang. Pada buku lama, adjugat terkadang disebut adjoint klasik, tetapi di sini kita memakai istilah yang lebih spesifik.

Untuk ukuran $1\times1$, penghapusan satu baris dan satu kolom memberi matriks $0\times0$, yang determinannya didefinisikan 1. Jadi $\operatorname{adj}[a]=[1]$, juga bila $a=0$.

Konvensi ini menjaga kesesuaian ekspansi kofaktor dan perkalian kosong.

### Membuktikan identitas utama pada kedua sisi

Kita ingin membuktikan

```math
A\operatorname{adj}A=(\det A)I,\qquad
\operatorname{adj}A\,A=(\det A)I.
```

Ini berlaku untuk **semua** matriks persegi, termasuk yang singular.

Untuk hasil kali pertama, entri $(i,j)$ adalah

```math
(A\operatorname{adj}A)_{ij}
=\sum_{k=1}^n a_{ik}C_{jk}.
```

Jika $i=j$, ini tepat ekspansi determinan pada baris $i$.

Jika $i\ne j$, bentuk matriks yang diperoleh dari $A$ dengan mengganti seluruh baris $j$ oleh baris $i$ (baris $i$ asli tetap ada). Matriks baru mempunyai dua baris sama, sehingga determinannya nol.

Kofaktor pada baris $j$ tidak berubah oleh penggantian itu, karena perhitungan kofaktor justru menghapus baris $j$. Ekspansi determinan baru pada baris $j$ adalah $\sum_k a_{ik}C_{jk}$. Jadi entri luar diagonal nol.

Untuk hasil kali kedua,

```math
(\operatorname{adj}A\,A)_{ij}
=\sum_{k=1}^n C_{ki}a_{kj}.
```

Jika $i=j$, ini ekspansi menurut kolom $i$. Jika $i\ne j$, ganti kolom $i$ dengan kolom $j$ dari matriks asal, sehingga terdapat dua kolom sama. Kofaktor kolom $i$ tidak berubah. Ekspansi memberikan nol.

Kedua identitas terbukti. Bukti ini tidak membagi dengan determinan dan tidak memerlukan asumsi invers ada.

### Rumus invers

Jika $\det A\ne0$, kalikan identitas dengan skalar $1/\det A$:

```math
A^{-1}=\frac{\operatorname{adj}A}{\det A}.
```

Calon invers menghasilkan identitas pada kedua sisi. Jika $\det A=0$, rumus ini tidak terdefinisi. Kita tidak dapat membatalkan nol untuk menghasilkan invers.

Contoh umum ukuran dua:

```math
A=\begin{bmatrix}a&b\\c&d\end{bmatrix},
\quad
C=\begin{bmatrix}d&-c\\-b&a\end{bmatrix},
\quad
\operatorname{adj}A=\begin{bmatrix}d&-b\\-c&a\end{bmatrix}.
```

Jika $ad-bc\ne0$,

```math
A^{-1}=\frac1{ad-bc}\begin{bmatrix}d&-b\\-c&a\end{bmatrix}.
```

Rumus yang pernah diperiksa langsung melalui perkalian kini mempunyai penurunan umum.

### Contoh ukuran tiga

Ambil

```math
A=\begin{bmatrix}
2&1&0\\
1&1&1\\
0&2&1
\end{bmatrix}.
```

Ekspansi baris pertama memberi

```math
\det A=2(1-2)-1(1-0)=-3.
```

Kofaktor-kofaktornya:

```math
C=\begin{bmatrix}
-1&-1&2\\
-1&2&-4\\
1&-2&1
\end{bmatrix}.
```

Misalnya $C_{23}=-(2\cdot2-0\cdot1)=-4$; $C_{31}=1\cdot1-0\cdot1=1$. Transpose:

```math
\operatorname{adj}A=\begin{bmatrix}
-1&-1&1\\
-1&2&-2\\
2&-4&1
\end{bmatrix}.
```

Maka

```math
A^{-1}=-\frac13\begin{bmatrix}
-1&-1&1\\
-1&2&-2\\
2&-4&1
\end{bmatrix}.
```

Pemeriksaan $A\operatorname{adj}A=-3I$ memberi cek tanda dan transpose yang efektif. Untuk matriks besar, ekspansi semua kofaktor umumnya lebih mahal daripada eliminasi yang telah kita pelajari.

### Determinan adjugat dan kasus singular

Untuk matriks invertibel berukuran $n$, ambil determinan pada identitas utama:

```math
(\det A)\det(\operatorname{adj}A)
=\det((\det A)I)=(\det A)^n.
```

Karena $\det A\ne0$, kita boleh membagi:

```math
\det(\operatorname{adj}A)=(\det A)^{n-1}.
```

Untuk matriks singular dengan $n\ge2$, kita tidak membagi dengan nol. Ada dua cara membenarkan hasil yang sama.

Pertama, gunakan identitas $\operatorname{adj}A\,A=0$. Bila $A\ne0$ dan adjugat invertibel, perkalian dari kiri dengan invers akan memberi $A=0$, kontradiksi. Jika $A=0$ dan $n\ge2$, setiap minor berukuran $n-1$ mempunyai entri nol semua, sehingga adjugat juga nol. Jadi adjugat singular.

Dengan demikian determinan adjugat nol, sama dengan $(\det A)^{n-1}$ karena pangkatnya positif.

Untuk $n=1$, adjugat selalu $[1]$ dan determinannya selalu 1, bahkan ketika $a=0$. Pernyataan bahwa adjugat singular tepat ketika matriks asal singular harus dibatasi pada $n\ge2$. Jangan menyelesaikan kasus satu dimensi dengan menyisipkan $0^0$ tanpa penjelasan.

Kita bisa memperinci struktur adjugat singular. Jika $\operatorname{rank}A=n-1$, pilih $n-1$ kolom independen. Matriks kolom terpilih memiliki rank $n-1$, dan kesamaan rank baris dan rank kolom memberi $n-1$ baris independen pada matriks tersebut. Submatriks persegi yang terbentuk invertibel, sehingga ada minor ukuran $n-1$ tak nol. Maka adjugat bukan nol. Semua kolomnya berada dalam kernel $A$ karena $A\operatorname{adj}A=0$. Kernel berdimensi 1, sehingga adjugat mempunyai rank 1.

Jika $\operatorname{rank}A\le n-2$, setiap pemilihan $n-1$ kolom dependen. Membatasi kolom-kolom itu pada $n-1$ baris mempertahankan relasi ketergantungannya, sehingga seluruh minor ukuran $n-1$ nol. Adjugatnya adalah matriks nol.

## 9. Aturan Cramer, sistem singular, dan invers bilangan bulat

Misalkan $A=[a_1\ \cdots\ a_n]$ persegi dengan $\det A\ne0$, dan kita ingin menyelesaikan $Ax=b$.

Definisikan $A_i$ sebagai matriks yang diperoleh dengan mengganti kolom ke-$i$ pada $A$ oleh $b$. Aturan Cramer (dinamai dari Gabriel Cramer) menyatakan

```math
x_i=\frac{\det A_i}{\det A},\qquad
i=1,\ldots,n.
```

### Bukti langsung melalui linearitas kolom

Karena $A$ invertibel, terdapat solusi unik $x$. Hubungan $Ax=b$ berarti

```math
b=x_1a_1+\cdots+x_na_n.
```

Masukkan ekspresi tersebut pada kolom ke-$i$ dalam $\det A_i$. Multilinearitas memberi penjumlahan $n$ determinan, masing-masing dengan kolom ke-$i$ diganti salah satu kolom asal.

Jika penggantinya $a_j$ dengan $j\ne i$, ada dua kolom sama, sehingga determinan nol. Jika penggantinya $a_i$, kita memperoleh kembali $A$. Maka

```math
\det A_i=x_i\det A.
```

Pembagian sah karena determinan tak nol.

Bukti alternatif berasal dari $x=(\operatorname{adj}A)b/\det A$. Komponen ke-$i$ pembilangnya adalah $\sum_k C_{ki}b_k$, tepat ekspansi kofaktor kolom ke-$i$ dari $A_i$. Penggantian kolom tersebut tidak mengubah kofaktor pada kolom yang sama.

### Contoh sistem dua variabel

Selesaikan

```math
3x+2y=7,\qquad x-y=1.
```

Matriks koefisien

```math
A=\begin{bmatrix}3&2\\1&-1\end{bmatrix},
\quad \det A=-5.
```

Ganti kolom pertama, lalu kedua:

```math
\det A_1=\begin{vmatrix}7&2\\1&-1\end{vmatrix}=-9,
\quad
\det A_2=\begin{vmatrix}3&7\\1&1\end{vmatrix}=-4.
```

Jadi $x=9/5,y=4/5$. Periksa $27/5+8/5=7$ dan $9/5-4/5=1$.

### Contoh tiga variabel

Ambil sistem

```math
\begin{aligned}
x+y&=5,\\
2x-y+z&=1,\\
x+2z&=4.
\end{aligned}
```

Matriks dan determinannya:

```math
A=\begin{bmatrix}1&1&0\\2&-1&1\\1&0&2\end{bmatrix},
\quad \det A=-5.
```

Hitung determinan pengganti:

```math
\det A_1=\begin{vmatrix}5&1&0\\1&-1&1\\4&0&2\end{vmatrix}=-8,
```

```math
\det A_2=\begin{vmatrix}1&5&0\\2&1&1\\1&4&2\end{vmatrix}=-17,
```

```math
\det A_3=\begin{vmatrix}1&1&5\\2&-1&1\\1&0&4\end{vmatrix}=-6.
```

Hasil $x=8/5,y=17/5,z=6/5$. Verifikasi ketiga persamaan langsung.

Untuk ukuran besar, aturan Cramer mencari $n+1$ determinan; LU atau Gauss biasanya lebih efisien, khususnya untuk banyak ruas kanan. Namun Cramer berguna untuk penurunan simbolik, analisis terhadap parameter, dan memahami peran determinan.

### Apabila determinan nol

Untuk matriks persegi, $\det A=0$ ekuivalen dengan $A$ singular, rank kurang dari $n$, dan adanya solusi homogen tak trivial $Ax=0$.

Jika sistem nonhomogen $Ax=b$ konsisten, pilih satu solusi $p$ dan solusi homogen tak nol $z$. Maka $p+tz$ adalah solusi untuk semua $t\in\mathbb R$. Jika inkonsisten, tidak ada solusi. Jadi matriks persegi singular tidak pernah memberi tepat satu solusi.

Aturan Cramer tidak sah ketika determinan nol, termasuk jika semua pembilang nol.

Sebagai contoh $x+y=2$, $2x+2y=4$ mempunyai $\det A=\det A_1=\det A_2=0$, tetapi tak berhingga solusi.

Untuk $x+y=2$, $2x+2y=5$, determinan koefisien juga nol, tetapi sistem inkonsisten.

Lebih jauh, semua pembilang nol **tidak** selalu menjamin konsistensi. Ambil sistem $A=0_{2\times2}$, $b=(1,2)^T$. Mengganti satu kolom saja masih menyisakan kolom nol, sehingga semua determinan pengganti nol. Namun $Ax=0$ tidak pernah sama dengan $b$.

Gunakan eliminasi untuk klasifikasi sistem singular.

### Invers bilangan bulat dan unimodular

Matriks bilangan bulat persegi disebut unimodular bila determinannya $1$ atau $-1$. Awalan *uni-* berarti satu, dan modulus merujuk pada besarnya determinan.

**Teorema.** Jika $A$ matriks integer persegi invertibel, inversnya memiliki semua entri integer tepat ketika $\det A=\pm1$.

Bukti arah pertama: jika determinan $\pm1$, setiap kofaktor merupakan determinan matriks integer, sehingga integer. Rumus invers memberi $A^{-1}=\pm\operatorname{adj}A$; semua entri integer.

Arah sebaliknya: jika $A$ dan $A^{-1}$ integer, kedua determinannya integer. Karena

```math
(\det A)(\det A^{-1})=\det I=1,
```

faktor integer tersebut hanya mungkin $1,1$ atau $-1,-1$.

Konsekuensinya, untuk matriks integer unimodular, setiap ruas kanan integer menghasilkan solusi integer unik. Untuk determinan bernilai lain, beberapa ruas kanan masih dapat menghasilkan solusi integer, tetapi tidak semua.

Contoh $A=\begin{bmatrix}2&1\\1&1\end{bmatrix}$ berdeterminan 1. Sebaliknya $\operatorname{diag}(2,1)$ berdeterminan 2; untuk $b=(1,1)^T$, $x=(1/2,1)^T$ bukan integer. Untuk $b=(2,1)^T$, solusi $(1,1)^T$ tetap integer.

## 10. Hasil kali silang, determinan berorientasi, dan identitas vektor

### Definisi di ruang tiga dimensi

Untuk $a=(a_1,a_2,a_3)^T$ dan $b=(b_1,b_2,b_3)^T$ dalam $\mathbb R^3$, hasil kali silang (*cross product* atau *vector product*) didefinisikan

```math
a\times b=
\begin{bmatrix}
a_2b_3-a_3b_2\\
a_3b_1-a_1b_3\\
a_1b_2-a_2b_1
\end{bmatrix}.
```

Ia menghasilkan vektor tiga dimensi, berbeda dari hasil kali titik $a\cdot b$ yang menghasilkan skalar.

Notasi pengingat menggunakan basis standar $e_1,e_2,e_3$:

```math
a\times b=
\begin{vmatrix}
e_1&e_2&e_3\\
a_1&a_2&a_3\\
b_1&b_2&b_3
\end{vmatrix}.
```

Baris pertama mengandung vektor, jadi ini **bukan** determinan matriks skalar biasa. Maknanya adalah ekspansi formal pada baris pertama, yang menghasilkan tiga komponen sesuai definisi.

Dari definisi, $a\times b=-b\times a$, $a\times a=0$, dan hasil kali silang bilinear terhadap kedua argumen. Pembuktiannya mengikuti sifat distributif pada setiap komponen.

### Produk campuran dan orientasi

Produk skalar rangkap tiga (*scalar triple product*) memenuhi

```math
a\cdot(b\times c)=
\begin{vmatrix}
a_1&a_2&a_3\\
b_1&b_2&b_3\\
c_1&c_2&c_3
\end{vmatrix}
=\det[a\ b\ c].
```

Kesamaan pertama adalah ekspansi menurut baris pertama. Kesamaan kedua menggunakan invariansi terhadap transpose.

Karena determinan nol bila dua baris sama, $a\cdot(a\times b)=0$ dan $b\cdot(a\times b)=0$. Jadi vektor silang tegak lurus terhadap kedua faktor apabila ia bukan nol.

Orientasi berasal dari gagasan arah terhadap acuan. Dalam basis tangan kanan standar, $e_1\times e_2=e_3$ dan $\det[e_1\ e_2\ e_3]=1$. Jika dua vektor dipertukarkan, orientasi berbalik tanda. Inilah alasan tanda hasil kali silang memuat informasi arah yang tidak dimiliki luas biasa.

Jika $\det[a\ b\ c]\gt 0$, tiga vektor independen memiliki orientasi sama dengan basis standar. Jika negatif, orientasinya berlawanan. Jika nol, tiga vektor dependen; tidak ada orientasi tiga dimensi yang nondegenerat.

### Identitas Lagrange dan besar hasil kali silang

Identitas Lagrange untuk dua vektor ialah

```math
\|a\times b\|^2
=\|a\|^2\|b\|^2-(a\cdot b)^2.
```

Bukti: ekspansikan jumlah

```math
(a_2b_3-a_3b_2)^2+
(a_3b_1-a_1b_3)^2+
(a_1b_2-a_2b_1)^2.
```

Setiap suku $a_i^2b_j^2$ dengan $i\ne j$ muncul satu kali, dan untuk setiap pasangan $i\lt j$ muncul $-2a_ia_jb_ib_j$. Mengembangkan ruas kanan menghasilkan tepat suku yang sama, karena suku $a_i^2b_i^2$ saling menghapus.

Jika kedua vektor bukan nol dan sudutnya $\theta\in[0,\pi]$, maka $a\cdot b=\|a\|\|b\|\cos\theta$. Akibatnya

```math
\|a\times b\|=\|a\|\|b\|\sin\theta.
```

Akar mengambil nilai nonnegatif dan sinus pada interval sudut tersebut nonnegatif. Jika salah satu vektor nol, norma hasil kali silang nol, tetapi sudut antara keduanya tidak didefinisikan. Gunakan identitas kuadrat, yang tetap sah.

Karena panjang alas dikali tinggi jajargenjang adalah $\|a\|(\|b\|\sin\theta)$, luasnya sama dengan $\|a\times b\|$.

### Volume prisma miring

Paralelipiped adalah bangun ruang yang dibentuk oleh tiga vektor sisi dari titik asal. Jika $b,c$ independen, alasnya berjajar genjang dengan luas $\|b\times c\|$. Vektor normal satuan alas

```math
n=\frac{b\times c}{\|b\times c\|}.
```

Tinggi prisma adalah jarak bertanda absolut $|a\cdot n|$. Maka volume

```math
V=\|b\times c\|\,|a\cdot n|
=|a\cdot(b\times c)|=|\det[a\ b\ c]|.
```

Jika $b,c$ dependen, alas luas nol dan determinan nol juga. Jika $a$ terletak dalam bidang alas, tinggi nol. Dengan demikian rumus berlaku untuk semua tiga vektor, termasuk kasus degenerat.

### Contoh

Ambil $a=(2,1,0)$, $b=(-1,3,2)$ dan $c=(1,0,2)$.

```math
a\times b=(2,-4,7).
```

Produk bertitik dengan $c$ adalah $2+14=16$. Maka volume paralelipiped 16 satuan kubik dan orientasi positif. Luas jajargenjang alas $a,b$ adalah $\sqrt{4+16+49}=\sqrt{69}$ satuan kuadrat.

Pertukarkan $a$ dan $b$: volume tetap 16, tetapi determinan menjadi -16.

### Identitas BAC–CAB

Untuk tiga vektor,

```math
a\times(b\times c)=b(a\cdot c)-c(a\cdot b).
```

Nama pengingat *BAC minus CAB* meringkas urutan vektor dan hasil kali titik. Bukti satu komponen: tulis $d=b\times c$, sehingga

```math
(a\times d)_1
=a_2(b_1c_2-b_2c_1)-a_3(b_3c_1-b_1c_3).
```

Susun:

```math
(a\times d)_1
=b_1(a_2c_2+a_3c_3)
-c_1(a_2b_2+a_3b_3).
```

Tambahkan dan kurangi suku yang setara $a_1b_1c_1$ untuk memperoleh $b_1(a\cdot c)-c_1(a\cdot b)$. Komponen kedua dan ketiga diperoleh dengan permutasi siklis indeks; bentuk definisi tetap sama melalui siklus $1\to2\to3\to1$. Jadi identitas terbukti.

Hasil kali silang bukan asosiatif: $a\times(b\times c)$ umumnya berbeda dari $(a\times b)\times c$. Misalnya untuk $a=e_1,b=e_1,c=e_2$, bentuk pertama $e_1\times e_3=-e_2$ dan bentuk kedua nol.

Identitas produk campuran juga memberi $a\cdot(b\times c)=(a\times b)\cdot c$, karena rotasi siklis tiga kolom setara dua pertukaran.

### Identitas Lagrange untuk empat vektor

Dari identitas yang baru dibuktikan,

```math
(a\times b)\cdot(c\times d)
=a\cdot[b\times(c\times d)]
=(a\cdot c)(b\cdot d)-(a\cdot d)(b\cdot c).
```

Pengambilan $c=a,d=b$ mengembalikan identitas kuadrat norma silang.

Ini menunjukkan kaitan antara luas, dot product dan struktur determinan. Rumus hasil kali silang tiga komponen yang dipakai di sini khusus $\mathbb R^3$; tidak otomatis berlaku pada setiap ruang $\mathbb R^n$.

## 11. Matriks blok: ukuran berbeda, hasil kali, diagonal dan segitiga

Blok adalah bagian matriks yang dibatasi oleh pembagian baris dan kolom. Kata *block* merujuk pada unit yang dapat diolah bersama; blok tetap matriks, bukan skalar.

Misalkan matriks persegi berukuran $(p+q)\times(p+q)$ dipartisi

```math
M=\begin{bmatrix}
A&B\\ C&D
\end{bmatrix},
```

dengan $A:p\times p$, $B:p\times q$, $C:q\times p$, dan $D:q\times q$. Tidak perlu $p=q$.

Untuk matriks lain yang partisinya cocok,

```math
N=\begin{bmatrix}E&F\\G&H\end{bmatrix},
```

aturan hasil kali blok adalah

```math
MN=\begin{bmatrix}
AE+BG&AF+BH\\
CE+DG&CF+DH
\end{bmatrix}.
```

Bukti: setiap entri hasil kali biasa menjumlahkan hasil perkalian dari semua indeks dalam dimensi bersama. Pisahkan jumlah indeks tersebut menjadi bagian pertama sepanjang $p$ dan kedua sepanjang $q$. Kedua jumlah itulah entri dari dua produk blok.

Dalam kasus umum, jumlah baris dan kolom matriks boleh berbeda selama ukuran bagian yang menjadi dimensi dalam perkalian cocok. Jangan mengalikan blok yang ukurannya tidak sesuai.

### Contoh blok berukuran dua dan satu

Ambil

```math
M=\begin{bmatrix}
2&1&3\\
0&1&2\\
4&-1&5
\end{bmatrix}
=\begin{bmatrix}
A&B\\C&D
\end{bmatrix},
```

dengan $A=\begin{bmatrix}2&1\\0&1\end{bmatrix}$, $B=(3,2)^T$, $C=(4,-1)$, dan $D=[5]$.

Jika

```math
N=\begin{bmatrix}
1&0&0\\
0&1&0\\
1&2&1
\end{bmatrix},
```

maka $E=I_2,F=0_{2\times1},G=(1,2),H=[1]$. Blok kiri atas hasil adalah

```math
AE+BG=
\begin{bmatrix}2&1\\0&1\end{bmatrix}
+\begin{bmatrix}3&6\\2&4\end{bmatrix}
=\begin{bmatrix}5&7\\2&5\end{bmatrix}.
```

Blok kanan atas $B$, blok kiri bawah $C+5G=(9,9)$ dan blok kanan bawah $D$. Maka

```math
MN=\begin{bmatrix}5&7&3\\2&5&2\\9&9&5\end{bmatrix}.
```

### Matriks blok diagonal

Jika kedua blok luar diagonal nol,

```math
M=\begin{bmatrix}A&0\\0&D\end{bmatrix},
```

maka hasil kali dengan matriks blok diagonal lain yang partisinya sama adalah blok diagonal dengan hasil kali blok yang bersesuaian.

Jika $A,D$ invertibel,

```math
M^{-1}=\begin{bmatrix}
A^{-1}&0\\0&D^{-1}
\end{bmatrix}.
```

Bukti dengan perkalian blok pada kedua sisi. Sebaliknya jika salah satu blok singular, pilih vektor homogen tak nol dari blok itu, kemudian tambahkan komponen nol pada blok lain. Vektor gabungan merupakan anggota kernel $M$ yang tak nol. Jadi $M$ singular.

### Determinan blok segitiga

Untuk matriks blok segitiga atas atau bawah dengan blok diagonal persegi,

```math
\det\begin{bmatrix}A&B\\0&D\end{bmatrix}
=\det A\det D,\qquad
\det\begin{bmatrix}A&0\\C&D\end{bmatrix}
=\det A\det D.
```

Bukti kasus atas: dalam ekspansi permutasi determinan, setiap baris blok bawah harus memilih kolom dalam blok kanan agar produk tak nol. Karena jumlah baris blok bawah dan kolom blok kanan sama, semua kolom kanan dipakai oleh baris bawah. Maka baris atas memilih hanya kolom kiri.

Permutasi yang dapat memberi kontribusi terpisah menjadi permutasi dalam tiap blok. Tandanya merupakan hasil kali tanda kedua permutasi karena tidak ada inversi silang antarblok. Jadi jumlah determinan memfaktor menjadi $\det A\det D$.

Kasus bawah dapat dibuktikan secara simetris atau melalui transpose. Bukti tidak mengasumsikan blok diagonal invertibel.

Untuk blok segitiga, jika $A,D$ invertibel, inversnya

```math
\begin{bmatrix}A&B\\0&D\end{bmatrix}^{-1}
=\begin{bmatrix}A^{-1}&-A^{-1}BD^{-1}\\0&D^{-1}\end{bmatrix}.
```

Versi bawah:

```math
\begin{bmatrix}A&0\\C&D\end{bmatrix}^{-1}
=\begin{bmatrix}A^{-1}&0\\-D^{-1}CA^{-1}&D^{-1}\end{bmatrix}.
```

Verifikasi melalui perkalian blok. Urutan hasil kali tidak boleh ditukar. Jika salah satu blok diagonal singular, determinan seluruh matriks nol, sehingga tidak ada invers.

### Sistem dengan blok independen

Jika $M=\operatorname{diag}(A,D)$ dan $x=(u,v)$, persamaan $Mx=(b,c)$ terpecah menjadi $Au=b$ serta $Dv=c$. Hal ini membantu mengatasi masalah besar yang terdiri dari bagian-bagian independen. Jika terdapat blok silang, pemisahan itu tidak langsung sah.

## 12. Komplemen Schur dan batas rumus determinan blok

### Rumus skalar yang tidak boleh digeneralisasi sembarangan

Untuk matriks $2\times2$ dengan entri skalar, determinannya $ad-bc$. Buku Korman pada hlm. 97 menuliskan perluasan yang memperlakukan determinan blok seperti entri skalar:

```math
\det\begin{bmatrix}A&B\\C&D\end{bmatrix}
\stackrel{?}{=}\det A\det D-\det B\det C.
```

Ini **tidak benar secara umum** untuk blok yang berukuran lebih dari satu.

Kontracontoh eksplisit:

```math
A=\operatorname{diag}(1,2),\quad
D=\operatorname{diag}(3,4),\quad B=C=I_2.
```

Matriks penuh

```math
M=\begin{bmatrix}
1&0&1&0\\
0&2&0&1\\
1&0&3&0\\
0&1&0&4
\end{bmatrix}.
```

Lakukan pertukaran baris 2 dan 3, sekaligus pertukaran kolom 2 dan 3. Dua perubahan tanda saling menghapus. Matriks baru menjadi blok diagonal

```math
\begin{bmatrix}
1&1&0&0\\
1&3&0&0\\
0&0&2&1\\
0&0&1&4
\end{bmatrix}.
```

Determinannya $(3-1)(8-1)=2\cdot7=14$. Rumus keliru tadi memberi $2\cdot12-1\cdot1=23$. Jadi kesalahannya bukan sekadar urutan perkalian matriks nonkomutatif; rumus bahkan gagal untuk blok-blok diagonal yang saling komutatif.

### Eliminasi blok yang benar

Jika $A$ invertibel, definisikan

```math
S=D-CA^{-1}B.
```

Matriks $S$ disebut komplemen Schur (*Schur complement*), dinamai dari Issai Schur. Ia merupakan blok sisa setelah eliminasi bagian yang berhubungan dengan $A$.

Perkalian kiri oleh matriks segitiga blok

```math
\begin{bmatrix}I&0\\-CA^{-1}&I\end{bmatrix}
\begin{bmatrix}A&B\\C&D\end{bmatrix}
=\begin{bmatrix}A&B\\0&S\end{bmatrix}.
```

Faktor kiri berdeterminan 1, karena blok diagonal identitas. Determinan hasil di ruas kanan adalah $\det A\det S$. Maka

```math
\boxed{\det M=\det A\det(D-CA^{-1}B)}.
```

Jika $D$ invertibel, eliminasi pada bagian lain memberi

```math
\det M=\det D\det(A-BD^{-1}C).
```

Pembuktian analog menggunakan operasi blok atas; urutan perkalian tetap.

Jika kedua blok diagonal singular, dua rumus ini tidak dapat langsung dipakai. Matriks penuh bisa saja invertibel. Sebagai contoh, matriks $\begin{bmatrix}0&I\\I&0\end{bmatrix}$ mempunyai kuadrat identitas, sehingga invertibel meskipun kedua blok diagonal nol.

### Pemeriksaan kembali kontracontoh

Untuk kontracontoh di atas,

```math
A^{-1}=\operatorname{diag}(1,1/2),\qquad
S=\operatorname{diag}(2,7/2).
```

Maka $\det M=2\cdot(2\cdot7/2)=14$, cocok dengan perhitungan permutasi.

Jika $A$ invertibel dan $A,C$ saling komutatif (dengan blok sama ukuran), kita dapat menulis

```math
A(D-CA^{-1}B)=AD-AC A^{-1}B=AD-CB.
```

Akibatnya $\det M=\det(AD-CB)$. Perhatikan syarat dan bentuk: determinan dikenakan pada **selisih matriks**, bukan selisih hasil kali determinan seperti rumus keliru hlm. 97. Identitas ini bukan yang diperlukan untuk mengaplikasikan komplemen Schur umum.

### Invers dan penyelesaian blok

Dari eliminasi di atas, jika $A$ invertibel maka $M$ invertibel tepat ketika $S$ invertibel. Faktorisasi

```math
M=
\begin{bmatrix}I&0\\CA^{-1}&I\end{bmatrix}
\begin{bmatrix}A&B\\0&S\end{bmatrix}
```

memungkinkan invers dengan membalik urutan:

```math
M^{-1}=
\begin{bmatrix}
A^{-1}+A^{-1}BS^{-1}CA^{-1}&-A^{-1}BS^{-1}\\
-S^{-1}CA^{-1}&S^{-1}
\end{bmatrix}.
```

Bentuk rumus dapat diperiksa dari persamaan $Au+Bv=b$, $Cu+Dv=c$. Dari pertama, $u=A^{-1}(b-Bv)$. Substitusi ke kedua:

```math
Sv=c-CA^{-1}b.
```

Jika $S$ invertibel, tentukan $v$ dan kemudian $u$. Hasil ekspansi memberi tepat rumus invers di atas.

Untuk perhitungan numerik, lebih baik menyelesaikan sistem yang melibatkan $A$ daripada secara eksplisit menghitung $A^{-1}$ jika tujuan hanya satu solusi. Ini analog dengan pemanfaatan LU sebelumnya.

## 13. Determinan sebagai ukuran orientasi, luas, volume, dan degenerasi

### Luas bertanda dalam bidang

Jika $a=(a_1,a_2)$ dan $b=(b_1,b_2)$, determinan

```math
\det[a\ b]=a_1b_2-a_2b_1
```

merupakan luas berorientasi jajargenjang.

Norma vektor hasil kali silang dari $(a_1,a_2,0)$ dan $(b_1,b_2,0)$ adalah $|a_1b_2-a_2b_1|$, yang sama dengan luas geometri. Tanda positif berarti orientasi dari $a$ ke $b$ sesuai basis bidang berorientasi standar; tanda negatif berarti kebalikannya.

Untuk segitiga dengan titik $P,Q,R$, dua sisi dari titik $P$ adalah $a=Q-P$, $b=R-P$. Luas segitiga

```math
\frac12|\det[Q-P\ \ R-P]|.
```

Segitiga mempunyai luas nol tepat bila ketiga titik segaris (termasuk titik yang berimpit).

Contoh $P=(1,2),Q=(4,3),R=(2,6)$. Sisi $(3,1)$ dan $(1,4)$. Determinan $12-1=11$, luas $11/2$. Menukar $Q$ dan $R$ mengubah tanda determinan, bukan luas.

### Luas dan volume di ruang tiga dimensi

Jika titik $P,Q,R$ berada dalam ruang, luas segitiga

```math
\frac12\|(Q-P)\times(R-P)\|.
```

Untuk empat titik $P,Q,R,S$, volume tetrahedron (piramida beralas segitiga) adalah

```math
\frac16|\det[Q-P\ \ R-P\ \ S-P]|.
```

Faktor $1/6$ berasal dari luas alas segitiga yang setengah jajargenjang dan volume piramida sepertiga prisma beralas sama. Rumus volume geometri dasar telah dibahas sebelumnya.

Volume nol berarti keempat titik berada dalam satu bidang atau himpunan berdimensi lebih rendah, sehingga bangun tidak memiliki volume tiga dimensi positif.

### Menentukan garis dan bidang dengan kendala degenerasi

Untuk dua titik berbeda $P,Q$ di bidang, titik $X$ berada pada garis melalui keduanya tepat bila

```math
\det[Q-P\ \ X-P]=0.
```

Karena $Q-P\ne0$, dependensi dua kolom berarti $X-P$ kelipatan $Q-P$. Jika $P=Q$, determinan selalu nol untuk setiap $X$; persamaan itu tidak memilih garis unik.

Untuk tiga titik nonkolinear dalam ruang, definisikan $a=Q-P,b=R-P$. Normal bidang $n=a\times b\ne0$. Titik $X$ berada pada bidang tepat bila

```math
n\cdot(X-P)=0,
```

atau secara ekuivalen $\det[a\ b\ X-P]=0$. Ketiga titik menentukan satu bidang.

Contoh $P=(1,0,2),Q=(3,1,2),R=(1,2,3)$. Sisi $a=(2,1,0)$, $b=(0,2,1)$. Hasil silang $n=(1,-2,4)$. Persamaan bidang

```math
(x-1)-2y+4(z-2)=0
\iff x-2y+4z=9.
```

Periksa ketiga titik: masing-masing memberi 9.

Jika tiga titik segaris, hasil silang nol. Persamaan $0\cdot(X-P)=0$ dipenuhi semua titik, sehingga tidak menentukan satu bidang. Dalam argumen geometri, kendala determinan nol hanya memberikan karakterisasi yang tepat jika vektor dasar yang diperlukan independen.

### Efek transformasi linear

Untuk matriks $T$ berukuran $2\times2$, jajargenjang dengan kolom sisi $a,b$ berubah menjadi jajargenjang dengan sisi $Ta,Tb$. Dari sifat determinan hasil kali,

```math
\det[Ta\ Tb]=\det(T[a\ b])
=(\det T)\det[a\ b].
```

Artinya luas geometri dikali $|\det T|$. Jika $\det T\lt 0$, orientasi berubah. Jika nol, jajargenjang dipetakan menjadi bangun degenerat.

Contoh transformasi $\operatorname{diag}(-2,3)$ mengalikan luas dengan 6 dan membalik orientasi. Matriks rotasi

```math
R_\theta=\begin{bmatrix}
\cos\theta&-\sin\theta\\
\sin\theta&\cos\theta
\end{bmatrix}
```

mempunyai determinan 1, mempertahankan orientasi dan luas. Invers rotasinya $R_{-\theta}$ melalui rumus adjugat.

Di ruang tiga dimensi, untuk paralelipiped dengan matriks sisi $[a\ b\ c]$, hasil yang sama memberi pengali volume $|\det T|$. Ini menjelaskan degenerasi transformasi singular. Pembuktian untuk daerah umum yang bukan bangun linear memerlukan teori koordinat dan integral lanjutan; kita tidak mengasumsikan hasil itu di sini.


## Latihan bertahap

### A. Adjugat dan invers

1. Tentukan matriks kofaktor, adjugat, dan invers dari $A=\begin{bmatrix}3&1\\2&1\end{bmatrix}$.
2. Tentukan $\operatorname{adj}A$ untuk $A=\begin{bmatrix}2&4\\1&2\end{bmatrix}$. Apakah invers ada?
3. Hitung $\operatorname{adj}[-5]$, $\det[-5]$ dan inversnya. Apa yang terjadi untuk $[0]$?
4. Untuk matriks diagonal $\operatorname{diag}(2,-3,5)$, hitung adjugat dan invers.
5. Gunakan kofaktor untuk menentukan invers

```math
A=\begin{bmatrix}1&2&0\\0&1&3\\1&0&1\end{bmatrix}.
```

6. Tentukan apakah $\begin{bmatrix}1&2&3\\2&4&6\\0&1&2\end{bmatrix}$ mempunyai invers. Tidak perlu menghitung semua kofaktor.
7. Buktikan $(A\operatorname{adj}A)_{ij}=0$ untuk $i\ne j$ menggunakan penggantian baris.
8. Buktikan $(\operatorname{adj}A\,A)_{ij}=0$ untuk $i\ne j$ menggunakan penggantian kolom.
9. Jika $A$ berukuran 4 dan $\det A=-2$, tentukan $\det(\operatorname{adj}A)$.
10. Mengapa bukti $\det(\operatorname{adj}A)=(\det A)^{n-1}$ tidak boleh membagi dengan $\det A$ saat matriks singular?
11. Tentukan $\operatorname{adj}\operatorname{diag}(1,2,0)$, lalu rank-nya.
12. Buktikan $\operatorname{adj}A=0$ untuk matriks berukuran 3 yang rank-nya 1 atau 0.

### B. Aturan Cramer

13. Selesaikan $2x+y=5$, $x-2y=0$ dengan Cramer.
14. Selesaikan sistem homogen $3x-4y=0$, $x+y=0$ dengan Cramer.
15. Selesaikan $x+y=3$, $2x+2y=6$. Mengapa Cramer tidak sah?
16. Periksa konsistensi $x-y=1$, $2x-2y=3$.
17. Selesaikan dengan Cramer

```math
x+y=4,\qquad y+z=5,\qquad 2x+z=7.
```

18. Selesaikan

```math
x+2y+z=4,\quad 2x+y+z=5,\quad x-y+2z=4.
```

19. Untuk sistem $ax+y=2$, $x+ay=2$, klasifikasikan semua $a\in\mathbb R$, termasuk kasus singular.
20. Jika $\det A=0$ dan $Ax=b$ memiliki satu solusi $p$, buktikan terdapat tak berhingga solusi.
21. Berikan contoh matriks singular ukuran dua dengan semua determinan pengganti nol, tetapi sistem inkonsisten.
22. Matriks integer $A=\begin{bmatrix}4&3\\1&1\end{bmatrix}$. Apakah unimodular? Hitung invers.
23. Matriks integer $A=\operatorname{diag}(3,1)$. Berikan ruas kanan integer yang menghasilkan solusi integer dan yang tidak.
24. Buktikan matriks integer yang memiliki invers integer harus berdeterminan $\pm1$.
25. Tunjukkan bahwa $R_\theta^{-1}=R_{-\theta}$ melalui adjugat.

### C. Hasil kali silang dan geometri

26. Hitung $(1,2,3)\times(2,0,1)$.
27. Hitung $(2,-1,0)\times(-4,2,0)$ dan jelaskan arti hasilnya.
28. Buktikan bahwa $a\times b$ tegak lurus terhadap $a$ dan $b$ menggunakan determinan.
29. Untuk $a=(1,2,0),b=(0,1,3)$, hitung luas jajargenjang dan luas segitiga dari kedua vektor.
30. Untuk $a=(1,0,2),b=(0,3,0),c=(2,1,1)$, hitung produk campuran, volume dan orientasi.
31. Jelaskan mengapa sudut antara vektor nol dan vektor bukan nol tidak didefinisikan, namun identitas Lagrange tetap berlaku.
32. Gunakan BAC–CAB untuk menghitung $a\times(b\times c)$ ketika $a=(1,2,0), b=(3,0,1),c=(1,-1,2)$.
33. Berikan contoh eksplisit bahwa produk silang tidak asosiatif.
34. Untuk $a=(1,1,0),b=(2,0,1),c=(0,1,1),d=(1,0,1)$, hitung $(a\times b)\cdot(c\times d)$ melalui identitas empat vektor.
35. Tentukan persamaan bidang melalui $(0,0,1),(1,2,1),(0,1,3)$ menggunakan hasil kali silang.
36. Apakah ketiga titik $(1,0,1),(2,1,1),(3,2,1)$ menentukan satu bidang? Jelaskan.

### D. Blok dan komplemen Schur

37. Untuk pembagian ukuran $p=3,q=2$, tentukan ukuran keempat blok dari matriks persegi berukuran 5.
38. Apabila $M$ dibagi ke blok baris 2 dan 1 serta blok kolom 3 dan 2, dan $N$ dibagi ke blok baris 3 dan 2 serta blok kolom 1 dan 4, tentukan ukuran matriks $MN$ dan ukuran blok hasil kali.
39. Hitung hasil kali

```math
\begin{bmatrix}2&1&0\\0&3&4\\1&2&5\end{bmatrix}
\begin{bmatrix}1&0&0\\0&1&0\\2&-1&1\end{bmatrix}
```

dengan blok atas kiri berukuran $2\times2$.

40. Hitung determinan dan invers dari $\operatorname{diag}(A,[3])$ untuk $A=\begin{bmatrix}2&1\\1&1\end{bmatrix}$.
41. Hitung determinan matriks blok diagonal $\operatorname{diag}(R_\theta,[-4],[2])$.
42. Buktikan determinan blok segitiga atas sama dengan hasil kali determinan dua blok diagonal.
43. Hitung invers blok segitiga atas

```math
M=\begin{bmatrix}
2&0&1\\
0&3&2\\
0&0&4
\end{bmatrix}
```

dengan pembagian 2 dan 1.

44. Gunakan komplemen Schur untuk menghitung determinan

```math
M=\begin{bmatrix}
2&0&1\\0&3&2\\4&3&5
\end{bmatrix}.
```

45. Dengan $M$ pada soal 44, selesaikan $Mx=(5,7,12)^T$ melalui eliminasi blok.
46. Untuk $A=\operatorname{diag}(1,3)$, $D=\operatorname{diag}(2,4)$, $B=C=I_2$, hitung determinan matriks blok melalui Schur dan tunjukkan rumus keliru dari hlm. 97 gagal.
47. Berikan contoh matriks blok invertibel dengan kedua blok diagonal singular.
48. Jika $A$ invertibel dan $D-CA^{-1}B$ singular, buktikan matriks blok penuh singular.
49. Mengapa aturan perkalian blok masih sah untuk ukuran yang cocok, tetapi rumus determinan skalar $ad-bc$ tidak boleh diterapkan pada determinan blok secara sembarang?
50. Hitung invers dan determinan matriks blok diagonal $\operatorname{diag}(\begin{bmatrix}3&2\\1&1\end{bmatrix},R_\theta,[5])$. Jika vektor dipecah menjadi tiga bagian yang hanya memiliki komponen pada masing-masing blok, jelaskan hubungan hasil transformasinya dengan transformasi vektor penuh.

### E. Orientasi, luas, volume dan degenerasi

51. Hitung luas berorientasi dan luas geometris jajargenjang dengan kolom $(2,3)$ dan $(4,1)$.
52. Hitung luas segitiga dengan titik $(1,-1),(4,1),(2,3)$.
53. Tunjukkan titik $(2,3),(4,7),(6,11)$ segaris memakai determinan.
54. Untuk tetrahedron berverteks asal dan tiga vektor $(2,0,0),(1,3,0),(1,2,4)$, hitung volume.
55. Buktikan transformasi $\operatorname{diag}(-1,4,2)$ mengalikan volume paralelipiped dengan 8 dan membalik orientasi.
56. Jelaskan mengapa tidak dapat menentukan garis unik melalui dua titik yang kebetulan sama dengan persamaan determinan nol.

## Pembahasan latihan

### A. Adjugat dan invers

1. $C=\begin{bmatrix}1&-2\\-1&3\end{bmatrix}$ dan adjugat $\begin{bmatrix}1&-1\\-2&3\end{bmatrix}$. Determinan 1, sehingga adjugat sama dengan invers.

2. $\operatorname{adj}A=\begin{bmatrix}2&-4\\-1&2\end{bmatrix}$. Determinan $4-4=0$, maka tidak ada invers.

3. $\operatorname{adj}[-5]=[1]$ dan determinan -5, invers $[-1/5]$. Untuk $[0]$, adjugat tetap $[1]$ tetapi determinan nol dan invers tidak ada.

4. $\operatorname{adj}A=\operatorname{diag}(-15,10,-6)$, determinan -30. Invers $\operatorname{diag}(1/2,-1/3,1/5)$.

5. Ekspansi memberi $\det A=7$. Matriks kofaktor

```math
C=\begin{bmatrix}
1&3&-1\\
-2&1&2\\
6&-3&1
\end{bmatrix}.
```

Transpose dan bagi 7:

```math
A^{-1}=\frac17\begin{bmatrix}
1&-2&6\\3&1&-3\\-1&2&1
\end{bmatrix}.
```

Perkalian pembilang dengan $A$ memberi $7I$.

6. Baris kedua dua kali baris pertama, sehingga baris dependen; determinan nol. Tidak mempunyai invers.

7. Entri tersebut $\sum_k a_{ik}C_{jk}$. Ganti baris $j$ dengan baris $i$, dua baris menjadi sama. Ekspansi menurut baris $j$ memakai kofaktor asal karena baris $j$ dihapus saat menghitungnya. Hasil determinan nol.

8. Entri tersebut $\sum_k C_{ki}a_{kj}$. Ganti kolom $i$ dengan kolom $j$. Dua kolom sama dan kofaktor kolom $i$ tidak berubah. Ekspansi memberi nol.

9. $(-2)^{4-1}=-8$.

10. Jika determinan nol, persamaan $(\det A)\det(\operatorname{adj}A)=(\det A)^n$ berubah menjadi $0=0$ dan tidak dapat memberi nilai melalui pembagian. Gunakan identitas adjugat pada kedua sisi untuk membuktikan singularitas pada $n\ge2$ secara terpisah.

11. Adjugat $\operatorname{diag}(0,0,2)$, rank 1. Determinannya nol.

12. Jika rank tidak melampaui 1, setiap dua kolom (atau dua baris) pada matriks ukuran tiga memberikan submatriks $2\times2$ dengan rank maksimal 1; semua minor ukuran dua nol. Maka setiap kofaktor dan adjugat nol.

### B. Aturan Cramer

13. Determinan $-5$, pembilang $x$ adalah -10 dan pembilang $y$ -5. Jadi $x=2,y=1$.

14. Determinan $3+4=7$, kedua pembilang nol. Solusi unik $x=y=0$.

15. Sistem kedua redundan. Determinan nol, Cramer tidak terdefinisi. Solusi $(3-t,t)$ untuk $t$ real.

16. Kurangi dua kali persamaan pertama dari kedua: $0=1$. Inkonsisten.

17. Determinan koefisien 3. Determinan pengganti berturut-turut $6,6,9$, sehingga $(x,y,z)=(2,2,3)$.

18. Hitung determinan koefisien dan pembilang Cramer secara terpisah:

```math
A=\begin{bmatrix}1&2&1\\2&1&1\\1&-1&2\end{bmatrix},
\quad \det A=3-6-3=-6.
```

```math
\det A_1=
\begin{vmatrix}4&2&1\\5&1&1\\4&-1&2\end{vmatrix}
=12-12-9=-9,
```

```math
\det A_2=
\begin{vmatrix}1&4&1\\2&5&1\\1&4&2\end{vmatrix}
=6-12+3=-3,
```

```math
\det A_3=
\begin{vmatrix}1&2&4\\2&1&5\\1&-1&4\end{vmatrix}
=9-6-12=-9.
```

Maka $(x,y,z)=(3/2,1/2,3/2)$, dan ketiga persamaan memenuhi nilai ruas kanan 4,5,4.

19. Determinan $a^2-1$. Jika $a\ne\pm1$, pembilang keduanya $2(a-1)$, sehingga $x=y=2/(a+1)$. Untuk $a=1$, dua persamaan sama, solusi $x+y=2$. Untuk $a=-1$, persamaan $-x+y=2$ dan $x-y=2$ kontradiksi. Tidak ada solusi.

20. Karena $A$ singular, ada $z\ne0$ dengan $Az=0$. Maka $A(p+tz)=b$ untuk setiap $t$ real. Karena $z\ne0$, parametrisasi tersebut memberi tak berhingga solusi berbeda.

21. $A=0_{2\times2}$ dan $b=(1,0)^T$. Kedua determinan pengganti mempunyai satu kolom nol, sehingga nol. Namun persamaan pertama $0=1$.

22. Determinan $4-3=1$, sehingga unimodular. Invers $\begin{bmatrix}1&-3\\-1&4\end{bmatrix}$.

23. Dengan $b=(3,2)^T$, solusi $(1,2)^T$ integer. Dengan $b=(1,2)^T$, solusi $(1/3,2)^T$ bukan integer.

24. Determinan $A$ dan inversnya sama-sama integer karena entri semua integer. Hasil kalinya 1, sehingga masing-masing harus $1$ atau $-1$.

25. $\det R_\theta=\cos^2\theta+\sin^2\theta=1$. Adjuga tnya $\begin{bmatrix}\cos\theta&\sin\theta\\-\sin\theta&\cos\theta\end{bmatrix}=R_{-\theta}$.

### C. Hasil kali silang dan geometri

26. Komponen $(2\cdot1-3\cdot0,\ 3\cdot2-1\cdot1,\ 1\cdot0-2\cdot2)=(2,5,-4)$.

27. Hasil kali silang nol karena vektor kedua adalah -2 kali pertama. Kedua vektor dependen dan jajargenjang degenerat.

28. $a\cdot(a\times b)=\det[a\ a\ b]=0$ dan $b\cdot(a\times b)=\det[b\ a\ b]=0$ karena kolom berulang.

29. $a\times b=(6,-3,1)$. Normanya $\sqrt{36+9+1}=\sqrt{46}$. Luas jajargenjang $\sqrt{46}$ dan segitiga $\sqrt{46}/2$.

30. Produk silang $a\times b=(-6,0,3)$, dot dengan $c$ memberi -12+3=-9. Volume 9, orientasi negatif.

31. Rumus $\cos\theta=(a\cdot b)/(\|a\|\|b\|)$ melibatkan pembagian nol jika salah satu vektor nol. Sudut tidak didefinisikan. Tetapi identitas kuadrat $\|a\times b\|^2=\|a\|^2\|b\|^2-(a\cdot b)^2$ hanya memakai operasi aljabar, sehingga kedua ruas nol dan sah.

32. $a\cdot c=1-2=-1$, $a\cdot b=3$. Maka $b(-1)-3c=(-3,0,-1)+(-3,3,-6)=(-6,3,-7)$.

33. Ambil $a=b=e_1,c=e_2$. $a\times(b\times c)=e_1\times e_3=-e_2$, tetapi $(a\times b)\times c=0$.

34. $a\cdot c=1$, $b\cdot d=3$, $a\cdot d=1$, $b\cdot c=1$. Hasil $1\cdot3-1\cdot1=2$.

35. Sisi $(1,2,0)$ dan $(0,1,2)$. Normal $(4,-2,1)$. Persamaan $4x-2y+(z-1)=0$, yakni $4x-2y+z=1$.

36. Selisih dari titik pertama adalah $(1,1,0)$ dan $(2,2,0)$, dependen. Ketiga titik segaris, sehingga tidak menentukan bidang unik.

### D. Blok dan Schur

37. Blok kiri atas $3\times3$, kanan atas $3\times2$, kiri bawah $2\times3$, kanan bawah $2\times2$.

38. Matriks $M$ berukuran $3\times5$, $N$ berukuran $5\times5$. Hasil $3\times5$ dengan blok ukuran $2\times1$, $2\times4$, $1\times1$, $1\times4$.

39. Blok kiri atas hasil $A+BG$:

```math
\begin{bmatrix}2&1\\0&3\end{bmatrix}
+\begin{bmatrix}0\\4\end{bmatrix}
\begin{bmatrix}2&-1\end{bmatrix}
=\begin{bmatrix}2&1\\8&-1\end{bmatrix}.
```

Blok kanan atas tetap $(0,4)^T$. Blok kiri bawah $(1,2)+5(2,-1)=(11,-3)$ dan kanan bawah 5. Hasil

```math
\begin{bmatrix}2&1&0\\8&-1&4\\11&-3&5\end{bmatrix}.
```

40. $\det A=1$, sehingga determinan penuh 3. Invers blok diagonal dengan blok $A^{-1}=\begin{bmatrix}1&-1\\-1&2\end{bmatrix}$ dan skalar $1/3$.

41. Determinan $1\cdot(-4)\cdot2=-8$.

42. Dalam ekspansi permutasi blok atas, baris bawah harus memilih seluruh kolom kanan agar kontribusi bukan nol. Baris atas harus memilih kolom kiri. Permutasinya terpisah pada kedua blok; karena tidak ada inversi antarblok, tanda dan produk entri terfaktor. Maka determinan hasil kali dua determinan diagonal.

43. Blok $A=\operatorname{diag}(2,3)$, $B=(1,2)^T$, $D=4$. Invers segitiga atas blok memberi

```math
M^{-1}=\begin{bmatrix}
1/2&0&-1/8\\
0&1/3&-1/6\\
0&0&1/4
\end{bmatrix}.
```

44. $A=\operatorname{diag}(2,3)$ invertibel. $CA^{-1}B=(4,3)(1/2,2/3)^T=4$. Jadi $S=5-4=1$, dan $\det M=6\cdot1=6$.

45. Tuliskan $u=(x_1,x_2)^T$, $v=x_3$, $b=(5,7)^T$, $c=12$. $CA^{-1}b=(4,3)(5/2,7/3)^T=17$. Maka $v=12-17=-5$. $u=A^{-1}(b-Bv)=(5,17/3)^T$. Verifikasi: $2(5)-5=5$, $3(17/3)+2(-5)=7$, $4(5)+3(17/3)+5(-5)=12$.

46. $S=\operatorname{diag}(2-1,4-1/3)=\operatorname{diag}(1,11/3)$. Determinan penuh $3(11/3)=11$. Rumus keliru memberi $(3)(8)-1=23$, berbeda.

47. $\begin{bmatrix}0&I_2\\I_2&0\end{bmatrix}$. Kuadratnya identitas sehingga invertibel, meski kedua blok diagonal nol.

48. Dari identitas Schur, $\det M=\det A\det S$. Jika $S$ singular maka determinannya nol, sehingga $\det M=0$ dan $M$ singular.

49. Perkalian blok berasal dari pemisahan indeks jumlah dalam definisi perkalian matriks. Sifat distributif dan urutan perkalian dipertahankan. Determinan memuat jumlah permutasi yang dapat memasangkan sebagian baris dari satu blok dengan sebagian kolom lain, sehingga tidak terurai menjadi hanya dua perkalian determinan blok. Kontracontoh pada soal 46 membantah rumus tersebut.

50. Blok pertama berdeterminan 1 dan inversnya $\begin{bmatrix}1&-2\\-1&3\end{bmatrix}$. Blok kedua berdeterminan 1 dan invers $R_{-\theta}$, blok ketiga determinan 5 dan invers $1/5$. Maka invers penuh merupakan blok diagonal dari tiga invers itu, determinan penuh 5.

   Jika $x=y+z+w$ dengan tiap vektor didukung hanya pada satu blok, transformasi penuh $Mx=My+Mz+Mw$. Masing-masing hasil tetap didukung pada bloknya dan dapat dihitung secara independen.

### E. Orientasi dan degenerasi

51. Determinan $2\cdot1-3\cdot4=-10$, luas berorientasi -10 dan luas geometris 10.

52. Dua sisi $(3,2)$ dan $(1,4)$. Determinan $12-2=10$, luas segitiga 5.

53. Dua sisi dari titik pertama $(2,4)$ dan $(4,8)$ proporsional. Determinan $2\cdot8-4\cdot4=0$. Ketiga titik segaris.

54. Matriks sisi segitiga atas berdeterminan $2\cdot3\cdot4=24$. Volume tetrahedron $24/6=4$.

55. Determinan transformasi $(-1)\cdot4\cdot2=-8$. Determinan sisi baru adalah -8 kali determinan sisi lama. Untuk paralelipiped nondegenerat, tanda berbalik dan nilai absolut dikali 8. Jika semula degenerat, volumenya tetap nol.

56. Jika $P=Q$, vektor $Q-P=0$. Maka $\det[Q-P\ \ X-P]=0$ untuk setiap $X$. Kendala tidak membedakan satu garis tertentu.

## Evaluasi mandiri

Nilai maksimum 40, masing-masing 4. Target 32/40. Tuliskan alasan ketika determinan nol, perhatikan tanda kofaktor dan urutan perkalian blok.

1. Tentukan adjugat dan invers matriks $\begin{bmatrix}2&1&0\\1&2&1\\0&1&2\end{bmatrix}$; verifikasi identitas adjugat.
2. Buktikan kedua identitas $A\operatorname{adj}A=(\det A)I$ serta $\operatorname{adj}A\,A=(\det A)I$ untuk matriks singular maupun invertibel. Jelaskan pengecualian ukuran 1 mengenai singularitas adjugat.
3. Selesaikan dengan Cramer $2x+y=4$, $x+z=3$, $y-z=1$.
4. Tentukan semua $a$ sehingga matriks $\begin{bmatrix}a&2\\2&a\end{bmatrix}$ singular. Jika ruas kanan $(4,4)^T$, klasifikasikan jumlah solusi untuk semuanya.
5. Buktikan pasangan identitas $a\cdot(b\times c)=\det[a\ b\ c]$ dan $\|a\times b\|^2=\|a\|^2\|b\|^2-(a\cdot b)^2$, kemudian hitung volume untuk $a=(1,2,0),b=(0,1,2),c=(2,0,1)$.
6. Buktikan secara runtut identitas empat vektor dari BAC–CAB dan produk campuran. Hitung $(e_1\times e_2)\cdot(e_2\times e_1)$.
7. Tentukan invers dan determinan matriks blok diagonal dengan blok $\begin{bmatrix}2&1\\3&2\end{bmatrix}$, $R_\theta$, dan skalar -3.
8. Gunakan Schur complement untuk matriks blok

```math
A=\operatorname{diag}(2,1),\ B=C=I_2,\ D=\operatorname{diag}(3,5).
```

Hitung determinan dan bandingkan dengan rumus keliru hasil kali determinan blok.

9. Selesaikan sistem

```math
\begin{bmatrix}
1&0&2\\
0&2&1\\
3&2&9
\end{bmatrix}
\begin{bmatrix}x\\y\\z\end{bmatrix}
=\begin{bmatrix}5\\4\\16\end{bmatrix}
```

dengan eliminasi blok pembagian 2 dan 1.

10. Untuk titik-titik $P=(0,0,0),Q=(2,0,0),R=(1,3,0),S=(0,1,4)$, hitung luas segitiga $PQR$, volume tetrahedron $PQRS$, dan persamaan bidang $PQR$. Jelaskan apa yang terjadi jika $R$ diganti $(4,0,0)$.

## Pembahasan evaluasi

1. Determinan $2(4-1)-2=4$. Matriks kofaktor simetris:

```math
C=\begin{bmatrix}3&-2&1\\-2&4&-2\\1&-2&3\end{bmatrix}.
```

Adjugat sama dengan $C$ karena simetris, invers $C/4$. Perkalian $AC=CA=4I$.

2. Entri $(i,j)$ hasil kali pertama adalah ekspansi baris $j$ yang diganti oleh baris $i$; untuk $i=j$ memberi determinan, untuk $i\ne j$ memberi nol karena baris duplikat. Hasil kali kedua menggunakan kolom secara analog. Tidak ada pembagian yang diperlukan. Untuk $n=1$, adjugat $[a]$ selalu $[1]$, sehingga pada $a=0$, matriks asal singular tetapi adjugat invertibel; klaim ekuivalensi singularitas harus dibatasi $n\ge2$.

3. Matriks koefisien dan ketiga determinan pengganti:

```math
A=\begin{bmatrix}2&1&0\\1&0&1\\0&1&-1\end{bmatrix},
\quad\det A=-1,\quad
\det A_1=0,\quad\det A_2=-4,\quad\det A_3=-3.
```

Solusi $(0,4,3)$. Pemeriksaan: $0+4=4$, $0+3=3$, $4-3=1$.

4. Determinan $a^2-4$, nol tepat $a=\pm2$. Jika $a\ne\pm2$, sistem invertibel dan mempunyai satu solusi. Untuk $a=2$, persamaan keduanya $2x+2y=4$ sehingga tak berhingga: $(t,2-t)$. Untuk $a=-2$, persamaan kedua negatif pertama di kiri tetapi ruas kanan keduanya 4, sehingga inkonsisten.

5. Produk campuran berasal dari ekspansi determinan pada baris pertama, dengan transpose mengubahnya menjadi bentuk kolom. Identitas Lagrange diperoleh dengan mengembangkan jumlah kuadrat ketiga komponen silang dan mencocokkan suku-suku silang pada ruas kanan. Untuk vektor yang diberikan, $a\times b=(4,-2,1)$, dot dengan $c$ adalah 8+1=9, sehingga volume 9 satuan kubik.

6. Gunakan produk campuran untuk memindah pengelompokan:

```math
(a\times b)\cdot(c\times d)=a\cdot[b\times(c\times d)].
```

BAC–CAB memberi $b\times(c\times d)=c(b\cdot d)-d(b\cdot c)$. Terapkan linearitas dot untuk memperoleh $(a\cdot c)(b\cdot d)-(a\cdot d)(b\cdot c)$. Untuk $a=e_1,b=e_2,c=e_2,d=e_1$, hasil $0-1=-1$.

7. Blok pertama berdeterminan 1 dan invers $\begin{bmatrix}2&-1\\-3&2\end{bmatrix}$. Blok rotasi berdeterminan 1 dengan invers $R_{-\theta}$. Blok skalar -3 memiliki invers -1/3. Invers penuh adalah blok diagonal ketiga invers, determinan -3.

8. $A^{-1}=\operatorname{diag}(1/2,1)$, $S=\operatorname{diag}(5/2,4)$. Determinan penuh $\det A\det S=2\cdot10=20$. Rumus yang keliru memberi $2\cdot15-1=29$. Hasil berbeda.

9. Blok $A=\operatorname{diag}(1,2)$, $B=(2,1)^T$, $C=(3,2)$, $D=9$. $CA^{-1}B=3\cdot2+2(1/2)=7$, sehingga $S=2$. Selain itu $CA^{-1}b=3(5)+2(2)=19$. Maka $z=(16-19)/2=-3/2$; dari dua persamaan pertama $x=5-2z=8$ dan $y=(4-z)/2=11/4$. Verifikasi baris ketiga $24+11/2-27/2=16$.

10. Sisi $a=(2,0,0)$, $b=(1,3,0)$, $c=(0,1,4)$. Silang $a\times b=(0,0,6)$, sehingga luas segitiga 3. Produk campuran 24, volume tetrahedron 4. Bidang $PQR$ adalah $z=0$ karena normal vertikal. Bila $R=(4,0,0)$, sisi $a,b$ proporsional, luas segitiga dan volume nol. Ketiga titik $P,Q,R$ segaris dan tidak menentukan satu bidang unik.

### Remediasi

- Soal 1–4: ulangi definisi kofaktor, transpose adjugat, dan kondisi determinan bukan nol.
- Soal 5–6: latih operasi silang dan dot melalui komponen sebelum memakai identitas.
- Soal 7–9: tulis ukuran blok dan syarat invers sebelum memilih rumus.
- Soal 10: periksa independensi vektor sisi; jangan menggunakan bentuk normal nol untuk menentukan bidang.

## Kredit sumber dan batas cakupan

R5a Philip Korman, *Lectures on Linear Algebra and its Applications*, 15 Agustus 2023, Bab 3 §3.3 hlm. cetak 91–95, §3.3.1 hlm. 95–96, dan §3.3.2 hlm. 96–102 (PDF 97–108). Seluruh bagian dan latihan relevan ditelaah: adjugat, aturan Cramer, sistem singular, invers integer, produk silang, volume, identitas vektor, perkalian dan invers blok.

Dua koreksi sumber utama perlu dicatat: soal hlm. 101 mengenai singularitas adjugat memerlukan $n\ge2$; rumus determinan umum blok pada hlm. 97 tidak berlaku. Kontracontoh pada unit 12 memberi nilai tepat 14, sedangkan rumus itu memberi 23. Determinan blok segitiga dan diagonal tetap sah, dan komplemen Schur memberikan rumus umum dengan hipotesis blok pivot invertibel.

Bukti kedua sisi identitas adjugat, komplemen Schur, orientasi dan kendala degenerasi diperkuat secara eksplisit. Contoh, soal latihan, dan evaluasi merupakan naskah orisinal. Cakupan LA05.08–LA05.13.
