# Bab 3.1 A — Faktorisasi LU dan penyelesaian sistem yang dapat dipakai ulang

Pada bab sebelumnya kita menyelesaikan $Ax=b$ melalui eliminasi Gauss. Sekarang kita akan menyimpan informasi eliminasi sebagai dua matriks sehingga pekerjaan awal dapat digunakan untuk banyak ruas kanan berbeda.

Faktorisasi berarti menyatakan suatu objek sebagai hasil kali beberapa faktor. Istilah ini berkaitan dengan Latin *facere*, membuat. Faktorisasi matriks bukan sekadar manipulasi notasi: ia mengungkap struktur suatu prosedur komputasi.

Prasyarat: operasi baris elementer, perkalian matriks dan invers, RREF, serta substitusi balik.

## 1. Matriks segitiga, substitusi maju dan balik, serta pivot bukan nol

### Dua jenis matriks segitiga

Matriks persegi $L=(l_{ij})$ disebut segitiga bawah (*lower triangular*) jika semua entri di atas diagonal utama nol:

```math
l_{ij}=0\quad\text{untuk }i\lt j.
```

Matriks persegi $U=(u_{ij})$ disebut segitiga atas (*upper triangular*) jika semua entri di bawah diagonal utama nol:

```math
u_{ij}=0\quad\text{untuk }i\gt j.
```

Nama segitiga berasal dari pola segitiga tempat entri tak nol diperbolehkan berada, bukan dari bentuk luar matriks yang tetap persegi.

Contoh:

```math
L=\begin{bmatrix}
2&0&0\\
-1&3&0\\
4&5&-2
\end{bmatrix},
\qquad
U=\begin{bmatrix}
1&4&-2\\
0&3&5\\
0&0&-1
\end{bmatrix}.
```

Istilah segitiga tidak mewajibkan diagonal bernilai bukan nol. Matriks segitiga bawah dengan diagonal semuanya 1 disebut segitiga bawah satuan (*unit lower triangular*). Kita akan memilih bentuk ini untuk faktor $L$.

Matriks diagonal adalah sekaligus segitiga bawah dan atas. Matriks identitas adalah keduanya dan memiliki diagonal satuan.

### Sistem segitiga bawah

Jika $Ly=b$, persamaan ke-$i$ hanya melibatkan $y_1,\ldots,y_i$:

```math
\sum_{j=1}^{i}l_{ij}y_j=b_i.
```

Jika semua $l_{ii}\ne0$, persamaan pertama menentukan $y_1$. Persamaan kedua kemudian menentukan $y_2$ tanpa mengandung variabel selanjutnya. Dengan mengulang proses,

```math
y_i=\frac{b_i-\sum_{j=1}^{i-1}l_{ij}y_j}{l_{ii}},
\qquad i=1,\ldots,n.
```

Untuk $i=1$, jumlah tanpa suku dianggap nol. Prosedur ini disebut substitusi maju (*forward substitution*), karena indeks meningkat.

Contoh:

```math
\begin{bmatrix}
2&0&0\\
-1&3&0\\
4&5&-2
\end{bmatrix}
\begin{bmatrix}y_1\\y_2\\y_3\end{bmatrix}
=\begin{bmatrix}4\\7\\27\end{bmatrix}.
```

Baris pertama $2y_1=4$ memberi $y_1=2$.

Baris kedua $-2+3y_2=7$ memberi $y_2=3$.

Baris ketiga $8+15-2y_3=27$ memberi $y_3=-2$.

Solusi unik adalah $(2,3,-2)^T$.

### Sistem segitiga atas

Jika $Ux=y$ dan semua $u_{ii}\ne0$, persamaan ke-$i$ hanya melibatkan $x_i,\ldots,x_n$. Mulai dari persamaan terbawah:

```math
x_i=\frac{y_i-\sum_{j=i+1}^nu_{ij}x_j}{u_{ii}},
\qquad i=n,n-1,\ldots,1.
```

Ini substitusi balik (*back substitution*). Untuk contoh $U$ di atas dan $y=(2,3,-2)^T$,

- $-x_3=-2$ memberi $x_3=2$;
- $3x_2+10=3$ memberi $x_2=-7/3$;
- $x_1+4(-7/3)-4=2$ memberi $x_1=46/3$.

Hasilnya dapat diverifikasi dengan perkalian $Ux$.

### Kapan matriks segitiga invertibel?

**Teorema.** Matriks segitiga persegi invertibel tepat ketika setiap entri diagonalnya bukan nol.

Untuk matriks segitiga atas dengan diagonal bukan nol, substitusi balik memberi solusi unik $Ux=y$ bagi setiap $y$. Ambil secara berturut-turut setiap kolom identitas sebagai ruas kanan. Solusi-solusi itu membentuk matriks $C$ dengan $UC=I$. Karena $U$ persegi dan $UC=I$, $U$ invertibel; teorema invers sebelumnya memberi $C=U^{-1}$.

Jika ada diagonal nol, ambil indeks terkecil $k$ dengan $u_{kk}=0$. Baris dan kolom $k$ tidak otomatis nol. Namun blok $k\times k$ kiri atas mempunyai pivot bukan nol pada $1,\ldots,k-1$, serta kolom terakhir blok dapat dituliskan sebagai kombinasi kolom sebelumnya. Secara eksplisit, pilih $x_k=1$, $x_{k+1}=\cdots=x_n=0$, kemudian selesaikan baris $k-1,\ldots,1$ secara substitusi balik agar $Ux=0$.

Baris $k$ otomatis nol karena $u_{kk}=0$ dan semua variabel setelah $k$ nol. Baris setelah $k$ juga nol karena struktur segitiga atas dan komponen setelah $k$ nol. Kita memperoleh solusi homogen tak trivial, sehingga matriks singular.

Untuk segitiga bawah, gunakan argumen transpose karena $L^T$ segitiga atas dan invertibilitas dipertahankan oleh transpose. Alternatifnya, gunakan diagonal nol terakhir dan substitusi maju.

Kesimpulan ini bukan berarti rank matriks segitiga singular selalu sama dengan jumlah entri diagonal bukan nol. Contoh

```math
V=\begin{bmatrix}0&2\\0&0\end{bmatrix}
```

mempunyai diagonal semuanya nol tetapi rank 1. Matriks segitiga singular masih mungkin mempunyai pivot di luar diagonal.

### Hasil kali dan invers segitiga

Hasil kali dua matriks segitiga bawah dengan ukuran sama juga segitiga bawah. Untuk $i\lt j$, suku ke-$k$ dalam

```math
(L_1L_2)_{ij}=\sum_k(L_1)_{ik}(L_2)_{kj}
```

harus nol: jika $k\gt i$, faktor pertama nol; jika $k\le i\lt j$, faktor kedua nol. Untuk diagonal, hanya suku $k=i$ yang dapat bukan nol, jadi entri diagonal hasil kali adalah hasil kali diagonal masing-masing.

Argumen simetris berlaku untuk segitiga atas.

Invers segitiga bawah invertibel juga segitiga bawah. Untuk membangun kolom ke-$j$ dari invers, selesaikan $Lx=e_j$, dengan $e_j$ vektor yang hanya memiliki angka 1 pada posisi $j$. Substitusi maju memberi $x_i=0$ bagi $i\lt j$, karena ruas kanan pada posisi itu nol dan diagonal bukan nol. Jadi setiap kolom invers memiliki nol pada semua posisi di atas diagonal. Diagonal invers adalah kebalikan diagonal semula.

Sebagai akibatnya, hasil kali dan invers matriks segitiga bawah satuan juga segitiga bawah satuan.

## 2. Invers elementer, urutan hasil kali, dan pembentukan matriks invertibel

Kita mengulang tiga operasi elementer dalam bentuk matriks, tetapi sekarang tujuan kita menyimpan dan membalik urutan operasi, bukan hanya menghitung solusi.

### Notasi yang tidak ambigu

Tuliskan:

- $D_i(c)$ untuk matriks identitas dengan diagonal ke-$i$ diganti $c\ne0$. Perkalian dari kiri mengalikan baris $i$ dengan $c$.
- $P_{ij}$ untuk matriks identitas yang baris $i$ dan $j$ ditukar. Perkalian dari kiri menukar kedua baris.
- $T_{ji}(c)$ untuk matriks identitas dengan tambahan $c$ pada posisi $(j,i)$, $j\ne i$. Perkalian dari kiri melakukan $R_j\leftarrow R_j+cR_i$.

Korman memakai $E_{ij}(c)$ untuk operasi penambahan dari baris $i$ ke baris $j$; entri tambahannya tetap berada di posisi $(j,i)$. Notasi $T_{ji}(c)$ menegaskan baris tujuan ditulis terlebih dahulu.

Perkalian dari kiri merupakan operasi pada baris, sedangkan perkalian dari kanan umumnya mengubah kolom. Jangan menukar keduanya.

