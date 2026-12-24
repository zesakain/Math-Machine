# Bab PC 5.1 A — Fungsi rasional: domain, lubang, kutub dan asimtot

> **Pertanyaan utama:** bagaimana kita membaca bentuk grafik suatu hasil bagi polinomial tanpa mengabaikan masukan terlarang, dan bagaimana kita membedakan perilaku dekat sebuah titik dengan perilaku jauh dari titik asal?

Pada bab polinomial kita mempelajari akar, derajat, pembagian, dan tanda. Sekarang dua polinomial dapat digabungkan melalui pembagian.

Pembagian membuka kemungkinan baru. Grafik dapat memiliki lubang, memiliki nilai yang membesar tanpa batas ketika masukan mendekati titik tertentu, atau mendekati sebuah garis pada kedua ujungnya. Semua itu dapat diselidiki dengan aljabar sebelum kita memperkenalkan definisi formal limit pada Calculus I.

## 1. Fungsi rasional dan domain aslinya

### 1.1 Definisi dan alasan pembatasan

Suatu **ekspresi rasional** mempunyai bentuk

```math
\frac{P(x)}{Q(x)},
```

dengan $P,Q$ polinomial real dan $Q$ bukan polinomial nol.

Istilah *rational* berkaitan dengan Latin *ratio*, perhitungan atau perbandingan. Pembagian polinomial berbeda dari pembagian dua bilangan tetap: penyebut dapat berubah nilainya ketika masukan berubah.

Nama *numerator* berasal dari Latin *numerare* (menghitung), sedangkan *denominator* berkaitan dengan *denominare* (menamai). Kita memakai padanan pembilang dan penyebut.

Fungsi yang ditentukan ekspresi ini pada domain alaminya ialah

```math
f:D\to\mathbb R,\qquad
D=\{x\in\mathbb R:Q(x)\ne0\}.
```

Mengapa $Q$ tidak boleh identik nol? Jika seluruh keluaran $Q$ nol, tidak ada satu pun masukan yang memungkinkan pembagian real. Tetapi akar tertentu dari $Q$ diperbolehkan sebagai bagian dari polinomial; akar itu hanya harus dikeluarkan dari domain fungsi hasil bagi.

Contoh:

```math
f(x)=\frac{2x-3}{(x-4)(x+5)}.
```

Dua masukan yang dilarang adalah $4$ dan $-5$. Domainnya $\mathbb R\setminus\{-5,4\}$.

Sementara itu, $7$ dan $3x^2-1$ juga merupakan fungsi rasional: keduanya dapat ditulis sebagai hasil bagi dengan penyebut 1. Setiap polinomial termasuk kelas fungsi rasional.

### 1.2 Pembatalan tidak memperluas domain secara otomatis

Ambil ekspresi

```math
f(x)=\frac{(x-2)(x+4)}{(x-2)(x-5)}.
```

Langkah pertama selalu membaca penyebut **sebelum** membatalkan faktor. Domain asli ialah $\mathbb R\setminus\{2,5\}$.

Pada masukan yang sah, faktor $x-2$ bukan nol dan boleh dibatalkan:

```math
f(x)=\frac{x+4}{x-5},\qquad x\ne2,5.
```

Bandingkan dengan fungsi lain:

```math
g(x)=\frac{x+4}{x-5},\qquad x\ne5.
```

Kedua fungsi memiliki keluaran yang sama pada seluruh domain $f$, tetapi $g(2)=-2$, sedangkan $f(2)$ tidak terdefinisi. Oleh karena itu $f\ne g$ sebagai fungsi.

Grafik $f$ mempunyai **lubang**, yaitu titik yang tidak termasuk grafik tetapi dapat diisi berdasarkan rumus yang diperoleh dari pembatalan. Di sini koordinatnya $(2,-2)$. Gambarkan dengan lingkaran kosong, bukan titik penuh.

Untuk alasan aljabarnya, jika $x$ dekat dengan 2 dan $x\ne2$, tulis

```math
f(x)+2=\frac{3(x-2)}{x-5}.
```

Jika $\lvert x-2\rvert<1$, maka $\lvert x-5\rvert>2$. Jadi

```math
\lvert f(x)+2\rvert<\frac32\lvert x-2\rvert.
```

Selisih terhadap $-2$ dapat dibuat sekecil apa pun dengan memilih $x$ cukup dekat ke 2. Tetapi $x=2$ sendiri masih terlarang. Menambah pasangan $(2,-2)$ akan membuat suatu perluasan fungsi.

### 1.3 Tiga hal berbeda: nol, lubang, dan kutub

Akar fungsi adalah masukan sah yang menghasilkan nol. Dengan demikian akar $P$ menjadi akar $f$ hanya jika $Q$ tidak nol pada masukan tersebut.

Sebuah lubang terjadi bila suatu masukan dilarang oleh penyebut asli, tetapi setelah seluruh faktor bersama dibatalkan, penyebut bentuk tereduksi tidak nol di sana. Nilai lubang diberikan oleh evaluasi bentuk tereduksi.

Sebuah **kutub** (*pole*) pada fungsi rasional real terjadi di akar penyebut yang tersisa setelah pembatalan penuh. Di dekat akar tersebut besar fungsi dapat tumbuh tanpa batas. Kata *pole* berasal dari Yunani *polos*, poros; dalam konteks analisis ini adalah istilah khusus untuk jenis singularitas, bukan poros koordinat secara harfiah.

Contoh yang membedakan ketiganya:

```math
f(x)=\frac{(x+1)(x-3)^2}{(x-3)(x+4)^2}.
```

Domain asal $\mathbb R\setminus\{-4,3\}$. Bentuk tereduksi:

```math
\frac{(x+1)(x-3)}{(x+4)^2}.
```

- $x=-1$: akar sah, karena bukan akar penyebut asli.
- $x=3$: lubang dengan koordinat $(3,0)$, bukan akar. Walaupun pembilang tereduksi masih nol, masukan dilarang.
- $x=-4$: kutub, karena penyebut tereduksi tetap nol dan pembilang tereduksi tidak nol.

Perhatikan bahwa lubang dapat terletak tepat pada sumbu horizontal. Ini tidak mengubahnya menjadi perpotongan grafik dengan sumbu itu.

### 1.4 Tanda dan domain pada operasi rasional

Aturan operasi Basic Math tetap berlaku. Misalkan $f=P/Q$ dan $g=R/S$ dengan domain alami masing-masing.

Untuk jumlah:

```math
(f+g)(x)=\frac{PS+RQ}{QS},
\qquad Q(x)\ne0,\quad S(x)\ne0.
```

Untuk hasil bagi:

```math
\left(\frac fg\right)(x)=\frac{PS}{QR},
\qquad Q(x)\ne0,\quad S(x)\ne0,\quad R(x)\ne0.
```

Pembagian oleh fungsi yang keluarannya nol tidak diizinkan. Jadi untuk hasil bagi, akar pembilang $R$ dari fungsi pembagi pun harus dikeluarkan.

Contoh:

```math
\frac{(x+2)/(x-1)}{(x-3)/(x+4)}
=\frac{(x+2)(x+4)}{(x-1)(x-3)}.
```

Syarat asli adalah $x\ne1,-4,3$. Bentuk di ruas kanan terlihat terdefinisi di $-4$, tetapi hasil bagi fungsi di ruas kiri tidak.

### 1.5 Menentukan citra atau jangkauan

Citra (*image*, Latin *imago*, gambaran) adalah himpunan keluaran yang sungguh dicapai oleh masukan sah.

Carilah jangkauan

```math
f(x)=\frac{x^2-16}{x-4},\qquad x\ne4.
```

Untuk masukan sah, $f(x)=x+4$. Jika ada keluaran $y=8$, persamaan $x+4=8$ memberi $x=4$, yang terlarang. Untuk setiap $y\ne8$, ambil $x=y-4$. Masukan itu sah.

Jangkauan tepatnya adalah $\mathbb R\setminus\{8\}$.

Lubang tidak selalu menghilangkan suatu nilai dari jangkauan. Bandingkan

```math
g(x)=\frac{(x^2+1)(x-2)}{x-2},\qquad x\ne2.
```

