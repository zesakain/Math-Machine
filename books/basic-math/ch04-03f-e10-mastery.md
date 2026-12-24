# Bab 4.3 F — Paket E10: penguasaan kuadrat

Paket ini menggabungkan Bab 4.3 A–E. Tujuan bukan memorisasi satu formula untuk segala persoalan, melainkan memilih metode yang sah dan memeriksa semua solusi.

## 1. Peta tujuan terukur

| Sumber | Penguasaan yang diuji |
|---|---|
| 10.2 | Bentuk baku efektif, koefisien lengkap, sifat faktor nol |
| 10.3 | Faktorisasi monik/nonmonik, faktor berulang atau lebih dari dua, semua akar |
| 10.4 | Ekstraksi akar dua tanda, tiga kelas solusi dan formula literal |
| 10.5 | Melengkapkan kuadrat dengan bukti pelengkap, normalisasi dan cek |
| 10.6 | Derivasi, rumus kuadrat, diskriminan, akar rasional/irasional dan real kosong |
| 10.7 | Lima langkah model, satuan, konteks dan seluruh calon |
| 10.8 | Tabel koordinat, puncak, translasi, pembukaan dan membaca balik grafik |

Keterangan: jumlah akar berbeda tidak sama dengan derajat; derajat dua memberi paling banyak dua akar real berbeda. Dalam R1 Bab 4, kasus diskriminan negatif juga diperluas ke akar kompleks. Bagian latihan ini mencakup keterampilan pendukung itu tanpa menggantikan pelajaran kompleks penuh.

## 2. Pilih metode berdasarkan struktur

| Bentuk setelah penyederhanaan | Metode yang efisien | Alasannya |
|---|---|---|
| $a x^2+b x=0$ | GCF, faktor nol | faktor $x$ memberi akar 0 |
| $(px+q)(rx+s)=0$ | faktor nol | dua persamaan linear |
| $(px+q)^2=K$ | ekstraksi akar | sudah memiliki satu kuadrat |
| $ax^2+bx+c=0$ dengan pasangan faktor mudah | faktorisasi | menghindari akar rumit |
| kuadrat umum | melengkapkan kuadrat atau formula | tidak bergantung pada faktor rasional |
| derajat 3 atau 4 dengan faktor $x$ | keluarkan GCF dahulu, selesaikan faktor sisa | tidak menghilangkan akar nol |

Tidak ada metode yang selalu paling pendek. Formula kuadrat hanya untuk polinomial efektif derajat dua. Pada $2x^4-7x^3-4x^2=0$, faktorkan $x^2(2x^2-7x-4)=x^2(2x+1)(x-4)$; solusi $0,-1/2,4$. Faktor $x^2$ menunjukkan nol akar ulang, tetapi set solusi hanya tiga anggota. Membagi oleh $x^2$ tanpa kasus nol akan membuang satu nilai.

## 3. Ringkasan dan alasan

- Bentuk baku $ax^2+bx+c=0$, $a\ne0$. Jika $a=0$, kembali ke klasifikasi linear/identitas/kontradiksi. Suku yang tidak hadir koefisiennya nol.
- $uv=0$ bila dan hanya bila $u=0$ atau $v=0$ pada real; bukti memakai invers perkalian nonnol. Tidak berlaku dari produk sama dengan selain nol.
- Ekstraksi: $u^2=K>0$ mempunyai dua solusi $\pm\sqrt K$; $K=0$ satu; $K<0$ tidak ada real. Akar utama $\sqrt{u^2}=|u|$; notasi ± menyatakan himpunan.
- Melengkapkan kuadrat: bagi semua ruas oleh $a$, tambah $(b/(2a))^2$ pada kedua ruas. Hasil $(x+b/(2a))^2=\Delta/(4a^2)$ dengan $\Delta=b^2-4ac$. Karena $(2ax+b)^2=\Delta$, formula $x=(-b\pm\sqrt\Delta)/(2a)$ berlaku bila $\Delta\ge0$.
- Jika $\Delta<0$, tidak ada real, tetapi pada kompleks akar $(-b\pm i\sqrt{-\Delta})/(2a)$ karena $i^2=-1$. Tidak boleh mengubah definisi akar real.
- Model: peubah, persamaan, solusi, cek aljabar dan konteks, kesimpulan. Satuan harus konsisten.
- Grafik $y=a(x-h)^2+k$ memiliki puncak $(h,k)$, sumbu $x=h$, bukaan ditentukan tanda $a$. Nilai $h=-b/(2a)$ dan $k=-\Delta/(4a)$ jika bentuk diperluas. Formula akar menentukan potongan horizontal.

Ringkasan sumber §10.9 menuliskan Parabola sebagai label §10.7; isi yang sesuai adalah §10.8. Kita juga menambahkan kasus $K=0$ dan pemodelan karena keduanya memang tujuan sumber meskipun ringkasannya pendek.

## 4. Kasus yang mudah terlewat

### 4.1 Target literal bukan otomatis seluruh bilangan

Misal $a^4b^6=x^4y^2$. Diminta $a^2$ dengan semua huruf real. Tetapkan $u=a^2\ge0$, maka $u^2b^6=x^4y^2$. Jika $b\ne0$, 

```math
u=\sqrt{\frac{x^4y^2}{b^6}}=\frac{x^2|y|}{|b|^3}.
```

Cabang negatif tidak sah sebagai $u=a^2$ kecuali nol. Jika $b=0$, ruas kiri selalu nol; jika $x=0$ atau $y=0$, semua $u\ge0$ sah; selain itu tidak ada. Jika yang diminta $a$, baru selesaikan $a^2=u$ dengan dua tanda atau nol. Ini keluarga latihan sumber 10.450, dengan nilai berbeda dan cabang eksplisit.

Pada bentuk $p(3q-4)=0$, semua pasangan pada $p=0$ atau $q=4/3$ memenuhi. Bukan sekadar pasangan tunggal $(0,4/3)$. Sumber 10.425 menyebut dua nilai, yang perlu dipahami sebagai dua keluarga pasangan.

### 4.2 Soal tanpa tanda kesamaan tidak menentukan solusi

Sebuah ekspresi $4a^2-9b^2c^2$ sendiri dapat difaktorkan, tetapi tidak mempunyai himpunan solusi sebelum ada relasi, misalnya $4a^2-9b^2c^2=0$. Soal sumber 10.513 tidak mencetak ruas kesamaan; kita tidak menganggap persamaan lengkap tersirat saat membuat generalisasi. Dalam soal orisinal dengan relasi nol yang jelas, $a=\pm(3/2)|bc|$.

### 4.3 Revenue tidak sama dengan profit

**Revenue** (penerimaan), dari keluarga kata Prancis *revenir*, kembali/hasil masuk, adalah uang masuk sebelum biaya. **Profit** (laba), dari Latin *profectus*, kemajuan/manfaat, adalah penerimaan dikurangi biaya. Soal sumber 10.487 memberikan formula penerimaan namun meminta laba. Tanpa biaya, laba tidak dapat ditentukan; bahkan jika target itu dimaksudkan penerimaan, diskriminannya negatif. 

Contoh baru $R(x)=1500-12x+2x^2$, $x\ge0$ unit barang. $R(x)=1480$ menghasilkan $2x^2-12x+20=0$, $\Delta=144-160<0$. Menyelesaikan laba target 1480 membutuhkan fungsi biaya $C(x)$ dan relasi $R(x)-C(x)=1480$. Domain jumlah barang diskret juga menuntut integer.

### 4.4 Satuan campuran

Persegi panjang sepanjang $6$ inci lebih dari lebarnya, luas $60$ kaki². Jangan menambah angka 6 ke lebar dalam kaki: 6 inci = 1/2 kaki. Misal lebar $w$ kaki, panjang $w+1/2$ kaki; $w(w+1/2)=60$. Kalikan 2: $2w^2+w-120=0$, akar positif $(-1+\sqrt{961})/4=30/4=7.5$ kaki. Panjang 8 kaki; cek 60 kaki². Akar lain negatif ditolak. Ini tipe konversi campuran sumber 10.525.

