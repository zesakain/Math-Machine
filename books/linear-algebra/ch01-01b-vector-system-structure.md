# Bab 1.1 B — Vektor dan struktur solusi sistem linear

Pada bagian sebelumnya, kita mengubah sistem persamaan menjadi matriks augmented dan melakukan eliminasi. Sekarang kita akan melihat apa arti solusi itu sebagai objek geometris dan aljabaris.

Tujuannya bukan sekadar mendapatkan nilai variabel. Kita ingin memahami keluaran apa yang dapat dicapai, berapa banyak pilihan masukan yang mungkin, dan bagaimana semua solusi dapat ditulis sekaligus.

**Rujukan utama:** R5a, Philip Korman, *Lectures on Linear Algebra and its Applications*, revisi 15 Agustus 2023, §1.3, halaman cetak 18–26; §1.4, halaman 26–31 (PDF 24–37). Seluruh bagian dan latihan tersebut dibaca. Contoh, penjelasan, dan latihan di bawah disusun secara mandiri. Geometri vektor dasar mengacu kembali pada R8 Bab 10 yang telah dipelajari dalam Basic Math.

## LA01.07 — Vektor real, komponen, dan kombinasi linear

### Dari daftar angka ke satu objek

Kita dapat menyimpan tiga nilai suhu, tiga koordinat, atau tiga jumlah barang sebagai daftar berurutan. Untuk aljabar linear, urutan dan banyaknya entri adalah bagian dari informasi.

Himpunan semua daftar berurutan yang terdiri atas tepat $n$ bilangan real dinamakan $\mathbb R^n$. Dalam bab ini kita menuliskan daftar tersebut sebagai vektor kolom.

```math
x=\begin{bmatrix}x_1\\x_2\\\vdots\\x_n\end{bmatrix}\in\mathbb R^n.
```
Subskrip $i$ pada $x_i$ menunjukkan posisi komponen, bukan pangkat. Huruf tebal juga sering digunakan untuk membedakan vektor dari skalar.

Kata **vektor** berasal dari bahasa Latin *vector*, pembawa. Secara geometris, vektor dapat membawa suatu titik ke titik lain. Kata **komponen** merujuk pada bagian penyusun; **skalar** berhubungan dengan pengukuran pada skala. Di sini skalar selalu merupakan bilangan real, kecuali kelak dinyatakan medan lain.

Banyak komponen adalah $n$. Ruang koordinat $\mathbb R^n$ berdimensi $n$, yang kelak akan dibuktikan dengan basis. Istilah dimensi tidak berarti kita harus dapat menggambar objek itu di ruang fisik.

Sebuah vektor kolom mempunyai bentuk $n\times1$. Vektor baris mempunyai bentuk $1\times n$. Daftar koordinatnya dapat berkaitan, tetapi bentuk matriksnya berbeda.

### Operasi dasar

Penjumlahan hanya dilakukan untuk vektor dalam ruang koordinat yang sama. Kita menambahkan komponen yang memiliki indeks sama.

```math
(x+y)_i=x_i+y_i,\qquad (cx)_i=cx_i.
```
Sebagai contoh, ambil $u=(2,-1,4,0)^T$ dan $v=(1,3,-2,5)^T$. Maka

```math
u+v=(3,2,2,5)^T
```
dan

```math
-2u=(-4,2,-8,0)^T.
```
Huruf $T$ mengubah daftar baris yang ditulis ringkas menjadi kolom. Pembahasan transpose matriks secara umum menyusul.

Vektor nol $0_n$ memiliki tepat $n$ komponen, semuanya nol. Nol dalam $\mathbb R^2$ berbeda bentuk dari nol dalam $\mathbb R^4$.

Karena penjumlahan serta perkalian skalar dilakukan komponen demi komponen, hukum komutatif, asosiatif, dan distributif bilangan real berlaku pada vektor. Misalnya, untuk setiap indeks $i$,

```math
[c(u+v)]_i=c(u_i+v_i)=cu_i+cv_i=[cu+cv]_i.
```
Dua vektor yang komponen bersesuaiannya sama adalah vektor yang sama. Jadi $c(u+v)=cu+cv$.

### Kombinasi linear

Kombinasi linear dari $v_1,\ldots,v_k$ adalah bentuk

```math
c_1v_1+\cdots+c_kv_k,\qquad c_i\in\mathbb R.
```
Semua $v_i$ harus berada dalam ruang koordinat yang sama. Kita bebas memilih koefisien, termasuk nol dan negatif. Kombinasi linear bukan perkalian dua vektor dan bukan penjumlahan komponen yang berbeda indeks.

Misalkan $u=(1,2,0)^T$ dan $v=(3,-1,2)^T$. Maka

```math
2u-v=(-1,5,-2)^T.
```
Di bidang atau ruang tiga dimensi, perkalian positif mempertahankan arah vektor tak nol, perkalian negatif membaliknya, dan perkalian nol menghasilkan vektor nol. Penjumlahan mengikuti aturan jajaran genjang yang telah dipelajari dalam geometri.

