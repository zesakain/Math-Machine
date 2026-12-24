# Bab 3.1 B — LDU, LDL-transpos, dan biaya eliminasi

## Mengapa memisahkan matriks?

Pada bagian sebelumnya, kita mempelajari faktorisasi $A=LU$ menggunakan eliminasi. Matriks $L$ menyimpan pengali eliminasi, sedangkan $U$ menyimpan hasil berbentuk segitiga atas.

Sekarang kita ingin memisahkan satu unsur tambahan: nilai pivot. Jika $A$ simetris, pemisahan ini juga menyingkap struktur bentuk kuadratik $x^TAx$. Kita kemudian akan menghitung secara matematis berapa banyak operasi aritmetika yang diperlukan oleh beberapa metode penyelesaian sistem.

Prasyarat: operasi matriks, invers, eliminasi maju, substitusi maju dan mundur, faktorisasi LU (termasuk permutasi baris), dan operasi bilangan real.

## 1. Faktorisasi LDU, LDL-transpos, dan syarat pivot (LA03.07)

**Faktorisasi** (*factorization*, dari Latin *factor*, pelaku atau pembuat, dari *facere*, membuat) berarti merepresentasikan suatu objek sebagai hasil kali beberapa faktor menurut aturan operasi yang sah.

**Pivot** (*pivot*, dari bahasa Prancis *pivot*, poros) adalah entri yang dipilih sebagai poros eliminasi. Di sini kita menggunakan pivot pada diagonal hasil eliminasi, tanpa pertukaran baris.

### Memisahkan diagonal dari LU

Asumsikan $A\in\mathbb R^{n\times n}$ dapat dieliminasi tanpa pertukaran baris, dan semua pivot diagonal tidak nol. Maka

```math
A=LU_0,
```

dengan $L$ segitiga bawah berdiagonal satu dan $U_0$ segitiga atas. Tuliskan pivot-pivot sebagai $d_i=(U_0)_{ii}$ dan bentuk matriks diagonal

```math
D=\operatorname{diag}(d_1,\ldots,d_n).
```

Karena semua $d_i\ne0$, matriks $D$ memiliki invers $\operatorname{diag}(1/d_1,\ldots,1/d_n)$.

Definisikan

```math
U=D^{-1}U_0.
```

Matriks $U$ ini juga segitiga atas. Setiap baris $i$ dari $U_0$ dibagi oleh $d_i$ sehingga setiap diagonal $U$ menjadi satu. Mengalikan kembali dengan $D$ memberi $U_0=DU$. Dengan demikian,

```math
A=LDU.
```

Huruf $L,D,U$ berturut-turut berasal dari istilah Inggris *lower triangular*, *diagonal*, dan *upper triangular*. Kedua faktor segitiga $L$ dan $U$ di sini memiliki satu pada diagonal; karena itu keduanya disebut **segitiga satuan**.

Perhatikan perubahan notasi. Faktor atas dari LU biasa adalah $U_0$ dan dapat memiliki diagonal selain satu. Faktor atas dari LDU adalah $U$; ia memiliki diagonal satu. Pembedaan ini mencegah kekeliruan saat menghitung.

### Contoh LDU nonsimetris

Ambil matriks

```math
A=\begin{pmatrix}
2&6&-4\\
4&15&1\\
-2&-3&9
\end{pmatrix}.
```

Pivot pertama adalah 2. Untuk meniadakan entri di bawahnya, terapkan $R_2\leftarrow R_2-2R_1$ dan $R_3\leftarrow R_3+R_1$.

```math
\begin{pmatrix}
2&6&-4\\
0&3&9\\
0&3&5
\end{pmatrix}.
```

Pivot kedua ialah 3. Terakhir, $R_3\leftarrow R_3-R_2$ menghasilkan

```math
U_0=\begin{pmatrix}
2&6&-4\\
0&3&9\\
0&0&-4
\end{pmatrix}.
```

Pengali eliminasi adalah $\ell_{21}=2$, $\ell_{31}=-1$, dan $\ell_{32}=1$. Dengan demikian,

```math
L=\begin{pmatrix}1&0&0\\2&1&0\\-1&1&1\end{pmatrix},
\qquad D=\begin{pmatrix}2&0&0\\0&3&0\\0&0&-4\end{pmatrix}.
```

Bagi setiap baris $U_0$ dengan pivot yang sesuai:

```math
U=\begin{pmatrix}1&3&-2\\0&1&3\\0&0&1\end{pmatrix}.
```

Periksa hasil dengan mengalikan $DU=U_0$, kemudian $LU_0=A$. Kita tidak menebak faktor dari tampilan awal matriks; kita menemukannya dari langkah yang dapat diperiksa.

### Mengapa faktorisasi ini tunggal?

Andaikan terdapat dua faktorisasi dengan syarat yang sama,

```math
A=LDU=\widetilde L\widetilde D\widetilde U,
```

dan semua entri diagonal $D,\widetilde D$ tidak nol. Matriks segitiga satuan dapat dibalik. Invers matriks segitiga bawah tetap segitiga bawah, dan invers matriks segitiga atas tetap segitiga atas. Kita dapat membuktikan sifat ini dengan menyelesaikan setiap kolom dari persamaan $LX=I$ melalui substitusi maju, atau $UX=I$ melalui substitusi mundur.

Kalikan persamaan dari kiri dengan $\widetilde L^{-1}$, dari kanan dengan $U^{-1}D^{-1}$.

```math
\widetilde L^{-1}L
=\widetilde D\widetilde U U^{-1}D^{-1}.
```

Ruas kiri berbentuk segitiga bawah satuan. Ruas kanan berbentuk segitiga atas. Karena kedua ruas sama, semua entri di luar diagonal harus nol. Diagonal ruas kiri satu, sehingga matriks bersama itu adalah $I$.

Maka $\widetilde L^{-1}L=I$, yaitu $L=\widetilde L$. Kembali ke persamaan awal dan batalkan faktor $L$. Kita memperoleh

```math
DU=\widetilde D\widetilde U.
```

Diagonal kedua ruas adalah diagonal masing-masing $D$ dan $\widetilde D$, sehingga $D=\widetilde D$. Karena $D$ memiliki invers, $U=\widetilde U$.

**Ketunggalan selalu bersyarat.** Jika kita menghapus ketentuan diagonal satu pada $L,U$, skala faktor dapat dipindahkan. Jika diagonal $D$ boleh nol, argumen pencoretan tadi tidak berlaku.

### Minor utama, minor utama terdepan, dan syarat LDU

Kata **minor** berasal dari Latin *minor*, lebih kecil. Minor adalah determinan suatu submatriks persegi. Submatriks berarti susunan yang diperoleh dengan mengambil sejumlah baris dan kolom dari matriks awal.

