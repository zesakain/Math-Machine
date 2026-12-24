# Bab 4.4 E — Kemiringan, intersep, dan menggambar dengan langkah

> Prasyarat: 4.4 D. Kini satu garis dipahami lewat dua bilangan: perubahan per satuan dan posisi awal. Bentuk ini cocok untuk garis nonvertikal; jangan memaksakannya pada garis tegak.

## 1. Dari bentuk umum ke bentuk kemiringan–intersep

Mulai dari \(Ax+By=C\), dengan \(B\ne0\). Kurangkan \(Ax\) pada kedua ruas, lalu bagi seluruh ruas dengan \(B\).

\[
By=C-Ax,\qquad y=-\frac{A}{B}x+\frac CB.
\]

Gunakan nama baru \(m=-A/B\), \(b=C/B\), sehingga bentuknya

\[
\boxed{y=mx+b}.
\]

Di sini \(B\) adalah koefisien persamaan umum, sedangkan \(b\) adalah posisi potong sumbu-\(y\); bukan huruf untuk kuantitas yang sama. Kita menggunakan kapital untuk menghindari kerancuan notasi dalam buku sumber. Bentuk \(y=mx+b\) disebut **slope-intercept form** (bentuk kemiringan–intersep). Jika \(B=0\), langkah membagi itu ilegal; grafik vertikal tetap dalam bentuk \(x=k\).

Contoh \(5x+4y=12\): \(4y=-5x+12\), kemudian \(y=-5x/4+3\). Jadi \(m=-5/4,b=3\). Jangan membagi satu suku saja. Contoh \(-6x-2y=10\): \(-2y=6x+10\Rightarrow y=-3x-5\). Contoh \(3x-2y=0\): \(y=3x/2+0\). Contoh \(2y=7x-3\) belum dalam bentuk yang dimaksud sampai dibagi menjadi \(y=7x/2-3/2\). \(y+2=4x\) menjadi \(y=4x-2\). \(y=0.6x-1.25\) sudah sesuai; \(m=3/5,b=-5/4\).

**Etimologi dan epistemologi.** *Slope* berarti kemiringan atau lereng; berkaitan dengan kata Inggris *slope* yang menunjuk keadaan miring. *Gradien*, dari Latin *gradi* (melangkah), dalam bab ini sinonim kemiringan grafik satu peubah. Huruf \(m\) adalah konvensi; asal khusus penggunaannya tidak perlu diduga-duga. *Intersep* dari Latin *intercipere*, memotong. Pengetahuan tentang kemiringan tidak berasal dari kesan visual belaka; kita mendefinisikannya sebagai rasio selisih terarah, lalu membuktikan konsistensinya untuk setiap pasangan titik pada garis yang sama.

## 2. Makna kedua bilangan: mulai dari titik, lalu bergerak

Masukkan \(x=0\) ke \(y=mx+b\). Kita memperoleh \(y=b\); jadi **titik** intersep ialah \((0,b)\), sedangkan **nilai** intersep ialah \(b\). Keduanya sering disebut intersep tetapi tipe objeknya berbeda.