Untuk $n\gt 3$, gambar fisik tidak diperlukan. Definisi komponen tetap berlaku. Bayangkan himpunan titik empat koordinat yang memenuhi jumlah kuadrat koordinat paling besar $R^2$, dengan $R\gt 0$. Irisan pada koordinat keempat tetap $s$ memenuhi

```math
x_1^2+x_2^2+x_3^2\le R^2-s^2.
```
Jika $|s|\gt R$, irisan kosong; jika $|s|=R$, satu titik; jika $|s|\lt R$, bola padat berjari-jari $\sqrt{R^2-s^2}$. Ini adalah analogi geometris berdimensi tinggi, bukan klaim bahwa kita mengamati benda fisik empat dimensi.

**Dasar pengetahuan:** kebenaran identitas vektor diperoleh dari definisi komponen dan hukum bilangan real. Gambar membantu intuisi, tetapi tidak menggantikan bukti.

## LA01.08 — Perkalian matriks dengan vektor

### Satu matriks, dua cara membaca

Ambil matriks $A$ dengan $m$ baris dan $n$ kolom. Tulis kolom-kolomnya sebagai $a_1,\ldots,a_n$.

```math
A=[\,a_1\;\cdots\;a_n\,],\qquad a_j\in\mathbb R^m.
```
Kita hanya bisa menghitung $Ax$ jika $x$ merupakan vektor kolom di $\mathbb R^n$. Hasilnya berada di $\mathbb R^m$.

Definisi melalui kolom adalah

```math
Ax=x_1a_1+\cdots+x_na_n.
```
Dengan demikian, setiap komponen masukan memainkan peran sebagai koefisien untuk satu kolom.

Cara kedua adalah melalui baris. Jika $a_{ij}$ merupakan entri baris $i$, kolom $j$, maka

```math
(Ax)_i=\sum_{j=1}^n a_{ij}x_j.
```
Ini adalah hasil kali titik antara baris ke-$i$ dan daftar komponen $x$, yaitu jumlah hasil kali pasangan komponen. Kedua cara identik: komponen ke-$i$ dari kombinasi kolom memang persis jumlah tersebut. Teori hasil kali titik umum akan dikembangkan dalam bab ortogonalitas.

### Contoh lengkap

```math
A=\begin{bmatrix}2&-1&3\\0&4&-2\end{bmatrix},\qquad
x=\begin{bmatrix}1\\-2\\3\end{bmatrix}.
```
Bentuknya adalah $(2\times3)(3\times1)$, sehingga hasil berukuran $2\times1$.

Melalui baris:

```math
Ax=\begin{bmatrix}2+2+9\\0-8-6\end{bmatrix}
=\begin{bmatrix}13\\-14\end{bmatrix}.
```
Melalui kolom:

```math
Ax=\begin{bmatrix}2\\0\end{bmatrix}
-2\begin{bmatrix}-1\\4\end{bmatrix}
+3\begin{bmatrix}3\\-2\end{bmatrix}
=\begin{bmatrix}13\\-14\end{bmatrix}.
```
Kita tidak boleh menyimpulkan bahwa $Ax$ dapat dibalik menjadi $xA$. Ukuran dan urutan operasi perlu diperiksa secara terpisah.

### Mengapa operasi ini linear?

Kata linear berakar pada bahasa Latin *linea*, garis. Dalam konteks ini, sifat linear mempunyai arti teknis.

Untuk $x,y\in\mathbb R^n$ dan skalar $c,d$, kita memperoleh

```math
\begin{aligned}
A(cx+dy)
&=\sum_j(cx_j+dy_j)a_j\\
&=c\sum_jx_ja_j+d\sum_jy_ja_j\\
&=cAx+dAy.
\end{aligned}
```
Bukti ini hanya menggunakan hukum distributif yang telah kita periksa. Dua kasus pentingnya adalah

```math
A(x+y)=Ax+Ay,\qquad A(cx)=cAx.
```
Dengan memasukkan $x=0_n$, setiap koefisien kolom bernilai nol.

```math
A0_n=0_m.
```
Masukan nol dan keluaran nol tidak harus mempunyai banyak komponen yang sama.

### Perumusan sistem persamaan

Sistem dengan $m$ persamaan dan $n$ variabel dapat disatukan menjadi

```math
Ax=b.
```
Komponen ke-$i$ dari persamaan vektor ini adalah persamaan linear ke-$i$. Jadi notasi matriks tidak mengubah soal. Ia mengorganisasikan informasi koefisien, variabel, dan ruas kanan.

Ukuran $A$ adalah $m\times n$, $x$ berada di $\mathbb R^n$, dan $b$ di $\mathbb R^m$. Matriks augmented $[A\mid b]$ mempunyai $n+1$ kolom.

## LA01.09 — Span dan ketercapaian ruas kanan

