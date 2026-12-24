# Bab 4.1 B — Basis, ruang nol, ruang kolom, dan rank

## Dari daftar vektor menuju struktur ruang

Pada bagian sebelumnya, kita mempelajari subruang, bentangan linear, bebas linear, basis, dan dimensi. Sekarang kita ingin menggunakan konsep-konsep tersebut untuk membaca informasi yang tersimpan dalam satu matriks.

Matriks $A$ berukuran $m\times n$ menerima vektor $x\in\mathbb R^n$ dan menghasilkan $Ax\in\mathbb R^m$. Berapa arah masukan yang hilang? Berapa arah keluaran yang dapat dicapai? Apakah suatu keluaran menentukan masukannya secara tunggal?

Pertanyaan itu dapat dijawab oleh aljabar linear tanpa harus mencoba semua vektor.

## 1. Memperluas dan mereduksi basis (LA04.08)

Ingat bahwa basis suatu subruang $H\subseteq\mathbb R^n$ adalah daftar vektor bebas linear yang membentang seluruh $H$. **Basis** berasal dari Yunani *basis*, yang berarti langkah atau landasan. Ia bukan sekadar kumpulan vektor yang mudah ditulis. Ia harus cukup banyak untuk menghasilkan semua vektor dalam ruang, tetapi tidak boleh mempunyai anggota yang berlebihan.

Pada ruang berdimensi hingga, dua cara membangun basis sangat berguna:

- Memulai dari daftar bebas linear, kemudian menambah vektor yang diperlukan.
- Memulai dari daftar yang membentang ruang, kemudian menyingkirkan vektor yang berlebihan.

Kita akan membuktikan mengapa proses-proses itu bekerja.

### Menambah satu vektor tanpa kehilangan kebebasan

Misalkan $v_1,\ldots,v_k$ bebas linear. Ambil $w$ yang tidak berada pada $\operatorname{span}\{v_1,\ldots,v_k\}$. Kita ingin membuktikan daftar baru $v_1,\ldots,v_k,w$ masih bebas linear.

Andaikan

```math
c_1v_1+\cdots+c_kv_k+dw=0.
```

Jika $d\ne0$, kita dapat menyelesaikan persamaan tersebut untuk $w$.

```math
w=-\frac{c_1}{d}v_1-\cdots-\frac{c_k}{d}v_k.
```

Ruas kanan terletak dalam bentangan daftar lama. Ini bertentangan dengan pemilihan $w$. Maka $d=0$. Karena daftar lama bebas linear, semua $c_i=0$. Jadi daftar baru bebas linear.

Kesimpulan ini memberi kriteria sederhana: vektor di luar bentangan menambah satu arah bebas; vektor di dalam bentangan tidak menambah arah bebas.

### Perluasan basis

Misalkan $H$ subruang berdimensi $p$. Kita punya daftar bebas linear $v_1,\ldots,v_k$ dalam $H$. Jika daftar itu belum membentang $H$, ambil vektor $w\in H$ di luar bentangannya. Berdasarkan bukti di atas, tambahkan $w$ tanpa kehilangan kebebasan.

Teruskan sampai seluruh $H$ terbentang. Proses berhenti karena tidak ada daftar bebas linear dengan lebih dari $p$ anggota di $H$. Jika kita belum mengetahui dimensi $H$, batas $n$ dari lingkungan $\mathbb R^n$ sudah cukup untuk menunjukkan proses berhenti.

Daftar akhir merupakan basis. Jadi setiap daftar bebas linear dalam ruang berdimensi hingga dapat **diperluas** menjadi basis ruang itu.

Contoh: dalam $\mathbb R^3$, ambil $v=(1,2,0)^T$. Vektor $e_2=(0,1,0)^T$ tidak merupakan kelipatan $v$. Jadi $\{v,e_2\}$ bebas linear. Kedua vektor terletak pada bidang $x_3=0$, sehingga $e_3=(0,0,1)^T$ berada di luar bentangan mereka.

Hasil akhirnya ialah basis

```math
B=\{(1,2,0)^T,(0,1,0)^T,(0,0,1)^T\}.
```

Pilihan itu bukan satu-satunya. Kita dapat menambahkan vektor lain yang memenuhi syarat keluar dari bentangan.

### Reduksi daftar pembentang

Misalkan daftar $v_1,\ldots,v_k$ membentang $H$, tetapi tidak bebas linear. Sebab itu ada relasi bukan trivial

```math
c_1v_1+\cdots+c_kv_k=0,
```

dengan sedikitnya satu koefisien $c_j\ne0$. Selesaikan untuk $v_j$:

```math
v_j=-\sum_{i\ne j}\frac{c_i}{c_j}v_i.
```

Vektor $v_j$ dapat dibuat dari anggota lain. Jika dihapus, bentangan tidak berubah. Ulangi penghapusan sampai daftar bebas linear. Karena jumlah awal berhingga, prosedur selesai. Hasilnya masih membentang $H$, sehingga merupakan basis.

Contoh: daftar

```math
v_1=(1,0,2)^T,\quad v_2=(0,1,-1)^T,\quad v_3=(2,-3,7)^T
```

memenuhi $v_3=2v_1-3v_2$. Dua vektor pertama bebas linear karena dua komponen awalnya berbeda secara bebas. Jadi daftar $\{v_1,v_2\}$ merupakan basis dari bentangan ketiganya. Menghapus $v_3$ tidak membuat ruang mengecil.

### Kriteria jumlah anggota sama dengan dimensi

Jika $\dim H=p$, maka untuk daftar berisi tepat $p$ vektor dalam $H$:

- Jika bebas linear, daftar itu basis.
- Jika membentang $H$, daftar itu basis.

Untuk pernyataan pertama, jika daftar bebas itu tidak membentang $H$, kita dapat menambah satu vektor bebas. Ini melahirkan $p+1$ vektor bebas, bertentangan dengan dimensi $p$.

Untuk pernyataan kedua, jika daftar pembentang tidak bebas, kita dapat mereduksinya menjadi suatu basis dengan kurang dari $p$ vektor. Ini bertentangan dengan fakta bahwa seluruh basis $H$ memiliki tepat $p$ anggota.

Dimensi adalah ukuran jumlah arah bebas, bukan jumlah vektor dalam sembarang daftar. Ruang nol $\{0\}$ memiliki basis kosong dan dimensi 0. Daftar yang hanya berisi vektor nol bukan basis karena tidak bebas linear.

Dalam $\mathbb R^2$, dua vektor bebas membentuk basis. Dalam $\mathbb R^3$, tiga vektor membentuk basis tepat ketika tidak semuanya terletak dalam satu bidang linear melalui titik asal. Syarat bebas linear tetap lebih aman daripada menebak dari gambar, terutama di ruang berdimensi lebih tinggi.

### Koordinat terhadap basis

**Koordinat** (*coordinate*, dari unsur Latin *co-* bersama dan *ordinare*, mengatur) adalah koefisien yang menyatakan suatu vektor sebagai kombinasi basis yang telah diurutkan.

Jika $B=(b_1,\ldots,b_p)$ basis dari $H$, maka setiap $v\in H$ memiliki representasi unik

```math
v=c_1b_1+\cdots+c_pb_p.
```

Kita menulis

```math
[v]_B=\begin{pmatrix}c_1\\ \vdots\\c_p\end{pmatrix}\in\mathbb R^p.
```