### 4.5 Grafik dan membaca balik

Jika puncak $(h,k)$ diketahui, satu titik lain menentukan $a=(y-k)/(x-h)^2$. Jika titik uji adalah puncak itu sendiri ($x=h$), pembagi nol dan tidak ada informasi tentang $a$. Cek simetri. Tabel lima titik sekitar puncak cukup untuk sketsa inti; kurva matematis tak berhingga banyak titik.

Kredit: R2 Ellis–Burzynski §10.1 hlm. 729, §10.9 hlm. 787–788, §10.10 hlm. 788–793, §10.11 hlm. 793–796, S10 hlm. 797–815 (hlm. 816 tanpa materi). 93 soal suplementasi sumber dalam empat kelompok (35 faktorisasi,24 ekstraksi,25 melengkapkan kuadrat/formula,9 aplikasi), 35 butir ujian termasuk lima grafik maju/balik. Seluruh latihan di bawah baru dan tidak disalin.

## 5. Latihan tambahan (131 soal)

1–37: faktor nol dan faktorisasi, termasuk derajat tinggi. 38–65: ekstraksi akar. 66–99: completing square dan formula, termasuk GCF bentuk kubik/kuartik. 100–107: grafik. 108–131: formula literal, parameter, model, satuan dan grafik balik. Catat kelas solusi, metode dan verifikasi. Jika faktor kuadrat tidak dapat diuraikan secara rasional, gunakan metode umum; jika soal meminta grafik, tunjukkan tabel dan sumbu.

1. Selesaikan dengan faktor $\left(2 x + 4\right) \left(3 x - 5\right)=0$.

2. Selesaikan dengan faktor $16 x^{2} + 48 x + 36=0$.

3. Selesaikan dengan faktor $x \left(4 x - 6\right) \left(5 x - 7\right)=0$.

4. Selesaikan dengan faktor $x^{2} + 4 x - 33=4 x + 3$.

5. Selesaikan dengan faktor $\left(2 x + 5\right) \left(3 x - 8\right)=0$.

6. Selesaikan dengan faktor $14 x^{4} + 52 x^{3} - 90 x^{2}=0$.

7. Selesaikan dengan faktor $x \left(3 x - 11\right)=0$.

8. Selesaikan dengan faktor $8 x^{2} + 76 x + 135=8 x + 3$.

9. Selesaikan dengan faktor $\left(5 x - 13\right)^{2}=0$.

10. Selesaikan dengan faktor $24 x^{3} - 22 x^{2} - 182 x=0$.

11. Selesaikan dengan faktor $x^{2} - 169=0$.

12. Selesaikan dengan faktor $6 x^{2} + 18 x - 177=12 x + 3$.

13. Selesaikan dengan faktor $x^{2} \left(3 x - 17\right) \left(7 x + 5\right)=0$.

14. Selesaikan dengan faktor $4 x^{2} + 18 x=0$.

15. Selesaikan dengan faktor $\left(2 x - 7\right) \left(5 x - 19\right)=0$.

16. Selesaikan dengan faktor $36 x^{2} + 256 x + 403=16 x + 3$.

17. Selesaikan dengan faktor $x \left(4 x + 9\right) \left(7 x - 21\right)=0$.

18. Selesaikan dengan faktor $x^{2} - 400=0$.

19. Selesaikan dengan faktor $\left(2 x + 19\right) \left(3 x - 22\right)=0$.

20. Selesaikan dengan faktor $28 x^{4} + 216 x^{3} + 288 x^{2} + 20 x + 3=20 x + 3$.

21. Selesaikan dengan faktor $x \left(5 x - 25\right)=0$.

22. Selesaikan dengan faktor $12 x^{2} + 34 x - 78=0$.

23. Selesaikan dengan faktor $\left(7 x - 27\right)^{2}=0$.

24. Selesaikan dengan faktor $8 x^{3} + 122 x^{2} + 164 x + 3=24 x + 3$.

25. Selesaikan dengan faktor $x^{2} - 729=0$.

26. Selesaikan dengan faktor $6 x^{2} + 20 x - 754=0$.

27. Selesaikan dengan faktor $x^{2} \left(5 x - 31\right) \left(7 x - 8\right)=0$.

28. Selesaikan dengan faktor $6 x^{2} + 60 x + 3=28 x + 3$.

29. Selesaikan dengan faktor $\left(2 x + 10\right) \left(7 x - 33\right)=0$.

30. Selesaikan dengan faktor $4 x^{2} + 136 x + 1156=0$.

31. Selesaikan dengan faktor $x \left(3 x - 35\right) \left(4 x - 12\right)=0$.

32. Selesaikan dengan faktor $x^{2} + 32 x - 1153=32 x + 3$.

33. Selesaikan dengan faktor $\left(2 x + 33\right) \left(3 x - 36\right)=0$.

34. Selesaikan dengan faktor $42 x^{4} + 242 x^{3} - 152 x^{2}=0$.

35. Selesaikan dengan faktor $x \left(7 x - 39\right)=0$.

36. Selesaikan dengan faktor $4 x^{2} + 128 x + 243=36 x + 3$.

37. Selesaikan dengan faktor $\left(3 x - 41\right)^{2}=0$.

38. Selesaikan dengan ekstraksi $- \left(x - 3\right)^{2}=-3$.

39. Selesaikan dengan ekstraksi $\left(x - 2\right)^{2}=\frac{7}{3}$.

40. Selesaikan dengan ekstraksi $- 4 \left(x - 1\right)^{2}=-64$.

41. Selesaikan dengan ekstraksi $\frac{5 x^{2}}{2}=\frac{9}{2}$.

42. Selesaikan dengan ekstraksi $- 2 \left(x + 1\right)^{2}=- \frac{10}{3}$.

43. Selesaikan dengan ekstraksi $7 \left(x + 2\right)^{2}=343$.

44. Selesaikan dengan ekstraksi $- \frac{\left(x + 3\right)^{2}}{2}=-3$.

45. Selesaikan dengan ekstraksi $\frac{2 \left(x - 4\right)^{2}}{3}=\frac{26}{9}$.

46. Selesaikan dengan ekstraksi $- 3 \left(x - 3\right)^{2}=-3$.

47. Selesaikan dengan ekstraksi $2 \left(x - 2\right)^{2}=6$.

48. Selesaikan dengan ekstraksi $- \frac{5 \left(x - 1\right)^{2}}{3}=\frac{40}{9}$.

49. Selesaikan dengan ekstraksi $6 x^{2}=96$.

50. Selesaikan dengan ekstraksi $- \frac{7 \left(x + 1\right)^{2}}{2}=0$.

51. Selesaikan dengan ekstraksi $\frac{\left(x + 2\right)^{2}}{3}=\frac{19}{9}$.

52. Selesaikan dengan ekstraksi $- 2 \left(x + 3\right)^{2}=-98$.

53. Selesaikan dengan ekstraksi $\frac{3 \left(x - 4\right)^{2}}{2}=\frac{63}{10}$.

54. Selesaikan dengan ekstraksi $- \frac{4 \left(x - 3\right)^{2}}{3}=- \frac{44}{9}$.

55. Selesaikan dengan ekstraksi $5 \left(x - 2\right)^{2}=5$.

56. Selesaikan dengan ekstraksi $- 3 \left(x - 1\right)^{2}=-36$.

57. Selesaikan dengan ekstraksi $\frac{7 x^{2}}{3}=\frac{175}{9}$.

58. Selesaikan dengan ekstraksi $- \left(x + 1\right)^{2}=-16$.

59. Selesaikan dengan ekstraksi $\left(x + 2\right)^{2}=- \frac{27}{5}$.

60. Selesaikan dengan ekstraksi $- \left(x + 3\right)^{2}=- \frac{14}{3}$.

61. Selesaikan dengan ekstraksi $4 \left(x - 4\right)^{2}=196$.

