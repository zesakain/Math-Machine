# Bab 7.1 A — Nilai eigen, vektor eigen, dan polinomial karakteristik

Pada bab-bab sebelumnya kita mempelajari cara matriks mengubah vektor. Umumnya arah vektor berubah. Namun arah tertentu mungkin tetap berada pada garis yang sama setelah transformasi. Ketika itu terjadi, perubahan sepanjang arah tersebut dapat dijelaskan dengan satu skalar.

Kita akan mencari arah istimewa itu melalui sistem homogen dan determinan.

**Rujukan utama:** R5a, Philip Korman, *Lectures on Linear Algebra and its Applications*, revisi 15 Agustus 2023, §4.1–4.1.1 halaman cetak 103–113 (PDF 109–119). Seluruh materi dan keluarga latihan bagian ini diperiksa. Pembuktian diperluas untuk ukuran umum dan batas medan bilangan. Contoh dan latihan berikut disusun mandiri. Konsep sistem homogen, basis, determinan, dan keserupaan merujuk pada bab terdahulu.

## LA07.01 — Definisi nilai eigen dan ruang eigen

### Arah yang tidak berpindah garis

Ambil matriks

```math
A=\begin{bmatrix}4&2\\2&4\end{bmatrix}.
```

Kita coba vektor $u=(1,1)^T$.

```math
Au=\begin{bmatrix}6\\6\end{bmatrix}=6u.
```

Transformasi mengalikan panjang dengan enam dan tidak mengubah arah. Untuk $v=(1,-1)^T$,

```math
Av=\begin{bmatrix}2\\-2\end{bmatrix}=2v.
```

Kedua vektor mendapat perlakuan berbeda: pengali pertama enam, pengali kedua dua. Mereka merupakan vektor eigen dari $A$.

Kata **eigen** berasal dari bahasa Jerman *eigen*, sendiri, khas, atau milik sendiri. Dalam aljabar linear, ia menandai arah atau pengali khas suatu transformasi.

### Definisi matematis

Untuk matriks persegi $A\in F^{n\times n}$, vektor $x\in F^n$ disebut **vektor eigen** (*eigenvector*) dengan **nilai eigen** (*eigenvalue*) $\lambda\in F$ jika

```math
Ax=\lambda x,\qquad x\ne0_n.
```

Di sini $F$ adalah medan skalar yang ditetapkan, biasanya $\mathbb R$ atau $\mathbb C$. Hubungan ini hanya cocok untuk transformasi dari suatu ruang koordinat kembali ke ruang dengan ukuran yang sama.

Mengapa nol dilarang? Karena $A0=\lambda0=0$ untuk setiap bilangan $\lambda$. Jika nol diizinkan, setiap skalar akan memenuhi definisi, dan konsep nilai eigen kehilangan kemampuan membedakan perilaku matriks.

Nilai eigen nol sendiri **boleh**. Jika $x\ne0$ dan $Ax=0$, maka $x$ merupakan vektor eigen dengan $\lambda=0$. Artinya suatu arah tak nol dikirim ke titik asal.

### Tafsir real

Untuk $x\ne0$ dan nilai eigen real, terdapat beberapa kemungkinan.

- $\lambda\gt 0$: arah tetap, panjang dikalikan $\lambda$.
- $\lambda\lt 0$: arah berbalik, panjang dikalikan $|\lambda|$.
- $\lambda=0$: vektor dikirim ke nol; nol keluaran tidak memiliki arah geometris.
- $\lambda=1$: vektor tidak berubah.
- $\lambda=-1$: vektor berbalik tanpa perubahan panjang.

Gagasan "tetap pada garis yang sama" harus dipahami bersama kemungkinan keluaran nol.

Untuk skalar kompleks, interpretasi arah terhadap ruang real biasa tidak sesederhana itu. Definisi aljabar tetap $Ax=\lambda x$ dengan $x\ne0$.

### Ruang eigen

Untuk satu nilai eigen $\lambda$, definisikan

```math
E_\lambda(A)=\{x\in F^n:Ax=\lambda x\}.
```

Himpunan ini disebut ruang eigen (*eigenspace*). Ia memuat vektor nol, walaupun nol bukan vektor eigen.

Kita dapat menulis

```math
E_\lambda(A)=N(A-\lambda I).
```

Maka ruang eigen merupakan ruang bagian, sebab ia adalah himpunan solusi homogen.

Jika $x,y\in E_\lambda(A)$, setiap kombinasi linear $cx+dy$ juga berada di sana. Jika hasil kombinasi tidak nol, hasil itu merupakan vektor eigen dengan nilai yang sama. Jika hasilnya nol, hasil masih merupakan anggota ruang eigen tetapi bukan vektor eigen.

Khususnya, setiap kelipatan skalar tak nol dari vektor eigen adalah vektor eigen dengan nilai sama. Oleh sebab itu kita biasanya menuliskan basis ruang eigen, bukan berusaha mendaftar semua vektor eigennya satu per satu.

### Pemeriksaan langsung

Ambil

```math
B=\begin{bmatrix}2&1&0\\1&2&1\\0&1&2\end{bmatrix},\qquad
x=(1,0,-1)^T.
```

Perkalian memberi $Bx=(2,0,-2)^T=2x$. Maka $x$ adalah vektor eigen untuk $\lambda=2$.

Untuk membantah bahwa suatu vektor merupakan vektor eigen, cukup tunjukkan bahwa tidak ada satu skalar yang cocok di semua komponen. Sebagai contoh, $Be_1=(2,1,0)^T$ bukan kelipatan $e_1=(1,0,0)^T$, sehingga $e_1$ bukan vektor eigen.

**Dasar pengetahuan:** kita menyatakan vektor eigen berdasarkan persamaan yang dapat diperiksa langsung. Gambar dapat membantu memahami arah, tetapi nilai eigen tidak diputuskan berdasarkan tampilan grafis saja.

## LA07.02 — Polinomial karakteristik

### Mengubah masalah menjadi determinan

Definisi $Ax=\lambda x$ dapat ditulis

```math
Ax-\lambda Ix=0,\qquad (A-\lambda I)x=0.
```

Kita mencari solusi tak nol dari sistem homogen. Bab sebelumnya membuktikan bahwa matriks persegi memiliki solusi homogen tak nol jika dan hanya jika ia singular, yang ekuivalen dengan determinan nol.

Maka

```math
\lambda\text{ adalah nilai eigen }A
\quad\Longleftrightarrow\quad
\det(A-\lambda I)=0.
```

Kedua arah penting. Jika $\lambda$ nilai eigen, ada $x$ tak nol dalam kernel dan determinan nol. Jika determinan nol, kernel mengandung vektor tak nol, yang merupakan vektor eigen.

Untuk mempermudah tanda koefisien, kita definisikan polinomial karakteristik monik sebagai

```math
p_A(t)=\det(tI-A).
```

R5a menggunakan $\det(A-tI)$, yang sama dengan $(-1)^np_A(t)$. Perbedaan faktor konstan tak nol tidak mengubah akar atau multiplicity akar.

