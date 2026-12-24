# Bab 1.1 A — Sistem persamaan linear dan eliminasi Gauss

Pada Basic Math kita telah menggunakan substitusi dan eliminasi untuk menyelesaikan beberapa persamaan. Dalam Linear Algebra, kita menanyakan hal yang lebih mendasar: bagaimana menjamin suatu prosedur mempertahankan semua solusi, bagaimana menentukan jumlah parameter yang diperlukan, dan bagaimana menjalankan metode yang sama untuk matriks berukuran sembarang?

Bab ini mengembangkan prosedur yang berlaku untuk sistem berhingga dengan koefisien real serta membuktikan alasan di balik setiap langkah. Tidak diperlukan determinan.

## 1. Persamaan linear, irisan garis dan bidang, serta klasifikasi sistem

### Dari bentuk persamaan ke himpunan solusi

Persamaan linear dalam $n$ variabel mempunyai bentuk

```math
a_1x_1+a_2x_2+\cdots+a_nx_n=b,
```

dengan $a_j,b\in\mathbb R$ tetap. Bilangan $a_j$ disebut koefisien, yaitu pengali variabel. Istilah linear berasal dari Latin *linea*, garis. Dalam struktur yang lebih umum, linearitas mempunyai arti teknis berupa pemeliharaan operasi penjumlahan dan perkalian skalar. Bentuk $a_1x_1+\cdots+a_nx_n=b$ disebut persamaan linear walaupun himpunan solusi untuk $b\ne0$ umumnya bergeser dari asal.

Notasi $x_j$ bukan bilangan $x$ dikali $j$. Subskrip membedakan variabel. Satu solusi adalah sebuah daftar berurutan $(x_1,\ldots,x_n)$ yang membuat persamaan benar.

Jika semua $a_j=0$, persamaan tersisa $0=b$. Bila $b=0$, semua daftar merupakan solusi persamaan itu. Bila $b\ne0$, tidak ada solusi. Jadi tidak setiap persamaan dalam bentuk tersebut mendefinisikan sebuah garis atau bidang.

Jika minimal satu koefisien bukan nol, pada $n=2$ himpunan solusi adalah garis; pada $n=3$ bidang. Untuk $n$ lebih besar, ia merupakan hiperdatar (*hyperplane*), generalisasi bidang yang akan dipahami melalui struktur subruang nanti.

Sistem persamaan linear terdiri dari beberapa persamaan yang harus dipenuhi **sekaligus**:

```math
\begin{aligned}
a_{11}x_1+\cdots+a_{1n}x_n&=b_1,\\
a_{21}x_1+\cdots+a_{2n}x_n&=b_2,\\
&\ \vdots\\
a_{m1}x_1+\cdots+a_{mn}x_n&=b_m.
\end{aligned}
```

Angka $m$ adalah jumlah persamaan dan $n$ jumlah variabel. Solusi sistem adalah irisan himpunan solusi masing-masing persamaan.

### Tiga kemungkinan untuk sistem real

Sistem disebut konsisten jika minimal satu solusi ada. Ia disebut inkonsisten jika tidak memiliki solusi. Kata konsisten berasal dari gagasan Latin *consistere*, berdiri bersama: syarat-syaratnya dapat dipenuhi bersama.

Dalam sistem linear real, hanya terdapat tiga kemungkinan:

- tidak ada solusi;
- tepat satu solusi;
- tak berhingga solusi.

Mengapa tepat dua atau tiga solusi berbeda tidak mungkin? Misalkan $p=(p_1,\ldots,p_n)$ dan $q=(q_1,\ldots,q_n)$ merupakan dua solusi berbeda. Untuk setiap $t\in\mathbb R$, bentuk daftar

```math
z(t)=(1-t)p+tq.
```

Pada persamaan ke-$i$, substitusi memberi

```math
\sum_{j=1}^n a_{ij}z_j(t)
=(1-t)b_i+tb_i=b_i.
```

Maka $z(t)$ selalu solusi. Karena minimal satu komponen $p_j$ berbeda dari $q_j$, perubahan $t$ menghasilkan solusi berbeda. Ada tak berhingga solusi.

Argumen ini belum mengandalkan eliminasi. Ia berasal langsung dari bentuk linear persamaan.

### Interpretasi geometri

Untuk dua persamaan pada bidang, dua garis yang tidak sejajar berpotongan di satu titik; dua garis sejajar yang berbeda tidak berpotongan; dua garis yang sama memiliki semua titiknya sebagai solusi.

Untuk tiga persamaan pada ruang, bidang dapat berpotongan di titik, garis, bidang yang sama, atau tidak memiliki irisan bersama. Dua bidang yang berpotongan dalam sebuah garis belum menjamin sistem tiga bidang konsisten, karena bidang ketiga mungkin tidak memotong garis itu.

Contoh sistem

```math
\begin{aligned}
x+y+z&=2,\\
x-y+z&=0,\\
x+z&=1
\end{aligned}
```

Dua persamaan pertama memberi $y=1$ dan $x+z=1$. Persamaan ketiga tidak menambah syarat. Solusinya

```math
(x,y,z)=(1-t,1,t),\qquad t\in\mathbb R.
```

Ini garis yang terletak dalam ketiga bidang.

Jika persamaan ketiga diganti menjadi $x+z=2$, maka tidak ada solusi. Analisis geometri membantu menjelaskan mengapa.

### Jumlah persamaan bukan penentu tunggal

Sistem dengan lebih banyak persamaan daripada variabel disebut *overdetermined* atau berlebih persamaan; sebaliknya *underdetermined* atau kurang persamaan. Istilah ini menjelaskan bentuk $m,n$, bukan otomatis jumlah solusi.

Misalnya

```math
x+y=2,\quad 2x+2y=4,\quad 3x+3y=6
```

memiliki tiga persamaan dan dua variabel, tetapi tak berhingga solusi. Sebaliknya

```math
x+y+z=1,\qquad 2x+2y+2z=3
```

memiliki lebih banyak variabel daripada persamaan, tetapi inkonsisten.

Untuk sistem konsisten dengan $n\gt m$, kelak kita buktikan adanya variabel bebas; ini lebih kuat daripada sekadar dugaan dari hitungan persamaan.

### Model dan pembatasan domain

Suatu toko hipotetis mencatat transaksi dua jenis barang, masing-masing berharga 3 dan 5 unit uang. Jika total barang 7 dan total harga 29, sistemnya

```math
p+q=7,\qquad 3p+5q=29.
```

Solusi real adalah $p=3,q=4$, yang juga memenuhi syarat bilangan bulat nonnegatif.

Namun sistem real bisa memiliki solusi yang tidak memenuhi domain model. Jika total harga diganti menjadi 28, solusi real adalah $p=7/2,q=7/2$. Keduanya tidak sesuai dengan jumlah barang yang harus bulat.

Untuk persamaan Diophantine (dinamai dari Diophantus) kita mencari solusi bilangan bulat. Contohnya

```math
4x-7y=2,\qquad x,y\in\mathbb Z.
```

Dari $4x=2+7y$, syarat modulo 4 memberi $3y\equiv2\pmod4$, yaitu $y\equiv2\pmod4$. Tulis $y=2+4k$, maka $x=4+7k$, $k\in\mathbb Z$. Berbeda dari garis solusi real, parameter di sini bilangan bulat.

Linear Algebra pada bab ini menyelesaikan sistem real. Pemeriksaan domain model merupakan langkah tambahan yang tidak boleh hilang.

## 2. Kesetaraan sistem dan tiga operasi baris yang dapat dibalik

Dua sistem dalam variabel yang sama disebut ekuivalen jika memiliki tepat himpunan solusi sama. Ekuivalen berasal dari Latin *aequivalere*, bernilai sama. Pernyataan ini lebih kuat daripada satu sistem mengimplikasikan sistem lain.

