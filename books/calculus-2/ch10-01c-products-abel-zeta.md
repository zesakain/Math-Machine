# Bab 10.1 C — Penjumlahan Abel, produk deret dan produk Euler

Kita telah memiliki berbagai uji untuk deret tak hingga. Sekarang kita mempelajari operasi yang lebih halus: mengalikan dua deret, mengubah urutan penjumlahan, memberikan bobot pada deret, dan mengalikan tak hingga banyak faktor.

Setiap operasi ini memerlukan syarat konvergensi yang tepat.

## 11. Penjumlahan parsial, uji Dirichlet dan uji Abel

### Identitas penjumlahan parsial

Ambil dua barisan bilangan real $(a_n)$ dan $(b_n)$. Definisikan jumlah parsial $A_n=\sum_{k=1}^n a_k$ serta $A_0=0$.

Karena $a_n=A_n-A_{n-1}$, kita dapat menulis, untuk $m\le N$,

```math
\begin{aligned}
\sum_{n=m}^N a_n b_n
&=\sum_{n=m}^N(A_n-A_{n-1})b_n\\
&=A_Nb_N-A_{m-1}b_m+
\sum_{n=m}^{N-1}A_n(b_n-b_{n+1}).
\end{aligned}
```

Identitas ini disebut penjumlahan parsial atau transformasi Abel, dinamai menurut Niels Henrik Abel. Ia merupakan analog diskret dari integrasi parsial: perubahan salah satu faktor dipindahkan ke faktor lain.

Akan lebih nyaman untuk mengontrol ekor jika kita definisikan $B_n=\sum_{k=m}^n a_k$ dan $B_{m-1}=0$. Maka

```math
\sum_{n=m}^N a_nb_n
=B_Nb_N+\sum_{n=m}^{N-1}B_n(b_n-b_{n+1}).
```

Perhatikan bahwa kedua persamaan sampai saat ini hanya tentang jumlah berhingga.

### Uji Dirichlet

Andaikan jumlah parsial $A_n$ dibatasi: $\lvert A_n\rvert\le K$ untuk semua $n$. Andaikan pula $b_n$ menurun menuju nol.

Karena barisan menurun dengan limit nol, $b_n\ge0$. Untuk setiap $m\le n$, berlaku $\lvert B_n\rvert\le 2K$. Identitas ekor memberi

```math
\begin{aligned}
\left\lvert\sum_{n=m}^N a_nb_n\right\rvert
&\le2K b_N+2K\sum_{n=m}^{N-1}(b_n-b_{n+1})\\
&=2K b_m.
\end{aligned}
```

Karena $b_m\to0$, batas tersebut dapat dibuat sekecil apa pun, seragam untuk semua $N\ge m$. Kriteria Cauchy membuktikan konvergensi $\sum a_nb_n$.

Inilah uji Dirichlet, dinamai menurut Peter Gustav Lejeune Dirichlet.

### Contoh osilatif

Barisan $a_n$ mengulang pola $2,-1,-1$. Jumlah parsialnya mengulang $2,1,0$ dan karena itu terbatas.

Ambil $b_n=1/\sqrt n$. Uji Dirichlet menunjukkan

```math
\sum_{n=1}^\infty\frac{a_n}{\sqrt n}
```

konvergen. Tetapi $\lvert a_n\rvert\ge1$, sehingga jumlah nilai mutlak setidaknya deret $\sum 1/\sqrt n$ yang divergen. Jadi konvergensinya bersyarat.

Uji deret berselang-seling juga merupakan akibat Dirichlet: jumlah parsial $(-1)^n$ dibatasi dan bobot positif menurun menuju nol.

### Uji Abel untuk deret berbobot

Jika $\sum a_n$ sudah konvergen dan $(b_n)$ monoton serta terbatas, maka $\sum a_nb_n$ konvergen.

Buktinya: karena $b_n$ monoton dan terbatas, ia memiliki limit $L$. Tulis

```math
a_nb_n=L a_n+a_n(b_n-L).
```

Deret pertama konvergen. Jika $b_n$ menurun, selisih $b_n-L$ menurun menuju nol; gunakan Dirichlet karena jumlah parsial $a_n$ terbatas. Jika $b_n$ meningkat, gunakan Dirichlet pada $L-b_n$, lalu kalikan hasil dengan minus.

Contoh $\sum (-1)^n/n$ konvergen. Bobot $b_n=3-1/n$ meningkat dan terbatas. Dengan Abel, deret $\sum (-1)^n(3-1/n)/n$ konvergen. Ia tidak konvergen absolut karena bobotnya minimal $2$.

Syarat monoton bukan hiasan. Bila kita membolehkan bobot terbatas $b_n=(-1)^n$, deret awal yang sama berubah menjadi $\sum 1/n$ dan divergen.

## 12. Produk Cauchy dan jumlah ganda

### Mengapa urutan menjadi persoalan?

Misalkan $S=\sum_{n=0}^\infty a_n$ dan $T=\sum_{n=0}^\infty b_n$. Dalam perkalian jumlah berhingga, setiap suku $a_i$ dikalikan dengan setiap $b_j$.

Untuk deret, semua produk itu membentuk kisi dua dimensi. Salah satu urutan alami adalah mengelompokkan elemen dengan jumlah indeks yang sama.

Definisikan koefisien produk Cauchy:

```math
c_n=\sum_{k=0}^n a_kb_{n-k}.
```

Lalu muncul kandidat

```math
\sum_{n=0}^\infty c_n=ST.
```

Identitas ini belum otomatis benar. Perkalian deret bukan perkalian polinomial hingga biasa karena jumlah suku yang ditambahkan terus bertambah.

### Bukti jika dua deret konvergen absolut