Kata **karakteristik** berasal dari Yunani *charaktēr*, tanda atau ciri. Polinomial ini menyimpan ciri spektral matriks; ia tidak menyimpan semua entri maupun seluruh informasi tentang vektor eigen.

### Bukti derajat polinomial

Dalam rumus permutasi determinan $tI-A$, setiap suku terdiri dari hasil kali $n$ entri yang masing-masing polinomial konstan atau linear dalam $t$.

Suku dari permutasi identitas adalah $\prod_i(t-a_{ii})$, memiliki suku tertinggi $t^n$ dengan koefisien satu.

Permutasi selain identitas memindahkan paling sedikit dua posisi: tidak mungkin hanya satu posisi berpindah karena permutasi harus mengambil setiap nilai sekali. Maka suku tersebut mengandung sedikitnya dua entri luar diagonal yang konstan. Derajatnya paling tinggi $n-2$.

Jadi tidak ada suku lain yang dapat menghapus $t^n$. Polinomial karakteristik benar-benar berderajat $n$ dan monik, yaitu koefisien tertingginya satu.

### Medan dan banyak akar

Di $\mathbb C$, teorema dasar aljabar menjamin setiap polinomial nonkonstan berderajat $n$ dapat difaktorkan menjadi $n$ faktor linear, dihitung dengan multiplicity. Teorema itu telah diperkenalkan dalam Precalculus; pembuktian lanjut bukan sasaran bagian ini.

Maka jika $F=\mathbb C$, matriks ukuran $n$ memiliki $n$ nilai eigen ketika akar berulang dihitung menurut multiplicity.

Jika kita bekerja di $\mathbb R$, sebuah matriks real belum tentu memiliki $n$ nilai eigen real. Misalnya,

```math
J=\begin{bmatrix}0&-2\\2&0\end{bmatrix}
```

mempunyai polinomial karakteristik $t^2+4$. Tidak ada akar real, sehingga tidak ada vektor eigen real. Di $\mathbb C$, nilai eigennya $2i$ dan $-2i$.

Untuk ukuran ganjil dengan entri real, polinomial karakteristik berderajat ganjil dan berkoefisien real. Nilainya berlainan tanda saat $t$ menuju arah positif dan negatif yang cukup besar. Teorema nilai antara memberi paling sedikit satu akar real.

Jumlah nilai eigen **berbeda** dapat kurang dari ukuran matriks bahkan di $\mathbb C$. Contoh $A=3I_4$ mempunyai $p_A(t)=(t-3)^4$, tetapi hanya satu nilai eigen berbeda, yaitu tiga.

### Contoh 2×2

```math
A=\begin{bmatrix}4&3\\1&2\end{bmatrix}.
```

Kurangi diagonal dari $tI$ dan biarkan entri luar diagonal dengan tanda negatif.

```math
p_A(t)=
\begin{vmatrix}t-4&-3\\-1&t-2\end{vmatrix}
=(t-4)(t-2)-3=t^2-6t+5.
```

Faktorkan menjadi $(t-1)(t-5)$. Maka nilai eigen adalah $1,5$.

Kesalahan umum adalah mengurangkan $t$ dari **semua** entri matriks. Yang dikurangkan dari $A$ pada $A-tI$ hanya entri diagonal.

## LA07.03 — Menghitung ruang eigen dan multiplicity

### Prosedur lengkap

1. Hitung polinomial karakteristik $p_A(t)$.
2. Cari akarnya dalam medan yang ditentukan.
3. Untuk setiap akar $\lambda$, bentuk $A-\lambda I$.
4. Selesaikan sistem homogen dengan eliminasi.
5. Bentuk basis kernel dari variabel bebas.
6. Nyatakan semua vektor eigen sebagai kombinasi nonnol dari basis tersebut.

Langkah terakhir penting. Menemukan satu vektor eigen belum selalu menentukan seluruh ruang eigen.

### Contoh 2×2 lanjutan

Gunakan matriks sebelumnya $A=\begin{bmatrix}4&3\\1&2\end{bmatrix}$ dengan nilai eigen satu dan lima.

Untuk $\lambda=1$,

```math
A-I=\begin{bmatrix}3&3\\1&1\end{bmatrix}.
```

Persamaan yang tersisa adalah $x_1+x_2=0$. Ambil $x_2=s$ sehingga $x_1=-s$. Kita mendapat

```math
E_1(A)=\operatorname{Span}\{(-1,1)^T\}.
```

Untuk $\lambda=5$,

```math
A-5I=\begin{bmatrix}-1&3\\1&-3\end{bmatrix}.
```

Persamaan $-x_1+3x_2=0$ memberi $x_1=3x_2$. Jadi

```math
E_5(A)=\operatorname{Span}\{(3,1)^T\}.
```

Periksa: $A(-1,1)^T=(-1,1)^T$, sedangkan $A(3,1)^T=(15,5)^T=5(3,1)^T$.

Semua kelipatan tak nol dari arah pertama dan kedua merupakan vektor eigen yang sesuai.

### Contoh 3×3 dengan satu nilai eigen nol

Ambil

```math
B=\begin{bmatrix}2&1&0\\2&3&0\\1&0&0\end{bmatrix}.
```

Ekspansi pada kolom ketiga dari $tI-B$ memberi

```math
p_B(t)=t[(t-2)(t-3)-2]=t(t-1)(t-4).
```

Nilai eigen $0,1,4$.

Untuk $\lambda=0$, persamaan homogen $2x_1+x_2=0$, $2x_1+3x_2=0$, $x_1=0$ memberi $x_1=x_2=0$. Maka

```math
E_0=\operatorname{Span}\{(0,0,1)^T\}.
```

Untuk $\lambda=1$, persamaan $x_1+x_2=0$, $2x_1+2x_2=0$, $x_1-x_3=0$ memberi

```math
E_1=\operatorname{Span}\{(1,-1,1)^T\}.
```

Untuk $\lambda=4$, persamaan $-2x_1+x_2=0$, $2x_1-x_2=0$, $x_1-4x_3=0$. Pilih $x_3=1$ sehingga $x_1=4,x_2=8$.

```math
E_4=\operatorname{Span}\{(4,8,1)^T\}.
```

Pemeriksaan: $B(4,8,1)^T=(16,32,4)^T=4(4,8,1)^T$.

### Multiplicity aljabar dan geometri

Istilah **multiplicity** atau kelipatan akar menunjukkan berapa kali faktor linear tertentu muncul. Jika

```math
p_A(t)=(t-\lambda)^m q(t),\qquad q(\lambda)\ne0,
```

kita menyebut $m$ **multiplicity aljabar** dari $\lambda$.

**Multiplicity geometri** adalah dimensi ruang eigen:

```math
g_\lambda=\dim E_\lambda(A).
```

Meskipun istilahnya mirip, kedua angka ini tidak selalu sama.

Misalkan $C=2I_2$, dengan nilai eigen dua multiplicity aljabar dua. Karena $C-2I=O$, setiap vektor berada di ruang eigen, sehingga multiplicity geometri juga dua.

Sekarang ambil

```math
D=\begin{bmatrix}2&1\\0&2\end{bmatrix}.
```