Untuk menyederhanakan sistem, kita perlu operasi yang dapat dibalik tanpa membuang atau menambah solusi.

### Operasi 1: pertukaran

Tukar urutan persamaan ke-$i$ dan ke-$j$. Ini tidak mengubah syarat yang harus dipenuhi. Operasi invers sama dengan pertukaran semula.

Notasi:

```math
R_i\leftrightarrow R_j.
```

### Operasi 2: skala bukan nol

Kalikan seluruh persamaan ke-$i$, termasuk ruas kanan, dengan konstanta $c\ne0$:

```math
R_i\leftarrow cR_i.
```

Jika persamaan awal benar, hasil perkalian benar. Sebaliknya, bagi persamaan baru dengan $c$ untuk kembali ke persamaan awal. Maka himpunan solusi sama.

Mengalikan dengan nol bukan operasi ekuivalen. Persamaan $x=3$ berubah menjadi $0=0$ dan kehilangan syarat.

### Operasi 3: penggantian baris

Untuk $i\ne j$, tambahkan $c$ kali persamaan ke-$j$ pada persamaan ke-$i$ sambil mempertahankan persamaan ke-$j$:

```math
R_i\leftarrow R_i+cR_j.
```

Jika daftar memenuhi sistem lama, ia memenuhi persamaan baru melalui penjumlahan. Sebaliknya, dari persamaan baru kurangi $cR_j$ untuk memperoleh kembali persamaan lama. Syarat $i\ne j$ memastikan persamaan sumber tetap tersedia.

Operasi ini disebut operasi elementer, yaitu langkah dasar yang tidak dipecah lebih lanjut dalam algoritma kita. Ia tidak mengizinkan penghapusan persamaan sumber tanpa pembuktian redundansi.

Dari ketiga bukti di atas, setiap urutan berhingga operasi elementer mempertahankan himpunan solusi.

### Contoh: setiap tahap harus dapat diperiksa

Selesaikan

```math
\begin{aligned}
2x+3y&=7,\\
4x-y&=7.
\end{aligned}
```

Lakukan $R_2\leftarrow R_2-2R_1$:

```math
\begin{aligned}
2x+3y&=7,\\
-7y&=-7.
\end{aligned}
```

Persamaan kedua memberi $y=1$. Substitusi ke pertama memberi $2x=4$, sehingga $x=2$.

Verifikasi dalam sistem asli: $4+3=7$ dan $8-1=7$. Kedua persamaan benar.

Mengalikan persamaan pertama dengan 2 lalu **hanya** menyimpan selisih kedua persamaan tidak ekuivalen: syarat untuk $x$ hilang. Kita mempertahankan baris sumber.

### Persamaan redundan dan kontradiksi

Baris $0=0$ selalu benar, sehingga dapat diabaikan tanpa mengubah solusi. Baris $0=c$ dengan $c\ne0$ membuat seluruh sistem inkonsisten.

Jika tiga baris awal memuat informasi yang sama, eliminasi akan menghasilkan baris nol. Ini bukan kesalahan hitung; bisa jadi sebuah fakta struktural mengenai sistem.

### Menyusun persamaan bidang dari titik

Misalkan titik $(1,0,0)$, $(0,2,0)$, $(0,0,3)$. Kita mencari bidang

```math
Ax+By+Cz=D.
```

Syarat ketiga titik menghasilkan $A=D$, $2B=D$, $3C=D$. Pilih $D=6$ untuk koefisien mudah; hasil $6x+3y+2z=6$.

Mengapa solusi parameter tidak berarti ada banyak bidang berbeda? Persamaan dengan semua koefisien dan ruas kanan dikali konstanta bukan nol mendefinisikan bidang yang sama. Parametrisasi koefisien berbeda dari himpunan titik bidang. Pilihan $D=0$ menghasilkan semua koefisien nol, bukan persamaan bidang; kita mengesampingkannya.

Secara umum, tiga titik yang tidak segaris menentukan satu bidang, dengan persamaan yang unik sampai skala bukan nol. Argumen struktur akan dibahas lagi ketika subruang dan dimensi sudah tersedia.

## 3. Matriks augmented, indeks, pivot, dan eliminasi maju

Matriks merupakan susunan persegi panjang bilangan. Istilah *matrix* berasal dari Latin yang berkaitan dengan induk atau sumber; James Joseph Sylvester memperkenalkan istilah matematis tersebut pada abad ke-19. Kata itu menggambarkan susunan tempat data aljabar diorganisasikan.

Sistem $m$ persamaan, $n$ variabel, mempunyai matriks koefisien $A=(a_{ij})$ berukuran $m\times n$. Indeks pertama adalah baris dan indeks kedua kolom. Matriks augmented atau matriks diperluas $[A\mid b]$ juga menyimpan ruas kanan.

Contoh

```math
\begin{aligned}
x_1+2x_2-x_3&=3,\\
2x_1+3x_2+x_3&=4,\\
-x_1+x_2+2x_3&=1
\end{aligned}
```

ditulis

```math
[A\mid b]=
\left[\begin{array}{rrr|r}
1&2&-1&3\\
2&3&1&4\\
-1&1&2&1
\end{array}\right].
```

Matriks koefisien memiliki 3 kolom; matriks augmented memiliki 4. Kolom terakhir **bukan** variabel keempat.

Operasi baris pada persamaan sama dengan operasi baris pada matriks augmented, asalkan ruas kanan ikut diubah.

### Pivot dan langkah eliminasi

Pivot berasal dari bahasa Prancis, titik tumpu atau poros. Pivot adalah entri tak nol yang dipilih sebagai titik tumpu eliminasi. Suatu pivot dipakai untuk meniadakan entri di bawahnya.

Pada matriks di atas pilih pivot pertama pada baris 1 kolom 1, yaitu 1. Lakukan $R_2\leftarrow R_2-2R_1$ dan $R_3\leftarrow R_3+R_1$:

```math
\left[\begin{array}{rrr|r}
1&2&-1&3\\
0&-1&3&-2\\
0&3&1&4
\end{array}\right].
```

Pivot kedua adalah -1 pada baris 2 kolom 2. Lakukan $R_3\leftarrow R_3+3R_2$:

```math
\left[\begin{array}{rrr|r}
1&2&-1&3\\
0&-1&3&-2\\
0&0&10&-2
\end{array}\right].
```

Ketiga entri di bawah poros sudah nol. Struktur ini memungkinkan penyelesaian dari bawah:

```math
x_3=-\frac15,\quad
-x_2-\frac35=-2
\implies x_2=\frac75.
```

Lalu $x_1+14/5+1/5=3$, jadi $x_1=0$.

Periksa persamaan kedua: $0+21/5-1/5=4$. Persamaan ketiga: $0+7/5-2/5=1$. Solusi tepat.

### Bentuk eselon baris

*Echelon* berasal dari bahasa Prancis *échelon*, anak tangga. Matriks berbentuk eselon baris (*row echelon form*, REF) jika:

1. semua baris nol berada di bawah semua baris tak nol;
2. entri tak nol pertama (leading entry atau entri utama) setiap baris tak nol berada di kolom yang lebih kanan daripada entri utama baris sebelumnya;
3. setiap entri di bawah entri utama nol.

Pada REF, entri utama disebut pivot. Pivot tidak harus bernilai 1. Entri di atas pivot juga tidak harus nol.

Matriks contoh berikut merupakan REF:

```math
\begin{bmatrix}
2&1&0&4\\
0&0&3&-2\\
0&0&0&0
\end{bmatrix}.
```

Pivot berada di kolom 1 dan 3. Tidak selalu berada di diagonal utama. Aturan yang berkata "semua pivot berada pada diagonal" hanya berlaku pada situasi tertentu.