Andaikan $\sum\lvert a_i\rvert=A\lt \infty$ dan $\sum\lvert b_j\rvert=B\lt \infty$. Untuk sebuah kotak indeks $0\le i,j\le L$, jumlah produk nilai mutlak di luar kotak dibatasi oleh

```math
B\sum_{i\gt L}\lvert a_i\rvert+
A\sum_{j\gt L}\lvert b_j\rvert.
```

Batas ini menuju nol ketika $L\to\infty$. Untuk membuktikannya, cukup hitung dahulu pada persegi panjang indeks berhingga, lalu ambil supremum dari jumlah nonnegatif tersebut.

Untuk suatu enumerasi yang memuat semua pasangan $(i,j)$ tepat sekali, pada akhirnya semua pasangan di dalam kotak akan tercakup. Selisih antara jumlah parsial enumerasi dan jumlah dalam kotak tidak melampaui batas ekor tadi.

Sementara jumlah bertanda dalam kotak adalah

```math
\left(\sum_{i=0}^L a_i\right)
\left(\sum_{j=0}^L b_j\right)\longrightarrow ST.
```

Karena itu semua enumerasi pasangan memberikan jumlah yang sama, bahkan konvergen absolut. Pengelompokan diagonal produk Cauchy juga sah. Dari ketaksamaan segitiga, $\sum\lvert c_n\rvert\le AB$.

Prinsip yang sama menunjukkan jumlah ganda dapat ditukar urutannya ketika jumlah nilai mutlak hingga. Untuk suku nonnegatif, jumlah sebagai supremum jumlah hingga juga tidak bergantung urutan, meskipun nilainya dapat $+\infty$.

### Mertens: satu faktor absolut sudah cukup untuk diagonal

Andaikan $\sum a_n$ konvergen absolut, dan $B_m=\sum_{j=0}^m b_j\to T$ (tidak harus absolut). Jumlah parsial produk diagonal ialah

```math
\sum_{n=0}^N c_n=\sum_{k=0}^N a_k B_{N-k}.
```

Kurangi $ST$:

```math
\sum_{n=0}^N c_n-ST=
\sum_{k=0}^N a_k(B_{N-k}-T)-T\sum_{k\gt N}a_k.
```

Untuk setiap $\varepsilon\gt 0$, pilih $L$ sehingga $\sum_{k\gt L}\lvert a_k\rvert$ kecil. Karena $B_m$ konvergen, ada konstanta $K$ yang membatasi $\lvert B_m-T\rvert$ untuk semua $m$. Suku dengan $k\gt L$ dibatasi oleh $K$ dikali ekor absolut tersebut.

Suku dengan $k\le L$ berjumlah berhingga. Untuk masing-masing $k$, ketika $N\to\infty$, $B_{N-k}-T\to0$. Jadi jumlah suku awal menuju nol, dan suku ekor dapat dibuat sekecil apa pun.

Hasilnya produk Cauchy konvergen ke $ST$. Ini teorema Mertens. Namun teorema ini tidak memberi izin mengurutkan semua produk pasangan sesuka hati.

### Contoh dan batas kegagalan

Ambil $a_n=2^{-n}$ dan $b_n=3^{-n}$ untuk $n\ge0$. Keduanya absolut dan jumlahnya $2$ dan $3/2$.

Konvolusi diagonal adalah

```math
c_n=\sum_{k=0}^n 2^{-k}3^{-(n-k)}
=3\cdot2^{-n}-2\cdot3^{-n}.
```

Jumlahnya $6-3=3$, sesuai hasil perkalian $ST=3$.

Sebaliknya, ambil dua deret sama dengan $a_n=b_n=(-1)^n/(n+1)^{1/3}$. Keduanya konvergen bersyarat.

Setiap suku diagonal mempunyai tanda $(-1)^n$. Karena $k+1\le n+1$ dan $n-k+1\le n+1$,

```math
\lvert c_n\rvert
=\sum_{k=0}^n\frac1{[(k+1)(n-k+1)]^{1/3}}
\ge\frac{n+1}{(n+1)^{2/3}}=(n+1)^{1/3}.
```

Suku $c_n$ tidak menuju nol; bahkan besarnya tumbuh. Produk Cauchy divergen walau kedua faktor konvergen. Inilah kegagalan mendasar ketika kedua deret hanya konvergen bersyarat.

## 13. Penjumlahan Cesàro, produk tak hingga dan representasi bilangan

### Cesàro bukan konvergensi biasa

Untuk deret $\sum_{n=1}^\infty a_n$, tulis $s_n=\sum_{k=1}^n a_k$. Rata-rata jumlah parsial

```math
\sigma_n=\frac1n\sum_{k=1}^n s_k
```

disebut rata-rata Cesàro, menurut Ernesto Cesàro. Jika $\sigma_n\to L$, deret dikatakan memiliki jumlah Cesàro $L$.

Jika $s_n\to S$, maka $\sigma_n\to S$. Buktinya: bagi jumlah menjadi awalan berhingga dan ekor. Kontribusi awalan terhadap rata-rata menuju nol, sementara setiap $s_k$ pada ekor berbeda dari $S$ sebesar paling banyak $\varepsilon$.

Konversnya gagal. Pada deret $1-1+1-1+\cdots$, jumlah parsial berganti antara $1$ dan $0$. Rata-ratanya menuju $1/2$, tetapi jumlah parsial tidak memiliki limit. Pernyataan yang sah adalah jumlah Cesàro $1/2$, bukan bahwa deret biasa konvergen ke $1/2$.