Polinomialnya sama, $(t-2)^2$. Tetapi

```math
D-2I=\begin{bmatrix}0&1\\0&0\end{bmatrix}
```

memberi $x_2=0$, sehingga $E_2=\operatorname{Span}\{e_1\}$. Multiplicity geometri hanya satu.

Ini adalah contoh konkret bahwa polinomial karakteristik tidak menentukan seluruh ruang eigen.

### Mengapa jumlah arah tidak melebihi multiplicity aljabar?

Jika $\lambda$ adalah nilai eigen, ruang eigennya mengandung vektor tak nol, sehingga $g_\lambda\ge1$.

Ambil basis $v_1,\ldots,v_g$ dari $E_\lambda(A)$, lalu perluas menjadi basis seluruh $F^n$. Prosedur perluasan ruang bagian telah dibuktikan di LA04; argumennya berlaku pula di $\mathbb C$ karena hukum aljabar yang digunakan tetap sama.

Misalkan $P$ matriks yang kolom-kolomnya adalah basis diperluas. Maka $P$ invertibel. Dalam koordinat baru, $M=P^{-1}AP$.

Untuk $j\le g$, kita memiliki $Av_j=\lambda v_j$. Artinya kolom ke-$j$ dari $M$ adalah $\lambda e_j$. Jadi

```math
M=\begin{bmatrix}\lambda I_g&C\\0&D\end{bmatrix}.
```

Matriks $tI-M$ berbentuk blok segitiga atas. Dalam rumus permutasi, suku tak nol harus memetakan baris blok bawah ke kolom blok bawah karena blok kiri bawah nol; saat semua kolom blok bawah dipakai, baris blok atas harus memilih kolom blok atas. Hasilnya produk determinan kedua blok diagonal.

```math
p_M(t)=(t-\lambda)^g\det(tI-D).
```

Karena $tI-M=P^{-1}(tI-A)P$, sifat produk determinan memberi $p_M(t)=p_A(t)$. Dengan demikian $(t-\lambda)^g$ membagi $p_A(t)$.

Maka

```math
1\le g_\lambda\le m_\lambda.
```

Argumen ini tidak mengasumsikan bahwa $A$ mempunyai basis lengkap vektor eigen. Kita hanya memperluas basis satu ruang eigen dengan vektor lain, yang belum tentu vektor eigen.

### Matriks diagonal dengan nilai berulang

Jika $D=\operatorname{diag}(d_1,\ldots,d_n)$, kondisi $(D-\lambda I)x=0$ berbentuk

```math
(d_i-\lambda)x_i=0\quad\text{untuk setiap }i.
```

Jika $d_i\ne\lambda$, harus $x_i=0$. Jika $d_i=\lambda$, komponen $x_i$ bebas.

Jadi basis $E_\lambda(D)$ terdiri dari semua $e_i$ dengan $d_i=\lambda$. Untuk diagonal, multiplicity geometri selalu sama dengan jumlah kemunculan diagonal, yang sama dengan multiplicity aljabar.

## LA07.04 — Matriks segitiga, trace, dan determinan

### Nilai eigen matriks segitiga

Matriks segitiga atas atau bawah memiliki determinan berupa produk entri diagonal. Mengurangi $tI$ atau membentuk $tI-A$ tidak mengubah posisi nol di luar diagonal.

Jika diagonal $A$ adalah $a_{11},\ldots,a_{nn}$, maka

```math
p_A(t)=\prod_{i=1}^n(t-a_{ii}).
```

Maka daftar diagonal, dengan pengulangan, adalah daftar nilai eigen matriks segitiga.

Namun vektor kolom identitas tidak otomatis jadi vektor eigen dari matriks segitiga. Contohnya $\begin{bmatrix}2&1\\0&2\end{bmatrix}e_2=(1,2)^T$ bukan kelipatan $e_2$. Matriks diagonal adalah kasus khusus yang semua $e_i$-nya merupakan vektor eigen.

### Definisi trace

**Trace** atau jejak merupakan jumlah seluruh entri diagonal,

```math
\operatorname{tr}A=\sum_{i=1}^n a_{ii}.
```

Istilah Inggris *trace* menunjuk jejak atau jalur yang ditinggalkan. Di sini yang dimaksud adalah skalar yang dibentuk dari diagonal, bukan jumlah semua entri matriks.

Untuk matriks segitiga, jelas bahwa trace sama dengan jumlah nilai eigen, sementara determinan sama dengan produk nilai eigen.

Bagaimana membuktikan keduanya untuk matriks umum, tanpa mengasumsikan dapat didiagonalisasi?

### Pembuktian melalui koefisien

Dari bukti derajat polinomial karakteristik, suku permutasi identitas memberikan $\prod_i(t-a_{ii})$. Suku permutasi bukan identitas berderajat paling tinggi $n-2$.

Jadi koefisien $t^{n-1}$ hanya berasal dari memilih satu faktor $-a_{ii}$ dalam produk identitas, sedangkan semua faktor lainnya menyumbang $t$.

```math
p_A(t)=t^n-(\operatorname{tr}A)t^{n-1}+\cdots+(-1)^n\det A.
```

Suku konstan diperoleh dengan menetapkan $t=0$, yaitu $\det(-A)=(-1)^n\det A$.

Untuk $n=1$, hubungan koefisien ini dibaca sebagai $t-a_{11}$.

Di $\mathbb C$, faktorkan polinomial menjadi

```math
p_A(t)=\prod_{j=1}^n(t-\lambda_j),
```

dengan akar dihitung menurut multiplicity aljabar. Koefisien $t^{n-1}$ adalah $-\sum_j\lambda_j$ dan suku konstannya $(-1)^n\prod_j\lambda_j$.

Bandingkan koefisien:

```math
\sum_{j=1}^n\lambda_j=\operatorname{tr}A,\qquad
\prod_{j=1}^n\lambda_j=\det A.
```

Inilah pembuktian ukuran umum. Tidak menggunakan keberadaan basis eigen, sehingga berlaku juga pada matriks yang gagal memiliki basis vektor eigen.

Untuk matriks real dengan beberapa akar nonreal, daftar lengkap harus meliputi akar kompleks. Mengambil hanya akar real akan merusak kesamaan jumlah dan produk.

### Menghitung dari trace dan determinan untuk ukuran dua

Untuk $2\times2$, formula lengkap adalah

```math
p_A(t)=t^2-(\operatorname{tr}A)t+\det A.
```

Jadi trace dan determinan cukup untuk menentukan dua nilai eigen (dengan multiplicity) pada ukuran dua, tetapi tidak menentukan vektor eigen.

Contoh: $A$ memiliki trace tujuh dan determinan sepuluh. Maka $p_A(t)=t^2-7t+10=(t-2)(t-5)$. Nilai eigen dua dan lima.

Jika trace bernilai tiga dan salah satu nilai eigen $-1$, nilai lainnya empat dan determinannya $-4$.

Dua matriks berbeda, misalnya $\begin{bmatrix}2&0\\0&5\end{bmatrix}$ dan $\begin{bmatrix}2&3\\0&5\end{bmatrix}$, mempunyai trace dan determinan sama serta nilai eigen sama, tetapi ruang eigen untuk nilai lima berbeda.

