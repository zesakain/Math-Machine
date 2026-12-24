# Bab 4.4 A — Persamaan linear dua peubah dan pasangan solusi

**Prasyarat:** Bab 1.3 A–B, evaluasi ekspresi dan domain Bab 3.1, pengantar grafik pada Bab 4.3 E.

## 1. Solusi sekarang merupakan satu pasangan

Persamaan satu peubah seperti $3x=12$ meminta satu nilai. Persamaan $y=4x-5$ meminta dua nilai yang saling terkait. Misalnya jika $x=2$, maka $y=3$. Solusinya ditulis $(2,3)$ dengan konvensi urutan $(x,y)$. Jika $x=0$, hasil $y=-5$, pasangan $(0,-5)$. Jika $x=-3$, $y=-17$, pasangan $(-3,-17)$. Semua pasangan tersebut memenuhi, dan ada tak hingga pasangan real lain.

**Ordered pair** (pasangan terurut) berarti objek dua komponen yang urutannya merupakan bagian dari identitasnya. Kata terurut tidak berarti bilangan harus menaik: $(5,-2)$ adalah pasangan terurut, tidak sama dengan $(-2,5)$. Dua pasangan sama tepat jika komponen pertama dan kedua masing-masing sama. Notasi $(a,b)$ juga dapat dipakai untuk interval terbuka dalam konteks lain; baca definisi yang sedang dipakai.

**Independent variable** (peubah bebas), dari *independent* (tidak bergantung), ialah masukan yang dapat dipilih dalam domain model; **dependent variable** (peubah terikat/bergantung), dari Latin *dependere*, menggantung pada, ialah keluaran yang ditentukan relasi.

Sumber menuliskan masukan di posisi pertama untuk tabel fungsi; itu konvensi yang sah jika dinyatakan. Untuk pasangan koordinat $(x,y)$, urutan tetap $x$ dahulu meskipun kita memilih $y$ sebagai data yang diberikan.

Bila relasi $m=-2n+3$, kita bebas menetapkan urutan $(n,m)$ sebelum menuliskan pasangan. Jangan menukar urutan diam-diam.

Epistemologi: satu pasangan yang memenuhi tidak membuktikan semua pasangan yang memenuhi. Mendeskripsikan semua solusi memerlukan argumen dua arah. Nilai masukan yang belum dipilih tidak otomatis bernilai nol.

## 2. Memeriksa dan menghasilkan pasangan

Untuk $y=5x+2$, pasangan $(3,17)$ sah karena $5(3)+2=17$. Pasangan $(17,3)$ tidak sah karena $5(17)+2=87\ne3$. $(0,2)$ juga sah. Pasangan $(x,y)$ yang memuat huruf belum numerik tetap dapat menjadi parameterisasi jika setiap komponennya dinyatakan dengan jelas.

Contoh $y=11-3x$, diberi $x=-4$: $y=11-3(-4)=23$. Pasangan $(-4,23)$. Jika $y=2$ diberikan, selesaikan $2=11-3x$ sehingga $x=3$; pasangan $(3,2)$. Mengganti komponen yang ditentukan tidak mengubah urutan koordinat.

Contoh $3x-5y+4=0$, diberi $x=-2$. Substitusi $-6-5y+4=0$, jadi $-5y=2$, $y=-2/5$, pasangan $(-2,-2/5)$. Jika $y=7$, persamaan $3x-35+4=0$, $x=31/3$. Nilai pecahan bukan jawaban salah bila domain real atau rasional.

### 2.1 Kelompok, pecahan, dan simbol arbitrer

```math
\frac34y+\frac25x=1,\quad x=-5.
```

Maka $\frac34y-2=1$, $\frac34y=3$, $y=4$. Cek $3-2=1$. 

$5y=7(2x-3)$, $x=4$, memberi $5y=7(8-3)=35$, $y=7$. 

$4(t+1)=3(s-5)$, diberi $s=-3$. Nyatakan urutan $(s,t)$; $4(t+1)=3(-8)=-24$, $t=-7$. Pasangan $(-3,-7)$. 

$b=7a-4$, diberi $a=r$ yang sembarang: pasangan $(r,7r-4)$ meliputi tak hingga solusi selama $r$ real. Jika $r=-1/2$, $b=-15/2$. Jangan menuntut angka khusus ketika parameter memang arbitrer.

Koefisien besar tidak mengubah algoritme. $437x+213y=910$, $x=-200$. Maka $213y=910+87400=88310$, $y=88310/213$. Biarkan rasional eksak; kalkulator digunakan untuk pendekatan jika dibutuhkan.

Contoh didaktik soal tanpa nilai yang disediakan: „$y-x=2$, jika $x=$ ...” tidak menentukan satu pasangan numerik tertentu. Kita tidak boleh mengisi nilai yang hilang secara sewenang-wenang dan mengklaim itu jawaban tunggal.

Solusi umum $(r,r+2)$ jika $r$ bebas. Sumber 5.387 memakai simbol bintang sebagai nilai masukan (dikonfirmasi visual; ekstraksi teks mengosongkannya). Perlakukan simbol tersebut sebagai peubah arbitrer, bukan angka khusus; bentuk ini memperjelas cara memberi jawaban tanpa mengarang data.

