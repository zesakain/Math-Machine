# Bab 3.1 C — Evaluasi faktorisasi LU, pemilihan pivot dan struktur eliminasi

Kita telah mengubah eliminasi dari prosedur yang dijalankan ulang menjadi representasi matriks yang menyimpan informasi proses tersebut. Evaluasi ini menuntut kita memahami syarat faktorisasi, membuktikan produk, dan menjelaskan mengapa pivoting serta urutan matriks penting.

## 1. Petunjuk

Ada 24 soal utama bernilai empat poin masing-masing, total 96. Empat tantangan opsional tidak diperhitungkan dalam nilai utama.

Jika menggunakan LU, periksa apakah pivot yang dipakai tidak nol. Bila ada tukar baris, tulis P dan pastikan hasil memenuhi PA=LU, bukan A=LU kecuali memang tidak ada pertukaran. Dalam faktor L, simpan multiplier eliminasi dengan urutan yang benar.

## 2. Soal utama

### A — Segitiga, matriks elementer dan LU

1. Selesaikan sistem lower triangular

```math
\begin{bmatrix}2&0&0\\1&3&0\\-1&2&4\end{bmatrix}
y=\begin{bmatrix}4\\5\\2\end{bmatrix}
```

dengan substitusi maju.

2. Selesaikan sistem upper triangular

```math
\begin{bmatrix}2&1&-1\\0&3&2\\0&0&4\end{bmatrix}
x=\begin{bmatrix}1\\7\\8\end{bmatrix}
```

dengan substitusi balik.

3. Berikan contoh sistem segitiga dengan suatu diagonal nol yang tidak konsisten dan contoh yang mempunyai solusi tak hingga.
4. Tuliskan matriks elementer yang mengurangkan 3 kali baris pertama dari baris kedua untuk matriks dua baris. Tentukan inversnya.
5. Untuk $A=\begin{bmatrix}2&1\\6&4\end{bmatrix}$, peroleh A=LU dengan L unit lower dan U upper.
6. Gunakan LU soal 5 untuk menyelesaikan Ax=(5,16)^T dan memeriksa hasil.

### B — Faktorisasi dan pivoting

7. Faktorkan tanpa pertukaran baris

```math
A=\begin{bmatrix}
2&1&1\\
4&-6&0\\
-2&7&2
\end{bmatrix}
```

sebagai LU. Catat semua multiplier.

8. Gunakan faktor soal 7 untuk menyelesaikan $Ax=(3,-8,10)^T$.
9. Tunjukkan matriks $A=\begin{bmatrix}0&1\\1&1\end{bmatrix}$ tidak mempunyai faktorisasi LU dengan L unit lower, tetapi mempunyai PA=LU dengan P menukar baris.
10. Untuk matriks

```math
A=\begin{bmatrix}1&2&0\\2&4&1\\3&7&1\end{bmatrix},
```

lakukan eliminasi yang membutuhkan pertukaran kedua dan ketiga setelah pivot pertama. Temukan P,L,U.

11. Dalam soal 10, jelaskan mengapa multiplier yang disimpan pada kolom pertama L harus ikut ditukar saat baris 2 dan 3 ditukar. Periksa produk salah bila multiplier tidak dipindahkan.
12. Berikan contoh matriks singular yang memiliki A=LU, dan jelaskan mengapa adanya faktorisasi tidak menjamin sistem Ax=b selalu memiliki solusi unik.

### C — LDU, LDLᵀ dan syarat struktur

13. Untuk U pada faktorisasi soal 5, pecah menjadi DU₀ dengan D diagonal taknol dan U₀ unit upper. Tuliskan faktor LDU₀.
14. Buktikan keunikan faktorisasi LDU ketika L,D,U masing-masing unit lower, diagonal taknol, unit upper.
15. Untuk matriks simetris $A=\begin{bmatrix}4&2\\2&3\end{bmatrix}$, temukan LDLᵀ.
16. Periksa bahwa untuk soal 15, $x^TAx\gt 0$ ketika x≠0, memakai faktor LDLᵀ, bukan menghitung eigenvalue dahulu.
17. Pada matriks simetris $B=\begin{bmatrix}1&2\\2&1\end{bmatrix}$, hitung LDLᵀ. Apakah bentuk kuadratik selalu positif?
18. Jelaskan perbedaan minor utama (*principal*) dan minor utama terdepan (*leading principal*), berikan contoh indeks pada matriks 3×3.