Vektor asli terletak di $H\subseteq\mathbb R^n$, sedangkan koordinatnya berada di $\mathbb R^p$. Kedua objek tidak harus berukuran sama. Perubahan urutan basis mengubah urutan koefisien.

Untuk menentukan koordinat, susun basis sebagai kolom matriks $M=[\,b_1\ \cdots\ b_p\,]$, lalu selesaikan $Mc=v$. Matriks diperbesar $[M\mid v]$ dapat dieliminasi seperti sistem lain. Karena basis bebas dan membentang $H$, sistem ini memiliki tepat satu solusi untuk $v\in H$.

Contoh basis bidang dalam $\mathbb R^3$:

```math
b_1=(1,2,0)^T,\qquad b_2=(0,1,3)^T.
```

Cari koordinat $v=(4,6,-6)^T$. Susun matriks diperbesar.

```math
\left(\begin{array}{cc|c}
1&0&4\\
2&1&6\\
0&3&-6
\end{array}\right)
\longrightarrow
\left(\begin{array}{cc|c}
1&0&4\\
0&1&-2\\
0&0&0
\end{array}\right).
```

Dari sini $[v]_B=(4,-2)^T$. Baris nol paling bawah menegaskan bahwa persamaan ketiga juga konsisten. Pemeriksaan langsung:

```math
4b_1-2b_2=(4,8,0)^T-(0,2,6)^T=(4,6,-6)^T.
```

Untuk mencari koordinat beberapa vektor sekaligus, letakkan mereka sebagai beberapa kolom ruas kanan. Jika $M$ memiliki $p$ kolom bebas, hasil eliminasi tiap ruas kanan memberi koordinatnya apabila konsisten. Basis subruang tidak menjamin semua vektor di lingkungan $\mathbb R^n$ dapat direpresentasikan.

**Dasar pengetahuan.** Perluasan dan reduksi basis adalah teorema berdimensi hingga dari relasi linear. Koordinat unik diperoleh dari definisi basis. Kita tidak memilih koefisien berdasarkan gambar jika ketunggalannya belum dijamin.

## 2. Ruang nol, kernel, dan arah bebas (LA04.09)

Untuk $A\in\mathbb R^{m\times n}$, definisikan

```math
N(A)=\{x\in\mathbb R^n:Ax=0\}.
```

Ruang ini disebut **ruang nol** (*null space*) atau **kernel**. Istilah *null* berasal dari Latin *nullus*, tidak ada; *kernel* berasal dari bahasa Inggris Kuno *cyrnel*, inti atau biji kecil. Makna matematisnya adalah himpunan masukan yang dipetakan ke vektor nol.

Jangan salah mengartikan kernel sebagai satu vektor nol. Kadang-kadang kernel hanya $\{0\}$, tetapi kadang-kadang ia mengandung banyak vektor bukan nol.

### Ruang nol adalah subruang

Pertama, $A0=0$, sehingga $0\in N(A)$. Jika $x,y\in N(A)$ dan $c,d\in\mathbb R$, maka

```math
A(cx+dy)=cAx+dAy=0.
```

Jadi setiap kombinasi linear $cx+dy$ juga berada dalam $N(A)$. Ketertutupan ini membuktikan bahwa $N(A)$ ialah subruang $\mathbb R^n$.

### Menemukan basis dengan variabel bebas

Ambil

```math
A=\begin{pmatrix}
1&2&-1&3\\
2&4&-1&7\\
-1&-2&0&-2
\end{pmatrix}.
```

Lakukan operasi $R_2\leftarrow R_2-2R_1$ dan $R_3\leftarrow R_3+R_1$.

```math
\begin{pmatrix}1&2&-1&3\\0&0&1&1\\0&0&-1&1\end{pmatrix}.
```

Selanjutnya $R_3\leftarrow R_3+R_2$ menghasilkan baris terakhir $(0,0,0,2)$. Ini memberi tiga pivot di kolom 1, 3, dan 4. Variabel bebas hanya $x_2$.

Dari sistem homogen yang telah direduksi, kita peroleh $x_4=0$, $x_3=0$, dan $x_1=-2x_2$. Jadi

```math
x=x_2(-2,1,0,0)^T,
\qquad N(A)=\operatorname{span}\{(-2,1,0,0)^T\}.
```

Ruang nol ini berdimensi satu. Verifikasi pada matriks awal:

```math
A(-2,1,0,0)^T=(0,0,0)^T.
```

Untuk contoh yang memiliki dua variabel bebas, gunakan

```math
B=\begin{pmatrix}1&3&-2&0\\0&0&1&4\\2&6&-3&4\end{pmatrix}.
```

Baris ketiga adalah dua kali baris pertama ditambah baris kedua. Setelah menghapus ketergantungan baris, persamaan nonnol ialah

```math
x_1+3x_2-2x_3=0,\qquad x_3+4x_4=0.
```

Ambil $x_2=s$ dan $x_4=t$. Maka $x_3=-4t$ dan $x_1=-3s-8t$.

```math
x=s(-3,1,0,0)^T+t(-8,0,-4,1)^T.
```

Basis ruang nol adalah kedua vektor arah bebas di atas. Kedua vektor bebas linear karena pada posisi 2 dan 4, komponen masing-masing membentuk vektor koordinat $(1,0)$ dan $(0,1)$.

### Bukti metode umum

Misalkan setelah reduksi baris, variabel bebas berjumlah $q$. Namai indeks bebas $j_1,\ldots,j_q$. Sistem homogen selalu konsisten karena memiliki solusi nol. Setiap pilihan parameter bebas $t_1,\ldots,t_q$ menghasilkan tepat satu pilihan variabel pivot melalui substitusi.

Untuk setiap $\ell=1,\ldots,q$, bentuk vektor $w_\ell$ dengan mengambil $t_\ell=1$ dan semua parameter lain nol, lalu menyelesaikan variabel pivot.

Setiap solusi adalah kombinasi

```math
x=t_1w_1+\cdots+t_qw_q,
```

karena perhitungan komponen pivot berlangsung linear terhadap parameter bebas. Dengan demikian, $w_1,\ldots,w_q$ membentang $N(A)$.

Untuk membuktikan bebas linear, andaikan $\sum_\ell c_\ell w_\ell=0$. Komponen pada posisi $j_\ell$ dari kombinasi itu adalah $c_\ell$, karena $w_\ell$ memiliki satu pada posisi bebasnya dan nol pada posisi bebas lain. Jadi semua $c_\ell=0$.

Inilah alasan bahwa vektor arah bebas benar-benar sebuah basis, bukan sekadar daftar yang kebetulan membentang ruang.

```math
\dim N(A)=\text{jumlah variabel bebas}.
```

Dimensi kernel sering disebut **nullitas** (*nullity*). Dengan nol variabel bebas, basis ruang nol adalah daftar kosong dan nullitas 0. Untuk matriks nol $O_{m\times n}$, setiap masukan memenuhi $Ox=0$, sehingga $N(O)=\mathbb R^n$ dan nullitas $n$.

### Himpunan solusi tak homogen

Jika $Ax=b$ konsisten dan $x_0$ salah satu solusi, maka setiap solusi lain dapat ditulis

```math
x=x_0+z,\quad z\in N(A).
```