## 3. Bentuk linear umum dan semua solusi

Bentuk umum

```math
Ax+By=C,
```

dengan $A,B,C$ real dan $A,B$ tidak keduanya nol untuk sebuah persamaan linear dua peubah efektif.

Jika $B\ne0$, setiap $r\in\mathbb R$ menghasilkan pasangan

```math
(x,y)=\left(r,\frac{C-Ar}{B}\right).
```

Substitusi memberi $Ar+B(C-Ar)/B=C$; sebaliknya setiap solusi memiliki $y$ seperti itu dari operasi ekuivalen. Ini bukti seluruh solusi, bukan sekadar contoh. Jika $A\ne0$, kita juga dapat memakai $y=s$ bebas dan $x=(C-Bs)/A$.

Jika $B=0,A\ne0$, $x=C/A$ tetap, semua $y$ bebas. Ini garis vertikal secara grafik, bukan fungsi $y=f(x)$ karena satu nilai $x$ cocok dengan banyak $y$. Jika $A=0,B\ne0$, $y=C/B$ konstan, setiap $x$ bebas. Contoh $2y=0(x+15)-8$ memberi $y=-4$; untuk $x=1,100,-3/7$ masing-masing pasangan $(1,-4),(100,-4),(-3/7,-4)$. Koefisien nol masih bagian persamaan yang perlu dipahami.

Jika $A=B=0$, bukan linear efektif: $0=C$ identitas jika $C=0$, semua pasangan $\mathbb R^2$; kontradiksi jika $C\ne0$, kosong. Domain diskret juga dapat membatasi pasangan: misalnya $x+y=5$ dengan $x,y$ integer nonnegatif mempunyai enam pasangan, dari $(0,5)$ sampai $(5,0)$; real mempunyai tak hingga.

## 4. Sepuluh keluarga evaluasi model linear

Model berikut hipotetis dan memberikan nilai taksiran, bukan bukti hubungan sebab-akibat. **Regression** (regresi), dari Latin *regredi*, kembali, adalah metode statistik yang dapat mengestimasi hubungan dari data; kita belum menurunkannya. Di sini koefisien diberikan, bukan diestimasi secara independen.

1. **Kecepatan dan tahun acuan.** Model kecepatan perlombaan hipotetis $v=1.7t+120.4$ km/jam, $t$ tahun sejak 2000, data kalibrasi 2001–2010. Tahun 2005 berarti $t=5$, $v=128.9$. Tahun 2010 memberi $137.4$. Tahun 2020 memberi $154.4$ sebagai ekstrapolasi, bukan observasi terkonfirmasi. *Extrapolation* (ekstrapolasi) dari *extra* Latin (di luar) dan pola *interpolation*; di luar rentang data, keandalan model tidak otomatis sama.
2. **Arus dan tegangan ideal.** Jika hubungan hipotetis $I=0.0012V$ dengan $V$ volt, $I$ ampere, maka $V=5$ memberi 0.006 A, $V=12$ memberi 0.0144 A. Koefisien bersatuan A/V, bukan bilangan tanpa makna. Ini evaluasi formula, bukan petunjuk eksperimen listrik.
3. **Hitungan laporan dan observasi.** Model taksiran jumlah paket benar-benar diproses terhadap jumlah tercatat $Y=1.03X+0.8$. Jika laporan 10, estimasi 11.1; jika harus menyatakan hitungan perkiraan bulat, sekitar 11 paket. Statistik boleh menghasilkan pecahan karena estimasi rata-rata; kejadian aktual tidak pecahan.
4. **Hubungan dua pengukuran massa.** Model hipotetis massa suatu komponen terhadap massa total sampel $Y=0.18X+2.4$ gram, $X$ gram. Jika $X=40$, $Y=9.6$ g; jika $X=75$, $Y=15.9$ g. Tidak mengklaim data biologis nyata.
5. **Konsentrasi dan ukuran sampel.** Misal suatu instrumen ideal melaporkan jumlah partikel (juta) $N=0.145h-0.3$ pada indikator $h$ mm. Untuk $h=40$, $N=5.5$ juta; jika 44, $N=6.08$ juta. Angka murni ilustrasi; tidak menafsirkan status kesehatan.
6. **Cacat produksi vs kecepatan mesin.** Model $D=0.6v-0.7$, $v$ unit kecepatan, $D$ rata-rata unit cacat per periode. Untuk $v=10$, $D=5.3$; untuk 15, $8.3$. Nilai negatif bila diekstrapolasi ke nol tidak berarti cacat negatif; domain model terbatas.
7. **Skor dan produktivitas.** Model $P=0.8S-35$ unit/jam; jika skor $S=75$, $P=25$; jika 90, $P=37$. Ini ilustrasi evaluasi taksiran, bukan rekomendasi penilaian pekerja.
8. **Temperatur dan kelarutan.** Model hipotetis massa bahan terlarut $W=0.4T+42$ gram per 100 g pelarut, $T$ Celsius dalam rentang kalibrasi. $T=60$ memberi 66 g, $T=90$ memberi 78 g. Tanpa data tidak menyatakan kelarutan material nyata atau prosedur kimia.
9. **Harga dan permintaan.** $D=-12c+250$ dalam ribu unit, $c$ dalam sen. Harga 0.10 satuan uang (jika 100 sen per unit) berarti $c=10$, $D=130$ ribu unit = 130.000 unit. Harga 0.18 berarti $c=18$, $D=34$ ribu. Jangan memasukkan 0.10 ke formula dalam sen, atau melaporkan 130 unit jika unit model ribuan.
10. **Lama pelatihan dan perubahan keterampilan.** Model $G=18W-6$ kata/menit dengan $W$ minggu, untuk 4 minggu 66, untuk 8 minggu 138. Hubungan linear hipotetis tidak menjamin hasil setiap individu.