Untuk deret dengan $a_n\ge0$, jumlah parsial monoton. Jika rata-rata Cesàro berhingga, jumlah parsial tidak mungkin tumbuh menuju tak hingga: misalnya $\sigma_{2n}\ge s_n/2$. Maka jumlah parsial dibatasi, konvergen, dan limitnya sama dengan Cesàro. Tidak diperlukan syarat tambahan atas $na_n$ untuk suku nonnegatif.

### Produk faktor positif

Misalkan $b_n\gt 0$. Definisikan

```math
P_N=\prod_{n=1}^N b_n.
```

Kita menyebut produk tak hingga konvergen dalam arti nonnol bila $P_N$ memiliki limit $P$ dengan $0\lt P\lt \infty$. Bila produk parsial menuju nol, limitnya ada tetapi produk tidak konvergen dalam konvensi nonnol ini.

Karena $b_N=P_N/P_{N-1}$, konvergensi nonnol mengakibatkan $b_N\to1$. Syarat perlu tersebut belum cukup.

Logaritma memberi kesetaraan:

```math
\ln P_N=\sum_{n=1}^N\ln b_n.
```

Karena logaritma kontinu pada bilangan positif dan eksponensial kontinu pada bilangan real,

```math
\prod b_n \text{ konvergen nonnol}
\Longleftrightarrow \sum\ln b_n \text{ konvergen berhingga}.
```

### Faktor berbentuk 1 ditambah suku kecil

Untuk $a\ge0$, berlaku

```math
\frac{a}{1+a}\le\ln(1+a)\le a.
```

Ini diperoleh dengan mengintegralkan $1/(1+t)$ dari $0$ ke $a$. Jika $a_n\ge0$ dan $\sum a_n$ konvergen, perbandingan menunjukkan $\sum\ln(1+a_n)$ konvergen.

Sebaliknya, apabila logaritma berjumlah berhingga, $\ln(1+a_n)\to0$, sehingga $a_n\to0$. Akhirnya $0\le a_n\le1$ dan batas bawah minimal $a_n/2$. Maka $\sum a_n$ konvergen.

Untuk $a_n\gt -1$ yang boleh bertanda, kita perlu berhati-hati. Untuk $\lvert x\rvert\le1/2$,

```math
x-\ln(1+x)=\int_0^x\frac{t}{1+t}\,dt.
```

Jika $x\lt 0$, arah integral dan tanda integran sama-sama terbalik sehingga nilainya tetap nonnegatif. Dari batas $2/3\le1/(1+t)\le2$ pada interval tersebut, diperoleh

```math
\frac{x^2}{3}\le x-\ln(1+x)\le x^2.
```

Akibatnya, bila $\sum a_n$ konvergen, produk $\prod(1+a_n)$ konvergen nonnol jika dan hanya jika $\sum a_n^2$ konvergen. Selain itu, bila $\sum a_n^2$ konvergen, produk konvergen nonnol jika dan hanya jika $\sum a_n$ konvergen. Dalam kedua kasus, $a_n\to0$ memastikan batas logaritma berlaku pada ekor.

Contoh: $a_n=(-1)^n/(n+1)^{1/3}$. Jumlah $\sum a_n$ konvergen, tetapi $\sum a_n^2$ divergen. Maka jumlah logaritma menuju $-\infty$ dan produk menuju nol.

Sebaliknya, ambil pasangan faktor

```math
b_{2n-1}=1+\frac1{\sqrt n},\qquad
b_{2n}=\frac1{1+1/\sqrt n}.
```

Produk setiap pasangan tepat $1$, dan faktor tunggal ekstra menuju $1$. Maka produk konvergen ke $1$. Akan tetapi, jika $a_k=b_k-1$, jumlah setiap pasangan adalah $1/(n+\sqrt n)$. Deret $\sum a_k$ divergen. Kedua contoh menunjukkan bahwa tanpa syarat tambahan, jumlah biasa tidak menentukan produk.

### Produk teleskopik

Untuk $n\ge2$,

```math
1-\frac1{n^2}=\frac{(n-1)(n+1)}{n^2}.
```

Produk dari $2$ sampai $N$ saling membatalkan dan menghasilkan $(N+1)/(2N)$. Limitnya $1/2$.

Contoh lain, untuk $\lvert x\rvert\lt 1$,

```math
(1+x)(1+x^2)\cdots(1+x^{2^N})=\frac{1-x^{2^{N+1}}}{1-x}.
```

Buktikan dengan pengulangan identitas $(1-z)(1+z)=1-z^2$. Karena $x^{2^{N+1}}\to0$, produk tersebut menuju $1/(1-x)$.

### Digit desimal sebagai deret

Setiap barisan digit $d_n\in\{0,1,\ldots,9\}$ mendefinisikan bilangan

```math
x=\sum_{n=1}^\infty d_n10^{-n},\qquad 0\le x\le1,
```

karena jumlah nilai mutlak dibatasi oleh $\sum 9\cdot10^{-n}=1$.

Sebaliknya, setiap $0\le x\lt 1$ mempunyai representasi digit. Definisikan sisa $r_0=x$, lalu $d_n=\lfloor10r_{n-1}\rfloor$ dan $r_n=10r_{n-1}-d_n$. Setiap sisa berada dalam $[0,1)$ dan iterasi memberi

```math
x=\sum_{n=1}^N d_n10^{-n}+10^{-N}r_N.
```

Suku sisa menuju nol. Titik $x=1$ dapat diwakili oleh digit $0.999\ldots$ atau notasi bilangan bulat $1.000\ldots$.

Untuk blok berulang yang mempunyai $k$ digit dan nilai bulat $D$ (nol awal diizinkan),

```math
0.\overline{D}=\frac{D}{10^k-1}.
```

Jika terdapat bagian tetap sepanjang $m$ digit sebelum blok yang berulang, nilai blok berulang dikali $10^{-m}$ dan ditambah nilai bagian tetap.

