# Bab 7.1 A — Fungsi pembangkit dan aljabar deret formal

Pencacahan Bab 6 menghasilkan angka untuk ukuran tertentu. Sekarang kita ingin menyimpan seluruh urutan jawaban dalam satu objek aljabar. Misalnya jika $a_n$ adalah jumlah konfigurasi dengan ukuran $n$, kita tempatkan $a_n$ sebagai koefisien dari $x^n$.

Ini memungkinkan penjumlahan, pergeseran, perkalian, dan pembagian formal memecahkan masalah pencacahan yang tampak tidak berhubungan. Objek tersebut bisa digunakan bahkan jika deretnya tidak konvergen sebagai fungsi numerik.

**Prasyarat:** pencacahan, deret geometri, polinom, pecahan parsial dan rekurensi dasar. Deret pangkat analitik telah dibahas di Kalkulus II. Bab ini tidak mengulang teori kalkulus tersebut, melainkan membangun makna **formal**, yaitu operasi yang dikerjakan pada barisan koefisien.

## RDI07.01 — Deret pembangkit formal dan aljabar koefisien

### Membawa seluruh urutan angka ke satu simbol

Istilah *generating function* berarti fungsi pembangkit. Kata *generate* berasal dari Latin *generare*, menghasilkan. Ia dipakai karena koefisiennya menghasilkan daftar angka yang kita inginkan.

Diberi barisan $a_0,a_1,a_2,\ldots$, fungsi pembangkit biasa (ordinary generating function, OGF) adalah

```math
A(x)=\sum_{n\ge0}a_nx^n.
```

Contoh barisan $2,5,0,3,0,\ldots$ dengan semua koefisien setelah indeks 3 nol mempunyai OGF

```math
A(x)=2+5x+3x^3.
```

Kita gunakan simbol $[x^n]A(x)$ untuk mengambil koefisien pangkat n. Untuk contoh tadi:

```math
[x^0]A=2,\quad [x^1]A=5,\quad
[x^2]A=0,\quad [x^3]A=3.
```

Jika pangkat indeks negatif, kita tetapkan koefisien nol. Ini konvensi deret formal berpangkat nonnegatif, bukan definisi bagi deret Laurent yang dapat mempunyai pangkat negatif.

Perhatikan: $[x^n]A$ menghasilkan sebuah angka, bukan suku $a_nx^n$. Kita tidak boleh meninggalkan faktor $x^n$ sesudah mengambil koefisien.

OGF berbeda dengan fungsi pembangkit eksponensial $\sum a_nx^n/n!$. Di sini seluruh materi memakai OGF; pembangkit eksponensial tidak otomatis mengikuti rumus pencacahan yang sama.

### Makna formal tidak membutuhkan nilai numerik x

Sebuah deret formal $A(x)$ dapat dipandang sebagai barisan tak hingga $(a_0,a_1,\ldots)$. Huruf x menyimpan informasi posisi koefisien. Dua deret sama jika dan hanya jika seluruh koefisien bersesuaian sama.

Ambil

```math
F(x)=\sum_{n\ge0}n!x^n.
```

Jika $x\ne0$ bilangan nyata atau kompleks, rasio nilai mutlak dua suku berturut-turut adalah $(n+1)|x|$, yang akhirnya melebihi 2. Suku-sukunya tidak menuju nol, sehingga deret tidak konvergen secara numerik kecuali $x=0$.

Meskipun demikian, kita dapat membaca $[x^5]F=120$, atau menghitung koefisien produk F dengan polinom, tanpa mengevaluasi $x$.

Untuk membedakan objek formal dan fungsi angka, bandingkan F dengan

```math
G(x)=1+\sum_{n\ge1}2n!\,x^n.
```

Keduanya hanya konvergen di $x=0$ dan nilai numerik di sana sama, yaitu 1. Akan tetapi deret formal berbeda karena koefisien $x^1$ pada F dan G adalah 1 dan 2.

Catatan sumber K6 p643: contoh F pembangkit $n!$ dan H pembangkit $n\cdot n!$ dinyatakan mempunyai fungsi numerik parsial yang sama. Sebenarnya $F(0)=1$, sedangkan $H(0)=0$. Keduanya mempunyai domain konvergensi yang sama, tetapi nilainya berbeda; contoh baru F,G di atas memang mempunyai domain dan nilai numerik sama serta koefisien formal berbeda.

Dengan demikian, aljabar formal tidak bergantung pada satu fungsi numerik yang didefinisikan oleh nilai x. Ia bekerja langsung dengan data koefisien.

### Operasi tambah, kali skalar dan pergeseran

Jika $A=\sum a_nx^n$ dan $B=\sum b_nx^n$,

```math
[x^n](A+B)=a_n+b_n,\qquad
[x^n](cA)=ca_n.
```

Penjumlahan maupun kali skalar bekerja per posisi. Tidak ada penjumlahan tak hingga untuk menentukan satu koefisien.

Pergeseran dengan $x^k$ untuk $k\ge0$ memberi

```math
[x^n](x^kA)=
\begin{cases}
a_{n-k},& n\ge k,\\
0,& n<k.
\end{cases}
```

Contoh $A=3+4x+5x^2$; $x^2A=3x^2+4x^3+5x^4$. Dua koefisien nol dimasukkan di awal.

Sebaliknya menghapus koefisien awal dan menggeser kiri:

```math
\frac{A-a_0}{x}=\sum_{n\ge0}a_{n+1}x^n.
```

Pembagian ini didefinisikan karena pembilang memiliki koefisien konstanta nol. Huruf x sendiri tidak mempunyai invers dalam deret formal berpangkat nonnegatif. Jangan menulis $A/x$ sebagai deret formal biasa bila $a_0\ne0$.

Lebih umum, untuk menghapus k koefisien pertama, kurangi polinom $\sum_{j=0}^{k-1}a_jx^j$, lalu geser dengan $x^{-k}$ sebagai notasi pemindahan indeks yang sah. Hasilnya tetap memiliki pangkat nonnegatif.

### Seri geometri sebagai identitas formal

Definisikan $J=1+x+x^2+\cdots$. Pada setiap indeks positif k, kontribusi dari J dan xJ saling membatalkan; hanya konstanta 1 tersisa.

```math
(1-x)J=1,\qquad J=\frac{1}{1-x}.
```

Di sini pembagian berarti invers perkalian formal. Ia tidak membutuhkan $|x|<1$. Jika kita mengubah pernyataan menjadi evaluasi fungsi numerik, barulah batas konvergensi diperlukan.

Menggunakan $r$ sebagai konstanta, identitas umum

```math
\frac1{1-rx}=\sum_{n\ge0}r^nx^n
```

dibuktikan koefisien demi koefisien. Sebagai contoh $[x^4](1-3x)^{-1}=3^4=81$.

Fungsi pembangkit yang sering dipakai:

| Barisan koefisien | OGF |
|---|---|
| Semua 1 mulai indeks 0 | $(1-x)^{-1}$ |
| Semua 1 mulai indeks k | $x^k(1-x)^{-1}$ |
| $1,0,1,0,\ldots$ | $(1-x^2)^{-1}$ |
| $0,1,0,1,\ldots$ | $x(1-x^2)^{-1}$ |
| $0,0,1,1,1,\ldots$ | $x^2(1-x)^{-1}$ |
| $1,2,3,4,\ldots$ | $(1-x)^{-2}$ |
| $1,4,9,16,\ldots$ | $(1+x)(1-x)^{-3}$ |
| $1,1,\frac12,\frac16,\ldots$ | $\sum x^n/n!$ (formal exponential) |

Dua rumus pembangkit untuk barisan linear dan kuadrat akan diturunkan dengan operasi koefisien pada unit berikutnya. Yang terakhir merupakan definisi formal eksponensial, bukan keharusan mengevaluasi nilai numeriknya.

### Mengapa disebut gelanggang formal?