Bentuknya $x^2+1$ pada domain asli. Lubang berada di $(2,5)$. Namun $g(-2)=5$ dan $-2$ sah. Seluruh $[1,\infty)$ masih merupakan jangkauan karena kita dapat memilih $x=-\sqrt{y-1}$ untuk setiap $y\ge1$.

Untuk fungsi rasional yang lebih rumit, ubah pertanyaan $y=f(x)$ menjadi persamaan terhadap $x$, selesaikan, lalu periksa domain. Perluasan fungsi dan jangkauan adalah dua konsep berbeda.

## 2. Diagram tanda: akar, lubang dan multiplisitas

### 2.1 Mengapa membuat interval?

Diagram tanda (*sign chart*) membagi garis bilangan berdasarkan masukan ketika nilai fungsi nol atau tidak terdefinisi.

Ambil

```math
f(x)=\frac{(x-1)(x+3)}{(x-4)^2}.
```

Penyebut positif untuk setiap $x\ne4$. Pembilang memiliki akar $-3$ dan 1. Kita pisahkan garis bilangan pada $-3,1,4$.

| Interval | $x-1$ | $x+3$ | $(x-4)^2$ | $f(x)$ |
| --- | --- | --- | --- | --- |
| $x<-3$ | negatif | negatif | positif | positif |
| $-3<x<1$ | negatif | positif | positif | negatif |
| $1<x<4$ | positif | positif | positif | positif |
| $x>4$ | positif | positif | positif | positif |

Pada $x=-3,1$, fungsi nol. Pada $x=4$, fungsi tidak terdefinisi.

Maka solusi $f(x)\ge0$ adalah

```math
(-\infty,-3]\cup[1,4)\cup(4,\infty).
```

Tanda kurung pada 4 merupakan syarat domain, bukan akibat pertidaksamaan ketat.

### 2.2 Mengapa pangkat ganjil mengubah tanda?

Multiplisitas, dari Latin *multiplex* (berlipat), menyatakan berapa kali faktor yang sama muncul. Jika bentuk tereduksi memuat $(x-a)^k$, dengan bilangan bulat $k>0$, maka:

- Untuk $k$ genap, $(x-a)^k>0$ di kedua sisi $a$.
- Untuk $k$ ganjil, $(x-a)^k<0$ di kiri dan positif di kanan.

Hukum ini juga berlaku bila faktor berada di penyebut karena kebalikan bilangan positif tetap positif, dan kebalikan bilangan negatif tetap negatif.

Contoh:

```math
f(x)=\frac{(x-2)^3}{(x+1)^2(x-6)}.
```

Titik kritis bagi tanda adalah $-1,2,6$. Mulai di kanan jauh, tempat semua faktor linear positif. Ketika melintasi 6, tanda berbalik karena pangkatnya ganjil. Ketika melintasi 2, tanda berbalik lagi. Ketika melintasi $-1$, tanda tidak berbalik karena pangkatnya genap.

Hasilnya:

| Interval | Tanda |
| --- | --- |
| $(-\infty,-1)$ | positif |
| $(-1,2)$ | positif |
| $(2,6)$ | negatif |
| $(6,\infty)$ | positif |

Akar sah hanya 2. Titik $-1$ dan 6 merupakan kutub, bukan akar.

Bila faktor kuadrat tak memiliki akar real, kita dapat menentukan tanda tetap dengan diskriminan dan koefisien utama. Sebagai contoh, faktor $x^2+2x+5=(x+1)^2+4$ selalu positif.

Untuk polinomial residu yang belum difaktorkan atau dianalisis tandanya, jangan memakai tes satu titik sebagai bukti lengkap. Klaim bahwa tanda polinomial umum tidak dapat berubah tanpa melewati nol berkaitan dengan teori nilai antara, yang akan dibuktikan pada Calculus I. Di sini kita bekerja dengan faktor yang tandanya dapat ditentukan secara aljabar.

### 2.3 Faktor yang batal dan tanda

Ambil

```math
f(x)=\frac{(x-3)^2(x+1)}{(x-3)(x-5)}.
```

Domain asli mengecualikan 3 dan 5. Bentuk tereduksi mempunyai faktor $(x-3)$ pada pembilang. Jadi bentuk tereduksi berubah tanda di 3. Namun fungsi asli tidak bernilai nol di sana karena 3 terlarang.

Di sekitar 3 tidak ada kutub: lubangnya $(3,0)$. Tanda boleh berbeda di kedua sisi sebuah lubang.

Menyelesaikan pertidaksamaan:

```math
\frac{(x-3)(x+1)}{x-5}<0,
\qquad x\ne3,5.
```

Untuk $x<-1$, ketiga faktor linear negatif, sehingga hasil bagi negatif. Untuk $-1<x<3$, hasil bagi positif. Untuk $3<x<5$, hasil bagi negatif. Untuk $x>5$, hasil bagi positif.

Solusi adalah $(-\infty,-1)\cup(3,5)$. Semua batas dikecualikan; $-1$ karena ketat, 3 dan 5 karena domain.

### 2.4 Mengapa tidak langsung mengalikan penyebut?

Pertidaksamaan tidak boleh dikalikan dengan penyebut yang tandanya belum diketahui. Contoh:

```math
\frac{x+1}{x-2}>1.
```

Jika kita langsung mengalikan $x-2$, kita mungkin memperoleh $x+1>x-2$, yang benar untuk semua $x$. Tetapi ketika $x<2$, penyebut negatif sehingga tanda ketaksamaan semestinya berbalik.

Cara aman adalah memindahkan 1 ke ruas kiri dan menyatukan penyebut.

```math
\frac{x+1}{x-2}-1=\frac{3}{x-2}.
```

Penyebut harus positif agar hasil bagi positif. Jadi solusi $x>2$.

Cara lain ialah mengalikan kedua ruas dengan $(x-2)^2>0$ pada domain asli. Cara tersebut mempertahankan arah ketaksamaan.

Untuk **persamaan**, arah ketaksamaan tidak menjadi masalah, tetapi masukan yang membuat penyebut nol tetap harus dikeluarkan setelah manipulasi. Sebagai contoh:

```math
\frac{x+2}{x-1}=\frac3{x-1}.
```

Setelah mengalikan penyebut, didapat $x+2=3$, sehingga $x=1$. Masukan tersebut dilarang, maka tidak ada solusi.

## 3. Asimtot vertikal dan perilaku satu sisi

### 3.1 Kita belum melakukan pembagian dengan nol

Asimtot (*asymptote*) berasal dari Yunani *asymptōtos*, tidak bertemu atau tidak jatuh bersama. Namun makna historisnya tidak boleh disalahpahami: grafik bisa memotong sebuah asimtot horizontal atau miring pada masukan terhingga.

Asimtot vertikal adalah garis $x=a$ di dekat mana besar keluaran membesar tanpa batas setidaknya dari satu sisi. Untuk rasional tereduksi, akar penyebut real dengan pembilang bukan nol akan memberi perilaku ini.

Notasi intuitif $f(x)\to+\infty$ ketika $x\to a^+$ berarti bahwa dari kanan $a$ kita dapat membuat $f(x)$ lebih besar daripada sembarang ambang positif yang telah dipilih; bukan bahwa $f(a)$ menerima nilai $\infty$.

Kita akan gunakan estimasi aljabar untuk membuktikan makna tersebut pada fungsi rasional. Definisi umum limit dan aturan limit baru disusun secara sistematis pada Calculus I.

### 3.2 Kutub sederhana dan arah tanda

Pertimbangkan $f(x)=3/(x-2)$.

Jika $x=2+u$ dengan $u>0$, maka $f(x)=3/u>0$. Jika $0<u<3/M$ untuk ambang $M>0$, maka $3/u>M$.

Untuk sisi kiri, tulis $x=2-u$ dengan $u>0$. Kini $f(x)=-3/u<-M$ dengan pilihan $u$ yang sama.

Jadi garis $x=2$ adalah asimtot vertikal, dengan perilaku kiri menuju $-\infty$ dan kanan menuju $+\infty$.

Tidak ada keluaran di $x=2$. Menghampiri titik berbeda dari memasukkan titik.

Untuk $g(x)=-4/(x+1)^2$, kedua sisi bertanda negatif. Untuk ambang $M>0$, pilih $0<\lvert x+1\rvert<\sqrt{4/M}$. Maka

```math
g(x)<-M.
```