62. Selesaikan dengan ekstraksi $- \frac{5 \left(x - 3\right)^{2}}{2}=- \frac{75}{2}$.

63. Selesaikan dengan ekstraksi $2 \left(x - 2\right)^{2}=0$.

64. Selesaikan dengan ekstraksi $- 7 \left(x - 1\right)^{2}=-7$.

65. Selesaikan dengan ekstraksi $\frac{x^{2}}{2}=\frac{33}{10}$.

66. Selesaikan dengan melengkapkan kuadrat atau rumus umum $- \frac{3 x^{2}}{2} - 5 x + 3=0$.

67. Selesaikan dengan melengkapkan kuadrat atau rumus umum $\frac{4 x^{2}}{3} - 4 x + 4=0$.

68. Selesaikan dengan melengkapkan kuadrat atau rumus umum $- \frac{5 x^{2}}{4} - 2 x - 2=x + 3$.

69. Selesaikan dengan melengkapkan kuadrat atau rumus umum $6 x^{2} - 2 x - 6=0$.

70. Selesaikan dengan melengkapkan kuadrat atau rumus umum $- \frac{7 x^{2}}{2} - x - 7=0$.

71. Selesaikan dengan melengkapkan kuadrat atau rumus umum $\frac{8 x^{2}}{3} - x + 8=- x$.

72. Selesaikan dengan melengkapkan kuadrat atau rumus umum $- \frac{x^{2}}{2} + x + 9=0$.

73. Selesaikan dengan melengkapkan kuadrat atau rumus umum $x \left(3 x^{2} + 2 x + 10\right)=0$.

74. Selesaikan dengan melengkapkan kuadrat atau rumus umum $\left(x - 3\right) \left(x + 4\right)=2$.

75. Selesaikan dengan melengkapkan kuadrat atau rumus umum $\frac{5 x^{2}}{3} + 4 x - 3=0$.

76. Selesaikan dengan melengkapkan kuadrat atau rumus umum $x^{2} \left(- \frac{3 x^{2}}{2} + 5 x - 4\right)=0$.

77. Selesaikan dengan melengkapkan kuadrat atau rumus umum $7 x^{2} + 6 x + 5=0$.

78. Selesaikan dengan melengkapkan kuadrat atau rumus umum $- 4 x^{2} - 6 x + 6=0$.

79. Selesaikan dengan melengkapkan kuadrat atau rumus umum $\frac{2 x^{2}}{3} - 5 x + 7=0$.

80. Selesaikan dengan melengkapkan kuadrat atau rumus umum $- \frac{3 x^{2}}{4} - 6 x - 5=3 - 2 x$.

81. Selesaikan dengan melengkapkan kuadrat atau rumus umum $x \left(4 x^{2} - 3 x - 9\right)=0$.

82. Selesaikan dengan melengkapkan kuadrat atau rumus umum $- \frac{5 x^{2}}{2} - 2 x - 10=0$.

83. Selesaikan dengan melengkapkan kuadrat atau rumus umum $x \left(x + 3\right)=3$.

84. Selesaikan dengan melengkapkan kuadrat atau rumus umum $3 - \frac{7 x^{2}}{4}=0$.

85. Selesaikan dengan melengkapkan kuadrat atau rumus umum $8 x^{2} + x + 4=0$.

86. Selesaikan dengan melengkapkan kuadrat atau rumus umum $- x^{2} + x - 2=3 - x$.

87. Selesaikan dengan melengkapkan kuadrat atau rumus umum $x^{2} \left(x^{2} + 3 x - 6\right)=0$.

88. Selesaikan dengan melengkapkan kuadrat atau rumus umum $- x^{2} + 4 x - 7=0$.

89. Selesaikan dengan melengkapkan kuadrat atau rumus umum $x \left(5 x^{2} + 5 x + 8\right)=0$.

90. Selesaikan dengan melengkapkan kuadrat atau rumus umum $- 3 x^{2} + 6 x + 9=0$.

91. Selesaikan dengan melengkapkan kuadrat atau rumus umum $\frac{7 x^{2}}{3} - 6 x + 10=0$.

92. Selesaikan dengan melengkapkan kuadrat atau rumus umum $\left(x - 3\right) \left(x + 2\right)=4$.

93. Selesaikan dengan melengkapkan kuadrat atau rumus umum $2 x^{2} - 4 x - 3=0$.

94. Selesaikan dengan melengkapkan kuadrat atau rumus umum $- \frac{3 x^{2}}{2} - 3 x - 4=0$.

95. Selesaikan dengan melengkapkan kuadrat atau rumus umum $\frac{4 x^{2}}{3} - 4 x + 5=- 2 x$.

96. Selesaikan dengan melengkapkan kuadrat atau rumus umum $- \frac{5 x^{2}}{4} - x + 6=0$.

97. Selesaikan dengan melengkapkan kuadrat atau rumus umum $x \left(6 x^{2} + 7\right)=0$.

98. Selesaikan dengan melengkapkan kuadrat atau rumus umum $x^{2} \left(- \frac{7 x^{2}}{2} + x - 8\right)=0$.

99. Selesaikan dengan melengkapkan kuadrat atau rumus umum $\frac{8 x^{2}}{3} + 2 x - 9=0$.

100. Gambarkan $y=- 2 x^{2} - 8 x - 9$.

101. Gambarkan $y=3 x^{2} + 6 x + 3$.

102. Gambarkan $y=1 - 4 x^{2}$.

103. Gambarkan $y=x^{2} - 2 x + 3$.

104. Gambarkan $y=- 2 x^{2} + 8 x - 5$.

105. Gambarkan $y=3 x^{2} - 18 x + 25$.

106. Gambarkan $y=- 4 x^{2} - 24 x - 37$.

107. Gambarkan $y=x^{2} + 4 x + 4$.

108. Selesaikan $m(5n-3)=0$ sebagai relasi dua peubah, lalu untuk $m$ tetap.

109. Selesaikan $8u^2=72a^2$.

110. Selesaikan $m^2=9n^2p^6$.

111. Selesaikan $w^2=49a^4b^6c^8$.

112. Selesaikan $u^2-v^2=0$ untuk $v$.

113. Selesaikan $a^4b^8=x^2 y^4z^6$ untuk $a^2$ dengan syarat real.

114. Selesaikan $(x-3b)^2=4b^2$ untuk $x$.

115. Selesaikan $(u+7)^2=s$ untuk $u$.

116. Selesaikan $(3a-7)^2=c$ untuk $a$.

117. Selesaikan $(5m+9)^2=3a^2$.

118. Model penerimaan $R(n)=900-8n+2n^2$. Dapatkah $R=870$? Apakah kita dapat menentukan laba $870$?

119. Model hipotetis konsentrasi $A(t)=0.3t^2+0.2t+4$. Nilai kini dan kapan 6?

120. Taman 20 × 8 m, luas total taman dan jalur 280 m². Lebar jalur?

121. Bola $h=112+80t-16t^2$. Tinggi awal, saat 1, waktu jatuh?

122. Panjang persegi panjang $4w+3$, luas 76 m².

123. Luas segitiga 30 cm², alas 2 cm lebih dari tinggi.

124. Produk dua integer berurutan 240.

125. Produk dua integer negatif berurutan 420.

126. Karton persegi, sudut dipotong 4 cm, volume 60 cm³.

127. Persegi panjang: panjang 8 inci lebih dari lebar, luas 46 kaki².

128. Buktikan bahwa $2x^4+3x^3-x^2=0$ memiliki akar nol dan dua akar lain.

129. Gambarkan $y=x^2+5/2$ dan $y=-x^2+5/2$ pada kisi sama.

130. Grafik dengan puncak $(-4,-1)$ melalui $(-2,7)$.

131. Grafik dengan puncak $(3,4)$ melalui $(4,1)$.

## 6. Pembahasan latihan tambahan

1. Bentuk nol $6 x^{2} + 2 x - 20=0$. Faktor $2 \left(x + 2\right) \left(3 x - 5\right)$. Solusi $\left\{-2, \frac{5}{3}\right\}$.