### Apa yang dapat dibuat dari kolom?

Istilah **span** dalam bahasa Inggris berarti jangkauan. Dalam aljabar linear, span adalah himpunan semua kombinasi linear.

```math
\operatorname{Span}\{a_1,\ldots,a_n\}
=
\left\{\sum_{j=1}^n x_ja_j:x_j\in\mathbb R\right\}.
```
Kita membedakan satu kombinasi tertentu dari seluruh himpunan kombinasi. Misalnya, $2a_1-a_2$ adalah sebuah vektor, sedangkan $\operatorname{Span}\{a_1,a_2\}$ adalah himpunan vektor.

Teorema ketercapaian:

```math
Ax=b\text{ konsisten}
\quad\Longleftrightarrow\quad
b\in\operatorname{Span}\{a_1,\ldots,a_n\}.
```
**Bukti dua arah.** Jika $Ax=b$ memiliki solusi $x$, definisi perkalian kolom memberi $b=\sum_jx_ja_j$. Jadi $b$ termasuk span.

Sebaliknya, jika $b$ termasuk span, ada koefisien $x_1,\ldots,x_n$ dengan $b=\sum_jx_ja_j$. Susun koefisien menjadi vektor kolom $x$. Definisi $Ax$ memberi $Ax=b$.

Perhatikan bahwa teorema ini berbicara tentang keberadaan, bukan keunikan.

### Ketercapaian dan kontradiksi

Gunakan $u=(1,0,2)^T$ dan $v=(0,1,-1)^T$.

```math
su+tv=(s,t,2s-t)^T.
```
Vektor $b=(3,4,2)^T$ tercapai: dua komponen pertama menetapkan $s=3$ dan $t=4$. Komponen ketiga adalah $6-4=2$. Sebaliknya, $c=(3,4,5)^T$ tidak tercapai karena komponen ketiga seharusnya $2$, bukan $5$.

Span kedua kolom adalah bidang melalui titik asal dengan persamaan $z=2x-y$. Persamaan tiga koordinat itu tidak memberi tiga pilihan koefisien bebas: hanya ada dua koefisien.

Tidak semua pasangan vektor membentang bidang. Jika $v=2u$ dan $u\ne0$, maka $su+tv=(s+2t)u$ hanya menjangkau sebuah garis. Jika kedua vektor nol, span hanya memuat vektor nol. Pembahasan independensi yang menentukan bentuk span menyusul pada bagian berikutnya.

Jika tiga kolom adalah $(1,0,0)^T,(0,1,0)^T,(0,0,1)^T$, setiap ruas kanan real tiga komponen tercapai. Namun jika semua kolom memiliki komponen ketiga nol, ruas kanan yang komponen ketiganya bukan nol tidak akan tercapai.

### Prosedur pemeriksaan

1. Pastikan setiap kolom dan $b$ berada dalam $\mathbb R^m$.
2. Susun matriks augmented dengan kolom yang tersedia dan ruas kanan $b$.
3. Lakukan eliminasi baris.
4. Jika muncul baris koefisien nol dengan ruas kanan bukan nol, $b$ tidak termasuk span.
5. Jika sistem konsisten, hasilnya memberikan suatu kombinasi penyusun $b$; mungkin terdapat lebih dari satu.

Pemakaian eliminasi tidak mengubah pertanyaan yang sedang dijawab. Eliminasi adalah alat perhitungan untuk menguji definisi keanggotaan span.

## LA01.10 — Sistem homogen dan arah bebas

Sistem **homogen** memiliki semua ruas kanan nol, dari akar Yunani *homos* (sama) dan *genos* (jenis). Secara matematis, istilah ini memiliki definisi yang tepat.

```math
Ax=0_m.
```
Sistem ini selalu konsisten, sebab $A0_n=0_m$. Vektor nol sebagai solusi disebut **solusi trivial**. Trivial bukan berarti bahwa solusi lain tidak penting.

Himpunan semua solusi homogen disebut ruang nol (*null space*):

```math
N(A)=\{z\in\mathbb R^n:Az=0_m\}.
```
Jika $u,v$ berada dalam $N(A)$, maka setiap kombinasi linear $cu+dv$ juga berada di sana, karena

```math
A(cu+dv)=c0_m+d0_m=0_m.
```
Ruang nol memuat nol dan tertutup terhadap kombinasi linear. Kita akan memberi definisi ruang bagian secara umum nanti.

### Dari variabel bebas ke vektor arah

Misalkan eliminasi menghasilkan

```math
\begin{aligned}
x_1+2x_3-x_4&=0,\\
x_2-x_3+3x_4&=0.
\end{aligned}
```
Variabel pivot adalah $x_1,x_2$. Variabel bebas adalah $x_3,x_4$.

Tetapkan $x_3=s$ dan $x_4=t$. Substitusi balik menghasilkan $x_1=-2s+t$ dan $x_2=s-3t$. Tulis sebagai vektor.

