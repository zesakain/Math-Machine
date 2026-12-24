# Bab 4.3 B — Ekstraksi akar dan melengkapkan kuadrat

**Prasyarat:** akar utama Bab 3.3, identitas kuadrat Bab 3.1 C, persamaan faktorisasi Bab 4.3 A.

## 1. Ekstraksi adalah operasi untuk mencari seluruh solusi

**Extraction** (ekstraksi) berasal dari Latin *extrahere*, menarik keluar. Dalam metode ekstraksi akar, kita mengisolasi suatu bentuk kuadrat dan menentukan semua nilai yang kuadratnya adalah nilai tertentu. Bukan sekadar menghitung akar utama pada kalkulator.

Jika $u^2=K$ dalam real:

- $K>0$: $u=\sqrt K$ atau $u=-\sqrt K$;
- $K=0$: $u=0$ saja;
- $K<0$: tidak ada solusi real.

**Bukti:** untuk $K\ge0$, $u^2-K=(u-\sqrt K)(u+\sqrt K)$, sehingga faktor nol memberi kedua calon dan keduanya memenuhi persamaan. Jika $K<0$, sifat $u^2\ge0$ untuk setiap real menolak kesetaraan. Perhatikan kuadrat nonnegatif, bukan selalu positif: $0^2=0$.

Simbol $\sqrt K$ secara definisi menunjuk akar utama nonnegatif. Simbol $\pm\sqrt K$ adalah notasi ringkas bagi dua ekspresi, yang berimpit saat $K=0$. Menulis $\sqrt{u^2}=u$ tanpa syarat salah; yang benar $|u|$. Dari $u^2=K$ diperoleh $|u|=\sqrt K$, lalu dua cabang bila positif. Tidak boleh menghapus tanda negatif begitu saja.

## 2. Dari bentuk sederhana ke koefisien berbeda

### 2.1 Pangkat dua saja

$x^2=64$ memberi $x=\pm8$; cek kedua kuadrat 64. $x^2=20$ memberi $x=\pm2\sqrt5$. Jangan mengganti akar dengan desimal jika diminta bentuk eksak. $x^2+6=0$ berarti $x^2=-6$, kosong pada real. $x^2=0$ memberi tepat satu solusi.

### 2.2 Koefisien bukan satu

```math
49a^2=81\Longleftrightarrow a^2=\frac{81}{49}\Longleftrightarrow a=\pm\frac97.
```

Cek: $49(9/7)^2=49(81/49)=81$; dengan tanda minus hasil sama. Jangan menguadratkan ulang $81/49$ setelah itu. Pada contoh sumber serupa 10.19 satu baris perhitungan cek mencetak pecahan kuadrat lagi; operasi yang benar adalah $49$ kali hasil kuadrat, tanpa kuadrat kedua.

```math
-6x^2+42=0\Longleftrightarrow -6x^2=-42\Longleftrightarrow x^2=7,
```

jadi $x=\pm\sqrt7$. Pembagian bilangan negatif tidak membalik tanda kesamaan; ini bukan pertidaksamaan.

Untuk $A x^2+B=0$ dengan parameter, jika $A\ne0$ kita gunakan $K=-B/A$. Jika $A=0,B=0$, setiap real; jika $A=0,B\ne0$, tak ada. Ini mencegah pembagian nol saat koefisien bisa berubah.

### 2.3 Target literal dan pangkat simbolik

$z^2=9p^2$ memberi $\pm3|p|$. Himpunan yang sama dapat ditulis $\pm3p$ karena tanda $\pm$ sudah mencakup kedua cabang untuk setiap real $p$. Jika $p=0$, hanya 0. Namun $\sqrt{9p^2}=3|p|$, tidak selalu $3p$.

Bila $w^2=15 a^2 b^6$, maka $w=\pm\sqrt{15}|ab^3|$, atau $\pm ab^3\sqrt{15}$ sebagai himpunan. Untuk $u^2=5r^2s^3$, perhatian tambahan: jika $r=0$ (atau $s=0$), $u=0$ tanpa perlu membatasi tanda $s$. Jika $r\ne0$ dan $s>0$, $u=\pm |r|s\sqrt{5s}$. Jika $r\ne0,s<0$, tak ada solusi real. Ini syarat yang hilang bila langsung mengekstrak $\sqrt{s}$ pada setiap kasus.

$4p^2q^2=64p^2$ untuk $q$ menghasilkan dua kasus: $p=0$ memberi setiap real $q$, $p\ne0$ memberi $q=\pm4$. Pembagian faktor $p^2$ tanpa memisahkan nol membuang kasus penuh. Sumber 10.162 memerlukan cabang ini juga.

## 3. Kuadrat suatu kelompok

```math
3(x-5)^2=42.
```

Bagi 3: $(x-5)^2=14$. Maka $x-5=\pm\sqrt{14}$, $x=5\pm\sqrt{14}$. Perhatikan kita mengambil akar dari seluruh kelompok, bukan dari suku-suku terpisah. Jika $(x+7)^2=0$, $x=-7$. Jika $(x-1)^2=-3$, kosong.

Untuk $(px+q)^2=K$, bila $p\ne0$ dan $K\ge0$, hasil $x=(-q+\sqrt K)/p$ atau $(-q-\sqrt K)/p$. Jika $K<0$, kosong. Bila $p=0$, persamaan menjadi $q^2=K$: seluruh real jika benar, kosong jika tidak. 

Untuk $(x-a)^2=b^2$, set solusi $a+b,a-b$ karena $\sqrt{b^2}=|b|$ dan tanda $\pm$ menyerap tanda $b$. Untuk $(x+c)^2=d$ tanpa kuadrat pada parameter kanan, ada syarat $d\ge0$. Jika $d<0$, tak ada. Jangan menulis akar bilangan negatif seolah-olah real.

## 4. Kalkulator dan pembulatan

Contoh $17x^2=237$, maka $x=\pm\sqrt{237/17}\approx\pm3.7338$. Bulatkan ke perseratus menjadi $\pm3.73$. Dengan kalkulator: masukkan (237 ÷ 17), kemudian akar, simpan digit penuh hingga akhir. Negatifnya adalah lawan dari hasil positif, bukan akar utama kalkulator yang kedua.

Contoh koefisien desimal: $0.08x^2=1.7$. Ubah menjadi rasional eksak $x^2=85/4$, maka $x=\pm\sqrt{85}/2\approx\pm4.61$. Nilai pendekatan tidak memenuhi persamaan asli tepat; cek toleransi numerik dan laporkan tanda $\approx$, bukan $=$. Untuk desimal yang sangat dekat dari nol, pembulatan prematur dapat mengubah tanda radikan; pertahankan bentuk eksak.

## 5. Mengapa perlu melengkapkan kuadrat?

$y^2+7y-2=0$ tidak langsung berbentuk $(\text{kelompok})^2=K$. Metode **completing the square** (melengkapkan kuadrat) artinya menambahkan suku yang diperlukan agar suatu binomial menjadi kuadrat sempurna. Ini bukan perintah untuk menguadratkan setiap suku persamaan. 

Identitas $(x+h)^2=x^2+2hx+h^2$. Jika diberikan $x^2+Bx$, cocokkan koefisien tengah $2h=B$, sehingga $h=B/2$ dan satu-satunya konstanta pelengkap adalah $B^2/4$. 

```math
x^2+Bx+\left(\frac B2\right)^2=\left(x+\frac B2\right)^2.
```

Intuisi geometri untuk $x,h\ge0$: petak $x\times x$ ditambah dua petak $x\times h$ masih kurang satu petak kecil $h\times h$ agar menjadi persegi besar sisi $x+h$. Ilustrasi teks:

```text
+-------------+----+
|             |    |
|     x²      | xh |
|             |    |
+-------------+----+
|     xh      | h² |
+-------------+----+
```

Ilustrasi tidak berlaku sebagai panjang negatif, tetapi identitas aljabar berlaku bagi setiap real karena distribusi. Jadi bukti simbolik lebih umum daripada analogi gambar.

Contoh isian:
- $u^2+14u$ dilengkapi $49$, menjadi $(u+7)^2$.
- $u^2-9u$ dilengkapi $81/4$, menjadi $(u-9/2)^2$.
- $u^2+(3/5)u$ dilengkapi $9/100$.
- $u^2+0u$ dilengkapi 0.
- $2u^2+5u$ tidak langsung menggunakan setengah 5 sebagai pelengkap; normalisasi dulu dengan membagi seluruh persamaan oleh 2.

