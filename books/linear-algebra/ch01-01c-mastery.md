# Bab LA 1.1 C — Evaluasi sistem linear dan struktur himpunan solusi

Dalam Basic Math kita telah belajar memanipulasi persamaan. Pada Linear Algebra kita melangkah lebih jauh: mengapa eliminasi sah, bagaimana bentuk suatu himpunan solusi, dan bagaimana membaca sistem melalui kolom matriks.

Evaluasi ini tidak menguji kecepatan menghitung saja. Tunjukkan alasan bahwa operasi menjaga himpunan solusi; periksa semua kasus ketika pivot dapat nol; bedakan kendala terhadap bilangan real dan bilangan bulat.

## 1. Petunjuk

Ada 24 soal utama, masing-masing bernilai empat poin, total 96. Empat tantangan opsional menunggu setelah bagian utama.

Bila perhitungan menggunakan matriks augmented, tulis operasi baris dengan jelas. Garis vertikal di matriks augmented memisahkan koefisien dari ruas kanan; ia bukan operasi pembagian. Untuk sistem yang memiliki solusi tak hingga banyaknya, gunakan parameter bebas dan berikan semua solusi, bukan hanya contoh satu solusi.

## 2. Soal utama

### Kelompok A — Sistem, geometri dan ekuivalensi

1. Selesaikan sistem garis $2x+y=7$ dan $x-y=2$. Tafsirkan solusi geometris.
2. Selesaikan sistem $2x+4y=6$ dan $-x-2y=-3$. Apa geometri himpunan solusi?
3. Apakah sistem $2x+4y=6$ dan $x+2y=4$ konsisten? Jelaskan secara aljabar dan geometris.
4. Temukan persamaan bidang berbentuk $z=ax+by+c$ yang melalui $(0,0,2),(1,0,5),(0,2,0)$. Jelaskan mengapa titik pilihan memastikan koefisien unik pada bentuk yang diasumsikan.
5. Persamaan $2x+4y=3$ memiliki solusi real. Apakah ia memiliki solusi bilangan bulat? Jelaskan perbedaan domain solusi.
6. Buktikan operasi $R_i\leftarrow R_i+\lambda R_j$ (untuk $i\ne j$) menjaga himpunan solusi. Buktikan operasi skala baris harus menggunakan faktor taknol, dan berikan penyangkal jika skala nol diizinkan.

### Kelompok B — Eliminasi, pivot, RREF

7. Selesaikan sistem berikut dengan operasi baris; langkah pertama harus menangani pivot nol.

```math
\begin{cases}
0x+2y-z=3,\\
x+y+z=4,\\
2x-y+z=2.
\end{cases}
```

8. Matriks augmented berikut diberikan. Tentukan konsistensi dan alasan.

```math
\left[\begin{array}{ccc|c}
1&2&0&4\\
0&0&1&3\\
0&0&0&-2
\end{array}\right].
```

9. Temukan seluruh solusi sistem dengan bentuk tangga augmented

```math
\left[\begin{array}{cccc|c}
1&-2&3&1&4\\
0&0&1&-2&5\\
0&0&0&0&0
\end{array}\right].
```

Tandai variabel pivot dan bebas.

10. Tentukan semua nilai real parameter k agar sistem

```math
\begin{cases}
x+y=2,\\
2x+ky=5
\end{cases}
```

memiliki solusi unik atau tidak ada. Berikan formula solusi untuk kasus unik.

11. Periksa apakah matriks berikut berada dalam RREF, dengan mengingat bahwa tidak semua pivot boleh dipaksa terletak di diagonal.

```math
M=\begin{bmatrix}
0&1&2&0&-3\\
0&0&0&1&4\\
0&0&0&0&0
\end{bmatrix}.
```

12. Reduksi matriks augmented berikut ke RREF dan baca solusinya.

```math
\left[\begin{array}{ccc|c}
1&2&-1&1\\
2&5&1&5\\
1&3&2&4
\end{array}\right].
```

### Kelompok C — Vektor, interpretasi matriks dan span

13. Misalkan $u=(1,2,-1)$, $v=(0,3,4)$ dalam $\mathbb R^3$. Hitung $3u-2v$. Apakah operasi $u+(2,3)$ terdefinisi? Jelaskan.
14. Untuk matriks