```math
x=
s\begin{bmatrix}-2\\1\\1\\0\end{bmatrix}
+t\begin{bmatrix}1\\-3\\0\\1\end{bmatrix}.
```
Koefisien bebas $s,t$ dapat mengambil semua bilangan real. Kedua vektor arah dapat diperoleh dengan menetapkan satu variabel bebas ke satu dan yang lain ke nol.

Pemeriksaan langsung pada persamaan pertama untuk arah pertama memberi $-2+2=0$; pada persamaan kedua memberi $1-1=0$. Untuk arah kedua, persamaan pertama memberi $1-1=0$ dan persamaan kedua $-3+3=0$.

### Mengapa konstruksi ini lengkap?

Eliminasi menghasilkan $k$ variabel bebas. Untuk setiap variabel bebas ke-$j$, buat $u_j$ dengan memilih nilai satu pada variabel bebas itu dan nol pada semua variabel bebas lainnya. Variabel pivot ditentukan secara unik melalui substitusi balik.

Setiap $u_j$ menyelesaikan sistem homogen. Jika suatu solusi mempunyai nilai variabel bebas $t_1,\ldots,t_k$, maka $\sum_j t_ju_j$ memiliki tepat nilai bebas yang sama dan juga menyelesaikan sistem.

Dua solusi dengan nilai bebas sama harus memiliki nilai pivot sama. Oleh karena itu keduanya identik. Ini membuktikan bahwa semua solusi tercakup.

Koefisiennya juga unik. Jika $\sum_jc_ju_j=0_n$, lihat komponen dari setiap variabel bebas: komponen tersebut adalah $c_j$. Maka semua $c_j=0$.

Keluarga vektor yang menjangkau himpunan dan memiliki koefisien unik dinamakan basis. Kata basis berasal dari Yunani *basis*, pijakan. Kita baru saja membangun basis khusus $N(A)$ tanpa harus mengasumsikan teori basis umum.

Bila $k=0$, ruang nol hanya berisi nol. Bila $k\ge1$, paling tidak satu vektor $u_j$ tak nol; semua kelipatan realnya memberi tak terhingga banyak solusi.

### Teorema jumlah persamaan

Jika $A$ berukuran $m\times n$ dan $n\gt m$, sistem homogen $Ax=0_m$ mempunyai solusi nontrivial dan bahkan tak terhingga banyak solusi.

**Bukti.** Setiap pivot menggunakan satu baris dan satu kolom variabel. Maka banyak pivot $r$ paling besar $m$. Karena $n\gt m$, ada $n-r\ge n-m\gt 0$ variabel bebas. Konstruksi di atas memberikan vektor arah tak nol. Kelipatan realnya tak terhingga banyak.

Jangan membalik implikasinya. Sistem dengan $n\le m$ masih dapat memiliki solusi nontrivial jika koefisiennya menghasilkan variabel bebas.

Jangan pula memakai teorema homogen untuk menyimpulkan bahwa setiap sistem nonhomogen dengan $n\gt m$ konsisten.

## LA01.11 — Solusi partikular dan translasi ruang nol

### Satu solusi sebagai titik awal

Jika $b\ne0_m$, sistem $Ax=b$ disebut nonhomogen. Jika konsisten, pilih satu solusi $p$ sehingga $Ap=b$. Solusi ini disebut **partikular** (*particular*, bagian tertentu).

Kita akan membuktikan bahwa semua solusi adalah

```math
\{x:Ax=b\}=p+N(A)=\{p+y:y\in N(A)\}.
```
**Arah pertama.** Untuk $y\in N(A)$,

```math
A(p+y)=Ap+Ay=b+0_m=b.
```
Jadi menambahkan arah homogen kepada solusi partikular selalu menghasilkan solusi baru.

**Arah sebaliknya.** Jika $Ax=b$, kurangkan solusi partikular.

```math
A(x-p)=Ax-Ap=b-b=0_m.
```
Maka $x-p\in N(A)$ dan $x=p+(x-p)$. Kedua arah telah dibuktikan.

Rumus tidak berlaku bila tidak ada solusi partikular. Himpunan solusi yang kosong tidak dapat ditulis sebagai translasi ruang nol, karena ruang nol tidak pernah kosong.

### Contoh: bidang yang digeser

Selesaikan

```math
x_1+2x_2-x_3=4.
```
Pilih $x_2=s$, $x_3=t$, sehingga $x_1=4-2s+t$. Maka

```math
x=\begin{bmatrix}4\\0\\0\end{bmatrix}
+s\begin{bmatrix}-2\\1\\0\end{bmatrix}
+t\begin{bmatrix}1\\0\\1\end{bmatrix}.
```
Bagian pertama memenuhi ruas kanan $4$. Setiap arah berikutnya menyelesaikan persamaan dengan ruas kanan nol. Dalam $\mathbb R^3$ solusi adalah bidang yang digeser dari bidang homogen.

