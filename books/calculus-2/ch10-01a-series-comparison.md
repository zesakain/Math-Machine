# Bab 10.1 A — Deret numerik — dari jumlah hingga menuju uji perbandingan

Pada bab barisan, kita belajar kapan suku-suku $a_n$ menuju suatu nilai. Sekarang pertanyaannya berbeda: kapan jumlah suku-suku tersebut mempunyai batas berhingga?

Sangat penting untuk membedakan kedua persoalan. Walaupun setiap suku semakin kecil, terdapat tak berhingga banyak suku. Akumulasi seluruh suku dapat berhingga, dapat tumbuh tanpa batas, atau dapat terus berosilasi.

**Prasyarat:** barisan, limit, kriteria Cauchy, konvergensi monoton dan kelengkapan real, aljabar suku geometri hingga, serta integral tak wajar.

**Rujukan:** R6, Mark Zegarelli, *Calculus II For Dummies*, Bab 11 hlm. 243–260 dan Bab 12 hlm. 261–282, khususnya jumlah parsial, deret geometrik, p-series, uji suku ke-n dan uji perbandingan. R4, Michael Spivak, *Calculus*, Bab 23 hlm. 471–498, khususnya hlm. 471–475, 478–479, serta latihan 23 dan 25–27 hlm. 496. R7, Courant–Robbins, VIII Supplement §3 hlm. 472–474, 480–481 (audit visual tim). Contoh, pembuktian tambahan, dan latihan di sini disusun sendiri. Uji integral lengkap, rasio/akar, absolut/kondisional, alternating, serta rearrangement dipelajari setelah dasar perbandingan.

## CII10.01 — Deret bukan barisan suku

### Istilah dan objek

Kata *series* berasal dari bahasa Latin *series*, urutan yang saling berhubungan. Dalam kalkulus, deret tak hingga ialah ekspresi penjumlahan formal yang diberi makna melalui suatu barisan jumlah parsial.

Misalkan $(a_n)$ barisan bilangan real. Untuk setiap bilangan asli $N$, jumlah

```math
S_N=\sum_{n=1}^{N}a_n
```

adalah jumlah **hingga** biasa. Kita menyebut $(S_N)$ barisan jumlah parsial.

Deret $\sum_{n=1}^\infty a_n$ disebut konvergen jika terdapat bilangan real $S$ sehingga

```math
\lim_{N\to\infty}S_N=S.
```

Jika limit ada, kita mendefinisikan nilai deret sebagai $S$. Simbol tak hingga bukan indeks terakhir dan tidak ada operasi menjumlahkan suku "ke-$\infty$".

Contoh sederhana: jika $a_n=0$ bagi $n\gt 4$, deret pasti konvergen dan nilainya sama dengan jumlah empat suku awal.

### Membaca dua barisan yang berbeda

Untuk $a_n=2^{-n}$, suku pertama $1/2,1/4,1/8,\ldots$.

Jumlah parsial pertama $S_1=1/2$, $S_2=3/4$, $S_3=7/8$. Suku-suku $a_n$ menuju nol, sementara jumlah parsial menuju satu. Dua barisan ini mempunyai fungsi yang berbeda.

Sebaliknya, jika $a_n=(-1)^{n-1}$, suku-sukunya $1,-1,1,-1,\ldots$. Jumlah parsial bergantian $1,0,1,0,\ldots$. Deret tidak konvergen, walaupun kita dapat mengelompokkan secara formal pasangan $1-1$ menjadi nol. Pengelompokan semacam itu memilih hanya sebagian jumlah parsial, bukan membuktikan limit seluruhnya.

Cara lain yang sengaja memilih nilai rata-rata jumlah parsial dapat menghasilkan konsep penjumlahan lain, tetapi bukan definisi deret biasa yang digunakan di sini.

### Divergensi dan jenisnya

Deret divergen berarti jumlah parsial gagal menuju bilangan real berhingga. Jika $S_N\to+\infty$, kita dapat menyebutnya divergen ke positif tak hingga. Jika $S_N\to-\infty$, negatif tak hingga. Jika $S_N$ berosilasi atau tidak memiliki limit extended tunggal, sebut divergensi tanpa limit tunggal.

Contoh $\sum 1$ mempunyai $S_N=N\to+\infty$. Deret $\sum(-1)^{n-1}$ berosilasi di antara 0 dan 1. Kedua deret sama-sama divergen, tetapi jenisnya berbeda.

### Kriteria Cauchy untuk deret

Dari kriteria Cauchy bagi barisan real, deret konvergen jika dan hanya jika

```math
\forall\varepsilon\gt 0\ \exists N_0\
\forall m\gt n\ge N_0:\quad
\left|\sum_{j=n+1}^{m}a_j\right|\lt \varepsilon.
```

Alasannya, $S_m-S_n$ tepat sama dengan jumlah pada ekor berhingga tersebut. Kelengkapan real memastikan jika seluruh jumlah parsial dekat satu sama lain pada ekor, mereka memiliki limit.

Kriteria ini menjelaskan apa yang harus dikendalikan: bukan satu suku saja, tetapi jumlah setiap blok ekor yang cukup jauh dari awal, sebanyak apa pun suku di blok itu.

## CII10.01 (lanjutan) — Uji suku ke-n, indeks dan operasi yang sah

### Suku harus menuju nol

Jika $\sum a_n$ konvergen, maka $S_n$ dan $S_{n-1}$ menuju nilai sama $S$. Karena

```math
a_n=S_n-S_{n-1},
```

hukum limit memberi $a_n\to S-S=0$.

Inilah uji suku ke-$n$, juga disebut kondisi lenyap (*vanishing condition*). Ia adalah **syarat perlu**, bukan syarat cukup.

- Jika $a_n$ tidak menuju nol, deret pasti divergen.
- Jika $a_n\to0$, kita belum tahu apakah deret konvergen.

Misalnya $\sum n/(2n+1)$ divergen karena sukunya menuju $1/2$. Deret $\sum \cos(n\pi)$ juga divergen: sukunya $(-1)^n$, tidak menuju nol.

