# Bab 4.1 C — Perluasan ekspresi rasional dan penyebut bersama terkecil

**Sumber akademik:** R2 Ellis–Burzynski (2009/PDF 2010), §8.5 hlm. 568–581 (PDF 576–589 hingga heading §8.6), jawaban hlm. 642–645. Visual hlm. 571,577,580 memeriksa contoh pembilang/penyebut target, faktor yang tidak membagi dan review. LCD (*least common denominator*, penyebut bersama terkecil) terkait kelipatan bersama terkecil di Bab 0.2–0.3; kredit kata *least*, *common*, *denominator* telah dibahas pada 0.3.

Perluasan di sini adalah kebalikan reduksi Bab 4.1 A, dan akan dipakai pada penjumlahan. Penjelasan dan latihan dibuat baru.

## 1. Mengapa perlu memperbesar pecahan yang sudah sederhana?

Pecahan $2/3$ biasanya dipertahankan karena sudah rendah. Tetapi untuk menjumlahkannya dengan $5/8$, penyebut 3 dan 8 berbeda. Kita dapat menulis $2/3=16/24$ dan $5/8=15/24$ karena masing-masing dikali 1, masing-masing oleh $8/8$ dan $3/3$. Sekarang subbagian sama ukuran 1/24 sehingga numerator dapat dijumlah.

Dalam pecahan polinomial, ide yang sama berlaku. Namun faktor pengali dapat nol untuk beberapa nilai peubah. Karena itu memperluas ekspresi rasional bisa mempersempit domain jika dilakukan tanpa memelihara kondisi. Contoh:

```math
\frac25=\frac{2x}{5x}\quad (x\ne0).
```

Di $x=0$ kiri 2/5, kanan 0/0. Jadi bentuk kanan bukan ekspresi yang identik sebagai fungsi pada seluruh real kecuali ditambahkan penanganan khusus.

Untuk polinomial $P,Q,K$ dan input yang membuat $Q,K\ne0$:

```math
\frac PQ\cdot\frac KK=\frac{PK}{QK}.
```

Bukti sah karena $K/K=1$. Syarat $K$ bukan cukup “bukan polinomial nol”; pada titik tertentu nilainya harus nonnol. Perluasan dan reduksi adalah proses kebalikan hanya pada domain yang sama-sama sah.

## 2. Menentukan pembilang baru dari denominator target

Jika diketahui $\frac PQ=\frac N T$ dan $T=QK$, maka $N=PK$. Cara menemukan $K$ adalah membagi denominator target dengan denominator asal (secara aljabar, bukan selalu evaluasi numerik). Jika $K$ polinomial, kedua bentuk memiliki struktur denominator yang sesuai. Cek dengan mengalikan kembali $QK=T$. Ini tidak sama dengan menebak koefisien baru.

Contoh angka: ubah $-7/9$ ke denominator 63. Faktor $K=63/9=7$, sehingga $N=-49$. Cek $-49/63=-7/9$. Contoh denominator monomial:

```math
\frac{3a}{4xy^2}=\frac{N}{20x^3y^5z}.
```

$K=5x^2y^3z$, maka $N=15ax^2y^3z$. Domain awal $x,y\ne0$; target menggunakan juga $z\ne0$. Jika $z=0$, bentuk target tidak ada dan asal tetap mungkin hidup. Laporkan kesetaraan pada $x,y,z\ne0$.

Berikut target yang tidak terlihat langsung:

```math
\frac{-4t+3}{t-5}=\frac{N}{t^2-3t-10}.
```

Faktorkan denominator target $(t-5)(t+2)$, maka $K=t+2$, $N=(-4t+3)(t+2)=-4t^2-5t+6$ pada $t\ne5,-2$.

Jika numerator polinomial $(2u+5)$ yang belum dikembangkan dan denominator target $6u^2+19u+10=(3u+2)(2u+5)$, dari $\frac{u-2}{3u+2}$ diperoleh $N=(u-2)(2u+5)=2u^2+u-10$. Domain $u\ne-2/3,-5/2$. Faktorisasi nonmonik Bab 3.2 E dipakai untuk membaca faktor $K$.

Jika target membalik tanda denominator, faktor $K=-1$:

```math
\frac{3x-2}{7-x}=\frac{-3x+2}{x-7},\quad x\ne7.
```

Tidak perlu memperluas dengan faktor variabel. Tanda berubah pada seluruh numerator. Memfaktorkan −1 dari denominator tidak mengubah nilainya; setelah itu, pindahkan minus dengan teorema tanda quotient.

Jika asal berupa polinomial, $5u=5u/1$. Untuk target denominator $6u^2(u+3)$, pembilang $30u^3(u+3)$, target sah pada $u\ne0,-3$. Bentuk asal semua real. Jangan mengklaim target menggantikan asal tanpa batas.

## 3. Denominator baru dari numerator target dan kasus yang tidak dapat diperluas

Misal

```math
\frac{3x}{x+2}=\frac{3x^2-15x}{N}.
```

Faktor numerator baru $3x(x-5)$; faktor pengali $K=x-5$ dan denominator baru $N=(x+2)(x-5)$. Domain kesetaraan $x\ne-2,5$. Pada $x=0$ kedua numerator nol dan denominator tidak nol, sehingga 0 sah. Ketika mencari faktor secara simbolik dari identitas polinomial $3xK=3x(x-5)$, jangan menambahkan $x\ne0$ sebagai larangan akhir; syarat hanya dari denominator aktual. Identifikasi $K$ berlaku sebagai identitas polinomial, bukan pembagian numerik pada $x=0$.

Jika numerator asal polinomial nol, numerator target juga harus polinomial nol agar setara; dalam kasus itu, banyak denominator nonnol berbeda mungkin cocok. Tidak ada informasi untuk menentukan satu denominator unik dari numerator nol saja.

### Target denominator bukan kelipatan polinomial

Untuk

```math
\frac{3a}{b^2}=\frac{N}{b^3-4b}
```

denominator target $b(b-2)(b+2)$ tidak memiliki faktor $b^2$. Jika ingin pecahan dengan numerator **polinomial**, tidak ada $N(a,b)$ yang memenuhi identitas, karena perkalian silang memberi $b^2N=3ab(b^2-4)$, sehingga $bN=3a(b^2-4)$ sebagai identitas; substitusi $b=0$ memberi $0=-12a$ untuk semua $a$, mustahil.

Pada domain $b\ne0,\pm2$, numerator ekuivalen dapat ditulis sebagai ekspresi rasional $N=3a(b^2-4)/b$, tetapi itu bukan polinomial. Ini bukan prosedur perluasan sederhana yang diminta.