Untuk ukuran tiga atau lebih, trace dan determinan umumnya tidak cukup menentukan seluruh polinomial karakteristik. Contoh $\operatorname{diag}(0,1,5)$ dan $\operatorname{diag}(0,2,4)$ keduanya memiliki trace enam dan determinan nol, tetapi daftar nilai eigennya berbeda.

### Contoh matriks tinggi

Ambil

```math
A=\begin{bmatrix}3&2&-1&0\\0&0&4&2\\0&0&-2&1\\0&0&0&3\end{bmatrix}.
```

Karena segitiga atas, daftar nilai eigen $3,0,-2,3$. Trace $4$ dan determinan $0$ sesuai jumlah dan produk.

Karena nilai eigen nol hadir, matriks singular. Tetapi multiplicity geometri nilai tiga tidak dapat ditentukan hanya dari pengulangannya pada diagonal. Untuk mengetahuinya kita harus menyelesaikan $(A-3I)x=0$.

## LA07.05 — Invers, pangkat, polinomial, dan transpose

### Nilai eigen nol dan invertibilitas

Definisi langsung memberi:

```math
0\text{ nilai eigen }A
\quad\Longleftrightarrow\quad
\exists x\ne0:Ax=0
\quad\Longleftrightarrow\quad
A\text{ singular}.
```

Jadi $A$ invertibel jika dan hanya jika nol bukan nilai eigennya. Argumen ini tidak perlu menunggu faktorisasi polinomial di $\mathbb C$; ia berlaku pada medan yang ditetapkan.

Jika $A$ memiliki nilai eigen nol, maka $\det A=0$ dan $\det(AB)=0$ untuk setiap $B$ persegi berukuran sama. Hasil kali tersebut juga singular.

### Invers memetakan nilai ke kebalikannya

Jika $A$ invertibel dan $Ax=\lambda x$ dengan $x\ne0$, maka $\lambda\ne0$. Kalikan dari kiri dengan $A^{-1}$.

```math
x=\lambda A^{-1}x,\qquad A^{-1}x=\lambda^{-1}x.
```

Jadi $x$ adalah vektor eigen untuk $A^{-1}$ dengan nilai eigen $1/\lambda$.

Sebaliknya, jika $A^{-1}x=\mu x$ dengan $x\ne0$, karena $A^{-1}$ invertibel, $\mu\ne0$. Kalikan dengan $A$ untuk mendapat $Ax=\mu^{-1}x$. Jadi ruang eigen yang bersesuaian benar-benar sama:

```math
E_{1/\lambda}(A^{-1})=E_\lambda(A).
```

Misalnya jika $A$ memiliki nilai eigen $2,-3,1/4$, nilai eigen invers adalah $1/2,-1/3,4$.

### Pangkat dan skalar

Jika $Ax=\lambda x$, maka

```math
A^2x=A(Ax)=A(\lambda x)=\lambda Ax=\lambda^2x.
```

Dengan induksi, $A^kx=\lambda^kx$ untuk setiap bilangan bulat positif $k$. Jika $k=0$, $A^0=I$ mempunyai nilai eigen satu pada semua vektor tak nol. Untuk pangkat negatif, diperlukan invers.

Untuk skalar $c$, berlaku $(cA)x=c\lambda x$. Jika $c=0$, matriks hasil nol memiliki nilai eigen nol pada seluruh vektor tak nol.

Jangan membalik pernyataan pangkat secara naif. Untuk $A=\operatorname{diag}(1,-1)$, $A^2=I_2$ dan semua vektor tak nol merupakan vektor eigen $A^2$. Namun $(1,1)^T$ bukan vektor eigen $A$.

### Polinomial matriks

Jika polinomial skalar

```math
q(t)=c_0+c_1t+\cdots+c_kt^k,
```

kita definisikan

```math
q(A)=c_0I+c_1A+\cdots+c_kA^k.
```

Konstanta menjadi kelipatan identitas, bukan bilangan yang ditambahkan ke semua entri matriks.

Jika $Ax=\lambda x$,

```math
q(A)x=c_0x+c_1\lambda x+\cdots+c_k\lambda^kx
=q(\lambda)x.
```

Maka setiap nilai eigen dari $A$ dipetakan menjadi nilai eigen dari $q(A)$, dengan vektor eigen asal tetap sah.

Contoh $q(t)=2t^2-3t+4$. Jika $Ax=3x$, maka $q(A)x=(18-9+4)x=13x$.

Untuk $F=\mathbb C$, kita juga dapat membuktikan bahwa tidak muncul nilai eigen lain. Jika $\mu$ merupakan nilai eigen $q(A)$, maka $\det(q(A)-\mu I)=0$. Jika $q$ bukan polinomial konstan, faktorkan $q(t)-\mu=c\prod_j(t-\alpha_j)$ di $\mathbb C$.

Karena evaluasi polinomial pada matriks yang sama menghormati penjumlahan dan perkalian (pangkat matriks yang sama saling komutatif), maka

```math
q(A)-\mu I=c\prod_j(A-\alpha_jI).
```

Sifat produk determinan menunjukkan paling tidak satu faktor $A-\alpha_jI$ singular. Jadi $\alpha_j$ merupakan nilai eigen $A$ dan $q(\alpha_j)=\mu$. Untuk polinomial konstan, $q(A)=c_0I$ dan kesimpulan langsung berlaku karena $A$ memiliki sedikitnya satu nilai eigen kompleks untuk $n\ge1$.

Ini adalah sifat pemetaan spektrum untuk polinomial sebagai **himpunan** nilai berbeda. Pembuktian di atas tidak menetapkan multiplicity pada hasil jika beberapa nilai dipetakan ke angka sama.

Di medan real, pernyataan arah balik dapat gagal bila hanya nilai eigen real yang dihitung. Contoh matriks rotasi $J=\begin{bmatrix}0&-1\\1&0\end{bmatrix}$ tidak memiliki nilai eigen real, tetapi $J^2=-I$ memiliki nilai eigen real $-1$. Membaca spektrum di $\mathbb C$ memulihkan pernyataan tersebut.

### Transpose mempertahankan nilai eigen

Untuk setiap $t$,

```math
p_{A^T}(t)=\det(tI-A^T)
=\det((tI-A)^T)
=\det(tI-A)=p_A(t).
```

Maka $A$ dan $A^T$ mempunyai nilai eigen dan multiplicity aljabar sama.

Vektor eigennya tidak harus sama. Contoh

```math
A=\begin{bmatrix}2&3\\0&5\end{bmatrix},\qquad
A^T=\begin{bmatrix}2&0\\3&5\end{bmatrix}.
```

Untuk nilai eigen dua, $Ae_1=2e_1$. Tetapi $A^Te_1=(2,3)^T$ bukan kelipatan $e_1$.

Ruang eigen $A^T$ untuk nilai dua berasal dari $3x_1+3x_2=0$, sehingga basisnya $(1,-1)^T$. Jadi kesamaan polinomial karakteristik tidak berarti kesamaan arah eigen.