2. Bentuk nol $16 x^{2} + 48 x + 36=0$. Faktor $4 \left(2 x + 3\right)^{2}$. Solusi $\left\{- \frac{3}{2}\right\}$.

3. Bentuk nol $20 x^{3} - 58 x^{2} + 42 x=0$. Faktor $2 x \left(2 x - 3\right) \left(5 x - 7\right)$. Solusi $\left\{0, \frac{7}{5}, \frac{3}{2}\right\}$.

4. Bentuk nol $x^{2} - 36=0$. Faktor $\left(x - 6\right) \left(x + 6\right)$. Solusi $\left\{-6, 6\right\}$.

5. Bentuk nol $6 x^{2} - x - 40=0$. Faktor $\left(2 x + 5\right) \left(3 x - 8\right)$. Solusi $\left\{- \frac{5}{2}, \frac{8}{3}\right\}$.

6. Bentuk nol $14 x^{4} + 52 x^{3} - 90 x^{2}=0$. Faktor $2 x^{2} \left(x + 5\right) \left(7 x - 9\right)$. Solusi $\left\{-5, 0, \frac{9}{7}\right\}$.

7. Bentuk nol $3 x^{2} - 11 x=0$. Faktor $x \left(3 x - 11\right)$. Solusi $\left\{0, \frac{11}{3}\right\}$.

8. Bentuk nol $8 x^{2} + 68 x + 132=0$. Faktor $4 \left(x + 3\right) \left(2 x + 11\right)$. Solusi $\left\{- \frac{11}{2}, -3\right\}$.

9. Bentuk nol $25 x^{2} - 130 x + 169=0$. Faktor $\left(5 x - 13\right)^{2}$. Solusi $\left\{\frac{13}{5}\right\}$.

10. Bentuk nol $24 x^{3} - 22 x^{2} - 182 x=0$. Faktor $2 x \left(3 x + 7\right) \left(4 x - 13\right)$. Solusi $\left\{- \frac{7}{3}, 0, \frac{13}{4}\right\}$.

11. Bentuk nol $x^{2} - 169=0$. Faktor $\left(x - 13\right) \left(x + 13\right)$. Solusi $\left\{-13, 13\right\}$.

12. Bentuk nol $6 x^{2} + 6 x - 180=0$. Faktor $6 \left(x - 5\right) \left(x + 6\right)$. Solusi $\left\{-6, 5\right\}$.

13. Bentuk nol $21 x^{4} - 104 x^{3} - 85 x^{2}=0$. Faktor $x^{2} \left(3 x - 17\right) \left(7 x + 5\right)$. Solusi $\left\{- \frac{5}{7}, 0, \frac{17}{3}\right\}$.

14. Bentuk nol $4 x^{2} + 18 x=0$. Faktor $2 x \left(2 x + 9\right)$. Solusi $\left\{- \frac{9}{2}, 0\right\}$.

15. Bentuk nol $10 x^{2} - 73 x + 133=0$. Faktor $\left(2 x - 7\right) \left(5 x - 19\right)$. Solusi $\left\{\frac{7}{2}, \frac{19}{5}\right\}$.

16. Bentuk nol $36 x^{2} + 240 x + 400=0$. Faktor $4 \left(3 x + 10\right)^{2}$. Solusi $\left\{- \frac{10}{3}\right\}$.

17. Bentuk nol $28 x^{3} - 21 x^{2} - 189 x=0$. Faktor $7 x \left(x - 3\right) \left(4 x + 9\right)$. Solusi $\left\{- \frac{9}{4}, 0, 3\right\}$.

18. Bentuk nol $x^{2} - 400=0$. Faktor $\left(x - 20\right) \left(x + 20\right)$. Solusi $\left\{-20, 20\right\}$.

19. Bentuk nol $6 x^{2} + 13 x - 418=0$. Faktor $\left(2 x + 19\right) \left(3 x - 22\right)$. Solusi $\left\{- \frac{19}{2}, \frac{22}{3}\right\}$.

20. Bentuk nol $28 x^{4} + 216 x^{3} + 288 x^{2}=0$. Faktor $4 x^{2} \left(x + 6\right) \left(7 x + 12\right)$. Solusi $\left\{-6, - \frac{12}{7}, 0\right\}$.

21. Bentuk nol $5 x^{2} - 25 x=0$. Faktor $5 x \left(x - 5\right)$. Solusi $\left\{0, 5\right\}$.

22. Bentuk nol $12 x^{2} + 34 x - 78=0$. Faktor $2 \left(2 x - 3\right) \left(3 x + 13\right)$. Solusi $\left\{- \frac{13}{3}, \frac{3}{2}\right\}$.

23. Bentuk nol $49 x^{2} - 378 x + 729=0$. Faktor $\left(7 x - 27\right)^{2}$. Solusi $\left\{\frac{27}{7}\right\}$.

24. Bentuk nol $8 x^{3} + 122 x^{2} + 140 x=0$. Faktor $2 x \left(x + 14\right) \left(4 x + 5\right)$. Solusi $\left\{-14, - \frac{5}{4}, 0\right\}$.

25. Bentuk nol $x^{2} - 729=0$. Faktor $\left(x - 27\right) \left(x + 27\right)$. Solusi $\left\{-27, 27\right\}$.

26. Bentuk nol $6 x^{2} + 20 x - 754=0$. Faktor $2 \left(x + 13\right) \left(3 x - 29\right)$. Solusi $\left\{-13, \frac{29}{3}\right\}$.

27. Bentuk nol $35 x^{4} - 257 x^{3} + 248 x^{2}=0$. Faktor $x^{2} \left(5 x - 31\right) \left(7 x - 8\right)$. Solusi $\left\{0, \frac{8}{7}, \frac{31}{5}\right\}$.

28. Bentuk nol $6 x^{2} + 32 x=0$. Faktor $2 x \left(3 x + 16\right)$. Solusi $\left\{- \frac{16}{3}, 0\right\}$.

29. Bentuk nol $14 x^{2} + 4 x - 330=0$. Faktor $2 \left(x + 5\right) \left(7 x - 33\right)$. Solusi $\left\{-5, \frac{33}{7}\right\}$.

30. Bentuk nol $4 x^{2} + 136 x + 1156=0$. Faktor $4 \left(x + 17\right)^{2}$. Solusi $\left\{-17\right\}$.

31. Bentuk nol $12 x^{3} - 176 x^{2} + 420 x=0$. Faktor $4 x \left(x - 3\right) \left(3 x - 35\right)$. Solusi $\left\{0, 3, \frac{35}{3}\right\}$.

32. Bentuk nol $x^{2} - 1156=0$. Faktor $\left(x - 34\right) \left(x + 34\right)$. Solusi $\left\{-34, 34\right\}$.

33. Bentuk nol $6 x^{2} + 27 x - 1188=0$. Faktor $3 \left(x - 12\right) \left(2 x + 33\right)$. Solusi $\left\{- \frac{33}{2}, 12\right\}$.

34. Bentuk nol $42 x^{4} + 242 x^{3} - 152 x^{2}=0$. Faktor $2 x^{2} \left(3 x + 19\right) \left(7 x - 4\right)$. Solusi $\left\{- \frac{19}{3}, 0, \frac{4}{7}\right\}$.

35. Bentuk nol $7 x^{2} - 39 x=0$. Faktor $x \left(7 x - 39\right)$. Solusi $\left\{0, \frac{39}{7}\right\}$.

36. Bentuk nol $4 x^{2} + 92 x + 240=0$. Faktor $4 \left(x + 3\right) \left(x + 20\right)$. Solusi $\left\{-20, -3\right\}$.

37. Bentuk nol $9 x^{2} - 246 x + 1681=0$. Faktor $\left(3 x - 41\right)^{2}$. Solusi $\left\{\frac{41}{3}\right\}$.

38. Bentuk nol $- x^{2} + 6 x - 6=0$. Isolasi $(x - 3)^2=3$; ambil kedua tanda bila positif. Solusi $\left\{3 - \sqrt{3}, \sqrt{3} + 3\right\}$.