Kedua sisi mendekati $-\infty$. Pangkat genap membuat tanda kedua sisi sama.

### 3.3 Estimasi umum pada penyebut tereduksi

Andaikan dekat $a$, bentuk tereduksi fungsi rasional adalah

```math
f(x)=\frac{P(x)}{(x-a)^k S(x)},
\qquad P(a)\ne0,\quad S(a)\ne0,\quad k\ge1.
```

Mengapa kita dapat memperlakukan $P(x)/S(x)$ sebagai faktor yang besarnya dibatasi jauh dari nol di dekat $a$? Kita buktikan dengan identitas selisih pangkat, tanpa terlebih dahulu mengasumsikan kontinuitas.

Jika $\lvert x-a\rvert<1$, maka $\lvert x\rvert<\lvert a\rvert+1$. Untuk setiap pangkat integer positif $j$,

```math
x^j-a^j=(x-a)\sum_{i=0}^{j-1}x^{j-1-i}a^i.
```

Akibatnya terdapat konstanta $C_P\ge0$ bergantung pada koefisien dan $a$, tetapi tidak pada $x$ di sekitar itu, sehingga

```math
\lvert P(x)-P(a)\rvert\le C_P\lvert x-a\rvert.
```

Untuk $P(x)=\sum p_jx^j$ kita boleh mengambil

```math
C_P=\sum_{j=1}^{\deg P}|p_j|\,j(\lvert a\rvert+1)^{j-1}.
```

Untuk konstanta, ambil $C_P=0$. Estimasi serupa berlaku bagi $S$.

Pilih jarak cukup kecil agar

```math
\begin{aligned}
\lvert P(x)-P(a)\rvert&<\frac{|P(a)|}{2},\\
\lvert S(x)-S(a)\rvert&<\frac{|S(a)|}{2}.
\end{aligned}
```

Jika suatu konstanta Lipschitz lokal ini nol, ketaksamaan terkait terpenuhi otomatis. Jika tidak, pilih jarak kurang dari hasil bagi batas dengan konstantanya. Karena akar penyebut asli berjumlah berhingga, jarak dapat diperkecil lagi agar tidak ada titik terlarang lain di lingkungan tersebut.

Dari ketaksamaan segitiga terbalik diperoleh $\lvert P(x)\rvert\ge\lvert P(a)\rvert/2$, sedangkan $\lvert S(x)\rvert\le3\lvert S(a)\rvert/2$. Tanda keduanya juga tidak berubah. Jadi

```math
\lvert f(x)\rvert\ge
\frac{|P(a)|}{3|S(a)|\,|x-a|^k}.
```

Untuk membuat ruas kanan lebih besar daripada $M>0$, cukup memilih

```math
0<\lvert x-a\rvert<
\left(\frac{|P(a)|}{3M|S(a)|}\right)^{1/k}
```

selain seluruh syarat jarak sebelumnya.

Tanda $P(a)/S(a)$ menentukan tanda sisi kanan. Di sisi kiri tanda itu dibalik jika $k$ ganjil, tetap jika $k$ genap.

Kita sekarang memiliki pembenaran, bukan sekadar gambar atau daftar nilai. Ketika $k=0$ dan $S(a)\ne0$, estimasi yang sama justru membuat pembagian terbatas di dekat $a$. Bahkan selisih terhadap $P(a)/S(a)$ dapat dibatasi oleh kelipatan $\lvert x-a\rvert$ dengan menyatukan penyebut. Maka faktor yang batal penuh dapat menghasilkan lubang, tetapi tidak menghasilkan kutub.

### 3.4 Contoh yang membedakan kutub genap dan ganjil

```math
f(x)=\frac{2(x-4)}{(x+2)^2(x-1)^3}.
```

Dua kutub berada di $-2$ dan 1.

Dekat $x=-2$, faktor $2(x-4)/(x-1)^3$ memiliki nilai di $-2$ sebesar $(-12)/(-27)=4/9>0$. Pangkat kutub 2 genap, sehingga besar fungsi menuju $+\infty$ di kedua sisi.

Dekat $x=1$, faktor $2(x-4)/(x+2)^2$ bernilai $-6/9=-2/3$. Pangkat kutub 3 ganjil. Di kiri tanda positif, di kanan negatif. Jadi perilaku kiri menuju $+\infty$ dan kanan menuju $-\infty$.

Asimtot tidak memberi tahu seluruh bentuk fungsi. Ia hanya memberi tahu perilaku dekat garis tertentu.

## 4. Asimtot horizontal, miring dan polinomial

### 4.1 Pembagian sebagai pemisahan tren dan kesalahan

Dari PC 4 kita mengetahui algoritma pembagian polinomial. Untuk penyebut $Q$ bukan nol, kita mempunyai

```math
P(x)=A(x)Q(x)+R(x),
```

dengan $R\equiv0$ atau $\deg R<\deg Q$. Maka pada setiap masukan sah,

```math
f(x)=A(x)+\frac{R(x)}{Q(x)}.
```

Bagian $A$ disebut hasil bagi (quotient, dari Latin *quotiens*, berapa kali). Bagian $R$ disebut sisa (*remainder*). Bentuk ini berguna bukan hanya untuk menyederhanakan rumus, melainkan untuk membaca grafik: $A$ menjadi tren polinomial dan $R/Q$ menjadi selisih yang dapat dianalisis.

Jika $R\equiv0$, grafik fungsi rasional sama persis dengan grafik $A$ di seluruh domain asli; mungkin masih terdapat lubang. Jika $R\ne0$, kita akan memperlihatkan bahwa selisih mendekati nol ketika $\lvert x\rvert$ membesar.

### 4.2 Bukti aljabar bahwa sisa menjadi kecil

Tuliskan $m=\deg Q$ serta $q_m\ne0$. Untuk $\lvert x\rvert\ge1$, gunakan estimasi suku utama seperti pada pembuktian keunikan polinomial.

```math
\lvert Q(x)\rvert\ge
|q_m||x|^m-S|x|^{m-1},
\quad S=\sum_{j<m}|q_j|.
```

Jika $\lvert x\rvert>2S/\lvert q_m\rvert$, maka

```math
\lvert Q(x)\rvert\ge\frac{|q_m|}{2}|x|^m.
```

Penyebut konstan tidak mempunyai sisa bukan nol dalam pembagian. Jadi dalam kasus sisa bukan nol, $m\ge1$.

Tuliskan $d=\deg R<m$ dan $T=\sum_{j=0}^d|r_j|$. Untuk $\lvert x\rvert\ge1$,

```math
\lvert R(x)\rvert\le T|x|^d.
```

Gabungkan kedua estimasi:

```math
\left|\frac{R(x)}{Q(x)}\right|
\le\frac{2T}{|q_m||x|^{m-d}}.
```

Pangkat $m-d$ adalah bulat positif. Untuk toleransi $\varepsilon>0$, cukup pilih $\lvert x\rvert$ lebih besar dari ketiga batas $1$, $2S/|q_m|$, dan

```math
\left(\frac{2T}{|q_m|\varepsilon}\right)^{1/(m-d)}.
```

Maka besar selisih kurang dari toleransi yang kita pilih. Inilah pembuktian langsung bahwa grafik fungsi mendekati grafik hasil bagi $A$ secara vertikal untuk $\lvert x\rvert$ besar. Bukan pernyataan bahwa kedua grafik akhirnya identik.

### 4.3 Tiga kasus derajat

Anggap $P,Q$ tereduksi, keduanya bukan nol. Tulis $n=\deg P$, $m=\deg Q$.

| Hubungan derajat | Hasil bagi $A$ | Perilaku grafik |
| --- | --- | --- |
| $n<m$ | polinomial nol | mendekati garis $y=0$ |
| $n=m$ | konstanta $p_n/q_m$ | mendekati garis horizontal |
| $n=m+1$ | polinomial linear | mendekati garis miring |
| $n>m+1$ | polinomial berderajat $n-m$ | mendekati kurva polinomial |

Untuk $P\equiv0$, fungsi nol pada domain asal dan tren yang tepat adalah $y=0$. Untuk pembagian tepat, beberapa buku tidak menyebut grafik hasil bagi sebagai "asimtot" karena grafiknya sudah berimpit (kecuali lubang). Kita menyatakan identitas itu secara eksplisit.

