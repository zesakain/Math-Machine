# Bab PC 6.1 C — Bilangan e dan perbandingan pertumbuhan

Sebelumnya kita mempelajari fungsi eksponensial dan logaritma. Sekarang kita akan membangun intuisi mengenai bilangan $e$, basis yang muncul ketika pertumbuhan proporsional dibagi menjadi banyak langkah kecil. Kemudian kita menjawab pertanyaan berbeda: mengapa pertumbuhan eksponensial akhirnya melebihi setiap pangkat tetap?

Kita tidak memakai turunan untuk menjawab kedua pertanyaan tersebut. Alat utamanya adalah aritmetika, ketaksamaan, teorema binomial, dan sifat pangkat real yang telah diperkenalkan.

**Prasyarat:** faktorial, koefisien binomial, jumlah geometri berhingga, barisan, urutan real, fungsi eksponensial dan log pada basis positif selain 1, serta fungsi lantai. Teori umum limit dan deret akan dipelajari sistematis pada PC10 dan Kalkulus.

## 1. Pertumbuhan tetap dan pertumbuhan proporsional

Mulailah dengan suatu persediaan berukuran $P>0$. Kita ingin model nominal pertambahan dengan laju $r\ge0$ per satuan waktu. Untuk contoh pertama, tetapkan satu interval waktu sepanjang satu satuan.

Dalam model pertambahan tetap, setiap bagian waktu menambahkan jumlah yang dihitung dari nilai awal. Jika waktu dibagi menjadi $n$ bagian sama panjang, setiap bagian menambah $Pr/n$. Setelah $n$ bagian, totalnya

```math
P+n\frac{Pr}{n}=P(1+r).
```

Jumlah akhir tidak berubah jika kita membagi waktu menjadi lebih banyak bagian, karena pertambahan selalu dihitung dari nilai awal.

Model bunga sederhana adalah contoh interpretasi ini. Bunga yang terkumpul tidak dimasukkan kembali dalam pokok untuk perhitungan bunga berikutnya.

### Pertumbuhan proporsional terhadap nilai yang sedang ada

Sekarang ubah model: setiap langkah menambah pecahan $r/n$ dari nilai pada awal langkah itu, bukan dari nilai semula. Notasikan $P_j$ sebagai persediaan setelah $j$ langkah.

```math
P_0=P,\qquad P_{j+1}=P_j(1+r/n).
```

Langkah pertama menghasilkan $P(1+r/n)$. Langkah kedua mengalikan lagi dengan faktor yang sama. Dengan induksi,

```math
P_j=P(1+r/n)^j.
```

Setelah $n$ langkah sepanjang satu interval waktu, besar persediaannya

```math
P_n=P(1+r/n)^n.
```

Model bunga majemuk adalah salah satu contoh, tetapi rumus berlaku untuk setiap model diskret yang mengikuti aturan pengalian tersebut.

Misalkan $P=200$ satuan dan $r=1/2$. Jika pertambahan sederhana selama interval tersebut, hasilnya 300.

Jika pertambahan majemuk dalam dua langkah, faktor tiap langkah $1+1/4=5/4$; hasilnya

```math
200(5/4)^2=312.5.
```

Jika dalam empat langkah, faktornya $1+1/8=9/8$. Hasil menjadi $200(9/8)^4\approx320.36$.

Model matematika memisahkan asumsi dan kesimpulan. Contoh ini mengasumsikan laju nominal tetap serta kepemilikan penuh hasil setiap langkah. Ia bukan jaminan bahwa suatu rekening bank, populasi, atau sistem fisik sungguh memenuhi aturan tersebut; tidak ada asumsi biaya, pajak, batas sumber daya atau perubahan laju dalam model sederhana ini.

**Kredit:** R3, Silvanus P. Thompson dengan materi pendahuluan Martin Gardner, *Calculus Made Easy*, edisi perluasan 1998, Bab XIV hlm. 150–156, perbandingan pertambahan sederhana dan majemuk. R7, Courant–Robbins, revisi Stewart, *What Is Mathematics?*, edisi kedua 1996, VI §2 hlm. 289–303.

## 2. Barisan pertumbuhan majemuk yang mengarah ke e

Untuk melihat nilai yang muncul pada pertumbuhan nominal satu satuan penuh per interval waktu, pilih $P=1$ dan $r=1$. Untuk setiap $n\ge1$, definisikan

```math
B_n=(1+1/n)^n.
```

Di sini $B_n$ adalah satu bilangan untuk setiap indeks $n$. Kita tidak sedang mengiterasi $B_n$ terhadap dirinya sendiri, melainkan membandingkan hasil akhir dari berbagai pembagian interval waktu.

| Banyak langkah $n$ | Nilai $B_n$ |
| --- | --- |
| 1 | 2 |
| 3 | $64/27\approx2.370370$ |
| 4 | $625/256\approx2.441406$ |
| 8 | $\approx2.565785$ |
| 32 | $\approx2.676990$ |
| 128 | $\approx2.707739$ |

Tabel menunjukkan angka meningkat. Tetapi data berhingga tidak membuktikan bahwa pola akan selalu meningkat, tidak melebihi suatu batas, atau mendekati nilai tertentu.

Untuk menjawabnya kita gunakan teorema binomial.

### Mengembangkan faktor pertumbuhan dengan binomial

Untuk bilangan bulat $n\ge1$, teorema binomial menyatakan

```math
(1+t)^n=\sum_{k=0}^n\binom nk t^k.
```

Masukkan $t=1/n$:

```math
B_n=\sum_{k=0}^n\frac{1}{k!}
\prod_{j=0}^{k-1}(1-j/n).
```

Mengapa? Karena

```math
\binom nk=\frac{n(n-1)\cdots(n-k+1)}{k!}.
```

Mengalikan dengan $n^{-k}$ membagi setiap faktor pembilang dengan $n$. Untuk $k=0$, hasil kali kosong adalah 1 dan $0!=1$.

Tiga suku pertama terlihat sebagai berikut:

```math
B_n=1+1+\frac1{2!}(1-1/n)+\cdots.
```

Penyebut $k!$ memunculkan kemungkinan barisan lain yang lebih mudah diestimasi.

Definisikan jumlah parsial (partial sum)

```math
S_m=\sum_{k=0}^m\frac1{k!},\qquad m\ge0.
```