## 6. Metode langkah demi langkah

1. Pindahkan konstanta ke kanan; jika dua ruas polinomial, ubah dulu ke bentuk baku.
2. Bagi **setiap suku** dengan koefisien utama $a\ne0$ supaya koefisien $x^2$ adalah 1.
3. Ambil setengah koefisien linear baru, kuadratkan, tambahkan pada **kedua ruas**.
4. Faktorkan ruas kiri menjadi satu kuadrat.
5. Gunakan tiga kasus ekstraksi, selesaikan kedua cabang dan cek persamaan asli.

### 6.1 Monik, rasional, irasional

$x^2+10x-11=0$ memberi $x^2+10x=11$. Tambah 25 ke kedua ruas:
$(x+5)^2=36$, maka $x=1,-11$. Cek $1+10-11=0$, $121-110-11=0$.

$x^2-7x+2=0$ memberi $x^2-7x=-2$. Tambahkan $(7/2)^2=49/4$. Maka $(x-7/2)^2=41/4$, sehingga

```math
x=\frac72\pm\frac{\sqrt{41}}2=\frac{7\pm\sqrt{41}}2.
```

Tanda tengah negatif menghasilkan kelompok $x-7/2$, tetapi konstanta pelengkap tetap positif. Perkalian balik atau substitusi eksak dapat memeriksa akar. 

### 6.2 Nonmonik

```math
5x^2-20x-15=0.
```

Pindahkan konstanta: $5x^2-20x=15$; bagi 5: $x^2-4x=3$. Setengah −4 adalah −2; tambahkan 4: $(x-2)^2=7$. Akar $2\pm\sqrt7$. 

```math
-4y^2+12y=-8.
```

Bagi −4: $y^2-3y=2$; tambah $9/4$: $(y-3/2)^2=17/4$. Maka $y=(3\pm\sqrt{17})/2$. Cek tanda saat membagi negatif, termasuk ruas kanan. 

### 6.3 Akar ulang dan tidak ada akar

$x^2-12x+36=0$ langsung $(x-6)^2=0$. Satu nilai 6. $3x^2+6x+12=0$ memberi $x^2+2x=-4$, lalu $(x+1)^2=-3$. Kosong untuk real. 

$x^2+8x=0$ dapat diselesaikan tanpa memfaktorkan: tambahkan 16, $(x+4)^2=16$, akar 0 dan −8. Jika seseorang membagi dengan $x$ pada awal, akar nol hilang. Metode melengkapkan kuadrat mempertahankan kedua akar dengan operasi ekuivalen.

### 6.4 Koefisien pecahan dan desimal; jangan bulatkan tengah

Untuk $1.2x^2-0.6x-0.3=0$, kalikan 10 atau bagi 1.2 dengan nilai rasional eksak. Hasil $x^2-(1/2)x=1/4$. Tambahkan $1/16$: $(x-1/4)^2=5/16$. Jadi $x=(1\pm\sqrt5)/4$. Akar sekitar 0.80901699 dan −0.30901699; ke perseratus 0.81 dan −0.31, ke persepuluh 0.8 dan −0.3. 

Jika koefisien awal pecahan, misalnya $(3/2)x^2+(1/3)x=2$, bagi $(3/2)$ memberi $x^2+(2/9)x=4/3$. Tambah $1/81$: $(x+1/9)^2=109/81$. Solusi $(-1\pm\sqrt{109})/9$. Kalkulator baru digunakan untuk nilai dekat, bukan mengubah struktur.

## 7. Sepuluh review

### 7.1 Review §10.4

- $2(x+3)<3(x-1)$ memberi $x>9$; gambar pada garis bilangan lubang terbuka di 9 dan arsiran ke kanan.
- $\frac{x-2}{x+5}=\frac{x+1}{x-2}$; $x\ne-5,2$. Perkalian silang $(x-2)^2=(x+1)(x+5)$, $-10x=1$, $x=-1/10$.
- $\sqrt{18x^3y^5}\sqrt{2x^3y^3}=6|x|^3y^4$ untuk $xy\ge0$ (termasuk nol). Radikan asli harus nonnegatif; bentuk akhir sendiri tidak memperluas domain.
- $x^2-6x=0$ memberi $0,6$.
- $y^2-10y=-21$ memberi $(y-3)(y-7)=0$, akar 3,7.

### 7.2 Review §10.5

- $15ax-10bx+21ay-14by=(3a-2b)(5x+7y)$.
- $-8\le-2x+2<-2$ memberi $2<x\le5$; lubang terbuka di 2, tertutup di 5, arsir antar keduanya.
- Garis melalui $(2,1),(0,7)$: kemiringan $(1-7)/(2-0)=-3$, potong vertikal 7, persamaan $y=-3x+7$. Cek kedua titik.
- $\frac{(x-5)(x+2)}{(x-3)(x+2)}\frac{(x-3)(x+7)}{(x-5)(x+1)}=(x+7)/(x+1)$; $x\ne3,-2,5,-1$.
- $(x+5)^2=36$ memberi $x=1,-11$ dengan ekstraksi.

Kredit: R2 Ellis–Burzynski §§10.4–10.5 hlm. 742–755, jawaban 800–803. R1 Serge Lang Bab 4 hlm. 83–89 (khusus contoh hlm. 83–85) sudah dibaca untuk derivasi; lemahan langkah $\sqrt{4a^2}=2a$ tanpa tanda mutlak saat $a<0$ pada hlm. 86 akan diperjelas di rumus umum. R1 tetap terbuka sampai bukti rumus, kelas diskriminan, semua keluarga koefisien irasional dan pengantar solusi kompleks selesai. Semua latihan dan penjelasan adalah orisinal.

## 8. Latihan bertingkat (166 soal)

1–36 ekstraksi dasar; 37–64 ekstraksi kelompok; 65–80 pembulatan ekstraksi; 81–124 melengkapkan kuadrat bentuk integer/rasional dan tiga kasus akar; 125–140 melengkapkan kuadrat desimal dan pembulatan; 141–166 formula literal, pelengkap dan review. Kerjakan secara eksak sebelum menghitung desimal. Untuk setiap persamaan, tunjukkan kedua cabang bila ada dan cek.

1. $- 2 x^{2}=-3$.

2. $3 x^{2}=4$.

3. $- 4 x^{2}=-5$.

4. $5 x^{2}=80$.

5. $- 6 x^{2}=-42$.

6. $7 x^{2}=28$.

7. $- x^{2}=-3$. Bulatkan ke perseratus.

8. $2 x^{2}=128$.

9. $- 3 x^{2}=\frac{33}{5}$.

10. $4 x^{2}=48$.

11. $- 5 x^{2}=0$.

12. $6 x^{2}=864$.

13. $- 7 x^{2}=- \frac{105}{4}$.

14. $x^{2}=\frac{16}{5}$. Bulatkan ke perseratus.

15. $- 2 x^{2}=-34$.

16. $3 x^{2}=768$.

17. $- 4 x^{2}=- \frac{76}{3}$.

18. $5 x^{2}=-25$.

19. $- 6 x^{2}=- \frac{126}{5}$.

20. $7 x^{2}=2800$.

21. $- x^{2}=- \frac{23}{2}$. Bulatkan ke perseratus.

22. $2 x^{2}=0$.

23. $- 3 x^{2}=- \frac{75}{4}$.

24. $4 x^{2}=2304$.

25. $- 5 x^{2}=-135$.

26. $6 x^{2}=84$.

27. $- 7 x^{2}=\frac{203}{3}$.

28. $x^{2}=784$. Bulatkan ke perseratus.

29. $- 2 x^{2}=- \frac{62}{5}$.

30. $3 x^{2}=96$.

31. $- 4 x^{2}=-66$.

32. $5 x^{2}=5120$.

33. $- 6 x^{2}=0$.

34. $7 x^{2}=\frac{252}{5}$.

35. $- x^{2}=-37$. Bulatkan ke perseratus.

36. $2 x^{2}=-2592$.

37. $- \left(x + 2\right)^{2}=-2$.