Partikular tidak unik jika ruang nol mengandung arah bebas. Misalnya, titik $(2,1,0)^T$ juga memenuhi persamaan. Jika memilih titik itu, keluarga solusi tetap sama. Selisih kedua titik merupakan vektor ruang nol.

### Kombinasi afin

Kata **afin** berasal dari bahasa Latin *affinis*, bertetangga atau berkaitan. Kombinasi afin dari solusi $x_1,\ldots,x_k$ adalah kombinasi dengan jumlah koefisien satu.

```math
\sum_i c_i=1.
```
Jika semua $Ax_i=b$, maka

```math
A\left(\sum_i c_ix_i\right)
=\left(\sum_i c_i\right)b=b.
```
Koefisien dapat negatif. Titik tengah dua solusi adalah solusi karena kedua koefisien masing-masing setengah.

Jika $b\ne0_m$, jumlah dua solusi biasa tidak lagi menyelesaikan sistem: $A(x+y)=2b\ne b$. Sebaliknya, selisihnya menyelesaikan sistem homogen. Untuk $b=0_m$, semua kombinasi linear, bukan hanya afin, diperbolehkan.

### Keunikan dan jumlah solusi

Bila $N(A)=\{0_n\}$, sebuah sistem konsisten memiliki tepat satu solusi. Tanpa asumsi konsistensi, ia memiliki **paling banyak** satu.

Jika $N(A)$ mengandung vektor nontrivial dan sistem konsisten, solusi tak terhingga banyak. Sistem yang tidak konsisten tidak memiliki solusi, meskipun ruang nolnya besar.

### Banyak ruas kanan sekaligus

Matriks yang sama dapat dipakai untuk beberapa masalah $Ax=b_1,Ax=b_2,\ldots$. Kita dapat menyusun matriks augmented lebar

```math
[A\mid b_1\mid b_2\mid\cdots].
```
Terapkan operasi baris yang sama pada *seluruh* baris, termasuk semua ruas kanan. Ini menghemat pengulangan eliminasi. Setiap ruas kanan diperiksa konsistensinya secara terpisah.

Misalkan

```math
A=\begin{bmatrix}1&2&1\\2&4&2\end{bmatrix},
\quad b=\begin{bmatrix}3\\6\end{bmatrix},
\quad c=\begin{bmatrix}1\\3\end{bmatrix}.
```
Masukkan juga ruas kanan homogen.

```math
\left[\begin{array}{ccc|c|c|c}
1&2&1&0&3&1\\
2&4&2&0&6&3
\end{array}\right].
```
Operasi $R_2\leftarrow R_2-2R_1$ memberi

```math
\left[\begin{array}{ccc|c|c|c}
1&2&1&0&3&1\\
0&0&0&0&0&1
\end{array}\right].
```
Sistem dengan $c$ tidak konsisten; sistem dengan $b$ konsisten; sistem homogen konsisten. Ambil $u=(-2,1,0)^T$ dan $v=(-1,0,1)^T$.

Solusi homogen adalah $su+tv$. Solusi untuk $b$ adalah $(3,0,0)^T+su+tv$. Kedua sistem memiliki arah bebas sama, tetapi tidak memiliki titik partikular sama.

**Batas sumber dan bukti:** R5a §1.3 memakai gambaran bidang untuk dua kolom yang benar-benar membentang bidang; pasangan kolom dependen dapat menghasilkan garis atau titik. §1.4 p30 menyajikan arah penambahan solusi homogen; arah balik melalui selisih diperlukan agar persamaan himpunan benar-benar terbukti. Pembahasan basis dan independensi penuh akan dilanjutkan sesuai peta, bukan diasumsikan sudah tuntas.

## Latihan bertingkat

Gunakan notasi daftar berurutan sebagai koordinat kolom jika tidak ada keterangan baris. Kerjakan sendiri, lalu periksa pembahasan di belakang.

### A — Komponen dan bentuk

1. Tentukan ruang dan ukuran kolom dari $(4,-2,0,7)$.
2. Hitung $(1,2,-3)+(4,-2,5)$.
3. Hitung $-3(0,2,-1,5)$.
4. Jika $u=(2,1)$, $v=(-1,3)$, hitung $2u-4v$.
5. Jelaskan mengapa $(1,2)+(3,4,5)$ tidak didefinisikan.
6. Apakah vektor nol dapat memiliki arah geometris tertentu?
7. Untuk $u,v\in\mathbb R^5$, buktikan $u+v=v+u$ melalui komponen.
8. Irisan bola padat empat koordinat berjari-jari $5$ pada koordinat terakhir $3$ memiliki jari-jari berapa? Bagaimana jika koordinat terakhir $6$?

### B — Matriks dan kombinasi kolom