Deret harmonik $\sum 1/n$ membuktikan bahwa suku menuju nol tidak cukup. Kita buktikan divergensinya pada bagian CII10.04.

Bahkan jika $S_N$ terbatas dan $a_n\to0$, deret masih dapat divergen. Ambil $S_N=\sin(\ln(N+1))$ untuk $N\ge0$, sehingga $S_0=0$. Definisikan $a_n=S_n-S_{n-1}$. Teorema nilai rata-rata dari sinus dan log memberi

```math
|a_n|\le\ln(n+1)-\ln n
=\ln(1+1/n)\le1/n.
```

Maka $a_n\to0$, dan $S_N$ terbatas. Tetapi pilih $N$ mendekati $e^{2k\pi+\pi/2}-1$ atau $e^{2k\pi+3\pi/2}-1$ dengan pembulatan bilangan bulat. Logaritma dari angka yang dibulatkan itu semakin dekat dengan sudut sasaran (galat relatif menuju nol). Dua subbarisan $S_N$ menuju 1 dan $-1$. Jadi deret divergen. Kondisi boundedness jumlah parsial saja tidak cukup untuk deret bertanda.

### Pergantian indeks

Deret boleh mulai dari $n=0$, $n=1$, atau indeks bulat lain yang ditentukan. Perubahan nama indeks tidak mengubah urutan suku, selama batas penjumlahan dan rumus suku ikut disesuaikan.

```math
\sum_{n=3}^\infty \frac1{2^n}
=\sum_{k=0}^\infty\frac1{2^{k+3}}.
```

Mengganti $n$ dengan $k+3$ tanpa mengganti batas awal akan membuat deret berbeda. Cek suku-suku pertama untuk menghindari kesalahan indeks.

### Bagian awal berhingga

Untuk indeks tetap $M$, kita mempunyai identitas hingga

```math
S_N=\sum_{n=1}^{M-1}a_n+\sum_{n=M}^N a_n,
\qquad N\ge M.
```

Suku pertama ruas kanan adalah konstanta berhingga. Maka deret asal konvergen jika dan hanya jika ekornya dari $M$ konvergen, dan jika konvergen nilainya berbeda tepat sebesar bagian awal itu.

Akibatnya, menambah/menghapus sejumlah suku awal berhingga tidak mengubah status konvergensi, tetapi dapat mengubah **nilai** deret. Jika suatu rumus tidak terdefinisi pada beberapa indeks awal, mulai pada indeks yang sah. Jangan menganggap ekspresi tak terdefinisi sebagai angka nol.

### Linearitas dari jumlah parsial

Jika $\sum a_n=A$ dan $\sum b_n=B$ keduanya konvergen, serta $\alpha,\beta$ konstanta real, maka

```math
\sum_{n=1}^\infty(\alpha a_n+\beta b_n)
=\alpha A+\beta B.
```

Bukti: identitas di atas benar bagi jumlah hingga setiap $N$. Ambil limit dan gunakan hukum limit barisan.

Hukum ini tidak menyatakan bahwa kita boleh menghitung selisih dua deret divergen. Sebagai contoh, setiap suku $1-1=0$, sehingga $\sum(1-1)=0$. Tetapi $\sum1-\sum1$ belum terdefinisi sebagai bilangan real; menulis $\infty-\infty=0$ tidak sah.

Jika hanya satu deret konvergen, deret kedua divergen, dan koefisien deret kedua tak nol, jumlah linear tidak konvergen: jika jumlah itu konvergen, kita dapat menyusun kembali deret kedua menjadi kombinasi dari dua deret konvergen, kontradiksi. Koefisien nol adalah pengecualian: deret dengan setiap suku nol konvergen.

Linearitas juga tidak mengizinkan perkalian bebas dari dua jumlah tak hingga. Produk Cauchy dan pertukaran urutan penjumlahan memerlukan hipotesis tambahan, dipelajari nanti.

## CII10.02 — Deret geometrik dan teleskopik

### Deret geometrik

Kata *geometrik* berasal dari istilah yang berkaitan dengan geometri dan perbandingan. Dalam suatu barisan geometrik, setiap suku didapat dengan mengalikan suku sebelumnya dengan konstanta rasio $r$.

Untuk suku pertama $a$ dan rasio $r$ real, definisikan $a_0=a$, $a_{n+1}=ra_n$. Ini menghindari persoalan simbol $0^0$ jika $r=0$. Jumlah hingga dari indeks 0 sampai $N$ ialah

```math
S_N=a+ar+\cdots+ar^N.
```

Jika $r\ne1$, kalikan dengan $r$ dan kurangi:

```math
(1-r)S_N=a(1-r^{N+1}),
\qquad
S_N=\frac{a(1-r^{N+1})}{1-r}.
```

Jika $a=0$, semua suku nol apa pun $r$. Jika $a\ne0$ dan $|r|\lt 1$, maka $r^{N+1}\to0$ dari teori barisan. Maka

```math
\sum_{n=0}^\infty ar^n=\frac{a}{1-r},
\quad |r|\lt 1.
```

Jika $r=0$, deret hanya memiliki suku awal $a$ dan sisanya nol, cocok dengan hasil $a$.

Jika $a\ne0$ dan $r=1$, jumlah parsial $(N+1)a$ divergen ke tak hingga sesuai tanda $a$. Jika $r=-1$, jumlah parsial berganti $a,0,a,0,\ldots$. Bila $r\gt 1$, jumlah parsial divergen dengan tanda $a$; bila $r\lt -1$, suku-sukunya berganti tanda dengan besar meningkat, dan rumus parsial menunjukkan jumlah parsial berosilasi tak terbatas. Dalam semua kasus $|r|\ge1$ dengan $a\ne0$, uji suku ke-n cukup untuk memastikan divergensi.

Tidak boleh memasukkan $r=2$ ke formula $a/(1-r)$ untuk deret tak hingga. Rumus hingga tetap sah, tetapi pengambilan limit tidak memberi hasil tersebut.

### Menghitung ekor dan perubahan indeks

Untuk $|r|\lt 1$, ekor setelah suku indeks $N$ ialah

```math
R_N=S-S_N=\frac{ar^{N+1}}{1-r}.
```