38. $\left(x - 3\right)^{2}=\frac{5}{3}$.

39. $- 4 \left(x - 4\right)^{2}=-6$.

40. $\frac{5 \left(x + 5\right)^{2}}{2}=90$.

41. $- 2 \left(x + 6\right)^{2}=- \frac{8}{3}$.

42. $\left(x - 7\right)^{2}=9$.

43. $- \left(x - 8\right)^{2}=-5$.

44. $\left(x + 9\right)^{2}=9$.

45. $- 4 \left(x + 1\right)^{2}=12$.

46. $\frac{5 \left(x - 2\right)^{2}}{2}=\frac{13}{2}$.

47. $- 2 \left(x - 3\right)^{2}=0$.

48. $\left(x + 4\right)^{2}=49$.

49. $- \left(x + 5\right)^{2}=-8$.

50. $\left(x - 6\right)^{2}=\frac{17}{3}$.

51. $- 4 \left(x - 7\right)^{2}=-18$.

52. $\frac{5 \left(x + 8\right)^{2}}{2}=40$.

53. $- 2 \left(x + 9\right)^{2}=- \frac{20}{3}$.

54. $\left(x - 1\right)^{2}=-21$.

55. $- \left(x - 2\right)^{2}=-11$.

56. $\left(x + 3\right)^{2}=64$.

57. $- 4 \left(x + 4\right)^{2}=-24$.

58. $\frac{5 \left(x - 5\right)^{2}}{2}=0$.

59. $- 2 \left(x - 6\right)^{2}=- \frac{26}{3}$.

60. $\left(x + 7\right)^{2}=25$.

61. $- \left(x + 8\right)^{2}=-14$.

62. $\left(x - 9\right)^{2}=\frac{29}{3}$.

63. $- 4 \left(x - 1\right)^{2}=30$.

64. $\frac{5 \left(x + 2\right)^{2}}{2}=10$.

65. $\frac{3 x^{2}}{100}=\frac{153}{200}$. Bulatkan ke perseratus.

66. $\frac{x^{2}}{25}=\frac{103}{125}$. Bulatkan ke perseratus.

67. $\frac{x^{2}}{20}=\frac{13}{15}$. Bulatkan ke perseratus.

68. $\frac{3 x^{2}}{50}=\frac{9}{10}$. Bulatkan ke perseratus.

69. $\frac{7 x^{2}}{100}=\frac{371}{400}$. Bulatkan ke perseratus.

70. $\frac{2 x^{2}}{25}=\frac{214}{225}$. Bulatkan ke perseratus.

71. $\frac{9 x^{2}}{100}=\frac{243}{250}$. Bulatkan ke perseratus.

72. $\frac{x^{2}}{10}=\frac{109}{110}$. Bulatkan ke perseratus.

73. $\frac{11 x^{2}}{100}=\frac{121}{120}$. Bulatkan ke perseratus.

74. $\frac{3 x^{2}}{25}=\frac{333}{325}$. Bulatkan ke perseratus.

75. $\frac{13 x^{2}}{100}=\frac{26}{25}$. Bulatkan ke perseratus.

76. $\frac{7 x^{2}}{50}=\frac{791}{750}$. Bulatkan ke perseratus.

77. $\frac{3 x^{2}}{20}=\frac{171}{160}$. Bulatkan ke perseratus.

78. $\frac{4 x^{2}}{25}=\frac{92}{85}$. Bulatkan ke perseratus.

79. $\frac{17 x^{2}}{100}=\frac{493}{450}$. Bulatkan ke perseratus.

80. $\frac{9 x^{2}}{50}=\frac{1053}{950}$. Bulatkan ke perseratus.

81. $- x^{2} + 2 x + 3=-2$.

82. $x^{2} - 3 x + 4=-1$.

83. $x^{2} - 4 x - 5=0$.

84. $5 x^{2} + 5 x - 6=1$.

85. $- 3 x^{2} + 6 x - 7=2$.

86. $x^{2} - 7 x + 8=0$.

87. $- \frac{x^{2}}{4} - 8 x + 9=-3$.

88. $2 x^{2} + 9 x + 10=-2$.

89. $x^{2} + 10 x - 2=0$.

90. $\frac{4 x^{2}}{3} - 11 x - 3=0$.

91. $- \frac{5 x^{2}}{4} - 12 x - \frac{139}{5}=1$.

92. $x^{2} + x + 5=0$.

93. $- \frac{7 x^{2}}{2} + 2 x + 6=3$.

94. $\frac{x^{2}}{3} - 3 x + 7=-3$.

95. $x^{2} - 4 x - 8=0$.

96. $3 x^{2} + 5 x - 9=-1$.

97. $- 2 x^{2} + 6 x - 10=0$.

98. $x^{2} - 7 x + 2=0$.

99. $- \frac{3 x^{2}}{2} - 8 x + 3=2$.

100. $7 x^{2} + 9 x + 4=3$.

101. $x^{2} + 10 x - 5=0$.

102. $\frac{2 x^{2}}{3} - 11 x + \frac{347}{8}=-2$.

103. $- \frac{3 x^{2}}{4} - 12 x - 7=-1$.

104. $x^{2} + x + 8=0$.

105. $- \frac{5 x^{2}}{2} + 2 x + 9=1$.

106. $2 x^{2} - 3 x + 10=2$.

107. $x^{2} - 4 x - 2=0$.

108. $x^{2} + 5 x - 3=-3$.

109. $- x^{2} + 6 x - 4=-2$.

110. $x^{2} - 7 x + 5=0$.

111. $- x^{2} - 8 x + 6=0$.

112. $5 x^{2} + 9 x + 7=1$.

113. $x^{2} + 10 x + 25=0$.

114. $\frac{7 x^{2}}{3} - 11 x - 9=3$.

115. $- \frac{x^{2}}{4} - 12 x - 10=-3$.

116. $x^{2} + x + 2=0$.

117. $- \frac{3 x^{2}}{2} + 2 x + 3=-1$.

118. $\frac{4 x^{2}}{3} - 3 x + 4=0$.

119. $x^{2} - 4 x - 5=0$.

120. $6 x^{2} + 5 x - 6=2$.

121. $- \frac{7 x^{2}}{2} + 6 x - 7=3$.

122. $x^{2} - 7 x + 8=0$.

123. $- \frac{x^{2}}{2} - 8 x + 9=-2$.

124. $3 x^{2} + 9 x + \frac{23}{4}=-1$.

125. $- \frac{x^{2}}{5} - \frac{3 x}{10} + \frac{1}{5}=0$. Bulatkan ke perseratus.

126. $\frac{3 x^{2}}{10} - \frac{x}{5} - \frac{3}{10}=0$. Bulatkan ke persepuluh.

127. $- \frac{2 x^{2}}{5} - \frac{x}{10} - \frac{2}{5}=0$.

128. $\frac{x^{2}}{2} + \frac{1}{2}=0$.

129. $- \frac{3 x^{2}}{5} + \frac{x}{10} + \frac{3}{5}=0$. Bulatkan ke perseratus.

130. $\frac{7 x^{2}}{10} + \frac{x}{5} - \frac{7}{10}=0$. Bulatkan ke persepuluh.

131. $- \frac{4 x^{2}}{5} - \frac{2 x}{5} - \frac{4}{5}=0$.

132. $\frac{9 x^{2}}{10} - \frac{3 x}{10} + \frac{9}{10}=0$.

133. $- x^{2} - \frac{x}{5} + \frac{1}{10}=0$. Bulatkan ke perseratus.

134. $\frac{11 x^{2}}{10} - \frac{x}{10} - \frac{1}{5}=0$. Bulatkan ke persepuluh.

135. $- \frac{6 x^{2}}{5} - \frac{3}{10}=0$.

136. $\frac{13 x^{2}}{10} + \frac{x}{10} + \frac{2}{5}=0$.

137. $- \frac{7 x^{2}}{5} + \frac{x}{5} + \frac{1}{2}=0$. Bulatkan ke perseratus.

138. $\frac{3 x^{2}}{2} - \frac{2 x}{5} - \frac{3}{5}=0$. Bulatkan ke persepuluh.

139. $- \frac{8 x^{2}}{5} - \frac{3 x}{10} - \frac{7}{10}=0$.

140. $\frac{17 x^{2}}{10} - \frac{x}{5} + \frac{4}{5}=0$.

