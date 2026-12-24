# Bab PC 3.1 B — Perpotongan, berkas garis, interpolasi, dan laju perubahan

Kita mengenal persamaan garis sebagai cara menerangkan titik-titik yang memenuhi suatu hubungan. Sekarang kita menggunakan garis untuk menyelesaikan empat masalah: memilih garis yang melalui titik perpotongan, menentukan titik di antara dua titik, membuat model dari data, serta mengukur perubahan pada kurva yang bukan garis lurus.

Keempat masalah tersebut berkaitan, tetapi status kesimpulannya berbeda. Perpotongan dua garis matematis dapat ditentukan tepat melalui sistem persamaan. Sebuah garis yang cocok dengan hasil pengukuran, sebaliknya, belum tentu mengenali hukum alam yang sebenarnya.

## 1. Perpotongan garis sebagai sistem persamaan

**Kredit sumber:** R7, Courant–Robbins, revisi Ian Stewart, *What Is Mathematics?*, edisi kedua (1996), Bab II §3 hlm. 72–77 dan Appendix hlm. 526–532. R4, Spivak, *Calculus*, edisi keempat (2008), Bab 4 hlm. 56–74, khususnya soal 6–8 hlm. 70.

Misalkan dua garis di bidang dinyatakan sebagai:

```math
\begin{aligned}
L_1(x,y)&=A_1x+B_1y+C_1=0,\\
L_2(x,y)&=A_2x+B_2y+C_2=0.
\end{aligned}
```

Untuk masing-masing garis, koefisien $A_i,B_i$ tidak boleh keduanya nol. Notasi $L_i(x,y)$ menyatakan ekspresi di ruas kiri. Persamaan $L_i(x,y)=0$ menyatakan himpunan titik pada garis tersebut.

Titik perpotongan harus memenuhi kedua persamaan sekaligus. Karena itu, kita dapat menemukannya melalui eliminasi atau substitusi yang telah dipelajari di Basic Math.

### 1.1 Perpotongan yang tepat, bukan perkiraan gambar

Contoh:

```math
\begin{aligned}
2x+y-7&=0,\\
x-3y+7&=0.
\end{aligned}
```

Persamaan pertama memberi $y=7-2x$. Substitusikan ke persamaan kedua.

```math
\begin{aligned}
x-3(7-2x)+7&=0,\\
7x-14&=0,\\
x&=2.
\end{aligned}
```

Maka $y=7-4=3$. Titik perpotongannya adalah $(2,3)$.

Periksa di kedua persamaan: $2(2)+3-7=0$ dan $2-3(3)+7=0$. Verifikasi ini menunjukkan bahwa titik yang ditemukan memang berada pada kedua garis. Tidak peduli apakah dua garis pada gambar bertemu pada piksel di dekat $(2,3)$ atau sedikit meleset karena skala gambar.

### 1.2 Kapan perpotongan tunggal ada?

Definisikan bilangan berikut, yang sudah diperkenalkan sebagai determinan dua kali dua di Basic Math:

```math
\Delta=A_1B_2-A_2B_1.
```

Untuk menurunkan rumus perpotongan, kalikan persamaan pertama dengan $B_2$ dan persamaan kedua dengan $B_1$. Kurangkan keduanya:

```math
\Delta x=B_1C_2-B_2C_1.
```

Lakukan eliminasi $x$ dengan cara serupa:

```math
\Delta y=A_2C_1-A_1C_2.
```

Jika $\Delta\ne0$, kita dapat membagi kedua persamaan dengan $\Delta$.

```math
x=\frac{B_1C_2-B_2C_1}{\Delta},\qquad
y=\frac{A_2C_1-A_1C_2}{\Delta}.
```

Substitusi kembali membuktikan rumus tersebut memenuhi kedua persamaan; karena koordinatnya telah ditentukan secara tunggal, tidak mungkin ada titik perpotongan kedua.

Jika $\Delta=0$, kedua pasangan koefisien normal $(A_1,B_1)$ dan $(A_2,B_2)$ proporsional. Ada $k\ne0$ sehingga $(A_2,B_2)=k(A_1,B_1)$.

- Jika $C_2=kC_1$, kedua persamaan menerangkan garis yang sama. Ada tak hingga banyak titik bersama.
- Jika $C_2\ne kC_1$, kedua garis sejajar dan berbeda. Tidak ada titik bersama di bidang real biasa.

Syarat $\Delta\ne0$ memungkinkan pembagian, bukan sekadar mempermudah hitungan. Ketika determinannya nol, rumus pecahan tidak berlaku dan kita wajib menggunakan klasifikasi di atas.

## 2. Berkas garis dan sistem parameter

**Kredit sumber:** R7 Appendix hlm. 526–532, khususnya latihan mengenai garis melalui perpotongan dua garis pada hlm. 531. Normalisasi yang membatasi jumlah koefisien menjadi satu harus dilengkapi agar tidak kehilangan salah satu arah garis.

Sebuah **berkas garis** (*pencil of lines*) adalah keluarga garis dengan hubungan tertentu. Di bagian ini kita menggunakan berkas garis yang semuanya melalui satu titik tetap. Istilah Inggris *pencil* juga dipakai dalam geometri untuk kumpulan arah atau berkas; tidak berarti alat tulis itu sendiri.

Kata *parameter* telah diperkenalkan sebelumnya: ia adalah bilangan yang dapat kita pilih untuk menentukan anggota sebuah keluarga. Dalam keluarga garis, parameter mengubah persamaan garis, sedangkan $x,y$ tetap berperan sebagai koordinat titik.

### 2.1 Membentuk garis melalui titik potong

Kembali ke dua ekspresi garis sebelumnya:

```math
L_1(x,y)=2x+y-7,\qquad L_2(x,y)=x-3y+7.
```

Keduanya bernilai nol di $P=(2,3)$. Untuk sembarang bilangan $\alpha,\beta$, kombinasi $\alpha L_1+\beta L_2$ juga bernilai nol di $P$.

Dengan demikian, bentuk berikut memberikan garis yang melalui $P$ selama normalnya tidak nol:

```math
\alpha L_1(x,y)+\beta L_2(x,y)=0.
```

Ambil pasangan koefisien $(\alpha,\beta)=(3,1)$. Maka persamaan menjadi:

```math
3(2x+y-7)+(x-3y+7)=0.
```

Sederhanakan menjadi $7x-14=0$, atau $x=2$. Kita berhasil memperoleh garis vertikal melalui $P$, padahal kedua garis awal bukan vertikal.

### 2.2 Mengapa semua garis dalam berkas dapat diperoleh?

Asumsikan $L_1=0$ dan $L_2=0$ mempunyai tepat satu perpotongan $P=(p,q)$. Ini berarti $\Delta\ne0$.

Ambil sembarang garis $M=0$ yang juga melalui $P$, dengan:

```math
M(x,y)=Ax+By+C,\qquad (A,B)\ne(0,0).
```

Karena $P$ berada pada garis, $C=-Ap-Bq$. Jadi:

```math
M(x,y)=A(x-p)+B(y-q).
```

Demikian pula, kedua ekspresi garis awal dapat ditulis sebagai:

```math
L_i(x,y)=A_i(x-p)+B_i(y-q).
```

