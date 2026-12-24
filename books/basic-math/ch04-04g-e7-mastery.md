# Bab 4.4 G — Paket E7: penguasaan grafik linear satu dan dua peubah

> Sumber kurikulum: R2 Bab 7. Paket tambahan ini tidak menggantikan Bab 2.2 A dan Bab 4.4 C–F. Baca ulang bab tersebut jika belum dapat menalar sendiri.

## 1. Kontrak kompetensi

Selesai mempelajari bab grafik, pelajar seharusnya mampu:

1. Membedakan himpunan solusi dengan gambar aproksimasi, sumbu, asal, ruang koordinat, dan dimensi; menggambar persamaan dan pertidaksamaan satu peubah.
2. Menghubungkan pasangan terurut dengan titik bidang, memilih satuan konsisten, memplot serta membaca balik koordinat.
3. Menghubungkan setiap solusi persamaan linear dua peubah dengan garis dan sebaliknya, mengenali bentuk umum, menentukan intersep dan menggambar garis miring, horizontal, vertikal.
4. Mengenali dan menurunkan bentuk slope-intercept, menentukan slope dan intersep dari persamaan atau titik, menjelaskan tanda dan arah.
5. Menggunakan intersep dan langkah slope untuk menggambar tanpa menyusun tabel panjang.
6. Membentuk persamaan dari slope dan titik, dua titik, atau grafik, termasuk garis tegak.
7. Menggambar pertidaksamaan linear, memilih garis batas serta sisi yang memenuhi, dan memeriksa titik uji.

Kompetensi berarti kemampuan melakukan secara mandiri, bukan hanya mengingat kata. *Kompetensi* dari Latin *competere*, bertemu atau sesuai; *evaluasi* berkaitan dengan Latin *valere*, bernilai atau kuat. Periksa pemahaman lewat soal baru, bukan membandingkan jawaban yang sudah dihafal.

## 2. Ringkasan terintegrasi: dari simbol ke objek geometris

Grafik adalah representasi geometris seluruh solusi dalam **ruang acuan yang disebutkan**. Pada garis bilangan, solusi \(3x=6\) adalah titik 2; pada bidang dengan peubah \(x,y\), persamaan \(3x=6\) memberi \(\{(2,t):t\in\mathbb R\}\), garis. Jangan mengacaukan dimensi ruang koordinat dengan dimensi himpunan solusi. Dalam \(\mathbb R^n\), ada \(n\) komponen koordinat; sumbu tegak lurus biasa merupakan pilihan sistem Kartesius, bukan satu-satunya sistem. Dalam tiga koordinat, \(x+y+z=1\) adalah bidang, bukan garis. Dalam empat koordinat, \(x+2y-3z+4w=5\) memakai empat bilangan bebas sebelum syarat diterapkan; tidak perlu menganggap gambar empat-dimensi atau spekulasi fisika sebagai fakta.

| Pertanyaan | Data | Alat yang sesuai | Syarat |
|---|---|---|---|
| Grafik satu peubah? | Persamaan/pertidaksamaan | Isolasi peubah dan garis bilangan | balik tanda saat bagi negatif |
| Koordinat? | Titik, skala | absis lalu ordinat | tanda arah dan sumbu |
| Garis dua peubah? | \(Ax+By=C\) | Dua titik berbeda | \((A,B)\ne(0,0)\) |
| Intersep? | Bentuk umum | set \(y=0\), set \(x=0\) | hati-hati bila asal sama |
| Slope? | Dua titik | \(\Delta y/\Delta x\) | \(\Delta x\ne0\) |
| Grafik slope-intercept? | \(y=mx+b\) | titik \((0,b)\) dan langkah | hanya nonvertikal |
| Persamaan? | \(m,P\) | \(y-y_0=m(x-x_0)\) | \(m\) real |
| Persamaan? | Dua titik berbeda | slope atau bentuk tanpa pembagian | cek vertikal |
| Pertidaksamaan bidang? | empat tanda | batas dan titik uji | titik uji di luar batas |

### Jalur alasan, bukan hafalan

Ambil \(4x-3y=12\). Isolasi \(y=4x/3-4\). Intersep-\(x\) \((3,0)\), intersep-\(y\) \((0,-4)\), slope \(4/3\). Berangkat dari \((0,-4)\), naik 4 dan ke kanan 3 untuk sampai \((3,0)\). Dari dua titik, slope \([0-(-4)]/(3-0)=4/3\). Bentuk titik-slope dengan \((3,0)\) memberi \(y=4(x-3)/3=4x/3-4\), kembali ke awal. Ubah tanda \(=\) menjadi \(\le\): \(4x-3y\le12\) berarti \(y\ge4x/3-4\), sebab bagi negatif membalik tanda; batas solid dan sisi atas. Asal lulus karena \(0\le12\). Titik \((0,-5)\) gagal. Tiga representasi (simbol, titik, gambar) saling memeriksa.

### Ujung interval dan kasus degenerat

\(-5\le2x+1<7\) memberi \(-3\le x<3\), ujung kiri tertutup dan kanan terbuka. Jika tanda pertidaksamaan ganda tidak searah setelah membagi negatif, tulis ulang secara berurutan. Misalnya \(-4<-2y\le6\) memberi \(2>y\ge-3\), ditulis \(-3\le y<2\). Garis mendatar \(y=5\) punya slope 0 dan garis vertikal \(x=5\) tidak mempunyai slope real. Garis berbeda sejajar nonvertikal memiliki slope sama tetapi intersep berbeda. Grafik \(0x+0y=0\) seluruh bidang; \(0x+0y=1\) kosong. Dengan pertidaksamaan, cukup periksa perbandingan bilangan konstan. Titik identik tidak menentukan satu garis.

