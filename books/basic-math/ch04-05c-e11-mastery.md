# Bab 4.5 C — Paket E11: penguasaan sistem persamaan linear

> Paket akhir Ellis–Burzynski Bab 11. Model dan latihan di sini orisinal; paket ini menutup cakupan sumber, bukan sertifikasi bahwa pelajar telah menguasainya.

## 1. Tujuan yang dapat diuji

1. Mengenali sistem serta solusi yang memenuhi semua persamaan, menemukan solusi lewat grafik, dan membedakan independen, inkonsisten dan dependen.
2. Menyeleksi substitusi, melakukan isolasi dan penggantian dengan kurung, mengembalikan nilai, memeriksa kedua baris dan menginterpretasikan kontradiksi/identitas.
3. Menyeleksi eliminasi penjumlahan, mengalikan seluruh baris, memilih koefisien lawan, menyelesaikan peubah yang tersisa dan memeriksa seluruh sistem. 
4. Mengubah situasi verbal menjadi sistem: definisi peubah, dua relasi, penyelesaian, pemeriksaan, kesimpulan. Menguasai bilangan, nilai, laju, massa, campuran, dan batas domain.

Perluasan yang kita tambahkan dari Lang: kondisi determinan nonnol dan tiga peubah. Jika suatu tujuan belum dapat ditunjukkan dengan soal baru tanpa bantuan, kembali ke 4.5 A atau B. *Proficiency* dari Latin *proficere*, maju atau mencapai hasil; kemahiran berarti dapat melakukan, bukan sekadar mengenali langkah.

## 2. Ringkasan metode: jaga semua kondisi

| Situasi | Metode | Hasil perlu diperiksa |
|---|---|---|
| Dua garis | Grafik pada sumbu sama | Titik potong bisa merupakan pendekatan |
| Satu peubah mudah diisolasi | Substitusi | Kembali untuk peubah lain |
| Koefisien dapat dilawankan | Eliminasi | Simpan baris awal atau pivot |
| Baris hasil \(0=K\ne0\) | Kontradiksi | Himpunan kosong |
| Baris hasil \(0=0\) | Identitas | Kondisi asal tetap berlaku |
| Dua persamaan umum | Determinan \(\Delta=ad-bc\) | Bagi hanya jika \(\Delta\ne0\) |
| Tiga peubah | Eliminasi dua tahap | Pengecekan ke ketiga baris |
| Situasi verbal | Lima tahap | Satuan, domain, kelayakan |

Misalkan sistemnya

$4x-y=9,\qquad 2x+3y=1.$

**Substitusi.** Isolasi \(y=4x-9\) dari persamaan pertama. Masukkan seluruh bentuk itu ke persamaan kedua.

$2x+3(4x-9)=1$

$14x=28,\qquad x=2.$

$y=4(2)-9=-1.$

**Eliminasi.** Kalikan persamaan pertama dengan 3, lalu jumlahkan dengan persamaan kedua. Hasilnya \(14x=28\), sehingga nilai \(x\) dan \(y\) sama.

**Pemeriksaan.** Pada persamaan pertama, \(8-(-1)=9\). Pada persamaan kedua, \(4+3(-1)=1\).

Grafik \(y=4x-9\) dan \(y=(1-2x)/3\) mempunyai kemiringan berbeda. Keduanya bertemu tepat di \((2,-1)\).

Perhatikan dua sistem yang hampir serupa.

**Dependen:**

$3x+2y=6,\qquad -6x-4y=-12.$

Tambahkan dua kali persamaan pertama ke persamaan kedua. Hasilnya \(0=0\), tetapi kondisi pertama masih berlaku. Jadi solusi adalah seluruh garis \(3x+2y=6\), bukan seluruh bidang.

**Inkonsisten:**

$3x+2y=6,\qquad -6x-4y=-10.$

Operasi yang sama menghasilkan \(0=2\). Ini kontradiksi; tidak ada pasangan yang memenuhi keduanya.

Jika kedua baris koefisien seluruhnya nol, periksa konstanta pada masing-masing baris. Himpunan solusi dapat berupa seluruh bidang atau himpunan kosong. Dua garis vertikal yang berbeda juga membentuk sistem inkonsisten.

Dalam data praktis, independen dalam arti solusi unik tidak berarti data benar secara empiris. Contoh dua tarif menghasilkan jumlah barang negatif jika nilai total tidak mungkin; solusi aljabar masih ada, tetapi tidak memenuhi batas model. Ini sebabnya pemeriksaan konteks merupakan langkah tersendiri.

## 3. Dua aplikasi suplementasi yang perlu diperjelas

### Sudut berkomplemen

*Komplemen* dari Latin *complere*, melengkapi. Dua sudut berkomplemen jika jumlah ukurannya \(90^\circ\). Misalnya satu sudut \(6^\circ\) lebih dari tiga kali sudut lain. Dengan \(x\) sudut kecil dan \(y\) besar,

\[
x+y=90,\quad y=3x+6.
\]

Substitusi memberi \(4x=84\Rightarrow x=21^\circ\) dan \(y=69^\circ\). Keduanya nonnegatif, jumlah 90, dan \(69=3(21)+6\). Jika relasi menghasilkan ukuran negatif, model sudut nonnegatif tidak layak. Ini pengantar pemodelan; geometri sudut akan diaudit lebih lanjut pada domain Basic Math bagian geometri.

### Pembobotan dua laju dalam model uang hipotetis

Contoh aritmetika murni: total 20.000 unit uang terbagi antara dua kuantitas, dengan laju tetap masing-masing 4% dan 8% dalam satu periode. Mencari jumlah agar hasil total sama dengan laju 5% pada keseluruhan. Ini **bukan** saran keuangan; diasumsikan kedua laju tetap dan tanpa biaya, pajak, waktu berbeda, penggandaan atau risiko. 

\[
x+y=20000,\quad 0.04x+0.08y=0.05(20000).
\]

Kalikan persamaan nilai dengan 100, sehingga \(4x+8y=100000\). Kurangi empat kali persamaan jumlah.