Jumlah parsial berarti kita menjumlahkan bagian awal yang berhingga, bukan melakukan tak terhingga banyak operasi sekaligus.

Karena setiap faktor $1-j/n$ untuk $0\le j<k\le n$ memenuhi $0<1-j/n\le1$, setiap suku pada $B_n$ tidak melebihi $1/k!$. Maka

```math
B_n\le S_n.
```

Ketaksamaan ini memerlukan indeks bulat positif dan $k\le n$. Kita tidak menggunakan bentuk binomial berhingga dengan eksponen sembarang real.

### Mengapa B_n meningkat?

Ambil suatu posisi $k$ yang memenuhi $0\le k\le n$. Untuk $0\le j<k$,

```math
1-\frac{j}{n+1}\ge1-\frac{j}{n}.
```

Semua faktor nonnegatif, sehingga hasil kali di indeks $n+1$ tidak lebih kecil daripada hasil kali di indeks $n$.

Selain itu, $B_{n+1}$ mempunyai satu suku tambahan dengan $k=n+1$ yang positif. Setelah menjumlahkan ketaksamaan pada posisi lama, kita memperoleh $B_{n+1}>B_n$.

Jadi peningkatan berlaku untuk setiap $n\ge1$, bukan hanya pada nilai-nilai di tabel.

**Kredit:** R3, Bab XIV hlm. 151–156; R7 VI §2 hlm. 289–303. Penurunan bentuk hasil kali dan pembuktian monoton dilakukan secara eksplisit di sini.

## 3. Jumlah faktorial dan batas sisanya

Mari jadikan $S_m$ sebagai alat estimasi. Kita hitung beberapa suku:

| $m$ | $S_m$ |
| --- | --- |
| 0 | 1 |
| 1 | 2 |
| 2 | $5/2$ |
| 3 | $8/3$ |
| 4 | $65/24$ |
| 5 | $163/60$ |
| 6 | $1957/720$ |

Apabila kita menambah satu suku, semuanya positif, maka $S_{m+1}>S_m$. Untuk mengetahui apakah jumlahnya terbatas, perhatikan bahwa faktorial tumbuh cepat.

Untuk $k\ge1$,

```math
k!=1\cdot2\cdot3\cdots k
\ge 2^{k-1}.
```

Setelah faktor 1, semua faktor lain sekurang-kurangnya 2. Oleh karena itu,

```math
\frac1{k!}\le\frac1{2^{k-1}}.
```

Untuk setiap $m\ge1$, jumlah geometri berhingga memberi

```math
S_m\le1+\sum_{k=1}^m 2^{-(k-1)}
=3-2^{1-m}<3.
```

Ini batas yang kasar tapi cukup. Semua $S_m$ berada di bawah 3, dan semuanya meningkat.

### Mendefinisikan e menggunakan kelengkapan real

Kita memakai sifat kelengkapan bilangan real: setiap himpunan real tak kosong yang dibatasi atas mempunyai batas atas terkecil (supremum). Sifat ini adalah bagian dari struktur real, bukan akibat tabel numerik.

Jadi himpunan $\{S_m:m\ge0\}$ mempunyai supremum $E$. Untuk setiap $m$, $S_m\le E\le3$. Malahan $S_m<E$, karena $S_{m+1}>S_m$ dan $S_{m+1}\le E$.

Kita definisikan

```math
e=E=\sup\{S_m:m\ge0\}.
```

Pada bab ini kita gunakan spesifik sifat supremum untuk satu konstruksi tersebut. Teori limit barisan monoton secara umum, kriteria konvergensi, dan teori deret tak berhingga tetap akan dikembangkan di PC10. Yang sudah dibuktikan sekarang bukan hanya dugaan angka, melainkan keberadaan batas atas terkecil untuk jumlah parsial ini berdasarkan kelengkapan real.

### Batas sisa yang jauh lebih baik

Misalkan $m\ge1$. Untuk $j\ge1$,

```math
(m+j)!=m!(m+1)(m+2)\cdots(m+j)
\ge m!(m+1)^j.
```

Maka bagi setiap indeks akhir $M>m$,

```math
S_M-S_m
=\sum_{j=1}^{M-m}\frac1{(m+j)!}
\le\frac1{m!}\sum_{j=1}^{M-m}(m+1)^{-j}.
```

Dengan formula jumlah geometri berhingga, jumlah pada ruas kanan kurang dari $1/(m\,m!)$. Karena setiap $S_M$ lebih kecil daripada $S_m+1/(m\,m!)$, bilangan ini merupakan batas atas untuk semua jumlah parsial.

Definisi supremum memberikan batas sisa:

```math
0<e-S_m\le\frac1{m\,m!}.
```

Besaran $e-S_m$ disebut galat pemotongan (truncation error): selisih antara nilai yang dituju dan jumlah parsial yang berhenti pada indeks $m$.

Contoh untuk $m=6$:

```math
S_6=\frac{1957}{720}\approx2.71805556,\qquad
\frac1{6\cdot6!}=\frac1{4320}\approx0.00023148.
```

Jadi

```math
2.71805556\ldots<e\le2.71828704\ldots.
```

Batas tersebut menunjukkan tiga angka pertama sesudah titik desimal: 718. Dengan jumlah lebih banyak, interval menjadi lebih sempit.

Untuk $m=9$, nilai $S_9=986410/362880\approx2.7182815256$, dan galat paling besar $1/(9\cdot362880)\approx0.0000003062$. Maka $e$ terletak antara $2.7182815256\ldots$ dan $2.7182818318\ldots$.

Kedua batas tersebut juga berada di bawah 2.719. Dengan demikian kita dapat memperoleh digit-digit awal melalui ketaksamaan, bukan hanya mempercayai tombol kalkulator.

Tanda aproksimasi $\approx$ berbeda dari sama dengan. Nilai $e$ tidak persis sama dengan 2.71828.

**Kredit:** R3, Pendahuluan 2 hlm. 18–29 (jumlah parsial, limit dan deret geometri); Bab XIV hlm. 155–156 (jumlah faktorial); R7 VI §2 hlm. 289–303. Bukti batas sisa dengan jumlah berhingga disusun untuk mendahului teori deret lengkap.

## 4. Mengapa pertumbuhan majemuk dan jumlah faktorial mendekati bilangan yang sama?