Sebaliknya, pembagian panjang untuk $p/q$ mempunyai paling banyak $q$ kemungkinan sisa. Suatu sisa menjadi nol atau berulang, sehingga digit berakhir atau akhirnya berulang. Representasi alternatif dengan ekor seluruh digit 9 juga berulang; tidak ada pertentangan dengan rasionalitas.

Ada keunikan kecuali pasangan ekor nol dan ekor sembilan. Jika dua representasi berbeda pertama kali pada posisi $k$, selisih pada digit itu minimal $10^{-k}$. Selisih maksimum yang dapat diberikan semua digit berikutnya adalah $\sum_{n\gt k}9\cdot10^{-n}=10^{-k}$. Agar nilai sama, kedua batas harus tercapai tepat; ini mensyaratkan digit pertama berbeda satu, dengan ekor 0 pada representasi lebih besar dan ekor 9 pada representasi lebih kecil.

### Bilangan dengan digit yang hilang

Pertimbangkan bilangan asli yang tidak mengandung digit tertentu, misalnya 7. Ada paling banyak $9^k$ bilangan yang mempunyai $k$ digit tanpa digit 7. Setiap bilangan $k$ digit setidaknya $10^{k-1}$.

Maka jumlah resiprokal pada kelompok panjang $k$ dibatasi oleh

```math
9^k10^{1-k}=10(9/10)^k.
```

Jumlah atas $k$ konvergen sebagai deret geometri. Jika kita mengumpulkan semua bilangan yang tidak memuat sekurang-kurangnya satu dari sepuluh digit, gunakan gabungan sepuluh himpunan; batas atas sepuluh kali batas tersebut masih konvergen.

Ini salah satu cara menunjukkan bahwa subderet positif dari deret harmonik dapat konvergen bila indeks yang dipilih cukup jarang.

### Pecahan Mesir

Pecahan Mesir adalah representasi bilangan rasional positif sebagai jumlah berhingga dari pecahan satuan berbeda, yaitu bilangan $1/n$ untuk $n$ bilangan bulat positif. Istilahnya merujuk pada tradisi aritmetika Mesir kuno.

Untuk $0\lt p/q\lt 1$, pilih $n=\lceil q/p\rceil$. Bila $p/q=1/n$, selesai. Jika tidak, $1/n\lt p/q$ dan

```math
0\lt \frac pq-\frac1n=\frac{pn-q}{qn},\qquad 0\lt pn-q\lt p.
```

Pembilang positif berkurang secara ketat (setelah penyederhanaan juga tidak dapat meningkat). Maka proses berhenti dalam langkah berhingga.

Selain itu, $p/q\lt 1/(n-1)$ jika $n\gt 1$. Karena itu sisa kurang dari $1/[n(n-1)]\le1/n$. Penyebut pilihan berikutnya lebih besar, sehingga pecahan satuan berbeda.

Contoh:

```math
\frac5{12}=\frac13+\frac1{12}.
```

Untuk rasional positif yang lebih besar dari satu, ambil jumlah awal deret harmonik sebesar mungkin tanpa melampaui target. Keberadaan batas langkah berhingga dijamin oleh divergensi deret harmonik. Jika jumlah awal memakai penyebut sampai $N$ dan sisanya positif, sisa kurang dari $1/(N+1)$. Terapkan algoritma tadi pada sisa; semua penyebut baru lebih besar dari $N+1$. Hasil tetap jumlah berhingga pecahan satuan berbeda.

## 14. Fungsi zeta dan produk Euler atas bilangan prima

Untuk real $s\gt 1$, deret

```math
\zeta(s)=\sum_{n=1}^\infty\frac1{n^s}
```

konvergen melalui uji integral. Huruf Yunani $\zeta$ dibaca zeta. Di sini kita hanya membahas argumen real $s\gt 1$; perluasan kompleks dan masalah nol fungsi zeta tidak diperlukan.

### Produk berhingga atas bilangan prima

Ambil suatu kumpulan berhingga prima $p_1,\ldots,p_m$. Setiap $p_i^{-s}$ berada antara nol dan satu, sehingga

```math
\prod_{i=1}^m(1-p_i^{-s})^{-1}
=\prod_{i=1}^m\left(\sum_{k=0}^\infty p_i^{-ks}\right).
```

Faktor-faktor deret geometri tersebut konvergen absolut. Dengan teorema perkalian yang telah dibuktikan, ekspansi produk berhingga memberi

```math
\sum_{k_1,\ldots,k_m\ge0}
(p_1^{k_1}\cdots p_m^{k_m})^{-s}.
```

Karena faktorisasi prima setiap bilangan bulat positif unik, setiap bilangan yang seluruh faktor primanya berada dalam kumpulan tersebut muncul tepat satu kali (termasuk 1).

### Ambil limit produk

Untuk bilangan bulat $N\ge2$, ambil seluruh prima yang tidak melebihi $N$. Produk berhingga terkait mencakup seluruh bilangan asli hingga $N$ dalam ekspansinya, sebab faktor prima dari $n\le N$ tidak lebih besar dari $N$.

Dengan semua suku nonnegatif,

```math
\sum_{n=1}^{N} n^{-s}\le
\prod_{p\le N}(1-p^{-s})^{-1}\le\zeta(s).
```

Karena batas kiri menuju $\zeta(s)$, teorema apit memberi identitas Euler:

```math
\boxed{\zeta(s)=\prod_{p\ {\rm prima}}(1-p^{-s})^{-1},\qquad s\gt 1.}
```

Kita tidak mengasumsikan di awal bahwa produk tak hingga boleh dikalikan secara formal. Pembuktian memanfaatkan hanya faktor berhingga, faktorisasi unik, dan batas jumlah positif.

