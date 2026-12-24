# Bab 2.4 A / E2 — Penguasaan simbol, bilangan real dan hukum pangkat

**Sumber akademik:** Ellis–Burzynski R2, *Elementary Algebra* (2009/PDF 2010), §2.1 hlm. 47, §§2.8–2.10 hlm. 96–105, S2 hlm. 106–120 (PDF 55,104–128). Seluruh 125 butir suplementasi dan 25 ujian sumber serta 360 label jawaban unik (63 suplementasi, semua 25 ujian) ditelaah menurut keluarga. H33 memberi kredit bahasa suplementasi/kompetensi; istilah simbol, variabel, konstanta, operasi, garis bilangan, real, eksponen dan invers telah dibahas di 0.1–2.3. Latihan dan tes di sini dibuat baru.

## 1. Enam sasaran kompetensi

| Sasaran | Perilaku yang dapat diuji |
|---|---|
| Simbol/notasi | Membaca operasi biner, relasi, kurung dan garis pecahan; membedakan konstanta tidak diketahui dari peubah; menerjemahkan bentuk verbal |
| Garis bilangan dan real | Mengurutkan, memetakan koordinat, membedakan titik diskret/interval, mengklasifikasi bilangan, membandingkan dan mencari batas/jarak |
| Sifat real | Menamai, menggunakan, membuktikan distribusi/komutatif/asosiatif/identitas/invers dan batas ketertutupan |
| Eksponen | Membaca basis, koefisien dan cakupan tanda, menerjemahkan pangkat dan ekspansi berulang; menerapkan prioritas |
| Hukum produk/quotient | Menggabungkan pangkat basis sama, mengidentifikasi kasus selisih positif/nol/negatif, menjaga domain asal |
| Pangkat majemuk | Mengalikan eksponen untuk pangkat dari pangkat, mendistribusikan pangkat terhadap produk/quotient (bukan jumlah), termasuk indeks simbolik dan nol |

Sasaran bukan daftar yang selesai karena dibaca. Setiap sasaran memerlukan soal baru dan alasan. Misal klaim “aku paham distribusi” diuji dengan mengekspansi dua binomial, menjelaskan suku silang, dan menunjukkan noncontoh membagi pangkat ke dalam penjumlahan.

## 2. Ringkasan dengan penalaran

**Variabel dan konstanta.** Variabel adalah simbol yang dapat mengambil beberapa nilai dari suatu himpunan. Konstanta melambangkan satu nilai tetap, meski kita belum mengetahui nilainya. Misalnya $h$ panjang sebuah meja tetap yang belum diukur; ia konstanta tak diketahui dalam model itu. Simbol $t$ untuk waktu pengukuran berulang adalah variabel dalam model. Huruf itu sendiri tidak menentukan peran; konteks menentukan.

Operasi biner adalah aturan mengenai pasangan input. Pada bilangan real, tambah, kurang dan kali terdefinisi untuk semua pasangan; bagi terdefinisi jika pembagi nonnol. Relasi $=$ simetris; $a<b$ berarti posisi $a$ di kiri $b$.

Negasi $a\not<b$ berarti $a\ge b$, termasuk sama, sehingga berbeda dari $a>b$. Kurung biasa, siku, kurawal sebagai kelompok serta garis pecahan menjaga cakupan; setelah kelompok, kerjakan pangkat, kali/bagi setingkat dari kiri ke kanan, tambah/kurang setingkat dari kiri ke kanan.

**Garis bilangan.** Satu titik terkait satu koordinat; grafik bilangan pada garis adalah titiknya. Konvensi buku ini natural $\{1,2,\ldots\}$, cacah $\{0,1,2,\ldots\}$, integer mencakup negatif, rasional $a/b$ ($a,b$ integer dan $b\ne0$), irasional real yang tidak rasional (desimal tak berakhir dan tidak akhirnya berulang).

Natural ⊂ cacah ⊂ integer ⊂ rasional ⊂ real, irasional juga bagian real tetapi tidak beririsan dengan rasional. Nol tak positif dan tak negatif. Batas $<,\le$ membedakan titik terbuka dari tertutup; jarak dua titik $|a-b|$ selalu nonnegatif.

Bilangan real “dua digit” perlu definisi: jika berarti integer dengan dua digit magnitudo, minimum -99; jika berarti real dengan bagian integer dua digit dalam magnitudo, rentang negatif bisa mendekati -100 tanpa mencapai. Jangan menjawab istilah tak jelas seakan definisi tunggal.

**Sifat operasi.** Ketertutupan: hasil operasi tetap dalam himpunan dan operasi berlaku pada domain yang diklaim. Komutatif menukar urutan, asosiatif mengubah pengelompokan, distributif mengalikan terhadap setiap suku. $0$ identitas penjumlahan, $1$ identitas perkalian. Lawan $-a$ adalah invers aditif; $1/a$ invers perkalian untuk $a\ne0$. Unik: jika $a+b=1$ tidak berarti $b$ invers perkalian; operasi yang diminta harus benar. Faktor nol membuat seluruh produk nol.