Agar kombinasi $\alpha L_1+\beta L_2$ tepat sama dengan $M$, cukup menentukan $\alpha,\beta$ yang memenuhi dua persamaan berikut:

```math
\begin{aligned}
A_1\alpha+A_2\beta&=A,\\
B_1\alpha+B_2\beta&=B.
\end{aligned}
```

Sistem ini mempunyai determinan $\Delta\ne0$, sehingga ada tepat satu pasangan solusi. Karena $(A,B)\ne(0,0)$, pasangan koefisien tersebut bukan $(0,0)$.

Maka **setiap** garis yang melalui $P$ diperoleh dari kombinasi itu. Di sisi lain, tiap pasangan $(\alpha,\beta)\ne(0,0)$ menghasilkan normal tak nol karena sistem homogen dengan determinan tidak nol hanya mempunyai solusi nol. Jadi kita juga tidak memasukkan persamaan yang bukan garis.

### 2.3 Rasio koefisien dan normalisasi

Jika kita mengalikan seluruh persamaan dengan skalar $k\ne0$, himpunan titik penyelesaiannya tidak berubah. Persamaan $2x-6y=0$ dan $x-3y=0$, misalnya, menggambarkan garis yang sama.

Oleh sebab itu, pasangan $(\alpha,\beta)$ dan $(k\alpha,k\beta)$ menentukan anggota berkas yang sama. Yang penting adalah **rasio koefisien**, yang biasa ditulis $[\alpha:\beta]$ dengan pasangan tak nol; kelak notasi ini digunakan sebagai koordinat projektif. Ini bukan sebuah pecahan yang harus mempunyai penyebut tidak nol.

Ada dua cara praktis untuk menormalisasi parameter.

Pertama, jika $\alpha\ne0$, bagi dengan $\alpha$ dan gunakan:

```math
L_1+tL_2=0,\qquad t=\frac{\beta}{\alpha}.
```

Garis $L_2=0$ sendiri tidak diperoleh dari parameter real $t$ berhingga karena kasusnya $\alpha=0$. Garis itu harus disertakan secara tersendiri.

Kedua, jika $\alpha+\beta\ne0$, kita bisa membagi keduanya dengan jumlah tersebut:

```math
(1-s)L_1+sL_2=0,\qquad
s=\frac{\beta}{\alpha+\beta}.
```

Di sini $s$ boleh sembarang real. Menuntut $0\le s\le1$ justru membatasi berkas pada sebagian anggota.

Masalahnya muncul ketika $\alpha+\beta=0$. Dalam kasus itu, kedua koefisien adalah $\alpha,-\alpha$ dengan $\alpha\ne0$. Normalisasi jumlah menjadi satu tidak mungkin, tetapi garisnya tetap sah, yaitu $L_1-L_2=0$.

Contoh sederhana: ambil $L_1=x$ dan $L_2=y$. Bentuk $(1-s)x+sy=0$ tidak dapat menghasilkan garis $x-y=0$. Jika koefisiennya sebanding dengan $(1,-1)$, jumlah koefisien mestinya nol, padahal dalam bentuk ini jumlahnya satu.

Dengan memasukkan semua pasangan tidak nol, termasuk pasangan dengan jumlah nol, kita menghindari celah tersebut. Ini melengkapi bentuk parameter pada latihan R7 yang memakai koefisien berjumlah satu.

### 2.4 Memilih anggota berkas melalui satu titik tambahan

Misalkan kita ingin memperoleh garis melalui $P=(2,3)$ dan $Q=(5,4)$, menggunakan ekspresi $L_1,L_2$ dari bagian 2.1.

Hitung nilai di $Q$:

```math
L_1(5,4)=7,\qquad L_2(5,4)=0.
```

Agar garis $\alpha L_1+\beta L_2=0$ melalui $Q$, kita harus memilih $7\alpha+0\beta=0$. Jadi $\alpha=0$ dan $\beta\ne0$. Garis yang dicari adalah $L_2=0$.

Jika titik tambahan sudah sama dengan $P$, syarat tambahannya tidak menentukan anggota khusus: setiap garis berkas melewati $P$.

Jika $Q\ne P$, kedua nilai $L_1(Q),L_2(Q)$ tidak mungkin sama-sama nol, karena $P$ satu-satunya titik potong. Kita dapat memilih secara langsung:

```math
[\alpha:\beta]=[L_2(Q):-L_1(Q)].
```

Substitusikan dan hasilnya nol. Pasangan itu tak nol berdasarkan alasan sebelumnya.

### 2.5 Batas: garis awal sejajar atau berhimpit

Pembuktian bahwa seluruh pasangan koefisien tak nol menghasilkan garis dan mencakup semua anggota berkas memerlukan $\Delta\ne0$. Pada garis sejajar atau berimpit, kondisi itu gagal.

Ambil dua garis sejajar $L_1=x-2$, $L_2=x-5$. Kombinasi menghasilkan:

```math
(\alpha+\beta)x-(2\alpha+5\beta)=0.
```

Jika $\alpha+\beta\ne0$, persamaannya adalah garis vertikal lain. Jika $\alpha+\beta=0$ dan pasangan tak nol, persamaannya menjadi konstanta tak nol sama dengan nol, sehingga tidak mempunyai titik.

Untuk dua garis yang berhimpit, ada kombinasi tak nol yang membuat setiap koefisien persamaan hilang, sehingga diperoleh $0=0$ dan seluruh bidang menjadi himpunan solusi. Itu bukan garis.

Geometri projektif dapat menambahkan titik di tak hingga sebagai cara terstruktur memperlakukan garis sejajar. Di sini kita tidak mengubah model bidang real dan tidak menyebut dua garis sejajar sebagai memiliki perpotongan real berhingga.

## 3. Kombinasi konveks dan interpolasi pada ruas

**Kredit sumber:** R4 Bab 4 soal 2 hlm. 68–69; R7 Appendix hlm. 526–532, 537–538. Penjelasan interval, ruas vektor dan estimasi diadaptasi secara orisinal. R7 menggunakan hubungan titik tengah; syarat tambahan untuk memperluasnya ke seluruh bobot real dibahas eksplisit.

Jika kita mempunyai dua bilangan $a<b$, setiap bilangan di antaranya dapat dinyatakan menggunakan satu parameter $t$.

### 3.1 Dua arah hubungan interval tertutup

Mulailah dari bentuk:

```math
x=(1-t)a+tb=a+t(b-a).
```

Jika $0\le t\le1$ dan $b-a>0$, maka:

```math
0\le t(b-a)\le b-a.
```

Tambah $a$ pada ketiga ruas. Diperoleh $a\le x\le b$, sehingga $x\in[a,b]$.

Sebaliknya, ambil sembarang $x\in[a,b]$. Kurangkan $a$ lalu bagi dengan bilangan positif $b-a$:

```math
0\le \frac{x-a}{b-a}\le1.
```

Definisikan $t=(x-a)/(b-a)$. Maka $a+t(b-a)=x$. Parameter ini tunggal, karena persamaan $x=a+t(b-a)$ dapat diselesaikan terhadap $t$ dengan $b-a\ne0$.

Dengan demikian dua himpunan berikut benar-benar sama:

```math
[a,b]=\{(1-t)a+tb:0\le t\le1\}.
```

Jika intervalnya terbuka, gunakan ketaksamaan tegas di kedua arah.

```math
(a,b)=\{(1-t)a+tb:0<t<1\}.
```