Untuk matriks augmented, kita dapat menggunakan definisi REF pada semua kolom. Jika pivot berada di kolom ruas kanan, itu menyatakan kontradiksi, bukan tambahan variabel pivot. Hitungan pivot koefisien tidak menyertakan kolom ruas kanan.

### Mengapa eliminasi maju berhenti?

Setiap kali memperoleh pivot, algoritma bergerak menuju baris yang lebih bawah dan kolom yang lebih kanan. Bila tidak ada pivot pada kolom tertentu, bergerak ke kolom berikutnya. Karena jumlah baris dan kolom berhingga, proses tidak dapat berlangsung tanpa akhir.

Pemilihan pivot mempertahankan nol di kolom sebelumnya: baris sumber dan baris tujuan sudah bernilai nol pada semua posisi kolom pivot terdahulu yang berada di kiri daerah aktif. Penjumlahan kelipatan keduanya tetap nol pada posisi tersebut.

Gauss, matematikawan Carl Friedrich Gauss, dikaitkan dengan metode eliminasi ini. Prosedur sejenis telah digunakan jauh sebelum Gauss. Nama historis tidak menggantikan bukti algoritma.

## 4. Pivot nol, pemilihan baris, kolom kosong, matriks persegi panjang dan rank

### Daerah aktif

Kita melacak indeks baris aktif $r$ dan kolom aktif $j$. Mula-mula keduanya 1.

Untuk setiap kolom koefisien:

1. cari entri tak nol pada kolom $j$ mulai baris $r$ sampai baris terakhir;
2. jika ada, pertukarkan baris tersebut dengan baris $r$ bila perlu;
3. gunakan entri $a_{rj}$ tak nol untuk menghilangkan entri di bawahnya;
4. tingkatkan $r$ dan $j$;
5. bila seluruh entri kandidat nol, tingkatkan $j$ saja, tanpa meningkatkan $r$.

Jika $r\gt m$ atau $j\gt n$, eliminasi koefisien selesai. Bila semua koefisien pada suatu baris nol tetapi ruas kanannya bukan nol, sistem inkonsisten. Jika menghendaki REF augmented sepenuhnya, lakukan juga pengolahan kolom terakhir untuk menempatkan satu pivot kontradiksi jika perlu.

Aturan baris dan kolom terpisah penting. Memaksa $r=j$ setelah melewati kolom akan menghilangkan kesempatan pivot.

### Contoh pertukaran dan kolom yang dilewati

Pertimbangkan matriks augmented dengan empat variabel:

```math
\left[\begin{array}{rrrr|r}
0&0&2&1&5\\
1&2&1&0&3\\
2&4&3&1&8
\end{array}\right].
```

Pada kolom 1, entri atas nol tetapi baris 2 memiliki entri 1. Tukar baris 1 dan 2, kemudian kurangi dua kali baris 1 dari baris 3.

```math
\left[\begin{array}{rrrr|r}
1&2&1&0&3\\
0&0&2&1&5\\
0&0&1&1&2
\end{array}\right].
```

Kolom 2 di bawah baris pivot pertama semuanya nol. Lewati kolom 2. Baris 2 tetap aktif, gunakan 2 pada kolom 3. Lakukan $R_3\leftarrow R_3-\frac12R_2$:

```math
\left[\begin{array}{rrrr|r}
1&2&1&0&3\\
0&0&2&1&5\\
0&0&0&1/2&-1/2
\end{array}\right].
```

Pivot koefisien ada pada kolom 1,3,4. Kolom 2 tidak mempunyai pivot. Baris terakhir memberi $x_4=-1$, baris kedua $2x_3-1=5$ sehingga $x_3=3$, dan baris pertama $x_1+2x_2+3=3$. Maka

```math
(x_1,x_2,x_3,x_4)=(-2t,t,3,-1),
\qquad t\in\mathbb R.
```

Pivot di kolom yang dilewati tidak dapat diperoleh hanya dengan mengubah urutan persamaan pada daerah aktif. Menukar kolom akan mengubah urutan variabel, sehingga membutuhkan pencatatan permutasi variabel tersendiri; metode kita tidak menukar kolom.

### Persegi panjang dan jumlah maksimum pivot

Matriks koefisien berukuran $m\times n$ memiliki paling banyak $m$ pivot karena setiap pivot memakai satu baris, dan paling banyak $n$ karena setiap pivot memakai satu kolom. Maka jika jumlah pivot adalah $r$,

```math
0\le r\le\min(m,n).
```

Untuk sementara kita menyebut $r$ sebagai jumlah pivot atau rank eliminasi. Istilah *rank* berkaitan dengan posisi atau tingkat. Nanti kita buktikan angka ini tidak bergantung pada pilihan operasi dan sama dengan dimensi ruang kolom. Bukti invariansi dari keunikan RREF akan muncul sebelum konsep dimensi.

Batas atas dapat dicapai, misalnya matriks persegi panjang yang mempunyai blok identitas sebesar $\min(m,n)$ di kiri atas dan entri lain nol. Batas bawah dicapai oleh matriks nol.

Jika matriks berbentuk $7\times3$, paling banyak 3 pivot. Jika berbentuk $3\times7$, juga paling banyak 3. Namun kedua kasus berbeda dalam jumlah variabel dan kebebasan solusi.

### Pemilihan pivot dan aritmetika

Dalam aritmetika tepat, setiap entri kandidat tak nol dapat dipakai. Memilih pivot 1 atau -1 dapat mengurangi pecahan. Untuk perhitungan floating-point, angka sangat kecil dapat membesarkan galat saat pembagian; teknik pivoting numerik memilih kandidat berdasar magnitudo. Pembuktian stabilitas numerik bukan bagian bab ini.

Jangan menafsirkan "nol" pada eliminasi simbolik sebagai "hampir nol". Kriteria numerik membutuhkan toleransi dan analisis terpisah.

## 5. Substitusi balik, kontradiksi, variabel bebas dan kasus parameter

### Variabel pivot dan bebas

Dalam sistem konsisten berbentuk REF, variabel yang kolom koefisiennya memiliki pivot disebut variabel pivot. Variabel lain disebut variabel bebas, karena nilainya dapat dipilih sembarang bilangan real.

Substitusi balik (*back-substitution*) dimulai dari baris pivot terbawah. Nilai semua variabel bebas dipilih dahulu. Pada setiap baris, koefisien pivot tak nol memungkinkan penyelesaian tepat satu nilai variabel pivot menggunakan nilai yang sudah diketahui di sebelah kanannya.

Dengan demikian, untuk setiap pilihan variabel bebas, ada tepat satu daftar solusi yang sesuai. Sebaliknya, setiap solusi harus mempunyai nilai bebas tertentu dan variabel pivot yang dipaksakan oleh baris-baris ini. Ini membuktikan kelengkapan parameterisasi.

Jika $r$ pivot koefisien dari $n$ variabel, maka jumlah variabel bebas $n-r$. Untuk sistem konsisten:

- $r=n$: satu solusi;
- $r\lt n$: tak berhingga solusi, dengan $n-r$ parameter bebas.

Bila terdapat baris kontradiksi, tidak ada solusi; jangan menghitung parameter bebas seolah-olah kontradiksi dapat diabaikan.

### Contoh tiga parameter bebas

Matriks REF:

```math
\left[\begin{array}{rrrrr|r}
1&2&0&-1&3&4\\
0&0&2&4&-2&6\\
0&0&0&0&0&0
\end{array}\right].
```

Pivot ada pada kolom 1 dan 3. Variabel bebas adalah $x_2,x_4,x_5$. Tetapkan $x_2=s$, $x_4=t$, $x_5=u$.

Persamaan kedua memberi