39. Bentuk nol $x^{2} - 4 x + \frac{5}{3}=0$. Isolasi $(x - 2)^2=\frac{7}{3}$; ambil kedua tanda bila positif. Solusi $\left\{2 - \frac{\sqrt{21}}{3}, \frac{\sqrt{21}}{3} + 2\right\}$.

40. Bentuk nol $- 4 x^{2} + 8 x + 60=0$. Isolasi $(x - 1)^2=16$; ambil kedua tanda bila positif. Solusi $\left\{-3, 5\right\}$.

41. Bentuk nol $\frac{5 x^{2}}{2} - \frac{9}{2}=0$. Isolasi $(x)^2=\frac{9}{5}$; ambil kedua tanda bila positif. Solusi $\left\{- \frac{3 \sqrt{5}}{5}, \frac{3 \sqrt{5}}{5}\right\}$.

42. Bentuk nol $- 2 x^{2} - 4 x + \frac{4}{3}=0$. Isolasi $(x + 1)^2=\frac{5}{3}$; ambil kedua tanda bila positif. Solusi $\left\{-1 + \frac{\sqrt{15}}{3}, - \frac{\sqrt{15}}{3} - 1\right\}$.

43. Bentuk nol $7 x^{2} + 28 x - 315=0$. Isolasi $(x + 2)^2=49$; ambil kedua tanda bila positif. Solusi $\left\{-9, 5\right\}$.

44. Bentuk nol $- \frac{x^{2}}{2} - 3 x - \frac{3}{2}=0$. Isolasi $(x + 3)^2=6$; ambil kedua tanda bila positif. Solusi $\left\{-3 - \sqrt{6}, -3 + \sqrt{6}\right\}$.

45. Bentuk nol $\frac{2 x^{2}}{3} - \frac{16 x}{3} + \frac{70}{9}=0$. Isolasi $(x - 4)^2=\frac{13}{3}$; ambil kedua tanda bila positif. Solusi $\left\{4 - \frac{\sqrt{39}}{3}, \frac{\sqrt{39}}{3} + 4\right\}$.

46. Bentuk nol $- 3 x^{2} + 18 x - 24=0$. Isolasi $(x - 3)^2=1$; ambil kedua tanda bila positif. Solusi $\left\{2, 4\right\}$.

47. Bentuk nol $2 x^{2} - 8 x + 2=0$. Isolasi $(x - 2)^2=3$; ambil kedua tanda bila positif. Solusi $\left\{2 - \sqrt{3}, \sqrt{3} + 2\right\}$.

48. Bentuk nol $- \frac{5 x^{2}}{3} + \frac{10 x}{3} - \frac{55}{9}=0$. Isolasi $(x - 1)^2=- \frac{8}{3}$; ambil kedua tanda bila positif. Solusi $\emptyset$.

49. Bentuk nol $6 x^{2} - 96=0$. Isolasi $(x)^2=16$; ambil kedua tanda bila positif. Solusi $\left\{-4, 4\right\}$.

50. Bentuk nol $- \frac{7 x^{2}}{2} - 7 x - \frac{7}{2}=0$. Isolasi $(x + 1)^2=0$; ambil kedua tanda bila positif. Solusi $\left\{-1\right\}$.

51. Bentuk nol $\frac{x^{2}}{3} + \frac{4 x}{3} - \frac{7}{9}=0$. Isolasi $(x + 2)^2=\frac{19}{3}$; ambil kedua tanda bila positif. Solusi $\left\{-2 + \frac{\sqrt{57}}{3}, - \frac{\sqrt{57}}{3} - 2\right\}$.

52. Bentuk nol $- 2 x^{2} - 12 x + 80=0$. Isolasi $(x + 3)^2=49$; ambil kedua tanda bila positif. Solusi $\left\{-10, 4\right\}$.

53. Bentuk nol $\frac{3 x^{2}}{2} - 12 x + \frac{177}{10}=0$. Isolasi $(x - 4)^2=\frac{21}{5}$; ambil kedua tanda bila positif. Solusi $\left\{4 - \frac{\sqrt{105}}{5}, \frac{\sqrt{105}}{5} + 4\right\}$.

54. Bentuk nol $- \frac{4 x^{2}}{3} + 8 x - \frac{64}{9}=0$. Isolasi $(x - 3)^2=\frac{11}{3}$; ambil kedua tanda bila positif. Solusi $\left\{3 - \frac{\sqrt{33}}{3}, \frac{\sqrt{33}}{3} + 3\right\}$.

55. Bentuk nol $5 x^{2} - 20 x + 15=0$. Isolasi $(x - 2)^2=1$; ambil kedua tanda bila positif. Solusi $\left\{1, 3\right\}$.

56. Bentuk nol $- 3 x^{2} + 6 x + 33=0$. Isolasi $(x - 1)^2=12$; ambil kedua tanda bila positif. Solusi $\left\{1 - 2 \sqrt{3}, 1 + 2 \sqrt{3}\right\}$.

57. Bentuk nol $\frac{7 x^{2}}{3} - \frac{175}{9}=0$. Isolasi $(x)^2=\frac{25}{3}$; ambil kedua tanda bila positif. Solusi $\left\{- \frac{5 \sqrt{3}}{3}, \frac{5 \sqrt{3}}{3}\right\}$.

58. Bentuk nol $- x^{2} - 2 x + 15=0$. Isolasi $(x + 1)^2=16$; ambil kedua tanda bila positif. Solusi $\left\{-5, 3\right\}$.

59. Bentuk nol $x^{2} + 4 x + \frac{47}{5}=0$. Isolasi $(x + 2)^2=- \frac{27}{5}$; ambil kedua tanda bila positif. Solusi $\emptyset$.

60. Bentuk nol $- x^{2} - 6 x - \frac{13}{3}=0$. Isolasi $(x + 3)^2=\frac{14}{3}$; ambil kedua tanda bila positif. Solusi $\left\{-3 - \frac{\sqrt{42}}{3}, -3 + \frac{\sqrt{42}}{3}\right\}$.

61. Bentuk nol $4 x^{2} - 32 x - 132=0$. Isolasi $(x - 4)^2=49$; ambil kedua tanda bila positif. Solusi $\left\{-3, 11\right\}$.

62. Bentuk nol $- \frac{5 x^{2}}{2} + 15 x + 15=0$. Isolasi $(x - 3)^2=15$; ambil kedua tanda bila positif. Solusi $\left\{3 - \sqrt{15}, 3 + \sqrt{15}\right\}$.

63. Bentuk nol $2 x^{2} - 8 x + 8=0$. Isolasi $(x - 2)^2=0$; ambil kedua tanda bila positif. Solusi $\left\{2\right\}$.

64. Bentuk nol $- 7 x^{2} + 14 x=0$. Isolasi $(x - 1)^2=1$; ambil kedua tanda bila positif. Solusi $\left\{0, 2\right\}$.

65. Bentuk nol $\frac{x^{2}}{2} - \frac{33}{10}=0$. Isolasi $(x)^2=\frac{33}{5}$; ambil kedua tanda bila positif. Solusi $\left\{- \frac{\sqrt{165}}{5}, \frac{\sqrt{165}}{5}\right\}$.

66. Bentuk nol $- \frac{3 x^{2}}{2} - 5 x + 3=0$. Bentuk lengkap $(x + \frac{5}{3})^2=\frac{43}{9}$, diskriminan $43$. Solusi $\left\{- \frac{5}{3} + \frac{\sqrt{43}}{3}, - \frac{\sqrt{43}}{3} - \frac{5}{3}\right\}$.

67. Bentuk nol $\frac{4 x^{2}}{3} - 4 x + 4=0$. Bentuk lengkap $(x - \frac{3}{2})^2=- \frac{3}{4}$, diskriminan $- \frac{16}{3}$. Solusi $\emptyset$.