Titik ujung termasuk persis ketika parameter ujung diizinkan. Dengan $0\le t<1$, misalnya, kita memperoleh interval $[a,b)$.

Jika $a=b$, pembagian dengan $b-a$ tidak sah. Setiap $t$ menghasilkan $a$; interval tertutup menjadi himpunan satu titik, sedangkan interval terbuka $(a,a)$ kosong.

### 3.2 Proporsi perjalanan

Parameter $t$ menunjukkan bagian jarak dari $a$ ke $b$. Untuk $t=0$, kita berada di awal. Untuk $t=1$, kita berada di akhir.

Jika $t=1/2$, kita tepat di titik tengah:

```math
(1-1/2)a+(1/2)b=\frac{a+b}{2}.
```

Jika $t=3/8$, kita bergerak tiga dari delapan bagian sama panjang menuju $b$.

Contoh: pada interval $[-6,10]$, panjangnya $16$. Titik tiga per delapan perjalanan adalah $-6+(3/8)16=0$.

Perhatikan bahwa “tiga per delapan perjalanan” bukan berarti langsung mengambil $(3/8)b$. Rumus itu hanya cocok jika titik awal nol.

### 3.3 Kombinasi konveks dalam bidang

Kata *konveks* (*convex*) berakar pada Latin *convexus*, melengkung keluar. Istilah geometris ini mempunyai definisi yang tepat: suatu himpunan konveks berisi seluruh ruas garis antara setiap pasangan titiknya.

Untuk titik $P=(p_x,p_y)$ dan $Q=(q_x,q_y)$, ekspresi:

```math
R(t)=(1-t)P+tQ
```

berarti menggabungkan koordinatnya secara terpisah.

```math
R(t)=\bigl((1-t)p_x+tq_x,\ (1-t)p_y+tq_y\bigr).
```

Jika $0\le t\le1$, kedua bobot tidak negatif dan jumlahnya satu. Inilah **kombinasi konveks** dua titik.

Jika $P\ne Q$, vektor $R(t)-P=t(Q-P)$ mempunyai arah yang sama dengan perjalanan dari $P$ ke $Q$ untuk $t>0$, dan panjang $t$ kali panjang ruas untuk $0\le t\le1$. Oleh sebab itu setiap $R(t)$ terletak pada ruas tertutup dari $P$ ke $Q$.

Sebaliknya, setiap titik pada ruas itu terletak searah dari $P$ ke $Q$, dengan jarak dari $P$ di antara nol dan $|Q-P|$ (di sini tanda mutlak vektor berarti panjang). Ambil $t$ sebagai rasio jaraknya terhadap panjang ruas. Maka vektor perpindahannya adalah $t(Q-P)$. Ini membuktikan bahwa semua titik ruas diperoleh oleh bentuk tadi.

Pada $0<t<1$, kedua titik ujung dikeluarkan. Jika $P=Q$, semua parameter menghasilkan titik yang sama; tidak terdapat titik interior ruas antara dua ujung berbeda.

Contoh: untuk $P=(-4,6)$ dan $Q=(8,-2)$, ambil $t=1/4$.

```math
R=P+\frac14(Q-P)=(-1,4).
```

Pemeriksaannya: vektor dari $P$ ke $Q$ adalah $(12,-8)$, seperempatnya $(3,-2)$. Tambahkan pada $(-4,6)$.

Parameter di luar interval $[0,1]$ menghasilkan titik pada garis yang sama di luar ruas. Misalnya $t=-1$ memberi titik $2P-Q$. Ini masih kombinasi afin, yaitu bobot berjumlah satu, tetapi bukan kombinasi konveks.

### 3.4 Interpolasi linear

Kata *interpolasi* (*interpolation*) berkaitan dengan gagasan menyisipkan nilai di antara nilai yang sudah ada. Dalam bab ini interpolasi linear berarti menggunakan garis yang menghubungkan dua titik data.

Misalkan kita mengetahui dua titik data $(a,Y_a)$, $(b,Y_b)$ dengan $a<b$. Untuk masukan $x\in[a,b]$, hitung dulu $t$:

```math
t=\frac{x-a}{b-a}.
```

Kemudian interpolator linear $L$ memberi:

```math
L(x)=(1-t)Y_a+tY_b
    =Y_a+\frac{Y_b-Y_a}{b-a}(x-a).
```

Rumus kedua menunjukkan bahwa gradien garis adalah $(Y_b-Y_a)/(b-a)$.

Contoh: termometer memberikan pembacaan $18$ pada waktu $2$ menit dan $34$ pada waktu $10$ menit. Untuk $x=5$ menit, fraksi perjalanan waktu adalah:

```math
t=\frac{5-2}{10-2}=\frac38.
```

Estimasi linear:

```math
L(5)=18+\frac38(34-18)=24.
```

Nilai ini merupakan pembacaan yang diprediksi **oleh model garis**, bukan jaminan suhu sebenarnya pada menit kelima.

### 3.5 Batas nilai interpolator dan batas galat

Untuk $0\le t\le1$, interpolator selalu berada di antara kedua hasil ujung.

```math
\min\{Y_a,Y_b\}\le (1-t)Y_a+tY_b\le\max\{Y_a,Y_b\}.
```

Untuk membuktikan, jika $Y_a\le Y_b$, gunakan $L=Y_a+t(Y_b-Y_a)$ dan $0\le t\le1$. Jika $Y_a>Y_b$, gunakan bentuk $L=Y_b+(1-t)(Y_a-Y_b)$.

Batas tersebut menjamin nilai garis, bukan selisih garis dari fungsi yang tidak diketahui.

Contoh, pada interval $[0,4]$ dengan kedua hasil ujung nol, interpolator bernilai nol. Namun fungsi nyata mungkin saja mengambil bentuk:

```math
F_K(x)=Kx(4-x)
```

untuk suatu bilangan $K>0$. Pada kedua ujung hasilnya nol, sama persis dengan data. Pada titik tengah $x=2$, hasilnya $4K$. Pilih $K$ sebesar apa pun. Galat interpolasi pada titik tengah dapat menjadi sebesar apa pun.

Jadi dua data ujung saja tidak memberikan batas galat universal, bahkan apabila fungsi yang mendasarinya polinomial yang kontinu.

Jika kita mengetahui tambahan bahwa fungsi asli tidak menurun atau tidak menaik pada seluruh interval, nilai aslinya juga berada di antara kedua hasil ujung. Maka:

```math
\lvert F(x)-L(x)\rvert\le\lvert Y_b-Y_a\rvert.
```

Ini batas kasar tetapi sah. Tanpa informasi monotonisitas atau asumsi lain, batas itu tidak dijamin.

Jika nilai ujung diukur dengan galat masing-masing tidak lebih dari $e_a,e_b\ge0$, interpolator yang dibentuk dari data ukur $\widetilde Y_a,\widetilde Y_b$ dibandingkan dengan interpolator yang memakai nilai ujung asli memenuhi:

```math
\begin{aligned}
\lvert \widetilde L(x)-L(x)\rvert
&\le(1-t)e_a+te_b.
\end{aligned}
```

Bukti menggunakan ketaksamaan segitiga pada gabungan galat ujung dan fakta bahwa bobot tidak negatif. Ini batas ketidakpastian akibat galat di ujung, bukan total galat antara garis dengan fungsi asli di tengah.

