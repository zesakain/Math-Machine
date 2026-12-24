# Bab 4.3 A — Persamaan kuadrat dan metode faktorisasi

**Prasyarat:** Bab 1.3 A (ekuivalensi), 3.2 (faktorisasi), 3.3–3.4 (akar), 4.2 A (domain).

## 1. Kuadrat bukan sekadar terlihat ada angka 2

Persamaan linear mengandung satu peubah berderajat satu setelah disederhanakan. Persamaan **kuadrat** (*quadratic*, dari Latin *quadratus*, berbentuk persegi) memiliki derajat dua sebagai persamaan polinomial efektif. Ini berkaitan dengan luas persegi dengan sisi $x$, yaitu $x^2$, bukan dengan kewajiban menggambar persegi setiap saat.

Bentuk baku:

```math
ax^2+bx+c=0,\quad a,b,c\in\mathbb R,\quad a\ne0.
```

$a$ adalah koefisien suku kuadrat, $b$ suku linear dan $c$ konstanta; huruf ini hanya nama peran. Jika $a=0$, bentuk turun menjadi linear, identitas atau kontradiksi; $b$ dan $c$ boleh nol. **Root** (akar), dari kata Inggris kuno *rōt*, akar tumbuhan, dalam aljabar berarti nilai yang menghasilkan nol pada polinomial. Akar persamaan bukan selalu operasi mengambil akar kuadrat. 

| Persamaan | Bentuk baku | $(a,b,c)$ atau klasifikasi |
|---|---|---|
| $3x^2+4x-9=0$ | sama | $(3,4,-9)$ |
| $7x^2=0$ | $7x^2+0x+0=0$ | $(7,0,0)$ |
| $4x^2+5=0$ | $4x^2+0x+5=0$ | $(4,0,5)$ |
| $7x^2+2x-8=3x^2+11$ | $4x^2+2x-19=0$ | $(4,2,-19)$ |
| $0=-3x^2+7x-5$ | $-3x^2+7x-5=0$ | $(-3,7,-5)$ |
| $2x^2+5x=x^2+2x^2$ | $-x^2+5x=0$ | $(-1,5,0)$ |
| $4x^2+2=x^2+3x^2+x$ | $-x+2=0$ | linear |
| $x^3+x^2=x^3+4$ | $x^2-4=0$ | $(1,0,-4)$ |
| $1/x+x^2=2$ | bukan persamaan polinomial asli | domain $x\ne0$ |
| $x^2+x+1=x^2+x+1$ | $0=0$ | identitas |

Dalam bentuk $0=P(x)$, kita boleh menukar ruas berdasarkan simetri kesetaraan. Jika memilih memindahkan semua suku ke ruas lain, ketiga koefisien bisa berubah tanda sekaligus. Bentuk baku tidak intrinsik unik sampai pilihan normalisasi (misalnya koefisien utama 1).

Yang tidak berubah adalah himpunan solusi. Persamaan dengan denominator peubah dapat menghasilkan persamaan kuadrat sesudah LCD, tetapi domain asal tetap harus dicatat dan klasifikasi bentuk tertulis tidak sama dengan polinomial hasil.

**Epistemologi:** aturan klasifikasi adalah definisi; sifat jumlah akar adalah teorema. Polinomial berderajat dua belum tentu punya dua akar real; ia bisa punya nol, satu atau dua, dan tidak lebih dari dua (Bab 4.1 F). Kita perlu metode yang membuktikan semua solusi.

## 2. Mengapa faktorisasi berguna? Sifat faktor nol

Misalkan $uv=0$ dalam real. Jika $u=0$, selesai. Jika $u\ne0$, kalikan kedua ruas dengan $1/u$, mendapatkan $v=0$. Sebaliknya, jika salah satu nol, hasil kali nol. 

```math
uv=0\ \Longleftrightarrow\ (u=0\ \text{atau}\ v=0).
```

Kata „atau” inklusif: keduanya dapat nol. Bukan „dan” karena $2\cdot0=0$ walau 2 bukan nol. Untuk banyak faktor, ulangi aturan secara induksi: $uvw=0$ berarti minimal satu faktor nol. Di sistem dengan pembagi nol, aturan ini bisa gagal; misalnya bilangan modulo 6, $2\cdot3$ bersesuaian dengan 0 walau 2 dan 3 bukan nol di sistem itu. Di sini kita bekerja pada real, tempat invers nonnol tersedia.

### 2.1 Ketika bentuk sudah berupa produk

- $-7(x+3)=0$: faktor −7 tidak nol, maka $x=-3$.
- $x(4x+7)=0$: $x=0$ atau $4x+7=0$, yaitu $x=-7/4$.
- $(2x-5)(3x+4)=0$: $x=5/2$ atau $x=-4/3$.
- $(5x-8)^2=0$: $x=8/5$ saja. Dua faktor identik tidak menghasilkan dua nilai berbeda.
- $x(x-6)^2=0$: $x=0$ atau $x=6$. Derajat tiga, tetapi teknik yang sama.

Faktor nol berlaku **jika produk sama dengan nol**. Dari $(x-3)(x+2)=7$ kita tidak dapat mengatakan salah satu faktor nol, karena itu justru membuat hasil 0, bukan 7. Harus pindahkan 7 dulu dan faktorkan polinomial baru jika mungkin.

## 3. Seluruh jalur faktorisasi

1. Pindah semua suku ke satu ruas, sisakan nol di ruas lain; lakukan operasi sama pada kedua ruas.
2. Gabungkan suku sejenis, lalu keluarkan GCF dan faktorkan sisa.
3. Gunakan faktor nol, selesaikan setiap persamaan linear.
4. Gabungkan semua kandidat sebagai himpunan; cek dengan persamaan asli.

### 3.1 Trinomial monik

```math
x^2-9x+20=0.
```

Pasangan dengan hasil kali 20 dan jumlah −9 adalah −4 dan −5. Maka $(x-4)(x-5)=0$. Jadi $x=4,5$. Cek $16-36+20=0$, $25-45+20=0$. Karena identitas faktor nol dua arah, tidak ada akar lain.

### 3.2 Kedua ruas, faktor bersama dan nol

```math
3x^2=15x.
```

Kurangi $15x$: $3x(x-5)=0$. Akar $0,5$. Mengapa tidak membagi langsung dengan $x$? Karena $x=0$ memenuhi persamaan asli, dan pembagian akan membuang solusi itu. Boleh membagi dengan 3 yang pasti nonnol, atau membagi dengan $x$ setelah memisahkan kasus $x=0$.

```math
4x^2-12x=-9.
```

Tambahkan 9: $4x^2-12x+9=(2x-3)^2=0$, jadi $x=3/2$. Periksa ruas kiri $9-18=-9$. Ini akar ulang (multiplicity/multiplisitas, dari keluarga Latin *multiplex*, banyak lipatan), faktor linear diulang dua kali. Himpunan solusi hanya memiliki satu anggota.

### 3.3 Selisih kuadrat dan tanda

```math
-3x^2=-48.
```

Bagi −3: $x^2=16$. Kurangi 16: $(x-4)(x+4)=0$. Solusi $-4,4$. Jika $x^2+16=0$, tidak ada solusi real, karena kuadrat tidak negatif. Ini bukan sekadar gagal menemukan faktor integer: ia mustahil pada seluruh real.

Untuk $x^2=11$, tidak ada faktor linear **rasional**, tetapi kita tahu akar utama real $\sqrt{11}$ ada dari Bab 3.3. Maka $(x-\sqrt{11})(x+\sqrt{11})=0$, akar $\pm\sqrt{11}$. Artinya faktorisasi bergantung kelas koefisien. 