Gelanggang (*ring*) adalah struktur aljabar dengan operasi jumlah dan kali yang mematuhi sifat tertentu. Jika koefisien diambil dari gelanggang komutatif $R$ dengan satuan 1, kumpulan deret formal ditulis $R[[x]]$.

Kita definisikan perkalian dari koefisiennya:

```math
[x^n](AB)=\sum_{i=0}^n a_ib_{n-i}.
```

Jumlah penentu koefisien ini selalu berhingga. Sifat asosiatif dapat diperiksa:

```math
[x^n]((AB)C)=
\sum_{\substack{i,j,k\ge0\\i+j+k=n}}a_ib_jc_k
=[x^n](A(BC)).
```

Ada jumlah berhingga triple pada indeks n, sehingga pergantian urutan penjumlahan aman. Komutativitas mengikuti sifat $a_i b_j=b_j a_i$ dalam R. Distributivitas mengikuti distributivitas koefisien. Satuan adalah deret $(1,0,0,\ldots)$; nol adalah deret semua 0.

Catatan sumber K6 p644: penjumlahan posisi pertama dicetak $g_0+h+0$, yang semestinya $g_0+h_0$. Pada perkalian, konstanta tercetak $g_0+h_0$, yang semestinya $g_0h_0$. Rumus konvolusi umum pada sumber dan definisi koefisien membenarkan perbaikan ini.

### Kapan sebuah deret memiliki invers?

Misalkan $A=\sum a_nx^n$ dan kita mencari $B=\sum b_nx^n$ sehingga $AB=1$. Pada indeks nol,

```math
a_0b_0=1.
```

Jadi perlu $a_0$ mempunyai invers dalam R; unsur yang memiliki invers perkalian disebut **unit**.

Andaikan $a_0$ unit. Pilih $b_0=a_0^{-1}$. Untuk indeks $n\ge1$, koefisien produk harus nol. Karena

```math
a_0b_n+\sum_{i=1}^n a_i b_{n-i}=0,
```

kita dapat mendefinisikan secara rekursif

```math
b_n=-a_0^{-1}\sum_{i=1}^n a_i b_{n-i}.
```

Semua ruas kanan hanya bergantung pada koefisien B dengan indeks lebih kecil. Jadi semua $b_n$ ada dan ditentukan unik; definisi memastikan $AB=1$ pada setiap koefisien.

Teorema: dalam $R[[x]]$, deret A invertibel jika dan hanya jika $a_0$ unit dalam R. Di lapangan (field) seperti bilangan rasional, nyata, atau kompleks, semua unsur nonnol memiliki invers, sehingga syarat menjadi $a_0\ne0$.

Perbaikan generalitas K6 p646: 'konstanta nonnol' cukup di lapangan, bukan di setiap gelanggang komutatif yang dibolehkan pada catatan kaki p645. Misalnya $2+x$ tidak punya invers di $\mathbb{Z}[[x]]$, karena $2b_0=1$ mustahil dalam bilangan bulat. Tetapi ia memiliki invers di $\mathbb{Q}[[x]]$.

Contoh A=1−2x+x². Koefisien invers dimulai $b_0=1$, $b_1=2$, $b_2=2b_1-b_0=3$, $b_3=2b_2-b_1=4$. Rumusnya $b_n=n+1$ (induksi). Maka $(1-2x+x^2)^{-1}=(1-x)^{-2}$.

### Identitas formal pada deret divergen

Untuk F yang berkoefisien $n!$, kita memperoleh

```math
\frac{F-1}{x}=\sum_{n\ge0}(n+1)!x^n.
```

Definisikan $H=\sum_{n\ge0}n\,n!x^n$. Karena $(n+1)!-n!=n\,n!$, berlaku

```math
H=\frac{F-1}{x}-F.
```

Aljabar formal memberi $(1-x)F=1+xH$, atau $F=(1+xH)/(1-x)$.

Karena perkalian dengan $(1-x)^{-1}$ menjumlahkan koefisien hingga indeks yang dipilih (pembuktian pada 07.02), maka

```math
n!=1+\sum_{i=1}^n(i-1)(i-1)!.
```

Identitas yang telah kita buktikan secara kombinatorial pada Bab 6 muncul lagi melalui operasi formal. Tidak ada evaluasi F untuk $x\ne0$.

## RDI07.02 — Produk, konvolusi dan pencacahan komposisi

### Konvolusi koefisien

Kata konvolusi (*convolution*) berasal dari Latin *convolvere*, menggulung bersama. Dalam konteks barisan, ia menggabungkan kontribusi dari dua indeks yang jumlahnya ditetapkan.

Jika

```math
A=\sum_{i\ge0}a_ix^i,\quad
B=\sum_{j\ge0}b_jx^j,
```

maka

```math
c_n=[x^n](AB)=\sum_{i=0}^n a_ib_{n-i}.
```

Bukti langsung: hasil kali monomial $a_ix^i$ dan $b_jx^j$ memiliki pangkat $i+j$. Hanya pasangan dengan $i+j=n$ menyumbang ke koefisien n. Karena i,j nonnegatif, pasangan tersebut berhingga.

Misal A=1+2x+x² dan B=3+x². Maka koefisien sampai pangkat 4:

| Pangkat n | Kontribusi | Hasil |
|---:|---|---:|
| 0 | $1\cdot3$ | 3 |
| 1 | $2\cdot3+1\cdot0$ | 6 |
| 2 | $1\cdot3+2\cdot0+1\cdot1$ | 4 |
| 3 | $2\cdot1$ | 2 |
| 4 | $1\cdot1$ | 1 |

Produk $3+6x+4x^2+2x^3+x^4$.

Konvolusi bukan perkalian tiap posisi $a_nb_n$. Sebagai contoh x dan x sama-sama mempunyai koefisien indeks 1 sama dengan 1; perkalian formal keduanya memberi $x^2$, bukan x.

### Prinsip konvolusi pencacahan

Misalkan $a_i$ jumlah objek tipe A berukuran i, dan $b_j$ jumlah objek tipe B berukuran j. Satu objek gabungan adalah pasangan $(u,v)$ dengan $u$ dari A dan v dari B, berukuran total $i+j$.

Pada ukuran total n, partisi pasangan menurut ukuran i pada komponen pertama. Tiap grup berisi $a_i b_{n-i}$ pasangan. Jumlah seluruh pasangan memberi konvolusi.

Cara ini memerlukan bijeksi antara objek gabungan dan pasangan komponen yang sah. Jika dua representasi pasangan menghasilkan objek sama, atau ada pembatas silang yang membuat pasangan komponen tidak boleh dipilih bebas, konvolusi mentah tidak berlaku.

Contoh: pilih jumlah kelereng merah dan biru, masing-masing jumlah bebas dan kelereng sewarna tidak dibedakan. Untuk setiap jumlah t merah, satu pilihan; OGF merah $1/(1-x)$; biru sama. Produk $(1-x)^{-2}$. Koefisien n adalah $n+1$, sesuai semua solusi $r+b=n$.

Jika kita menaruh $c$ jenis identik per jenis, jumlah komposisi dengan n objek adalah

```math
[x^n](1-x)^{-c}=\binom{n+c-1}{c-1},
\qquad c\ge1.
```

Ini bukti fungsi pembangkit terhadap stars-and-bars, bukan definisi baru yang mengganti bukti lama.

### Urutan tambahan dan batas total

Jika $S_n=\sum_{i=0}^n a_i$, OGF jumlah kumulatif

```math
S(x)=\frac{A(x)}{1-x},
```

karena konvolusi dengan barisan semua 1 memberi $[x^n]S=\sum_{i=0}^n a_i$.

Untuk barisan selisih $d_n=a_n-a_{n-1}$, dengan $a_{-1}=0$, OGF adalah $(1-x)A(x)$. Perkalian dan pembagian dengan 1−x memberikan hubungan antara selisih dan kumulasi.