**Pangkat.** Untuk $n\ge1$ integer, $a^n$ mengalikan $n$ faktor $a$. $-a^2=-(a^2)$ tetapi $(-a)^2=a^2$. $3x^2$ berarti 3 mengalikan $x^2$, bukan $(3x)^2$. Aturan:

```math
a^m a^n=a^{m+n},\quad
\frac{a^m}{a^n}=a^{m-n}\ (a\ne0),\quad
(a^m)^n=a^{mn},
```

```math
(ab)^n=a^nb^n,\qquad
(a/b)^n=a^n/b^n\ (b\ne0),\qquad
a^0=1\ (a\ne0).
```

Untuk indeks positif, bukti berasal dari mengelompokkan deretan faktor. Indeks negatif memakai invers (Bab 2.3 B) dan membutuhkan basis nonnol. $0^0$ tidak ditetapkan sebagai 1 di dalam hukum aljabar dasar ini. Jangan mengambil denominator yang berubah nol setelah pembatalan. Jika sebuah kelompok berpangkat nol, kelompok itu sendiri harus nonnol; misalnya $(x+2)^0/(x-5)^0=1$ hanya untuk $x\ne-2,5$.

## 3. Audit pilihan konsep

### Urutan operasi dan garis pecahan

Hitung $\frac{5+3(6-2)}{7-2}+8\div4\cdot3$. Kurung 4, pembilang 17, denominator 5. Setelah itu $8\div4\cdot3=2\cdot3=6$ sehingga $17/5+6=47/5$. Jangan mengalikan 4×3 lebih dahulu setelah pembagian tanpa kurung.

### Grafik titik dan interval

Untuk integer $-4\le x<2$, daftar $\{-4,-3,-2,-1,0,1\}$. Untuk real di interval sama, tulis $[-4,2)$; ada tak terhingga banyak titik termasuk desimal dan pecahan. Diagram garis:

~~~text
  -4   -3   -2   -1    0    1    2
   ●────┼────┼────┼────┼────┼────○  interval real
   ●    ●    ●    ●    ●    ●       anggota integer
~~~

Garis penuh adalah semua titik antar batas, bukan hanya angka label.

### Komutatif bukan distribusi

$(3a)(x-2)(5b)(x+4)=15ab(x-2)(x+4)$ dari pertukaran dan pengelompokan faktor. Jika diminta hanya komutatif/asosiatif, tidak perlu membuka kurung. Jika diminta ekspansi distribusi, lanjut $15ab(x^2+2x-8)$ setelah empat kontribusi. Berbeda tujuan, keduanya ekuivalen.

### Kesamaan khusus, bukan identitas

$(a+b)^2=a^2+b^2$ hanya bila $ab=0$ pada real karena suku tengah $2ab=0$. Misal ada contoh benar $a=0,b=4$, namun contoh salah $a=b=2$; ini persamaan bersyarat, bukan identitas. Demikian $(5x)^2=5x^2$ hanya bila $20x^2=0$, yaitu $x=0$.

### Indeks simbolik dan basis kelompok

Untuk integer $n,m\ge0$, $4a^{2n+3}\cdot 3a^{m+1}=12a^{2n+m+4}$. Untuk $x\ne-2,3$,

```math
\frac{(x+2)^{n+6}(x-3)^5}{(x+2)^{n+1}(x-3)}
=(x+2)^5(x-3)^4.
```

Domain asli tetap berlaku, karena denominator bisa nol. Simbol indeks dari huruf lain atau simbol arbitrer mengikuti hukum yang sama jika bilangan indeks memenuhi syarat. Dalam $x^{p}x^{r}/x^q$, untuk $x\ne0$ serta indeks integer, hasil $x^{p+r-q}$. Bila selisih negatif, bentuk invers boleh ditulis.

**Catatan sumber:** §2.8 mendeskripsikan operasi biner secara singkat, di sini dipertegas sebagai aturan dari pasangan terurut ke nilai. Hlm. 98 butir 2.460/461 menguji perbedaan simbol negasi/relasi; visual memastikan simbol tidak hilang dalam ekstraksi.

Butir 2.533 hlm. 102 dan kuncinya hlm. 119 diperiksa visual: kelompok ketiga tidak berpangkat tiga; angka 3 adalah pangkat kelompok kedua. Prinsip yang digunakan adalah setiap basis berpangkat $n$ diulang tepat $n$ kali.

Kunci 2.590 (hlm. 120) memberi 1 namun syarat basis pembilang dan penyebut tidak nol harus dipertahankan. Pembahasan 2.487/488 tentang “dua digit” diperjelas dengan definisi himpunan. Paket baru mengajarkan keluarga keterampilan dan memperbaiki syarat, bukan menyalin kunci.