### 3.4 Trinomial nonmonik dan mengapa pasangan AC bekerja

```math
12x^2+7x-10=0.
```

Perkalian ujung $12(-10)=-120$. Cari dua bilangan berjumlah 7 dan berproduk −120: 15 dan −8. Tulis $12x^2+15x-8x-10=3x(4x+5)-2(4x+5)=(3x-2)(4x+5)$. Maka $x=2/3,-5/4$. Cek hasil kali faktor dan substitusi. 

Contoh dengan GCF dulu: $18x^2+27x+9=0$ dibagi 9 menjadi $2x^2+3x+1=(2x+1)(x+1)=0$. Solusi −1/2, −1. Bilangan koefisien utama lebih besar tidak mengubah logika pencarian; faktor dengan koefisien rasional juga dapat ditulis sebagai produk real.

## 4. Membaca faktor linear dengan cepat

Jika $px+q=0$ dan $p\ne0$, kurangi $q$, lalu bagi $p$: $x=-q/p$. Setelah memahami dua langkah, boleh membacanya secara mental, bukan hanya menghafal tanda. 

Contoh $(7x+5)(-3x+8)=0$ memberi $x=-5/7$ dan $x=8/3$. Tanda minus koefisien pada faktor kedua tidak berarti akar negatif. Jika $p=0$ lalu $q=0$, faktor identik nol; seluruh $x$ memenuhi produk, meskipun faktor lainnya nonnol. Jika $p=0$ dan $q\ne0$, faktor konstan tidak menghasilkan kandidat.

## 5. Ketika faktorisasi integer gagal: pisahkan ketidakmampuan metode dari ketidakmungkinan solusi

Pertimbangkan $x^2-4x+1=0$. Tidak ada pasangan integer berjumlah −4 dan berproduk 1. Tetapi dengan melengkapkan kuadrat singkat:

```math
x^2-4x+1=0 \Longleftrightarrow (x-2)^2=3 \Longleftrightarrow x=2\pm\sqrt3.
```

Kedua akar irasional real. Faktor real $(x-2-\sqrt3)(x-2+\sqrt3)$ memang ada. Sebaliknya $x^2-4x+5=0$ memberi $(x-2)^2=-1$, tak ada akar real. Membedakan dua kasus tadi merupakan alasan perlunya metode extraction dan completing square berikutnya. Kunci sumber latihan 10.127 menyatakan tidak ada solusi untuk bentuk $x^2-2x-1$; karena $(x-1)^2=2$, justru ada dua akar real irasional. Kita tidak menyalin soal itu; periksa logika dengan contoh orisinal di atas. 

Contoh monik dengan $x^2+7x+8=0$: pasangan integer gagal; $(x+7/2)^2=17/4$, sehingga akar $(-7\pm\sqrt{17})/2$. Contoh negatif nyata: $5x^2+10x+10=0$ menjadi $(x+1)^2=-1$, tak ada.

## 6. Lebih dari dua faktor, parameter, dan persamaan dua peubah

$3x^3-27x=0$ menjadi $3x(x-3)(x+3)=0$: $x=0,\pm3$. Jangan menamai persamaan ini kuadrat hanya karena di dalamnya ada faktor kuadrat. Derajat keseluruhan tiga. $2x^3+12x^2+18x=0=2x(x+3)^2$ memberi dua nilai berbeda, 0 dan −3.

Pertimbangkan persamaan dua peubah

```math
5m n^2-40mn+30m=0.
```

Faktorkan $5m(n^2-8n+6)=0$. Jika $m=0$, setiap $n$ real sah; jika $m\ne0$, harus $n^2-8n+6=0$. Melengkapkan kuadrat menghasilkan $(n-4)^2=10$, sehingga $n=4\pm\sqrt{10}$. Jika keduanya dianggap peubah, himpunan pasangan adalah seluruh garis $m=0$ dan dua garis $n=4\pm\sqrt{10}$. Jika $m$ parameter tetap, ada kasus koefisien kuadrat nol vs nonnol. Sumber 10.134 memuat bentuk dua-peubah sejenis, jadi jangan diam-diam membagi oleh $m$.

Batas pemahaman: jika bentuk umum $ax^2+bx+c=0$ ditulis dengan $a$ parameter yang bisa nol, kita harus memisahkan $a=0$ (linear atau identitas/kontradiksi). Formula kuadrat yang akan diturunkan nanti hanya berlaku bila $a\ne0$.

## 7. Sepuluh review sumber

### 7.1 Lima review §10.2

- Pengelompokan $15ax-5x+9a-3=(3a-1)(5x+3)$.
- Garis $4x+6y-24=0$: saat $x=0$, $y=4$; saat $y=0$, $x=6$. Gambar dua titik $(0,4),(6,0)$ pada bidang koordinat, tarik garis lurus melalui keduanya. Kemiringan $-2/3$; cek dengan substitusi. Ini review, bukan penutupan seluruh bab garis.
- $\frac1{(x+2)^2}-\frac1{x^2-4}=\frac{-4}{(x+2)^2(x-2)}$ untuk $x\ne\pm2$.
- $\sqrt5(\sqrt3+4)=\sqrt{15}+4\sqrt5$.
- $\sqrt{2x+13}=x+3$. Syarat $x+3\ge0$ dan radikan $\ge0$. Kuadratkan: $2x+13=x^2+6x+9$, jadi $x^2+4x-4=0$. Akar $-2\pm2\sqrt2$; yang negatif lebih kecil dari −3, sehingga hanya $-2+2\sqrt2$ sah. Cek tanda dan substitusi ke asli.

### 7.2 Lima review §10.3

- $(x^3y^2)^3(xy^4)^2=x^{11}y^{14}$.
- $(x^{-3}y^2w^4)^{-2}=x^6/(y^4w^8)$, $x,y,w\ne0$.
- $\frac{x}{(x-3)(x+1)}+\frac1{(x-3)(x-2)}=\frac{x^2-x+1}{(x-3)(x+1)(x-2)}$, $x\ne3,-1,2$.
- $\frac{2/a+1/b}{2/a-1/b}=\frac{2b+a}{2b-a}$, $a,b\ne0,a\ne2b$.
- $(x-9)(4x+7)=0$ memberi $9,-7/4$.

Kredit: R2 Ellis–Burzynski §§10.2–10.3 hlm. 730–742, jawaban 797–800; R1 Serge Lang Bab 4 hlm. 83–89 dibaca utuh untuk orientasi, tetapi kewajiban derivasi formula umum, semua jenis diskriminan dan perluasan bilangan kompleks akan diselesaikan pada bagian berikutnya. Pendekatan bukti faktor nol, batas kelas faktor, kasus parameter, solusi irasional dan pengecekan domain merupakan perluasan.

## 8. Latihan bertingkat (148 soal)

1–30: klasifikasi bentuk efektif dan koefisien baku. 31–60: faktor nol pada produk yang sudah tersedia. 61–102: faktorisasi dari bentuk diperluas. 103–120: kuadrat khusus, tanda, akar irasional dan noncontoh. 121–132: bentuk tingkat lebih tinggi dan solusi real di luar faktor rasional. 133–148: parameter, grafik dan review. Untuk kuadrat tanpa faktor rasional, jelaskan apakah akar real ada melalui melengkapkan kuadrat singkat, sebagaimana §5. Cek jawaban di persamaan asal.

1. Apakah kuadrat? Jika ya, tentukan koefisien baku dari $2 x^{2} - x - 3=0$.