## LA07.06 — Keserupaan, trace siklik, dan komutator

### Perubahan basis dan eigen

Dua matriks disebut **serupa** (*similar*) jika terdapat matriks invertibel $P$ sehingga

```math
B=P^{-1}AP.
```

Artinya, $A$ dan $B$ merupakan representasi satu transformasi dalam koordinat yang berkaitan oleh $P$.

Untuk setiap $t$,

```math
tI-B=P^{-1}(tI-A)P.
```

Dengan sifat produk determinan,

```math
p_B(t)=\det(P^{-1})p_A(t)\det P=p_A(t).
```

Jadi nilai eigen beserta multiplicity aljabar sama.

Jika $Ax=\lambda x$, dengan $x\ne0$, maka

```math
B(P^{-1}x)=P^{-1}Ax=\lambda P^{-1}x.
```

Karena $P^{-1}$ invertibel, vektor baru juga tak nol. Sebaliknya, jika $By=\lambda y$, maka $A(Py)=\lambda Py$. Jadi

```math
E_\lambda(B)=P^{-1}E_\lambda(A).
```

Akibatnya dimensi ruang eigen yang bersesuaian sama: perubahan basis invertibel memberi korespondensi linear satu-satu.

Matriks serupa tidak wajib memiliki vektor eigen yang identik dalam daftar koordinat. Sama seperti sebelumnya, transformasi koordinat vektor harus ikut dilakukan.

### Trace bersifat linear

Untuk matriks persegi $A,B$ ukuran sama dan skalar $c,d$,

```math
\operatorname{tr}(cA+dB)
=\sum_i(ca_{ii}+db_{ii})
=c\operatorname{tr}A+d\operatorname{tr}B.
```

Berbeda dari determinan, trace memang linear terhadap keseluruhan matriks.

### Trace siklik

Dengan definisi perkalian matriks,

```math
\operatorname{tr}(AB)
=\sum_i\sum_j a_{ij}b_{ji}.
```

Karena semua penjumlahan berhingga dan perkalian skalar komutatif, kita dapat menukar urutan penjumlahan:

```math
\sum_j\sum_i b_{ji}a_{ij}=\operatorname{tr}(BA).
```

Jadi $\operatorname{tr}(AB)=\operatorname{tr}(BA)$.

Bukti yang sama juga berlaku bila $A$ berukuran $m\times n$ dan $B$ berukuran $n\times m$. Kedua hasil kali persegi walaupun ukurannya berbeda.

Trace produk lebih panjang mengizinkan pemutaran siklik, misalnya

```math
\operatorname{tr}(ABC)=\operatorname{tr}(BCA)
=\operatorname{tr}(CAB).
```

Namun kita tidak boleh menukar faktor secara sembarang. Sifat siklik tidak menyiratkan $\operatorname{tr}(ABC)=\operatorname{tr}(ACB)$.

Keserupaan mempertahankan trace karena

```math
\operatorname{tr}(P^{-1}AP)
=\operatorname{tr}(APP^{-1})
=\operatorname{tr}A.
```

Keserupaan juga mempertahankan determinan. Hasil ini konsisten dengan bukti melalui polinomial karakteristik.

### Komutator

**Komutator**, dari Latin *commutare*, menukar, adalah selisih dua urutan perkalian:

```math
[A,B]=AB-BA.
```

Ia mengukur kegagalan dua matriks untuk komutatif dalam arti bahwa $[A,B]=O$ tepat ketika $AB=BA$.

Trace setiap komutator nol, karena

```math
\operatorname{tr}(AB-BA)=\operatorname{tr}(AB)-\operatorname{tr}(BA)=0.
```

Untuk matriks real atau kompleks ukuran positif $n$, tidak mungkin $AB-BA=I_n$, sebab trace identitas adalah $n\ne0$.

Lebih kuat, jika $A$ invertibel, tidak mungkin $AB-BA=A$. Kalikan persamaan itu dari kiri dengan $A^{-1}$.

```math
B-A^{-1}BA=I_n.
```

Trace ruas kiri nol karena $\operatorname{tr}(A^{-1}BA)=\operatorname{tr}B$, sementara trace ruas kanan $n$. Kontradiksi.

Syarat $A$ invertibel perlu untuk argumen tersebut. Misalnya $A=\begin{bmatrix}0&1\\0&0\end{bmatrix}$ dan $B=\operatorname{diag}(0,1)$ memberi $AB=A$ dan $BA=O$, sehingga $AB-BA=A$ walaupun $A$ singular.

### Vektor eigen bersama

Jika matriks $A,B$ berukuran sama memiliki satu vektor eigen bersama $x\ne0$, mungkin dengan nilai eigen berbeda $\alpha,\beta$, maka

```math
(AB-BA)x=A(\beta x)-B(\alpha x)
=\alpha\beta x-\alpha\beta x=0.
```

Jadi komutator singular dan determinannya nol.

Kebalikan pernyataan itu tidak berlaku secara umum. Ambil $A=\operatorname{diag}(1,2,3)$ dan $B$ matriks $3\times3$ yang seluruh entrinya satu. Karena keduanya simetris, komutator $AB-BA$ antisimetri:

```math
(AB-BA)^T=BA-AB.
```

Ukuran tiga ganjil, sehingga $\det(AB-BA)=0$. Tetapi satu-satunya arah eigen $A$ adalah kelipatan $e_1,e_2,e_3$, dan $Be_i=(1,1,1)^T$ bukan kelipatan salah satunya. Jadi tidak ada vektor eigen bersama.

### Jumlah baris atau kolom yang sama

Misalkan semua baris $A$ berjumlah $b$. Dengan $\mathbf1=(1,\ldots,1)^T$,

```math
A\mathbf1=b\mathbf1.
```

Maka $b$ nilai eigen dan $\mathbf1$ merupakan vektor eigen.

Jika semua **kolom** berjumlah $b$, maka semua baris $A^T$ berjumlah $b$. Jadi $A^T\mathbf1=b\mathbf1$. Karena $A$ dan transpose mempunyai nilai eigen sama, $b$ juga nilai eigen $A$.

Namun $\mathbf1$ belum tentu vektor eigen kanan dari $A$ pada kasus jumlah kolom.

Contoh $A=\begin{bmatrix}1&3\\4&2\end{bmatrix}$. Setiap kolom berjumlah lima. Nilai lima memang merupakan nilai eigen, tetapi $A\mathbf1=(4,6)^T$, bukan $(5,5)^T$. Selesaikan $(A-5I)x=0$ untuk memperoleh arah $(3,4)^T$.

Sebagai penerapan, matriks dengan jumlah kolom satu otomatis mempunyai nilai eigen satu. Positivitas, probabilitas, atau perilaku limit memerlukan syarat tambahan dan akan dibahas tersendiri; jangan menyimpulkannya hanya dari jumlah kolom.