```math
2x_3+4t-2u=6
\implies x_3=3-2t+u.
```

Persamaan pertama memberi

```math
x_1=4-2s+t-3u.
```

Solusi lengkap:

```math
(x_1,x_2,x_3,x_4,x_5)
=(4-2s+t-3u,s,3-2t+u,t,u).
```

Terdapat tiga parameter bebas. Tidak peduli ada baris nol; jumlah parameter ditentukan oleh jumlah kolom koefisien yang bukan kolom pivot.

### Kasus parameter dalam koefisien

Misalkan

```math
\begin{aligned}
x+2y&=3,\\
2x+ay&=b.
\end{aligned}
```

Eliminasi menghasilkan

```math
\left[\begin{array}{cc|c}
1&2&3\\
0&a-4&b-6
\end{array}\right].
```

Kita tidak boleh membagi dengan $a-4$ sebelum memeriksa kemungkinan nol.

Jika $a\ne4$, terdapat dua pivot koefisien: $y=(b-6)/(a-4)$ dan $x=3-2y$. Jika $a=4,b=6$, baris kedua $0=0$; solusi $y=t,x=3-2t$. Jika $a=4,b\ne6$, baris kedua kontradiksi. Ketiga wilayah parameter terpisah.

### Parameter yang sekaligus menentukan pivot berikutnya

Sistem

```math
\left[\begin{array}{rrr|r}
1&1&0&2\\
0&a&1&1\\
0&0&a&1
\end{array}\right]
```

mempunyai solusi unik jika $a\ne0$: $x_3=1/a$, $x_2=(1-1/a)/a$, $x_1=2-x_2$. Untuk $a=0$, baris terakhir menjadi $0=1$, maka tidak ada solusi. Walaupun baris kedua masih memiliki koefisien 1 di kolom 3, kontradiksi baris terakhir menentukan inkonsistensi.

Tidak semua parameter singular menghasilkan tak berhingga solusi. Konsistensi harus diuji terpisah.

### Homogen sebagai preview

Jika semua ruas kanan nol, sistem disebut homogen. Daftar nol selalu merupakan solusi. Maka untuk $n\gt m$, karena $r\le m\lt n$, terdapat minimal satu variabel bebas dan tak berhingga solusi.

Untuk sistem nonhomogen dengan $n\gt m$, jumlah variabel bebas minimal satu **jika konsisten**. Jika tidak konsisten, tidak ada solusi sama sekali.

Struktur himpunan solusi homogen akan dikaji lebih dalam pada bagian selanjutnya.

## 6. Eliminasi Gauss–Jordan, RREF, dan bukti keunikannya

Eliminasi maju menghasilkan REF. Untuk memperoleh bentuk eselon baris tereduksi (*reduced row echelon form*, RREF), kita menambahkan dua syarat:

1. setiap pivot bernilai 1;
2. pivot adalah satu-satunya entri tak nol dalam kolomnya.

Prosedur Gauss–Jordan menormalkan pivot lalu membersihkan entri di atasnya, lazimnya dari pivot terbawah ke pivot teratas. Penamaan Jordan dikaitkan dengan Wilhelm Jordan, geodesis Jerman; jangan tertukar dengan Camille Jordan dalam teori bentuk kanonik matriks.

Jika REF memuat pivot pada kolom ruas kanan, normalisasi dan pembersihan juga diterapkan pada kolom tersebut untuk membentuk RREF augmented. Sistem itu tetap inkonsisten.

### Contoh persegi panjang

Mulai dari REF:

```math
\left[\begin{array}{rrrr|r}
2&0&4&1&8\\
0&0&3&-6&9
\end{array}\right].
```

Kalikan baris 1 dengan $1/2$ dan baris 2 dengan $1/3$:

```math
\left[\begin{array}{rrrr|r}
1&0&2&1/2&4\\
0&0&1&-2&3
\end{array}\right].
```

Bersihkan entri di atas pivot kedua: $R_1\leftarrow R_1-2R_2$.

```math
\left[\begin{array}{rrrr|r}
1&0&0&9/2&-2\\
0&0&1&-2&3
\end{array}\right].
```

Pivot pada kolom 1 dan 3. Kolom 2 seluruhnya nol, dan kolom 4 masih mempunyai entri tak nol. Ini benar-benar RREF, walaupun bagian koefisiennya bukan identitas.

Solusi langsung terbaca:

```math
x_1=-2-\frac92x_4,\qquad
x_3=3+2x_4,\qquad
x_2,x_4\ \text{bebas}.
```

Bagian koefisien RREF menjadi identitas tepat pada matriks koefisien persegi berukuran $n\times n$ dengan $n$ pivot. Dalam kasus persegi panjang atau rank kurang dari penuh, mengharapkan identitas tidak tepat.

### Algoritma menghasilkan RREF

Setelah REF diperoleh, skala baris pivot agar pivot bernilai 1. Untuk setiap pivot dari paling bawah ke paling atas, kurangi kelipatan baris pivot dari setiap baris di atas supaya kolom itu bersih.

Mengapa tidak merusak pivot lain? Baris pivot memiliki semua entri sebelum pivot nol. Ketika membersihkan kolom dari kanan ke kiri, baris pivot yang dipakai telah memiliki nol pada semua kolom pivot di kanannya, karena kolom-kolom itu telah dibersihkan. Jadi pembersihan berikutnya mempertahankan pembersihan sebelumnya.

Proses berhingga ini menghasilkan RREF melalui operasi elementer.

### Mengapa RREF unik?

Ini penguatan teori di luar pembahasan algoritmik sumber utama. Kita menggunakan konsep awal kombinasi baris.

Sebuah kombinasi linear dari baris adalah jumlah berhingga kelipatan real baris-baris. Himpunan semua kombinasi baris suatu matriks disebut ruang baris (*row space*), sementara kita hanya membutuhkan makna himpunannya; teori subruang menyusul.

Operasi elementer tidak mengubah himpunan ini. Setiap baris baru adalah kombinasi baris lama. Karena operasi dapat dibalik, setiap baris lama juga kombinasi baris baru. Maka himpunannya sama.

**Langkah 1: posisi pivot ditentukan oleh ruang baris.**

Misalkan $B$ RREF dengan baris tak nol $b_1,\ldots,b_r$ dan posisi pivot $p_1\lt \cdots\lt p_r$. Untuk sebuah kombinasi tak nol $\alpha_1b_1+\cdots+\alpha_rb_r$, ambil indeks terkecil $i$ dengan $\alpha_i\ne0$.

Karena baris-baris sesudah $b_i$ memiliki pivot lebih ke kanan, semua komponennya sampai kolom $p_i$ nol. Baris $b_i$ memiliki komponen pertama tak nol 1 pada kolom $p_i$. Maka posisi komponen tak nol pertama dari kombinasi adalah $p_i$.

Sebaliknya setiap posisi $p_i$ terjadi sebagai posisi komponen pertama tak nol dari baris $b_i$ sendiri. Jadi himpunan posisi awal semua vektor tak nol dalam ruang baris persis $\{p_1,\ldots,p_r\}$.

Dengan demikian setiap dua RREF dari matriks asal yang sama memiliki posisi pivot sama, sebab ruang baris keduanya sama.

**Langkah 2: isi setiap baris pivot juga ditentukan.**

Misalkan $B,C$ kedua RREF dengan ruang baris sama. Pasangkan baris tak nol $b_i,c_i$ yang memiliki pivot pada kolom sama $p_i$. Di semua kolom pivot, kedua baris mempunyai pola yang sama: 1 pada $p_i$ dan 0 pada pivot lain.

Selisih $b_i-c_i$ berada dalam ruang baris yang sama, tetapi memiliki nol pada semua kolom pivot. Jika selisih ini bukan nol, menurut langkah 1 komponen tak nol pertamanya harus berada di salah satu kolom pivot. Kontradiksi.