2. Apakah kuadrat? Jika ya, tentukan koefisien baku dari $3 x^{2} + 2 x - 2=0$.

3. Apakah kuadrat? Jika ya, tentukan koefisien baku dari $4 x^{2} - 3 x - 1=3 x + 3$.

4. Apakah kuadrat? Jika ya, tentukan koefisien baku dari $5 x^{2} + 4 x=0$.

5. Apakah kuadrat? Jika ya, tentukan koefisien baku dari $6 x^{2} + 1=0$.

6. Apakah kuadrat? Jika ya, tentukan koefisien baku dari $7 x^{2} + x + 2=2 x$.

7. Apakah kuadrat? Jika ya, tentukan koefisien baku dari $x^{3} + x^{2} - 2 x + 3=x^{3}$.

8. Apakah kuadrat? Jika ya, tentukan koefisien baku dari $2 x^{2} + 3 x + 4=0$.

9. Apakah kuadrat? Jika ya, tentukan koefisien baku dari $3 x^{2} - 4 x - 4=3 x^{2} - 5 x - 2$.

10. Apakah kuadrat? Jika ya, tentukan koefisien baku dari $4 x^{2} - 3=0$.

11. Apakah kuadrat? Jika ya, tentukan koefisien baku dari $5 x^{2} - x - 2=0$.

12. Apakah kuadrat? Jika ya, tentukan koefisien baku dari $6 x^{2} + 2 x - 1=0$.

13. Apakah kuadrat? Jika ya, tentukan koefisien baku dari $7 x^{2} - 3 x=0$.

14. Apakah kuadrat? Jika ya, tentukan koefisien baku dari $x^{3} + x^{2} + 4 x + 1=x^{3}$.

15. Apakah kuadrat? Jika ya, tentukan koefisien baku dari $2 x^{2} + 2=3 x + 3$.

16. Apakah kuadrat? Jika ya, tentukan koefisien baku dari $3 x^{2} + x + 3=0$.

17. Apakah kuadrat? Jika ya, tentukan koefisien baku dari $4 x^{2} - 2 x + 4=0$.

18. Apakah kuadrat? Jika ya, tentukan koefisien baku dari $5 x^{2} + 3 x - 4=5 x^{2} + 2 x - 2$.

19. Apakah kuadrat? Jika ya, tentukan koefisien baku dari $6 x^{2} - 4 x - 3=0$.

20. Apakah kuadrat? Jika ya, tentukan koefisien baku dari $7 x^{2} - 2=0$.

21. Apakah kuadrat? Jika ya, tentukan koefisien baku dari $x^{3} + x^{2} - x - 1=x^{3} + x + 3$.

22. Apakah kuadrat? Jika ya, tentukan koefisien baku dari $2 x^{2} + 2 x=0$.

23. Apakah kuadrat? Jika ya, tentukan koefisien baku dari $3 x^{2} - 3 x + 1=0$.

24. Apakah kuadrat? Jika ya, tentukan koefisien baku dari $4 x^{2} + 4 x + 2=0$.

25. Apakah kuadrat? Jika ya, tentukan koefisien baku dari $5 x^{2} + 3=0$.

26. Apakah kuadrat? Jika ya, tentukan koefisien baku dari $6 x^{2} + x + 4=0$.

27. Apakah kuadrat? Jika ya, tentukan koefisien baku dari $7 x^{2} - 2 x - 4=7 x^{2} - 3 x - 2$.

28. Apakah kuadrat? Jika ya, tentukan koefisien baku dari $x^{3} + x^{2} + 3 x - 3=x^{3}$.

29. Apakah kuadrat? Jika ya, tentukan koefisien baku dari $2 x^{2} - 4 x - 2=0$.

30. Apakah kuadrat? Jika ya, tentukan koefisien baku dari $3 x^{2} - 1=2 x$.

31. $x \left(2 x - 3\right)=0$.

32. $\left(3 x + 4\right) \left(4 x - 1\right)=0$.

33. $\left(4 x - 5\right)^{2}=0$.

34. $x \left(5 x + 6\right) \left(6 x + 1\right)=0$.

35. $x \left(x - 7\right)^{2}=0$.

36. $2 x + 8=0$.

37. $x \left(3 x - 9\right)=0$.

38. $\left(4 x - 2\right) \left(4 x + 10\right)=0$.

39. $\left(5 x - 11\right)^{2}=0$.

40. $6 x^{2} \left(x + 12\right)=0$.

41. $x \left(2 x - 13\right)^{2}=0$.

42. $3 x + 14=0$.

43. $x \left(4 x - 15\right)=0$.

44. $\left(4 x - 3\right) \left(5 x + 16\right)=0$.

45. $\left(x - 17\right)^{2}=0$.

46. $x \left(2 x + 18\right) \left(6 x - 1\right)=0$.

47. $x \left(3 x - 19\right)^{2}=0$.

48. $4 x + 20=0$.

49. $x \left(5 x - 21\right)=0$.

50. $\left(x + 22\right) \left(4 x + 3\right)=0$.

51. $\left(2 x - 23\right)^{2}=0$.

52. $x \left(3 x + 24\right) \left(6 x - 2\right)=0$.

53. $x \left(4 x - 25\right)^{2}=0$.

54. $5 x + 26=0$.

55. $x \left(x - 27\right)=0$.

56. $\left(2 x + 28\right) \left(4 x + 2\right)=0$.

57. $\left(3 x - 29\right)^{2}=0$.

58. $x \left(4 x + 30\right) \left(6 x - 3\right)=0$.

59. $x \left(5 x - 31\right)^{2}=0$.

60. $x + 32=0$.

61. $8 x^{2} + 2 x - 15=- 2 x - 3$.

62. $27 x^{2} - 9 x - 36=0$.

63. $4 x^{2} - 36 x + 79=-1$.

64. $25 x^{2} + 55 x + 30=0$.

65. $108 x^{2} - 214 x + 109=2 x + 1$.

66. $3 x^{2} - 3 x - 168=0$.

67. $8 x^{2} - 107 x + 291=3 - 3 x$.

68. $6 x^{2} + 24 x + 18=0$.

69. $2 x^{2} - 15 x - 64=- x - 4$.

70. $50 x^{2} + 220 x + 242=0$.

71. $120 x^{2} - 139 x + 18=x - 2$.

72. $x^{2} + 8 x + 12=0$.

73. $28 x^{2} - 11 x - 42=3 x$.

74. $9 x^{2} - 60 x - 96=0$.

75. $x^{2} - 12 x + 27=2 - 2 x$.

76. $15 x^{2} + 28 x + 12=0$.

77. $48 x^{2} - 20 x - 38=4$.

78. $3 x^{2} + 12 x - 96=0$.

79. $48 x^{2} - 254 x + 177=2 x - 3$.

80. $27 x^{2} + 180 x + 300=0$.

81. $2 x^{2} - 11 x - 155=- 3 x - 1$.

82. $30 x^{2} - 114 x - 24=0$.

83. $72 x^{2} - 241 x + 73=1 - x$.

84. $x^{2} + 5 x + 6=0$.

85. $8 x^{2} - 31 x + 35=x + 3$.

86. $54 x^{2} + 54 x - 60=0$.

87. $4 x^{2} - 41 x + 116=3 x - 4$.

88. $5 x^{2} + 37 x + 42=0$.

89. $24 x^{2} + 50 x - 114=- 2 x - 2$.

90. $x^{2} + 18 x + 81=0$.

91. $32 x^{2} - 232 x + 360=0$.

92. $15 x^{2} + 61 x + 22=0$.

93. $2 x^{2} + 6 x - 4=2 x + 2$.