Jika $j\gt i$, $T_{ji}(c)$ merupakan segitiga bawah satuan. Jika $j\lt i$, ia segitiga atas satuan. Matriks pertukaran pada umumnya bukan segitiga.

### Invers setiap matriks elementer

Setiap operasi di atas dapat dibalik, sehingga

```math
D_i(c)^{-1}=D_i(1/c),\quad
P_{ij}^{-1}=P_{ij},\quad
T_{ji}(c)^{-1}=T_{ji}(-c).
```

Bukti langsung: skala $c$ lalu $1/c$ memulihkan baris, dua pertukaran sama mengembalikan posisi, dan penambahan $c$ kali suatu baris diikuti pengurangan yang sama memulihkan baris tujuan.

Misalnya

```math
T_{32}(4)=\begin{bmatrix}
1&0&0\\
0&1&0\\
0&4&1
\end{bmatrix},
\qquad
T_{32}(4)^{-1}=\begin{bmatrix}
1&0&0\\
0&1&0\\
0&-4&1
\end{bmatrix}.
```

Kedua hasil kali adalah identitas.

### Urutan pembalikan

Untuk matriks invertibel $A,B$,

```math
(AB)^{-1}=B^{-1}A^{-1}.
```

Alasannya,

```math
(AB)(B^{-1}A^{-1})=AIA^{-1}=I,
```

dan hasil kali dengan urutan terbalik juga identitas. Untuk tiga faktor,

```math
(ABC)^{-1}=C^{-1}B^{-1}A^{-1}.
```

Operasi pada kanan dilakukan dahulu. Karena itu invers membalik urutan, sama seperti mengundo tindakan terakhir terlebih dahulu.

Selain itu,

```math
(A^{-1})^{-1}=A,\qquad
(cA)^{-1}=\frac1cA^{-1}\quad(c\ne0).
```

Bukti cukup dengan mengalikan kedua calon invers dengan matriks yang sesuai dari kiri dan kanan.

### Contoh hasil kali elementer

Pertimbangkan

```math
M=T_{21}(2)T_{32}(-3).
```

Mulai dari $T_{32}(-3)$, kemudian tambahkan dua kali baris 1 pada baris 2:

```math
M=\begin{bmatrix}
1&0&0\\
2&1&0\\
0&-3&1
\end{bmatrix}.
```

Inversnya

```math
M^{-1}=T_{32}(3)T_{21}(-2)
=\begin{bmatrix}
1&0&0\\
-2&1&0\\
-6&3&1
\end{bmatrix}.
```

Entri -6 muncul dari interaksi dua operasi. Kita tidak dapat memperoleh invers hanya dengan membalik tanda setiap entri di bawah diagonal. Verifikasi $MM^{-1}=I$ melalui perkalian.

### Semua matriks invertibel dihasilkan oleh matriks elementer

**Teorema.** Matriks persegi invertibel dapat dinyatakan sebagai hasil kali berhingga matriks elementer. Sebaliknya setiap hasil kali matriks elementer invertibel.

Buktikan arah pertama. Jika $A$ invertibel, matriks itu dapat direduksi menjadi $I$ melalui Gauss–Jordan. Maka terdapat matriks elementer $E_1,\ldots,E_p$ dengan

```math
E_p\cdots E_2E_1A=I.
```

Setiap $E_k$ invertibel. Kalikan dari kiri dengan invers hasil kali tersebut:

```math
A=(E_p\cdots E_1)^{-1}
=E_1^{-1}\cdots E_p^{-1}.
```

Setiap invers elementer masih elementer. Arah sebaliknya mengikuti fakta hasil kali matriks invertibel tetap invertibel.

Klaim ini menegaskan bahwa operasi baris elementer bukan sekadar trik. Ia membentuk seluruh matriks invertibel melalui komposisi transformasi dasar.

### Dua identitas yang memerlukan kehati-hatian urutan

Jika $S,A,B$ matriks persegi dan $S$ invertibel serta $A=S^{-1}BS$, maka

```math
B=SAS^{-1}.
```

Jika $A$ invertibel, $B$ invertibel dengan $B^{-1}=SA^{-1}S^{-1}$. Bentuk ini dikenal sebagai keserupaan (*similarity*), yang akan dipelajari formal saat membahas perubahan basis.

Jika $A,B,A+B$ semua invertibel, maka

```math
A^{-1}+B^{-1}=B^{-1}(A+B)A^{-1}.
```

Periksa hasil distribusi: $B^{-1}AA^{-1}=B^{-1}$ dan $B^{-1}BA^{-1}=A^{-1}$. Membalik urutan memberi

```math
(A^{-1}+B^{-1})^{-1}=A(A+B)^{-1}B.
```

Ini bukan rumus $(A+B)^{-1}=A^{-1}+B^{-1}$. Kontracontoh: $A=2I,B=4I$. Ruas pertama $I/6$; ruas kedua $3I/4$.

## 3. Menurunkan faktorisasi LU tanpa pertukaran baris dan tanpa normalisasi

### Gagasan

Faktorisasi LU menulis matriks persegi sebagai

```math
A=LU,
```

dengan $L$ segitiga bawah satuan dan $U$ segitiga atas. Huruf L berasal dari *lower*, dan U dari *upper*.

Kita akan memperoleh $U$ dengan eliminasi maju yang **tidak** menukar baris dan tidak menormalkan pivot. Jangan lakukan Gauss–Jordan sampai identitas; operasi tertentu dalam proses itu tidak sesuai struktur faktor yang dipilih.

### Pengali eliminasi

Pada tahap $k$, gunakan entri pivot $u_{kk}\ne0$ di matriks kerja. Untuk setiap baris $i\gt k$, pengali adalah

```math
m_{ik}=\frac{u_{ik}}{u_{kk}}.
```

Lakukan $R_i\leftarrow R_i-m_{ik}R_k$. Ini meniadakan entri kolom $k$ pada baris $i$.

Matriks elementer operasi itu adalah $T_{ik}(-m_{ik})$. Inversnya $T_{ik}(m_{ik})$. Karena itu tanda yang disimpan di faktor $L$ adalah **pengali positif menurut formula** $m_{ik}$, walaupun pengali tersebut sendiri boleh negatif.

### Contoh utuh $3\times3$

Ambil

```math
A=\begin{bmatrix}
2&1&-1\\
4&5&2\\
-2&2&4
\end{bmatrix}.
```

Eliminasi kolom pertama dengan pengali $m_{21}=4/2=2$, $m_{31}=-2/2=-1$. Lakukan $R_2\leftarrow R_2-2R_1$, $R_3\leftarrow R_3+R_1$:

```math
\begin{bmatrix}
2&1&-1\\
0&3&4\\
0&3&3
\end{bmatrix}.
```

Pivot kedua 3, pengali $m_{32}=1$. Kurangi baris 2 dari baris 3:

```math
U=\begin{bmatrix}
2&1&-1\\
0&3&4\\
0&0&-1
\end{bmatrix}.
```

Simpan pengali di bawah diagonal:

```math
L=\begin{bmatrix}
1&0&0\\
2&1&0\\
-1&1&1
\end{bmatrix}.
```

Periksa:

```math
LU=\begin{bmatrix}
2&1&-1\\
4&5&2\\
-2&2&4
\end{bmatrix}=A.
```

Jika kita menulis operasi $R_3+R_1$, pengali yang disimpan adalah -1, bukan 1. Karena bentuk baku operasi pengurangan adalah $R_3-(-1)R_1$.

### Bukti umum secara blok

Misalkan setelah tahap pertama sampai $k-1$ kita memiliki $A=L^{(k-1)}U^{(k-1)}$. Faktor sementara $L^{(k-1)}$ menyimpan pengali pada kolom-kolom yang telah dikerjakan, sedangkan blok kanan bawah masih identitas. Awalnya $L^{(0)}=I$ dan $U^{(0)}=A$.

Pada tahap $k$ tulis vektor $w$ yang komponennya nol sampai indeks $k$, dan komponen $i\gt k$ adalah $m_{ik}$. Jika $e_k$ vektor dasar kolom ke-$k$, matriks eliminasi seluruh kolom dapat ditulis

```math
M_k=I-we_k^T.
```

Karena $e_k^Tw=0$,

```math
M_k^{-1}=I+we_k^T.
```

Periksa hasil kali: suku linear saling menghapus, dan suku kuadrat nol karena $we_k^Twe_k^T=w(e_k^Tw)e_k^T=0$.

Matriks kerja berikut adalah $U^{(k)}=M_kU^{(k-1)}$. Maka

```math
A=L^{(k-1)}M_k^{-1}U^{(k)}
=L^{(k)}U^{(k)}.
```

Karena $w$ didukung hanya pada indeks sesudah $k$, dan kolom-kolom $L^{(k-1)}$ dari indeks $k$ hingga akhir masih sama dengan kolom identitas,

