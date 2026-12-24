# Bab 0.4 / E1 — Penguasaan aritmetika sebelum aljabar

**Sumber akademik:** R2 Ellis–Burzynski *Elementary Algebra* (2009/PDF 2010), §1.1 hlm. 7 dan S1 hlm. 41–45 (PDF 15,49–53; halaman 46 kosong dan Bab 2 mulai hlm. 47). Bab 1 sumber merupakan tinjauan, tanpa seksi ringkasan/suplementasi/ujian terpisah seperti bab selanjutnya.

Paket ini menambahkan tujuan terukur, ringkasan, latihan dan evaluasi orisinal untuk melengkapi tujuh seksi isi yang telah diaudit pada Bab 0.1–0.3. 108 label jawaban unik dalam S1 dibaca untuk mengenali keluarga keterampilan; soal/jawaban sumber tidak direplikasi.

Kredit bahasa faktor, prima, eksponen, pecahan, desimal dan persen sudah dibentangkan pada Bab 0.1–0.3; H33 menjelaskan suplementasi dan kompetensi.

## 1. Mengapa mengetes aritmetika sebelum aljabar?

Aritmetika berkaitan dengan bilangan dan operasi, aljabar mengangkat pola operasi menjadi bentuk simbolik. Jika kita tidak dapat menjumlah pecahan, kita akan kesulitan membuktikan identitas untuk pecahan berpeubah; jika tidak tahu apa penyebut, kita tidak tahu alasan dilarang membagi nol. Tujuan paket bukan membuat pembaca cepat menghitung tanpa alasan. Tujuannya memastikan setiap langkah dapat dijelaskan, sehingga aljabar berikutnya tidak berdiri di atas hafalan rapuh.

Tinjauan dalam sumber dirancang sebagai jalan cepat bagi pembaca yang sudah memahami aritmetika. Math-Machine memilih mengajarkan alasan dan menyediakan pekerjaan pemulihan. Kamu tidak wajib mengulang semua bab bila tes menunjukkan penguasaan; namun kesalahan sistematis pada domain/pembagian wajib diperbaiki.

| Kelompok kompetensi | Bukti yang dapat diperiksa |
|---|---|
| Faktor, produk, pangkat | Bisa membaca produk dan pengulangan, mendaftar faktor positif secara lengkap |
| Prima, komposit, faktorisasi | Menolak 1 sebagai prima atau komposit; mengurai bilangan dengan prima dan cek produk |
| KPK | Memilih pangkat tertinggi tiap prima, membedakan FPB |
| Pecahan dasar | Menyederhanakan melalui FPB, memperluas ke penyebut/pembilang tertentu |
| Empat operasi pecahan | Penyebut bersama untuk jumlah/selisih, pencoretan faktor untuk kali, invers pembagi nonnol |
| Desimal | Nilai tempat, empat operasi, konversi dan pembulatan |
| Persen | Mengartikan basis per seratus, mengubah pecahan/desimal/persen termasuk >100% dan kecil |

## 2. Ringkasan konsep dengan alasan

Pangkat integer positif $a^n$ berarti hasil kali $n$ faktor $a$. Pada hasil kali $a^2b^3$, dua faktor $a$ dan tiga faktor $b$ berbeda dari $(ab)^3$. Faktor positif $d$ dari integer positif $n$ berarti ada integer positif $k$ dengan $dk=n$; pasangan $d,k$ dapat didaftar berurutan hingga $d\le\sqrt n$ agar tidak terlewat.

Prima adalah integer lebih dari satu dengan tepat dua faktor positif. Bilangan komposit mempunyai lebih dari dua. 1 bukan keduanya. Faktorisasi prima unik hingga urutan. FPB mengambil eksponen minimum masing-masing prima yang dimiliki bersama, KPK maksimum tiap prima. Contoh $72=2^3\cdot3^2$ dan $90=2\cdot3^2\cdot5$. FPB $=2\cdot3^2=18$, KPK $=2^3\cdot3^2\cdot5=360$. Benar karena 360 kelipatan keduanya dan setiap kelipatan bersama harus memiliki setidaknya pangkat itu.