### Uji gambar balik

![Kisi P dengan enam titik dan tujuh grafik A–G.](assets/e7-graph-reading.svg)

Panel P digunakan untuk membaca koordinat tanpa daftar; titik-titik diberi huruf P1–P6. Tujuh panel lain menyediakan grafik dengan slope positif, negatif, horizontal, vertikal dan melalui asal. Jangan membaca nilai berdasarkan perkiraan sudut; gunakan kisi. Grafik orisinal ini berkaitan dengan latihan di bawah, bukan salinan gambar referensi.

## 3. Instruksi latihan dan evaluasi

Latihan dibagi dari satu peubah hingga daerah dua peubah. Persamaan satu peubah digambar pada sumbu bernama sesuai peubah, bukan di bidang. Untuk grafik garis, sebutkan dua titik berlainan dan cek. Pada pertidaksamaan dua peubah, batas, sisi, dan status inklusi wajib tertulis. Jika koordinat pecahan, nyatakan nilai eksak. Evaluasi lakukan tanpa jawaban; periksa proses, bukan sekadar hasil. Ketika muncul kata *kompetensi*, gunakan bukti berupa kemampuan mengerjakan soal berbeda dengan alasan yang benar.

## 4. Latihan tambahan (136 soal)

1. **L1.** Gambar pada garis bilangan $1x-8=-3$.
2. **L2.** Gambar pada garis bilangan $-1y-7<-2$.
3. **L3.** Gambar pada garis bilangan $1a-6\ge-1$.
4. **L4.** Gambar pada garis bilangan $-4c-5\le0$.
5. **L5.** Gambar pada garis bilangan $\frac{5}{2}x-4=1$.
6. **L6.** Gambar pada garis bilangan $-2y-3<-3$.
7. **L7.** Gambar pada garis bilangan $1a-2\ge-2$.
8. **L8.** Gambar pada garis bilangan $-1c-1\le-1$.
9. **L9.** Gambar pada garis bilangan $1x+0=0$.
10. **L10.** Gambar pada garis bilangan $-4y+1<1$.
11. **L11.** Gambar pada garis bilangan $\frac{5}{2}a+2\ge-3$.
12. **L12.** Gambar pada garis bilangan $-2c+3\le-2$.
13. **L13.** Gambar pada garis bilangan $1x+4=-1$.
14. **L14.** Gambar pada garis bilangan $-1y+5<0$.
15. **L15.** Gambar pada garis bilangan $1a+6\ge1$.
16. **L16.** Gambar pada garis bilangan $-4c+7\le-3$.
17. **L17.** Gambar $-9\le1x-4<2$ pada garis bilangan.
18. **L18.** Gambar $-8<-2y-3\le3$ pada garis bilangan.
19. **L19.** Gambar $-7\le3x-2<4$ pada garis bilangan.
20. **L20.** Gambar $-6<-4y-1\le5$ pada garis bilangan.
21. **L21.** Gambar $-5\le1x+0<6$ pada garis bilangan.
22. **L22.** Gambar $-4<-2y+1\le7$ pada garis bilangan.
23. **L23.** Gambar $-3\le3x+2<8$ pada garis bilangan.
24. **L24.** Gambar $-2<-4y+3\le9$ pada garis bilangan.
25. **L25.** Plot titik $(1,3),(-4,-1),(0,2),(2,0),(3,-3/4)$; sebut kuadran atau sumbu.
26. **L26.** Baca koordinat P1–P6 dari panel P di §2.
27. **L27.** Gambar $1y=0$ (intersep bila berbeda, atau dua titik).
28. **L28.** Gambar $-1x-1y=-6$ (intersep bila berbeda, atau dua titik).
29. **L29.** Gambar $2x-2y=-5$ (intersep bila berbeda, atau dua titik).
30. **L30.** Gambar $-3x+3y=-4$ (intersep bila berbeda, atau dua titik).
31. **L31.** Gambar $4x-4y=0$ (intersep bila berbeda, atau dua titik).
32. **L32.** Gambar $-5x=-2$ (intersep bila berbeda, atau dua titik).
33. **L33.** Gambar $1y=-1$ (intersep bila berbeda, atau dua titik).
34. **L34.** Gambar $-1x-2y=0$ (intersep bila berbeda, atau dua titik).
35. **L35.** Gambar $2x-3y=0$ (intersep bila berbeda, atau dua titik).
36. **L36.** Gambar $-3x+4y=2$ (intersep bila berbeda, atau dua titik).
37. **L37.** Gambar $4x=3$ (intersep bila berbeda, atau dua titik).
38. **L38.** Gambar $-5x-1y=4$ (intersep bila berbeda, atau dua titik).
39. **L39.** Gambar $2y=0$ (intersep bila berbeda, atau dua titik).
40. **L40.** Gambar $-1x-3y=6$ (intersep bila berbeda, atau dua titik).
41. **L41.** Gambar $2x-4y=7$ (intersep bila berbeda, atau dua titik).
42. **L42.** Gambar $-3x=8$ (intersep bila berbeda, atau dua titik).
43. **L43.** Gambar $4x-1y=0$ (intersep bila berbeda, atau dua titik).
44. **L44.** Gambar $-5x-2y=10$ (intersep bila berbeda, atau dua titik).
45. **L45.** Tentukan slope dan intersep dari $1y=0$.
46. **L46.** Tentukan slope dan intersep dari $-1x+2y=-5$.
47. **L47.** Tentukan slope dan intersep dari $-2x+3y=-4$.
48. **L48.** Tentukan slope dan intersep dari $-3x+4y=0$.
49. **L49.** Tentukan slope dan intersep dari $-4x+5y=-2$.
50. **L50.** Tentukan slope dan intersep dari $-5x+1y=-1$.
51. **L51.** Tentukan slope dan intersep dari $-6x+2y=0$.
52. **L52.** Tentukan slope dan intersep dari $3y=1$.
53. **L53.** Tentukan slope dan intersep dari $-1x+4y=2$.
54. **L54.** Tentukan slope dan intersep dari $-2x+5y=0$.
55. **L55.** Tentukan slope dan intersep dari $-3x+1y=4$.
56. **L56.** Tentukan slope dan intersep dari $-4x+2y=5$.
57. **L57.** Tentukan slope dan intersep dari $-5x+3y=0$.
58. **L58.** Tentukan slope dan intersep dari $-6x+4y=7$.
59. **L59.** Tentukan slope dan intersep dari $5y=8$.
60. **L60.** Tentukan slope dan intersep dari $-1x+1y=0$.
61. **L61.** Tentukan slope dan intersep dari $-2x+2y=10$.
62. **L62.** Tentukan slope dan intersep dari $-3x+3y=11$.
63. **L63.** Cari slope dari $(-5,-3)$, $(-5,-3)$.
64. **L64.** Cari slope dari $(-2,-1)$, $(\frac{3}{2},\frac{-1}{2})$.
65. **L65.** Cari slope dari $(-1,\frac{-1}{3})$, $(\frac{4}{3},0)$.
66. **L66.** Cari slope dari $(-2,0)$, $(5,0)$.
67. **L67.** Cari slope dari $(\frac{-1}{2},1)$, $(3,2)$.
68. **L68.** Cari slope dari $(0,1)$, $(0,\frac{3}{2})$.
69. **L69.** Cari slope dari $(1,1)$, $(8,1)$.
70. **L70.** Cari slope dari $(1,\frac{-3}{4})$, $(\frac{9}{2},\frac{5}{4})$.
71. **L71.** Cari slope dari $(1,-2)$, $(\frac{10}{3},6)$.
72. **L72.** Cari slope dari $(4,\frac{-1}{2})$, $(11,\frac{-1}{2})$.
73. **L73.** Cari slope dari $(\frac{5}{2},0)$, $(\frac{5}{2},\frac{-1}{3})$.
74. **L74.** Cari slope dari $(2,\frac{1}{4})$, $(\frac{13}{3},0)$.
75. **L75.** Cari slope dari $(7,2)$, $(14,2)$.
76. **L76.** Cari slope dari $(4,\frac{3}{2})$, $(\frac{15}{2},1)$.
77. **L77.** Cari persamaan dengan $m=-3$ melalui $(0,-3)$.
78. **L78.** Cari persamaan dengan $m=-1$ melalui $(-5,-1)$.
79. **L79.** Cari persamaan dengan $m=\frac{-1}{3}$ melalui $(-4,\frac{-1}{3})$.
80. **L80.** Cari persamaan dengan $m=0$ melalui $(0,0)$.
81. **L81.** Cari persamaan dengan $m=\frac{1}{5}$ melalui $(-2,\frac{1}{2})$.
82. **L82.** Cari persamaan dengan $m=2$ melalui $(-1,\frac{2}{3})$.
83. **L83.** Cari persamaan dengan $m=\frac{-3}{2}$ melalui $(0,3)$.
84. **L84.** Cari persamaan dengan $m=\frac{-2}{3}$ melalui $(1,\frac{-3}{2})$.
85. **L85.** Cari persamaan dengan $m=\frac{-1}{4}$ melalui $(2,\frac{-2}{3})$.
86. **L86.** Cari persamaan dengan $m=0$ melalui $(0,-1)$.
87. **L87.** Cari persamaan dengan $m=1$ melalui $(4,0)$.
88. **L88.** Cari persamaan dengan $m=1$ melalui $(5,\frac{1}{3})$.
89. **L89.** Cari persamaan dari $(-6,-2)$, $(-6,-2)$.
90. **L90.** Cari persamaan dari $(-5,-1)$, $(-2,0)$.
91. **L91.** Cari persamaan dari $(-4,0)$, $(-1,1)$.
92. **L92.** Cari persamaan dari $(-3,1)$, $(0,1)$.
93. **L93.** Cari persamaan dari $(-2,-2)$, $(1,3)$.
94. **L94.** Cari persamaan dari $(-1,-1)$, $(-1,4)$.
95. **L95.** Cari persamaan dari $(0,0)$, $(3,0)$.
96. **L96.** Cari persamaan dari $(1,1)$, $(4,6)$.
97. **L97.** Cari persamaan dari $(2,-2)$, $(5,7)$.
98. **L98.** Cari persamaan dari $(3,-1)$, $(6,-1)$.
99. **L99.** Cari persamaan dari $(4,0)$, $(4,9)$.
100. **L100.** Cari persamaan dari $(5,1)$, $(8,10)$.
101. **L101.** Cari persamaan dari $(6,-2)$, $(9,-2)$.
102. **L102.** Baca persamaan garis panel A.
103. **L103.** Baca persamaan garis panel B.
104. **L104.** Baca persamaan garis panel C.
105. **L105.** Baca persamaan garis panel D.
106. **L106.** Baca persamaan garis panel E.
107. **L107.** Baca persamaan garis panel F.
108. **L108.** Baca persamaan garis panel G.
109. **L109.** Gambar daerah $1y<0$.
110. **L110.** Gambar daerah $-1x-1y\ge-5$.
111. **L111.** Gambar daerah $2x-2y\le-4$.
112. **L112.** Gambar daerah $-3x+3y>-3$.
113. **L113.** Gambar daerah $4x-4y<0$.
114. **L114.** Gambar daerah $-5y\ge-1$.
115. **L115.** Gambar daerah $1x+6y\le0$.
116. **L116.** Gambar daerah $-2x>1$.
117. **L117.** Gambar daerah $3x-1y<0$.
118. **L118.** Gambar daerah $-4x+2y\ge3$.
119. **L119.** Gambar daerah $-3y\le4$.
120. **L120.** Gambar daerah $-1x-4y>5$.
121. **L121.** Gambar daerah $2x+5y<0$.
122. **L122.** Gambar daerah $-3x-6y\ge7$.
123. **L123.** Gambar daerah $4x\le8$.
124. **L124.** Gambar daerah $1y>9$.
125. **L125.** Gambar daerah $1x-2y<0$.
126. **L126.** Gambar daerah $-2x-3y\ge11$.
127. **L127.** Apa bentuk umum garis?
128. **L128.** Apa bentuk slope-intercept?
129. **L129.** Apa bentuk titik-slope?
130. **L130.** Apakah slope positif naik ke kanan?
131. **L131.** Jika slope -3/7, dan maju 7 ke kanan, apa geraknya?
132. **L132.** Apa beda slope garis horizontal dan vertikal?
133. **L133.** Apa syarat dua nonvertikal berbeda sejajar?
134. **L134.** Letak geometris pasangan solusi persamaan linear?
135. **L135.** Apa bentuk grafik $2y+3x=-7$?
136. **L136.** Mengapa titik uji harus di luar garis batas?