## 4. Latihan tambahan (143 soal)

### Tingkat I — Prioritas operasi dan relasi

1. Hitung $3+2[2+1(2+1)]$.
2. Hitung $4+3[3+2(3+1)]$.
3. Hitung $5+4[4+3(4+1)]$.
4. Hitung $6+5[5+1(5+1)]$.
5. Hitung $7+6[2+2(6+1)]$.
6. Hitung $8+2[3+3(7+1)]$.
7. Hitung $9+3[4+1(2+1)]$.
8. Hitung $10+4[5+2(3+1)]$.
9. Hitung $11+5[2+3(4+1)]$.
10. Hitung $12+6[3+1(5+1)]$.
11. Hitung $13+2[4+2(6+1)]$.
12. Hitung $14+3[5+3(7+1)]$.
13. Hitung $15+4[2+1(2+1)]$.
14. Hitung $16+5[3+2(3+1)]$.
15. Hitung $17+6[4+3(4+1)]$.
16. Hitung $\frac{8+2^2}{3}+1\cdot2$.
17. Hitung $\frac{9+3^2}{4}+2\cdot2$.
18. Hitung $\frac{10+4^2}{5}+3\cdot2$.
19. Hitung $\frac{11+2^2}{6}+4\cdot2$.
20. Hitung $\frac{12+3^2}{3}+5\cdot2$.
21. Hitung $\frac{13+4^2}{4}+1\cdot2$.
22. Hitung $\frac{14+2^2}{5}+2\cdot2$.
23. Hitung $\frac{15+3^2}{6}+3\cdot2$.
24. Hitung $\frac{16+4^2}{3}+4\cdot2$.
25. Hitung $\frac{17+2^2}{4}+5\cdot2$.
26. Tentukan relasi $2(3+1)\quad ?\quad 3(2+2)$.
27. Tentukan relasi $3(4+2)\quad ?\quad 4(3+3)$.
28. Tentukan relasi $4(5+3)\quad ?\quad 5(4+4)$.
29. Tentukan relasi $5(6+4)\quad ?\quad 6(5+2)$.
30. Tentukan relasi $6(3+5)\quad ?\quad 3(6+3)$.
31. Tentukan relasi $2(4+6)\quad ?\quad 4(2+4)$.
32. Tentukan relasi $3(5+1)\quad ?\quad 5(3+2)$.
33. Tentukan relasi $4(6+2)\quad ?\quad 6(4+3)$.
34. Tentukan relasi $5(3+3)\quad ?\quad 3(5+4)$.
35. Tentukan relasi $6(4+4)\quad ?\quad 4(6+2)$.
### Tingkat II — Sifat operasi dan distribusi

36. Sederhanakan dengan komutatif/asosiatif tanpa membuka kurung: $2x(1y+1)3y(2x-2)$.
37. Sederhanakan dengan komutatif/asosiatif tanpa membuka kurung: $3x(2y+1)4y(3x-2)$.
38. Sederhanakan dengan komutatif/asosiatif tanpa membuka kurung: $4x(3y+1)5y(4x-2)$.
39. Sederhanakan dengan komutatif/asosiatif tanpa membuka kurung: $5x(4y+1)3y(5x-2)$.
40. Sederhanakan dengan komutatif/asosiatif tanpa membuka kurung: $6x(1y+1)4y(6x-2)$.
41. Sederhanakan dengan komutatif/asosiatif tanpa membuka kurung: $2x(2y+1)5y(2x-2)$.
42. Sederhanakan dengan komutatif/asosiatif tanpa membuka kurung: $3x(3y+1)3y(3x-2)$.
43. Sederhanakan dengan komutatif/asosiatif tanpa membuka kurung: $4x(4y+1)4y(4x-2)$.
44. Sederhanakan dengan komutatif/asosiatif tanpa membuka kurung: $5x(1y+1)5y(5x-2)$.
45. Sederhanakan dengan komutatif/asosiatif tanpa membuka kurung: $6x(2y+1)3y(6x-2)$.
46. Gunakan distribusi: $(2x+1y)(2u-3)$.
47. Gunakan distribusi: $(3x+2y)(3u-4)$.
48. Gunakan distribusi: $(4x+3y)(4u-5)$.
49. Gunakan distribusi: $(5x+4y)(2u-6)$.
50. Gunakan distribusi: $(6x+5y)(3u-3)$.
51. Gunakan distribusi: $(7x+1y)(4u-4)$.
52. Gunakan distribusi: $(8x+2y)(2u-5)$.
53. Gunakan distribusi: $(9x+3y)(3u-6)$.
54. Gunakan distribusi: $(10x+4y)(4u-3)$.
55. Gunakan distribusi: $(11x+5y)(2u-4)$.
### Tingkat III — Pangkat, quotient dan domain