Pecahan $a/b$ memerlukan $b\ne0$. Perluasan $a/b=(ka)/(kb)$ hanya sah bila $k\ne0$. Sederhanakan $\frac{63}{105}$ memakai FPB 21 menjadi 3/5. Untuk memperluas 3/5 ke pembilang 21, kalikan 7, hasil 21/35; ke penyebut 40, kalikan 8, hasil 24/40. Bila target tidak kelipatan dalam integer dan diminta pembilang/penyebut integer, tidak selalu ada perluasan integer.

Untuk penjumlahan, satuan bagian harus sama: $1/6+3/10=5/30+9/30=14/30=7/15$. Untuk perkalian, jumlah bagian berskala: $3/8\cdot10/9=30/72=5/12$. Boleh mencoret faktor nonnol yang sama antara pembilang/penyebut, bukan suku yang hanya terhubung tambah. Untuk pembagian, $3/8\div 5/12=3/8\cdot12/5=9/10$ karena mengalikan dengan invers pembagi mengembalikan produk. Pembagi nol tidak punya invers.

Desimal $3.407=3+4/10+7/1000$. Untuk menjumlah atau mengurangkan desimal, sejajarkan nilai tempat (titik desimal), bukan jumlah digit. Untuk perkalian, gunakan integer dan jumlah digit pecahan yang sesuai: $0.24\cdot1.3=312/1000=0.312$.

Untuk pembagian, kalikan pembilang dan penyebut dengan pangkat sepuluh yang sama agar pembagi integer: $2.34/0.06=234/6=39$. Konversi pecahan ke desimal ialah pembagian; untuk desimal berakhir, ubah ke pecahan integer per pangkat sepuluh.

Pembulatan dinyatakan dengan tanda $\approx$; $2/7\approx0.286$ pada tiga tempat karena digit berikutnya 7.

Persen $p\%=p/100$. Karena ini definisi, $0.00035=0.035\%$, $3.8=380\%$, dan $12.5\%=0.125=1/8$. Nilai persen bergantung basis: 20% dari 30 adalah 6, 20% dari 90 adalah 18. Jika basis ada, hasil bisa ditafsirkan; jika basis berbeda, persentase sama tidak menjamin besaran sama.

## 3. Tiga audit kesalahan umum

**Faktor versus suku.** $\frac{3(2+5)}{3(4+5)}=\frac79$ sah karena faktor 3 nonnol sama. Tetapi $\frac{3+5}{3+7}\ne\frac57$; kiri 8/10=4/5, kanan 5/7. Bukti hanya mencoret faktor dari keseluruhan pembilang/penyebut.

**Desimal dan persen kecil.** Untuk $0.0075\%$, bagi nilai 0.0075 dengan 100: $0.000075$. Sebaliknya untuk $0.0075$ tanpa simbol persen, kali 100 untuk menulis $0.75\%$. Perintah konversi berbeda walau digit sama.

**Pecahan campuran.** $2\frac35$ berarti $2+3/5=13/5$, bukan 2 dikalikan 3/5. Dalam aljabar, $2x$ memang perkalian; bentuk bilangan campuran numerik adalah konvensi khusus. Beralih ke pecahan biasa dahulu sebelum operasi.

## 4. Petunjuk latihan

Setiap blok latihan bersesuaian dengan keluarga keterampilan sumber: representasi pengulangan dan produk, daftar faktor, primalitas, faktorisasi, KPK, penyederhanaan/perluasan pecahan, operasi pecahan termasuk lebih dari dua suku, desimal empat operasi/konversi/pembulatan, dan persen dua arah termasuk nilai ratusan serta pecahan persen.