```math
L^{(k-1)}w=w.
```

Jadi

```math
L^{(k)}=L^{(k-1)}+we_k^T.
```

Artinya satu tahap cukup menaruh pengali $m_{ik}$ pada kolom $k$ faktor $L$; kolom yang telah tersimpan tetap. Invarian berlaku melalui semua tahap.

Setelah eliminasi selesai, $U$ segitiga atas. Faktor $L$ segitiga bawah satuan dengan semua pengali tersimpan, sehingga $A=LU$ terbukti.

### Rumus entri langsung

Hubungan $A=LU$ juga memberi pendekatan perhitungan Doolittle (faktorisasi dengan $l_{ii}=1$). Untuk $j\ge k$,

```math
u_{kj}=a_{kj}-\sum_{s=1}^{k-1}l_{ks}u_{sj}.
```

Untuk $i\gt k$ dan $u_{kk}\ne0$,

```math
l_{ik}=\frac{a_{ik}-\sum_{s=1}^{k-1}l_{is}u_{sk}}{u_{kk}}.
```

Kedua rumus diperoleh dari entri perkalian $LU$ dan struktur segitiga. Mereka tidak menghindari persoalan pivot nol; pembagian tetap memerlukan $u_{kk}\ne0$.

## 4. Syarat tanpa pivoting, kasus singular, dan batas keberadaan LU

Pivoting berarti memilih atau mengganti posisi baris agar memperoleh entri pivot yang layak. Dalam aritmetika tepat, cukup memilih kandidat tak nol. Dalam floating-point, pemilihan pivot bermagnitudo besar sering lebih baik daripada membagi dengan bilangan sangat kecil.

### Tidak semua matriks memiliki LU satuan tanpa pertukaran

Contoh

```math
A=\begin{bmatrix}0&2\\1&3\end{bmatrix}.
```

Misalkan $A=LU$ dengan

```math
L=\begin{bmatrix}1&0\\l&1\end{bmatrix},
\qquad U=\begin{bmatrix}u&v\\0&w\end{bmatrix}.
```

Maka

```math
LU=\begin{bmatrix}u&v\\lu&lv+w\end{bmatrix}.
```

Menyamakan entri $(1,1)$ memberi $u=0$, tetapi entri $(2,1)$ mengharuskan $lu=1$. Kontradiksi.

Matriks $A$ invertibel karena pertukaran baris memberi segitiga atas dengan diagonal 1 dan 2, namun faktorisasi LU jenis ini gagal tanpa pertukaran.

### Syarat untuk kasus invertibel

Untuk matriks invertibel $A$, faktor LU tanpa pertukaran dengan $L$ segitiga bawah satuan dan $U$ segitiga atas invertibel ada tepat jika setiap blok utama kiri atas $A_k$ berukuran $k\times k$ invertibel.

Bukti arah perlu: jika $A=LU$, maka untuk blok kiri atas

```math
A_k=L_kU_k.
```

Kesamaan terjadi karena entri $l_{is}$ dengan $i\le k\lt s$ nol. Faktor $L_k$ invertibel karena diagonal satuan. Faktor $U$ invertibel karena $L$ dan $A$ invertibel, jadi semua entri diagonal $U$, termasuk $k$ entri pertama, bukan nol. Maka $U_k$ invertibel. Hasil kali $A_k$ invertibel.

Bukti arah cukup: jika semua $A_k$ invertibel, entri pertama $a_{11}$ bukan nol. Setelah tahap eliminasi pertama sampai $k-1$, blok $A_k$ diubah oleh operasi baris internal blok tersebut menjadi segitiga atas. Semua pivot terdahulu bukan nol menurut induksi. Jika pivot ke-$k$ nol, blok segitiga atas tersebut singular; operasi baris invertibel berarti $A_k$ juga singular, kontradiksi. Maka setiap pivot ke-$k$ bukan nol. Algoritma pada bagian 3 berhasil tanpa pertukaran.

Teorema ini belum memerlukan determinan; ia memakai sifat invertibilitas matriks segitiga.

### Keunikan LU dalam kasus invertibel

Jika $A=L_1U_1=L_2U_2$ dengan kedua $L_i$ segitiga bawah satuan dan $U_i$ segitiga atas invertibel, maka

```math
L_2^{-1}L_1=U_2U_1^{-1}.
```

Ruas kiri segitiga bawah satuan. Ruas kanan segitiga atas. Matriks yang keduanya segitiga sekaligus diagonal; diagonal satuan membuatnya identitas. Maka $L_1=L_2$ dan $U_1=U_2$.

Syarat diagonal satuan pada $L$ penting. Tanpa normalisasi itu, untuk matriks diagonal invertibel $D$, kita bisa menulis $A=(LD)(D^{-1}U)$ dan mendapat faktor berbeda.

### Kasus singular yang masih memiliki LU

Ambil

```math
A=\begin{bmatrix}1&2\\2&4\end{bmatrix}.
```

Eliminasi tanpa pertukaran menghasilkan

```math
A=\begin{bmatrix}1&0\\2&1\end{bmatrix}
\begin{bmatrix}1&2\\0&0\end{bmatrix}.
```

Faktor $U$ singular karena entri diagonal kedua nol. Faktorisasi tetap benar, tetapi penyelesaian $Ux=y$ tidak otomatis unik.

Bahkan pada matriks singular, faktorisasi mungkin tidak unik:

```math
A=\begin{bmatrix}0&0\\0&3\end{bmatrix}
=\begin{bmatrix}1&0\\c&1\end{bmatrix}
\begin{bmatrix}0&0\\0&3\end{bmatrix}
```

untuk setiap $c\in\mathbb R$.

Jika pivot diagonal nol dan semua entri di bawahnya juga nol, tidak ada yang perlu dieliminasi pada kolom tersebut. Tetapkan pengali tahap itu nol dan lanjutkan ke diagonal berikutnya. Ini dapat menghasilkan faktorisasi LU yang valid pada matriks singular. Jika pivot nol tetapi ada entri di bawahnya bukan nol, algoritma tanpa pertukaran tidak dapat membuat eliminasi kolom menggunakan baris pivot itu.

Perhatikan bahwa $U$ segitiga atas yang singular tidak harus REF. Jika diagonal awal nol dan baris berikutnya mempunyai entri bukan nol di kolom yang sama dengan entri utama baris pertama, struktur segitiga atas bisa tetap berlaku tanpa memenuhi aturan pivot eselon.

### Pembeda rank dan pivoting

Rank yang kurang dari ukuran tidak mengharuskan seluruh proses tanpa swap gagal. Sebaliknya seperti contoh pertama, matriks invertibel dapat membutuhkan swap. Karena itu tiga pertanyaan terpisah:

- apakah $A$ invertibel?
- apakah algoritma LU tanpa pertukaran dapat berjalan?
- apakah suatu faktorisasi LU yang dipilih cukup untuk memperoleh solusi unik?

Untuk kasus invertibel, kita dapat mengatasi kegagalan tanpa swap dengan memasukkan matriks permutasi.

## 5. Faktorisasi PA=LU, pertukaran baris terlambat, dan invarian

### Matriks permutasi

Permutasi berarti mengatur ulang urutan. Matriks permutasi $P$ diperoleh dari identitas dengan mengatur ulang baris. Perkalian $PA$ mengatur ulang baris $A$ sesuai permutasi yang sama.

Jika beberapa pertukaran baris dilakukan, hasil akhirnya adalah hasil kali matriks pertukaran berurutan dari kanan ke kiri. Setiap matriks permutasi invertibel dan $P^{-1}=P^T$. Hal ini karena setiap baris dan kolom mempunyai tepat satu angka 1, sehingga $PP^T=P^TP=I$.

**Teorema.** Setiap matriks persegi invertibel memiliki faktorisasi

```math
PA=LU,
```

dengan $P$ matriks permutasi, $L$ segitiga bawah satuan, dan $U$ segitiga atas invertibel.

### Mengapa pertukaran baris terlambat perlu memperbarui L?

Pada suatu tahap, misalkan kita telah memiliki invarian

```math
PA=LU.
```

Anggap tahap ke-$k$ akan dimulai dan kita harus menukar baris $k$ dengan suatu baris $\ell\ge k$. Tulis matriks pertukaran $S=P_{k\ell}$. Karena $S^2=I$,

```math
(SP)A=SLU=(SLS)(SU).
```

Maka pembaruan yang menjaga invarian ialah

```math
P\leftarrow SP,\qquad U\leftarrow SU,\qquad L\leftarrow SLS.
```

Kolom-kolom $1,\ldots,k-1$ pada $L$ sudah berisi pengali terdahulu. Blok kanan bawah (indeks $k,\ldots,n$) masih identitas. Konjugasi $SLS$ berarti menukar dua baris pengali lama hingga kolom $k-1$, sementara blok identitas tetap identitas. Kita cukup menukar entri lama pada kedua baris tersebut, bukan menukar seluruh baris $L$ yang akan merusak diagonal satuan.

