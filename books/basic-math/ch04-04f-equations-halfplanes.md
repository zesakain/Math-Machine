# Bab 4.4 F — Menemukan persamaan garis dan menggambar daerah pertidaksamaan

> Prasyarat: Bab 4.4 D–E. Kita akan membalik arah kerja (gambar menjadi persamaan), kemudian memperluas himpunan solusi dari satu garis menjadi satu daerah.

## 1. Informasi apa yang menentukan garis?

Satu titik saja tidak cukup. Melalui \((2,3)\), kita bisa menggambar mendatar \(y=3\), tegak \(x=2\), atau miring \(y=x+1\). Tetapi titik dan kemiringan real menentukan satu garis, demikian pula dua titik berbeda. Bila garis vertikal diketahui, satu koordinat \(x\) cukup.

*Point-slope form* berarti bentuk titik–kemiringan: *point* adalah titik dan *slope* kemiringan. *Parameter* berakar dari Yunani *para* (di samping) dan *metron* (ukuran); di sini bilangan tetap yang menentukan anggota keluarga garis. Kita tidak harus menemukan persamaan lewat coba-coba. Dalam keluarga \(y=mx+b\), jika \(m\) dan titik \(P=(x_0,y_0)\) diketahui, substitusi memberi \(y_0=mx_0+b\). Isolasi \(b=y_0-mx_0\), sehingga

\[
y=mx+y_0-mx_0,\qquad
\boxed{y-y_0=m(x-x_0)}.
\]

Bukti alternatif: untuk titik lain dengan \(x\ne x_0\), rasio \((y-y_0)/(x-x_0)=m\); kalikan \(x-x_0\). Tetapi rasio itu sendiri tidak terdefinisi di \(x=x_0\). Persamaan hasil, dibuktikan oleh substitusi awal, tetap berlaku pada titik dasar, karena \(0=0\). Jangan memakai pembatalan dengan nol untuk membenarkan kasus ini.

Secara epistemologis, sebuah jawaban persamaan harus menjamin semua informasi awal, bukan hanya terlihat sesuai. Kita uji slope dan substitusi titik yang diketahui, kemudian memakai alasan keunikan: intersep \(b\) telah dipaksa oleh kondisi tersebut. Setiap kelipatan tak nol dari bentuk umum menyatakan garis sama, sehingga persamaan berbeda secara tulisan belum tentu objek berbeda.

## 2. Dari kemiringan dan satu titik

**Intersep langsung.** \(m=7/3\), intersep \((0,-5)\) berarti \(y=7x/3-5\). Verifikasi \(x=0\) → \(-5\).

**Titik biasa.** \(m=-3/2\), \(P=(4,1)\). Tulis \(y-1=-3(x-4)/2\), kalikan dan tambah 1:

\[
y=-3x/2+7.
\]

Cek: \(-3(4)/2+7=-6+7=1\). Jika diinginkan bentuk umum dengan koefisien integer, \(3x+2y=14\).

**Tanda negatif di koordinat.** \(m=5\), \(P=(-2,-3)\). Tulis \(y-(-3)=5(x-(-2))\), sehingga \(y+3=5x+10\) dan \(y=5x+7\). Jangan mengubah dua tanda minus menjadi dua kali negatif; kurangi bilangan negatif sama dengan tambah.

**Intersep yang tersembunyi.** \(m=-4\), titik \((0,6)\). Bentuk titik–kemiringan \(y-6=-4(x-0)\) memberi \(y=-4x+6\); langsung dari bentuk slope-intercept hasil sama.

**Horizontal dan vertikal.** \(m=0,P=(8,-2)\) menghasilkan \(y+2=0(x-8)\Rightarrow y=-2\). Garis vertikal melalui \((8,-2)\) justru \(x=8\), tidak memiliki slope real. Kedua garis berbeda dan berpotongan di titik tersebut.

## 3. Dua titik, dua cara, dan kasus khusus

Ambil \(P=(-2,5)\), \(Q=(4,-1)\). Hitung

\[
m=\frac{-1-5}{4-(-2)}=-1.
\]

Dengan titik pertama, \(y-5=-(x+2)\Rightarrow y=-x+3\). Dengan titik kedua, \(y+1=-(x-4)\Rightarrow y=-x+3\). Mengapa sama? Karena kedua titik berada pada garis yang sama dan keduanya memberi intersep \(y_i-mx_i\) identik. Cek substitusi: \(5=2+3\), \(-1=-4+3\).

Untuk \(P=(0,0)\), \(Q=(5,2)\), \(m=2/5,b=0\), maka \(y=2x/5\). Untuk \(P=(1,-4),Q=(3,2)\), \(m=3,b=-7\), maka \(y=3x-7\). Untuk \(P=(1/2,3/2),Q=(5/2,1/2)\), \(m=-1/2,b=7/4\), maka \(y=-x/2+7/4\).

Jika kedua ordinat sama, garis horizontal; jika kedua absis sama dan ordinat berbeda, garis vertikal; jika kedua koordinat sama, data tidak cukup. Contoh \((-3,1),(-3,8)\) menghasilkan \(x=-3\). Contoh \((5,-2),(-4,-2)\) menghasilkan \(y=-2\). Dua titik identik bukan dua informasi independen.

Bentuk umum yang juga berlaku untuk garis vertikal diperoleh tanpa membagi:

\[
(y-y_1)(x_2-x_1)=(x-x_1)(y_2-y_1).
\]

Jika \(\Delta x\ne0\), bagi untuk mendapatkan bentuk titik–slope; jika \(\Delta x=0,\Delta y\ne0\), hasil langsung \(x=x_1\). Jika dua titik identik, persamaan menjadi \(0=0\): bukan satu garis. Ini merupakan cara aman dalam implementasi yang harus menangani orientasi apa pun.

## 4. Dari grafik membaca persamaan

Grafik menyimpan informasi geometris. Cari intersep-\(y\) jika nonvertikal; pilih dua titik pada persilangan kisi yang benar-benar dilalui; hitung rasio; susun persamaan. Jika gambar buram, titik yang dibaca hanya estimasi; jangan mengklaim koefisien eksak tanpa informasi skala yang cukup.

![Delapan grafik orisinal A–H, baca persamaan sebelum membuka pembahasan.](assets/inverse-lines.svg)

Bacalah panel A–H secara mandiri. Dalam grafik mendatar atau tegak, jangan memaksa mencari pasangan slope/intersep biasa. Perhatikan juga garis menurun yang tidak melalui asal dan garis yang melewati asal. Anda dapat mengecek persamaan dengan satu titik lain pada grafik.

## 5. Dari garis menjadi daerah: pertidaksamaan

Persamaan \(2x+y=4\) mempunyai grafik berupa garis, sedangkan \(2x+y<4\) meminta seluruh pasangan dengan nilai ruas kiri lebih kecil dari 4. Misalnya \((0,0)\) lulus, \((3,0)\) gagal dan \((1,2)\) memiliki nilai tepat 4 sehingga juga gagal untuk tanda ketat. Untuk \(2x+y\le4\), titik terakhir kini lulus. Kata *inequality* berasal dari *in-* (negasi) dan *equality* (kesamaan; Latin *aequalis*, sama). *Half-plane* adalah setengah bidang; *boundary* adalah batas yang memisahkannya; *strict inequality* pertidaksamaan ketat, yaitu \(<\) atau \(>\).

Satu garis nondegenerat \(Ax+By=C\) membagi bidang menjadi dua wilayah terbuka. Definisikan \(L(x,y)=Ax+By-C\). Batasnya tepat \(L=0\). Satu sisi memiliki \(L>0\), lainnya \(L<0\). Jika \(B\ne0\), tulis