94. $105 x^{2} - 18 x - 24=0$.

95. $108 x^{2} - 111 x + 31=4 - 3 x$.

96. $x^{2} + 10 x + 24=0$.

97. $12 x^{2} - 3 x - 73=- x - 3$.

98. $36 x^{2} - 144=0$.

99. $4 x^{2} - 63 x + 251=x - 1$.

100. $50 x^{2} + 160 x + 128=0$.

101. $84 x^{2} - 87 x - 53=3 x + 1$.

102. $3 x^{2} + 18 x - 120=0$.

103. $2 x^{2}=18$.

104. $3 x^{2}=12$.

105. $4 x^{2}=-100$.

106. $5 x^{2}=180$.

107. $x^{2}=7$.

108. $2 x^{2}=-128$.

109. $3 x^{2}=12$.

110. $4 x^{2}=12$.

111. $5 x^{2}=-80$.

112. $x^{2}=25$.

113. $2 x^{2}=12$.

114. $3 x^{2}=-147$.

115. $4 x^{2}=256$.

116. $5 x^{2}=10$.

117. $x^{2}=-9$.

118. $2 x^{2}=32$.

119. $3 x^{2}=15$.

120. $4 x^{2}=-144$.

121. $x^{2} - 4 x + 1=0$.

122. $4 x^{3} + 5 x^{2}=- 3 x$.

123. $x^{2} + 8 x + 18=0$.

124. $x^{2} - 10 x + 22=0$.

125. $4 x^{3} + 8 x^{2}=- 6 x$.

126. $x^{2} + 14 x + 51=0$.

127. $x^{2} - 16 x + 61=0$.

128. $4 x^{3} + 11 x^{2}=- 9 x$.

129. $x^{2} + 20 x + 102=0$.

130. $x^{2} - 22 x + 118=0$.

131. $4 x^{3} + 14 x^{2}=- 12 x$.

132. $x^{2} + 26 x + 171=0$.

133. Apakah $x^2+2/x=7$ sebuah persamaan kuadrat polinomial?

134. Apakah $x^2+3x=2x^2+3x$ persamaan kuadrat?

135. Apakah $3x^2+7=3x^2+7$ persamaan kuadrat?

136. Selesaikan $(px+4)(x-2)=0$ untuk parameter real $p$.

137. Selesaikan $(px)(x+3)=0$ untuk parameter $p$.

138. Selesaikan $7m n^2-42mn+14m=0$ untuk $n$ pada setiap $m$.

139. Faktorkan $21ax-7x+12a-4$.

140. Gambarkan garis $3x+5y=30$ dengan dua titik potong sumbu.

141. Hitung $1/(x+3)^2-1/(x^2-9)$.

142. Sederhanakan $\sqrt6(\sqrt5+3)$.

143. Selesaikan $\sqrt{3x+7}=x+1$.

144. Sederhanakan $(x^2y^5)^2(x^3y)^3$.

145. Sederhanakan $(x^{-4}y^2z^3)^{-3}$ dengan eksponen positif.

146. Hitung $x/((x-4)(x+2))+2/((x-4)(x-1))$.

147. Sederhanakan $\frac{3/a+2/b}{3/a-2/b}$.

148. Selesaikan $(x-8)(7x+3)=0$.

## 9. Pembahasan latihan

Jika faktor rasional pada suatu jawaban tetap berbentuk kuadrat, cari akar dengan melengkapkan kuadrat seperti §5; bukan berarti tidak punya faktor real. Tanda $\pm$ mewakili dua nilai hanya jika besaran akarnya positif. Himpunan hanya memuat nilai berbeda.

1. Kuadrat; $a=2,b=-1,c=-3$.

2. Kuadrat; $a=3,b=2,c=-2$.

3. Kuadrat; $a=4,b=-6,c=-4$.

4. Kuadrat; $a=5,b=4,c=0$.

5. Kuadrat; $a=6,b=0,c=1$.

6. Kuadrat; $a=7,b=-1,c=2$.

7. Kuadrat; $a=1,b=-2,c=3$.

8. Kuadrat; $a=2,b=3,c=4$.

9. Bukan kuadrat; bentuk efektif $x - 2=0$.

10. Kuadrat; $a=4,b=0,c=-3$.

11. Kuadrat; $a=5,b=-1,c=-2$.

12. Kuadrat; $a=6,b=2,c=-1$.

13. Kuadrat; $a=7,b=-3,c=0$.

14. Kuadrat; $a=1,b=4,c=1$.

15. Kuadrat; $a=2,b=-3,c=-1$.

16. Kuadrat; $a=3,b=1,c=3$.

17. Kuadrat; $a=4,b=-2,c=4$.

18. Bukan kuadrat; bentuk efektif $x - 2=0$.

19. Kuadrat; $a=6,b=-4,c=-3$.

20. Kuadrat; $a=7,b=0,c=-2$.

21. Kuadrat; $a=1,b=-2,c=-4$.

22. Kuadrat; $a=2,b=2,c=0$.

23. Kuadrat; $a=3,b=-3,c=1$.

24. Kuadrat; $a=4,b=4,c=2$.

25. Kuadrat; $a=5,b=0,c=3$.

26. Kuadrat; $a=6,b=1,c=4$.

27. Bukan kuadrat; bentuk efektif $x - 2=0$.

28. Kuadrat; $a=1,b=3,c=-3$.

29. Kuadrat; $a=2,b=-4,c=-2$.

30. Kuadrat; $a=3,b=-2,c=-1$.

31. Bentuk nol $2 x^{2} - 3 x=0$. Faktorisasi/pemeriksaan $x \left(2 x - 3\right)=0$. Solusi $\left\{0, \frac{3}{2}\right\}$.

32. Bentuk nol $12 x^{2} + 13 x - 4=0$. Faktorisasi/pemeriksaan $\left(3 x + 4\right) \left(4 x - 1\right)=0$. Solusi $\left\{- \frac{4}{3}, \frac{1}{4}\right\}$.

33. Bentuk nol $16 x^{2} - 40 x + 25=0$. Faktorisasi/pemeriksaan $\left(4 x - 5\right)^{2}=0$. Solusi $\left\{\frac{5}{4}\right\}$.

34. Bentuk nol $30 x^{3} + 41 x^{2} + 6 x=0$. Faktorisasi/pemeriksaan $x \left(5 x + 6\right) \left(6 x + 1\right)=0$. Solusi $\left\{- \frac{6}{5}, - \frac{1}{6}, 0\right\}$.

35. Bentuk nol $x^{3} - 14 x^{2} + 49 x=0$. Faktorisasi/pemeriksaan $x \left(x - 7\right)^{2}=0$. Solusi $\left\{0, 7\right\}$.

36. Bentuk nol $2 x + 8=0$. Faktorisasi/pemeriksaan $2 \left(x + 4\right)=0$. Solusi $\left\{-4\right\}$.

37. Bentuk nol $3 x^{2} - 9 x=0$. Faktorisasi/pemeriksaan $3 x \left(x - 3\right)=0$. Solusi $\left\{0, 3\right\}$.

38. Bentuk nol $16 x^{2} + 32 x - 20=0$. Faktorisasi/pemeriksaan $4 \left(2 x - 1\right) \left(2 x + 5\right)=0$. Solusi $\left\{- \frac{5}{2}, \frac{1}{2}\right\}$.

39. Bentuk nol $25 x^{2} - 110 x + 121=0$. Faktorisasi/pemeriksaan $\left(5 x - 11\right)^{2}=0$. Solusi $\left\{\frac{11}{5}\right\}$.