$4y=20000,\qquad y=5000,\quad x=15000.$

Periksa hasil per periode:

$0.04(15000)+0.08(5000)=600+400=1000.$

Laju efektif adalah rata-rata berbobot. Karena itu, jika target berada di luar interval 4–8%, tidak ada pembagian dengan kedua jumlah tidak negatif.

Struktur ini sama seperti model campuran ideal. Satuan hasil per periode adalah unit uang, bukan angka persentase.

## 4. Petunjuk latihan

Seluruh keluarga suplementasi sumber terdiri dari sistem numerik dua peubah, kadang nama peubah bukan \(x,y\), salah satu baris satu peubah saja, koefisien lebih besar, bentuk eksplisit atau implisit, homogen, dependen dan inkonsisten; aplikasi bilangan, harga, massa, kadar, dilusi dan sudut.

Evaluasi juga mencakup laju pembobotan uang. Buat perhitungan eksak, tulis urutan pasangan sesuai nama peubah, dan gunakan grafik ketika diperintahkan.

## 5. Latihan tambahan (119 soal)

1. **L1.** Selesaikan dengan grafik: $\begin{cases}x-2y=0\\2x=0\end{cases}$
2. **L2.** Selesaikan dengan substitusi: $\begin{cases}-2m-n=-4\\-3m+2n=-3\end{cases}$
3. **L3.** Selesaikan dengan penjumlahan: $\begin{cases}3r=-3\\-2r+3s=-2\end{cases}$
4. **L4.** Selesaikan dengan grafik: $\begin{cases}-4a+b=-2\\-a+4b=-1\end{cases}$
5. **L5.** Selesaikan dengan substitusi: $\begin{cases}5x+2y=-1\\5y=0\end{cases}$
6. **L6.** Selesaikan dengan penjumlahan: $\begin{cases}-6m+3n=0\\m+n=1\end{cases}$
7. **L7.** Selesaikan dengan grafik: $\begin{cases}7r-2s=1\\2r+2s=2\end{cases}$
8. **L8.** Selesaikan dengan substitusi: $\begin{cases}-a-b=2\\-3a-3b=7\end{cases}$
9. **L9.** Selesaikan dengan penjumlahan: $\begin{cases}2x=3\\4x+4y=-4\end{cases}$
10. **L10.** Selesaikan dengan grafik: $\begin{cases}-3m+n=4\\2m=8\end{cases}$
11. **L11.** Selesaikan dengan substitusi: $\begin{cases}4r+2s=5\\-3r+s=-2\end{cases}$
12. **L12.** Selesaikan dengan penjumlahan: $\begin{cases}-5a+3b=0\\-2a+2b=0\end{cases}$
13. **L13.** Selesaikan dengan grafik: $\begin{cases}6x-2y=-4\\-x+3y=0\end{cases}$
14. **L14.** Selesaikan dengan substitusi: $\begin{cases}-7m-n=-3\\4n=1\end{cases}$
15. **L15.** Selesaikan dengan penjumlahan: $\begin{cases}r=-2\\3r=-6\end{cases}$
16. **L16.** Selesaikan dengan grafik: $\begin{cases}-2a+b=-1\\2a+b=3\end{cases}$
17. **L17.** Selesaikan dengan substitusi: $\begin{cases}3x+2y=0\\3x+2y=-4\end{cases}$
18. **L18.** Selesaikan dengan penjumlahan: $\begin{cases}-4m+3n=1\\4m+3n=-3\end{cases}$
19. **L19.** Selesaikan dengan grafik: $\begin{cases}5r-2s=2\\2r=8\end{cases}$
20. **L20.** Selesaikan dengan substitusi: $\begin{cases}-6a-b=3\\-3a+5b=-1\end{cases}$
21. **L21.** Selesaikan dengan penjumlahan: $\begin{cases}7x=4\\-2x+y=0\end{cases}$
22. **L22.** Selesaikan dengan grafik: $\begin{cases}-m+n=5\\-3m+3n=16\end{cases}$
23. **L23.** Selesaikan dengan substitusi: $\begin{cases}2r+2s=0\\3s=0\end{cases}$
24. **L24.** Selesaikan dengan penjumlahan: $\begin{cases}-3a+3b=-4\\a+4b=3\end{cases}$
25. **L25.** Selesaikan dengan grafik: $\begin{cases}4x-2y=-3\\2x+5y=-4\end{cases}$
26. **L26.** Selesaikan dengan substitusi: $\begin{cases}-5m-n=-2\\3m+n=-3\end{cases}$
27. **L27.** Selesaikan dengan penjumlahan: $\begin{cases}6r=-1\\4r+2s=-2\end{cases}$
28. **L28.** Selesaikan dengan grafik: $\begin{cases}-7a+b=0\\2a=8\end{cases}$
29. **L29.** Selesaikan dengan substitusi: $\begin{cases}x+2y=1\\3x+6y=3\end{cases}$
30. **L30.** Selesaikan dengan penjumlahan: $\begin{cases}-2m+3n=2\\-2m+5n=1\end{cases}$
31. **L31.** Selesaikan dengan grafik: $\begin{cases}3r-2s=3\\-r+s=2\end{cases}$
32. **L32.** Selesaikan dengan substitusi: $\begin{cases}-4a-b=4\\2b=3\end{cases}$
33. **L33.** Selesaikan dengan penjumlahan: $\begin{cases}5x=5\\x+3y=-4\end{cases}$
34. **L34.** Selesaikan dengan grafik: $\begin{cases}-6m+n=0\\2m+4n=0\end{cases}$
35. **L35.** Selesaikan dengan substitusi: $\begin{cases}7r+2s=-4\\3r+5s=-2\end{cases}$
36. **L36.** Selesaikan dengan penjumlahan: $\begin{cases}-a+3b=-3\\-3a+9b=-8\end{cases}$
37. **L37.** Selesaikan dengan grafik: $\begin{cases}2x-2y=-2\\2x=8\end{cases}$
38. **L38.** Selesaikan dengan substitusi: $\begin{cases}-3m-n=-1\\-3m+3n=1\end{cases}$
39. **L39.** Selesaikan dengan penjumlahan: $\begin{cases}4r=0\\-2r+4s=2\end{cases}$
40. **L40.** Selesaikan dengan grafik: $\begin{cases}-5a+b=1\\-a+5b=3\end{cases}$
41. **L41.** Selesaikan dengan substitusi: $\begin{cases}6x+2y=2\\y=-4\end{cases}$
42. **L42.** Selesaikan dengan penjumlahan: $\begin{cases}-7m+3n=3\\m+2n=-3\end{cases}$
43. **L43.** Selesaikan dengan grafik: $\begin{cases}r-2s=4\\3r-6s=12\end{cases}$
44. **L44.** Selesaikan dengan substitusi: $\begin{cases}-2a-b=5\\3a+4b=-1\end{cases}$
45. **L45.** Selesaikan dengan penjumlahan: $\begin{cases}36x-48y=-2\\18x+12y=8\end{cases}$
46. **L46.** Selesaikan dengan penjumlahan: $\begin{cases}42x-52y=-1\\21x+15y=9\end{cases}$
47. **L47.** Selesaikan dengan penjumlahan: $\begin{cases}48x-56y=0\\24x+18y=10\end{cases}$
48. **L48.** Selesaikan dengan penjumlahan: $\begin{cases}54x-60y=1\\27x+21y=11\end{cases}$
49. **L49.** Selesaikan dengan penjumlahan: $\begin{cases}60x-64y=2\\30x+24y=12\end{cases}$
50. **L50.** Selesaikan dengan penjumlahan: $\begin{cases}66x-68y=-2\\33x+27y=13\end{cases}$
51. **L51.** Selesaikan dengan penjumlahan: $\begin{cases}72x-72y=-1\\36x+30y=14\end{cases}$
52. **L52.** Selesaikan dengan penjumlahan: $\begin{cases}78x-76y=0\\39x+33y=15\end{cases}$
53. **L53.** Selesaikan dengan penjumlahan: $\begin{cases}84x-80y=1\\42x+36y=16\end{cases}$
54. **L54.** Selesaikan dengan penjumlahan: $\begin{cases}90x-84y=2\\45x+39y=17\end{cases}$
55. **L55.** Selesaikan dengan substitusi: $\begin{cases}y=2x-7\\8x-73=7\end{cases}$
56. **L56.** Jumlah 25, selisih 4. Cari dua bilangan.
57. **L57.** Sepertiga jumlah $\frac{28}{3}$, separuh selisih $\frac{5}{2}$. Cari dua bilangan.
58. **L58.** Jumlah 31, selisih 6. Cari dua bilangan.
59. **L59.** Sepertiga jumlah $\frac{34}{3}$, separuh selisih $\frac{7}{2}$. Cari dua bilangan.
60. **L60.** Jumlah 37, selisih 8. Cari dua bilangan.
61. **L61.** Sepertiga jumlah $\frac{40}{3}$, separuh selisih $\frac{9}{2}$. Cari dua bilangan.
62. **L62.** Jumlah 43, selisih 10. Cari dua bilangan.
63. **L63.** Sepertiga jumlah $\frac{46}{3}$, separuh selisih $\frac{11}{2}$. Cari dua bilangan.
64. **L64.** Selisih 8; besar 2 kali kecil.
65. **L65.** Selisih 9; besar 3 kali kecil.
66. **L66.** Selisih 10; besar 4 kali kecil.
67. **L67.** Selisih 11; besar 5 kali kecil.
68. **L68.** Selisih 12; besar 6 kali kecil.
69. **L69.** campuran massa: jumlah 24 satuan, nilai per satuan 15 dan 20, nilai total 375. Tentukan komposisi.
70. **L70.** nilai kalkulator: jumlah 25 satuan, nilai per satuan 16 dan 21, nilai total 420. Tentukan komposisi dalam integer.
71. **L71.** campuran massa: jumlah 26 satuan, nilai per satuan 17 dan 22, nilai total 467. Tentukan komposisi.
72. **L72.** nilai kalkulator: jumlah 27 satuan, nilai per satuan 18 dan 23, nilai total 516. Tentukan komposisi dalam integer.
73. **L73.** campuran massa: jumlah 28 satuan, nilai per satuan 19 dan 24, nilai total 567. Tentukan komposisi.
74. **L74.** nilai kalkulator: jumlah 29 satuan, nilai per satuan 20 dan 25, nilai total 620. Tentukan komposisi dalam integer.
75. **L75.** campuran massa: jumlah 30 satuan, nilai per satuan 21 dan 26, nilai total 675. Tentukan komposisi.
76. **L76.** nilai kalkulator: jumlah 31 satuan, nilai per satuan 22 dan 27, nilai total 732. Tentukan komposisi dalam integer.
77. **L77.** campuran massa: jumlah 32 satuan, nilai per satuan 23 dan 28, nilai total 791. Tentukan komposisi.
78. **L78.** nilai kalkulator: jumlah 33 satuan, nilai per satuan 24 dan 29, nilai total 852. Tentukan komposisi dalam integer.
79. **L79.** Model hipotetis campuran kadar: jumlah 40, dua proporsi 0% dan 20%, target 3%.
80. **L80.** Model hipotetis campuran kadar: jumlah 44, dua proporsi 5% dan 25%, target 9%.
81. **L81.** Model hipotetis campuran kadar: jumlah 48, dua proporsi 10% dan 30%, target 15%.
82. **L82.** Model hipotetis campuran kadar: jumlah 52, dua proporsi 15% dan 35%, target 21%.
83. **L83.** Model hipotetis campuran kadar: jumlah 56, dua proporsi 20% dan 40%, target 27%.
84. **L84.** Model hipotetis campuran kadar: jumlah 60, dua proporsi 0% dan 20%, target 8%.
85. **L85.** Model hipotetis campuran kadar: jumlah 64, dua proporsi 5% dan 25%, target 14%.
86. **L86.** Model hipotetis campuran kadar: jumlah 68, dua proporsi 10% dan 30%, target 20%.
87. **L87.** Model hipotetis campuran kadar: jumlah 72, dua proporsi 15% dan 35%, target 26%.
88. **L88.** Model hipotetis campuran kadar: jumlah 76, dua proporsi 20% dan 40%, target 32%.
89. **L89.** Model hipotetis target di luar sumber: jumlah 60, dua proporsi 12% dan 20%, target 23%.
90. **L90.** Model hipotetis sumber pengganti: jumlah 60, dua proporsi 12% dan 35%, target 23%.
91. **L91.** Model hipotetis target di luar sumber: jumlah 65, dua proporsi 12% dan 20%, target 24%.
92. **L92.** Model hipotetis sumber pengganti: jumlah 65, dua proporsi 12% dan 35%, target 24%.
93. **L93.** Model hipotetis target di luar sumber: jumlah 70, dua proporsi 12% dan 20%, target 25%.
94. **L94.** Model hipotetis sumber pengganti: jumlah 70, dua proporsi 12% dan 35%, target 25%.
95. **L95.** Model hipotetis target di luar sumber: jumlah 75, dua proporsi 12% dan 20%, target 26%.
96. **L96.** Model hipotetis sumber pengganti: jumlah 75, dua proporsi 12% dan 35%, target 26%.
97. **L97.** Model hipotetis target di luar sumber: jumlah 80, dua proporsi 12% dan 20%, target 27%.
98. **L98.** Model hipotetis sumber pengganti: jumlah 80, dua proporsi 12% dan 35%, target 27%.
99. **L99.** Model hipotetis dilusi dengan pelarut: jumlah 80, dua proporsi 0% dan 50%, target 12%.
100. **L100.** Model hipotetis dilusi dengan pelarut: jumlah 90, dua proporsi 0% dan 50%, target 15%.
101. **L101.** Model hipotetis dilusi dengan pelarut: jumlah 100, dua proporsi 0% dan 50%, target 18%.
102. **L102.** Model hipotetis dilusi dengan pelarut: jumlah 110, dua proporsi 0% dan 50%, target 21%.
103. **L103.** Dua sudut berkomplemen; satu 5° lebih dari 2 kali yang lain.
104. **L104.** Dua sudut berkomplemen; satu 8° lebih dari 3 kali yang lain.
105. **L105.** Dua sudut berkomplemen; satu 11° lebih dari 4 kali yang lain.
106. **L106.** Dua sudut berkomplemen; satu 14° lebih dari 5 kali yang lain.
107. **L107.** Dua sudut berkomplemen; satu 17° lebih dari 6 kali yang lain.
108. **L108.** Model hipotetis pembobotan laju uang dalam satu periode: jumlah 10000, dua proporsi 4% dan 10%, target 5%.
109. **L109.** Model hipotetis pembobotan laju uang dalam satu periode: jumlah 12000, dua proporsi 4% dan 10%, target 6%.
110. **L110.** Model hipotetis pembobotan laju uang dalam satu periode: jumlah 14000, dua proporsi 4% dan 10%, target 7%.
111. **L111.** Model hipotetis pembobotan laju uang dalam satu periode: jumlah 16000, dua proporsi 4% dan 10%, target 8%.
112. **L112.** Model hipotetis pembobotan laju uang dalam satu periode: jumlah 18000, dua proporsi 4% dan 10%, target 5%.
113. **L113.** Model hipotetis pembobotan laju uang dalam satu periode: jumlah 20000, dua proporsi 4% dan 10%, target 6%.
114. **L114.** Mengapa menjumlah dua persamaan masih harus mempertahankan salah satu baris asal?
115. **L115.** Apa beda identitas 0=0 dan kontradiksi 0=2?
116. **L116.** Apa arti determinan nonnol?
117. **L117.** Dalam grafik, apa arti dua garis hampir sejajar?
118. **L118.** Jika hanya diketahui jumlah 70 barang dan dua harga, dapatkah komposisi ditemukan?
119. **L119.** Mengapa hasil pecahan untuk jumlah koin tidak boleh dibulatkan?

