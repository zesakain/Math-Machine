# Bab LA 5.1 C — Evaluasi determinan, adjugate, orientasi dan blok matriks

Determinan menghubungkan operasi matriks dengan satu bilangan yang memiliki informasi kuat: invertibilitas, orientasi dan skala volume. Tetapi sifatnya bukan sifat penjumlahan bilangan biasa, dan rumus matriks blok tidak dapat ditebak hanya dari pola 2×2 skalar.

Evaluasi ini menuntut pembuktian sifat, perhitungan, dan pemeriksaan hipotesis. Jangan memakai aturan Cramer pada determinan nol; jangan membagi dengan determinan matriks dalam pembuktian yang harus berlaku juga saat singular.

## 1. Petunjuk

Ada 24 soal utama, masing-masing empat poin (total 96), dan empat tantangan opsional. Untuk eliminasi, tulis perubahan determinan setiap kali operasi swap atau skala dilakukan. Gunakan ekspansi kofaktor yang sesuai dan verifikasi tanda.

## 2. Soal utama

### A — Determinan dasar dan struktur

1. Hitung determinan

```math
A=\begin{bmatrix}1&2&0\\0&3&4\\2&0&1\end{bmatrix}
```

melalui ekspansi baris yang paling nyaman.

2. Hitung determinan

```math
T=\begin{bmatrix}2&1&-3&0\\0&-1&4&2\\0&0&3&5\\0&0&0&4\end{bmatrix}.
```

Sebutkan teorema yang digunakan.

3. Misalkan A berukuran 3×3 dengan det A=5. Cari determinan matriks yang diperoleh dari A melalui berturut-turut: tukar baris 1 dan 2, kalikan baris 3 dengan -2, dan tambahkan 7 kali baris 1 pada baris 2.
4. Hitung determinan melalui eliminasi:

```math
B=\begin{bmatrix}1&2&3\\2&5&8\\3&7&12\end{bmatrix}.
```

5. Buktikan determinan matriks dengan dua baris identik adalah nol. Lanjutkan untuk dua baris proporsional (termasuk satu baris nol).
6. Untuk matriks persegi n×n, buktikan faktor det(cA)=cⁿ det A. Bagaimana det(−A) bergantung paritas n?

### B — Sifat global dan bukti

7. Buktikan $\det(AB)=\det A\det B$ menggunakan matriks elementer untuk A invertibel, kemudian tangani A singular.
8. Untuk A 4×4 real dengan $A^T=-A$, apakah det A harus nol? Bandingkan dengan ukuran 3×3; beri contoh atau bukti.
9. Buktikan determinan transpose sama. Gunakan definisi permutasi dan invers permutasi.
10. Hitung determinan Vandermonde

```math
V=\begin{bmatrix}1&a&a^2\\1&b&b^2\\1&c&c^2\end{bmatrix}
```

dengan operasi baris dan faktorisasi, termasuk kasus dua parameter sama.
11. Misalkan $D_n$ determinan tridiagonal n×n dengan diagonal utama 2 dan sub/superdiagonal -1. Buktikan recurrence $D_n=2D_{n-1}-D_{n-2}$ dengan konvensi $D_0=1$, lalu cari $D_n$.
12. Beri penyangkal terhadap $\det(A+B)=\det A+\det B$. Mengapa aturan linear terhadap satu baris tidak sama dengan linearitas terhadap seluruh matriks?

### C — Adjugate, Cramer dan geometri vektor

13. Cari adjugate dan invers

```math
A=\begin{bmatrix}3&1\\2&1\end{bmatrix}
```

dan periksa identitas adjugate.

14. Buktikan identitas $A\operatorname{adj}(A)=(\det A)I$ melalui ekspansi kofaktor. Mengapa bukti ini berlaku juga ketika A singular?
15. Gunakan aturan Cramer untuk menyelesaikan 

```math
\begin{cases}3x+y=7,\\2x+y=5.\end{cases}
```