**Catatan sumber:** R5a pp104–107 memakai koefisien parameter bebas untuk menyajikan vektor eigen; parameter yang menghasilkan nol harus dikeluarkan dari daftar vektor eigen. Pernyataan $n$ nilai eigen dihitung dengan multiplicity membutuhkan medan tempat polinomial terurai, khususnya $\mathbb C$. Bukti trace dan determinan pada p108 baru dituliskan lengkap untuk $2\times2$; di atas kita memberikan bukti koefisien untuk ukuran umum. Kesamaan nilai eigen tidak mengimplikasikan kesamaan vektor eigen, baik untuk transpose maupun representasi serupa.

## Latihan bertingkat

### A — Definisi dan medan

1. Untuk $A=\begin{bmatrix}3&1\\1&3\end{bmatrix}$, periksa apakah $(1,1)^T$ vektor eigen dan tentukan nilainya.
2. Pada latihan 1, periksa $(1,-1)^T$.
3. Pada latihan 1, periksa $(1,0)^T$.
4. Apakah vektor nol dapat menjadi vektor eigen? Apakah nilai eigen nol diperbolehkan?
5. Untuk $A=\operatorname{diag}(-3,0,5)$, tentukan $Ae_1,Ae_2,Ae_3$ dan nilai eigen masing-masing.
6. Jika $Ax=2x$ dan $x\ne0$, buktikan $-4x$ juga vektor eigen nilai dua.
7. Jika $x,y\in E_\lambda(A)$, apakah $x+y$ pasti vektor eigen?
8. Cari polinomial karakteristik $\begin{bmatrix}0&-3\\3&0\end{bmatrix}$ dan akarnya di $\mathbb R$ serta $\mathbb C$.
9. Mengapa matriks real ukuran tiga mempunyai paling sedikit satu nilai eigen real?
10. Matriks $A=7I_5$ memiliki berapa nilai eigen berbeda? Berapa akar ketika multiplicity dihitung?

### B — Polinomial dan ruang eigen

11. Hitung polinomial karakteristik dan ruang eigen $\begin{bmatrix}5&2\\2&2\end{bmatrix}$.
12. Selesaikan nilai dan ruang eigen $\begin{bmatrix}0&9\\1&0\end{bmatrix}$.
13. Selesaikan nilai dan ruang eigen $\begin{bmatrix}1&-2\\-2&4\end{bmatrix}$.
14. Selesaikan nilai dan ruang eigen $\operatorname{diag}(4,-2,0,4)$.
15. Cari nilai dan ruang eigen $\begin{bmatrix}1&0&0\\0&3&1\\0&1&3\end{bmatrix}$.
16. Cari nilai dan ruang eigen $\begin{bmatrix}1&1&0\\0&2&0\\0&1&4\end{bmatrix}$ melalui ekspansi yang cocok.
17. Cari nilai dan ruang eigen $\begin{bmatrix}2&1&0\\1&2&0\\1&1&0\end{bmatrix}$.
18. Hitung multiplicity aljabar serta geometri nilai eigen $5$ untuk $\begin{bmatrix}5&2\\0&5\end{bmatrix}$.
19. Hitung kedua multiplicity untuk $5I_2$.
20. Jika polinomial karakteristik berderajat empat memiliki akar dua multiplicity tiga dan akar minus satu multiplicity satu, apa rentang kemungkinan dimensi ruang eigen nilai dua?
21. Dapatkah nilai eigen ada tetapi ruang eigennya berdimensi nol?
22. Untuk matriks diagonal umum, buktikan basis ruang eigen nilai $\lambda$ adalah semua $e_i$ dengan $d_i=\lambda$.

### C — Trace dan determinan

23. Tentukan nilai eigen, trace dan determinan $\begin{bmatrix}2&4&1\\0&-1&0\\0&0&3\end{bmatrix}$.
24. Lakukan hal yang sama untuk $\begin{bmatrix}4&0&0\\1&0&0\\3&5&-2\end{bmatrix}$.
25. Untuk matriks $\begin{bmatrix}1&2&0\\2&4&0\\1&-1&-3\end{bmatrix}$, tentukan daftar nilai eigen dari polinomial karakteristik; periksa trace dan determinan.
26. Matriks $2\times2$ memiliki trace delapan dan determinan lima belas. Tentukan nilai eigen.
27. Matriks $2\times2$ memiliki trace minus dua dan satu nilai eigen tiga. Tentukan determinan.
28. Buat dua matriks $2\times2$ berbeda dengan trace enam dan determinan delapan; tentukan nilai eigennya.
29. Berikan dua matriks $3\times3$ berbeda dengan trace sembilan dan determinan nol tetapi daftar nilai eigen berbeda.
30. Jika $A$ memiliki nilai eigen $-2,1,3$, hitung trace dan determinannya.
31. Jika $A$ memiliki nilai eigen $1+i,1-i,4$, hitung trace dan determinannya.
32. Matriks segitiga ukuran empat memiliki diagonal $(2,2,-1,0)$. Apakah invertibel? Beri multiplicity aljabar nilai dua.

### D — Invers, pangkat, polinomial

33. Matriks $A$ mempunyai nilai eigen $-3,2,1/2$. Tentukan $\det A^2$ dan $\det A^{-1}$.
34. Buktikan jika nol nilai eigen $A$, maka $AB$ singular untuk setiap $B$ persegi ukuran sama.
35. Jika $A$ invertibel dan $Ax=4x$, tentukan $A^{-1}x$.
36. Jika $Ax=-2x$, hitung $A^3x$ dan $(5A)x$.
37. Jika $Ax=3x$, hitung $(A^2+2I)x$.
38. Jika $Ax=-1x$, hitung $(2A^2-4A+3I)x$.
39. Berikan contoh vektor eigen $A^2$ yang bukan vektor eigen $A$.
40. Buktikan $p_{A^T}=p_A$.
41. Untuk $A=\begin{bmatrix}1&2\\0&3\end{bmatrix}$, bandingkan ruang eigen nilai satu dari $A$ dan $A^T$.

### E — Trace dan keserupaan

42. Buktikan $\operatorname{tr}(3A-2B)=3\operatorname{tr}A-2\operatorname{tr}B$ untuk matriks persegi ukuran sama.
43. Buktikan $\operatorname{tr}(AB)=\operatorname{tr}(BA)$ melalui penjumlahan entri.
44. Apakah sifat trace siklik menjamin $AB=BA$?
45. Buktikan tidak ada matriks real ukuran empat dengan $AB-BA=I_4$.
46. Buktikan tidak ada pasangan matriks dengan $A$ invertibel dan $AB-BA=A$.
47. Verifikasi contoh dengan $A=\begin{bmatrix}0&2\\0&0\end{bmatrix}$ dan $B=\operatorname{diag}(1,2)$ bahwa persamaan $AB-BA=A$ dapat berlaku bila $A$ singular.
48. Jika $B=P^{-1}AP$, buktikan eigenvector $x$ dari $A$ dipetakan ke eigenvector $P^{-1}x$ dari $B$.
49. Jika $A,B$ serupa, apakah trace dan determinan mereka sama?
50. Jika $A$ dan $B$ memiliki vektor eigen bersama, buktikan $\det(AB-BA)=0$.
51. Tentukan nilai eigen yang langsung diketahui untuk $\begin{bmatrix}4&1\\2&3\end{bmatrix}$ dengan menggunakan jumlah baris.
52. Tentukan nilai eigen yang langsung diketahui dari jumlah kolom $\begin{bmatrix}2&4\\3&1\end{bmatrix}$, lalu cari vektor eigennya. Apakah $(1,1)^T$ merupakan vektor eigen dengan nilai tersebut?