Contoh: barisan $a_n=n+1$ memiliki OGF $(1-x)^{-2}$ karena $a_n$ adalah kumulasi 1. Kumulasi $a_n$ menghasilkan $(1-x)^{-3}$ dengan koefisien $\binom{n+2}{2}$.

Ini menerangkan dari mana rumus jumlah segitiga muncul tanpa perlu menghitung setiap suku.

### Diferensiasi formal dan pangkat kuadrat

Kita definisikan

```math
A'(x)=\sum_{n\ge1}na_nx^{n-1}.
```

Ini operasi koefisien, bukan limit numerik. Aturan linear dan produk dapat dibuktikan langsung melalui konvolusi. Untuk produk, pangkat n berasal dari i+j=n sehingga faktor turunan $n=i+j$ dapat dipisahkan menjadi kontribusi dua turunan.

Operator $x\,d/dx$ mengalikan koefisien indeks n dengan n. Dari geometri J, diperoleh

```math
xJ'=\sum_{n\ge0}nx^n=\frac{x}{(1-x)^2}.
```

Terapkan kembali:

```math
x\frac{d}{dx}\left(\frac{x}{(1-x)^2}\right)
=\frac{x(1+x)}{(1-x)^3}
=\sum_{n\ge0}n^2x^n.
```

Pembuktian turunan invers secara formal: jika $J(1-x)=1$, gunakan aturan produk $J'(1-x)-J=0$ sehingga $J'=J/(1-x)=(1-x)^{-2}$. Jadi tidak ada ketergantungan pada konvergensi.

Dengan membagi $\sum n^2x^n$ oleh $1-x$, koefisiennya menjadi jumlah kuadrat hingga n:

```math
[x^n]\frac{x(1+x)}{(1-x)^4}
=\binom{n+2}{3}+\binom{n+1}{3}
=\frac{n(n+1)(2n+1)}6.
```

Gunakan konvensi kombinasi nol saat indeks bawah melampaui indeks atas, termasuk n=0.

Ini bukan pengulangan pembuktian kalkulus. Yang baru adalah menerjemahkan operasi jumlah kumulatif dan pengali indeks ke operasi series formal.

### Derivatif analitik sebagai metode tambahan

Jika suatu fungsi rasional memiliki penyebut tidak nol di sekitar 0, ia analitik di suatu lingkungan 0. Koefisien pada ekspansi Taylor di 0 sama dengan $f^{(n)}(0)/n!$; hubungan tersebut sudah dibuktikan di Kalkulus II.

Contoh untuk bilangan bulat $c\ge1$,

```math
\frac{d^n}{dx^n}(1-x)^{-c}
=c(c+1)\cdots(c+n-1)(1-x)^{-c-n}.
```

Mengevaluasi di 0 dan membagi $n!$ memberi $\binom{n+c-1}{n}$.

K6 p632, Theorem 15.2.1, menulis persamaan Maclaurin tanpa menyertakan syarat analitik atau kondisi remainder. Kita membatasi penerapannya ke fungsi analitik yang memang direpresentasikan oleh deret Taylor. Kelancaran $C^\infty$ saja tidak cukup (contoh fungsi datar pada Kalkulus II).

Operasi derivatif formal masih sah untuk deret divergen. Tetapi mengevaluasi turunan sebuah fungsi numerik hasil penjumlahan deret memerlukan analitik dan konvergensi yang sesuai. Jangan campur dua makna ini.

## RDI07.03 — Pembatasan pilihan dan ekstraksi koefisien

### Menyusun faktor dari syarat masing-masing kategori

Salah satu kekuatan fungsi pembangkit adalah dapat dibangun dari pembatas yang berbeda.

Untuk kategori objek identik yang jumlahnya diizinkan:

| Syarat jumlah | OGF |
|---|---|
| Bebas nonnegatif | $(1-x)^{-1}$ |
| Minimal l | $x^l(1-x)^{-1}$ |
| Antara l dan u | $x^l+\cdots+x^u$ |
| Kelipatan d, d positif | $(1-x^d)^{-1}$ |
| Residunya r modulo d, $0\le r<d$ | $x^r(1-x^d)^{-1}$ |
| Tepat salah satu dari p atau q, $p\ne q$ | $x^p+x^q$ |

Semua koefisien di tabel itu 0 atau 1 karena untuk setiap jumlah sah ada satu cara (objek identik dalam kategori tersebut).

Jika tiap pilihan berdimensi dua, misalnya jumlah unit dan biaya, satu peubah saja mungkin tidak cukup. Kita dapat memakai dua peubah, $x$ menandai jumlah dan $y$ menandai biaya, lalu mengambil koefisien $x^ny^m$. Setiap koefisien tetap memiliki jumlah kontribusi berhingga untuk model dengan pilihan berhingga per ukuran.

### Contoh faktor dengan pembatas gabungan

Gudang mempunyai tiga jenis benda identik per jenis:

- A harus berjumlah ganjil, minimum 1.
- B paling banyak 2.
- C paling sedikit 2.

OGF untuk jumlah semua benda

```math
G(x)=\frac{x}{1-x^2}(1+x+x^2)\frac{x^2}{1-x}.
```

Kita ingin koefisien pangkat 6. Keluarkan faktor $x^3$, lalu cari $[x^3]$ dari $(1+x+x^2)/((1-x^2)(1-x))$.

Komponen A setelah satu benda wajib dapat bertambah sebanyak 0 atau 2 (tidak lebih dari sisa tiga). Komponen B 0,1,2; komponen C mengambil sisa. Jika tambahan A nol, B mempunyai tiga pilihan yang sah. Jika tambahan A dua, B 0 atau 1. Total 5.

Daftar jumlah asli adalah $(1,0,5),(1,1,4),(1,2,3),(3,0,3),(3,1,2)$. Ini memverifikasi koefisien.

### Ukuran berupa nilai, bukan jumlah objek

Misalkan terdapat keping bernilai 1, 3, 4; setiap jenis bisa dipilih sebanyak mungkin. Kita ingin menghitung banyak cara membentuk nilai total n tanpa memperhatikan urutan keping.

Untuk jenis nilai d, mengambil k keping menyumbang bobot $x^{dk}$. Maka

```math
F(x)=\frac{1}{(1-x)(1-x^3)(1-x^4)}.
```

Untuk total 6, pilih jumlah keping 4 bernilai 0 atau 1. Bila 0, banyak keping 3 bisa 0,1,2, yang menentukan keping 1. Bila 1, hanya nol keping 3 mungkin, dan dua keping 1. Total 4.

Jika urutan keping bermakna berbeda, fungsi pembangkit di atas tidak menghitung masalah yang sama. Satu rincian tentang definisi hasil dapat mengubah seluruh perhitungan.

### Gabungan komponen yang masing-masing memiliki beberapa cara

Satu komponen merupakan string terurut atas 3 simbol, panjang minimal 2. Koefisien ukuran n adalah $3^n$ untuk $n\ge2$ (dan 0 jika kurang). OGF

```math
\sum_{n\ge2}3^nx^n=\frac{9x^2}{1-3x}.
```

Gabungkan dengan satu komponen independen berupa tag opsional yang berukuran satu jika hadir dan nol jika tidak. OGF tag $1+x$.

Produk $9x^2(1+x)/(1-3x)$. Untuk ukuran total 4: string panjang 4 tanpa tag (81 cara) atau panjang 3 dengan tag (27 cara). Jumlah 108.

Kita tidak bisa memakai $x^2/(1-x)$ untuk string hanya karena panjangnya minimal 2. Tiap panjang memiliki lebih dari satu string yang berbeda.

### Campuran batas yang ternyata menyederhana

Misalkan jenis A boleh berjumlah kelipatan 3; jenis B boleh 0,1,2; jenis C tidak dibatasi. Ketiganya identik per jenis dan tidak ada syarat silang.