```math
A=\begin{bmatrix}2&-1&3\\0&4&1\end{bmatrix}
```

dan vektor $x=(1,2,-1)^T$, hitung Ax menggunakan baris dan kemudian menggunakan kombinasi linear kolom.

15. Jika A berukuran $m\times n$, di ruang mana x dan Ax berada? Apakah A dapat dikalikan dengan vektor dalam $\mathbb R^m$ bila $m\ne n$?
16. Periksa apakah $b=(3,1)^T$ berada dalam span $a_1=(1,1)^T,a_2=(2,-1)^T$. Jika ya, tuliskan kombinasinya.
17. Beri contoh dua vektor di $\mathbb R^3$ yang span-nya tidak mencakup $(0,0,1)^T$; buktikan dengan persamaan komponen.
18. Dari definisi perkalian matriks-vektor, buktikan $A(\alpha u+\beta v)=\alpha Au+\beta Av$ untuk setiap u,v berukuran sesuai dan skalar real.

### Kelompok D — Homogen, solusi affine dan banyak ruas kanan

19. Buktikan sistem homogen m persamaan dengan n variabel, $n\gt m$, selalu memiliki solusi nontrivial.
20. Temukan seluruh solusi homogen untuk

```math
A=\begin{bmatrix}1&2&-1\\2&4&-2\end{bmatrix},
\qquad Ax=0.
```

Tuliskan sebagai kombinasi vektor arah bebas.

21. Untuk matriks A yang sama, tentukan semua solusi $Ax=(3,6)^T$. Nyatakan sebagai satu solusi khusus ditambah solusi homogen dari soal 20.
22. Buktikan jika $Ax=b$ konsisten dan p sebuah solusi khusus, maka himpunan seluruh solusi tepat $\{p+z:Az=0\}$.
23. Jika $Ax_1=b$ dan $Ax_2=b$, buktikan $\alpha x_1+\beta x_2$ juga solusi selama $\alpha+\beta=1$. Apakah boleh mengganti syarat koefisien dengan $\alpha+\beta=2$?
24. Gunakan operasi baris yang sama secara bersamaan untuk menyelesaikan kedua ruas kanan berikut.

```math
A=\begin{bmatrix}1&2\\3&1\end{bmatrix},
\qquad b_1=\begin{bmatrix}5\\5\end{bmatrix},
\quad b_2=\begin{bmatrix}1\\3\end{bmatrix}.
```

Tunjukkan mengapa penggabungan ruas kanan sebagai dua kolom tidak mengubah arti sistem.

## 3. Tantangan opsional

**T1.** Buktikan setiap matriks mempunyai paling banyak satu bentuk RREF yang setara baris dengannya. Gunakan ruang kombinasi linear dari baris dan indeks komponen pertama yang tidak nol. Jangan menganggap algoritme eliminasi tertentu pasti selalu memilih pivot dalam urutan yang sama.

**T2.** Misalkan sistem homogen n variabel memiliki bentuk tangga dengan r pivot. Buktikan vektor-vektor solusi khusus yang diperoleh dengan memilih satu variabel bebas bernilai 1 dan variabel bebas lain bernilai 0 adalah independen serta menjangkau setiap solusi. Jangan menggunakan teorema rank-nullity sebagai premis.

**T3.** Buktikan jika sistem $Ax=b$ memiliki dua solusi berbeda, maka sistem memiliki tak hingga solusi real. Apakah pernyataan sama selalu benar jika domain solusi dibatasi pada himpunan bilangan real nonnegatif dan terbatas? Analisis.

**T4.** Pertimbangkan tiga persamaan dalam dua variabel real. Beri tiga contoh berbeda (tidak ada solusi, solusi unik, tak hingga solusi). Kemudian jelaskan mengapa jumlah persamaan dan jumlah variabel saja belum menentukan klasifikasi sistem.

## 4. Pembahasan kelompok A

**1.** Tambahkan kedua persamaan: $3x=9$, maka x=3. Dari persamaan kedua $3-y=2$ memberi y=1. Substitusi ke persamaan pertama: $6+1=7$, benar. Kedua garis berpotongan tepat di $(3,1)$.