141. Tentukan $x$ dari $x^2=16a^2$.

142. Tentukan $u$ dari $u^2=25b^2c^2$.

143. Tentukan $v$ dari $v^2=49p^2q^2r^2$.

144. Tentukan $u$ dari $9u^2=45m^2n^8$.

145. Tentukan $v$ dari $2v^2=14a^2b^5$ untuk semua $a,b$ real.

146. Tentukan $q$ dari $3p^2q^2=75p^2$.

147. Selesaikan $x^2-z^2=0$ untuk $z$.

148. Selesaikan $x^2-z^2=0$ untuk $x$.

149. Selesaikan $(u+4)^2=c$ untuk $u$.

150. Selesaikan $(u-a)^2=b^2$.

151. Selesaikan $(v+c)^2=d^2$.

152. Selesaikan $(px+q)^2=8$ untuk parameter $p,q$.

153. Lengkapi $x^2+18x+\square$.

154. Lengkapi $x^2-11x+\square$.

155. Lengkapi $x^2+(7/4)x+\square$.

156. Lengkapi $3x^2+7x$ menjadi tiga kali kuadrat.

157. Grafik $5(x+1)<2(4x+5)$.

158. Selesaikan $(x-3)/(x+2)=(x+4)/(x-3)$.

159. Sederhanakan $\sqrt{20x^3y^5}\sqrt{5x^3y^3}$.

160. Selesaikan $5z^2-35z=0$.

161. Selesaikan $y^2-12y=-35$.

162. Faktorkan $18ax-12bx+27ay-18by$.

163. Grafik $-10\le-3x+2<-4$.

164. Persamaan garis melalui $(0,-3)$ dan $(4,5)$.

165. Hitung $\frac{(x-6)(x+3)}{(x-4)(x+3)}\cdot\frac{(x+2)(x-4)}{(x-6)(x+7)}$.

166. Selesaikan $(x-4)^2=121$.

## 9. Pembahasan latihan

1. Isolasi $(x)^2=\frac{3}{2}$; solusi $\left\{- \frac{\sqrt{6}}{2}, \frac{\sqrt{6}}{2}\right\}$.

2. Isolasi $(x)^2=\frac{4}{3}$; solusi $\left\{- \frac{2 \sqrt{3}}{3}, \frac{2 \sqrt{3}}{3}\right\}$.

3. Isolasi $(x)^2=\frac{5}{4}$; solusi $\left\{- \frac{\sqrt{5}}{2}, \frac{\sqrt{5}}{2}\right\}$.

4. Isolasi $(x)^2=16$; solusi $\left\{-4, 4\right\}$.

5. Isolasi $(x)^2=7$; solusi $\left\{- \sqrt{7}, \sqrt{7}\right\}$.

6. Isolasi $(x)^2=4$; solusi $\left\{-2, 2\right\}$.

7. Isolasi $(x)^2=3$; solusi $\left\{- \sqrt{3}, \sqrt{3}\right\}$. Pendekatan 1.73, -1.73.

8. Isolasi $(x)^2=64$; solusi $\left\{-8, 8\right\}$.

9. Isolasi $(x)^2=- \frac{11}{5}$; solusi $\emptyset$.

10. Isolasi $(x)^2=12$; solusi $\left\{- 2 \sqrt{3}, 2 \sqrt{3}\right\}$.

11. Isolasi $(x)^2=0$; solusi $\left\{0\right\}$.

12. Isolasi $(x)^2=144$; solusi $\left\{-12, 12\right\}$.

13. Isolasi $(x)^2=\frac{15}{4}$; solusi $\left\{- \frac{\sqrt{15}}{2}, \frac{\sqrt{15}}{2}\right\}$.

14. Isolasi $(x)^2=\frac{16}{5}$; solusi $\left\{- \frac{4 \sqrt{5}}{5}, \frac{4 \sqrt{5}}{5}\right\}$. Pendekatan -1.79, 1.79.

15. Isolasi $(x)^2=17$; solusi $\left\{- \sqrt{17}, \sqrt{17}\right\}$.

16. Isolasi $(x)^2=256$; solusi $\left\{-16, 16\right\}$.

17. Isolasi $(x)^2=\frac{19}{3}$; solusi $\left\{- \frac{\sqrt{57}}{3}, \frac{\sqrt{57}}{3}\right\}$.

18. Isolasi $(x)^2=-5$; solusi $\emptyset$.

19. Isolasi $(x)^2=\frac{21}{5}$; solusi $\left\{- \frac{\sqrt{105}}{5}, \frac{\sqrt{105}}{5}\right\}$.

20. Isolasi $(x)^2=400$; solusi $\left\{-20, 20\right\}$.

21. Isolasi $(x)^2=\frac{23}{2}$; solusi $\left\{- \frac{\sqrt{46}}{2}, \frac{\sqrt{46}}{2}\right\}$. Pendekatan -3.39, 3.39.

22. Isolasi $(x)^2=0$; solusi $\left\{0\right\}$.

23. Isolasi $(x)^2=\frac{25}{4}$; solusi $\left\{- \frac{5}{2}, \frac{5}{2}\right\}$.

24. Isolasi $(x)^2=576$; solusi $\left\{-24, 24\right\}$.

25. Isolasi $(x)^2=27$; solusi $\left\{- 3 \sqrt{3}, 3 \sqrt{3}\right\}$.

26. Isolasi $(x)^2=14$; solusi $\left\{- \sqrt{14}, \sqrt{14}\right\}$.

27. Isolasi $(x)^2=- \frac{29}{3}$; solusi $\emptyset$.

28. Isolasi $(x)^2=784$; solusi $\left\{-28, 28\right\}$. Pendekatan -28.00, 28.00.

29. Isolasi $(x)^2=\frac{31}{5}$; solusi $\left\{- \frac{\sqrt{155}}{5}, \frac{\sqrt{155}}{5}\right\}$.

30. Isolasi $(x)^2=32$; solusi $\left\{- 4 \sqrt{2}, 4 \sqrt{2}\right\}$.

31. Isolasi $(x)^2=\frac{33}{2}$; solusi $\left\{- \frac{\sqrt{66}}{2}, \frac{\sqrt{66}}{2}\right\}$.

32. Isolasi $(x)^2=1024$; solusi $\left\{-32, 32\right\}$.

33. Isolasi $(x)^2=0$; solusi $\left\{0\right\}$.

34. Isolasi $(x)^2=\frac{36}{5}$; solusi $\left\{- \frac{6 \sqrt{5}}{5}, \frac{6 \sqrt{5}}{5}\right\}$.

35. Isolasi $(x)^2=37$; solusi $\left\{- \sqrt{37}, \sqrt{37}\right\}$. Pendekatan 6.08, -6.08.

36. Isolasi $(x)^2=-1296$; solusi $\emptyset$.

37. Isolasi $(x + 2)^2=2$; solusi $\left\{-2 - \sqrt{2}, -2 + \sqrt{2}\right\}$.

38. Isolasi $(x - 3)^2=\frac{5}{3}$; solusi $\left\{3 - \frac{\sqrt{15}}{3}, \frac{\sqrt{15}}{3} + 3\right\}$.

39. Isolasi $(x - 4)^2=\frac{3}{2}$; solusi $\left\{4 - \frac{\sqrt{6}}{2}, \frac{\sqrt{6}}{2} + 4\right\}$.

40. Isolasi $(x + 5)^2=36$; solusi $\left\{-11, 1\right\}$.

41. Isolasi $(x + 6)^2=\frac{4}{3}$; solusi $\left\{-6 - \frac{2 \sqrt{3}}{3}, -6 + \frac{2 \sqrt{3}}{3}\right\}$.

42. Isolasi $(x - 7)^2=9$; solusi $\left\{4, 10\right\}$.

43. Isolasi $(x - 8)^2=5$; solusi $\left\{8 - \sqrt{5}, \sqrt{5} + 8\right\}$.

44. Isolasi $(x + 9)^2=9$; solusi $\left\{-12, -6\right\}$.

45. Isolasi $(x + 1)^2=-3$; solusi $\emptyset$.

46. Isolasi $(x - 2)^2=\frac{13}{5}$; solusi $\left\{2 - \frac{\sqrt{65}}{5}, \frac{\sqrt{65}}{5} + 2\right\}$.