Sumber 5.412 kunci memuat angka tidak konsisten pada masukan kedua; substitusi pada formula sumber menghasilkan $0.176(42)-0.64=6.752$ (satuan juta), bukan angka teks yang berbeda. Sumber 5.416 unit adalah ribuan unit, sehingga label „unit” tanpa faktor 1000 mengubah makna. Model nonmiliter dan nonmedis orisinal di atas mempertahankan operasi matematika yang sama dari sumber tanpa mereplikasi konteks atau data tersebut.

## 5. Lima review

- $(5x-2)(2x+7)=10x^2+31x-14$.
- $(6x+5)(6x-5)=36x^2-25$.
- $5[2(x-3)+1]=3[2(x-4)]$: $10x-25=6x-24$, $x=1/4$.
- $-4a-(a-3)\ge2a+10$: $-7a\ge7$, $a\le-1$.
- $-3<5y+7<22$: $-2<y<3$, titik ujung terbuka pada garis bilangan.

Kredit: R2 Ellis–Burzynski §5.8 hlm. 322–328, jawaban 347–348. Seluruh keluarga pasangan terurut, substitusi dua arah, koefisien nol, parameter, data tidak lengkap dan sepuluh model evaluasi serta lima review. Bukti parameterisasi lengkap, kasus vertikal/konstan/degenerat dan batas statistik merupakan perluasan. Grafik garis penuh, kemiringan dan sistem linear tetap dipelajari dalam bagian tersendiri.

## 6. Latihan bertingkat (113 soal)

1–45 koefisien integer/rasional dan substitusi dua arah; 46–63 huruf berbeda dan urutan yang ditentukan; 64–75 koefisien masukan nol; 76–83 koefisien dan masukan besar; 84–91 parameter; 92–113 semua solusi, model, batas dan review. Tentukan pasangan lengkap dengan urutan, cek tiap pasangan di persamaan asli, tulis satuan model.

1. $- x + y=-7$, jika $x=\frac{1}{2}$.

2. $- y=- x - 6$, jika $x=\frac{2}{3}$.

3. $- x - y=-5$, jika $y=- \frac{3}{4}$.

4. $5 y=- x - 4$, jika $x=- \frac{4}{5}$.

5. $- 6 x + 3 y=-3$, jika $x=-5$.

6. $\frac{7 x}{2} - \frac{7 y}{3}=-2$, jika $y=3$.

7. $- \frac{8 x}{3} - 2 y=-1$, jika $x=\frac{7}{3}$.

8. $y=- \frac{9 x}{4}$, jika $x=2$.

9. $- 2 x + y=1$, jika $y=- \frac{9}{5}$.

10. $- y=2 - 11 x$, jika $x=-10$.

11. $- \frac{x}{2} - y=3$, jika $x=- \frac{11}{2}$.

12. $\frac{2 x}{3} + 5 y=4$, jika $y=4$.

13. $- \frac{3 x}{4} + 3 y=5$, jika $x=\frac{13}{4}$.

14. $- \frac{7 y}{3}=6 - \frac{4 x}{5}$, jika $x=\frac{14}{5}$.

15. $- 5 x - 2 y=7$, jika $y=0$.

16. $y=8 - 3 x$, jika $x=- \frac{1}{2}$.

17. $- \frac{7 x}{3} + y=-8$, jika $x=- \frac{2}{3}$.

18. $2 x - y=-7$, jika $y=\frac{3}{4}$.

19. $- \frac{9 x}{5} - y=-6$, jika $x=\frac{4}{5}$.

20. $5 y=- 10 x - 5$, jika $x=5$.

21. $- \frac{11 x}{2} + 3 y=-4$, jika $y=-3$.

22. $- \frac{7 y}{3}=- \frac{x}{3} - 3$, jika $x=- \frac{7}{3}$.

23. $- \frac{x}{2} - 2 y=-2$, jika $x=-2$.

24. $\frac{3 x}{5} + y=-1$, jika $y=\frac{9}{5}$.

25. $- 4 x + y=0$, jika $x=10$.

26. $- y=1 - \frac{5 x}{2}$, jika $x=\frac{11}{2}$.

27. $- 2 x - y=2$, jika $y=-4$.

28. $5 y=3 - \frac{7 x}{4}$, jika $x=- \frac{13}{4}$.

29. $- \frac{8 x}{5} + 3 y=4$, jika $x=- \frac{14}{5}$.

30. $9 x - \frac{7 y}{3}=5$, jika $y=0$.

31. $- 5 x - 2 y=6$, jika $x=\frac{1}{2}$.

32. $y=7 - \frac{11 x}{3}$, jika $x=\frac{2}{3}$.