Buktinya: $A(x-x_0)=b-b=0$. Sebaliknya, untuk setiap $z\in N(A)$, $A(x_0+z)=b+0=b$. Himpunan solusi ini adalah translasi ruang nol. Jika $b\ne0$, himpunan tersebut tidak mengandung nol dan bukan subruang.

**Dasar pengetahuan.** Basis ruang nol diperoleh dengan eliminasi sistem homogen dan bukti bebas linear melalui posisi bebas. Banyaknya parameter yang ditulis tidak cukup; kita harus memastikan parameter benar-benar independen.

## 3. Ruang kolom dan citra transformasi (LA04.10)

Untuk $A=[\,a_1\ \cdots\ a_n\,]$, definisikan ruang kolom

```math
C(A)=\operatorname{span}\{a_1,\ldots,a_n\}.
```

Karena $Ax=x_1a_1+\cdots+x_na_n$, definisi ini sama dengan

```math
C(A)=\{Ax:x\in\mathbb R^n\}\subseteq\mathbb R^m.
```

Istilah lain adalah **citra** (*image*, dari Latin *imago*, gambaran) transformasi $x\mapsto Ax$. Istilah *range* juga dipakai untuk himpunan hasil aktual. Ruang kolom adalah subruang karena bentangan selalu subruang.

Kernel berada di ruang masukan $\mathbb R^n$. Ruang kolom berada di ruang keluaran $\mathbb R^m$. Pembedaan ini harus tetap dijaga ketika ukuran matriks tidak persegi.

### Pivot menunjuk kolom asal

Misalkan

```math
A=\begin{pmatrix}
1&2&3&0\\
2&4&7&1\\
1&2&4&1
\end{pmatrix}.
```

Eliminasi menggunakan $R_2\leftarrow R_2-2R_1$ dan $R_3\leftarrow R_3-R_1$. Kemudian kurangi baris ketiga dengan baris kedua.

```math
U=\begin{pmatrix}
1&2&3&0\\
0&0&1&1\\
0&0&0&0
\end{pmatrix}.
```

Kolom pivot ialah 1 dan 3. Ini berarti basis ruang kolom $C(A)$ adalah kolom **asli** nomor 1 dan 3:

```math
C(A)=\operatorname{span}\{(1,2,1)^T,(3,7,4)^T\}.
```

Kolom asli nomor 2 adalah dua kali kolom pertama. Kolom asli nomor 4 adalah kolom ketiga dikurangi tiga kali kolom pertama. Jadi relasinya

```math
a_2=2a_1,\qquad a_4=a_3-3a_1.
```

Kedua vektor basis bebas linear. Misalnya, komponen pertama relasi $\alpha a_1+\beta a_3=0$ memberi $\alpha+3\beta=0$, komponen kedua memberi $2\alpha+7\beta=0$. Substitusi menghasilkan $\beta=0$, kemudian $\alpha=0$.

### Mengapa hubungan kolom bertahan?

Setiap operasi baris elementer dapat direpresentasikan sebagai perkalian kiri oleh matriks elementer invertibel. Rangkaian operasi memberi $U=EA$ dengan $E$ invertibel. Jika $u_j=Ea_j$ adalah kolom hasil reduksi, maka

```math
\sum_j c_j u_j=E\left(\sum_j c_j a_j\right).
```

Karena $E$ invertibel, ruas kiri sama dengan nol tepat ketika jumlah dalam kurung nol. Jadi setiap relasi linear antar-kolom pada $U$ berlaku persis pada kolom-kolom $A$, dengan koefisien sama; demikian pula kebalikannya.

Untuk matriks eselon baris tereduksi $R$ (*reduced row echelon form*, RREF), kolom pivot mempunyai satu pada posisi pivot masing-masing, dan nol pada semua posisi lain. Dengan $r$ pivot, kolom-kolom itu membentuk $r$ vektor koordinat pada baris nonnol dan bebas linear.

Setiap kolom nonpivot memiliki nol pada baris nol, sehingga merupakan kombinasi dari kolom-kolom pivot. Koefisiennya dapat langsung dibaca dari entri pada baris pivot di RREF.

Karena relasi seluruh kolom dilestarikan oleh $E$, kolom pivot asli dari $A$ juga bebas linear dan membentang $C(A)$. Jadi metode ini bekerja untuk setiap matriks.

### Mengapa tidak mengambil kolom hasil reduksi sebagai basis ruang asli?

Operasi baris umumnya mengubah arah vektor keluaran. Kita mempunyai $C(U)=E(C(A))$, tetapi belum tentu $C(U)=C(A)$.

Pada contoh sebelumnya, setiap vektor dalam $C(U)$ mempunyai komponen ketiga nol. Kolom awal $(1,2,1)^T\in C(A)$ memiliki komponen ketiga satu. Maka kedua ruang kolom berbeda.

Perhatikan pernyataan yang tepat: **ada** vektor dalam $C(A)$ dengan komponen ketiga tidak nol. Bukan berarti semua vektor di $C(A)$ memiliki komponen ketiga tidak nol; vektor nol pasti tetap berada di ruang tersebut.

**Dasar pengetahuan.** Relasi kolom dipertahankan oleh transformasi kiri invertibel. Ruang kolom asli belum tentu dipertahankan sebagai himpunan yang sama. Inilah perbedaan antara struktur relasi linear dan letak geometris ruang.

## 4. Ruang baris, rank, dan teorema rank-nullitas (LA04.11)

**Rank** (*rank*, dari bahasa Prancis Kuno *ranc*, barisan atau derajat) menyatakan jumlah arah bebas yang dapat dicapai oleh matriks. Definisi

```math
\operatorname{rank}(A)=\dim C(A).
```

Karena basis ruang kolom dapat diperoleh dari indeks pivot, rank sama dengan jumlah pivot.

Definisikan juga **ruang baris** (*row space*) sebagai bentangan semua baris dari $A$, dipandang sebagai vektor di $\mathbb R^n$. Jika kita ingin menganggap semua vektor sebagai kolom, kita dapat mentranspos setiap baris sebelum mengambil bentangannya.

### Operasi baris mempertahankan ruang baris

Setiap baris baru hasil operasi elementer merupakan kombinasi linear baris lama, sehingga ruang baris baru terkandung dalam ruang baris lama. Operasi elementer dapat dibalik. Dengan argumen yang sama, ruang baris lama terkandung dalam ruang baris baru. Karena kedua inklusi berlaku, kedua ruang baris sama.

Jadi, untuk mencari basis ruang baris, kita boleh menggunakan baris-baris nonnol dari matriks eselon. Berbeda dengan basis ruang kolom, kita tidak perlu kembali ke baris asal.

Mengapa baris nonnol matriks eselon bebas linear? Ambil kombinasi linear yang menghasilkan nol. Lihat posisi pivot baris teratas: pada kolom itu semua baris di bawahnya nol. Koefisien baris teratas harus nol. Setelah menghapus suku tersebut, lihat pivot baris berikutnya. Dengan meneruskan proses, kita memperoleh semua koefisien nol.

Karena setiap baris eselon yang nonnol memiliki satu pivot, jumlahnya sama dengan rank.

Dengan demikian,

```math
\dim(\text{ruang baris }A)=\dim C(A)=\operatorname{rank}(A).
```

Hal ini juga membuktikan $\operatorname{rank}(A^T)=\operatorname{rank}(A)$, karena ruang kolom $A^T$ adalah ruang baris $A$ setelah memperlakukan baris sebagai kolom.