Kita sudah memiliki $B_n\le S_n<e$. Namun itu hanya batas atas. Kita juga perlu menunjukkan bahwa $B_n$ tidak berhenti jauh di bawah $e$.

### Ketaksamaan hasil kali berhingga

Untuk $0\le u_j\le1$, berlaku

```math
1-\prod_{j=1}^k(1-u_j)\le\sum_{j=1}^k u_j.
```

Buktikan dengan induksi. Untuk satu faktor, kedua ruas sama. Andaikan berlaku untuk $k-1$ faktor, dan tulis $A=\prod_{j=1}^{k-1}(1-u_j)$. Karena $0\le A\le1$,

```math
1-A(1-u_k)=1-A+Au_k\le1-A+u_k.
```

Gunakan hipotesis induksi pada $1-A$. Ini menyelesaikan pembuktian.

### Mengestimasi selisih B_n dan S_n

Pada ekspansi binomial, ambil $u_j=j/n$, dengan indeks $j=0,\ldots,k-1$. Semua berada dalam $[0,1]$ ketika $k\le n$.

Maka

```math
0\le1-\prod_{j=0}^{k-1}(1-j/n)
\le\frac{k(k-1)}{2n}.
```

Karena itu, untuk $n\ge2$,

```math
0\le S_n-B_n
\le\sum_{k=2}^n\frac{k(k-1)}{2n\,k!}
=\frac{S_{n-2}}{2n}
<\frac3{2n}.
```

Suku $k=0,1$ memberi selisih nol. Persamaan terakhir di tengah memanfaatkan identitas $k(k-1)/k!=1/(k-2)!$.

Tambahkan batas sisa dari bagian 3:

```math
0<e-B_n
\le\frac1{n\,n!}+\frac{S_{n-2}}{2n}.
```

Karena $1/n!\le1$ dan $S_{n-2}<3$, kita juga memperoleh batas lebih sederhana:

```math
0<e-B_n<\frac5{2n},\qquad n\ge2.
```

Dengan memilih $n$ cukup besar, kita dapat membuat ruas kanan lebih kecil daripada sebarang toleransi positif. Contoh, jika toleransinya $0.001$, cukup $n\ge2500$ menurut batas ketat ini.

Kita memperoleh pembenaran bahwa barisan majemuk $B_n$ mengarah ke bilangan $e$ yang sama, bukan hanya karena tabelnya terlihat mendekati.

Pernyataan umum tentang definisi limit barisan akan diformalkan pada PC10. Di sini, seluruh langkah yang dibutuhkan untuk batas khusus ini telah diberikan, dan pembuktian bergantung pada basis sifat kelengkapan real serta aljabar berhingga.

### Notasi yang akan digunakan selanjutnya

Secara singkat, hasil sebelumnya biasa ditulis

```math
e=\lim_{n\to\infty}(1+1/n)^n
=\sum_{k=0}^{\infty}\frac1{k!}.
```

Tanda $\sum$ dengan batas atas $\infty$ adalah notasi bagi nilai dari jumlah parsial yang mendekati suatu bilangan, bukan perintah komputer untuk menjumlahkan tak terhingga banyak suku sampai selesai.

Konstruksi menggunakan $P=1,r=1$ membantu menjelaskan peran basis $e$. Untuk laju nominal umum $r\in\mathbb R$, pernyataan tentang $(1+r/n)^n$ dan hubungannya dengan $e^r$ membutuhkan pembuktian tambahan, termasuk kasus $r<0$ ketika $1+r/n$ wajib positif untuk model pertumbuhan yang relevan. Kita belum membuktikan hasil umum tersebut.

Demikian pula perluasan $\sum_{k=0}^{\infty}r^k/k!=e^r$ tidak mengikuti dari mengganti variabel dalam jumlah berhingga tanpa pemeriksaan konvergensi. Ia akan dibuktikan pada pengembangan eksponensial dan deret nanti. Tidak ada klaim pembuktian lengkap sifat irasionalitas atau transendensi $e$ di sini.

**Kredit:** R3 Bab XIV hlm. 152–156, pendekatan pertumbuhan majemuk dan ekspansi binomial; R3 Pendahuluan 2 hlm. 18–29, intuisi jumlah parsial; R7 VI §2 hlm. 289–303. Ketaksamaan hasil kali dan estimasi kuantitatif kesetaraan dua pendekatan merupakan pembuktian tambahan.

## 5. Memahami arti “akhirnya lebih cepat”

Ada perbedaan besar antara dua pernyataan:

1. Nilai fungsi eksponensial lebih besar pada suatu masukan tertentu.
2. Nilai fungsi eksponensial melebihi setiap kelipatan tetap dari suatu pangkat bila masukan cukup besar.

Contoh $2^5=32$ dan $5^3=125$. Pada masukan 5, pangkat kubik lebih besar. Namun pada 16, $2^{16}=65536>4096=16^3$.

Dua perhitungan ini tidak membuktikan bahwa pertidaksamaan akan terus berlaku setelah titik tertentu, apalagi bahwa perbandingannya dapat dibuat sebesar apa pun. Untuk memahami perbandingan pertumbuhan, kita memerlukan argumen yang memberikan jaminan untuk semua masukan di luar ambang tertentu.

Misalkan $a>1$ dan $p\ge0$. Kita hendak membuktikan:

Untuk setiap $K>0$, ada ambang $X$ sehingga untuk semua $x\ge X$,

```math
a^x>Kx^p.
```

Kita akan menunjukkan hal tersebut tanpa turunan. Di Kalkulus, pernyataan ini kelak dapat dinyatakan sebagai limit hasil bagi $a^x/x^p$ yang bertambah tanpa batas.

Penting: kata *laju* di sini menyatakan perbandingan besar nilai untuk masukan besar, bukan laju sesaat atau turunan.

## 6. Bukti untuk eksponen bulat melalui satu suku binomial

Pertama kita bandingkan $a^n$ dengan $n^d$ untuk bilangan bulat $d\ge0$ dan $n\ge1$.

Karena $a>1$, kita tulis $a=1+t$, dengan $t=a-1>0$. Pilih $s=d+1$.

Untuk $n\ge s$, ekspansi binomial memiliki suku $k=s$ yang positif:

```math
a^n=(1+t)^n\ge\binom ns t^s.
```

Kita hanya mempertahankan satu suku. Semua suku lain nonnegatif, jadi menghapusnya memberikan batas bawah yang sah.

Periksa koefisien binomial:

```math
\binom ns=\frac{n(n-1)\cdots(n-s+1)}{s!}.
```

Untuk $n\ge2s$, setiap faktor pembilang sekurang-kurangnya $n/2$. Bahkan faktor terkecil $n-s+1$ melebihi $n/2$ bila $n\ge2s$.

Dengan demikian,

```math
\binom ns\ge\frac{(n/2)^s}{s!}.
```

Gabungkan kedua ketaksamaan:

```math
a^n\ge\frac{t^s}{2^s s!}n^s.
```

Karena $s=d+1$, bagi dengan $n^d$:

```math
\frac{a^n}{n^d}\ge\frac{(a-1)^{d+1}}{2^{d+1}(d+1)!}\,n,
\qquad n\ge2(d+1).
```

Koefisien di depan $n$ adalah konstanta positif. Dengan memilih $n$ besar, ruas kanan dapat melebihi bilangan positif sebesar apa pun.

Untuk contoh, ambil $a=2,d=3$. Kita mendapat $s=4$ dan koefisien $1/(16\cdot24)=1/384$.

```math
\frac{2^n}{n^3}\ge n/384,\qquad n\ge8.
```

Jika kita ingin membuktikan bahwa $2^n>5n^3$ secara pasti, cukup mengambil $n>1920$. Ini ambang yang sangat konservatif; pertidaksamaan sebenarnya sudah berlaku jauh lebih awal. Namun kelebihan ambang ini ialah ia terbukti untuk semua $n$ di atasnya, bukan diperoleh dari tebakan.

### Mengapa memilih suku d+1?

Jika kita memilih $s=d$, hasil batas bawah hanya memberikan nilai perbandingan konstan. Memilih satu pangkat lebih tinggi daripada pangkat pembanding memberi faktor $n$ yang dapat tumbuh tanpa batas.

Bila $a$ sangat dekat dengan 1, koefisien $(a-1)^{d+1}$ menjadi kecil. Ini dapat membuat ambang pembuktian sangat besar, tetapi koefisien tetap positif. Tidak perlu $a=2$, $a=10$, atau $a=e$; basis sebarang yang lebih besar daripada 1 memenuhi argumen.

Sebagai pembanding, identitas Bernoulli untuk $n\ge1$, $t\ge0$,

```math
(1+t)^n\ge1+nt,
```

sudah cukup membuktikan $a^n$ melampaui setiap konstanta tetap. Untuk mengalahkan pangkat lebih tinggi, kita memerlukan suku binomial berpangkat lebih tinggi, seperti yang baru dibuktikan.

**Kredit:** R7 VI §§2–3 hlm. 289–310, perbandingan pertumbuhan eksponensial dan pangkat; R4, Michael Spivak, *Calculus*, edisi keempat 2008, Bab 3 hlm. 42–45, kelas polinomial/rasional dan operasi fungsi. Bukti binomial di sini ditulis tanpa kalkulus sebagai pengembangan pedagogis.

## 7. Memperluas pembuktian ke masukan real dan pangkat real

Hasil sebelumnya menyangkut indeks bulat. Fungsi eksponensial dalam Precalculus juga terdefinisi pada masukan real. Kita tidak boleh melompat langsung dari $n$ bulat ke $x$ real tanpa alasan.

Untuk $x\ge1$, pilih $n=\lfloor x\rfloor$. Maka $n\le x<n+1$ dan $n\ge1$.

Karena $a>1$, fungsi eksponensial bertambah, sehingga

```math
a^x\ge a^n.
```

Jika $d\ge0$ bilangan bulat, kita juga mempunyai

```math
x^d\le(n+1)^d\le(2n)^d.
```

Kedua ruas positif pada $x\ge1$, jadi arah ketaksamaan hasil bagi dapat ditentukan:

```math
\frac{a^x}{x^d}
\ge\frac{a^n}{(2n)^d}
\ge\frac{(a-1)^{d+1}}{2^{2d+1}(d+1)!}n
```

bila $n\ge2(d+1)$.

Kembali, ruas paling kanan bertambah tanpa batas ketika $n$ bertambah. Karena $n=\lfloor x\rfloor$ dapat dibuat sebesar yang kita inginkan dengan memilih $x$ cukup besar, hasil berlaku pada semua real besar.

### Pangkat positif tak bulat

Sekarang ambil $p>0$ yang tidak harus bulat. Pilih bilangan bulat $d\ge p$, misalnya $d=\lceil p\rceil$.

Untuk $x\ge1$, sifat pangkat real memberi $x^p\le x^d$. Maka

```math
\frac{a^x}{x^p}\ge\frac{a^x}{x^d}.
```

Karena ruas kanan telah terbukti dapat melampaui setiap batas tetap pada semua $x$ yang cukup besar, ruas kiri juga demikian.

Sebagai ilustrasi, untuk $a=1.1$ dan $p=3/2$, kita boleh menggunakan $d=2$. Faktor $(a-1)^3=0.001$ menghasilkan batas kasar tetapi tetap positif. Bukti tidak bergantung pada apakah fungsi terlihat curam atau landai di layar.

### Polinomial umum

Ambil $P(x)=c_dx^d+\cdots+c_0$. Untuk $x\ge1$, setiap $x^j\le x^d$ jika $0\le j\le d$. Dengan ketaksamaan segitiga,

```math
|P(x)|\le (|c_d|+\cdots+|c_0|)x^d.
```

Definisikan $C=|c_d|+\cdots+|c_0|$. Jika $P$ bukan polinomial nol, $C>0$.

Karena $a^x/x^d$ dapat melebihi setiap konstanta positif, untuk setiap $K>0$ akhirnya $a^x>KCx^d\ge K|P(x)|$.

Kita memakai nilai mutlak karena polinomial boleh bernilai negatif. Membandingkan secara langsung dengan polinomial negatif dapat menghasilkan pertidaksamaan yang benar tetapi tidak mencerminkan besar pertumbuhan.

Jika $P=0$, perbandingan $a^x>0$ langsung benar, tetapi hasil bagi terhadap nol tentu tidak didefinisikan.