\[
L(x,y)=B\left(y-\frac{C-Ax}{B}\right).
\]

Untuk setiap nilai \(x\), titik di atas garis mempunyai selisih positif; di bawah selisih negatif. Jika \(B<0\), tanda \(L\) dibalik. Jika \(B=0\) dan \(A\ne0\), tulis \(L=A(x-C/A)\); tanda bergantung pada kiri atau kanan. Jadi perubahan dari sisi yang satu ke sisi lain mesti melintasi garis \(L=0\), dan semua titik pada sisi tertentu punya tanda yang sama. Ini alasan matematis mengapa satu titik uji di luar batas cukup; bukan bukti berdasarkan warna arsiran.

Batas untuk tanda \(\le,\ge\) termasuk solusi (garis solid); untuk \(<,>\) tidak (garis putus-putus). Arsiran melambangkan seluruh sisi tak berhingga, bukan hanya bagian gambar dalam jendela. Bila \(A=B=0\), pertidaksamaan menyusut menjadi perbandingan bilangan \(0\) dengan \(C\): seluruh bidang bila benar, kosong bila salah; tidak ada garis pembatas.

## 6. Prosedur grafik pertidaksamaan

1. Ganti tanda pertidaksamaan dengan \(=\) untuk mencari garis batas; kasus degenerat diperiksa terlebih dahulu.
2. Gambar garis batas dengan dua titik berbeda. Gunakan garis solid bila sama dengan diperbolehkan, putus-putus bila tidak.
3. Pilih titik uji di luar garis, sering \((0,0)\). Masukkan ke **pertidaksamaan asli**, bukan hanya persamaan batas. Jika asal berada pada garis, gunakan titik lain.
4. Bila benar, arsirlah sisi tempat titik uji; bila salah, arsirlah sisi seberang.
5. Cek satu titik dari sisi arsiran, satu dari sisi seberang dan satu pada batas. Ketiganya membantu mendeteksi kesalahan tanda.

**Contoh A:** \(4x-3y\ge-6\). Batas \(4x-3y=-6\), intersep \((-3/2,0),(0,2)\). Garis solid. Asal memberi \(0\ge-6\), benar. Jadi arsir sisi asal. Verifikasi orientasi:

\[
-3y\ge-6-4x\ \Rightarrow\ y\le 2+4x/3
\]

karena dibagi \(-3\), simbol dibalik. Arsir di bawah. Titik \((0,3)\) gagal (\(-9\not\ge-6\)); \((0,2)\) lulus batas.

**Contoh B:** \(3x+y-5<0\). Garis \(y=5-3x\), putus-putus. Asal memberi \(-5<0\), benar, arsir bawah. Titik \((0,5)\) tidak termasuk. Mengganti garis putus dengan garis solid akan mengubah himpunan solusi.

**Contoh C:** \(y\le-2x\), melalui asal. Asal tidak dapat menunjukkan sisi, meskipun \(0\le0\) benar. Ambil \((0,1)\): \(1\le0\) salah, arsir sisi sebaliknya, yaitu di bawah garis. Titik \((0,-1)\) lulus. Untuk \(y>-2x\), uji yang sama lulus, sehingga arsir atas, dengan batas putus.

**Contoh D:** \(y>3\). Garis horizontal putus pada \(y=3\), arsir atas. \(x\le-2\) memberi garis vertikal solid pada \(x=-2\), arsir kiri. \(x\ge0\) memuat sumbu-\(y\) dan semua titik kanan. Ingat bahwa persoalan \(x\ge0\) pada domain satu dimensi mempunyai grafik sinar pada garis bilangan; di sini domain adalah semua pasangan \((x,y)\), sehingga daerah dua dimensi.

![Empat contoh daerah: miring solid, miring putus dari asal, mendatar dan tegak.](assets/halfplanes.svg)

## 7. Membandingkan metode uji titik dan isolasi peubah

Metode uji titik cocok segala orientasi. Metode isolasi \(y\) sangat praktis saat koefisien \(B\ne0\); jika \(B<0\), balik tanda. Contoh \(-2x-5y<10\) memberi \(-5y<10+2x\Rightarrow y>-2-2x/5\); arsir atas, batas putus. Bila kita salah menulis \(y<-2-2x/5\), titik \((0,0)\), yang memenuhi pertidaksamaan asli, tidak berada pada arsiran; tes itu mendeteksi kesalahan. Untuk \(3x\le6\) tidak dapat mengisolasi \(y\); bagi 3 menjadi \(x\le2\), arsir kiri. 

Jangan menyimpulkan bahwa garis batas adalah seluruh solusi. Titik di dalam daerah lulus meskipun bukan pada batas. Jika grafik memenuhi dua pertidaksamaan sekaligus, daerah yang dibutuhkan adalah irisan kedua daerah; sistem semacam ini dipelajari nanti.

## 8. Sepuluh review

- Pada garis bilangan, \(x-5=0\) memberi titik tunggal 5; pada bidang dua peubah, \(x=5\) memberi garis vertikal.
- Titik potong-\(y\) memiliki absis nol.
- Kemiringan adalah perubahan \(y\) per perubahan \(x\) (nonvertikal).
- Untuk \((2,1),(-4,-8)\), slope \((-8-1)/(-4-2)=3/2\).
- \(4y=3x-8\Rightarrow y=3x/4-2\), gambar melalui \((0,-2),(4,1)\).
- \(-4x+6\ge-2\Rightarrow -4x\ge-8\Rightarrow x\le2\), titik ujung termasuk.
- Grafik adalah himpunan geometris seluruh solusi, bukan sekadar ilustrasi.
- Penyebut rumus slope adalah \(x_2-x_1\), tak nol.
- \(y=-2x+3\) melalui \((0,3),(1,1)\).
- Slope 5 melalui \((-2,4)\) memberi \(y-4=5(x+2)\Rightarrow y=5x+14\).

## 9. Latihan bertingkat (127 soal)

Temukan persamaan dari data geometris dan uji terhadap informasi awal. Untuk pertidaksamaan, gambar batas, tulis orientasi, uji kedua sisi dan tentukan inklusi batas.