9. Berapa ukuran $Ax$ bila $A$ berukuran $5\times3$ dan $x\in\mathbb R^3$?
10. Apakah $Ax$ terdefinisi jika $A$ berukuran $4\times7$ dan $x\in\mathbb R^4$?
11. Hitung $\begin{bmatrix}2&1\\-1&3\end{bmatrix}(4,-2)^T$.
12. Hitung $\begin{bmatrix}1&0&-2\\2&3&1\end{bmatrix}(2,1,-3)^T$ melalui kolom dan baris.
13. Hitung $\begin{bmatrix}3&-2&1\end{bmatrix}(2,4,-1)^T$, lalu sebutkan bentuk hasilnya.
14. Hitung $\begin{bmatrix}1&2\\0&-1\\3&4\\-2&0\end{bmatrix}(2,-1)^T$.
15. Hitung $\begin{bmatrix}1&2&3\\4&5&6\end{bmatrix}(a,b,c)^T$.
16. Suatu matriks $A$ mempunyai lima baris dan dua kolom. Hitung $A0_2$ dan jelaskan bentuknya.
17. Jika $Au=(2,-4)^T$ dan $Av=(1,3)^T$, hitung $A(3u-2v)$.
18. Tuliskan matriks koefisien, kolom variabel, ruas kanan, dan augmented untuk $2x-y+z=7$, $x+3y-2z=-1$.

### C — Ketercapaian

19. Nyatakan $(7,1)$ sebagai kombinasi $(1,1)$ dan $(2,-1)$.
20. Dengan $u=(1,0,1)$ dan $v=(0,1,2)$, uji ketercapaian $(2,3,8)$ dan $(2,3,7)$.
21. Apakah $(1,0,0,4)$ termasuk span dari $(0,1,1,0)$, $(0,2,-1,2)$, $(0,0,3,1)$?
22. Nyatakan $(4,-2,5)$ sebagai kombinasi dari $(1,0,0),(0,1,0),(0,0,1)$.
23. Tentukan semua kombinasi dari $(1,2)$ dan $(3,6)$ secara geometris. Apakah $(2,5)$ termasuk?
24. Apakah span dari $u=(0,0,0)$ dan $v=(0,0,0)$ adalah bidang?
25. Tentukan semua nilai $q$ sehingga $(1,2,q)$ termasuk span dari $(1,0,-1)$, $(0,1,3)$.
26. Untuk matriks dengan dua kolom $u,v$, buktikan bahwa $u$ dapat dicapai, dan bahwa $0_m$ selalu dapat dicapai.

### D — Solusi homogen

27. Selesaikan $2x-y=0$, $x+y=0$.
28. Selesaikan $x+3y=0$ dalam bentuk vektor arah.
29. Selesaikan $x_1+x_3-2x_4=0$, $x_2-4x_3+x_4=0$ dalam bentuk parametrik.
30. Matriks $6\times9$ mempunyai enam pivot. Berapa variabel bebas? Apakah solusi homogen nontrivial ada?
31. Matriks $4\times3$ memiliki tiga pivot. Apakah $Ax=0$ memiliki solusi selain nol?
32. Berikan matriks $3\times2$ yang sistem homogennya mempunyai solusi nontrivial.
33. Buktikan bahwa jika $z,w\in N(A)$, maka $2z-5w\in N(A)$.
34. Matriks $5\times7$ memiliki tiga pivot. Apakah ruang nolnya dapat dibangun dari tepat empat vektor yang berkoefisien unik?

### E — Translasi dan beberapa ruas kanan

35. Selesaikan $x+2y=6$ dan nyatakan sebagai $p+N(A)$.
36. Selesaikan $2x-y+z=5$ dengan dua parameter bebas.
37. Jika $p=(1,2)$ menyelesaikan $Ax=b$ dan $N(A)=\{t(2,-1):t\in\mathbb R\}$, tuliskan persamaan garis solusi.
38. Jika $Ax=Ay=b\ne0$, apakah $3x-2y$ solusi? Bagaimana dengan $x+y$?
39. Untuk $A=\begin{bmatrix}1&-1\\3&-3\end{bmatrix}$, selesaikan sistem bersama ruas kanan $(0,0)^T,(2,6)^T,(2,7)^T$.
40. Berikan contoh matriks $2\times3$ sehingga ada ruas kanan tak tercapai, meskipun $Ax=0$ memiliki tak terhingga banyak solusi.
41. Jika $N(A)=\{0\}$, buktikan tidak ada dua solusi berbeda untuk ruas kanan yang sama.
42. Misalkan $Ap=Aq=b$. Buktikan $p+N(A)=q+N(A)$.

## Evaluasi mandiri

E1. Hitung kombinasi $2(1,-2,3,0)-3(2,1,-1,4)$.

E2. Bila $A$ berukuran $2\times4$, apakah $Ax$ didefinisikan untuk $x\in\mathbb R^2$? Jika tidak, ruang masukan yang benar apa?

E3. Hitung $\begin{bmatrix}0&2&-1\\3&1&4\end{bmatrix}(-1,2,3)^T$ dan verifikasi dengan kolom.

E4. Uji apakah $(4,5,3)$ termasuk span dari $(1,1,0)$ dan $(0,1,1)$.