47. Isolasi $(x - 3)^2=0$; solusi $\left\{3\right\}$.

48. Isolasi $(x + 4)^2=49$; solusi $\left\{-11, 3\right\}$.

49. Isolasi $(x + 5)^2=8$; solusi $\left\{-5 - 2 \sqrt{2}, -5 + 2 \sqrt{2}\right\}$.

50. Isolasi $(x - 6)^2=\frac{17}{3}$; solusi $\left\{6 - \frac{\sqrt{51}}{3}, \frac{\sqrt{51}}{3} + 6\right\}$.

51. Isolasi $(x - 7)^2=\frac{9}{2}$; solusi $\left\{7 - \frac{3 \sqrt{2}}{2}, \frac{3 \sqrt{2}}{2} + 7\right\}$.

52. Isolasi $(x + 8)^2=16$; solusi $\left\{-12, -4\right\}$.

53. Isolasi $(x + 9)^2=\frac{10}{3}$; solusi $\left\{-9 - \frac{\sqrt{30}}{3}, -9 + \frac{\sqrt{30}}{3}\right\}$.

54. Isolasi $(x - 1)^2=-21$; solusi $\emptyset$.

55. Isolasi $(x - 2)^2=11$; solusi $\left\{2 - \sqrt{11}, 2 + \sqrt{11}\right\}$.

56. Isolasi $(x + 3)^2=64$; solusi $\left\{-11, 5\right\}$.

57. Isolasi $(x + 4)^2=6$; solusi $\left\{-4 - \sqrt{6}, -4 + \sqrt{6}\right\}$.

58. Isolasi $(x - 5)^2=0$; solusi $\left\{5\right\}$.

59. Isolasi $(x - 6)^2=\frac{13}{3}$; solusi $\left\{6 - \frac{\sqrt{39}}{3}, \frac{\sqrt{39}}{3} + 6\right\}$.

60. Isolasi $(x + 7)^2=25$; solusi $\left\{-12, -2\right\}$.

61. Isolasi $(x + 8)^2=14$; solusi $\left\{-8 - \sqrt{14}, -8 + \sqrt{14}\right\}$.

62. Isolasi $(x - 9)^2=\frac{29}{3}$; solusi $\left\{9 - \frac{\sqrt{87}}{3}, \frac{\sqrt{87}}{3} + 9\right\}$.

63. Isolasi $(x - 1)^2=- \frac{15}{2}$; solusi $\emptyset$.

64. Isolasi $(x + 2)^2=4$; solusi $\left\{-4, 0\right\}$.

65. Isolasi $(x)^2=\frac{51}{2}$; solusi $\left\{- \frac{\sqrt{102}}{2}, \frac{\sqrt{102}}{2}\right\}$. Pendekatan -5.05, 5.05.

66. Isolasi $(x)^2=\frac{103}{5}$; solusi $\left\{- \frac{\sqrt{515}}{5}, \frac{\sqrt{515}}{5}\right\}$. Pendekatan -4.54, 4.54.

67. Isolasi $(x)^2=\frac{52}{3}$; solusi $\left\{- \frac{2 \sqrt{39}}{3}, \frac{2 \sqrt{39}}{3}\right\}$. Pendekatan -4.16, 4.16.

68. Isolasi $(x)^2=15$; solusi $\left\{- \sqrt{15}, \sqrt{15}\right\}$. Pendekatan 3.87, -3.87.

69. Isolasi $(x)^2=\frac{53}{4}$; solusi $\left\{- \frac{\sqrt{53}}{2}, \frac{\sqrt{53}}{2}\right\}$. Pendekatan -3.64, 3.64.

70. Isolasi $(x)^2=\frac{107}{9}$; solusi $\left\{- \frac{\sqrt{107}}{3}, \frac{\sqrt{107}}{3}\right\}$. Pendekatan -3.45, 3.45.

71. Isolasi $(x)^2=\frac{54}{5}$; solusi $\left\{- \frac{3 \sqrt{30}}{5}, \frac{3 \sqrt{30}}{5}\right\}$. Pendekatan -3.29, 3.29.

72. Isolasi $(x)^2=\frac{109}{11}$; solusi $\left\{- \frac{\sqrt{1199}}{11}, \frac{\sqrt{1199}}{11}\right\}$. Pendekatan -3.15, 3.15.

73. Isolasi $(x)^2=\frac{55}{6}$; solusi $\left\{- \frac{\sqrt{330}}{6}, \frac{\sqrt{330}}{6}\right\}$. Pendekatan -3.03, 3.03.

74. Isolasi $(x)^2=\frac{111}{13}$; solusi $\left\{- \frac{\sqrt{1443}}{13}, \frac{\sqrt{1443}}{13}\right\}$. Pendekatan -2.92, 2.92.

75. Isolasi $(x)^2=8$; solusi $\left\{- 2 \sqrt{2}, 2 \sqrt{2}\right\}$. Pendekatan -2.83, 2.83.

76. Isolasi $(x)^2=\frac{113}{15}$; solusi $\left\{- \frac{\sqrt{1695}}{15}, \frac{\sqrt{1695}}{15}\right\}$. Pendekatan -2.74, 2.74.

77. Isolasi $(x)^2=\frac{57}{8}$; solusi $\left\{- \frac{\sqrt{114}}{4}, \frac{\sqrt{114}}{4}\right\}$. Pendekatan -2.67, 2.67.

78. Isolasi $(x)^2=\frac{115}{17}$; solusi $\left\{- \frac{\sqrt{1955}}{17}, \frac{\sqrt{1955}}{17}\right\}$. Pendekatan -2.60, 2.60.

79. Isolasi $(x)^2=\frac{58}{9}$; solusi $\left\{- \frac{\sqrt{58}}{3}, \frac{\sqrt{58}}{3}\right\}$. Pendekatan -2.54, 2.54.

80. Isolasi $(x)^2=\frac{117}{19}$; solusi $\left\{- \frac{3 \sqrt{247}}{19}, \frac{3 \sqrt{247}}{19}\right\}$. Pendekatan -2.48, 2.48.

81. Bagi koefisien utama $-1$, setengah koefisien linear baru $-1$, tambah $1$; $(x - 1)^2=6$. Solusi $\left\{1 - \sqrt{6}, 1 + \sqrt{6}\right\}$.

82. Bagi koefisien utama $1$, setengah koefisien linear baru $- \frac{3}{2}$, tambah $\frac{9}{4}$; $(x - \frac{3}{2})^2=- \frac{11}{4}$. Solusi $\emptyset$.

83. Bagi koefisien utama $1$, setengah koefisien linear baru $-2$, tambah $4$; $(x - 2)^2=9$. Solusi $\left\{-1, 5\right\}$.

84. Bagi koefisien utama $5$, setengah koefisien linear baru $\frac{1}{2}$, tambah $\frac{1}{4}$; $(x + \frac{1}{2})^2=\frac{33}{20}$. Solusi $\left\{- \frac{1}{2} + \frac{\sqrt{165}}{10}, - \frac{\sqrt{165}}{10} - \frac{1}{2}\right\}$.

85. Bagi koefisien utama $-3$, setengah koefisien linear baru $-1$, tambah $1$; $(x - 1)^2=-2$. Solusi $\emptyset$.

86. Bagi koefisien utama $1$, setengah koefisien linear baru $- \frac{7}{2}$, tambah $\frac{49}{4}$; $(x - \frac{7}{2})^2=\frac{17}{4}$. Solusi $\left\{\frac{7}{2} - \frac{\sqrt{17}}{2}, \frac{\sqrt{17}}{2} + \frac{7}{2}\right\}$.

87. Bagi koefisien utama $- \frac{1}{4}$, setengah koefisien linear baru $16$, tambah $256$; $(x + 16)^2=304$. Solusi $\left\{-16 + 4 \sqrt{19}, - 4 \sqrt{19} - 16\right\}$.

88. Bagi koefisien utama $2$, setengah koefisien linear baru $\frac{9}{4}$, tambah $\frac{81}{16}$; $(x + \frac{9}{4})^2=- \frac{15}{16}$. Solusi $\emptyset$.

89. Bagi koefisien utama $1$, setengah koefisien linear baru $5$, tambah $25$; $(x + 5)^2=27$. Solusi $\left\{-5 + 3 \sqrt{3}, - 3 \sqrt{3} - 5\right\}$.