33. $- \frac{x}{4} + y=8$, jika $y=- \frac{3}{4}$.

34. $- y=- \frac{2 x}{5} - 8$, jika $x=- \frac{4}{5}$.

35. $- 3 x - y=-7$, jika $x=-5$.

36. $2 x + 5 y=-6$, jika $y=3$.

37. $- \frac{5 x}{3} + 3 y=-5$, jika $x=\frac{7}{3}$.

38. $- \frac{7 y}{3}=- \frac{3 x}{2} - 4$, jika $x=2$.

39. $- \frac{7 x}{5} - 2 y=-3$, jika $y=- \frac{9}{5}$.

40. $y=- 8 x - 2$, jika $x=-10$.

41. $- \frac{9 x}{2} + y=-1$, jika $x=- \frac{11}{2}$.

42. $\frac{10 x}{3} - y=0$, jika $y=4$.

43. $- \frac{11 x}{4} - y=1$, jika $x=\frac{13}{4}$.

44. $5 y=2 - \frac{x}{5}$, jika $x=\frac{14}{5}$.

45. $- 2 x + 3 y=3$, jika $y=0$.

46. $- 2 m=- 2 n - 10$, jika $n=-1$.

47. $3 t=- 3 s - 9$, jika $s=0$.

48. $4 u - 4 v=-8$, jika $v=-3$.

49. $5 q=- 5 p - 7$, jika $p=0$.

50. $- 6 k=- 6 h - 6$, jika $h=-5$.

51. $7 a + 7 b=-5$, jika $b=0$.

52. $- m=- 8 n - 4$, jika $n=-7$.

53. $2 t=- 9 s - 3$, jika $s=0$.

54. $u - 3 v=-2$, jika $v=-9$.

55. $4 q=- 2 p - 1$, jika $p=0$.

56. $- 5 k=- 3 h$, jika $h=-11$.

57. $4 a + 6 b=1$, jika $b=0$.

58. $- 7 m=2 - 5 n$, jika $n=-13$.

59. $t=3 - 6 s$, jika $s=0$.

60. $7 u - 2 v=4$, jika $v=-15$.

61. $3 q=5 - 8 p$, jika $p=0$.

62. $- 4 k=6 - 9 h$, jika $h=-17$.

63. $a + 5 b=7$, jika $b=0$.

64. $- 2 y=-4$, jika $x=-3$.

65. $3 y=-3$, jika $x=-2$.

66. $- 4 y=-2$, jika $x=-1$.

67. $5 y=-1$, jika $x=0$.

68. $- 6 y=0$, jika $x=1$.

69. $7 y=1$, jika $x=2$.

70. $- y=2$, jika $x=3$.

71. $2 y=3$, jika $x=4$.

72. $- 3 y=4$, jika $x=-4$.

73. $4 y=5$, jika $x=-3$.

74. $- 5 y=6$, jika $x=-2$.

75. $6 y=7$, jika $x=-1$.

76. $79 x + 55 y=180$, jika $x=-220$.

77. $152 x + 102 y=391$, jika $x=437$.

78. $225 x + 149 y=602$, jika $y=-654$.

79. $298 x + 196 y=813$, jika $x=871$.

80. $371 x + 243 y=1024$, jika $x=-1088$.

81. $444 x + 290 y=1235$, jika $y=1305$.

82. $517 x + 337 y=1446$, jika $x=-1522$.

83. $590 x + 384 y=1657$, jika $x=1739$.

84. $3 x + 2 y=-2$, jika $x=r$.

85. $4 x + 3 y=-1$, jika $x=r$.

86. $5 x + 4 y=0$, jika $x=r$.

87. $6 x + 5 y=1$, jika $x=r$.

88. $7 x + y=2$, jika $x=r$.

89. $8 x + 2 y=3$, jika $x=r$.

90. $9 x + 3 y=4$, jika $x=r$.

91. $10 x + 4 y=5$, jika $x=r$.

92. Apakah $(2,9)$ memenuhi $y=3x+3$? Apakah $(9,2)$?

93. Jelaskan semua solusi $4x-3y=8$.

94. Jelaskan semua solusi $5x=15$ dalam $\mathbb R^2$.

95. Jelaskan semua solusi $-4y+0x=8$.

96. Jelaskan semua solusi $0x+0y=5$.

97. Jelaskan semua solusi $0x+0y=0$.

98. Diberi $x+y=4$ dengan $x,y$ integer nonnegatif. Daftarkan.

99. Model $v=2.1t+106.2$ km/jam, tahun acuan 2010, data 2011–2016. Taksiran 2015,2020.

100. Model $I=0.0009V$ A. Untuk 8 dan 15 V?

101. Model laporan $Y=1.05X+0.4$, X=3 dan 17. Estimasi jumlah aktual?

102. Model komponen sampel $Y=0.22X-1.5$ g; $X=30,65$ g.

103. Indikator $N=0.12h+0.5$ juta partikel, $h=35,50$ mm.

104. Model cacat $D=0.85v-1.1$; $v=8,14$.

105. Model produktivitas $P=0.75S-20$ unit/jam; skor 64,96.

106. Model massa terlarut hipotetis $W=0.35T+40$ g per 100 g pelarut, suhu 50 dan 80.