### Teorema rank-nullitas

Untuk matriks $m\times n$, misalkan terdapat $r$ pivot. Ada $r$ variabel pivot dalam sistem $Ax=0$, dan $n-r$ variabel bebas.

Dari hasil bagian sebelumnya, $\dim N(A)=n-r$ dan $\operatorname{rank}(A)=r$. Maka

```math
\boxed{\operatorname{rank}(A)+\dim N(A)=n}.
```

Ini disebut **teorema rank-nullitas** (*rank-nullity theorem*). Ruas kanan adalah jumlah **kolom** $n$, yaitu dimensi ruang masukan, bukan jumlah baris $m$.

Karena matriks dengan $m$ baris memiliki paling banyak $m$ pivot dan matriks dengan $n$ kolom memiliki paling banyak $n$ pivot,

```math
0\le\operatorname{rank}(A)\le\min(m,n),
\qquad \dim N(A)\ge n-\min(m,n).
```

Misalnya, suatu matriks $3\times7$ paling banyak memiliki rank 3; nullitasnya sekurang-kurangnya 4. Jika ranknya 2, nullitas tepat 5.

Rumus rank-nullitas tidak menjamin bahwa kernel dan ruang kolom dari matriks persegi selalu saling melengkapi. Kita hanya menjumlahkan dimensi dua subruang yang berasal dari domain dan kodomain transformasi. Pada bagian akhir kita akan melihat contoh ketika dua ruang itu malah berimpit.

### Contoh terpadu

Pertimbangkan matriks

```math
A=\begin{pmatrix}1&0&2\\2&0&4\\0&1&-1\\1&1&1\end{pmatrix}.
```

Baris kedua dua kali baris pertama; baris keempat jumlah baris pertama dan ketiga. Setelah eliminasi dan pertukaran yang sesuai, RREF adalah

```math
R=\begin{pmatrix}1&0&2\\0&1&-1\\0&0&0\\0&0&0\end{pmatrix}.
```

- Basis ruang baris: $(1,0,2)$ dan $(0,1,-1)$, dibaca dari $R$.
- Basis ruang kolom: $(1,2,0,1)^T$ dan $(0,0,1,1)^T$, diambil dari kolom asli 1 dan 2.
- Basis ruang nol: $(-2,1,1)^T$, diperoleh dari $x_1=-2x_3$ dan $x_2=x_3$.
- Rank 2, nullitas 1, dan jumlahnya 3 sama dengan banyak kolom.

Setiap basis tersebut menghasilkan subruang yang berlainan. Jangan menggunakan vektor basis ruang baris untuk menggantikan vektor basis ruang kolom hanya karena keduanya memiliki jumlah anggota sama.

**Dasar pengetahuan.** Kesamaan rank baris dan kolom dibuktikan melalui dua jenis basis yang ditunjuk oleh pivot. Rank-nullitas adalah identitas dimensi dari jumlah posisi pivot dan bebas, bukan hasil pengamatan numerik.

## 5. Rank penuh, ketunggalan, dan keberadaan solusi (LA04.12)

Diberikan transformasi linear $T:\mathbb R^n\to\mathbb R^m$, $T(x)=Ax$. Istilah **injektif** dari Latin *inicere*, memasukkan, berarti masukan berbeda tidak menghasilkan keluaran yang sama. Istilah **surjektif** dari unsur *sur-* (di atas atau onto) dan akar Latin *iacere* (melempar) berarti setiap keluaran dalam kodomain memiliki setidaknya satu masukan.

Dengan kata lain:

- Injektif: $Ax_1=Ax_2$ mengharuskan $x_1=x_2$.
- Surjektif: untuk setiap $b\in\mathbb R^m$, ada paling sedikit satu $x$ dengan $Ax=b$.

Kedua sifat berbeda. Jangan menyimpulkan salah satunya dari yang lain tanpa memeriksa ukuran dan rank.

### Injektif setara dengan kernel nol

Jika $N(A)=\{0\}$ dan $Ax_1=Ax_2$, maka $A(x_1-x_2)=0$. Karena satu-satunya anggota kernel adalah nol, $x_1=x_2$. Jadi transformasi injektif.

Sebaliknya, jika transformasi injektif, setiap $x\in N(A)$ memenuhi $Ax=A0$. Injektivitas memaksa $x=0$. Maka $N(A)=\{0\}$.

Dengan rank-nullitas, kondisi ini setara dengan rank $n$ (pivot pada setiap kolom). Kita menyebutnya **rank kolom penuh**. Karena rank $\le m$, kondisi ini tidak mungkin bila $n\gt m$.

Untuk sistem $Ax=b$ dengan rank kolom penuh, terdapat **paling banyak satu** solusi. Jika $b\in C(A)$, terdapat satu dan hanya satu solusi. Jika $b$ berada di luar $C(A)$, tidak ada solusi meskipun transformasinya injektif.

### Surjektif setara dengan ruang kolom penuh

Transformasi $x\mapsto Ax$ surjektif tepat ketika $C(A)=\mathbb R^m$. Ini setara dengan $r=m$, karena dimensi ruang kolom sama dengan dimensi ruang keluaran. Dengan kata lain, setiap baris memiliki pivot. Kondisi ini disebut **rank baris penuh**; tidak mungkin bila $m\gt n$.

Jika $n\gt m$ dan rank baris penuh, kernel berdimensi $n-m\gt 0$. Setiap ruas kanan mempunyai solusi, tetapi karena kernel bukan nol, setiap solusi dapat ditambah sembarang kelipatan vektor kernel bukan nol. Jadi ada tak hingga solusi.

Bila rank kurang dari $m$, terdapat ruas kanan yang tidak dapat dicapai. Bila rank kurang dari $n$, setiap ruas kanan yang dapat dicapai mempunyai tak hingga solusi. Kedua pernyataan berasal dari definisi ruang kolom dan bentuk $x_0+N(A)$.

### Tiga bentuk yang perlu dibedakan

**Matriks tinggi:** $m\gt n$. Surjektivitas tidak mungkin; injektivitas mungkin jika semua kolom bebas. Contoh

```math
A=\begin{pmatrix}1&0\\0&1\\1&2\end{pmatrix}.
```

Ranknya 2, sehingga kernel nol. Untuk $b=(3,1,5)^T$, solusi $(3,1)^T$ unik. Untuk $(3,1,4)^T$, tidak ada solusi.

**Matriks lebar:** $m\lt n$. Injektivitas tidak mungkin; surjektivitas mungkin. Contoh

```math
B=\begin{pmatrix}1&0&2\\0&1&-3\end{pmatrix}.
```

Ranknya 2. Setiap $b=(b_1,b_2)^T$ memiliki solusi

```math
x=(b_1-2t,\ b_2+3t,\ t)^T,\qquad t\in\mathbb R.
```

**Matriks persegi:** $m=n$. Kolom rank penuh, baris rank penuh, kernel nol, ruang kolom seluruh kodomain, dan invertibilitas adalah kondisi yang setara. Jika rank kurang dari $n$, matriks tidak injektif maupun surjektif.

**Batas penting.** Matriks persegi panjang dengan rank maksimal $\min(m,n)$ disebut rank penuh, tetapi belum tentu memiliki invers dua sisi. Ketunggalan untuk ruas kanan yang konsisten bukan jaminan keberadaan solusi untuk semua ruas kanan.