### 3.6 Kekonveksan fungsi dan garis interpolasi

Jangan samakan himpunan konveks dengan fungsi konveks. Fungsi real $F$ pada suatu interval disebut **konveks** jika untuk dua masukan $a,b$ dan setiap $t\in[0,1]$ berlaku:

```math
F((1-t)a+tb)\le(1-t)F(a)+tF(b).
```

Secara geometris, grafik terletak tidak lebih tinggi daripada garis sekan yang menghubungkan dua titiknya, di antara kedua masukan tersebut.

Untuk contoh $F(x)=x^2$, kita dapat membuktikannya dengan aljabar. Kurangi nilai kuadrat di masukan interpolasi dari interpolasi kedua hasil:

```math
\begin{aligned}
(1-t)a^2+tb^2-((1-t)a+tb)^2
 &=t(1-t)(b-a)^2\\
 &\ge0.
\end{aligned}
```

Alasan ketaksamaan adalah $t(1-t)\ge0$ dan $(b-a)^2\ge0$.

Ini juga memberikan galat eksak interpolasi kuadrat. Karena $t(1-t)\le1/4$ (setara dengan $(t-1/2)^2\ge0$), galat terbesar tidak melebihi $(b-a)^2/4$. Itu hasil khusus bagi fungsi kuadrat yang diketahui, bukan batas untuk fungsi sebarang.

Apabila $a\ne b$ dan $0<t<1$, kedua faktor positif kecuali kuadrat jarak yang pasti positif. Pada kasus ini ketaksamaan tegas. Sifat demikian disebut konveks tegas. Fungsi afin konveks tetapi tidak konveks tegas, sebab garis interpolasi sama persis dengan grafiknya.

### 3.7 Mengapa satu syarat titik tengah belum cukup?

Sumber R7 Appendix hlm. 537–538 memperkenalkan ketaksamaan titik tengah:

```math
F((a+b)/2)\le\frac{F(a)+F(b)}2.
```

Jika berlaku bagi semua pasangan dalam interval, kita menyebutnya syarat konveks titik tengah. Syarat tersebut mengikuti langsung dari kekonveksan penuh dengan memilih $t=1/2$.

Kita dapat menggunakannya berulang untuk bobot berbentuk dyadik, yakni $k/2^n$ dengan $0\le k\le2^n$. Pada tahap pertama bobot yang diperiksa adalah $0,1/2,1$. Pada tahap berikutnya, ambil titik tengah antara titik-titik berdekatan dari tahap itu; kita mendapat $1/4$ dan $3/4$.

Induksi memberi ketaksamaan pada semua bobot dyadik. Untuk indeks genap di tahap berikutnya, bobotnya sudah ada di tahap sebelumnya. Untuk indeks ganjil, bobotnya titik tengah dua bobot berdekatan dari tahap sebelumnya. Terapkan ketaksamaan titik tengah pada dua masukan itu dan batas tahap sebelumnya pada kedua hasilnya.

Karena bobot dyadik padat dalam $[0,1]$, kita mungkin ingin memperluas hasil ke semua bobot real. Tetapi kepadatan saja tidak cukup untuk memindahkan ketaksamaan ke limit nilai fungsi. Kita memerlukan sifat tambahan seperti kontinuitas.

Apabila $F$ kontinu, pilih deret bobot dyadik yang mendekati $t$. Kedua ruas ketaksamaan mendekati ruas yang diinginkan, sehingga ketaksamaan penuh berlaku. Pembuktian limit secara formal menunggu bab limit. Ada syarat regularitas lain yang juga cukup, misalnya keterbatasan lokal yang sesuai, tetapi kita tidak membuktikannya di sini.

Jangan memperlakukan konveks titik tengah sebagai definisi yang selalu ekuivalen dengan konveks penuh tanpa menyebut asumsi yang diperlukan. Jangan pula menyatakan kesamaan hanya ketika $a=b$ untuk semua fungsi konveks: fungsi afin menjadi penyangkal. Kesamaan di titik berbeda baru dilarang oleh konveksitas tegas pada bobot interior.

## 4. Model afin, kalibrasi, dan satuan

**Kredit sumber:** R3, Silvanus P. Thompson dan Martin Gardner, *Calculus Made Easy*, edisi perluasan (1998), Preliminary Chapter 1 hlm. 10–17 (PDF 17–24); R7 VI §1 hlm. 273–289. Pemodelan dan contoh kalibrasi ini merupakan sintesis pedagogis, bukan soal yang disalin.

Sebuah fungsi matematis dapat digunakan untuk menduga hubungan suatu besaran input dengan besaran output. Untuk hubungan laju konstan, model yang sering dipilih adalah:

```math
Y(x)=mx+c.
```

Secara aljabar modern, ini disebut fungsi afin. Fungsi linear dalam arti ketat memenuhi $c=0$, sehingga mempertahankan penjumlahan dan perkalian skalar. Dalam sejumlah buku lama, termasuk pembahasan dasar grafik, kedua jenis sering disebut linear karena grafiknya berupa garis. Kita akan memakai kata afin ketika perlu membedakan kedua struktur.

### 4.1 Laju konstan: apa yang diasumsikan?

Pada dua masukan $a<b$, selisih hasil model ialah:

```math
Y(b)-Y(a)=m(b-a).
```

Maka rasio perubahan hasil terhadap perubahan masukan selalu sama dengan $m$. Inilah arti laju konstan.

Contohnya, sebuah tangki berisi $12$ liter dan menerima aliran air tetap $3$ liter per menit. Jika tidak ada kebocoran dan tidak ada aliran keluar, setelah $t$ menit volumenya diprediksi oleh:

```math
V(t)=12+3t.
```

Koefisien $3$ memiliki satuan liter per menit. Intersep $12$ liter, bukan liter per menit, karena menyatakan volume awal.

Kita juga perlu membatasi domain. Jika kapasitas tangki $42$ liter, model laju tambahan yang sama berlaku sampai tangki penuh pada $t=10$ menit. Prediksi $V(20)=72$ liter bukan volume yang dapat ditampung oleh tangki. Aljabar di balik rumus masih benar, tetapi penerapan model telah keluar dari asumsi fisik.

### 4.2 Kalibrasi dari dua data

**Kalibrasi** berarti menetapkan hubungan antara pembacaan suatu alat atau model dengan besaran rujukan yang diketahui. Kata ini berhubungan dengan *calibre*, ukuran atau ukuran standar melalui tradisi pengukuran.

Sebagai contoh, sebuah sensor menghasilkan pembacaan tegangan $0.4$ volt pada suhu $10^\circ\mathrm C$, dan $2.0$ volt pada suhu $50^\circ\mathrm C$. Kita menduga model suhu dari tegangan adalah afin.

Satuan masukan adalah volt, satuan hasil derajat Celsius. Gradiennya:

```math
m=\frac{50-10}{2.0-0.4}=25.
```

Satuan gradien adalah derajat Celsius per volt. Dengan bentuk titik-lereng:

```math
T(v)=10+25(v-0.4)=25v.
```

Pada pembacaan $1.2$ volt, estimasi suhu adalah $30^\circ\mathrm C$.

Ini bukan pembuktian bahwa sensor benar-benar mempunyai hubungan afin pada semua tegangan. Kita baru menemukan satu garis yang cocok tepat dengan dua data kalibrasi.