```math
F(x)=\frac{1}{1-x^3}(1+x+x^2)\frac1{1-x}.
```

Karena $(1-x)(1+x+x^2)=1-x^3$, kita memperoleh

```math
F(x)=\frac1{(1-x)^2}.
```

Pembatalan sah secara formal karena semua penyebut memiliki konstanta 1, yaitu unit. Koefisien n adalah $n+1$.

Kita bahkan dapat menemukan bijeksi sederhana: jumlah A kelipatan 3 dan jumlah B residu 0–2 bersama-sama mewakili satu bilangan bulat nonnegatif q secara unik melalui pembagian q=3a+b. Jumlah C memberi komponen kedua. Jadi hasil ternyata sama dengan banyak pasangan nonnegatif yang jumlahnya n. Aljabar pembangkit dapat mengungkap struktur bijeksi yang tidak terlihat pada awalnya.

### Pilihan subset dan koefisien multipeubah

Jika setiap objek berlabel $i$ boleh dipilih sekali atau tidak, faktor $1+x^{w_i}$ mencatat dua pilihan dengan bobot $w_i$. Produk atas semua objek memberi distribusi jumlah bobot subset.

Contoh tiga objek berbeda dengan bobot 1,2,2. OGF

```math
(1+x)(1+x^2)^2
=1+x+2x^2+2x^3+x^4+x^5.
```

Koefisien 2 pada pangkat 2 menunjukkan ada dua subset berbeda yang totalnya 2 (masing-masing objek bobot dua sendiri). Objek berbobot sama masih berbeda identitas.

Jika kita ingin jumlah subset tepat k objek sekaligus total bobot m, gunakan $y$ untuk kardinalitas:

```math
\prod_i(1+yx^{w_i}).
```

Koefisien $[x^my^k]$ memberi jumlah yang diinginkan. Ini digunakan untuk memisahkan dua ukuran yang sebelumnya tercampur.

### Ekstraksi koefisien praktis secara analitik atau formal

Ada beberapa cara menghitung satu koefisien:

- Ekspansi hingga pangkat yang diperlukan, karena semua pangkat nonnegatif; suku lebih tinggi tidak berkontribusi.
- Konvolusi berbatas jika faktor memiliki bentuk sederhana.
- Identitas rasional yang menyederhanakan produk.
- Pecahan parsial untuk fungsi rasional yang lebih umum (unit berikut).

Misalnya $G=x^2(1+x)/(1-x)^3$. Untuk $n\ge2$,

```math
[x^n]G=\binom n2+\binom{n-1}2,
```

dengan konvensi nol untuk suku yang belum ada. Untuk $n<2$ jawabannya nol, karena ada faktor $x^2$.

Kita dapat menggunakan ekspansi terpotong sampai n tanpa mengevaluasi deret. Dalam masalah pencacahan, semua koefisien yang lebih tinggi tidak relevan untuk target pangkat n.

## RDI07.04 — Fungsi rasional, pecahan parsial dan pole berulang

### Fungsi rasional sebagai deret formal

Fungsi rasional adalah hasil bagi polinom $P(x)/Q(x)$. Jika koefisien berada di suatu lapangan dan $Q(0)\ne0$, penyebut mempunyai invers formal dan pecahan itu menentukan OGF unik.

Kita telah belajar aljabar pecahan parsial di Precalculus dan integralnya di Kalkulus II. Di sini kegunaannya berbeda: pecahkan fungsi pembangkit rasional agar setiap bagian memiliki koefisien yang mampu dihitung langsung dari indeks n.

Jika derajat P setidaknya derajat Q, gunakan pembagian polinom:

```math
\frac{P}{Q}=S+\frac{R}{Q},\qquad \deg R<\deg Q.
```

Bagian polinom S menyumbang hanya sejumlah koefisien awal yang berhingga, tidak boleh diabaikan untuk indeks kecil.

Jika $Q(0)=0$ tetapi P mempunyai faktor x yang sama, pertama sederhanakan. Contoh $x/(x(1-x))$ dapat direduksi menjadi $(1-x)^{-1}$ pada interpretasi formal pecahan yang telah disederhanakan; x tidak invertibel di gelanggang deret formal biasa. Jika setelah penyederhanaan penyebut masih memiliki faktor x, ekspansi dapat mengandung pangkat negatif dan tidak merupakan OGF biasa.

### Faktor linier berbeda

Misalkan penyebut mempunyai akar nonnol yang berbeda, dan setelah normalisasi konstanta dapat ditulis

```math
Q(x)=q_0\prod_{j=1}^d(1-\alpha_j x),
\qquad \alpha_j\ne0,\quad q_0\ne0.
```

Setelah memasukkan konstanta ke pembilang, pecahan proper mempunyai dekomposisi

```math
\frac{P(x)}{\prod_{j=1}^d(1-\alpha_jx)}
=\sum_{j=1}^d\frac{c_j}{1-\alpha_jx}.
```

Mengapa koefisien $c_j$ ada dan unik? Kalikan kedua ruas dengan penyebut. Kita membutuhkan identitas polinom derajat paling besar d−1:

```math
P(x)=\sum_jc_j\prod_{i\ne j}(1-\alpha_i x).
```

Masukkan $x=1/\alpha_j$; semua suku selain j menghilang, sehingga

```math
c_j=\frac{P(1/\alpha_j)}
{\prod_{i\ne j}(1-\alpha_i/\alpha_j)}.
```

Penyebut tidak nol karena faktor berbeda. Setelah memilih c_j menurut formula, selisih kedua ruas polinom berderajat paling besar d−1 mempunyai d akar berbeda dan karenanya identik nol. Bukti ini sekaligus menunjukkan keunikan.

Koefisien pembangkit langsung:

```math
[x^n]\frac{c_j}{1-\alpha_jx}=c_j\alpha_j^n.
```

Contoh

```math
F(x)=\frac{1+x}{(1-2x)(1+x)}=\frac1{1-2x},
```

setelah membatalkan faktor umum. Koefisien $2^n$. Jika tetap mendekomposisi pecahan sebelum pembatalan, koefisien untuk faktor $1+x$ menjadi nol. Pole yang hilang oleh pembilang tidak menyumbang pada pertumbuhan.

Contoh dengan dua faktor sungguh berbeda:

```math
\frac{1}{(1-2x)(1-3x)}
=\frac{-2}{1-2x}+\frac{3}{1-3x}.
```

Verifikasi setelah menyamakan penyebut: pembilang $-2(1-3x)+3(1-2x)=1$. Maka koefisien n adalah $3^{n+1}-2^{n+1}$.

Untuk n=2, hasil 27−8=19. Konvolusi asli memberi $1\cdot9+2\cdot3+4\cdot1=19$. Dua pendekatan sejalan.

Catatan sumber K6 p636: ketika memfaktorkan $1-x-x^2$ memakai akar $r_1,r_2$, tanda awal harus minus, yakni $1-x-x^2=-(x-r_1)(x-r_2)$ (koefisien $x^2$ negatif). Dekomposisi normalisasi menjadi $(1-\alpha_1x)(1-\alpha_2x)$ dengan $\alpha_1\alpha_2=-1$ benar. Kita pertahankan tanda yang sesuai dengan polinom asli.

### Faktor berulang dan pole

Istilah *pole* (kutub) pada fungsi rasional berarti titik penyebut nol yang tidak dihilangkan oleh faktor pembilang. Dalam pembacaan OGF formal di sekitar nol, pole memberi faktor penyebut dan bentuk eksplisit koefisien; kita tidak melakukan evaluasi di pole.

Misalkan faktor $(1-\alpha x)$ muncul m kali pada penyebut yang telah direduksi. Pecahan parsial untuk faktor tersebut mempunyai bentuk