90. Bagi koefisien utama $\frac{4}{3}$, setengah koefisien linear baru $- \frac{33}{8}$, tambah $\frac{1089}{64}$; $(x - \frac{33}{8})^2=\frac{1233}{64}$. Solusi $\left\{\frac{33}{8} - \frac{3 \sqrt{137}}{8}, \frac{33}{8} + \frac{3 \sqrt{137}}{8}\right\}$.

91. Bagi koefisien utama $- \frac{5}{4}$, setengah koefisien linear baru $\frac{24}{5}$, tambah $\frac{576}{25}$; $(x + \frac{24}{5})^2=0$. Solusi $\left\{- \frac{24}{5}\right\}$.

92. Bagi koefisien utama $1$, setengah koefisien linear baru $\frac{1}{2}$, tambah $\frac{1}{4}$; $(x + \frac{1}{2})^2=- \frac{19}{4}$. Solusi $\emptyset$.

93. Bagi koefisien utama $- \frac{7}{2}$, setengah koefisien linear baru $- \frac{2}{7}$, tambah $\frac{4}{49}$; $(x - \frac{2}{7})^2=\frac{46}{49}$. Solusi $\left\{\frac{2}{7} - \frac{\sqrt{46}}{7}, \frac{2}{7} + \frac{\sqrt{46}}{7}\right\}$.

94. Bagi koefisien utama $\frac{1}{3}$, setengah koefisien linear baru $- \frac{9}{2}$, tambah $\frac{81}{4}$; $(x - \frac{9}{2})^2=- \frac{39}{4}$. Solusi $\emptyset$.

95. Bagi koefisien utama $1$, setengah koefisien linear baru $-2$, tambah $4$; $(x - 2)^2=12$. Solusi $\left\{2 - 2 \sqrt{3}, 2 + 2 \sqrt{3}\right\}$.

96. Bagi koefisien utama $3$, setengah koefisien linear baru $\frac{5}{6}$, tambah $\frac{25}{36}$; $(x + \frac{5}{6})^2=\frac{121}{36}$. Solusi $\left\{- \frac{8}{3}, 1\right\}$.

97. Bagi koefisien utama $-2$, setengah koefisien linear baru $- \frac{3}{2}$, tambah $\frac{9}{4}$; $(x - \frac{3}{2})^2=- \frac{11}{4}$. Solusi $\emptyset$.

98. Bagi koefisien utama $1$, setengah koefisien linear baru $- \frac{7}{2}$, tambah $\frac{49}{4}$; $(x - \frac{7}{2})^2=\frac{41}{4}$. Solusi $\left\{\frac{7}{2} - \frac{\sqrt{41}}{2}, \frac{\sqrt{41}}{2} + \frac{7}{2}\right\}$.

99. Bagi koefisien utama $- \frac{3}{2}$, setengah koefisien linear baru $\frac{8}{3}$, tambah $\frac{64}{9}$; $(x + \frac{8}{3})^2=\frac{70}{9}$. Solusi $\left\{- \frac{8}{3} + \frac{\sqrt{70}}{3}, - \frac{\sqrt{70}}{3} - \frac{8}{3}\right\}$.

100. Bagi koefisien utama $7$, setengah koefisien linear baru $\frac{9}{14}$, tambah $\frac{81}{196}$; $(x + \frac{9}{14})^2=\frac{53}{196}$. Solusi $\left\{- \frac{9}{14} - \frac{\sqrt{53}}{14}, - \frac{9}{14} + \frac{\sqrt{53}}{14}\right\}$.

101. Bagi koefisien utama $1$, setengah koefisien linear baru $5$, tambah $25$; $(x + 5)^2=30$. Solusi $\left\{-5 + \sqrt{30}, - \sqrt{30} - 5\right\}$.

102. Bagi koefisien utama $\frac{2}{3}$, setengah koefisien linear baru $- \frac{33}{4}$, tambah $\frac{1089}{16}$; $(x - \frac{33}{4})^2=0$. Solusi $\left\{\frac{33}{4}\right\}$.

103. Bagi koefisien utama $- \frac{3}{4}$, setengah koefisien linear baru $8$, tambah $64$; $(x + 8)^2=56$. Solusi $\left\{-8 - 2 \sqrt{14}, -8 + 2 \sqrt{14}\right\}$.

104. Bagi koefisien utama $1$, setengah koefisien linear baru $\frac{1}{2}$, tambah $\frac{1}{4}$; $(x + \frac{1}{2})^2=- \frac{31}{4}$. Solusi $\emptyset$.

105. Bagi koefisien utama $- \frac{5}{2}$, setengah koefisien linear baru $- \frac{2}{5}$, tambah $\frac{4}{25}$; $(x - \frac{2}{5})^2=\frac{84}{25}$. Solusi $\left\{\frac{2}{5} - \frac{2 \sqrt{21}}{5}, \frac{2}{5} + \frac{2 \sqrt{21}}{5}\right\}$.

106. Bagi koefisien utama $2$, setengah koefisien linear baru $- \frac{3}{4}$, tambah $\frac{9}{16}$; $(x - \frac{3}{4})^2=- \frac{55}{16}$. Solusi $\emptyset$.

107. Bagi koefisien utama $1$, setengah koefisien linear baru $-2$, tambah $4$; $(x - 2)^2=6$. Solusi $\left\{2 - \sqrt{6}, 2 + \sqrt{6}\right\}$.

108. Bagi koefisien utama $1$, setengah koefisien linear baru $\frac{5}{2}$, tambah $\frac{25}{4}$; $(x + \frac{5}{2})^2=\frac{25}{4}$. Solusi $\left\{-5, 0\right\}$.

109. Bagi koefisien utama $-1$, setengah koefisien linear baru $-3$, tambah $9$; $(x - 3)^2=7$. Solusi $\left\{3 - \sqrt{7}, \sqrt{7} + 3\right\}$.

110. Bagi koefisien utama $1$, setengah koefisien linear baru $- \frac{7}{2}$, tambah $\frac{49}{4}$; $(x - \frac{7}{2})^2=\frac{29}{4}$. Solusi $\left\{\frac{7}{2} - \frac{\sqrt{29}}{2}, \frac{\sqrt{29}}{2} + \frac{7}{2}\right\}$.

111. Bagi koefisien utama $-1$, setengah koefisien linear baru $4$, tambah $16$; $(x + 4)^2=22$. Solusi $\left\{-4 + \sqrt{22}, - \sqrt{22} - 4\right\}$.

112. Bagi koefisien utama $5$, setengah koefisien linear baru $\frac{9}{10}$, tambah $\frac{81}{100}$; $(x + \frac{9}{10})^2=- \frac{39}{100}$. Solusi $\emptyset$.

113. Bagi koefisien utama $1$, setengah koefisien linear baru $5$, tambah $25$; $(x + 5)^2=0$. Solusi $\left\{-5\right\}$.

114. Bagi koefisien utama $\frac{7}{3}$, setengah koefisien linear baru $- \frac{33}{14}$, tambah $\frac{1089}{196}$; $(x - \frac{33}{14})^2=\frac{2097}{196}$. Solusi $\left\{\frac{33}{14} - \frac{3 \sqrt{233}}{14}, \frac{33}{14} + \frac{3 \sqrt{233}}{14}\right\}$.

115. Bagi koefisien utama $- \frac{1}{4}$, setengah koefisien linear baru $24$, tambah $576$; $(x + 24)^2=548$. Solusi $\left\{-24 - 2 \sqrt{137}, -24 + 2 \sqrt{137}\right\}$.

116. Bagi koefisien utama $1$, setengah koefisien linear baru $\frac{1}{2}$, tambah $\frac{1}{4}$; $(x + \frac{1}{2})^2=- \frac{7}{4}$. Solusi $\emptyset$.

117. Bagi koefisien utama $- \frac{3}{2}$, setengah koefisien linear baru $- \frac{2}{3}$, tambah $\frac{4}{9}$; $(x - \frac{2}{3})^2=\frac{28}{9}$. Solusi $\left\{\frac{2}{3} - \frac{2 \sqrt{7}}{3}, \frac{2}{3} + \frac{2 \sqrt{7}}{3}\right\}$.