Gunakan FPB atau faktorisasi prima ketika memberi alasan; hitung secara eksak, lalu tulis desimal pembulatan hanya jika diminta. Ujian di akhir adalah tambahan orisinal, bukan ujian yang diklaim ada pada Bab 1 R2.

## 5. Latihan bertingkat (102 soal)

### Tingkat 1 — Pangkat, faktor dan prima

1. Tulis 3 faktor 3 sebagai pangkat dan hitung.
2. Tulis 4 faktor 4 sebagai pangkat dan hitung.
3. Tulis 5 faktor 5 sebagai pangkat dan hitung.
4. Tulis 6 faktor 6 sebagai pangkat dan hitung.
5. Tulis 3 faktor 7 sebagai pangkat dan hitung.
6. Tulis 4 faktor 8 sebagai pangkat dan hitung.
7. Tulis 5 faktor 9 sebagai pangkat dan hitung.
8. Tulis 6 faktor 10 sebagai pangkat dan hitung.
9. Tulis 3 faktor 11 sebagai pangkat dan hitung.
10. Tulis 4 faktor 12 sebagai pangkat dan hitung.
11. Daftarkan semua faktor positif 18.
12. Daftarkan semua faktor positif 24.
13. Daftarkan semua faktor positif 30.
14. Daftarkan semua faktor positif 36.
15. Daftarkan semua faktor positif 45.
16. Daftarkan semua faktor positif 56.
17. Daftarkan semua faktor positif 66.
18. Daftarkan semua faktor positif 72.
19. Daftarkan semua faktor positif 85.
20. Daftarkan semua faktor positif 99.
21. Klasifikasikan 1: prima, komposit, atau bukan keduanya; jika komposit, beri faktorisasi prima.
22. Klasifikasikan 23: prima, komposit, atau bukan keduanya; jika komposit, beri faktorisasi prima.
23. Klasifikasikan 39: prima, komposit, atau bukan keduanya; jika komposit, beri faktorisasi prima.
24. Klasifikasikan 47: prima, komposit, atau bukan keduanya; jika komposit, beri faktorisasi prima.
25. Klasifikasikan 57: prima, komposit, atau bukan keduanya; jika komposit, beri faktorisasi prima.
26. Klasifikasikan 71: prima, komposit, atau bukan keduanya; jika komposit, beri faktorisasi prima.
27. Klasifikasikan 91: prima, komposit, atau bukan keduanya; jika komposit, beri faktorisasi prima.
28. Klasifikasikan 101: prima, komposit, atau bukan keduanya; jika komposit, beri faktorisasi prima.
29. Klasifikasikan 121: prima, komposit, atau bukan keduanya; jika komposit, beri faktorisasi prima.
30. Klasifikasikan 127: prima, komposit, atau bukan keduanya; jika komposit, beri faktorisasi prima.
31. Klasifikasikan 143: prima, komposit, atau bukan keduanya; jika komposit, beri faktorisasi prima.
32. Klasifikasikan 169: prima, komposit, atau bukan keduanya; jika komposit, beri faktorisasi prima.
### Tingkat 2 — KPK dan kesetaraan pecahan