Pada kasus umum, bila numerator asal memiliki faktor yang dapat dibagi, mungkin target bukan kelipatan denominator asal tetapi tetap dapat dibangun dari **bentuk tereduksi**. Contoh $(x+3)/(x+3)=1$ dengan $x\ne-3$ dapat ditulis $(x-2)/(x-2)$ pada domain irisan $x\ne-3,2$. Ini tidak membuat denominator target kelipatan denominator asal; reduksi dulu lalu perluasan berbeda dari membangun langsung melalui satu polinomial $K$.

**Epistemologi:** tidak ada faktor polynomial yang diminta adalah pernyataan aljabar tentang keterbagian, bukan kegagalan kita mencoba beberapa faktor. Buktikan dengan ekspansi, faktor prima/polinomial, atau substitusi yang menghasilkan kontradiksi identitas. Jika ingin ekuivalensi sebagai fungsi dengan domain yang sama, laporkan cabang tambahan; jangan menyembunyikannya.

## 4. Penyebut bersama dan LCD: “terkecil” menurut apa?

Untuk beberapa pecahan $P_i/Q_i$, penyebut bersama adalah polinomial $L$ yang dapat dibagi oleh setiap $Q_i$ dengan hasil bagi polinomial. Artinya $L=Q_iK_i$. Perluas setiap pecahan dengan $K_i/K_i$. Pada domain bersama asli, jika $L$ hanya mempunyai faktor yang diperlukan (LCD), ia tidak memperkenalkan akar denominator baru di luar gabungan larangan asli.

Dalam aritmetika, LCD adalah KPK positif dari denominator integer. Contoh denominator 14,21,30 mempunyai prima $14=2\cdot7$, $21=3\cdot7$, $30=2\cdot3\cdot5$. Ambil pangkat maksimum, $2\cdot3\cdot5\cdot7=210$.

Dalam aljabar, LCD adalah kelipatan bersama polinomial nonnol dengan derajat minimum. Pada polinomial satu peubah dengan koefisien rasional atau real, faktor tak terurai menentukan kelipatan. Untuk contoh dasar ini kita memakai faktorisasi yang sudah tersedia dan, agar koefisien integer nyaman, memilih KPK positif dari koefisien numerik.

Dalam medan rasional, faktor konstan nonnol adalah unit; misalnya 6x dan x berbeda faktor konstan tapi sama derajat dan kelipatan secara rasional. Tidak ada “nilai numerik terkecil” LCD pada semua $x$. Pilihan normalisasi koefisien positif/integer adalah konvensi yang sesuai buku sumber; derajat minimum dan faktor pangkat adalah hal utama.

Apabila factorization tersedia sebagai

```math
Q_1=c_1 F_1^{a_1}F_2^{b_1}\cdots,\quad
Q_2=c_2 F_1^{a_2}F_2^{b_2}\cdots,
```

setiap kelipatan bersama membutuhkan setidaknya $\max(a_1,a_2)$ untuk faktor $F_1$, dst. Mengambil maksimum tiap faktor cukup karena setiap denominator membagi produk itu. Maka produk tersebut dengan KPK koefisien integer adalah LCD menurut konvensi.

Bukti keunikan faktorisasi polinomial lengkap berada di aljabar lanjutan; untuk keluarga faktor yang kita pakai, dapat memeriksa keterbagian secara langsung. Jangan mengambil minimum (itu FPB) atau mengalikan semua denominator tanpa menghapus duplikasi faktor.

### Menemukan LCD menurut keluarga

- Denominator $u^2$, $u^5$, $7uv$: LCD $7u^5v$, domain $u,v\ne0$.
- $8a^3b^2$, $12ab^5$, $18a^2$: KPK koefisien 72, pangkat maksimum $a^3b^5$, LCD $72a^3b^5$.
- $(x-2)^2$, $(x-2)(x+3)$, $(x-5)^3$: LCD $(x-2)^2(x+3)(x-5)^3$, domain $x\ne2,-3,5$.
- $x^2-9=(x-3)(x+3)$, $x^2-6x+9=(x-3)^2$, $x^2+5x+6=(x+2)(x+3)$: LCD $(x-3)^2(x+3)(x+2)$.
- $4y^2-12y=4y(y-3)$, $(y-3)^2$, $6y^3-18y^2=6y^2(y-3)$: LCD $12y^2(y-3)^2$.
- $(2t-1)$ dan $(1-2t)$ bukan dua faktor tak terurai berbeda; keduanya berbeda tanda saja. LCD dapat dipilih $2t-1$. Keduanya memiliki akar $1/2$, bukan dua akar berbeda.

## 5. Mengubah dua atau tiga pecahan menjadi denominator sama

Contoh dengan monomial:

```math
\frac{3}{x^2},\quad\frac{-5}{4x^4}.
```

LCD $4x^4$, maka $K_1=4x^2,K_2=1$. Bentuk baru $12x^2/(4x^4)$ dan $-5/(4x^4)$, $x\ne0$.

Contoh dua faktor linear:

```math
\frac{2t+3}{t-4},\quad \frac{-5}{t+6}.
```

LCD $(t-4)(t+6)$, $K_1=t+6,K_2=t-4$. Bentuk baru:

```math
\frac{(2t+3)(t+6)}{(t-4)(t+6)},\quad
\frac{-5(t-4)}{(t-4)(t+6)}.
```

Domain bersama $t\ne4,-6$. Bentuk numerator boleh dikembangkan menjadi $2t^2+15t+18$ dan $-5t+20$ jika perlu.

Jika ada faktor sama dan satu pangkat lebih besar:

```math
\frac{3u}{u^2-7u+10},\quad\frac{2}{u^2-10u+25}.
```

Denominator $(u-2)(u-5)$ dan $(u-5)^2$. LCD $(u-2)(u-5)^2$. Faktor pertama perlu $(u-5)$, kedua perlu $(u-2)$. Hasil:

```math
\frac{3u(u-5)}{(u-2)(u-5)^2},\quad
\frac{2(u-2)}{(u-2)(u-5)^2},\quad u\ne2,5.
```

Tiga pecahan:

```math
\frac{x+2}{x^3+4x^2},\quad
\frac{3x}{x^3-9x},\quad
\frac{x-1}{(x-3)^2}.
```

Faktor lengkap:

```math
D_1=x^2(x+4),\quad D_2=x(x-3)(x+3),\quad D_3=(x-3)^2.
```