### Prima tak berhingga dari deret harmonik

Andaikan hanya ada prima $p_1,\ldots,p_m$. Ambil $s=1$ pada produk **berhingga**. Masing-masing deret geometri masih konvergen, sehingga

```math
\prod_{i=1}^m (1-p_i^{-1})^{-1}
```

bernilai berhingga.

Tetapi ekspansi produk mencakup semua bilangan bulat positif, karena andaian daftar prima lengkap. Maka setiap jumlah harmonik berhingga dibatasi oleh produk tersebut. Ini bertentangan dengan divergensi deret harmonik.

Jadi terdapat tak hingga banyak bilangan prima.

Perhatikan bahwa kita tidak menetapkan nilai berhingga untuk $\zeta(1)$. Di $s=1$, deret harmonik divergen; justru pertentangan tersebut menghasilkan bukti.

Lebih lanjut, produk Euler tidak menjawab secara langsung berapa banyak prima yang kurang dari bilangan besar tertentu. Pertanyaan distribusi prima memerlukan teori lanjutan.

Dari sudut epistemologi, yaitu kajian dasar pengetahuan dan cara pembuktiannya, jumlah Cauchy, jumlah Cesàro, produk tak hingga dan jumlah biasa bukan definisi yang saling dapat dipertukarkan. Bukti yang sah menjelaskan objek apa yang memiliki limit dan mengapa operasi limit diizinkan.

## Latihan bertahap

Dalam pertanyaan konvergensi, bedakan absolut, bersyarat, divergen, serta jumlah Cesàro bila relevan.


1. Untuk $a_n=1$ dan $b_n=1/n$, hitung $A_n$ dan verifikasi penjumlahan parsial pada $m=1,N=3$.
2. Untuk $a_n=(-1)^n$, tentukan batas $K$ jumlah parsial.
3. Buktikan $\sum (-1)^n/n^{2/3}$ konvergen dengan Dirichlet.
4. Tentukan apakah deret soal 3 konvergen absolut.
5. Barisan $a_n$ mengulang $3,-2,-1$. Tentukan batas jumlah parsial dan konvergensi $\sum a_n/n^{1/4}$.
6. Barisan $a_n=1$ dan $b_n=1/n$. Mengapa Dirichlet tidak berlaku?
7. Jika $\lvert A_n\rvert\le4$, $b_n=1/n$, tentukan batas atas ekor dari $m=800$ sampai sembarang $N\ge800$.
8. Buktikan bahwa $\sum(-1)^n(2+1/n)/\sqrt n$ konvergen melalui Abel.
9. Berikan bobot terbatas nonmonoton yang mengubah deret soal 3 menjadi divergen.
10. Jika $b_n$ meningkat menuju $L$, jelaskan bagaimana uji Abel memakai $L-b_n$.
11. Hitung $c_0,c_1,c_2$ untuk $a_n=b_n=2^{-n}$, $n\ge0$.
12. Turunkan rumus umum $c_n$ untuk soal 11 dan jumlah produknya.
13. Hitung jumlah produk Cauchy $\sum a_n,\sum b_n$ untuk $a_n=3^{-n}$, $b_n=4^{-n}$.
14. Hitung bentuk $c_n$ pada soal 13.
15. Jelaskan mengapa untuk dua deret absolut, $\sum\lvert c_n\rvert\le(\sum\lvert a_n\rvert)(\sum\lvert b_n\rvert)$.
16. Jumlahkan $\sum_{i,j\ge0}2^{-i}3^{-j}$.
17. Untuk deret $\sum a_n$ dengan $a_n=2^{-n}$ dan $\sum b_n$ dengan $b_n=(-1)^n/(n+1)$, apakah Mertens berlaku? Tentukan produk.
18. Ambil $a_n=b_n=(-1)^n/(n+1)^{1/4}$. Buktikan produk Cauchy divergen.
19. Berikan contoh dua deret bersyarat yang tidak boleh dijumlahkan berdasarkan urutan produk sewenang-wenang.
20. Untuk setiap $a_n=0$ kecuali $a_0=5$, tentukan produk Cauchy dengan deret konvergen $\sum b_n=T$.
21. Hitung rata-rata Cesàro jumlah parsial deret $2-2+2-2+\cdots$.
22. Apakah deret soal 21 konvergen biasa?
23. Jika $s_n\to7$, tentukan limit rata-rata Cesàro.
24. Untuk deret $1+1+1+\cdots$, hitung rata-rata Cesàro dan tentukan perilakunya.
25. Buktikan jika semua $a_n\ge0$ dan $\sigma_n$ terbatas, maka $s_n$ terbatas.
26. Tentukan limit $\prod_{n=1}^N (1+1/n)$.
27. Tentukan limit $\prod_{n=1}^N n/(n+1)$ dan jelaskan konvensi nonnol.
28. Tentukan apakah $\prod_{n=1}^\infty(1+1/n^3)$ konvergen nonnol.
29. Tentukan apakah $\prod_{n=1}^\infty(1+1/n)$ konvergen nonnol.
30. Tentukan apakah $\prod_{n=2}^\infty(1+(-1)^n/n)$ konvergen nonnol.
31. Tentukan apakah $\prod_{n=1}^\infty(1+(-1)^n/(n+1)^{1/4})$ konvergen nonnol.
32. Hitung $\prod_{n=3}^\infty(1-1/n^2)$.
33. Hitung $\prod_{j=0}^\infty(1+3^{-2^j})$.
34. Hitung $\prod_{j=0}^\infty(1+(-1/2)^{2^j})$.
35. Untuk faktor berpasangan $b_{2n-1}=1+1/n$, $b_{2n}=1/(1+1/n)$, tentukan limit produk dan konvergensi $\sum(b_n-1)$.
36. Demonstrasikan bahwa $b_n\to1$ tidak menjamin produk nonnol.
37. Ubah $0.\overline{27}$ menjadi pecahan rasional.
38. Ubah $0.12\overline{34}$ menjadi pecahan rasional.
39. Ubah $0.\overline{007}$ menjadi pecahan.
40. Gunakan pembagian panjang untuk menentukan blok desimal $4/11$.
41. Buktikan $0.24999\ldots=0.25$.
42. Berikan batas atas untuk jumlah resiprokal bilangan $k$ digit yang tidak mempunyai digit 4.
43. Jelaskan mengapa deret resiprokal bilangan yang tidak mempunyai setidaknya satu dari sepuluh digit konvergen.
44. Pecahkan $7/15$ menjadi pecahan Mesir dengan algoritma serakah.
45. Pecahkan $11/18$ menjadi pecahan Mesir.
46. Pecahkan $7/6$ menjadi pecahan Mesir berbeda.
47. Mengapa algoritma serakah dengan residu rasional kurang dari satu berhenti setelah langkah hingga?
48. Hitung produk geometri untuk prima $2,3$ saja pada $s=2$.
49. Sebutkan bilangan positif kurang dari atau sama dengan $12$ yang muncul dalam ekspansi produk soal 48.
50. Buktikan bahwa setiap $n\le N$ muncul dalam produk berhingga Euler dengan semua prima $\le N$.
51. Buktikan batas atas $\prod_{p\le N}(1-p^{-s})^{-1}\le\zeta(s)$ untuk $s\gt 1$.
52. Gunakan dua batas untuk membuktikan produk Euler.
53. Mengapa pembuktian produk Euler tidak menyatakan $\zeta(1)$ berhingga?
54. Buktikan bahwa daftar prima berhingga bertentangan dengan deret harmonik.
55. Berikan alasan bahwa mengalikan hanya produk prima $2,3$ tidak cukup untuk memperoleh $\zeta(2)$.
56. Jika $b_1,b_2,\ldots$ positif dan $\sum\ln b_n=-\infty$, apa limit produk parsial?