107. Permintaan $D=180-9c$ ribu unit; harga 0.11 dan 0.16 satuan (100 sen/unit).

108. Model keterampilan $G=22W-9$ kata/menit; 2 dan 7 minggu.

109. Hitung $(7x-3)(2x+5)$.

110. Hitung $(4x+7)(4x-7)$.

111. Selesaikan $4[3(x-2)+1]=2[3(x-4)]$.

112. Selesaikan $-5a-(2a-6)\ge a+14$.

113. Selesaikan $-4<3y+5<14$.

## 7. Pembahasan latihan

1. Substitusi, isolasi y; $(\frac{1}{2},- \frac{13}{2})$ dengan urutan $(x,y)$. Cek $-7=-7$.

2. Substitusi, isolasi y; $(\frac{2}{3},\frac{20}{3})$ dengan urutan $(x,y)$. Cek $-6=-6$.

3. Substitusi, isolasi x; $(\frac{23}{4},- \frac{3}{4})$ dengan urutan $(x,y)$. Cek $-5=-5$.

4. Substitusi, isolasi y; $(- \frac{4}{5},- \frac{16}{25})$ dengan urutan $(x,y)$. Cek $-4=-4$.

5. Substitusi, isolasi y; $(-5,-11)$ dengan urutan $(x,y)$. Cek $-3=-3$.

6. Substitusi, isolasi x; $(\frac{10}{7},3)$ dengan urutan $(x,y)$. Cek $-2=-2$.

7. Substitusi, isolasi y; $(\frac{7}{3},- \frac{47}{18})$ dengan urutan $(x,y)$. Cek $-1=-1$.

8. Substitusi, isolasi y; $(2,- \frac{9}{2})$ dengan urutan $(x,y)$. Cek $0=0$.

9. Substitusi, isolasi x; $(- \frac{7}{5},- \frac{9}{5})$ dengan urutan $(x,y)$. Cek $1=1$.

10. Substitusi, isolasi y; $(-10,-112)$ dengan urutan $(x,y)$. Cek $2=2$.

11. Substitusi, isolasi y; $(- \frac{11}{2},- \frac{1}{4})$ dengan urutan $(x,y)$. Cek $3=3$.

12. Substitusi, isolasi x; $(-24,4)$ dengan urutan $(x,y)$. Cek $4=4$.

13. Substitusi, isolasi y; $(\frac{13}{4},\frac{119}{48})$ dengan urutan $(x,y)$. Cek $5=5$.

14. Substitusi, isolasi y; $(\frac{14}{5},- \frac{282}{175})$ dengan urutan $(x,y)$. Cek $6=6$.

15. Substitusi, isolasi x; $(- \frac{7}{5},0)$ dengan urutan $(x,y)$. Cek $7=7$.

16. Substitusi, isolasi y; $(- \frac{1}{2},\frac{19}{2})$ dengan urutan $(x,y)$. Cek $8=8$.

17. Substitusi, isolasi y; $(- \frac{2}{3},- \frac{86}{9})$ dengan urutan $(x,y)$. Cek $-8=-8$.

18. Substitusi, isolasi x; $(- \frac{25}{8},\frac{3}{4})$ dengan urutan $(x,y)$. Cek $-7=-7$.

19. Substitusi, isolasi y; $(\frac{4}{5},\frac{114}{25})$ dengan urutan $(x,y)$. Cek $-6=-6$.

20. Substitusi, isolasi y; $(5,-11)$ dengan urutan $(x,y)$. Cek $-5=-5$.

21. Substitusi, isolasi x; $(- \frac{10}{11},-3)$ dengan urutan $(x,y)$. Cek $-4=-4$.

22. Substitusi, isolasi y; $(- \frac{7}{3},\frac{20}{21})$ dengan urutan $(x,y)$. Cek $-3=-3$.

23. Substitusi, isolasi y; $(-2,\frac{3}{2})$ dengan urutan $(x,y)$. Cek $-2=-2$.

24. Substitusi, isolasi x; $(- \frac{14}{3},\frac{9}{5})$ dengan urutan $(x,y)$. Cek $-1=-1$.

25. Substitusi, isolasi y; $(10,40)$ dengan urutan $(x,y)$. Cek $0=0$.

26. Substitusi, isolasi y; $(\frac{11}{2},\frac{51}{4})$ dengan urutan $(x,y)$. Cek $1=1$.

27. Substitusi, isolasi x; $(1,-4)$ dengan urutan $(x,y)$. Cek $2=2$.

28. Substitusi, isolasi y; $(- \frac{13}{4},\frac{139}{80})$ dengan urutan $(x,y)$. Cek $3=3$.

29. Substitusi, isolasi y; $(- \frac{14}{5},- \frac{4}{25})$ dengan urutan $(x,y)$. Cek $4=4$.

30. Substitusi, isolasi x; $(\frac{5}{9},0)$ dengan urutan $(x,y)$. Cek $5=5$.

31. Substitusi, isolasi y; $(\frac{1}{2},- \frac{17}{4})$ dengan urutan $(x,y)$. Cek $6=6$.

32. Substitusi, isolasi y; $(\frac{2}{3},\frac{41}{9})$ dengan urutan $(x,y)$. Cek $7=7$.