LCD $L=x^2(x+4)(x+3)(x-3)^2$ dan domain $x\ne0,-4,-3,3$. Pembilang baru berturut-turut $(x+2)(x+3)(x-3)^2$, $3x^2(x+4)(x-3)$, $(x-1)x^2(x+4)(x+3)$. Cek setiap $N_i$ berasal dari $P_i(L/D_i)$. Ini bentuk denominator sama, bukan penjumlahan dahulu; operasi tambah/kurang berikutnya hanya menggabungkan numerators.

## 6. Lima review sumber, termasuk jembatan garis

1. $m^2x^3-2mx^2+4mx=mx(mx^2-2x+4)$ dari faktor bersama.
2. $t^2-12t+35=(t-5)(t-7)$.
3. Garis melalui $(2,3)$ dan $(5,-3)$: kemiringan $m=(-3-3)/(5-2)=-2$. Gunakan $y=mx+b$; dari titik pertama $3=-4+b$, $b=7$. Maka $y=-2x+7$. Cek titik kedua memberi -3. Ini review bentuk slope-intercept; pembahasan garis lengkap menyusul 4.4.
4. $(y^2-4y-12)/(y-6)=(y-6)(y+2)/(y-6)=y+2$, $y\ne6$.
5. $\frac{x^2-8x+16}{x^2-2x-8}\div\frac{x^2+x-12}{x^2+3x}=\frac{(x-4)^2}{(x-4)(x+2)}\frac{x(x+3)}{(x+4)(x-3)}=\frac{x(x+3)(x-4)}{(x+2)(x+4)(x-3)}$, domain $x\ne4,-2,0,-3,-4,3$.

**Audit editorial:** contoh 8.63 hlm. 571 menyebut target numerator $5x^2-20x$, namun baris akhir mencetak $5x^2-20$ dan $N=5x^2-20$. Proses faktor $x-4$ yang benar menentukan denominator $N=(x+3)(x-4)$, domain $x\ne-3,4$; titik $x=0$ masih sah.

Soal 8.249 hlm. 577 memberi denominator target $b^3-b$ dari denominator asal $b^2$; bukan kelipatan polinomial dan numerator $2a$ tidak membatalkan kekurangan faktor $b$. Tidak ada numerator polinomial yang cocok secara umum; kita ajarkan keluarga ini melalui contoh baru dengan batasnya. Seluruh perluasan dan LCD membawa domain dan memperjelas pilihan koefisien.

## 7. Latihan bertingkat (143 soal)

### Tingkat I — Perluasan konstanta dan monomial

1. Tentukan $N$ sehingga $\frac{2}{3}=\frac N{6}$.
2. Tentukan $N$ sehingga $\frac{3}{4}=\frac N{12}$.
3. Tentukan $N$ sehingga $\frac{4}{5}=\frac N{20}$.
4. Tentukan $N$ sehingga $\frac{5}{6}=\frac N{30}$.
5. Tentukan $N$ sehingga $\frac{6}{3}=\frac N{18}$.
6. Tentukan $N$ sehingga $\frac{7}{4}=\frac N{8}$.
7. Tentukan $N$ sehingga $\frac{8}{5}=\frac N{15}$.
8. Tentukan $N$ sehingga $\frac{9}{6}=\frac N{24}$.
9. Tentukan $N$ sehingga $\frac{10}{3}=\frac N{15}$.
10. Tentukan $N$ sehingga $\frac{11}{4}=\frac N{24}$.
11. Tentukan $N$ sehingga $\frac{12}{5}=\frac N{10}$.
12. Tentukan $N$ sehingga $\frac{13}{6}=\frac N{18}$.
13. Tentukan $N$ sehingga $\frac{2x}{2y^{1}}=\frac N{4y^{3}z^{2}}$.
14. Tentukan $N$ sehingga $\frac{3x}{3y^{2}}=\frac N{9y^{5}z^{3}}$.
15. Tentukan $N$ sehingga $\frac{4x}{4y^{3}}=\frac N{16y^{7}z^{4}}$.
16. Tentukan $N$ sehingga $\frac{5x}{5y^{4}}=\frac N{10y^{9}z^{2}}$.
17. Tentukan $N$ sehingga $\frac{6x}{2y^{1}}=\frac N{6y^{7}z^{3}}$.
18. Tentukan $N$ sehingga $\frac{7x}{3y^{2}}=\frac N{12y^{4}z^{4}}$.
19. Tentukan $N$ sehingga $\frac{8x}{4y^{3}}=\frac N{8y^{6}z^{2}}$.
20. Tentukan $N$ sehingga $\frac{9x}{5y^{4}}=\frac N{15y^{8}z^{3}}$.
21. Tentukan $N$ sehingga $\frac{10x}{2y^{1}}=\frac N{8y^{6}z^{4}}$.
22. Tentukan $N$ sehingga $\frac{11x}{3y^{2}}=\frac N{6y^{8}z^{2}}$.
23. Tentukan $N$ sehingga $\frac{12x}{4y^{3}}=\frac N{12y^{5}z^{3}}$.
24. Tentukan $N$ sehingga $\frac{13x}{5y^{4}}=\frac N{20y^{7}z^{4}}$.
25. Tentukan $N$ sehingga $\frac{14x}{2y^{1}}=\frac N{4y^{5}z^{2}}$.
26. Tentukan $N$ sehingga $\frac{15x}{3y^{2}}=\frac N{9y^{7}z^{3}}$.
### Tingkat II — Faktor kelompok, trinomial dan numerator target