### D — Biaya, kepekaan dan penggunaan faktor

19. Jelaskan mengapa menyelesaikan Ax=b untuk sepuluh ruas kanan berbeda dapat lebih efisien bila LU dihitung hanya sekali.
20. Untuk n×n tanpa pivot nol, berapa kali pembagian multiplier dilakukan dalam eliminasi maju? Nyatakan dalam n.
21. Pada langkah pivot ke-k matriks n×n, bila hanya memperbarui blok trailing, berapa banyak operasi perkalian-pengurangan pasangan diperlukan? Jumlahkan untuk seluruh tahap.
22. Matriks
```math
\begin{bmatrix}\varepsilon&1\\1&1\end{bmatrix}
```
dengan $0\lt \varepsilon\ll1$ memiliki pivot awal kecil. Bandingkan multiplier langkah pertama tanpa pertukaran dan setelah pertukaran baris. Jelaskan implikasi numeriknya tanpa mengklaim bahwa penggantian pivot selalu menghapus semua galat.
23. Dengan aritmetika yang dibulatkan ke tiga angka signifikan setiap tahap, analisis ilustrasi sistem $\varepsilon x+y=1$, $x+y=2$ dengan $\varepsilon=10^{-6}$. Perlihatkan bagaimana eliminasi tanpa swap dapat kehilangan informasi, lalu perlihatkan alasan swap membantu.
24. Bandingkan penyelesaian Ax=b via eliminasi langsung, via LU yang sudah tersedia, dan via A⁻¹. Kapan menyimpan LU lebih masuk akal? Apakah pembentukan invers perlu untuk satu ruas kanan?

## 3. Tantangan opsional

**T1.** Buktikan bila semua minor utama terdepan (leading principal determinants) dari matriks persegi n×n taknol, maka eliminasi tanpa pertukaran memberi LU; dan sebaliknya jika A=LU dengan L unit lower serta U upper invertibel, semua minor utama terdepan taknol. Untuk arah yang memakai determinan, gunakan identitas blok triangular yang akan dibuktikan di LA05; atau berikan argumen ekuivalen via invertibilitas blok terdepan.

**T2.** Pada algoritme PA=LU, jelaskan invariansi $PA=LU$ setelah tukar baris pada tahap k, dengan menulis L parsial blok bawah yang sudah selesai. Mengapa baris L yang sudah mengandung multiplier kolom &lt;k mesti ditukar, tetapi kolom yang belum diisi tidak ditukar sebagai faktor final?

**T3.** Buktikan untuk matriks simetris dengan LDU₀ tanpa pivot nol, U₀=Lᵀ sehingga A=LDLᵀ. Gunakan keunikan LDU.

**T4.** Andaikan A=LDLᵀ dengan L invertibel dan D diagonal real. Buktikan $x^TAx\gt 0$ bagi semua $x\ne0$ jika dan hanya jika semua entri diagonal D positif. Jelaskan mengapa D dengan campuran tanda menghasilkan nilai bentuk kuadratik positif dan negatif.

## 4. Pembahasan A

**1.** Baris pertama memberi $2y_1=4$, jadi $y_1=2$. Baris kedua $2+3y_2=5$, jadi $y_2=1$. Baris ketiga $-2+2(1)+4y_3=2$, jadi $y_3=1/2$. Solusi $y=(2,1,1/2)^T$.

**2.** Mulai dari bawah: $4x_3=8$, x₃=2. Baris kedua $3x_2+4=7$, x₂=1. Baris pertama $2x_1+1-2=1$, x₁=1. Solusi $(1,1,2)^T$.

**3.** Ambil $T=\mathrm{diag}(1,0)$. Sistem $Tx=(0,1)^T$ tidak konsisten karena baris kedua 0=1. Sistem $Tx=(0,0)^T$ punya semua solusi $(0,t)^T$ untuk t real. Diagonal nol sendiri belum menentukan klasifikasi; ruas kanan dan struktur lainnya mempengaruhi.