**Minor utama** (*principal minor*) mengambil himpunan indeks baris dan kolom yang sama. Misalnya, dari suatu matriks $4\times4$, memilih indeks 1 dan 3 menghasilkan submatriks utama

```math
\begin{pmatrix}a_{11}&a_{13}\\a_{31}&a_{33}\end{pmatrix}.
```

**Minor utama terdepan** (*leading principal minor*) selalu mengambil kelompok awal indeks, yaitu 1 sampai $k$ untuk suatu $k$. Kita tulis $A_k=A_{\{1,\ldots,k\},\{1,\ldots,k\}}$ dan $\Delta_k=\det(A_k)$. Tetapkan $\Delta_0=1$ sebagai konvensi. Determinan baru akan dipelajari secara lengkap pada LA05; di sini kita hanya membutuhkan sifat bahwa determinan matriks segitiga sama dengan produk diagonal dan perkalian baris oleh eliminasi penambahan tidak mengubah determinan. Sifat-sifat itu dibuktikan pada bab determinan, bukan diasumsikan tanpa batas.

Jika $A=LDU$ dengan pivot bukan nol, blok awal $A_k$ sama dengan $L_kD_kU_k$. Mengapa? Entri $(i,j)$ dengan $i,j\le k$ tidak membutuhkan suku di luar blok awal, karena pada perkalian $LD U$ entri $L_{i\ell}$ nol ketika $\ell\gt i$.

Alternatif membaca blok awal ialah melakukan eliminasi langsung pada $A_k$: urutan pivot dan eliminasi pada bagian awal sama dengan eliminasi blok awal $A$. Maka

```math
\Delta_k=d_1d_2\cdots d_k.
```

Oleh karena itu,

```math
d_k=\frac{\Delta_k}{\Delta_{k-1}}.
```

Semua minor utama terdepan harus bukan nol. Sebaliknya, jika setiap $\Delta_k\ne0$, kita dapat membuat LDU tanpa pertukaran baris. Buktinya dengan induksi: pivot pertama adalah $d_1=\Delta_1$. Jika pivot sebelumnya bukan nol, eliminasi sampai tahap $k$ sah. Determinan blok $k$ setelah eliminasi tahap sebelumnya adalah $\Delta_{k-1}d_k=\Delta_k$. Karena keduanya bukan nol, pivot $d_k$ juga bukan nol.

Jadi kondisi **seluruh** minor utama terdepan bukan nol ekuivalen dengan adanya LDU diagonal tak singular, tanpa pertukaran baris. Tidak cukup hanya memeriksa $\det(A)\ne0$.

### Apa yang terjadi jika pivot nol?

Pertimbangkan

```math
A=\begin{pmatrix}0&2\\2&3\end{pmatrix}.
```

Determinannya $-4$, sehingga $A$ nonsingular. Namun pivot pertama nol. Faktorisasi $LDU$ dengan $D$ diagonal tak singular tidak mungkin: entri kiri atas hasil kali tiga faktor tersebut sama dengan $d_1$, padahal $a_{11}=0$. Jika kita hanya menginginkan LU biasa, pertukaran baris memecahkan kendala ini.

Pertukarkan baris pertama dengan kedua memakai $P=\begin{pmatrix}0&1\\1&0\end{pmatrix}$. Lalu

```math
PA=\begin{pmatrix}2&3\\0&2\end{pmatrix}.
```

Matriks ini langsung dapat dipecah menjadi $L=I_2$, $D=\operatorname{diag}(2,2)$ dan $U=\begin{pmatrix}1&3/2\\0&1\end{pmatrix}$. Faktorisasi itu adalah $PA=LDU$, bukan $A=LDU$.

Jika matriks singular, beberapa pemfaktoran mungkin masih ada tetapi tidak memenuhi semua syarat ketunggalan. Contoh $A=\operatorname{diag}(0,1)$ memiliki faktorisasi $I A I$. Dengan $D=A$, mengambil $L=\begin{pmatrix}1&0\\s&1\end{pmatrix}$ dan $U=I$ untuk sembarang $s$ juga menghasilkan $LD U=A$. Jadi faktor-faktornya tidak tunggal.

### LDL-transpos: ketika matriks simetris

Jika $A^T=A$ dan LDU dengan pivot bukan nol ada, transpos faktorisasi memberikan

```math
A=A^T=(LDU)^T=U^TDL^T.
```

Faktor $U^T$ adalah segitiga bawah satuan, $D^T=D$ adalah diagonal, dan $L^T$ adalah segitiga atas satuan. Jadi ruas kanan merupakan LDU lain dari $A$ dengan syarat yang sama. Ketunggalan mengharuskan $U^T=L$, atau $U=L^T$.

Hasil pentingnya:

```math
A=LDL^T.
```

Tanda $T$ berarti transpos, bukan pangkat atau invers. Tidak ada syarat semua $d_i$ positif; yang kita perlukan di sini ialah semua pivot bukan nol.

Contoh:

```math
S=\begin{pmatrix}4&2&-4\\2&-2&2\\-4&2&3\end{pmatrix}.
```

Pivot pertama 4. Pengali untuk baris kedua $1/2$ dan untuk baris ketiga $-1$. Setelah kedua operasi eliminasi, hasilnya

```math
\begin{pmatrix}4&2&-4\\0&-3&4\\0&4&-1\end{pmatrix}.
```

Pivot kedua $-3$, sehingga pengali eliminasi terakhir $-4/3$. Pivot ketiga ialah

```math
-1-\left(-\frac43\right)4=\frac{13}{3}.
```

Faktor-faktornya:

```math
L=\begin{pmatrix}1&0&0\\1/2&1&0\\-1&-4/3&1\end{pmatrix},
\quad D=\operatorname{diag}(4,-3,13/3).
```

Dengan mengalikan $LDL^T$ kita memperoleh $S$ kembali. Matriks ini simetris tetapi memiliki pivot negatif dan positif. Tidak semua matriks simetris memiliki diagonal positif, dan simetri saja tidak menjamin bahwa LDL-transpos tanpa pivot blok selalu ada.

### Bentuk kuadratik dan tanda pivot

Untuk $x\in\mathbb R^n$, tetapkan $y=L^Tx$. Karena $L^T$ dapat dibalik, $y\ne0$ tepat ketika $x\ne0$.

```math
x^TAx=x^TLDL^Tx=y^TDy
=\sum_{i=1}^{n}d_i y_i^2.
```