Maka $b_i=c_i$ untuk semua $i$. Jumlah baris nol juga sama karena ukuran matriks tidak berubah. Jadi $B=C$.

**Kesimpulan:** setiap matriks real mempunyai tepat satu RREF. REF biasa belum tentu unik. Dua strategi eliminasi dapat memberi REF berbeda tetapi RREF yang sama.

### Konsekuensi untuk jumlah pivot

Saat REF dinormalkan dan dibersihkan menjadi RREF, posisi pivot tetap. Karena semua strategi menghasilkan RREF unik, jumlah pivot juga tidak bergantung pada strategi operasi baris.

Untuk matriks koefisien, lakukan pengolahan pada kolom koefisien. Bila bekerja dengan augmented, pivot tambahan pada kolom kanan hanya menyatakan inkonsistensi, tidak dihitung ke rank koefisien.

### Kapan memilih metode mana?

Eliminasi Gauss diikuti substitusi balik biasanya memerlukan lebih sedikit operasi daripada membersihkan seluruh bagian atas. Gauss–Jordan memberi representasi yang langsung dapat dibaca, memudahkan perbandingan sistem, dan kelak berguna untuk menghitung invers, basis, serta hubungan antarvariabel.

Keduanya mengandalkan tiga operasi elementer yang sama. Mereka bukan metode berbeda dalam hal himpunan solusi.

## Ringkasan kerja

1. Pastikan domain dan tulis seluruh syarat model.
2. Bentuk matriks koefisien dan augmented dengan urutan variabel tetap.
3. Jalankan eliminasi dengan pivot tak nol; tukar baris atau lewati kolom jika diperlukan.
4. Periksa kontradiksi $0=c$, bukan hanya jumlah baris nol.
5. Tentukan kolom pivot dan bebas; berikan semua solusi melalui substitusi balik atau RREF.
6. Verifikasi solusi pada persamaan asli, dan jika ada parameter, periksa domain dan kelengkapan keluarga solusi.

## Latihan bertahap

### A. Sistem, geometri dan domain

1. Apakah $2x-3y=5$, $xy=1$, dan $x^2+y=2$ masing-masing linear dalam $x,y$? Jelaskan.
2. Tentukan himpunan solusi dari $0x+0y=0$ dan dari $0x+0y=4$.
3. Tentukan solusi real $x+y=5,\ x-y=1$ dan interpretasi geometris.
4. Tentukan solusi real $2x+3y=7,\ 4x+6y=14$.
5. Tentukan solusi real $x-2y=1,\ 2x-4y=3$.
6. Tentukan solusi $x+y=3,\ 2x+2y=6,\ x-y=1$. Apakah jumlah persamaan yang lebih banyak menjamin inkonsistensi?
7. Tentukan irisan bidang $x+z=4$ dan $y-z=1$ dalam $\mathbb R^3$.
8. Tambahkan persamaan $x+y=5$ ke sistem soal 7. Apa yang terjadi?
9. Jika dua solusi berbeda $p=(1,2)$ dan $q=(3,0)$ memenuhi suatu sistem linear, buktikan $(2,1)$ dan $(5,-2)$ juga solusi.
10. Suatu model jumlah barang terdiri dari dua jenis dengan harga 2 dan 5 unit. Ada 8 barang dan harga total 25 unit. Tentukan jumlah masing-masing barang. Apakah solusi real memenuhi syarat integer nonnegatif?
11. Temukan semua solusi bilangan bulat dari $3x-5y=1$.
12. Susun persamaan bidang yang melalui $(2,0,0),(0,3,0),(0,0,6)$.

### B. Operasi elementer dan augmented

13. Jelaskan alasan pertukaran dua baris tidak mengubah himpunan solusi.
14. Buktikan operasi $R_2\leftarrow R_2-5R_1$ dapat dibalik.
15. Beri contoh konkret bahwa penggantian $R_1\leftarrow0R_1$ dapat menambah solusi.
16. Dari persamaan $x+y=2$ dan $x-y=0$, hanya pertahankan penjumlahannya $2x=2$. Jelaskan apa yang salah.
17. Bentuk matriks augmented dari $3x_1-x_2+2x_4=7,\ x_2+4x_3-x_4=-1$. Nyatakan ukuran matriks koefisien dan augmented.
18. Restorasi sistem dari matriks augmented

```math
\left[\begin{array}{rrr|r}
2&0&-1&4\\
0&3&2&-3
\end{array}\right].
```

19. Lakukan $R_2\leftarrow R_2-3R_1$ pada matriks augmented

```math
\left[\begin{array}{rr|r}
1&2&3\\
3&7&11
\end{array}\right].
```

20. Lakukan pertukaran baris 1 dan 3, kemudian kalikan baris 2 dengan -1:

```math
\left[\begin{array}{rr|r}
1&2&3\\
0&-2&4\\
3&0&1
\end{array}\right].
```

21. Jelaskan mengapa ruas kanan harus ikut ditransformasi pada operasi baris.
22. Selesaikan $2x-3y=1,\ x+y=4$ dengan eliminasi maju dan verifikasi.

### C. Pivot, eselon dan substitusi balik

23. Dari matriks $\begin{bmatrix}2&1&-1\\0&0&5\\0&0&0\end{bmatrix}$, tentukan entri dan kolom pivot. Apakah REF?
24. Apakah $\begin{bmatrix}1&0\\0&0\\0&2\end{bmatrix}$ REF? Jelaskan.
25. Apakah $\begin{bmatrix}0&1&2\\1&0&3\end{bmatrix}$ REF? Jika tidak, perbaiki melalui operasi baris.
26. Berapa jumlah maksimum pivot dari matriks berukuran $5\times8$, $8\times3$, $1\times7$, $7\times1$, dan $4\times4$?
27. Tulis algoritma lisan untuk menghadapi pivot kandidat nol: kapan pertukaran dan kapan melewati kolom?
28. Selesaikan dengan substitusi balik:

```math
\left[\begin{array}{rrr|r}
2&-1&1&4\\
0&3&1&0\\
0&0&2&6
\end{array}\right].
```

29. Temukan solusi lengkap:

```math
\left[\begin{array}{rrr|r}
1&2&-1&5\\
0&1&3&2
\end{array}\right].
```

30. Temukan solusi lengkap dan identifikasi variabel bebas:

```math
\left[\begin{array}{rrrr|r}
1&-2&0&1&3\\
0&0&2&-4&0
\end{array}\right].
```

31. Selesaikan sistem yang diberikan oleh augmented berikut, menggunakan pertukaran baris jika diperlukan:

```math
\left[\begin{array}{rrr|r}
0&1&2&4\\
1&2&0&5\\
2&5&3&13
\end{array}\right].
```

32. Selesaikan dengan eliminasi kolom yang harus dilewati:

```math
\left[\begin{array}{rrrr|r}
1&2&-1&1&4\\
2&4&0&3&9\\
-1&-2&3&0&-3
\end{array}\right].
```

33. Selesaikan dengan eliminasi:

```math
\left[\begin{array}{rrr|r}
1&-2&1&0\\
2&-4&2&1\\
1&1&0&3
\end{array}\right].
```

34. Selesaikan:

```math
\left[\begin{array}{rrrr|r}
1&2&0&-1&1\\
2&4&0&-2&2\\
0&0&3&6&9
\end{array}\right].
```

35. Untuk matriks koefisien berukuran $4\times6$ dengan 3 pivot, jika sistem konsisten, berapa parameter bebas? Jelaskan apakah sistem pasti konsisten.
36. Buktikan bahwa sistem homogen dengan 6 variabel dan 4 persamaan memiliki tak berhingga solusi.