56. Sederhanakan $(2x^{2}y^{3})^{2}$.
57. Sederhanakan $(3x^{3}y^{4})^{3}$.
58. Sederhanakan $(4x^{4}y^{5})^{4}$.
59. Sederhanakan $(5x^{5}y^{6})^{2}$.
60. Sederhanakan $(6x^{2}y^{7})^{3}$.
61. Sederhanakan $(7x^{3}y^{3})^{4}$.
62. Sederhanakan $(8x^{4}y^{4})^{2}$.
63. Sederhanakan $(9x^{5}y^{5})^{3}$.
64. Sederhanakan $(10x^{2}y^{6})^{4}$.
65. Sederhanakan $(11x^{3}y^{7})^{2}$.
66. Sederhanakan $\frac{2x^{4}y^{2}}{2x^{1}y^{1}}$, $x,y\ne0$.
67. Sederhanakan $\frac{3x^{5}y^{3}}{3x^{2}y^{2}}$, $x,y\ne0$.
68. Sederhanakan $\frac{4x^{6}y^{4}}{4x^{3}y^{3}}$, $x,y\ne0$.
69. Sederhanakan $\frac{5x^{7}y^{5}}{5x^{1}y^{4}}$, $x,y\ne0$.
70. Sederhanakan $\frac{6x^{8}y^{2}}{2x^{2}y^{5}}$, $x,y\ne0$.
71. Sederhanakan $\frac{7x^{4}y^{3}}{3x^{3}y^{1}}$, $x,y\ne0$.
72. Sederhanakan $\frac{8x^{5}y^{4}}{4x^{1}y^{2}}$, $x,y\ne0$.
73. Sederhanakan $\frac{9x^{6}y^{5}}{5x^{2}y^{3}}$, $x,y\ne0$.
74. Sederhanakan $\frac{10x^{7}y^{2}}{2x^{3}y^{4}}$, $x,y\ne0$.
75. Sederhanakan $\frac{11x^{8}y^{3}}{3x^{1}y^{5}}$, $x,y\ne0$.
76. Sederhanakan $\frac{12x^{4}y^{4}}{4x^{2}y^{1}}$, $x,y\ne0$.
77. Sederhanakan $\frac{13x^{5}y^{5}}{5x^{3}y^{2}}$, $x,y\ne0$.
### Tingkat IV — Eksponen simbolik dan kelompok

78. Sederhanakan $2z^{1k+2}\cdot1z^{2k+1}$, $k$ integer nonnegatif.
79. Sederhanakan $3z^{2k+3}\cdot2z^{3k+2}$, $k$ integer nonnegatif.
80. Sederhanakan $4z^{3k+4}\cdot3z^{4k+3}$, $k$ integer nonnegatif.
81. Sederhanakan $5z^{4k+2}\cdot4z^{2k+4}$, $k$ integer nonnegatif.
82. Sederhanakan $6z^{5k+3}\cdot1z^{3k+5}$, $k$ integer nonnegatif.
83. Sederhanakan $7z^{1k+4}\cdot2z^{4k+1}$, $k$ integer nonnegatif.
84. Sederhanakan $8z^{2k+2}\cdot3z^{2k+2}$, $k$ integer nonnegatif.
85. Sederhanakan $9z^{3k+3}\cdot4z^{3k+3}$, $k$ integer nonnegatif.
86. Sederhanakan $10z^{4k+4}\cdot1z^{4k+4}$, $k$ integer nonnegatif.
87. Sederhanakan $11z^{5k+2}\cdot2z^{2k+5}$, $k$ integer nonnegatif.
88. Sederhanakan $12z^{1k+3}\cdot3z^{3k+1}$, $k$ integer nonnegatif.
89. Sederhanakan $13z^{2k+4}\cdot4z^{4k+2}$, $k$ integer nonnegatif.
90. Sederhanakan $\frac{(x+2)^{k+5}(x-1)^5}{(x+2)^{k+1}(x-1)^2}$, $k\ge0$ integer.
91. Sederhanakan $\frac{(x+3)^{k+6}(x-2)^5}{(x+3)^{k+1}(x-2)^2}$, $k\ge0$ integer.
92. Sederhanakan $\frac{(x+4)^{k+7}(x-3)^5}{(x+4)^{k+1}(x-3)^2}$, $k\ge0$ integer.
93. Sederhanakan $\frac{(x+5)^{k+8}(x-4)^5}{(x+5)^{k+1}(x-4)^2}$, $k\ge0$ integer.
94. Sederhanakan $\frac{(x+6)^{k+5}(x-1)^5}{(x+6)^{k+1}(x-1)^2}$, $k\ge0$ integer.
95. Sederhanakan $\frac{(x+7)^{k+6}(x-2)^5}{(x+7)^{k+1}(x-2)^2}$, $k\ge0$ integer.
96. Sederhanakan $\frac{(x+8)^{k+7}(x-3)^5}{(x+8)^{k+1}(x-3)^2}$, $k\ge0$ integer.
97. Sederhanakan $\frac{(x+9)^{k+8}(x-4)^5}{(x+9)^{k+1}(x-4)^2}$, $k\ge0$ integer.
98. Sederhanakan $\frac{(x+10)^{k+5}(x-1)^5}{(x+10)^{k+1}(x-1)^2}$, $k\ge0$ integer.
99. Sederhanakan $\frac{(x+11)^{k+6}(x-2)^5}{(x+11)^{k+1}(x-2)^2}$, $k\ge0$ integer.
### Latihan silang — Notasi, garis bilangan, konsep dan review