```math
\frac{c_1}{1-\alpha x}
+\frac{c_2}{(1-\alpha x)^2}
+\cdots+\frac{c_m}{(1-\alpha x)^m}.
```

Kita tidak cukup hanya satu pecahan dengan penyebut berpangkat m. Secara umum perlu semua tingkat. Keberadaan dan keunikan mengikuti teorema dekomposisi pecahan parsial (prasyarat aljabar). Pembuktian dapat dipahami melalui pembagian polinom dan konflik faktor koprima: setiap blok penyebut $(1-\alpha x)^m$ koprima dengan blok lain, dan pembilang derajat kurang dari m dapat diekspansi dalam basis pangkat $(1-\alpha x)$.

Dari identitas stars-and-bars,

```math
[x^n](1-\alpha x)^{-m}
=\binom{n+m-1}{m-1}\alpha^n.
```

Sisipkan y=$\alpha x$ ke deret $(1-y)^{-m}$; setiap monomial $y^n$ berubah menjadi $\alpha^nx^n$. Jadi kontribusi pole berulang adalah eksponensial $\alpha^n$ dikali polinom n berderajat paling tinggi $m-1$.

Contoh

```math
F(x)=\frac{3}{1-2x}+\frac{1}{(1-2x)^2}.
```

Koefisien n adalah $3\cdot2^n+(n+1)2^n=(n+4)2^n$. Untuk n=0, hasil 4. Untuk n=1, hasil 10. Cocok dengan ekspansi masing-masing pecahan.

### Dekomposisi faktor berbeda dan berulang sekaligus

Hitung koefisien $1/((1-x)^2(1-2x))$.

Buat bentuk

```math
\frac{1}{(1-x)^2(1-2x)}
=\frac{A}{1-2x}+\frac{B}{1-x}+\frac{C}{(1-x)^2}.
```

Kalikan dengan penyebut sehingga

```math
1=A(1-x)^2+B(1-x)(1-2x)+C(1-2x).
```

Masukkan $x=1/2$, memperoleh $A=4$. Masukkan x=1, memperoleh C=−1. Masukkan x=0, diperoleh $1=4+B-1$ sehingga B=−2.

Maka

```math
[x^n]F=4\cdot2^n-2-(n+1)=2^{n+2}-n-3.
```

Pada indeks 0, hasil 1; indeks 1 hasil 4; indeks 2 hasil 11. Verifikasi konvolusi: $(1-x)^{-2}$ koefisien 1,2,3,...; $(1-2x)^{-1}$ koefisien 1,2,4,...; koefisien 2 adalah $1\cdot4+2\cdot2+3\cdot1=11$.

Metode substitusi akar hanya menentukan koefisien pecahan dengan pangkat tertinggi dari suatu faktor berulang. Koefisien lain dapat ditemukan dengan membandingkan koefisien atau substitusi nilai aman tambahan.

### Faktor kompleks dan pengurangan pole

Penyebut nyata mungkin berfaktor linier kompleks. Contoh $Q(x)=1+x^2=(1-ix)(1+ix)$. Pecahan $1/(1+x^2)$ memiliki ekspansi formal $\sum_{n\ge0}(-1)^nx^{2n}$. Bila dihitung melalui pecahan linier kompleks, pasangan konjugat menghasilkan koefisien nyata yang sama.

Jangan keliru menafsirkan akar penyebut sebagai basis eksponensial secara langsung: faktor $(1-\alpha x)$ mempunyai akar $1/\alpha$, dan koefisien berperilaku seperti $\alpha^n$. Hubungannya kebalikan.

Jika semua faktor yang tersisa adalah $\alpha_j$, dengan multiplicity m_j, setelah dekomposisi koefisien untuk n cukup besar merupakan jumlah polinom-n kali $\alpha_j^n$, polinom masing-masing berderajat paling besar $m_j-1$. Polinom bagian awal hanya memengaruhi berhingga indeks.

Pernyataan ini akan dipakai pada rekurensi. Sumber K6 p643 menyebut batas pangkat n yang terkait derajat rekurensi d. Untuk rekurensi nonhomogen, penyebut dari gaya pemaksa bisa menambah pole atau multiplicity, sehingga batas yang tepat berasal dari penyebut rasional **setelah** pemaksa dan pembatalan, bukan dari d saja. Bab berikut memberi kontra-contoh eksplisit.

## Latihan bertingkat

Gunakan notasi $[x^n]$ untuk hasil berupa angka koefisien. Baca setiap pecahan sebagai deret formal bila penyebutnya mempunyai konstanta unit.

### Tingkat A — Aljabar formal

**1.** Tentukan empat koefisien awal dari $4-2x+7x^3$.

**2.** Tulis OGF bagi barisan $0,0,0,1,1,1,\ldots$.

**3.** Tulis OGF bagi barisan $2,0,2,0,2,\ldots$.

**4.** Berapa koefisien $x^4$ dalam $(1-4x)^{-1}$?

**5.** Hitung $[x^5](x^3(1-2x)^{-1})$ dan $[x^2](x^3(1-2x)^{-1})$.

**6.** Jika $A(x)=5+3x+2x^2+9x^3$, tulis $(A-5-3x)/x^2$.

**7.** Jelaskan mengapa x tidak mempunyai invers di $\mathbb Q[[x]]$.

**8.** Tunjukkan bahwa $3+x$ tidak invertibel di $\mathbb Z[[x]]$ tetapi invertibel di $\mathbb Q[[x]]$. Hitung tiga koefisien pertama invers rasionalnya.

**9.** Cari empat koefisien pertama invers $1+2x$.

**10.** Cari empat koefisien pertama invers $1-x-x^2$ menggunakan rekursi koefisien.

**11.** Tunjukkan bahwa $\sum_{n\ge0}(2n)!x^n$ divergen pada setiap $x\ne0$ secara numerik, tetapi merupakan deret formal yang sah.

**12.** Jika F berkoefisien n!, berapakah $[x^5]((F-1)/x)$?

**13.** Beri contoh dua deret formal berbeda yang konvergen secara numerik hanya pada 0 dan mempunyai nilai sama di 0.

### Tingkat B — Konvolusi dan operasi koefisien

**14.** Kalikan $A=2+x^2$ dan $B=1+3x$. Tulis hasil.

**15.** Hitung $[x^3](1-2x)^{-1}(1-x)^{-1}$ menggunakan konvolusi.

**16.** Hitung $[x^4](1-x)^{-3}$ menggunakan kombinasi.

**17.** Untuk $A=1+2x+0x^2+4x^3$, berapa $[x^3](A/(1-x))$?

**18.** Jika $A=(1-3x)^{-1}$, hitung koefisien indeks 4 dari $(1-x)A$.

**19.** Turunkan formal $A(x)=3+x^2+4x^3+7x^4$.

**20.** Jika A berkoefisien $a_n=n+1$, tuliskan OGF bagi $n a_n$ dengan operator $x\,d/dx$.

**21.** Hitung $[x^4]x(1+x)/(1-x)^3$ dan jelaskan kaitannya dengan kuadrat.

**22.** Gunakan OGF jumlah kuadrat untuk menghitung $1^2+2^2+\cdots+6^2$.

**23.** Buktikan dengan konvolusi bahwa $[x^n](1+x)^m=\binom mn$ untuk bilangan bulat $m\ge0$.

**24.** Jelaskan kondisi yang diperlukan agar penghitungan fungsi pembangkit untuk kategori A dan B boleh dikalikan, bukan hanya karena label kategori berbeda.

**25.** Untuk $A=1+2x$, apakah $[x^2](A^2)$ sama dengan $([x^2]A)^2$? Jelaskan.

### Tingkat C — Memodelkan pembatas

**26.** Buat fungsi pembangkit bagi jumlah komponen A kelipatan 4, B tepat 0 atau 2, C minimal 1.

**27.** Untuk fungsi pembangkit soal 26, hitung koefisien pangkat 5 dengan mencatat kemungkinan jumlah A dan B.