68. Bentuk nol $- \frac{5 x^{2}}{4} - 3 x - 5=0$. Bentuk lengkap $(x + \frac{6}{5})^2=- \frac{64}{25}$, diskriminan $-16$. Solusi $\emptyset$.

69. Bentuk nol $6 x^{2} - 2 x - 6=0$. Bentuk lengkap $(x - \frac{1}{6})^2=\frac{37}{36}$, diskriminan $148$. Solusi $\left\{\frac{1}{6} - \frac{\sqrt{37}}{6}, \frac{1}{6} + \frac{\sqrt{37}}{6}\right\}$.

70. Bentuk nol $- \frac{7 x^{2}}{2} - x - 7=0$. Bentuk lengkap $(x + \frac{1}{7})^2=- \frac{97}{49}$, diskriminan $-97$. Solusi $\emptyset$.

71. Bentuk nol $\frac{8 x^{2}}{3} + 8=0$. Bentuk lengkap $(x)^2=-3$, diskriminan $- \frac{256}{3}$. Solusi $\emptyset$.

72. Bentuk nol $- \frac{x^{2}}{2} + x + 9=0$. Bentuk lengkap $(x - 1)^2=19$, diskriminan $19$. Solusi $\left\{1 - \sqrt{19}, 1 + \sqrt{19}\right\}$.

73. Bentuk nol $3 x^{3} + 2 x^{2} + 10 x=0$. Keluarkan faktor monomial terlebih dahulu; selesaikan faktor kuadrat. Solusi $\left\{0\right\}$.

74. Bentuk nol $x^{2} + x - 14=0$. Bentuk lengkap $(x + \frac{1}{2})^2=\frac{57}{4}$, diskriminan $57$. Solusi $\left\{- \frac{1}{2} + \frac{\sqrt{57}}{2}, - \frac{\sqrt{57}}{2} - \frac{1}{2}\right\}$.

75. Bentuk nol $\frac{5 x^{2}}{3} + 4 x - 3=0$. Bentuk lengkap $(x + \frac{6}{5})^2=\frac{81}{25}$, diskriminan $36$. Solusi $\left\{-3, \frac{3}{5}\right\}$.

76. Bentuk nol $- \frac{3 x^{4}}{2} + 5 x^{3} - 4 x^{2}=0$. Keluarkan faktor monomial terlebih dahulu; selesaikan faktor kuadrat. Solusi $\left\{0, \frac{4}{3}, 2\right\}$.

77. Bentuk nol $7 x^{2} + 6 x + 5=0$. Bentuk lengkap $(x + \frac{3}{7})^2=- \frac{26}{49}$, diskriminan $-104$. Solusi $\emptyset$.

78. Bentuk nol $- 4 x^{2} - 6 x + 6=0$. Bentuk lengkap $(x + \frac{3}{4})^2=\frac{33}{16}$, diskriminan $132$. Solusi $\left\{- \frac{3}{4} + \frac{\sqrt{33}}{4}, - \frac{\sqrt{33}}{4} - \frac{3}{4}\right\}$.

79. Bentuk nol $\frac{2 x^{2}}{3} - 5 x + 7=0$. Bentuk lengkap $(x - \frac{15}{4})^2=\frac{57}{16}$, diskriminan $\frac{19}{3}$. Solusi $\left\{\frac{15}{4} - \frac{\sqrt{57}}{4}, \frac{\sqrt{57}}{4} + \frac{15}{4}\right\}$.

80. Bentuk nol $- \frac{3 x^{2}}{4} - 4 x - 8=0$. Bentuk lengkap $(x + \frac{8}{3})^2=- \frac{32}{9}$, diskriminan $-8$. Solusi $\emptyset$.

81. Bentuk nol $4 x^{3} - 3 x^{2} - 9 x=0$. Keluarkan faktor monomial terlebih dahulu; selesaikan faktor kuadrat. Solusi $\left\{0, \frac{3}{8} - \frac{3 \sqrt{17}}{8}, \frac{3}{8} + \frac{3 \sqrt{17}}{8}\right\}$.

82. Bentuk nol $- \frac{5 x^{2}}{2} - 2 x - 10=0$. Bentuk lengkap $(x + \frac{2}{5})^2=- \frac{96}{25}$, diskriminan $-96$. Solusi $\emptyset$.

83. Bentuk nol $x^{2} + 3 x - 3=0$. Bentuk lengkap $(x + \frac{3}{2})^2=\frac{21}{4}$, diskriminan $21$. Solusi $\left\{- \frac{3}{2} + \frac{\sqrt{21}}{2}, - \frac{\sqrt{21}}{2} - \frac{3}{2}\right\}$.

84. Bentuk nol $3 - \frac{7 x^{2}}{4}=0$. Bentuk lengkap $(x)^2=\frac{12}{7}$, diskriminan $21$. Solusi $\left\{- \frac{2 \sqrt{21}}{7}, \frac{2 \sqrt{21}}{7}\right\}$.

85. Bentuk nol $8 x^{2} + x + 4=0$. Bentuk lengkap $(x + \frac{1}{16})^2=- \frac{127}{256}$, diskriminan $-127$. Solusi $\emptyset$.

86. Bentuk nol $- x^{2} + 2 x - 5=0$. Bentuk lengkap $(x - 1)^2=-4$, diskriminan $-16$. Solusi $\emptyset$.

87. Bentuk nol $x^{4} + 3 x^{3} - 6 x^{2}=0$. Keluarkan faktor monomial terlebih dahulu; selesaikan faktor kuadrat. Solusi $\left\{0, - \frac{3}{2} + \frac{\sqrt{33}}{2}, - \frac{\sqrt{33}}{2} - \frac{3}{2}\right\}$.

88. Bentuk nol $- x^{2} + 4 x - 7=0$. Bentuk lengkap $(x - 2)^2=-3$, diskriminan $-12$. Solusi $\emptyset$.

89. Bentuk nol $5 x^{3} + 5 x^{2} + 8 x=0$. Keluarkan faktor monomial terlebih dahulu; selesaikan faktor kuadrat. Solusi $\left\{0\right\}$.

90. Bentuk nol $- 3 x^{2} + 6 x + 9=0$. Bentuk lengkap $(x - 1)^2=4$, diskriminan $144$. Solusi $\left\{-1, 3\right\}$.

91. Bentuk nol $\frac{7 x^{2}}{3} - 6 x + 10=0$. Bentuk lengkap $(x - \frac{9}{7})^2=- \frac{129}{49}$, diskriminan $- \frac{172}{3}$. Solusi $\emptyset$.

92. Bentuk nol $x^{2} - x - 10=0$. Bentuk lengkap $(x - \frac{1}{2})^2=\frac{41}{4}$, diskriminan $41$. Solusi $\left\{\frac{1}{2} - \frac{\sqrt{41}}{2}, \frac{1}{2} + \frac{\sqrt{41}}{2}\right\}$.

93. Bentuk nol $2 x^{2} - 4 x - 3=0$. Bentuk lengkap $(x - 1)^2=\frac{5}{2}$, diskriminan $40$. Solusi $\left\{1 - \frac{\sqrt{10}}{2}, 1 + \frac{\sqrt{10}}{2}\right\}$.

94. Bentuk nol $- \frac{3 x^{2}}{2} - 3 x - 4=0$. Bentuk lengkap $(x + 1)^2=- \frac{5}{3}$, diskriminan $-15$. Solusi $\emptyset$.

95. Bentuk nol $\frac{4 x^{2}}{3} - 2 x + 5=0$. Bentuk lengkap $(x - \frac{3}{4})^2=- \frac{51}{16}$, diskriminan $- \frac{68}{3}$. Solusi $\emptyset$.

96. Bentuk nol $- \frac{5 x^{2}}{4} - x + 6=0$. Bentuk lengkap $(x + \frac{2}{5})^2=\frac{124}{25}$, diskriminan $31$. Solusi $\left\{- \frac{2}{5} + \frac{2 \sqrt{31}}{5}, - \frac{2 \sqrt{31}}{5} - \frac{2}{5}\right\}$.