### Klasifikasi umum sistem

Untuk $A$ berukuran $m\times n$ dengan rank $r$:

- Jika $b\notin C(A)$, tidak ada solusi.
- Jika $b\in C(A)$ dan $r=n$, tepat satu solusi.
- Jika $b\in C(A)$ dan $r\lt n$, tak hingga solusi dengan $n-r$ parameter bebas.

Semua solusi tak homogen yang konsisten adalah translasi dari satu kernel yang sama. Mengganti ruas kanan tidak mengubah dimensi kernel.

## 6. Irisan kernel dan citra, pangkat, serta rank produk (LA04.13)

Ketika $A$ persegi berukuran $n\times n$, kernel dan ruang kolom berada di $\mathbb R^n$ yang sama. Maka kita dapat membicarakan irisannya. Jika $m\ne n$, kita tidak langsung mengiris kernel dan ruang kolom karena keduanya berada di ruang yang berbeda.

### Apakah kernel dan ruang kolom selalu berbeda?

Tidak. Ambil

```math
A=\begin{pmatrix}0&5\\0&0\end{pmatrix}.
```

Untuk $x=(u,v)^T$, $Ax=(5v,0)^T$. Maka $Ax=0$ tepat ketika $v=0$, sehingga

```math
N(A)=\operatorname{span}\{(1,0)^T\}.
```

Setiap keluaran $Ax$ juga kelipatan $(1,0)^T$. Jadi

```math
C(A)=\operatorname{span}\{(1,0)^T\}=N(A).
```

Keduanya adalah garis yang sama. Meski rank + nullitas $=1+1=2$, gabungan bentangan dua ruang ini hanya satu dimensi. Rumus rank-nullitas tidak menyatakan bahwa kedua ruang saling tegak lurus atau saling melengkapi.

### Pangkat dan perluasan kernel

Untuk matriks persegi $A$, jika $x\in N(A)$, maka $Ax=0$. Mengalikan sekali lagi menghasilkan $A^2x=A(Ax)=0$. Jadi

```math
N(A)\subseteq N(A^2).
```

Argumen yang sama menunjukkan $N(A^k)\subseteq N(A^{k+1})$ bagi $k\ge1$.

Apakah sebaliknya selalu benar? Pada contoh $A$ di atas, $A^2=O$. Maka $N(A^2)=\mathbb R^2$, yang lebih besar dari $N(A)$. Vektor $e_2$ tidak berada di $N(A)$ tetapi berada di $N(A^2)$.

Citra pangkat bergerak dengan arah sebaliknya:

```math
C(A^{k+1})\subseteq C(A^k).
```

Sebab $A^{k+1}x=A^k(Ax)$ merupakan hasil dari $A^k$ pada suatu masukan. Jadi dimensi kernel tidak berkurang ketika pangkat meningkat, dan rank tidak bertambah. Dalam ruang berdimensi hingga, rangkaian dimensi ini tidak dapat berubah dengan ketat selamanya.

Ada hubungan tepat antara irisan dan kernel pangkat kedua. Batasi peta $x\mapsto Ax$ pada $N(A^2)$. Jika $x$ berada di subruang ini, $Ax\in C(A)$ dan $A(Ax)=0$, sehingga $Ax\in N(A)\cap C(A)$. Sebaliknya, jika $y\in N(A)\cap C(A)$, tuliskan $y=Ax$; karena $Ay=0$, kita mempunyai $A^2x=0$. Jadi citra peta yang dibatasi tersebut tepat sama dengan irisan.

Kernelnya ialah $N(A)$, karena $N(A)\subseteq N(A^2)$. Maka rank-nullitas untuk peta terbatas (gunakan basis domain $N(A^2)$ dan kodomain irisan) memberi

```math
\dim N(A^2)=\dim N(A)+\dim\bigl(N(A)\cap C(A)\bigr).
```

Ini menunjukkan bahwa perluasan kernel pangkat kedua terjadi tepat ketika irisan kernel dan citra memuat vektor bukan nol. Tidak perlu mengasumsikan diagonalizabilitas untuk membuktikan hubungan tersebut.

### Batas rank perkalian

Ambil $A$ berukuran $m\times k$ dan $B$ berukuran $k\times n$. Produk $AB$ sah. Setiap keluaran $ABx=A(Bx)$ termasuk dalam $C(A)$, sehingga

```math
\operatorname{rank}(AB)\le\operatorname{rank}(A).
```

Untuk batas kedua, misalkan $\{u_1,\ldots,u_r\}$ basis $C(B)$. Setiap $Bx$ kombinasi linear dari $u_i$. Menerapkan $A$ membawa kombinasi itu menjadi kombinasi dari $Au_i$. Jadi $C(AB)$ dibentang oleh paling banyak $r$ vektor (beberapa mungkin nol atau saling tergantung). Maka $\operatorname{rank}(AB)\le r=\operatorname{rank}(B)$.

Oleh karena itu,

```math
\operatorname{rank}(AB)\le\min(\operatorname{rank}(A),\operatorname{rank}(B)).
```

Batas atas tidak selalu tercapai. Ambil $A=\operatorname{diag}(1,0)$ dan $B=\operatorname{diag}(0,2)$. Keduanya rank 1, tetapi $AB=O$ dan rank produk 0.

### Berapa banyak rank yang dapat hilang?

Untuk menjawab dengan tepat, batasi transformasi $A$ pada subruang $C(B)\subseteq\mathbb R^k$. Definisikan

```math
S:C(B)\longrightarrow\mathbb R^m,\qquad S(y)=Ay.
```

Domainnya berdimensi $\operatorname{rank}(B)$. Citra $S$ tepat $C(AB)$, dan kernel $S$ adalah $C(B)\cap N(A)$.

Rank-nullitas berlaku pada domain ini setelah kita memilih suatu basis dari $C(B)$. Dengan basis itu, $S$ dapat direpresentasikan sebagai matriks dengan jumlah kolom $\dim C(B)$. Maka

```math
\operatorname{rank}(AB)
=\operatorname{rank}(B)-\dim(C(B)\cap N(A)).
```

Karena

```math
\dim(C(B)\cap N(A))\le\dim N(A)=k-\operatorname{rank}(A),
```

kita memperoleh batas bawah yang dikenal sebagai **ketaksamaan rank Sylvester** (dinamai menurut matematikawan James Joseph Sylvester):

```math
\operatorname{rank}(A)+\operatorname{rank}(B)-k
\le\operatorname{rank}(AB).
```

Rank tidak negatif, sehingga ruas kiri dapat diganti dengan maksimum antara nol dan ekspresi tersebut. Batas ini mengatakan bahwa rank yang hilang pada komposisi tepat berasal dari arah hasil $B$ yang dipetakan oleh $A$ ke nol.

Sebagai contoh, jika $A$ injektif pada $C(B)$, maka irisan $C(B)\cap N(A)=\{0\}$. Rank produk sama dengan rank $B$. Jika $AB=0$, seluruh $C(B)$ terkandung dalam $N(A)$.

Kita dapat pula melihat mengapa perkalian oleh matriks invertibel berukuran cocok mempertahankan rank: faktor invertibel di kiri tidak menghilangkan arah, dan faktor invertibel di kanan tidak mempersempit himpunan masukan.