27. Tentukan $N$ sehingga $\frac{3x+1}{x-2}=\frac N{(x-2)(x+6)}$.
28. Tentukan $N$ sehingga $\frac{4x+1}{x-3}=\frac N{(x-3)(x+7)}$.
29. Tentukan $N$ sehingga $\frac{5x+1}{x-4}=\frac N{(x-4)(x+8)}$.
30. Tentukan $N$ sehingga $\frac{6x+1}{x-5}=\frac N{(x-5)(x+9)}$.
31. Tentukan $N$ sehingga $\frac{7x+1}{x-6}=\frac N{(x-6)(x+6)}$.
32. Tentukan $N$ sehingga $\frac{8x+1}{x-2}=\frac N{(x-2)(x+7)}$.
33. Tentukan $N$ sehingga $\frac{9x+1}{x-3}=\frac N{(x-3)(x+8)}$.
34. Tentukan $N$ sehingga $\frac{10x+1}{x-4}=\frac N{(x-4)(x+9)}$.
35. Tentukan $N$ sehingga $\frac{11x+1}{x-5}=\frac N{(x-5)(x+6)}$.
36. Tentukan $N$ sehingga $\frac{12x+1}{x-6}=\frac N{(x-6)(x+7)}$.
37. Tentukan $N$ sehingga $\frac{13x+1}{x-2}=\frac N{(x-2)(x+8)}$.
38. Tentukan $N$ sehingga $\frac{14x+1}{x-3}=\frac N{(x-3)(x+9)}$.
39. Tentukan $N$ sehingga $\frac{15x+1}{x-4}=\frac N{(x-4)(x+6)}$.
40. Tentukan $N$ sehingga $\frac{16x+1}{x-5}=\frac N{(x-5)(x+7)}$.
41. Tentukan $N$ sehingga $\frac{3x-1}{x+2}=\frac N{x^2+8x+12}$.
42. Tentukan $N$ sehingga $\frac{4x-1}{x+3}=\frac N{x^2+10x+21}$.
43. Tentukan $N$ sehingga $\frac{5x-1}{x+4}=\frac N{x^2+12x+32}$.
44. Tentukan $N$ sehingga $\frac{6x-1}{x+5}=\frac N{x^2+14x+45}$.
45. Tentukan $N$ sehingga $\frac{3x-1}{x+2}=\frac N{x^2+8x+12}$.
46. Tentukan $N$ sehingga $\frac{4x-1}{x+3}=\frac N{x^2+10x+21}$.
47. Tentukan $N$ sehingga $\frac{5x-1}{x+4}=\frac N{x^2+12x+32}$.
48. Tentukan $N$ sehingga $\frac{6x-1}{x+5}=\frac N{x^2+14x+45}$.
49. Tentukan $N$ sehingga $\frac{3x-1}{x+2}=\frac N{x^2+8x+12}$.
50. Tentukan $N$ sehingga $\frac{4x-1}{x+3}=\frac N{x^2+10x+21}$.
51. Tentukan $N$ sehingga $\frac{5x-1}{x+4}=\frac N{x^2+12x+32}$.
52. Tentukan $N$ sehingga $\frac{6x-1}{x+5}=\frac N{x^2+14x+45}$.
53. Tentukan $N$: $\frac{2x}{2x-1}=\frac N{2x^2+5x-3}$.
54. Tentukan $N$: $\frac{3x}{3x-1}=\frac N{3x^2+11x-4}$.
55. Tentukan $N$: $\frac{4x}{4x-1}=\frac N{4x^2+19x-5}$.
56. Tentukan $N$: $\frac{5x}{5x-1}=\frac N{5x^2+14x-3}$.
57. Tentukan $N$: $\frac{6x}{2x-1}=\frac N{2x^2+7x-4}$.
58. Tentukan $N$: $\frac{7x}{3x-1}=\frac N{3x^2+14x-5}$.
59. Tentukan $N$: $\frac{8x}{4x-1}=\frac N{4x^2+11x-3}$.
60. Tentukan $N$: $\frac{9x}{5x-1}=\frac N{5x^2+19x-4}$.
61. Tentukan $N$: $\frac{10x}{2x-1}=\frac N{2x^2+9x-5}$.
62. Tentukan $N$: $\frac{11x}{3x-1}=\frac N{3x^2+8x-3}$.
63. Tentukan $N$: $\frac{4x}{x+2}=\frac{4x^2-24x}{N}$.
64. Tentukan $N$: $\frac{5x}{x+3}=\frac{5x^2-35x}{N}$.
65. Tentukan $N$: $\frac{6x}{x+4}=\frac{6x^2-48x}{N}$.
66. Tentukan $N$: $\frac{7x}{x+5}=\frac{7x^2-63x}{N}$.
67. Tentukan $N$: $\frac{8x}{x+6}=\frac{8x^2-48x}{N}$.
68. Tentukan $N$: $\frac{9x}{x+2}=\frac{9x^2-63x}{N}$.
### Tingkat III — KPK numerik, LCD monomial dan polinomial

69. Tentukan $N$: $\frac{10x}{x+3}=\frac{10x^2-80x}{N}$.
70. Tentukan $N$: $\frac{11x}{x+4}=\frac{11x^2-99x}{N}$.
71. Tentukan $N$: $\frac{6x-1}{2-x}=\frac N{x-2}$.
72. Tentukan $N$: $\frac{7x-1}{3-x}=\frac N{x-3}$.
73. Tentukan $N$: $\frac{8x-1}{4-x}=\frac N{x-4}$.
74. Tentukan $N$: $\frac{9x-1}{5-x}=\frac N{x-5}$.
75. Tentukan $N$: $\frac{6x-1}{6-x}=\frac N{x-6}$.
76. Tentukan $N$: $\frac{7x-1}{2-x}=\frac N{x-2}$.
77. Tentukan $N$: $\frac{8x-1}{3-x}=\frac N{x-3}$.
78. Tentukan $N$: $\frac{9x-1}{4-x}=\frac N{x-4}$.
79. Cari LCD denominator 3, 2, 4.
80. Cari LCD denominator 4, 3, 5.
81. Cari LCD denominator 5, 4, 6.
82. Cari LCD denominator 6, 5, 7.
83. Cari LCD denominator 7, 6, 4.
84. Cari LCD denominator 8, 2, 5.
85. Cari LCD denominator 9, 3, 6.
86. Cari LCD denominator 10, 4, 7.
87. Cari LCD denominator 11, 5, 4.
88. Cari LCD denominator 12, 6, 5.
89. Cari LCD dari 2x^{1}y^{1} dan 2x^{2}y^{3}.
90. Cari LCD dari 3x^{2}y^{2} dan 3x^{3}y^{4}.
91. Cari LCD dari 4x^{3}y^{3} dan 4x^{4}y^{5}.
92. Cari LCD dari 5x^{4}y^{1} dan 5x^{5}y^{3}.
93. Cari LCD dari 6x^{1}y^{2} dan 2x^{6}y^{4}.
94. Cari LCD dari 2x^{2}y^{3} dan 3x^{2}y^{5}.
95. Cari LCD dari 3x^{3}y^{1} dan 4x^{3}y^{3}.
96. Cari LCD dari 4x^{4}y^{2} dan 5x^{4}y^{4}.
97. Cari LCD dari 5x^{1}y^{3} dan 2x^{5}y^{5}.
98. Cari LCD dari 6x^{2}y^{1} dan 3x^{6}y^{3}.
### Tingkat IV — Menyamakan denominator