**2.** Persamaan kedua adalah persamaan pertama yang dikalikan $-1/2$, sehingga keduanya menyatakan garis sama $x+2y=3$. Tetapkan y=t, maka x=3−2t. Himpunan solusi

```math
\{(3-2t,t):t\in\mathbb R\}.
```

Geometrinya satu garis, dengan setiap titik pada garis memenuhi kedua persamaan.

**3.** Bagi persamaan pertama dengan 2 (nonzero) untuk memperoleh $x+2y=3$. Persamaan kedua memberi $x+2y=4$. Pengurangan memberi $0=1$, kontradiksi. Geometrinya dua garis paralel yang berbeda, sehingga tidak memiliki titik potong.

**4.** Substitusi $(0,0,2)$ memberi $c=2$. Pada $(1,0,5)$, a+c=5 sehingga a=3. Pada $(0,2,0)$, 2b+c=0 sehingga b=−1. Jadi persamaan $z=3x-y+2$. Koefisien masing-masing ditentukan oleh substitusi secara unik. Proyeksi ketiga titik pada bidang xy tidak kolinear; dalam kasus ini bentuk z sebagai fungsi affine terhadap x,y memang dapat ditemukan secara unik.

**5.** Di real, misalnya x=3/2,y=0. Tetapi untuk x,y bulat, $2x+4y$ selalu genap dan 3 ganjil, mustahil. Mengubah domain dari real menjadi bulat mengubah masalah: solusi yang ditemukan melalui eliminasi real masih harus diperiksa terhadap domain bilangan bulat.

**6.** Andaikan semua persamaan lama terpenuhi. Persamaan baris baru R_i adalah jumlah ruas kiri dan ruas kanan persamaan i dengan λ kali persamaan j, sehingga juga terpenuhi. Sebaliknya jika semua persamaan baru terpenuhi, baris j tidak berubah. Operasi $R_i\leftarrow R_i-\lambda R_j$ mengembalikan baris i lama, sehingga semua persamaan lama terpenuhi. Maka kedua himpunan solusi sama.

Untuk skala $\lambda\ne0$, operasi kebalikan ialah skala $1/\lambda$. Untuk λ=0, informasi hilang: $x=1$ berubah menjadi $0=0$, dengan seluruh real sebagai solusi, bukan hanya x=1.

## 5. Pembahasan kelompok B

**7.** Mulai dari matriks augmented, tukar R₁ dan R₂ (pivot kolom pertama nol pada baris pertama awal):

```math
\left[\begin{array}{ccc|c}
1&1&1&4\\
0&2&-1&3\\
2&-1&1&2
\end{array}\right].
```

Operasi $R_3\leftarrow R_3-2R_1$ memberi baris ketiga $(0,-3,-1|-6)$. Lalu $R_3\leftarrow R_3+(3/2)R_2$ memberi $(0,0,-5/2|-3/2)$. Dari baris ketiga, $z=3/5$. Baris kedua memberi $2y=3+3/5=18/5$, jadi $y=9/5$. Baris pertama memberi $x=4-9/5-3/5=8/5$.

Periksa persamaan pertama awal: $2(9/5)-3/5=15/5=3$. Persamaan lain terpenuhi juga; pivot tiga memastikan solusi unik.

**8.** Baris terakhir berarti $0x+0y+0z=-2$, mustahil. Ada pivot atau entri nonnol di kolom augmented yang menjadi kontradiksi; matriks koefisien sendiri tidak harus mempunyai pivot di sana. Sistem tidak konsisten dan tidak memiliki solusi.

**9.** Kolom pivot pertama dan ketiga, sehingga x₂ dan x₄ bebas. Tetapkan $x_2=s,x_4=t$. Baris kedua memberi $x_3=5+2t$. Baris pertama memberi

```math
x_1-2s+3(5+2t)+t=4,
\quad x_1=-11+2s-7t.
```

Himpunan solusi:

```math
x=\begin{bmatrix}-11\\0\\5\\0\end{bmatrix}
+s\begin{bmatrix}2\\1\\0\\0\end{bmatrix}
+t\begin{bmatrix}-7\\0\\2\\1\end{bmatrix},
\qquad s,t\in\mathbb R.
```