Pada asimtot polinomial berderajat tinggi, yang kita buktikan adalah selisih **ordinat** mengecil, bukan suatu pernyataan tentang jarak sepanjang kurva. Asimtot jenis ini merupakan generalisasi dari asimtot garis.

**Contoh A, derajat pembilang lebih kecil.**

```math
f(x)=\frac{4x+3}{x^2+5}.
```

Untuk $\lvert x\rvert\ge1$, kita dapat menaksir $\lvert f(x)\rvert\le 7/\lvert x\rvert$. Jadi $y=0$ merupakan asimtot horizontal.

Grafik mempunyai akar $x=-3/4$. Di titik itu grafik justru memotong garis asimtot horizontal. Ini menolak anggapan bahwa asimtot tidak boleh dipotong.

**Contoh B, derajat sama.**

```math
\frac{3x^2+2}{x^2-4}=3+\frac{14}{x^2-4}.
```

Asimtot horizontal $y=3$. Untuk $|x|>2$, selisihnya positif. Maka pada kedua ujung grafik berada di atas garis tersebut. Kutub vertikal tetap ada di $x=-2,2$.

**Contoh C, asimtot miring.**

```math
\frac{2x^2-x+7}{x-3}=2x+5+\frac{22}{x-3}.
```

Periksa dengan mengalikan balik $(2x+5)(x-3)+22=2x^2-x+7$. Asimtot miring ialah $y=2x+5$, kutub vertikal $x=3$.

Di kanan 3, grafik berada di atas garis miring; di kiri 3, berada di bawah.

**Contoh D, asimtot kurva polinomial.**

```math
\frac{x^3+2x^2+4}{x+1}
=x^2+x-1+\frac5{x+1}.
```

Asimtot polinomial $y=x^2+x-1$. Di sini garis miring tidak cukup menggambarkan tren karena pembilang dua derajat lebih tinggi.

### 4.4 Asimtot bukan aproksimasi tanpa batas kesalahan

Kita boleh memakai model pendekatan $f(x)\approx A(x)$ ketika error (selisih) cukup kecil untuk kebutuhan kita. Kata *approximation* berasal dari Latin *approximare*, mendekatkan.

Kesamaan eksak adalah

```math
f(x)-A(x)=\frac{R(x)}{Q(x)}.
```

Toleransi menentukan kapan pendekatan dapat digunakan. Untuk $f(x)=2x+5+22/(x-3)$, jika toleransi yang diinginkan $0{,}1$, cukup syarat

```math
\lvert x-3\rvert>220.
```

Syarat ini eksak untuk bentuk error tersebut. Pada $x=4$, misalnya, error 22 dan pendekatan tidak layak.

Asimtot menggambarkan perilaku ketika suatu besaran mendekati batas yang dijelaskan. Aproksimasi adalah keputusan menggunakan nilai yang tidak identik dalam toleransi tertentu. Keduanya berkaitan tetapi tidak sama.

### 4.5 Asimtot miring juga boleh dipotong

Ambil

```math
f(x)=3x-2+\frac{x-1}{x^2+1}.
```

Di sini penyebut tidak memiliki akar real. Rasionya dapat disatukan menjadi hasil bagi polinomial dengan tren $3x-2$. Grafik sama dengan garis miring ketika $x-1=0$, yakni ketika $x=1$.

Tanda error negatif untuk $x<1$ dan positif untuk $x>1$, sehingga memang terjadi pemotongan. Untuk $\lvert x\rvert\ge1$, besar error paling tinggi $2/\lvert x\rvert$.

Apabila sisa pembagian bukan nol, persamaan $f(x)=A(x)$ tepat ketika $R(x)=0$ dan $x$ sah. Jadi apakah grafik memotong asimtot ditentukan oleh sisa, bukan oleh namanya.

## 5. Strategi sketsa grafik rasional dan komposisinya

### 5.1 Grafik berbentuk $x+k/x$

Pilih $k>0$. Kedua fungsi

```math
F(x)=x+\frac{k}{x},\qquad
G(x)=x-\frac{k}{x}
```

mempunyai domain $\mathbb R\setminus\{0\}$. Keduanya ganjil: $F(-x)=-F(x)$ dan $G(-x)=-G(x)$. Maka cukup menelaah $x>0$, lalu pantulkan melalui titik asal.

Kedua grafik mempunyai asimtot miring $y=x$ dan asimtot vertikal $x=0$. Tetapi letak grafik relatif terhadap garis berbeda.

Untuk $x>0$, $F(x)>x$ sedangkan $G(x)<x$. Untuk $x<0$, ketaksamaan berbalik.

Tidak ada akar $F$ karena $x^2+k>0$. Sebaliknya $G$ memenuhi $G(x)=0$ tepat ketika $x^2=k$, sehingga akar $\pm\sqrt k$.

Untuk $x>0$, identitas

```math
F(x)-2\sqrt k=\frac{(x-\sqrt k)^2}{x}
```

menunjukkan $F(x)\ge2\sqrt k$ dengan kesamaan hanya di $x=\sqrt k$. Untuk $y\ge2\sqrt k$, persamaan $F(x)=y$ memberikan

```math
x^2-yx+k=0.
```

Diskriminan $y^2-4k\ge0$ dan kedua akar positif (jumlah $y>0$, hasil kali $k>0$). Dengan simetri ganjil, jangkauannya tepat $(-\infty,-2\sqrt k]\cup[2\sqrt k,\infty)$.

Untuk $G$, persamaan $G(x)=y$ memberikan $x^2-yx-k=0$. Diskriminan $y^2+4k>0$ dan akar hasil kalinya $-k<0$. Maka setiap $y$ real tercapai, bahkan masing-masing sekali pada setiap setengah domain.

Monotonisitas dapat dibuktikan tanpa turunan. Untuk $0<u<v$,

```math
F(v)-F(u)=(v-u)\left(1-\frac{k}{uv}\right).
```

Jika $0<u<v\le\sqrt k$, hasilnya negatif; jika $\sqrt k\le u<v$, hasilnya positif. Untuk $G$, faktor kedua menjadi $1+k/(uv)$ dan selalu positif.

Jika $k=0$, rumus $x\pm k/x$ pada domain asli masih melarang nol, meskipun bentuk tereduksi sama dengan $x$. Titik asal menjadi lubang, bukan kutub.

### 5.2 Grafik dengan kuadrat dan suku rasional

Sebagai variasi, ambil

```math
H(x)=x^2+\frac{2}{x^2}.
```

Fungsi genap dan terdefinisi untuk $x\ne0$. Asimtot vertikal 0 di kedua sisi menuju $+\infty$; grafik mendekati parabola $y=x^2$ dari atas di kedua ujung.

Gunakan substitusi $u=x^2>0$. Maka $H=u+2/u$. Dari hasil bagian sebelumnya, jangkauan $[2\sqrt2,\infty)$ dan minimum terjadi ketika $u=\sqrt2$. Jadi masukan minimum $x=\pm\sqrt[4]2$.

Sementara itu $H_-(x)=x^2-2/x^2$ juga genap dan memiliki domain yang sama. Dengan $u=x^2>0$, bentuknya $u-2/u$, yang mencapai setiap keluaran real: persamaan $u^2-yu-2=0$ mempunyai tepat satu akar positif untuk setiap real $y$.

Maka jangkauannya seluruh $\mathbb R$. Akarnya $x=\pm\sqrt[4]2$. Pada kedua sisi nol fungsi menuju $-\infty$, dan di kedua ujung grafik mendekati $y=x^2$ dari bawah. Perbedaan ini berasal hanya dari perubahan tanda suku resiprokal.

Sekarang bentuk yang lebih rumit:

```math
J(x)=x^2-\frac{3}{x-1}.
```

Domain mengecualikan 1. Asimtot polinomial adalah $y=x^2$. Untuk $x<1$, grafik berada di atas parabola; untuk $x>1$, di bawah. Dekat 1, sisi kiri membesar positif, sisi kanan membesar negatif.

Akar memenuhi persamaan $x^2(x-1)=3$. Ini kubik. Kita tidak mengklaim jumlah akar realnya dari sketsa saja; pemecahan persamaan serta analisis monotonic lengkap memerlukan alasan tambahan.