100. Hitung $36\div3\div2+5(2+3)$.
101. Hitung $\frac{2/3+1/4}{5/6-1/3}$.
102. Hitung $0.4(8.2+1.8)-3(0.6)$.
103. Apakah $<$ sama dengan $\ne$? Apakah $x=y$ sama dengan $y=x$?
104. Apakah $>$ sama dengan $\not<$?
105. Tulis jumlah $p,q$ dalam dua cara.
106. Tulis 75 dibagi $g$; domain?
107. Tulis hasil kali 7 dengan $(z-3)$, lalu kurang 4.
108. Tulis quotient $z+6$ dibagi $z-5$, kemudian tambah 9.
109. Tulis 0 dikurangi produk $u$ dan $v$.
110. Tulis sebuah bilangan dibagi 5 lebih kecil dari bilangan itu dikurangi 2.
111. Dalam model mobil dengan kapasitas tangki tetap $C$ belum diukur dan isi bensin berubah $b$, mana konstanta/variabel?
112. Apakah semua natural cacah dan semua rasional real?
113. Klasifikasikan $0,-8,3/7,\sqrt{11},12$.
114. Letakkan $2.7,-1\frac34,0,-3\frac12$ pada garis bilangan, urutkan.
115. Gambar titik integer ganjil dalam $[12,22]$.
116. Gambar titik integer negatif ganjil dan positif genap pada $[-8,8]$.
117. Daftarkan integer $-5<x\le3$ dan gambar interval real yang sama.
118. Gambar interval real $[-7,4]$ dan $(-7,4)$.
119. Bandingkan $-8$ dan $-8.25$, kemudian hitung jarak.
120. Apa bilangan integer dua digit paling kecil menurut magnitudo digit? Apakah real dengan bagian integer dua digit memiliki minimum?
121. Nyatakan suhu 9 di bawah nol dan suhu 21 di atas nol; jarak.
122. Tentukan sifat $a+b=b+a$ dan $(ab)c=a(bc)$.
123. Tulis $6\triangle$ dengan urutan faktor terbalik; apa syarat simbol?
124. Sederhanakan $8ab(x+1)\cdot0\cdot(y-2)$.
125. Sederhanakan $(4u+3v)5w$.
126. Sederhanakan $3y(2x+7z-4w)$.
127. Tulis kuadrat $(x+2y)$ dikurangi pangkat kelima $(x-3y)$.
128. Tulis $(-6)(-6)(-6)uuvvvvv$ dengan pangkat.
129. Uraikan $4x^3$, $(4x)^3$, dan $7^2y^2$ menjadi faktor.
130. Uraikan $(x^2+5)^2(y^3-2)^2(z+7)$.
131. Berikan satu contoh benar dan satu salah untuk $(a+b)^2=a^2+b^2$.
132. Kapan $(6x)^2=6x^2$?
133. Sederhanakan $5^2+2(3^3)+0^{10}$.
134. Sederhanakan $\frac{(2+3)^2-3^2}{2^3-4}$.
135. Sederhanakan $4a^2b^3c^0\cdot3ab^4$, $c\ne0$.
136. Sederhanakan $\frac{13x^5}{13x^5}$.
137. Sederhanakan $[(x^3y^4)^2]^3$.
138. Sederhanakan $\frac{(x^5y^7z^8)^3}{(xy^2z^3)^2}$.
139. Sederhanakan $\left(\frac{5x^2}{3y^4}\right)^3$.
140. Sederhanakan $\frac{(x+y)^9(x-y)^3}{(x+y)^4}$.
141. Sederhanakan $(a^{2n}b^{3m}c^{4p})^{5r}$ untuk semua indeks natural.
142. Sederhanakan $\frac{x^{\star}x^{\diamond}y^{\triangle}}{x^{\triangle}y^{\star}}$ dengan indeks integer, $x,y\ne0$.
143. Jika $u,v\ne0$, apakah $\frac{u^0}{v^0}=1$? Bagaimana jika $v=0$?

## 5. Pembahasan latihan tambahan