40. Bentuk nol $6 x^{3} + 72 x^{2}=0$. Faktorisasi/pemeriksaan $6 x^{2} \left(x + 12\right)=0$. Solusi $\left\{-12, 0\right\}$.

41. Bentuk nol $4 x^{3} - 52 x^{2} + 169 x=0$. Faktorisasi/pemeriksaan $x \left(2 x - 13\right)^{2}=0$. Solusi $\left\{0, \frac{13}{2}\right\}$.

42. Bentuk nol $3 x + 14=0$. Faktorisasi/pemeriksaan $3 x + 14=0$. Solusi $\left\{- \frac{14}{3}\right\}$.

43. Bentuk nol $4 x^{2} - 15 x=0$. Faktorisasi/pemeriksaan $x \left(4 x - 15\right)=0$. Solusi $\left\{0, \frac{15}{4}\right\}$.

44. Bentuk nol $20 x^{2} + 49 x - 48=0$. Faktorisasi/pemeriksaan $\left(4 x - 3\right) \left(5 x + 16\right)=0$. Solusi $\left\{- \frac{16}{5}, \frac{3}{4}\right\}$.

45. Bentuk nol $x^{2} - 34 x + 289=0$. Faktorisasi/pemeriksaan $\left(x - 17\right)^{2}=0$. Solusi $\left\{17\right\}$.

46. Bentuk nol $12 x^{3} + 106 x^{2} - 18 x=0$. Faktorisasi/pemeriksaan $2 x \left(x + 9\right) \left(6 x - 1\right)=0$. Solusi $\left\{-9, 0, \frac{1}{6}\right\}$.

47. Bentuk nol $9 x^{3} - 114 x^{2} + 361 x=0$. Faktorisasi/pemeriksaan $x \left(3 x - 19\right)^{2}=0$. Solusi $\left\{0, \frac{19}{3}\right\}$.

48. Bentuk nol $4 x + 20=0$. Faktorisasi/pemeriksaan $4 \left(x + 5\right)=0$. Solusi $\left\{-5\right\}$.

49. Bentuk nol $5 x^{2} - 21 x=0$. Faktorisasi/pemeriksaan $x \left(5 x - 21\right)=0$. Solusi $\left\{0, \frac{21}{5}\right\}$.

50. Bentuk nol $4 x^{2} + 91 x + 66=0$. Faktorisasi/pemeriksaan $\left(x + 22\right) \left(4 x + 3\right)=0$. Solusi $\left\{-22, - \frac{3}{4}\right\}$.

51. Bentuk nol $4 x^{2} - 92 x + 529=0$. Faktorisasi/pemeriksaan $\left(2 x - 23\right)^{2}=0$. Solusi $\left\{\frac{23}{2}\right\}$.

52. Bentuk nol $18 x^{3} + 138 x^{2} - 48 x=0$. Faktorisasi/pemeriksaan $6 x \left(x + 8\right) \left(3 x - 1\right)=0$. Solusi $\left\{-8, 0, \frac{1}{3}\right\}$.

53. Bentuk nol $16 x^{3} - 200 x^{2} + 625 x=0$. Faktorisasi/pemeriksaan $x \left(4 x - 25\right)^{2}=0$. Solusi $\left\{0, \frac{25}{4}\right\}$.

54. Bentuk nol $5 x + 26=0$. Faktorisasi/pemeriksaan $5 x + 26=0$. Solusi $\left\{- \frac{26}{5}\right\}$.

55. Bentuk nol $x^{2} - 27 x=0$. Faktorisasi/pemeriksaan $x \left(x - 27\right)=0$. Solusi $\left\{0, 27\right\}$.

56. Bentuk nol $8 x^{2} + 116 x + 56=0$. Faktorisasi/pemeriksaan $4 \left(x + 14\right) \left(2 x + 1\right)=0$. Solusi $\left\{-14, - \frac{1}{2}\right\}$.

57. Bentuk nol $9 x^{2} - 174 x + 841=0$. Faktorisasi/pemeriksaan $\left(3 x - 29\right)^{2}=0$. Solusi $\left\{\frac{29}{3}\right\}$.

58. Bentuk nol $24 x^{3} + 168 x^{2} - 90 x=0$. Faktorisasi/pemeriksaan $6 x \left(2 x - 1\right) \left(2 x + 15\right)=0$. Solusi $\left\{- \frac{15}{2}, 0, \frac{1}{2}\right\}$.

59. Bentuk nol $25 x^{3} - 310 x^{2} + 961 x=0$. Faktorisasi/pemeriksaan $x \left(5 x - 31\right)^{2}=0$. Solusi $\left\{0, \frac{31}{5}\right\}$.

60. Bentuk nol $x + 32=0$. Faktorisasi/pemeriksaan $x + 32=0$. Solusi $\left\{-32\right\}$.

61. Bentuk nol $8 x^{2} + 4 x - 12=0$. Faktorisasi/pemeriksaan $\left(2 x + 3\right) \left(4 x - 4\right)=0$. Solusi $\left\{- \frac{3}{2}, 1\right\}$.

62. Bentuk nol $27 x^{2} - 9 x - 36=0$. Faktorisasi/pemeriksaan $\left(3 x - 4\right) \left(9 x + 9\right)=0$. Solusi $\left\{-1, \frac{4}{3}\right\}$.

63. Bentuk nol $4 x^{2} - 36 x + 80=0$. Faktorisasi/pemeriksaan $\left(x - 5\right) \left(4 x - 16\right)=0$. Solusi $\left\{4, 5\right\}$.

64. Bentuk nol $25 x^{2} + 55 x + 30=0$. Faktorisasi/pemeriksaan $\left(5 x + 5\right) \left(5 x + 6\right)=0$. Solusi $\left\{- \frac{6}{5}, -1\right\}$.

65. Bentuk nol $108 x^{2} - 216 x + 108=0$. Faktorisasi/pemeriksaan $3 \left(6 x - 6\right)^{2}=0$. Solusi $\left\{1\right\}$.

66. Bentuk nol $3 x^{2} - 3 x - 168=0$. Faktorisasi/pemeriksaan $\left(x - 8\right) \left(3 x + 21\right)=0$. Solusi $\left\{-7, 8\right\}$.

67. Bentuk nol $8 x^{2} - 104 x + 288=0$. Faktorisasi/pemeriksaan $\left(x - 9\right) \left(8 x - 32\right)=0$. Solusi $\left\{4, 9\right\}$.

68. Bentuk nol $6 x^{2} + 24 x + 18=0$. Faktorisasi/pemeriksaan $\left(2 x + 2\right) \left(3 x + 9\right)=0$. Solusi $\left\{-3, -1\right\}$.

69. Bentuk nol $2 x^{2} - 14 x - 60=0$. Faktorisasi/pemeriksaan $\left(x + 3\right) \left(2 x - 20\right)=0$. Solusi $\left\{-3, 10\right\}$.

70. Bentuk nol $50 x^{2} + 220 x + 242=0$. Faktorisasi/pemeriksaan $2 \left(5 x + 11\right)^{2}=0$. Solusi $\left\{- \frac{11}{5}\right\}$.

71. Bentuk nol $120 x^{2} - 140 x + 20=0$. Faktorisasi/pemeriksaan $\left(5 x - 5\right) \left(24 x - 4\right)=0$. Solusi $\left\{\frac{1}{6}, 1\right\}$.

72. Bentuk nol $x^{2} + 8 x + 12=0$. Faktorisasi/pemeriksaan $\left(x + 2\right) \left(x + 6\right)=0$. Solusi $\left\{-6, -2\right\}$.