1. **L1.** Tentukan persamaan garis vertikal melalui $(0,-4)$.
2. **L2.** Temukan persamaan garis $m=-1$ melalui $(-4,\frac{-3}{2})$.
3. **L3.** Temukan persamaan garis $m=\frac{-1}{3}$ melalui $(\frac{-7}{3},\frac{-2}{3})$.
4. **L4.** Temukan persamaan garis $m=0$ melalui $(-6,\frac{-1}{4})$.
5. **L5.** Temukan persamaan garis $m=\frac{1}{5}$ melalui $(0,0)$.
6. **L6.** Temukan persamaan garis $m=2$ melalui $(\frac{-4}{3},\frac{1}{2})$.
7. **L7.** Temukan persamaan garis $m=\frac{3}{2}$ melalui $(-3,\frac{2}{3})$.
8. **L8.** Temukan persamaan garis $m=-1$ melalui $(-1,\frac{3}{4})$.
9. **L9.** Temukan persamaan garis $m=\frac{-1}{2}$ melalui $(0,4)$.
10. **L10.** Temukan persamaan garis $m=\frac{-1}{5}$ melalui $(0,-2)$.
11. **L11.** Temukan persamaan garis $m=0$ melalui $(\frac{1}{2},-1)$.
12. **L12.** Tentukan persamaan garis vertikal melalui $(\frac{2}{3},\frac{-1}{2})$.
13. **L13.** Temukan persamaan garis $m=\frac{2}{3}$ melalui $(0,-1)$.
14. **L14.** Temukan persamaan garis $m=\frac{3}{4}$ melalui $(2,0)$.
15. **L15.** Temukan persamaan garis $m=\frac{-3}{5}$ melalui $(\frac{5}{3},\frac{1}{3})$.
16. **L16.** Temukan persamaan garis $m=-2$ melalui $(6,\frac{1}{2})$.
17. **L17.** Temukan persamaan garis $m=\frac{-1}{2}$ melalui $(0,3)$.
18. **L18.** Temukan persamaan garis $m=0$ melalui $(\frac{8}{3},2)$.
19. **L19.** Temukan persamaan garis $m=\frac{1}{4}$ melalui $(9,\frac{-4}{3})$.
20. **L20.** Temukan persamaan garis $m=\frac{2}{5}$ melalui $(5,\frac{-3}{4})$.
21. **L21.** Temukan persamaan garis $m=3$ melalui $(0,-2)$.
22. **L22.** Temukan persamaan garis $m=\frac{-3}{2}$ melalui $(12,\frac{-1}{2})$.
23. **L23.** Tentukan persamaan garis vertikal melalui $(\frac{13}{2},0)$.
24. **L24.** Temukan persamaan garis $m=\frac{-1}{4}$ melalui $(\frac{14}{3},\frac{1}{4})$.
25. **L25.** Temukan persamaan garis $m=0$ melalui $(0,2)$.
26. **L26.** Temukan persamaan garis $m=1$ melalui $(8,\frac{3}{2})$.
27. **L27.** Temukan persamaan garis $m=1$ melalui $(\frac{17}{3},\frac{4}{3})$.
28. **L28.** Temukan persamaan garis $m=1$ melalui $(18,-1)$.
29. **L29.** Temukan persamaan garis $m=\frac{-3}{4}$ melalui $(0,-3)$.
30. **L30.** Temukan persamaan garis $m=\frac{-2}{5}$ melalui $(\frac{20}{3},-1)$.
31. **L31.** Temukan garis melalui $(-4,-3)$ dan $(-4,-3)$.
32. **L32.** Temukan persamaan garis melalui $(-3,-2)$ dan $(-1,-3)$.
33. **L33.** Temukan persamaan garis melalui $(-2,-1)$ dan $(1,0)$.
34. **L34.** Temukan persamaan garis melalui $(-1,0)$ dan $(3,1)$.
35. **L35.** Temukan persamaan garis melalui $(0,1)$ dan $(1,3)$.
36. **L36.** Temukan garis melalui $(1,2)$ dan $(1,0)$.
37. **L37.** Temukan persamaan garis melalui $(2,3)$ dan $(5,3)$.
38. **L38.** Temukan persamaan garis melalui $(3,-3)$ dan $(7,-2)$.
39. **L39.** Temukan persamaan garis melalui $(-4,-2)$ dan $(-3,-1)$.
40. **L40.** Temukan persamaan garis melalui $(-3,-1)$ dan $(-1,1)$.
41. **L41.** Temukan garis melalui $(-2,0)$ dan $(-2,-2)$.
42. **L42.** Temukan persamaan garis melalui $(-1,1)$ dan $(3,0)$.
43. **L43.** Temukan persamaan garis melalui $(0,2)$ dan $(1,2)$.
44. **L44.** Temukan persamaan garis melalui $(1,3)$ dan $(3,4)$.
45. **L45.** Temukan persamaan garis melalui $(2,-3)$ dan $(5,-1)$.
46. **L46.** Temukan garis melalui $(3,-2)$ dan $(3,-4)$.
47. **L47.** Temukan persamaan garis melalui $(-4,-1)$ dan $(-3,-2)$.
48. **L48.** Temukan persamaan garis melalui $(-3,0)$ dan $(-1,1)$.
49. **L49.** Temukan persamaan garis melalui $(-2,1)$ dan $(1,1)$.
50. **L50.** Temukan persamaan garis melalui $(-1,2)$ dan $(3,4)$.
51. **L51.** Temukan garis melalui $(0,3)$ dan $(0,1)$.
52. **L52.** Temukan persamaan garis melalui $(1,-3)$ dan $(3,-4)$.
53. **L53.** Temukan persamaan garis melalui $(2,-2)$ dan $(5,-1)$.
54. **L54.** Temukan persamaan garis melalui $(3,-1)$ dan $(7,0)$.
55. **L55.** Temukan persamaan garis melalui $(-4,0)$ dan $(-3,0)$.
56. **L56.** Temukan garis melalui $(-3,1)$ dan $(-3,-1)$.
57. **L57.** Temukan persamaan garis melalui $(-2,2)$ dan $(1,1)$.
58. **L58.** Temukan persamaan garis melalui $(-1,3)$ dan $(3,4)$.
59. **L59.** Baca persamaan panel A pada grafik di §4.
60. **L60.** Baca persamaan panel B pada grafik di §4.
61. **L61.** Baca persamaan panel C pada grafik di §4.
62. **L62.** Baca persamaan panel D pada grafik di §4.
63. **L63.** Baca persamaan panel E pada grafik di §4.
64. **L64.** Baca persamaan panel F pada grafik di §4.
65. **L65.** Baca persamaan panel G pada grafik di §4.
66. **L66.** Baca persamaan panel H pada grafik di §4.
67. **L67.** Grafikkan $y<0$ pada bidang dua peubah.
68. **L68.** Grafikkan $-x-y\ge-15$ pada bidang dua peubah.
69. **L69.** Grafikkan $2x-2y\le-14$ pada bidang dua peubah.
70. **L70.** Grafikkan $-3x+3y>-13$ pada bidang dua peubah.
71. **L71.** Grafikkan $4x-4y<-12$ pada bidang dua peubah.
72. **L72.** Grafikkan $-5x-5y\ge0$ pada bidang dua peubah.
73. **L73.** Grafikkan $6y\le-10$ pada bidang dua peubah.
74. **L74.** Grafikkan $-x>-9$ pada bidang dua peubah.
75. **L75.** Grafikkan $2x-y<-8$ pada bidang dua peubah.
76. **L76.** Grafikkan $-3x+2y\ge-7$ pada bidang dua peubah.
77. **L77.** Grafikkan $4x-3y\le0$ pada bidang dua peubah.
78. **L78.** Grafikkan $-5x-4y>-5$ pada bidang dua peubah.
79. **L79.** Grafikkan $5y<-4$ pada bidang dua peubah.
80. **L80.** Grafikkan $-x-6y\ge-3$ pada bidang dua peubah.
81. **L81.** Grafikkan $2x\le-2$ pada bidang dua peubah.
82. **L82.** Grafikkan $-3x+y>0$ pada bidang dua peubah.
83. **L83.** Grafikkan $4x-2y<0$ pada bidang dua peubah.
84. **L84.** Grafikkan $-5x-3y\ge1$ pada bidang dua peubah.
85. **L85.** Grafikkan $4y\le2$ pada bidang dua peubah.
86. **L86.** Grafikkan $-x-5y>3$ pada bidang dua peubah.
87. **L87.** Grafikkan $2x-6y<0$ pada bidang dua peubah.
88. **L88.** Grafikkan $-3x\ge5$ pada bidang dua peubah.
89. **L89.** Grafikkan $4x-y\le6$ pada bidang dua peubah.
90. **L90.** Grafikkan $-5x-2y>7$ pada bidang dua peubah.
91. **L91.** Grafikkan $3y<8$ pada bidang dua peubah.
92. **L92.** Grafikkan $-x-4y\ge0$ pada bidang dua peubah.
93. **L93.** Grafikkan $2x-5y\le10$ pada bidang dua peubah.
94. **L94.** Grafikkan $-3x+6y>11$ pada bidang dua peubah.
95. **L95.** Grafikkan $4x<12$ pada bidang dua peubah.
96. **L96.** Grafikkan $-5x-y\ge13$ pada bidang dua peubah.
97. **L97.** Grafikkan $2y\le0$ pada bidang dua peubah.
98. **L98.** Grafikkan $-x-3y>15$ pada bidang dua peubah.
99. **L99.** Grafikkan $2x-4y<16$ pada bidang dua peubah.
100. **L100.** Grafikkan $-3x+5y\ge17$ pada bidang dua peubah.
101. **L101.** Grafikkan $4x-6y\le18$ pada bidang dua peubah.
102. **L102.** Grafikkan $-5x>0$ pada bidang dua peubah.
103. **L103.** Grafikkan $y<20$ pada bidang dua peubah.
104. **L104.** Grafikkan $-x-2y\ge21$ pada bidang dua peubah.
105. **L105.** Grafikkan $2x-3y\le22$ pada bidang dua peubah.
106. **L106.** Grafikkan $-3x+4y>23$ pada bidang dua peubah.
107. **L107.** Grafikkan $4x-5y<0$ pada bidang dua peubah.
108. **L108.** Grafikkan $-5x-6y\ge25$ pada bidang dua peubah.
109. **L109.** Grafikkan $y\le26$ pada bidang dua peubah.
110. **L110.** Grafikkan $-x-y>27$ pada bidang dua peubah.
111. **L111.** Grafikkan $2x-2y<28$ pada bidang dua peubah.
112. **L112.** Grafikkan $-3x+3y\ge0$ pada bidang dua peubah.
113. **L113.** Grafikkan $4x-4y\le30$ pada bidang dua peubah.
114. **L114.** Grafikkan $-5x-5y>31$ pada bidang dua peubah.
115. **L115.** Apa grafik $0x+0y<2$?
116. **L116.** Apa grafik $0x+0y>2$?
117. **L117.** Apa yang salah jika asal digunakan sebagai titik uji untuk $x+y<0$?
118. **L118.** Apa perbedaan grafik $x>4$ pada garis bilangan dan pada bidang?
119. **L119.** Sebut istilah titik potong sumbu-$y$.
120. **L120.** Sebut istilah perubahan $y$ per satuan perubahan $x$.
121. **L121.** Cari slope $(1,7),(-2,1)$.
122. **L122.** Gambar $5y=2x-5$ dengan langkah.
123. **L123.** Selesaikan dan gambar pada garis bilangan $-3x+8\ge2$.
124. **L124.** Apa makna grafik suatu persamaan?
125. **L125.** Lengkapi rumus $m=(y_2-y_1)/(?)$.
126. **L126.** Gambar $y=-4x+2$.
127. **L127.** Tuliskan garis slope 3 melalui $(-1,6)$.

