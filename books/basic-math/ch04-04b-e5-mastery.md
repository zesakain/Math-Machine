# Bab 4.4 B — Paket E5: persamaan, pertidaksamaan dan model linear

Paket ini melengkapi Bab 1.3 A–B, 2.2 A–B dan 4.4 A. Ini bukan bab pengganti; ia menguji metode yang telah dipelajari dengan keluarga soal baru.

## 1. Tujuh sasaran yang harus dapat ditunjukkan

| Sumber | Bukti penguasaan |
|---|---|
| 5.2 | Klasifikasi persamaan (identitas, kontradiksi, bersyarat), himpunan solusi, ekuivalensi tambah/kurang, literal |
| 5.3 | Hukum perkalian/pembagian oleh nonnol, memecahkan bentuk $ax=b$ dan $x/a=b$ |
| 5.4 | Menggabungkan operasi, distribusi, kedua ruas, pecahan, peubah hilang |
| 5.5 | Menerjemahkan kalimat ke ekspresi/persamaan, memperhatikan urutan operasi dan domain |
| 5.6 | Lima langkah model, satuan, interpretasi dan cek kelayakan |
| 5.7 | Pertidaksamaan tunggal dan majemuk, tanda negatif, garis bilangan |
| 5.8 | Pasangan solusi dua peubah, urutan, substitusi dan parameter |

Judul tujuan §5.8 sumber menyebut pertidaksamaan dua peubah, namun isi dan dua sasaran di bawahnya jelas persamaan dua peubah. Paket ini mengikuti isi sebenarnya, bukan salah ketik label.

## 2. Ringkasan hubungan dengan syarat

Identitas berlaku untuk semua anggota **domain asli**, kontradiksi tidak berlaku untuk satupun, dan persamaan bersyarat berlaku untuk sebagian. Jika transformasi membuat peubah hilang dan menghasilkan $0=0$, solusi seluruh domain; jika menjadi $0=c$ dengan $c\ne0$, tidak ada. Dua persamaan ekuivalen terhadap domain bila mempunyai persis himpunan solusi sama.

Tambah atau kurangi besaran yang terdefinisi pada kedua ruas mempertahankan kesamaan. Kali atau bagi oleh bilangan nonnol juga. Kalikan nol membuat semua sisi menjadi nol dan dapat menambah solusi palsu. Dalam formula literal, faktor parameter nonnol tidak boleh diasumsikan tanpa alasan konteks. Misal $AB=C$, target $A$; jika $B\ne0,A=C/B$; jika $B=0,C=0$, semua $A$; selainnya tidak ada. 

Untuk $ax+b=cx+d$ bentukkan $(a-c)x=d-b$. Jika $a-c\ne0$, $x=(d-b)/(a-c)$; jika $a=c,b=d$, semua domain; jika $a=c,b\ne d$, kosong. Distribusi dan penyamaan denominator membantu, tetapi jangan mencoret suku yang bukan faktor.

Kalimat verbal harus menjaga struktur. „Tiga kurang dari dua kali $n$” berarti $2n-3$, bukan $3-2n$. „Kurangi $n$ dari dua kali $m$” berarti $2m-n$. Kalimat panjang dapat menghasilkan bukan persamaan linear: $x(x+7)=12$ adalah kuadrat. Bila meminta translasi saja, tidak perlu menyelesaikan persamaan, tetapi domain relevan tetap disebut.

Lima langkah model: pilih peubah; tulis relasi; selesaikan; cek aljabar serta kelayakan; simpulkan dengan satuan. Harga sebelumnya, persen, panjang, integer berurutan dan target pekerjaan memerlukan pilihan basis yang benar.

Pertidaksamaan: menambah kedua ruas besaran sama mempertahankan urutan. Mengalikan faktor positif mempertahankan; faktor negatif membalik; faktor nol tidak setara. Untuk $a<x<b$, kedua kondisi harus benar (irisan); jika dua syarat bertentangan, himpunan kosong. Titik ujung tidak termasuk untuk $<$ atau $>$; termasuk untuk $\le,\ge$. Untuk domain integer, ambil hanya integer dalam solusi real. 

Pasangan solusi dua peubah diperlukan untuk memeriksa hubungan dua kuantitas. Dalam konvensi $(x,y)$, koordinat pertama selalu $x$ meski $y$ dipilih sebagai masukan. Relasi $Ax+By=C$ dengan $A,B$ tidak keduanya nol memiliki tak hingga pasangan real; kasus $A=B=0$ menjadi identitas atau kontradiksi.

## 3. Isolasi formula dan simbol arbitrer