97. Bentuk nol $6 x^{3} + 7 x=0$. Keluarkan faktor monomial terlebih dahulu; selesaikan faktor kuadrat. Solusi $\left\{0\right\}$.

98. Bentuk nol $- \frac{7 x^{4}}{2} + x^{3} - 8 x^{2}=0$. Keluarkan faktor monomial terlebih dahulu; selesaikan faktor kuadrat. Solusi $\left\{0\right\}$.

99. Bentuk nol $\frac{8 x^{2}}{3} + 2 x - 9=0$. Bentuk lengkap $(x + \frac{3}{8})^2=\frac{225}{64}$, diskriminan $100$. Solusi $\left\{- \frac{9}{4}, \frac{3}{2}\right\}$.

100. Puncak $(-2,-1)$, arah bawah; titik $(-4,-9), (-3,-3), (-2,-1), (-1,-3), (0,-9)$.

101. Puncak $(-1,0)$, arah atas; titik $(-3,12), (-2,3), (-1,0), (0,3), (1,12)$.

102. Puncak $(0,1)$, arah bawah; titik $(-2,-15), (-1,-3), (0,1), (1,-3), (2,-15)$.

103. Puncak $(1,2)$, arah atas; titik $(-1,6), (0,3), (1,2), (2,3), (3,6)$.

104. Puncak $(2,3)$, arah bawah; titik $(0,-5), (1,1), (2,3), (3,1), (4,-5)$.

105. Puncak $(3,-2)$, arah atas; titik $(1,10), (2,1), (3,-2), (4,1), (5,10)$.

106. Puncak $(-3,-1)$, arah bawah; titik $(-5,-17), (-4,-5), (-3,-1), (-2,-5), (-1,-17)$.

107. Puncak $(-2,0)$, arah atas; titik $(-4,4), (-3,1), (-2,0), (-1,1), (0,4)$.

108. Seluruh pasangan $m=0$ atau $n=3/5$. Jika $m=0$ setiap $n$; jika $m\ne0$ hanya $n=3/5$.

109. $u=\pm3|a|$, nol jika $a=0$.

110. $m=\pm3|np^3|$.

111. $w=\pm7a^2|b^3|c^4$.

112. $v=\pm|u|$.

113. Jika $b\ne0$, $a^2=|x|y^2|z|^3/b^4$. Jika $b=0$, semua $a^2\ge0$ hanya jika $xyz=0$, selain itu kosong.

114. $x=3b\pm2|b|$, sama dengan $b,5b$.

115. $s>0$: $-7\pm\sqrt s$; $s=0$: −7; $s<0$: kosong real.

116. $c\ge0$ memberi $(7\pm\sqrt c)/3$, satu bila nol; $c<0$: kosong real.

117. $m=(-9\pm\sqrt3|a|)/5$, berimpit bila $a=0$.

118. $2n^2-8n+30=0$, $\Delta=64-240<0$, jadi tidak ada penerimaan 870. Laba tidak ditentukan tanpa biaya.

119. 4 ppm; $3t^2+2t-20=0$, akar positif $(-1+\sqrt{61})/3\approx2.27$ tahun.

120. $(20+2d)(8+2d)=280$ memberi $d^2+14d-30=0$; $d=-7+\sqrt{79}$ m.

121. 112,176 kaki; $t^2-5t-7=0$, waktu positif $(5+\sqrt{53})/2$ detik.

122. $4w^2+3w-76=0$ memberi $w=4$, panjang 19 m.

123. $h(h+2)=60$, tinggi $-1+\sqrt{61}$ cm, alas $1+\sqrt{61}$ cm.

124. 15,16 atau −16,−15.

125. −21,−20.

126. $s=8+\sqrt{15}$ cm, syarat $s>8$.

127. 8 inci $=2/3$ kaki. $w(w+2/3)=46$; $3w^2+2w-138=0$, lebar $(-1+\sqrt{415})/3$, panjang $(1+\sqrt{415})/3$ kaki.

128. $x^2(2x^2+3x-1)=0$; nol atau $(-3\pm\sqrt{17})/4$.

129. Keduanya puncak $(0,5/2)$; titik pada $x=\pm1$ masing-masing $7/2,3/2$; bukaan atas dan bawah.

130. $a=(7+1)/4=2$, $y=2(x+4)^2-1$.

131. $a=-3$, $y=-3(x-3)^2+4$.

## 7. Ujian kompetensi (35 soal)

Soal 1–2 koefisien, 3–11 faktor dan faktor nol, 12–18 ekstraksi, 19–25 formula, 26–27 completing square, 28–30 aplikasi, 31–33 grafik maju, 34–35 grafik balik. Ilustrasi asli ujian untuk 34–35:

![Dua grafik ujian, titik puncak dan titik lain ditunjukkan pada kisi.](assets/parabola-e10-exam.svg)

1. Koefisien baku $6 x^{2} - 3 x + 1=x - 2$.

2. Koefisien baku $7 x^{2} - 3 x + 2=0$.

3. Selesaikan dengan sifat faktor nol $6 x^{2} - 3 x - 3=0$.

4. Selesaikan dengan sifat faktor nol $\left(2 x + 2\right) \left(3 x - 4\right)=0$.

5. Selesaikan dengan sifat faktor nol $x \left(2 x - 3\right)=0$.

6. Selesaikan dengan faktor $\left(x + 4\right)^{2}=0$.

7. Selesaikan dengan faktor $\left(2 x + 5\right) \left(3 x - 7\right)=0$.

8. Selesaikan dengan faktor $x \left(2 x - 6\right)=0$.

9. Selesaikan dengan faktor $6 x^{2} + 3 x - 63=0$.

10. Selesaikan dengan faktor $\left(x + 8\right)^{2}=0$.

11. Selesaikan dengan faktor $x \left(2 x - 9\right)=0$.

12. Selesaikan dengan ekstraksi $2 \left(x - 1\right)^{2}=6$.

13. Selesaikan dengan ekstraksi $3 \left(x - 2\right)^{2}=12$.

14. Selesaikan dengan ekstraksi $4 \left(x - 3\right)^{2}=20$.

15. Selesaikan dengan ekstraksi $\left(x - 4\right)^{2}=6$.

16. Selesaikan dengan ekstraksi $2 \left(x - 5\right)^{2}=14$.

17. Selesaikan dengan ekstraksi $3 \left(x - 6\right)^{2}=24$.

18. Selesaikan dengan ekstraksi $4 \left(x - 7\right)^{2}=8$.

19. Selesaikan dengan rumus umum $2 x^{2} - 3 x - 3=0$.

20. Selesaikan dengan rumus umum $3 x^{2} - 2 x + 4=0$.

21. Selesaikan dengan rumus umum $4 x^{2} - x - 5=0$.

22. Selesaikan dengan rumus umum $x^{2} + 6=0$.

23. Selesaikan dengan rumus umum $2 x^{2} + x - 2=0$.

24. Selesaikan dengan rumus umum $3 x^{2} + 2 x + 3=0$.

25. Selesaikan dengan rumus umum $4 x^{2} + 3 x - 4=0$.

26. Selesaikan dengan melengkapkan kuadrat $4 x^{2} - 8 x - 5=0$.

27. Selesaikan dengan melengkapkan kuadrat $5 x^{2} - 9 x - 5=0$.

28. Dua integer ganjil berurutan berproduk 255.

29. Konsentrasi hipotetis $A(t)=0.5t^2+0.2t+2.3$. Nilai kini dan kapan $A=6.5$?

30. Panjang 6 inci lebih dari lebar, luas 90 kaki². Tentukan dimensi.

31. Gambar $y=x^2-5$.

32. Gambar $y=(x-4)^2$.

33. Gambar $y=(x+2)^2+4$.

34. Tentukan persamaan Grafik A pada ilustrasi ujian.

35. Tentukan persamaan Grafik B pada ilustrasi ujian.

## 8. Pembahasan ujian (buka sesudah selesai)

1. $(a,b,c)=(6,-4,3)$.

2. $(a,b,c)=(7,-3,2)$.