### 4.3 Data tambahan dan residu

Sebuah data ketiga memberi suhu rujukan $32^\circ\mathrm C$ ketika tegangan $1.2$ volt. Model memperkirakan $30^\circ\mathrm C$. Selisih hasil ukur terhadap prediksi disebut **residu** (*residual*), terkait Latin *residere*, tersisa.

```math
e=Y_{\mathrm{ukur}}-Y_{\mathrm{model}}=32-30=2.
```

Residu dalam contoh ini dua derajat Celsius. Data ketiga tidak persis berada pada garis kedua data pertama.

Ada beberapa penjelasan yang mungkin: alat ukur memiliki ketidakpastian; hubungan fisiknya tidak tepat afin; atau kondisi eksperimen yang dianggap tetap sebenarnya berubah. Residu sendiri tidak menentukan penyebab.

Jika toleransi yang ditetapkan untuk kalibrasi adalah satu derajat Celsius, residu dua derajat gagal memenuhi toleransi pada titik itu. Jika toleransinya tiga derajat, satu titik itu masih memenuhi toleransi, tetapi kita belum dapat menyimpulkan seluruh interval pasti memenuhinya.

Data tambahan sebaiknya diperiksa di beberapa posisi dalam domain penggunaan. Kelak kita akan mempelajari cara memilih garis terbaik ketika data tidak semua segaris; metode tersebut berbeda dari aturan dua titik yang kita pakai sekarang.

### 4.4 Mengubah skala koordinat dan satuan

Gradien adalah rasio ukuran pada dua sumbu. Ia berubah secara numerik ketika kita mengubah satuan ukuran.

Misalkan $s(t)=4+6t$, dengan posisi $s$ dalam meter dan waktu $t$ dalam detik. Laju enam meter per detik dapat ditulis dalam sentimeter per detik sebagai enam ratus sentimeter per detik.

Jika waktu diukur dalam menit, tuliskan $t=60\tau$ dengan $\tau$ menit. Maka:

```math
s(60\tau)=4+360\tau.
```

Gradien numeriknya menjadi $360$ meter per menit, tetapi gerakan yang dimodelkan sama.

Lebih umum, jika koordinat baru $X=\alpha x$ dan $Y=\beta y$ dengan $\alpha,\beta>0$, maka dari $y=mx+c$:

```math
Y=\frac{\beta}{\alpha}mX+\beta c.
```

Sudut garis pada gambar juga dapat terpengaruh oleh skala sumbu yang berbeda. Garis yang tampak lebih curam pada layar belum tentu mempunyai laju fisik lebih besar. Bandingkan gradien setelah memastikan besaran dan satuannya sepadan.

### 4.5 Model, hubungan, dan pengetahuan empiris

Hubungan fungsi hanya mengatakan bahwa kepada masukan yang dianggap sah, model menetapkan hasil tertentu. Definisi itu tidak dengan sendirinya menyatakan sebab-akibat.

Misalnya, dua pengukuran dari waktu berbeda mungkin memperlihatkan bahwa dua besaran ikut meningkat. Hubungan data tersebut tidak membuktikan bahwa yang satu menyebabkan yang lain. Kita mungkin mengabaikan variabel lain yang memengaruhi keduanya.

Pisahkan tiga hal:

- Persamaan matematis: konsekuensi logis dari definisi dan aturan aljabar.
- Asumsi pemodelan: kondisi yang harus terpenuhi agar persamaan sesuai dengan situasi.
- Data empiris: hasil observasi atau pengukuran yang dapat menguji, tetapi tidak secara otomatis membuktikan seluruh model.

Ini penting ketika memakai matematika untuk fisika, teknik, dan pemrograman simulasi.

## 5. Garis sekan dan intuisi laju yang berubah

**Kredit sumber:** R3 Preliminary Chapter 2 hlm. 18–29 (PDF 25–36), untuk intuisi proses diskret yang mendekati hasil dan keperluan limit; R4 Bab 4 hlm. 60–65 (PDF 79–84), untuk membedakan kesan grafik dan sifat yang perlu didefinisikan secara ketat.

Laju pada model afin tidak berubah. Namun banyak hubungan yang ingin kita pelajari tidak berbentuk garis. Bagaimana kita mendeskripsikan perubahan tanpa langsung memakai turunan?

### 5.1 Laju rata-rata pada selang

Misalkan $f$ adalah suatu fungsi real dan $a,b$ dua masukan berbeda dalam domain. Laju rata-ratanya adalah:

```math
\frac{f(b)-f(a)}{b-a}.
```

Ini disebut **hasil bagi selisih** (*difference quotient*). Hasil bagi berarti pembagian dua besaran yang dinyatakan jelas; penyebutnya tidak boleh nol.

Rumus tersebut juga memberi gradien garis sekan, yaitu garis yang melewati dua titik berbeda pada grafik.

Jika $f$ mengukur posisi dalam meter dan masukan mengukur waktu dalam detik, nilai ini adalah kecepatan rata-rata **bertanda**, bukan rata-rata kelajuan. Misalnya perpindahan dapat nol walaupun benda telah bergerak ke kiri dan ke kanan.

### 5.2 Contoh kecepatan rata-rata yang berubah dengan interval

Andaikan posisi suatu benda pada selang waktu yang relevan dimodelkan oleh $s(t)=2t^2$, dengan posisi dalam meter dan $t$ dalam detik.

Pada interval waktu dari $1$ ke $3$, perubahan posisi adalah $18-2=16$ meter. Selang waktu dua detik. Laju rata-rata delapan meter per detik.

Pada interval dari $3$ ke $5$, perubahan posisi adalah $50-18=32$ meter; laju rata-rata enam belas meter per detik.

Tidak ada satu gradien konstan yang dapat mewakili kedua interval itu. Ini alasan untuk mempelajari laju lokal, bukan menganggap seluruh kurva sebagai satu garis.

### 5.3 Membawa satu titik sekan mendekati titik tetap

Tetapkan masukan $a=3$, dan titik kedua $3+h$, dengan $h\ne0$. Hasil bagi selisih dari fungsi $s$:

```math
\frac{2(3+h)^2-2(3)^2}{h}.
```

Kembangkan pembilang dan faktorkan $h$:

```math
\begin{aligned}
\frac{18+12h+2h^2-18}{h}
 &=\frac{h(12+2h)}h\\
 &=12+2h,\qquad h\ne0.
\end{aligned}
```

Tabel beberapa nilai:

| $h$ (detik) | Kemiringan sekan (meter per detik) |
| --- | --- |
| $-1$ | $10$ |
| $-0.1$ | $11.8$ |
| $-0.01$ | $11.98$ |
| $0.01$ | $12.02$ |
| $0.1$ | $12.2$ |
| $1$ | $14$ |

Dari kedua sisi, semakin kecil besar $h$, semakin dekat hasil ke angka $12$. Ini bukan sekadar dugaan dari tabel: selisih terhadap dua belas adalah tepat $2h$.

Jika kita menuntut perbedaan kurang dari $0.001$, cukup pilih $0<\lvert h\rvert<0.0005$. Ini menunjukkan sebuah gagasan toleransi yang akan kita formalkan pada bagian limit.