33. Substitusi, isolasi x; $(-35,- \frac{3}{4})$ dengan urutan $(x,y)$. Cek $8=8$.

34. Substitusi, isolasi y; $(- \frac{4}{5},\frac{192}{25})$ dengan urutan $(x,y)$. Cek $-8=-8$.

35. Substitusi, isolasi y; $(-5,22)$ dengan urutan $(x,y)$. Cek $-7=-7$.

36. Substitusi, isolasi x; $(- \frac{21}{2},3)$ dengan urutan $(x,y)$. Cek $-6=-6$.

37. Substitusi, isolasi y; $(\frac{7}{3},- \frac{10}{27})$ dengan urutan $(x,y)$. Cek $-5=-5$.

38. Substitusi, isolasi y; $(2,3)$ dengan urutan $(x,y)$. Cek $-4=-4$.

39. Substitusi, isolasi x; $(\frac{33}{7},- \frac{9}{5})$ dengan urutan $(x,y)$. Cek $-3=-3$.

40. Substitusi, isolasi y; $(-10,78)$ dengan urutan $(x,y)$. Cek $-2=-2$.

41. Substitusi, isolasi y; $(- \frac{11}{2},- \frac{103}{4})$ dengan urutan $(x,y)$. Cek $-1=-1$.

42. Substitusi, isolasi x; $(\frac{6}{5},4)$ dengan urutan $(x,y)$. Cek $0=0$.

43. Substitusi, isolasi y; $(\frac{13}{4},- \frac{159}{16})$ dengan urutan $(x,y)$. Cek $1=1$.

44. Substitusi, isolasi y; $(\frac{14}{5},\frac{36}{125})$ dengan urutan $(x,y)$. Cek $2=2$.

45. Substitusi, isolasi x; $(- \frac{3}{2},0)$ dengan urutan $(x,y)$. Cek $3=3$.

46. Substitusi, isolasi m; $(-1,4)$ dengan urutan $(n,m)$. Cek $-10=-10$.

47. Substitusi, isolasi t; $(0,-3)$ dengan urutan $(s,t)$. Cek $-9=-9$.

48. Substitusi, isolasi u; $(-5,-3)$ dengan urutan $(u,v)$. Cek $-8=-8$.

49. Substitusi, isolasi q; $(0,- \frac{7}{5})$ dengan urutan $(p,q)$. Cek $-7=-7$.

50. Substitusi, isolasi k; $(-5,-4)$ dengan urutan $(h,k)$. Cek $-6=-6$.

51. Substitusi, isolasi a; $(- \frac{5}{7},0)$ dengan urutan $(a,b)$. Cek $-5=-5$.

52. Substitusi, isolasi m; $(-7,-52)$ dengan urutan $(n,m)$. Cek $-4=-4$.

53. Substitusi, isolasi t; $(0,- \frac{3}{2})$ dengan urutan $(s,t)$. Cek $-3=-3$.

54. Substitusi, isolasi u; $(-29,-9)$ dengan urutan $(u,v)$. Cek $-2=-2$.

55. Substitusi, isolasi q; $(0,- \frac{1}{4})$ dengan urutan $(p,q)$. Cek $-1=-1$.

56. Substitusi, isolasi k; $(-11,- \frac{33}{5})$ dengan urutan $(h,k)$. Cek $0=0$.

57. Substitusi, isolasi a; $(\frac{1}{4},0)$ dengan urutan $(a,b)$. Cek $1=1$.

58. Substitusi, isolasi m; $(-13,- \frac{67}{7})$ dengan urutan $(n,m)$. Cek $2=2$.

59. Substitusi, isolasi t; $(0,3)$ dengan urutan $(s,t)$. Cek $3=3$.

60. Substitusi, isolasi u; $(- \frac{26}{7},-15)$ dengan urutan $(u,v)$. Cek $4=4$.

61. Substitusi, isolasi q; $(0,\frac{5}{3})$ dengan urutan $(p,q)$. Cek $5=5$.

62. Substitusi, isolasi k; $(-17,- \frac{159}{4})$ dengan urutan $(h,k)$. Cek $6=6$.

63. Substitusi, isolasi a; $(7,0)$ dengan urutan $(a,b)$. Cek $7=7$.

64. Substitusi, isolasi y; $(-3,2)$ dengan urutan $(x,y)$. Cek $-4=-4$.

65. Substitusi, isolasi y; $(-2,-1)$ dengan urutan $(x,y)$. Cek $-3=-3$.

66. Substitusi, isolasi y; $(-1,\frac{1}{2})$ dengan urutan $(x,y)$. Cek $-2=-2$.

67. Substitusi, isolasi y; $(0,- \frac{1}{5})$ dengan urutan $(x,y)$. Cek $-1=-1$.

68. Substitusi, isolasi y; $(1,0)$ dengan urutan $(x,y)$. Cek $0=0$.

69. Substitusi, isolasi y; $(2,\frac{1}{7})$ dengan urutan $(x,y)$. Cek $1=1$.

70. Substitusi, isolasi y; $(3,-2)$ dengan urutan $(x,y)$. Cek $2=2$.