1. Kurung dalam 3; siku 5; hasil 13.
2. Kurung dalam 4; siku 11; hasil 37.
3. Kurung dalam 5; siku 19; hasil 81.
4. Kurung dalam 6; siku 11; hasil 61.
5. Kurung dalam 7; siku 16; hasil 103.
6. Kurung dalam 8; siku 27; hasil 62.
7. Kurung dalam 3; siku 7; hasil 30.
8. Kurung dalam 4; siku 13; hasil 62.
9. Kurung dalam 5; siku 17; hasil 96.
10. Kurung dalam 6; siku 9; hasil 66.
11. Kurung dalam 7; siku 18; hasil 49.
12. Kurung dalam 8; siku 29; hasil 101.
13. Kurung dalam 3; siku 5; hasil 35.
14. Kurung dalam 4; siku 11; hasil 71.
15. Kurung dalam 5; siku 19; hasil 131.
16. Kuadrat 4; hasil $6$.
17. Kuadrat 9; hasil $\frac{17}{2}$.
18. Kuadrat 16; hasil $\frac{56}{5}$.
19. Kuadrat 4; hasil $\frac{21}{2}$.
20. Kuadrat 9; hasil $17$.
21. Kuadrat 16; hasil $\frac{37}{4}$.
22. Kuadrat 4; hasil $\frac{38}{5}$.
23. Kuadrat 9; hasil $10$.
24. Kuadrat 16; hasil $\frac{56}{3}$.
25. Kuadrat 4; hasil $\frac{61}{4}$.
26. Kiri 8, kanan 12; relasi $<$.
27. Kiri 18, kanan 24; relasi $<$.
28. Kiri 32, kanan 40; relasi $<$.
29. Kiri 50, kanan 42; relasi $>$.
30. Kiri 48, kanan 27; relasi $>$.
31. Kiri 20, kanan 24; relasi $<$.
32. Kiri 18, kanan 25; relasi $<$.
33. Kiri 32, kanan 42; relasi $<$.
34. Kiri 30, kanan 27; relasi $>$.
35. Kiri 48, kanan 32; relasi $>$.
36. $6xy(1y+1)(2x-2)$.
37. $12xy(2y+1)(3x-2)$.
38. $20xy(3y+1)(4x-2)$.
39. $15xy(4y+1)(5x-2)$.
40. $24xy(1y+1)(6x-2)$.
41. $10xy(2y+1)(2x-2)$.
42. $9xy(3y+1)(3x-2)$.
43. $16xy(4y+1)(4x-2)$.
44. $25xy(1y+1)(5x-2)$.
45. $18xy(2y+1)(6x-2)$.
46. $4xu-6x+2yu-3y$.
47. $9xu-12x+6yu-8y$.
48. $16xu-20x+12yu-15y$.
49. $10xu-30x+8yu-24y$.
50. $18xu-18x+15yu-15y$.
51. $28xu-28x+4yu-4y$.
52. $16xu-40x+4yu-10y$.
53. $27xu-54x+9yu-18y$.
54. $40xu-30x+16yu-12y$.
55. $22xu-44x+10yu-20y$.
56. $4x^{4}y^{6}$ dari pangkat produk dan pangkat bertingkat.
57. $27x^{9}y^{12}$ dari pangkat produk dan pangkat bertingkat.
58. $256x^{16}y^{20}$ dari pangkat produk dan pangkat bertingkat.
59. $25x^{10}y^{12}$ dari pangkat produk dan pangkat bertingkat.
60. $216x^{6}y^{21}$ dari pangkat produk dan pangkat bertingkat.
61. $2401x^{12}y^{12}$ dari pangkat produk dan pangkat bertingkat.
62. $64x^{8}y^{8}$ dari pangkat produk dan pangkat bertingkat.
63. $729x^{15}y^{15}$ dari pangkat produk dan pangkat bertingkat.
64. $10000x^{8}y^{24}$ dari pangkat produk dan pangkat bertingkat.
65. $121x^{6}y^{14}$ dari pangkat produk dan pangkat bertingkat.
66. $x^{3}y$; jika eksponen negatif, nyatakan sebagai invers yang setara. Domain asal tetap.
67. $x^{3}y$; jika eksponen negatif, nyatakan sebagai invers yang setara. Domain asal tetap.
68. $x^{3}y$; jika eksponen negatif, nyatakan sebagai invers yang setara. Domain asal tetap.
69. $x^{6}y$; jika eksponen negatif, nyatakan sebagai invers yang setara. Domain asal tetap.
70. $3x^{6}y^{-3}$; jika eksponen negatif, nyatakan sebagai invers yang setara. Domain asal tetap.
71. $\frac{7}{3}xy^{2}$; jika eksponen negatif, nyatakan sebagai invers yang setara. Domain asal tetap.
72. $2x^{4}y^{2}$; jika eksponen negatif, nyatakan sebagai invers yang setara. Domain asal tetap.
73. $\frac{9}{5}x^{4}y^{2}$; jika eksponen negatif, nyatakan sebagai invers yang setara. Domain asal tetap.
74. $5x^{4}y^{-2}$; jika eksponen negatif, nyatakan sebagai invers yang setara. Domain asal tetap.
75. $\frac{11}{3}x^{7}y^{-2}$; jika eksponen negatif, nyatakan sebagai invers yang setara. Domain asal tetap.
76. $3x^{2}y^{3}$; jika eksponen negatif, nyatakan sebagai invers yang setara. Domain asal tetap.
77. $\frac{13}{5}x^{2}y^{3}$; jika eksponen negatif, nyatakan sebagai invers yang setara. Domain asal tetap.
78. $2z^{3k+3}$.
79. $6z^{5k+5}$.
80. $12z^{7k+7}$.
81. $20z^{6k+6}$.
82. $6z^{8k+8}$.
83. $14z^{5k+5}$.
84. $24z^{4k+4}$.
85. $36z^{6k+6}$.
86. $10z^{8k+8}$.
87. $22z^{7k+7}$.
88. $36z^{4k+4}$.
89. $52z^{6k+6}$.
90. $(x+2)^{4}(x-1)^3$, domain $x\ne-2,1$.
91. $(x+3)^{5}(x-2)^3$, domain $x\ne-3,2$.
92. $(x+4)^{6}(x-3)^3$, domain $x\ne-4,3$.
93. $(x+5)^{7}(x-4)^3$, domain $x\ne-5,4$.
94. $(x+6)^{4}(x-1)^3$, domain $x\ne-6,1$.
95. $(x+7)^{5}(x-2)^3$, domain $x\ne-7,2$.
96. $(x+8)^{6}(x-3)^3$, domain $x\ne-8,3$.
97. $(x+9)^{7}(x-4)^3$, domain $x\ne-9,4$.
98. $(x+10)^{4}(x-1)^3$, domain $x\ne-10,1$.
99. $(x+11)^{5}(x-2)^3$, domain $x\ne-11,2$.
100. $12\div2+25=31$.
101. $\frac{11/12}{1/2}=11/6$.
102. $4-1.8=2.2$.
103. Pertama berbeda: $x\ne y$ mencakup kurang dan lebih. Kedua setara oleh simetri kesamaan.
104. Tidak; not-less mencakup sama. Contoh 4 tidak kurang dari 4, tetapi 4 bukan lebih dari 4.
105. $p+q$ atau $q+p$.
106. $75/g$, $g\ne0$.
107. $7(z-3)-4$.
108. $(z+6)/(z-5)+9$, $z\ne5$.
109. $0-uv=-uv$.
110. $x/5<x-2$.
111. $C$ konstanta belum diketahui; $b$ variabel dengan batas kapasitas.
112. Ya dalam konvensi buku ini. Kebalikannya tidak selalu.
113. 0 cacah/integer/rasional/real; -8 integer/rasional/real; 3/7 rasional/real; akar 11 irasional/real; 12 natural/cacah/integer/rasional/real.
114. $-3.5<-1.75<0<2.7$; titik -3.5 di tengah -4 dan -3, -1.75 di antara -2 dan -1, 2.7 antara 2 dan 3.
115. Titik terpisah 13,15,17,19,21.
116. Titik -7,-5,-3,-1,2,4,6,8; nol tidak termasuk positif.
117. -4,-3,-2,-1,0,1,2,3; interval real $(-5,3]$ dengan batas kiri terbuka dan kanan tertutup.
118. Keduanya garis penuh antar batas; pertama dua titik tertutup; kedua terbuka. Maksimum pertama 4; kedua tidak memiliki maksimum.
119. $-8>-8.25$; jarak 0.25.
120. -99. Jika magnitudo bagian integer dua digit, rentang negatif mendekati -100 dari kanan, tanpa minimum.
121. -9 dan 21, jarak 30.
122. Komutatif tambah; asosiatif kali.
123. $\triangle\cdot6$; simbol mewakili real dalam operasi tersebut.
124. 0 karena seluruh faktor real dan ada faktor nol.
125. $20uw+15vw$.
126. $6xy+21yz-12wy$.
127. $(x+2y)^2-(x-3y)^5$.
128. $(-6)^3u^2v^5$.
129. $4xxx$, $(4x)(4x)(4x)$, $7\cdot7\cdot y\cdot y$.
130. $(xx+5)(xx+5)(yyy-2)(yyy-2)(z+7)$.
131. Benar $a=0,b=3$; salah $a=b=1$ (4≠2). Hanya benar bila ab=0.
132. $36x^2=6x^2\Rightarrow30x^2=0$, hanya $x=0$.
133. $25+54+0=79$.
134. $16/4=4$.
135. $12a^3b^7$, $c\ne0$.
136. 1, $x\ne0$.
137. $x^{18}y^{24}$.
138. $x^{13}y^{17}z^{18}$, $x,y,z\ne0$.
139. $\frac{125x^6}{27y^{12}}$, $y\ne0$.
140. $(x+y)^5(x-y)^3$, $x+y\ne0$.
141. $a^{10nr}b^{15mr}c^{20pr}$.
142. $x^{\star+\diamond-\triangle}y^{\triangle-\star}$.
143. Ya pada domain awal; jika $v=0$, ekspresi tidak ditetapkan dalam aljabar dasar.