33. Cari KPK dari 12, 18, 20.
34. Cari KPK dari 17, 25, 23.
35. Cari KPK dari 22, 32, 26.
36. Cari KPK dari 27, 39, 29.
37. Cari KPK dari 32, 46, 32.
38. Cari KPK dari 37, 53, 35.
39. Cari KPK dari 42, 60, 38.
40. Cari KPK dari 47, 67, 41.
41. Cari KPK dari 52, 74, 44.
42. Cari KPK dari 57, 81, 47.
43. Reduksi $\frac{6}{21}$.
44. Reduksi $\frac{12}{32}$.
45. Reduksi $\frac{20}{45}$.
46. Reduksi $\frac{30}{60}$.
47. Reduksi $\frac{42}{77}$.
48. Reduksi $\frac{21}{36}$.
49. Reduksi $\frac{32}{52}$.
50. Reduksi $\frac{45}{70}$.
51. Reduksi $\frac{60}{90}$.
52. Reduksi $\frac{77}{112}$.
53. Perluas $\frac{2}{7}$ ke penyebut 21, lalu ke pembilang 8.
54. Perluas $\frac{3}{8}$ ke penyebut 32, lalu ke pembilang 15.
55. Perluas $\frac{4}{9}$ ke penyebut 45, lalu ke pembilang 24.
56. Perluas $\frac{5}{10}$ ke penyebut 60, lalu ke pembilang 35.
57. Perluas $\frac{6}{11}$ ke penyebut 33, lalu ke pembilang 24.
58. Perluas $\frac{7}{12}$ ke penyebut 48, lalu ke pembilang 35.
59. Perluas $\frac{8}{13}$ ke penyebut 65, lalu ke pembilang 48.
60. Perluas $\frac{9}{14}$ ke penyebut 84, lalu ke pembilang 63.
### Tingkat 3 — Operasi pecahan

61. Hitung $\frac{2}{5}+\frac{1}{3}-\frac12$.
62. Hitung $\frac{3}{6}+\frac{2}{4}-\frac12$.
63. Hitung $\frac{4}{7}+\frac{3}{5}-\frac12$.
64. Hitung $\frac{5}{8}+\frac{4}{6}-\frac12$.
65. Hitung $\frac{6}{9}+\frac{1}{7}-\frac12$.
66. Hitung $\frac{7}{10}+\frac{2}{3}-\frac12$.
67. Hitung $\frac{8}{11}+\frac{3}{4}-\frac12$.
68. Hitung $\frac{9}{12}+\frac{4}{5}-\frac12$.
69. Hitung $\frac{10}{13}+\frac{1}{6}-\frac12$.
70. Hitung $\frac{11}{14}+\frac{2}{7}-\frac12$.
71. Hitung $\frac{2}{6}\cdot\frac{2}{5}\div\frac{1}{3}$.
72. Hitung $\frac{3}{7}\cdot\frac{3}{6}\div\frac{2}{4}$.
73. Hitung $\frac{4}{8}\cdot\frac{4}{7}\div\frac{3}{5}$.
74. Hitung $\frac{5}{9}\cdot\frac{5}{5}\div\frac{4}{6}$.
75. Hitung $\frac{6}{10}\cdot\frac{2}{6}\div\frac{5}{3}$.
76. Hitung $\frac{7}{11}\cdot\frac{3}{7}\div\frac{1}{4}$.
77. Hitung $\frac{8}{12}\cdot\frac{4}{5}\div\frac{2}{5}$.
78. Hitung $\frac{9}{13}\cdot\frac{5}{6}\div\frac{3}{6}$.
### Tingkat 4 — Campuran seluruh keluarga dan desimal/persen

79. Tuliskan $m\cdot m\cdot m\cdot n\cdot n$ dengan pangkat.
80. Uraikan $p^2q^4$ menjadi faktor berulang.
81. Faktorisasi 1210 dan 1764.
82. Cari FPB 180 dan 252.
83. Hitung $2\frac35+1\frac78$.
84. Hitung $4\frac13-2\frac56$.
85. Hitung $5/6+3/4+7/9$.
86. Hitung $3/7\div0$.
87. Hitung $0.607+12.34+1.5$.
88. Hitung $405.02-78.936$.
89. Hitung $0.024\times3.15$.
90. Hitung $0.063/0.007$.
91. Hitung $4.02/5$.
92. Tuliskan $0.00084$ sebagai pecahan paling sederhana.
93. Tuliskan $7.625$ sebagai pecahan biasa dan campuran.
94. Tuliskan $13/24$ sebagai desimal dibulatkan 2 dan 3 tempat.
95. Tuliskan $2/13$ sebagai persen pada dua tempat.
96. Ubah $0.0047$ menjadi persen.
97. Ubah $7.236$ menjadi persen.
98. Ubah $0.0032\%$ menjadi desimal.
99. Ubah $16\frac23\%$ menjadi pecahan biasa.
100. Hitung 125% dari 48.
101. Apakah $5/8$ bisa diperluas ke penyebut 21 dengan pembilang integer?
102. Bandingkan $17/25$ dan $2/3$.