71. Substitusi, isolasi y; $(4,\frac{3}{2})$ dengan urutan $(x,y)$. Cek $3=3$.

72. Substitusi, isolasi y; $(-4,- \frac{4}{3})$ dengan urutan $(x,y)$. Cek $4=4$.

73. Substitusi, isolasi y; $(-3,\frac{5}{4})$ dengan urutan $(x,y)$. Cek $5=5$.

74. Substitusi, isolasi y; $(-2,- \frac{6}{5})$ dengan urutan $(x,y)$. Cek $6=6$.

75. Substitusi, isolasi y; $(-1,\frac{7}{6})$ dengan urutan $(x,y)$. Cek $7=7$.

76. Substitusi, isolasi y; $(-220,\frac{3512}{11})$ dengan urutan $(x,y)$. Cek $180=180$.

77. Substitusi, isolasi y; $(437,- \frac{22011}{34})$ dengan urutan $(x,y)$. Cek $391=391$.

78. Substitusi, isolasi x; $(\frac{98048}{225},-654)$ dengan urutan $(x,y)$. Cek $602=602$.

79. Substitusi, isolasi y; $(871,- \frac{258745}{196})$ dengan urutan $(x,y)$. Cek $813=813$.

80. Substitusi, isolasi y; $(-1088,\frac{404672}{243})$ dengan urutan $(x,y)$. Cek $1024=1024$.

81. Substitusi, isolasi x; $(- \frac{10195}{12},1305)$ dengan urutan $(x,y)$. Cek $1235=1235$.

82. Substitusi, isolasi y; $(-1522,\frac{788320}{337})$ dengan urutan $(x,y)$. Cek $1446=1446$.

83. Substitusi, isolasi y; $(1739,- \frac{341451}{128})$ dengan urutan $(x,y)$. Cek $1657=1657$.

84. Substitusi, isolasi y; $(r,- \frac{3 r}{2} - 1)$ dengan urutan $(x,y)$. Cek $-2=-2$.

85. Substitusi, isolasi y; $(r,- \frac{4 r}{3} - \frac{1}{3})$ dengan urutan $(x,y)$. Cek $-1=-1$.

86. Substitusi, isolasi y; $(r,- \frac{5 r}{4})$ dengan urutan $(x,y)$. Cek $0=0$.

87. Substitusi, isolasi y; $(r,\frac{1}{5} - \frac{6 r}{5})$ dengan urutan $(x,y)$. Cek $1=1$.

88. Substitusi, isolasi y; $(r,2 - 7 r)$ dengan urutan $(x,y)$. Cek $2=2$.

89. Substitusi, isolasi y; $(r,\frac{3}{2} - 4 r)$ dengan urutan $(x,y)$. Cek $3=3$.

90. Substitusi, isolasi y; $(r,\frac{4}{3} - 3 r)$ dengan urutan $(x,y)$. Cek $4=4$.

91. Substitusi, isolasi y; $(r,\frac{5}{4} - \frac{5 r}{2})$ dengan urutan $(x,y)$. Cek $5=5$.

92. Pasangan pertama ya, kedua tidak: $3(9)+3=30$.

93. $(r,(4r-8)/3)$ untuk setiap real $r$; cek melalui substitusi.

94. $(3,r)$ untuk setiap real $r$; garis vertikal.

95. $(r,-2)$ untuk setiap real $r$; garis horizontal.

96. Himpunan kosong karena $0\ne5$.

97. Seluruh pasangan real $\mathbb R^2$.

98. $(0,4),(1,3),(2,2),(3,1),(4,0)$.

99. $t=5,10$: 116.7,127.2 km/jam. Tahun 2020 di luar data, hanya ekstrapolasi.

100. 0.0072,0.0135 A.

101. 3.55 dan 18.25; jika perlu bulat sekitar 4 dan 18, bukan kepastian aktual.

102. 5.1 dan 12.8 g.

103. 4.7 dan 6.5 juta partikel.

104. 5.7 dan 10.8 rata-rata per periode.

105. 28 dan 52 unit/jam.

106. 57.5 dan 68 g.

107. $c=11,16$, $D=81,36$ ribu unit = 81.000 dan 36.000 unit.

108. 35 dan 145 kata/menit.

109. $14x^2+29x-15$.

110. $16x^2-49$.

111. $12x-20=6x-24$, $6x=-4$, $x=-2/3$.

112. $-8a\ge8$, jadi $a\le-1$.

113. $-3<y<3$.

## 8. Evaluasi penguasaan (25 soal)

1. $3 x - 2 y=-3$, jika $x=-2$.

2. $4 x + 3 y=-2$, jika $y=- \frac{5}{3}$.

3. $5 x - 4 y=-1$, jika $x=- \frac{4}{3}$.

4. $6 x + 5 y=0$, jika $y=-1$.

5. $7 x - y=1$, jika $x=- \frac{2}{3}$.

6. $8 x + 2 y=2$, jika $y=- \frac{1}{3}$.

7. $2 x - 3 y=3$, jika $x=0$.

8. $3 x + 4 y=4$, jika $y=\frac{1}{3}$.

9. $4 x - 5 y=-4$, jika $x=\frac{2}{3}$.

10. $5 x + y=-3$, jika $y=1$.

11. $6 x - 2 y=-2$, jika $x=\frac{4}{3}$.