- Bunga sederhana model $I=Prt$ untuk $t$: $t=I/(Pr)$ jika $Pr\ne0$, dan cabang nol seperti di atas. Bila $I=240,P=2000,r=0.06$ per tahun, $t=2$ tahun. Ini model aritmetika, bukan penawaran produk finansial.
- Luas $A=lw$ untuk $w$, $l\ne0$: $w=A/l$; $l=0$ harus dipisahkan. Jika $A=35,l=7$, $w=5$ (unit panjang).
- Momentum model $p=mv$ untuk $m$, $v\ne0$: $m=p/v$; jika $v=0$, $p=0$ untuk semua massa. Contoh $p=68,v=8$ memberi 8.5 pada satuan konsisten.
- Laba $P=R-C$ untuk penerimaan $R$: $R=P+C$; jika $P=250,C=470$, $R=720$.
- Model gas ideal $p=nRT/V$, $V\ne0$. Untuk $n$, jika $RT\ne0$, $n=pV/(RT)$; bila $RT=0$, setiap $n$ hanya jika $p=0$. Target $T$ serupa dengan faktor $nR$.
- $y=7x-4$ untuk $x$: $(y+4)/7$; $3y+6x=9$ untuk $y$: $-2x+3$.
- $k=(6m-5)/4$ untuk $m$: $(4k+5)/6$.
- $t=(8a-5b)/(3c)$ untuk $b$: $b=(8a-3ct)/5$, $c\ne0$. Pada sumber 5.477, kunci visual memiliki tanda negatif **di luar** pecahan; ekstraksi teks dapat menyamarkan penempatan. Uji dengan substitusi, jangan menebak tanda dari OCR.
- $(\Diamond+\alpha)/\beta=\gamma$ untuk $\Diamond$: $\Diamond=\beta\gamma-\alpha$, $\beta\ne0$. Bentuk simbol bukan angka khusus, dan pembagi nonnol wajib. Sumber 5.544 menggunakan simbol geometris yang tidak muncul di ekstraksi teks; visual mengonfirmasi bentuk formula penuh.

## 4. Bahasa yang ambigu dan kelas bilangan

Perkataan „bilangan dikali empat plus tujuh” dapat ditafsirkan $4x+7$ (kalikan empat lalu tambah tujuh) atau $x(4+7)$ (kalikan jumlah empat dan tujuh). Sumber 5.479 memilih yang kedua sesuai pungtuasinya. Dalam komunikasi matematika, nyatakan operasi secara eksplisit atau gunakan tanda kurung. Soal di sini membedakan kedua versi.

„Bilangan ditambah ke dirinya lima kali” dapat dibaca enam salinan jika mulai dengan satu bilangan lalu menambah lima lagi, atau lima salinan jika yang dimaksud jumlah lima salinan. Sebutkan dengan jelas jumlah salinan. „Sembilan kurang dari bilangan” dan „bilangan kurang sembilan” dapat mempunyai urutan berbeda dalam bahasa umum; dalam buku gunakan frasa yang tidak ambigu.

Tiga integer ganjil berurutan $n,n+2,n+4$ mempunyai jumlah ganjil (ganjil + ganjil + ganjil). Maka target jumlah genap mustahil bahkan sebelum menyelesaikan persamaan. Contoh jumlah 40 memberi $3n+6=40$, $n=34/3$ bukan integer; tidak ada solusi. Ini tipe ujian sumber 5.555 dan bukan sekadar kesalahan pembulatan.

Bentuk sumber 5.532 mengandung kuadrat pada salah satu peubah, tetapi peubah itu diberikan. Misal $-a(a+2)=3b-1$, diberi $a=-3$. Substitusi kiri $-(-3)(-1)=-3$, sehingga $3b-1=-3$, $b=-2/3$. Pasangan $(a,b)=(-3,-2/3)$. Persamaan asal tidak linear dalam dua peubah secara global, tetapi setelah menetapkan $a$, persamaan menjadi linear dalam $b$. 

Kredit: R2 Ellis–Burzynski §5.1 hlm. 277, §5.9 hlm. 328–329, §5.10 hlm. 330–335, §5.11 hlm. 335–337, S5 hlm. 338–351 (352 kosong dari materi). Seluruh 110 butir suplementasi dalam lima kelompok (55 persamaan/formula,15 translasi,10 model,20 pertidaksamaan,10 pasangan),25 butir ujian; 332 label jawaban S5 termasuk simbol grafis dan 55 suplementasi/seluruh 25 ujian diaudit. Soal di bawah orisinal.

## 5. Latihan tambahan (134 soal)

1–56 persamaan satu peubah dan transformasi, termasuk peubah hilang; 57–84 pertidaksamaan; 85–96 pasangan dua peubah; 97–106 formula literal; 107–122 penerjemahan; 123–132 model; 133–134 pertidaksamaan verbal dan hubungan nonlinear dengan satu nilai ditentukan. Selesaikan hanya bila instruksi meminta; ketika translasi, pertahankan struktur, tanda dan domain. Tulis alasan serta cek jawaban.

1. $- 2 x=6$.

2. $\frac{x}{3} - 2=- \frac{23}{9}$.

3. $20 - 4 x=24$.