### D. Parameter serta Gauss–Jordan

37. Tentukan semua nilai $a$ sehingga $x+3y=2,\ 2x+ay=4$ memiliki satu solusi atau tak berhingga solusi.
38. Tentukan semua nilai $a$ sehingga $x+3y=2,\ 2x+ay=5$ tidak mempunyai solusi.
39. Untuk $x-y=1,\ 2x+ay=b$, klasifikasikan jumlah solusi untuk semua pasangan $(a,b)$ dan berikan solusinya.
40. Untuk augmented

```math
\left[\begin{array}{rrr|r}
1&2&1&0\\
0&1&-1&2\\
1&3&a&2
\end{array}\right],
```

tentukan nilai $a$ yang memberi solusi tak berhingga, dan parameterisasi solusinya.

41. Reduksi ke RREF:

```math
\left[\begin{array}{rr|r}
2&1&5\\
0&3&9
\end{array}\right].
```

42. Reduksi ke RREF:

```math
\left[\begin{array}{rrr|r}
1&-1&2&4\\
0&0&3&6
\end{array}\right].
```

43. Reduksi ke RREF dan jelaskan interpretasi pivot di ruas kanan:

```math
\left[\begin{array}{rr|r}
1&2&3\\
0&0&2
\end{array}\right].
```

44. Apakah matriks $\begin{bmatrix}1&0&2\\0&1&3\end{bmatrix}$ RREF? Apakah bentuknya matriks identitas?
45. Apakah $\begin{bmatrix}1&2&0\\0&0&3\end{bmatrix}$ RREF? Bagaimana mengubahnya?
46. Apakah $\begin{bmatrix}1&2\\0&1\end{bmatrix}$ RREF? Bagaimana mengubahnya?
47. Berikan dua REF berbeda yang ekuivalen baris, tetapi memiliki RREF sama.
48. Buktikan setiap kombinasi linear baris baru setelah operasi elementer merupakan kombinasi baris lama, dan sebaliknya.
49. Buktikan bahwa posisi pivot RREF ditentukan oleh himpunan kombinasi barisnya.
50. Misalkan dua RREF ekuivalen baris dan mempunyai posisi pivot yang sama. Buktikan bahwa baris-baris tak nol pada kedua matriks itu sama.
51. Reduksi dua matriks berikut dan periksa hasil RREF-nya sama atau berbeda:

```math
A=\begin{bmatrix}1&2&1\\0&1&3\end{bmatrix},
\quad
B=\begin{bmatrix}2&5&5\\1&3&4\end{bmatrix}.
```

52. Jelaskan mengapa adanya RREF yang unik membuktikan jumlah pivot REF juga unik untuk matriks tetap.

## Pembahasan latihan

### A. Sistem, geometri dan domain

1. Hanya $2x-3y=5$ linear. Perkalian $xy$ dan kuadrat $x^2$ membuat bentuk tidak sesuai kombinasi koefisien konstan kali variabel.

2. Untuk $0=0$, semua pasangan real solusi. Untuk $0=4$, tidak ada solusi.

3. Jumlahkan kedua persamaan: $2x=6$, jadi $x=3,y=2$. Dua garis berpotongan di $(3,2)$.

4. Persamaan kedua dua kali pertama. Set $y=t$; $x=(7-3t)/2$. Kedua garis sama.

5. Kurangi dua kali persamaan pertama dari kedua. Diperoleh $0=1$, sehingga dua garis sejajar berbeda dan sistem inkonsisten.

6. Persamaan kedua dua kali pertama. Pertama dan ketiga memberi $x=2,y=1$, yang juga memenuhi kedua. Lebih banyak persamaan tidak menjamin inkonsistensi.

7. Set $z=t$, maka $(x,y,z)=(4-t,1+t,t)$, garis.

8. Untuk setiap solusi soal 7, jumlah $x+y=5$. Persamaan tambahan redundan, sehingga himpunan solusi sama.

9. $(2,1)=(p+q)/2$ dan $(5,-2)=-p+2q$. Kedua kombinasi memiliki jumlah koefisien 1. Maka setiap persamaan linear mempunyai ruas kiri sebesar kombinasi ruas kanan dengan jumlah koefisien 1, sehingga hasil sama dengan ruas kanan asli.

10. Jika $p+q=8$ dan $2p+5q=25$, substitusi memberi $16+3q=25$, sehingga $q=3,p=5$. Bilangan bulat nonnegatif.

11. $3x=1+5y$. Modulo 3, $2y\equiv-1\equiv2$, sehingga $y\equiv1\pmod3$. Tulis $y=1+3k$. Maka $x=2+5k$, $k\in\mathbb Z$.

12. Tulis $Ax+By+Cz=D$; syarat $2A=3B=6C=D$. Pilih $D=6$, memberi bidang $3x+2y+z=6$.

### B. Operasi elementer dan augmented

13. Himpunan solusi merupakan daftar yang memenuhi semua baris. Mengganti urutan tidak mengubah persyaratan. Pertukaran yang sama mengembalikan baris awal.

14. Operasi invers adalah $R_2\leftarrow R_2+5R_1$. Baris 1 tetap selama kedua operasi, sehingga baris 2 kembali persis ke asal.

15. Sistem tunggal $x=2$ mempunyai satu solusi. Kalikan seluruh persamaan dengan nol menghasilkan $0=0$, yang mempunyai semua bilangan real sebagai solusi.

16. Dua persamaan awal memaksa $x=y=1$. Persamaan hasil penjumlahan saja memaksa $x=1$ tetapi membiarkan $y$ sembarang. Penghapusan persamaan sumber kehilangan informasi.

17. Matriksnya

```math
\left[\begin{array}{rrrr|r}
3&-1&0&2&7\\
0&1&4&-1&-1
\end{array}\right].
```

Ukuran koefisien $2\times4$, augmented $2\times5$.

18. $2x_1-x_3=4$ dan $3x_2+2x_3=-3$.

19. Baris kedua baru $(0,1\mid2)$; baris pertama tetap $(1,2\mid3)$.

20. Hasilnya

```math
\left[\begin{array}{rr|r}
3&0&1\\
0&2&-4\\
1&2&3
\end{array}\right].
```

21. Operasi baris adalah operasi pada kesamaan. Misalnya jika persamaan $x=4$ dikali 2, hasil ekuivalen $2x=8$, bukan $2x=4$. Ruas kanan harus ikut berubah.

22. Tukar jika ingin menggunakan pivot 1. Dari $2x-3y=1$ dan $2(x+y)=8$, selisihnya $5y=7$. Jadi $y=7/5$, $x=13/5$. Verifikasi $26/5-21/5=1$ dan $(13+7)/5=4$.

### C. Pivot, eselon dan substitusi balik

23. REF. Pivot adalah 2 di kolom 1 dan 5 di kolom 3.

24. Bukan REF karena baris nol berada sebelum baris tak nol. Tukar baris 2 dan 3 untuk mendapat REF.

25. Bukan REF: pivot baris kedua lebih kiri daripada pivot baris pertama. Tukar kedua baris, hasil $\begin{bmatrix}1&0&3\\0&1&2\end{bmatrix}$.

26. Maksimum masing-masing 5,3,1,1,4, yaitu minimum dari kedua ukuran.

27. Cari kandidat tak nol di kolom aktif pada baris aktif dan semua baris di bawahnya. Jika ada, tukar ke baris aktif. Jika tidak ada, lewati kolom tetapi pertahankan baris aktif.

28. Baris 3 memberi $x_3=3$, baris 2 memberi $x_2=-1$. Baris 1 $2x_1+1+3=4$, maka $x_1=0$.