Kedua parameter bebas, bukan berarti semua empat variabel dapat dipilih sesuka hati.

**10.** Kurangi baris kedua dengan 2 kali baris pertama: $(k-2)y=1$. Jika k=2, persamaan $0=1$ sehingga tidak ada solusi. Jika k≠2, $y=1/(k-2)$ dan $x=2-1/(k-2)$. Tidak ada kasus tak hingga solusi untuk ruas kanan yang diberikan.

**11.** Ya. Baris nol di bawah, pivot baris pertama di kolom 2, pivot berikutnya kolom 4, masing-masing 1 dan merupakan satu-satunya entri nonnol di kolom pivot. Kolom 1,3,5 bukan pivot. RREF tidak mewajibkan pivot diagonal kecuali situasi persegi dengan rank penuh.

**12.** Operasi $R_2\leftarrow R_2-2R_1$, $R_3\leftarrow R_3-R_1$ menghasilkan

```math
\left[\begin{array}{ccc|c}
1&2&-1&1\\
0&1&3&3\\
0&1&3&3
\end{array}\right].
```

Kurangi baris 3 dengan baris 2. Kurangi baris 1 dengan 2 kali baris 2. RREF:

```math
\left[\begin{array}{ccc|c}
1&0&-7&-5\\
0&1&3&3\\
0&0&0&0
\end{array}\right].
```

Dengan z=t, x=−5+7t dan y=3−3t. Tak hingga solusi.

## 6. Pembahasan kelompok C

**13.** $3u=(3,6,-3)$, $2v=(0,6,8)$, sehingga $3u-2v=(3,0,-11)$. Penjumlahan $u+(2,3)$ tidak terdefinisi dalam ruang koordinat biasa, karena masing-masing vektor memiliki jumlah komponen berbeda.

**14.** Metode baris:

```math
Ax=\begin{bmatrix}2(1)-1(2)+3(-1)\\0(1)+4(2)+1(-1)\end{bmatrix}
=\begin{bmatrix}-3\\7\end{bmatrix}.
```

Metode kolom:

```math
\begin{bmatrix}2\\0\end{bmatrix}
+2\begin{bmatrix}-1\\4\end{bmatrix}
-\begin{bmatrix}3\\1\end{bmatrix}
=\begin{bmatrix}-3\\7\end{bmatrix}.
```

Kedua cara menyatakan aksi linear sama: baris menghitung setiap komponen keluaran, kolom memperlihatkan pengaruh setiap komponen masukan.

**15.** A mempunyai n kolom, sehingga x dalam $\mathbb R^n$. Ia mempunyai m baris, sehingga Ax berada di $\mathbb R^m$. Jika m≠n, vektor dalam $\mathbb R^m$ tidak dapat dikalikan di kanan A sebagai masukan biasa karena panjang tidak cocok.

**16.** Cari c,d dengan

```math
c+2d=3,\qquad c-d=1.
```

Selisih memberi $3d=2$, jadi d=2/3, c=5/3. Maka $b=(5/3)a_1+(2/3)a_2$, termasuk span.

**17.** Ambil $(1,0,0)^T,(0,1,0)^T$. Kombinasi semua skalar c,d adalah $(c,d,0)^T$, yang selalu mempunyai komponen ketiga nol. Tidak dapat memperoleh $(0,0,1)^T$.

**18.** Misalkan entri A adalah $a_{ij}$, i=1,...,m, j=1,...,n. Komponen ke-i dari aksi pada kombinasi linear:

```math
\begin{aligned}
[A(\alpha u+\beta v)]_i
&=\sum_{j=1}^n a_{ij}(\alpha u_j+\beta v_j)\\
&=\alpha\sum_{j=1}^n a_{ij}u_j+
\beta\sum_{j=1}^n a_{ij}v_j\\
&=[\alpha Au+\beta Av]_i.
\end{aligned}
```

Karena komponen sama pada semua indeks i, kedua vektor sama.

## 7. Pembahasan kelompok D

**19.** Eliminasi menghasilkan paling banyak m pivot karena setiap pivot berada di baris berbeda. Karena n&gt;m, sedikitnya satu variabel bebas. Sistem homogen konsisten (vektor nol solusi). Pilih satu variabel bebas menjadi 1 dan yang lain nol; substitusi balik menentukan nilai pivot. Solusi yang dihasilkan tidak nol karena mempunyai komponen bebas 1. Jadi solusi nontrivial ada.