Setelah pertukaran, operasi eliminasi kolom dilakukan seperti bagian 3. Karena blok kanan bawah $L$ masih identitas, tahap baru menaruh pengali pada kolom $k$ tanpa mengubah kolom lain.

### Bukti keberadaan

Awalnya $P=L=I,U=A$, jadi invarian benar. Andaikan kolom-kolom sebelum tahap $k$ sudah mempunyai pivot bukan nol dan entri di bawah pivot nol.

Jika tidak ada kandidat tak nol di kolom $k$ pada baris $k,\ldots,n$, kolom-$k$ hanya mempunyai entri pada $k-1$ baris pertama. Kolom-kolom $1,\ldots,k-1$ juga terbatas pada baris-baris pertama itu dan membentuk blok segitiga atas invertibel berukuran $k-1$. Melalui substitusi balik, setiap vektor dengan komponen nol mulai baris $k$ dapat ditulis sebagai kombinasi kolom terdahulu. Khususnya kolom $k$ menjadi kombinasi kolom sebelumnya.

Tetapi $U=L^{-1}PA$ invertibel, sehingga kolom-kolomnya independen. Kontradiksi. Untuk $k=1$, tidak adanya kandidat berarti kolom pertama seluruhnya nol, yang juga bertentangan dengan invertibilitas.

Jadi kandidat pivot tak nol selalu tersedia. Tukar ke baris $k$ bila perlu, jaga invarian seperti di atas, lalu eliminasi. Dengan induksi, setelah tahap terakhir $U$ segitiga atas dengan seluruh diagonal bukan nol.

Matriks $P$ tetap permutasi dan $L$ segitiga bawah satuan. Teorema terbukti.

Argumen "cukup kumpulkan semua pertukaran di awal" tanpa mengikuti perubahan pada pengali lama tidak cukup menjamin faktor $L$ yang benar. Invarian memberikan alasan apa yang harus diubah pada setiap langkah.

### Contoh lengkap dengan pertukaran setelah tahap pertama

Ambil

```math
A=\begin{bmatrix}
1&2&1\\
2&4&5\\
3&7&8
\end{bmatrix}.
```

Pivot awal 1. Eliminasi dengan pengali $m_{21}=2$, $m_{31}=3$ menghasilkan

```math
U^{(1)}=\begin{bmatrix}
1&2&1\\
0&0&3\\
0&1&5
\end{bmatrix},
\qquad
L^{(1)}=\begin{bmatrix}
1&0&0\\
2&1&0\\
3&0&1
\end{bmatrix}.
```

Pivot kedua nol; tukar baris 2 dan 3. Matriks kerja menjadi

```math
U=\begin{bmatrix}
1&2&1\\
0&1&5\\
0&0&3
\end{bmatrix}.
```

Karena telah ada pengali kolom 1, tukar dua pengali pada kolom ini: $2$ dan $3$. Maka

```math
P=\begin{bmatrix}1&0&0\\0&0&1\\0&1&0\end{bmatrix},
\qquad
L=\begin{bmatrix}1&0&0\\3&1&0\\2&0&1\end{bmatrix}.
```

Pengali kolom 2 untuk baris 3 adalah nol, sebab entri tersebut sudah nol.

Verifikasi:

```math
LU=\begin{bmatrix}
1&2&1\\
3&7&8\\
2&4&5
\end{bmatrix}=PA.
```

Jika kita lupa menukar 2 dan 3 pada kolom pertama $L$, maka baris kedua hasil kali akan mulai dengan 2, padahal baris kedua $PA$ mulai dengan 3. Perhitungan tidak cocok.

### Pilihan pivot

Dalam algoritma tepat, kandidat tak nol mana pun sah. Pivot parsial (*partial pivoting*) memilih kandidat dengan magnitudo maksimum pada kolom aktif, kemudian menukar baris bila diperlukan. Hal ini memastikan pengali di bawah pivot pada kolom tersebut memiliki magnitudo paling banyak 1.

Misalkan kandidat yang tersedia $0.001$ dan 2. Jika menggunakan $0.001$ sebagai pivot lalu menghilangkan entri 2, pengalinya 2000. Jika menggunakan 2 sebagai pivot, pengalinya $0.0005$. Faktor pengali besar dapat memperbesar galat pembulatan dalam operasi berikutnya.

Namun batas pengali tidak sendiri menjamin stabilitas semua masalah. Galat numerik juga dipengaruhi skala matriks, pertumbuhan entri saat eliminasi, kondisi sistem, dan representasi data. Teorema aljabar kita berbicara tentang aritmetika tepat.

### Bentuk algoritma

Mulai dengan $P=I$, $L=I$, $U=A$.

Untuk setiap $k=1,\ldots,n$:

1. pilih baris pivot $p\ge k$ dengan $u_{pk}\ne0$;
2. jika $p\ne k$, tukar baris $k,p$ pada $P,U$ dan tukar entri kedua baris pada kolom-kolom $1,\ldots,k-1$ di $L$;
3. untuk tiap $i\gt k$, hitung $m=u_{ik}/u_{kk}$;
4. simpan $l_{ik}=m$, kemudian lakukan $R_i\leftarrow R_i-mR_k$ pada $U$.

Jika pada tahap 1 tidak ada kandidat, teorema menunjukkan bahwa matriks bukan invertibel. Algoritma ini tidak mengklaim faktorisasi singular umum dalam bentuk yang sama; singularitas perlu penanganan lanjut.

Setelah langkah selesai, uji perkalian $PA=LU$. Dalam aritmetika floating-point, uji tersebut menggunakan norma residual dan toleransi yang sesuai, bukan perbandingan persis sembarang.

## 6. Menggunakan kembali LU untuk banyak ruas kanan

### Menyelesaikan satu sistem

Jika $A=LU$ dan kedua faktor invertibel, persamaan $Ax=b$ ekuivalen dengan

```math
LUx=b.
```

Definisikan variabel perantara $y=Ux$. Selesaikan berurutan

```math
Ly=b,\qquad Ux=y.
```

Pertama substitusi maju, lalu substitusi balik. Kedua langkah unik karena kedua faktor memiliki diagonal bukan nol.

Jika bentuknya $PA=LU$, kalikan persamaan awal dari kiri dengan $P$:

```math
PAx=Pb,\qquad LUx=Pb.
```

Jadi urutannya

```math
Ly=Pb,\qquad Ux=y.
```

Jangan menukar letak $P$ atau menggunakan $b$ tanpa permutasi. Permutasi baris matriks harus diterapkan juga pada ruas kanan.

### Contoh dengan dua ruas kanan

Gunakan faktorisasi dari bagian 3:

```math
L=\begin{bmatrix}1&0&0\\2&1&0\\-1&1&1\end{bmatrix},
\quad
U=\begin{bmatrix}2&1&-1\\0&3&4\\0&0&-1\end{bmatrix},
\quad
A=LU.
```

Sistem pertama dengan $b_1=(3,9,3)^T$.

Dari $Ly=b_1$, peroleh $y_1=3$, $y_2=9-6=3$, $y_3=3+3-3=3$. Jadi $y=(3,3,3)^T$.

Dari $Ux=y$, peroleh $x_3=-3$, $3x_2-12=3$ sehingga $x_2=5$, lalu $2x_1+5+3=3$, sehingga $x_1=-5/2$.

Sistem kedua dengan $b_2=(0,1,2)^T$.

Substitusi maju memberi $y_1=0$, $y_2=1$, $y_3=2-1=1$. Substitusi balik memberi $x_3=-1$, $x_2=5/3$, dan $2x_1+5/3+1=0$, sehingga $x_1=-4/3$.

Periksa langsung:

```math
A\begin{bmatrix}-5/2\\5\\-3\end{bmatrix}
=\begin{bmatrix}3\\9\\3\end{bmatrix},\qquad
A\begin{bmatrix}-4/3\\5/3\\-1\end{bmatrix}
=\begin{bmatrix}0\\1\\2\end{bmatrix}.
```

Faktor $L,U$ tidak dihitung ulang.

### Contoh dengan permutasi

Gunakan matriks dan faktor dari bagian 5. Misalkan $b=(4,13,18)^T$. Setelah pertukaran baris, $Pb=(4,18,13)^T$.

Selesaikan

```math
\begin{bmatrix}1&0&0\\3&1&0\\2&0&1\end{bmatrix}y
=\begin{bmatrix}4\\18\\13\end{bmatrix}.
```

Substitusi maju memberi $y=(4,6,5)^T$. Kemudian dari $Ux=y$:

```math
\begin{aligned}
3x_3&=5,\\
x_2+5x_3&=6,\\
x_1+2x_2+x_3&=4.
\end{aligned}
```

Diperoleh $x_3=5/3$, $x_2=-7/3$, $x_1=7$.