99. Cari LCD dari $(x-2)^{2}$, $(x-2)(x+6)$, $(x-11)^{2}(x+6)$.
100. Cari LCD dari $(x-3)^{3}$, $(x-3)(x+7)$, $(x-12)^{3}(x+7)$.
101. Cari LCD dari $(x-4)^{4}$, $(x-4)(x+8)$, $(x-13)^{4}(x+8)$.
102. Cari LCD dari $(x-5)^{2}$, $(x-5)(x+9)$, $(x-14)^{5}(x+9)$.
103. Cari LCD dari $(x-2)^{3}$, $(x-2)(x+6)$, $(x-15)^{2}(x+6)$.
104. Cari LCD dari $(x-3)^{4}$, $(x-3)(x+7)$, $(x-11)^{3}(x+7)$.
105. Cari LCD dari $(x-4)^{2}$, $(x-4)(x+8)$, $(x-12)^{4}(x+8)$.
106. Cari LCD dari $(x-5)^{3}$, $(x-5)(x+9)$, $(x-13)^{5}(x+9)$.
107. Cari LCD dari $(x-2)^{4}$, $(x-2)(x+6)$, $(x-14)^{2}(x+6)$.
108. Cari LCD dari $(x-3)^{2}$, $(x-3)(x+7)$, $(x-15)^{3}(x+7)$.
109. Tulis $\frac{x+1}{(x-2)(x+7)}$ dan $\frac{2}{(x-2)(x-11)}$ dengan LCD.
110. Tulis $\frac{x+1}{(x-3)(x+8)}$ dan $\frac{2}{(x-3)(x-12)}$ dengan LCD.
111. Tulis $\frac{x+1}{(x-4)(x+9)}$ dan $\frac{2}{(x-4)(x-13)}$ dengan LCD.
112. Tulis $\frac{x+1}{(x-5)(x+10)}$ dan $\frac{2}{(x-5)(x-14)}$ dengan LCD.
113. Tulis $\frac{x+1}{(x-6)(x+7)}$ dan $\frac{2}{(x-6)(x-15)}$ dengan LCD.
114. Tulis $\frac{x+1}{(x-2)(x+8)}$ dan $\frac{2}{(x-2)(x-11)}$ dengan LCD.
115. Tulis $\frac{x+1}{(x-3)(x+9)}$ dan $\frac{2}{(x-3)(x-12)}$ dengan LCD.
116. Tulis $\frac{x+1}{(x-4)(x+10)}$ dan $\frac{2}{(x-4)(x-13)}$ dengan LCD.
117. Tulis $\frac{x+1}{(x-5)(x+7)}$ dan $\frac{2}{(x-5)(x-14)}$ dengan LCD.
118. Tulis $\frac{x+1}{(x-6)(x+8)}$ dan $\frac{2}{(x-6)(x-15)}$ dengan LCD.
119. Tulis $\frac{x+1}{(x-2)(x+9)}$ dan $\frac{2}{(x-2)(x-11)}$ dengan LCD.
120. Tulis $\frac{x+1}{(x-3)(x+10)}$ dan $\frac{2}{(x-3)(x-12)}$ dengan LCD.
### Latihan silang — Target tidak membagi, tiga pecahan, tanda dan review

121. Tentukan $N$ dari $\frac{4x^2}{7a^2}=\frac{N}{35a^4x}$.
122. Tentukan $N$ dari $\frac{5u}{u+2}=\frac{N}{u^2+4u+4}$.
123. Tentukan $N$ dari $\frac{6}{a^3}=\frac{N}{a^3(a+5)}$.
124. Tentukan $N$ dari $\frac{4y}{b^2}=\frac{N}{b^3-9b}$ sebagai polinomial.
125. Tentukan $N$ dari $\frac{4r}{a}=\frac N{a^4-9a^2}$.
126. Tentukan $N$ dari $-3x=N/[2x^3(y-5)]$.
127. Tentukan $N$ dari $\frac{u-3}{u+7}=\frac{u^2+2u-15}{N}$.
128. Tentukan denominator dari $\frac08=\frac0N$.
129. Cari LCD $3x^2(x-2)$, $5x(x-2)^2$, $6x^3$.
130. Cari LCD $4t^2-16t$, $t^2-8t+16$, $6t^3-24t^2$.
131. Cari LCD $x^2-4$, $x^2-3x+2$, $x^2-2x+1$.
132. Cari LCD $(x+1)^2(x-4)$, $(x-4)^3(x-5)$, $(x+1)(x-5)^2$.
133. Samakan denominator $5/a^2$ dan $3/(6a^4)$.
134. Samakan denominator $-3/b^2$ dan $b^2/(b-7)$.
135. Samakan denominator $4/(x^2+3x)$ dan $2/(x^2-9)$.
136. Samakan denominator $(x-3)/(2x^2+7x+3)$ dan $(x+1)/(5x^2+16x+3)$.
137. Samakan denominator $8/(7-u)$ dan $-5/(u-7)$.
138. Samakan denominator $3u/(u^3-5u^2)$, $7/(u^4-3u^3)$, $5/(u^2-6u+9)$.
139. Review FPB: faktorkan $n^2u^4+3nu^2-2nu$.
140. Review faktorkan $x^2-15x+56$.
141. Review garis melalui $(2,5)$ dan $(6,-3)$, bentuk slope-intercept.
142. Review reduksi $(u^2-u-20)/(u-5)$.
143. Review quotient $\frac{(x-2)^2}{(x-2)(x+4)}\div\frac{(x-5)(x+2)}{x(x+2)}$.

## 8. Pembahasan latihan