16. Pertimbangkan sistem $x+2y=3,\,2x+4y=6$. Apakah Cramer memberi solusi unik? Selesaikan cara lain. Bagaimana jika ruas kanan kedua diganti 7?
17. Untuk matriks persegi bilangan bulat yang invertibel di real, buktikan invers memiliki semua entri bulat iff determinannya ±1.
18. Hitung $u\times v$ untuk $u=(1,2,0)^T,v=(0,1,3)^T$. Periksa bahwa cross product orthogonal terhadap u dan v.

### D — Blok, Schur, orientasi dan syarat domain

19. Gunakan u,v dari soal 18 dan $w=(1,0,2)^T$. Hitung $w\cdot(u\times v)$ serta volume paralelipiped terkait. Apa yang terjadi pada tanda bila u dan v dipertukarkan?
20. Untuk blok A,B,C,D kompatibel (A dan D persegi), buktikan determinan matriks block-upper-triangular $\begin{bmatrix}A&B\\0&D\end{bmatrix}$ sama dengan $\det A\det D$.
21. Ambil blok $A_1=\mathrm{diag}(1,2)$, $A_4=\mathrm{diag}(3,4)$, $A_2=A_3=I_2$. Hitung determinan blok matriks $\begin{bmatrix}A_1&A_2\\A_3&A_4\end{bmatrix}$, lalu bandingkan dengan formula $\det A_1\det A_4-\det A_2\det A_3$. Apakah formula itu berlaku umum?
22. Untuk $A=\mathrm{diag}(2,3)$, $D=\mathrm{diag}(5,7)$, $B=C=I_2$, hitung determinan blok dengan komplemen Schur. Tunjukkan syarat invers yang dipakai.
23. Transformasi linear $T:\mathbb R^2\to\mathbb R^2$ diberikan matriks $M=\begin{bmatrix}2&1\\1&3\end{bmatrix}$. Sebuah persegi panjang awal mempunyai sisi panjang 2 dan 3 sejajar sumbu koordinat. Tentukan luas hasil transformasi dan apakah orientasi berubah.
24. Jelaskan syarat agar persamaan determinan yang menyatakan garis melalui dua titik tidak merosot menjadi persamaan identik nol. Beri contoh pada dua titik sama, dan perluas alasan kepada bidang melalui tiga titik.

## 3. Tantangan opsional

**T1.** Untuk n≥2, buktikan $\det\operatorname{adj}(A)=(\det A)^{n-1}$ termasuk matriks singular. Jangan membagi dengan det A pada kasus singular. Apa yang terjadi pada n=1?

**T2.** Buktikan tidak ada matriks persegi real berukuran ganjil yang memenuhi $A^2=-I$.

**T3.** Buktikan identitas Lagrange

```math
\|u\times v\|^2=\|u\|^2\|v\|^2-(u\cdot v)^2
```

untuk u,v real 3 dimensi, dan tafsirkan kesamaan nol.

**T4.** Untuk blok matriks M dengan A persegi invertibel, buktikan rumus komplemen Schur

```math
\det M=\det A\cdot\det(D-CA^{-1}B)
```

melalui perkalian matriks block-lower-triangular. Jelaskan mengapa rumus tidak dapat dipakai dengan membalik A yang singular dan beri contoh bahwa seluruh M masih dapat invertibel.

## 4. Pembahasan A

**1.** Ekspansi baris pertama:

```math
\det A=1(3\cdot1-4\cdot0)-2(0\cdot1-4\cdot2)=3+16=19.
```

Entri ketiga nol sehingga suku ketiga tidak perlu dihitung. Perhatikan tanda kofaktor kedua negatif.

**2.** T upper triangular, sehingga determinan produk diagonal $2(-1)3(4)=-24$. Ini mengikuti definisi permutasi: satu-satunya permutasi yang dapat memberikan hasil kali nonnol pada matriks upper triangular adalah identitas (atau melalui induksi ekspansi kolom pertama).

**3.** Tukar baris mengubah tanda dari 5 ke -5. Skala baris dengan -2 mengalikan det dengan -2, menghasilkan 10. Penambahan kelipatan baris lain tidak mengubah determinan. Jadi det matriks akhir 10.

**4.** Operasi R₂−2R₁ dan R₃−3R₁ menghasilkan