Dari identitas ini kita dapat membaca tanda bentuk kuadratik. Jika semua $d_i\gt 0$, bentuknya positif untuk setiap $x\ne0$. Jika semua $d_i\lt 0$, bentuknya negatif untuk setiap $x\ne0$. Jika ada pivot positif dan negatif, memilih $y=e_i$ pada posisi yang berbeda menghasilkan tanda positif dan negatif.

Perhatikan bahwa kita tidak membuktikan bahwa $d_i$ adalah nilai eigen $A$. Umumnya itu salah. Kita juga belum membuktikan kriteria Sylvester umum untuk matriks definit positif dan negatif tanpa terlebih dahulu mengasumsikan faktorisasi. Bab tentang definit positif akan membahas kriteria itu dari dua arah, termasuk hubungan dengan minor utama terdepan dan kondisi semidefinit.

### Menyelesaikan sistem melalui LDU

Jika $A=LDU$ dan semua pivot bukan nol, kita selesaikan $Ax=b$ dalam tiga tahap:

1. Cari $z$ dari $Lz=b$ dengan substitusi maju.
2. Cari $w$ dari $Dw=z$ melalui pembagian $w_i=z_i/d_i$.
3. Cari $x$ dari $Ux=w$ dengan substitusi mundur.

Untuk matriks simetris, langkah ketiga adalah $L^Tx=w$. Karena ketiga tahap memiliki solusi tunggal, keseluruhan sistem juga memiliki solusi tunggal.

Sebagai contoh gunakan

```math
A=\begin{pmatrix}2&4\\4&5\end{pmatrix}
=\begin{pmatrix}1&0\\2&1\end{pmatrix}
\begin{pmatrix}2&0\\0&-3\end{pmatrix}
\begin{pmatrix}1&2\\0&1\end{pmatrix},
\quad b=\begin{pmatrix}10\\14\end{pmatrix}.
```

Dari $Lz=b$ diperoleh $z_1=10$ dan $z_2=14-20=-6$. Lalu $w_1=10/2=5$, $w_2=(-6)/(-3)=2$. Terakhir dari $Ux=w$ kita memperoleh $x_2=2$ dan $x_1=5-4=1$. Pemeriksaan langsung memberi $A(1,2)^T=(10,14)^T$.

**Dasar pengetahuan.** Eksistensi dan ketunggalan adalah teorema dengan syarat khusus, bukan kesimpulan dari satu contoh. Tanda pivot memberi informasi tentang bentuk kuadratik melalui perubahan variabel yang dapat dibalik. Jika syarat pivot gagal, kita harus memilih metode lain atau menjelaskan keterbatasannya, bukan menyatakan semua matriks dapat difaktorkan dengan bentuk yang sama.

## 2. Biaya operasi, struktur, dan ketelitian aritmetika (LA03.08)

Di bagian ini, kata **biaya** berarti jumlah operasi aritmetika dalam suatu prosedur matematika. Ini bukan waktu eksekusi pada perangkat tertentu. Perhitungan ini merupakan model: satu penjumlahan, pengurangan, perkalian, atau pembagian masing-masing dihitung sebagai satu operasi.

Ukuran model ini tidak meliputi perpindahan data, memori perangkat, paralelisme, representasi bilangan atau faktor lain. Kita tidak dapat mengubah jumlah operasi menjadi detik tanpa informasi tambahan.

### Hitungan ekspansi kofaktor dan pertumbuhan faktorial

Untuk determinan $n\times n$, ekspansi kofaktor pada sebuah baris menghasilkan $n$ suku, masing-masing sebuah entri dikali determinan submatriks berukuran $(n-1)\times(n-1)$ dengan tanda tertentu.

**Kofaktor** (*cofactor*, dari unsur *co-* bersama dan *factor*, faktor) adalah minor yang disertai faktor tanda $(-1)^{i+j}$. Definisi formal dan alasan ekspansi akan dipelajari pada bab determinan.

Pertanyaan sederhana: jika tidak ada nol yang dapat dilewati dan semua subdeterminan dihitung secara rekursif tanpa memakai kembali hasil sebelumnya, berapa perkalian yang diperlukan? Kita gunakan kasus dasar determinan $2\times2$:

```math
\det\begin{pmatrix}a&b\\c&d\end{pmatrix}=ad-bc.
```

Ini memerlukan dua perkalian, jadi $M(2)=2$. Pada ukuran $n\ge3$, terdapat $n$ subdeterminan, masing-masing memerlukan $M(n-1)$ perkalian, dan $n$ perkalian untuk menggabungkan dengan entri baris yang dipilih.

```math
M(n)=nM(n-1)+n.
```

Tanda plus atau minus diambil sebagai tanda penjumlahan/pengurangan, bukan perkalian tersendiri oleh $-1$.

Mari hitung beberapa ukuran:

```math
\begin{aligned}
M(3)&=3\cdot2+3=9,\\
M(4)&=4\cdot9+4=40,\\
M(5)&=5\cdot40+5=205.
\end{aligned}
```

Rumus $n!+n$ berlaku kebetulan pada $n=3$, tetapi tidak berlaku umum: untuk $n=4$, rumus itu memberikan 28, bukan 40.

**Faktorial** ialah $n!=1\cdot2\cdots n$, dengan $0!=1$. Untuk memperoleh bentuk umum, bagi rekurensi dengan $n!$.

```math
\frac{M(n)}{n!}
=\frac{M(n-1)}{(n-1)!}
+\frac1{(n-1)!}.
```

Ulangi persamaan ini sampai mencapai $M(2)/2!=1$.

```math
M(n)=n!\left(1+\sum_{j=2}^{n-1}\frac1{j!}\right).
```

Untuk $n\ge2$, karena $j!\ge2^{j-1}$ ketika $j\ge2$, jumlah di dalam kurung berada di antara 1 dan 2. Dengan demikian,

```math
n!\le M(n)\lt 2n!.
```

Pertumbuhannya berorde faktorial. Notasi $\Theta(n!)$ berarti ada konstanta positif tetap yang membatasi rasio $M(n)/n!$ dari bawah dan atas untuk semua $n$ cukup besar. Kita tidak memerlukan asumsi mengenai kecepatan perangkat untuk membuktikan ini.

Jika matriks mempunyai banyak nol, kita dapat memilih baris atau kolom dengan banyak nol dan melewati subdeterminan yang dikalikan nol. Untuk matriks segitiga misalnya, determinan cukup berupa produk diagonal: $n-1$ perkalian, jauh lebih sedikit. Jadi hitungan faktorial adalah untuk skema kofaktor naif padat tanpa reuse, bukan batas bawah setiap algoritma determinan.

### Struktur segitiga dan blok diagonal

Misalkan $T$ matriks segitiga atas. Untuk memperoleh $x$ dari $Tx=b$, mulai dari baris bawah:

```math
x_n=b_n/t_{nn}.
```

Selanjutnya setiap baris memerlukan pengurangan kontribusi komponen yang sudah ditemukan. Ini disebut substitusi mundur.

Jika matriks dibagi menjadi dua blok diagonal tak singular, $A=\operatorname{diag}(A_1,A_2)$, dan $b=(b_1,b_2)^T$ menurut ukuran yang cocok, persamaan $Ax=b$ setara dengan $A_1x_1=b_1$ serta $A_2x_2=b_2$. Kita tidak perlu menyelesaikan kedua blok seolah-olah semuanya saling terhubung. Jika kedua blok berukuran $n/2$, masing-masing eliminasi padat hanya melibatkan setengah ukuran; biaya utama total kira-kira seperempat biaya eliminasi ukuran penuh, karena pertumbuhan pangkat tiga.

Untuk matriks diagonal, sistem bahkan cukup dengan $n$ pembagian, asalkan semua entri diagonal bukan nol.

### Menghitung biaya eliminasi maju matriks padat

Kita gunakan eliminasi standar tanpa skala baris tambahan, tanpa pertukaran untuk hitungan dasar, dan hanya melakukan pembaruan pada bagian aktif. Pada tahap $k$ dengan pivot bukan nol, tulis $r=n-k$. Ada $r$ baris di bawah pivot.

Pertama kita menghitung pengali eliminasi $\ell_{ik}=a_{ik}/a_{kk}$ untuk $i=k+1,\ldots,n$. Ini memerlukan $r$ pembagian.

Kemudian, bagi setiap baris tersebut, kita memperbarui $r$ entri pada kolom di kanan pivot:

```math
a_{ij}\leftarrow a_{ij}-\ell_{ik}a_{kj},
\qquad i,j=k+1,\ldots,n.
```

Setiap pembaruan memakai satu perkalian dan satu pengurangan. Ada $r^2$ pembaruan, sehingga tahap ini memakai $2r^2$ operasi. Entri pada kolom pivot yang dieliminasi ditetapkan nol berdasarkan bentuk langkah, tidak dihitung kembali.

Jumlah operasi untuk faktor LU:

```math
F(n)=\sum_{r=1}^{n-1}(r+2r^2).
```

Gunakan rumus jumlah bilangan dan kuadrat bilangan:

```math
F(n)=\frac{n(n-1)(4n+1)}6.
```

Jika dikembangkan,

```math
F(n)=\frac23n^3-\frac12n^2-\frac16n.
```

Bagian berpangkat tertinggi adalah $(2/3)n^3$. Karena itu biaya faktor ini $\Theta(n^3)$ pada model yang telah ditetapkan. Permutasi pivot dapat menambah pencarian dan pertukaran; hitungan aritmetika utama tetap kubik pada eliminasi padat standar. Jika banyak entri sudah nol, atau matriks memiliki struktur pita, jumlah pembaruan yang diperlukan dapat lebih kecil.

Contoh: $n=3$ memberi tahap $r=2$ dengan $2+8=10$ operasi, kemudian tahap $r=1$ dengan $1+2=3$ operasi. Total faktor adalah 13. Angka ini dapat diverifikasi langsung dari rumus.

### Biaya substitusi dan banyak ruas kanan

Setelah faktor diperoleh, jika $Ly=b$ dengan $L$ segitiga bawah satuan, komponen $y_i$ adalah

```math
y_i=b_i-\sum_{j=1}^{i-1}\ell_{ij}y_j.
```

Untuk tiap $i$, kita lakukan $i-1$ perkalian dan $i-1$ pengurangan dari nilai awal $b_i$. Tidak diperlukan pembagian karena diagonal $L$ satu. Totalnya

```math
S_L(n)=2\sum_{i=1}^{n}(i-1)=n(n-1).
```

Jika $U_0x=y$ dengan pivot bukan nol, tiap baris substitusi mundur membutuhkan perkalian dan pengurangan untuk komponen yang telah diketahui serta satu pembagian. Totalnya

```math
S_U(n)=n(n-1)+n=n^2.
```

Jadi satu ruas kanan, setelah LU tersedia, memerlukan $2n^2-n$ operasi. Untuk $r$ ruas kanan berbeda dengan matriks koefisien yang sama,

```math
T(n,r)=F(n)+r(2n^2-n).
```

Sebaliknya, jika kita menghitung faktor dan substitusi dari awal untuk setiap ruas kanan, model biaya adalah $r[F(n)+2n^2-n]$. Selisihnya $(r-1)F(n)$.

Misalnya, $n=10$. Faktor memerlukan $F(10)=615$ operasi, dan setiap ruas kanan $2(100)-10=190$. Untuk lima ruas kanan, penggunaan kembali faktor membutuhkan $615+5(190)=1565$ operasi. Mengulang faktorisasi lima kali memerlukan $5(615+190)=4025$.

Kedua metode memberikan solusi matematis yang sama jika semua operasi eksak dan faktorisasi sah. Perbedaan utamanya berada pada cara menyusun pekerjaan, bukan pada persamaan yang diselesaikan.

Untuk bentuk LDU, substitusi pada kedua faktor segitiga satuan masing-masing memerlukan $n(n-1)$ operasi, ditambah $n$ pembagian untuk $D$. Biaya penyelesaian tetap $2n^2-n$, dengan tambahan biaya penormalan $U_0$ menjadi $U$ bila faktor LDU dibutuhkan secara eksplisit.

### Apakah lebih baik mencari invers dahulu?

Untuk memperoleh invers $A^{-1}$ dari LU, kita dapat menyelesaikan $n$ sistem $Ax=e_j$ dengan vektor koordinat sebagai ruas kanan. Ini memberi setiap kolom invers.

Model biaya faktorisasi dan semua substitusi adalah $F(n)+n(2n^2-n)$, sebelum mengalikan invers tersebut dengan $b$. Produk matriks padat dengan vektor juga memerlukan kira-kira $2n^2-n$ operasi (hitung $n$ perkalian dan $n-1$ penjumlahan pada tiap baris).

Jika tujuannya hanya mencari satu atau beberapa solusi $Ax=b$, substitusi faktor menghindari pembentukan seluruh invers. Ia juga mempertahankan faktor dengan struktur segitiga, dan menghindari pembulatan tambahan yang dapat muncul ketika invers dibentuk lalu dikalikan dengan $b$. Invers tetap merupakan konsep matematika yang sah dan berguna ketika objek invers memang dibutuhkan. Kita tidak menyimpulkan bahwa representasi tertentu selalu optimal untuk semua kebutuhan.

### Pembulatan dan pemilihan pivot