73. Bentuk nol $28 x^{2} - 14 x - 42=0$. Faktorisasi/pemeriksaan $\left(4 x - 6\right) \left(7 x + 7\right)=0$. Solusi $\left\{-1, \frac{3}{2}\right\}$.

74. Bentuk nol $9 x^{2} - 60 x - 96=0$. Faktorisasi/pemeriksaan $\left(x - 8\right) \left(9 x + 12\right)=0$. Solusi $\left\{- \frac{4}{3}, 8\right\}$.

75. Bentuk nol $x^{2} - 10 x + 25=0$. Faktorisasi/pemeriksaan $\left(x - 5\right)^{2}=0$. Solusi $\left\{5\right\}$.

76. Bentuk nol $15 x^{2} + 28 x + 12=0$. Faktorisasi/pemeriksaan $\left(3 x + 2\right) \left(5 x + 6\right)=0$. Solusi $\left\{- \frac{6}{5}, - \frac{2}{3}\right\}$.

77. Bentuk nol $48 x^{2} - 20 x - 42=0$. Faktorisasi/pemeriksaan $\left(4 x + 3\right) \left(12 x - 14\right)=0$. Solusi $\left\{- \frac{3}{4}, \frac{7}{6}\right\}$.

78. Bentuk nol $3 x^{2} + 12 x - 96=0$. Faktorisasi/pemeriksaan $\left(x - 4\right) \left(3 x + 24\right)=0$. Solusi $\left\{-8, 4\right\}$.

79. Bentuk nol $48 x^{2} - 256 x + 180=0$. Faktorisasi/pemeriksaan $\left(6 x - 5\right) \left(8 x - 36\right)=0$. Solusi $\left\{\frac{5}{6}, \frac{9}{2}\right\}$.

80. Bentuk nol $27 x^{2} + 180 x + 300=0$. Faktorisasi/pemeriksaan $3 \left(3 x + 10\right)^{2}=0$. Solusi $\left\{- \frac{10}{3}\right\}$.

81. Bentuk nol $2 x^{2} - 8 x - 154=0$. Faktorisasi/pemeriksaan $\left(x + 7\right) \left(2 x - 22\right)=0$. Solusi $\left\{-7, 11\right\}$.

82. Bentuk nol $30 x^{2} - 114 x - 24=0$. Faktorisasi/pemeriksaan $\left(2 x - 8\right) \left(15 x + 3\right)=0$. Solusi $\left\{- \frac{1}{5}, 4\right\}$.

83. Bentuk nol $72 x^{2} - 240 x + 72=0$. Faktorisasi/pemeriksaan $\left(3 x - 9\right) \left(24 x - 8\right)=0$. Solusi $\left\{\frac{1}{3}, 3\right\}$.

84. Bentuk nol $x^{2} + 5 x + 6=0$. Faktorisasi/pemeriksaan $\left(x + 2\right) \left(x + 3\right)=0$. Solusi $\left\{-3, -2\right\}$.

85. Bentuk nol $8 x^{2} - 32 x + 32=0$. Faktorisasi/pemeriksaan $2 \left(2 x - 4\right)^{2}=0$. Solusi $\left\{2\right\}$.

86. Bentuk nol $54 x^{2} + 54 x - 60=0$. Faktorisasi/pemeriksaan $\left(6 x - 4\right) \left(9 x + 15\right)=0$. Solusi $\left\{- \frac{5}{3}, \frac{2}{3}\right\}$.

87. Bentuk nol $4 x^{2} - 44 x + 120=0$. Faktorisasi/pemeriksaan $\left(x - 5\right) \left(4 x - 24\right)=0$. Solusi $\left\{5, 6\right\}$.

88. Bentuk nol $5 x^{2} + 37 x + 42=0$. Faktorisasi/pemeriksaan $\left(x + 6\right) \left(5 x + 7\right)=0$. Solusi $\left\{-6, - \frac{7}{5}\right\}$.

89. Bentuk nol $24 x^{2} + 52 x - 112=0$. Faktorisasi/pemeriksaan $\left(2 x + 7\right) \left(12 x - 16\right)=0$. Solusi $\left\{- \frac{7}{2}, \frac{4}{3}\right\}$.

90. Bentuk nol $x^{2} + 18 x + 81=0$. Faktorisasi/pemeriksaan $\left(x + 9\right)^{2}=0$. Solusi $\left\{-9\right\}$.

91. Bentuk nol $32 x^{2} - 232 x + 360=0$. Faktorisasi/pemeriksaan $\left(4 x - 9\right) \left(8 x - 40\right)=0$. Solusi $\left\{\frac{9}{4}, 5\right\}$.

92. Bentuk nol $15 x^{2} + 61 x + 22=0$. Faktorisasi/pemeriksaan $\left(3 x + 11\right) \left(5 x + 2\right)=0$. Solusi $\left\{- \frac{11}{3}, - \frac{2}{5}\right\}$.

93. Bentuk nol $2 x^{2} + 4 x - 6=0$. Faktorisasi/pemeriksaan $\left(x + 3\right) \left(2 x - 2\right)=0$. Solusi $\left\{-3, 1\right\}$.

94. Bentuk nol $105 x^{2} - 18 x - 24=0$. Faktorisasi/pemeriksaan $\left(7 x - 4\right) \left(15 x + 6\right)=0$. Solusi $\left\{- \frac{2}{5}, \frac{4}{7}\right\}$.

95. Bentuk nol $108 x^{2} - 108 x + 27=0$. Faktorisasi/pemeriksaan $3 \left(6 x - 3\right)^{2}=0$. Solusi $\left\{\frac{1}{2}\right\}$.

96. Bentuk nol $x^{2} + 10 x + 24=0$. Faktorisasi/pemeriksaan $\left(x + 4\right) \left(x + 6\right)=0$. Solusi $\left\{-6, -4\right\}$.

97. Bentuk nol $12 x^{2} - 2 x - 70=0$. Faktorisasi/pemeriksaan $\left(3 x + 7\right) \left(4 x - 10\right)=0$. Solusi $\left\{- \frac{7}{3}, \frac{5}{2}\right\}$.

98. Bentuk nol $36 x^{2} - 144=0$. Faktorisasi/pemeriksaan $\left(4 x - 8\right) \left(9 x + 18\right)=0$. Solusi $\left\{-2, 2\right\}$.

99. Bentuk nol $4 x^{2} - 64 x + 252=0$. Faktorisasi/pemeriksaan $\left(x - 9\right) \left(4 x - 28\right)=0$. Solusi $\left\{7, 9\right\}$.

100. Bentuk nol $50 x^{2} + 160 x + 128=0$. Faktorisasi/pemeriksaan $2 \left(5 x + 8\right)^{2}=0$. Solusi $\left\{- \frac{8}{5}\right\}$.

101. Bentuk nol $84 x^{2} - 90 x - 54=0$. Faktorisasi/pemeriksaan $\left(7 x + 3\right) \left(12 x - 18\right)=0$. Solusi $\left\{- \frac{3}{7}, \frac{3}{2}\right\}$.

102. Bentuk nol $3 x^{2} + 18 x - 120=0$. Faktorisasi/pemeriksaan $\left(x - 4\right) \left(3 x + 30\right)=0$. Solusi $\left\{-10, 4\right\}$.

103. Bentuk nol $2 x^{2} - 18=0$. Faktorisasi/pemeriksaan $2 \left(x - 3\right) \left(x + 3\right)=0$. Solusi $\left\{-3, 3\right\}$.

104. Bentuk nol $3 x^{2} - 12=0$. Faktorisasi/pemeriksaan $3 \left(x - 2\right) \left(x + 2\right)=0$. Solusi $\left\{-2, 2\right\}$.