**Dasar pengetahuan.** Semua batas rank berasal dari relasi inklusi dan teorema rank-nullitas. Contoh rank yang menurun memberi noncontoh terhadap rumus keliru bahwa rank produk selalu minimum kedua rank.

## 7. Latihan bertingkat

### Basis dan koordinat

1. Tentukan apakah $(2,0)^T$ dapat ditambahkan kepada $\{(1,0)^T\}$ tanpa kehilangan kebebasan linear.
2. Perluas daftar $\{(1,1,0)^T\}$ menjadi basis $\mathbb R^3$ dengan vektor koordinat yang sesuai.
3. Reduksi daftar $(2,1)^T,(0,3)^T,(2,4)^T$ menjadi basis bentangannya.
4. Jika $H$ berdimensi 4, apakah lima vektor di dalamnya dapat bebas linear? Jelaskan.
5. Jika $H$ berdimensi 3, apakah dua vektor dapat membentang $H$? Jelaskan.
6. Tunjukkan bahwa daftar $b_1=(1,2)^T,b_2=(2,1)^T$ adalah basis $\mathbb R^2$.
7. Terhadap basis pada nomor 6, temukan koordinat $v=(8,7)^T$.
8. Terhadap basis pada nomor 6, cari vektor yang koordinatnya $(3,-2)^T$.
9. Untuk $b_1=(1,0,2)^T$, $b_2=(0,1,3)^T$, apakah $v=(2,1,7)^T$ berada pada bentangan? Jika ya, cari koordinat.
10. Dengan basis nomor 9, apakah $w=(2,1,9)^T$ berada pada bentangan? Jelaskan dengan persamaan ketiga.

### Kernel dan ruang kolom

11. Cari basis dan dimensi kernel $\begin{pmatrix}1&2\\2&4\end{pmatrix}$.
12. Cari kernel matriks nol berukuran $2\times3$ dan sebutkan basisnya.
13. Cari basis kernel matriks $\begin{pmatrix}2&-1&3\end{pmatrix}$.
14. Cari basis dan dimensi kernel $\begin{pmatrix}1&0&3\\0&1&-2\end{pmatrix}$.
15. Cari basis kernel $\begin{pmatrix}1&2&-3&0\\0&0&1&2\end{pmatrix}$.
16. Cari kernel $\operatorname{diag}(3,-2,1)$ dan basisnya.
17. Buktikan bahwa kernel matriks tidak pernah kosong.
18. Jika $Ax=b$ mempunyai solusi $x_0$ dan basis kernel $w_1,w_2$, tuliskan bentuk semua solusi.
19. Jika $A$ berukuran $4\times6$, tentukan ruang ambient bagi kernel, ruang kolom, dan ruang baris.
20. Cari basis ruang kolom dan semua relasi kolom nonpivot dari $\begin{pmatrix}1&2&3\\2&4&5\end{pmatrix}$.
21. Cari basis ruang kolom dari $\begin{pmatrix}2&-4&0\\3&-6&0\\1&-2&0\end{pmatrix}$, serta ekspresikan kolom kedua dan ketiga.
22. Misalkan $A=\begin{pmatrix}1&0\\2&0\end{pmatrix}$. Reduksi ke RREF, cari basis ruang kolom asli dan jelaskan mengapa basis ruang kolom hasil reduksi berbeda.
23. Jika $A=[a_1\ a_2\ a_3]$ dan $a_3=2a_1-a_2$, nyatakan vektor $3a_1+4a_2+5a_3$ menggunakan $a_1,a_2$.
24. Jika $U=EA$ dengan $E$ invertibel, buktikan setiap relasi kolom dari $A$ berlaku pada $U$ dan sebaliknya.
25. Tentukan apakah $b=(1,2)^T$ dan $c=(1,3)^T$ berada di ruang kolom matriks $\begin{pmatrix}2&4\\4&8\end{pmatrix}$.

### Rank, nullitas, dan klasifikasi solusi

26. Matriks $5\times8$ mempunyai rank 4. Tentukan nullitas.
27. Matriks $7\times3$ memiliki nullitas 1. Tentukan rank dan dimensi ruang baris.
28. Tentukan kemungkinan rank suatu matriks $3\times5$ serta nullitas minimum dan maksimum.
29. Jika matriks $4\times4$ memiliki nullitas 4, tentukan matriks tersebut.
30. Temukan basis ruang baris $\begin{pmatrix}1&2&3\\2&4&6\\0&1&4\end{pmatrix}$.
31. Cari rank dan nullitas dari matriks pada nomor 30.
32. Jika $\operatorname{rank}(A)=3$, berapakah rank $A^T$?
33. Untuk $A$ berukuran $6\times2$ dengan rank 2, apakah peta tersebut injektif dan surjektif? Jelaskan.
34. Untuk $A$ berukuran $2\times6$ dengan rank 2, apakah peta tersebut injektif dan surjektif? Jelaskan.
35. Suatu matriks $3\times3$ memiliki rank 2. Apa dimensi ruang nol dan ruang kolomnya?
36. Selesaikan $Ax=b$ untuk $A=\begin{pmatrix}1&0&4\\0&1&-1\end{pmatrix}$ dan $b=(2,3)^T$. Sebutkan jumlah parameter bebas.
37. Apakah matriks $A=\begin{pmatrix}1&0\\0&1\\2&1\end{pmatrix}$ dapat menghasilkan keluaran $(1,2,4)^T$? Bagaimana dengan $(1,2,5)^T$?
38. Buktikan bahwa jika $A$ memiliki kolom bebas linear, maka dua solusi dari $Ax=b$ harus sama.

### Pangkat dan produk

39. Untuk $A=\begin{pmatrix}0&3\\0&0\end{pmatrix}$, cari $N(A)$, $C(A)$, dan $N(A^2)$.
40. Untuk $A=\operatorname{diag}(1,0,2)$, bandingkan $N(A)$ dan $N(A^2)$ serta irisan $N(A)\cap C(A)$.
41. Buktikan $C(A^3)\subseteq C(A^2)$ untuk matriks persegi.
42. Untuk $A=\operatorname{diag}(1,0)$ dan $B=\operatorname{diag}(0,4)$, hitung rank masing-masing dan rank produk.
43. Jika $A$ berukuran $6\times5$ dengan rank 4 dan $B$ berukuran $5\times7$ dengan rank 3, tentukan batas bawah dan atas rank $AB$.
44. Jika $B$ berukuran $k\times n$ dan $A$ berukuran $m\times k$ dengan kernel nol, buktikan rank $AB$ sama dengan rank $B$.
45. Berikan contoh dua matriks rank 2 berukuran $3\times3$ yang produknya memiliki rank 1. Periksa kesesuaian dengan ketaksamaan rank Sylvester.

## 8. Pembahasan latihan