**Galat pembulatan** (*roundoff error*) ialah perbedaan antara nilai eksak dan nilai yang dipertahankan pada representasi dengan ketelitian terbatas. **Sensitivitas** menggambarkan seberapa banyak hasil dapat berubah akibat perubahan kecil pada data masukan. Keduanya berkaitan tetapi tidak identik.

Pertimbangkan sistem

```math
\begin{cases}
0.001x+y=1.001,\\
x+y=2.
\end{cases}
```

Solusi eksaknya $x=1$, $y=1$. Pivot pertama bukan nol, sehingga eliminasi tanpa pertukaran baris sah dalam aritmetika eksak.

Sekarang lakukan eksperimen matematis di atas kertas: setiap hasil operasi dibulatkan ke tiga angka signifikan terdekat, dan data awal juga dipertahankan dalam ketelitian tersebut. Ruas kanan pertama menjadi $1.00$, sehingga data yang benar-benar digunakan adalah $0.001x+y=1$ dan $x+y=2$.

Tanpa pertukaran, pengali baris kedua adalah $1/0.001=1000$. Hasil pengurangan koefisien $y$ menjadi $1-1000=-999$. Ruas kanan menjadi $2-1000=-998$. Maka

```math
\widehat y=\operatorname{round}_3(998/999)=0.999.
```

Substitusi mundur pada baris pertama memberi

```math
\widehat x=\frac{1.00-0.999}{0.001}=1.00.
```

Perhitungan ini kebetulan masih baik. Agar memahami risiko pembatalan, ubah pivot menjadi $0.0001$ dan ruas kanan pertama menjadi $1.0001$ (solusi eksak tetap $(1,1)^T$). Data yang dibulatkan memiliki ruas kanan pertama $1.00$.

Pengali sekarang adalah $10000$; koefisien hasil $1-10000=-9999$ dan ruas kanan $2-10000=-9998$. Keduanya dibulatkan menjadi $-10000$. Akibatnya substitusi mundur memberikan $\widehat y=1.00$ dan

```math
\widehat x=\frac{1.00-1.00}{0.0001}=0.
```

Galat besar pada $x$ muncul dari kehilangan digit saat dua bilangan yang hampir sama dikurangkan, lalu hasil kecil dibagi dengan pivot kecil.

Jika kita menukar baris sebelum eliminasi, pivot awal adalah 1. Baris kedua yang baru mempunyai pengali $0.0001$, bukan $10000$. Hasil koefisien $y$ adalah $1-0.0001=0.9999$, dibulatkan ke $1.00$. Ruas kanan adalah $1.00-0.0002=0.9998$, juga dibulatkan ke $1.00$. Kini $\widehat y=1.00$, kemudian $\widehat x=2.00-1.00=1.00$.

Kemampuan memilih pivot tidak memerlukan mengetahui solusi sebelumnya. Pada **pivoting parsial**, untuk setiap kolom aktif kita memilih entri terbesar dalam nilai mutlak di antara baris aktif, lalu menempatkannya pada posisi pivot dengan pertukaran baris. Jika pivotnya bukan nol, pengali eliminasi memiliki magnitudo paling besar satu, sebab pembilangnya tidak lebih besar dari pivot terpilih.

Ini mengurangi risiko pengali besar. Namun pivoting parsial bukan jaminan bahwa semua sistem akan akurat: pertumbuhan entri selama eliminasi dan sensitivitas data masih dapat mempengaruhi hasil. Eksperimen di atas adalah contoh khusus dengan model pembulatan eksplisit, bukan hasil pengukuran perangkat nyata.

### Mengapa residual kecil belum membuktikan galat kecil?

Misalkan $x$ adalah solusi eksak, dan $\widehat x$ adalah hasil pendekatan. **Residual** (*residual*, dari Latin *residuus*, yang tersisa) didefinisikan

```math
r=b-A\widehat x.
```

Galat solusi $e=x-\widehat x$ memenuhi persamaan

```math
Ae=r.
```

Jika $A$ invertibel, maka $e=A^{-1}r$. Jadi residual kecil tidak selalu berarti galat kecil; matriks invers dapat memperbesar residual.

Contoh dengan $\delta=0.001$:

```math
A=\operatorname{diag}(1,\delta),\qquad b=\begin{pmatrix}1\\\delta\end{pmatrix}.
```

Solusi eksaknya $(1,1)^T$. Jika pendekatannya $(1,0)^T$, maka

```math
r=\begin{pmatrix}0\\0.001\end{pmatrix},
\qquad
e=\begin{pmatrix}0\\1\end{pmatrix}.
```

Kecilnya residual komponen kedua tidak menjamin kecilnya galat komponen kedua. Contoh ini menunjukkan sensitivitas yang terkait dengan arah tertentu, tidak membuktikan bahwa setiap solusi matriks diagonal kecil itu buruk. Teori norma operator dan bilangan kondisi akan memperhalus gagasan ini.

**Dasar pengetahuan.** Hitungan operasi diperoleh secara eksak dari skema yang didefinisikan; laju asimtotik adalah pernyataan tentang pertumbuhan matematis, bukan ukuran durasi. Akurasi numerik bergantung pada data, algoritma, dan model pembulatan. Kebenaran identitas aljabar tidak boleh disamakan dengan klaim bahwa semua evaluasinya dalam ketelitian terbatas selalu stabil.

## 3. Latihan bertingkat

### LDU dan struktur