**28.** Buat OGF bagi pilihan jumlah benda dari kategori A antara 2 dan 5 dan kategori B ganjil positif.

**29.** Hitung jumlah solusi $a+b+c=6$ dengan a genap nonnegatif, b antara 0 dan 2, c nonnegatif. Gunakan OGF dan cek langsung.

**30.** Keping bernilai 2 dan 5, tiap jenis bebas dipakai. Buat OGF dan hitung banyak cara membentuk nilai 12 tanpa urutan.

**31.** String atas 4 simbol, panjang minimal 3, digabungkan dengan label opsional berukuran 1. Buat OGF dan hitung jumlah objek gabungan ukuran 4.

**32.** Hitung koefisien $x^9$ pada $\frac{x^2}{1-x^3}$.

**33.** Hitung koefisien $x^8$ pada fungsi pembangkit di soal 32.

**34.** Bentuk $F=(1+x+x^2+x^3)/(1-x^4)(1-x)^{-1}$. Sederhanakan dan hitung koefisien pangkat 7. Tunjukkan makna pembatalan.

**35.** Tiga objek berbeda memiliki bobot 1,3,3. Buat OGF subset dan hitung banyak subset total bobot 4.

**36.** Tambahkan penanda banyak benda y pada soal 35, lalu hitung koefisien $x^6y^2$.

**37.** Hitung $[x^5]x^2(1+x)/(1-x)^3$.

**38.** Untuk fungsi yang hanya diketahui $C^\infty$ di sekitar nol, bolehkah kita selalu menulis fungsi sama dengan deret Maclaurin? Beri alasan dan kontra-contoh yang telah dipelajari.

### Tingkat D — Pecahan parsial dan pole

**39.** Tentukan $[x^n]1/((1-x)(1-3x))$ melalui pecahan parsial.

**40.** Hitung $[x^4]$ dari pecahan pada soal 39 melalui rumus tertutup dan konvolusi.

**41.** Cari OGF dari $a_n=4\cdot2^n-3(-1)^n$.

**42.** Tentukan $[x^n](1-5x)^{-3}$.

**43.** Hitung koefisien pangkat 3 pada $(1-2x)^{-2}$.

**44.** Dekomposisikan $\frac{x}{(1-x)(1-2x)}$ dan tulis koefisien n.

**45.** Berikan koefisien umum dari $2/(1-x)^2+3/(1-x)$.

**46.** Cari dekomposisi $1/((1-x)^2(1-3x))$ dalam faktor sederhana dan berulang.

**47.** Untuk $F(x)=\frac{(1-2x)(1+x)}{(1-2x)(1-3x)}$, tentukan bentuk setelah reduksi dan koefisien umumnya. Apa yang terjadi dengan pole x=1/2?

**48.** Cari bagian polinom dan proper dari $x^2/(1-x)$; mengapa bagian polinom tidak boleh dibuang?

**49.** Tentukan koefisien $[x^n](1+4x^2)^{-1}$ (kasus n genap dan ganjil).

**50.** Jelaskan perbedaan akar penyebut, nilai $\alpha$ pada faktor $(1-\alpha x)$, dan bentuk koefisien yang dihasilkan jika faktor itu muncul m kali.

## Evaluasi bab

Setiap butir 4 poin: 1 pemodelan, 2 langkah/bukti, 1 hasil. Target 32/40 dan minimal 3 poin pada E1, E2, E6, E9.

**E1.** Buktikan syarat invers deret formal atas gelanggang komutatif dengan satuan: $A$ dapat diinvers tepat bila koefisien konstan unit. Beri contoh konstanta nonnol yang gagal pada gelanggang $\mathbb{Z}$.

**E2.** Buktikan konvolusi menghasilkan operasi asosiatif pada deret formal. Apa yang membedakan operasi ini dari produk koordinat? Jelaskan mengapa deret divergen tetap dapat dikalikan secara formal.

**E3.** Tuliskan OGF dari barisan $a_n=(n+1)^2$, lalu hitung OGF bagi barisan jumlah kumulatifnya.

**E4.** Hitung koefisien $x^6$ dalam $x^2(1+x^2)/(1-x)^2$ melalui pergeseran dan verifikasi dengan enumerasi pasangan.

**E5.** Buat OGF untuk: A berjumlah 0,2,4,...; B maksimal 1; C minimal 3; gabungkan dan cari koefisien pangkat 8. Buktikan penyederhanaan formal dan hasil.

**E6.** Sebuah objek gabungan memiliki satu komponen string terurut atas 2 simbol, panjang minimal 1, dan satu multiset dua jenis benda identik per jenis, jumlah bebas. Tuliskan OGF bersama dan hitung koefisien pangkat 4. Jelaskan syarat bijeksi komponen dan mengapa string tidak menggunakan faktor yang sama dengan multiset.

**E7.** Dekomposisikan $F(x)=\frac{2x+1}{(1-2x)(1+2x)}$; hitung ekspansi koefisien dan tangani n genap/ganjil.

**E8.** Dekomposisikan $F(x)=1/((1-x)^2(1-3x))$ dan hitung formula umum koefisien. Periksa tiga koefisien awal.

**E9.** Buktikan kontribusi faktor berulang $(1-\alpha x)^{-m}$ pada koefisien n. Jelaskan mengapa derajat polinom n harus ditentukan dari multiplicity sebenarnya setelah reduksi, bukan hanya jumlah faktor berbeda.

**E10.** Untuk deret F berkoefisien n! dan H berkoefisien $n\,n!$, buktikan identitas $n!=1+\sum_{i=1}^n(i-1)(i-1)!$ secara formal, dan jelaskan mengapa evaluasi F,H pada $x\ne0$ tidak digunakan.

## Pembahasan latihan

### Tingkat A

**1.** Empat koefisien awal (indeks 0–3) adalah $(4,-2,0,7)$.

**2.** $x^3/(1-x)$; faktor x³ menggeser barisan 1 ke indeks awal 3.

**3.** $2/(1-x^2)$, karena koefisien indeks genap 2, indeks ganjil nol.

**4.** $4^4=256$.

**5.** Untuk indeks 5, geser ke indeks 2 pada deret geometri: $2^2=4$. Indeks 2 lebih kecil daripada pangkat penggeser 3, jadi 0.

**6.** Pembilang $2x^2+9x^3$ dapat dibagi secara formal oleh x². Hasil $2+9x$.

**7.** Jika $xB=1$, konstanta ruas kiri selalu 0 karena x berkonstanta nol, sedangkan konstanta kanan 1. Kontradiksi. Jadi x sendiri bukan unit deret formal.

**8.** Di bilangan bulat, konstanta invers harus memenuhi $3b_0=1$, mustahil. Di rasional, $b_0=1/3$, $b_1=-b_0/3=-1/9$, $b_2=-b_1/3=1/27$.

**9.** $(1+2x)^{-1}=\sum(-2)^nx^n$. Empat koefisien $(1,-2,4,-8)$.

**10.** Dari $AB=1$, konstanta memberi $b_0=1$, indeks 1 memberi $b_1=b_0=1$. Indeks n≥2 memberi $b_n=b_{n-1}+b_{n-2}$. Maka empat awal $(1,1,2,3)$.

**11.** Rasio nilai mutlak suku berurutan adalah $(2n+2)(2n+1)|x|$, cenderung tak berbatas untuk $x\ne0$. Suku akhirnya tidak menuju nol, sehingga deret divergen. Namun tiap indeks mempunyai koefisien yang ditentukan $(2n)!$ dan operasi formal hanya membaca atau menggabungkan sejumlah koefisien hingga suatu indeks; jadi deret sah sebagai elemen deret formal.

**12.** Pergeseran kiri setelah konstanta dihapus memberi koefisien n sama dengan $(n+1)!$. Indeks 5 memberi $6!=720$.