E5. Buktikan, melalui definisi, bahwa setiap kombinasi linear dari kolom $A$ termasuk keluaran $Ax$.

E6. Sistem homogen dengan matriks $8\times10$ mempunyai tujuh pivot. Tentukan jumlah arah bebas dan jelaskan mengapa parameter koefisien unik dalam konstruksi basis dari variabel bebas.

E7. Selesaikan homogen $x_1-2x_3+x_4=0$, $x_2+x_3-3x_4=0$.

E8. Selesaikan sistem E7 dengan ruas kanan berturut-turut $3$ dan $-1$. Verifikasi solusi partikular serta kedua arah.

E9. Untuk $A=\begin{bmatrix}2&1\\4&2\end{bmatrix}$, tentukan solusi dengan ruas kanan $(5,10)^T$ dan $(5,11)^T$ dalam satu eliminasi.

E10. Buktikan jika $b\ne0$, kombinasi $cx+dy$ dari dua solusi $Ax=Ay=b$ merupakan solusi jika dan hanya jika $c+d=1$.

## Pembahasan latihan

### A

1. Empat komponen, jadi $\mathbb R^4$ dan kolom $4\times1$.
2. Jumlah komponen: $(5,0,2)$.
3. Perkalian setiap komponen: $(0,-6,3,-15)$.
4. $(4,2)-(-4,12)=(8,-10)$.
5. Tidak ada pasangan komponen untuk semua indeks karena ukuran berbeda.
6. Tidak. Panjang nol tidak menunjuk arah tertentu; vektor nol sendiri tetap terdefinisi.
7. Untuk setiap $i=1,\ldots,5$, komponen kiri adalah $u_i+v_i$, sama dengan $v_i+u_i$ oleh komutativitas real.
8. Jari-jari $\sqrt{25-9}=4$. Pada $s=6$, persamaan membutuhkan jumlah kuadrat paling besar $-11$, mustahil; irisan kosong.

### B

9. Ukuran $5\times1$, karena tiga kolom berpasangan dengan tiga koefisien.
10. Tidak. Masukan harus memiliki tujuh komponen.
11. $(8-2,-4-6)^T=(6,-10)^T$.
12. Baris memberi $(2+6,4+3-3)^T=(8,4)^T$. Kolom memberi $2(1,2)^T+(0,3)^T-3(-2,1)^T=(8,4)^T$.
13. $6-8-1=-3$, berbentuk matriks $1\times1$ (sering diidentifikasi dengan skalar).
14. $(2-2,1,6-4,-4)^T=(0,1,2,-4)^T$.
15. $(a+2b+3c,4a+5b+6c)^T$.
16. $0_5$, suatu kolom lima komponen, sebab semua koefisien kolom nol.
17. $3(2,-4)^T-2(1,3)^T=(4,-18)^T$.
18. $A=\begin{bmatrix}2&-1&1\\1&3&-2\end{bmatrix}$, masukan $(x,y,z)^T$, $b=(7,-1)^T$, augmented $\begin{bmatrix}2&-1&1&7\\1&3&-2&-1\end{bmatrix}$.

### C

19. Dari $s+2t=7,\ s-t=1$, diperoleh $3t=6$ sehingga $t=2,s=3$. Periksa $3(1,1)+2(2,-1)=(7,1)$.
20. Dua komponen pertama menetapkan koefisien $2,3$. Komponen ketiga harus $2+6=8$. Jadi vektor pertama tercapai, yang kedua tidak.
21. Tidak. Semua kolom memiliki komponen pertama nol; kombinasinya juga nol pada posisi pertama.
22. Koefisien $4,-2,5$ masing-masing.
23. Semua kombinasi berbentuk $(s+3t)(1,2)$. Ini suatu garis melalui asal, dengan persamaan $y=2x$. Titik $(2,5)$ tidak berada di garis.
24. Tidak, hanya himpunan yang berisi vektor nol.
25. Koefisien harus $1,2$. Komponen ketiga $-1+6=5$. Maka $q=5$.
26. Pilih masukan $(1,0)^T$ untuk mencapai $u$. Pilih $(0,0)^T$ untuk mencapai nol.

### D

27. Persamaan kedua memberi $y=-x$. Masukkan ke pertama: $3x=0$. Jadi $x=y=0$.
28. Ambil $y=t$. Hasil $x=-3t$ sehingga $t(-3,1)^T$.
29. Ambil $x_3=s,x_4=t$. Maka $x_1=-s+2t$, $x_2=4s-t$. Solusi $s(-1,4,1,0)^T+t(2,-1,0,1)^T$.
30. Tiga bebas, karena $9-6=3$. Ada solusi nontrivial dan tak terhingga banyak.
31. Tidak. Ketiga variabel pivot, tidak ada variabel bebas.
32. Misalnya $A=\begin{bmatrix}1&1\\2&2\\0&0\end{bmatrix}$. Vektor $(1,-1)^T$ tak nol dan menghasilkan nol.
33. $A(2z-5w)=2Az-5Aw=0_m$.
34. Ya. Empat variabel bebas mengizinkan konstruksi empat vektor arah, dan komponen pada posisi bebas membuat koefisien unik.