## 10. Pembahasan latihan

1. **L1.** $x=0$; ordinat bebas.
2. **L2.** $y-(\frac{-3}{2})=-1[x-(-4)]$, maka $y=-1x\frac{-11}{2}$. Substitusi titik awal memenuhi.
3. **L3.** $y-(\frac{-2}{3})=\frac{-1}{3}[x-(\frac{-7}{3})]$, maka $y=\frac{-1}{3}x\frac{-13}{9}$. Substitusi titik awal memenuhi.
4. **L4.** $y-(\frac{-1}{4})=0[x-(-6)]$, maka $y=\frac{-1}{4}$. Substitusi titik awal memenuhi.
5. **L5.** $y-(0)=\frac{1}{5}[x-(0)]$, maka $y=\frac{1}{5}x+0$. Substitusi titik awal memenuhi.
6. **L6.** $y-(\frac{1}{2})=2[x-(\frac{-4}{3})]$, maka $y=2x+\frac{19}{6}$. Substitusi titik awal memenuhi.
7. **L7.** $y-(\frac{2}{3})=\frac{3}{2}[x-(-3)]$, maka $y=\frac{3}{2}x+\frac{31}{6}$. Substitusi titik awal memenuhi.
8. **L8.** $y-(\frac{3}{4})=-1[x-(-1)]$, maka $y=-1x\frac{-1}{4}$. Substitusi titik awal memenuhi.
9. **L9.** $y-(4)=\frac{-1}{2}[x-(0)]$, maka $y=\frac{-1}{2}x+4$. Substitusi titik awal memenuhi.
10. **L10.** $y-(-2)=\frac{-1}{5}[x-(0)]$, maka $y=\frac{-1}{5}x-2$. Substitusi titik awal memenuhi.
11. **L11.** $y-(-1)=0[x-(\frac{1}{2})]$, maka $y=-1$. Substitusi titik awal memenuhi.
12. **L12.** $x=\frac{2}{3}$; ordinat bebas.
13. **L13.** $y-(-1)=\frac{2}{3}[x-(0)]$, maka $y=\frac{2}{3}x-1$. Substitusi titik awal memenuhi.
14. **L14.** $y-(0)=\frac{3}{4}[x-(2)]$, maka $y=\frac{3}{4}x\frac{-3}{2}$. Substitusi titik awal memenuhi.
15. **L15.** $y-(\frac{1}{3})=\frac{-3}{5}[x-(\frac{5}{3})]$, maka $y=\frac{-3}{5}x+\frac{4}{3}$. Substitusi titik awal memenuhi.
16. **L16.** $y-(\frac{1}{2})=-2[x-(6)]$, maka $y=-2x+\frac{25}{2}$. Substitusi titik awal memenuhi.
17. **L17.** $y-(3)=\frac{-1}{2}[x-(0)]$, maka $y=\frac{-1}{2}x+3$. Substitusi titik awal memenuhi.
18. **L18.** $y-(2)=0[x-(\frac{8}{3})]$, maka $y=2$. Substitusi titik awal memenuhi.
19. **L19.** $y-(\frac{-4}{3})=\frac{1}{4}[x-(9)]$, maka $y=\frac{1}{4}x\frac{-43}{12}$. Substitusi titik awal memenuhi.
20. **L20.** $y-(\frac{-3}{4})=\frac{2}{5}[x-(5)]$, maka $y=\frac{2}{5}x\frac{-11}{4}$. Substitusi titik awal memenuhi.
21. **L21.** $y-(-2)=3[x-(0)]$, maka $y=3x-2$. Substitusi titik awal memenuhi.
22. **L22.** $y-(\frac{-1}{2})=\frac{-3}{2}[x-(12)]$, maka $y=\frac{-3}{2}x+\frac{35}{2}$. Substitusi titik awal memenuhi.
23. **L23.** $x=\frac{13}{2}$; ordinat bebas.
24. **L24.** $y-(\frac{1}{4})=\frac{-1}{4}[x-(\frac{14}{3})]$, maka $y=\frac{-1}{4}x+\frac{17}{12}$. Substitusi titik awal memenuhi.
25. **L25.** $y-(2)=0[x-(0)]$, maka $y=2$. Substitusi titik awal memenuhi.
26. **L26.** $y-(\frac{3}{2})=1[x-(8)]$, maka $y=1x\frac{-13}{2}$. Substitusi titik awal memenuhi.
27. **L27.** $y-(\frac{4}{3})=1[x-(\frac{17}{3})]$, maka $y=1x\frac{-13}{3}$. Substitusi titik awal memenuhi.
28. **L28.** $y-(-1)=1[x-(18)]$, maka $y=1x-19$. Substitusi titik awal memenuhi.
29. **L29.** $y-(-3)=\frac{-3}{4}[x-(0)]$, maka $y=\frac{-3}{4}x-3$. Substitusi titik awal memenuhi.
30. **L30.** $y-(-1)=\frac{-2}{5}[x-(\frac{20}{3})]$, maka $y=\frac{-2}{5}x+\frac{5}{3}$. Substitusi titik awal memenuhi.
31. **L31.** Titik identik, data tidak cukup.
32. **L32.** Selisih ordinat $-1$, absis $2$, slope $\frac{-1}{2}$, $b=\frac{-7}{2}$, sehingga $y=\frac{-1}{2}x\frac{-7}{2}$. Cek kedua titik.
33. **L33.** Selisih ordinat $1$, absis $3$, slope $\frac{1}{3}$, $b=\frac{-1}{3}$, sehingga $y=\frac{1}{3}x\frac{-1}{3}$. Cek kedua titik.
34. **L34.** Selisih ordinat $1$, absis $4$, slope $\frac{1}{4}$, $b=\frac{1}{4}$, sehingga $y=\frac{1}{4}x+\frac{1}{4}$. Cek kedua titik.
35. **L35.** Selisih ordinat $2$, absis $1$, slope $2$, $b=1$, sehingga $y=2x+1$. Cek kedua titik.
36. **L36.** $x=1$; vertikal.
37. **L37.** Selisih ordinat $0$, absis $3$, slope $0$, $b=3$, sehingga $y=3$. Cek kedua titik.
38. **L38.** Selisih ordinat $1$, absis $4$, slope $\frac{1}{4}$, $b=\frac{-15}{4}$, sehingga $y=\frac{1}{4}x\frac{-15}{4}$. Cek kedua titik.
39. **L39.** Selisih ordinat $1$, absis $1$, slope $1$, $b=2$, sehingga $y=1x+2$. Cek kedua titik.
40. **L40.** Selisih ordinat $2$, absis $2$, slope $1$, $b=2$, sehingga $y=1x+2$. Cek kedua titik.
41. **L41.** $x=-2$; vertikal.
42. **L42.** Selisih ordinat $-1$, absis $4$, slope $\frac{-1}{4}$, $b=\frac{3}{4}$, sehingga $y=\frac{-1}{4}x+\frac{3}{4}$. Cek kedua titik.
43. **L43.** Selisih ordinat $0$, absis $1$, slope $0$, $b=2$, sehingga $y=2$. Cek kedua titik.
44. **L44.** Selisih ordinat $1$, absis $2$, slope $\frac{1}{2}$, $b=\frac{5}{2}$, sehingga $y=\frac{1}{2}x+\frac{5}{2}$. Cek kedua titik.
45. **L45.** Selisih ordinat $2$, absis $3$, slope $\frac{2}{3}$, $b=\frac{-13}{3}$, sehingga $y=\frac{2}{3}x\frac{-13}{3}$. Cek kedua titik.
46. **L46.** $x=3$; vertikal.
47. **L47.** Selisih ordinat $-1$, absis $1$, slope $-1$, $b=-5$, sehingga $y=-1x-5$. Cek kedua titik.
48. **L48.** Selisih ordinat $1$, absis $2$, slope $\frac{1}{2}$, $b=\frac{3}{2}$, sehingga $y=\frac{1}{2}x+\frac{3}{2}$. Cek kedua titik.
49. **L49.** Selisih ordinat $0$, absis $3$, slope $0$, $b=1$, sehingga $y=1$. Cek kedua titik.
50. **L50.** Selisih ordinat $2$, absis $4$, slope $\frac{1}{2}$, $b=\frac{5}{2}$, sehingga $y=\frac{1}{2}x+\frac{5}{2}$. Cek kedua titik.
51. **L51.** $x=0$; vertikal.
52. **L52.** Selisih ordinat $-1$, absis $2$, slope $\frac{-1}{2}$, $b=\frac{-5}{2}$, sehingga $y=\frac{-1}{2}x\frac{-5}{2}$. Cek kedua titik.
53. **L53.** Selisih ordinat $1$, absis $3$, slope $\frac{1}{3}$, $b=\frac{-8}{3}$, sehingga $y=\frac{1}{3}x\frac{-8}{3}$. Cek kedua titik.
54. **L54.** Selisih ordinat $1$, absis $4$, slope $\frac{1}{4}$, $b=\frac{-7}{4}$, sehingga $y=\frac{1}{4}x\frac{-7}{4}$. Cek kedua titik.
55. **L55.** Selisih ordinat $0$, absis $1$, slope $0$, $b=0$, sehingga $y=0$. Cek kedua titik.
56. **L56.** $x=-3$; vertikal.
57. **L57.** Selisih ordinat $-1$, absis $3$, slope $\frac{-1}{3}$, $b=\frac{4}{3}$, sehingga $y=\frac{-1}{3}x+\frac{4}{3}$. Cek kedua titik.
58. **L58.** Selisih ordinat $1$, absis $4$, slope $\frac{1}{4}$, $b=\frac{13}{4}$, sehingga $y=\frac{1}{4}x+\frac{13}{4}$. Cek kedua titik.
59. **L59.** $m=\frac{2}{5}$ dan $b=1$, maka $y=\frac{2}{5}x+1$.
60. **L60.** $m=3$ dan $b=-2$, maka $y=3x-2$.
61. **L61.** $m=\frac{-1}{4}$ dan $b=2$, maka $y=\frac{-1}{4}x+2$.
62. **L62.** $m=0$ dan $b=-3$, maka $y=-3$.
63. **L63.** $x=-2$, garis tegak.
64. **L64.** $m=-2$ dan $b=0$, maka $y=-2x+0$.
65. **L65.** $m=1$ dan $b=0$, maka $y=1x+0$.
66. **L66.** $m=\frac{-3}{5}$ dan $b=1$, maka $y=\frac{-3}{5}x+1$.
67. **L67.** Batas $y=0$ melalui $(0,0)$ dan $(1,0)$, putus-putus. Isolasi $y<0$; arsir bawah. Titik uji $(0,-1)$ lulus, $(0,1)$ gagal; batas tidak termasuk.
68. **L68.** Batas $y=-1x+15$ melalui $(0,15)$ dan $(-1,16)$, solid. Isolasi $y\le-1x+15$; arsir bawah. Titik uji $(0,14)$ lulus, $(0,16)$ gagal; batas termasuk.
69. **L69.** Batas $y=1x+7$ melalui $(0,7)$ dan $(-2,5)$, solid. Isolasi $y\ge1x+7$; arsir atas. Titik uji $(0,8)$ lulus, $(0,6)$ gagal; batas termasuk.
70. **L70.** Batas $y=1x\frac{-13}{3}$ melalui $(0,\frac{-13}{3})$ dan $(3,\frac{-4}{3})$, putus-putus. Isolasi $y>1x\frac{-13}{3}$; arsir atas. Titik uji $(0,\frac{-10}{3})$ lulus, $(0,\frac{-16}{3})$ gagal; batas tidak termasuk.
71. **L71.** Batas $y=1x+3$ melalui $(0,3)$ dan $(-4,-1)$, putus-putus. Isolasi $y>1x+3$; arsir atas. Titik uji $(0,4)$ lulus, $(0,2)$ gagal; batas tidak termasuk.
72. **L72.** Batas $y=-1x+0$ melalui $(0,0)$ dan $(-5,5)$, solid. Isolasi $y\le-1x+0$; arsir bawah. Titik uji $(0,-1)$ lulus, $(0,1)$ gagal; batas termasuk.
73. **L73.** Batas $y=\frac{-5}{3}$ melalui $(0,\frac{-5}{3})$ dan $(6,\frac{-5}{3})$, solid. Isolasi $y\le\frac{-5}{3}$; arsir bawah. Titik uji $(0,\frac{-8}{3})$ lulus, $(0,\frac{-2}{3})$ gagal; batas termasuk.
74. **L74.** Batas $x=9$ melalui $(9,0)$ dan $(9,1)$, putus-putus. Isolasi $x<9$; arsir kiri. Titik uji $(8,0)$ lulus, $(10,0)$ gagal; batas tidak termasuk.
75. **L75.** Batas $y=2x+8$ melalui $(0,8)$ dan $(-1,6)$, putus-putus. Isolasi $y>2x+8$; arsir atas. Titik uji $(0,9)$ lulus, $(0,7)$ gagal; batas tidak termasuk.
76. **L76.** Batas $y=\frac{3}{2}x\frac{-7}{2}$ melalui $(0,\frac{-7}{2})$ dan $(2,\frac{-1}{2})$, solid. Isolasi $y\ge\frac{3}{2}x\frac{-7}{2}$; arsir atas. Titik uji $(0,\frac{-5}{2})$ lulus, $(0,\frac{-9}{2})$ gagal; batas termasuk.
77. **L77.** Batas $y=\frac{4}{3}x+0$ melalui $(0,0)$ dan $(-3,-4)$, solid. Isolasi $y\ge\frac{4}{3}x+0$; arsir atas. Titik uji $(0,1)$ lulus, $(0,-1)$ gagal; batas termasuk.
78. **L78.** Batas $y=\frac{-5}{4}x+\frac{5}{4}$ melalui $(0,\frac{5}{4})$ dan $(-4,\frac{25}{4})$, putus-putus. Isolasi $y<\frac{-5}{4}x+\frac{5}{4}$; arsir bawah. Titik uji $(0,\frac{1}{4})$ lulus, $(0,\frac{9}{4})$ gagal; batas tidak termasuk.
79. **L79.** Batas $y=\frac{-4}{5}$ melalui $(0,\frac{-4}{5})$ dan $(5,\frac{-4}{5})$, putus-putus. Isolasi $y<\frac{-4}{5}$; arsir bawah. Titik uji $(0,\frac{-9}{5})$ lulus, $(0,\frac{1}{5})$ gagal; batas tidak termasuk.
80. **L80.** Batas $y=\frac{-1}{6}x+\frac{1}{2}$ melalui $(0,\frac{1}{2})$ dan $(-6,\frac{3}{2})$, solid. Isolasi $y\le\frac{-1}{6}x+\frac{1}{2}$; arsir bawah. Titik uji $(0,\frac{-1}{2})$ lulus, $(0,\frac{3}{2})$ gagal; batas termasuk.
81. **L81.** Batas $x=-1$ melalui $(-1,0)$ dan $(-1,-2)$, solid. Isolasi $x\le-1$; arsir kiri. Titik uji $(-2,0)$ lulus, $(0,0)$ gagal; batas termasuk.
82. **L82.** Batas $y=3x+0$ melalui $(0,0)$ dan $(1,3)$, putus-putus. Isolasi $y>3x+0$; arsir atas. Titik uji $(0,1)$ lulus, $(0,-1)$ gagal; batas tidak termasuk.
83. **L83.** Batas $y=2x+0$ melalui $(0,0)$ dan $(-2,-4)$, putus-putus. Isolasi $y>2x+0$; arsir atas. Titik uji $(0,1)$ lulus, $(0,-1)$ gagal; batas tidak termasuk.
84. **L84.** Batas $y=\frac{-5}{3}x\frac{-1}{3}$ melalui $(0,\frac{-1}{3})$ dan $(-3,\frac{14}{3})$, solid. Isolasi $y\le\frac{-5}{3}x\frac{-1}{3}$; arsir bawah. Titik uji $(0,\frac{-4}{3})$ lulus, $(0,\frac{2}{3})$ gagal; batas termasuk.
85. **L85.** Batas $y=\frac{1}{2}$ melalui $(0,\frac{1}{2})$ dan $(4,\frac{1}{2})$, solid. Isolasi $y\le\frac{1}{2}$; arsir bawah. Titik uji $(0,\frac{-1}{2})$ lulus, $(0,\frac{3}{2})$ gagal; batas termasuk.
86. **L86.** Batas $y=\frac{-1}{5}x\frac{-3}{5}$ melalui $(0,\frac{-3}{5})$ dan $(-5,\frac{2}{5})$, putus-putus. Isolasi $y<\frac{-1}{5}x\frac{-3}{5}$; arsir bawah. Titik uji $(0,\frac{-8}{5})$ lulus, $(0,\frac{2}{5})$ gagal; batas tidak termasuk.
87. **L87.** Batas $y=\frac{1}{3}x+0$ melalui $(0,0)$ dan $(-6,-2)$, putus-putus. Isolasi $y>\frac{1}{3}x+0$; arsir atas. Titik uji $(0,1)$ lulus, $(0,-1)$ gagal; batas tidak termasuk.
88. **L88.** Batas $x=\frac{-5}{3}$ melalui $(\frac{-5}{3},0)$ dan $(\frac{-5}{3},3)$, solid. Isolasi $x\le\frac{-5}{3}$; arsir kiri. Titik uji $(\frac{-8}{3},0)$ lulus, $(\frac{-2}{3},0)$ gagal; batas termasuk.
89. **L89.** Batas $y=4x-6$ melalui $(0,-6)$ dan $(-1,-10)$, solid. Isolasi $y\ge4x-6$; arsir atas. Titik uji $(0,-5)$ lulus, $(0,-7)$ gagal; batas termasuk.
90. **L90.** Batas $y=\frac{-5}{2}x\frac{-7}{2}$ melalui $(0,\frac{-7}{2})$ dan $(-2,\frac{3}{2})$, putus-putus. Isolasi $y<\frac{-5}{2}x\frac{-7}{2}$; arsir bawah. Titik uji $(0,\frac{-9}{2})$ lulus, $(0,\frac{-5}{2})$ gagal; batas tidak termasuk.
91. **L91.** Batas $y=\frac{8}{3}$ melalui $(0,\frac{8}{3})$ dan $(3,\frac{8}{3})$, putus-putus. Isolasi $y<\frac{8}{3}$; arsir bawah. Titik uji $(0,\frac{5}{3})$ lulus, $(0,\frac{11}{3})$ gagal; batas tidak termasuk.
92. **L92.** Batas $y=\frac{-1}{4}x+0$ melalui $(0,0)$ dan $(-4,1)$, solid. Isolasi $y\le\frac{-1}{4}x+0$; arsir bawah. Titik uji $(0,-1)$ lulus, $(0,1)$ gagal; batas termasuk.
93. **L93.** Batas $y=\frac{2}{5}x-2$ melalui $(0,-2)$ dan $(-5,-4)$, solid. Isolasi $y\ge\frac{2}{5}x-2$; arsir atas. Titik uji $(0,-1)$ lulus, $(0,-3)$ gagal; batas termasuk.
94. **L94.** Batas $y=\frac{1}{2}x+\frac{11}{6}$ melalui $(0,\frac{11}{6})$ dan $(6,\frac{29}{6})$, putus-putus. Isolasi $y>\frac{1}{2}x+\frac{11}{6}$; arsir atas. Titik uji $(0,\frac{17}{6})$ lulus, $(0,\frac{5}{6})$ gagal; batas tidak termasuk.
95. **L95.** Batas $x=3$ melalui $(3,0)$ dan $(3,-4)$, putus-putus. Isolasi $x<3$; arsir kiri. Titik uji $(2,0)$ lulus, $(4,0)$ gagal; batas tidak termasuk.
96. **L96.** Batas $y=-5x-13$ melalui $(0,-13)$ dan $(-1,-8)$, solid. Isolasi $y\le-5x-13$; arsir bawah. Titik uji $(0,-14)$ lulus, $(0,-12)$ gagal; batas termasuk.
97. **L97.** Batas $y=0$ melalui $(0,0)$ dan $(2,0)$, solid. Isolasi $y\le0$; arsir bawah. Titik uji $(0,-1)$ lulus, $(0,1)$ gagal; batas termasuk.
98. **L98.** Batas $y=\frac{-1}{3}x-5$ melalui $(0,-5)$ dan $(-3,-4)$, putus-putus. Isolasi $y<\frac{-1}{3}x-5$; arsir bawah. Titik uji $(0,-6)$ lulus, $(0,-4)$ gagal; batas tidak termasuk.
99. **L99.** Batas $y=\frac{1}{2}x-4$ melalui $(0,-4)$ dan $(-4,-6)$, putus-putus. Isolasi $y>\frac{1}{2}x-4$; arsir atas. Titik uji $(0,-3)$ lulus, $(0,-5)$ gagal; batas tidak termasuk.
100. **L100.** Batas $y=\frac{3}{5}x+\frac{17}{5}$ melalui $(0,\frac{17}{5})$ dan $(5,\frac{32}{5})$, solid. Isolasi $y\ge\frac{3}{5}x+\frac{17}{5}$; arsir atas. Titik uji $(0,\frac{22}{5})$ lulus, $(0,\frac{12}{5})$ gagal; batas termasuk.
101. **L101.** Batas $y=\frac{2}{3}x-3$ melalui $(0,-3)$ dan $(-6,-7)$, solid. Isolasi $y\ge\frac{2}{3}x-3$; arsir atas. Titik uji $(0,-2)$ lulus, $(0,-4)$ gagal; batas termasuk.
102. **L102.** Batas $x=0$ melalui $(0,0)$ dan $(0,5)$, putus-putus. Isolasi $x<0$; arsir kiri. Titik uji $(-1,0)$ lulus, $(1,0)$ gagal; batas tidak termasuk.
103. **L103.** Batas $y=20$ melalui $(0,20)$ dan $(1,20)$, putus-putus. Isolasi $y<20$; arsir bawah. Titik uji $(0,19)$ lulus, $(0,21)$ gagal; batas tidak termasuk.
104. **L104.** Batas $y=\frac{-1}{2}x\frac{-21}{2}$ melalui $(0,\frac{-21}{2})$ dan $(-2,\frac{-19}{2})$, solid. Isolasi $y\le\frac{-1}{2}x\frac{-21}{2}$; arsir bawah. Titik uji $(0,\frac{-23}{2})$ lulus, $(0,\frac{-19}{2})$ gagal; batas termasuk.
105. **L105.** Batas $y=\frac{2}{3}x\frac{-22}{3}$ melalui $(0,\frac{-22}{3})$ dan $(-3,\frac{-28}{3})$, solid. Isolasi $y\ge\frac{2}{3}x\frac{-22}{3}$; arsir atas. Titik uji $(0,\frac{-19}{3})$ lulus, $(0,\frac{-25}{3})$ gagal; batas termasuk.
106. **L106.** Batas $y=\frac{3}{4}x+\frac{23}{4}$ melalui $(0,\frac{23}{4})$ dan $(4,\frac{35}{4})$, putus-putus. Isolasi $y>\frac{3}{4}x+\frac{23}{4}$; arsir atas. Titik uji $(0,\frac{27}{4})$ lulus, $(0,\frac{19}{4})$ gagal; batas tidak termasuk.
107. **L107.** Batas $y=\frac{4}{5}x+0$ melalui $(0,0)$ dan $(-5,-4)$, putus-putus. Isolasi $y>\frac{4}{5}x+0$; arsir atas. Titik uji $(0,1)$ lulus, $(0,-1)$ gagal; batas tidak termasuk.
108. **L108.** Batas $y=\frac{-5}{6}x\frac{-25}{6}$ melalui $(0,\frac{-25}{6})$ dan $(-6,\frac{5}{6})$, solid. Isolasi $y\le\frac{-5}{6}x\frac{-25}{6}$; arsir bawah. Titik uji $(0,\frac{-31}{6})$ lulus, $(0,\frac{-19}{6})$ gagal; batas termasuk.
109. **L109.** Batas $y=26$ melalui $(0,26)$ dan $(1,26)$, solid. Isolasi $y\le26$; arsir bawah. Titik uji $(0,25)$ lulus, $(0,27)$ gagal; batas termasuk.
110. **L110.** Batas $y=-1x-27$ melalui $(0,-27)$ dan $(-1,-26)$, putus-putus. Isolasi $y<-1x-27$; arsir bawah. Titik uji $(0,-28)$ lulus, $(0,-26)$ gagal; batas tidak termasuk.
111. **L111.** Batas $y=1x-14$ melalui $(0,-14)$ dan $(-2,-16)$, putus-putus. Isolasi $y>1x-14$; arsir atas. Titik uji $(0,-13)$ lulus, $(0,-15)$ gagal; batas tidak termasuk.
112. **L112.** Batas $y=1x+0$ melalui $(0,0)$ dan $(3,3)$, solid. Isolasi $y\ge1x+0$; arsir atas. Titik uji $(0,1)$ lulus, $(0,-1)$ gagal; batas termasuk.
113. **L113.** Batas $y=1x\frac{-15}{2}$ melalui $(0,\frac{-15}{2})$ dan $(-4,\frac{-23}{2})$, solid. Isolasi $y\ge1x\frac{-15}{2}$; arsir atas. Titik uji $(0,\frac{-13}{2})$ lulus, $(0,\frac{-17}{2})$ gagal; batas termasuk.
114. **L114.** Batas $y=-1x\frac{-31}{5}$ melalui $(0,\frac{-31}{5})$ dan $(-5,\frac{-6}{5})$, putus-putus. Isolasi $y<-1x\frac{-31}{5}$; arsir bawah. Titik uji $(0,\frac{-36}{5})$ lulus, $(0,\frac{-26}{5})$ gagal; batas tidak termasuk.
115. **L115.** Seluruh bidang; $0<2$ benar.
116. **L116.** Kosong, sebab $0>2$ salah.
117. **L117.** Asal berada pada batas; tidak menentukan sisi. Coba $(0,-1)$.
118. **L118.** Sinar terbuka pada satu dimensi, setengah bidang kanan dengan batas putus pada dua.
119. **L119.** Intersep-$y$.
120. **L120.** Slope atau gradien.
121. **L121.** $(-6)/(-3)=2$.
122. **L122.** $(0,-1)$ ke $(5,1)$; slope $2/5$.
123. **L123.** $x\le2$; titik 2 tertutup, arah kiri.
124. **L124.** Letak geometris tepat seluruh solusinya.
125. **L125.** $x_2-x_1$ dengan syarat tidak nol.
126. **L126.** Lewat $(0,2),(1,-2)$.
127. **L127.** $y-6=3(x+1)$, atau $y=3x+9$.