Ini bukan perkiraan; ia identitas tepat. Jika $r$ negatif, galat bertanda dapat berganti. Galat absolut diperoleh dengan nilai absolut.

Contoh:

```math
\sum_{n=2}^\infty\frac{3(-1)^n}{4^n}
=\frac{3/16}{1-(-1/4)}
=\frac3{20}.
```

Suku pertama pada indeks 2 positif $3/16$, rasio $-1/4$. Cara ini lebih aman daripada lupa menggeser pangkat.

Untuk deret $\sum_{n=0}^\infty 2(1/3)^n$ dengan nilai tiga, jika kita berhenti di $N=4$, galat absolut ialah $2(1/3)^5/(1-1/3)=1/81$. Ini memberi cara memilih jumlah suku untuk mencapai toleransi.

### Teleskopik

*Teleskopik* berkaitan dengan teleskop yang bagian-bagiannya saling masuk satu sama lain. Pada deret ini, suku-suku interior saling membatalkan dalam jumlah hingga.

Misalkan $a_n=b_n-b_{n+1}$. Maka

```math
\sum_{n=k}^{N}a_n=b_k-b_{N+1}.
```

Jika $b_{N+1}\to L$ berhingga, deret konvergen ke $b_k-L$. Jika limit $b_n$ gagal ada berhingga, deret ini gagal konvergen.

Contoh pecahan parsial:

```math
\frac1{n(n+2)}
=\frac12\left(\frac1n-\frac1{n+2}\right).
```

Karena jarak indeks dua, pembatalan menyisakan dua suku di masing-masing ujung.

```math
\sum_{n=1}^{N}\frac1{n(n+2)}
=\frac12\left(1+\frac12-\frac1{N+1}-\frac1{N+2}\right).
```

Limit adalah $3/4$.

Contoh lain: $\sum_{n=1}^\infty\ln[(n+1)/n]$. Setiap suku adalah $\ln(n+1)-\ln n$, sehingga jumlah parsial $\ln(N+1)$. Deret teleskopik ini divergen ke $+\infty$. Pembatalan tidak otomatis berarti konvergen; periksa suku batas tersisa.

## CII10.03 — Deret nonnegatif, harmonik dan kondensasi

### Keterbatasan jumlah parsial

Jika $a_n\ge0$, jumlah parsial $S_{n+1}=S_n+a_{n+1}$ tak menurun. Teorema konvergensi monoton menyatakan

```math
\sum a_n\ \text{konvergen}
\iff (S_N)\ \text{terbatas di atas}.
```

Jika tidak terbatas atas, $S_N\to+\infty$. Ini jauh lebih kuat daripada deret bertanda, di mana jumlah parsial terbatas saja belum cukup.

Jika suku nonnegatif hanya pada ekor, pisahkan sejumlah suku awal. Kesimpulan konvergensi dan jenis divergensi ke positif tak hingga tetap berlaku bagi seluruh deret.

### Deret harmonik

Deret harmonik dinamai dari pola bilangan terkait rasio panjang senar dalam musik; di sini ia adalah deret matematika

```math
\sum_{n=1}^\infty\frac1n.
```

Suku $1/n$ memang menuju nol. Untuk menunjukkan jumlah parsial tidak berhenti pada batas berhingga, kelompokkan indeks pada blok berukuran pangkat dua.

Pada blok $2^k\le n\le2^{k+1}-1$, ada $2^k$ suku, dan setiap suku $\ge1/2^{k+1}$. Jadi jumlah setiap blok $\ge1/2$.

```math
\sum_{n=1}^{2^{K+1}-1}\frac1n
\ge \sum_{k=0}^{K}\frac12=\frac{K+1}{2}.
```

Ruas kanan membesar tanpa batas ketika $K\to\infty$. Maka deret harmonik divergen ke $+\infty$. Ini salah satu contoh penting syarat perlu tidak cukup.

### Teorema kondensasi Cauchy

*Kondensasi* berkaitan dengan pemadatan. Untuk barisan $a_n\ge0$ tak meningkat, kita membandingkan blok panjang $2^k$ dengan satu suku representatif.

Definisikan blok

```math
B_k=\sum_{n=2^k}^{2^{k+1}-1}a_n.
```

Karena $a_n$ tak meningkat,

```math
2^k a_{2^{k+1}}\le B_k\le 2^k a_{2^k}.
```

Definisikan $c_k=2^k a_{2^k}$. Ketaksamaan menjadi

```math
\frac12 c_{k+1}\le B_k\le c_k.
```

Jumlahkan dari $k=0$ sampai $K$. Jika deret $\sum c_k$ konvergen, batas atas memberi keterbatasan jumlah blok $B_k$. Semua jumlah parsial $\sum a_n$ nonnegatif dan berada di bawah jumlah blok lengkap yang berdekatan, sehingga terbatas dan konvergen.

Sebaliknya jika $\sum a_n$ konvergen, seluruh jumlah blok terbatas. Batas bawah memberi keterbatasan jumlah $\sum_{k=1}^{K+1}c_k$; dengan menambahkan $c_0$ yang berhingga, deret kondensasi konvergen.

Maka

```math
\sum_{n=1}^\infty a_n\ \text{konvergen}
\iff
\sum_{k=0}^\infty 2^k a_{2^k}\ \text{konvergen},
```

dengan asumsi nonnegatif dan tak meningkat. R4 soal 23 hlm. 496 mengarahkan pada salah satu implikasi; pembuktian di atas memberi kedua arah. Untuk kondisi yang hanya berlaku mulai indeks tertentu, buang bagian awal dan gunakan blok dyadik yang seluruhnya berada pada ekor.

Tanpa monotonicitas, teorema tidak berlaku umum. Definisikan $a_n=1$ jika $n=2^k+1$ untuk $k\ge1$, dan nol selainnya. Deret asal divergen (tak berhingga banyak suku satu), tetapi semua $a_{2^k}=0$, sehingga deret kondensasi konvergen.

### Deret pangkat $p$

Definisikan

```math
\sum_{n=1}^\infty \frac1{n^p}.
```

Jika $p\le0$, suku gagal menuju nol, sehingga divergen.