1. Untuk $U_0=\begin{pmatrix}3&9\\0&-2\end{pmatrix}$, pisahkan menjadi $DU$ dengan $U$ segitiga atas satuan.
2. Untuk $U_0=\begin{pmatrix}2&-4&6\\0&5&10\\0&0&-3\end{pmatrix}$, cari $D$ dan $U$.
3. Temukan LDU dari $A=\begin{pmatrix}4&8\\2&7\end{pmatrix}$ tanpa pertukaran baris.
4. Temukan LDU dari $A=\begin{pmatrix}3&6\\-3&1\end{pmatrix}$.
5. Temukan LDU dari $A=\begin{pmatrix}2&4&-2\\6&13&-2\\0&2&5\end{pmatrix}$.
6. Untuk $A=\begin{pmatrix}0&5\\1&2\end{pmatrix}$, buktikan tidak ada LDU dengan $D$ tak singular tanpa permutasi. Faktorkan $PA$ setelah menukar baris.
7. Hitung tiga minor utama terdepan dari $\begin{pmatrix}2&1&0\\0&3&4\\0&0&5\end{pmatrix}$ dan pivot memakai rasio minor.
8. Berikan contoh matriks nonsingular yang salah satu minor utama terdepannya nol.
9. Untuk $A=\operatorname{diag}(0,2)$, berikan dua faktorisasi LDU berbeda dengan $D=A$.
10. Buktikan matriks segitiga atas satuan invertibel tanpa memakai determinan.
11. Buktikan invers matriks segitiga bawah satuan tetap segitiga bawah satuan lewat substitusi maju.
12. Buktikan bahwa jika $LDU=\widetilde L\widetilde D\widetilde U$ dengan syarat ketunggalan bab ini, maka $L=\widetilde L$.
13. Tentukan LDL-transpos dari $A=\begin{pmatrix}3&6\\6&15\end{pmatrix}$.
14. Tentukan LDL-transpos dari $A=\begin{pmatrix}-2&4\\4&-5\end{pmatrix}$.
15. Tentukan LDL-transpos dari $A=\begin{pmatrix}2&2&-2\\2&5&1\\-2&1&9\end{pmatrix}$.
16. Untuk $L=\begin{pmatrix}1&0\\2&1\end{pmatrix}$ dan $D=\operatorname{diag}(3,-4)$, bentuk $LDL^T$ dan tunjukkan bahwa terdapat vektor yang memberi tanda positif dan negatif pada bentuk kuadratiknya.
17. Apakah $D$ dalam LDL-transpos wajib memiliki semua diagonal positif? Berikan noncontoh.
18. Apakah matriks $\begin{pmatrix}0&1\\1&0\end{pmatrix}$ simetris? Apakah mempunyai LDL-transpos dengan $D$ diagonal tak singular? Jelaskan.
19. Dari LDU pada nomor 3, selesaikan $Ax=(12,9)^T$.
20. Dari LDL-transpos pada nomor 13, selesaikan $Ax=(15,36)^T$.

### Biaya dan akurasi

21. Dengan $M(2)=2$ dan $M(n)=nM(n-1)+n$, hitung $M(6)$.
22. Hitung $M(3),M(4)$ dan bandingkan dengan $n!+n$ pada dua ukuran tersebut.
23. Buktikan $M(n)\ge n!$ melalui induksi.
24. Berapa perkalian untuk menghitung determinan matriks diagonal ukuran 12 memakai produk diagonal?
25. Pada eliminasi matriks $5\times5$, hitung biaya tahap pertama dan kedua menurut model pembaruan aktif.
26. Hitung $F(4)$ memakai penjumlahan tahap eliminasi.
27. Hitung jumlah operasi substitusi maju dan mundur satu ruas kanan untuk $n=4$ menurut model bab ini.
28. Untuk $n=4$, dengan enam ruas kanan berbeda, bandingkan penggunaan kembali faktor LU dengan menghitung faktor baru bagi tiap ruas kanan.
29. Matriks blok diagonal memiliki blok tak singular ukuran 2 dan 3. Bandingkan biaya faktor blok terpisah dengan faktor matriks padat ukuran 5.
30. Untuk $A=\operatorname{diag}(3,5,8)$ dan $b=(9,10,24)^T$, selesaikan sistem; berapa pembagian?
31. Jelaskan mengapa memilih pivot terbesar dalam nilai mutlak membuat setiap pengali pada kolom aktif mempunyai magnitudo paling besar satu.
32. Pada model pembulatan tiga angka signifikan, bulatkan 9999, 9998, 0.9999, dan 0.9998.
33. Untuk sistem $0.0001x+y=1.0001,\ x+y=2$, ulangi eliminasi dalam model tiga angka signifikan dengan pertukaran baris di awal. Temukan pendekatan solusi.
34. Jika $A=\operatorname{diag}(2,0.01)$, $b=(2,0.01)^T$, dan $\widehat x=(1,0)^T$, tentukan residual dan galat solusi.
35. Buktikan bahwa untuk matriks invertibel, jika residual tepat nol, maka pendekatan adalah solusi tepat.
36. Apakah banyak operasi selalu menentukan waktu riil dan akurasi suatu metode? Jelaskan dengan memisahkan dua persoalan tersebut.

## 4. Pembahasan latihan