Pilih \(x=t\), sehingga \(y=mt+b\). Jika \(x\) dinaikkan satu satuan, \(x'=t+1\), maka

\[
y'=m(t+1)+b=mt+b+m=y+m.
\]

Jadi \(m\) adalah perubahan pada \(y\) untuk satu kenaikan \(x\). Untuk langkah \(h\) berapa pun, \(y(t+h)-y(t)=mh\). Jika \(m=4\), pergi satu ke kanan berarti empat ke atas. Jika \(m=-2/3\), pergi tiga ke kanan berarti dua ke bawah. \(m=0\) berarti tidak berubah, bukan tidak memiliki slope. Satuan kemiringan adalah satuan \(y\) per satuan \(x\); untuk waktu dan jarak, misalnya meter per detik. Angka sebesar 2 tidak sendiri mengatakan bahwa lereng fisik curam sampai skala dan satuannya jelas.

Bandingkan \(y=x+1\) dan \(y=4x+1\). Sesudah bergerak satu unit ke kanan dari \((0,1)\), kita mencapai \((1,2)\) dan \((1,5)\); yang kedua berubah lebih besar. Bandingkan \(m=-3\) dengan \(m=1/2\): nilai pertama lebih kecil sebagai bilangan, tetapi \(|-3|> |1/2|\), sehingga lebih curam pada skala sumbu yang sama. Tanda menunjukkan arah, magnitudo menunjukkan besarnya perubahan. Bila skala layar diubah, kemiringan matematis tidak berubah meskipun tampak lebih landai.

| \(x\) | \(y=2x-1\) | \(y=-2x+1\) | \(y=3\) |
|---:|---:|---:|---:|
| -1 | -3 | 3 | 3 |
| 0 | -1 | 1 | 3 |
| 1 | 1 | -1 | 3 |
| 2 | 3 | -3 | 3 |

Tidak semua fungsi berubah dengan rasio sama. Untuk \(y=x^2\), perubahan dari 0 ke 1 ialah 1, tetapi dari 1 ke 2 ialah 3. Kita tidak boleh menggunakan satu \(m\) permanen dari dua titik dan mengklaim kurva tersebut garis.

## 3. Rumus slope dari dua titik dan pembuktian

**Subskrip** (Latin *sub*, di bawah, dan *scribere*, menulis) adalah indeks kecil, misalnya angka 1 dalam \(x_1\), untuk membedakan peubah atau objek; bukan perkalian. Pilih dua titik berbeda \(P=(x_1,y_1)\), \(Q=(x_2,y_2)\). Selisih \(\Delta x=x_2-x_1\), \(\Delta y=y_2-y_1\); huruf Yunani delta besar \(\Delta\) dipakai sebagai tanda perubahan. Perubahan itu terarah, dapat positif, negatif atau nol.

Bila \(x_2\ne x_1\),

\[
\boxed{m=\frac{y_2-y_1}{x_2-x_1}}.
\]

Ini konsisten karena pada garis nonvertikal keduanya memenuhi \(y_1=mx_1+b\), \(y_2=mx_2+b\). Kurangkan: \(y_2-y_1=m(x_2-x_1)\). Bagi dengan selisih tak nol. Menukar urutan kedua titik mengalikan pembilang dan penyebut dengan -1; hasil sama. Menukar satu saja membalik tanda, kecuali hasil nol.

Contoh \(P=(-3,4), Q=(1,-2)\): \(\Delta x=1-(-3)=4\), \(\Delta y=-2-4=-6\). \(m=-6/4=-3/2\). Jika dibalik, \((4-(-2))/(-3-1)=6/(-4)=-3/2\). Contoh \(P=(2,5),Q=(-4,2)\): \(\Delta x=-6,\Delta y=-3\); keduanya turun saat bergerak ke kiri, namun slope positif \(1/2\). Contoh pecahan \(P=(1/2,3/4),Q=(5/2,-1/4)\): \(\Delta x=2\), \(\Delta y=-1\), \(m=-1/2\).

Contoh \(P=(1,4),Q=(6,4)\): \(m=0/5=0\), garis horizontal. Contoh \(P=(-2,4),Q=(-2,-5)\): \(\Delta x=0,\Delta y=-9\); pembagian tak terdefinisi, garis vertikal. Dua titik yang identik menghasilkan \(0/0\); selain tak terdefinisi, informasi hanya satu titik sehingga tidak menentukan garis. Mengatakan slope garis vertikal "tak hingga" bukan nilai slope real. Tidak ada \(m\in\mathbb R\) yang cocok.

## 4. Garis sejajar, berimpit dan berpotongan

*Paralel*, dari Yunani *parallēlos*, berada di samping satu sama lain. Garis sejajar yang berbeda tidak bertemu di bidang Euclid. Untuk garis nonvertikal \(y=m_1x+b_1\) dan \(y=m_2x+b_2\), titik pertemuan harus memiliki ordinat yang sama:

\[
(m_1-m_2)x=b_2-b_1.
\]

- Jika \(m_1\ne m_2\), terdapat tepat satu \(x\) dan satu \(y\). Garis berpotongan.
- Jika \(m_1=m_2\) tetapi \(b_1\ne b_2\), persamaan menghasilkan \(0=\) bilangan tak nol. Dua garis berbeda sejajar.
- Jika \(m_1=m_2,b_1=b_2\), kedua persamaan menyatakan garis yang sama (berimpit); semua titiknya sama, bukan sejajar berbeda.
- Dua garis vertikal \(x=k_1,x=k_2\) berbeda sejajar ketika konstanta berbeda; jika sama, berimpit. Garis vertikal dan nonvertikal selalu bertemu tepat di \((k,mk+b)\).

Contoh \(y=3x+2\) dan \(y=3x-4\) berbeda sejajar. \(y=3x+2\) dan \(y=-x+6\) bertemu ketika \(4x=4\), yakni \((1,5)\). Sumber menyatakan garis sejajar mempunyai slope sama; di sini syarat nonvertikal dan garis berbeda dinyatakan eksplisit untuk menghindari salah klasifikasi.

## 5. Menggambar lewat intersep dan langkah

Untuk \(y=mx+b\), jika \(m=p/q\) dengan \(q\ne0\), dari \((0,b)\) kita dapat langsung menuju \((q,b+p)\). Pembuktiannya: pada \(x=q\), \(y=(p/q)q+b=p+b\). Kita bisa juga menuju \((-q,b-p)\), karena rasio \((-p)/(-q)=p/q\). Tidak perlu menghitung intersep-\(x\) jika metode ini lebih praktis.

1. Plot titik potong-\(y\), \((0,b)\).
2. Tulis slope sebagai rasio terarah. Biasanya pilih \(q>0\).
3. Bergerak \(p\) vertikal (negatif berarti turun) dan \(q\) horizontal (positif berarti kanan); urutan gerakan tidak berpengaruh terhadap posisi akhir. Titik siku dalam langkah adalah alat bantu, belum tentu di garis.
4. Plot titik akhir, lalu tarik garis melalui kedua titik berbeda.
5. Uji titik lain, misalnya gerak yang berlawanan. Tampilkan garis menerus.

![Empat contoh langkah vertikal dan horizontal dengan tanda dan intersep.](assets/slope-steps.svg)

**Contoh 1:** \(y=3x/5-2\). Mulai \((0,-2)\). Naik 3, kanan 5 → \((5,1)\). Sebaliknya turun 3 dan kiri 5 → \((-5,-5)\). Rasio tetap \(3/5\). Untuk satu langkah kanan, naik \(3/5\).

**Contoh 2:** \(y=-2x/3+5/2\). Mulai \((0,5/2)\), turun 2, kanan 3 → \((3,1/2)\). Atau naik 2, kiri 3 → \((-3,9/2)\). Intersep pecahan sah dan skala perlu memuat setengah satuan.

**Contoh 3:** \(y=-4x\). Mulai di asal, tulis \(-4=-4/1\). Turun 4, kanan 1 → \((1,-4)\); atau naik 4, kiri 1 → \((-1,4)\). Garis \(y=x\) naik satu untuk satu ke kanan; \(y=-x\) turun satu untuk satu ke kanan.

**Contoh 4:** \(y=2\). Tulis \(m=0/1\). Dari \((0,2)\), gerak horizontal saja hingga \((1,2)\). Untuk \(x=2\) metode tidak berlaku; tarik garis tegak melalui \((2,0),(2,1)\).

**Contoh 5:** \(4x+6y=-12\). Ubah ke \(y=-2x/3-2\). Mulai \((0,-2)\), turun 2 dan kanan 3 → \((3,-4)\). Cek \(4(3)+6(-4)=-12\). Jika garis tidak muat, gunakan \(\Delta x=-3,\Delta y=2\); titik ketiga \((-3,0)\). Hal yang sama dapat dikerjakan lewat dua intersep, tetapi pada garis melalui asal intersep saja tidak cukup.

Jika \(m\) real irasional, prinsip \(y(t+h)-y(t)=mh\) masih berlaku. Ambil \(h=1\), misalnya \(y=\sqrt2x+1\): titik \((0,1),(1,1+\sqrt2)\). Gambarkan pendekatannya sambil menyimpan bentuk eksak dalam hitungan. Metode langkah bilangan bulat hanya nyaman bagi slope rasional.

## 6. Kalkulator: selisih kecil dan pembulatan

Hitung \(m,b\) pada \(4.75x-12.40y=3.16\). \(m=475/1240=95/248\approx0.38\), \(b=-316/1240=-79/310\approx-0.25\). Jangan membulatkan koefisien sebelum pembagian karena dapat mengubah hasil.

Dua titik \((0.004,-0.008)\), \((-0.002,0.001)\) memiliki \(\Delta y=0.009\), \(\Delta x=-0.006\), \(m=-1.5\). Titik \((12.43,8.75)\), \((12.43,9.21)\) adalah contoh garis vertikal, bukan slope numerik hasil error kalkulator. Titik \((12.43,8.75)\), \((99.4,8.75)\) adalah contoh horizontal, slope 0. Selisih yang sangat kecil tetap bukan nol jika data eksak berbeda; dalam pengukuran nyata, keterbatasan presisi perlu dilaporkan.

## 7. Sepuluh review dan koreksi konsep

- Pangkat nol \((x^2y^3)^0=1\) jika \(xy\ne0\); pada dasar nol tidak diberi nilai oleh aturan ini.
- Persamaan \(4x-3(5-x)-2(x-1)+8=0\) memberi \(5x-5=0\Rightarrow x=1\).
- Kalimat "tiga kali suatu bilangan, dibagi empat, lalu dikurangi enam, hasil nol" menjadi \(3n/4-6=0\), jadi \(n=8\).
- Substitusi \(-2y+9=x+1\) ketika \(x=-4\): \(-2y+9=-3\Rightarrow y=6\).
- Grafik \(2x+y=6\) lewat \((3,0),(0,6)\).
- Pertidaksamaan \(3-5x\ge x-9\): \(12\ge6x\Rightarrow x\le2\). Titik 2 termasuk.
- Grafik satu peubah \(y+4>1\) pada garis bilangan \(y>-3\), titik -3 terbuka, arsiran kanan; jika domain justru bidang dua peubah, arsiran berupa setengah bidang, pembahasan di §7.8.
- Grafik \(y=-4\) adalah garis horizontal, bukan titik tunggal.
- \(-5y-2x=15\Rightarrow y=-2x/5-3\), slope \(-2/5\), intersep \((0,-3)\).
- Titik \((-2,3),(2,-5)\) memberi \(-8/4=-2\).

## 8. Latihan bertingkat (123 soal)

Gunakan nilai eksak; pilih metode yang diminta. Dalam bagian gambar, dua titik berbeda wajib dan titik ketiga memeriksa.

1. **L1.** Ubah ke bentuk kemiringan–intersep dan baca kedua nilai $1y=-1x+0$.
2. **L2.** Ubah ke bentuk kemiringan–intersep dan baca kedua nilai $-2x-2y=-16$.
3. **L3.** Ubah ke bentuk kemiringan–intersep dan baca kedua nilai $3x-3y=-15$.
4. **L4.** Ubah ke bentuk kemiringan–intersep dan baca kedua nilai $4y=4x-14$.
5. **L5.** Ubah ke bentuk kemiringan–intersep dan baca kedua nilai $5x-5y=0$.
6. **L6.** Ubah ke bentuk kemiringan–intersep dan baca kedua nilai $-6x-6y=-12$.
7. **L7.** Ubah ke bentuk kemiringan–intersep dan baca kedua nilai $7y=-1x-11$.
8. **L8.** Ubah ke bentuk kemiringan–intersep dan baca kedua nilai $-2x-1y=-10$.
9. **L9.** Ubah ke bentuk kemiringan–intersep dan baca kedua nilai $3x-2y=0$.
10. **L10.** Ubah ke bentuk kemiringan–intersep dan baca kedua nilai $3y=4x-8$.
11. **L11.** Ubah ke bentuk kemiringan–intersep dan baca kedua nilai $5x-4y=-7$.
12. **L12.** Ubah ke bentuk kemiringan–intersep dan baca kedua nilai $-6x-5y=-6$.
13. **L13.** Ubah ke bentuk kemiringan–intersep dan baca kedua nilai $6y=-1x+0$.
14. **L14.** Ubah ke bentuk kemiringan–intersep dan baca kedua nilai $-2x-7y=-4$.
15. **L15.** Ubah ke bentuk kemiringan–intersep dan baca kedua nilai $3x-1y=-3$.
16. **L16.** Ubah ke bentuk kemiringan–intersep dan baca kedua nilai $2y=4x-2$.
17. **L17.** Ubah ke bentuk kemiringan–intersep dan baca kedua nilai $5x-3y=0$.
18. **L18.** Ubah ke bentuk kemiringan–intersep dan baca kedua nilai $-6x-4y=0$.
19. **L19.** Ubah ke bentuk kemiringan–intersep dan baca kedua nilai $5y=-1x+1$.
20. **L20.** Ubah ke bentuk kemiringan–intersep dan baca kedua nilai $-2x-6y=2$.
21. **L21.** Ubah ke bentuk kemiringan–intersep dan baca kedua nilai $3x-7y=0$.
22. **L22.** Ubah ke bentuk kemiringan–intersep dan baca kedua nilai $1y=4x+4$.
23. **L23.** Ubah ke bentuk kemiringan–intersep dan baca kedua nilai $5x-2y=5$.
24. **L24.** Ubah ke bentuk kemiringan–intersep dan baca kedua nilai $-6x-3y=6$.
25. **L25.** Ubah ke bentuk kemiringan–intersep dan baca kedua nilai $4y=-1x+0$.
26. **L26.** Ubah ke bentuk kemiringan–intersep dan baca kedua nilai $-2x-5y=8$.
27. **L27.** Ubah ke bentuk kemiringan–intersep dan baca kedua nilai $3x-6y=9$.
28. **L28.** Ubah ke bentuk kemiringan–intersep dan baca kedua nilai $7y=4x+10$.
29. **L29.** Ubah ke bentuk kemiringan–intersep dan baca kedua nilai $5x-1y=0$.
30. **L30.** Ubah ke bentuk kemiringan–intersep dan baca kedua nilai $-6x-2y=12$.
31. **L31.** Ubah ke bentuk kemiringan–intersep dan baca kedua nilai $3y=-1x+13$.
32. **L32.** Ubah ke bentuk kemiringan–intersep dan baca kedua nilai $-2x-4y=14$.
33. **L33.** Cari slope dari titik $(-10,-3)$ dan $(-10,-3)$.
34. **L34.** Cari slope dari titik $(-9,-2)$ dan $(-12,-4)$.
35. **L35.** Cari slope dari titik $(-8,-1)$ dan $(-10,-2)$.
36. **L36.** Cari slope dari titik $(-7,0)$ dan $(-8,2)$.
37. **L37.** Cari slope dari titik $(-6,1)$ dan $(-5,1)$.
38. **L38.** Cari slope dari titik $(-5,2)$ dan $(-5,4)$.
39. **L39.** Cari slope dari titik $(-4,3)$ dan $(-2,6)$.
40. **L40.** Cari slope dari titik $(-3,-3)$ dan $(0,-6)$.
41. **L41.** Cari slope dari titik $(-2,-2)$ dan $(2,-2)$.
42. **L42.** Cari slope dari titik $(-1,-1)$ dan $(-5,-2)$.
43. **L43.** Cari slope dari titik $(0,0)$ dan $(0,2)$.
44. **L44.** Cari slope dari titik $(1,1)$ dan $(-1,2)$.
45. **L45.** Cari slope dari titik $(2,2)$ dan $(1,2)$.
46. **L46.** Cari slope dari titik $(3,3)$ dan $(4,6)$.
47. **L47.** Cari slope dari titik $(4,-3)$ dan $(5,-6)$.
48. **L48.** Cari slope dari titik $(5,-2)$ dan $(5,-4)$.
49. **L49.** Cari slope dari titik $(6,-1)$ dan $(9,-1)$.
50. **L50.** Cari slope dari titik $(7,0)$ dan $(11,2)$.
51. **L51.** Cari slope dari titik $(8,1)$ dan $(4,2)$.
52. **L52.** Cari slope dari titik $(9,2)$ dan $(6,4)$.
53. **L53.** Cari slope dari titik $(10,3)$ dan $(10,3)$.
54. **L54.** Cari slope dari titik $(11,-3)$ dan $(10,-6)$.
55. **L55.** Cari slope dari titik $(12,-2)$ dan $(13,-4)$.
56. **L56.** Cari slope dari titik $(13,-1)$ dan $(14,-2)$.
57. **L57.** Cari slope dari titik $(14,0)$ dan $(16,0)$.
58. **L58.** Cari slope dari titik $(15,1)$ dan $(15,2)$.
59. **L59.** Cari slope dari titik $(16,2)$ dan $(20,4)$.
60. **L60.** Cari slope dari titik $(17,3)$ dan $(13,6)$.
61. **L61.** Cari slope dari titik $(18,-3)$ dan $(15,-3)$.
62. **L62.** Cari slope dari titik $(19,-2)$ dan $(17,-4)$.
63. **L63.** Cari slope dari titik $(\frac{1}{100},\frac{-1}{250})$ dan $(\frac{1}{100},\frac{-1}{250})$ (bulatkan ke perseratus jika terdefinisi).
64. **L64.** Cari slope dari titik $(\frac{1}{50},\frac{-3}{1000})$ dan $(\frac{7}{100},\frac{3}{1000})$ (bulatkan ke perseratus jika terdefinisi).
65. **L65.** Cari slope dari titik $(\frac{3}{100},\frac{-1}{500})$ dan $(\frac{2}{25},\frac{1}{250})$ (bulatkan ke perseratus jika terdefinisi).
66. **L66.** Cari slope dari titik $(\frac{1}{25},\frac{-1}{1000})$ dan $(\frac{9}{100},\frac{-1}{1000})$ (bulatkan ke perseratus jika terdefinisi).
67. **L67.** Cari slope dari titik $(\frac{1}{20},0)$ dan $(\frac{1}{20},\frac{3}{500})$ (bulatkan ke perseratus jika terdefinisi).
68. **L68.** Cari slope dari titik $(\frac{3}{50},\frac{1}{1000})$ dan $(\frac{11}{100},\frac{7}{1000})$ (bulatkan ke perseratus jika terdefinisi).
69. **L69.** Cari slope dari titik $(\frac{7}{100},\frac{1}{500})$ dan $(\frac{3}{25},\frac{1}{500})$ (bulatkan ke perseratus jika terdefinisi).
70. **L70.** Cari slope dari titik $(\frac{2}{25},\frac{3}{1000})$ dan $(\frac{13}{100},\frac{9}{1000})$ (bulatkan ke perseratus jika terdefinisi).
71. **L71.** Tentukan slope dan intersep eksak serta pembulatan perseratus $6.13x+8.41y=1.77$.
72. **L72.** Tentukan slope dan intersep eksak serta pembulatan perseratus $6.60x+8.58y=1.49$.
73. **L73.** Tentukan slope dan intersep eksak serta pembulatan perseratus $7.07x+8.75y=1.21$.
74. **L74.** Tentukan slope dan intersep eksak serta pembulatan perseratus $7.54x+8.92y=0.93$.
75. **L75.** Tentukan slope dan intersep eksak serta pembulatan perseratus $8.01x+9.09y=0.65$.
76. **L76.** Tentukan slope dan intersep eksak serta pembulatan perseratus $8.48x+9.26y=0.37$.
77. **L77.** Tentukan slope dan intersep eksak serta pembulatan perseratus $8.95x+9.43y=0.09$.
78. **L78.** Tentukan slope dan intersep eksak serta pembulatan perseratus $9.42x+9.60y=-0.19$.
79. **L79.** Gambar dengan metode langkah $0x+1y=0$.
80. **L80.** Gambar dengan metode langkah $-1x+2y=-10$.
81. **L81.** Gambar dengan metode langkah $2x+3y=-9$.
82. **L82.** Gambar dengan metode langkah $-3x+4y=-8$.
83. **L83.** Gambar dengan metode langkah $4x+5y=0$.
84. **L84.** Gambar dengan metode langkah $-5x+6y=-6$.
85. **L85.** Gambar dengan metode langkah $6x+1y=-5$.
86. **L86.** Gambar dengan metode langkah $-7x+2y=-4$.
87. **L87.** Gambar dengan metode langkah $0x+3y=0$.
88. **L88.** Gambar dengan metode langkah $-1x+4y=-2$.
89. **L89.** Gambar dengan metode langkah $2x+5y=-1$.
90. **L90.** Gambar dengan metode langkah $-3x+6y=0$.
91. **L91.** Gambar dengan metode langkah $4x+1y=0$.
92. **L92.** Gambar dengan metode langkah $-5x+2y=2$.
93. **L93.** Gambar dengan metode langkah $6x+3y=3$.
94. **L94.** Gambar dengan metode langkah $-7x+4y=4$.
95. **L95.** Gambar dengan metode langkah $0x+5y=0$.
96. **L96.** Gambar dengan metode langkah $-1x+6y=6$.
97. **L97.** Gambar dengan metode langkah $2x+1y=7$.
98. **L98.** Gambar dengan metode langkah $-3x+2y=8$.
99. **L99.** Gambar dengan metode langkah $4x+3y=0$.
100. **L100.** Gambar dengan metode langkah $-5x+4y=10$.
101. **L101.** Gambar dengan metode langkah $6x+5y=11$.
102. **L102.** Gambar dengan metode langkah $-7x+6y=12$.
103. **L103.** Gambar dengan metode langkah $0x+1y=0$.
104. **L104.** Gambar dengan metode langkah $-1x+2y=14$.
105. **L105.** Gambar dengan metode langkah $2x+3y=15$.
106. **L106.** Gambar dengan metode langkah $-3x+4y=16$.
107. **L107.** Gambar dengan metode langkah $4x+5y=0$.
108. **L108.** Gambar dengan metode langkah $-5x+6y=18$.
109. **L109.** Apakah dua garis $y=4x+2$ dan $y=4x-1$ berpotongan?
110. **L110.** Apakah $y=2x+6$ dan $3y=6x+18$ sejajar berbeda?
111. **L111.** Klasifikasikan $x=1$ dan $x=5$.
112. **L112.** Bandingkan kecuraman $m=-5$ dan $m=2$.
113. **L113.** Apa risiko menggambar dari $m=2/5$ dengan 2 ke kanan dan 5 ke atas?
114. **L114.** Pangkat $(a^3b)^0$?
115. **L115.** Selesaikan $3z-2(4-z)+7=0$.
116. **L116.** Lima kali bilangan dibagi dua kemudian dikurangi sepuluh menghasilkan nol. Bilangan?
117. **L117.** Jika $4y+x=8$ dan $x=-4$, cari $y$.
118. **L118.** Gambar $3x+2y=12$ dengan intersep.
119. **L119.** Selesaikan $4-2x\ge x-8$.
120. **L120.** Gambarkan $y-2<5$ pada garis bilangan.
121. **L121.** Gambar $y=5$.
122. **L122.** Gambar $x=-3$.
123. **L123.** Mengapa dua titik sama tidak menentukan garis?

## 9. Pembahasan latihan

1. **L1.** $y=-1x+0$, $m=-1$, intersep $(0,0)$.
2. **L2.** $y=-1x+8$, $m=-1$, intersep $(0,8)$.
3. **L3.** $y=1x+5$, $m=1$, intersep $(0,5)$.
4. **L4.** $y=1x\frac{-7}{2}$, $m=1$, intersep $(0,\frac{-7}{2})$.
5. **L5.** $y=1x+0$, $m=1$, intersep $(0,0)$.
6. **L6.** $y=-1x+2$, $m=-1$, intersep $(0,2)$.
7. **L7.** $y=\frac{-1}{7}x\frac{-11}{7}$, $m=\frac{-1}{7}$, intersep $(0,\frac{-11}{7})$.
8. **L8.** $y=-2x+10$, $m=-2$, intersep $(0,10)$.
9. **L9.** $y=\frac{3}{2}x+0$, $m=\frac{3}{2}$, intersep $(0,0)$.
10. **L10.** $y=\frac{4}{3}x\frac{-8}{3}$, $m=\frac{4}{3}$, intersep $(0,\frac{-8}{3})$.
11. **L11.** $y=\frac{5}{4}x+\frac{7}{4}$, $m=\frac{5}{4}$, intersep $(0,\frac{7}{4})$.
12. **L12.** $y=\frac{-6}{5}x+\frac{6}{5}$, $m=\frac{-6}{5}$, intersep $(0,\frac{6}{5})$.
13. **L13.** $y=\frac{-1}{6}x+0$, $m=\frac{-1}{6}$, intersep $(0,0)$.
14. **L14.** $y=\frac{-2}{7}x+\frac{4}{7}$, $m=\frac{-2}{7}$, intersep $(0,\frac{4}{7})$.
15. **L15.** $y=3x+3$, $m=3$, intersep $(0,3)$.
16. **L16.** $y=2x-1$, $m=2$, intersep $(0,-1)$.
17. **L17.** $y=\frac{5}{3}x+0$, $m=\frac{5}{3}$, intersep $(0,0)$.
18. **L18.** $y=\frac{-3}{2}x+0$, $m=\frac{-3}{2}$, intersep $(0,0)$.
19. **L19.** $y=\frac{-1}{5}x+\frac{1}{5}$, $m=\frac{-1}{5}$, intersep $(0,\frac{1}{5})$.
20. **L20.** $y=\frac{-1}{3}x\frac{-1}{3}$, $m=\frac{-1}{3}$, intersep $(0,\frac{-1}{3})$.
21. **L21.** $y=\frac{3}{7}x+0$, $m=\frac{3}{7}$, intersep $(0,0)$.
22. **L22.** $y=4x+4$, $m=4$, intersep $(0,4)$.
23. **L23.** $y=\frac{5}{2}x\frac{-5}{2}$, $m=\frac{5}{2}$, intersep $(0,\frac{-5}{2})$.
24. **L24.** $y=-2x-2$, $m=-2$, intersep $(0,-2)$.
25. **L25.** $y=\frac{-1}{4}x+0$, $m=\frac{-1}{4}$, intersep $(0,0)$.
26. **L26.** $y=\frac{-2}{5}x\frac{-8}{5}$, $m=\frac{-2}{5}$, intersep $(0,\frac{-8}{5})$.
27. **L27.** $y=\frac{1}{2}x\frac{-3}{2}$, $m=\frac{1}{2}$, intersep $(0,\frac{-3}{2})$.
28. **L28.** $y=\frac{4}{7}x+\frac{10}{7}$, $m=\frac{4}{7}$, intersep $(0,\frac{10}{7})$.
29. **L29.** $y=5x+0$, $m=5$, intersep $(0,0)$.
30. **L30.** $y=-3x-6$, $m=-3$, intersep $(0,-6)$.
31. **L31.** $y=\frac{-1}{3}x+\frac{13}{3}$, $m=\frac{-1}{3}$, intersep $(0,\frac{13}{3})$.
32. **L32.** $y=\frac{-1}{2}x\frac{-7}{2}$, $m=\frac{-1}{2}$, intersep $(0,\frac{-7}{2})$.
33. **L33.** Titik identik; tidak menentukan satu garis.
34. **L34.** $\Delta y=-2,\Delta x=-3,m=\frac{2}{3}$. Naik ke kanan.
35. **L35.** $\Delta y=-1,\Delta x=-2,m=\frac{1}{2}$. Naik ke kanan.
36. **L36.** $\Delta y=2,\Delta x=-1,m=-2$. Turun ke kanan.
37. **L37.** $\Delta y=0,\Delta x=1,m=0$. Horizontal.
38. **L38.** $\Delta x=0$, $\Delta y=2$; garis vertikal, slope tidak terdefinisi.
39. **L39.** $\Delta y=3,\Delta x=2,m=\frac{3}{2}$. Naik ke kanan.
40. **L40.** $\Delta y=-3,\Delta x=3,m=-1$. Turun ke kanan.
41. **L41.** $\Delta y=0,\Delta x=4,m=0$. Horizontal.
42. **L42.** $\Delta y=-1,\Delta x=-4,m=\frac{1}{4}$. Naik ke kanan.
43. **L43.** $\Delta x=0$, $\Delta y=2$; garis vertikal, slope tidak terdefinisi.
44. **L44.** $\Delta y=1,\Delta x=-2,m=\frac{-1}{2}$. Turun ke kanan.
45. **L45.** $\Delta y=0,\Delta x=-1,m=0$. Horizontal.
46. **L46.** $\Delta y=3,\Delta x=1,m=3$. Naik ke kanan.
47. **L47.** $\Delta y=-3,\Delta x=1,m=-3$. Turun ke kanan.
48. **L48.** $\Delta x=0$, $\Delta y=-2$; garis vertikal, slope tidak terdefinisi.
49. **L49.** $\Delta y=0,\Delta x=3,m=0$. Horizontal.
50. **L50.** $\Delta y=2,\Delta x=4,m=\frac{1}{2}$. Naik ke kanan.
51. **L51.** $\Delta y=1,\Delta x=-4,m=\frac{-1}{4}$. Turun ke kanan.
52. **L52.** $\Delta y=2,\Delta x=-3,m=\frac{-2}{3}$. Turun ke kanan.
53. **L53.** Titik identik; tidak menentukan satu garis.
54. **L54.** $\Delta y=-3,\Delta x=-1,m=3$. Naik ke kanan.
55. **L55.** $\Delta y=-2,\Delta x=1,m=-2$. Turun ke kanan.
56. **L56.** $\Delta y=-1,\Delta x=1,m=-1$. Turun ke kanan.
57. **L57.** $\Delta y=0,\Delta x=2,m=0$. Horizontal.
58. **L58.** $\Delta x=0$, $\Delta y=1$; garis vertikal, slope tidak terdefinisi.
59. **L59.** $\Delta y=2,\Delta x=4,m=\frac{1}{2}$. Naik ke kanan.
60. **L60.** $\Delta y=3,\Delta x=-4,m=\frac{-3}{4}$. Turun ke kanan.
61. **L61.** $\Delta y=0,\Delta x=-3,m=0$. Horizontal.
62. **L62.** $\Delta y=-2,\Delta x=-2,m=1$. Naik ke kanan.
63. **L63.** Titik identik; tidak menentukan satu garis.
64. **L64.** $\Delta y=\frac{3}{500},\Delta x=\frac{1}{20},m=\frac{3}{25}$. Naik ke kanan. Pembulatan $0.12$.
65. **L65.** $\Delta y=\frac{3}{500},\Delta x=\frac{1}{20},m=\frac{3}{25}$. Naik ke kanan. Pembulatan $0.12$.
66. **L66.** $\Delta y=0,\Delta x=\frac{1}{20},m=0$. Horizontal. Pembulatan $0.00$.
67. **L67.** $\Delta x=0$, $\Delta y=\frac{3}{500}$; garis vertikal, slope tidak terdefinisi.
68. **L68.** $\Delta y=\frac{3}{500},\Delta x=\frac{1}{20},m=\frac{3}{25}$. Naik ke kanan. Pembulatan $0.12$.
69. **L69.** $\Delta y=0,\Delta x=\frac{1}{20},m=0$. Horizontal. Pembulatan $0.00$.
70. **L70.** $\Delta y=\frac{3}{500},\Delta x=\frac{1}{20},m=\frac{3}{25}$. Naik ke kanan. Pembulatan $0.12$.
71. **L71.** $y=\frac{-613}{841}x+\frac{177}{841}$, $m=\frac{-613}{841}$, intersep $(0,\frac{177}{841})$. Ke perseratus: $m\approx-0.73$, $b\approx0.21$.
72. **L72.** $y=\frac{-10}{13}x+\frac{149}{858}$, $m=\frac{-10}{13}$, intersep $(0,\frac{149}{858})$. Ke perseratus: $m\approx-0.77$, $b\approx0.17$.
73. **L73.** $y=\frac{-101}{125}x+\frac{121}{875}$, $m=\frac{-101}{125}$, intersep $(0,\frac{121}{875})$. Ke perseratus: $m\approx-0.81$, $b\approx0.14$.
74. **L74.** $y=\frac{-377}{446}x+\frac{93}{892}$, $m=\frac{-377}{446}$, intersep $(0,\frac{93}{892})$. Ke perseratus: $m\approx-0.85$, $b\approx0.10$.
75. **L75.** $y=\frac{-89}{101}x+\frac{65}{909}$, $m=\frac{-89}{101}$, intersep $(0,\frac{65}{909})$. Ke perseratus: $m\approx-0.88$, $b\approx0.07$.
76. **L76.** $y=\frac{-424}{463}x+\frac{37}{926}$, $m=\frac{-424}{463}$, intersep $(0,\frac{37}{926})$. Ke perseratus: $m\approx-0.92$, $b\approx0.04$.
77. **L77.** $y=\frac{-895}{943}x+\frac{9}{943}$, $m=\frac{-895}{943}$, intersep $(0,\frac{9}{943})$. Ke perseratus: $m\approx-0.95$, $b\approx0.01$.
78. **L78.** $y=\frac{-157}{160}x\frac{-19}{960}$, $m=\frac{-157}{160}$, intersep $(0,\frac{-19}{960})$. Ke perseratus: $m\approx-0.98$, $b\approx-0.02$.
79. **L79.** $y=0x+0$, $m=0$, intersep $(0,0)$. Titik langkah: $(1,0)$, dan cek $(-1,0)$. Gerak $\Delta x=1,\Delta y=0$.
80. **L80.** $y=\frac{1}{2}x-5$, $m=\frac{1}{2}$, intersep $(0,-5)$. Titik langkah: $(2,-4)$, dan cek $(-2,-6)$. Gerak $\Delta x=2,\Delta y=1$.
81. **L81.** $y=\frac{-2}{3}x-3$, $m=\frac{-2}{3}$, intersep $(0,-3)$. Titik langkah: $(3,-5)$, dan cek $(-3,-1)$. Gerak $\Delta x=3,\Delta y=-2$.
82. **L82.** $y=\frac{3}{4}x-2$, $m=\frac{3}{4}$, intersep $(0,-2)$. Titik langkah: $(4,1)$, dan cek $(-4,-5)$. Gerak $\Delta x=4,\Delta y=3$.
83. **L83.** $y=\frac{-4}{5}x+0$, $m=\frac{-4}{5}$, intersep $(0,0)$. Titik langkah: $(5,-4)$, dan cek $(-5,4)$. Gerak $\Delta x=5,\Delta y=-4$.
84. **L84.** $y=\frac{5}{6}x-1$, $m=\frac{5}{6}$, intersep $(0,-1)$. Titik langkah: $(6,4)$, dan cek $(-6,-6)$. Gerak $\Delta x=6,\Delta y=5$.
85. **L85.** $y=-6x-5$, $m=-6$, intersep $(0,-5)$. Titik langkah: $(1,-11)$, dan cek $(-1,1)$. Gerak $\Delta x=1,\Delta y=-6$.
86. **L86.** $y=\frac{7}{2}x-2$, $m=\frac{7}{2}$, intersep $(0,-2)$. Titik langkah: $(2,5)$, dan cek $(-2,-9)$. Gerak $\Delta x=2,\Delta y=7$.
87. **L87.** $y=0x+0$, $m=0$, intersep $(0,0)$. Titik langkah: $(1,0)$, dan cek $(-1,0)$. Gerak $\Delta x=1,\Delta y=0$.
88. **L88.** $y=\frac{1}{4}x\frac{-1}{2}$, $m=\frac{1}{4}$, intersep $(0,\frac{-1}{2})$. Titik langkah: $(4,\frac{1}{2})$, dan cek $(-4,\frac{-3}{2})$. Gerak $\Delta x=4,\Delta y=1$.
89. **L89.** $y=\frac{-2}{5}x\frac{-1}{5}$, $m=\frac{-2}{5}$, intersep $(0,\frac{-1}{5})$. Titik langkah: $(5,\frac{-11}{5})$, dan cek $(-5,\frac{9}{5})$. Gerak $\Delta x=5,\Delta y=-2$.
90. **L90.** $y=\frac{1}{2}x+0$, $m=\frac{1}{2}$, intersep $(0,0)$. Titik langkah: $(2,1)$, dan cek $(-2,-1)$. Gerak $\Delta x=2,\Delta y=1$.
91. **L91.** $y=-4x+0$, $m=-4$, intersep $(0,0)$. Titik langkah: $(1,-4)$, dan cek $(-1,4)$. Gerak $\Delta x=1,\Delta y=-4$.
92. **L92.** $y=\frac{5}{2}x+1$, $m=\frac{5}{2}$, intersep $(0,1)$. Titik langkah: $(2,6)$, dan cek $(-2,-4)$. Gerak $\Delta x=2,\Delta y=5$.
93. **L93.** $y=-2x+1$, $m=-2$, intersep $(0,1)$. Titik langkah: $(1,-1)$, dan cek $(-1,3)$. Gerak $\Delta x=1,\Delta y=-2$.
94. **L94.** $y=\frac{7}{4}x+1$, $m=\frac{7}{4}$, intersep $(0,1)$. Titik langkah: $(4,8)$, dan cek $(-4,-6)$. Gerak $\Delta x=4,\Delta y=7$.
95. **L95.** $y=0x+0$, $m=0$, intersep $(0,0)$. Titik langkah: $(1,0)$, dan cek $(-1,0)$. Gerak $\Delta x=1,\Delta y=0$.
96. **L96.** $y=\frac{1}{6}x+1$, $m=\frac{1}{6}$, intersep $(0,1)$. Titik langkah: $(6,2)$, dan cek $(-6,0)$. Gerak $\Delta x=6,\Delta y=1$.
97. **L97.** $y=-2x+7$, $m=-2$, intersep $(0,7)$. Titik langkah: $(1,5)$, dan cek $(-1,9)$. Gerak $\Delta x=1,\Delta y=-2$.
98. **L98.** $y=\frac{3}{2}x+4$, $m=\frac{3}{2}$, intersep $(0,4)$. Titik langkah: $(2,7)$, dan cek $(-2,1)$. Gerak $\Delta x=2,\Delta y=3$.
99. **L99.** $y=\frac{-4}{3}x+0$, $m=\frac{-4}{3}$, intersep $(0,0)$. Titik langkah: $(3,-4)$, dan cek $(-3,4)$. Gerak $\Delta x=3,\Delta y=-4$.
100. **L100.** $y=\frac{5}{4}x+\frac{5}{2}$, $m=\frac{5}{4}$, intersep $(0,\frac{5}{2})$. Titik langkah: $(4,\frac{15}{2})$, dan cek $(-4,\frac{-5}{2})$. Gerak $\Delta x=4,\Delta y=5$.
101. **L101.** $y=\frac{-6}{5}x+\frac{11}{5}$, $m=\frac{-6}{5}$, intersep $(0,\frac{11}{5})$. Titik langkah: $(5,\frac{-19}{5})$, dan cek $(-5,\frac{41}{5})$. Gerak $\Delta x=5,\Delta y=-6$.
102. **L102.** $y=\frac{7}{6}x+2$, $m=\frac{7}{6}$, intersep $(0,2)$. Titik langkah: $(6,9)$, dan cek $(-6,-5)$. Gerak $\Delta x=6,\Delta y=7$.
103. **L103.** $y=0x+0$, $m=0$, intersep $(0,0)$. Titik langkah: $(1,0)$, dan cek $(-1,0)$. Gerak $\Delta x=1,\Delta y=0$.
104. **L104.** $y=\frac{1}{2}x+7$, $m=\frac{1}{2}$, intersep $(0,7)$. Titik langkah: $(2,8)$, dan cek $(-2,6)$. Gerak $\Delta x=2,\Delta y=1$.
105. **L105.** $y=\frac{-2}{3}x+5$, $m=\frac{-2}{3}$, intersep $(0,5)$. Titik langkah: $(3,3)$, dan cek $(-3,7)$. Gerak $\Delta x=3,\Delta y=-2$.
106. **L106.** $y=\frac{3}{4}x+4$, $m=\frac{3}{4}$, intersep $(0,4)$. Titik langkah: $(4,7)$, dan cek $(-4,1)$. Gerak $\Delta x=4,\Delta y=3$.
107. **L107.** $y=\frac{-4}{5}x+0$, $m=\frac{-4}{5}$, intersep $(0,0)$. Titik langkah: $(5,-4)$, dan cek $(-5,4)$. Gerak $\Delta x=5,\Delta y=-4$.
108. **L108.** $y=\frac{5}{6}x+3$, $m=\frac{5}{6}$, intersep $(0,3)$. Titik langkah: $(6,8)$, dan cek $(-6,-2)$. Gerak $\Delta x=6,\Delta y=5$.
109. **L109.** Tidak; slope sama, intersep berbeda.
110. **L110.** Tidak; persamaan ekuivalen, garis berimpit.
111. **L111.** Sejajar vertikal, kedua slope tidak terdefinisi.
112. **L112.** $|-5|=5>2$; pada skala identik yang pertama lebih curam dan turun.
113. **L113.** Rasio terbalik menjadi 5/2. Yang benar 5 ke kanan dan 2 ke atas.
114. **L114.** 1 jika $ab\ne0$, selain itu aturan ini tidak berlaku.
115. **L115.** $5z-1=0$ sehingga $z=1/5$.
116. **L116.** $5n/2-10=0\Rightarrow n=4$.
117. **L117.** $4y=12$ sehingga $y=3$.
118. **L118.** $(4,0),(0,6)$; dua titik berbeda.
119. **L119.** $x\le4$.
120. **L120.** $y<7$: titik 7 terbuka, arah kiri.
121. **L121.** Garis horizontal, melalui $(0,5),(1,5)$.
122. **L122.** Garis vertikal, melalui $(-3,0),(-3,1)$.
123. **L123.** Banyak garis lewat satu titik dan rasio selisih adalah 0/0.

## 10. Evaluasi penguasaan (25 soal)

1. **U1.** Ubah ke bentuk kemiringan–intersep dan baca kedua nilai $-2x+1y=-3$.
2. **U2.** Gambar dengan metode langkah $-1x+2y=-2$.
3. **U3.** Ubah ke bentuk kemiringan–intersep dan baca kedua nilai $0x+3y=-1$.
4. **U4.** Gambar dengan metode langkah $1x+4y=0$.
5. **U5.** Ubah ke bentuk kemiringan–intersep dan baca kedua nilai $-2x+5y=1$.
6. **U6.** Gambar dengan metode langkah $-1x+1y=2$.
7. **U7.** Ubah ke bentuk kemiringan–intersep dan baca kedua nilai $0x+2y=3$.
8. **U8.** Gambar dengan metode langkah $1x+3y=4$.
9. **U9.** Ubah ke bentuk kemiringan–intersep dan baca kedua nilai $-2x+4y=5$.
10. **U10.** Gambar dengan metode langkah $-1x+5y=6$.
11. **U11.** Cari slope dari titik $(0,-1)$ dan $(0,4)$.
12. **U12.** Cari slope dari titik $(1,1)$ dan $(3,5)$.
13. **U13.** Cari slope dari titik $(2,3)$ dan $(2,6)$.
14. **U14.** Cari slope dari titik $(3,5)$ dan $(5,7)$.
15. **U15.** Cari slope dari titik $(4,7)$ dan $(4,8)$.
16. **U16.** Apakah dua garis $y=4x+2$ dan $y=4x-1$ berpotongan?
17. **U17.** Apakah $y=2x+6$ dan $3y=6x+18$ sejajar berbeda?
18. **U18.** Klasifikasikan $x=1$ dan $x=5$.
19. **U19.** Bandingkan kecuraman $m=-5$ dan $m=2$.
20. **U20.** Apa risiko menggambar dari $m=2/5$ dengan 2 ke kanan dan 5 ke atas?
21. **U21.** Pangkat $(a^3b)^0$?
22. **U22.** Selesaikan $3z-2(4-z)+7=0$.
23. **U23.** Lima kali bilangan dibagi dua kemudian dikurangi sepuluh menghasilkan nol. Bilangan?
24. **U24.** Jika $4y+x=8$ dan $x=-4$, cari $y$.
25. **U25.** Gambar $3x+2y=12$ dengan intersep.

## 11. Pembahasan evaluasi (buka sesudah selesai)

1. **U1.** $y=2x-3$, $m=2$, intersep $(0,-3)$.
2. **U2.** $y=\frac{1}{2}x-1$, $m=\frac{1}{2}$, intersep $(0,-1)$. Titik langkah: $(2,0)$, dan cek $(-2,-2)$. Gerak $\Delta x=2,\Delta y=1$.
3. **U3.** $y=0x\frac{-1}{3}$, $m=0$, intersep $(0,\frac{-1}{3})$.
4. **U4.** $y=\frac{-1}{4}x+0$, $m=\frac{-1}{4}$, intersep $(0,0)$. Titik langkah: $(4,-1)$, dan cek $(-4,1)$. Gerak $\Delta x=4,\Delta y=-1$.
5. **U5.** $y=\frac{2}{5}x+\frac{1}{5}$, $m=\frac{2}{5}$, intersep $(0,\frac{1}{5})$.
6. **U6.** $y=1x+2$, $m=1$, intersep $(0,2)$. Titik langkah: $(1,3)$, dan cek $(-1,1)$. Gerak $\Delta x=1,\Delta y=1$.
7. **U7.** $y=0x+\frac{3}{2}$, $m=0$, intersep $(0,\frac{3}{2})$.
8. **U8.** $y=\frac{-1}{3}x+\frac{4}{3}$, $m=\frac{-1}{3}$, intersep $(0,\frac{4}{3})$. Titik langkah: $(3,\frac{1}{3})$, dan cek $(-3,\frac{7}{3})$. Gerak $\Delta x=3,\Delta y=-1$.
9. **U9.** $y=\frac{1}{2}x+\frac{5}{4}$, $m=\frac{1}{2}$, intersep $(0,\frac{5}{4})$.
10. **U10.** $y=\frac{1}{5}x+\frac{6}{5}$, $m=\frac{1}{5}$, intersep $(0,\frac{6}{5})$. Titik langkah: $(5,\frac{11}{5})$, dan cek $(-5,\frac{1}{5})$. Gerak $\Delta x=5,\Delta y=1$.
11. **U11.** $\Delta x=0$, $\Delta y=5$; garis vertikal, slope tidak terdefinisi.
12. **U12.** $\Delta y=4,\Delta x=2,m=2$. Naik ke kanan.
13. **U13.** $\Delta x=0$, $\Delta y=3$; garis vertikal, slope tidak terdefinisi.
14. **U14.** $\Delta y=2,\Delta x=2,m=1$. Naik ke kanan.
15. **U15.** $\Delta x=0$, $\Delta y=1$; garis vertikal, slope tidak terdefinisi.
16. **U16.** Tidak; slope sama, intersep berbeda.
17. **U17.** Tidak; persamaan ekuivalen, garis berimpit.
18. **U18.** Sejajar vertikal, kedua slope tidak terdefinisi.
19. **U19.** $|-5|=5>2$; pada skala identik yang pertama lebih curam dan turun.
20. **U20.** Rasio terbalik menjadi 5/2. Yang benar 5 ke kanan dan 2 ke atas.
21. **U21.** 1 jika $ab\ne0$, selain itu aturan ini tidak berlaku.
22. **U22.** $5z-1=0$ sehingga $z=1/5$.
23. **U23.** $5n/2-10=0\Rightarrow n=4$.
24. **U24.** $4y=12$ sehingga $y=3$.
25. **U25.** $(4,0),(0,6)$; dua titik berbeda.

## 12. Remediasi dan arah berikutnya

Jika tertukar pembilang/penyebut, tulis Δy dan Δx terlebih dahulu. Jika salah tanda, gunakan urutan titik yang sama pada kedua selisih. Jika Anda belum dapat menghasilkan garis dari slope dan intersep tanpa menghitung seluruh tabel, ulangi contoh dua arah. Selanjutnya balik persoalan: dari kemiringan dan satu titik, atau dua titik, temukan persamaannya.

**Kredit:** Ellis dan Burzynski, *Elementary Algebra*, R2 §§7.5–7.6, hlm. 448–476, jawaban 523–530. Seluruh latihan, diagram, pembuktian serta contoh ditulis orisinal. Pernyataan tentang slope garis sejajar diperjelas untuk garis berbeda nonvertikal; titik identik, skala dan cabang irasional merupakan perluasan. R1/R8 tetap diaudit terpisah.