**13.** Contoh $\sum n!x^n$ dan $1+\sum_{n\ge1}2n!x^n$. Keduanya divergen untuk x nonnol oleh uji suku/rasio dan bernilai 1 pada x=0. Koefisien x berbeda.

### Tingkat B

**14.** $(2+x^2)(1+3x)=2+6x+x^2+3x^3$.

**15.** Konvolusi indeks 3 menjumlahkan $2^i$ untuk i=0..3, hasil $1+2+4+8=15$.

**16.** $\binom{4+3-1}{3-1}=\binom62=15$.

**17.** Perkalian dengan deret semua 1 menjumlahkan koefisien dari 0 hingga 3. Hasil $1+2+0+4=7$.

**18.** Koefisien indeks 4 pada $(1-x)A$ adalah $3^4-3^3=81-27=54$.

**19.** $A'=2x+12x^2+28x^3$. Konstanta hilang, pangkat berkurang satu dan koefisien dikali pangkat semula.

**20.** A=$(1-x)^{-2}$. Operator menghasilkan $xA'=2x/(1-x)^3$.

**21.** Fungsi pembangkit tersebut berkoefisien $n^2$; indeks 4 menghasilkan 16. Verifikasi via pergeseran: $[x^3](1-x)^{-3}+[x^2](1-x)^{-3}=\binom52+\binom42=10+6=16$.

**22.** Koefisien pangkat 6 pada $x(1+x)/(1-x)^4$ adalah $\binom83+\binom73=56+35=91$.

**23.** Setiap faktor $1+x$ mewakili pilih atau tidak pilih satu dari m objek berbeda. Konvolusi memilih kontribusi indeks 0 atau 1 dari tiap faktor. Untuk total n, tepat n faktor menyumbang 1. Ada $\binom mn$ cara, dengan nol untuk n>m.

**24.** Setiap objek gabungan harus mempunyai representasi unik sebagai pasangan komponen A dan B yang sah; seluruh pasangan yang memenuhi ukuran total harus diizinkan. Jika terdapat syarat silang atau pilihan komponen tidak menyimpan informasi yang berbeda (dua pasangan sama objek), perkalian belum tentu benar.

**25.** Tidak. $A^2=1+4x+4x^2$, sehingga koefisien indeks 2 adalah 4; sementara A sendiri berkoefisien 0 pada indeks 2. Koefisien produk menggabungkan indeks yang jumlahnya 2, termasuk pasangan (1,1).

### Tingkat C

**26.** $G=\frac1{1-x^4}(1+x^2)\frac{x}{1-x}$.

**27.** Total 5. Jika A=0, B=0 atau 2, C masing-masing 5 atau 3. Jika A=4, B hanya 0, C=1. Total 3.

**28.** $(x^2+x^3+x^4+x^5)\frac{x}{1-x^2}$.

**29.** $G=(1-x^2)^{-1}(1+x+x^2)(1-x)^{-1}$. Untuk a=0,2,4, masing-masing tiga pilihan b (0,1,2), dan c ditentukan. Untuk a=6, b hanya 0. Hasil 10.

**30.** $G=1/((1-x^2)(1-x^5))$. Jika jumlah keping 5 adalah 0, keping 2 sebanyak 6. Jika 1, sisa 7 tidak genap, mustahil. Jika 2, sisa 2, maka satu keping 2. Dua solusi.

**31.** OGF string $\sum_{n\ge3}4^nx^n=64x^3/(1-4x)$; tag $1+x$. Pada ukuran 4: string panjang 4 tanpa tag 256, atau panjang 3 dengan tag 64. Total 320.

**32.** Deret pangkat yang hadir 2,5,8,11,...; pangkat 9 tidak hadir, koefisien 0.

**33.** Pangkat 8 hadir karena $8-2=6$ kelipatan 3. Koefisien 1.

**34.** $1+x+x^2+x^3=(1-x^4)/(1-x)$. Karena $1-x^4$ unit, pembatalan sah dan produk menjadi $(1-x)^{-2}$. Koefisien pangkat 7 adalah 8. Pilihan jumlah kelipatan 4 dan residu 0..3 menentukan satu bilangan nonnegatif secara unik, sehingga gabungan menyederhana.

**35.** $F=(1+x)(1+x^3)^2$. Bobot 4 memerlukan objek bobot 1 dan tepat satu dari dua objek bobot 3. Dua subset.

**36.** $F=(1+yx)(1+yx^3)^2$. Pilih dua objek bobot 3 untuk bobot 6; koefisien 1.

**37.** Pergeseran: $[x^3](1-x)^{-3}+[x^2](1-x)^{-3}=\binom52+\binom42=16$.

**38.** Tidak. Fungsi dapat mulus semua orde tetapi tidak analitik. Contoh dari Kalkulus II adalah $f(0)=0$ dan $f(x)=e^{-1/x^2}$ untuk $x\ne0$. Semua turunan di nol bernilai nol, deret Taylornya nol, tetapi fungsi positif untuk x nonnol. Kecocokan dengan deret Maclaurin membutuhkan syarat analitik atau pembuktian remainder menuju nol.

### Tingkat D

**39.** Bentuk $A/(1-x)+B/(1-3x)$. Samakan pembilang: $A+B=1$, $-3A-B=0$. Diperoleh $A=-1/2$, $B=3/2$. Koefisien $(-1+3\cdot3^n)/2=(3^{n+1}-1)/2$.

**40.** Rumus tertutup $(3^5-1)/2=(243-1)/2=121$. Konvolusi $1+3+9+27+81=121$.

**41.** $A=4/(1-2x)-3/(1+x)$ karena $(-1)^n$ koefisien geometri dengan rasio −1.

**42.** $\binom{n+2}{2}5^n$.

**43.** $(3+1)2^3=32$.

**44.** Pecahan $-1/(1-x)+1/(1-2x)$ karena pembilang $-(1-2x)+(1-x)=x$. Koefisien $2^n-1$.

**45.** Koefisien $2(n+1)+3=2n+5$.

**46.** Bentuk $A/(1-3x)+B/(1-x)+C/(1-x)^2$. Samakan pembilang:

```math
1=A(1-x)^2+B(1-x)(1-3x)+C(1-3x).
```

Pada x=1/3, $A=9/4$. Pada x=1, $C=-1/2$. Pada x=0, $B=1-9/4+1/2=-3/4$. Jadi koefisien $9\cdot3^n/4-3/4-(n+1)/2$.

**47.** Bentuk akhir $(1+x)/(1-3x)$. Koefisien indeks nol 1; untuk n≥1, $3^n+3^{n-1}=4\cdot3^{n-1}$. Faktor $1-2x$ dibatalkan; titik x=1/2 tidak merupakan pole pada fungsi tereduksi.

**48.** Pembagian memberi $x^2/(1-x)=-x-1+1/(1-x)$. Bagian polinom mengurangi koefisien indeks nol dan satu, sehingga keduanya benar-benar nol. Untuk n≥2, koefisien 1. Mengabaikan polinom akan memberi jawaban salah bagi n kecil.

**49.** $1/(1+4x^2)=\sum_{j\ge0}(-4)^jx^{2j}$. Jika n genap, koefisien $(-4)^{n/2}$; jika ganjil, 0.

**50.** Faktor $1-\alpha x$ berakar $r=1/\alpha$ bagi $\alpha\ne0$. Jadi akar penyebut r dan basis koefisien α bersifat resiprokal. Pangkat m memberi $\binom{n+m-1}{m-1}\alpha^n$, yaitu polinom n berderajat m−1 dikalikan $\alpha^n$. Dekomposisi lengkap juga dapat memuat pangkat lebih rendah dan koefisien skalar. Jika faktor dibatalkan, pole dan kontribusinya hilang.

## Pembahasan evaluasi