Periksa matriks asli:

```math
A\begin{bmatrix}7\\-7/3\\5/3\end{bmatrix}
=\begin{bmatrix}4\\13\\18\end{bmatrix}.
```

### Banyak ruas kanan sekaligus

Jika $B=[b_1\ \cdots\ b_q]$, carilah matriks solusi $X=[x_1\ \cdots\ x_q]$ yang memenuhi $AX=B$.

Faktorisasi $PA=LU$ menghasilkan

```math
LY=PB,\qquad UX=Y.
```

Setiap kolom dapat diselesaikan secara terpisah dengan faktor yang sama. Ini memperluas teknik matriks augmented panjang: kita menyimpan operasi awal dalam $L,U,P$ alih-alih mengulang proses eliminasi untuk setiap ruas kanan.

### Biaya operasi dan alasan reuse

Untuk sebuah matriks rapat $n\times n$, pada tahap eliminasi sebagian besar entri di blok kanan bawah harus diperbarui. Jika $s=n-k$ adalah ukuran sisa setelah tahap ke-$k$, kira-kira ada $s^2$ pembaruan entri. Jumlah

```math
\sum_{s=1}^{n-1}s^2
=\frac{(n-1)n(2n-1)}6
```

bertumbuh sebanding dengan $n^3$. Pembagian untuk menyusun pengali hanya sebanding dengan $n^2$. Notasi $O(n^3)$ menyatakan kelas batas atas pertumbuhan asimtotik, bukan jumlah operasi persis.

Sebaliknya, satu substitusi maju atau balik membutuhkan jumlah perkalian sebanding dengan

```math
\sum_{i=1}^n(i-1)=\frac{n(n-1)}2.
```

Jadi biayanya $O(n^2)$. Dengan faktor yang disimpan, menyelesaikan $q$ ruas kanan memiliki biaya kasar $O(n^3+qn^2)$, dibandingkan $O(qn^3)$ jika memulai eliminasi terpisah pada setiap ruas kanan.

Perhitungan ini model aritmetika untuk matriks rapat. Matriks jarang, implementasi memori, aritmetika presisi berbeda, dan paralelisme dapat mengubah performa nyata. Tidak ada klaim waktu universal.

### Jika faktor U singular

Bentuk LU singular masih dapat dipakai untuk mengurangi sistem, tetapi substitusi balik tidak boleh membagi dengan nol.

Contoh $A=\begin{bmatrix}1&2\\2&4\end{bmatrix}$ dari bagian 4. Untuk $b=(3,6)^T$, tahap maju memberi $y=(3,0)^T$. Sistem $Ux=y$ menjadi $x_1+2x_2=3$, $0=0$ sehingga tak berhingga solusi. Untuk $b=(3,7)^T$, tahap maju memberi $y=(3,1)^T$, baris terakhir $0=1$ sehingga inkonsisten.

Faktorisasi yang benar tidak otomatis membuat sistem unik. Syarat koefisien tetap harus diperiksa.

### Verifikasi dan residual

Dalam aritmetika tepat, uji dua hal:

```math
PA-LU=0,\qquad Ax-b=0.
```

Matriks atau vektor selisih disebut residual, dari Latin terkait sesuatu yang tersisa. Residual tidak sama dengan galat solusi terhadap solusi tepat: pada komputasi aproksimasi, residual kecil saja belum menjamin galat solusi kecil bila sistem sangat sensitif. Kita tidak mengasumsikan stabilitas numerik hanya dari hasil faktorisasi yang tampak cocok.

## Ringkasan kerja

- Matriks segitiga dapat diselesaikan secara berurutan jika semua diagonal bukan nol.
- Invers hasil kali membalik urutan; invers matriks elementer tetap elementer.
- LU tanpa pertukaran menyimpan pengali eliminasi pada $L$ satuan dan hasil eliminasi pada $U$.
- Jika pertukaran diperlukan, simpan $P$ dan tukar pengali lama pada $L$ secara benar.
- Untuk matriks invertibel, $PA=LU$ selalu dapat diperoleh dengan pivot yang tepat; LU tanpa swap tidak selalu tersedia.
- Setelah faktor disimpan, dua penyelesaian segitiga cukup untuk setiap ruas kanan baru.
- Selalu verifikasi $PA=LU$ dan $Ax=b$, termasuk urutan permutasi.

## Latihan bertahap

### A. Matriks segitiga

1. Klasifikasikan matriks berikut sebagai segitiga bawah, atas, keduanya, atau bukan keduanya:

```math
\begin{bmatrix}1&0\\4&2\end{bmatrix},
\quad
\begin{bmatrix}0&3\\0&0\end{bmatrix},
\quad
\begin{bmatrix}3&0\\0&-1\end{bmatrix},
\quad
\begin{bmatrix}2&1\\4&3\end{bmatrix}.
```

2. Apakah matriks segitiga atas dengan diagonal $(2,-3,0)$ invertibel? Jelaskan.
3. Selesaikan dengan substitusi maju:

```math
\begin{bmatrix}1&0&0\\2&1&0\\-1&3&1\end{bmatrix}y
=\begin{bmatrix}2\\7\\8\end{bmatrix}.
```

4. Selesaikan dengan substitusi balik:

```math
\begin{bmatrix}2&-1&3\\0&4&1\\0&0&-2\end{bmatrix}x
=\begin{bmatrix}7\\-2\\-4\end{bmatrix}.
```

5. Buktikan hasil kali dua matriks segitiga atas berukuran sama merupakan segitiga atas, dan diagonalnya hasil kali diagonal.
6. Hitung invers $\begin{bmatrix}2&0\\4&3\end{bmatrix}$ melalui substitusi maju dengan dua ruas kanan identitas.
7. Berikan matriks segitiga atas yang semua diagonal nol namun rank bukan nol.
8. Buktikan jika matriks segitiga bawah satuan $L$ dan inversnya ada, inversnya juga segitiga bawah satuan.

### B. Invers dan matriks elementer

9. Tuliskan matriks $T_{31}(5)$ berukuran $3\times3$ dan inversnya.
10. Tuliskan $D_2(-4)$ untuk ukuran 3 dan inversnya.
11. Tuliskan $P_{24}$ untuk ukuran 4 dan inversnya.
12. Identifikasi matriks

```math
\begin{bmatrix}
1&0&0&0\\
0&1&0&0\\
0&0&1&0\\
0&-3&0&1
\end{bmatrix}
```

sebagai matriks elementer dan tulis operasi baris serta inversnya.

13. Apakah $T_{13}(2)$ segitiga bawah atau atas? Jelaskan dengan notasi kita.
14. Hitung $T_{21}(3)T_{32}(2)$ dan hasil kali dengan urutan terbalik.
15. Hitung invers hasil kali pada urutan pertama soal 14 tanpa eliminasi.
16. Hitung $P_{12}T_{31}(-2)$ dengan operasi baris. Semua matriks ukuran 3.
17. Jika $A=T_{21}(4)D_3(5)P_{13}$, tuliskan $A^{-1}$ sebagai hasil kali elementer dengan urutan yang tepat.
18. Untuk $A$ invertibel, sederhanakan $(3A)^{-1}A^2$.
19. Untuk $A,B$ invertibel, sederhanakan $B(AB)^{-1}A$.
20. Untuk $A,B$ invertibel, sederhanakan $[2(AB)^{-1}A]^{-1}$.
21. Jika $A=S^{-1}BS$ dengan $A,S$ invertibel, buktikan $B^{-1}=SA^{-1}S^{-1}$.
22. Buktikan bahwa setiap matriks invertibel merupakan hasil kali matriks elementer. Mengapa tidak ada matriks singular yang merupakan hasil kali tersebut?
23. Buktikan identitas $(A^{-1}+B^{-1})^{-1}=A(A+B)^{-1}B$ dengan syarat yang tepat. Berikan contoh kegagalan rumus $(A+B)^{-1}=A^{-1}+B^{-1}$.

### C. Faktorisasi LU

24. Faktorisasikan $A=\begin{bmatrix}3&2\\6&7\end{bmatrix}$ sebagai $LU$.
25. Faktorisasikan $A=\begin{bmatrix}2&-1\\-4&5\end{bmatrix}$ sebagai $LU$.
26. Faktorisasikan

```math
A=\begin{bmatrix}
1&2&3\\
3&8&9\\
2&5&9
\end{bmatrix}.
```

27. Faktorisasikan

```math
A=\begin{bmatrix}
2&1&0\\
0&3&2\\
4&-1&5
\end{bmatrix}.
```

28. Faktorisasikan

```math
A=\begin{bmatrix}
1&2&-1&3\\
2&5&0&7\\
0&0&2&-1\\
1&3&1&5
\end{bmatrix}.
```