**20.** Baris kedua dua kali pertama. Persamaan tunggal $x_1+2x_2-x_3=0$. Ambil $x_2=s,x_3=t$, maka $x_1=-2s+t$. Seluruh solusi

```math
s\begin{bmatrix}-2\\1\\0\end{bmatrix}
+t\begin{bmatrix}1\\0\\1\end{bmatrix}.
```

Vektor arah bebas diperoleh dari memilih $(s,t)=(1,0)$ dan $(0,1)$.

**21.** Baris kedua konsisten karena ruas kanan 6 adalah dua kali 3. Solusi khusus $p=(3,0,0)^T$. Maka semua solusi

```math
\begin{bmatrix}3\\0\\0\end{bmatrix}
+s\begin{bmatrix}-2\\1\\0\end{bmatrix}
+t\begin{bmatrix}1\\0\\1\end{bmatrix}.
```

Tepat satu himpunan affine (bidang yang tidak melalui asal) karena p bukan nol dan b tidak nol.

**22.** Jika x solusi, $Ax=Ap=b$ sehingga $A(x-p)=0$. Maka x=p+z dengan z homogen. Sebaliknya jika $Az=0$, maka $A(p+z)=Ap+Az=b+0=b$. Jadi dua himpunan saling memuat dan sama.

**23.** Linearitas memberi

```math
A(\alpha x_1+\beta x_2)=(\alpha+\beta)b.
```

Jika jumlah 1, ruas kanan b. Jika jumlah 2, ruas kanan 2b, tidak sama dengan b kecuali b=0. Untuk sistem homogen b=0, kombinasi linear bebas tetap homogen; sistem nonhomogen memerlukan jumlah koefisien 1 agar ruas kanan tetap.

**24.** Gabungkan kedua ruas kanan:

```math
\left[\begin{array}{cc|cc}
1&2&5&1\\
3&1&5&3
\end{array}\right].
```

Operasi $R_2\leftarrow R_2-3R_1$:

```math
\left[\begin{array}{cc|cc}
1&2&5&1\\
0&-5&-10&0
\end{array}\right].
```

Skala baris 2 dengan -1/5, lalu $R_1\leftarrow R_1-2R_2$:

```math
\left[\begin{array}{cc|cc}
1&0&1&1\\
0&1&2&0
\end{array}\right].
```

Solusi pertama $(1,2)^T$ dan kedua $(1,0)^T$. Operasi baris dilakukan secara terpisah namun identik terhadap koefisien dan masing-masing ruas kanan, karena kedua sistem memiliki matriks koefisien sama. Jadi kolom solusi dibaca terpisah.

## 8. Pembahasan tantangan

**T1.** Operasi baris reversibel menjaga ruang yang terdiri dari semua kombinasi linear baris. Jadi setiap RREF dari A mempunyai ruang kombinasi baris yang sama, W.

Dalam RREF, sebut posisi pivot baris nonnol $p_1\lt \cdots\lt p_r$. Setiap vektor nonnol w dalam W adalah kombinasi linear baris. Pilih baris pertama yang koefisiennya taknol; karena baris-baris berikutnya mempunyai nol sebelum pivot masing-masing, komponen taknol pertama w berada tepat di pivot baris terpilih. Sebaliknya, setiap posisi pivot terjadi sebagai komponen taknol pertama salah satu baris. Jadi himpunan posisi pivot dapat dikenali hanya dari W, tidak tergantung bentuk RREF tertentu.

Sekarang andaikan R dan S dua RREF setara baris. Keduanya mempunyai pivot pada posisi yang sama. Untuk setiap baris ke-i nonnol, selisih $R_i-S_i$ berada dalam W. Pada seluruh kolom pivot, selisih nol karena kedua RREF masing-masing mempunyai pola identitas pada kolom-kolom pivot.