105. Bentuk nol $4 x^{2} + 100=0$. Faktorisasi/pemeriksaan $4 \left(x^{2} + 25\right)=0$. Solusi $\emptyset$.

106. Bentuk nol $5 x^{2} - 180=0$. Faktorisasi/pemeriksaan $5 \left(x - 6\right) \left(x + 6\right)=0$. Solusi $\left\{-6, 6\right\}$.

107. Bentuk nol $x^{2} - 7=0$. Faktorisasi/pemeriksaan $x^{2} - 7=0$. Solusi $\left\{- \sqrt{7}, \sqrt{7}\right\}$.

108. Bentuk nol $2 x^{2} + 128=0$. Faktorisasi/pemeriksaan $2 \left(x^{2} + 64\right)=0$. Solusi $\emptyset$.

109. Bentuk nol $3 x^{2} - 12=0$. Faktorisasi/pemeriksaan $3 \left(x - 2\right) \left(x + 2\right)=0$. Solusi $\left\{-2, 2\right\}$.

110. Bentuk nol $4 x^{2} - 12=0$. Faktorisasi/pemeriksaan $4 \left(x^{2} - 3\right)=0$. Solusi $\left\{- \sqrt{3}, \sqrt{3}\right\}$.

111. Bentuk nol $5 x^{2} + 80=0$. Faktorisasi/pemeriksaan $5 \left(x^{2} + 16\right)=0$. Solusi $\emptyset$.

112. Bentuk nol $x^{2} - 25=0$. Faktorisasi/pemeriksaan $\left(x - 5\right) \left(x + 5\right)=0$. Solusi $\left\{-5, 5\right\}$.

113. Bentuk nol $2 x^{2} - 12=0$. Faktorisasi/pemeriksaan $2 \left(x^{2} - 6\right)=0$. Solusi $\left\{- \sqrt{6}, \sqrt{6}\right\}$.

114. Bentuk nol $3 x^{2} + 147=0$. Faktorisasi/pemeriksaan $3 \left(x^{2} + 49\right)=0$. Solusi $\emptyset$.

115. Bentuk nol $4 x^{2} - 256=0$. Faktorisasi/pemeriksaan $4 \left(x - 8\right) \left(x + 8\right)=0$. Solusi $\left\{-8, 8\right\}$.

116. Bentuk nol $5 x^{2} - 10=0$. Faktorisasi/pemeriksaan $5 \left(x^{2} - 2\right)=0$. Solusi $\left\{- \sqrt{2}, \sqrt{2}\right\}$.

117. Bentuk nol $x^{2} + 9=0$. Faktorisasi/pemeriksaan $x^{2} + 9=0$. Solusi $\emptyset$.

118. Bentuk nol $2 x^{2} - 32=0$. Faktorisasi/pemeriksaan $2 \left(x - 4\right) \left(x + 4\right)=0$. Solusi $\left\{-4, 4\right\}$.

119. Bentuk nol $3 x^{2} - 15=0$. Faktorisasi/pemeriksaan $3 \left(x^{2} - 5\right)=0$. Solusi $\left\{- \sqrt{5}, \sqrt{5}\right\}$.

120. Bentuk nol $4 x^{2} + 144=0$. Faktorisasi/pemeriksaan $4 \left(x^{2} + 36\right)=0$. Solusi $\emptyset$.

121. Bentuk nol $x^{2} - 4 x + 1=0$. Faktorisasi/pemeriksaan $x^{2} - 4 x + 1=0$. Solusi $\left\{2 - \sqrt{3}, \sqrt{3} + 2\right\}$.

122. Bentuk nol $4 x^{3} + 5 x^{2} + 3 x=0$. Faktorisasi/pemeriksaan $x \left(4 x^{2} + 5 x + 3\right)=0$. Solusi $\left\{0\right\}$.

123. Bentuk nol $x^{2} + 8 x + 18=0$. Faktorisasi/pemeriksaan $x^{2} + 8 x + 18=0$. Solusi $\emptyset$.

124. Bentuk nol $x^{2} - 10 x + 22=0$. Faktorisasi/pemeriksaan $x^{2} - 10 x + 22=0$. Solusi $\left\{5 - \sqrt{3}, \sqrt{3} + 5\right\}$.

125. Bentuk nol $4 x^{3} + 8 x^{2} + 6 x=0$. Faktorisasi/pemeriksaan $2 x \left(2 x^{2} + 4 x + 3\right)=0$. Solusi $\left\{0\right\}$.

126. Bentuk nol $x^{2} + 14 x + 51=0$. Faktorisasi/pemeriksaan $x^{2} + 14 x + 51=0$. Solusi $\emptyset$.

127. Bentuk nol $x^{2} - 16 x + 61=0$. Faktorisasi/pemeriksaan $x^{2} - 16 x + 61=0$. Solusi $\left\{8 - \sqrt{3}, \sqrt{3} + 8\right\}$.

128. Bentuk nol $4 x^{3} + 11 x^{2} + 9 x=0$. Faktorisasi/pemeriksaan $x \left(4 x^{2} + 11 x + 9\right)=0$. Solusi $\left\{0\right\}$.

129. Bentuk nol $x^{2} + 20 x + 102=0$. Faktorisasi/pemeriksaan $x^{2} + 20 x + 102=0$. Solusi $\emptyset$.

130. Bentuk nol $x^{2} - 22 x + 118=0$. Faktorisasi/pemeriksaan $x^{2} - 22 x + 118=0$. Solusi $\left\{11 - \sqrt{3}, \sqrt{3} + 11\right\}$.

131. Bentuk nol $4 x^{3} + 14 x^{2} + 12 x=0$. Faktorisasi/pemeriksaan $2 x \left(x + 2\right) \left(2 x + 3\right)=0$. Solusi $\left\{-2, - \frac{3}{2}, 0\right\}$.

132. Bentuk nol $x^{2} + 26 x + 171=0$. Faktorisasi/pemeriksaan $x^{2} + 26 x + 171=0$. Solusi $\emptyset$.

133. Tidak sebagai bentuk asli. Domain $x\ne0$; LCD menghasilkan persamaan kubik, bukan kuadrat.

134. Ya; bentuk efektif $-x^2=0$, $a=-1,b=c=0$.

135. Tidak; identitas 0=0 efektif.

136. Jika $p\ne0$, akar $-4/p$ dan 2; bila $p=0$, hanya 2. Jika $p=-2$ kedua akar berimpit.

137. Jika $p=0$, semua real; jika $p\ne0$, $x=0,-3$.

138. $7m(n^2-6n+2)=0$; jika $m=0$, semua $n$; jika $m\ne0$, $(n-3)^2=7$, $n=3\pm\sqrt7$.

139. $(3a-1)(7x+4)$.

140. $(0,6),(10,0)$; tarik satu garis lurus melalui keduanya. Cek $3(10)=30$, $5(6)=30$.

141. $-6/((x+3)^2(x-3))$, $x\ne\pm3$.

142. $\sqrt{30}+3\sqrt6$.

143. $x\ge-1$ untuk kanan; kuadratkan: $x^2-x-6=(x-3)(x+2)=0$, hanya $x=3$ sah (cek $\sqrt{16}=4$), $-2$ semu.

144. $x^{13}y^{13}$.

145. $x^{12}/(y^6z^9)$, $x,y,z\ne0$.

146. $(x^2+x+4)/((x-4)(x+2)(x-1))$, $x\ne4,-2,1$.

147. $(3b+2a)/(3b-2a)$, $a,b\ne0,3b\ne2a$.