1. $D=\operatorname{diag}(3,-2)$, dan $U=\begin{pmatrix}1&3\\0&1\end{pmatrix}$. Kalikan diagonal dari kiri untuk memeriksa.
2. $D=\operatorname{diag}(2,5,-3)$; $U=\begin{pmatrix}1&-2&3\\0&1&2\\0&0&1\end{pmatrix}$.
3. Pengali $1/2$ meniadakan entri bawah; pivot kedua $7-(1/2)8=3$. Maka $L=\begin{pmatrix}1&0\\1/2&1\end{pmatrix}$, $D=\operatorname{diag}(4,3)$, $U=\begin{pmatrix}1&2\\0&1\end{pmatrix}$.
4. Pengali $-1$, pivot kedua 7. Jadi $L=\begin{pmatrix}1&0\\-1&1\end{pmatrix}$, $D=\operatorname{diag}(3,7)$, $U=\begin{pmatrix}1&2\\0&1\end{pmatrix}$.
5. Pengali pertama $\ell_{21}=3$, $\ell_{31}=0$. Baris kedua baru $(0,1,4)$, lalu $\ell_{32}=2$ dan pivot ketiga $5-8=-3$. Jadi
```math
L=\begin{pmatrix}1&0&0\\3&1&0\\0&2&1\end{pmatrix},\quad
   D=\operatorname{diag}(2,1,-3),\quad
   U=\begin{pmatrix}1&2&-1\\0&1&4\\0&0&1\end{pmatrix}.
```
6. Entri $(1,1)$ dari LDU adalah $d_1=a_{11}=0$; bertentangan dengan syarat $D$ tak singular. Setelah menukar baris, $PA=\begin{pmatrix}1&2\\0&5\end{pmatrix}$, sehingga $L=I_2$, $D=\operatorname{diag}(1,5)$ dan $U=\begin{pmatrix}1&2\\0&1\end{pmatrix}$.
7. Karena segitiga, $\Delta_1=2,\Delta_2=6,\Delta_3=30$. Rasio berurutan memberi pivot $2,3,5$.
8. Matriks $\begin{pmatrix}0&2\\3&1\end{pmatrix}$ memiliki determinan $-6\ne0$ tetapi $\Delta_1=0$.
9. Ambil $L_1=I_2$, $L_2=\begin{pmatrix}1&0\\1&1\end{pmatrix}$, dan $U_1=U_2=I_2$. Keduanya memenuhi $L_iDU_i=A$. Faktor $L_1,L_2$ berbeda.
10. Pada substitusi mundur, diagonal satu memastikan setiap komponen dapat ditentukan secara tunggal untuk setiap ruas kanan. Maka kolom-kolom invers dapat dibentuk dengan ruas kanan $e_j$.
11. Untuk mencari kolom $j$ dari $L^{-1}$, selesaikan $Lx=e_j$. Substitusi maju memberi nol di posisi $i\lt j$ secara induksi, lalu $x_j=1$. Entri setelahnya boleh sembarang sesuai hasil substitusi. Jadi invers segitiga bawah satuan.
12. Kalikan dari kiri dengan $\widetilde L^{-1}$ dan dari kanan dengan $U^{-1}D^{-1}$. Matriks $\widetilde L^{-1}L$ segitiga bawah satuan, sama dengan suatu matriks segitiga atas. Maka matriks itu identitas, sehingga $L=\widetilde L$.
13. Pengali 2, pivot kedua 3. $L=\begin{pmatrix}1&0\\2&1\end{pmatrix}$ dan $D=\operatorname{diag}(3,3)$.
14. Pengali $-2$, pivot kedua $-5-(-2)4=3$. $L=\begin{pmatrix}1&0\\-2&1\end{pmatrix}$, $D=\operatorname{diag}(-2,3)$.
15. Setelah pivot pertama 2, pengali baris kedua 1 dan baris ketiga $-1$. Bagian aktif menjadi $\begin{pmatrix}3&3\\3&7\end{pmatrix}$; pengali terakhir 1, pivot ketiga 4. Maka $L=\begin{pmatrix}1&0&0\\1&1&0\\-1&1&1\end{pmatrix}$, $D=\operatorname{diag}(2,3,4)$.
16. $LDL^T=\begin{pmatrix}3&6\\6&8\end{pmatrix}$. Dengan $x=(1,0)^T$, $L^Tx=(1,0)^T$ dan bentuknya 3. Dengan $x=(-2,1)^T$, $L^Tx=(0,1)^T$ dan bentuknya $-4$.
17. Tidak. Contoh $A=\operatorname{diag}(1,-2)$, $L=I_2$, $D=A$. Kedua pivot bukan nol dan salah satunya negatif.
18. Simetris, karena transposnya sama. Tidak ada LDL-transpos dengan $D$ tak singular tanpa permutasi karena $a_{11}=0$ memaksa $d_1=0$.
19. $Lz=b$ memberi $z=(12,3)^T$. $Dw=z$ memberi $w=(3,1)^T$. Terakhir $Ux=w$ menghasilkan $x=(1,1)^T$.
20. $Lz=b$ memberi $z=(15,6)^T$. $Dw=z$ memberi $w=(5,2)^T$. $L^Tx=w$ menghasilkan $x=(1,2)^T$.
21. $M(5)=205$, jadi $M(6)=6\cdot205+6=1236$.
22. $M(3)=9=3!+3$, namun $M(4)=40\ne4!+4=28$.
23. Dasar $M(2)=2!$. Jika $M(n-1)\ge(n-1)!$, rekurensi memberi $M(n)=nM(n-1)+n\ge n!+n\gt n!$. Maka induksi selesai.
24. Sebelas perkalian, karena ada dua belas faktor diagonal.
25. Tahap pertama $r=4$, biaya $4+2(16)=36$. Tahap kedua $r=3$, biaya $3+2(9)=21$.
26. $F(4)=(3+18)+(2+8)+(1+2)=34$.
27. Substitusi maju $4(3)=12$ operasi; mundur $4^2=16$. Total 28.
28. Gunakan ulang: $34+6(28)=202$. Hitung ulang: $6(34+28)=372$. Selisih 170.
29. $F(2)=3$ dan $F(3)=13$, total faktor blok 16. Faktor padat $F(5)=70$. Struktur nol diketahui memungkinkan penghematan, tanpa mengubah solusi.
30. $x=(3,2,3)^T$. Tiga pembagian karena sistem sudah diagonal.
31. Jika pivot $p$ memiliki nilai mutlak terbesar pada kolom aktif, maka $\lvert a_{ik}\rvert\le\lvert p\rvert$. Untuk $p\ne0$, $\lvert a_{ik}/p\rvert\le1$.
32. Berturut-turut $10000$, $10000$, $1.00$, $1.00$ dalam representasi tiga angka signifikan ($1.00\times10^4$ untuk dua yang pertama).
33. Setelah pertukaran, gunakan pivot 1. Pengali $0.0001$, koefisien dan ruas kanan hasil eliminasi dibulatkan menjadi 1.00. Maka $\widehat y=1.00$ dan baris pertama memberi $\widehat x=1.00$.
34. Solusi eksak $(1,1)^T$. Residual $(0,0.01)^T$, galat solusi $(0,1)^T$. Hubungan $Ae=r$ benar.
35. Residual nol berarti $A\widehat x=b$. Karena $A$ invertibel, sistem memiliki solusi tunggal; kalikan dengan $A^{-1}$ untuk memperoleh $\widehat x=x$.
36. Tidak. Waktu riil memerlukan model perangkat dan implementasi. Akurasi memerlukan model pembulatan serta sensitivitas data. Banyak operasi saja tidak menentukan salah satunya.

## 5. Evaluasi mandiri

E1. Untuk $A=\begin{pmatrix}2&6\\4&9\end{pmatrix}$, temukan LDU dan periksa dengan perkalian.

E2. Tunjukkan mengapa LDU dengan semua pivot bukan nol tidak mungkin ketika suatu minor utama terdepan nol, walaupun determinan keseluruhan bukan nol.

E3. Buktikan ketunggalan $D,U$ jika dua LDU telah mempunyai faktor $L$ yang sama.

E4. Untuk $A=\begin{pmatrix}5&10\\10&17\end{pmatrix}$, hitung LDL-transpos dan tentukan apakah $x^TAx$ dapat memiliki tanda positif dan negatif.

E5. Temukan LDL-transpos dari $A=\begin{pmatrix}1&2&-1\\2&7&1\\-1&1&7\end{pmatrix}$, lalu cari $x$ dari $Ax=(4,17,8)^T$.

E6. Dengan rekurensi biaya ekspansi kofaktor, hitung $M(7)$ dan jelaskan mengapa matriks diagonal menyalahi anggapan kasus padat.

E7. Hitung $F(6)$ dan total biaya menyelesaikan dua belas ruas kanan jika LU hanya dihitung sekali.

E8. Untuk sistem diagonal tak singular berukuran $n$, berikan biaya penyelesaian satu ruas kanan dan bandingkan dengan substitusi segitiga padat.

E9. Buktikan secara aljabar identitas $e=A^{-1}r$ untuk sistem nonsingular. Berikan suatu matriks diagonal dan residual kecil tetapi galat solusi besar.