```math
\begin{bmatrix}1&2&3\\0&1&2\\0&1&3\end{bmatrix}.
```

Kemudian R₃−R₂ memberi diagonal 1,1,1. Semua operasi row addition tidak mengubah determinan, maka det B=1.

**5.** Jika dua baris identik, menukar kedua baris tidak mengubah matriks, tetapi menurut sifat determinant swap, hasil determinan berubah tanda. Maka d=−d dan d=0 pada real. Jika dua baris proporsional, misalnya R_j=cR_i untuk i≠j, kurangi cR_i dari R_j; menghasilkan baris nol dan determinant tidak berubah. Determinan dengan baris nol adalah nol (ekspansi pada baris itu). Kasus c=0 sudah termasuk.

**6.** Mengalikan seluruh A dengan skalar c setara mengalikan setiap dari n baris dengan c satu per satu. Multilinearitas memberi faktor c untuk setiap baris, sehingga cⁿ. Ini juga berlaku c=0 untuk n≥1. Maka $\det(-A)=(-1)^n\det A$: sama jika n genap, berubah tanda jika n ganjil.

## 5. Pembahasan B

**7.** Jika A invertibel, A dapat ditulis sebagai produk matriks elementer $E_1\cdots E_k$. Untuk satu matriks elementer E, $\det(EB)=\det E\det B$ mengikuti tiga sifat operasi baris (swap, skala, replacement). Terapkan berulang:

```math
\det(AB)=\det E_1\cdots\det E_k\det B.
```

Produk faktor pertama sama dengan $\det A$ dengan menerapkan argumen yang sama pada identitas.

Jika A singular, rank A&lt;n. Karena C(AB)⊆C(A), rank AB&lt;n sehingga AB singular. Dengan karakterisasi invertibilitas iff det nonzero, kedua sisi persamaan bernilai nol. Tidak ada pembagian oleh det A.

**8.** Untuk n ganjil,

```math
\det A=\det(A^T)=\det(-A)=(-1)^n\det A=-\det A.
```

Maka det A=0. Untuk n genap hubungan hanya det A=det A, tidak menentukan nilai. Contoh 4×4 block diagonal dari dua blok $\begin{bmatrix}0&-1\\1&0\end{bmatrix}$ adalah skew-symmetric dan det=1. Jadi det tidak harus nol pada ukuran genap.

**9.** Definisi permutasi:

```math
\det(A^T)=\sum_{\sigma\in S_n}\operatorname{sgn}(\sigma)
\prod_{i=1}^{n} a_{\sigma(i),i}.
```

Ganti indeks $j=\sigma(i)$, sehingga $i=\sigma^{-1}(j)$. Produk menjadi $\prod_j a_{j,\sigma^{-1}(j)}$. Pemetaan $\sigma\mapsto\sigma^{-1}$ bijektif pada S_n dan tandanya sama. Maka penjumlahan sama dengan det A.

**10.** Kurangi baris kedua dengan pertama, dan baris ketiga dengan pertama. Ekspansi kolom pertama:

```math
\begin{aligned}
\det V&=
\det\begin{bmatrix}
b-a&b^2-a^2\\
c-a&c^2-a^2
\end{bmatrix}\\
&=(b-a)(c-a)
\det\begin{bmatrix}1&b+a\\1&c+a\end{bmatrix}\\
&=(b-a)(c-a)(c-b).
\end{aligned}
```

Faktorisasi baris melalui sifat homogen determinant sah juga saat salah satu faktor nol; tidak membagi antara dua faktor. Bila dua parameter sama, formula nol karena dua baris sama.

**11.** Untuk n≥2, ekspansi pada baris pertama mempunyai dua suku nonnol: 2 kali minor berukuran n−1 yang kembali tridiagonal, serta kofaktor kolom 2. Minor dari menghapus baris 1 kolom 2 memiliki entri pertama kolom pertama -1, dan sisanya nol; ekspansi kolom itu memberi $-D_{n-2}$. Karena entri awal -1 dan tanda kofaktor kolom 2 negatif, kontribusi total ialah $-D_{n-2}$. Jadi $D_n=2D_{n-1}-D_{n-2}$. Dengan $D_0=1,D_1=2$, induksi: jika $D_{n-1}=n,D_{n-2}=n-1$, maka $D_n=2n-(n-1)=n+1$. 