Untuk $p\gt 0$, barisan $n^{-p}$ nonnegatif turun. Kondensasi memberi deret geometrik

```math
\sum_{k=0}^\infty 2^k(2^k)^{-p}
=\sum_{k=0}^\infty (2^{1-p})^k.
```

Rasio positif $2^{1-p}$ kurang dari satu tepat jika $p\gt 1$. Maka

```math
\boxed{\sum_{n=1}^\infty n^{-p}
\text{ konvergen tepat bila }p\gt 1.}
```

Kasus $p=1$ adalah harmonik. Kita tidak menghitung nilai tepat deret $p\gt 1$ dari uji kondensasi; deret kondensasi mempunyai status konvergensi sama tetapi jumlah numeriknya biasanya berbeda.

Sebagai contoh lanjutan, untuk $n\ge2$ dan $p\gt 0$, $1/[n(\ln n)^p]$ positif turun. Pada blok dyadik, suku kondensasi $2^k/[2^k(\ln 2^k)^p]=(\ln2)^{-p}k^{-p}$. Jadi deret konvergen tepat bila $p\gt 1$. Untuk $p\le0$, suku asal $\ge1/n$ pada $n$ cukup besar, sehingga divergen pula.

### Perubahan kecil berurutan tidak cukup

Untuk deret positif turun yang konvergen, bahkan berlaku $na_n\to0$. Buktinya: ambil $m=\lfloor n/2\rfloor$. Pada blok $m,\ldots,n$, semua suku minimal $a_n$. Maka

```math
\frac n2 a_n\le\sum_{j=m}^n a_j.
```

Ekor kanan menuju nol dari kriteria Cauchy, sehingga $na_n\to0$. Namun kondisi lebih kuat ini juga belum cukup: $a_n=1/[n\ln n]$ untuk $n\ge2$ memenuhi $na_n\to0$, tetapi divergen dari kondensasi.

Monotonitas diperlukan dalam bukti. Untuk suku positif yang mempunyai lompatan jarang, deret dapat konvergen tanpa $na_n\to0$. Contoh $a_n=1/k^2$ jika $n=2^k$ ($k\ge1$), dan nol selainnya; jumlahnya $\sum 1/k^2$ berhingga, tetapi $na_n=2^k/k^2$ tidak menuju nol pada indeks tersebut.

## CII10.04–05 — Perbandingan langsung dan perbandingan limit

### Dasar uji perbandingan langsung

Andaikan $0\le a_n\le b_n$ pada semua indeks $n\ge M$. Dua arah uji adalah:

1. Jika $\sum b_n$ konvergen, maka $\sum a_n$ konvergen.
2. Jika $\sum a_n$ divergen, maka $\sum b_n$ divergen.

Bukti arah pertama: jumlah parsial ekor $a_n$ tak menurun dan tidak lebih besar dari jumlah parsial ekor $b_n$ yang terbatas atas. Teorema konvergensi monoton memberi limit. Arah kedua adalah kontraposisi, atau langsung dari ketakterbatasan jumlah parsial $a_n$ nonnegatif.

Syarat nonnegatif tidak boleh diabaikan. Jika hanya $a_n\le b_n$, misalnya $a_n=-1$ dan $b_n=0$, deret besar konvergen tetapi deret kecil divergen. Untuk suku bertanda, perbandingan pada nilai absolut adalah metode lain yang akan diformalkan pada bagian konvergensi absolut.

Perbandingan dengan eksponen yang salah sering kali tidak menentukan. Dari $n^{-2}\le n^{-1}$ kita tidak menyimpulkan bahwa deret kecil divergen, karena pembanding besar divergen. Sebaliknya, dari deret kecil yang konvergen kita tidak menyimpulkan deret besar konvergen.

### Contoh perbandingan langsung

Untuk $n\ge1$,

```math
0\lt \frac{2+\sin(n^2)}{n^2+3}\le\frac3{n^2}.
```

Deret pembanding konvergen, sehingga deret asal konvergen. Tidak perlu mencari limit pembilang yang berosilasi.

Sebaliknya,

```math
\frac{1}{\sqrt{4n^2+1}}\ge\frac1{\sqrt5\,n}
\qquad(n\ge1).
```

Deret harmonik kali konstanta positif divergen, sehingga deret asal divergen.

### Uji perbandingan limit

Andaikan $a_n\ge0,b_n\gt 0$ pada ekor dan

```math
\lim_{n\to\infty}\frac{a_n}{b_n}=L,
\qquad 0\lt L\lt \infty.
```

Maka bagi $n$ cukup besar, $\frac L2\lt  a_n/b_n \lt \frac{3L}2$. Kalikan dengan $b_n\gt 0$:

```math
\frac L2 b_n\le a_n\le\frac{3L}2 b_n.
```

Dua perbandingan langsung memberi ekuivalensi: deret $a_n,b_n$ konvergen bersama atau divergen bersama.

Jika limit rasio nol, kita hanya dapat menyimpulkan perbandingan dari atas: konvergensi $b$ memberi konvergensi $a$; divergensi $a$ memberi divergensi $b$. Jika $b$ divergen, hasil belum ditentukan.

Jika limit rasio positif tak hingga, kita memperoleh perbandingan dari bawah: divergensi $b$ memberi divergensi $a$; konvergensi $a$ memberi konvergensi $b$. Jika $b$ konvergen, belum ada keputusan.

R6 hlm. 268 menyebut ekor rasio positif berhingga sebagai kondisi klasik; versi nol atau tak hingga masih dapat memberi kesimpulan **satu arah**, sebagaimana dibuktikan langsung di atas.

### Memilih suku pembanding dari derajat dominan

Misalkan $P(n)/Q(n)$ adalah pecahan polinom dengan koefisien suku pemimpin $\alpha,\beta$, derajat $d,e$, dan $\alpha/\beta\gt 0$. Untuk indeks cukup besar, pembilang dan penyebut tidak nol dan rasio nonnegatif. Karena

```math
\frac{P(n)/Q(n)}{n^{d-e}}\to\frac{\alpha}{\beta}\gt 0,
```