## 6. Pembahasan latihan

1. $3^{3}=27$.
2. $4^{4}=256$.
3. $5^{5}=3125$.
4. $6^{6}=46656$.
5. $7^{3}=343$.
6. $8^{4}=4096$.
7. $9^{5}=59049$.
8. $10^{6}=1000000$.
9. $11^{3}=1331$.
10. $12^{4}=20736$.
11. $1, 2, 3, 6, 9, 18$; diperoleh dari pasangan yang produknya 18.
12. $1, 2, 3, 4, 6, 8, 12, 24$; diperoleh dari pasangan yang produknya 24.
13. $1, 2, 3, 5, 6, 10, 15, 30$; diperoleh dari pasangan yang produknya 30.
14. $1, 2, 3, 4, 6, 9, 12, 18, 36$; diperoleh dari pasangan yang produknya 36.
15. $1, 3, 5, 9, 15, 45$; diperoleh dari pasangan yang produknya 45.
16. $1, 2, 4, 7, 8, 14, 28, 56$; diperoleh dari pasangan yang produknya 56.
17. $1, 2, 3, 6, 11, 22, 33, 66$; diperoleh dari pasangan yang produknya 66.
18. $1, 2, 3, 4, 6, 8, 9, 12, 18, 24, 36, 72$; diperoleh dari pasangan yang produknya 72.
19. $1, 5, 17, 85$; diperoleh dari pasangan yang produknya 85.
20. $1, 3, 9, 11, 33, 99$; diperoleh dari pasangan yang produknya 99.
21. Bukan keduanya; hanya satu faktor positif.
22. Prima, tidak ada faktor prima ≤ akar 23 yang membagi.
23. Komposit: $3\cdot13$.
24. Prima, tidak ada faktor prima ≤ akar 47 yang membagi.
25. Komposit: $3\cdot19$.
26. Prima, tidak ada faktor prima ≤ akar 71 yang membagi.
27. Komposit: $7\cdot13$.
28. Prima, tidak ada faktor prima ≤ akar 101 yang membagi.
29. Komposit: $11^{2}$.
30. Prima, tidak ada faktor prima ≤ akar 127 yang membagi.
31. Komposit: $11\cdot13$.
32. Komposit: $13^{2}$.
33. Faktor: $2^{2}\cdot3$, $2\cdot3^{2}$, $2^{2}\cdot5$. KPK mengambil pangkat maksimum: $2^{2}\cdot3^{2}\cdot5=180$.
34. Faktor: $17$, $5^{2}$, $23$. KPK mengambil pangkat maksimum: $5^{2}\cdot17\cdot23=9775$.
35. Faktor: $2\cdot11$, $2^{5}$, $2\cdot13$. KPK mengambil pangkat maksimum: $2^{5}\cdot11\cdot13=4576$.
36. Faktor: $3^{3}$, $3\cdot13$, $29$. KPK mengambil pangkat maksimum: $3^{3}\cdot13\cdot29=10179$.
37. Faktor: $2^{5}$, $2\cdot23$, $2^{5}$. KPK mengambil pangkat maksimum: $2^{5}\cdot23=736$.
38. Faktor: $37$, $53$, $5\cdot7$. KPK mengambil pangkat maksimum: $5\cdot7\cdot37\cdot53=68635$.
39. Faktor: $2\cdot3\cdot7$, $2^{2}\cdot3\cdot5$, $2\cdot19$. KPK mengambil pangkat maksimum: $2^{2}\cdot3\cdot5\cdot7\cdot19=7980$.
40. Faktor: $47$, $67$, $41$. KPK mengambil pangkat maksimum: $41\cdot47\cdot67=129109$.
41. Faktor: $2^{2}\cdot13$, $2\cdot37$, $2^{2}\cdot11$. KPK mengambil pangkat maksimum: $2^{2}\cdot11\cdot13\cdot37=21164$.
42. Faktor: $3\cdot19$, $3^{4}$, $47$. KPK mengambil pangkat maksimum: $3^{4}\cdot19\cdot47=72333$.
43. FPB 3, hasil $\frac{2}{7}$.
44. FPB 4, hasil $\frac{3}{8}$.
45. FPB 5, hasil $\frac{4}{9}$.
46. FPB 30, hasil $\frac{1}{2}$.
47. FPB 7, hasil $\frac{6}{11}$.
48. FPB 3, hasil $\frac{7}{12}$.
49. FPB 4, hasil $\frac{8}{13}$.
50. FPB 5, hasil $\frac{9}{14}$.
51. FPB 30, hasil $\frac{2}{3}$.
52. FPB 7, hasil $\frac{11}{16}$.
53. Kalikan 3: $\frac{6}{21}$; kalikan 4: $\frac{8}{28}$.
54. Kalikan 4: $\frac{12}{32}$; kalikan 5: $\frac{15}{40}$.
55. Kalikan 5: $\frac{20}{45}$; kalikan 6: $\frac{24}{54}$.
56. Kalikan 6: $\frac{30}{60}$; kalikan 7: $\frac{35}{70}$.
57. Kalikan 3: $\frac{18}{33}$; kalikan 4: $\frac{24}{44}$.
58. Kalikan 4: $\frac{28}{48}$; kalikan 5: $\frac{35}{60}$.
59. Kalikan 5: $\frac{40}{65}$; kalikan 6: $\frac{48}{78}$.
60. Kalikan 6: $\frac{54}{84}$; kalikan 7: $\frac{63}{98}$.
61. Penyebut bersama $30$; hasil $\frac{7}{30}$.
62. Penyebut bersama $48$; hasil $\frac{1}{2}$.
63. Penyebut bersama $70$; hasil $\frac{47}{70}$.
64. Penyebut bersama $96$; hasil $\frac{19}{24}$.
65. Penyebut bersama $126$; hasil $\frac{13}{42}$.
66. Penyebut bersama $60$; hasil $\frac{13}{15}$.
67. Penyebut bersama $88$; hasil $\frac{43}{44}$.
68. Penyebut bersama $120$; hasil $\frac{21}{20}$.
69. Penyebut bersama $156$; hasil $\frac{17}{39}$.
70. Penyebut bersama $196$; hasil $\frac{4}{7}$.
71. Pembagi nonnol, balik menjadi $\frac{3}{1}$. Hasil $\frac{2}{5}$.
72. Pembagi nonnol, balik menjadi $\frac{4}{2}$. Hasil $\frac{3}{7}$.
73. Pembagi nonnol, balik menjadi $\frac{5}{3}$. Hasil $\frac{10}{21}$.
74. Pembagi nonnol, balik menjadi $\frac{6}{4}$. Hasil $\frac{5}{6}$.
75. Pembagi nonnol, balik menjadi $\frac{3}{5}$. Hasil $\frac{3}{25}$.
76. Pembagi nonnol, balik menjadi $\frac{4}{1}$. Hasil $\frac{12}{11}$.
77. Pembagi nonnol, balik menjadi $\frac{5}{2}$. Hasil $\frac{4}{3}$.
78. Pembagi nonnol, balik menjadi $\frac{6}{3}$. Hasil $\frac{15}{13}$.
79. $m^3n^2$.
80. $p\cdot p\cdot q\cdot q\cdot q\cdot q$.
81. $1210=2\cdot5\cdot11^2$; $1764=2^2\cdot3^2\cdot7^2$.
82. $180=2^2\cdot3^2\cdot5$, $252=2^2\cdot3^2\cdot7$, FPB 36.
83. $13/5+15/8=179/40=4\frac{19}{40}$.
84. $13/3-17/6=9/6=3/2$.
85. Penyebut 36, $30/36+27/36+28/36=85/36$.
86. Tidak terdefinisi, pembagi nol.
87. $14.447$ (sejajarkan titik).
88. $326.084$.
89. $0.0756$.
90. $9$ (kali pembilang dan penyebut 1000).
91. $0.804$.
92. $84/100000=21/25000$.
93. $61/8=7\frac58$.
94. $0.54$ dan $0.542$, karena $13/24=0.54166\ldots$.
95. $200/13\%\approx15.38\%$.
96. $0.47\%$.
97. $723.6\%$.
98. $0.000032$.
99. $\frac{50}{3}/100=1/6$.
100. $1.25(48)=60$.
101. Tidak, $5/8$ sudah tereduksi dan denominator senilai integer harus kelipatan 8.
102. $17\cdot3=51>50=2\cdot25$, jadi $17/25>2/3$.