### 5.3 Grafik bergeser

Transformasi

```math
K(x)=b+\frac{k}{x-a},\qquad k\ne0
```

berasal dari grafik $1/x$, dengan skala vertikal $k$, translasi horizontal $a$, dan vertikal $b$.

Domain $\mathbb R\setminus\{a\}$. Jangkauan $\mathbb R\setminus\{b\}$, sebab persamaan $y=b+k/(x-a)$ memiliki solusi tunggal

```math
x=a+\frac{k}{y-b}
```

untuk setiap $y\ne b$. Garis $x=a$ dan $y=b$ merupakan asimtot. Pusat simetri titik $(a,b)$ karena

```math
K(a+u)-b=-[K(a-u)-b].
```

Jika $k<0$, orientasi kedua cabang berubah. Analisis formal transformasi pecahan linear dan inversnya akan disusun kemudian; di sini kita hanya menggunakan keluarga grafik hasil translasi yang sederhana.

Contoh: $K(x)=4-6/(x+2)$. Kutub di $-2$; kiri menuju $+\infty$, kanan menuju $-\infty$. Asimtot horizontal 4. Akar $x=-1/2$, dan titik potong sumbu $y$ adalah $(0,1)$.

### 5.4 Hubungan geometris resiprokal dengan hiperbola

Grafik $y=k/x$ dengan $k\ne0$ sama dengan himpunan pasangan $(x,y)$ yang memenuhi $xy=k$; persamaan terakhir otomatis mengecualikan $x=0$.

Misalkan kita mengganti koordinat dengan

```math
u=\frac{x+y}{\sqrt2},
\qquad v=\frac{x-y}{\sqrt2}.
```

Transformasi ini ortogonal: ia setara dengan rotasi kerangka koordinat dan sebuah refleksi, dengan invers $x=(u+v)/\sqrt2$, $y=(u-v)/\sqrt2$. Substitusi memberi

```math
xy=\frac{u^2-v^2}{2}.
```

Maka $xy=k$ berubah menjadi persamaan hiperbola $u^2-v^2=2k$. Asimtot $xy=0$ dalam kerangka awal bersesuaian dengan $u=\pm v$. Penjelasan konik lebih umum telah disusun pada pembahasan geometri dan grafik konik.

### 5.5 Resiprokal dan akar kuadrat dari fungsi rasional

Komposisi mengharuskan kita membaca domain berlapis. Jika $h=1/f$, masukan harus sah untuk $f$ **dan** $f(x)\ne0$.

Contoh:

```math
h(x)=\frac1{(x^2-9)/(x-1)}.
```

Bentuk tereduksi $h(x)=(x-1)/(x^2-9)$, tetapi domain asli adalah $\mathbb R\setminus\{-3,1,3\}$. Kutub baru berada di $\pm3$, yang merupakan akar fungsi dalam. Masukan 1 tetap terlarang dan menjadi lubang $(1,0)$.

Untuk akar kuadrat, domain memerlukan fungsi dalam taknegatif sejak kita bekerja di bilangan real.

```math
g(x)=\sqrt{\frac{x-1}{x+2}}.
```

Tabel tanda menunjukkan bahwa pecahan taknegatif untuk $x<-2$ serta $x\ge1$. Maka domain $(-\infty,-2)\cup[1,\infty)$, bukan semua real kecuali $-2$.

Nilai fungsi selalu taknegatif. Untuk $x<-2$, pecahan bernilai $1-3/(x+2)>1$; untuk $x\ge1$ berada di $[0,1)$. Jangkauan tepat $[0,1)\cup(1,\infty)$: untuk setiap $t\ge0$ dengan $t\ne1$, setarakan pecahan dengan $t^2$ dan pilih $x=(1+2t^2)/(1-t^2)$ yang sah.

### 5.6 Komposisi sinus dan osilasi yang tidak berakhir

Istilah osilasi berasal dari Latin *oscillare*, berayun. Fungsi

```math
s(x)=\sin\left(\frac{2}{x}\right)
```

memiliki domain $\mathbb R\setminus\{0\}$. Nilainya tetap antara $-1$ dan 1. Karena masukan sudut berubah cepat di dekat 0, fungsi berosilasi di sana.

Kita tidak membuktikannya hanya dari banyak piksel. Untuk $n=1,2,\dots$ definisikan

```math
a_n=\frac{2}{2\pi n+\pi/2},
\qquad
b_n=\frac{2}{2\pi n+3\pi/2}.
```

Kedua daftar masukan positif dapat dibuat sekecil apa pun dengan memilih $n$ besar. Tetapi $s(a_n)=1$ dan $s(b_n)=-1$. Maka tidak ada nilai tunggal yang dapat didekati oleh seluruh keluaran ketika $x$ menuju 0 dari kanan. Nilai fungsi di 0 juga tidak terdefinisi.

Ini bukan kutub vertikal: keluarannya terbatas. Juga bukan lubang yang dapat diisi dengan nilai unik yang sesuai dengan pendekatan.

Sekarang kalikan dengan $x$:

```math
u(x)=x\sin(2/x),\qquad x\ne0.
```

Karena $|\sin(2/x)|\le1$,

```math
-|x|\le u(x)\le |x|.
```

Kedua garis berbentuk V yang menjadi pembatas disebut selubung (*envelope*). Untuk toleransi $\varepsilon>0$, jika $0<|x|<\varepsilon$ maka $|u(x)|<\varepsilon$. Jadi nilai mendekati nol walaupun jumlah osilasi tak berhingga ketika mendekati 0.

Perluasan $u(0)=0$ mengisi lubang berdasarkan perilaku ini. Jika justru kita memilih $u(0)=1$, fungsi itu terdefinisi tetapi tidak cocok dengan nilai yang didekati.

Demikian pula $v(x)=x^2\sin(2/x)$ memiliki selubung $-x^2$ dan $x^2$, lebih rapat di dekat nol. Untuk $0<|x|<\sqrt\varepsilon$ berlaku $|v(x)|<\varepsilon$. Kita belum menyimpulkan perilaku kedua fungsi pada $|x|$ besar menggunakan turunan.

Sebagai variasi komposisi lain, $\cos(1/(x-3))$ tidak terdefinisi pada 3 tetapi terbatas pada $[-1,1]$. Fungsi $(x-3)\cos(1/(x-3))$ memiliki selubung $\pm|x-3|$ dan dapat diperluas ke nilai nol pada 3. Sebaliknya $\tan(1/x)$ mempunyai domain tambahan yang harus mengecualikan semua $x\ne0$ dengan $1/x=\pi/2+\pi n$ untuk $n$ integer.

Perhatikan: komposisi trigonometri bukan fungsi rasional secara umum. Kita mempelajarinya di sini untuk memahami apa yang terjadi ketika sebuah hasil bagi polinomial menjadi masukan bagi fungsi lain.

### 5.7 Urutan pekerjaan saat membaca grafik

1. Catat domain **asli** termasuk syarat setiap operasi.
2. Faktorkan dan batalkan hanya pada domain asli; identifikasi lubang.
3. Temukan akar yang benar-benar sah, lalu kutub yang tersisa.
4. Buat diagram tanda pada interval yang dapat dianalisis.
5. Tentukan perilaku satu sisi dekat kutub.
6. Bagi pembilang dengan penyebut untuk mengetahui tren jauh.
7. Gunakan simetri, translasi dan pembatasan; cari range bila dapat dibuktikan.
8. Gambarkan titik, lubang, asimtot putus-putus dan cabang grafik. Jangan menghubungkan cabang melewati masukan yang tidak sah.

**Dasar epistemologis:** beberapa sifat didapat dari identitas aljabar dan ketaksamaan eksak. Sketsa numerik hanya membantu visualisasi. Kontinuitas, limit formal, turunan, dan pembuktian bentuk grafik pada kasus umum akan dibahas kemudian.