deret rasional mempunyai status sama dengan $\sum n^{-(e-d)}$. Jadi konvergen tepat ketika $e-d\gt 1$.

Contoh $(4n^2+3)/(n^4-5)$ harus mulai dari $n\ge2$ atau memeriksa bagian awal terpisah. Suku dominan $4/n^2$, rasio terhadap $1/n^2$ menuju empat, sehingga konvergen.

Contoh $(n^3+2n)/(5n^4+n+1)$ dominan $1/(5n)$. Limit perbandingan dengan $1/n$ ialah $1/5$, sehingga divergen.

Dominansi bukan izin membuang semua suku tanpa pembuktian. Periksa tanda, penyebut nol, dan apakah suku utama saling meniadakan. Misalnya

```math
a_n=\sqrt{n^2+1}-n
=\frac1{\sqrt{n^2+1}+n}.
```

Tanpa merasionalkan, pembilang tampak seperti selisih dua suku orde $n$ yang membatalkan. Rasio terhadap $1/n$ justru menuju $1/2$, maka deret divergen.

Di sisi lain $\sqrt{1+1/n^2}-1=(1/n^2)/(\sqrt{1+1/n^2}+1)$ sebanding dengan $1/(2n^2)$ dan deret konvergen.

### Jembatan menuju uji lain

Deret geometrik dan p-series menjadi pembanding dasar bagi banyak keluarga. Perbandingan langsung dan limit bukan hanya "trik untuk menebak" melainkan konsekuensi dari keterbatasan jumlah parsial nonnegatif.

Uji integral menghubungkan deret dengan integral kontinu, sedangkan uji rasio dan akar membandingkan pertumbuhan suku dengan geometri; masing-masing akan dibuktikan sesudah ini. Jika uji yang dipilih tidak menentukan, kita belum membuktikan konvergensi maupun divergensi.

## Latihan bertahap

Bedakan nilai suku, jumlah parsial, nilai deret, dan status konvergensi. Untuk bukti perbandingan, tulis arah ketaksamaan dan hipotesis (terutama nonnegatif pada ekor).

### A. Jumlah parsial dan syarat perlu (1–10)

1. Untuk $a_n=2n$, hitung $S_N$, kemudian tentukan konvergensi deret.
2. Untuk $a_n=(-1)^n$, tulis $S_1,S_2,S_3,S_4$ dan tentukan jenis divergensi.
3. Jika $S_N=3-2/(N+1)$ bagi $N\ge1$ dan $S_0=0$, temukan $a_1$, rumus $a_n$ bagi $n\ge2$, dan nilai deret.
4. Buktikan bahwa konvergensi deret memaksa $a_n\to0$ melalui limit jumlah parsial.
5. Tentukan konvergensi $\sum_{n=1}^\infty(3n+1)/(4n+2)$.
6. Uji $\sum_{n=1}^\infty n/\sqrt{n^2+1}$.
7. Jika $a_n=1/n^3$, apakah uji suku ke-n saja membuktikan konvergensi? Tentukan status dengan uji lain.
8. Jelaskan kriteria Cauchy deret sebagai kondisi pada jumlah suatu blok ekor.
9. Jika $S_N$ terbatas, apakah $\sum a_n$ pasti konvergen? Berikan contoh.
10. Berikan contoh $a_n$ menuju nol namun deret divergen dengan pembuktian singkat.

### B. Indeks, linearitas, geometri dan teleskop (11–25)

11. Tulis ulang $\sum_{n=4}^\infty 2^{-n}$ dengan indeks mulai nol.
12. Jika $\sum_{n=1}^\infty a_n=5$, $a_1=2$ dan $a_2=-1$, tentukan nilai $\sum_{n=3}^\infty a_n$.
13. Jika $\sum a_n=2$ dan $\sum b_n=-3$, hitung $\sum(4a_n-b_n)$.
14. Beri contoh dua deret divergen yang selisih suku-per-sukunya konvergen.
15. Untuk $a=0,r=5$, apakah deret geometrik konvergen? Jelaskan.
16. Hitung $\sum_{n=0}^\infty 3(1/4)^n$.
17. Hitung $\sum_{n=1}^\infty 6(-1/2)^n$.
18. Hitung $\sum_{n=3}^\infty 5\cdot2^{-n}$.
19. Tentukan status dan jenis divergensi deret $\sum_{n=0}^\infty 2(-3)^n$.
20. Untuk $\sum_{n=0}^\infty (1/2)^n$, tentukan galat absolut setelah memasukkan suku indeks 0 sampai 5.
21. Untuk $\sum_{n=0}^\infty 2(1/4)^n$, tentukan bilangan bulat terkecil $N\ge0$ sehingga galat setelah suku indeks $N$ paling banyak $0.01$.
22. Gunakan teleskop untuk $\sum_{n=1}^\infty1/[n(n+1)]$.
23. Hitung $\sum_{n=2}^\infty1/[n(n+3)]$ dengan pembatalan tiga langkah.
24. Tentukan konvergensi $\sum_{n=1}^\infty(\sqrt{n+1}-\sqrt n)$ melalui jumlah parsial.
25. Hitung $\sum_{n=1}^\infty(1/n^2-1/(n+1)^2)$.

### C. Deret positif dan kondensasi (26–37)

26. Jelaskan mengapa jumlah parsial deret nonnegatif monoton.
27. Buktikan bahwa deret nonnegatif dengan jumlah parsial terbatas di atas konvergen.
28. Gunakan blok $2^k\le n\lt 2^{k+1}$ untuk membuktikan bahwa $\sum1/n$ divergen.
29. Tentukan konvergensi $\sum n^{-3/2}$.
30. Tentukan konvergensi $\sum n^{-1/2}$.
31. Tentukan konvergensi $\sum n^{1/3}$.
32. Untuk barisan nonnegatif tak meningkat, turunkan dua batas jumlah blok dyadik.
33. Buktikan arah kondensasi: jika deret asal konvergen, deret kondensasinya konvergen.
34. Gunakan arah sebaliknya untuk membuktikan deret $\sum n^{-4}$ konvergen.
35. Gunakan kondensasi untuk $\sum_{n=2}^\infty1/[n(\ln n)^3]$.
36. Gunakan kondensasi untuk $\sum_{n=2}^\infty1/[n\sqrt{\ln n}]$.
37. Jika $a_n\ge0$ tak meningkat dan $\sum a_n$ konvergen, buktikan $na_n\to0$. Apakah kondisi ini cukup?