29. Jika eliminasi kolom pertama memakai $R_2\leftarrow R_2+3R_1$ dan $R_3\leftarrow R_3-4R_1$, kemudian $R_3\leftarrow R_3+2R_2$, tuliskan faktor $L$.
30. Tunjukkan bahwa jika $w$ nol sampai komponen bersesuaian $k$, matriks $I-we_k^T$ memiliki invers $I+we_k^T$.
31. Jelaskan mengapa kita tidak menormalkan pivot dalam prosedur LU standar dengan $L$ satuan.
32. Buktikan bahwa jika $A$ invertibel dan mempunyai LU dengan $L$ satuan, setiap blok kiri atas persegi $A_k$ invertibel.
33. Buktikan keunikan LU jika $A$ invertibel dan $L$ satuan.
34. Beri contoh matriks invertibel $2\times2$ yang tidak memiliki LU satuan tanpa pertukaran.
35. Faktorisasikan matriks singular $\begin{bmatrix}2&4\\3&6\end{bmatrix}$ dan jelaskan apakah $U$ invertibel.
36. Berikan dua faktorisasi LU satuan yang berbeda dari matriks singular $\begin{bmatrix}0&0\\0&2\end{bmatrix}$.

### D. PA=LU dan pertukaran terlambat

37. Faktorisasikan $PA=LU$ untuk $A=\begin{bmatrix}0&4\\2&3\end{bmatrix}$.
38. Faktorisasikan $PA=LU$ tanpa memilih magnitudo maksimum (cukup gunakan pivot tak nol):

```math
A=\begin{bmatrix}2&1&1\\4&2&5\\6&4&8\end{bmatrix}.
```

39. Pada soal 38, jelaskan dua pengali kolom pertama yang harus ditukar ketika melakukan swap tahap kedua.
40. Jika invarian $PA=LU$ berlaku dan baris aktif ditukar dengan matriks pertukaran $S$, turunkan pembaruan faktor formal.
41. Buktikan mengapa matriks invertibel tidak mungkin menemui kolom pivot aktif yang seluruh entri kandidatnya nol.
42. Pada kolom pivot, kandidat magnitudo $1/10$, 2, dan 5 tersedia. Pilihan mana yang ditentukan pivot parsial? Berapa batas magnitudo pengali dua kandidat lain?
43. Jelaskan mengapa menukar seluruh baris $L$ di tahap kedua dapat merusak faktor segitiga bawah satuan.

### E. Penyelesaian dan verifikasi

44. Gunakan faktor LU dari soal 24 untuk menyelesaikan $Ax=(7,19)^T$.
45. Gunakan kembali faktor soal 24 untuk $Ax=(1,0)^T$.
46. Gunakan faktor $PA=LU$ dari soal 37 untuk menyelesaikan $Ax=(8,10)^T$.
47. Gunakan faktor soal 38 untuk menyelesaikan $Ax=(4,11,18)^T$.
48. Untuk matriks singular soal 35, selesaikan $Ax=(6,9)^T$, kemudian periksa kasus $Ax=(6,8)^T$.
49. Misalkan $PA=LU$ telah diketahui. Jelaskan algoritma untuk menyelesaikan $AX=[b_1\ b_2\ b_3]$ tanpa menghitung faktor lagi.
50. Jelaskan perbedaan residual $Ax-b$ dan galat solusi $x-\widehat x$ jika $\widehat x$ solusi tepat.

## Pembahasan latihan

### A. Matriks segitiga

1. Berturut-turut segitiga bawah saja, segitiga atas saja, keduanya, dan bukan keduanya. Pada kedua jenis segitiga, hanya daerah di satu sisi diagonal yang wajib nol.

2. Tidak. Matriks segitiga persegi invertibel tepat ketika seluruh entri diagonal bukan nol. Entri diagonal terakhir nol, maka singular.

3. $y_1=2$, $y_2=7-4=3$, $y_3=8+2-9=1$. Jadi $y=(2,3,1)^T$.

4. $-2x_3=-4$ memberi $x_3=2$, $4x_2+2=-2$ memberi $x_2=-1$, $2x_1+1+6=7$ memberi $x_1=0$.

5. Jika $i\gt j$, dalam suku $(U_1)_{ik}(U_2)_{kj}$, untuk $k\lt i$ faktor pertama nol; untuk $k\ge i\gt j$ faktor kedua nol. Jadi entri di bawah diagonal hasil kali nol. Jika $i=j$, hanya suku $k=i$ mungkin bukan nol, menghasilkan perkalian diagonal.

6. Ruas kanan $(1,0)^T$ memberi $x_1=1/2$, $x_2=-2/3$. Ruas kanan $(0,1)^T$ memberi $x_1=0,x_2=1/3$. Maka invers

```math
\begin{bmatrix}1/2&0\\-2/3&1/3\end{bmatrix}.
```

7. Contoh $\begin{bmatrix}0&1\\0&0\end{bmatrix}$ memiliki rank 1 karena satu kolom pivot setelah REF, walau diagonal keduanya nol.

8. Untuk kolom ke-$j$ dari invers, selesaikan $Lx=e_j$. Substitusi maju memberi nol pada setiap $i\lt j$, dan $x_j=1$ karena $l_{jj}=1$. Maka invers segitiga bawah satuan.

### B. Invers dan matriks elementer

9. $T_{31}(5)$ adalah identitas dengan tambahan 5 pada entri $(3,1)$. Inversnya identitas dengan -5 pada entri tersebut.

10. $D_2(-4)=\operatorname{diag}(1,-4,1)$ dan inversnya $\operatorname{diag}(1,-1/4,1)$.

11. Matriks pertukaran identitas pada baris 2 dan 4:

```math
P_{24}=\begin{bmatrix}
1&0&0&0\\0&0&0&1\\0&0&1&0\\0&1&0&0
\end{bmatrix}.
```

Invers sama dengan dirinya.

12. $T_{42}(-3)$ melakukan $R_4\leftarrow R_4-3R_2$. Invers $T_{42}(3)$.

13. Segitiga atas satuan, karena entri tambahan berada pada $(1,3)$, di atas diagonal.

14. Urutan pertama dan kedua berturut-turut

```math
\begin{bmatrix}1&0&0\\3&1&0\\0&2&1\end{bmatrix},
\qquad
\begin{bmatrix}1&0&0\\3&1&0\\6&2&1\end{bmatrix}.
```

Berbeda karena urutan kedua menambahkan dua kali baris 2 yang sudah memuat 3 pada kolom 1.

15. Balik urutan: $T_{32}(-2)T_{21}(-3)$, sehingga invers

```math
\begin{bmatrix}1&0&0\\-3&1&0\\6&-2&1\end{bmatrix}.
```

16. Mulai dari identitas dengan -2 pada $(3,1)$, lalu tukar baris 1 dan 2. Hasil

```math
\begin{bmatrix}0&1&0\\1&0&0\\-2&0&1\end{bmatrix}.
```

17. $A^{-1}=P_{13}D_3(1/5)T_{21}(-4)$.

18. $(3A)^{-1}A^2=(1/3)A^{-1}A^2=A/3$.

19. $B(B^{-1}A^{-1})A=I$.

20. Bagian dalam $2B^{-1}A^{-1}A=2B^{-1}$. Inversnya $B/2$.

21. Kalikan $A=S^{-1}BS$ dari kiri dengan $S$ dan kanan dengan $S^{-1}$, mendapat $B=SAS^{-1}$. Karena semua faktor invertibel, $B$ invertibel dan $B^{-1}=SA^{-1}S^{-1}$ melalui pembalikan urutan.

22. Dari reduksi $E_p\cdots E_1A=I$, peroleh $A=E_1^{-1}\cdots E_p^{-1}$. Setiap invers elementer juga elementer. Hasil kali matriks elementer invertibel karena masing-masing memiliki invers, sehingga tidak bisa singular.

23. Jika $A,B,A+B$ invertibel dengan ukuran sama, faktorisasi

```math
A^{-1}+B^{-1}=B^{-1}(A+B)A^{-1}
```

menunjukkan kedua ruas invertibel. Ambil invers, hasil $A(A+B)^{-1}B$. Rumus berbeda $(A+B)^{-1}=A^{-1}+B^{-1}$ gagal untuk $A=3I,B=4I$: ruas kiri $I/7$, ruas kanan $7I/12$.

### C. Faktorisasi LU

24. Pengali $m_{21}=2$. $L=\begin{bmatrix}1&0\\2&1\end{bmatrix}$ dan $U=\begin{bmatrix}3&2\\0&3\end{bmatrix}$. Perkalian mengembalikan $A$.

25. Pengali $m_{21}=-2$. Maka $L=\begin{bmatrix}1&0\\-2&1\end{bmatrix}$, $U=\begin{bmatrix}2&-1\\0&3\end{bmatrix}$.

26. Pengali pertama 3 dan 2. Matriks kerja setelah tahap pertama mempunyai baris $(1,2,3),(0,2,0),(0,1,3)$. Pengali kedua $1/2$.