1. Tidak, karena $(2,0)^T=2(1,0)^T$, sehingga daftar baru tergantung linear.
2. Tambahkan $e_2=(0,1,0)^T$ dan $e_3=(0,0,1)^T$. Relasi $\alpha(1,1,0)^T+\beta e_2+\gamma e_3=0$ memberi $\alpha=\beta=\gamma=0$. Tiga vektor bebas membentuk basis $\mathbb R^3$.
3. Vektor ketiga jumlah dua pertama. Dua pertama bebas linear dari komponen pertama dan kedua, sehingga menjadi basis bentangan.
4. Tidak. Jumlah maksimum vektor bebas linear adalah 4 menurut definisi dimensi dan teorema kebebasan.
5. Tidak; bentangan dua vektor berdimensi paling besar 2.
6. Dari $\alpha+2\beta=0$ dan $2\alpha+\beta=0$, substitusi memberi $\beta=0,\alpha=0$. Kedua vektor bebas dan jumlahnya dua.
7. Persamaan $c_1+2c_2=8$ dan $2c_1+c_2=7$ memberi $c_1=2,c_2=3$. Jadi $[v]_B=(2,3)^T$.
8. $3b_1-2b_2=(3,6)^T-(4,2)^T=(-1,4)^T$.
9. Dua komponen awal memberi koefisien 2 dan 1; komponen terakhir $2(2)+1(3)=7$ cocok. Jadi koordinat $(2,1)^T$.
10. Koefisien tetap 2 dan 1 dari dua komponen awal, tetapi komponen ketiga yang dihasilkan 7, bukan 9. Jadi $w$ di luar bentangan.
11. Persamaan $x_1=-2x_2$ memberi kernel $\operatorname{span}\{(-2,1)^T\}$, dimensi satu.
12. $N(O)=\mathbb R^3$; basis $\{e_1,e_2,e_3\}$, dimensi 3.
13. Ambil $x_1=s,x_3=t$, lalu $x_2=2s+3t$. Basis $\{(1,2,0)^T,(0,3,1)^T\}$, dimensi 2.
14. Ambil $x_3=t$, lalu $x_1=-3t,x_2=2t$. Basis $\{(-3,2,1)^T\}$, dimensi 1.
15. Ambil $x_2=s,x_4=t$. Maka $x_3=-2t$ dan $x_1=-2s+3x_3=-2s-6t$. Basis $\{(-2,1,0,0)^T,(-6,0,-2,1)^T\}$.
16. Ketiga persamaan diagonal memaksa semua komponen nol. Kernel $\{0\}$ dengan basis kosong dan dimensi 0.
17. $A0=0$ karena setiap entri produk adalah jumlah suku nol.
18. Semua solusi $x=x_0+s w_1+t w_2$, dengan $s,t\in\mathbb R$.
19. Kernel dan ruang baris di $\mathbb R^6$; ruang kolom di $\mathbb R^4$.
20. Kolom 1 dan 3 bebas karena persamaan $\alpha+3\beta=0,2\alpha+5\beta=0$ memaksa $\alpha=\beta=0$. Basis $\{(1,2)^T,(3,5)^T\}$, kolom 2 sama dengan dua kali kolom 1.
21. Basis $\{(2,3,1)^T\}$. Kolom 2 adalah $-2$ kali kolom pertama; kolom 3 adalah nol.
22. RREF $\begin{pmatrix}1&0\\0&0\end{pmatrix}$. Basis ruang kolom asli $\{(1,2)^T\}$, ruang kolom hasil reduksi $\operatorname{span}\{(1,0)^T\}$. Arah berubah karena operasi baris.
23. Substitusikan relasi: $3a_1+4a_2+10a_1-5a_2=13a_1-a_2$.
24. Jika $\sum c_ja_j=0$, kalikan dengan $E$ untuk menghasilkan relasi yang sama pada kolom $U$. Jika relasi berlaku pada $U$, kalikan dengan $E^{-1}$.
25. Ruang kolom dibentang oleh $(2,4)^T$. Maka $b=\frac12(2,4)^T$ berada di dalamnya, tetapi $c$ tidak karena komponen kedua harus dua kali komponen pertama.
26. Nullitas $8-4=4$.
27. Rank $3-1=2$, sama dengan dimensi ruang baris.
28. Rank dapat berupa 0, 1, 2, 3; nullitas $5-r$. Jadi minimum 2, maksimum 5.
29. Nullitas 4 memaksa rank 0. Semua kolom harus nol, sehingga $A=O_{4\times4}$.
30. Baris kedua dua kali baris pertama. Baris pertama dan ketiga bebas karena kolom pertama berbeda secara bebas, sehingga basis ruang baris ialah $(1,2,3)$ dan $(0,1,4)$.
31. Rank 2 dari dua baris bebas, nullitas $3-2=1$.
32. Rank $A^T=3$ dari kesamaan rank baris dan kolom.
33. Rank kolom penuh (dua), jadi injektif. Tidak surjektif karena ruang keluaran berdimensi enam tetapi ruang kolom berdimensi dua.
34. Rank baris penuh (dua), jadi surjektif. Tidak injektif karena nullitas $6-2=4$.
35. Dimensi ruang nol satu (garis melalui titik asal), dimensi ruang kolom dua (bidang melalui titik asal).
36. $x_3=t$, $x_1=2-4t$, $x_2=3+t$. Ada satu parameter bebas.
37. Dua komponen awal memaksa $x=(1,2)^T$. Komponen ketiga $2(1)+2=4$. Vektor pertama tercapai, kedua tidak.
38. Dua solusi $u,v$ memberi $A(u-v)=0$. Kebebasan kolom memaksa kernel nol, sehingga $u-v=0$.
39. $N(A)=C(A)=\operatorname{span}\{e_1\}$; $A^2=O$, sehingga $N(A^2)=\mathbb R^2$.
40. Kernel kedua pangkat sama, yaitu $\operatorname{span}\{e_2\}$. Citra $A$ dibentang $e_1,e_3$. Irisan dengan kernel hanya $\{0\}$.
41. Jika $y\in C(A^3)$, ada $x$ dengan $y=A^3x=A^2(Ax)$. Maka $y\in C(A^2)$.
42. Rank masing-masing $A$ dan $B$ adalah 1; $AB=O$ sehingga rank produk 0.
43. Nilai bawah $4+3-5=2$, nilai atas $\min(4,3)=3$. Rank produk hanya mungkin 2 atau 3.
44. Karena kernel $A$ nol, $C(B)\cap N(A)=\{0\}$. Rumus rank komposisi memberi rank $AB$ sama dengan rank $B$.
45. Ambil $A=\operatorname{diag}(1,1,0)$, $B=\operatorname{diag}(0,1,1)$. Rank masing-masing dua. Produk $\operatorname{diag}(0,1,0)$ rank satu, tepat batas bawah $2+2-3=1$.

## 9. Evaluasi mandiri

E1. Perluas $\{(1,2,3)^T,(0,1,0)^T\}$ menjadi basis $\mathbb R^3$, dan jelaskan alasan vektor tambahan berada di luar bentangan.

E2. Misalkan $b_1=(2,0,1)^T,b_2=(0,1,2)^T$. Tentukan koordinat dua vektor $v=(6,2,7)^T$ dan $w=(4,-1,0)^T$ menggunakan satu matriks diperbesar dengan dua ruas kanan.

E3. Cari basis ruang nol dari $A=\begin{pmatrix}1&-2&3&0\\0&0&1&-1\\2&-4&7&-1\end{pmatrix}$ dan buktikan bebas linear.

E4. Cari basis ruang kolom asli, ruang baris, rank, dan nullitas matriks

```math
B=\begin{pmatrix}1&3&2&0\\2&6&5&1\\1&3&3&1\end{pmatrix}.
```

Bahkan jika RREF memiliki kolom pivot standar, mengapa kita mengambil kolom asli untuk ruang kolom?

E5. Buktikan rank $A$ adalah jumlah maksimum kolom yang bebas linear, bukan hanya jumlah kolom bukan nol.