## 11. Evaluasi penguasaan (25 soal)

1. **U1.** Temukan persamaan garis $m=-2$ melalui $(-3,2)$.
2. **U2.** Temukan persamaan garis $m=\frac{-1}{2}$ melalui $(-2,3)$.
3. **U3.** Temukan persamaan garis $m=0$ melalui $(-1,4)$.
4. **U4.** Temukan persamaan garis $m=\frac{1}{4}$ melalui $(0,5)$.
5. **U5.** Temukan persamaan garis $m=\frac{2}{5}$ melalui $(1,6)$.
6. **U6.** Tentukan persamaan garis vertikal melalui $(2,7)$.
7. **U7.** Temukan persamaan garis melalui $(0,1)$ dan $(2,-3)$.
8. **U8.** Temukan garis melalui $(1,2)$ dan $(1,-2)$.
9. **U9.** Temukan persamaan garis melalui $(2,3)$ dan $(4,-1)$.
10. **U10.** Temukan garis melalui $(3,4)$ dan $(3,0)$.
11. **U11.** Grafikkan $y<-4$ pada bidang dua peubah.
12. **U12.** Grafikkan $-x-y\ge-3$ pada bidang dua peubah.
13. **U13.** Grafikkan $y\le-2$ pada bidang dua peubah.
14. **U14.** Grafikkan $-2x+y>-1$ pada bidang dua peubah.
15. **U15.** Grafikkan $2y<0$ pada bidang dua peubah.
16. **U16.** Grafikkan $y\ge1$ pada bidang dua peubah.
17. **U17.** Grafikkan $-2x-y\le2$ pada bidang dua peubah.
18. **U18.** Grafikkan $-x+y>3$ pada bidang dua peubah.
19. **U19.** Grafikkan $y<4$ pada bidang dua peubah.
20. **U20.** Grafikkan $-2x+2y\ge5$ pada bidang dua peubah.
21. **U21.** Apa grafik $0x+0y<2$?
22. **U22.** Apa grafik $0x+0y>2$?
23. **U23.** Apa yang salah jika asal digunakan sebagai titik uji untuk $x+y<0$?
24. **U24.** Apa perbedaan grafik $x>4$ pada garis bilangan dan pada bidang?
25. **U25.** Sebut istilah titik potong sumbu-$y$.