## 5. Pembahasan latihan

1. **L1.** Isolasi: $x=5$. Titik tunggal.
2. **L2.** Isolasi: $y>-5$. Ujung terbuka, sinar kanan.
3. **L3.** Isolasi: $a\ge5$. Ujung tertutup, sinar kanan.
4. **L4.** Isolasi: $c\ge\frac{-5}{4}$. Ujung tertutup, sinar kanan.
5. **L5.** Isolasi: $x=2$. Titik tunggal.
6. **L6.** Isolasi: $y>0$. Ujung terbuka, sinar kanan.
7. **L7.** Isolasi: $a\ge0$. Ujung tertutup, sinar kanan.
8. **L8.** Isolasi: $c\ge0$. Ujung tertutup, sinar kanan.
9. **L9.** Isolasi: $x=0$. Titik tunggal.
10. **L10.** Isolasi: $y>0$. Ujung terbuka, sinar kanan.
11. **L11.** Isolasi: $a\ge-2$. Ujung tertutup, sinar kanan.
12. **L12.** Isolasi: $c\ge\frac{5}{2}$. Ujung tertutup, sinar kanan.
13. **L13.** Isolasi: $x=-5$. Titik tunggal.
14. **L14.** Isolasi: $y>5$. Ujung terbuka, sinar kanan.
15. **L15.** Isolasi: $a\ge-5$. Ujung tertutup, sinar kanan.
16. **L16.** Isolasi: $c\ge\frac{5}{2}$. Ujung tertutup, sinar kanan.
17. **L17.** $-5\lex<6$; kiri tertutup, kanan terbuka.
18. **L18.** $-3\ley<\frac{5}{2}$; kiri tertutup, kanan terbuka.
19. **L19.** $\frac{-5}{3}\lex<2$; kiri tertutup, kanan terbuka.
20. **L20.** $\frac{-3}{2}\ley<\frac{5}{4}$; kiri tertutup, kanan terbuka.
21. **L21.** $-5\lex<6$; kiri tertutup, kanan terbuka.
22. **L22.** $-3\ley<\frac{5}{2}$; kiri tertutup, kanan terbuka.
23. **L23.** $\frac{-5}{3}\lex<2$; kiri tertutup, kanan terbuka.
24. **L24.** $\frac{-3}{2}\ley<\frac{5}{4}$; kiri tertutup, kanan terbuka.
25. **L25.** I, III, sumbu-y positif, sumbu-x positif, IV; titik pecahan 3/4 satuan di bawah sumbu-x.
26. **L26.** (2,1); (-3,4); (0,-2); (-2,-3); (4,0); (1,-2/3)
27. **L27.** $y=0$; Tiga titik cek $(0,0)$, $(1,0)$, $(-1,0)$.
28. **L28.** $y=-1x+6$; intersep $(6,0)$ dan $(0,6)$. Tiga titik cek $(0,6)$, $(-1,7)$, $(1,5)$.
29. **L29.** $y=1x+\frac{5}{2}$; intersep $(\frac{-5}{2},0)$ dan $(0,\frac{5}{2})$. Tiga titik cek $(0,\frac{5}{2})$, $(-2,\frac{1}{2})$, $(2,\frac{9}{2})$.
30. **L30.** $y=1x\frac{-4}{3}$; intersep $(\frac{4}{3},0)$ dan $(0,\frac{-4}{3})$. Tiga titik cek $(0,\frac{-4}{3})$, $(3,\frac{5}{3})$, $(-3,\frac{-13}{3})$.
31. **L31.** $y=1x+0$; intersep $(0,0)$ dan $(0,0)$. Tiga titik cek $(0,0)$, $(-4,-4)$, $(4,4)$.
32. **L32.** $x=\frac{2}{5}$; Tiga titik cek $(\frac{2}{5},0)$, $(\frac{2}{5},5)$, $(\frac{2}{5},-5)$.
33. **L33.** $y=-1$; Tiga titik cek $(0,-1)$, $(1,-1)$, $(-1,-1)$.
34. **L34.** $y=\frac{-1}{2}x+0$; intersep $(0,0)$ dan $(0,0)$. Tiga titik cek $(0,0)$, $(-2,1)$, $(2,-1)$.
35. **L35.** $y=\frac{2}{3}x+0$; intersep $(0,0)$ dan $(0,0)$. Tiga titik cek $(0,0)$, $(-3,-2)$, $(3,2)$.
36. **L36.** $y=\frac{3}{4}x+\frac{1}{2}$; intersep $(\frac{-2}{3},0)$ dan $(0,\frac{1}{2})$. Tiga titik cek $(0,\frac{1}{2})$, $(4,\frac{7}{2})$, $(-4,\frac{-5}{2})$.
37. **L37.** $x=\frac{3}{4}$; Tiga titik cek $(\frac{3}{4},0)$, $(\frac{3}{4},-4)$, $(\frac{3}{4},4)$.
38. **L38.** $y=-5x-4$; intersep $(\frac{-4}{5},0)$ dan $(0,-4)$. Tiga titik cek $(0,-4)$, $(-1,1)$, $(1,-9)$.
39. **L39.** $y=0$; Tiga titik cek $(0,0)$, $(2,0)$, $(-2,0)$.
40. **L40.** $y=\frac{-1}{3}x-2$; intersep $(-6,0)$ dan $(0,-2)$. Tiga titik cek $(0,-2)$, $(-3,-1)$, $(3,-3)$.
41. **L41.** $y=\frac{1}{2}x\frac{-7}{4}$; intersep $(\frac{7}{2},0)$ dan $(0,\frac{-7}{4})$. Tiga titik cek $(0,\frac{-7}{4})$, $(-4,\frac{-15}{4})$, $(4,\frac{1}{4})$.
42. **L42.** $x=\frac{-8}{3}$; Tiga titik cek $(\frac{-8}{3},0)$, $(\frac{-8}{3},3)$, $(\frac{-8}{3},-3)$.
43. **L43.** $y=4x+0$; intersep $(0,0)$ dan $(0,0)$. Tiga titik cek $(0,0)$, $(-1,-4)$, $(1,4)$.
44. **L44.** $y=\frac{-5}{2}x-5$; intersep $(-2,0)$ dan $(0,-5)$. Tiga titik cek $(0,-5)$, $(-2,0)$, $(2,-10)$.
45. **L45.** $y=0$; slope $0$, intersep $(0,0)$.
46. **L46.** $y=\frac{1}{2}x\frac{-5}{2}$; slope $\frac{1}{2}$, intersep $(0,\frac{-5}{2})$.
47. **L47.** $y=\frac{2}{3}x\frac{-4}{3}$; slope $\frac{2}{3}$, intersep $(0,\frac{-4}{3})$.
48. **L48.** $y=\frac{3}{4}x+0$; slope $\frac{3}{4}$, intersep $(0,0)$.
49. **L49.** $y=\frac{4}{5}x\frac{-2}{5}$; slope $\frac{4}{5}$, intersep $(0,\frac{-2}{5})$.
50. **L50.** $y=5x-1$; slope $5$, intersep $(0,-1)$.
51. **L51.** $y=3x+0$; slope $3$, intersep $(0,0)$.
52. **L52.** $y=\frac{1}{3}$; slope $0$, intersep $(0,\frac{1}{3})$.
53. **L53.** $y=\frac{1}{4}x+\frac{1}{2}$; slope $\frac{1}{4}$, intersep $(0,\frac{1}{2})$.
54. **L54.** $y=\frac{2}{5}x+0$; slope $\frac{2}{5}$, intersep $(0,0)$.
55. **L55.** $y=3x+4$; slope $3$, intersep $(0,4)$.
56. **L56.** $y=2x+\frac{5}{2}$; slope $2$, intersep $(0,\frac{5}{2})$.
57. **L57.** $y=\frac{5}{3}x+0$; slope $\frac{5}{3}$, intersep $(0,0)$.
58. **L58.** $y=\frac{3}{2}x+\frac{7}{4}$; slope $\frac{3}{2}$, intersep $(0,\frac{7}{4})$.
59. **L59.** $y=\frac{8}{5}$; slope $0$, intersep $(0,\frac{8}{5})$.
60. **L60.** $y=1x+0$; slope $1$, intersep $(0,0)$.
61. **L61.** $y=1x+5$; slope $1$, intersep $(0,5)$.
62. **L62.** $y=1x+\frac{11}{3}$; slope $1$, intersep $(0,\frac{11}{3})$.
63. **L63.** Titik identik, informasi tidak cukup.
64. **L64.** Selisih $\Delta x=\frac{7}{2},\Delta y=\frac{1}{2}$; $m=\frac{1}{7}$. 
65. **L65.** Selisih $\Delta x=\frac{7}{3},\Delta y=\frac{1}{3}$; $m=\frac{1}{7}$. 
66. **L66.** Selisih $\Delta x=7,\Delta y=0$; $m=0$. 
67. **L67.** Selisih $\Delta x=\frac{7}{2},\Delta y=1$; $m=\frac{2}{7}$. 
68. **L68.** Vertikal $x=0$, slope tak terdefinisi.
69. **L69.** Selisih $\Delta x=7,\Delta y=0$; $m=0$. 
70. **L70.** Selisih $\Delta x=\frac{7}{2},\Delta y=2$; $m=\frac{4}{7}$. 
71. **L71.** Selisih $\Delta x=\frac{7}{3},\Delta y=8$; $m=\frac{24}{7}$. 
72. **L72.** Selisih $\Delta x=7,\Delta y=0$; $m=0$. 
73. **L73.** Vertikal $x=\frac{5}{2}$, slope tak terdefinisi.
74. **L74.** Selisih $\Delta x=\frac{7}{3},\Delta y=\frac{-1}{4}$; $m=\frac{-3}{28}$. 
75. **L75.** Selisih $\Delta x=7,\Delta y=0$; $m=0$. 
76. **L76.** Selisih $\Delta x=\frac{7}{2},\Delta y=\frac{-1}{2}$; $m=\frac{-1}{7}$. 
77. **L77.** $b=-3-(-3)(0)=-3$, maka $y=-3x-3$.
78. **L78.** $b=-1-(-1)(-5)=-6$, maka $y=-1x-6$.
79. **L79.** $b=\frac{-1}{3}-(\frac{-1}{3})(-4)=\frac{-5}{3}$, maka $y=\frac{-1}{3}x\frac{-5}{3}$.
80. **L80.** $b=0-(0)(0)=0$, maka $y=0$.
81. **L81.** $b=\frac{1}{2}-(\frac{1}{5})(-2)=\frac{9}{10}$, maka $y=\frac{1}{5}x+\frac{9}{10}$.
82. **L82.** $b=\frac{2}{3}-(2)(-1)=\frac{8}{3}$, maka $y=2x+\frac{8}{3}$.
83. **L83.** $b=3-(\frac{-3}{2})(0)=3$, maka $y=\frac{-3}{2}x+3$.
84. **L84.** $b=\frac{-3}{2}-(\frac{-2}{3})(1)=\frac{-5}{6}$, maka $y=\frac{-2}{3}x\frac{-5}{6}$.
85. **L85.** $b=\frac{-2}{3}-(\frac{-1}{4})(2)=\frac{-1}{6}$, maka $y=\frac{-1}{4}x\frac{-1}{6}$.
86. **L86.** $b=-1-(0)(0)=-1$, maka $y=-1$.
87. **L87.** $b=0-(1)(4)=-4$, maka $y=1x-4$.
88. **L88.** $b=\frac{1}{3}-(1)(5)=\frac{-14}{3}$, maka $y=1x\frac{-14}{3}$.
89. **L89.** Titik identik, informasi tidak cukup.
90. **L90.** Selisih $\Delta x=3,\Delta y=1$; $m=\frac{1}{3}$. $b=\frac{2}{3}$, sehingga $y=\frac{1}{3}x+\frac{2}{3}$.
91. **L91.** Selisih $\Delta x=3,\Delta y=1$; $m=\frac{1}{3}$. $b=\frac{4}{3}$, sehingga $y=\frac{1}{3}x+\frac{4}{3}$.
92. **L92.** Selisih $\Delta x=3,\Delta y=0$; $m=0$. $b=1$, sehingga $y=1$.
93. **L93.** Selisih $\Delta x=3,\Delta y=5$; $m=\frac{5}{3}$. $b=\frac{4}{3}$, sehingga $y=\frac{5}{3}x+\frac{4}{3}$.
94. **L94.** Vertikal $x=-1$, slope tak terdefinisi.
95. **L95.** Selisih $\Delta x=3,\Delta y=0$; $m=0$. $b=0$, sehingga $y=0$.
96. **L96.** Selisih $\Delta x=3,\Delta y=5$; $m=\frac{5}{3}$. $b=\frac{-2}{3}$, sehingga $y=\frac{5}{3}x\frac{-2}{3}$.
97. **L97.** Selisih $\Delta x=3,\Delta y=9$; $m=3$. $b=-8$, sehingga $y=3x-8$.
98. **L98.** Selisih $\Delta x=3,\Delta y=0$; $m=0$. $b=-1$, sehingga $y=-1$.
99. **L99.** Vertikal $x=4$, slope tak terdefinisi.
100. **L100.** Selisih $\Delta x=3,\Delta y=9$; $m=3$. $b=-14$, sehingga $y=3x-14$.
101. **L101.** Selisih $\Delta x=3,\Delta y=0$; $m=0$. $b=-2$, sehingga $y=-2$.
102. **L102.** $y=\frac{1}{2}x+1$
103. **L103.** $y=\frac{2}{3}x-2$
104. **L104.** $y=\frac{-1}{4}x+2$
105. **L105.** $y=-3$
106. **L106.** $x=2$
107. **L107.** $y=1$
108. **L108.** $y=-2x+0$
109. **L109.** Batas $y=0$, titik $(0,0)$, $(1,0)$; putus-putus, arsir bawah. Titik $(0,-1)$ lulus, $(0,1)$ gagal.
110. **L110.** Batas $y=-1x+5$, titik $(0,5)$, $(-1,6)$; solid, arsir bawah. Titik $(0,4)$ lulus, $(0,6)$ gagal.
111. **L111.** Batas $y=1x+2$, titik $(0,2)$, $(-2,0)$; solid, arsir atas. Titik $(0,3)$ lulus, $(0,1)$ gagal.
112. **L112.** Batas $y=1x-1$, titik $(0,-1)$, $(3,2)$; putus-putus, arsir atas. Titik $(0,0)$ lulus, $(0,-2)$ gagal.
113. **L113.** Batas $y=1x+0$, titik $(0,0)$, $(-4,-4)$; putus-putus, arsir atas. Titik $(0,1)$ lulus, $(0,-1)$ gagal.
114. **L114.** Batas $y=\frac{1}{5}$, titik $(0,\frac{1}{5})$, $(-5,\frac{1}{5})$; solid, arsir bawah. Titik $(0,\frac{-4}{5})$ lulus, $(0,\frac{6}{5})$ gagal.
115. **L115.** Batas $y=\frac{-1}{6}x+0$, titik $(0,0)$, $(6,-1)$; solid, arsir bawah. Titik $(0,-1)$ lulus, $(0,1)$ gagal.
116. **L116.** Batas $x=\frac{-1}{2}$, titik $(\frac{-1}{2},0)$, $(\frac{-1}{2},2)$; putus-putus, arsir kiri. Titik $(\frac{-3}{2},0)$ lulus, $(\frac{1}{2},0)$ gagal.
117. **L117.** Batas $y=3x+0$, titik $(0,0)$, $(-1,-3)$; putus-putus, arsir atas. Titik $(0,1)$ lulus, $(0,-1)$ gagal.
118. **L118.** Batas $y=2x+\frac{3}{2}$, titik $(0,\frac{3}{2})$, $(2,\frac{11}{2})$; solid, arsir atas. Titik $(0,\frac{5}{2})$ lulus, $(0,\frac{1}{2})$ gagal.
119. **L119.** Batas $y=\frac{-4}{3}$, titik $(0,\frac{-4}{3})$, $(-3,\frac{-4}{3})$; solid, arsir atas. Titik $(0,\frac{-1}{3})$ lulus, $(0,\frac{-7}{3})$ gagal.
120. **L120.** Batas $y=\frac{-1}{4}x\frac{-5}{4}$, titik $(0,\frac{-5}{4})$, $(-4,\frac{-1}{4})$; putus-putus, arsir bawah. Titik $(0,\frac{-9}{4})$ lulus, $(0,\frac{-1}{4})$ gagal.
121. **L121.** Batas $y=\frac{-2}{5}x+0$, titik $(0,0)$, $(5,-2)$; putus-putus, arsir bawah. Titik $(0,-1)$ lulus, $(0,1)$ gagal.
122. **L122.** Batas $y=\frac{-1}{2}x\frac{-7}{6}$, titik $(0,\frac{-7}{6})$, $(-6,\frac{11}{6})$; solid, arsir bawah. Titik $(0,\frac{-13}{6})$ lulus, $(0,\frac{-1}{6})$ gagal.
123. **L123.** Batas $x=2$, titik $(2,0)$, $(2,-4)$; solid, arsir kiri. Titik $(1,0)$ lulus, $(3,0)$ gagal.
124. **L124.** Batas $y=9$, titik $(0,9)$, $(1,9)$; putus-putus, arsir atas. Titik $(0,10)$ lulus, $(0,8)$ gagal.
125. **L125.** Batas $y=\frac{1}{2}x+0$, titik $(0,0)$, $(-2,-1)$; putus-putus, arsir atas. Titik $(0,1)$ lulus, $(0,-1)$ gagal.
126. **L126.** Batas $y=\frac{-2}{3}x\frac{-11}{3}$, titik $(0,\frac{-11}{3})$, $(-3,\frac{-5}{3})$; solid, arsir bawah. Titik $(0,\frac{-14}{3})$ lulus, $(0,\frac{-8}{3})$ gagal.
127. **L127.** $Ax+By=C$, dengan $(A,B)\ne(0,0)$.
128. **L128.** $y=mx+b$ (nonvertikal).
129. **L129.** $y-y_0=m(x-x_0)$.
130. **L130.** Ya, karena Δy dan Δx searah.
131. **L131.** Turun 3.
132. **L132.** Horizontal 0, vertikal tak terdefinisi.
133. **L133.** Slope sama, intersep berbeda.
134. **L134.** Pada garis grafik persamaan tersebut.
135. **L135.** Garis miring.
136. **L136.** Tanda pada batas nol; tidak menentukan sisi.