4. $x - 4=-7$.

5. $- 4 x - 3=- 6 x - 5$.

6. $11 x - 4=11 x - 4$.

7. $x - 1=-1$.

8. $9 x=9$.

9. $- x - 1=-2$.

10. $2 x + 4=6$.

11. $3 - \frac{3 x}{5}=\frac{12}{5}$.

12. $6 x + 4=4 x + 14$.

13. $10 - 13 x=11 - 13 x$.

14. $x + 6=\frac{11}{3}$.

15. $- 7 x=\frac{21}{2}$.

16. $\frac{x}{8} + 1=\frac{3}{8}$.

17. $72 - 9 x=90$.

18. $\frac{x}{5} - 7=- \frac{36}{5}$.

19. $-6=- 2 x - 7$.

20. $3 x - 10=3 x - 10$.

21. $x - 4=-4$.

22. $5 x=\frac{5}{3}$.

23. $\frac{1}{3} - \frac{x}{6}=\frac{1}{4}$.

24. $7 x - 7=14$.

25. $- \frac{8 x}{5}=- \frac{16}{5}$.

26. $11 x + 1=9 x + \frac{13}{3}$.

27. $4 - 5 x=5 - 5 x$.

28. $x + 3=-4$.

29. $- 3 x=9$.

30. $\frac{x}{4} + \frac{5}{4}=\frac{5}{6}$.

31. $- 5 x - 30=-25$.

32. $\frac{6 x}{5} + 7=\frac{17}{5}$.

33. $8 - 5 x=6 - 7 x$.

34. $13 x - 16=13 x - 16$.

35. $x - 7=-7$.

36. $x=1$.

37. $\frac{5}{2} - \frac{x}{2}=2$.

38. $3 x - 12=-9$.

39. $- \frac{4 x}{5} - 3=- \frac{19}{5}$.

40. $7 x - 2=5 x + 8$.

41. $- 15 x - 2=- 15 x - 1$.

42. $x=- \frac{7}{3}$.

43. $- 8 x=12$.

44. $\frac{x}{9} + \frac{2}{9}=- \frac{1}{3}$.

45. $- x - 3=-1$.

46. $\frac{2 x}{5} + 4=\frac{18}{5}$.

47. $5 - x=4 - 3 x$.

48. $5 x + 12=5 x + 12$.

49. $x + 7=7$.

50. $6 x=2$.

51. $\frac{8}{7} - \frac{x}{7}=\frac{15}{14}$.

52. $8 x - 56=-32$.

53. $- \frac{9 x}{5} - 6=- \frac{48}{5}$.

54. $3 x - 5=x - \frac{5}{3}$.

55. $- 7 x - 8=- 7 x - 7$.

56. $x - 3=-10$.

57. $8 - 2 x<3 x - 3$.

58. $3 x - 3\ge-2$.

59. $- x - \frac{1}{2}\le-1$.

60. $5 x - 5>3 x$.

61. $- 6 x<1$.

62. $\frac{7 x}{3} + \frac{1}{3}\ge2$.

63. $- 8 x - 16\le3 x + 3$.

64. $x + 3>4$.

65. $2 - x<-4$.

66. $3 x + 15\ge3 x - 3$.

67. $- 4 x - 5\le-2$.

68. $5 x - 4>-1$.

69. $18 - 6 x<3 x$.

70. $7 x - 2\ge1$.

71. $- 2 x - \frac{1}{4}\le2$.

72. $x>3 x + 3$.

73. $1 - 2 x<4$.

74. $x + \frac{2}{3}\ge-4$.

75. $- 4 x - 12\le3 x - 3$.

76. $5 x + 4>-2$.

77. $\frac{5}{2} - 3 x<-1$.

78. $7 x - 35\ge3 x$.

79. $- 8 x - 4\le1$.

80. $x - 3>2$.

81. $4 - 2 x<3 x + 3$.

82. $3 x - 1\ge4$.

83. $- x\le-4$.

84. $5 x + 5>3 x - 3$.

85. $- 2 x + 3 y=-5$, jika $x=- \frac{3}{2}$.

86. $3 x + 4 y=-4$, jika $y=- \frac{2}{3}$.

87. $- 4 x + 5 y=-3$, jika $x=- \frac{1}{4}$.

88. $5 x + 6 y=-2$, jika $y=0$.

89. $- 6 x + 2 y=-1$, jika $x=\frac{1}{2}$.

90. $7 x + 3 y=0$, jika $y=\frac{2}{3}$.

91. $- x + 4 y=1$, jika $x=\frac{3}{4}$.

92. $2 x + 5 y=2$, jika $y=4$.

93. $- 3 x + 6 y=3$, jika $x=\frac{5}{2}$.

94. $4 x + 2 y=4$, jika $y=2$.

95. $- 5 x + 3 y=5$, jika $x=\frac{7}{4}$.