## 12. Pembahasan evaluasi (buka sesudah selesai)

1. **U1.** $y-(2)=-2[x-(-3)]$, maka $y=-2x-4$. Substitusi titik awal memenuhi.
2. **U2.** $y-(3)=\frac{-1}{2}[x-(-2)]$, maka $y=\frac{-1}{2}x+2$. Substitusi titik awal memenuhi.
3. **U3.** $y-(4)=0[x-(-1)]$, maka $y=4$. Substitusi titik awal memenuhi.
4. **U4.** $y-(5)=\frac{1}{4}[x-(0)]$, maka $y=\frac{1}{4}x+5$. Substitusi titik awal memenuhi.
5. **U5.** $y-(6)=\frac{2}{5}[x-(1)]$, maka $y=\frac{2}{5}x+\frac{28}{5}$. Substitusi titik awal memenuhi.
6. **U6.** $x=2$; ordinat bebas.
7. **U7.** Selisih ordinat $-4$, absis $2$, slope $-2$, $b=1$, sehingga $y=-2x+1$. Cek kedua titik.
8. **U8.** $x=1$; vertikal.
9. **U9.** Selisih ordinat $-4$, absis $2$, slope $-2$, $b=7$, sehingga $y=-2x+7$. Cek kedua titik.
10. **U10.** $x=3$; vertikal.
11. **U11.** Batas $y=-4$ melalui $(0,-4)$ dan $(1,-4)$, putus-putus. Isolasi $y<-4$; arsir bawah. Titik uji $(0,-5)$ lulus, $(0,-3)$ gagal; batas tidak termasuk.
12. **U12.** Batas $y=-1x+3$ melalui $(0,3)$ dan $(-1,4)$, solid. Isolasi $y\le-1x+3$; arsir bawah. Titik uji $(0,2)$ lulus, $(0,4)$ gagal; batas termasuk.
13. **U13.** Batas $y=-2$ melalui $(0,-2)$ dan $(1,-2)$, solid. Isolasi $y\le-2$; arsir bawah. Titik uji $(0,-3)$ lulus, $(0,-1)$ gagal; batas termasuk.
14. **U14.** Batas $y=2x-1$ melalui $(0,-1)$ dan $(1,1)$, putus-putus. Isolasi $y>2x-1$; arsir atas. Titik uji $(0,0)$ lulus, $(0,-2)$ gagal; batas tidak termasuk.
15. **U15.** Batas $y=0$ melalui $(0,0)$ dan $(2,0)$, putus-putus. Isolasi $y<0$; arsir bawah. Titik uji $(0,-1)$ lulus, $(0,1)$ gagal; batas tidak termasuk.
16. **U16.** Batas $y=1$ melalui $(0,1)$ dan $(1,1)$, solid. Isolasi $y\ge1$; arsir atas. Titik uji $(0,2)$ lulus, $(0,0)$ gagal; batas termasuk.
17. **U17.** Batas $y=-2x-2$ melalui $(0,-2)$ dan $(-1,0)$, solid. Isolasi $y\ge-2x-2$; arsir atas. Titik uji $(0,-1)$ lulus, $(0,-3)$ gagal; batas termasuk.
18. **U18.** Batas $y=1x+3$ melalui $(0,3)$ dan $(1,4)$, putus-putus. Isolasi $y>1x+3$; arsir atas. Titik uji $(0,4)$ lulus, $(0,2)$ gagal; batas tidak termasuk.
19. **U19.** Batas $y=4$ melalui $(0,4)$ dan $(1,4)$, putus-putus. Isolasi $y<4$; arsir bawah. Titik uji $(0,3)$ lulus, $(0,5)$ gagal; batas tidak termasuk.
20. **U20.** Batas $y=1x+\frac{5}{2}$ melalui $(0,\frac{5}{2})$ dan $(2,\frac{9}{2})$, solid. Isolasi $y\ge1x+\frac{5}{2}$; arsir atas. Titik uji $(0,\frac{7}{2})$ lulus, $(0,\frac{3}{2})$ gagal; batas termasuk.
21. **U21.** Seluruh bidang; $0<2$ benar.
22. **U22.** Kosong, sebab $0>2$ salah.
23. **U23.** Asal berada pada batas; tidak menentukan sisi. Coba $(0,-1)$.
24. **U24.** Sinar terbuka pada satu dimensi, setengah bidang kanan dengan batas putus pada dua.
25. **U25.** Intersep-$y$.

## 13. Remediasi dan arah berikutnya

Jika persamaan tidak lulus pada titik awal, periksa tanda dan distribusi. Jika arah daerah salah, gunakan titik uji bukan pada batas dan periksa pembagian dengan angka negatif. Selanjutnya paket E7 menguji seluruh bab grafik sebelum sistem persamaan linear.

**Kredit:** Ellis dan Burzynski, *Elementary Algebra*, R2 §§7.7–7.8 hlm. 476–496, jawaban hlm. 530–534. Seluruh contoh, diagram, soal, pembuktian keunikan, bentuk dua titik tanpa pembagian, dan bukti tanda setengah bidang ditulis orisinal. Kasus titik identik, koefisien degenerat serta domain satu vs dua dimensi diperjelas.