**12.** Ambil A=B=I₂. $\det(A+B)=\det(2I_2)=4$, sedangkan $\det A+\det B=2$. Multilinearitas menyatakan linearitas terhadap satu baris saat baris lainnya tetap. Menambah seluruh matriks sekaligus memperbarui tiap baris dan menimbulkan suku silang dalam ekspansi, sehingga aturan itu tidak menjadi linearitas matriks.

## 6. Pembahasan C

**13.** $\det A=3\cdot1-2\cdot1=1$. Cofactor transpose (adjugate)

```math
\operatorname{adj}(A)=\begin{bmatrix}1&-1\\-2&3\end{bmatrix}.
```

Maka $A^{-1}=\operatorname{adj}(A)/\det A$ sama dengan matriks tersebut. Kedua arah produk menghasilkan I: misal produk kiri memiliki entri (1,1) $3-2=1$, (1,2) $-3+3=0$, (2,1) $2-2=0$, (2,2) $-2+3=1$.

**14.** Definisikan cofactor C_{ij} dan adj(A) dengan entri $(\operatorname{adj} A)_{ji}=C_{ij}$. Entri (i,k) dari produk:

```math
(A\operatorname{adj}A)_{ik}=\sum_j a_{ij}C_{kj}.
```

Jika i=k, definisi ekspansi cofactor baris k memberi det A. Jika i≠k, pandang determinant matriks A dengan baris k diganti baris i. Cofactor pada baris k tidak berubah karena minor menghapus baris tersebut; ekspansi pada baris k memberi jumlah di atas. Matriks baru memiliki dua baris identik, sehingga det nol. Maka produk $(\det A)I$, tanpa syarat det nonzero. Bukti arah adj(A)A analog lewat ekspansi kolom. Untuk formula inverse baru kita menuntut det A taknol.

**15.** Determinan koefisien 1. Ganti kolom x dengan b: det $\begin{bmatrix}7&1\\5&1\end{bmatrix}=2$. Ganti kolom y dengan b: det $\begin{bmatrix}3&7\\2&5\end{bmatrix}=1$. Maka x=2,y=1. Cek $3(2)+1=7$, $2(2)+1=5$.

**16.** Determinan $1\cdot4-2\cdot2=0$, aturan Cramer untuk solusi unik tidak berlaku. Baris kedua adalah dua kali baris pertama, dengan ruas kanan konsisten. Solusi $y=t,x=3-2t$ untuk semua real t. Bila ruas kedua 7, pengurangan R₂−2R₁ memberi 0=1, sehingga tidak konsisten. Determinan nol tidak menentukan mana dari dua kasus tanpa informasi tambahan.

**17.** Bila det A=±1 dan A bilangan bulat, semua minor dan cofactor bulat, sehingga adjugate bulat. Formula inverse adj(A)/det A tetap bulat. Sebaliknya bila A⁻¹ juga matriks bulat, maka det A dan det A⁻¹ adalah bilangan bulat. Produk keduanya 1 karena AA⁻¹=I dan multiplicativity. Satu-satunya pasangan bilangan bulat dengan produk 1 adalah (1,1) dan (−1,−1). Maka det A=±1.

**18.** 

```math
u\times v=\begin{bmatrix}2\cdot3-0\cdot1\\
0\cdot0-1\cdot3\\
1\cdot1-2\cdot0
\end{bmatrix}=\begin{bmatrix}6\\-3\\1\end{bmatrix}.
```

Dot product dengan u adalah 6−6+0=0, dengan v adalah 0−3+3=0. Cross product memang orthogonal terhadap kedua vektor.

## 7. Pembahasan D

**19.** $(1,0,2)\cdot(6,-3,1)=6+0+2=8$. Scalar triple product memberi volume berorientasi 8, sehingga volume geometris 8 unit kubik. Menukar u dan v mengubah cross product menjadi negatif, sehingga scalar triple product -8. Volume absolut tidak berubah.