### Basis di bawah satu, basis satu, dan arah lain

Syarat $a>1$ penting untuk pertumbuhan ke kanan.

- Untuk $a=1$, $1^x=1$, sehingga tidak melampaui pangkat positif pada real besar.
- Jika $0<a<1$, tulis $b=1/a>1$. Maka $a^x=1/b^x$ semakin kecil ketika $x$ besar. Hasil yang sudah dibuktikan juga menunjukkan $x^p a^x$ dapat dibuat sekecil apa pun untuk $p\ge0$.
- Basis negatif bukan fungsi eksponensial real yang terdefinisi pada seluruh real dengan hukum pangkat yang sama. Kasus itu tidak masuk pembuktian ini.

Apabila masukan menuju arah negatif besar, $a^x=1/a^{-x}$ dengan $a>1$. Jadi perilaku ke kiri berbeda dari ke kanan. Kita tidak boleh menggunakan pembuktian untuk $x\ge1$ tanpa menyesuaikan arah.

## 8. Logaritma tumbuh lebih lambat daripada setiap pangkat positif

Untuk $a>1$, logaritma basis $a$ merupakan invers fungsi $a^y$. Ambil $x>1$ dan tetapkan

```math
y=\log_a x,\qquad x=a^y.
```

Kita ingin membandingkan $\log_a x$ dengan $x^p$ untuk pangkat tetap $p>0$.

Dari hukum pangkat real,

```math
x^p=(a^y)^p=(a^p)^y.
```

Karena $a>1$ dan $p>0$, basis baru $a^p>1$. Hasil bagian 7 dapat diterapkan pada perbandingan $(a^p)^y$ terhadap pangkat $y^1$.

Untuk setiap $K>0$, terdapat ambang $Y\ge1$ sehingga

```math
(a^p)^y>Ky\qquad\text{untuk semua }y\ge Y.
```

Apabila $x\ge a^Y$, monotonitas logaritma memberi $y=\log_a x\ge Y$. Maka

```math
x^p>K\log_a x.
```

Ini membuktikan perbandingan yang diinginkan. Dengan membalik ketaksamaan pada bilangan positif, kita dapat mengatakan bahwa $\log_a x/x^p$ dapat menjadi lebih kecil daripada toleransi positif apa pun bila $x$ cukup besar.

Contoh: $\log_2 x$ mungkin tampak lebih besar daripada $x^{1/10}$ pada rentang tertentu. Tetapi untuk setiap kelipatan tetap dari $\log_2 x$, pangkat $x^{1/10}$ akhirnya lebih besar. Bukti tidak perlu mengetahui ambang terkecilnya.

Untuk $p=0$, klaim gagal karena $x^0=1$ dan logaritma tak terbatas ke kanan. Untuk $0<a<1$, basis logaritma menurun dan $\log_a x<0$ untuk $x>1$. Besar absolutnya adalah logaritma dengan basis kebalikan:

```math
|\log_a x|=\log_{1/a}x\qquad(x>1).
```

Perbandingan magnitudo mengikuti hasil basis lebih besar daripada 1, tetapi tanda harus dibedakan dari besar.

### Contoh perbandingan campuran

Ambil $P(x)=2x^4-5x+1$. Pada $x\ge1$, $|P(x)|\le8x^4$. Karena $1.5^x/x^4$ akhirnya melebihi 8, kita memperoleh $1.5^x>|P(x)|$ untuk semua $x$ cukup besar.

Ambil $H(x)=(\log_3 x)/x^{1/3}$. Dengan substitusi $y=\log_3 x$, bentuknya $y/(3^{1/3})^y$. Karena basis $3^{1/3}>1$, hasil sebelumnya menunjukkan bahwa $H(x)$ dapat dibuat sedekat mungkin dengan nol pada masukan yang cukup besar.

Perbandingan berikutnya seperti eksponensial dengan eksponensial, pangkat logaritma dengan pangkat real, atau komposisi yang lebih kompleks dapat dibangun dari hukum yang sama. Namun setiap klaim harus menyebut arah masukan, basis, dan tanda yang relevan.

**Kredit:** R7 VI §§2–3 hlm. 289–310, fungsi pertumbuhan dan relasi eksponensial/logaritma. R4 Bab 3 hlm. 42–45, penafsiran kelas fungsi dan domain hasil bagi. Bukti binomial, perluasan dengan fungsi lantai, serta pengalihan ke logaritma melalui invers merupakan penalaran orisinal.

## 9. Catatan istilah dan cara mengetahui hasil

- **Eksponen** (*exponent*) berkaitan dengan kata Latin yang berarti menempatkan atau menjelaskan. Dalam $a^x$, yang berubah adalah pangkat $x$, bukan basis $a$.
- **Majemuk** (*compound*) berarti gabungan; model pertumbuhan majemuk memasukkan pertambahan lama ke basis pertambahan berikutnya.
- **Faktorial** merujuk pada hasil kali faktor berurutan bilangan bulat positif, dengan $0!=1$ sebagai konvensi konsisten dengan hasil kali kosong.
- **Barisan** (*sequence*) berkaitan dengan urutan atau mengikuti. Barisan adalah aturan berindeks, bukan sekadar himpunan tanpa urutan.
- **Deret** (*series*) berkaitan dengan rangkaian; untuk deret tak berhingga, nilai yang dimaksud ditentukan melalui limit jumlah parsial, jika limit ada.
- **Supremum** berasal dari bentuk Latin yang berarti tertinggi. Supremum adalah batas atas terkecil, yang belum tentu menjadi anggota himpunan.
- **Konvergensi** berkaitan dengan menuju bersama atau mendekat. Makna formal dalam teori limit menyusul; bab ini memberi estimasi eksplisit untuk dua barisan tertentu.
- **Logaritma** berasal dari unsur Yunani *logos* dan *arithmos*, rasio/perhitungan dan bilangan. Fungsi logaritma adalah invers eksponensial dengan basis yang sesuai.