**4.** Matriks elementer $E=\begin{bmatrix}1&0\\-3&1\end{bmatrix}$. Perkalian kiri mengambil baris kedua baru menjadi R₂−3R₁. Invers menambah kembali 3 kali baris pertama, $E^{-1}=\begin{bmatrix}1&0\\3&1\end{bmatrix}$; kedua produk sama dengan I.

**5.** Multiplier pertama $6/2=3$. Eliminasi R₂−3R₁ menghasilkan $(0,4-3)=(0,1)$. Maka

```math
L=\begin{bmatrix}1&0\\3&1\end{bmatrix},\quad
U=\begin{bmatrix}2&1\\0&1\end{bmatrix}.
```

Perkalian LU menghasilkan A.

**6.** Selesaikan Ly=b: y₁=5, y₂=16−3(5)=1. Kemudian Ux=y: x₂=1, $2x_1+1=5$, x₁=2. Cek Ax=(5,16)^T.

## 5. Pembahasan B

**7.** Pivot 2. Multiplier $m_{21}=4/2=2$, $m_{31}=-2/2=-1$. Setelah eliminasi pertama,

```math
\begin{bmatrix}2&1&1\\0&-8&-2\\0&8&3\end{bmatrix}.
```

Pivot kedua -8, multiplier $m_{32}=8/(-8)=-1$. Tambah baris dua ke baris tiga menghasilkan $(0,0,1)$. Maka

```math
L=\begin{bmatrix}1&0&0\\2&1&0\\-1&-1&1\end{bmatrix},\quad
U=\begin{bmatrix}2&1&1\\0&-8&-2\\0&0&1\end{bmatrix}.
```

Perkalian baris ketiga L terhadap baris U memberi $-(2,1,1)-(0,-8,-2)+(0,0,1)=(-2,7,2)$, dan baris lain cocok.

**8.** Ly=b:

- $y_1=3$.
- $2y_1+y_2=-8$, jadi y₂=−14.
- $-y_1-y_2+y_3=10$, jadi y₃=−1.

Ux=y dari bawah: x₃=−1, $-8x_2-2(-1)=-14$, jadi x₂=2; $2x_1+2-1=3$, jadi x₁=1. Solusi $(1,2,-1)^T$. Periksa A kali vektor memberi $(3,-8,10)^T$.

**9.** Andaikan $A=LU$,

```math
L=\begin{bmatrix}1&0\\\ell&1\end{bmatrix},
\quad U=\begin{bmatrix}u_{11}&u_{12}\\0&u_{22}\end{bmatrix}.
```

Entri (1,1) memaksa u₁₁=0, tetapi entri (2,1) dari LU adalah $\ell u_{11}=0$, bertentangan dengan A₂₁=1. Jadi tidak ada A=LU bentuk ini. Bila P menukar baris, $PA=\begin{bmatrix}1&1\\0&1\end{bmatrix}$ sudah upper; ambil L=I, U=PA.

**10.** Eliminasi pivot pertama 1 memberi multiplier 2 dan 3:

```math
\begin{bmatrix}1&2&0\\0&0&1\\0&1&1\end{bmatrix}.
```

Tukar baris 2 dan 3 sehingga U menjadi

```math
U=\begin{bmatrix}1&2&0\\0&1&1\\0&0&1\end{bmatrix}.
```

Tidak perlu eliminasi tambahan di kolom kedua. Permutasi

```math
P=\begin{bmatrix}1&0&0\\0&0&1\\0&1&0\end{bmatrix}.
```

Multiplier yang disimpan di kolom pertama harus ikut berpindah baris 2 dan 3: 

```math
L=\begin{bmatrix}1&0&0\\3&1&0\\2&0&1\end{bmatrix}.
```

Verifikasi LU mempunyai baris $(1,2,0)$, $(3,7,1)$, $(2,4,1)$, tepat PA.