**Kredit sumber.** R2 Wade Ellis dan Denny Burzynski, *Elementary Algebra*, koleksi col10614 (PDF pengguna), §§8.2–8.10 hlm. 546–628: domain, sifat pecahan, reduksi, operasi, penyebut bersama, persamaan rasional, dan pembagian polinomial; keterampilan aljabar dasar telah diaudit di Basic Math. R4 Michael Spivak, *Calculus*, edisi 4 (2008), Bab 4 hlm. 60–74, terutama Problem 10 hlm. 71 serta pembahasan komposisi sinus hlm. 63–65: membaca grafik, perbandingan dengan fungsi lain, osilasi dan batas sketsa. R7 Courant, Robbins dan Stewart, *What Is Mathematics?*, edisi 2, VI §1 hlm. 273–289 dan §3 hlm. 303–310 (cakupan sumber telah diaudit pada pemetaan tim): hubungan fungsi, grafik, perubahan dan pendekatan. R1 Serge Lang, *Basic Mathematics* (1971), §13.2 hlm. 324–329: algoritma pembagian dan fungsi rasional, yang telah digunakan pada PC 4. Pecahan parsial serta pemetaan pecahan linear/cross-ratio disediakan pada bagian lain, bukan dianggap selesai di bab ini.

Asal istilah: lihat entri [rational](https://www.etymonline.com/word/rational), [numerator](https://www.etymonline.com/word/numerator), [denominator](https://www.etymonline.com/word/denominator), [image](https://www.etymonline.com/word/image), [pole](https://www.etymonline.com/word/pole), [multiple](https://www.etymonline.com/word/multiple), [asymptote](https://www.etymonline.com/word/asymptote), [quotient](https://www.etymonline.com/word/quotient), [approximate](https://www.etymonline.com/word/approximate) dan [oscillate](https://www.etymonline.com/word/oscillate). Rumus, bukti dan latihan pada bab ini disusun ulang secara orisinal.

## 6. Latihan bertingkat

Untuk soal grafik, buat sketsa tangan atau gunakan plot sebagai pemeriksaan setelah menurunkan domain, tanda dan asimtot. Lingkaran kosong harus dibedakan dari titik yang termasuk grafik. Semua jawaban eksak diutamakan.

### A. Domain dan jangkauan

1. Tentukan domain $(5x-3)/((x+6)(x-2))$.
2. Sederhanakan $(x^2-49)/(x-7)$, tentukan domain asli, lubang dan jangkauan.
3. Tentukan lubang dan jangkauan $(x^2+3)(x+4)/(x+4)$.
4. Tentukan domain, nol sah, lubang dan kutub $(x-5)^2(x+2)/((x-5)(x+1)^2)$.
5. Tentukan domain hasil bagi $[(x-4)/(x+3)]/[(x+1)/(x-2)]$ dan sederhanakan.
6. Tentukan domain dan bentuk tereduksi $1/[(x^2-16)/(x+2)]$.
7. Hitung $f+g$ jika $f(x)=2/(x-1)$ dan $g(x)=-2/(x-1)+3/(x+5)$. Apakah ada lubang?
8. Tentukan semua masukan sah yang menghasilkan $y=7$ untuk $h(x)=(x^2-9)/(x-3)$.
9. Apakah lubang $(4,0)$ pada ekspresi $(x-4)^2(x+1)/[(x-4)(x-7)]$ berarti bahwa $x=4$ adalah akar fungsi? Tuliskan akar sah.
10. Buat contoh fungsi rasional yang tereduksi menjadi konstanta 5 tetapi domain aslinya mengecualikan 2 dan $-3$. Tulis jangkauan asli.

### B. Diagram tanda dan pertidaksamaan

11. Tentukan himpunan penyelesaian $(x+4)/(x-2)\ge0$.
12. Selesaikan $(x-1)^2/(x+5)>0$.
13. Selesaikan $(x+3)/(x-2)^2\le0$.
14. Tentukan interval positif, negatif dan nol sah $(x-3)(x+2)/((x-3)(x-1)^2)$.
15. Selesaikan $(x-4)^3/((x+2)^2(x-1))<0$.
16. Selesaikan $(x+6)^2(x-2)/((x+6)(x-4))\ge0$ dengan domain asli.
17. Tentukan solusi $(x+4)/(x-3)>2$.
18. Selesaikan $5/(x-2)=x/(x-2)$. Bandingkan dengan $2/(x-2)=x/(x-2)$.
19. Selesaikan $(x^2+4x+9)(x-1)/(x+4)\le0$ tanpa mencari akar faktor kuadrat dengan kalkulator.
20. Cari semua $x$ yang memenuhi $\lvert x/(x+2)\rvert<1$.

### C. Kutub dan asimtot

21. Tentukan kutub dan perilaku satu sisi $7/(x+5)$.
22. Lakukan tugas yang sama untuk $-9/(x-4)^4$.
23. Lakukan tugas yang sama untuk $(x+4)/(x-2)^3$.
24. Tentukan kutub, arah satu sisi, dan lubang dari $(x-3)(x+1)/((x-3)(x+5)^2)$.
25. Untuk setiap $M>0$, pilih syarat jarak dari 4 yang menjamin $2/(x-4)^2>M$.
26. Tentukan asimtot horizontal $f(x)=(8x^2+1)/(2x^2+3)$ dan apakah grafik di atas atau di bawah garis.
27. Tentukan asimtot miring $g(x)=(3x^2+2x+9)/(x+2)$ dan tanda error terhadapnya.
28. Bagi $P=x^3-2x+8$ dengan $Q=x-2$. Tulis asimtot polinomial dan sisa.
29. Untuk $f(x)=7x+1+(x+3)/(x^2+4)$, tentukan asimtot miring dan masukan sah ketika grafik memotongnya.
30. Untuk $f(x)=4x-2+6/(x+5)$, tentukan syarat eksak agar selisih terhadap asimtot miring kurang dari $0{,}02$ dalam nilai mutlak.
31. Tentukan perilaku ujung $(2x+1)/(x^3+4x)$ dan tunjukkan estimasi error terhadap asimtot untuk $|x|\ge1$.
32. Tentukan domain, lubang, kutub, dan asimtot horizontal $(x^2-16)/(x^2-x-12)$.

### D. Grafik, range dan komposisi

33. Sketsakan $x+9/x$: domain, simetri, asimtot, akar, dan jangkauan.
34. Sketsakan $x-16/x$ dengan informasi yang sama. Buktikan jangkauannya menggunakan diskriminan.
35. Untuk $H(x)=x^2+9/x^2$, tentukan domain dan minimum beserta titik pencapaiannya.
36. Untuk $F(x)=x^2-2/(x+3)$ tentukan asimtot, sisi relatif terhadap tren, dan perilaku dari kiri dan kanan kutub.
37. Tentukan domain, jangkauan, pusat simetri dan kedua asimtot $3+4/(x-2)$. Hitung kedua titik potong sumbu.
38. Tentukan domain dan jangkauan $\sqrt{(x+3)/(x-1)}$.
39. Tentukan domain dan lubang $\dfrac1{(x^2-1)/(x-4)}$. Apa kutub fungsi ini?
40. Tulis domain $\sqrt{1/(x-5)}$, lalu jangkauannya.
41. Untuk $s(x)=\sin(3/(x+1))$, buat dua deret masukan dari sisi kanan $-1$ yang memberi nilai $1$ dan $-1$. Apakah terdapat asimtot vertikal di $-1$?
42. Untuk $u(x)=(x+2)\sin(5/(x+2))$, buat estimasi yang menjamin $|u(x)|<10^{-4}$. Apakah kita dapat memperluas fungsi secara cocok di $x=-2$?
43. Untuk $v(x)=(x-4)^2\cos(1/(x-4))$, tentukan domain asli, selubung dan syarat jarak agar $|v(x)|<10^{-6}$.
44. Tentukan domain $\tan(2/(x+3))$, tuliskan seluruh masukan terlarang.
45. Untuk $xy=8$, gunakan koordinat $u=(x+y)/\sqrt2$, $v=(x-y)/\sqrt2$. Tulis persamaan hasil transformasi dan asimtot dalam kedua koordinat.

## 7. Solusi latihan

### A. Domain dan jangkauan

**1.** Larangan $x=-6$ dan $x=2$. Domain $\mathbb R\setminus\{-6,2\}$.

**2.** Bentuk $x+7$ hanya sah pada $x\ne7$. Lubang $(7,14)$. Jangkauan $\mathbb R\setminus\{14\}$ karena untuk keluaran 14 satu-satunya masukan adalah 7.

**3.** Bentuk $x^2+3$ untuk $x\ne-4$. Lubangnya $(-4,19)$, tetapi nilai 19 dicapai di 4. Semua $y\ge3$ dicapai dengan memilih $x=\sqrt{y-3}\ge0$. Jangkauan $[3,\infty)$.

**4.** Domain mengecualikan $5,-1$. Bentuk tereduksi $(x-5)(x+2)/(x+1)^2$. Nol sah $-2$, lubang $(5,0)$, kutub $-1$.

**5.** Domain awal mengecualikan $-3,2,-1$. Bentuk:

```math
\frac{(x-4)(x-2)}{(x+3)(x+1)}.
```

**6.** Domain awal mengecualikan $-2,-4,4$. Bentuk:

```math
\frac{x+2}{(x-4)(x+4)}.
```

**7.** Jumlahnya $3/(x+5)$ dengan domain mengecualikan $1,-5$. Lubang $(1,1/2)$ dan kutub $-5$.

**8.** Bentuk $x+3$ untuk $x\ne3$. Agar bernilai 7, $x=4$, yang sah.

**9.** Tidak. Domain mengecualikan 4 dan 7. Bentuk tereduksi $(x-4)(x+1)/(x-7)$. Nol sah hanya $-1$.

**10.** Contoh:

```math
f(x)=\frac{5(x-2)(x+3)}{(x-2)(x+3)}.
```

Domain $\mathbb R\setminus\{2,-3\}$. Seluruh masukan sah menghasilkan 5, sehingga jangkauan $\{5\}$.

### B. Diagram tanda dan pertidaksamaan

**11.** Pemisah $-4,2$. Tanda positif di luar interval antar keduanya, negatif di tengah. Nol sah $-4$. Solusi $(-\infty,-4]\cup(2,\infty)$.

**12.** Pembilang positif kecuali pada 1. Penyebut positif untuk $x>-5$. Karena ketat, solusi $(-5,1)\cup(1,\infty)$.

**13.** Penyebut positif kecuali pada 2. Pembilang takpositif jika $x\le-3$. Solusi $(-\infty,-3]$, yang otomatis tidak memuat 2.

**14.** Bentuk tereduksi $(x+2)/(x-1)^2$ dengan domain mengecualikan 3 dan 1. Negatif $(-\infty,-2)$, nol di $-2$, positif $(-2,1)\cup(1,3)\cup(3,\infty)$. Lubang di $(3,5/4)$.

**15.** Faktor kuadrat tidak mengubah tanda pada $-2$. Faktor penyebut linear berubah tanda pada 1, faktor pembilang kubik pada 4. Solusi negatif tepat $(1,4)$.

**16.** Bentuk tereduksi $(x+6)(x-2)/(x-4)$ dengan larangan $-6,4$. Tanda dari kanan ke kiri adalah positif, negatif, positif, negatif. Nol sah 2. Solusi $(-6,2]\cup(4,\infty)$.

**17.** Pindahkan 2 ke ruas kiri:

```math
\frac{x+4}{x-3}-2=\frac{10-x}{x-3}.
```

Tanda positif tepat ketika $3<x<10$.

**18.** Keduanya memiliki larangan $x\ne2$. Persamaan pertama setelah dikalikan penyebut memberi $x=5$, sah. Persamaan kedua memberi $x=2$, dilarang, sehingga tidak memiliki solusi.

**19.** Faktor kuadrat $x^2+4x+9=(x+2)^2+5>0$. Jadi tanda ditetapkan oleh $(x-1)/(x+4)$. Solusi $(-4,1]$.

**20.** Pada domain $x\ne-2$, kedua besar nilai mutlak taknegatif, sehingga ketaksamaan ekuivalen dengan

```math
x^2<(x+2)^2.
```

Setelah ekspansi $0<4x+4$, yaitu $x>-1$. Semua nilai tersebut sah.

### C. Kutub dan asimtot

**21.** Kutub $x=-5$. Dari kiri penyebut negatif, maka fungsi menuju $-\infty$; dari kanan menuju $+\infty$.

**22.** Kutub $x=4$ berpangkat genap dengan koefisien negatif. Kedua sisi menuju $-\infty$.

**23.** Kutub $x=2$, pembilang di sana 6 positif, dan pangkat penyebut 3 ganjil. Kiri menuju $-\infty$, kanan menuju $+\infty$.

**24.** Bentuk tereduksi $(x+1)/(x+5)^2$ dan domain mengecualikan 3 serta $-5$. Lubang $(3,1/16)$. Di $-5$, pembilang bernilai $-4$ dan pangkat penyebut genap, sehingga kedua sisi menuju $-\infty$.

**25.** Pilih

```math
0<|x-4|<\sqrt{\frac2M}.
```

Dengan menguadratkan dan membalik bilangan positif, kita mendapatkan $2/(x-4)^2>M$.

**26.** Bentuk pembagian

```math
f(x)=4-\frac{11}{2x^2+3}.
```

Asimtot $y=4$. Grafik selalu di bawah garis karena sisa negatif dan penyebut positif.

**27.** Pembagian menghasilkan

```math
g(x)=3x-4+\frac{17}{x+2}.
```

Asimtot miring $y=3x-4$. Error positif di kanan $-2$ dan negatif di kiri $-2$.

**28.** Hasil bagi $x^2+2x+2$, sisa 12, karena

```math
(x-2)(x^2+2x+2)+12=x^3-2x+8.
```

Asimtot polinomial $y=x^2+2x+2$.

**29.** Asimtot $y=7x+1$, dan error nol tepat di $x=-3$ yang sah. Karena penyebut positif, tanda error berubah dari negatif ke positif ketika melewati $-3$.

**30.** Error absolut $6/|x+5|$. Agar kurang dari $0{,}02$, syarat eksak $|x+5|>300$. Jadi $x<-305$ atau $x>295$.

**31.** Penyebut $x(x^2+4)$, domain mengecualikan nol. Untuk $|x|\ge1$,

```math
\frac{|2x+1|}{|x|(x^2+4)}
\le\frac{3|x|}{|x|^3}
=\frac3{|x|^2}.
```

Asimtot horizontal $y=0$ pada kedua ujung.

**32.** Faktorkan:

```math
\frac{(x-4)(x+4)}{(x-4)(x+3)}
=\frac{x+4}{x+3}.
```

Domain mengecualikan 4 dan $-3$. Lubang $(4,8/7)$, kutub $-3$, asimtot $y=1$. Pada domain $f=1+1/(x+3)$; kutub kiri menuju $-\infty$ dan kanan menuju $+\infty$.

### D. Grafik, range dan komposisi

**33.** Domain $\mathbb R\setminus\{0\}$; fungsi ganjil; asimtot $x=0$ dan $y=x$. Tidak ada akar karena $x^2+9$ positif. Jangkauan $(-\infty,-6]\cup[6,\infty)$ dengan minimum cabang kanan di $x=3$ dan maksimum cabang kiri di $x=-3$.

**34.** Domain dan asimtot sama seperti soal 33, simetri ganjil, tetapi akar $\pm4$. Untuk setiap real $y$, persamaan

```math
x^2-yx-16=0
```

mempunyai diskriminan $y^2+64>0$. Kedua akar punya hasil kali $-16$, sehingga tidak ada yang nol. Maka jangkauan $\mathbb R$.

**35.** Domain $x\ne0$. Dengan $u=x^2>0$, $H=u+9/u$. Identitas

```math
H-6=\frac{(u-3)^2}{u}
```

menunjukkan minimum 6 dicapai pada $u=3$, yaitu $x=\pm\sqrt3$.

**36.** Kutub $x=-3$; dari kiri menuju $+\infty$ dan dari kanan menuju $-\infty$. Asimtot polinomial $y=x^2$. Grafik di atasnya di kiri, di bawahnya di kanan.

**37.** Domain $\mathbb R\setminus\{2\}$, jangkauan $\mathbb R\setminus\{3\}$, pusat $(2,3)$, asimtot $x=2,y=3$. Akar dari $3(x-2)+4=0$ ialah $x=2/3$. Nilai pada $x=0$ ialah 1. Titik potong sumbu: $(2/3,0)$ dan $(0,1)$.

**38.** Pecahan taknegatif ketika $x\le-3$ atau $x>1$. Domain $(-\infty,-3]\cup(1,\infty)$. Untuk $t=\sqrt{(x+3)/(x-1)}\ge0$, persamaan

```math
t^2(x-1)=x+3
```

memiliki solusi $x=(t^2+3)/(t^2-1)$ ketika $t\ne1$. Masukan itu sah dan memenuhi pecahan $=t^2$. Ketika $t=1$, persamaan mustahil. Jangkauan $[0,1)\cup(1,\infty)$.

**39.** Domain mengecualikan $4,-1,1$. Bentuk tereduksi $(x-4)/(x^2-1)$, lubang $(4,0)$, kutub $-1,1$.

**40.** Radikan positif tepat ketika $x>5$, sehingga domain $(5,\infty)$. Keluaran selalu positif. Untuk $y>0$, pilih $x=5+1/y^2$. Ini masukan sah. Jangkauan $(0,\infty)$.

**41.** Ambil

```math
a_n=-1+\frac{3}{2\pi n+\pi/2},
\qquad b_n=-1+\frac{3}{2\pi n+3\pi/2}.
```

Masing-masing mendekati $-1$ dari kanan dan memberikan nilai 1 dan $-1$. Tidak ada asimtot vertikal karena fungsi terbatas antara $-1$ dan 1.

**42.** Karena $|u(x)|\le|x+2|$, pilih $0<|x+2|<10^{-4}$. Nilai yang cocok untuk perluasan di $-2$ adalah nol.

**43.** Domain $\mathbb R\setminus\{4\}$. Selubung $-(x-4)^2$ dan $(x-4)^2$. Syarat $0<|x-4|<10^{-3}$ memberikan $|v(x)|<10^{-6}$.

**44.** Masukan $-3$ dilarang oleh pecahan dalam. Selain itu sudut tangen tidak boleh berada di $\pi/2+\pi n$, $n\in\mathbb Z$. Jadi masukan terlarang:

```math
x=-3
\quad\text{atau}\quad
x=-3+\frac{2}{\pi/2+\pi n},\qquad n\in\mathbb Z.
```

**45.** Persamaan menjadi $u^2-v^2=16$. Asimtot awal $x=0$ dan $y=0$ berubah menjadi $u=-v$ dan $u=v$.

## 8. Evaluasi penguasaan

1. Untuk $(x+2)^2(x-4)/((x+2)(x-5)^2)$, tentukan domain, semua nol sah, lubang, kutub dan arah kiri/kanan kutub.
2. Tentukan jangkauan $(x^2+2)(x-3)/(x-3)$. Buktikan apakah nilai ordinat lubang masih tercapai.
3. Selesaikan $(x-2)^2(x+5)/((x-2)(x-1))\le0$ dengan domain asli.
4. Hitung hasil bagi dan sisa $(4x^2+x-2)/(x-2)$; tentukan asimtot miring dan syarat eksak untuk error di bawah $1/10$.
5. Untuk $f(x)=2+(x-5)/(x^2+1)$, tunjukkan bahwa grafik mendekati $y=2$ dan memotongnya.
6. Untuk $k>0$, buktikan bahwa $x+k/x$ tidak dapat bernilai nol. Tuliskan kedua ujung jangkauannya dan masukan yang mencapainya.
7. Untuk $-2+8/(x+1)$, temukan domain, jangkauan, kedua asimtot, pusat simetri, akar dan ordinat di $x=0$.
8. Tentukan domain serta jangkauan $\sqrt{(x-2)/(x+1)}$.
9. Untuk $w(x)=(x-7)^2\sin(1/(x-7))$, tunjukkan bagaimana menjamin $|w(x)|<\varepsilon$ untuk setiap toleransi positif dan apa nilai perluasan di 7.
10. Bandingkan $1/(x-2)$, $(x^2-4)/(x-2)$ dan $\sin(1/(x-2))$ berdasarkan perilaku dekat $x=2$. Manakah yang memiliki kutub, lubang yang dapat diisi, dan osilasi terbatas tanpa nilai perluasan yang cocok?

## 9. Solusi evaluasi

**1.** Domain $\mathbb R\setminus\{-2,5\}$. Bentuk tereduksi $(x+2)(x-4)/(x-5)^2$. Akar sah 4 dan lubang $(-2,0)$. Di kutub 5, pembilang tereduksi bernilai positif 7, penyebut berpangkat genap. Kedua sisi menuju $+\infty$.

**2.** Aturan pada domain $x\ne3$ adalah $x^2+2$. Lubang $(3,11)$, tetapi keluaran 11 dicapai di $x=-3$. Untuk setiap $y\ge2$, pilih $x=-\sqrt{y-2}$; maka jangkauan $[2,\infty)$.

**3.** Domain mengecualikan 2 dan 1. Bentuk tereduksi $(x-2)(x+5)/(x-1)$. Dari kanan ke kiri tanda positif, negatif, positif, negatif. Akar sah hanya $-5$. Jadi

```math
(-\infty,-5]\cup(1,2).
```

**4.** Pembagian memberi

```math
4x+9+\frac{16}{x-2},
```

karena $(4x+9)(x-2)+16=4x^2+x-2$. Asimtot $y=4x+9$. Syarat error $\lvert16/(x-2)\rvert<1/10$ adalah $|x-2|>160$.

**5.** Untuk $|x|\ge1$, besar error paling tinggi $6/|x|$. Maka dapat dibuat sekecil apa pun di kedua ujung. Error nol pada $x=5$ yang termasuk domain. Tanda error berbalik di titik itu, sehingga grafik memotong asimtot.

**6.** Untuk $x\ne0$, $x+k/x=0$ berarti $x^2+k=0$, mustahil. Untuk $x>0$,

```math
x+\frac{k}{x}-2\sqrt k
=\frac{(x-\sqrt k)^2}{x}\ge0.
```

Batas paling rendah pada cabang kanan $2\sqrt k$ dicapai di $\sqrt k$. Dengan simetri ganjil, batas paling tinggi cabang kiri $-2\sqrt k$ dicapai di $-\sqrt k$. Persamaan $x^2-yx+k=0$ memastikan setiap $|y|\ge2\sqrt k$ dicapai. Jangkauan $(-\infty,-2\sqrt k]\cup[2\sqrt k,\infty)$.

**7.** Domain mengecualikan $-1$, jangkauan mengecualikan $-2$. Asimtot $x=-1,y=-2$, pusat $(-1,-2)$. Akar memenuhi $8/(x+1)=2$ sehingga $x=3$. Pada $x=0$ ordinat 6.

**8.** Domain $(-\infty,-1)\cup[2,\infty)$. Jika $t$ adalah keluaran, $t\ge0$ dan

```math
t^2(x+1)=x-2.
```

Ketika $t=1$ persamaan mustahil; ketika $t\ne1$ solusi $x=(t^2+2)/(1-t^2)$ sah. Jangkauan $[0,1)\cup(1,\infty)$.

**9.** Untuk $x\ne7$, $|w(x)|\le|x-7|^2$. Pilih $0<|x-7|<\sqrt\varepsilon$, maka $|w(x)|<\varepsilon$. Nilai perluasan yang cocok ialah nol.

**10.** Fungsi pertama mempunyai kutub sederhana: kiri menuju $-\infty$, kanan menuju $+\infty$. Fungsi kedua sama dengan $x+2$ pada domain $x\ne2$. Lubangnya $(2,4)$. Fungsi ketiga terbatas di $[-1,1]$ tetapi berosilasi antara kedua nilai dekat 2. Untuk membuktikan bahwa tidak ada satu nilai perluasan yang sesuai, gunakan masukan

```math
x_n=2+\frac{1}{2\pi n+\pi/2},
\qquad
z_n=2+\frac{1}{2\pi n+3\pi/2}.
```

Keduanya mendekati 2 dari kanan, tetapi keluarannya masing-masing 1 dan $-1$.

### Gerbang kesiapan

Anda siap melanjutkan jika dapat memulihkan domain asli setelah pembatalan, membedakan lubang dari kutub dan akar, menjelaskan tanda menggunakan pangkat faktor, serta membuktikan tren melalui error hasil pembagian. Jangan beranggapan bahwa setiap masukan terlarang menghasilkan asimtot, atau bahwa setiap garis asimtot tidak dapat dipotong. Ketika merakit komposisi fungsi, Anda harus memeriksa setiap domain berlapis.