E6. Jika $A$ berukuran $3\times5$ dengan rank 3, jelaskan keberadaan solusi $Ax=b$ untuk semua $b$ dan banyaknya parameter bebas.

E7. Berikan suatu matriks tinggi dengan rank kolom penuh yang tidak surjektif. Tunjukkan satu ruas kanan yang tidak dapat dicapai.

E8. Untuk $A=\begin{pmatrix}0&1&0\\0&0&1\\0&0&0\end{pmatrix}$, tentukan basis $N(A)$, $N(A^2)$, dan $N(A^3)$. Apa rank setiap pangkat?

E9. Untuk matriks pada E8, verifikasi identitas $\dim N(A^2)=\dim N(A)+\dim(N(A)\cap C(A))$.

E10. Andaikan $A$ berukuran $5\times4$ dengan rank 3 dan $B$ berukuran $4\times6$ dengan rank 2. Berikan batas rank produk, lalu contoh diagonal persegi panjang yang mencapai batas bawah dan atas.

## 10. Pembahasan evaluasi

E1. Tambahkan $e_1=(1,0,0)^T$. Jika $e_1=a(1,2,3)^T+b(0,1,0)^T$, komponen ketiga memberi $3a=0$, sehingga komponen pertama tidak mungkin satu. Maka vektor baru berada di luar bentangan. Dua vektor awal bebas karena komponen pertama dan kedua; perluasan menghasilkan tiga vektor bebas di $\mathbb R^3$.

E2. Susun

```math
\left(\begin{array}{cc|cc}
2&0&6&4\\
0&1&2&-1\\
1&2&7&0
\end{array}\right).
```

Dari baris pertama dan kedua, koefisien kandidat untuk $v$ adalah $(3,2)^T$, dan untuk $w$ $(2,-1)^T$. Baris terakhir untuk $v$ menghasilkan $3+4=7$, sedangkan untuk $w$ menghasilkan $2-2=0$. Keduanya konsisten, sehingga koordinat tepat seperti kandidat tersebut.

E3. Baris ketiga adalah dua kali baris pertama ditambah baris kedua. Ambil $x_2=s$, $x_4=t$. Baris kedua memberi $x_3=t$, dan baris pertama $x_1=2s-3t$. Maka

```math
x=s(2,1,0,0)^T+t(-3,0,1,1)^T.
```

Basis ini bebas karena posisi 2 dan 4 merupakan pasangan koordinat bebas standar.

E4. Reduksi $R_2-2R_1$, $R_3-R_1$, lalu hilangkan duplikat baris (baris ketiga dikurangi baris kedua). Setelah menghilangkan entri 2 di atas pivot kedua, diperoleh

```math
R=\begin{pmatrix}1&3&0&-2\\0&0&1&1\\0&0&0&0\end{pmatrix}.
```

Basis ruang kolom adalah kolom asli 1 dan 3, yaitu $(1,2,1)^T,(2,5,3)^T$. Basis ruang baris adalah $(1,3,0,-2)$ dan $(0,0,1,1)$. Rank 2, nullitas $4-2=2$. Kolom RREF tidak mewakili arah asli dalam ruang keluaran, tetapi relasi linear kolom tetap terlindungi.

E5. Basis ruang kolom terdiri dari suatu daftar kolom bebas, tepat sebanyak rank. Seluruh kolom berada dalam ruang itu; tidak mungkin ada lebih banyak kolom bebas daripada dimensinya. Kolom bukan nol bisa merupakan kelipatan satu sama lain, jadi banyak kolom bukan nol tidak menentukan rank.

E6. Rank 3 sama dengan dimensi kodomain. Maka ruang kolom seluruh $\mathbb R^3$ dan semua $b$ tercapai. Nullitas $5-3=2$; setiap solusi memiliki dua parameter bebas.

E7. Misalnya $A=\begin{pmatrix}1\\2\end{pmatrix}$ berukuran $2\times1$. Kolomnya bukan nol, sehingga rank kolom penuh. Hasil peta adalah $(x,2x)^T$. Tidak ada masukan yang menghasilkan $(1,0)^T$.

E8. $Ax=(x_2,x_3,0)^T$, $A^2x=(x_3,0,0)^T$, dan $A^3x=0$. Jadi basis kernel berturut-turut $\{e_1\}$, $\{e_1,e_2\}$, dan $\{e_1,e_2,e_3\}$. Dengan rank-nullitas, rank pangkat berturut-turut 2, 1, 0.

E9. $C(A)=\operatorname{span}\{e_1,e_2\}$, sedangkan $N(A)=\operatorname{span}\{e_1\}$. Irisannya berdimensi satu. Maka $1+1=2=\dim N(A^2)$.

E10. Batas bawah $3+2-4=1$ dan batas atas 2. Ambil

```math
A=\begin{pmatrix}1&0&0&0\\0&1&0&0\\0&0&1&0\\0&0&0&0\\0&0&0&0\end{pmatrix}.
```

Untuk mencapai batas bawah, ambil $B$ dengan dua kolom bukan nol yaitu kolom pertama $e_1\in\mathbb R^4$ dan kolom keempat $e_4\in\mathbb R^4$, empat kolom lainnya nol. Citra $B$ berdimensi dua, tetapi $Ae_4=0$, sehingga rank $AB=1$.

Untuk mencapai batas atas, pindahkan kolom bukan nol dari posisi keempat ke posisi kedua dan gunakan $e_2$ sebagai kolom kedua. Kedua kolom produk kini bebas, sehingga rank $AB=2$.

## 11. Gerbang penguasaan dan kredit

Anda siap melanjutkan bila dapat memperluas atau mereduksi daftar basis dengan alasan yang sah, mencari basis ruang nol dari variabel bebas, mengambil kolom pivot dari matriks asal, membedakan ruang baris dan ruang kolom, serta menggunakan rank-nullitas untuk menentukan solusi sistem. Terakhir, jelaskan bukan hanya bahwa rank produk dapat berkurang, melainkan arah mana yang menyebabkan pengurangannya.

**Sumber utama.** Philip Korman, *Lectures on Linear Algebra and Its Applications*, manuskrip pengguna 15 Agustus 2023 (R5a), §2.4 hlm. cetak 62–69: basis, dimensi, jumlah anggota, dan koordinat (contoh serta latihan 4–7). §2.5 hlm. 69–76: kernel, basis/dimensi, ruang kolom, hubungan pivot dan rank, teorema rank-nullitas, keluarga latihan 1–12 termasuk irisan kernel/citra, pangkat dan ketunggalan solusi. Bagian subruang dan dimensi dasar §2.4 telah diletakkan pada bagian sebelumnya; pembahasan di sini memperluasnya.

Pernyataan umum dimensi kernel pada hlm. 70 dilengkapi bukti bahwa setiap arah bebas menghasilkan daftar bebas linear dan membentang. Pengelompokan koefisien pada contoh hlm. 72 perlu memasukkan kontribusi $c_4$ bersama $c_5$ pada koefisien kolom keempat. Pernyataan hlm. 73 tentang komponen terakhir ruang kolom dijelaskan sebagai keberadaan vektor dengan komponen berbeda, bukan sifat semua vektor. Ruang baris, rank produk/Sylvester, dan identitas irisan dengan kernel pangkat kedua diperdalam secara orisinal dengan bukti. Semua contoh dan latihan disusun baru.