E10. Dalam aritmetika eksak, jelaskan mengapa pertukaran baris tidak mengubah solusi jika ruas kanan turut dipertukarkan. Mengapa hal ini dapat memperbaiki hasil numerik dalam aritmetika terbatas?

## 6. Pembahasan evaluasi

E1. Pengali baris kedua 2; pivot kedua $9-2(6)=-3$. Maka

```math
L=\begin{pmatrix}1&0\\2&1\end{pmatrix},\quad
D=\operatorname{diag}(2,-3),\quad
U=\begin{pmatrix}1&3\\0&1\end{pmatrix}.
```

$DU=\begin{pmatrix}2&6\\0&-3\end{pmatrix}$ dan produk dengan $L$ memberi kembali $A$.

E2. Dalam LDU yang tidak mengalami pertukaran, $\Delta_k=d_1\cdots d_k$. Semua $d_i\ne0$ akan memaksa semua $\Delta_k\ne0$. Kontradiksi jika satu minor awal nol. Contohnya $\begin{pmatrix}0&1\\2&1\end{pmatrix}$ memiliki determinan $-2$ tetapi $\Delta_1=0$.

E3. Batalkan $L$ memakai inversnya, sehingga $DU=\widetilde D\widetilde U$. Karena kedua $U$ mempunyai diagonal satu, pembacaan diagonal menghasilkan $D=\widetilde D$. Kalikan dengan invers $D$ dari kiri untuk memperoleh $U=\widetilde U$.

E4. Pengali 2 dan pivot kedua $17-2(10)=-3$. Jadi $L=\begin{pmatrix}1&0\\2&1\end{pmatrix}$, $D=\operatorname{diag}(5,-3)$. Karena $L^T$ invertibel, pilih $x=(1,0)^T$ sehingga $y=L^Tx=(1,0)^T$, menghasilkan 5. Pilih $x=(-2,1)^T$ sehingga $y=(0,1)^T$, menghasilkan $-3$. Kedua tanda mungkin.

E5. Setelah eliminasi dengan pengali 2 dan $-1$, bagian aktif adalah $\begin{pmatrix}3&3\\3&6\end{pmatrix}$; pengali terakhir 1, pivot ketiga 3.

```math
L=\begin{pmatrix}1&0&0\\2&1&0\\-1&1&1\end{pmatrix},
\qquad D=\operatorname{diag}(1,3,3).
```

$Lz=b$ memberi $z_1=4$, $z_2=17-8=9$, $z_3=8+4-9=3$. $Dw=z$ memberi $w=(4,3,1)^T$. $L^Tx=w$ menghasilkan $x_3=1$, $x_2=3-1=2$, $x_1=4-2(2)+1=1$. Jadi $x=(1,2,1)^T$, dan $Ax=b$.

E6. $M(6)=1236$, maka $M(7)=7(1236)+7=8659$. Matriks diagonal memiliki nol yang memungkinkan kita melewati semua suku kofaktor kecuali satu setiap tahap. Determinannya cukup dihitung dengan $n-1$ perkalian.

E7. $F(6)=6(5)(25)/6=125$. Satu ruas kanan membutuhkan $2(36)-6=66$ operasi. Dua belas ruas kanan dengan satu LU memerlukan $125+12(66)=917$ operasi.

E8. Sistem diagonal hanya membutuhkan $n$ pembagian. Sistem segitiga atas padat tak singular membutuhkan $n^2$ operasi menurut model substitusi mundur. Sistem segitiga bawah satuan membutuhkan $n(n-1)$ operasi. Struktur nol mengurangi pekerjaan yang diperlukan.

E9. Dari $Ax=b$ dan $r=b-A\widehat x$, diperoleh $A(x-\widehat x)=r$, sehingga $e=A^{-1}r$. Misalnya, untuk $A=\operatorname{diag}(1,10^{-5})$, $b=(1,10^{-5})^T$, $\widehat x=(1,0)^T$, residual $(0,10^{-5})^T$ dan galat $(0,1)^T$.

E10. Permutasi baris $P$ invertibel, sehingga $Ax=b$ ekuivalen dengan $PAx=Pb$ melalui perkalian oleh $P$ dan $P^{-1}$. Dalam perhitungan terbatas, pemilihan pivot lebih besar dapat membatasi magnitudo pengali dan mengurangi kehilangan angka signifikan. Itu tidak menjamin galat nol atau mengatasi semua masalah sensitivitas.

## 7. Gerbang penguasaan dan sumber

Sebelum melanjutkan, Anda harus dapat:

- Menyatakan syarat keberadaan dan ketunggalan LDU serta membedakan kondisi nonsingular dari kondisi semua minor utama terdepan bukan nol.
- Membuktikan LDL-transpos untuk matriks simetris yang memenuhi syarat LDU.
- Menurunkan biaya faktorial kofaktor naif dan biaya kubik eliminasi padat dengan model yang eksplisit.
- Membandingkan penggunaan kembali faktor LU, substitusi, dan pembentukan invers tanpa menyamakan hitungan aritmetika dengan waktu riil.
- Membedakan galat solusi dari residual, serta memahami mekanisme pivot kecil dan pembulatan.

**Kredit sumber.** Philip Korman, *Lectures on Linear Algebra and Its Applications*, manuskrip pengguna 15 Agustus 2023 (R5a), §2.3 hlm. cetak 55–62 mendukung LU, operasi elementer, faktorisasi dengan permutasi, substitusi dan penggunaan ulang faktor; §3.1 hlm. 77–82 mendukung definisi minor/kofaktor, determinan segitiga dan perbandingan biaya ekspansi. Rekurensi perkalian kofaktor pada hlm. 79 perlu dikoreksi: dengan kasus dasar dua perkalian, $M(n)=nM(n-1)+n$, bukan $n!+n$ untuk semua ukuran. Bukti dan hitungan biaya di bagian ini disusun ulang secara independen.

Philip Korman, manuskrip lengkap 20 Agustus 2023 (R5b), §7.1 hlm. cetak 254–263, [naskah pada situs penulis](https://homepages.uc.edu/~kormanp/Text1.pdf), mendukung LDU, LDL-transpos, minor awal, dan keluarga latihan 8–9. Naskah R5a berhenti di hlm. 191, sehingga halaman tersebut merupakan sumber tambahan resmi yang berbeda, bukan halaman dari berkas pengguna. Istilah minor utama terdepan dibuat eksplisit untuk membedakan dari minor utama sembarang. Kriteria Sylvester lengkap dijadwalkan pada bab definit positif; Hessian dan aplikasinya menunggu prasyarat kalkulus multivariabel. Analisis pembulatan, residual, dan latihan merupakan pengembangan orisinal; tidak ada klaim pengukuran waktu perangkat.