### D. Perbandingan langsung dan limit (38–50)

38. Buktikan konvergensi $\sum1/(n^3+2n)$.
39. Buktikan divergensi $\sum1/(3n+2)$ melalui perbandingan langsung.
40. Buktikan konvergensi $\sum(1+\cos^2 n)/(n^2+1)$.
41. Tentukan konvergensi $\sum 1/\sqrt{n^2+n+1}$.
42. Gunakan perbandingan limit untuk $\sum(2n+3)/(n^3+1)$.
43. Gunakan perbandingan limit untuk $\sum(5n^2+1)/(2n^3+7)$.
44. Tentukan konvergensi $\sum(3n^2+1)/(n^2+4)$ memakai uji termudah.
45. Tentukan konvergensi $\sum_{n=3}^\infty(n^4+2)/(n^6-10n^3)$.
46. Buktikan divergensi $\sum(\sqrt{n^2+4}-n)$.
47. Buktikan konvergensi $\sum(\sqrt{1+4/n^3}-1)$.
48. Jika rasio $a_n/b_n\to0$ dan deret $b$ divergen, beri contoh bahwa deret $a$ dapat konvergen atau divergen.
49. Jika rasio $a_n/b_n\to+\infty$ dan deret $b$ konvergen, beri dua contoh berbeda untuk status deret $a$.
50. Jika $a_n\le b_n$ tapi $a_n$ mungkin negatif, apakah konvergensi $b$ memaksa konvergensi $a$? Jelaskan dengan contoh.

## Solusi latihan

1. $S_N=2[N(N+1)/2]=N(N+1)\to+\infty$, divergen.
2. $-1,0,-1,0$. Jumlah parsial berosilasi, tidak mempunyai limit tunggal.
3. $a_1=S_1=3-1=2$. Bagi $n\ge2$, $a_n=S_n-S_{n-1}=2/n-2/(n+1)=2/[n(n+1)]$. Nilai deret $\lim S_N=3$.
4. Jika $S_N\to S$, $a_n=S_n-S_{n-1}\to S-S=0$. Pergeseran indeks berhingga tidak memengaruhi limit.
5. Suku menuju $3/4\ne0$, sehingga divergen.
6. Suku $1/\sqrt{1+1/n^2}\to1$; divergen.
7. Tidak. Suku memang menuju nol, tetapi syarat perlu bukan cukup. Uji p-series dengan $p=3\gt 1$ membuktikan konvergensi.
8. Untuk setiap $\varepsilon\gt 0$, terdapat ambang $N_0$ sehingga semua jumlah $\sum_{j=n+1}^m a_j$ dengan $m\gt n\ge N_0$ memiliki nilai absolut kurang dari $\varepsilon$. Ini ekuivalen dengan Cauchy bagi $S_N$.
9. Tidak. Deret $1-1+1-1+\cdots$ memiliki jumlah parsial 1 dan 0, terbatas tetapi divergen.
10. Ambil $a_n=1/n$. Suku menuju nol, tetapi setiap blok $[2^k,2^{k+1}-1]$ berjumlah paling sedikit $1/2$. Jumlah blok bertambah tanpa batas, sehingga divergen.
11. $\sum_{k=0}^\infty2^{-(k+4)}$.
12. $5-2-(-1)=4$, karena menghapus bagian awal berhingga.
13. $4(2)-(-3)=11$.
14. $\sum1$ dan $\sum1$ keduanya divergen, tetapi deret suku $1-1=0$ konvergen ke nol. Tidak boleh menulis selisih dua nilai deret divergen sebagai pengurangan real.
15. Ya. Suku awal nol dan setiap suku setelahnya nol melalui rekursi; jumlah nol untuk rasio apa pun.
16. Suku awal 3, rasio $1/4$. Hasil $3/(1-1/4)=4$.
17. Suku awal pada $n=1$ adalah $-3$, rasio $-1/2$. Hasil $-3/(1+1/2)=-2$.
18. Suku awal $5/8$, rasio $1/2$. Hasil $5/4$.
19. Suku tidak menuju nol dan besar nilainya meningkat. Jumlah parsial $2(1-(-3)^{N+1})/4$ berganti tanda dan tak terbatas; divergen tanpa limit extended tunggal.
20. Ekor $(1/2)^{6}/(1-1/2)=1/32$.
21. Galat $|R_N|=(8/3)4^{-(N+1)}$. $N=2$ memberi $1/24\gt 0.01$, $N=3$ memberi $1/96\gt 0.01$, $N=4$ memberi $1/384\lt 0.01$. Jadi $N=4$ (lima suku).
22. $1/[n(n+1)]=1/n-1/(n+1)$. Jumlah parsial $1-1/(N+1)\to1$.
23. $1/[n(n+3)]=\frac13(1/n-1/(n+3))$. Suku awal yang bersisa $1/2,1/3,1/4$, suku akhir menuju nol. Hasil $(1/3)(1/2+1/3+1/4)=13/36$.
24. Jumlah parsial $\sqrt{N+1}-1\to+\infty$. Deret teleskopik divergen.
25. Jumlah parsial $1-1/(N+1)^2\to1$.
26. $S_{N+1}-S_N=a_{N+1}\ge0$ sehingga tak menurun.
27. Dari teorema konvergensi monoton real, $S_N\to\sup\{S_N\}$ berhingga. Definisi deret memberi konvergensi.
28. Setiap blok panjang $2^k$ mempunyai suku minimal $1/2^{k+1}$. Jumlah blok $\ge1/2$, sehingga jumlah parsial lengkap blok ke-$K$ paling sedikit $(K+1)/2\to\infty$.
29. $p=3/2\gt 1$, konvergen.
30. $p=1/2\lt 1$, divergen ke $+\infty$.
31. Suku menuju positif tak hingga, tidak nol, sehingga divergen.
32. Karena $a_n$ tak meningkat, pada blok tersebut $a_{2^{k+1}}\le a_n\le a_{2^k}$. Kalikan jumlah suku $2^k$ untuk memperoleh kedua batas.
33. Dengan $c_k=2^ka_{2^k}$, setiap $B_k\ge c_{k+1}/2$. Jika deret asal konvergen, jumlah semua blok terbatas, sehingga jumlah parsial $c$ dari indeks satu juga terbatas. Semua $c_k\ge0$, jadi deret kondensasi konvergen setelah menambah $c_0$.
34. $a_n=n^{-4}$ positif turun; kondensasi $c_k=2^{-3k}$ geometrik rasio $1/8$, konvergen. Dari $B_k\le c_k$, semua jumlah parsial asal terbatas, jadi konvergen.
35. Positif turun pada $n\ge2$. Kondensasi dari $k\ge1$ adalah $(\ln2)^{-3}k^{-3}$, sehingga konvergen.
36. Positif turun pada $n\ge2$. Kondensasi $(\ln2)^{-1/2}k^{-1/2}$, divergen, sehingga deret asal divergen.
37. Untuk $m=\lfloor n/2\rfloor$, $n$ cukup besar, $(n/2)a_n\le\sum_{j=m}^n a_j\to0$ dari Cauchy. Maka $na_n\to0$. Tidak cukup: $a_n=1/(n\ln n)$ pada $n\ge2$ memenuhi $na_n\to0$, tetapi kondensasi adalah kelipatan deret harmonik.
38. $0\lt 1/(n^3+2n)\le1/n^3$, pembanding konvergen.
39. Karena $3n+2\le5n$ untuk $n\ge1$, suku $\ge1/(5n)$. Pembanding divergen.
40. $0\lt (1+\cos^2 n)/(n^2+1)\le2/n^2$, pembanding konvergen.
41. $n^2+n+1\le3n^2$, sehingga suku $\ge1/(\sqrt3 n)$, divergen. Atau rasio ke $1/n$ menuju satu.
42. Rasio terhadap $1/n^2$ ialah $(2n^3+3n^2)/(n^3+1)\to2$. Konvergen.
43. Rasio terhadap $1/n$ ialah $(5n^3+n)/(2n^3+7)\to5/2$. Divergen.
44. Suku menuju tiga, tidak nol; uji suku ke-n langsung memberi divergensi.
45. Untuk $n\ge3$, $n^6-10n^3=n^3(n^3-10)\gt 0$. Rasio terhadap $1/n^2$ ialah $(n^6+2n^2)/(n^6-10n^3)\to1$. Konvergen.
46. Rasionalisasi $a_n=4/(\sqrt{n^2+4}+n)$. Rasio ke $1/n$ menuju $4/(1+1)=2$, sehingga divergen.
47. Rasionalisasi $a_n=(4/n^3)/(\sqrt{1+4/n^3}+1)$. Rasio ke $1/n^3$ menuju dua, sehingga konvergen.
48. Ambil $b_n=1/n$ untuk $n\ge2$. $a_n=1/n^2$ memberi rasio nol dan konvergen; $a_n=1/[n\ln n]$ juga memberi rasio nol, tetapi divergen.
49. Ambil $b_n=1/n^3$. $a_n=1/n^2$ memberi rasio $n\to\infty$ dan konvergen; $a_n=1/n$ memberi rasio $n^2\to\infty$ dan divergen.
50. Tidak. $a_n=-1,b_n=0$ memenuhi $a_n\le b_n$, tetapi deret $a$ divergen ke negatif tak hingga dan $b$ konvergen ke nol. Uji perbandingan positif mensyaratkan nonnegatif pada ekor.