**11.** Sebelum pertukaran, data 2 dan 3 berkaitan dengan baris asli kedua dan ketiga. Setelah PA mengubah urutan kedua baris, data itu harus mengikutinya. Bila L salah menjadi $\tilde L=\begin{bmatrix}1&0&0\\2&1&0\\3&0&1\end{bmatrix}$, produk $\tilde L U$ mempunyai baris kedua $(2,5,1)$, bukan $(3,7,1)$ dari PA. Jadi faktor kehilangan informasi tentang eliminasi sebelumnya.

**12.** Misal A=diag(1,0)=I·diag(1,0). Ini LU walaupun A singular. Untuk b=(0,1)^T, baris terakhir mustahil; untuk b=(0,0)^T, variasi komponen kedua memberi tak hingga solusi. Faktorisasi tidak menjamin pivot semua taknol. Substitusi balik secara unik memerlukan pivot/diagonal taknol.

## 6. Pembahasan C

**13.** Soal 5 mempunyai $U=\begin{bmatrix}2&1\\0&1\end{bmatrix}$. Ambil

```math
D=\begin{bmatrix}2&0\\0&1\end{bmatrix},\quad
U_0=\begin{bmatrix}1&1/2\\0&1\end{bmatrix}.
```

Maka $U=DU_0$ dan $A=LDU_0$ dengan $L=\begin{bmatrix}1&0\\3&1\end{bmatrix}$.

**14.** Andaikan $LDU=L'D'U'$ dengan L,L' unit lower, U,U' unit upper, D,D' diagonal taknol. Semua faktor invertibel. Kalikan sesuai urutan:

```math
L^{-1}L'=D U(U')^{-1}(D')^{-1}.
```