Dalam ruang W, vektor kombinasi linear dari baris R dengan semua komponen pivot nol haruslah vektor nol: nilai komponen pivot persis koefisien barisnya. Maka $R_i-S_i=0$ untuk semua i. Jumlah baris nol sama karena posisi pivot sama dan ukuran awal sama. Jadi R=S. Ini bukti keunikan RREF, bukan asumsi bahwa urutan langkah algoritme tunggal.

**T2.** Setelah bentuk tangga, terdapat $n-r$ variabel bebas. Untuk setiap j, pilih variabel bebas ke-j satu dan lainnya nol. Substitusi balik menentukan nilai semua pivot; dengan demikian diperoleh vektor $z_j$.

Bila $\sum_j c_jz_j=0$, lihat komponen bebas ke-i. Di situ $z_i$ bernilai satu dan semua $z_j$ lain nol. Maka c_i=0. Karena berlaku bagi semua i, vektor-vektor independen.

Untuk solusi z sembarang, tulis nilai variabel bebasnya sebagai $s_j$. Vektor $z_*=\sum_j s_jz_j$ juga solusi homogen oleh linearitas. Ia mempunyai semua komponen bebas sama dengan z. Substitusi balik dalam sistem homogen memastikan nilai pivot unik bila variabel bebas ditentukan, sehingga $z_*=z$. Jadi vektor-vektor menjangkau seluruh himpunan solusi.

**T3.** Jika $x_1\ne x_2$ dua solusi, definisikan $x(t)=x_1+t(x_2-x_1)$ untuk setiap real t. Karena $A(x_2-x_1)=0$, $Ax(t)=b$. Untuk $t_1\ne t_2$, selisih $x(t_1)-x(t_2)=(t_1-t_2)(x_2-x_1)\ne0$. Jadi tak hingga solusi berbeda.

Jika domain dibatasi pada kotak real nonnegatif dan terbatas, dua solusi yang ada masih menghasilkan semua titik segmen $x(t)$ untuk $0\le t\le1$, karena kotak konveks. Jadi tetap tak hingga. Namun untuk himpunan terbatas yang bukan konveks, misalnya domain hanya dua titik, argumen segmen tidak berlaku dan mungkin hanya ada dua solusi. Domain penting dan konveksitas tidak boleh diasumsikan tanpa informasi.

**T4.**

- Tidak ada solusi: $x+y=1$, $x+y=2$, $2x+2y=2$. Kontradiksi dua pertama.
- Solusi unik: $x=1$, $y=2$, $x+y=3$. Semua terpenuhi tepat pada $(1,2)$.
- Tak hingga solusi: $x+y=3$, $2x+2y=6$, $-x-y=-3$. Semua persamaan setara dengan satu garis.

Ketiganya sama-sama memiliki tiga persamaan dan dua variabel. Perbedaannya terdapat pada hubungan antarbaris, pivot dan ruas kanan, bukan semata-mata jumlah persamaan.

## 9. Gerbang penguasaan

Ambang 77/96 dan sekurang-kurangnya 17/24 pada tiap kelompok. Tantangan opsional tidak menggantikan syarat kelompok. Jika A atau B belum memenuhi ambang, ulangi bukti operasi reversibel, pivot dan eliminasi. Jika C belum memenuhi, ulangi interpretasi vektor, ukuran matriks dan kombinasi kolom. Jika D belum memenuhi, ulangi hubungan $p+N(A)$ dan konstruksi parametrik dengan variabel bebas.

Sumber aktual: R5a Philip Korman, *Lectures on Linear Algebra and its Applications*, manuskrip 15 Agustus 2023 dari Space pengguna, Ch1 §§1.1–1.4 hlm.1–31 (PDF7–37) termasuk complete forward elimination, contoh dan keluarga latihan. R8 Lang–Murrow, *Geometry: A High School Course*, Ch10 pp295–319, telah diaudit pada Basic Math untuk bahasa vektor dan koordinat. Bukti keunikan RREF dikembangkan orisinal dari operasi reversibel dan struktur pivot, bukan diklaim sebagai teorema yang telah dibuktikan di buku Korman. Semua soal dan solusi disusun baru.

Berikutnya kita akan menganggap matriks sebagai objek aljabar, sehingga operasi pada sistem dapat direpresentasikan sebagai hasil kali, invers, dan komposisi.

[Kembali ke peta Linear Algebra](README.md).