## 6. Evaluasi penguasaan (25 soal)

1. **U1.** Gambar pada garis bilangan $-7x+3>-11$.
2. **U2.** Gambar $-8<-2x+4\le6$ pada garis bilangan.
3. **U3.** Plot $(-2,4),(3,-1),(0,3),(-1,-2)$.
4. **U4.** Baca P2,P4,P6 dari panel P.
5. **U5.** Apa bentuk grafik $2y+3x=-7$?
6. **U6.** Apa bentuk umum garis?
7. **U7.** Apa bentuk slope-intercept?
8. **U8.** Letak geometris pasangan solusi persamaan linear?
9. **U9.** Jika slope -3/7, dan maju 7 ke kanan, apa geraknya?
10. **U10.** Cari slope dari $(-4,1)$, $(2,10)$.
11. **U11.** Cari slope dari $(3,-4)$, $(3,7)$.
12. **U12.** Tentukan slope dan intersep dari $4x-7y=3$.
13. **U13.** Apakah slope positif naik ke kanan?
14. **U14.** Cari persamaan dengan $m=4$ melalui $(0,-5)$.
15. **U15.** Cari persamaan dengan $m=\frac{-3}{4}$ melalui $(0,\frac{2}{3})$.
16. **U16.** Cari persamaan dengan $m=\frac{2}{5}$ melalui $(-2,3)$.
17. **U17.** Cari persamaan dengan $m=7$ melalui $(0,0)$.
18. **U18.** Cari persamaan dari $(5,3)$, $(1,-3)$.
19. **U19.** Gambar $2x-5y=7$ (intersep bila berbeda, atau dua titik).
20. **U20.** Gambar $-4x+3y=-9$ (intersep bila berbeda, atau dua titik).
21. **U21.** Gambar $3x+3y=9$ (intersep bila berbeda, atau dua titik).
22. **U22.** Gambar $4y=-7$ (intersep bila berbeda, atau dua titik).
23. **U23.** Gambar $1x=-3$ (intersep bila berbeda, atau dua titik).
24. **U24.** Gambar daerah $2x+3y>6$.
25. **U25.** Baca panel C dan berikan persamaan.