## Pembahasan latihan

1. $A_n=n$. Sisi kanan identitas $3(1/3)+1(1-1/2)+2(1/2-1/3)=11/6$, sama dengan $1+1/2+1/3$.
2. Jumlah parsial berganti $-1,0$, jadi $K=1$ cukup.
3. Gunakan jumlah parsial terbatas dan bobot $n^{-2/3}$ menurun ke nol.
4. Tidak. Deret nilai mutlak adalah p-series dengan $p=2/3\lt 1$.
5. Jumlah parsial berulang $3,1,0$, sehingga $K=3$. Bobot menurun ke nol, maka konvergen. Nilai mutlak paling sedikit $1/n^{1/4}$ sehingga tidak absolut.
6. $A_n=n$ tak terbatas. Syarat Dirichlet gagal dan deret harmonik divergen.
7. Batas ekor $2K b_m=8/800=0.01$.
8. Deret $\sum (-1)^n/\sqrt n$ konvergen berselang-seling, bobot $2+1/n$ menurun dan terbatas, maka Abel berlaku.
9. Pilih $b_n=(-1)^n$. Deret berbobot menjadi $\sum n^{-2/3}$ dan divergen.
10. $L-b_n$ menurun menuju nol. Dirichlet berlaku pada deret selisih; kontribusi konstan $L\sum a_n$ sudah konvergen.
11. $c_0=1$, $c_1=1$, $c_2=3/4$.
12. Semua $n+1$ produk pada diagonal sama dengan $2^{-n}$, sehingga $c_n=(n+1)2^{-n}$. Produk jumlah kedua deret adalah $2\cdot2=4$.
13. Jumlah masing-masing $3/2$ dan $4/3$. Produk $2$.
14. $c_n=4^{-n}\sum_{k=0}^n(4/3)^k=4\cdot3^{-n}-3\cdot4^{-n}$.
15. Terapkan ketaksamaan segitiga pada setiap diagonal, kemudian jumlahkan batas pada kumpulan diagonal berhingga. Semua produk nilai mutlak dibatasi jumlah mutlak penuh $AB$.
16. Perkalian dua jumlah geometri memberi $2(3/2)=3$.
17. Faktor pertama absolut dan faktor kedua konvergen ke $\ln2$. Mertens berlaku, produk Cauchy $2\ln2$.
18. Semua suku diagonal mempunyai tanda $(-1)^n$. Besar setiap suku minimal $(n+1)^{-1/2}$, sehingga $\lvert c_n\rvert\ge\sqrt{n+1}$. Syarat suku menuju nol gagal.
19. Kedua deret pada soal 18 konvergen bersyarat, tetapi penjumlahan berdasarkan diagonal (produk Cauchy) sendiri sudah gagal.
20. $c_n=5b_n$; jumlah $5T$.
21. Jumlah parsial bergantian $2,0$, sehingga $\sigma_{2m}=1$ dan $\sigma_{2m+1}=2(m+1)/(2m+1)\to1$. Jumlah Cesàro $1$.
22. Tidak. Jumlah parsial tidak mempunyai limit biasa.
23. Limit rata-rata Cesàro $7$.
24. $s_n=n$, maka $\sigma_n=(n+1)/2$ menuju tak hingga.
25. Karena $s_n$ monoton naik dan nonnegatif, $\sum_{k=1}^{2n}s_k\ge n s_n$. Jadi $s_n\le2\sigma_{2n}$, sehingga terbatas.
26. Produk hingga teleskopik $(N+1)$, divergen menuju tak hingga.
27. Produk hingga $1/(N+1)$ menuju nol. Limit ada tetapi tidak konvergen nonnol.
28. Deret $\sum n^{-3}$ konvergen dan suku positif, sehingga produk nonnol berhingga.
29. Deret $\sum 1/n$ divergen; produk menuju tak hingga, sebagaimana soal 26.
30. Deret $\sum_{n=2}^\infty(-1)^n/n$ konvergen dan deret kuadrat konvergen, sehingga produk konvergen nonnol.
31. Deret bertanda konvergen berselang-seling, tetapi kuadratnya $\sum1/\sqrt{n+1}$ divergen. Log produk menuju $-\infty$, produk menuju nol.
32. Produk dari $2$ sampai tak hingga bernilai $1/2$. Hapus faktor pertama $3/4$: hasil $(1/2)/(3/4)=2/3$.
33. Identitas produk pangkat dua dengan $x=1/3$ memberi $1/(1-1/3)=3/2$.
34. $x=-1/2$ memberi $1/(1+1/2)=2/3$.
35. Setiap pasangan berproduk $1$ dan faktor tersisa menuju $1$, sehingga produk menuju $1$. Jumlah suku $b_n-1$ pada pasangan ialah $1/[n(n+1)]$. Deret pasangan teleskopik dan jumlah parsial ganjil mempunyai tambahan menuju nol, sehingga jumlah biasa konvergen ke $1$.
36. Misalnya $b_n=1+1/n\to1$, tetapi produk hingga $N+1$ menuju tak hingga.
37. $27/99=3/11$.
38. $12/100+(34/99)/100=(1188+34)/9900=611/4950$.
39. $7/999$.
40. $4/11$: $40=3\cdot11+7$, $70=6\cdot11+4$. Sisa awal berulang dan hasil $0.\overline{36}$.
41. Selisih dari $0.24$ adalah $\sum_{n=3}^\infty9\cdot10^{-n}=0.01$. Hasil $0.25$.
42. Ada paling banyak $9^k$ bilangan dan setiap bilangan minimal $10^{k-1}$; jumlah resiprokalnya tidak melampaui $10(9/10)^k$.
43. Gunakan gabungan sepuluh himpunan, masing-masing dengan batas geometri pada soal 42. Jumlah total dibatasi sepuluh kali jumlah geometri berhingga, walaupun beberapa bilangan terhitung lebih dari sekali pada batas atas.
44. $n=\lceil15/7\rceil=3$. Sisa $7/15-1/3=2/15$. Pilih $8$, sisa $2/15-1/8=1/120$. Hasil $1/3+1/8+1/120$.
45. Pilih $2$, sisa $11/18-1/2=1/9$. Hasil $1/2+1/9$.
46. $7/6=1+1/6$. Kedua penyebut berbeda.
47. Setiap pengurangan $1/n$, $n=\lceil q/p\rceil$, menghasilkan pembilang nonnegatif yang kurang dari $p$. Jika bukan nol, ia merupakan bilangan bulat positif yang menurun ketat, sehingga proses tidak dapat berlanjut selamanya.
48. $(1-1/4)^{-1}(1-1/9)^{-1}=(4/3)(9/8)=3/2$.
49. $1,2,3,4,6,8,9,12$. Bilangan $5,7,10,11$ membutuhkan prima selain 2 dan 3.
50. Faktorisasi prima $n$ menggunakan hanya faktor prima yang tidak lebih besar dari $n\le N$, sehingga eksponen faktornya merupakan salah satu kombinasi dalam ekspansi.
51. Ekspansi hanya menjumlahkan subset bilangan asli, setiap indeks sekali, dan semua suku nonnegatif. Jumlahnya paling banyak seluruh $\zeta(s)$.
52. Produk berhingga berada di antara jumlah parsial $\sum_{n=1}^N n^{-s}$ dan $\zeta(s)$. Batas bawah menuju batas atas, sehingga produk menuju $\zeta(s)$.
53. Hipotesis $s\gt 1$ dipakai untuk menyatakan deret penuh berhingga. Pada $s=1$ deret harmonik divergen.
54. Jika daftar prima lengkap berhingga, produk geometri pada $s=1$ berhingga. Faktorisasi unik membuat setiap bilangan asli muncul, sehingga semua jumlah harmonik parsial dibatasi. Ini bertentangan dengan divergensi.
55. Ekspansinya tidak memuat suku $1/5^2\gt 0$, sehingga secara ketat kurang dari $\zeta(2)$.
56. $P_N=\exp(\sum_{n=1}^N\ln b_n)\to0$. Ini tidak konvergen nonnol meski limitnya ada.