## 7. Evaluasi penguasaan (20 soal)

Target minimal 16/20 dan mampu menjelaskan perbedaan faktor/suku, larangan pembagian nol, serta makna persen. Gunakan kertas, kalkulator hanya untuk cek. Tidak perlu mengejar waktu bila kamu masih membangun pemahaman.

1. Tulis 6 faktor 4 sebagai pangkat dan evaluasi.
2. Daftarkan seluruh faktor positif 42.
3. Klasifikasikan 97 dan 100.
4. Faktorisasi 1386.
5. KPK 24,36,50.
6. Reduksi $84/126$.
7. Perluas $7/9$ ke penyebut 63.
8. Hitung $7/12+5/18$.
9. Hitung $9/10-7/15$.
10. Hitung $6/11\cdot22/9\cdot3/7$.
11. Hitung $8/15\div4/25$.
12. Hitung $1/4+2/5-1/6$.
13. Hitung $2.017+0.348$.
14. Hitung $12.4-7.635$.
15. Hitung $0.045\cdot2.6$.
16. Hitung $8.16/0.12$.
17. Ubah $0.0096$ ke pecahan sederhana.
18. Tulis $7/12$ sebagai desimal 3 tempat.
19. Tulis $2.0625$ sebagai persen.
20. Ubah $0.008\%$ ke desimal.