96. $6 x + 4 y=6$, jika $y=8$.

97. Isolasi $t$ dari $J=Prt$, kemudian $J=420,P=3500,r=0.04$.

98. Isolasi $w$ dari $A=lw$, lalu $A=48,l=8$.

99. Isolasi $m$ dari $p=mv$, lalu $p=195,v=15$.

100. Isolasi $R$ dari $P=R-C$, lalu $P=180,C=490$.

101. Isolasi $n$ dari $p=nRT/V$.

102. Isolasi $x$ dari $y=9x-7$.

103. Isolasi $y$ dari $5y-8x=20$.

104. Isolasi $y$ dari $7y+3x-12=0$.

105. Isolasi $m$ dari $k=(3m+8)/5$.

106. Isolasi $b$ dari $z=(9a-2b)/(4c)$.

107. Terjemahkan bilangan dikurangi sebelas.

108. Terjemahkan satu bilangan dikali jumlah 3 dan 9.

109. Terjemahkan satu bilangan dikali 3, kemudian ditambah 9.

110. Terjemahkan negatif 14 dikurangi suatu bilangan.

111. Terjemahkan tiga per tujuh bilangan dikurangi enam.

112. Terjemahkan seperenam bilangan ditambah tiga per delapan bilangan yang sama.

113. Terjemahkan empat kali bilangan sama dengan 37.

114. Terjemahkan tiga kali bilangan ditambah 8 sama dengan bilangan ditambah 52.

115. Terjemahkan lima kali bilangan dikurangi 6, hasilnya dibagi 9, sama dengan 12 lebih dari bilangan.

116. Terjemahkan jumlah tujuh salinan suatu bilangan, dikali 3, sama dengan 13.

117. Terjemahkan bilangan dikali sembilan lebih dari dirinya, sama dengan 7.

118. Terjemahkan bilangan dikurangi 4, dibagi 3 lebih dari bilangan, hasilnya 2 kurang dari bilangan.

119. Terjemahkan bilangan dibagi tiga kali dirinya, ditambah tujuh kali bilangan, hasil −2.

120. Terjemahkan bilangan dikurangi 8, dibagi 18, lalu hasilnya dikurangi 4 menjadi −3.

121. Terjemahkan dua kurang dari bilangan dibagi empat kali bilangan, hasil pangkat tiga bilangan.

122. Terjemahkan tujuh kurang dari bilangan dikali bilangan dikurangi tujuh, hasil kuadrat lima kali bilangan.

123. Harga kini 135, naik 17 dari tahun sebelumnya.

124. Keliling persegi 68 cm. Panjang sisi?

125. 12% dari suatu bilangan adalah 54.

126. Dua integer berurutan berjumlah 81.

127. Empat integer ganjil berurutan berjumlah 80.

128. Jika bilangan dikurangi 18 kemudian dikali 3 menghasilkan 39.

129. 25% lebih dari besaran awal adalah 90.

130. Target data 144 entri, sudah 5/8. Berapa terkumpul?

131. Enam entri kurang dari 7/9 target 144.

132. Lampu rata-rata diklaim 150 jam lebih lama dari empat kali lampu lain, teruji 4950 jam. Waktu lampu lain?

133. Tujuh dikurangi hasil kali −3 dan bilangan kurang dari −2? Tulis bentuk lalu selesaikan.

134. Jika $a=-4$, cari pasangan dari $-a(a+2)=5b+2$.

## 6. Pembahasan latihan tambahan

1. Gabungkan ruas: $- 2 x - 6=0$. Himpunan solusi $\left\{-3\right\}$.

2. Gabungkan ruas: $\frac{x}{3} + \frac{5}{9}=0$. Himpunan solusi $\left\{- \frac{5}{3}\right\}$.

3. Gabungkan ruas: $- 4 x - 4=0$. Himpunan solusi $\left\{-1\right\}$.

4. Gabungkan ruas: $x + 3=0$. Himpunan solusi $\left\{-3\right\}$.

5. Gabungkan ruas: $2 x + 2=0$. Himpunan solusi $\left\{-1\right\}$.

6. Gabungkan ruas: $0=0$. Himpunan solusi $\mathbb{R}$.

7. Gabungkan ruas: $x=0$. Himpunan solusi $\left\{0\right\}$.

8. Gabungkan ruas: $9 x - 9=0$. Himpunan solusi $\left\{1\right\}$.

9. Gabungkan ruas: $1 - x=0$. Himpunan solusi $\left\{1\right\}$.

10. Gabungkan ruas: $2 x - 2=0$. Himpunan solusi $\left\{1\right\}$.

11. Gabungkan ruas: $\frac{3}{5} - \frac{3 x}{5}=0$. Himpunan solusi $\left\{1\right\}$.

12. Gabungkan ruas: $2 x - 10=0$. Himpunan solusi $\left\{5\right\}$.

13. Gabungkan ruas: $-1=0$. Himpunan solusi $\emptyset$.