## 6. Pembahasan latihan

1. **L1.** Grafik berpotongan di pasangan solusi eksak; Eliminasi menghasilkan $4x=0$ dan $4y=0$; pasangan $( 0,0 )$, substitusi memberi $0$ dan $0$.
2. **L2.** Isolasi $n=(-4-(-2)m)/(-1)$. Ganti ke baris kedua dan selesaikan; Eliminasi menghasilkan $-7m=-11$ dan $-7n=-6$; pasangan $( \frac{11}{7},\frac{6}{7} )$, substitusi memberi $-4$ dan $-3$.
3. **L3.** Eliminasi menghasilkan $9r=-9$ dan $9s=-12$; pasangan $( -1,\frac{-4}{3} )$, substitusi memberi $-3$ dan $-2$.
4. **L4.** Grafik berpotongan di pasangan solusi eksak; Eliminasi menghasilkan $-15a=-7$ dan $-15b=2$; pasangan $( \frac{7}{15},\frac{-2}{15} )$, substitusi memberi $-2$ dan $-1$.
5. **L5.** Isolasi $y=(-1-(5)x)/(2)$. Ganti ke baris kedua dan selesaikan; Eliminasi menghasilkan $25x=-5$ dan $25y=0$; pasangan $( \frac{-1}{5},0 )$, substitusi memberi $-1$ dan $0$.
6. **L6.** Eliminasi menghasilkan $-9m=-3$ dan $-9n=-6$; pasangan $( \frac{1}{3},\frac{2}{3} )$, substitusi memberi $0$ dan $1$.
7. **L7.** Grafik berpotongan di pasangan solusi eksak; Eliminasi menghasilkan $18r=6$ dan $18s=12$; pasangan $( \frac{1}{3},\frac{2}{3} )$, substitusi memberi $1$ dan $2$.
8. **L8.** Inkonsisten: $0=1$; kosong.
9. **L9.** Eliminasi menghasilkan $8x=12$ dan $8y=-20$; pasangan $( \frac{3}{2},\frac{-5}{2} )$, substitusi memberi $3$ dan $-4$.
10. **L10.** Grafik berpotongan di pasangan solusi eksak; Eliminasi menghasilkan $-2m=-8$ dan $-2n=-32$; pasangan $( 4,16 )$, substitusi memberi $4$ dan $8$.
11. **L11.** Isolasi $s=(5-(4)r)/(2)$. Ganti ke baris kedua dan selesaikan; Eliminasi menghasilkan $10r=9$ dan $10s=7$; pasangan $( \frac{9}{10},\frac{7}{10} )$, substitusi memberi $5$ dan $-2$.
12. **L12.** Eliminasi menghasilkan $-4a=0$ dan $-4b=0$; pasangan $( 0,0 )$, substitusi memberi $0$ dan $0$.
13. **L13.** Grafik berpotongan di pasangan solusi eksak; Eliminasi menghasilkan $16x=-12$ dan $16y=-4$; pasangan $( \frac{-3}{4},\frac{-1}{4} )$, substitusi memberi $-4$ dan $0$.
14. **L14.** Isolasi $n=(-3-(-7)m)/(-1)$. Ganti ke baris kedua dan selesaikan; Eliminasi menghasilkan $-28m=-11$ dan $-28n=-7$; pasangan $( \frac{11}{28},\frac{1}{4} )$, substitusi memberi $-3$ dan $1$.
15. **L15.** Dependen; seluruh garis $r=-2$.
16. **L16.** Grafik berpotongan di pasangan solusi eksak; Eliminasi menghasilkan $-4a=-4$ dan $-4b=-4$; pasangan $( 1,1 )$, substitusi memberi $-1$ dan $3$.
17. **L17.** Inkonsisten: $0=8$; kosong.
18. **L18.** Eliminasi menghasilkan $-24m=12$ dan $-24n=8$; pasangan $( \frac{-1}{2},\frac{-1}{3} )$, substitusi memberi $1$ dan $-3$.
19. **L19.** Grafik berpotongan di pasangan solusi eksak; Eliminasi menghasilkan $4r=16$ dan $4s=36$; pasangan $( 4,9 )$, substitusi memberi $2$ dan $8$.
20. **L20.** Isolasi $b=(3-(-6)a)/(-1)$. Ganti ke baris kedua dan selesaikan; Eliminasi menghasilkan $-33a=14$ dan $-33b=15$; pasangan $( \frac{-14}{33},\frac{-5}{11} )$, substitusi memberi $3$ dan $-1$.
21. **L21.** Eliminasi menghasilkan $7x=4$ dan $7y=8$; pasangan $( \frac{4}{7},\frac{8}{7} )$, substitusi memberi $4$ dan $0$.
22. **L22.** Inkonsisten: $0=-1$; kosong.
23. **L23.** Isolasi $s=(0-(2)r)/(2)$. Ganti ke baris kedua dan selesaikan; Eliminasi menghasilkan $6r=0$ dan $6s=0$; pasangan $( 0,0 )$, substitusi memberi $0$ dan $0$.
24. **L24.** Eliminasi menghasilkan $-15a=-25$ dan $-15b=-5$; pasangan $( \frac{5}{3},\frac{1}{3} )$, substitusi memberi $-4$ dan $3$.
25. **L25.** Grafik berpotongan di pasangan solusi eksak; Eliminasi menghasilkan $24x=-23$ dan $24y=-10$; pasangan $( \frac{-23}{24},\frac{-5}{12} )$, substitusi memberi $-3$ dan $-4$.
26. **L26.** Isolasi $n=(-2-(-5)m)/(-1)$. Ganti ke baris kedua dan selesaikan; Eliminasi menghasilkan $-2m=-5$ dan $-2n=21$; pasangan $( \frac{5}{2},\frac{-21}{2} )$, substitusi memberi $-2$ dan $-3$.
27. **L27.** Eliminasi menghasilkan $12r=-2$ dan $12s=-8$; pasangan $( \frac{-1}{6},\frac{-2}{3} )$, substitusi memberi $-1$ dan $-2$.
28. **L28.** Grafik berpotongan di pasangan solusi eksak; Eliminasi menghasilkan $-2a=-8$ dan $-2b=-56$; pasangan $( 4,28 )$, substitusi memberi $0$ dan $8$.
29. **L29.** Dependen; seluruh garis $x+2y=1$.
30. **L30.** Eliminasi menghasilkan $-4m=7$ dan $-4n=2$; pasangan $( \frac{-7}{4},\frac{-1}{2} )$, substitusi memberi $2$ dan $1$.
31. **L31.** Grafik berpotongan di pasangan solusi eksak; Eliminasi menghasilkan $1r=7$ dan $1s=9$; pasangan $( 7,9 )$, substitusi memberi $3$ dan $2$.
32. **L32.** Isolasi $b=(4-(-4)a)/(-1)$. Ganti ke baris kedua dan selesaikan; Eliminasi menghasilkan $-8a=11$ dan $-8b=-12$; pasangan $( \frac{-11}{8},\frac{3}{2} )$, substitusi memberi $4$ dan $3$.
33. **L33.** Eliminasi menghasilkan $15x=15$ dan $15y=-25$; pasangan $( 1,\frac{-5}{3} )$, substitusi memberi $5$ dan $-4$.
34. **L34.** Grafik berpotongan di pasangan solusi eksak; Eliminasi menghasilkan $-26m=0$ dan $-26n=0$; pasangan $( 0,0 )$, substitusi memberi $0$ dan $0$.
35. **L35.** Isolasi $s=(-4-(7)r)/(2)$. Ganti ke baris kedua dan selesaikan; Eliminasi menghasilkan $29r=-16$ dan $29s=-2$; pasangan $( \frac{-16}{29},\frac{-2}{29} )$, substitusi memberi $-4$ dan $-2$.
36. **L36.** Inkonsisten: $0=-3$; kosong.
37. **L37.** Grafik berpotongan di pasangan solusi eksak; Eliminasi menghasilkan $4x=16$ dan $4y=20$; pasangan $( 4,5 )$, substitusi memberi $-2$ dan $8$.
38. **L38.** Isolasi $n=(-1-(-3)m)/(-1)$. Ganti ke baris kedua dan selesaikan; Eliminasi menghasilkan $-12m=-2$ dan $-12n=-6$; pasangan $( \frac{1}{6},\frac{1}{2} )$, substitusi memberi $-1$ dan $1$.
39. **L39.** Eliminasi menghasilkan $16r=0$ dan $16s=8$; pasangan $( 0,\frac{1}{2} )$, substitusi memberi $0$ dan $2$.
40. **L40.** Grafik berpotongan di pasangan solusi eksak; Eliminasi menghasilkan $-24a=2$ dan $-24b=-14$; pasangan $( \frac{-1}{12},\frac{7}{12} )$, substitusi memberi $1$ dan $3$.
41. **L41.** Isolasi $y=(2-(6)x)/(2)$. Ganti ke baris kedua dan selesaikan; Eliminasi menghasilkan $6x=10$ dan $6y=-24$; pasangan $( \frac{5}{3},-4 )$, substitusi memberi $2$ dan $-4$.
42. **L42.** Eliminasi menghasilkan $-17m=15$ dan $-17n=18$; pasangan $( \frac{-15}{17},\frac{-18}{17} )$, substitusi memberi $3$ dan $-3$.
43. **L43.** Dependen; seluruh garis $r-2s=4$.
44. **L44.** Isolasi $b=(5-(-2)a)/(-1)$. Ganti ke baris kedua dan selesaikan; Eliminasi menghasilkan $-5a=19$ dan $-5b=-13$; pasangan $( \frac{-19}{5},\frac{13}{5} )$, substitusi memberi $5$ dan $-1$.
45. **L45.** Eliminasi menghasilkan $1296x=360$ dan $1296y=324$; pasangan $( \frac{5}{18},\frac{1}{4} )$, substitusi memberi $-2$ dan $8$.
46. **L46.** Eliminasi menghasilkan $1722x=453$ dan $1722y=399$; pasangan $( \frac{151}{574},\frac{19}{82} )$, substitusi memberi $-1$ dan $9$.
47. **L47.** Eliminasi menghasilkan $2208x=560$ dan $2208y=480$; pasangan $( \frac{35}{138},\frac{5}{23} )$, substitusi memberi $0$ dan $10$.
48. **L48.** Eliminasi menghasilkan $2754x=681$ dan $2754y=567$; pasangan $( \frac{227}{918},\frac{7}{34} )$, substitusi memberi $1$ dan $11$.
49. **L49.** Eliminasi menghasilkan $3360x=816$ dan $3360y=660$; pasangan $( \frac{17}{70},\frac{11}{56} )$, substitusi memberi $2$ dan $12$.
50. **L50.** Eliminasi menghasilkan $4026x=830$ dan $4026y=924$; pasangan $( \frac{415}{2013},\frac{14}{61} )$, substitusi memberi $-2$ dan $13$.
51. **L51.** Eliminasi menghasilkan $4752x=978$ dan $4752y=1044$; pasangan $( \frac{163}{792},\frac{29}{132} )$, substitusi memberi $-1$ dan $14$.
52. **L52.** Eliminasi menghasilkan $5538x=1140$ dan $5538y=1170$; pasangan $( \frac{190}{923},\frac{15}{71} )$, substitusi memberi $0$ dan $15$.
53. **L53.** Eliminasi menghasilkan $6384x=1316$ dan $6384y=1302$; pasangan $( \frac{47}{228},\frac{31}{152} )$, substitusi memberi $1$ dan $16$.
54. **L54.** Eliminasi menghasilkan $7290x=1506$ dan $7290y=1440$; pasangan $( \frac{251}{1215},\frac{16}{81} )$, substitusi memberi $2$ dan $17$.
55. **L55.** Isolasi $y=(-7-(-2)x)/(1)$. Ganti ke baris kedua dan selesaikan; Eliminasi menghasilkan $-8x=-80$ dan $-8y=-104$; pasangan $( 10,13 )$, substitusi memberi $-7$ dan $80$.
56. **L56.** $x+y=25,y-x=4$; $x=\frac{21}{2},y=\frac{29}{2}$.
57. **L57.** $x+y=28,y-x=5$; $x=\frac{23}{2},y=\frac{33}{2}$.
58. **L58.** $x+y=31,y-x=6$; $x=\frac{25}{2},y=\frac{37}{2}$.
59. **L59.** $x+y=34,y-x=7$; $x=\frac{27}{2},y=\frac{41}{2}$.
60. **L60.** $x+y=37,y-x=8$; $x=\frac{29}{2},y=\frac{45}{2}$.
61. **L61.** $x+y=40,y-x=9$; $x=\frac{31}{2},y=\frac{49}{2}$.
62. **L62.** $x+y=43,y-x=10$; $x=\frac{33}{2},y=\frac{53}{2}$.
63. **L63.** $x+y=46,y-x=11$; $x=\frac{35}{2},y=\frac{57}{2}$.
64. **L64.** $y=2x,y-x=8$; $x=8,y=16$.
65. **L65.** $y=3x,y-x=9$; $x=\frac{9}{2},y=\frac{27}{2}$.
66. **L66.** $y=4x,y-x=10$; $x=\frac{10}{3},y=\frac{40}{3}$.
67. **L67.** $y=5x,y-x=11$; $x=\frac{11}{4},y=\frac{55}{4}$.
68. **L68.** $y=6x,y-x=12$; $x=\frac{12}{5},y=\frac{72}{5}$.
69. **L69.** $x+y=24,15x+20y=375$; $x=21, y=3$. Layak; kedua kondisi diperiksa.
70. **L70.** $x+y=25,16x+21y=420$; $x=21, y=4$. Layak; kedua kondisi diperiksa.
71. **L71.** $x+y=26,17x+22y=467$; $x=21, y=5$. Layak; kedua kondisi diperiksa.
72. **L72.** $x+y=27,18x+23y=516$; $x=21, y=6$. Layak; kedua kondisi diperiksa.
73. **L73.** $x+y=28,19x+24y=567$; $x=21, y=7$. Layak; kedua kondisi diperiksa.
74. **L74.** $x+y=29,20x+25y=620$; $x=21, y=8$. Layak; kedua kondisi diperiksa.
75. **L75.** $x+y=30,21x+26y=675$; $x=21, y=9$. Layak; kedua kondisi diperiksa.
76. **L76.** $x+y=31,22x+27y=732$; $x=21, y=10$. Layak; kedua kondisi diperiksa.
77. **L77.** $x+y=32,23x+28y=791$; $x=21, y=11$. Layak; kedua kondisi diperiksa.
78. **L78.** $x+y=33,24x+29y=852$; $x=21, y=12$. Layak; kedua kondisi diperiksa.
79. **L79.** $x+y=40,0x+20y=120$, maka $x=34,y=6$. Layak dalam model.
80. **L80.** $x+y=44,5x+25y=396$, maka $x=\frac{176}{5},y=\frac{44}{5}$. Layak dalam model.
81. **L81.** $x+y=48,10x+30y=720$, maka $x=36,y=12$. Layak dalam model.
82. **L82.** $x+y=52,15x+35y=1092$, maka $x=\frac{182}{5},y=\frac{78}{5}$. Layak dalam model.
83. **L83.** $x+y=56,20x+40y=1512$, maka $x=\frac{182}{5},y=\frac{98}{5}$. Layak dalam model.
84. **L84.** $x+y=60,0x+20y=480$, maka $x=36,y=24$. Layak dalam model.
85. **L85.** $x+y=64,5x+25y=896$, maka $x=\frac{176}{5},y=\frac{144}{5}$. Layak dalam model.
86. **L86.** $x+y=68,10x+30y=1360$, maka $x=34,y=34$. Layak dalam model.
87. **L87.** $x+y=72,15x+35y=1872$, maka $x=\frac{162}{5},y=\frac{198}{5}$. Layak dalam model.
88. **L88.** $x+y=76,20x+40y=2432$, maka $x=\frac{152}{5},y=\frac{228}{5}$. Layak dalam model.
89. **L89.** $x+y=60,12x+20y=1380$, maka $x=\frac{-45}{2},y=\frac{165}{2}$. Tidak layak karena negatif.
90. **L90.** $x+y=60,12x+35y=1380$, maka $x=\frac{720}{23},y=\frac{660}{23}$. Layak dalam model.
91. **L91.** $x+y=65,12x+20y=1560$, maka $x=\frac{-65}{2},y=\frac{195}{2}$. Tidak layak karena negatif.
92. **L92.** $x+y=65,12x+35y=1560$, maka $x=\frac{715}{23},y=\frac{780}{23}$. Layak dalam model.
93. **L93.** $x+y=70,12x+20y=1750$, maka $x=\frac{-175}{4},y=\frac{455}{4}$. Tidak layak karena negatif.
94. **L94.** $x+y=70,12x+35y=1750$, maka $x=\frac{700}{23},y=\frac{910}{23}$. Layak dalam model.
95. **L95.** $x+y=75,12x+20y=1950$, maka $x=\frac{-225}{4},y=\frac{525}{4}$. Tidak layak karena negatif.
96. **L96.** $x+y=75,12x+35y=1950$, maka $x=\frac{675}{23},y=\frac{1050}{23}$. Layak dalam model.
97. **L97.** $x+y=80,12x+20y=2160$, maka $x=-70,y=150$. Tidak layak karena negatif.
98. **L98.** $x+y=80,12x+35y=2160$, maka $x=\frac{640}{23},y=\frac{1200}{23}$. Layak dalam model.
99. **L99.** $x+y=80,0x+50y=960$, maka $x=\frac{304}{5},y=\frac{96}{5}$. Layak dalam model.
100. **L100.** $x+y=90,0x+50y=1350$, maka $x=63,y=27$. Layak dalam model.
101. **L101.** $x+y=100,0x+50y=1800$, maka $x=64,y=36$. Layak dalam model.
102. **L102.** $x+y=110,0x+50y=2310$, maka $x=\frac{319}{5},y=\frac{231}{5}$. Layak dalam model.
103. **L103.** $x+y=90,y=2x+5$; $x=\frac{85}{3}^\circ,y=\frac{185}{3}^\circ$.
104. **L104.** $x+y=90,y=3x+8$; $x=\frac{41}{2}^\circ,y=\frac{139}{2}^\circ$.
105. **L105.** $x+y=90,y=4x+11$; $x=\frac{79}{5}^\circ,y=\frac{371}{5}^\circ$.
106. **L106.** $x+y=90,y=5x+14$; $x=\frac{38}{3}^\circ,y=\frac{232}{3}^\circ$.
107. **L107.** $x+y=90,y=6x+17$; $x=\frac{73}{7}^\circ,y=\frac{557}{7}^\circ$.
108. **L108.** $x+y=10000,4x+10y=50000$, maka $x=\frac{25000}{3},y=\frac{5000}{3}$. Layak dalam model.
109. **L109.** $x+y=12000,4x+10y=72000$, maka $x=8000,y=4000$. Layak dalam model.
110. **L110.** $x+y=14000,4x+10y=98000$, maka $x=7000,y=7000$. Layak dalam model.
111. **L111.** $x+y=16000,4x+10y=128000$, maka $x=\frac{16000}{3},y=\frac{32000}{3}$. Layak dalam model.
112. **L112.** $x+y=18000,4x+10y=90000$, maka $x=15000,y=3000$. Layak dalam model.
113. **L113.** $x+y=20000,4x+10y=120000$, maka $x=\frac{40000}{3},y=\frac{20000}{3}$. Layak dalam model.
114. **L114.** Operasi baris ekuivalen bila informasi tetap dapat direkonstruksi; persamaan hasil saja mungkin terlalu longgar.
115. **L115.** Identitas tidak menambah syarat; kontradiksi membuat himpunan solusi kosong.
116. **L116.** Dua peubah memiliki pasangan solusi unik; eliminasi menentukan keduanya.
117. **L117.** Belum cukup menyimpulkan tidak berpotongan; pertemuan bisa jauh di luar jendela.
118. **L118.** Tidak: perlu hubungan kedua atau data lain yang menentukan.
119. **L119.** Pembulatan umumnya tidak memenuhi jumlah dan nilai total asli.