## Evaluasi mandiri

1. Buktikan bahwa kriteria Cauchy deret ekuivalen dengan konvergensi dan deduksi kondisi $a_n\to0$ darinya.
2. Diberi jumlah parsial $S_N=5+(-1)^N/(N+1)$ untuk $N\ge1$ dan $S_0=0$. Cari $a_1$, rumus $a_n$ bagi $n\ge2$, nilai deret, dan status limit $a_n$.
3. Buktikan linearitas untuk dua deret konvergen. Kemudian, jika $\sum a_n$ konvergen dan $\sum b_n$ divergen, buktikan $\sum(3a_n-2b_n)$ divergen.
4. Hitung $\sum_{n=2}^\infty 8(-1/3)^{n-1}$ dan galat absolut ketika berhenti di indeks $N=5$.
5. Uraikan dan hitung $\sum_{n=1}^\infty1/[(n+1)(n+4)]$.
6. Buktikan teorema kondensasi dua arah dengan membandingkan blok hingga. Beri satu contoh mengapa monotonicitas tidak boleh dihapus.
7. Tentukan konvergensi $\sum_{n=2}^\infty1/[n(\ln n)^p]$ untuk semua $p$ real.
8. Tentukan konvergensi $\sum_{n=1}^\infty[(3n+1)/\sqrt{n^2+2}-3]$, dengan membuktikan bahwa suku akhirnya nonnegatif dan melakukan perbandingan limit.
9. Buktikan uji perbandingan limit dengan $0\lt L\lt \infty$, lalu sebutkan tepat satu arah yang selalu sah ketika $L=0$ dan $L=+\infty$.
10. Beri contoh deret dengan jumlah parsial terbatas dan suku menuju nol tetapi divergen. Buktikan kedua sifat dan divergensinya.

## Solusi evaluasi

1. Definisikan $S_N=\sum_{j=1}^N a_j$. Pada $m\gt n$, $S_m-S_n=\sum_{j=n+1}^m a_j$. Kondisi blok kecil berarti $(S_N)$ Cauchy, yang menurut kelengkapan real ekuivalen dengan konvergensinya. Ambil $m=n+1$ dan toleransi sewenang-wenang; $|a_{n+1}|$ kurang dari toleransi pada seluruh ekor, jadi $a_n\to0$.
2. $a_1=S_1=5-1/2=9/2$. Bagi $n\ge2$,