1. Faktor 2; $N=4$.
2. Faktor 3; $N=9$.
3. Faktor 4; $N=16$.
4. Faktor 5; $N=25$.
5. Faktor 6; $N=36$.
6. Faktor 2; $N=14$.
7. Faktor 3; $N=24$.
8. Faktor 4; $N=36$.
9. Faktor 5; $N=50$.
10. Faktor 6; $N=66$.
11. Faktor 2; $N=24$.
12. Faktor 3; $N=39$.
13. $K=2y^{2}z^{2}$; $N=4xy^{2}z^{2}$, $y,z\ne0$.
14. $K=3y^{3}z^{3}$; $N=9xy^{3}z^{3}$, $y,z\ne0$.
15. $K=4y^{4}z^{4}$; $N=16xy^{4}z^{4}$, $y,z\ne0$.
16. $K=2y^{5}z^{2}$; $N=10xy^{5}z^{2}$, $y,z\ne0$.
17. $K=3y^{6}z^{3}$; $N=18xy^{6}z^{3}$, $y,z\ne0$.
18. $K=4y^{2}z^{4}$; $N=28xy^{2}z^{4}$, $y,z\ne0$.
19. $K=2y^{3}z^{2}$; $N=16xy^{3}z^{2}$, $y,z\ne0$.
20. $K=3y^{4}z^{3}$; $N=27xy^{4}z^{3}$, $y,z\ne0$.
21. $K=4y^{5}z^{4}$; $N=40xy^{5}z^{4}$, $y,z\ne0$.
22. $K=2y^{6}z^{2}$; $N=22xy^{6}z^{2}$, $y,z\ne0$.
23. $K=3y^{2}z^{3}$; $N=36xy^{2}z^{3}$, $y,z\ne0$.
24. $K=4y^{3}z^{4}$; $N=52xy^{3}z^{4}$, $y,z\ne0$.
25. $K=2y^{4}z^{2}$; $N=28xy^{4}z^{2}$, $y,z\ne0$.
26. $K=3y^{5}z^{3}$; $N=45xy^{5}z^{3}$, $y,z\ne0$.
27. $K=x+6$; $N=(3x+1)(x+6)=3x^2+19x+6$; $x\ne2,-6$.
28. $K=x+7$; $N=(4x+1)(x+7)=4x^2+29x+7$; $x\ne3,-7$.
29. $K=x+8$; $N=(5x+1)(x+8)=5x^2+41x+8$; $x\ne4,-8$.
30. $K=x+9$; $N=(6x+1)(x+9)=6x^2+55x+9$; $x\ne5,-9$.
31. $K=x+6$; $N=(7x+1)(x+6)=7x^2+43x+6$; $x\ne6,-6$.
32. $K=x+7$; $N=(8x+1)(x+7)=8x^2+57x+7$; $x\ne2,-7$.
33. $K=x+8$; $N=(9x+1)(x+8)=9x^2+73x+8$; $x\ne3,-8$.
34. $K=x+9$; $N=(10x+1)(x+9)=10x^2+91x+9$; $x\ne4,-9$.
35. $K=x+6$; $N=(11x+1)(x+6)=11x^2+67x+6$; $x\ne5,-6$.
36. $K=x+7$; $N=(12x+1)(x+7)=12x^2+85x+7$; $x\ne6,-7$.
37. $K=x+8$; $N=(13x+1)(x+8)=13x^2+105x+8$; $x\ne2,-8$.
38. $K=x+9$; $N=(14x+1)(x+9)=14x^2+127x+9$; $x\ne3,-9$.
39. $K=x+6$; $N=(15x+1)(x+6)=15x^2+91x+6$; $x\ne4,-6$.
40. $K=x+7$; $N=(16x+1)(x+7)=16x^2+113x+7$; $x\ne5,-7$.
41. $K=x+6$, $N=(3x-1)(x+6)=3x^2+17x-6$; $x\ne-2,-6$.
42. $K=x+7$, $N=(4x-1)(x+7)=4x^2+27x-7$; $x\ne-3,-7$.
43. $K=x+8$, $N=(5x-1)(x+8)=5x^2+39x-8$; $x\ne-4,-8$.
44. $K=x+9$, $N=(6x-1)(x+9)=6x^2+53x-9$; $x\ne-5,-9$.
45. $K=x+6$, $N=(3x-1)(x+6)=3x^2+17x-6$; $x\ne-2,-6$.
46. $K=x+7$, $N=(4x-1)(x+7)=4x^2+27x-7$; $x\ne-3,-7$.
47. $K=x+8$, $N=(5x-1)(x+8)=5x^2+39x-8$; $x\ne-4,-8$.
48. $K=x+9$, $N=(6x-1)(x+9)=6x^2+53x-9$; $x\ne-5,-9$.
49. $K=x+6$, $N=(3x-1)(x+6)=3x^2+17x-6$; $x\ne-2,-6$.
50. $K=x+7$, $N=(4x-1)(x+7)=4x^2+27x-7$; $x\ne-3,-7$.
51. $K=x+8$, $N=(5x-1)(x+8)=5x^2+39x-8$; $x\ne-4,-8$.
52. $K=x+9$, $N=(6x-1)(x+9)=6x^2+53x-9$; $x\ne-5,-9$.
53. Target $(2x-1)(x+3)$, $N=2x(x+3)$, $x\ne\frac{1}{2},-3$.
54. Target $(3x-1)(x+4)$, $N=3x(x+4)$, $x\ne\frac{1}{3},-4$.
55. Target $(4x-1)(x+5)$, $N=4x(x+5)$, $x\ne\frac{1}{4},-5$.
56. Target $(5x-1)(x+3)$, $N=5x(x+3)$, $x\ne\frac{1}{5},-3$.
57. Target $(2x-1)(x+4)$, $N=6x(x+4)$, $x\ne\frac{1}{2},-4$.
58. Target $(3x-1)(x+5)$, $N=7x(x+5)$, $x\ne\frac{1}{3},-5$.
59. Target $(4x-1)(x+3)$, $N=8x(x+3)$, $x\ne\frac{1}{4},-3$.
60. Target $(5x-1)(x+4)$, $N=9x(x+4)$, $x\ne\frac{1}{5},-4$.
61. Target $(2x-1)(x+5)$, $N=10x(x+5)$, $x\ne\frac{1}{2},-5$.
62. Target $(3x-1)(x+3)$, $N=11x(x+3)$, $x\ne\frac{1}{3},-3$.
63. $K=x-6$, maka $N=(x+2)(x-6)$; $x\ne-2,6$, tetapi $x=0$ sah.
64. $K=x-7$, maka $N=(x+3)(x-7)$; $x\ne-3,7$, tetapi $x=0$ sah.
65. $K=x-8$, maka $N=(x+4)(x-8)$; $x\ne-4,8$, tetapi $x=0$ sah.
66. $K=x-9$, maka $N=(x+5)(x-9)$; $x\ne-5,9$, tetapi $x=0$ sah.
67. $K=x-6$, maka $N=(x+6)(x-6)$; $x\ne-6,6$, tetapi $x=0$ sah.
68. $K=x-7$, maka $N=(x+2)(x-7)$; $x\ne-2,7$, tetapi $x=0$ sah.
69. $K=x-8$, maka $N=(x+3)(x-8)$; $x\ne-3,8$, tetapi $x=0$ sah.
70. $K=x-9$, maka $N=(x+4)(x-9)$; $x\ne-4,9$, tetapi $x=0$ sah.
71. $K=-1$, $N=-6x+1$, $x\ne2$.
72. $K=-1$, $N=-7x+1$, $x\ne3$.
73. $K=-1$, $N=-8x+1$, $x\ne4$.
74. $K=-1$, $N=-9x+1$, $x\ne5$.
75. $K=-1$, $N=-6x+1$, $x\ne6$.
76. $K=-1$, $N=-7x+1$, $x\ne2$.
77. $K=-1$, $N=-8x+1$, $x\ne3$.
78. $K=-1$, $N=-9x+1$, $x\ne4$.
79. KPK positif: 12.
80. KPK positif: 60.
81. KPK positif: 60.
82. KPK positif: 210.
83. KPK positif: 84.
84. KPK positif: 40.
85. KPK positif: 18.
86. KPK positif: 140.
87. KPK positif: 220.
88. KPK positif: 60.
89. $2x^{2}y^{3}$; koefisien KPK, eksponen maksimum.
90. $3x^{3}y^{4}$; koefisien KPK, eksponen maksimum.
91. $4x^{4}y^{5}$; koefisien KPK, eksponen maksimum.
92. $5x^{5}y^{3}$; koefisien KPK, eksponen maksimum.
93. $6x^{6}y^{4}$; koefisien KPK, eksponen maksimum.
94. $6x^{2}y^{5}$; koefisien KPK, eksponen maksimum.
95. $12x^{3}y^{3}$; koefisien KPK, eksponen maksimum.
96. $20x^{4}y^{4}$; koefisien KPK, eksponen maksimum.
97. $10x^{5}y^{5}$; koefisien KPK, eksponen maksimum.
98. $6x^{6}y^{3}$; koefisien KPK, eksponen maksimum.
99. $(x-2)^{2}(x+6)(x-11)^{2}$, $x\ne2,-6,11$.
100. $(x-3)^{3}(x+7)(x-12)^{3}$, $x\ne3,-7,12$.
101. $(x-4)^{4}(x+8)(x-13)^{4}$, $x\ne4,-8,13$.
102. $(x-5)^{2}(x+9)(x-14)^{5}$, $x\ne5,-9,14$.
103. $(x-2)^{3}(x+6)(x-15)^{2}$, $x\ne2,-6,15$.
104. $(x-3)^{4}(x+7)(x-11)^{3}$, $x\ne3,-7,11$.
105. $(x-4)^{2}(x+8)(x-12)^{4}$, $x\ne4,-8,12$.
106. $(x-5)^{3}(x+9)(x-13)^{5}$, $x\ne5,-9,13$.
107. $(x-2)^{4}(x+6)(x-14)^{2}$, $x\ne2,-6,14$.
108. $(x-3)^{2}(x+7)(x-15)^{3}$, $x\ne3,-7,15$.
109. $L=(x-2)(x+7)(x-11)$. Pembilang baru $(x+1)(x-11)$ dan $2(x+7)$; keduanya berdenominator $L$, domain $x\ne2,-7,11$.
110. $L=(x-3)(x+8)(x-12)$. Pembilang baru $(x+1)(x-12)$ dan $2(x+8)$; keduanya berdenominator $L$, domain $x\ne3,-8,12$.
111. $L=(x-4)(x+9)(x-13)$. Pembilang baru $(x+1)(x-13)$ dan $2(x+9)$; keduanya berdenominator $L$, domain $x\ne4,-9,13$.
112. $L=(x-5)(x+10)(x-14)$. Pembilang baru $(x+1)(x-14)$ dan $2(x+10)$; keduanya berdenominator $L$, domain $x\ne5,-10,14$.
113. $L=(x-6)(x+7)(x-15)$. Pembilang baru $(x+1)(x-15)$ dan $2(x+7)$; keduanya berdenominator $L$, domain $x\ne6,-7,15$.
114. $L=(x-2)(x+8)(x-11)$. Pembilang baru $(x+1)(x-11)$ dan $2(x+8)$; keduanya berdenominator $L$, domain $x\ne2,-8,11$.
115. $L=(x-3)(x+9)(x-12)$. Pembilang baru $(x+1)(x-12)$ dan $2(x+9)$; keduanya berdenominator $L$, domain $x\ne3,-9,12$.
116. $L=(x-4)(x+10)(x-13)$. Pembilang baru $(x+1)(x-13)$ dan $2(x+10)$; keduanya berdenominator $L$, domain $x\ne4,-10,13$.
117. $L=(x-5)(x+7)(x-14)$. Pembilang baru $(x+1)(x-14)$ dan $2(x+7)$; keduanya berdenominator $L$, domain $x\ne5,-7,14$.
118. $L=(x-6)(x+8)(x-15)$. Pembilang baru $(x+1)(x-15)$ dan $2(x+8)$; keduanya berdenominator $L$, domain $x\ne6,-8,15$.
119. $L=(x-2)(x+9)(x-11)$. Pembilang baru $(x+1)(x-11)$ dan $2(x+9)$; keduanya berdenominator $L$, domain $x\ne2,-9,11$.
120. $L=(x-3)(x+10)(x-12)$. Pembilang baru $(x+1)(x-12)$ dan $2(x+10)$; keduanya berdenominator $L$, domain $x\ne3,-10,12$.
121. $N=20a^2x^3$ dengan $a,x\ne0$.
122. $N=5u(u+2)$, $u\ne-2$.
123. $N=6(a+5)$, $a\ne0,-5$.
124. Tidak mungkin: $bN=4y(b^2-9)$ sebagai identitas memberi 0=-36y saat b=0. Jika N boleh rasional, $N=4y(b^2-9)/b$, domain $b\ne0,\pm3$.
125. $K=a(a-3)(a+3)$; $N=4ra(a-3)(a+3)$, $a\ne0,\pm3$.
126. $N=-6x^4(y-5)$; $x\ne0,y\ne5$.
127. Target numerator $(u-3)(u+5)$; $N=(u+7)(u+5)$, $u\ne-7,-5$.
128. Tidak unik: setiap polinomial N nonnol memberi nilai nol pada domain N(input) nonnol. Agar domain semua real sama, pilih konstanta nonnol atau polinomial tanpa akar real.
129. $30x^3(x-2)^2$, $x\ne0,2$.
130. $12t^2(t-4)^2$ dari $4t(t-4),(t-4)^2,6t^2(t-4)$; domain $t\ne0,4$.
131. $(x-2)(x+2)(x-1)^2$, $x\ne2,-2,1$.
132. $(x+1)^2(x-4)^3(x-5)^2$, $x\ne-1,4,5$.
133. $L=6a^4$, pembilang $30a^2$ dan 3, $a\ne0$.
134. $L=b^2(b-7)$; pembilang $-3(b-7),b^4$, $b\ne0,7$.
135. $L=x(x+3)(x-3)$; pembilang $4(x-3),2x$, $x\ne0,-3,3$.
136. Faktor $(2x+1)(x+3)$ dan $(5x+1)(x+3)$. LCD $(2x+1)(5x+1)(x+3)$; pembilang $(x-3)(5x+1)$ dan $(x+1)(2x+1)$. Domain $x\ne-1/2,-1/5,-3$.
137. $L=u-7$, pembilang -8 dan -5, $u\ne7$.
138. $L=u^3(u-5)(u-3)^2$, pembilang $3u^2(u-3)^2$, $7(u-5)(u-3)$, $5u^3(u-5)$; $u\ne0,5,3$.
139. $nu(nu^3+3u-2)$.
140. $(x-7)(x-8)$.
141. $m=-2$, $b=9$, $y=-2x+9$.
142. $(u-5)(u+4)/(u-5)=u+4$, $u\ne5$.
143. $x(x-2)/[(x+4)(x-5)]$, $x\ne2,-4,5,-2,0$.