## 7. Evaluasi penguasaan (15 soal)

1. **U1.** Selesaikan dengan grafik: $\begin{cases}4x+3y=7\\8x+6y=15\end{cases}$
2. **U2.** Selesaikan dengan grafik: $\begin{cases}3x-2y=4\\2x+4y=9\end{cases}$
3. **U3.** Selesaikan dengan substitusi: $\begin{cases}2x+5y=11\\x-3y=-1\end{cases}$
4. **U4.** Selesaikan dengan penjumlahan: $\begin{cases}4x+7y=4\\x-3y=9\end{cases}$
5. **U5.** Selesaikan dengan substitusi: $\begin{cases}5x-5y=15\\x-y=2\end{cases}$
6. **U6.** Selesaikan dengan penjumlahan: $\begin{cases}7x+2y=9\\4x-2y=2\end{cases}$
7. **U7.** Jumlah 51, selisih 13. Cari dua bilangan.
8. **U8.** Model hipotetis campuran: jumlah 90, dua proporsi 10% dan 25%, target 16%.
9. **U9.** koin: jumlah 40 satuan, nilai per satuan 5 dan 20, nilai total 440. Tentukan komposisi dalam integer.
10. **U10.** Model hipotetis pembobotan laju uang: jumlah 16000, dua proporsi 5% dan 9%, target 6%.
11. **U11.** Selesaikan dengan grafik: $\begin{cases}x=7\\y=-3\end{cases}$
12. **U12.** Selesaikan dengan penjumlahan: $\begin{cases}2x-3y=8\\-4x+6y=-16\end{cases}$
13. **U13.** Dua sudut berkomplemen; satu 7° lebih dari 4 kali yang lain.
14. **U14.** Model hipotetis dilusi: jumlah 100, dua proporsi 0% dan 40%, target 18%.
15. **U15.** barang: jumlah 15 satuan, nilai per satuan 2 dan 5, nilai total 31. Tentukan komposisi dalam integer.