14. Gabungkan ruas: $x + \frac{7}{3}=0$. Himpunan solusi $\left\{- \frac{7}{3}\right\}$.

15. Gabungkan ruas: $- 7 x - \frac{21}{2}=0$. Himpunan solusi $\left\{- \frac{3}{2}\right\}$.

16. Gabungkan ruas: $\frac{x}{8} + \frac{5}{8}=0$. Himpunan solusi $\left\{-5\right\}$.

17. Gabungkan ruas: $- 9 x - 18=0$. Himpunan solusi $\left\{-2\right\}$.

18. Gabungkan ruas: $\frac{x}{5} + \frac{1}{5}=0$. Himpunan solusi $\left\{-1\right\}$.

19. Gabungkan ruas: $2 x + 1=0$. Himpunan solusi $\left\{- \frac{1}{2}\right\}$.

20. Gabungkan ruas: $0=0$. Himpunan solusi $\mathbb{R}$.

21. Gabungkan ruas: $x=0$. Himpunan solusi $\left\{0\right\}$.

22. Gabungkan ruas: $5 x - \frac{5}{3}=0$. Himpunan solusi $\left\{\frac{1}{3}\right\}$.

23. Gabungkan ruas: $\frac{1}{12} - \frac{x}{6}=0$. Himpunan solusi $\left\{\frac{1}{2}\right\}$.

24. Gabungkan ruas: $7 x - 21=0$. Himpunan solusi $\left\{3\right\}$.

25. Gabungkan ruas: $\frac{16}{5} - \frac{8 x}{5}=0$. Himpunan solusi $\left\{2\right\}$.

26. Gabungkan ruas: $2 x - \frac{10}{3}=0$. Himpunan solusi $\left\{\frac{5}{3}\right\}$.

27. Gabungkan ruas: $-1=0$. Himpunan solusi $\emptyset$.

28. Gabungkan ruas: $x + 7=0$. Himpunan solusi $\left\{-7\right\}$.

29. Gabungkan ruas: $- 3 x - 9=0$. Himpunan solusi $\left\{-3\right\}$.

30. Gabungkan ruas: $\frac{x}{4} + \frac{5}{12}=0$. Himpunan solusi $\left\{- \frac{5}{3}\right\}$.

31. Gabungkan ruas: $- 5 x - 5=0$. Himpunan solusi $\left\{-1\right\}$.

32. Gabungkan ruas: $\frac{6 x}{5} + \frac{18}{5}=0$. Himpunan solusi $\left\{-3\right\}$.

33. Gabungkan ruas: $2 x + 2=0$. Himpunan solusi $\left\{-1\right\}$.

34. Gabungkan ruas: $0=0$. Himpunan solusi $\mathbb{R}$.

35. Gabungkan ruas: $x=0$. Himpunan solusi $\left\{0\right\}$.

36. Gabungkan ruas: $x - 1=0$. Himpunan solusi $\left\{1\right\}$.

37. Gabungkan ruas: $\frac{1}{2} - \frac{x}{2}=0$. Himpunan solusi $\left\{1\right\}$.

38. Gabungkan ruas: $3 x - 3=0$. Himpunan solusi $\left\{1\right\}$.

39. Gabungkan ruas: $\frac{4}{5} - \frac{4 x}{5}=0$. Himpunan solusi $\left\{1\right\}$.

40. Gabungkan ruas: $2 x - 10=0$. Himpunan solusi $\left\{5\right\}$.

41. Gabungkan ruas: $-1=0$. Himpunan solusi $\emptyset$.

42. Gabungkan ruas: $x + \frac{7}{3}=0$. Himpunan solusi $\left\{- \frac{7}{3}\right\}$.

43. Gabungkan ruas: $- 8 x - 12=0$. Himpunan solusi $\left\{- \frac{3}{2}\right\}$.

44. Gabungkan ruas: $\frac{x}{9} + \frac{5}{9}=0$. Himpunan solusi $\left\{-5\right\}$.

45. Gabungkan ruas: $- x - 2=0$. Himpunan solusi $\left\{-2\right\}$.

46. Gabungkan ruas: $\frac{2 x}{5} + \frac{2}{5}=0$. Himpunan solusi $\left\{-1\right\}$.

47. Gabungkan ruas: $2 x + 1=0$. Himpunan solusi $\left\{- \frac{1}{2}\right\}$.

48. Gabungkan ruas: $0=0$. Himpunan solusi $\mathbb{R}$.

49. Gabungkan ruas: $x=0$. Himpunan solusi $\left\{0\right\}$.

50. Gabungkan ruas: $6 x - 2=0$. Himpunan solusi $\left\{\frac{1}{3}\right\}$.

51. Gabungkan ruas: $\frac{1}{14} - \frac{x}{7}=0$. Himpunan solusi $\left\{\frac{1}{2}\right\}$.