118. Bagi koefisien utama $\frac{4}{3}$, setengah koefisien linear baru $- \frac{9}{8}$, tambah $\frac{81}{64}$; $(x - \frac{9}{8})^2=- \frac{111}{64}$. Solusi $\emptyset$.

119. Bagi koefisien utama $1$, setengah koefisien linear baru $-2$, tambah $4$; $(x - 2)^2=9$. Solusi $\left\{-1, 5\right\}$.

120. Bagi koefisien utama $6$, setengah koefisien linear baru $\frac{5}{12}$, tambah $\frac{25}{144}$; $(x + \frac{5}{12})^2=\frac{217}{144}$. Solusi $\left\{- \frac{5}{12} + \frac{\sqrt{217}}{12}, - \frac{\sqrt{217}}{12} - \frac{5}{12}\right\}$.

121. Bagi koefisien utama $- \frac{7}{2}$, setengah koefisien linear baru $- \frac{6}{7}$, tambah $\frac{36}{49}$; $(x - \frac{6}{7})^2=- \frac{104}{49}$. Solusi $\emptyset$.

122. Bagi koefisien utama $1$, setengah koefisien linear baru $- \frac{7}{2}$, tambah $\frac{49}{4}$; $(x - \frac{7}{2})^2=\frac{17}{4}$. Solusi $\left\{\frac{7}{2} - \frac{\sqrt{17}}{2}, \frac{\sqrt{17}}{2} + \frac{7}{2}\right\}$.

123. Bagi koefisien utama $- \frac{1}{2}$, setengah koefisien linear baru $8$, tambah $64$; $(x + 8)^2=86$. Solusi $\left\{-8 + \sqrt{86}, - \sqrt{86} - 8\right\}$.

124. Bagi koefisien utama $3$, setengah koefisien linear baru $\frac{3}{2}$, tambah $\frac{9}{4}$; $(x + \frac{3}{2})^2=0$. Solusi $\left\{- \frac{3}{2}\right\}$.

125. Bagi koefisien utama $- \frac{1}{5}$, setengah koefisien linear baru $\frac{3}{4}$, tambah $\frac{9}{16}$; $(x + \frac{3}{4})^2=\frac{25}{16}$. Solusi $\left\{-2, \frac{1}{2}\right\}$. Pendekatan -2.00, 0.50.

126. Bagi koefisien utama $\frac{3}{10}$, setengah koefisien linear baru $- \frac{1}{3}$, tambah $\frac{1}{9}$; $(x - \frac{1}{3})^2=\frac{10}{9}$. Solusi $\left\{\frac{1}{3} - \frac{\sqrt{10}}{3}, \frac{1}{3} + \frac{\sqrt{10}}{3}\right\}$. Pendekatan -0.7, 1.4.

127. Bagi koefisien utama $- \frac{2}{5}$, setengah koefisien linear baru $\frac{1}{8}$, tambah $\frac{1}{64}$; $(x + \frac{1}{8})^2=- \frac{63}{64}$. Solusi $\emptyset$.

128. Bagi koefisien utama $\frac{1}{2}$, setengah koefisien linear baru $0$, tambah $0$; $(x)^2=-1$. Solusi $\emptyset$.

129. Bagi koefisien utama $- \frac{3}{5}$, setengah koefisien linear baru $- \frac{1}{12}$, tambah $\frac{1}{144}$; $(x - \frac{1}{12})^2=\frac{145}{144}$. Solusi $\left\{\frac{1}{12} - \frac{\sqrt{145}}{12}, \frac{1}{12} + \frac{\sqrt{145}}{12}\right\}$. Pendekatan -0.92, 1.09.

130. Bagi koefisien utama $\frac{7}{10}$, setengah koefisien linear baru $\frac{1}{7}$, tambah $\frac{1}{49}$; $(x + \frac{1}{7})^2=\frac{50}{49}$. Solusi $\left\{- \frac{1}{7} + \frac{5 \sqrt{2}}{7}, - \frac{5 \sqrt{2}}{7} - \frac{1}{7}\right\}$. Pendekatan 0.9, -1.2.

131. Bagi koefisien utama $- \frac{4}{5}$, setengah koefisien linear baru $\frac{1}{4}$, tambah $\frac{1}{16}$; $(x + \frac{1}{4})^2=- \frac{15}{16}$. Solusi $\emptyset$.

132. Bagi koefisien utama $\frac{9}{10}$, setengah koefisien linear baru $- \frac{1}{6}$, tambah $\frac{1}{36}$; $(x - \frac{1}{6})^2=- \frac{35}{36}$. Solusi $\emptyset$.

133. Bagi koefisien utama $-1$, setengah koefisien linear baru $\frac{1}{10}$, tambah $\frac{1}{100}$; $(x + \frac{1}{10})^2=\frac{11}{100}$. Solusi $\left\{- \frac{1}{10} + \frac{\sqrt{11}}{10}, - \frac{\sqrt{11}}{10} - \frac{1}{10}\right\}$. Pendekatan 0.23, -0.43.

134. Bagi koefisien utama $\frac{11}{10}$, setengah koefisien linear baru $- \frac{1}{22}$, tambah $\frac{1}{484}$; $(x - \frac{1}{22})^2=\frac{89}{484}$. Solusi $\left\{\frac{1}{22} - \frac{\sqrt{89}}{22}, \frac{1}{22} + \frac{\sqrt{89}}{22}\right\}$. Pendekatan -0.4, 0.5.

135. Bagi koefisien utama $- \frac{6}{5}$, setengah koefisien linear baru $0$, tambah $0$; $(x)^2=- \frac{1}{4}$. Solusi $\emptyset$.

136. Bagi koefisien utama $\frac{13}{10}$, setengah koefisien linear baru $\frac{1}{26}$, tambah $\frac{1}{676}$; $(x + \frac{1}{26})^2=- \frac{207}{676}$. Solusi $\emptyset$.

137. Bagi koefisien utama $- \frac{7}{5}$, setengah koefisien linear baru $- \frac{1}{14}$, tambah $\frac{1}{196}$; $(x - \frac{1}{14})^2=\frac{71}{196}$. Solusi $\left\{\frac{1}{14} - \frac{\sqrt{71}}{14}, \frac{1}{14} + \frac{\sqrt{71}}{14}\right\}$. Pendekatan -0.53, 0.67.

138. Bagi koefisien utama $\frac{3}{2}$, setengah koefisien linear baru $- \frac{2}{15}$, tambah $\frac{4}{225}$; $(x - \frac{2}{15})^2=\frac{94}{225}$. Solusi $\left\{\frac{2}{15} - \frac{\sqrt{94}}{15}, \frac{2}{15} + \frac{\sqrt{94}}{15}\right\}$. Pendekatan -0.5, 0.8.

139. Bagi koefisien utama $- \frac{8}{5}$, setengah koefisien linear baru $\frac{3}{32}$, tambah $\frac{9}{1024}$; $(x + \frac{3}{32})^2=- \frac{439}{1024}$. Solusi $\emptyset$.

140. Bagi koefisien utama $\frac{17}{10}$, setengah koefisien linear baru $- \frac{1}{17}$, tambah $\frac{1}{289}$; $(x - \frac{1}{17})^2=- \frac{135}{289}$. Solusi $\emptyset$.

141. $x=\pm4|a|$ (himpunan sama $\pm4a$); jika $a=0$ hanya 0.

142. $u=\pm5|bc|$, sama dengan himpunan $\pm5bc$.

143. $v=\pm7|pqr|$, nol jika salah satu parameter nol.

144. $u=\pm|m|n^4\sqrt5$, himpunan $\pm mn^4\sqrt5$.

145. Jika $a=0$ atau $b=0$, $v=0$. Jika $a\ne0,b>0$, $v=\pm|a|b^2\sqrt{7b}$. Jika $a\ne0,b<0$, tidak ada solusi real.

146. Jika $p=0$, semua $q$; selain itu $q=\pm5$.

147. $z=\pm|x|$, atau himpunan $\pm x$.

148. $x=\pm|z|$, atau himpunan $\pm z$.

149. Jika $c>0$, $u=-4\pm\sqrt c$; jika $c=0$, $u=-4$; jika $c<0$, kosong.

150. $u=a\pm|b|$; sama dengan $a+b,a-b$.