12. $7 x + 3 y=-1$, jika $y=\frac{5}{3}$.

13. $8 x - 4 y=0$, jika $x=2$.

14. $2 x + 5 y=1$, jika $y=\frac{7}{3}$.

15. $3 x - y=2$, jika $x=\frac{8}{3}$.

16. $4 x + 2 y=3$, jika $y=3$.

17. $5 x - 3 y=4$, jika $x=\frac{10}{3}$.

18. $6 x + 4 y=-4$, jika $y=\frac{11}{3}$.

19. Jika y dipilih dahulu sebagai data dalam konvensi $(x,y)$, apakah urutan pasangan berubah?

20. Berikan seluruh solusi $3x=6$ di $\mathbb R^2$.

21. Berikan seluruh solusi $0x+0y=0$.

22. Model harga $D=300-15c$ ribu unit, harga 0.12 (100 sen per unit). Hitung dan tulis unit.

23. Model kecepatan tahun sejak 2010, kalibrasi 2011–2015. Apakah keluaran untuk 2025 merupakan pengukuran?

24. Jika masukan $r$ arbitrer pada $5x+4y=9$, dengan $x=r$, semua pasangan?

25. Meminta satu pasangan tetapi nilai masukan tidak diberikan: apa yang sebaiknya dilakukan?

## 9. Pembahasan evaluasi (buka sesudah selesai)

1. Substitusi, isolasi y; $(-2,- \frac{3}{2})$ dengan urutan $(x,y)$. Cek $-3=-3$.

2. Substitusi, isolasi x; $(\frac{3}{4},- \frac{5}{3})$ dengan urutan $(x,y)$. Cek $-2=-2$.

3. Substitusi, isolasi y; $(- \frac{4}{3},- \frac{17}{12})$ dengan urutan $(x,y)$. Cek $-1=-1$.

4. Substitusi, isolasi x; $(\frac{5}{6},-1)$ dengan urutan $(x,y)$. Cek $0=0$.

5. Substitusi, isolasi y; $(- \frac{2}{3},- \frac{17}{3})$ dengan urutan $(x,y)$. Cek $1=1$.

6. Substitusi, isolasi x; $(\frac{1}{3},- \frac{1}{3})$ dengan urutan $(x,y)$. Cek $2=2$.

7. Substitusi, isolasi y; $(0,-1)$ dengan urutan $(x,y)$. Cek $3=3$.

8. Substitusi, isolasi x; $(\frac{8}{9},\frac{1}{3})$ dengan urutan $(x,y)$. Cek $4=4$.

9. Substitusi, isolasi y; $(\frac{2}{3},\frac{4}{3})$ dengan urutan $(x,y)$. Cek $-4=-4$.

10. Substitusi, isolasi x; $(- \frac{4}{5},1)$ dengan urutan $(x,y)$. Cek $-3=-3$.

11. Substitusi, isolasi y; $(\frac{4}{3},5)$ dengan urutan $(x,y)$. Cek $-2=-2$.

12. Substitusi, isolasi x; $(- \frac{6}{7},\frac{5}{3})$ dengan urutan $(x,y)$. Cek $-1=-1$.

13. Substitusi, isolasi y; $(2,4)$ dengan urutan $(x,y)$. Cek $0=0$.

14. Substitusi, isolasi x; $(- \frac{16}{3},\frac{7}{3})$ dengan urutan $(x,y)$. Cek $1=1$.

15. Substitusi, isolasi y; $(\frac{8}{3},6)$ dengan urutan $(x,y)$. Cek $2=2$.

16. Substitusi, isolasi x; $(- \frac{3}{4},3)$ dengan urutan $(x,y)$. Cek $3=3$.

17. Substitusi, isolasi y; $(\frac{10}{3},\frac{38}{9})$ dengan urutan $(x,y)$. Cek $4=4$.

18. Substitusi, isolasi x; $(- \frac{28}{9},\frac{11}{3})$ dengan urutan $(x,y)$. Cek $-4=-4$.

19. Tidak; urutan yang dideklarasikan tetap. Nilai x dihitung dari y, tetap x dahulu.

20. $(2,r)$ untuk setiap real r; y bebas.

21. Seluruh pasangan real.

22. $c=12$, $D=120$ ribu unit = 120.000 unit.

23. Bukan; itu ekstrapolasi dengan ketidakpastian yang tidak dihilangkan oleh evaluasi formula.

24. $(r,(9-5r)/4)$ setiap real r.

25. Berikan semua solusi secara parameter, atau nyatakan satu contoh sebagai contoh ketika diminta; jangan menyatakan angka pilihan sebagai satu-satunya jawaban.

## 10. Remediasi dan arah berikutnya

Target 22 dari 25; tujuh butir terakhir harus memahami urutan, semua pasangan, domain, unit dan ekstrapolasi. Jika kesalahan adalah aljabar pecahan atau tanda, ulangi Bab 1.3 A. Jika salah memilih unit model, ulangi Bab 1.3 B dan §4. Berikutnya paket E5 yang menyatukan persamaan satu dan dua peubah, terjemahan verbal, model dan pertidaksamaan. Sistem dua persamaan dan grafik garis penuh tetap terpisah.