Riwayat simbol $e$ terhubung dengan Leonhard Euler. Penggunaan huruf itu bukan pembuktian sifat bilangan, dan kita tidak menyimpulkan bahwa huruf dipilih karena singkatan nama Euler. Lihat [MacTutor: The number e](https://mathshistory.st-andrews.ac.uk/HistTopics/e/).

Rujukan leksikal: [exponent](https://www.merriam-webster.com/dictionary/exponent), [compound](https://www.merriam-webster.com/dictionary/compound), [sequence](https://www.merriam-webster.com/dictionary/sequence), [series](https://www.merriam-webster.com/dictionary/series), [supremum](https://www.collinsdictionary.com/dictionary/english/supremum), [converge](https://www.merriam-webster.com/dictionary/converge), [logarithm](https://www.merriam-webster.com/dictionary/logarithm).

Cara mengetahui hasil pada bab ini:

- Rumus pertumbuhan mengikuti asumsi model dan induksi, bukan kepastian empiris.
- Tabel numerik memperlihatkan pola. Bukti kenaikan dan batas atas menggunakan ketaksamaan, bukan tabel.
- Kelengkapan real menjamin supremum untuk himpunan jumlah parsial yang dibatasi.
- Batas sisa mengukur ketelitian aproksimasi secara eksplisit. Angka desimal tanpa batas galat tidak cukup untuk menjamin digit yang benar.
- Bukti perbandingan pertumbuhan memberi ambang cukup, tidak harus ambang paling tajam. Perbandingan beberapa nilai awal tidak menjamin seluruh ekor fungsi.
- Konvergensi umum, deret eksponensial untuk argumen sembarang, turunan, dan analisis model waktu kontinu merupakan pekerjaan tahap berikutnya.

## 10. Latihan bertingkat

**Tingkat A — pertumbuhan diskret dan binomial.**

1. Nilai awal 120 dan laju nominal 25% per interval. Hitung pertumbuhan sederhana satu interval.

2. Untuk latihan 1, hitung pertumbuhan majemuk dengan dua langkah.

3. Nilai awal 80, laju nominal 50%, empat langkah. Nyatakan hasil eksak.

4. Dengan nilai awal 75 dan laju nominal 0, bandingkan model sederhana dan majemuk untuk $n\ge1$.

5. Jelaskan mengapa menyebut laju nominal tanpa jumlah langkah belum menentukan hasil majemuk diskret.

6. Buktikan rumus $P_j=P(1+r/n)^j$ secara induksi.

7. Hitung $B_2$ dan $B_5$ secara eksak.

8. Tuliskan empat suku pertama ekspansi binomial $B_n$ untuk $n\ge3$.

9. Buktikan setiap faktor pada suku dengan $k\le n$ tidak negatif.

10. Bandingkan suku $k=3$ pada $B_4$ dan $B_5$.

11. Berikan alasan $B_{n+1}>B_n$ walau suku $k=0,1$ tidak berubah.

**Tingkat B — jumlah faktorial dan galat.**

12. Hitung $S_3,S_4,S_5$ secara eksak.

13. Buktikan $1/k!\le2^{1-k}$ untuk $k\ge1$.

14. Hitung batas atas $S_4$ dari perbandingan jumlah geometri berhingga.

15. Mengapa $S_m$ bukan maksimum himpunan seluruh jumlah parsial?

16. Gunakan batas sisa untuk menentukan interval yang memuat $e$ dari $S_4$.

17. Lakukan hal yang sama dari $S_5$.

18. Tentukan satu indeks $m$ yang menjamin galat $e-S_m\le0.0001$.

19. Tentukan satu indeks $m$ yang menjamin galat $e-S_m\le10^{-6}$.

20. Hitung $S_4-B_4$ secara eksak dan bandingkan dengan $S_2/(2\cdot4)$.

21. Verifikasi ketaksamaan hasil kali pada $u_1=1/4,u_2=1/3$.

22. Apakah syarat $0\le u_j\le1$ boleh diabaikan begitu saja? Uji $u_1=u_2=-1$.

23. Gunakan batas kasar untuk menemukan $n$ yang menjamin $e-B_n<0.01$.

24. Berapa $n$ cukup menjamin $e-B_n<10^{-5}$ menurut batas kasar?

25. Mengapa persamaan deret eksponensial umum untuk $e^r$ belum terbukti hanya dari kasus $r=1$?

**Tingkat C — dominasi eksponensial.**

26. Bandingkan $3^4$ dengan $4^4$. Apakah hasil ini membantah dominasi eksponensial?

27. Untuk $a=3,d=2$, cari konstanta dalam batas $a^n/n^d\ge Cn$ pada $n\ge2(d+1)$.

28. Dari latihan 27, beri ambang cukup agar $3^n>10n^2$.

29. Gunakan batas binomial untuk $a=2,d=0$ dan bandingkan dengan ketaksamaan Bernoulli.

30. Tunjukkan $\binom n4\ge n^4/384$ untuk $n\ge8$.

31. Ambil $a=1.5,d=1$. Cari $C$ dan ambang minim yang dijamin *oleh batas* untuk $a^n>5n$.

32. Untuk $a=2,d=2$, berikan batas hasil bagi pada masukan real $x\ge6$ dengan $n=\lfloor x\rfloor$.

33. Dari latihan 32, berikan ambang real yang cukup untuk $2^x>2x^2$.

34. Pilih pangkat bulat untuk membuktikan $1.2^x$ mengalahkan $x^{7/3}$.

35. Untuk $P(x)=2x^5-3x^2+9$, tentukan batas magnitudo dalam bentuk $Cx^d$ pada $x\ge1$.

36. Jelaskan mengapa basis 1 tidak mendominasi $x^{1/2}$.

**Tingkat D — peluruhan dan logaritma.**

37. Tunjukkan $x^2(1/3)^x$ dapat dibuat lebih kecil dari setiap toleransi positif menggunakan hasil bab.

38. Buktikan $x^{1/4}$ akhirnya melebihi setiap kelipatan tetap $\log_2 x$.

39. Apakah $x^0$ mengalahkan $\log_3 x$? Jelaskan.

40. Bandingkan magnitudo $\log_{1/5}x$ dengan $\sqrt{x}$ pada masukan real besar.

41. Jelaskan perbedaan pernyataan $2^{20}>20^4$ dan klaim dominasi eksponensial.

42. Beri alasan bahwa $\log_7 x/x$ menjadi lebih kecil dari $1/100$ untuk semua $x$ cukup besar, tanpa turunan.

## 11. Pembahasan latihan

1. $r=1/4$. Hasil $120(1+1/4)=150$.

2. Tiap langkah faktor $1+1/8=9/8$. Hasil $120(9/8)^2=1215/8=151.875$.

3. Faktor tiap langkah $9/8$. Nilai akhir $80(9/8)^4=32805/256\approx128.1445$.

4. Keduanya 75; penambahan nol dan faktor tiap langkah 1.

5. Faktor per langkah $1+r/n$ dan jumlah pangkat $n$ keduanya bergantung pada pembagian. Untuk $r>0$, dua nilai $n$ berbeda dapat memberi hasil berbeda.

6. Untuk $j=0$ hasil $P$. Jika benar pada $j$, aturan pengalian memberi $P_{j+1}=P(1+r/n)^j(1+r/n)=P(1+r/n)^{j+1}$.

7. $B_2=(3/2)^2=9/4$. $B_5=(6/5)^5=7776/3125$.

8. $1+1+\frac12(1-1/n)+\frac16(1-1/n)(1-2/n)$. Suku lebih tinggi belum dituliskan.

9. Untuk $0\le j<k\le n$, berlaku $j\le n-1$, jadi $1/n\le1-j/n\le1$. Semuanya positif.

10. $B_4$: $(1/6)(3/4)(1/2)=1/16$. $B_5$: $(1/6)(4/5)(3/5)=2/25$. Yang kedua lebih besar.

11. Untuk $k\le n$, setiap faktor yang lama tidak turun; suku tambahan $k=n+1$ positif. Jumlah keseluruhan meningkat ketat.

12. $S_3=8/3$, $S_4=8/3+1/24=65/24$, $S_5=65/24+1/120=163/60$.

13. Produk $k!$ memiliki $k-1$ faktor setelah faktor 1, masing-masing sekurang-kurangnya 2. Ambil kebalikan bilangan positif.

14. $3-2^{1-4}=3-1/8=23/8=2.875$. Ini memang di atas $65/24$; batas tidak harus tajam.

15. Karena $S_{m+1}=S_m+1/(m+1)!>S_m$ dan juga anggota himpunan.

16. Batas $1/(4\cdot24)=1/96$. Jadi $65/24<e\le65/24+1/96=261/96=87/32$.

17. Batas $1/(5\cdot120)=1/600$. Jadi $163/60<e\le163/60+1/600=1631/600$.

18. Ambil $m=7$. Batas $1/(7\cdot5040)=1/35280<1/10000$.

19. Ambil $m=9$. Batas $1/(9\cdot362880)=1/3265920<10^{-6}$.

20. $65/24-625/256=(2080-1875)/768=205/768$. Batas $S_2/8=5/16=240/768$, lebih besar.

21. Ruas kiri $1-(3/4)(2/3)=1/2$. Ruas kanan $1/4+1/3=7/12$, sehingga benar.

22. Ruas kiri $1-2\cdot2=-3$ dan kanan -2, jadi contoh ini masih memenuhi. Namun ambil $u_1=-1,u_2=1/2$: kiri $1-2(1/2)=0$, kanan $-1/2$, sehingga gagal. Satu contoh berhasil bukan jaminan umum.

23. Syarat $5/(2n)\le0.01$ memberi $n\ge250$. Ketaksamaan awal ketat, maka $n=250$ sudah cukup.

24. $5/(2n)\le10^{-5}$ memberi $n\ge250000$. Ini jaminan, bukan jumlah langkah minimal.

25. Kasus $r=1$ memberi satu nilai. Untuk $r$ lain perlu batas jumlah parsial dan pembenaran hubungan dengan pangkat real; yang terbukti untuk satu argumen tidak otomatis berlaku bagi semua argumen.

26. $3^4=81<256=4^4$. Tidak membantah; dominasi berarti pertidaksamaan akhirnya berlaku pada semua masukan cukup besar, bukan pada setiap masukan positif.

27. $s=3,t=2$. $C=2^3/(2^3\cdot3!)=1/6$. Jadi $3^n/n^2\ge n/6$ untuk $n\ge6$.

28. Cukup $n>60$, serta $n\ge6$. Ambil $n\ge61$.

29. $C=(2-1)/(2\cdot1!)=1/2$, jadi $2^n\ge n/2$ untuk $n\ge2$. Bernoulli memberi $2^n\ge1+n$, batas lebih kuat dalam kasus ini.

30. Empat faktor pembilang masing-masing $\ge n/2$. Bagi hasil kali $(n/2)^4$ dengan $4!=24$; diperoleh $n^4/384$.

31. $s=2,t=1/2$. $C=(1/4)/(4\cdot2)=1/32$. Perlu $n>160$ dan $n\ge4$; ambil $n\ge161$.

32. $C=(2-1)^3/(2^5\cdot3!)=1/192$. Jadi $2^x/x^2\ge n/192$.

33. Jika $x\ge385$, maka $n\ge385>384$. Batas $n/192>2$.

34. Ambil $d=3$. Untuk $x\ge1$, $x^{7/3}\le x^3$. Hasil untuk $d=3$ memberi dominasi yang diinginkan.

35. $d=5,C=2+3+9=14$. Jadi $|P(x)|\le14x^5$.

36. $1^x=1$, sedangkan $x^{1/2}>1$ ketika $x>1$; bahkan akar itu tumbuh tanpa batas.

37. Tulis $x^2/3^x$. Karena $3^x/x^2$ melebihi setiap batas positif untuk $x$ cukup besar, kebalikannya menjadi lebih kecil dari toleransi tersebut.

38. Ambil $y=\log_2 x$. Maka $x^{1/4}=(2^{1/4})^y$ dengan basis lebih dari 1, yang mendominasi $y$. Saat $x$ cukup besar, $y$ juga cukup besar.

39. Tidak. $x^0=1$ sementara $\log_3 x$ melebihi 1 jika $x>3$ dan tak terbatas.

40. Untuk $x>1$, $\log_{1/5}x<0$ dan magnitudonya $\log_5x$. Substitusi $y=\log_5x$ memberi $\sqrt x=(\sqrt5)^y$, yang mendominasi $y$.

41. Perhitungan di satu titik hanya membuktikan ketaksamaan di titik itu. Dominasi menyatakan untuk setiap pengali $K>0$ ada ambang setelah mana $2^x>Kx^4$ berlaku bagi seluruh masukan real besar.

42. Ambil $y=\log_7 x$, sehingga hasil bagi $y/7^y$. Hasil dominasi memberi $7^y>100y$ bila $y$ cukup besar; balik dan gunakan bahwa $y$ bertambah bersama $x$.

## 12. Evaluasi mandiri

Tunjukkan batas yang dipakai dan semua syaratnya. Untuk soal pendekatan, bedakan nilai eksak dari angka desimal. Untuk soal dominasi, tulis ambang yang menjamin pertidaksamaan pada semua masukan setelah ambang tersebut.

1. Persediaan awal 96, laju nominal 50%, satu interval. Hitung pertambahan sederhana dan majemuk tiga langkah secara eksak.

2. Untuk $n=6$, tuliskan tiga suku pertama $B_n$, dan buktikan suku dengan $k=2$ berada di bawah $1/2!$.

3. Buktikan $B_n$ selalu di bawah 3 menggunakan ekspansi binomial dan perbandingan faktorial.

4. Hitung interval yang memuat $e$ menggunakan $S_7$ dan batas sisa $1/(7\cdot7!)$.

5. Buktikan ketaksamaan $1-\prod_{j=1}^{k}(1-u_j)\le\sum_{j=1}^{k}u_j$ dan sebutkan syarat.

6. Beri ambang $n$ yang menjamin $e-B_n<0.0002$ berdasarkan batas kasar.

7. Untuk $a=3,d=4$, buktikan batas $3^n/n^4\ge n/120$ ketika $n\ge10$, lalu berikan ambang cukup untuk $3^n>9n^4$.

8. Perluas hasil evaluasi 7 ke real $x$, dan beri ambang yang cukup agar $3^x>9x^4$.

9. Buktikan magnitudo $P(x)=4-2x+3x^6$ akhirnya lebih kecil daripada $1.01^x$.

10. Buktikan $(\log_{10}x)/x^{1/5}$ menjadi kurang dari toleransi positif $\varepsilon$ pada masukan besar, tanpa turunan, dan jelaskan mengapa $p=0$ tidak berlaku.

## 13. Pembahasan evaluasi dan audit sumber

1. Sederhana $96(1+1/2)=144$. Majemuk $96(7/6)^3=1372/9\approx152.4444$. Perhatikan faktor tiap langkah $1+1/6$.

2. Tiga suku pertama: $1,1,(1/2)(1-1/6)=5/12$. Karena $5/6<1$, suku tersebut $<1/2$.

3. Setiap faktor produk $(1-j/n)$ tidak melebihi 1 dan nonnegatif, jadi $B_n\le S_n$. Untuk $k\ge1$, $k!\ge2^{k-1}$. Akibatnya $S_n\le3-2^{1-n}<3$.

4. $S_7=S_6+1/5040=(13699+1)/5040=13700/5040$. Batas sisa $1/35280$. Jadi $13700/5040<e\le95901/35280$.

5. Syarat $0\le u_j\le1$. Basis $k=1$ persis sama. Untuk langkah induksi, tulis $A$ sebagai hasil kali $k-1$ faktor sehingga $0\le A\le1$. Selisih baru $1-A+Au_k\le1-A+u_k$. Gunakan hipotesis induksi.

6. Perlu $5/(2n)\le0.0002=1/5000$, jadi $n\ge12500$. Ini cukup, tidak menyatakan minimum.

7. Pilih $s=5,t=2$. Batas satu suku memberi $3^n\ge2^5(n/2)^5/5!=n^5/120$. Setelah dibagi $n^4$, hasil yang diminta. Untuk pertidaksamaan ketat, ambil $n>1080$, misalnya $n\ge1081$.

8. Untuk $n=\lfloor x\rfloor\ge10$, $3^x\ge3^n$ dan $x^4\le(2n)^4$. Maka hasil bagi sekurang-kurangnya $n/(120\cdot16)=n/1920$. Cukup $n>17280$, misalnya semua $x\ge17281$.

9. Pada $x\ge1$, $|P(x)|\le9x^6$. Basis $1.01>1$ sehingga dominasi pangkat $d=6$ menjamin $1.01^x/x^6>9$ untuk seluruh $x$ cukup besar. Gabungkan ketaksamaan.

10. Masukkan $y=\log_{10}x$, sehingga hasil bagi $y/(10^{1/5})^y$. Basis $10^{1/5}>1$, sehingga eksponensial tersebut melampaui $(1/\varepsilon)y$ untuk semua $y$ cukup besar. Balik ketaksamaan dan gunakan $x=10^y$. Untuk $p=0$, hasil bagi adalah logaritma itu sendiri dan tumbuh tanpa batas.

### Audit cakupan dan sumber

- **PC06.07:** Bagian 1–4 mencakup pertumbuhan sederhana dan majemuk, barisan $(1+1/n)^n$, teorema binomial, kenaikan barisan majemuk, jumlah faktorial parsial, supremum berbatas, estimasi sisa, ketaksamaan hasil kali berhingga, dan pembuktian khusus kedua pendekatan mendekati bilangan yang sama.
- **PC06.08:** Bagian 5–8 mencakup arti dominasi, pembuktian satu suku binomial dan ambang eksplisit, perluasan ke masukan real dengan lantai, pangkat positif real, magnitudo polinomial, basis satu dan basis kurang dari satu, arah pertumbuhan, dan perbandingan logaritma dengan pangkat menggunakan invers.
- **Bukti sumber:** R3, Gardner Pendahuluan 2 hlm. 18–29 (PDF Library 25–36), Thompson Bab XIV hlm. 150–156 (PDF 157–163), serta R4 Bab 3 hlm. 42–45 (PDF 61–64) dibaca ulang. R7 VI §§2–3 hlm. 289–310 telah diaudit penuh melalui OCR oleh tim pada fase pemetaan. R4 mendasari kelas fungsi dan operasi, bukan sumber klaim pembuktian dominasi binomial tersebut. Ketaksamaan eksplisit dan bukti pertumbuhan pada bab ini merupakan konstruksi orisinal.
- 42 latihan dan 10 evaluasi memiliki pembahasan terpisah. Teori umum limit barisan/deret, pembuktian rumus eksponensial deret untuk argumen real sembarang, serta pendekatan kontinu laju umum tetap terbuka di PC10 dan Kalkulus. Tidak ada penggunaan turunan.