Kita masih tidak boleh mengganti $h$ dengan nol dalam hasil bagi awal. Pembilang dan penyebut sama-sama nol jika $h=0$, sehingga hasil bagi itu tidak terdefinisi di sana.

### 5.4 Sekan bukan otomatis garis singgung

Kata sekan terkait Latin *secare* (memotong), sedangkan tangen atau garis singgung berkaitan dengan Latin *tangere* (menyentuh).

Garis sekan dihitung dari dua titik. Garis singgung, dalam pengertian yang akan dibangun melalui kalkulus, berkaitan dengan arah lokal ketika titik-titik sekan saling mendekat. Definisi tersebut bukan sekadar “garis yang mengenai grafik pada satu titik”, karena garis singgung dapat memotong kurva lagi atau melewati kurva pada titik singgung.

Untuk fungsi $f(x)=\lvert x\rvert$, hasil bagi selisih di nol ialah $\lvert h\rvert/h$. Nilainya $1$ untuk $h>0$ dan $-1$ untuk $h<0$. Tabel dari sisi kanan saja akan menyarankan satu arah, sedangkan sisi kiri menunjukkan arah lain. Inilah peringatan bahwa pendekatan harus dipahami dari kedua sisi apabila titik itu interior domain.

Untuk fungsi afin, hasil bagi selisih selalu sama dengan gradiennya. Untuk fungsi kuadrat, hasil bagi dapat berubah menurut langkah $h$ tetapi mempunyai nilai pendekatan yang dapat diawasi. Untuk fungsi nilai mutlak di nol, kedua sisi memberikan nilai berbeda.

Kita belum mendefinisikan turunan di sini. Kita sudah memiliki alasan matematis mengapa konsep limit dan laju sesaat diperlukan, dan mengapa “masukkan nol sebagai langkah” bukan metode yang benar.

## 6. Latihan bertahap

Gunakan data dan domain yang dinyatakan. Untuk soal model, pisahkan kesimpulan aljabar dari klaim mengenai keadaan nyata.

### A — perpotongan dan berkas garis

1. Temukan perpotongan $x+y=9$ dan $2x-y=3$ dengan eliminasi.
2. Tentukan apakah $2x+3y=4$ dan $4x+6y=9$ berpotongan. Jelaskan.
3. Tentukan apakah $x-4y+2=0$ dan $-3x+12y-6=0$ berhimpit.
4. Gunakan determinan untuk menguji garis $3x+y=7$ dan $-x+2y=0$, lalu hitung titik perpotongannya.
5. Untuk $L_1=x-2$, $L_2=y+3$, tentukan titik fokus berkas dan sederhanakan $2L_1-3L_2=0$.
6. Untuk $L_1=2x+y-4$, $L_2=x-y+1$, temukan anggota berkas dengan rasio $[1:1]$.
7. Dalam berkas soal 5, pilih garis melalui titik $(4,1)$ menggunakan nilai $L_1,L_2$ di titik itu.
8. Jelaskan mengapa bentuk $L_1+tL_2=0$ perlu menambahkan satu anggota jika $L_1,L_2$ berpotongan tunggal.
9. Berikan pasangan $(\alpha,\beta)$ yang tidak dapat dinormalisasi menjadi jumlah satu, tetapi menghasilkan garis melalui asal pada berkas $L_1=x,L_2=2y$.
10. Untuk $L_1=x-4$ dan $L_2=x+1$, hitung kombinasi $L_1-L_2$ dan jelaskan mengapa bukan garis.
11. Jika $L_2=2L_1$, temukan pasangan tak nol yang menghasilkan $0=0$.

### B — kombinasi konveks dan interpolasi

12. Nyatakan $x=7$ sebagai $(1-t)2+t12$ dan hitung $t$.
13. Tentukan titik seperlima perjalanan dari $-9$ menuju $6$.
14. Untuk $a<b$, buktikan $x\in(a,b]$ tepat ketika $x=(1-t)a+tb$ dengan $0<t\le1$.
15. Tentukan titik tengah $P=(2,-5)$ dan $Q=(10,7)$.
16. Tentukan titik dua pertiga perjalanan dari $P=(-3,1)$ ke $Q=(6,10)$.
17. Pada soal 16, hitung $R(t)$ untuk $t=2$. Apakah kombinasi konveks?
18. Temukan interpolasi saat $x=4$ dari data $(1,12)$ dan $(7,30)$.
19. Dari data $(2,50)$ dan $(6,30)$, estimasikan pada $x=5$ dan jelaskan mengapa hasilnya di antara dua hasil ujung.
20. Jika fungsi asli naik pada $[0,3]$ dengan hasil ujung $2$ dan $11$, berikan batas kasar galat interpolasi.
21. Jika data ujung mempunyai galat tidak lebih dari $0.2$ dan $0.6$, hitung batas galat interpolator terhadap interpolator data tepat pada $t=1/4$.
22. Bandingkan nilai asli dan interpolator fungsi $f(x)=x^2$ pada titik tengah interval $[1,5]$. Hitung galatnya.
23. Buktikan setiap fungsi afin konveks dengan menunjukkan ketaksamaan sebenarnya berupa kesamaan.
24. Mengapa konveks titik tengah tidak boleh diperluas ke semua bobot real hanya dengan menyebut kepadatan dyadik?

### C — model laju konstan

25. Sebuah bak berisi lima liter dan menerima air dua liter per menit tanpa aliran keluar. Tulis model volume dan tentukan waktu hingga volume 17 liter.
26. Bak pada soal sebelumnya berkapasitas 21 liter. Tentukan batas waktu model sebelum meluap.
27. Dua data kalibrasi alat adalah $(2,15)$ dan $(6,27)$. Temukan fungsi afin. Jika data ketiga $(4,22)$, hitung residunya.
28. Pada soal 27, jika nilai masukan dalam volt dan nilai hasil dalam newton, apa satuan gradien dan intersep?
29. Kecepatan konstan sebuah objek adalah $2.5$ meter per detik. Ubah ke meter per menit dan sentimeter per detik.
30. Model $y=5x-2$ ditampilkan dengan koordinat $X=2x$, $Y=3y$. Tentukan persamaan pada koordinat baru.
31. Sebuah model garis cocok sempurna pada dua data ujung. Apakah itu membuktikan semua pengukuran di antaranya cocok? Jelaskan dengan contoh fungsi berbeda.

### D — laju rata-rata dan sekan

32. Untuk $f(x)=x^2+1$, hitung laju rata-rata dari $x=2$ ke $x=5$.
33. Untuk $f(x)=4-3x$, buktikan hasil bagi selisih pada setiap pasangan masukan berbeda bernilai sama.
34. Untuk $f(x)=3x^2$, hitung hasil bagi selisih antara $x=2$ dan $x=2+h$ dengan $h\ne0$.
35. Dari jawaban 34, pilih batas bagi $\lvert h\rvert$ agar laju sekan berbeda dari $12$ kurang dari $0.03$.
36. Untuk $f(x)=\lvert x-4\rvert$, hitung hasil bagi selisih dari $4$ ke $4+h$ pada kasus $h>0$ dan $h<0$.
37. Posisi benda pada detik ke-0 adalah dua meter dan pada detik ke-5 juga dua meter. Apakah kecepatan rata-ratanya nol? Apakah kita mengetahui bahwa benda tidak bergerak?
38. Jelaskan perbedaan garis sekan dan gagasan garis singgung, serta alasan langkah $h=0$ tidak boleh dimasukkan ke hasil bagi selisih.