## Evaluasi mandiri

Setiap soal bernilai empat poin. Jangan hanya menyebut nama uji; perlihatkan syaratnya atau identitas yang digunakan.

1. Barisan $a_n$ mengulang $2,2,-4$. Buktikan $\sum a_n/n^{3/5}$ konvergen bersyarat dengan batas ekor Dirichlet.
2. Buktikan uji Abel untuk deret konvergen $\sum a_n$ dan bobot monoton meningkat menuju bilangan berhingga $L$.
3. Hitung koefisien produk Cauchy dan jumlahnya untuk $a_n=b_n=4^{-n}$, $n\ge0$.
4. Buktikan bahwa dua deret bersyarat $a_n=b_n=(-1)^n/(n+1)^{2/5}$ mempunyai produk Cauchy divergen.
5. Tentukan jumlah Cesàro dan konvergensi biasa deret $3,-3,3,-3,\ldots$.
6. Tentukan konvergensi nonnol $\prod_{n=1}^\infty(1+(-1)^n/(n+1)^{2/3})$ dan jelaskan alasan.
7. Hitung $\prod_{j=0}^\infty(1+(1/4)^{2^j})$.
8. Ubah $0.2\overline{15}$ menjadi pecahan dan tunjukkan desimal tersebut rasional.
9. Pecahkan $13/20$ menjadi pecahan Mesir dengan algoritma serakah, lalu buktikan bahwa penyebutnya berbeda.
10. Buktikan bahwa jika hanya ada sejumlah berhingga prima, deret harmonik harus memiliki jumlah berhingga. Mengapa ini suatu kontradiksi?