Ruas kiri unit lower, ruas kanan upper triangular (produk matriks upper triangular/diagonal). Matriks yang sekaligus lower dan upper diagonal; karena ruas kiri unit lower, diagonal semuanya 1, jadi kedua ruas I. Maka L'=L. Diagonal ruas kanan D(D')⁻¹ karena U(U')⁻¹ mempunyai diagonal satu. Karena ruas kanan I, D=D'. Terakhir U=U'. Ini bukan asumsi unik, melainkan konsekuensi dari pola segitiga.

**15.** Multiplier pertama $2/4=1/2$. Setelah eliminasi baris kedua, pivot $3-(1/2)2=2$. Jadi

```math
L=\begin{bmatrix}1&0\\1/2&1\end{bmatrix},\quad
D=\begin{bmatrix}4&0\\0&2\end{bmatrix}.
```

$LDL^T$ adalah A, diperiksa langsung.

**16.** Untuk x≠0, letakkan y=Lᵀx. Karena L invertibel, y≠0. Maka

```math
x^TAx=y^TDy=4y_1^2+2y_2^2\gt 0.
```

Semua diagonal D positif; pembuktian tidak memerlukan eigenvalue.

**17.** Multiplier 2, pivot kedua $1-2\cdot2=-3$. Jadi $L=\begin{bmatrix}1&0\\2&1\end{bmatrix}$, D=diag(1,-3). Bentuk kuadratik $y_1^2-3y_2^2$ dalam koordinat $y=L^Tx$ tidak selalu positif. Karena transformasi invertibel, dapat memilih y=(0,1)^T sehingga nilai -3, atau y=(1,0)^T sehingga +1.

**18.** Minor utama adalah determinan submatriks yang memilih himpunan indeks baris sama dengan himpunan indeks kolom. Misalnya pada 3×3, indeks $\{1,3\}$ membentuk minor utama 2×2 dari baris/kolom 1 dan 3. Minor utama terdepan adalah kasus khusus indeks $\{1,\ldots,k\}$, misalnya submatriks kiri atas 2×2 (indeks $\{1,2\}$). Determinan submatriks dengan baris $\{1,2\}$ dan kolom $\{2,3\}$ bukan minor utama. Kriteria tertentu nanti meminta leading principal minors, bukan semua minor secara sembarang.

## 7. Pembahasan D

**19.** LU menyimpan operasi eliminasi matriks. Setelah faktor dihitung satu kali, setiap ruas kanan baru hanya perlu solusi Ly=b dan Ux=y melalui substitusi segitiga. Mengulang eliminasi dari A bagi setiap b membuang kerja aljabar yang sama. Keuntungan tersebut tidak berarti biaya menyusun faktor nol; ia dapat dibagi ke banyak masalah dengan koefisien sama.

**20.** Pada pivot pertama terdapat n−1 baris di bawah, pivot kedua n−2, dan seterusnya sampai 1. Setiap multiplier diperoleh lewat satu pembagian. Total

```math
(n-1)+(n-2)+\cdots+1=\frac{n(n-1)}2.
```

Ini jumlah pembagian dalam versi tanpa pertukaran/skip, ketika setiap pivot digunakan dan bahkan multiplier nol dihitung sebagaimana algoritme uniform. Implementasi yang melewati operasi nol dapat mengurangi hitungan.

**21.** Pada tahap k, blok trailing memiliki (n−k) baris dan (n−k) kolom; update setiap entri berupa $a_{ij}\leftarrow a_{ij}-m_{ik}a_{kj}$. Ada $(n-k)^2$ pasangan perkalian dan pengurangan. Total

```math
\sum_{k=1}^{n-1}(n-k)^2
=\sum_{j=1}^{n-1}j^2
=\frac{(n-1)n(2n-1)}6.
```

Ini belum memasukkan multiplier divisions, update ruas kanan, pivot search atau pertukaran data. Ia memberi skala kubik untuk eliminasi dense persegi.

**22.** Tanpa pertukaran, multiplier $m=1/\varepsilon$, sangat besar. Setelah swap, pivot pertama 1 dan multiplier $\varepsilon$, kecil. Multiplier besar dapat menguatkan galat pembulatan ketika baris panjang diperbarui. Tukar baris untuk pivot yang lebih besar biasanya mengurangi persoalan itu, tetapi matriks yang sangat peka atau hampir singular masih dapat menyebabkan galat; pivoting bukan jaminan akurasi absolut.

**23.** Eliminasi awal tanpa swap menggunakan multiplier $10^6$. Baris kedua menjadi $(0,1-10^6\,|\,2-10^6)$. Dibulatkan ke tiga angka signifikan, kedua koefisien terakhir menjadi sekitar $-1{,}00\times10^6$. Maka y≈1, dan baris pertama memberi $x\approx(1-1)/10^{-6}=0$, padahal solusi eksak $x=1/(1-10^{-6})$ dekat 1, y juga dekat 1.

Dengan swap, sistem atas $x+y=2$, bawah $\varepsilon x+y=1$. Multiplier $10^{-6}$, baris kedua memberi $(1-\varepsilon)y=1-2\varepsilon$, dibulatkan sekitar y=1. Baris atas memberi x=2−1=1, jauh lebih sesuai solusi. Ini contoh aritmetika terbatas, bukan klaim semua sistem dengan pivoting pasti akurat.

**24.** Untuk satu ruas kanan, eliminasi langsung atau faktor LU sama-sama memungkinkan penyelesaian. Jika LU telah tersedia, hanya substitusi segitiga yang diperlukan. Jika banyak ruas kanan dengan A tetap, menyimpan LU menghindari mengulang eliminasi. Membentuk invers penuh memerlukan menyelesaikan masalah untuk semua kolom identitas dan menyimpan matriks hasil; untuk satu ruas kanan, itu umumnya kerja tambahan yang tidak diperlukan. Kondisi khusus seperti koefisien sangat terstruktur atau kebutuhan invers sebagai objek matematika dapat mengubah pilihan.

## 8. Pembahasan tantangan

**T1.** Ambil blok kiri atas A_k berukuran k×k. Andaikan semua blok terdepan invertibel. Setelah tahap 1 sampai k−1, eliminasi terhadap A_k mempunyai bentuk triangular di bagian k−1 pertama dan menghasilkan pivot ke-k sebagai entri diagonal terakhir. Karena operasi baris pada blok tersebut reversible, blok triangular itu tetap invertibel. Matriks triangular dengan diagonal terakhir nol tidak invertibel (substitusi balik menghasilkan nontrivial kernel atau baris kontradiksi bagi suatu b). Maka pivot ke-k tidak nol. Induksi membuktikan eliminasi tanpa swap berjalan hingga selesai, dan multiplier memberi LU.

Sebaliknya bila A=LU dengan L unit lower dan U upper invertibel, untuk setiap k, blok kiri atas memenuhi $A_k=L_kU_k$ karena pola triangular mencegah kontribusi dari indeks &gt;k pada entri baris/kolom ≤k. L_k unit lower, U_k diagonal taknol (upper invertibel memiliki semua diagonal taknol). Keduanya invertibel, maka A_k invertibel. Ketika teorema determinan dibuktikan, invertibel setara determinan bukan nol; syarat minor utama terdepan taknol pun diperoleh.

**T2.** Setelah r=k−1 pivot, bentuk blok yang bermakna adalah

```math
PA=
\begin{bmatrix}L_{11}&0\\L_{21}&I\end{bmatrix}
\begin{bmatrix}U_{11}&U_{12}\\0&S\end{bmatrix},
```

dengan L₁₁ dan U₁₁ mewakili pivot yang sudah selesai, S blok trailing. Jika perlu permutasi R hanya pada baris trailing, definisikan $Q=\mathrm{diag}(I_r,R)$. Maka

```math
QPA=
\begin{bmatrix}L_{11}&0\\RL_{21}&I\end{bmatrix}
\begin{bmatrix}U_{11}&U_{12}\\0&RS\end{bmatrix}.
```

Periksa lewat perkalian blok: baris atas sama, baris bawah dikalikan R terhadap hasil lama. Jadi P diperbarui dengan Q, S ikut dipermutasi, dan multiplier lama di L₂₁ berpindah sesuai R; blok indentitas tetap I. Kolom multiplier tahap berikutnya belum dihitung, sehingga disimpan nanti dari S yang sudah dipermutasi. Invariansi ini membuktikan langkah swap sah.

**T3.** $A=LDU_0$. Jika A simetris, ambil transpose:

```math
A=A^T=U_0^T D L^T.
```

U₀ᵀ unit lower, D diagonal, Lᵀ unit upper. Ini faktorisasi LDU kedua. Keunikan (soal 14) memberi $L=U_0^T$, sehingga $U_0=L^T$ dan A=LDLᵀ.

**T4.** Karena Lᵀ invertibel, y=Lᵀx berjalan melalui seluruh vektor nonnol saat x berjalan melalui vektor nonnol. Maka $x^TAx=y^TDy=\sum d_i y_i^2$. Jika semua $d_i\gt 0$, setiap y nonnol menghasilkan nilai positif. Jika ada $d_i\le0$, pilih $y=e_i$ yang nonnol; nilai $d_i\le0$, jadi syarat positive definite gagal. Jika ada diag positif dan diag negatif, pilih vektor standar sesuai indeks masing-masing untuk mendapatkan nilai positif dan negatif. Ini menunjukkan sifat bentuk kuadratik dipertahankan oleh perubahan koordinat invertibel melalui congruence; teori lebih lengkap di LA10.

## 9. Gerbang penguasaan dan sumber

Ambang 77/96, minimum 17/24 per kelompok. Jika B gagal, kembali ke pivoting dan invariansi faktor blok sebelum melanjutkan. Jika D gagal, ulangi perbedaan biaya menyusun faktor dan biaya menyelesaikan satu ruas kanan, serta batas keakuratan model pembulatan.

Sumber aktual: R5a Philip Korman 15 Agustus 2023, §2.3 hlm.55–62 dan §3.1 hlm.77–82 (konteks biaya cofactor), R5b manuskrip lengkap penulis 20 Agustus 2023 §7.1 hlm.254–263 (LDU dan LDLᵀ). Semua soal dan contoh angka ditulis baru, pembuktian PA=LU eksplisit memperbaiki detail pertukaran multiplier sebelumnya yang mudah terlewat pada uraian sumber. Sylvester leading principal minors akan diperdalam di LA10 setelah determinan; contoh bentuk kuadratik di sini hanya menggunakan faktor LDLᵀ dan produk matriks.

[Kembali ke peta Linear Algebra](README.md).