29. Set $x_3=t$. Baris 2 memberi $x_2=2-3t$. Baris 1 memberi $x_1=5-2(2-3t)+t=1+7t$. Solusi $(1+7t,2-3t,t)$.

30. Pivot kolom 1 dan 3. Set $x_2=s,x_4=t$. Baris 2 memberi $x_3=2t$. Baris 1 memberi $x_1=3+2s-t$.

31. Tukar baris 1 dan 2. Kurangi dua kali baris 1 baru dari baris 3, kemudian kurangi baris 2:

```math
\left[\begin{array}{rrr|r}
1&2&0&5\\
0&1&2&4\\
0&0&1&-1
\end{array}\right].
```

Diperoleh $x_3=-1,x_2=6,x_1=-7$.

32. Kurangi dua kali baris 1 dari baris 2; tambah baris 1 pada baris 3:

```math
\left[\begin{array}{rrrr|r}
1&2&-1&1&4\\
0&0&2&1&1\\
0&0&2&1&1
\end{array}\right].
```

Kurangi baris 2 dari baris 3 sehingga nol. Pivot kolom 1 dan 3; set $x_2=s,x_4=t$. Dari baris 2 $x_3=(1-t)/2$. Baris 1 memberi $x_1=9/2-2s-3t/2$.

33. Kurangi dua kali baris 1 dari baris 2, menghasilkan baris $[0,0,0\mid1]$. Sistem inkonsisten.

34. Kurangi dua kali baris 1 dari baris 2, lalu tempatkan baris nol paling bawah. Pivot kolom 1 dan 3. Set $x_2=s,x_4=t$. Baris kedua yang tak nol memberi $x_3=3-2t$, baris pertama $x_1=1-2s+t$. Jadi $(1-2s+t,s,3-2t,t)$.

35. Jumlah parameter bebas $6-3=3$ jika konsisten. Sistem tidak pasti konsisten, karena baris nonpivot dapat menjadi $0=c$ dengan $c\ne0$ pada augmented.

36. Jumlah pivot paling banyak 4. Dari 6 variabel, minimal 2 bebas. Karena sistem homogen selalu konsisten, setiap pilihan parameter bebas menghasilkan solusi; terdapat tak berhingga pilihan.

### D. Parameter dan Gauss–Jordan

37. Kurangi dua kali persamaan pertama dari kedua: $(a-6)y=0$. Jika $a\ne6$, $y=0,x=2$. Jika $a=6$, set $y=t,x=2-3t$.

38. Eliminasi memberi $(a-6)y=1$. Hanya $a=6$ menghasilkan kontradiksi, sedangkan lainnya memberi satu solusi.

39. Eliminasi memberi $(a+2)y=b-2$. Jika $a\ne-2$, $y=(b-2)/(a+2)$ dan $x=1+y$. Jika $a=-2,b=2$, $y=t,x=1+t$. Jika $a=-2,b\ne2$, tidak ada solusi.

40. Lakukan $R_3\leftarrow R_3-R_1$, lalu $R_3\leftarrow R_3-R_2$. Baris ketiga menjadi $(0,0,a\mid0)$. Jika $a=0$, $x_3=t$, $x_2=2+t$, $x_1=-2(2+t)-t=-4-3t$. Jika $a\ne0$, $x_3=0$ dan sistem unik.

41. Kalikan baris 1 dengan $1/2$, baris 2 dengan $1/3$, lalu bersihkan entri di atas pivot kolom 2. RREF

```math
\left[\begin{array}{rr|r}
1&0&1\\
0&1&3
\end{array}\right].
```

42. Kalikan baris 2 dengan $1/3$. Kurangi dua kali baris 2 baru dari baris 1. RREF

```math
\left[\begin{array}{rrr|r}
1&-1&0&0\\
0&0&1&2
\end{array}\right].
```

43. Normalkan baris terakhir menjadi $[0,0\mid1]$. Kurangi tiga kali baris terakhir dari pertama:

```math
\left[\begin{array}{rr|r}
1&2&0\\
0&0&1
\end{array}\right].
```

Pivot pada kolom terakhir menyatakan $0=1$, bukan variabel tambahan. Tidak ada solusi.

44. Ya, kedua pivot adalah 1 dan bersih pada kolomnya. Tidak, matriks berukuran $2\times3$ bukan matriks identitas persegi.

45. Belum RREF karena pivot kedua 3. Kalikan baris kedua dengan $1/3$. Hasil $\begin{bmatrix}1&2&0\\0&0&1\end{bmatrix}$.

46. Belum RREF karena di atas pivot kolom 2 terdapat angka 2. Kurangi dua kali baris 2 dari baris 1. Hasil identitas $2\times2$.

47. $\begin{bmatrix}2&4\\0&0\end{bmatrix}$ dan $\begin{bmatrix}3&6\\0&0\end{bmatrix}$ adalah dua REF, ekuivalen melalui skala baris tak nol. RREF keduanya $\begin{bmatrix}1&2\\0&0\end{bmatrix}$.

48. Setiap baris baru setelah satu operasi pertukaran, skala atau penggantian adalah kombinasi baris lama. Kombinasi dari kombinasi juga kombinasi baris lama, sehingga ada inklusi pertama. Operasi memiliki invers elementer, sehingga argumen yang sama memberi inklusi sebaliknya. Ulangi untuk setiap operasi.

49. Ambil RREF dengan pivot $p_1\lt \cdots\lt p_r$ pada baris tak nol. Dalam kombinasi tak nol, ambil baris terawal dengan pengali tak nol. Baris itu memiliki entri pertama tak nol pada pivotnya; semua baris yang lebih bawah nol pada posisi ini dan posisi sebelumnya. Jadi posisi awal kombinasi adalah pivot baris terawal tersebut. Setiap pivot juga muncul sebagai posisi awal satu baris itu sendiri. Himpunan posisi awal kombinasi tak nol sama dengan himpunan posisi pivot.

50. Selisih baris bersesuaian memiliki nol pada semua kolom pivot karena kedua RREF memiliki pola unit yang sama pada kolom-kolom tersebut. Selisih juga berada dalam ruang baris yang sama. Jika selisih tak nol, posisi awalnya harus salah satu pivot menurut soal sebelumnya, mustahil. Jadi setiap baris bersesuaian sama.

51. Untuk $A$, kurangi dua kali baris 2 dari baris 1, memperoleh

```math
R=\begin{bmatrix}1&0&-5\\0&1&3\end{bmatrix}.
```

Untuk $B$, tukar baris 1 dan 2, lalu kurangi dua kali baris pertama dari kedua. Hasil $(1,3,4)$ dan $(0,-1,-3)$. Kalikan baris kedua dengan -1, lalu kurangi tiga kali baris kedua dari pertama. Diperoleh $R$ yang sama.

52. Mengubah REF menjadi RREF dengan normalisasi dan pembersihan atas tidak mengubah lokasi pivot. Karena RREF dari matriks tetap unik, semua REF yang dapat dicapai mempunyai jumlah pivot sama.

## Evaluasi mandiri

Maksimum 40 poin (masing-masing 4), target 32. Tuliskan operasi baris, periksa domain, dan tunjukkan argumentasi. Untuk soal bukti, nilai penuh membutuhkan dua arah apabila pernyataannya ekuivalensi.

1. Klasifikasikan sistem $2x+y-z=2,\ 4x+2y-2z=4,\ x-y+z=1$ serta jelaskan interpretasi geometrisnya.
2. Cari persamaan bidang melalui tiga titik tidak segaris $(3,0,0)$, $(0,4,0)$, $(0,0,6)$; jelaskan mengapa memilih kelipatan koefisien baru tidak menghasilkan bidang berbeda.
3. Buktikan ketiga operasi elementer mempertahankan tepat himpunan solusi, termasuk kondisi nonzero scaling dan indeks berbeda.
4. Selesaikan melalui eliminasi maju