52. Gabungkan ruas: $8 x - 24=0$. Himpunan solusi $\left\{3\right\}$.

53. Gabungkan ruas: $\frac{18}{5} - \frac{9 x}{5}=0$. Himpunan solusi $\left\{2\right\}$.

54. Gabungkan ruas: $2 x - \frac{10}{3}=0$. Himpunan solusi $\left\{\frac{5}{3}\right\}$.

55. Gabungkan ruas: $-1=0$. Himpunan solusi $\emptyset$.

56. Gabungkan ruas: $x + 7=0$. Himpunan solusi $\left\{-7\right\}$.

57. Gabungkan: $11 - 5 x<0$. Solusi $\left(\frac{11}{5}, \infty\right)$. Titik ujung sesuai tanda ketat/tidak ketat.

58. Gabungkan: $3 x - 1\ge0$. Solusi $\left[\frac{1}{3}, \infty\right)$. Titik ujung sesuai tanda ketat/tidak ketat.

59. Gabungkan: $\frac{1}{2} - x\le0$. Solusi $\left[\frac{1}{2}, \infty\right)$. Titik ujung sesuai tanda ketat/tidak ketat.

60. Gabungkan: $2 x - 5>0$. Solusi $\left(\frac{5}{2}, \infty\right)$. Titik ujung sesuai tanda ketat/tidak ketat.

61. Gabungkan: $- 6 x - 1<0$. Solusi $\left(- \frac{1}{6}, \infty\right)$. Titik ujung sesuai tanda ketat/tidak ketat.

62. Gabungkan: $\frac{7 x}{3} - \frac{5}{3}\ge0$. Solusi $\left[\frac{5}{7}, \infty\right)$. Titik ujung sesuai tanda ketat/tidak ketat.

63. Gabungkan: $- 11 x - 19\le0$. Solusi $\left[- \frac{19}{11}, \infty\right)$. Titik ujung sesuai tanda ketat/tidak ketat.

64. Gabungkan: $x - 1>0$. Solusi $\left(1, \infty\right)$. Titik ujung sesuai tanda ketat/tidak ketat.

65. Gabungkan: $6 - x<0$. Solusi $\left(6, \infty\right)$. Titik ujung sesuai tanda ketat/tidak ketat.

66. Gabungkan: $18\ge0$. Solusi $\mathbb{R}$. Titik ujung sesuai tanda ketat/tidak ketat.

67. Gabungkan: $- 4 x - 3\le0$. Solusi $\left[- \frac{3}{4}, \infty\right)$. Titik ujung sesuai tanda ketat/tidak ketat.

68. Gabungkan: $5 x - 3>0$. Solusi $\left(\frac{3}{5}, \infty\right)$. Titik ujung sesuai tanda ketat/tidak ketat.

69. Gabungkan: $18 - 9 x<0$. Solusi $\left(2, \infty\right)$. Titik ujung sesuai tanda ketat/tidak ketat.

70. Gabungkan: $7 x - 3\ge0$. Solusi $\left[\frac{3}{7}, \infty\right)$. Titik ujung sesuai tanda ketat/tidak ketat.

71. Gabungkan: $- 2 x - \frac{9}{4}\le0$. Solusi $\left[- \frac{9}{8}, \infty\right)$. Titik ujung sesuai tanda ketat/tidak ketat.

72. Gabungkan: $- 2 x - 3>0$. Solusi $\left(-\infty, - \frac{3}{2}\right)$. Titik ujung sesuai tanda ketat/tidak ketat.

73. Gabungkan: $- 2 x - 3<0$. Solusi $\left(- \frac{3}{2}, \infty\right)$. Titik ujung sesuai tanda ketat/tidak ketat.

74. Gabungkan: $x + \frac{14}{3}\ge0$. Solusi $\left[- \frac{14}{3}, \infty\right)$. Titik ujung sesuai tanda ketat/tidak ketat.

75. Gabungkan: $- 7 x - 9\le0$. Solusi $\left[- \frac{9}{7}, \infty\right)$. Titik ujung sesuai tanda ketat/tidak ketat.

76. Gabungkan: $5 x + 6>0$. Solusi $\left(- \frac{6}{5}, \infty\right)$. Titik ujung sesuai tanda ketat/tidak ketat.

77. Gabungkan: $\frac{7}{2} - 3 x<0$. Solusi $\left(\frac{7}{6}, \infty\right)$. Titik ujung sesuai tanda ketat/tidak ketat.

78. Gabungkan: $4 x - 35\ge0$. Solusi $\left[\frac{35}{4}, \infty\right)$. Titik ujung sesuai tanda ketat/tidak ketat.

79. Gabungkan: $- 8 x - 5\le0$. Solusi $\left[- \frac{5}{8}, \infty\right)$. Titik ujung sesuai tanda ketat/tidak ketat.