## 9. Evaluasi penguasaan (25 soal)

Target 20/25. Butir 2–8 dan 17–18 harus menunjukkan domain yang sah, butir 8 menuntut bukti ketika faktor tidak membagi. Kerjakan tanpa kunci. Gunakan faktorisasi dan pemeriksaan perkalian kembali, jangan hanya menebak LCD.

1. Tentukan N: $7/11=N/77$.
2. Tentukan N: $-3/(4x^2)=N/(12x^5y)$.
3. Tentukan N: $(x+3)/(x-2)=N/(x^2-7x+10)$.
4. Tentukan N: $5/(3u+2)=N/(3u^2+11u+6)$.
5. Tentukan N: $3x=N/[5x^2(x+2)]$.
6. Tentukan N: $2a/(a+6)=(2a^2+8a)/N$.
7. Tentukan N: $(4-x)/(x-9)=N/(9-x)$.
8. Tentukan apakah polinomial N ada untuk $5/(x^2)=N/(x^3-x)$.
9. Cari LCD 18,24,40.
10. Cari LCD $6a^4b^2$ dan $10a^3b^5$.
11. Cari LCD $(u-2)^3$, $(u-2)(u+5)$, $(u+5)^2(u-7)$.
12. Cari LCD $x^2-16$, $x^2-8x+16$, $x^2+6x+8$.
13. Cari LCD $3a(a-4)$, $4a^2(a-4)^2$, $6(a-4)^3$.
14. Samakan denominator $4/u^3$ dan $9/(2u^5)$.
15. Samakan denominator $6/(x+4)$ dan $1/(x-3)$.
16. Samakan denominator $x/(x^2+4x+4)$ dan $3/(x^2-4)$.
17. Samakan denominator $2y/(5-y)$ dan $4/(y-5)$.
18. Samakan denominator $1/[x(x+2)]$, $3/[x^2(x-5)]$, $2/(x-5)^2$.
19. Faktorkan $8x^2-10x$.
20. Faktorkan $t^2-17t+60$.
21. Garis melalui $(1,7)$ dan $(4,1)$, slope-intercept.
22. Reduksi $(x^2+6x+8)/(x+4)$.
23. Hitung $\frac{x^2-9}{x^2+x-12}\div\frac{x+3}{x-5}$.
24. Jika dua denominator hanya berbeda faktor -1, apakah perlu dikalikan keduanya menjadi kuadrat?
25. Apa alasan memilih LCD alih-alih mengalikan semua denominator?