**E1.** Jika $AB=1$, koefisien konstanta memberi $a_0b_0=1$, sehingga $a_0$ unit. Sebaliknya, bila $a_0$ unit, ambil $b_0=a_0^{-1}$ dan secara rekursif

```math
b_n=-a_0^{-1}\sum_{i=1}^n a_i b_{n-i},\quad n\ge1.
```

Semua b pada ruas kanan memiliki indeks lebih kecil. Definisi menghasilkan koefisien produk 1 pada indeks nol dan nol lainnya, sehingga invers ada dan unik. Di $\mathbb Z$, 2 nonnol tetapi bukan unit; deret $2+x$ tidak invertibel karena $2b_0=1$ tidak memiliki solusi bulat.

**E2.** Koefisien indeks n dari $(AB)C$ adalah $\sum_{\ell=0}^n(\sum_{i=0}^{\ell}a_ib_{\ell-i})c_{n-\ell}$. Ganti j=$\ell-i$, k=$n-\ell$; ketiga indeks nonnegatif dan jumlah n. Hasil $\sum_{i+j+k=n}a_ib_jc_k$. Koefisien A(BC) juga jumlah ini. Jadi perkalian asosiatif. Produk koordinat hanya menggunakan $a_nb_n$, sementara konvolusi semua pasangan indeks yang jumlahnya n. Setiap koefisien terdiri dari jumlah berhingga, sehingga tidak memerlukan evaluasi atau konvergensi numerik.

**E3.** Karena $(n+1)^2=n^2+2n+1$, gunakan rumus formal n², n, dan semua 1:

```math
A=\frac{x(1+x)}{(1-x)^3}
+\frac{2x}{(1-x)^2}+\frac1{1-x}
=\frac{1+x}{(1-x)^3}.
```

Jumlah kumulatif mempunyai OGF $A/(1-x)=(1+x)/(1-x)^4$.

**E4.** Dua pergeseran 2 dan 4: koefisien pada indeks 4 dan 2 dari $(1-x)^{-2}$, yaitu 5 dan 3. Total 8. Interpretasi: pasangan nonnegatif $(u,v)$ berjumlah 4 bila komponen tambahan berukuran 2, ada 5; jumlah 2 bila tambahan berukuran 4, ada 3. Kasus tidak bertumpang tindih.

**E5.** $G=(1-x^2)^{-1}(1+x)x^3/(1-x)$. Karena $(1-x^2)=(1-x)(1+x)$ dan kedua faktor berkonstanta 1, invers formal ada. Jadi $G=x^3/(1-x)^2$. Indeks 8 menjadi indeks 5 dari $(1-x)^{-2}$, yaitu 6. Cocok dengan bijeksi: jumlah A genap dan B 0 atau 1 memberi satu jumlah gabungan nonnegatif unik, C setelah mengurangi minimum 3 juga nonnegatif; kedua jumlah baru berjumlah 5.

**E6.** String panjang k≥1 mempunyai $2^k$ cara, OGF $2x/(1-2x)$. Dua jenis benda identik, masing-masing jumlah bebas, OGF $(1-x)^{-2}$. Pasangan komponen unik, ukuran dijumlahkan, sehingga $G=2x/((1-2x)(1-x)^2)$. Indeks 4: string panjang 1,2,3,4 memberi kontribusi $2\cdot4+4\cdot3+8\cdot2+16\cdot1=52$. Multiset dua jenis dengan jumlah s memiliki s+1 frekuensi, bukan $2^s$ urutan simbol. Jika hasil gabungan tidak memungkinkan memulihkan komponen secara unik, perkalian perlu dikaji ulang.

**E7.** Pembilang tepat sama dengan faktor $1+2x$, sehingga F direduksi menjadi $1/(1-2x)$. Dekomposisi dengan kedua faktor memiliki koefisien 1 bagi $1/(1-2x)$ dan 0 bagi $1/(1+2x)$. Koefisien $2^n$, baik n genap maupun ganjil. Alternatif: tulis $F=(1+2x)/(1-4x^2)$; koefisien genap $4^{n/2}=2^n$, ganjil $2\cdot4^{(n-1)/2}=2^n$. Dua metode setara.

**E8.** Hasil dekomposisi soal 46: $9/(4(1-3x))-3/(4(1-x))-1/(2(1-x)^2)$. Koefisien $(9\cdot3^n-3-2(n+1))/4=(9\cdot3^n-2n-5)/4$. Untuk n=0,1,2, diperoleh 1,5,18. Verifikasi produk: $(1-x)^{-2}$ berkoefisien (1,2,3,...), $(1-3x)^{-1}$ berkoefisien (1,3,9,...). Konvolusi indeks 0 =1; indeks 1=3+2=5; indeks 2=9+6+3=18.

**E9.** Dari konvolusi m kali $(1-\alpha x)^{-1}$, satu kontribusi indeks n berasal dari komposisi $i_1+\cdots+i_m=n$, dengan bobot $\alpha^{i_1+\cdots+i_m}=\alpha^n$. Banyak komposisi $\binom{n+m-1}{m-1}$, sehingga formula. Untuk $\alpha\ne0$, koefisien adalah polinom n derajat m−1 kali $\alpha^n$. Jika pecahan punya pole dengan multiplicity m, dekomposisi menyertakan pangkat hingga m; bila faktor dibatalkan m mengecil, bahkan menjadi nol. Jumlah faktor berbeda tidak menentukan multiplicity masing-masing.

**E10.** $[(F-1)/x]_n=(n+1)!$; kurangi $n!$ memberi $n\,n!$, koefisien H. Maka $H=(F-1)/x-F$, atau $(1-x)F=1+xH$. Invers $1/(1-x)$ mempunyai koefisien semua 1; perkalian formal merangkum koefisien $1+xH$, sehingga $[x^n]F=1+\sum_{i=1}^n(i-1)(i-1)!$. Ini identitas koefisien, setiap jumlah berhingga. Untuk x nonnol, deret F dan H divergen karena suku tidak menuju nol; tidak ada evaluasi numerik yang diperlukan.

## Sumber, koreksi, dan batas

- [K6] Eric Lehman, F. Thomson Leighton dan Albert R. Meyer, [*Mathematics for Computer Science*](https://ocw.mit.edu/courses/6-042j-mathematics-for-computer-science-spring-2015/mit6_042js15_textbook.pdf), revisi 18 Mei 2015, Ch15 §§15.1–15.3 pp627–638 serta §15.5 pp643–646; keluarga latihan §§15.1–15.3 pp646–653 dan §15.5 pp660–662. Halaman aktual dibaca. Materi sumber mencakup pergeseran koefisien, produk konvolusi, pembangkit pilihan dengan batas dan bobot, turunan koefisien, jumlah kuadrat, pecahan parsial berbeda/berulang, serta gelanggang formal dan deret divergen.
- Koreksi yang diperiksa secara visual: p632 teorema Maclaurin membutuhkan syarat analitik atau bukti remainder; p636 faktorisasi akar $1-x-x^2$ perlu tanda minus; p643 F dan H mempunyai nilai berbeda pada 0, dan pangkat polinom n untuk rekurensi nonhomogen perlu mengikuti multiplicity pole setelah reduksi; p644 suku pertama penjumlahan $g_0+h_0$ dan perkalian $g_0h_0$; p646 pada gelanggang umum syarat invers adalah konstanta unit, bukan hanya nonnol.
- Materi ini telah memakai dasar pecahan parsial dan deret analitik dari domain matematika sebelumnya, tanpa mengklaim cakupan ulang. Bukti dan latihan memakai struktur serta angka baru, termasuk kasus koefisien negatif, kode dua ukuran dan deret divergen.

**Checklist:** Saya dapat membaca dan menggeser koefisien, menjelaskan makna formal tanpa konvergensi, membuktikan invers dan konvolusi, memodelkan kondisi jumlah serta bobot, mengekstrak koefisien rasional, dan menafsirkan pole berulang.