## 7. Pembahasan latihan

### A

1. Jumlahkan persamaan: $3x=12$, sehingga $x=4$. Maka $y=5$. Substitusi memeriksa kedua persamaan.
2. Normal kedua garis proporsional dengan faktor dua, tetapi konstanta kanan yang pertama jika dikalikan dua menjadi delapan, bukan sembilan. Garis sejajar berbeda, tanpa perpotongan real.
3. Persamaan kedua tepat $-3$ kali persamaan pertama. Garis berhimpit.
4. Determinan $3(2)-(-1)(1)=7\ne0$. Persamaan kedua memberi $x=2y$, sehingga $7y=7$; perpotongannya $(2,1)$.
5. Titik fokusnya $(2,-3)$. Kombinasi $2(x-2)-3(y+3)=0$ memberi $2x-3y-13=0$.
6. $L_1+L_2=3x-3=0$, atau $x=1$.
7. Nilai kedua ekspresi di $(4,1)$ adalah dua dan empat. Pilih $[\alpha:\beta]=[4:-2]=[2:-1]$. Garisnya $2(x-2)-(y+3)=0$, atau $2x-y-7=0$.
8. Bentuk itu mengasumsikan koefisien $L_1$ tidak nol dan menormalisasinya menjadi satu. Anggota $L_2=0$ memiliki koefisien $L_1$ nol, sehingga perlu ditambahkan sendiri.
9. Pilih $(1,-1)$, menghasilkan $x-2y=0$. Jumlah koefisien nol, dan pengalian dengan skalar tak nol tidak dapat membuat jumlahnya satu.
10. $L_1-L_2=-5$. Persamaan $-5=0$ tidak memiliki solusi, sehingga bukan garis.
11. Pilih $(2,-1)$, sehingga $2L_1-L_2=0$. Seluruh bidang memenuhi persamaan itu, bukan hanya garis asal.

### B

12. $7=2+10t$, jadi $t=1/2$.
13. $-9+(1/5)(6-(-9))=-9+3=-6$.
14. Jika $0<t\le1$, kalikan dengan $b-a>0$ lalu tambah $a$ untuk memperoleh $a<x\le b$. Sebaliknya jika $a<x\le b$, kurangkan $a$ dan bagi dengan $b-a$; diperoleh $0<(x-a)/(b-a)\le1$. Ambil nilai itu sebagai $t$.
15. Rata-rata koordinatnya $(6,1)$.
16. Selisih koordinat $Q-P=(9,9)$, maka $P+(2/3)(9,9)=(3,7)$.
17. $P+2(9,9)=(15,19)$. Bobotnya $-1,2$, sehingga bukan kombinasi konveks. Titik berada pada garis di luar ruas.
18. $t=(4-1)/(7-1)=1/2$. Interpolasi $12+(1/2)(30-12)=21$.
19. $t=(5-2)/(6-2)=3/4$. Interpolasi $50+(3/4)(-20)=35$. Bobot kedua hasil tidak negatif dan berjumlah satu, sehingga hasil berada di antara 30 dan 50.
20. Nilai asli dan interpolator keduanya di antara dua dan sebelas. Selisih absolut paling besar sembilan.
21. $(3/4)(0.2)+(1/4)(0.6)=0.3$. Ini batas galat akibat ketidakpastian titik ujung, bukan galat kurva terhadap garis.
22. Titik tengah adalah tiga. Nilai asli $9$; interpolator dari nilai ujung satu dan 25 adalah $(1+25)/2=13$. Galat absolut empat, sesuai $(5-1)^2/4=4$.
23. Jika $F(x)=mx+c$, maka $F((1-t)a+tb)=m((1-t)a+tb)+c$. Distribusikan $m$ dan tulis $c=(1-t)c+tc$; diperoleh $(1-t)F(a)+tF(b)$. Jadi konveks, tetapi bukan konveks tegas pada interval tak trivial.
24. Kepadatan menjamin pendekatan pada masukan. Ia tidak menjamin nilai fungsi pada pendekatan juga mendekati nilai fungsi di titik tujuan. Kontinuitas atau syarat regularitas lain diperlukan.

### C

25. $V(t)=5+2t$ dengan satuan liter. Atur $5+2t=17$, sehingga $t=6$ menit.
26. Atur $5+2t=21$, memberi $t=8$ menit. Model volume yang tersimpan tanpa meluap berlaku sampai waktu itu.
27. Gradien $(27-15)/(6-2)=3$. Model $Y(x)=15+3(x-2)=3x+9$. Prediksi pada empat adalah 21; residu $22-21=1$.
28. Gradien newton per volt; intersep newton.
29. $2.5(60)=150$ meter per menit; $2.5(100)=250$ sentimeter per detik.
30. Karena $x=X/2$, $Y=3(5X/2-2)=(15/2)X-6$.
31. Tidak. Misalnya pada interval $[0,2]$ kedua data ujung nol, maka garisnya nol. Fungsi $Kx(2-x)$ juga cocok di ujung, tetapi pada $x=1$ hasilnya $K$. Data ujung tidak menentukan nilai tengah.

### D

32. Nilai ujung $5$ dan $26$, sehingga hasil bagi selisih $(26-5)/(5-2)=7$.
33. Untuk $u\ne v$, pembilang $(4-3v)-(4-3u)=-3(v-u)$. Setelah membagi dengan $v-u$, hasilnya $-3$.
34. Pembilang $3(2+h)^2-3(2)^2=12h+3h^2$. Bagi dengan $h\ne0$, diperoleh $12+3h$.
35. Selisih terhadap dua belas adalah $3\lvert h\rvert$. Maka cukup $0<\lvert h\rvert<0.01$.
36. Nilai di empat nol, sedangkan nilai di $4+h$ adalah $\lvert h\rvert$. Hasil bagi $\lvert h\rvert/h$ bernilai satu untuk $h>0$ dan negatif satu untuk $h<0$.
37. Kecepatan rata-rata bertanda nol karena perpindahan nol selama lima detik. Benda mungkin bergerak dan kemudian kembali ke posisi awal. Data ujung tidak menentukan perjalanan.
38. Garis sekan melalui dua titik grafik yang diketahui; gagasan garis singgung akan diperoleh melalui arah lokal dalam limit. Pada $h=0$, penyebut hasil bagi selisih nol, sehingga pembagian tidak terdefinisi.

## 8. Evaluasi mandiri PC 3.1 B