## Evaluasi mandiri

E1. Jelaskan perbedaan nilai eigen nol, vektor eigen nol, dan vektor nol sebagai anggota ruang eigen.

E2. Hitung polinomial karakteristik serta ruang eigen dari $\begin{bmatrix}3&4\\1&3\end{bmatrix}$.

E3. Untuk matriks $\begin{bmatrix}4&2&0\\0&4&0\\0&0&-1\end{bmatrix}$, tentukan nilai eigen beserta multiplicity aljabar dan geometri.

E4. Buktikan bahwa polinomial karakteristik monik berderajat $n$.

E5. Buktikan identitas jumlah dan produk nilai eigen untuk matriks umum melalui koefisien polinomial karakteristik.

E6. Jika eigenvalues $A$ adalah $2,-1,3$, tentukan $\det A$, $\det(A^3)$, dan $\det(A^{-1})$.

E7. Misalkan $Ax=\lambda x$. Buktikan $q(A)x=q(\lambda)x$ untuk polinomial $q$.

E8. Buktikan $A$ dan $P^{-1}AP$ memiliki polinomial karakteristik yang sama, dan jelaskan perubahan vektor eigen.

E9. Buktikan melalui trace bahwa $AB-BA=A$ tidak mungkin jika $A$ invertibel.

E10. Matriks $A=\begin{bmatrix}1&4\\5&2\end{bmatrix}$ memiliki jumlah kolom sama. Tentukan nilai eigen yang bersesuaian dan basis ruang eigennya. Jelaskan mengapa vektor semua satu tidak harus merupakan vektor eigen kanan.

## Pembahasan latihan

### A

1. $A(1,1)^T=(4,4)^T$, nilai empat.
2. $A(1,-1)^T=(2,-2)^T$, nilai dua.
3. $Ae_1=(3,1)^T$ bukan kelipatan $e_1$, maka tidak.
4. Vektor nol bukan vektor eigen, tetapi nilai eigen nol sah jika ada vektor tak nol yang dipetakan ke nol.
5. $Ae_1=-3e_1$, $Ae_2=0$, $Ae_3=5e_3$. Nilai berturut-turut $-3,0,5$.
6. $A(-4x)=-4Ax=-8x=2(-4x)$. Vektor baru tak nol.
7. Tidak selalu. $x+y$ berada di ruang eigen, tetapi dapat sama dengan nol, misalnya $y=-x$.
8. $p_A(t)=t^2+9$. Tidak ada akar real; akar kompleks $3i,-3i$.
9. Polinomial karakteristik monik berderajat tiga, dengan koefisien real, mempunyai tanda yang berbeda di ujung jauh positif dan negatif. Teorema nilai antara memberi akar real.
10. Satu nilai berbeda, yaitu tujuh, dengan multiplicity lima.

### B

11. $p(t)=(t-5)(t-2)-4=t^2-7t+6=(t-1)(t-6)$. Untuk satu, persamaan $4x+2y=0$ memberi basis $(1,-2)^T$. Untuk enam, $-x+2y=0$ memberi basis $(2,1)^T$.
12. $p(t)=t^2-9$, akar $\pm3$. Untuk tiga, $-3x+9y=0$ memberi $(3,1)^T$; untuk minus tiga, $3x+9y=0$ memberi $(-3,1)^T$.
13. $p(t)=t^2-5t=t(t-5)$. Untuk nol, $x-2y=0$ memberi $(2,1)^T$; untuk lima, $-4x-2y=0$ memberi $(1,-2)^T$.
14. Nilai $4,-2,0$. Ruang eigen empat adalah span $\{e_1,e_4\}$, ruang eigen minus dua span $\{e_2\}$, ruang eigen nol span $\{e_3\}$.
15. Ekspansi kolom pertama memberi $(t-1)[(t-3)^2-1]=(t-1)(t-2)(t-4)$. Basis berturut-turut $e_1$, $(0,1,-1)^T$, dan $(0,1,1)^T$.
16. Ekspansi kolom pertama memberi $(t-1)(t-2)(t-4)$. Untuk satu, persamaan $x_2=0,\ x_2+3x_3=0$ memberi $e_1$. Untuk dua, $-x_1+x_2=0,\ x_2+2x_3=0$ memberi basis $(-2,-2,1)^T$. Untuk empat, $-3x_1+x_2=0$ dan $-2x_2=0$ memberi $e_3$.
17. Ekspansi kolom terakhir memberi $t[(t-2)^2-1]=t(t-1)(t-3)$. Untuk nol, dua persamaan awal memaksa $x=y=0$, basis $e_3$. Untuk satu, $x+y=0$ dan $x+y-z=0$ memberi $(1,-1,0)^T$. Untuk tiga, $-x+y=0$ dan $x+y-3z=0$ memberi $(3,3,2)^T$.
18. Polinomial $(t-5)^2$; kernel menyaratkan $x_2=0$. Multiplicity aljabar dua, geometri satu.
19. Polinomial $(t-5)^2$, kernel $O$ adalah $\mathbb R^2$. Keduanya dua.
20. Paling sedikit satu dan paling besar tiga.
21. Tidak. Definisi nilai eigen mengharuskan ruang eigen memiliki vektor tak nol, sehingga dimensinya setidaknya satu.
22. Persamaan komponen $(d_i-\lambda)x_i=0$ memaksa semua komponen yang tidak sesuai diagonal menjadi nol. Komponen pada indeks $d_i=\lambda$ bebas; standard unit vectors di indeks itu merupakan basis.

### C

23. Nilai $2,-1,3$, trace $4$, determinan $-6$.
24. Nilai $4,0,-2$, trace $2$, determinan $0$.
25. Ekspansi kolom ketiga memberi $(t+3)[(t-1)(t-4)-4]=(t+3)t(t-5)$. Nilai $-3,0,5$, trace $2$ dan determinan $0$.
26. $t^2-8t+15=(t-3)(t-5)$, nilai tiga dan lima.
27. Nilai lainnya $-2-3=-5$, determinan $3(-5)=-15$.
28. $\operatorname{diag}(2,4)$ dan $\begin{bmatrix}2&1\\0&4\end{bmatrix}$; keduanya nilai dua dan empat.
29. $\operatorname{diag}(0,1,8)$ dan $\operatorname{diag}(0,2,7)$.
30. Trace $-2+1+3=2$, determinan $-6$.
31. Trace $1+i+1-i+4=6$, determinan $(1+i)(1-i)4=8$.
32. Singular karena nilai nol. Multiplicity aljabar dua untuk nilai dua.

### D