**20.** Misal A ukuran r×r dan D s×s. Dalam definisi permutasi untuk matriks blok, setiap baris bawah harus memilih kolom blok bawah agar hasil kali tidak nol, karena blok kiri bawah nol. Ada s baris dan s kolom bawah, sehingga mereka memakai seluruh kolom bawah. Baris atas harus memakai kolom kiri atas. Oleh karena itu permutasi yang berkontribusi terpecah menjadi permutasi pada indeks A dan indeks D, dengan tanda produk dari kedua tanda (tidak ada perpindahan lintas blok). Penjumlahan faktor menjadi $\det A\det D$. Tidak membutuhkan invertibilitas A atau D.

**21.** Matriks blok lengkap:

```math
M=\begin{bmatrix}
1&0&1&0\\
0&2&0&1\\
1&0&3&0\\
0&1&0&4
\end{bmatrix}.
```

Tukar urutan baris dan kolom menjadi (1,3,2,4). Kedua pertukaran masing-masing mengubah tanda, gabungan tidak. Hasil block diagonal dari $\begin{bmatrix}1&1\\1&3\end{bmatrix}$ dan $\begin{bmatrix}2&1\\1&4\end{bmatrix}$. Determinan $(3-1)(8-1)=14$.

Formula yang diuji memberi $\det A_1\det A_4-\det I\det I=2\cdot12-1=23$. Tidak sama, bahkan semua blok diagonal/identitas komutatif di contoh ini. Maka formula tidak berlaku untuk blok berukuran lebih dari satu secara umum. Inilah penyangkal spesifik terhadap rumus sumber yang keliru.

**22.** A invertibel karena diagonal 2 dan 3 nonnol. Komplemen Schur:

```math
S=D-CA^{-1}B=\operatorname{diag}(5-1/2,\ 7-1/3)
=\operatorname{diag}(9/2,\ 20/3).
```

Maka det blok $=(2\cdot3)(9/2)(20/3)=180$. Rumus membutuhkan A invertibel dan ukuran komposisi yang kompatibel. D tidak perlu terlebih dahulu invertibel.

**23.** Determinan M=6−1=5 positif. Transformasi mengalikan luas geometris dengan |det M|=5. Luas awal 6, luas hasil 30 unit persegi. Karena tanda determinant positif, orientasi dipertahankan (ditandatangani, bukan sekadar luas nonnegatif).

**24.** Garis melalui dua titik berbeda $(x_1,y_1),(x_2,y_2)$ dapat dinyatakan lewat determinant tiga titik nol:

```math
\det\begin{bmatrix}x&y&1\\x_1&y_1&1\\x_2&y_2&1\end{bmatrix}=0.
```

Jika kedua titik sama, dua baris tetap identik, determinant nol untuk setiap x,y, sehingga tidak menentukan garis tunggal. Untuk bidang melalui tiga titik pada $\mathbb R^3$, vektor selisih antara titik-titik harus independen (ketiganya tidak kolinear). Bila salah satu vektor selisih redundant, rumus determinant empat titik akan identik nol atau tidak memilih bidang unik; memang ada banyak bidang yang memuat garis atau titik.

## 8. Pembahasan tantangan

**T1.** Bila A invertibel, adj(A)=(det A)A⁻¹. Karena ukuran n×n,

```math
\det(\operatorname{adj}A)=(\det A)^n\det(A^{-1})
=(\det A)^{n-1}.
```

Jika A singular, n≥2, setidaknya satu dari dua situasi: rank A≤n−2, sehingga setiap minor (n−1)×(n−1) nol (setiap submatriks ber-rank paling banyak rank A). Maka adj(A)=0. Jika rank A=n−1, dari A adj(A)=0, setiap kolom adj(A) berada di N(A) yang berdimensi 1 (rank-nullity). Maka rank adj(A)≤1&lt;n. Dalam kedua kasus adj(A) singular dan determinannya nol, sama dengan $(\det A)^{n-1}=0$. Tidak ada pembagian det singular.