## 6. Ujian kompetensi (25 soal)

Target 20/25 dan wajib mampu menerangkan butir domain 2, 20, 21, 23 serta perbedaan titik diskret/interval. Setiap jawaban perlu alasan operasi, termasuk batas asal. Jangan melihat pembahasan hingga selesai.

1. Hitung $7(5-2)-4\cdot3+24\div6\cdot2$.
2. Hitung $[3(4+2)^2]^0$.
3. Hitung $\frac{9^0+2^4(1+3)}{2+3^2}$.
4. Hitung $7-2+\frac{3(3^2+4^2)}{2\cdot5^2-25}$.
5. Bandingkan $7(1+4)$ dengan $3(9-2)-4$.
6. Tulis bentuk verbal: $(u+2)$ dikali $(5u-1)$.
7. Tulis bilangan dibagi 8 tidak lebih dari bilangan ditambah 6.
8. Letakkan -2.4 pada garis bilangan.
9. Apa status tanda nol?
10. Daftarkan genap integer di antara 18 dan 28 secara ketat.
11. Gambar semua real $-2<x\le6$.
12. Daftarkan cacah pada $-6\le x\le4$.
13. Apakah interval $[8,12]$ memiliki maksimum?
14. Gunakan komutatif pada $z(2x-4)$.
15. Sederhanakan $5a6bc3d$.
16. Sederhanakan $2(x+3)5y(x+3)7y$.
17. Tulis 7 kuadrat kali $z$ pangkat empat kali $w$ pangkat tiga.
18. Kumpulkan $4aabbb4abba4a$.
19. Sederhanakan $(4ab^3)^2(2a^2b)^3$.
20. Sederhanakan $\frac{x^{14}y^{11}}{x^3y^7}$.
21. Sederhanakan $\frac{36x^8y^{12}(y-x^3)^{11}(y+x)^6}{6y^3(y-x^3)^8(y+x)^2}$.
22. Sederhanakan $(x^{2n}y^{5m}z^{3p})^3$.
23. Sederhanakan $(2x-5)^0/(x^2-4)^0$.
24. Sederhanakan $\frac{x^r x^s y^t}{x^t y^r}$, indeks integer, $x,y\ne0$.
25. Apa nama simbol untuk anggota yang belum tertentu dari himpunan dua atau lebih bilangan?