## Pembahasan evaluasi

**1.** Jumlah parsial mengulang $2,4,0$, sehingga $K=4$. Bobot $b_n=n^{-3/5}$ menurun menuju nol.

```math
\left\lvert\sum_{n=m}^N a_nn^{-3/5}\right\rvert\le8m^{-3/5}\longrightarrow0.
```

Kriteria Cauchy memberi konvergensi biasa. Karena $\lvert a_n\rvert\ge2$, nilai mutlak didominasi dari bawah oleh $2n^{-3/5}$ yang berderet divergen. Jadi bersyarat.

**2.** Karena $\sum a_n$ konvergen, jumlah parsialnya terbatas. Tulis $a_nb_n=La_n-a_n(L-b_n)$. Bobot $L-b_n$ menurun menuju nol, sehingga deret kedua konvergen melalui Dirichlet. Deret pertama konvergen karena hanya perkalian konstan.

**3.** Pada diagonal $n$, terdapat $n+1$ produk, seluruhnya $4^{-n}$. Maka $c_n=(n+1)4^{-n}$. Kedua deret geometri absolut dengan jumlah $4/3$. Produk Cauchy berjumlah $16/9$.

**4.** Setiap suku diagonal bertanda $(-1)^n$, sehingga

```math
\lvert c_n\rvert=\sum_{k=0}^n[(k+1)(n-k+1)]^{-2/5}
\ge(n+1)^{1/5}.
```

Suku tidak menuju nol. Kedua faktor masing-masing konvergen melalui uji berselang-seling, tetapi tidak mutlak.

**5.** Jumlah parsial adalah $3,0,3,0,\ldots$. Rata-rata Cesàro pada indeks genap $3/2$ dan pada indeks ganjil menuju $3/2$. Jadi jumlah Cesàro $3/2$. Tidak ada limit jumlah parsial biasa.

**6.** Misalkan $a_n=(-1)^n/(n+1)^{2/3}$. Semua $a_n\gt -1$. Deret $\sum a_n$ konvergen berselang-seling, dan $\sum a_n^2=\sum(n+1)^{-4/3}$ konvergen. Perbandingan $a_n-\ln(1+a_n)$ dengan $a_n^2$ memberi konvergensi jumlah logaritma. Produk positif mempunyai limit berhingga yang tidak nol.

**7.** Gunakan identitas produk hingga:

```math
\prod_{j=0}^N(1+x^{2^j})=\frac{1-x^{2^{N+1}}}{1-x}.
```

Untuk $x=1/4$, pembilang menuju satu. Hasil $4/3$.

**8.** $0.2\overline{15}=2/10+(15/99)/10=2/10+1/66=71/330$. Karena ini hasil bagi dua bilangan bulat dengan penyebut positif, bilangan itu rasional.

**9.** Pilih $n=\lceil20/13\rceil=2$. Sisa $13/20-1/2=3/20$. Pilih $7$, sisa $3/20-1/7=1/140$. Maka

```math
\frac{13}{20}=\frac12+\frac17+\frac1{140}.
```

Penyebut $2,7,140$ meningkat, sehingga berbeda. Algoritma memastikan sifat ini karena setelah pengurangan pertama residu selalu lebih kecil dari pecahan satuan terakhir.

**10.** Andaikan prima hanya $p_1,\ldots,p_m$. Setiap deret $\sum_{k=0}^\infty p_i^{-k}$ konvergen absolut, sehingga produk berhingga $\prod_{i=1}^m(1-p_i^{-1})^{-1}$ berhingga. Faktorisasi prima unik memastikan ekspansi produk memuat setiap bilangan asli tepat sekali dalam bentuk resiprokal. Dengan semua suku nonnegatif, seluruh jumlah harmonik parsial tidak melebihi nilai produk. Ini berarti deret harmonik konvergen, bertentangan dengan bukti divergensi harmonik. Maka prima tak berhingga.

### Kriteria penguasaan

Target minimal $32/40$. Periksa soal 1–4 bila masih memperlakukan konvergensi bersyarat seperti konvergensi mutlak. Ulangi soal 5–7 bila jumlah Cesàro dan produk nonnol belum jelas. Soal 10 menuntut pembuktian melalui produk berhingga, bukan manipulasi formal produk tak hingga.

## Referensi dan audit cakupan

R4 Michael Spivak, *Calculus*, edisi keempat (2008), Bab 23 hlm. 471–498, terutama hlm. 486–488 (jumlah produk dan konvergensi absolut), 492–495 (digit, produk Cauchy, Cesàro, deret dengan digit hilang), 495–498 (Dirichlet, produk tak hingga, pecahan Mesir). Identitas penjumlahan Abel terhubung dengan pembahasan Bab 19 sumber tersebut. R7 Richard Courant, Herbert Robbins dan Ian Stewart, *What Is Mathematics?*, edisi kedua (1996), suplemen Bab VIII §3 hlm. 472–482, khususnya hlm. 480–481 untuk fungsi zeta dan produk Euler serta argumen prima tak berhingga.

Semua latihan dan penjelasan disusun baru. Pembuktian Mertens, kontrol ekor produk, dan pembedaan definisi nonnol menegaskan batas operasi simbol. Produk sinus Euler, perluasan kompleks, deret pangkat dan diferensiasi suku demi suku ditangani pada bab selanjutnya.