80. Gabungkan: $x - 5>0$. Solusi $\left(5, \infty\right)$. Titik ujung sesuai tanda ketat/tidak ketat.

81. Gabungkan: $1 - 5 x<0$. Solusi $\left(\frac{1}{5}, \infty\right)$. Titik ujung sesuai tanda ketat/tidak ketat.

82. Gabungkan: $3 x - 5\ge0$. Solusi $\left[\frac{5}{3}, \infty\right)$. Titik ujung sesuai tanda ketat/tidak ketat.

83. Gabungkan: $4 - x\le0$. Solusi $\left[4, \infty\right)$. Titik ujung sesuai tanda ketat/tidak ketat.

84. Gabungkan: $2 x + 8>0$. Solusi $\left(-4, \infty\right)$. Titik ujung sesuai tanda ketat/tidak ketat.

85. Pasangan $(x,y)=(- \frac{3}{2},- \frac{8}{3})$. Cek $-5=-5$.

86. Pasangan $(x,y)=(- \frac{4}{9},- \frac{2}{3})$. Cek $-4=-4$.

87. Pasangan $(x,y)=(- \frac{1}{4},- \frac{4}{5})$. Cek $-3=-3$.

88. Pasangan $(x,y)=(- \frac{2}{5},0)$. Cek $-2=-2$.

89. Pasangan $(x,y)=(\frac{1}{2},1)$. Cek $-1=-1$.

90. Pasangan $(x,y)=(- \frac{2}{7},\frac{2}{3})$. Cek $0=0$.

91. Pasangan $(x,y)=(\frac{3}{4},\frac{7}{16})$. Cek $1=1$.

92. Pasangan $(x,y)=(-9,4)$. Cek $2=2$.

93. Pasangan $(x,y)=(\frac{5}{2},\frac{7}{4})$. Cek $3=3$.

94. Pasangan $(x,y)=(0,2)$. Cek $4=4$.

95. Pasangan $(x,y)=(\frac{7}{4},\frac{55}{12})$. Cek $5=5$.

96. Pasangan $(x,y)=(- \frac{13}{3},8)$. Cek $6=6$.

97. $t=J/(Pr)$ bila $Pr\ne0$; cabang nol semua atau kosong menurut $J$; nilai $420/140=3$ tahun.

98. $w=A/l$ jika $l\ne0$; $l=0$ perlu kasus. Nilai 6.

99. $m=p/v$ bila $v\ne0$, nilai 13.

100. $R=P+C=670$.

101. $V\ne0$; bila $RT\ne0$, $n=pV/(RT)$; bila $RT=0$, semua $n$ jika $p=0$, selainnya kosong.

102. $x=(y+7)/9$.

103. $y=(8x+20)/5$.

104. $y=(12-3x)/7$.

105. $m=(5k-8)/3$.

106. $c\ne0$, $b=(9a-4cz)/2$.

107. $x-11$.

108. $x(3+9)$.

109. $3x+9$.

110. $-14-x$.

111. $(3/7)x-6$.

112. $(1/6)x+(3/8)x$.

113. $4x=37$.

114. $3x+8=x+52$.

115. $(5x-6)/9=x+12$.

116. $3(7x)=13$.

117. $x(x+9)=7$.

118. $(x-4)/(x+3)=x-2$, $x\ne-3$.

119. $x/(3x)+7x=-2$, $x\ne0$.

120. $(x-8)/18-4=-3$.

121. $(x-2)/(4x)=x^3$, $x\ne0$.

122. $(x-7)(x-7)=(5x)^2$.

123. $p+17=135$, $p=118$.

124. $4s=68$, $s=17$ cm.

125. $0.12x=54$, $x=450$.

126. $2n+1=81$, pasangan 40,41.

127. $4n+12=80$, $n=17$; 17,19,21,23.

128. $3(x-18)=39$, $x=31$.

129. $1.25x=90$, awal 72.

130. $144(5/8)=90$ entri.

131. $144(7/9)-6=106$ entri.

132. $4t+150=4950$, $t=1200$ jam dalam model klaim.

133. $7-(-3x)<-2$, $3x<-9$, $x<-3$.

134. Kiri −8, $5b=-10$, $b=-2$, pasangan $(-4,-2)$; bentuk asal tidak linear global.

## 7. Ujian kompetensi (25 soal)

Butir 1–9 persamaan, 10–13 pertidaksamaan, 14 pasangan, 15–17 literal, 18–22 translasi, 23–25 model. Uji kandidat di persamaan awal dan nyatakan semua solusi.

1. $- \frac{5 x}{2} - \frac{3}{2}=\frac{7}{2}$.

2. $\frac{x}{3} + \frac{8}{3}=\frac{7}{3}$.

3. $- \frac{9 x}{4} - \frac{15}{4}=\frac{3}{4}$.

4. $5 x + 24=\frac{43}{2}$.

5. $- \frac{9 x}{2} - \frac{35}{2}=- \frac{35}{2}$.

