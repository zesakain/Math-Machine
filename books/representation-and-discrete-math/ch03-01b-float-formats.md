# Bab 3.1 B — Floating-point: significand, eksponen dan kasus khusus

Format fixed-point mempunyai resolusi tetap. Bila kita ingin menyimpan nilai mulai dari sangat kecil hingga sangat besar menggunakan lebar bit sama, resolusi tetap bisa menyulitkan.

Floating-point memungkinkan suatu nilai menggunakan eksponen yang berbeda dari nilai lainnya. Dalam bab ini kita membangun pemahaman format biner ternormalisasi dan binary32/binary64, lalu memeriksa mengapa bilangan subnormal, nol bertanda, tak hingga dan NaN diperlukan.

**Prasyarat.** RDI Bab 1 tentang biner dan pecahan, Bab 2 tentang bilangan bulat dan penyimpanan bit, serta Bab 3.1 A.

**Sumber aktual.** K21 [IEEE 754-2019](https://standards.ieee.org/ieee/754/6210/) adalah metadata resmi standar aktif yang dipublikasikan 22 Juli 2019, beserta [penjelasan kelompok kerja](https://grouper.ieee.org/groups/msc/ANSI_IEEE-Std-754-2019/background/) tentang perubahan dari 2008. Dokumen penjelasan bukan bagian normatif; teks standar penuh tidak diakses. K22 [Oracle Numerical Computation Guide, Ch2 IEEE Arithmetic](https://docs.oracle.com/cd/E19957-01/806-3568/ncg_math.html), bagian Single Format, Double Format, tabel 2-2 sampai 2-5, bagian Error Properties of Gradual Underflow, tabel 2-12 dan 2-13, serta [Goldberg, Appendix D](https://docs.oracle.com/cd/E19957-01/806-3568/ncg_goldberg.html) bagian Floating-point Formats, Signed Zero, Infinity, NaNs dan Denormalized Numbers; sumber historis berbasis model 754-1985, bukan teks 2019. K23 [WG14 N3096](https://www.open-std.org/jtc1/sc22/wg14/www/docs/n3096.pdf), draf C April 2023, Annex F.2–F.3, hlm. cetak 506–508, pemetaan IEC 60559 dan batas dukungan NaN. Contoh, hitungan dan pembuktian dibuat baru.

## RDI03.03 — Floating-point ternormalisasi dan rentang

### Dari skala tetap ke notasi ilmiah

Eksponen berasal dari Latin *exponere*, menjabarkan atau menempatkan ke depan. Eksponen menunjukkan pangkat basis yang mengatur skala.

Notasi ilmiah desimal dapat menyatakan:

```math
35000=3.5\cdot10^4.
```

Dalam biner, contoh:

```math
13_{10}=1101_2=1.101_2\cdot2^3.
```

Ada dua bagian penting: significand $1.101_2$ dan eksponen 3. Istilah significand berhubungan dengan Latin *significare*, menandakan; menunjuk digit bernilai signifikan. Pada notasi historis, bagian ini juga sering disebut mantissa, tetapi kita memakai *significand* agar jelas.

Normalisasi berarti memilih representasi dalam bentuk baku. Untuk bilangan biner positif bukan nol, kita memilih significand dengan:

```math
1\le m<2.
```

Maka nilai bertanda normal dapat ditulis:

```math
x=(-1)^s m2^e,\qquad s\in\{0,1\}.
```

Bit tanda s adalah 0 untuk positif dan 1 untuk negatif. Jangan menyamakan tanda significand dengan eksponen: nilai -6 dapat mempunyai eksponen positif karena magnitudonya lebih besar dari satu.

### Keunikan bentuk ternormalisasi

Untuk $x>0$, pilih e sehingga:

```math
2^e\le x<2^{e+1}.
```

Bagi dengan $2^e$:

```math
1\le x/2^e<2.
```

Jadi $m=x2^{-e}$ memenuhi bentuk normal.

Mengapa tidak terdapat dua e yang berbeda? Interval $[2^e,2^{e+1})$ untuk e bilangan bulat saling terpisah. Nilai x hanya berada dalam satu interval tersebut. Untuk bilangan negatif, normalisasi magnitudonya.

Keunikan ini berlaku pada representasi ideal bilangan bukan nol. Format mesin yang punya batas eksponen dan presisi belum tentu bisa mewakili x tepat.

### Presisi hingga

Presisi p adalah jumlah digit signifikan biner yang disediakan untuk bilangan normal, termasuk digit terdepan 1.

Untuk p=4, significand berbentuk:

```math
1.b_1b_2b_3{}_2
=1+\frac{b_1}{2}+\frac{b_2}{4}+\frac{b_3}{8}.
```

Ada delapan significand berbeda karena tiga digit pecahan bebas.

Pada eksponen e=2, daftar nilai positif normal dengan p=4:

```math
4,\ 4.5,\ 5,\ 5.5,\ 6,\ 6.5,\ 7,\ 7.5.
```

Pada eksponen 3, nilai-nilai itu menjadi dua kali lipat:

```math
8,\ 9,\ 10,\ 11,\ 12,\ 13,\ 14,\ 15.
```

Batas eksponen e=2 hingga 3 tidak memungkinkan menyatakan semua bilangan asli di luar daftar itu.

Jarak nilai dalam interval $[2^e,2^{e+1})$ adalah:

```math
\Delta_e=2^{e-(p-1)}.
```

Interval ini sering disebut *binade*, wilayah di antara dua pangkat biner berturut-turut. Satu binade setengah-terbuka mempunyai $2^{p-1}$ bilangan normal positif dengan eksponen yang sama.

K22 Oracle Ch2 pada ilustrasi garis bilangan menyebut delapan bilangan di antara dua pangkat 2 untuk presisi tiga bit. Dengan konvensi p menghitung bit terdepan 1, hitungan yang konsisten adalah $2^{3-1}=4$ dalam binade setengah-terbuka. Jangan menghitung bit pecahan sebagai p tanpa mendefinisikan konvensinya.

### Minimum, maksimum dan jumlah nilai normal

Jika eksponen antara $e_{\min}$ dan $e_{\max}$, minimum positif normal:

```math
x_{\min}=2^{e_{\min}}.
```

Significand terbesar pada p bit adalah:

```math
m_{\max}=1+\sum_{i=1}^{p-1}2^{-i}
=2-2^{1-p}.
```

Maka maksimum positif normal:

```math
x_{\max}=(2-2^{1-p})2^{e_{\max}}.
```

Contoh p=4, eksponen -2 sampai 3. Minimum normal positif 1/4; maksimum $(2-1/8)\cdot8=15$.

Jumlah bilangan normal positif:

```math
(e_{\max}-e_{\min}+1)2^{p-1}
=(3+2+1)8=48.
```

Nilai negatif normal ada 48 pula jika tanda positif dan negatif tersedia. Nol dan subnormal belum dihitung.

### Floating-point tidak berarti lebih tepat dari semua fixed-point

Dengan p=4, sekitar 8 jarak antar nilai adalah 1, sedangkan pada F=4 fixed-point jaraknya 1/16. Jika kedua format benar-benar mencakup nilai tersebut, fixed-point dapat memberi resolusi absolut lebih halus pada daerah itu.

Floating-point memperluas cakupan rentang melalui perubahan skala, bukan secara ajaib menambah jumlah bit. Pilih format berdasarkan rentang, presisi yang dibutuhkan, operasi, toleransi kesalahan, dan kebijakan khusus.

**Sumber.** K22 Goldberg, *Floating-point Formats*, serta Oracle Ch2, *IEEE Formats*, *Error Properties of Gradual Underflow*. Rumus binade dan contoh model dibuktikan sendiri.

## RDI03.04 — Format binary32 dan batas eksponen

### Tiga field

Field berarti kelompok bit yang ditugaskan untuk membawa bagian tertentu dari informasi pada satu representasi.

Binary32 merupakan format pertukaran biner 32 bit yang memiliki:

| Field | Lebar bit |
| --- | ---: |
| Tanda s | 1 |
| Eksponen tersimpan E | 8 |
| Pecahan F | 23 |

Bit tanda berada pada posisi 31 dari indeks 0 untuk bit paling rendah. Eksponen pada posisi 30–23. Pecahan pada posisi 22–0.

Kita pakai F sebagai bilangan bulat tak bertanda yang dibentuk oleh 23 bit pecahan. Nilai bagian pecahan:

```math
f=\frac{F}{2^{23}}.
```

Untuk bilangan normal, bit terdepan 1 tidak disimpan secara eksplisit.

Eksponen tersimpan memakai bias 127:

```math
e=E-127,\qquad 1\le E\le254.
```

Maka formula normal:

```math
x=(-1)^s\left(1+\frac{F}{2^{23}}\right)
2^{E-127}.
```

Nilai E=0 dan E=255 dicadangkan untuk kelas lain.

Kita menyebut 24 bit sebagai presisi normal, karena satu bit terdepan implisit ditambah 23 bit pecahan. Ini bukan mengatakan format mempunyai 24 bit pecahan tersimpan.

### Contoh encode 6.5

**Langkah 1.** Tanda positif, s=0.

**Langkah 2.** Bentuk biner ternormalisasi:

```math
6.5=110.1_2=1.101_2\cdot2^2.
```

**Langkah 3.** Eksponen e=2, sehingga E=129 (biner 10000001).

**Langkah 4.** Pecahan tersimpan adalah digit sesudah titik. Tiga bit pertama 101; sisanya nol.

```math
F=2^{22}+2^{20}=5242880.
```

Bidang bit:

```math
0\ \underbrace{10000001}_{E}\
\underbrace{10100000000000000000000}_{F}.
```

Word heksadesimal adalah 0x40D00000. Pemeriksaan:

```math
\left(1+\frac{5242880}{2^{23}}\right)2^2
=1.625\cdot4=6.5.
```

### Contoh decode word 0xC1200000

Tanda bit tinggi 1. Eksponen tersimpan E=130, pecahan F=$2^{21}$.

```math
e=130-127=3.
```

```math
m=1+\frac{2^{21}}{2^{23}}=1.25.
```

```math
x=-1.25\cdot2^3=-10.
```

Seluruh kelompok bit harus didekode sesuai peran. Word heksadesimal bukan bilangan bertanda integer yang kemudian dibagi oleh satu faktor skala tetap.

### Rentang normal

Eksponen normal minimum dari E=1:

```math
e_{\min}=1-127=-126.
```

Eksponen normal maksimum dari E=254:

```math
e_{\max}=254-127=127.
```

Bilangan positif normal terkecil:

```math
2^{-126}.
```

Bilangan positif hingga terbesar:

```math
(2-2^{-23})2^{127}.
```

Nilainya mendekati $3.4028235\cdot10^{38}$. Ini perkiraan dari formula eksak, bukan nilai desimal yang harus disalin ke representasi.

### Bilangan bulat dan berhentinya ketelitian satuan

Untuk binary32, p=24. Bilangan asli dari 0 sampai $2^{24}$ terwakili tanpa galat, karena setiap bilangan dalam rentang itu dapat dimuat dalam paling banyak 24 bit signifikan, atau merupakan tepat pangkat dua di batas.

Pada interval $[2^{24},2^{25})$, jarak normal:

```math
2^{24-23}=2.
```

Jadi $2^{24}+1$ tidak representabel tepat pada format ini, sedangkan $2^{24}+2$ representabel.

Ini tidak berarti semua angka bulat di atas batas itu tidak representabel. Banyak bilangan kelipatan dua atau pangkat dua yang lebih tinggi masih tepat.

**Sumber.** K22 Oracle Ch2 Single Format, tabel 2-2 dan 2-3. Label binary32 sesuai terminologi modern yang juga dipakai K23 N3096 F.2. Penjelasan IEEE K21 adalah scope/status dan catatan revisi, bukan klaim membaca klausul format normatif penuh.

## RDI03.05 — Format binary64, presisi dan tata letak

### Lebih banyak bit, prinsip sama

Binary64 mempunyai 64 bit:

| Field | Lebar bit | Posisi |
| --- | ---: | --- |
| Tanda | 1 | 63 |
| Eksponen E | 11 | 62–52 |
| Pecahan F | 52 | 51–0 |

Bias eksponen adalah 1023. Untuk normal $1\le E\le2046$:

```math
x=(-1)^s\left(1+\frac{F}{2^{52}}\right)2^{E-1023}.
```

Presisi normal p=53. Eksponen normal minimum -1022, maksimum 1023.

Maka:

```math
x_{\min}=2^{-1022}.
```

```math
x_{\max}=(2-2^{-52})2^{1023}.
```

Rentang dan presisi jauh lebih besar daripada binary32, tetapi format tetap hanya memiliki himpunan nilai berhingga.

### Encode -0.15625

Magnitudo:

```math
0.15625=\frac5{32}=0.00101_2
=1.01_2\cdot2^{-3}.
```

Tanda 1, E=$1023-3=1020$. Pecahan hanya mempunyai digit 1 pada posisi pecahan kedua, jadi F=$2^{50}$.

Word binary64 adalah 0xBFC4000000000000.

Verifikasi:

```math
-\left(1+\frac{2^{50}}{2^{52}}\right)2^{-3}
=-\frac54\cdot\frac18=-\frac5{32}.
```

### Decode 0x403A000000000000

Tanda nol, E=1027, pecahan F dengan pola tinggi 101000... sehingga:

```math
m=1+\frac12+\frac18=1.625.
```

```math
e=1027-1023=4.
```

```math
x=1.625\cdot16=26.
```

### Batas representasi bulat binary64

Presisi 53 bit mengizinkan semua bilangan bulat antara 0 dan $2^{53}$ untuk direpresentasikan tepat.

Pada interval $[2^{53},2^{54})$, jarak antara nilai yang terwakili adalah 2. Maka:

```math
2^{53}+1
```

berada tepat antara dua tetangga binary64, tidak dapat dinyatakan sendiri. Pembulatan pada midpoint dipelajari dalam pelajaran berikutnya.

### Word bit dan urutan byte

*Endianness* adalah aturan urutan byte atau unit penyimpanan dalam representasi. Ia tidak sama dengan urutan kekuatan digit dalam definisi nilai floating-point.

Ambil word logis 0x3FF0000000000000 yang mewakili 1.

Urutan byte big-endian dari alamat kecil ke besar:

```math
\texttt{3F F0 00 00 00 00 00 00}.
```

Urutan byte little-endian:

```math
\texttt{00 00 00 00 00 00 F0 3F}.
```

Keduanya dapat merepresentasikan nilai sama apabila aturan penyimpanan dan pembacaan selaras.

Untuk protokol pertukaran data, jangan mengirim byte mentah tanpa menyatakan urutan yang diharapkan penerima. Detail tata letak memori mesin dan tipe bahasa tidak selalu dijamin oleh spesifikasi nama angka saja.

Oracle Ch2 memberikan contoh penyimpanan dalam dua word 32-bit pada SPARC dan x86. Kita menggunakan bitfield logis yang tetap, tanpa mengklaim semua sistem memiliki tata letak identik.

### Nama tipe bahasa

Pada implementasi C yang mendeklarasikan dukungan IEC 60559 sesuai Annex F, draf WG14 N3096 F.2 menyatakan kecocokan float dengan binary32 dan double dengan binary64.

Namun, tidak semua implementasi harus mendukung Annex F. Long double juga tidak dapat diasumsikan selalu binary128. K23 menyebut kemungkinan beberapa format lain.

K21 kelompok kerja menjelaskan bahwa 2008 dan 2019 tidak lagi mensyaratkan setiap implementasi menyediakan binary32; satu format dasar dapat menjadi dasar kesesuaian. Jadi pernyataan “semua mesin IEEE harus memakai binary32 dan binary64 untuk seluruh tipe” terlalu luas.

**Sumber.** K22 Oracle Ch2 Double Format, tabel 2-4 dan 2-5; K23 WG14 N3096 F.2 hlm.506, dan K21 background conformance 2019. Contoh bitfield dan konversi dibuat baru.

## RDI03.06 — Subnormal dan gradual underflow

### Mengapa memerlukan bentuk tanpa bit 1 implisit?

Format normal hanya mencakup nilai dengan significand terdepan 1 dan eksponen normal minimum.

Untuk binary32, nilai positif normal terkecil:

```math
N=2^{-126}.
```

Jika tidak ada nilai positif lebih kecil, hasil yang berada sangat dekat nol akan harus dipetakan langsung ke nol atau N.

Subnormal adalah kelas bilangan nonnol yang memiliki skema significand tanpa bit 1 implisit pada eksponen tetap yang berkaitan dengan batas bawah normal. Awalan *sub-* berasal dari Latin, berarti di bawah. Nama historisnya *denormal*.

Untuk binary32, E=0 dan F>0:

```math
x=(-1)^s\left(\frac F{2^{23}}\right)2^{-126}
=(-1)^s F2^{-149}.
```

Maka minimum subnormal positif:

```math
d=2^{-149}.
```

Maksimum subnormal positif:

```math
(2^{23}-1)2^{-149}=2^{-126}-2^{-149}.
```

Jarak antara maksimum subnormal dan minimum normal adalah d:

```math
2^{-126}-(2^{-126}-2^{-149})=2^{-149}.
```

Artinya, kisi nilai subnormal menyambung rentang normal secara mulus pada batas bawah dalam hal jarak tetangga.

### Binary64

Untuk E=0 dan F>0:

```math
x=(-1)^sF\,2^{-1074}.
```

Sebab $-1022-52=-1074$.

Minimum subnormal positif $2^{-1074}$; maksimum

```math
(2^{52}-1)2^{-1074}
=2^{-1022}-2^{-1074}.
```

Tabel batas:

| Format | Minimum normal positif | Minimum subnormal positif |
| --- | --- | --- |
| binary32 | $2^{-126}$ | $2^{-149}$ |
| binary64 | $2^{-1022}$ | $2^{-1074}$ |

Jumlah subnormal positif binary32 adalah $2^{23}-1$, karena semua F nonnol di field 23 bit dipakai pada E=0. Binary64 mempunyai $2^{52}-1$ subnormal positif.

### Contoh pola

Binary32 0x00000003 mempunyai s=0, E=0 dan F=3.

```math
x=3\,2^{-149}.
```

Jika bit tanda diubah saja menjadi 0x80000003, nilai menjadi negatif:

```math
x=-3\,2^{-149}.
```

Binary64 0x000FFFFFFFFFFFFF mempunyai seluruh F=1 dan E=0. Ini maksimum subnormal positif, bukan tak hingga.

### Gradual underflow

*Underflow* membicarakan hasil sangat kecil relatif terhadap kemampuan suatu format. Gradual underflow menyediakan nilai subnormal, sehingga representasi mengecil bertahap menuju nol, bukan melompat dari minimum normal langsung ke nol.

Pertimbangkan binary32, $N=2^{-126}$.

```math
N/2=2^{-127}=2^{22}\,2^{-149}.
```

Nilai itu merupakan subnormal yang dapat direpresentasikan tepat.

Sekarang ambil operasi $d/2$ dengan $d=2^{-149}$. Hasil eksak $2^{-150}$ merupakan titik tengah 0 dan d. Ia tidak terwakili dalam binary32. Pilihan keluaran bergantung mode pembulatan; terdekat-seri-genap memilih nol positif pada kasus ini.

Perhatikan perbedaan penting: hasil subnormal yang tepat tidak otomatis memunculkan flag underflow pada penanganan default. Flag dan aturan pengecualian akan dibahas pada bagian berikutnya.

### Galat absolut dan relatif

Pada wilayah antara nol dan minimum normal, kisi memiliki jarak tetap d. Untuk pembulatan terdekat pada wilayah tersebut, besar galat absolut paling tinggi d/2.

Tetapi galat relatif dapat besar apabila nilai eksak mendekati nol.

Contoh hasil eksak $r=d/4$, yang dibulatkan menjadi 0:

```math
\lvert \hat r-r\rvert=d/4.
```

```math
\frac{\lvert \hat r-r\rvert}{\lvert r\rvert}=1.
```

Galat relatif 100 persen meskipun galat absolut sangat kecil dalam satuan matematis tertentu. Jangan memakai batas galat relatif normal untuk setiap hasil subnormal.

### Flush-to-zero

Suatu lingkungan komputasi dapat menyediakan mode yang mengganti hasil subnormal tertentu dengan nol, dikenal sebagai *flush-to-zero* (FTZ). Ini merupakan kebijakan berbeda dari gradual underflow biasa, dengan efek yang bergantung platform.

Ambil dua nilai binary32 positif yang sama-sama normal:

```math
x=N+d,\qquad y=N.
```

Keduanya terwakili. Selisih tepat:

```math
x-y=d.
```

Gradual underflow mempertahankan nilai d. Jika suatu model FTZ mengganti hasil subnormal menjadi nol, selisih teramati 0 walaupun x≠y.

Ini ilustrasi model; bukan klaim semua perangkat mengaktifkan FTZ secara default. Pengecekan mode dan efeknya harus dilakukan pada lingkungan yang sebenarnya.

**Sumber.** K22 Oracle Ch2 Underflow dan Error Properties of Gradual Underflow, tabel 2-12 dan 2-13; K21 [background exceptions](https://grouper.ieee.org/groups/msc/ANSI_IEEE-Std-754-2019/background/exceptions.txt) mengenai perbedaan exact underflow/default flag. Contoh perhitungan batas dan FTZ dibuat baru.

## RDI03.07 — Nol bertanda, tak hingga dan NaN

### Klasifikasikan dulu

Untuk format dengan field eksponen E, nilai E maksimum field adalah pola seluruh bit eksponen 1: 255 pada binary32 dan 2047 pada binary64.

| E | F | Kelas |
| --- | --- | --- |
| 0 | 0 | Nol bertanda |
| 0 | bukan 0 | Subnormal |
| dari 1 sampai E maksimum field-1 | apapun | Normal |
| E maksimum field | 0 | Tak hingga bertanda |
| E maksimum field | bukan 0 | NaN |

Jangan masukkan pola E=0 atau E maksimum field ke rumus normal. Pola cadangan memiliki interpretasi tersendiri.

### Dua nol

Bit tanda bisa 0 atau 1 ketika E=0,F=0. Contoh binary32: 0x00000000 untuk +0 dan 0x80000000 untuk -0. Binary64: 0x0000000000000000 dan 0x8000000000000000.

Dalam perbandingan numerik biasa IEEE, +0 dan -0 dibandingkan sama. Tetapi pola bit berbeda dan beberapa operasi, seperti pembagian 1 oleh nol bertanda, membedakan tanda hasil:

```math
1/(+0)=+\infty,\qquad 1/(-0)=-\infty.
```

Ini semantik floating-point dengan penanganan default, bukan identitas pembagian bilangan real biasa.

Nol bertanda juga dapat mempertahankan tanda ketika hasil negatif atau positif yang sangat kecil dibulatkan menuju nol. Kita tidak dapat menyimpulkan tanda nol hanya dengan membandingkan nilai numeriknya terhadap nol.

### Tak hingga

Infinity atau tak hingga bukan bilangan real hingga. Format memasukkan representasi +∞ dan -∞ untuk hasil tertentu.

Contoh pola binary32: +∞ 0x7F800000, -∞ 0xFF800000.

Dalam penanganan default IEEE, satu contoh operasi dengan hasil tak hingga adalah bilangan hingga bukan nol dibagi nol bertanda. Overflow juga dapat memberi tak hingga, tetapi hasil overflow bergantung mode pembulatan.

Bukan setiap operasi yang melibatkan tak hingga menghasilkan tak hingga.

```math
(+\infty)+(-\infty)
```

merupakan kasus operasi tak sah yang biasanya menghasilkan NaN quiet dalam format floating-point. Demikian pula $0\cdot\infty$.

### NaN: Not a Number

NaN adalah singkatan Inggris dari *Not a Number*. Ia menandai kelas nilai yang tidak mempunyai urutan numerik biasa seperti bilangan real atau tak hingga.

Format biner menyandikan NaN dengan field eksponen seluruhnya 1 dan pecahan nonnol.

NaN dapat dibedakan menjadi quiet NaN (qNaN) dan signaling NaN (sNaN). Quiet berarti nilai dapat dibawa melalui banyak operasi tanpa memicu invalid hanya karena operandnya qNaN. Signaling dirancang untuk memicu pengecualian invalid pada berbagai operasi yang didukung.

Dalam pengkodean lazim binary32/binary64, bit teratas pecahan dipakai untuk membedakan quiet (1) dari signaling (0 dengan bagian payload lain nonnol), dengan rujukan pada keluarga format IEEE modern. Jangan menganggap semua lingkungan sejarah atau bahasa mempertahankan pola payload atau menyediakan akses ke signaling secara identik.

Sebagai contoh, 0x7FC00000 adalah salah satu representasi quiet NaN binary32. Word 0x7F800001 termasuk kelas NaN (eksponen semua 1, pecahan tidak nol) dan, menurut konvensi bit quiet modern, merupakan pola signaling NaN. Membaca field mentah saja bukan pengujian respons pengecualian hardware.

Payload adalah bit yang dapat membawa informasi tambahan dalam representasi NaN. Kelompok kerja IEEE K21 pada dokumen [NaN Propagation](https://grouper.ieee.org/groups/msc/ANSI_IEEE-Std-754-2019/background/nan-propagation.pdf), pengantar dan pembahasan dukungan serta hambatan, menjelaskan bahwa propagasi payload tidak sepenuhnya distandardisasi. Jangan memakai byte NaN yang dihasilkan aritmetika sebagai bukti bahwa payload awal selalu dipertahankan.

### Perbandingan

Perbandingan numerik biasa memiliki empat kemungkinan hubungan: lebih kecil, sama, lebih besar atau unordered (tidak terurut) bila operand melibatkan NaN.

```math
\operatorname{NaN}\ne\operatorname{NaN}
```

merupakan cara singkat menyatakan bahwa predikat kesamaan numerik biasa tidak bernilai benar untuk NaN yang dibandingkan dengan dirinya sendiri. Pada predikat IEEE quiet yang sesuai, NaN berbeda dengan setiap nilai termasuk dirinya.

Namun, predikat perbandingan dan flag yang ditimbulkan dapat berbeda menurut jenis predikat, quiet/signaling operand, dan pengikatan bahasa.

Jangan mengurutkan semua pola bit dengan perbandingan numerik biasa jika ingin urutan total. IEEE menyediakan konsep totalOrder yang memperhitungkan kelas khusus dan nol bertanda. Urutan antar NaN telah mengalami perubahan/relaksasi dari 2008 ke 2019 (K21 background §5.10).

Juga jangan menganggap sifat ini berlaku untuk seluruh tipe bahasa yang mungkin menimpa operator atau menerapkan kelas bilangan dengan semantik lain.

K23 WG14 N3096 F.2.1 mengatakan Annex F tidak mengharuskan seluruh aspek sNaN yang ditentukan IEC; dukungan signaling yang tidak dispesifikasikan dapat bergantung implementasi. Pembedaan antara format, operasi standar dan binding bahasa harus dipertahankan.

**Sumber.** K22 Oracle Ch2 tabel 2-2–2-5 dan Ch4 tabel 4-1–4-2; K21 actual Background §5.10, §5.11 dan NaN Propagation; K23 WG14 draft F.2.1–F.3. Contoh pola dan perbandingan disusun sendiri dengan batas atribusi yang eksplisit.


## Latihan bertahap

### A. Bentuk normal

**1.** Normalisasi $25_{10}$ dalam biner.

**2.** Normalisasi 0.375 dalam biner.

**3.** Normalisasi -11.5 dengan tanda terpisah.

**4.** Jika p=3, tentukan daftar significand normal positif.

**5.** Untuk p=3 dan e=1, tulis semua nilai normal pada binade tersebut.

**6.** Untuk p=5 dan e=-2, hitung jarak antara tetangga normal satu binade.

**7.** Berapa banyak nilai normal positif pada p=4 dan eksponen dari -3 sampai +2?

**8.** Pada p=4, $e_{\min}=-3$ dan $e_{\max}=2$, tentukan minimum dan maksimum positif normal.

**9.** Tunjukkan bahwa nilai 9 tidak terwakili pada p=3, e=3, tetapi 10 dapat terwakili.

**10.** Mengapa format dengan eksponen yang besar tidak otomatis mempunyai resolusi absolut kecil?

### B. Binary32

**11.** Sebutkan lebar tanda, eksponen dan pecahan binary32 serta presisi normal.

**12.** Jika E=100 pada bilangan normal binary32, berapa eksponen aktual?

**13.** Encode +3.0 sebagai s, E, F (bilangan bulat).

**14.** Encode -0.75 sebagai s, E, F.

**15.** Dekode s=0,E=132,F=0.

**16.** Dekode s=1,E=125,F=$2^{22}$.

**17.** Klasifikasikan dan dekode word 0x3F000000.

**18.** Klasifikasikan dan dekode word 0xC0400000.

**19.** Turunkan eksponen normal minimum/maksimum binary32 dari batas E.

**20.** Apa jarak representabel normal pada binade $[2^{24},2^{25})$? Apakah $2^{24}+3$ terwakili?

### C. Binary64

**21.** Sebutkan tiga field binary64 dan presisi normal.

**22.** Jika E=1027 pada nilai normal, berapa eksponen aktual?

**23.** Untuk s=0,E=1023,F=$2^{51}$, dekode nilainya.

**24.** Encode -2.25 sebagai s,E,F.

**25.** Normalisasi 0.625, tentukan E dan F binary64.

**26.** Dekode word 0x4008000000000000.

**27.** Dekode word 0xBFF8000000000000.

**28.** Tentukan jarak tetangga pada binade $[2^{53},2^{54})$. Apakah $2^{53}+2$ dan $2^{53}+3$ representabel?

**29.** Tulis byte big-endian dan little-endian word 0x4008000000000000.

**30.** Mengapa nama long double tidak menetapkan satu pola bit universal pada seluruh implementasi C?

### D. Subnormal

**31.** Tentukan formula binary32 untuk E=0 dan F>0.

**32.** Dekode word 0x00000005.

**33.** Dekode word 0x80000002.

**34.** Tentukan jumlah subnormal positif binary32.

**35.** Tentukan jarak antara maksimum subnormal positif dan minimum normal positif binary64.

**36.** Jika N adalah minimum normal binary64, apakah N/4 dapat direpresentasikan? Berikan F.

**37.** Untuk binary32, hitung F subnormal yang mewakili $2^{-128}$.

**38.** Mengapa E=0 pada subnormal tidak boleh menggunakan eksponen -127 untuk binary32?

**39.** Jika r=3d/8 dengan d minimum subnormal positif, apa hasil nearest pada kisi subnormal? Berapa galat relatif jika r>0?

**40.** Beri alasan bahwa perbedaan N+d dengan N pada binary32 bisa hilang pada model FTZ.

### E. Nol, tak hingga, NaN

**41.** Klasifikasikan 0x00000000 dan 0x80000000 pada binary32.

**42.** Apakah +0 dan -0 sama dalam perbandingan numerik biasa? Apakah pola bit sama?

**43.** Tentukan hasil nominal IEEE default pembagian $-1/(+0)$ dan $1/(-0)$.

**44.** Klasifikasikan binary32 0x7F800000 dan 0xFF800000.

**45.** Klasifikasikan 0x7FC01234. Mengapa word ini bukan tak hingga?

**46.** Pada konvensi bit quiet modern, klasifikasikan pola 0x7F800003 sebagai quiet atau signaling. Apakah pengamatan pola mentah saja membuktikan flag invalid akan timbul pada semua API?

**47.** Apa kelas hasil nominal dari $0/0$ dan $+\infty+(-\infty)$ pada operasi IEEE default?

**48.** Apakah predikat kesamaan numerik biasa untuk NaN dengan dirinya benar? Mengapa perbandingan biasa tidak mencukupi untuk mengurutkan semua pola?

**49.** Mengapa propagasi payload NaN tidak boleh diasumsikan sebagai salinan bit sempurna pada seluruh operasi dan sistem?

**50.** Sebutkan perbedaan antara format arithmetic, bitfield representasi, binding bahasa dan byte order memori.

## Pembahasan latihan

### A. Bentuk normal

**1.** 25 biner adalah 11001, sehingga $1.1001_2\cdot2^4$.

**2.** $0.375=3/8=0.011_2=1.1_2\cdot2^{-2}$.

**3.** Magnitudo 11.5 adalah $1011.1_2$. Bentuk normal $-1.0111_2\cdot2^3$.

**4.** Karena p=3 termasuk bit 1, dua bit pecahan bebas. Significand: 1, 1.25, 1.5 dan 1.75.

**5.** Kalikan nilai pada latihan 4 dengan 2. Daftar: 2, 2.5, 3, 3.5.

**6.** $\Delta_e=2^{e-(p-1)}=2^{-2-4}=1/64$.

**7.** Ada 6 eksponen dan $2^3=8$ significand pada tiap binade. Total 48.

**8.** Minimum $2^{-3}=1/8$. Maksimum $(2-2^{-3})2^2=(15/8)4=15/2=7.5$.

**9.** Untuk e=3 dan p=3, jarak $2^{3-2}=2$, nilai yang terwakili 8, 10, 12, 14. Nilai 9 berada antara 8 dan 10.

**10.** Jarak normal bertambah menurut $2^{e-(p-1)}$ untuk p tetap. Eksponen lebih besar berarti rentang magnitudo lebih besar, sering dengan jarak absolut lebih besar.

### B. Binary32

**11.** 1 bit tanda, 8 eksponen, 23 pecahan, presisi normal 24.

**12.** $100-127=-27$.

**13.** $3=1.1_2\cdot2^1$. s=0, E=128, F=$2^{22}$.

**14.** $-0.75=-1.1_2\cdot2^{-1}$. s=1, E=126, F=$2^{22}$.

**15.** m=1, e=132-127=5. Nilai 32.

**16.** $m=1+1/2=1.5$, e=-2. Nilai $-1.5/4=-0.375$.

**17.** Word 0x3F000000 memiliki s=0,E=126,F=0. Normal, nilai $2^{-1}=0.5$.

**18.** Word 0xC0400000 memiliki s=1,E=128,F=$2^{22}$. Normal, nilai -3.

**19.** E=1 memberi -126; E=254 memberi 127.

**20.** Jarak $2^{24-23}=2$. Nilai $2^{24}+3$ berada pada posisi ganjil dalam interval ini dan tidak terwakili.

### C. Binary64

**21.** Tanda satu bit, eksponen 11, pecahan 52; presisi normal 53.

**22.** $1027-1023=4$.

**23.** $m=1+2^{-1}=1.5$, e=0, nilai 1.5.

**24.** $-2.25=-1.001_2\cdot2^1$. s=1,E=1024,F=$2^{49}$.

**25.** $0.625=0.101_2=1.01_2\cdot2^{-1}$. s=0,E=1022,F=$2^{50}$.

**26.** s=0,E=1024,F=$2^{51}$. Nilai $1.5\cdot2=3$.

**27.** s=1,E=1023,F=$2^{51}$. Nilai -1.5.

**28.** Jarak $2^{53-52}=2$. $2^{53}+2$ terwakili; $2^{53}+3$ tidak.

**29.** Big-endian: 40 08 00 00 00 00 00 00. Little-endian: 00 00 00 00 00 00 08 40.

**30.** Implementasi dapat memakai format extended, binary128, atau pilihan yang diizinkan binding yang berlaku. Bahkan pemetaan Annex F bersyarat; bitfield tidak dapat disimpulkan hanya dari nama tipe.

### D. Subnormal

**31.** $x=(-1)^s F2^{-149}$. Tidak ada bit 1 implisit.

**32.** s=0,E=0,F=5, jadi $5\,2^{-149}$.

**33.** s=1,E=0,F=2, jadi $-2\,2^{-149}=-2^{-148}$.

**34.** Semua pecahan nonnol dari 1 sampai $2^{23}-1$, jumlah $2^{23}-1$.

**35.** Selisih tepat $2^{-1074}$, karena maksimum subnormal adalah $2^{-1022}-2^{-1074}$.

**36.** Ya. $N/4=2^{-1024}=2^{50}\cdot2^{-1074}$, sehingga F=$2^{50}$.

**37.** $2^{-128}/2^{-149}=2^{21}$, jadi F=$2^{21}$ dalam field pecahan.

**38.** Pada kode E=0, rumus kelas subnormal memakai eksponen efektif minimum normal -126 dan leading bit 0. Jika memakai -127, transisi dari subnormal maksimum ke normal minimum tidak memenuhi kisi yang ditentukan format.

**39.** Nilai 3d/8 lebih dekat ke nol daripada d, sehingga hasil nol. Galat absolut r, relatif $r/r=1$ atau 100 persen.

**40.** Selisih eksak d merupakan subnormal. Jika model FTZ menggantikan keluaran subnormal menjadi nol, informasi selisih hilang. Gradual underflow mempertahankan d tepat.

### E. Nol, tak hingga, NaN

**41.** Keduanya nol. Pola pertama +0, kedua -0.

**42.** Sama secara perbandingan numerik biasa, tetapi pola tanda berbeda.

**43.** Kedua pembagian menghasilkan tak hingga negatif menurut aturan tanda default IEEE; ini bukan operasi bilangan real biasa.

**44.** +∞ dan -∞, sebab eksponen seluruh bit 1 dan pecahan 0.

**45.** NaN quiet pada konvensi binary32 modern. Eksponen seluruh bit 1, pecahan nonnol (dan bit quiet paling tinggi 1); tak hingga memerlukan pecahan nol.

**46.** Pola NaN signaling dalam konvensi bit quiet modern karena F nonnol dan bit tertinggi pecahan nol. Ini tidak membuktikan respons invalid flag pada seluruh API, karena binding bahasa, dukungan sNaN, operasi tertentu dan lingkungan penting.

**47.** Kedua operasi invalid tersebut menghasilkan quiet NaN dalam penanganan default dengan tujuan floating-point.

**48.** Kesamaan numerik biasa tidak benar untuk NaN. Relasinya unordered; perbandingan numerik bukan urutan total seluruh representasi. Diperlukan aturan total-order tersendiri bila diinginkan.

**49.** Dukungan dan pilihan payload dapat berbeda, terutama bila dua NaN menjadi operand, perubahan presisi, atau suatu operasi tidak mempropagasi NaN biasa. K21 background menyatakan batas propagasi payload.

**50.** Format aritmetika menetapkan kelas nilai, presisi dan rentang; field menyatakan pengkodean logis; binding bahasa menentukan tipe/operasi yang tersedia; byte order menentukan urutan byte pada penyimpanan atau protokol.

## Evaluasi mandiri

**E1.** Buat model normal biner dengan p=5, eksponen dari -4 sampai 2. Turunkan jumlah bilangan positif normal, minimum, maksimum dan jarak pada e=1.

**E2.** Encode 18.75 dalam binary32: beri bentuk normal, s,E,F dan word heksadesimal. Dekode kembali.

**E3.** Decode binary32 word 0xBE200000. Tunjukkan nilai eksponen, pecahan dan nilai eksak.

**E4.** Encode binary64 nilai -12.5, lalu berikan byte big-endian dan little-endian.

**E5.** Bandingkan ketelitian bilangan bulat binary32 dan binary64 pada $2^{25}+1$. Apakah tepat pada keduanya? Berikan alasan.

**E6.** Turunkan secara simbolis selisih maksimum subnormal positif dan minimum normal positif untuk format biner dengan p bit presisi dan eksponen minimum e_min.

**E7.** Jika binary64 d=$2^{-1074}$, tentukan kelas dan representabilitas hasil $2d$, $d/2$, dan $N-2d$ dengan N minimum normal positif.

**E8.** Sebuah prosedur memeriksa x=+0 dan y=-0 lalu menganggap $1/x$ dan $1/y$ harus sama. Nilai apa hasilnya pada IEEE default, dan mengapa inferensi itu gagal?

**E9.** Klasifikasikan binary64 0x7FF0000000000000, 0xFFF0000000000000, 0x7FF8000000000001 dan 0x0000000000000010. Beri alasan dengan field.

**E10.** Sebuah klaim berbunyi “Karena perangkat menyebut float dan double, keduanya selalu binary32/64; semua operasi yang melihat NaN memicu invalid dan mempropagasi payload sama; FTZ adalah cara IEEE standar memberikan semua hasil kecil.” Koreksi ketiga bagian itu berdasarkan bab.

## Pembahasan evaluasi

**E1.** Ada 7 eksponen, 16 significand pada setiap binade, sehingga 112 bilangan positif normal. Minimum $2^{-4}=1/16$. Maksimum $(2-2^{-4})2^2=31/4=7.75$. Jarak pada e=1 adalah $2^{1-4}=1/8$.

**E2.** $18.75=10010.11_2=1.001011_2\cdot2^4$. s=0,E=131. Pecahan bit 001011 disusul nol, sehingga:

```math
F=2^{20}+2^{18}+2^{17}=1441792.
```

Word 0x41960000. Dekode $1+F/2^{23}=1.171875$, kalikan 16 menghasilkan 18.75.

**E3.** Word 0xBE200000 memiliki s=1,E=124,F=$2^{21}$. Eksponen -3, significand 1.25, nilai $-1.25/8=-5/32=-0.15625$.

**E4.** $-12.5=-1100.1_2=-1.1001_2\cdot2^3$. s=1,E=1026,F=$2^{51}+2^{48}$. Word 0xC029000000000000. Big-endian: C0 29 00 00 00 00 00 00; little-endian: 00 00 00 00 00 00 29 C0.

**E5.** Pada e=25, jarak binary32 $2^{25-23}=4$, sehingga bilangan $2^{25}+1$ tidak berada pada kisi. Pada binary64, seluruh bilangan bulat hingga $2^{53}$ tepat, termasuk $2^{25}+1$.

**E6.** Subnormal positif mempunyai significand pecahan antara $2^{-(p-1)}$ dan $1-2^{-(p-1)}$ pada eksponen minimum. Maksimum subnormal $(1-2^{-(p-1)})2^{e_{\min}}$. Minimum normal $2^{e_{\min}}$. Selisihnya:

```math
2^{e_{\min}}-
(1-2^{-(p-1)})2^{e_{\min}}
=2^{e_{\min}-(p-1)}.
```

Ini sama dengan minimum positif subnormal.

**E7.** $2d$ subnormal positif, tepat dengan F=2. $d/2$ tidak terwakili; merupakan titik tengah dari 0 dan d. $N-2d$ subnormal positif yang tepat dengan F=$2^{52}-2$.

**E8.** $1/(+0)=+\infty$ dan $1/(-0)=-\infty$ dalam operasi IEEE default. Kesamaan numerik nol tidak memaksa semua operasi mempunyai hasil sama karena tanda nol turut dipakai pada pembagian.

**E9.** Kedua word pertama mempunyai E=2047, F=0, tanda 0 dan 1: +∞ dan -∞. Word ketiga E=2047, F nonnol dengan bit quiet teratas 1: quiet NaN dalam konvensi modern. Word keempat E=0, F=16: subnormal positif $16\cdot2^{-1074}=2^{-1070}$.

**E10.** Nama tipe saja bukan bukti format pada semua implementasi; Annex F C yang bersyarat menetapkan pemetaan tertentu. Quiet NaN tidak selalu memicu invalid hanya karena merupakan operand, dan signaling, payload, perbandingan dan operasi khusus mempunyai ketentuan serta batas dukungan masing-masing. FTZ adalah kebijakan yang membuang sebagian hasil kecil; gradual underflow menyediakan subnormal dan berbeda secara numerik. Perangkat yang mengklaim semantik IEEE untuk suatu operasi perlu diuji pada konfigurasi yang relevan.

## Rangkuman

Floating-point normal menyandikan significand dan eksponen. Binary32 memiliki presisi normal 24 dan binary64 53. Pola eksponen khusus memisahkan kelas normal dari subnormal, dua nol, tak hingga dan NaN. Jarak antar nilai normal mengikuti binade, sedangkan subnormal menyediakan kisi halus tetap mendekati nol. Mode dan binding nyata harus diperiksa; bitfield logis berbeda dari byte order dan aturan bahasa.

### Kredit sumber

K21 IEEE 754-2019 metadata resmi dan nonnormative WG background beserta NaN Propagation dan exceptions; K22 Oracle Ch2/Ch4 serta Goldberg reprint 1991 sebagaimana disebut pada bagian terkait; K23 WG14 N3096 draf C2023 Annex F.2–F.3. Tidak ada klaim audit teks normatif penuh IEEE 754-2019, atau kesesuaian suatu prosesor/kompilator yang belum diuji. Semua derivasi, contoh bit dan latihan adalah bahan ajar orisinal.