## 10. Pembahasan evaluasi (buka sesudah selesai)

1. 49.
2. $-9x^3y$, $x,y\ne0$.
3. Target $(x-2)(x-5)$; $N=(x+3)(x-5)$, $x\ne2,5$.
4. Target $(3u+2)(u+3)$; $N=5(u+3)$, $u\ne-2/3,-3$.
5. $15x^3(x+2)$, $x\ne0,-2$.
6. $N=(a+6)(a+4)$, $a\ne-6,-4$, a=0 sah.
7. $N=x-4$, $x\ne9$.
8. Tidak: $xN=5(x^2-1)$ identitas mustahil di x=0. Numerator rasional $5(x^2-1)/x$ hanya di domain bersama $x\ne0,\pm1$.
9. 360.
10. $30a^4b^5$.
11. $(u-2)^3(u+5)^2(u-7)$.
12. $(x-4)^2(x+4)(x+2)$.
13. $12a^2(a-4)^3$.
14. $L=2u^5$; pembilang $8u^2,9$, $u\ne0$.
15. $L=(x+4)(x-3)$; pembilang $6(x-3),x+4$, $x\ne-4,3$.
16. $L=(x+2)^2(x-2)$; pembilang $x(x-2),3(x+2)$, $x\ne\pm2$.
17. $L=y-5$; pembilang $-2y,4$, $y\ne5$.
18. $L=x^2(x+2)(x-5)^2$, pembilang $x(x-5)^2$, $3(x+2)(x-5)$, $2x^2(x+2)$; $x\ne0,-2,5$.
19. $2x(4x-5)$.
20. $(t-5)(t-12)$.
21. $m=-2,b=9$, $y=-2x+9$.
22. $x+2$, $x\ne-4$.
23. $(x-5)/(x+4)$; $x\ne3,-4,-3,5$.
24. Tidak. Pilih salah satu sebagai LCD; ubah tanda numerator yang denominatornya dibalik.
25. LCD cukup menjadi kelipatan semua denominator dengan faktor maksimum, menghindari derajat/faktor berulang yang tidak diperlukan.

## 11. Ringkasan dan remediasi

Untuk kesalahan domain pengali nol, kembali §§1–2. Untuk numerator target/denominator target yang bukan kelipatan, §3. Jika keliru memilih pangkat minimum alih-alih maksimum, §4 dan Bab 0.2. Untuk penyamaan dua/tiga pecahan, §5. Berikutnya 4.1 D, menambah dan mengurangkan quotient berdenominator sama atau berbeda dengan LCD.

Audit paket: 143 latihan,25 evaluasi,168 pembahasan;154 identitas eksak melalui cross-multiplication,462 substitusi operand asli pada input sah,76 himpunan eksklusi real,38 pemeriksaan LCD numerik/monomial/polinomial, soal konsep, domain multipeubah dan review naratif diperiksa terpisah.