```math
a_n=\frac{(-1)^n}{n+1}-\frac{(-1)^{n-1}}{n}
=(-1)^n\left(\frac1{n+1}+\frac1n\right).
```

   Nilai deret $\lim S_N=5$. Suku $a_n\to0$ karena nilai absolut paling banyak $2/n$.

3. Pada jumlah hingga, linearitas identitas aljabar. Ambil limit dari $\alpha S_N^a+\beta S_N^b$ menggunakan hukum barisan. Jika deret $\sum(3a_n-2b_n)$ konvergen, maka $\sum b_n$ adalah setengah selisih dari $3\sum a_n$ dan deret tersebut, sebuah kombinasi deret konvergen. Kontradiksi dengan asumsi.
4. Suku pertama $8(-1/3)=-8/3$, rasio $-1/3$, sehingga jumlah $(-8/3)/(4/3)=-2$. Ekor dari indeks 6 mempunyai suku awal $8(-1/3)^5=-8/243$, jumlah $-2/81$. Galat absolut $2/81$.
5. Karena $1/[(n+1)(n+4)]=\frac13[1/(n+1)-1/(n+4)]$, jumlah parsial menyisakan suku awal $1/2+1/3+1/4$ dan tiga suku akhir menuju nol. Hasil $13/36$.
6. Untuk $a_n\ge0$ tak meningkat dan $B_k=\sum_{n=2^k}^{2^{k+1}-1}a_n$, setiap suku pada blok antara $a_{2^{k+1}}$ dan $a_{2^k}$. Maka $\frac12 c_{k+1}\le B_k\le c_k$ dengan $c_k=2^ka_{2^k}$. Kedua deret terdiri dari suku nonnegatif; keterbatasan jumlah blok ekuivalen dengan keterbatasan jumlah parsial asal, dan dua batas mengalihkan keterbatasan kepada dan dari deret kondensasi. Contoh gagal jika tak monoton: $a_n=1$ pada indeks $2^k+1$ untuk $k\ge1$, nol di tempat lain. Semua $c_k=0$, namun deret asal divergen.
7. Untuk $p\gt 0$, suku positif turun pada $n\ge2$, kondensasi $(\ln2)^{-p}k^{-p}$ (mulai $k=1$). Konvergen tepat bila $p\gt 1$. Untuk $p\le0$, pada $n$ cukup besar $\ln n\ge1$, sehingga $\frac1{n(\ln n)^p}\ge1/n$ dan divergen. Jadi syarat lengkap $p\gt 1$.
8. Rasionalisasi selisih: tulis

```math
a_n=\frac{3n+1-3\sqrt{n^2+2}}{\sqrt{n^2+2}}
=\frac{1-6/(\sqrt{n^2+2}+n)}{\sqrt{n^2+2}}.
```

   Untuk $n\ge4$, penyebut pecahan $6/(\sqrt{n^2+2}+n)$ lebih besar dari $2n\ge8$, sehingga pembilang positif. Lalu $a_n/(1/n)=[1-6/(\sqrt{n^2+2}+n)]/\sqrt{1+2/n^2}\to1$. Uji perbandingan dengan harmonik memberi divergensi.

9. Dari definisi limit positif berhingga, pilih ambang sehingga $L/2\le a_n/b_n\le3L/2$, dan kalikan dengan $b_n\gt 0$. Dua perbandingan langsung mengalihkan konvergensi kedua arah. Saat $L=0$, $a_n\le b_n$ pada ekor; jika $b$ konvergen, $a$ konvergen. Saat $L=+\infty$, $a_n\ge b_n$ pada ekor; jika $b$ divergen, $a$ divergen. Kondisi lainnya tidak memberi keputusan umum.
10. Tetapkan $S_N=\sin(\ln(N+1))$ bagi $N\ge0$ dan $a_n=S_n-S_{n-1}$. Jumlah parsial persis $S_N$ karena $S_0=0$, jadi terbatas oleh satu. Selisih nilai sinus paling banyak selisih argumennya: $|a_n|\le\ln(1+1/n)\le1/n$, menuju nol. Untuk $N_k=\lfloor e^{2k\pi+\pi/2}\rfloor-1$ dan $M_k=\lfloor e^{2k\pi+3\pi/2}\rfloor-1$, log dari $N_k+1$ dan $M_k+1$ berbeda dari sudut sasaran sebesar log rasio pembulatan terhadap angka asal, yang menuju nol. Maka $S_{N_k}\to1$, $S_{M_k}\to-1$. Deret tidak memiliki limit.

## Ringkasan dan audit belajar

Deret tak hingga didefinisikan melalui barisan jumlah parsial, bukan limit suku. Suku menuju nol adalah syarat perlu, belum cukup. Kriteria Cauchy melihat seluruh blok ekor. Pergantian indeks dan penambahan suku awal berhingga mempertahankan status konvergensi tetapi perlu menghitung kembali nilainya. Linearitas nilai deret memerlukan deret yang terlibat konvergen.

Rumus geometri diperoleh dari jumlah hingga dan limit dengan rasio absolut kurang dari satu, kecuali kasus semua suku nol. Teleskop menghilangkan bagian interior tetapi masih membutuhkan limit sisa ujung.

Pada deret nonnegatif, jumlah parsial monoton, sehingga keterbatasan atas memberikan konvergensi. Harmonik divergen melalui blok dyadik dan kondensasi menghubungkan deret positif turun dengan deret sampel pangkat dua. Perbandingan langsung dan limit mewarisi dasar ini; arah hipotesis sangat menentukan.

**Batas cakupan sumber:** R6 Bab 12 hlm. 270–282 dan R4 Bab 23 hlm. 476–498 juga memuat uji integral, rasio, absolut/kondisional, alternating, rearrangement, Cauchy product, serta latihan Dirichlet dan Abel; metode tersebut akan dipelajari setelah bagian ini. R7, Richard Courant dan Herbert Robbins, *What Is Mathematics?*, VIII Supplement §3 hlm. 472–474 dan 480–481 (audit sumber tim), mendukung gagasan jumlah parsial, geometri dan harmonik; pembahasan ζ dan Euler product dijadwalkan terpisah. Tidak ada klaim seluruh Bab 23 telah selesai.