```math
L=\begin{bmatrix}1&0&0\\3&1&0\\2&1/2&1\end{bmatrix},
\qquad U=\begin{bmatrix}1&2&3\\0&2&0\\0&0&3\end{bmatrix}.
```

27. Pengali pertama 0 dan 2. Matriks kerja menjadi $(2,1,0),(0,3,2),(0,-3,5)$. Pengali kedua -1.

```math
L=\begin{bmatrix}1&0&0\\0&1&0\\2&-1&1\end{bmatrix},
\quad U=\begin{bmatrix}2&1&0\\0&3&2\\0&0&7\end{bmatrix}.
```

28. Tahap pertama pengali 2,0,1; baris baru $(0,1,2,1),(0,0,2,-1),(0,1,2,2)$ di bawah pivot. Tahap kedua pengali 0 dan 1; baris terakhir menjadi $(0,0,0,1)$. Tahap ketiga pengali 0. Maka

```math
L=\begin{bmatrix}1&0&0&0\\2&1&0&0\\0&0&1&0\\1&1&0&1\end{bmatrix},
\quad
U=\begin{bmatrix}1&2&-1&3\\0&1&2&1\\0&0&2&-1\\0&0&0&1\end{bmatrix}.
```

29. Operasi ditulis sebagai pengurangan pengali, sehingga $m_{21}=-3,m_{31}=4,m_{32}=-2$. Maka

```math
L=\begin{bmatrix}1&0&0\\-3&1&0\\4&-2&1\end{bmatrix}.
```

30. Kembangkan perkalian. Suku silang $-we_k^T+we_k^T$ saling meniadakan dan suku kuadrat nol karena $e_k^Tw=0$. Kedua urutan hasil kali sama dengan identitas.

31. Normalisasi pivot adalah perkalian dengan matriks diagonal skala, bukan sekadar eliminasi di bawah diagonal. Jika langkah tersebut ditambahkan, menyimpan hanya pengali penambahan pada $L$ satuan tidak lagi merekam semua operasi yang dilakukan. Faktorisasi standar kita menyimpan diagonal pivot pada $U$.

32. Blok kiri atas $A_k=L_kU_k$ karena entri $L$ di atas diagonal nol. $L_k$ memiliki diagonal satuan. Karena $A$ dan $L$ invertibel, $U$ invertibel; semua diagonal $U$ bukan nol, demikian pula diagonal $U_k$. Kedua faktor blok invertibel, maka $A_k$ invertibel.

33. Dari $L_1U_1=L_2U_2$ diperoleh $L_2^{-1}L_1=U_2U_1^{-1}$. Ruas kiri segitiga bawah satuan, ruas kanan segitiga atas. Keduanya sama dengan identitas, sehingga kedua faktor kiri sama dan kedua faktor kanan sama.

34. Contoh $\begin{bmatrix}0&1\\2&3\end{bmatrix}$. Invers ada karena pivot dapat diperoleh setelah swap. Bila berbentuk $LU$ satuan, $u_{11}=0$ tetapi $l_{21}u_{11}=2$, kontradiksi.

35. Pengali $m_{21}=3/2$ memberi $L=\begin{bmatrix}1&0\\3/2&1\end{bmatrix}$ dan $U=\begin{bmatrix}2&4\\0&0\end{bmatrix}$. Faktor $U$ singular.

36. Gunakan $U=\begin{bmatrix}0&0\\0&2\end{bmatrix}$. Pilihan $L_1=I$ dan $L_2=\begin{bmatrix}1&0\\5&1\end{bmatrix}$ menghasilkan matriks yang sama.

### D. PA=LU dan pertukaran terlambat

37. Tukar dua baris, sehingga $P=\begin{bmatrix}0&1\\1&0\end{bmatrix}$. $PA=\begin{bmatrix}2&3\\0&4\end{bmatrix}$ sudah segitiga atas. Jadi $L=I$ dan $U=PA$.

38. Pivot pertama 2. Pengali 2 dan 3. Setelah eliminasi,

```math
U^{(1)}=\begin{bmatrix}2&1&1\\0&0&3\\0&1&5\end{bmatrix}.
```

Tukar baris 2 dan 3 agar pivot kedua bukan nol, sekaligus tukar pengali 2 dan 3 di kolom pertama $L$. Tidak ada pengali tak nol pada kolom kedua.

```math
P=\begin{bmatrix}1&0&0\\0&0&1\\0&1&0\end{bmatrix},
\quad L=\begin{bmatrix}1&0&0\\3&1&0\\2&0&1\end{bmatrix},
\quad U=\begin{bmatrix}2&1&1\\0&1&5\\0&0&3\end{bmatrix}.
```

Perkalian $LU$ mengembalikan baris $A$ dalam urutan 1,3,2.

39. Pengali yang awalnya milik baris 2 adalah $m_{21}=2$, yang milik baris 3 adalah $m_{31}=3$. Setelah swap, baris 2 berasal dari baris 3, sehingga pengali 3 pindah ke baris 2 dan pengali 2 pindah ke baris 3.

40. Karena $S^2=I$, jika $PA=LU$, maka $(SP)A=SLU=(SLS)(SU)$. Jadi $P'=SP,L'=SLS,U'=SU$. Blok identitas yang belum diproses tidak berubah karena konjugasi.

41. Setelah tahap terdahulu, kolom sebelum $k$ membentuk blok segitiga atas invertibel dan nol di bawahnya. Bila kolom $k$ tidak mempunyai kandidat tak nol pada baris aktif dan berikutnya, kolom itu merupakan kombinasi kolom sebelumnya berdasarkan penyelesaian blok tersebut. Maka $U$ memiliki kolom dependen, padahal $U=L^{-1}PA$ invertibel. Kontradiksi.

42. Pivot parsial memilih 5. Magnitudo pengali kandidat lain $0.1/5=0.02$ dan $2/5=0.4$; keduanya tidak lebih dari 1.

43. Faktor $L$ memiliki diagonal 1 dan semua entri di atas diagonal nol. Menukar seluruh baris 2 dan 3 pada tahap kedua memindahkan entri diagonal dari posisi aslinya sehingga struktur hilang. Tukar hanya pengali pada kolom yang sudah diproses; secara aljabar ini adalah konjugasi $SLS$.

### E. Penyelesaian dan verifikasi

44. Dari $Ly=b$, diperoleh $y_1=7,y_2=19-14=5$. Dari $Ux=y$, $x_2=5/3$ dan $3x_1=7-10/3=11/3$, jadi $x_1=11/9$.

45. $y_1=1,y_2=-2$. Maka $x_2=-2/3$ dan $3x_1=1+4/3=7/3$. Solusi $x_1=7/9,x_2=-2/3$.

46. Tukar ruas kanan $b$ menjadi $Pb=(10,8)^T$. Karena $L=I$, $y=Pb$. Selesaikan $4x_2=8$, jadi $x_2=2$ dan $2x_1+6=10$, jadi $x_1=2$.

47. Ruas kanan $Pb=(4,18,11)^T$. Substitusi maju memberi $y_1=4,y_2=6,y_3=3$. Substitusi balik memberi $x_3=1,x_2=1$, dan $2x_1+1+1=4$, sehingga $x_1=1$. Verifikasi $A(1,1,1)^T=(4,11,18)^T$.

48. Untuk $b=(6,9)^T$, dari $Ly=b$ diperoleh $y_1=6,y_2=9-(3/2)6=0$. Maka $Ux=y$ memberi $2x_1+4x_2=6$, solusi $(3-2t,t)$. Untuk $b=(6,8)^T$, $y_2=-1$ dan baris terakhir $0=-1$, sehingga tidak ada solusi.

49. Bentuk $PB=[Pb_1\ Pb_2\ Pb_3]$. Selesaikan $LY=PB$ per kolom, kemudian $UX=Y$ per kolom. Hasil kolom $X$ adalah tiga penyelesaian sistem tanpa mengulangi faktorisasi.

50. Jika $\widehat x$ solusi tepat, $A\widehat x=b$, sehingga $Ax-b=A(x-\widehat x)$. Residual adalah galat dalam persamaan yang diukur setelah dikalikan matriks; galat solusi adalah selisih vektor sebelum dikalikan. Tidak sama, dan ukuran residual saja tidak otomatis membatasi galat solusi tanpa informasi tentang $A$.

## Evaluasi mandiri

Masing-masing 4 poin, maksimum 40. Target 32/40. Untuk soal faktorisasi, tulis pengali dan verifikasi hasil kali.

1. Selesaikan melalui substitusi maju $Ly=b$ dengan

```math
L=\begin{bmatrix}2&0&0\\-1&3&0\\2&4&-2\end{bmatrix},
\qquad b=\begin{bmatrix}6\\3\\10\end{bmatrix}.
```