## 7. Pembahasan evaluasi (buka sesudah selesai)

1. **U1.** Isolasi: $x<2$. Ujung terbuka, sinar kiri.
2. **U2.** $-1\lex<6$; kiri tertutup, kanan terbuka.
3. **U3.** II, IV, sumbu-y positif, III.
4. **U4.** (-3,4), (-2,-3), (1,-2/3)
5. **U5.** Garis miring.
6. **U6.** $Ax+By=C$, dengan $(A,B)\ne(0,0)$.
7. **U7.** $y=mx+b$ (nonvertikal).
8. **U8.** Pada garis grafik persamaan tersebut.
9. **U9.** Turun 3.
10. **U10.** Selisih $\Delta x=6,\Delta y=9$; $m=\frac{3}{2}$. 
11. **U11.** Vertikal $x=3$, slope tak terdefinisi.
12. **U12.** $y=\frac{4}{7}x\frac{-3}{7}$; slope $\frac{4}{7}$, intersep $(0,\frac{-3}{7})$.
13. **U13.** Ya, karena Δy dan Δx searah.
14. **U14.** $b=-5-(4)(0)=-5$, maka $y=4x-5$.
15. **U15.** $b=\frac{2}{3}-(\frac{-3}{4})(0)=\frac{2}{3}$, maka $y=\frac{-3}{4}x+\frac{2}{3}$.
16. **U16.** $b=3-(\frac{2}{5})(-2)=\frac{19}{5}$, maka $y=\frac{2}{5}x+\frac{19}{5}$.
17. **U17.** $b=0-(7)(0)=0$, maka $y=7x+0$.
18. **U18.** Selisih $\Delta x=-4,\Delta y=-6$; $m=\frac{3}{2}$. $b=\frac{-9}{2}$, sehingga $y=\frac{3}{2}x\frac{-9}{2}$.
19. **U19.** $y=\frac{2}{5}x\frac{-7}{5}$; intersep $(\frac{7}{2},0)$ dan $(0,\frac{-7}{5})$. Tiga titik cek $(0,\frac{-7}{5})$, $(-5,\frac{-17}{5})$, $(5,\frac{3}{5})$.
20. **U20.** $y=\frac{4}{3}x-3$; intersep $(\frac{9}{4},0)$ dan $(0,-3)$. Tiga titik cek $(0,-3)$, $(3,1)$, $(-3,-7)$.
21. **U21.** $y=-1x+3$; intersep $(3,0)$ dan $(0,3)$. Tiga titik cek $(0,3)$, $(3,0)$, $(-3,6)$.
22. **U22.** $y=\frac{-7}{4}$; Tiga titik cek $(0,\frac{-7}{4})$, $(4,\frac{-7}{4})$, $(-4,\frac{-7}{4})$.
23. **U23.** $x=-3$; Tiga titik cek $(-3,0)$, $(-3,-1)$, $(-3,1)$.
24. **U24.** Batas $y=\frac{-2}{3}x+2$, titik $(0,2)$, $(3,0)$; putus-putus, arsir atas. Titik $(0,3)$ lulus, $(0,1)$ gagal.
25. **U25.** $y=\frac{-1}{4}x+2$

## 8. Gerbang kemahiran dan perbaikan

Prioritaskan ketepatan domain (garis bilangan atau bidang), kesetaraan aljabar, pembacaan skala, arah arsiran, dan kasus garis vertikal. Jika satu dari lima kesalahan dasar itu terjadi, ulangi bab terkait dan kerjakan kembali soal sekeluarga dengan angka baru. Nilai bukan bukti memahami bila proses tidak dapat diterangkan. Bab 7 selesai secara cakupan naskah; penguasaan pembaca harus dibuktikan dari latihan sendiri.

**Kredit:** Ellis dan Burzynski, *Elementary Algebra*, R2 §7.1 hlm. 411–412, §7.9 hlm. 497–498, §7.10 hlm. 498–508, §7.11 hlm. 508–512, S7 hlm. 513–543; halaman 544 tidak memuat materi lanjutan. Semua formulasi dan soal orisinal. Label ringkasan sumber §6.7 seharusnya §7.7 untuk bentuk persamaan garis; tujuan §7.1 tentang grafik persamaan dua peubah seharusnya §7.4; label ujian 7.403 seharusnya §7.8. Kita tidak mengutip spekulasi fisika dari §7.2 sebagai fakta.