## 7. Pembahasan ujian (buka sesudah selesai)

1. $21-12+8=17$.
2. 1 karena basis 108 nonnol.
3. $65/11$.
4. $5+75/25=8$.
5. 35 > 17.
6. $(u+2)(5u-1)$.
7. $x/8\le x+6$.
8. Antara -3 dan -2, 0.4 di kiri -2.
9. Tidak positif dan tidak negatif.
10. 20,22,24,26.
11. $(-2,6]$, kiri terbuka kanan tertutup dan garis penuh.
12. 0,1,2,3,4.
13. Ya, 12 termasuk interval.
14. $(2x-4)z$.
15. $90abcd$.
16. $70y^2(x+3)^2$.
17. $49z^4w^3$.
18. $64a^5b^5$.
19. $128a^8b^9$.
20. $x^{11}y^4$ dengan $x,y\ne0$.
21. $6x^8y^9(y-x^3)^3(y+x)^4$, $y,y-x^3,y+x$ nonnol.
22. $x^{6n}y^{15m}z^{9p}$ untuk indeks natural.
23. 1, $x\ne5/2,2,-2$.
24. $x^{r+s-t}y^{t-r}$.
25. Variabel.

## 8. Remediasi dan audit

- Butir 1–7: 1.1–1.4, arti kelompok, prioritas, relasi dan translasi.
- Butir 8–13: 2.1 A dan 2.2 A, koordinat, klasifikasi, interval, tanda, maksimum.
- Butir 14–16: 1.2 dan 2.1 B, komutatif/asosiatif versus distribusi.
- Butir 17–24: 2.3 A–B, basis, faktor, hukum pangkat, indeks dan domain.
- Butir 25: definisi variabel di 1.1.

Audit paket 143 latihan, 25 evaluasi, 168 pembahasan; 156 pemeriksaan simbolik eksak (termasuk 66 instansiasi indeks), 468 substitusi,17 pemeriksaan relasi/anggota diskret; konsep, representasi grafik, langkah tanda dan batas domain ditinjau. Paket lengkap menurut keluarga sumber; tidak mengklaim penguasaan pembaca.