1. Tentukan perpotongan garis $2x-y+1=0$ dan $x+2y-8=0$ dengan determinan. Periksa hasil.
2. Dengan garis pada soal 1, tunjukkan setiap kombinasi koefisien tak nol melalui titik perpotongan. Pilih anggota $L_1-L_2=0$ dan jelaskan mengapa tidak dapat diwakili bentuk koefisien berjumlah satu.
3. Untuk $L_1=x+1$ dan $L_2=y-2$, temukan anggota berkas yang melewati $(3,0)$.
4. Buktikan bahwa $[a,b)$, dengan $a<b$, sama dengan himpunan $(1-t)a+tb$ untuk $0\le t<1$.
5. Interpolasi antara data $(3,14)$ dan $(9,38)$ pada $x=7$. Jika galat kedua hasil ujung tidak melebihi satu dan tiga, cari batas ketidakpastian interpolator terhadap interpolator data tepat.
6. Buktikan fungsi $f(x)=2x^2+3x-1$ konveks. Berikan rumus galat interpolasinya pada dua titik ujung umum $a,b$ dengan bobot $t$.
7. Sebuah model kalibrasi tekanan terhadap tegangan cocok dengan data $(1,20)$ dan $(5,52)$. Tekanan dalam kilopascal dan tegangan dalam volt. Temukan model dan satuan koefisien. Data ketiga $(3,39)$; hitung residu dan jelaskan apa yang dapat disimpulkan.
8. Pada model laju $s(t)=7-12t$, posisi diukur dalam meter dan waktu dalam detik. Tulis kembali dengan waktu dalam menit dan posisi dalam sentimeter, lalu jelaskan makna tanda laju.
9. Untuk $f(x)=x^2-5x$, sederhanakan hasil bagi selisih pada $a=4$ dengan langkah $h\ne0$. Temukan batas bagi $\lvert h\rvert$ sehingga beda laju sekan dari angka tiga kurang dari $0.002$.
10. Misalkan dua pengukuran sama persis dengan model afin. Jelaskan mengapa tidak ada batas galat universal di tengah interval berdasarkan dua data saja. Bangun contoh untuk sembarang interval $[a,b]$ dengan $a<b$.

## 9. Kunci evaluasi dan gerbang penguasaan

1. Normal kedua garis $(2,-1)$ dan $(1,2)$. Determinannya lima. Rumus eliminasi dengan $C_1=1,C_2=-8$ memberi $x=6/5$, $y=17/5$. Cek: $12/5-17/5+1=0$ dan $6/5+34/5-8=0$.
2. Di titik perpotongan, kedua ekspresi nol; kombinasi mana pun juga nol. Determinan tak nol menjamin normal kombinasi tak nol jika koefisiennya tidak keduanya nol. Selisih kedua ekspresi adalah $x-3y+9=0$. Koefisien proporsional dengan $(1,-1)$ selalu berjumlah nol, sehingga tidak bisa dinormalisasi menjadi jumlah satu.
3. Pada $(3,0)$, $L_1=4$ dan $L_2=-2$. Pilih $[\alpha:\beta]=[1:2]$, sebab $4-4=0$. Persamaan garis $x+1+2(y-2)=0$, atau $x+2y-3=0$.
4. Jika $0\le t<1$, kalikan ketaksamaan dengan $b-a>0$, lalu tambahkan $a$; hasilnya $a\le a+t(b-a)<b$. Sebaliknya jika $a\le x<b$, kurangkan $a$ dan bagi dengan $b-a$, sehingga $0\le (x-a)/(b-a)<1$. Pilih nilai ini sebagai $t$ agar menghasilkan $x$.
5. $t=(7-3)/(9-3)=2/3$. Interpolator $14+(2/3)(38-14)=30$. Batas ketidakpastian adalah $(1/3)(1)+(2/3)(3)=7/3$ satuan hasil.
6. Bagian afin tidak memberikan selisih terhadap garis interpolasi. Bagian $2x^2$ memberi selisih $2t(1-t)(b-a)^2\ge0$, sehingga fungsi konveks. Ini galat eksak berupa ordinat interpolator dikurangi nilai asli.
7. Gradien $(52-20)/(5-1)=8$ kilopascal per volt. Intersep $20-8=12$ kilopascal. Model $P(v)=8v+12$. Prediksi pada tiga volt adalah 36 kilopascal; residunya tiga kilopascal. Data ketiga tidak cocok tepat, tetapi penyebab selisih belum ditentukan.
8. Dengan waktu menit $\tau$, $t=60\tau$. Posisi sentimeter $S=100s=700-72000\tau$. Gradien negatif berarti posisi pada sumbu yang dipilih berkurang, bukan kelajuan negatif.
9. Pembilang $(4+h)^2-5(4+h)-(4^2-5\cdot4)=3h+h^2$. Setelah membagi dengan $h$, hasilnya $3+h$. Maka cukup $0<\lvert h\rvert<0.002$.
10. Jika garis interpolator adalah $L$, keluarga $F_K(x)=L(x)+K(x-a)(b-x)$ memiliki nilai sama dengan $L$ pada kedua ujung. Di titik tengah, tambahan adalah $K(b-a)^2/4$. Dengan $K$ sebesar yang diinginkan, galat dapat melampaui batas berhingga mana pun. Ini membuktikan tidak ada batas universal hanya dari dua data itu.

Kriteria penguasaan:

- Dapat menjelaskan mengapa determinan nol harus ditangani sebagai kasus berbeda.
- Dapat memperoleh seluruh berkas garis melalui pasangan koefisien tidak nol, termasuk cabang yang gagal dinormalisasi.
- Dapat membuktikan kedua arah representasi interval dan ruas, bukan hanya menggambar.
- Dapat membedakan batas interpolator, batas ketidakpastian data, dan galat terhadap fungsi asli.
- Dapat menilai asumsi pemodelan, satuan, residu, serta batas penerapan.
- Dapat menghitung hasil bagi selisih dengan langkah tidak nol serta menjelaskan mengapa limit perlu diperkenalkan.

## 10. Atribusi dan batas cakupan

- **R7:** Courant dan Robbins, revisi Ian Stewart, *What Is Mathematics?*, edisi kedua, Oxford University Press, 1996. Bab II §3 hlm. cetak 72–77, Appendix hlm. 526–532 dan 537–538, serta VI §1 hlm. 273–289 telah dibaca langsung melalui OCR dan pemeriksaan visual dalam audit sumber. Pembahasan di sini memakai perpotongan, berkas garis, bentuk parameter, segmen, hubungan fungsi, dan syarat konveksitas. Normalisasi koefisien berjumlah satu dilengkapi dengan cabang jumlah nol; konveksitas tegas dan titik tengah dibedakan.
- **R4:** Michael Spivak, *Calculus*, edisi keempat, Publish or Perish, 2008. Bab 4 hlm. cetak 56–74, terutama soal 2 hlm. 68–69 dan soal 6–8 hlm. 70 (PDF offset +19). Digunakan untuk representasi interval dua arah dan bentuk garis serta keterbatasan gambar.
- **R3:** Silvanus P. Thompson dan Martin Gardner, *Calculus Made Easy*, edisi perluasan 1998, Preliminary Chapters 1–2 hlm. 10–29 (PDF 17–36), dibaca langsung. Konsep fungsi dalam pemodelan dan motivasi perubahan serta pendekatan diambil dari lingkup ini; contoh kalibrasi, residu dan derivasi sekan adalah sintesis orisinal. Materi limit diskret yang lebih luas tetap berada pada bab limit.
- **R1:** Serge Lang, *Basic Mathematics*, 1971. Dasar sistem linear, determinan, vektor, jarak, urutan dan persamaan garis dari Basic Math digunakan sebagai prasyarat. Tidak ada locator R1 baru yang diklaim.

Pembuktian penuh limit, turunan, teorema kekonveksan yang memerlukan regularitas dan regresi tetap akan diberikan pada checkpoint yang sesuai. Bab ini tidak menuntut pembaca menggunakan turunan atau teknik optimasi yang belum didefinisikan.