3. Bentuk nol $6 x^{2} - 3 x - 3=0$. Bentuk lengkap $(x - \frac{1}{4})^2=\frac{9}{16}$, diskriminan $81$. Solusi $\left\{- \frac{1}{2}, 1\right\}$.

4. Bentuk nol $6 x^{2} - 2 x - 8=0$. Bentuk lengkap $(x - \frac{1}{6})^2=\frac{49}{36}$, diskriminan $196$. Solusi $\left\{-1, \frac{4}{3}\right\}$.

5. Bentuk nol $2 x^{2} - 3 x=0$. Bentuk lengkap $(x - \frac{3}{4})^2=\frac{9}{16}$, diskriminan $9$. Solusi $\left\{0, \frac{3}{2}\right\}$.

6. Bentuk nol $x^{2} + 8 x + 16=0$. Faktor $\left(x + 4\right)^{2}$. Solusi $\left\{-4\right\}$.

7. Bentuk nol $6 x^{2} + x - 35=0$. Faktor $\left(2 x + 5\right) \left(3 x - 7\right)$. Solusi $\left\{- \frac{5}{2}, \frac{7}{3}\right\}$.

8. Bentuk nol $2 x^{2} - 6 x=0$. Faktor $2 x \left(x - 3\right)$. Solusi $\left\{0, 3\right\}$.

9. Bentuk nol $6 x^{2} + 3 x - 63=0$. Faktor $3 \left(x - 3\right) \left(2 x + 7\right)$. Solusi $\left\{- \frac{7}{2}, 3\right\}$.

10. Bentuk nol $x^{2} + 16 x + 64=0$. Faktor $\left(x + 8\right)^{2}$. Solusi $\left\{-8\right\}$.

11. Bentuk nol $2 x^{2} - 9 x=0$. Faktor $x \left(2 x - 9\right)$. Solusi $\left\{0, \frac{9}{2}\right\}$.

12. Bentuk nol $2 x^{2} - 4 x - 4=0$. Isolasi $(x - 1)^2=3$; ambil kedua tanda bila positif. Solusi $\left\{1 - \sqrt{3}, 1 + \sqrt{3}\right\}$.

13. Bentuk nol $3 x^{2} - 12 x=0$. Isolasi $(x - 2)^2=4$; ambil kedua tanda bila positif. Solusi $\left\{0, 4\right\}$.

14. Bentuk nol $4 x^{2} - 24 x + 16=0$. Isolasi $(x - 3)^2=5$; ambil kedua tanda bila positif. Solusi $\left\{3 - \sqrt{5}, \sqrt{5} + 3\right\}$.

15. Bentuk nol $x^{2} - 8 x + 10=0$. Isolasi $(x - 4)^2=6$; ambil kedua tanda bila positif. Solusi $\left\{4 - \sqrt{6}, \sqrt{6} + 4\right\}$.

16. Bentuk nol $2 x^{2} - 20 x + 36=0$. Isolasi $(x - 5)^2=7$; ambil kedua tanda bila positif. Solusi $\left\{5 - \sqrt{7}, \sqrt{7} + 5\right\}$.

17. Bentuk nol $3 x^{2} - 36 x + 84=0$. Isolasi $(x - 6)^2=8$; ambil kedua tanda bila positif. Solusi $\left\{6 - 2 \sqrt{2}, 2 \sqrt{2} + 6\right\}$.

18. Bentuk nol $4 x^{2} - 56 x + 188=0$. Isolasi $(x - 7)^2=2$; ambil kedua tanda bila positif. Solusi $\left\{7 - \sqrt{2}, \sqrt{2} + 7\right\}$.

19. Bentuk nol $2 x^{2} - 3 x - 3=0$. Bentuk lengkap $(x - \frac{3}{4})^2=\frac{33}{16}$, diskriminan $33$. Solusi $\left\{\frac{3}{4} - \frac{\sqrt{33}}{4}, \frac{3}{4} + \frac{\sqrt{33}}{4}\right\}$.

20. Bentuk nol $3 x^{2} - 2 x + 4=0$. Bentuk lengkap $(x - \frac{1}{3})^2=- \frac{11}{9}$, diskriminan $-44$. Solusi $\emptyset$.

21. Bentuk nol $4 x^{2} - x - 5=0$. Bentuk lengkap $(x - \frac{1}{8})^2=\frac{81}{64}$, diskriminan $81$. Solusi $\left\{-1, \frac{5}{4}\right\}$.

22. Bentuk nol $x^{2} + 6=0$. Bentuk lengkap $(x)^2=-6$, diskriminan $-24$. Solusi $\emptyset$.

23. Bentuk nol $2 x^{2} + x - 2=0$. Bentuk lengkap $(x + \frac{1}{4})^2=\frac{17}{16}$, diskriminan $17$. Solusi $\left\{- \frac{1}{4} + \frac{\sqrt{17}}{4}, - \frac{\sqrt{17}}{4} - \frac{1}{4}\right\}$.

24. Bentuk nol $3 x^{2} + 2 x + 3=0$. Bentuk lengkap $(x + \frac{1}{3})^2=- \frac{8}{9}$, diskriminan $-32$. Solusi $\emptyset$.

25. Bentuk nol $4 x^{2} + 3 x - 4=0$. Bentuk lengkap $(x + \frac{3}{8})^2=\frac{73}{64}$, diskriminan $73$. Solusi $\left\{- \frac{3}{8} + \frac{\sqrt{73}}{8}, - \frac{\sqrt{73}}{8} - \frac{3}{8}\right\}$.

26. Bentuk nol $4 x^{2} - 8 x - 5=0$. Bentuk lengkap $(x - 1)^2=\frac{9}{4}$, diskriminan $144$. Solusi $\left\{- \frac{1}{2}, \frac{5}{2}\right\}$.

27. Bentuk nol $5 x^{2} - 9 x - 5=0$. Bentuk lengkap $(x - \frac{9}{10})^2=\frac{181}{100}$, diskriminan $181$. Solusi $\left\{\frac{9}{10} - \frac{\sqrt{181}}{10}, \frac{9}{10} + \frac{\sqrt{181}}{10}\right\}$.

28. 15,17 atau −17,−15; semua ganjil dan produk benar.

29. 2.3 ppm; $5t^2+2t-42=0$; waktu $(-1+\sqrt{211})/5$ tahun, akar negatif ditolak.

30. 6 inci = 1/2 kaki; $2w^2+w-180=0$. Lebar $(-1+\sqrt{1441})/4$, panjang $(1+\sqrt{1441})/4$ kaki.

31. Puncak $(0,-5)$; titik $(\pm1,-4),(\pm2,-1),(\pm3,4)$; bukaan atas.

32. Puncak $(4,0)$, titik $(3,1),(5,1),(2,4),(6,4)$; bukaan atas.

33. Puncak $(-2,4)$; titik $(-3,5),(-1,5),(-4,8),(0,8)$. Ke atas.

34. Puncak $(-1,3)$ dan titik $(0,4)$; $a=1$, $y=(x+1)^2+3$.

35. Puncak $(2,-1)$ dan titik $(3,-3)$; $a=-2$, $y=-2(x-2)^2-1$.

## 9. Remediasi

Target 31 benar dari 35. Butir 1–2: ulangi 4.3 A jika salah koefisien; 3–11: 4.3 A jika kehilangan akar nol atau mengira produk selain nol bisa dipisahkan; 12–18: 4.3 B jika salah tanda, domain akar atau kelompok; 19–27: 4.3 B–C untuk derivasi formula, kelas diskriminan dan solusi; 28–30: 4.3 D bila lupa konversi satuan atau kelayakan; 31–35: 4.3 E bila salah skala, puncak atau translasi.

Syarat penting: tidak membenarkan jawaban sumber bila bertentangan dengan definisi dan tidak mengklaim lulus hanya karena membaca solusi. Selanjutnya paket dan materi sistem persamaan linear serta jembatan aljabar yang masih terbuka sesuai peta Basic Math.