2. Buktikan matriks segitiga atas dengan salah satu diagonal nol tidak invertibel, tanpa determinan.
3. Tentukan invers $M=T_{31}(2)D_2(-3)P_{12}$ sebagai hasil kali elementer. Tuliskan alasan urutan terbalik.
4. Faktorisasikan

```math
A=\begin{bmatrix}
2&1&1\\
6&5&2\\
4&3&4
\end{bmatrix}
```

sebagai $LU$ tanpa pertukaran dan verifikasi.

5. Buktikan tidak ada LU satuan tanpa pertukaran untuk $\begin{bmatrix}0&4\\3&2\end{bmatrix}$, meskipun matriks invertibel. Berikan $PA=LU$ yang sesuai.
6. Tentukan $PA=LU$ untuk matriks berikut, menggunakan pivot tak nol pertama yang tersedia:

```math
A=\begin{bmatrix}
1&-1&2\\
3&-3&7\\
2&0&5
\end{bmatrix}.
```

7. Jelaskan dan buktikan invarian pembaruan $P\leftarrow SP$, $U\leftarrow SU$, $L\leftarrow SLS$ saat pertukaran di tahap ke-$k$. Mengapa cukup menukar entri $L$ yang sudah disimpan?
8. Gunakan faktor soal 6 untuk menyelesaikan $Ax=(3,10,7)^T$ dan $Ax=(0,1,2)^T$.
9. Tentukan LU satuan matriks singular $\begin{bmatrix}4&8\\2&4\end{bmatrix}$. Selesaikan $Ax=(8,4)^T$ dan klasifikasikan $Ax=(8,5)^T$.
10. Buktikan jika matriks invertibel mempunyai LU dengan $L$ satuan, faktornya unik. Jelaskan mengapa kesimpulan ini bisa gagal pada matriks singular.

## Pembahasan evaluasi

1. $2y_1=6$ memberi 3. Baris kedua $-3+3y_2=3$ memberi 2. Baris terakhir $6+8-2y_3=10$ memberi $y_3=2$. Solusi $(3,2,2)^T$.

2. Ambil indeks terkecil $k$ dengan $u_{kk}=0$. Tetapkan $x_k=1$ dan semua variabel setelahnya nol. Baris $k$ dan seterusnya memberi nol karena bentuk segitiga dan diagonal nol. Baris sebelum $k$ dapat diselesaikan mundur untuk membuat $Ux=0$ karena semua diagonal sebelumnya bukan nol. Solusi ini bukan nol, maka matriks tidak invertibel.

3. $M^{-1}=P_{12}D_2(-1/3)T_{31}(-2)$. Urutan terbalik dibuktikan melalui hasil kali: invers faktor terakhir membatalkan faktor pertama yang ditemui pada urutan pembatalan, dan seterusnya, sehingga kedua hasil kali dengan $M$ menjadi identitas.

4. Pengali tahap pertama 3 dan 2. Matriks kerja

```math
\begin{bmatrix}2&1&1\\0&2&-1\\0&1&2\end{bmatrix}.
```

Pengali tahap kedua $1/2$. Maka

```math
L=\begin{bmatrix}1&0&0\\3&1&0\\2&1/2&1\end{bmatrix},
\qquad
U=\begin{bmatrix}2&1&1\\0&2&-1\\0&0&5/2\end{bmatrix}.
```

Perkalian $LU$ mempunyai baris $(2,1,1)$, $(6,5,2)$, $(4,3,4)$ sesuai $A$.

5. Jika $A=LU$ satuan, entri $u_{11}=0$ tetapi $l_{21}u_{11}=3$, kontradiksi. Tukar dua baris, menghasilkan $\begin{bmatrix}3&2\\0&4\end{bmatrix}$ yang diagonal tidak nol. Maka $P$ matriks pertukaran, $L=I$ dan $U=PA$. Invertibilitas $A$ berasal dari invertibilitas $P,U$.

6. Tahap pertama memakai pengali 3 dan 2, memberi

```math
U^{(1)}=\begin{bmatrix}1&-1&2\\0&0&1\\0&2&1\end{bmatrix}.
```

Tukar baris 2 dan 3, dan tukar pengali lama pada kolom pertama. Maka

```math
P=\begin{bmatrix}1&0&0\\0&0&1\\0&1&0\end{bmatrix},\quad
L=\begin{bmatrix}1&0&0\\2&1&0\\3&0&1\end{bmatrix},\quad
U=\begin{bmatrix}1&-1&2\\0&2&1\\0&0&1\end{bmatrix}.
```

Perkalian $LU$ menghasilkan baris $(1,-1,2),(2,0,5),(3,-3,7)$, sama dengan $PA$.

7. Kalikan invarian lama dari kiri dengan $S$. Karena $S^2=I$, diperoleh $(SP)A=(SLS)(SU)$. Kedua indeks swap berada di blok kanan bawah yang masih identitas pada $L$. Konjugasi dengan $S$ menjaga blok itu identitas dan hanya menukar baris pengali pada kolom lama. Jadi pertukaran entri yang telah tersimpan mencukupi dan struktur $L$ tetap satuan.

8. Untuk $b_1=(3,10,7)^T$, $Pb_1=(3,7,10)^T$. Selesaikan $Ly_1=Pb_1$: $y_1=(3,1,1)^T$. Substitusi balik memberi $x_3=1,x_2=0,x_1=1$. Verifikasi $A(1,0,1)^T=(3,10,7)^T$.

   Untuk $b_2=(0,1,2)^T$, $Pb_2=(0,2,1)^T$. Hasil substitusi maju $y_2=(0,2,1)^T$. Substitusi balik memberi $x_3=1,x_2=1/2,x_1=-3/2$. Pemeriksaan:

```math
A(-3/2,1/2,1)^T=(0,1,2)^T.
```

9. $L=\begin{bmatrix}1&0\\1/2&1\end{bmatrix}$ dan $U=\begin{bmatrix}4&8\\0&0\end{bmatrix}$. Untuk ruas kanan $(8,4)^T$, substitusi maju memberi $(8,0)^T$, maka $4x_1+8x_2=8$ dan solusi $(2-2t,t)$. Untuk $(8,5)^T$, hasil maju $(8,1)^T$, baris terakhir $0=1$; inkonsisten.

10. Dari dua faktorisasi $L_1U_1=L_2U_2$, karena $A,L_i$ invertibel, kedua $U_i$ invertibel. Maka $L_2^{-1}L_1=U_2U_1^{-1}$, sehingga matriks tersebut sekaligus segitiga bawah satuan dan segitiga atas, yaitu identitas. Jadi kedua faktor sama. Untuk singular, $U_i^{-1}$ mungkin tidak ada dan langkah itu tidak sah. Misalnya $\operatorname{diag}(0,1)$ dapat ditulis $L\,\operatorname{diag}(0,1)$ dengan $L=\begin{bmatrix}1&0\\c&1\end{bmatrix}$ untuk setiap $c$.

### Remediasi

- Soal 1–3 salah: ulangi pembuktian invertibilitas segitiga dan urutan pembatalan operasi.
- Soal 4–5 salah: perhatikan pengali yang tersimpan, termasuk tandanya dan syarat pivot bukan nol.
- Soal 6–8 salah: kerjakan ulang pertukaran terlambat, pertahankan invarian dan permutasikan ruas kanan.
- Soal 9–10 salah: bedakan keberadaan faktorisasi dari invertibilitas faktor dan keunikan solusi.

## Kredit sumber dan batas cakupan

R5a Philip Korman, *Lectures on Linear Algebra and its Applications*, 15 Agustus 2023, Bab 2 §2.3 hlm. cetak 55–62 (PDF 61–68), termasuk seluruh rumpun latihannya. Sumber meliputi invers dari skalar/matriks hasil kali, ketiga invers elementer, segitiga bawah dan atas, penyimpanan pengali, dekomposisi LU, representasi matriks invertibel melalui matriks elementer, substitusi maju/balik, faktorisasi dengan permutasi, keserupaan dan identitas invers.

Penguatan dilakukan pada beberapa batas penting. Pengantar §2.3 hlm. 55 terdengar menjanjikan LU untuk matriks persegi sembarang, sedangkan hlm. 58 membatasi prosedur pada eliminasi tanpa pertukaran; kita memberikan kontracontoh dan membuktikan syarat kasus invertibel. Pada hlm. 57, matriks elementer penambahan baris tidak selalu segitiga bawah: posisi baris tujuan menentukan orientasinya. Petunjuk permutasi hlm. 61 tidak merinci pembaruan pengali di tahap terlambat; invarian $PA=LU$ beserta konjugasi pertukaran membuktikan langkah yang benar.

Latihan dan contoh di naskah ini dibuat secara orisinal. Cakupan LA03.01–LA03.06 telah dibahas. Pembahasan determinan, subruang, perubahan basis formal serta analisis stabilitas numerik lebih lanjut dikerjakan pada unit yang sesuai.