### E

35. $y=t$ memberi $x=6-2t$. Solusi $(6,0)^T+t(-2,1)^T$; arah kedua bagian memenuhi sistem homogen.
36. Ambil $y=s,z=t$. Maka $x=(5+s-t)/2$. Solusi $(5/2,0,0)^T+s(1/2,1,0)^T+t(-1/2,0,1)^T$.
37. $\{(1+2t,2-t)^T:t\in\mathbb R\}$. Hilangkan $t$: $x+2y=5$.
38. $A(3x-2y)=(3-2)b=b$, jadi ya. $A(x+y)=2b\ne b$, jadi tidak.
39. Kurangi baris kedua dengan tiga kali baris pertama. Ruas kanan baru berturut-turut $0,0,1$. Dua sistem pertama konsisten. Solusi homogen $t(1,1)^T$, solusi kedua $(2,0)^T+t(1,1)^T$. Sistem ketiga tidak konsisten.
40. Contoh $A=\begin{bmatrix}1&0&0\\0&0&0\end{bmatrix}$. Ruas kanan $(0,1)^T$ tidak tercapai. Homogen berisi semua $(0,s,t)^T$.
41. Jika $Ax=Ay=b$, maka $A(x-y)=0$. Karena ruang nol hanya nol, $x-y=0$, jadi $x=y$.
42. $A(p-q)=0$ sehingga $p-q\in N(A)$. Untuk setiap $z\in N(A)$, $p+z=q+(p-q+z)$ termasuk $q+N(A)$. Arah balik sama dengan mempertukarkan $p,q$.

## Pembahasan evaluasi

E1. $(2,-4,6,0)-(6,3,-3,12)=(-4,-7,9,-12)$.

E2. Tidak; dibutuhkan $x\in\mathbb R^4$. Keluaran berada di $\mathbb R^2$.

E3. Baris memberi $(0+4-3,-3+2+12)^T=(1,11)^T$. Kolom memberi $-(0,3)^T+2(2,1)^T+3(-1,4)^T=(1,11)^T$.

E4. Kombinasi adalah $(s,s+t,t)$. Komponen pertama dan ketiga mengharuskan $s=4,t=3$. Komponen tengah seharusnya $7$, bukan $5$. Tidak termasuk.

E5. Untuk kombinasi $\sum_jc_ja_j$, bentuk masukan $c=(c_1,\ldots,c_n)^T$. Definisi perkalian kolom menyatakan $Ac=\sum_jc_ja_j$. Jadi kombinasi tercapai.

E6. Tiga variabel bebas karena $10-7=3$. Vektor arah ke-$j$ memiliki komponen satu pada posisi bebas ke-$j$ dan nol pada posisi bebas lainnya. Koefisien dapat dibaca kembali dari komponen tersebut, sehingga tidak ada dua daftar koefisien berbeda yang menghasilkan satu vektor.

E7. Ambil $x_3=s,x_4=t$. Solusi $s(2,-1,1,0)^T+t(-1,3,0,1)^T$.

E8. Solusi partikular adalah $(3,-1,0,0)^T$, yang memberi tepat ruas kanan $(3,-1)^T$. Kedua arah E7 memenuhi ruas kanan nol: arah pertama memberi $2-2=0$ dan $-1+1=0$; arah kedua memberi $-1+1=0$ dan $3-3=0$. Jadi semua solusi adalah partikular ditambah kedua arah dengan koefisien bebas.

E9. Setelah $R_2\leftarrow R_2-2R_1$, baris kedua menjadi koefisien nol dengan ruas kanan berturut-turut $0,1$. Sistem pertama adalah $2x+y=5$, dengan solusi $(5/2,0)^T+t(-1/2,1)^T$. Sistem kedua tidak konsisten.

E10. Linearity memberi $A(cx+dy)=(c+d)b$. Agar sama dengan $b$, dibutuhkan $(c+d-1)b=0$. Karena paling tidak satu komponen $b$ tidak nol, berlaku $c+d-1=0$. Sebaliknya, jika $c+d=1$, keluaran memang $b$.

## Cek penguasaan

Sebelum melanjutkan, pastikan Anda dapat menjelaskan perbedaan antara ruang masukan, ruang keluaran, dan himpunan keluaran yang tercapai. Pastikan pula dapat membangun solusi homogen dari variabel bebas, serta membuktikan dua arah rumus $p+N(A)$.

Jika masih bingung antara keberadaan dan keunikan, ulangi latihan 39–42. Jika kesulitan menentukan bentuk hasil, ulangi latihan 9–16. Jika kesulitan memahami parameter, ulangi latihan 28–29 dan evaluasi E7–E9.