151. $v=-c\pm|d|$; sama dengan $-c\pm d$.

152. Jika $p\ne0$, $x=(-q\pm2\sqrt2)/p$. Jika $p=0$ dan $q^2=8$, semua real; jika $p=0$ lainnya kosong.

153. $81$ karena $(18/2)^2=81$; hasil $(x+9)^2$.

154. $121/4$, hasil $(x-11/2)^2$.

155. $49/64$, hasil $(x+7/8)^2$.

156. Bagi 3 lalu tambah $(7/6)^2=49/36$ di dalam kelompok; pada ekspresi asli tambah $49/12$, menghasilkan $3(x+7/6)^2$.

157. $5x+5<8x+10$, $x>-5/3$; lubang terbuka di −5/3 dan arsir kanan.

158. $x\ne-2,3$; $(x-3)^2=(x+4)(x+2)$ memberi $-12x=-1$, $x=1/12$, sah.

159. $10|x|^3y^4$, domain $xy\ge0$.

160. $5z(z-7)=0$, $z=0,7$.

161. $(y-5)(y-7)=0$, $y=5,7$.

162. $3(3a-2b)(2x+3y)$.

163. $2<x\le4$, terbuka di 2, tertutup di 4, arsir di antaranya.

164. Kemiringan 2, potong vertikal −3, $y=2x-3$.

165. $(x+2)/(x+7)$, $x\ne4,-3,6,-7$.

166. $x=4\pm11$, yaitu 15 dan −7.

## 10. Evaluasi penguasaan (25 soal)

1. $- x^{2} - 2 x - 2=0$.

2. $x^{2} - x + 3=0$.

3. $\frac{4 \left(x - 3\right)^{2}}{7}=\frac{20}{7}$.

4. $\frac{5 x^{2}}{2} + x + 5=0$.

5. $- \frac{x^{2}}{3} + 2 x - 6=0$.

6. $\left(x - 6\right)^{2}=3$.

7. $- \frac{3 x^{2}}{2} - 3 x - 2=0$.

8. $\frac{4 x^{2}}{3} - 2 x + 3=0$.

9. $\frac{10 \left(x - 9\right)^{2}}{7}=\frac{60}{7}$.

10. $\frac{x^{2}}{2} + 5=0$.

11. $- \frac{2 x^{2}}{3} + x - 6=0$.

12. $\frac{13 \left(x - 12\right)^{2}}{7}=\frac{52}{7}$.

13. $- 2 x^{2} + 3 x - 2=0$.

14. $\frac{5 x^{2}}{3} - 3 x + 3=0$.

15. $\frac{16 \left(x - 15\right)^{2}}{7}=\frac{32}{7}$.

16. $x^{2} - x + 5=0$.

17. Jelaskan selisih $\sqrt{u^2}$ dan solusi $x^2=u^2$.

18. Selesaikan $a^2x^2=36a^2$ untuk semua $a$.

19. Selesaikan $w^2=3a^2b^3$ untuk semua real $a,b$.

20. Selesaikan $(x+9)^2=k$.

21. Lengkapi $x^2-(5/3)x$ menjadi kuadrat sempurna.

22. Apa salahnya menambah kuadrat setengah koefisien hanya pada ruas kiri?

23. Mengapa untuk $2x^2+3x=7$ tidak langsung tambah $(3/2)^2$?

24. Selesaikan $2x^2+4x+2=0$ dan jelaskan jumlah akar.

25. Selesaikan $0.06x^2+0.03x+0.06=0$; apakah kalkulator perlu dipakai?

## 11. Pembahasan evaluasi (buka sesudah selesai)

1. Bagi koefisien utama $-1$, setengah koefisien linear baru $1$, tambah $1$; $(x + 1)^2=-1$. Solusi $\emptyset$.

2. Bagi koefisien utama $1$, setengah koefisien linear baru $- \frac{1}{2}$, tambah $\frac{1}{4}$; $(x - \frac{1}{2})^2=- \frac{11}{4}$. Solusi $\emptyset$.

3. Isolasi $(x - 3)^2=5$; solusi $\left\{3 - \sqrt{5}, \sqrt{5} + 3\right\}$.

4. Bagi koefisien utama $\frac{5}{2}$, setengah koefisien linear baru $\frac{1}{5}$, tambah $\frac{1}{25}$; $(x + \frac{1}{5})^2=- \frac{49}{25}$. Solusi $\emptyset$.

5. Bagi koefisien utama $- \frac{1}{3}$, setengah koefisien linear baru $-3$, tambah $9$; $(x - 3)^2=-9$. Solusi $\emptyset$.

6. Isolasi $(x - 6)^2=3$; solusi $\left\{6 - \sqrt{3}, \sqrt{3} + 6\right\}$.

7. Bagi koefisien utama $- \frac{3}{2}$, setengah koefisien linear baru $1$, tambah $1$; $(x + 1)^2=- \frac{1}{3}$. Solusi $\emptyset$.

8. Bagi koefisien utama $\frac{4}{3}$, setengah koefisien linear baru $- \frac{3}{4}$, tambah $\frac{9}{16}$; $(x - \frac{3}{4})^2=- \frac{27}{16}$. Solusi $\emptyset$.

9. Isolasi $(x - 9)^2=6$; solusi $\left\{9 - \sqrt{6}, \sqrt{6} + 9\right\}$.

10. Bagi koefisien utama $\frac{1}{2}$, setengah koefisien linear baru $0$, tambah $0$; $(x)^2=-10$. Solusi $\emptyset$.

11. Bagi koefisien utama $- \frac{2}{3}$, setengah koefisien linear baru $- \frac{3}{4}$, tambah $\frac{9}{16}$; $(x - \frac{3}{4})^2=- \frac{135}{16}$. Solusi $\emptyset$.

12. Isolasi $(x - 12)^2=4$; solusi $\left\{10, 14\right\}$.

13. Bagi koefisien utama $-2$, setengah koefisien linear baru $- \frac{3}{4}$, tambah $\frac{9}{16}$; $(x - \frac{3}{4})^2=- \frac{7}{16}$. Solusi $\emptyset$.

14. Bagi koefisien utama $\frac{5}{3}$, setengah koefisien linear baru $- \frac{9}{10}$, tambah $\frac{81}{100}$; $(x - \frac{9}{10})^2=- \frac{99}{100}$. Solusi $\emptyset$.

15. Isolasi $(x - 15)^2=2$; solusi $\left\{15 - \sqrt{2}, \sqrt{2} + 15\right\}$.

16. Bagi koefisien utama $1$, setengah koefisien linear baru $- \frac{1}{2}$, tambah $\frac{1}{4}$; $(x - \frac{1}{2})^2=- \frac{19}{4}$. Solusi $\emptyset$.

17. Akar utama $\sqrt{u^2}=|u|$; solusi persamaan adalah $\pm|u|$, yang berimpit bila $u=0$.

18. Jika $a=0$ semua real; jika $a\ne0$, $x=\pm6$.

19. $a=0$ atau $b=0$: $w=0$; $a\ne0,b>0$: $w=\pm|a|b\sqrt{3b}$; $a\ne0,b<0$: kosong.

20. $k>0$: $-9\pm\sqrt k$; $k=0$: −9; $k<0$: kosong.

21. Tambah $25/36$, hasil $(x-5/6)^2$.

22. Kesetaraan dapat berubah; operasi yang sama diperlukan pada kedua ruas.

23. Koefisien utama belum 1. Bagi 2, koefisien linear baru $3/2$, setengahnya $3/4$, tambah $9/16$ kedua ruas.

24. Bagi 2, $(x+1)^2=0$, satu akar berbeda −1.

25. Bagi 0.06: $x^2+x/2=-1$; tambah 1/16: $(x+1/4)^2=-15/16$, kosong real. Tak perlu kalkulator.

## 12. Remediasi dan arah berikutnya

Capai 22 dari 25, dengan nomor 17–23 benar pada konsep akar dan operasi. Jika menolak akar negatif ketika $K>0$, ulangi §1; jika koefisien parameter nol diabaikan, ulangi §2–3; bila salah menambah pelengkap, ulangi §5–6; jika salah pembulatan, ulangi §4. Berikutnya derivasi rumus umum: langkah yang sama untuk koefisien abstrak $a,b,c$.