148. $x=8,-3/7$.

## 10. Evaluasi penguasaan (25 soal)

1. $18 x^{2} - x - 9=2 x - 3$.

2. $x \left(2 x - 2\right)=0$.

3. $x^{2} - 6 x + 7=0$.

4. $36 x^{2} + 14 x - 123=2 x - 3$.

5. $x \left(5 x - 2\right)=0$.

6. $x^{2} - 12 x + 34=0$.

7. $12 x^{2} + 12 x - 115=2 x - 3$.

8. $x \left(8 x - 2\right)=0$.

9. $x^{2} - 18 x + 79=0$.

10. $30 x^{2} + 42 x - 553=2 x - 3$.

11. $x \left(11 x - 2\right)=0$.

12. $x^{2} - 24 x + 142=0$.

13. $48 x^{2} + 90 x - 1459=2 x - 3$.

14. $x \left(14 x - 2\right)=0$.

15. $x^{2} - 30 x + 223=0$.

16. $24 x^{2} + 58 x - 1091=2 x - 3$.

17. $x \left(17 x - 2\right)=0$.

18. $x^{2} - 36 x + 322=0$.

19. Klasifikasikan $x^3+4x^2+7=x^3+2x^2-3x$: kuadrat atau bukan?

20. Klasifikasikan $x^2+5x=x^2+3$: kuadrat atau bukan?

21. Buktikan faktor nol dan jelaskan mengapa tidak boleh digunakan pada $(x-2)(x+3)=4$.

22. Apakah faktorisasi integer gagal berarti tidak ada akar real? Beri contoh.

23. Selesaikan $kx^2-4kx=0$ untuk parameter $k$.

24. Selesaikan $\sqrt{2x+8}=x+2$ dan cek kandidat.

25. Berapa banyak akar real berbeda dari $(2x-5)^2=0$, dan mengapa?

## 11. Pembahasan evaluasi (buka sesudah selesai)

1. Bentuk nol $18 x^{2} - 3 x - 6=0$. Faktorisasi/pemeriksaan $\left(3 x - 2\right) \left(6 x + 3\right)=0$. Solusi $\left\{- \frac{1}{2}, \frac{2}{3}\right\}$.

2. Bentuk nol $2 x^{2} - 2 x=0$. Faktorisasi/pemeriksaan $2 x \left(x - 1\right)=0$. Solusi $\left\{0, 1\right\}$.

3. Bentuk nol $x^{2} - 6 x + 7=0$. Faktorisasi/pemeriksaan $x^{2} - 6 x + 7=0$. Solusi $\left\{3 - \sqrt{2}, \sqrt{2} + 3\right\}$.

4. Bentuk nol $36 x^{2} + 12 x - 120=0$. Faktorisasi/pemeriksaan $\left(3 x - 5\right) \left(12 x + 24\right)=0$. Solusi $\left\{-2, \frac{5}{3}\right\}$.

5. Bentuk nol $5 x^{2} - 2 x=0$. Faktorisasi/pemeriksaan $x \left(5 x - 2\right)=0$. Solusi $\left\{0, \frac{2}{5}\right\}$.

6. Bentuk nol $x^{2} - 12 x + 34=0$. Faktorisasi/pemeriksaan $x^{2} - 12 x + 34=0$. Solusi $\left\{6 - \sqrt{2}, \sqrt{2} + 6\right\}$.

7. Bentuk nol $12 x^{2} + 10 x - 112=0$. Faktorisasi/pemeriksaan $\left(3 x - 8\right) \left(4 x + 14\right)=0$. Solusi $\left\{- \frac{7}{2}, \frac{8}{3}\right\}$.

8. Bentuk nol $8 x^{2} - 2 x=0$. Faktorisasi/pemeriksaan $2 x \left(4 x - 1\right)=0$. Solusi $\left\{0, \frac{1}{4}\right\}$.

9. Bentuk nol $x^{2} - 18 x + 79=0$. Faktorisasi/pemeriksaan $x^{2} - 18 x + 79=0$. Solusi $\left\{9 - \sqrt{2}, \sqrt{2} + 9\right\}$.

10. Bentuk nol $30 x^{2} + 40 x - 550=0$. Faktorisasi/pemeriksaan $\left(3 x - 11\right) \left(10 x + 50\right)=0$. Solusi $\left\{-5, \frac{11}{3}\right\}$.

11. Bentuk nol $11 x^{2} - 2 x=0$. Faktorisasi/pemeriksaan $x \left(11 x - 2\right)=0$. Solusi $\left\{0, \frac{2}{11}\right\}$.

12. Bentuk nol $x^{2} - 24 x + 142=0$. Faktorisasi/pemeriksaan $x^{2} - 24 x + 142=0$. Solusi $\left\{12 - \sqrt{2}, \sqrt{2} + 12\right\}$.

13. Bentuk nol $48 x^{2} + 88 x - 1456=0$. Faktorisasi/pemeriksaan $\left(3 x - 14\right) \left(16 x + 104\right)=0$. Solusi $\left\{- \frac{13}{2}, \frac{14}{3}\right\}$.

14. Bentuk nol $14 x^{2} - 2 x=0$. Faktorisasi/pemeriksaan $2 x \left(7 x - 1\right)=0$. Solusi $\left\{0, \frac{1}{7}\right\}$.

15. Bentuk nol $x^{2} - 30 x + 223=0$. Faktorisasi/pemeriksaan $x^{2} - 30 x + 223=0$. Solusi $\left\{15 - \sqrt{2}, \sqrt{2} + 15\right\}$.

16. Bentuk nol $24 x^{2} + 56 x - 1088=0$. Faktorisasi/pemeriksaan $\left(3 x - 17\right) \left(8 x + 64\right)=0$. Solusi $\left\{-8, \frac{17}{3}\right\}$.

17. Bentuk nol $17 x^{2} - 2 x=0$. Faktorisasi/pemeriksaan $x \left(17 x - 2\right)=0$. Solusi $\left\{0, \frac{2}{17}\right\}$.

18. Bentuk nol $x^{2} - 36 x + 322=0$. Faktorisasi/pemeriksaan $x^{2} - 36 x + 322=0$. Solusi $\left\{18 - \sqrt{2}, \sqrt{2} + 18\right\}$.

19. Kuadrat: $2x^2+3x+7=0$, koefisien $(2,3,7)$.

20. Linear: $5x-3=0$.

21. Jika salah satu faktor nonnol, inversnya membuat faktor lain nol hanya bila produknya nol. Produk 4 justru menuntut keduanya nonnol.

22. Tidak; $x^2-5=0$ tak punya akar rasional, tetapi akar real $\pm\sqrt5$.

23. Jika $k=0$, seluruh real; jika $k\ne0$, $x(x-4)=0$ memberi 0,4.

24. $x\ge-2$; kuadrat memberi $x^2+2x-4=0$, $x=-1\pm\sqrt5$. Hanya $-1+\sqrt5$ sah.

25. Satu, $x=5/2$; faktor sama diulang, bukan dua kandidat berbeda.

## 12. Remediasi dan arah berikutnya

Capai 22 dari 25 dengan seluruh soal konsep 19–25 benar. Ulangi klasifikasi jika menyamakan derajat tampilan dan derajat efektif; ulangi Bab 3.2 jika salah mencari faktor; ulangi §2 jika membagi oleh peubah atau mengira produk sama dengan selain nol dapat dipisahkan. Bagian B membahas ekstraksi akar dan metode melengkapkan kuadrat secara lengkap. R1 Bab 4 tetap terbuka sampai formula umum dan seluruh variasi sumber selesai.