```math
\left[\begin{array}{rrrr|r}
0&0&1&2&3\\
1&-1&2&1&5\\
2&-2&1&3&4
\end{array}\right].
```

5. Untuk sistem

```math
\left[\begin{array}{rrr|r}
1&1&2&4\\
0&1&-1&1\\
2&3&a&b
\end{array}\right],
```

klasifikasikan semua pasangan $(a,b)$ dan berikan solusi pada kasus tak berhingga.

6. Buktikan bahwa setiap sistem konsisten dengan $m\lt n$ memiliki tak berhingga solusi, tetapi syarat konsisten tidak dapat dihilangkan; berikan contoh.
7. Reduksi ke RREF dan tentukan solusi

```math
\left[\begin{array}{rrrr|r}
2&1&0&-2&6\\
0&0&3&6&9
\end{array}\right].
```

8. Sebuah matriks koefisien $3\times7$ dengan 2 pivot memiliki berapa variabel bebas? Bagaimana jika augmented mempunyai satu pivot tambahan dalam kolom terakhir? Jelaskan.
9. Buktikan RREF unik dengan konsep himpunan kombinasi baris, dan jelaskan peran kolom pivot dalam pembuktian.
10. Dua REF dari matriks asal memiliki entri yang berbeda. Apakah rank eliminasi dapat berbeda? Jelaskan mengapa dan berikan contoh bahwa REF mungkin berbeda tanpa perubahan rank.

## Pembahasan evaluasi

1. Persamaan kedua redundan. Jumlahkan persamaan pertama dan ketiga untuk memperoleh $3x=3$, sehingga $x=1$. Dari yang ketiga, $z=y$. Solusi $(1,t,t)$ untuk $t$ real. Tak berhingga, merupakan garis irisan kedua bidang independen.

2. Dari $Ax+By+Cz=D$ diperoleh $3A=4B=6C=D$. Pilih $D=12$, sehingga $A=4,B=3,C=2$ dan bidang $4x+3y+2z=12$. Mengalikan seluruh kesamaan dengan skalar bukan nol mempertahankan semua titik solusi.

3. Pertukaran urutan memiliki invers pertukaran yang sama. Skala $c$ bukan nol memiliki invers skala $1/c$; skala nol tidak dapat dibalik. Penggantian $R_i+cR_j$ dengan $i\ne j$ dibalik dengan $R_i-cR_j$, karena baris sumber tetap. Masing-masing langkah menjaga implikasi dua arah, sehingga solusi tepat sama.

4. Tukar baris 1 dengan 2. Kurangi dua kali baris 1 baru dari baris 3:

```math
\left[\begin{array}{rrrr|r}
1&-1&2&1&5\\
0&0&1&2&3\\
0&0&-3&1&-6
\end{array}\right].
```

Lewati kolom 2; tambah tiga kali baris 2 ke baris 3, memperoleh $7x_4=3$ sehingga $x_4=3/7$. Baris 2 memberi $x_3=15/7$. Baris 1 memberi $x_1-x_2=5-30/7-3/7=2/7$. Solusi $(t+2/7,t,15/7,3/7)$.

5. Kurangi dua kali baris 1 dari baris 3 lalu kurangi baris 2. Baris terakhir menjadi $(0,0,a-3\mid b-9)$. Jika $a\ne3$, $x_3=(b-9)/(a-3)$, $x_2=1+x_3$, $x_1=3-3x_3$. Jika $a=3,b=9$, set $x_3=t$, solusi $(3-3t,1+t,t)$. Jika $a=3,b\ne9$, sistem inkonsisten.

6. Jumlah pivot koefisien $r\le m\lt n$, sehingga ada kolom nonpivot. Pada sistem konsisten, setiap nilai parameter bebas menentukan tepat satu penyelesaian pivot melalui substitusi balik; dengan mengubah parameter bebas, muncul tak berhingga solusi. Kontracontoh tanpa konsistensi: $x+y+z=1$, $x+y+z=2$.

7. Skala baris 1 dengan $1/2$, baris 2 dengan $1/3$. Sudah RREF:

```math
\left[\begin{array}{rrrr|r}
1&1/2&0&-1&3\\
0&0&1&2&3
\end{array}\right].
```

Set $x_2=s,x_4=t$, memberi $(3-s/2+t,s,3-2t,t)$.

8. Terdapat $7-2=5$ kolom bebas pada koefisien. Namun jika augmented memiliki pivot tambahan pada kolom ruas kanan, ada baris kontradiksi dan tidak ada solusi, sehingga tidak terdapat keluarga solusi parametrik.

9. Operasi baris memiliki invers, sehingga mempertahankan himpunan semua kombinasi baris. Pada RREF, posisi entri awal kombinasi tak nol adalah pivot dari baris terawal yang berpengali tak nol. Ini menentukan himpunan posisi pivot hanya dari ruang baris. Dua RREF ekuivalen memiliki posisi pivot sama. Selisih dua baris bersesuaian berada dalam ruang baris dan nol pada semua kolom pivot. Jika ia tak nol, posisi awalnya harus sebuah pivot, kontradiksi. Maka baris sama, termasuk jumlah baris nol. RREF unik.

10. Tidak. Setiap REF dapat diubah menjadi RREF dengan mempertahankan pivot, sehingga jumlah pivot ditentukan oleh RREF unik. Contoh $\begin{bmatrix}1&2\\0&3\end{bmatrix}$ dan $\begin{bmatrix}3&6\\0&3\end{bmatrix}$ adalah REF berbeda yang ekuivalen baris dan masing-masing memiliki dua pivot; RREF keduanya identitas.

### Remediasi

- Soal 1–3: ulangi ekuivalensi, arti irisan, dan skala persamaan.
- Soal 4–5: ulangi pivot nol, kolom yang dilewati, dan pemeriksaan koefisien parameter sebelum pembagian.
- Soal 6–8: ulangi perbedaan pivot koefisien, pivot ruas kanan, konsistensi, dan variabel bebas.
- Soal 9–10: bedakan langkah algoritmik yang tidak unik dengan hasil RREF yang unik.

## Kredit sumber dan alasan penguatan

R5a Philip Korman, *Lectures on Linear Algebra and its Applications*, catatan bertanggal 15 Agustus 2023, Bab 1 §1.1 hlm. cetak 1–8 (persamaan linear dan interpretasi geometris, operasi ekuivalen, eliminasi maju, model bidang dan batas integer), §1.2 hlm. 8–14 (matriks augmented, pivot, pertukaran, kolom bebas, REF dan substitusi balik), §1.2.1 hlm. 14–18 (eliminasi lengkap dan rumpun latihan). Edisi sumber yang tersedia memiliki halaman PDF 7–24 untuk cakupan ini.

Penjelasan dan semua soal baru disusun ulang, dengan penguatan pembuktian operasional, terminasi dan invariansi rank melalui keunikan RREF. Pada contoh soal parameter hlm. 18 sumber, keterangan akhir menyatakan variabel kedua bebas meskipun rumusnya mengikuti variabel ketiga; dalam pengajaran kita selalu menentukan variabel bebas dari kolom koefisien tanpa pivot, bukan mengikuti label yang bertentangan dengan rumus. Pernyataan hlm. 15 mengenai diagonal bernilai satu pada eliminasi lengkap berlaku untuk bagian koefisien persegi full rank, bukan RREF sembarang.

Cakupan naskah LA01.01–LA01.06. Struktur vektor, span, ruang solusi homogen/nonhomogen dan independensi linear merupakan lanjutan. Konsep dasar garis, persamaan, substitusi, dan aritmetika dari Basic Math diasumsikan; fokus naskah ini ialah struktur dan bukti baru untuk ukuran sistem sembarang.