6. $\frac{5 x}{3} + 16=\frac{53}{3}$.

7. $- \frac{13 x}{4} - \frac{63}{4}=-19$.

8. $9 x + 80=89$.

9. $- \frac{13 x}{2} - \frac{99}{2}=- \frac{151}{2}$.

10. $10 - 5 x>x + 3$.

11. $6 x - 12<2 x + 3$.

12. $14 - 7 x\ge3 x + 3$.

13. $8 x - 16\le4 x + 3$.

14. $7 x - 3 y=11$, jika $x=2$.

15. Isolasi $p$ dari $5p-8q+3=-7$.

16. Isolasi $T$ dari $p=nRT/V$.

17. Isolasi $\triangle$ dari $(\triangle+\omega)/\kappa=\sigma$.

18. Terjemahkan lima ditambah tiga kali sebuah bilangan.

19. Terjemahkan tujuh kurang dari empat perlima bilangan.

20. Terjemahkan enam lebih dari tiga kali bilangan.

21. Terjemahkan dua salinan suatu bilangan, dikali pangkat empat bilangan itu, hasil 15.

22. Terjemahkan bilangan dikurangi 7, dibagi 8 lebih dari bilangan, hasil tiga kali bilangan.

23. 15% dari sebuah bilangan adalah 9.6.

24. Tiga integer ganjil berurutan berjumlah 50.

25. Tiga lebih dari empat kali bilangan kurang dari 23.

## 8. Pembahasan ujian (buka sesudah selesai)

1. Gabungkan ruas: $- \frac{5 x}{2} - 5=0$. Himpunan solusi $\left\{-2\right\}$.

2. Gabungkan ruas: $\frac{x}{3} + \frac{1}{3}=0$. Himpunan solusi $\left\{-1\right\}$.

3. Gabungkan ruas: $- \frac{9 x}{4} - \frac{9}{2}=0$. Himpunan solusi $\left\{-2\right\}$.

4. Gabungkan ruas: $5 x + \frac{5}{2}=0$. Himpunan solusi $\left\{- \frac{1}{2}\right\}$.

5. Gabungkan ruas: $- \frac{9 x}{2}=0$. Himpunan solusi $\left\{0\right\}$.

6. Gabungkan ruas: $\frac{5 x}{3} - \frac{5}{3}=0$. Himpunan solusi $\left\{1\right\}$.

7. Gabungkan ruas: $\frac{13}{4} - \frac{13 x}{4}=0$. Himpunan solusi $\left\{1\right\}$.

8. Gabungkan ruas: $9 x - 9=0$. Himpunan solusi $\left\{1\right\}$.

9. Gabungkan ruas: $26 - \frac{13 x}{2}=0$. Himpunan solusi $\left\{4\right\}$.

10. Gabungkan: $7 - 6 x>0$. Solusi $\left(-\infty, \frac{7}{6}\right)$. Titik ujung sesuai tanda ketat/tidak ketat.

11. Gabungkan: $4 x - 15<0$. Solusi $\left(-\infty, \frac{15}{4}\right)$. Titik ujung sesuai tanda ketat/tidak ketat.

12. Gabungkan: $11 - 10 x\ge0$. Solusi $\left(-\infty, \frac{11}{10}\right]$. Titik ujung sesuai tanda ketat/tidak ketat.

13. Gabungkan: $4 x - 19\le0$. Solusi $\left(-\infty, \frac{19}{4}\right]$. Titik ujung sesuai tanda ketat/tidak ketat.

14. Pasangan $(x,y)=(2,1)$. Cek $11=11$.

15. $p=(8q-10)/5$.

16. $V\ne0,nR\ne0$ memberi $T=pV/(nR)$; jika $nR=0$ perlu $p=0$ agar semua T sah.

17. $\kappa\ne0,\ \triangle=\kappa\sigma-\omega$.

18. $5+3x$.

19. $(4/5)x-7$.

20. $6+3x$.

21. $2x\cdot x^4=15$.

22. $(x-7)/(x+8)=3x$, $x\ne-8$.

23. $0.15x=9.6$, $x=64$.

24. Tidak ada karena jumlah tiga ganjil harus ganjil; aljabar $3n+6=50$ memberi noninteger.

25. $4x+3<23$, $x<5$.

## 9. Matriks remediasi

Target 22 dari 25; semua jawaban tentang domain literal (16–17), tanda pertidaksamaan (10–13), serta kelayakan integer (24) harus benar. Kesalahan 1–9: Bab 1.3 A; 10–13: Bab 2.2 A–B; 14: Bab 4.4 A; 15–17: Bab 1.3 A, formula literal; 18–25: Bab 1.3 B. Jika hasil hitung benar tapi salah relasi verbal, ulangi tahap pemodelan, bukan mempercepat operasi mekanis. Paket selesai artinya cakupan materi diaudit, bukan bukti pembaca telah menguasai.