## 8. Pembahasan evaluasi (buka sesudah selesai)

1. **U1.** Inkonsisten: $0=-3$; kosong.
2. **U2.** Grafik berpotongan di pasangan solusi eksak; Eliminasi menghasilkan $16x=34$ dan $16y=19$; pasangan $( \frac{17}{8},\frac{19}{16} )$, substitusi memberi $4$ dan $9$.
3. **U3.** Isolasi $y=(11-(2)x)/(5)$. Ganti ke baris kedua dan selesaikan; Eliminasi menghasilkan $-11x=-28$ dan $-11y=-13$; pasangan $( \frac{28}{11},\frac{13}{11} )$, substitusi memberi $11$ dan $-1$.
4. **U4.** Eliminasi menghasilkan $-19x=-75$ dan $-19y=32$; pasangan $( \frac{75}{19},\frac{-32}{19} )$, substitusi memberi $4$ dan $9$.
5. **U5.** Inkonsisten: $0=-5$; kosong.
6. **U6.** Eliminasi menghasilkan $-22x=-22$ dan $-22y=-22$; pasangan $( 1,1 )$, substitusi memberi $9$ dan $2$.
7. **U7.** $x+y=51,y-x=13$; $x=19,y=32$.
8. **U8.** $x+y=90,10x+25y=1440$, maka $x=54,y=36$. Layak dalam model.
9. **U9.** $x+y=40,5x+20y=440$; $x=24, y=16$. Layak; kedua kondisi diperiksa.
10. **U10.** $x+y=16000,5x+9y=96000$, maka $x=12000,y=4000$. Layak dalam model.
11. **U11.** Grafik berpotongan di pasangan solusi eksak; Eliminasi menghasilkan $1x=7$ dan $1y=-3$; pasangan $( 7,-3 )$, substitusi memberi $7$ dan $-3$.
12. **U12.** Dependen; seluruh garis $2x-3y=8$.
13. **U13.** $x+y=90,y=4x+7$; $x=\frac{83}{5}^\circ,y=\frac{367}{5}^\circ$.
14. **U14.** $x+y=100,0x+40y=1800$, maka $x=55,y=45$. Layak dalam model.
15. **U15.** $x+y=15,2x+5y=31$; $x=\frac{44}{3}, y=\frac{1}{3}$. Tidak layak dalam domain.

## 9. Gerbang kemahiran

Sebelum melanjutkan, pembaca harus dapat mengerjakan tiga bentuk sistem (unik, dependen, inkonsisten) lewat metode simbolik dan menerangkan hubungannya dengan grafik. Untuk aplikasi, wajib menghasilkan model dan penjelasan kelayakan. Jika satu kategori gagal, kembali ke 4.5 A atau B dan ulangi dengan angka baru. 

**Kredit:** Ellis–Burzynski, *Elementary Algebra*, R2 §11.1 hlm. 817, §11.6 hlm. 851–852, §11.7 hlm. 852–855, §11.8 hlm. 855–856, S11 hlm. 857–865 (866 kosong dari materi, Bab 12 mulai 867). Kunci sumber 11.155 mencantumkan komposisi 28¾ dan 17¾ mL, tetapi jumlahnya 46½, bukan 46. Dari dua persamaan, komposisi yang konsisten adalah 28¾ dan 17¼ mL, dengan kadar 15%. Seluruh penjelasan dan soal orisinal. Ujian sumber memuat 10 soal; evaluasi tambahan di sini 15 untuk memperkuat beberapa keluarga, termasuk model sudut dan uang hipotetis. 