33. $\det A=(-3)(2)(1/2)=-3$. Maka $\det A^2=9$ dan $\det A^{-1}=-1/3$.
34. Nilai nol berarti $\det A=0$. Produk determinan memberi $\det(AB)=0$, jadi singular.
35. $A^{-1}x=(1/4)x$.
36. $A^3x=(-2)^3x=-8x$, $(5A)x=-10x$.
37. $(9+2)x=11x$.
38. $(2\cdot1-4(-1)+3)x=9x$.
39. Ambil $A=\operatorname{diag}(1,-1)$ dan $x=(1,1)^T$. $A^2x=x$, tetapi $Ax=(1,-1)^T$ bukan kelipatan $x$.
40. $\det(tI-A^T)=\det((tI-A)^T)=\det(tI-A)$.
41. Untuk $A$, $A-I=\begin{bmatrix}0&2\\0&2\end{bmatrix}$, sehingga $E_1(A)=\operatorname{Span}\{(1,0)^T\}$. Untuk transpose, persamaan $2x+2y=0$ memberi $\operatorname{Span}\{(1,-1)^T\}$.

### E

42. Jumlah diagonal $3A-2B$ adalah $\sum_i(3a_{ii}-2b_{ii})$, yang terurai menjadi $3\operatorname{tr}A-2\operatorname{tr}B$.
43. $\operatorname{tr}(AB)=\sum_{i,j}a_{ij}b_{ji}=\sum_{j,i}b_{ji}a_{ij}=\operatorname{tr}(BA)$.
44. Tidak; kesamaan trace hanya menyatakan satu bilangan. Contoh $A=\operatorname{diag}(1,2)$, $B=\begin{bmatrix}0&1\\0&0\end{bmatrix}$. $AB=B$, $BA=2B$ tetapi trace keduanya nol.
45. Trace komutator nol, tetapi trace $I_4$ adalah empat. Kontradiksi.
46. Kalikan kiri dengan $A^{-1}$, diperoleh $B-A^{-1}BA=I$. Trace ruas kiri nol karena sifat siklik, ruas kanan $n\gt 0$.
47. $AB=\begin{bmatrix}0&4\\0&0\end{bmatrix}$, $BA=\begin{bmatrix}0&2\\0&0\end{bmatrix}$. Selisih sama dengan $A$, yang singular.
48. $B(P^{-1}x)=P^{-1}AP(P^{-1}x)=P^{-1}Ax=\lambda P^{-1}x$. Karena $P^{-1}$ invertibel dan $x$ tak nol, hasil tak nol.
49. Ya. $\det(P^{-1}AP)=\det A$. Trace siklik memberi $\operatorname{tr}(P^{-1}AP)=\operatorname{tr}(APP^{-1})=\operatorname{tr}A$.
50. Jika $Ax=\alpha x$, $Bx=\beta x$, maka $(AB-BA)x=\alpha\beta x-\beta\alpha x=0$. Karena $x\ne0$, komutator singular.
51. Jumlah baris lima, jadi $A\mathbf1=5\mathbf1$.
52. Jumlah kolom lima, jadi nilai lima. $(A-5I)x=0$ memberi $-3x_1+4x_2=0$, basis $(4,3)^T$. Vektor semua satu dipetakan menjadi $(6,4)^T$, bukan $(5,5)^T$.

## Pembahasan evaluasi

E1. Nilai eigen nol berarti sebuah arah tak nol dipetakan ke nol. Vektor nol tidak boleh disebut vektor eigen karena memenuhi persamaan untuk setiap skalar. Tetapi ruang eigen selalu memuat vektor nol karena ia merupakan kernel suatu matriks.

E2. $p(t)=(t-3)^2-4=(t-1)(t-5)$. Untuk satu, persamaan $2x+4y=0$ memberi basis $(-2,1)^T$. Untuk lima, $-2x+4y=0$ memberi basis $(2,1)^T$.

E3. Triangular, $p(t)=(t-4)^2(t+1)$. Nilai empat multiplicity aljabar dua. Sistem $(A-4I)x=0$ memberi $2x_2=0,-5x_3=0$; basis $e_1$, multiplicity geometri satu. Nilai minus satu multiplicity aljabar satu; sistem memberi $5x_2=0$ lalu $5x_1+2x_2=0$, basis $e_3$, multiplicity geometri satu.

E4. Rumus permutasi untuk $tI-A$ memiliki suku identitas $\prod_i(t-a_{ii})$ berderajat $n$ dan koefisien tertinggi satu. Suku nonidentitas menggunakan paling sedikit dua entri luar diagonal, jadi berderajat paling tinggi $n-2$. Tidak dapat menghapus suku $t^n$; polinomial monik derajat $n$.

E5. Dari suku identitas, koefisien $t^{n-1}$ adalah $-\operatorname{tr}A$ dan suku konstan adalah $\det(-A)=(-1)^n\det A$. Di $\mathbb C$, faktorkan menjadi $\prod_j(t-\lambda_j)$. Koefisien yang sama berturut-turut $-\sum_j\lambda_j$ dan $(-1)^n\prod_j\lambda_j$. Bandingkan untuk memperoleh identitas, dengan akar dihitung menurut multiplicity.

E6. Determinan $2(-1)3=-6$. Determinan pangkat tiga $(-6)^3=-216$. Determinan invers $-1/6$.

E7. Untuk $k$ positif, induksi pada $A^kx$ memberi $\lambda^kx$. Untuk konstanta, $I x=x$. Gabungkan semua suku: jika $q(t)=c_0+\cdots+c_kt^k$, maka $q(A)x=c_0x+\sum_{j=1}^k c_j\lambda^jx=q(\lambda)x$.

E8. $tI-P^{-1}AP=P^{-1}(tI-A)P$. Determinannya sama karena $\det P^{-1}\det P=1$. Jika $Ax=\lambda x$, maka $(P^{-1}AP)(P^{-1}x)=\lambda P^{-1}x$ dan vektor hasil tak nol. Arah balik melalui perkalian $P$.

E9. Karena $A^{-1}$ ada, kalikan kiri: $B-A^{-1}BA=I_n$. Trace ruas kiri $\operatorname{tr}B-\operatorname{tr}B=0$ sedangkan ruas kanan $n\ne0$. Mustahil.

E10. Setiap kolom berjumlah enam. Maka $A^T\mathbf1=6\mathbf1$ dan transpose mempunyai nilai eigen sama dengan $A$. Sistem $(A-6I)x=0$ memberi $-5x_1+4x_2=0$, basis $(4,5)^T$. Namun $A\mathbf1=(5,7)^T$, tidak sama dengan $(6,6)^T$; jumlah kolom mengatur eigenvector dari transpose, bukan otomatis eigenvector kanan.

## Cek penguasaan

Pastikan Anda dapat menemukan **seluruh ruang eigen**, bukan hanya satu vektor eigen, dengan menyelesaikan kernel. Ulangi contoh multiplicity dua matriks dengan polinomial sama. Jangan menggunakan hitungan $n$ nilai eigen tanpa memastikan medan dan penghitungan akar berulang.

Jika kebiasaan menghafal rumus trace-determinan membuat Anda ragu untuk ukuran umum, ulangi E4–E5; bukti koefisien adalah dasar yang tidak bergantung pada diagonalisasi.