## 8. Pembahasan evaluasi (buka sesudah selesai)

1. $4^6=4096$.
2. 1, 2, 3, 6, 7, 14, 21, 42.
3. 97 prima (tidak dibagi 2,3,5,7); 100 komposit.
4. $2\cdot3^2\cdot7\cdot11$.
5. $2^3\cdot3^2\cdot5^2=1800$.
6. $2/3$ (FPB 42).
7. $49/63$.
8. $31/36$.
9. $13/30$.
10. $4/7$.
11. $10/3$.
12. $29/60$.
13. $2.365$.
14. $4.765$.
15. $0.117$.
16. $68$.
17. $6/625$.
18. $0.583$ (pembulatan).
19. $206.25\%$.
20. $0.00008$.

## 9. Remediasi dan audit

- Butir 1–5: kembali 0.2, makna pangkat, kelengkapan faktor, faktorisasi, KPK.
- Butir 6–12: kembali 0.3, pecahan senilai, operasi dengan penyebut sama, invers dan domain.
- Butir 13–18: kembali 0.3, nilai tempat desimal, konversi dan pembulatan.
- Butir 19–20: kembali 0.3, definisi per seratus, arah konversi.

Paket orisinal berisi 102 latihan, 20 evaluasi, 122 pembahasan; 128 pemeriksaan eksak dengan Fraction/Decimal, faktorisasi, pembagi, primalitas dan KPK independen. Soal representasi simbol, kesalahan konseptual dan domain ditinjau manual. Kelengkapan paket adalah cakupan isi, bukan bukti bahwa seorang pembaca sudah lulus.