Untuk n=1, adj(A)=[1] berdasarkan konvensi determinant matriks kosong 1. Jadi tetap det adj(A)=1 untuk A singular 1×1. Rumus pangkat 0 harus dipahami sebagai faktor konstan 1 dari polynomial identity, bukan menganggap determinant adjugate singular otomatis singular.

**T2.** Determinan $A^2=(\det A)^2\ge0$ karena det A real. Tetapi $\det(-I_n)=(-1)^n=-1$ untuk n ganjil. Persamaan A²=−I akan menuntut kuadrat real negatif, mustahil. Untuk ukuran genap, contoh block diagonal rotasi 90° memiliki kuadrat −I, jadi paritas penting.

**T3.** Tuliskan $u=(u_1,u_2,u_3)$, $v=(v_1,v_2,v_3)$. Dari definisi cross,

```math
\|u\times v\|^2=
(u_2v_3-u_3v_2)^2+
(u_3v_1-u_1v_3)^2+
(u_1v_2-u_2v_1)^2.
```

Ekspansi kuadrat menghasilkan semua suku $u_i^2v_j^2$ dengan i≠j serta $-2u_i u_j v_i v_j$ untuk i&lt;j. Sementara

```math
(\sum_i u_i^2)(\sum_j v_j^2)-(\sum_i u_i v_i)^2
```

menghapus suku diagonal $u_i^2v_i^2$ dan menyisakan suku tepat sama. Jadi identitas. Norma cross nol iff cross nol, yaitu kedua vektor searah/berlawanan atau salah satu nol (dependensi). Untuk u,v nonnol, luas jajargenjang $\|u\|\|v\||\sin\theta|$ sama dengan norma cross, sehingga nol bila sudut 0 atau $\pi$.

**T4.** Kalikan M di kiri dengan

```math
L=\begin{bmatrix}I&0\\-CA^{-1}&I\end{bmatrix}.
```

Produk

```math
LM=\begin{bmatrix}A&B\\0&D-CA^{-1}B\end{bmatrix}.
```

Karena L block-lower-triangular berblok diagonal identitas, det L=1. Maka det M=det(LM), dan formula triangular blok memberi $\det A\det(D-CA^{-1}B)$. Hipotesis A invertibel dipakai untuk membuat blok bawah kiri nol melalui invers. Bila A singular, rumus tidak langsung tersedia. Contoh $M=\begin{bmatrix}0&1\\1&0\end{bmatrix}$ mempunyai A=0 singular namun seluruh M invertibel (det -1). Alternatif pivot, swap blok atau syarat invertibilitas D dapat dipakai pada masalah lain.

## 9. Gerbang penguasaan dan sumber

Ambang 77/96 dan sekurang-kurangnya 17/24 tiap kelompok. Bila kelompok A gagal, ulangi tanda dan ledger operasi baris. Bila B gagal, ulangi pembuktian multiplicativity, transpose, dan struktur khusus. Bila C atau D gagal, periksa hipotesis nonzero, singular adjugate, Cramer, serta formula blok yang benar. Jangan menilai luas atau volume hanya melalui angka bertanda tanpa menginterpretasikan nilai absolutnya.

Sumber aktual R5a Philip Korman 15 Agustus 2023, Ch3 §§3.1–3.3.2 hlm.77–102 (PDF83–108), seluruh bab dan keluarga latihan dibaca. Evaluasi memakai contoh dan pembuktian sendiri dari konsep cofactor, sifat determinant, operasi baris, recurrence, adjugate, Cramer, cross product, struktur blok dan komplemen Schur. Penyangkal khusus formula blok p97 memakai matriks diagonal yang memberikan nilai sesungguhnya berbeda, memperlihatkan bahwa kondisi komutativitas blok pun tidak cukup untuk formula tersebut. Koreksi lain mengenai adjugate singular dan syarat garis/bidang dibuktikan secara eksplisit. R8 geometri Lang–Murrow memberikan fondasi orientasi, volume dan vektor dari Basic Math tanpa menghitung ulang unit dasar.

[Kembali ke peta Linear Algebra](README.md).
