# Bab 4.2 A — Persamaan rasional: kandidat, domain dan solusi

**Prasyarat:** persamaan Bab 1.3 A, faktorisasi Bab 3.2, semua bagian Bab 4.1.

## 1. Kesetaraan meminta solusi, bukan penyederhanaan belaka

Ekspresi $3/(x-1)$ memiliki nilai untuk setiap $x\ne1$. Persamaan $3/(x-1)=2$ meminta nilai tertentu. Domain adalah kumpulan semua masukan yang membuat **kedua ruas asli** bermakna; himpunan solusi adalah bagian domain yang membuat kesetaraan benar. 

**Rational equation** (persamaan rasional) ialah persamaan yang kedua ruasnya merupakan ekspresi rasional atau jumlah dari ekspresi tersebut. Nama *rational* berasal dari Latin *ratio*, berkaitan dengan perbandingan/perhitungan, bukan penilaian bahwa persamaan lebih masuk akal. **Candidate** (kandidat) adalah nilai yang diperoleh dari persamaan hasil transformasi, istilah melalui Latin *candidatus*, calon. **Extraneous** (asing/semu), dari Latin *extraneus*, dari luar. Kandidat semu adalah nilai yang bukan solusi persamaan asli, walau menjadi solusi bentuk perantara. Di sini pengalian oleh LCD tidak menciptakan solusi palsu **di dalam domain**; jika muncul, biasanya kita meninggalkan domain atau salah menghitung.

## 2. Empat langkah yang tidak boleh dipertukarkan

1. Catat seluruh denominator asli dan syarat nonnol.
2. Cari LCD atau suatu kelipatan bersama nonnol pada domain; kalikan **setiap** suku kedua ruas.
3. Selesaikan persamaan polinomial yang tersisa.
4. Iris hasil dengan domain, lalu substitusi ke persamaan asli. Kesalahan hitung dapat diketahui dari langkah terakhir.

Bukti: jika $L$ adalah kelipatan denominator dan $L(x)\ne0$ pada domain $\mathcal D$, maka untuk $x\in\mathcal D$,

$$A(x)=B(x)\quad\Longleftrightarrow\quad L(x)A(x)=L(x)B(x).$$

Arah maju mengalikan; arah balik membagi oleh $L(x)$, sah menurut domain. Jika memakai kelipatan bersama tambahan dengan nol baru di dalam domain, arah balik hanya sah pada bagian nonnol. Contoh $(x-2)(x+1)=0$ diperoleh dengan mengalikan persamaan $x-2=0$ dengan $x+1$. Kandidat $-1$ tidak sah. Pilihan LCD yang tepat menghindari tambahan itu. Kita tidak „menghapus pecahan” secara ajaib, melainkan memanfaatkan ekuivalensi.

## 3. Denominator konstan, linear dan berbagi faktor

### 3.1 Konstanta

$$\frac{x+3}{5}+\frac{2x-1}{6}=\frac{11}{15}.$$

Semua real boleh. LCD 30. Diperoleh $6(x+3)+5(2x-1)=22$, jadi $16x+13=22$, $x=9/16$. Cek kiri $57/80+1/48=11/15$ tepat. Kelipatan 60 juga bisa, tetapi hitungan lebih panjang.

### 3.2 Peubah pada penyebut

$$\frac{5}{x-2}=\frac{3}{x+4}.$$

Domain $\mathbb R\setminus\{2,-4\}$. LCD $(x-2)(x+4)$. Maka $5(x+4)=3(x-2)$, $2x=-26$, $x=-13$. Cek $5/(-15)=3/(-9)=-1/3$. Bentuk $5/(x-2)=3$ juga dikerjakan sama; jangan langsung menyangka $x-2$ merupakan pembilang.

### 3.3 Semua calon terlarang atau hanya sebagian

$$\frac{7x}{x-3}=2+\frac{21}{x-3}.$$

Setelah domain $x\ne3$, kalikan $x-3$: $7x=2x-6+21$, sehingga $x=3$. Namun persamaan asal tidak terdefinisi di 3. Tidak ada solusi. Bahwa kita dapat menyederhanakan ke $7(x-3)$ tidak membuat lubang terisi.

Contoh sebagian: $\frac{x^2-1}{x-1}=4$ memberi $(x-1)(x+1)=4(x-1)$, lalu $(x-1)(x-3)=0$. Calon 1 dan 3; hanya 3 sah. Cek $(9-1)/(3-1)=4$. 

Identitas $\frac{x^2-4}{x-2}=x+2$ berlaku untuk seluruh real selain 2, bukan untuk semua real. Kontradiksi $1/(x+3)=2/(x+3)$ memberi $1=2$, tidak ada solusi.

### 3.4 Faktor kuadrat

$$\frac{2}{x}+\frac{3x}{x+2}=\frac{3x^2+x+8}{x^2+2x}.$$

Denominator terakhir $x(x+2)$; larangan 0 dan −2. Kalikan LCD: $2(x+2)+3x^2=3x^2+x+8$ sehingga $x=4$. Cek kiri $1/2+2=5/2$, kanan $60/24=5/2$. 

Dalam $\frac{1}{x^2-9}+\frac{2}{x-3}=\frac{3}{x+3}$, pembagi perlu difaktorkan. Kalikan $(x-3)(x+3)$, $1+2(x+3)=3(x-3)$, $x=16$ sah. Jangan memperlakukan $x^2-9$ seperti pangkat yang dapat dipisahkan menjadi denominator dua suku.

## 4. Ketika persamaan hasilnya kuadrat

$$\frac{12}{a^2}-\frac1a=1.$$

Larangan $a=0$. Kalikan $a^2$: $12-a=a^2$; $(a+4)(a-3)=0$, $a=-4$ atau 3. Cek $12/16+1/4=1$, $12/9-1/3=1$. Kedua solusi sah.

Contoh $25/x^2=1$: setelah dikali $x^2$, akar $x=\pm5$, bukan 5 saja. Tanda akar utama $\sqrt{25}=5$ berbeda dari mencari seluruh solusi $x^2=25$. Contoh $1/x^2=-1$ tidak punya solusi real karena kiri positif pada domain. Kuadrat dengan akar ulang $\frac1{x^2}-\frac2x=-1$ menghasilkan $(x-1)^2=0$, hanya satu solusi.

Contoh lebih rumit: $1/x+1/(x-2)=3/4$. Domain $x\ne0,2$. Kalikan $4x(x-2)$:
$4(x-2)+4x=3x(x-2)$, jadi $3x^2-14x+8=(3x-2)(x-4)=0$. Calon $2/3,4$; keduanya sah. Cek $3/2-3/4=3/4$ dan $1/4+1/2=3/4$. Bila polinomial kuadrat tidak bisa difaktorkan dengan koefisien rasional, melengkapkan kuadrat menghasilkan akar real eksak bila ada; teori lengkap kuadrat akan dipelajari tersendiri. 

## 5. Persamaan literal: memilih target sebelum membagi

Persamaan literal memuat beberapa simbol; yang lain diperlakukan sebagai parameter (konstanta selama satu penyelesaian). Ini tidak berarti semua parameter nonnol. Jika koefisien target dapat nol, pisahkan kasus. Simbol $B_2$ mungkin sebuah besaran, bukan $B$ kuadrat.

### 5.1 Target di numerator, faktor dan kelompok

- $V=kM/D$, target $M$. Domain $D\ne0$. $VD=kM$. Jika $k\ne0$, $M=VD/k$. Jika $k=0,V=0$, setiap $M$; jika $k=0,V\ne0$, tak ada.
- $H=nab$ untuk $n$, jika $ab\ne0$, $n=H/(ab)$; jika $ab=0$, seluruh nilai jika $H=0$, selainnya kosong.
- $U=mc^2$ untuk $m$; $c\ne0$ memberi $U/c^2$; $c=0$ berarti $U=0$ untuk semua $m$ atau tak ada solusi.
- $P=2(l+w)$ untuk $w$ memberi $P/2-l$. Perhatikan huruf $l$ tidak sama dengan angka 1.
- $A=h(b+B)/2$ untuk $B$ memberi $2A/h-b$ bila $h\ne0$; jika $h=0$, harus $A=0$.
- $G=P(1+rt)$ untuk $r$ memberi $(G-P)/(Pt)$ bila $Pt\ne0$; bila $Pt=0$, bentuk awal menjadi $G=P$, seluruh $r$ jika benar, tak ada jika salah.
- $Z=x-x/s$ untuk $x$, $s\ne0$. Kalikan $s$: $Zs=x(s-1)$, jadi $x=Zs/(s-1)$ untuk $s\ne1$; pada $s=1,Z=0$ semua $x$, lainnya tidak ada.
- $F=C/W$ untuk $W$ dengan $W\ne0$, menjadi $FW=C$. Jika $F\ne0,C\ne0$, $W=C/F$. Jika $F=C=0$, semua $W\ne0$; jika hanya salah satu nol, tak ada.
- $K=h(s_1+s_2)/3$ untuk $s_2$, $h\ne0$ memberi $3K/h-s_1$, cabang $h=0$ seperti contoh luas.
- $J=\frac{\pi}{4}(a^2+h^2)$ untuk **$h^2$**, memberi $h^2=4J/\pi-a^2$. Jika target $h$ real, kanan harus nonnegatif; ambil kedua tanda atau hanya positif bila $h$ panjang fisik. Jangan menganggap menyelesaikan $h^2$ sama dengan menyelesaikan $h$.

### 5.2 Target di denominator

$$I=\frac E{R+r},\qquad R+r\ne0.$$

Jika $I\ne0$ dan $E\ne0$, $R=E/I-r$. Jika $I=E=0$, semua $R\ne-r$. Jika tepat salah satu nol, tak ada solusi. Model fisik dapat mempersempit $R$ menjadi nonnegatif; jangan mencampur aturan konteks dan definisi aljabar.

$$\frac1R=\frac1E+\frac1F,\quad R,E,F\ne0.$$

Kalikan $REF$: $EF=RF+RE$, sehingga $F(E-R)=RE$. Karena $RE\ne0$, jika $E=R$ tak ada solusi. Jika $E\ne R$, $F=RE/(E-R)$ nonnol. Ini kasus khusus ketika pembagi baru nol menandakan kontradiksi, bukan sekadar formula tak terdefinisi.

$$Q=\frac{3mn}{s+t},\quad s+t\ne0.$$

Jika $Q$ dan $mn$ nonnol, $s=3mn/Q-t$. Jika keduanya nol, semua $s\ne-t$; jika hanya satu nol, tidak ada. Formula target $D$ pada $V=kMm/D$ sama pola. 

## 6. Lima review sumber

- $(3x^2y^{-3})^{-2}=y^6/(9x^4)$, $x,y\ne0$.
- $x^4-81=(x-3)(x+3)(x^2+9)$ di koefisien real (kuadrat terakhir tidak punya akar real).
- Kemiringan (*slope*) garis mengukur perubahan vertikal per perubahan horizontal; garis vertikal tidak memiliki kemiringan real hingga. Bab koordinat akan mengajarkannya secara lengkap; ini review, bukan penutupan seksi geometri.
- Produk tiga pecahan: $(x-2)/(x+1)\cdot(x+1)/(x-5)\cdot(x-5)/(x+4)=(x-2)/(x+4)$ pada $x\ne-1,5,-4$.
- Jumlah: $3x/(x+2)+1/(x-4)=(3x^2-11x+2)/((x+2)(x-4))$, $x\ne-2,4$.

Kredit: [R2 Ellis–Burzynski §§8.7 hlm. 591–600, jawaban 648–649](../../REFERENCES.md#r2). Semua formula latihan dan contoh baru, dengan syarat parameter lengkap ditambahkan. Penalaran dua arah dan pemisahan domain merupakan pendalaman.

## 7. Latihan bertingkat (120 soal)

Untuk 1–102 selesaikan persamaan rasional menggunakan LCD dan domain asli. Untuk 103–115, isolasi target literal dan uji kasus nol. Sisanya review.

1. $\\frac{x + 1}{3}+\\frac{2 x - 1}{4}=\\frac{2}{3}$

2. $\\frac{x + 2}{4}+\\frac{2 x - 2}{5}=\\frac{3}{4}$

3. $\\frac{x + 3}{5}+\\frac{2 x - 3}{6}=\\frac{4}{5}$

4. $\\frac{x + 4}{6}+\\frac{2 x - 4}{7}=\\frac{5}{2}$

5. $\\frac{x + 5}{2}+\\frac{2 x - 5}{8}=\\frac{6}{3}$

6. $\\frac{x + 6}{3}+\\frac{2 x - 6}{9}=\\frac{7}{4}$

7. $\\frac{x + 7}{4}+\\frac{2 x - 7}{3}=\\frac{8}{5}$

8. $\\frac{x + 8}{5}+\\frac{2 x - 8}{4}=\\frac{9}{2}$

9. $\\frac{x + 9}{6}+\\frac{2 x - 9}{5}=\\frac{10}{3}$

10. $\\frac{x + 10}{2}+\\frac{2 x - 10}{6}=\\frac{11}{4}$

11. $\\frac{x + 11}{3}+\\frac{2 x - 11}{7}=\\frac{12}{5}$

12. $\\frac{x + 12}{4}+\\frac{2 x - 12}{8}=\\frac{13}{2}$

13. $\\frac{x + 13}{5}+\\frac{2 x - 13}{9}=\\frac{14}{3}$

14. $\\frac{x + 14}{6}+\\frac{2 x - 14}{3}=\\frac{15}{4}$

15. $\\frac{x + 15}{2}+\\frac{2 x - 15}{4}=\\frac{16}{5}$

16. $\\frac{x + 16}{3}+\\frac{2 x - 16}{5}=\\frac{17}{2}$

17. $\\frac{x + 17}{4}+\\frac{2 x - 17}{6}=\\frac{18}{3}$

18. $\\frac{x + 18}{5}+\\frac{2 x - 18}{7}=\\frac{19}{4}$

19. $\\frac{x + 19}{6}+\\frac{2 x - 19}{8}=\\frac{20}{5}$

20. $\\frac{x + 20}{2}+\\frac{2 x - 20}{9}=\\frac{21}{2}$

21. $\\frac{x + 21}{3}+\\frac{2 x - 21}{3}=\\frac{22}{3}$

22. $\\frac{x + 22}{4}+\\frac{2 x - 22}{4}=\\frac{23}{4}$

23. $\\frac{3}{x - 2}=\\frac{2}{x + 3}$

24. $\\frac{4}{x - 3}=\\frac{3}{x + 4}$

25. $\\frac{5}{x - 4}=\\frac{4}{x + 5}$

26. $\\frac{6}{x - 5}=\\frac{1}{x + 6}$

27. $\\frac{7}{x - 6}=\\frac{2}{x + 2}$

28. $\\frac{8}{x - 7}=\\frac{3}{x + 3}$

29. $\\frac{9}{x - 1}=\\frac{4}{x + 4}$

30. $\\frac{10}{x - 2}=\\frac{1}{x + 5}$

31. $\\frac{11}{x - 3}=\\frac{2}{x + 6}$

32. $\\frac{12}{x - 4}=\\frac{3}{x + 2}$

33. $\\frac{13}{x - 5}=\\frac{4}{x + 3}$

34. $\\frac{14}{x - 6}=\\frac{1}{x + 4}$

35. $\\frac{15}{x - 7}=\\frac{2}{x + 5}$

36. $\\frac{16}{x - 1}=\\frac{3}{x + 6}$

37. $\\frac{17}{x - 2}=\\frac{4}{x + 2}$

38. $\\frac{18}{x - 3}=\\frac{1}{x + 3}$

39. $\\frac{19}{x - 4}=\\frac{2}{x + 4}$

40. $\\frac{20}{x - 5}=\\frac{3}{x + 5}$

41. $\\frac{21}{x - 6}=\\frac{4}{x + 6}$

42. $\\frac{22}{x - 7}=\\frac{1}{x + 2}$

43. $\\frac{23}{x - 1}=\\frac{2}{x + 3}$

44. $\\frac{24}{x - 2}=\\frac{3}{x + 4}$

45. $\\frac{3}{x - 2}+\\frac{x + 1}{x + 4}=\\frac{x^{2} - x + 1}{x^{2} + 2 x - 8}$

46. $\\frac{4}{x - 3}+\\frac{x + 2}{x + 5}=\\frac{x^{2} + 2}{x^{2} + 2 x - 15}$

47. $\\frac{5}{x - 4}+\\frac{x + 3}{x + 6}=\\frac{x^{2} + x + 3}{x^{2} + 2 x - 24}$

48. $\\frac{6}{x - 5}+\\frac{x + 4}{x + 7}=\\frac{x^{2} - 2 x + 4}{x^{2} + 2 x - 35}$

49. $\\frac{7}{x - 1}+\\frac{x + 5}{x + 8}=\\frac{x^{2} - x + 5}{x^{2} + 7 x - 8}$

50. $\\frac{8}{x - 2}+\\frac{x + 6}{x + 9}=\\frac{x^{2} + 6}{x^{2} + 7 x - 18}$

51. $\\frac{9}{x - 3}+\\frac{x + 7}{x + 3}=\\frac{x^{2} + x + 7}{x^{2} - 9}$

52. $\\frac{10}{x - 4}+\\frac{x + 8}{x + 4}=\\frac{x^{2} - 2 x + 8}{x^{2} - 16}$

53. $\\frac{11}{x - 5}+\\frac{x + 9}{x + 5}=\\frac{x^{2} - x + 9}{x^{2} - 25}$

54. $\\frac{12}{x - 1}+\\frac{x + 10}{x + 6}=\\frac{x^{2} + 10}{x^{2} + 5 x - 6}$

55. $\\frac{13}{x - 2}+\\frac{x + 11}{x + 7}=\\frac{x^{2} + x + 11}{x^{2} + 5 x - 14}$

56. $\\frac{14}{x - 3}+\\frac{x + 12}{x + 8}=\\frac{x^{2} - 2 x + 12}{x^{2} + 5 x - 24}$

57. $\\frac{15}{x - 4}+\\frac{x + 13}{x + 9}=\\frac{x^{2} - x + 13}{x^{2} + 5 x - 36}$

58. $\\frac{16}{x - 5}+\\frac{x + 14}{x + 3}=\\frac{x^{2} + 14}{x^{2} - 2 x - 15}$

59. $\\frac{17}{x - 1}+\\frac{x + 15}{x + 4}=\\frac{x^{2} + x + 15}{x^{2} + 3 x - 4}$

60. $\\frac{18}{x - 2}+\\frac{x + 16}{x + 5}=\\frac{x^{2} - 2 x + 16}{x^{2} + 3 x - 10}$

61. $\\frac{19}{x - 3}+\\frac{x + 17}{x + 6}=\\frac{x^{2} - x + 17}{x^{2} + 3 x - 18}$

62. $\\frac{20}{x - 4}+\\frac{x + 18}{x + 7}=\\frac{x^{2} + 18}{x^{2} + 3 x - 28}$

63. $\\frac{6}{x^{2}}+\\frac{-1}{x}=1$

64. $\\frac{12}{x^{2}}+\\frac{-1}{x}=1$

65. $\\frac{20}{x^{2}}+\\frac{-1}{x}=1$

66. $\\frac{30}{x^{2}}+\\frac{-1}{x}=1$

67. $\\frac{42}{x^{2}}+\\frac{-1}{x}=1$

68. $\\frac{8}{x^{2}}+\\frac{-7}{x}=1$

69. $\\frac{4}{x^{2}}+\\frac{0}{x}=1$

70. $\\frac{9}{x^{2}}+\\frac{0}{x}=1$

71. $\\frac{16}{x^{2}}+\\frac{0}{x}=1$

72. $\\frac{25}{x^{2}}+\\frac{0}{x}=1$

73. $\\frac{36}{x^{2}}+\\frac{0}{x}=1$

74. $\\frac{7}{x^{2}}+\\frac{-6}{x}=1$

75. $\\frac{16}{x^{2}}+\\frac{-6}{x}=1$

76. $\\frac{6}{x^{2}}+\\frac{1}{x}=1$

77. $\\frac{12}{x^{2}}+\\frac{1}{x}=1$

78. $\\frac{20}{x^{2}}+\\frac{1}{x}=1$

79. $\\frac{2 x}{x - 2}=1+\\frac{2}{x - 2}$

80. $\\frac{2}{x - 3}=\\frac{3}{x - 3}$

81. $\\frac{x^{2} - 16}{x - 4}=6$

82. $\\frac{x^{2} - 25}{x - 5}=x + 5$

83. $\\frac{2 x}{x - 6}=1+\\frac{6}{x - 6}$

84. $\\frac{6}{x - 1}=\\frac{7}{x - 1}$

85. $\\frac{x^{2} - 4}{x - 2}=10$

86. $\\frac{x^{2} - 9}{x - 3}=x + 3$

87. $\\frac{2 x}{x - 4}=1+\\frac{4}{x - 4}$

88. $\\frac{10}{x - 5}=\\frac{11}{x - 5}$

89. $\\frac{x^{2} - 36}{x - 6}=14$

90. $\\frac{x^{2} - 1}{x - 1}=x + 1$

91. $\\frac{2}{x - 2}+\\frac{2}{x + 3}=\\frac{3}{2}$

92. $\\frac{3}{x - 3}+\\frac{3}{x + 4}=\\frac{4}{3}$

93. $\\frac{4}{x - 4}+\\frac{1}{x + 5}=\\frac{5}{4}$

94. $\\frac{5}{x - 5}+\\frac{2}{x + 2}=6$

95. $\\frac{6}{x - 1}+\\frac{3}{x + 3}=\\frac{7}{2}$

96. $\\frac{7}{x - 2}+\\frac{1}{x + 4}=\\frac{8}{3}$

97. $\\frac{8}{x - 3}+\\frac{2}{x + 5}=\\frac{2}{4}$

98. $\\frac{9}{x - 4}+\\frac{3}{x + 2}=3$

99. $\\frac{10}{x - 5}+\\frac{1}{x + 3}=\\frac{4}{2}$

100. $\\frac{11}{x - 1}+\\frac{2}{x + 4}=\\frac{5}{3}$

101. $\\frac{12}{x - 2}+\\frac{3}{x + 5}=\\frac{6}{4}$

102. $\\frac{13}{x - 3}+\\frac{1}{x + 2}=7$

103. $U=kAB/D$ untuk $D$.

104. $C=n pq$ untuk $n$.

105. $T=mv^2$ untuk $m$.

106. $F=3(u+w)$ untuk $w$.

107. $B=h(j+k)/3$ untuk $k$.

108. $G=A(1+dt)$ untuk $d$.

109. $Y=z-2z/s$ untuk $z$.

110. $G=V_1/V_2$ untuk $V_2$.

111. $2/U=1/V+1/W$ untuk $W$.

112. $K=3h(s_1+s_2)$ untuk $s_2$.

113. $Z=4mn/(s+t)$ untuk $s$.

114. $V=(\pi/5)(2a^2+b^2)$ untuk $b^2$ dan lalu $b$ real.

115. $J=A/(S+s)$ untuk $S$.

116. Tulis $(5u^{-2}v^3)^{-2}$ dengan eksponen positif.

117. Faktorkan $x^4-256$ dalam faktor real.

118. Apa arti kemiringan garis yang −2?

119. Sederhanakan $(x+5)/(x-3)\cdot(x-3)/(x-2)\cdot(x-2)/(x+1)$.

120. Jumlahkan $2x/(x-2)+3/(x+1)$.

## 8. Pembahasan latihan

1. $\mathcal D=\mathbb R$. LCD $12$ memberi $10 x - 7=0$. Kandidat $\left\{\frac{7}{10}\right\}$, solusi $\left\{\frac{7}{10}\right\}$.

2. $\mathcal D=\mathbb R$. LCD $20$ memberi $13 x - 13=0$. Kandidat $\left\{1\right\}$, solusi $\left\{1\right\}$.

3. $\mathcal D=\mathbb R$. LCD $30$ memberi $16 x - 21=0$. Kandidat $\left\{\frac{21}{16}\right\}$, solusi $\left\{\frac{21}{16}\right\}$.

4. $\mathcal D=\mathbb R$. LCD $42$ memberi $19 x - 101=0$. Kandidat $\left\{\frac{101}{19}\right\}$, solusi $\left\{\frac{101}{19}\right\}$.

5. $\mathcal D=\mathbb R$. LCD $24$ memberi $18 x - 3=0$. Kandidat $\left\{\frac{1}{6}\right\}$, solusi $\left\{\frac{1}{6}\right\}$.

6. $\mathcal D=\mathbb R$. LCD $36$ memberi $20 x - 15=0$. Kandidat $\left\{\frac{3}{4}\right\}$, solusi $\left\{\frac{3}{4}\right\}$.

7. $\mathcal D=\mathbb R$. LCD $60$ memberi $55 x - 131=0$. Kandidat $\left\{\frac{131}{55}\right\}$, solusi $\left\{\frac{131}{55}\right\}$.

8. $\mathcal D=\mathbb R$. LCD $20$ memberi $14 x - 98=0$. Kandidat $\left\{7\right\}$, solusi $\left\{7\right\}$.

9. $\mathcal D=\mathbb R$. LCD $30$ memberi $17 x - 109=0$. Kandidat $\left\{\frac{109}{17}\right\}$, solusi $\left\{\frac{109}{17}\right\}$.

10. $\mathcal D=\mathbb R$. LCD $12$ memberi $10 x + 7=0$. Kandidat $\left\{- \frac{7}{10}\right\}$, solusi $\left\{- \frac{7}{10}\right\}$.

11. $\mathcal D=\mathbb R$. LCD $105$ memberi $65 x - 32=0$. Kandidat $\left\{\frac{32}{65}\right\}$, solusi $\left\{\frac{32}{65}\right\}$.

12. $\mathcal D=\mathbb R$. LCD $8$ memberi $4 x - 40=0$. Kandidat $\left\{10\right\}$, solusi $\left\{10\right\}$.

13. $\mathcal D=\mathbb R$. LCD $45$ memberi $19 x - 158=0$. Kandidat $\left\{\frac{158}{19}\right\}$, solusi $\left\{\frac{158}{19}\right\}$.

14. $\mathcal D=\mathbb R$. LCD $12$ memberi $10 x - 73=0$. Kandidat $\left\{\frac{73}{10}\right\}$, solusi $\left\{\frac{73}{10}\right\}$.

15. $\mathcal D=\mathbb R$. LCD $20$ memberi $20 x + 11=0$. Kandidat $\left\{- \frac{11}{20}\right\}$, solusi $\left\{- \frac{11}{20}\right\}$.

16. $\mathcal D=\mathbb R$. LCD $30$ memberi $22 x - 191=0$. Kandidat $\left\{\frac{191}{22}\right\}$, solusi $\left\{\frac{191}{22}\right\}$.

17. $\mathcal D=\mathbb R$. LCD $12$ memberi $7 x - 55=0$. Kandidat $\left\{\frac{55}{7}\right\}$, solusi $\left\{\frac{55}{7}\right\}$.

18. $\mathcal D=\mathbb R$. LCD $140$ memberi $68 x - 521=0$. Kandidat $\left\{\frac{521}{68}\right\}$, solusi $\left\{\frac{521}{68}\right\}$.

19. $\mathcal D=\mathbb R$. LCD $120$ memberi $50 x - 385=0$. Kandidat $\left\{\frac{77}{10}\right\}$, solusi $\left\{\frac{77}{10}\right\}$.

20. $\mathcal D=\mathbb R$. LCD $18$ memberi $13 x - 49=0$. Kandidat $\left\{\frac{49}{13}\right\}$, solusi $\left\{\frac{49}{13}\right\}$.

21. $\mathcal D=\mathbb R$. LCD $3$ memberi $3 x - 22=0$. Kandidat $\left\{\frac{22}{3}\right\}$, solusi $\left\{\frac{22}{3}\right\}$.

22. $\mathcal D=\mathbb R$. LCD $4$ memberi $3 x - 23=0$. Kandidat $\left\{\frac{23}{3}\right\}$, solusi $\left\{\frac{23}{3}\right\}$.

23. $\mathcal D=\mathbb R\\setminus \left\{-3, 2\right\}$. LCD $x^{2} + x - 6$ memberi $x + 13=0$. Kandidat $\left\{-13\right\}$, solusi $\left\{-13\right\}$.

24. $\mathcal D=\mathbb R\\setminus \left\{-4, 3\right\}$. LCD $x^{2} + x - 12$ memberi $x + 25=0$. Kandidat $\left\{-25\right\}$, solusi $\left\{-25\right\}$.

25. $\mathcal D=\mathbb R\\setminus \left\{-5, 4\right\}$. LCD $x^{2} + x - 20$ memberi $x + 41=0$. Kandidat $\left\{-41\right\}$, solusi $\left\{-41\right\}$.

26. $\mathcal D=\mathbb R\\setminus \left\{-6, 5\right\}$. LCD $x^{2} + x - 30$ memberi $5 x + 41=0$. Kandidat $\left\{- \frac{41}{5}\right\}$, solusi $\left\{- \frac{41}{5}\right\}$.

27. $\mathcal D=\mathbb R\\setminus \left\{-2, 6\right\}$. LCD $x^{2} - 4 x - 12$ memberi $5 x + 26=0$. Kandidat $\left\{- \frac{26}{5}\right\}$, solusi $\left\{- \frac{26}{5}\right\}$.

28. $\mathcal D=\mathbb R\\setminus \left\{-3, 7\right\}$. LCD $x^{2} - 4 x - 21$ memberi $5 x + 45=0$. Kandidat $\left\{-9\right\}$, solusi $\left\{-9\right\}$.

29. $\mathcal D=\mathbb R\\setminus \left\{-4, 1\right\}$. LCD $x^{2} + 3 x - 4$ memberi $5 x + 40=0$. Kandidat $\left\{-8\right\}$, solusi $\left\{-8\right\}$.

30. $\mathcal D=\mathbb R\\setminus \left\{-5, 2\right\}$. LCD $x^{2} + 3 x - 10$ memberi $9 x + 52=0$. Kandidat $\left\{- \frac{52}{9}\right\}$, solusi $\left\{- \frac{52}{9}\right\}$.

31. $\mathcal D=\mathbb R\\setminus \left\{-6, 3\right\}$. LCD $x^{2} + 3 x - 18$ memberi $9 x + 72=0$. Kandidat $\left\{-8\right\}$, solusi $\left\{-8\right\}$.

32. $\mathcal D=\mathbb R\\setminus \left\{-2, 4\right\}$. LCD $x^{2} - 2 x - 8$ memberi $9 x + 36=0$. Kandidat $\left\{-4\right\}$, solusi $\left\{-4\right\}$.

33. $\mathcal D=\mathbb R\\setminus \left\{-3, 5\right\}$. LCD $x^{2} - 2 x - 15$ memberi $9 x + 59=0$. Kandidat $\left\{- \frac{59}{9}\right\}$, solusi $\left\{- \frac{59}{9}\right\}$.

34. $\mathcal D=\mathbb R\\setminus \left\{-4, 6\right\}$. LCD $x^{2} - 2 x - 24$ memberi $13 x + 62=0$. Kandidat $\left\{- \frac{62}{13}\right\}$, solusi $\left\{- \frac{62}{13}\right\}$.

35. $\mathcal D=\mathbb R\\setminus \left\{-5, 7\right\}$. LCD $x^{2} - 2 x - 35$ memberi $13 x + 89=0$. Kandidat $\left\{- \frac{89}{13}\right\}$, solusi $\left\{- \frac{89}{13}\right\}$.

36. $\mathcal D=\mathbb R\\setminus \left\{-6, 1\right\}$. LCD $x^{2} + 5 x - 6$ memberi $13 x + 99=0$. Kandidat $\left\{- \frac{99}{13}\right\}$, solusi $\left\{- \frac{99}{13}\right\}$.

37. $\mathcal D=\mathbb R\\setminus \left\{-2, 2\right\}$. LCD $x^{2} - 4$ memberi $13 x + 42=0$. Kandidat $\left\{- \frac{42}{13}\right\}$, solusi $\left\{- \frac{42}{13}\right\}$.

38. $\mathcal D=\mathbb R\\setminus \left\{-3, 3\right\}$. LCD $x^{2} - 9$ memberi $17 x + 57=0$. Kandidat $\left\{- \frac{57}{17}\right\}$, solusi $\left\{- \frac{57}{17}\right\}$.

39. $\mathcal D=\mathbb R\\setminus \left\{-4, 4\right\}$. LCD $x^{2} - 16$ memberi $17 x + 84=0$. Kandidat $\left\{- \frac{84}{17}\right\}$, solusi $\left\{- \frac{84}{17}\right\}$.

40. $\mathcal D=\mathbb R\\setminus \left\{-5, 5\right\}$. LCD $x^{2} - 25$ memberi $17 x + 115=0$. Kandidat $\left\{- \frac{115}{17}\right\}$, solusi $\left\{- \frac{115}{17}\right\}$.

41. $\mathcal D=\mathbb R\\setminus \left\{-6, 6\right\}$. LCD $x^{2} - 36$ memberi $17 x + 150=0$. Kandidat $\left\{- \frac{150}{17}\right\}$, solusi $\left\{- \frac{150}{17}\right\}$.

42. $\mathcal D=\mathbb R\\setminus \left\{-2, 7\right\}$. LCD $x^{2} - 5 x - 14$ memberi $21 x + 51=0$. Kandidat $\left\{- \frac{17}{7}\right\}$, solusi $\left\{- \frac{17}{7}\right\}$.

43. $\mathcal D=\mathbb R\\setminus \left\{-3, 1\right\}$. LCD $x^{2} + 2 x - 3$ memberi $21 x + 71=0$. Kandidat $\left\{- \frac{71}{21}\right\}$, solusi $\left\{- \frac{71}{21}\right\}$.

44. $\mathcal D=\mathbb R\\setminus \left\{-4, 2\right\}$. LCD $x^{2} + 2 x - 8$ memberi $21 x + 102=0$. Kandidat $\left\{- \frac{34}{7}\right\}$, solusi $\left\{- \frac{34}{7}\right\}$.

45. $\mathcal D=\mathbb R\\setminus \left\{-4, 2\right\}$. LCD $x^{2} + 2 x - 8$ memberi $3 x + 9=0$. Kandidat $\left\{-3\right\}$, solusi $\left\{-3\right\}$.

46. $\mathcal D=\mathbb R\\setminus \left\{-5, 3\right\}$. LCD $x^{2} + 2 x - 15$ memberi $3 x + 12=0$. Kandidat $\left\{-4\right\}$, solusi $\left\{-4\right\}$.

47. $\mathcal D=\mathbb R\\setminus \left\{-6, 4\right\}$. LCD $x^{2} + 2 x - 24$ memberi $3 x + 15=0$. Kandidat $\left\{-5\right\}$, solusi $\left\{-5\right\}$.

48. $\mathcal D=\mathbb R\\setminus \left\{-7, 5\right\}$. LCD $x^{2} + 2 x - 35$ memberi $7 x + 18=0$. Kandidat $\left\{- \frac{18}{7}\right\}$, solusi $\left\{- \frac{18}{7}\right\}$.

49. $\mathcal D=\mathbb R\\setminus \left\{-8, 1\right\}$. LCD $x^{2} + 7 x - 8$ memberi $12 x + 46=0$. Kandidat $\left\{- \frac{23}{6}\right\}$, solusi $\left\{- \frac{23}{6}\right\}$.

50. $\mathcal D=\mathbb R\\setminus \left\{-9, 2\right\}$. LCD $x^{2} + 7 x - 18$ memberi $12 x + 54=0$. Kandidat $\left\{- \frac{9}{2}\right\}$, solusi $\left\{- \frac{9}{2}\right\}$.

51. $\mathcal D=\mathbb R\\setminus \left\{-3, 3\right\}$. LCD $x^{2} - 9$ memberi $12 x - 1=0$. Kandidat $\left\{\frac{1}{12}\right\}$, solusi $\left\{\frac{1}{12}\right\}$.

52. $\mathcal D=\mathbb R\\setminus \left\{-4, 4\right\}$. LCD $x^{2} - 16$ memberi $16 x=0$. Kandidat $\left\{0\right\}$, solusi $\left\{0\right\}$.

53. $\mathcal D=\mathbb R\\setminus \left\{-5, 5\right\}$. LCD $x^{2} - 25$ memberi $16 x + 1=0$. Kandidat $\left\{- \frac{1}{16}\right\}$, solusi $\left\{- \frac{1}{16}\right\}$.

54. $\mathcal D=\mathbb R\\setminus \left\{-6, 1\right\}$. LCD $x^{2} + 5 x - 6$ memberi $21 x + 52=0$. Kandidat $\left\{- \frac{52}{21}\right\}$, solusi $\left\{- \frac{52}{21}\right\}$.

55. $\mathcal D=\mathbb R\\setminus \left\{-7, 2\right\}$. LCD $x^{2} + 5 x - 14$ memberi $21 x + 58=0$. Kandidat $\left\{- \frac{58}{21}\right\}$, solusi $\left\{- \frac{58}{21}\right\}$.

56. $\mathcal D=\mathbb R\\setminus \left\{-8, 3\right\}$. LCD $x^{2} + 5 x - 24$ memberi $25 x + 64=0$. Kandidat $\left\{- \frac{64}{25}\right\}$, solusi $\left\{- \frac{64}{25}\right\}$.

57. $\mathcal D=\mathbb R\\setminus \left\{-9, 4\right\}$. LCD $x^{2} + 5 x - 36$ memberi $25 x + 70=0$. Kandidat $\left\{- \frac{14}{5}\right\}$, solusi $\left\{- \frac{14}{5}\right\}$.

58. $\mathcal D=\mathbb R\\setminus \left\{-3, 5\right\}$. LCD $x^{2} - 2 x - 15$ memberi $25 x - 36=0$. Kandidat $\left\{\frac{36}{25}\right\}$, solusi $\left\{\frac{36}{25}\right\}$.

59. $\mathcal D=\mathbb R\\setminus \left\{-4, 1\right\}$. LCD $x^{2} + 3 x - 4$ memberi $30 x + 38=0$. Kandidat $\left\{- \frac{19}{15}\right\}$, solusi $\left\{- \frac{19}{15}\right\}$.

60. $\mathcal D=\mathbb R\\setminus \left\{-5, 2\right\}$. LCD $x^{2} + 3 x - 10$ memberi $34 x + 42=0$. Kandidat $\left\{- \frac{21}{17}\right\}$, solusi $\left\{- \frac{21}{17}\right\}$.

61. $\mathcal D=\mathbb R\\setminus \left\{-6, 3\right\}$. LCD $x^{2} + 3 x - 18$ memberi $34 x + 46=0$. Kandidat $\left\{- \frac{23}{17}\right\}$, solusi $\left\{- \frac{23}{17}\right\}$.

62. $\mathcal D=\mathbb R\\setminus \left\{-7, 4\right\}$. LCD $x^{2} + 3 x - 28$ memberi $34 x + 50=0$. Kandidat $\left\{- \frac{25}{17}\right\}$, solusi $\left\{- \frac{25}{17}\right\}$.

63. $\mathcal D=\mathbb R\\setminus \left\{0\right\}$. LCD $x^{2}$ memberi $- x^{2} - x + 6=0$. Kandidat $\left\{-3, 2\right\}$, solusi $\left\{-3, 2\right\}$.

64. $\mathcal D=\mathbb R\\setminus \left\{0\right\}$. LCD $x^{2}$ memberi $- x^{2} - x + 12=0$. Kandidat $\left\{-4, 3\right\}$, solusi $\left\{-4, 3\right\}$.

65. $\mathcal D=\mathbb R\\setminus \left\{0\right\}$. LCD $x^{2}$ memberi $- x^{2} - x + 20=0$. Kandidat $\left\{-5, 4\right\}$, solusi $\left\{-5, 4\right\}$.

66. $\mathcal D=\mathbb R\\setminus \left\{0\right\}$. LCD $x^{2}$ memberi $- x^{2} - x + 30=0$. Kandidat $\left\{-6, 5\right\}$, solusi $\left\{-6, 5\right\}$.

67. $\mathcal D=\mathbb R\\setminus \left\{0\right\}$. LCD $x^{2}$ memberi $- x^{2} - x + 42=0$. Kandidat $\left\{-7, 6\right\}$, solusi $\left\{-7, 6\right\}$.

68. $\mathcal D=\mathbb R\\setminus \left\{0\right\}$. LCD $x^{2}$ memberi $- x^{2} - 7 x + 8=0$. Kandidat $\left\{-8, 1\right\}$, solusi $\left\{-8, 1\right\}$.

69. $\mathcal D=\mathbb R\\setminus \left\{0\right\}$. LCD $x^{2}$ memberi $4 - x^{2}=0$. Kandidat $\left\{-2, 2\right\}$, solusi $\left\{-2, 2\right\}$.

70. $\mathcal D=\mathbb R\\setminus \left\{0\right\}$. LCD $x^{2}$ memberi $9 - x^{2}=0$. Kandidat $\left\{-3, 3\right\}$, solusi $\left\{-3, 3\right\}$.

71. $\mathcal D=\mathbb R\\setminus \left\{0\right\}$. LCD $x^{2}$ memberi $16 - x^{2}=0$. Kandidat $\left\{-4, 4\right\}$, solusi $\left\{-4, 4\right\}$.

72. $\mathcal D=\mathbb R\\setminus \left\{0\right\}$. LCD $x^{2}$ memberi $25 - x^{2}=0$. Kandidat $\left\{-5, 5\right\}$, solusi $\left\{-5, 5\right\}$.

73. $\mathcal D=\mathbb R\\setminus \left\{0\right\}$. LCD $x^{2}$ memberi $36 - x^{2}=0$. Kandidat $\left\{-6, 6\right\}$, solusi $\left\{-6, 6\right\}$.

74. $\mathcal D=\mathbb R\\setminus \left\{0\right\}$. LCD $x^{2}$ memberi $- x^{2} - 6 x + 7=0$. Kandidat $\left\{-7, 1\right\}$, solusi $\left\{-7, 1\right\}$.

75. $\mathcal D=\mathbb R\\setminus \left\{0\right\}$. LCD $x^{2}$ memberi $- x^{2} - 6 x + 16=0$. Kandidat $\left\{-8, 2\right\}$, solusi $\left\{-8, 2\right\}$.

76. $\mathcal D=\mathbb R\\setminus \left\{0\right\}$. LCD $x^{2}$ memberi $- x^{2} + x + 6=0$. Kandidat $\left\{-2, 3\right\}$, solusi $\left\{-2, 3\right\}$.

77. $\mathcal D=\mathbb R\\setminus \left\{0\right\}$. LCD $x^{2}$ memberi $- x^{2} + x + 12=0$. Kandidat $\left\{-3, 4\right\}$, solusi $\left\{-3, 4\right\}$.

78. $\mathcal D=\mathbb R\\setminus \left\{0\right\}$. LCD $x^{2}$ memberi $- x^{2} + x + 20=0$. Kandidat $\left\{-4, 5\right\}$, solusi $\left\{-4, 5\right\}$.

79. $\mathcal D=\mathbb R\\setminus \left\{2\right\}$. LCD $x - 2$ memberi $x=0$. Kandidat $\left\{0\right\}$, solusi $\left\{0\right\}$.

80. $\mathcal D=\mathbb R\\setminus \left\{3\right\}$. LCD $x - 3$ memberi $-1=0$. Kandidat $\\varnothing$, solusi $\\varnothing$.

81. $\mathcal D=\mathbb R\\setminus \left\{4\right\}$. LCD $x - 4$ memberi $x^{2} - 6 x + 8=0$. Kandidat $\left\{2, 4\right\}$, solusi $\left\{2\right\}$.

82. $\mathcal D=\mathbb R\\setminus \left\{5\right\}$. LCD $x - 5$ memberi $0=0$. Kandidat $\mathbb{R}$, solusi $\left(-\infty, 5\right) \cup \left(5, \infty\right)$.

83. $\mathcal D=\mathbb R\\setminus \left\{6\right\}$. LCD $x - 6$ memberi $x=0$. Kandidat $\left\{0\right\}$, solusi $\left\{0\right\}$.

84. $\mathcal D=\mathbb R\\setminus \left\{1\right\}$. LCD $x - 1$ memberi $-1=0$. Kandidat $\\varnothing$, solusi $\\varnothing$.

85. $\mathcal D=\mathbb R\\setminus \left\{2\right\}$. LCD $x - 2$ memberi $x^{2} - 10 x + 16=0$. Kandidat $\left\{2, 8\right\}$, solusi $\left\{8\right\}$.

86. $\mathcal D=\mathbb R\\setminus \left\{3\right\}$. LCD $x - 3$ memberi $0=0$. Kandidat $\mathbb{R}$, solusi $\left(-\infty, 3\right) \cup \left(3, \infty\right)$.

87. $\mathcal D=\mathbb R\\setminus \left\{4\right\}$. LCD $x - 4$ memberi $x=0$. Kandidat $\left\{0\right\}$, solusi $\left\{0\right\}$.

88. $\mathcal D=\mathbb R\\setminus \left\{5\right\}$. LCD $x - 5$ memberi $-1=0$. Kandidat $\\varnothing$, solusi $\\varnothing$.

89. $\mathcal D=\mathbb R\\setminus \left\{6\right\}$. LCD $x - 6$ memberi $x^{2} - 14 x + 48=0$. Kandidat $\left\{6, 8\right\}$, solusi $\left\{8\right\}$.

90. $\mathcal D=\mathbb R\\setminus \left\{1\right\}$. LCD $x - 1$ memberi $0=0$. Kandidat $\mathbb{R}$, solusi $\left(-\infty, 1\right) \cup \left(1, \infty\right)$.

91. $\mathcal D=\mathbb R\\setminus \left\{-3, 2\right\}$. LCD $2 x^{2} + 2 x - 12$ memberi $- 3 x^{2} + 5 x + 22=0$. Kandidat $\left\{-2, \frac{11}{3}\right\}$, solusi $\left\{-2, \frac{11}{3}\right\}$.

92. $\mathcal D=\mathbb R\\setminus \left\{-4, 3\right\}$. LCD $3 x^{2} + 3 x - 36$ memberi $- 4 x^{2} + 14 x + 57=0$. Kandidat $\left\{\frac{7}{4} - \frac{\sqrt{277}}{4}, \frac{7}{4} + \frac{\sqrt{277}}{4}\right\}$, solusi $\left\{\frac{7}{4} - \frac{\sqrt{277}}{4}, \frac{7}{4} + \frac{\sqrt{277}}{4}\right\}$.

93. $\mathcal D=\mathbb R\\setminus \left\{-5, 4\right\}$. LCD $4 x^{2} + 4 x - 80$ memberi $- 5 x^{2} + 15 x + 164=0$. Kandidat $\left\{\frac{3}{2} - \frac{\sqrt{3505}}{10}, \frac{3}{2} + \frac{\sqrt{3505}}{10}\right\}$, solusi $\left\{\frac{3}{2} - \frac{\sqrt{3505}}{10}, \frac{3}{2} + \frac{\sqrt{3505}}{10}\right\}$.

94. $\mathcal D=\mathbb R\\setminus \left\{-2, 5\right\}$. LCD $x^{2} - 3 x - 10$ memberi $- 6 x^{2} + 25 x + 60=0$. Kandidat $\left\{\frac{25}{12} - \frac{\sqrt{2065}}{12}, \frac{25}{12} + \frac{\sqrt{2065}}{12}\right\}$, solusi $\left\{\frac{25}{12} - \frac{\sqrt{2065}}{12}, \frac{25}{12} + \frac{\sqrt{2065}}{12}\right\}$.

95. $\mathcal D=\mathbb R\\setminus \left\{-3, 1\right\}$. LCD $2 x^{2} + 4 x - 6$ memberi $- 7 x^{2} + 4 x + 51=0$. Kandidat $\left\{- \frac{17}{7}, 3\right\}$, solusi $\left\{- \frac{17}{7}, 3\right\}$.

96. $\mathcal D=\mathbb R\\setminus \left\{-4, 2\right\}$. LCD $3 x^{2} + 6 x - 24$ memberi $- 8 x^{2} + 8 x + 142=0$. Kandidat $\left\{\frac{1}{2} - 3 \sqrt{2}, \frac{1}{2} + 3 \sqrt{2}\right\}$, solusi $\left\{\frac{1}{2} - 3 \sqrt{2}, \frac{1}{2} + 3 \sqrt{2}\right\}$.

97. $\mathcal D=\mathbb R\\setminus \left\{-5, 3\right\}$. LCD $4 x^{2} + 8 x - 60$ memberi $- 2 x^{2} + 36 x + 166=0$. Kandidat $\left\{9 - 2 \sqrt{41}, 9 + 2 \sqrt{41}\right\}$, solusi $\left\{9 - 2 \sqrt{41}, 9 + 2 \sqrt{41}\right\}$.

98. $\mathcal D=\mathbb R\\setminus \left\{-2, 4\right\}$. LCD $x^{2} - 2 x - 8$ memberi $- 3 x^{2} + 18 x + 30=0$. Kandidat $\left\{3 - \sqrt{19}, 3 + \sqrt{19}\right\}$, solusi $\left\{3 - \sqrt{19}, 3 + \sqrt{19}\right\}$.

99. $\mathcal D=\mathbb R\\setminus \left\{-3, 5\right\}$. LCD $2 x^{2} - 4 x - 30$ memberi $- 4 x^{2} + 30 x + 110=0$. Kandidat $\left\{\frac{15}{4} - \frac{\sqrt{665}}{4}, \frac{15}{4} + \frac{\sqrt{665}}{4}\right\}$, solusi $\left\{\frac{15}{4} - \frac{\sqrt{665}}{4}, \frac{15}{4} + \frac{\sqrt{665}}{4}\right\}$.

100. $\mathcal D=\mathbb R\\setminus \left\{-4, 1\right\}$. LCD $3 x^{2} + 9 x - 12$ memberi $- 5 x^{2} + 24 x + 146=0$. Kandidat $\left\{\frac{12}{5} - \frac{\sqrt{874}}{5}, \frac{12}{5} + \frac{\sqrt{874}}{5}\right\}$, solusi $\left\{\frac{12}{5} - \frac{\sqrt{874}}{5}, \frac{12}{5} + \frac{\sqrt{874}}{5}\right\}$.

101. $\mathcal D=\mathbb R\\setminus \left\{-5, 2\right\}$. LCD $4 x^{2} + 12 x - 40$ memberi $- 6 x^{2} + 42 x + 276=0$. Kandidat $\left\{\frac{7}{2} - \frac{\sqrt{233}}{2}, \frac{7}{2} + \frac{\sqrt{233}}{2}\right\}$, solusi $\left\{\frac{7}{2} - \frac{\sqrt{233}}{2}, \frac{7}{2} + \frac{\sqrt{233}}{2}\right\}$.

102. $\mathcal D=\mathbb R\\setminus \left\{-2, 3\right\}$. LCD $x^{2} - x - 6$ memberi $- 7 x^{2} + 21 x + 65=0$. Kandidat $\left\{\frac{3}{2} - \frac{\sqrt{2261}}{14}, \frac{3}{2} + \frac{\sqrt{2261}}{14}\right\}$, solusi $\left\{\frac{3}{2} - \frac{\sqrt{2261}}{14}, \frac{3}{2} + \frac{\sqrt{2261}}{14}\right\}$.

103. $D\ne0$, $UD=kAB$. Jika $U,kAB$ nonnol, $D=kAB/U$; keduanya nol: semua $D\ne0$; tepat satu nol: kosong.

104. Jika $pq\ne0$, $n=C/(pq)$; bila $pq=0$, semua $n$ jika $C=0$, selainnya kosong.

105. $m=T/v^2$ jika $v\ne0$; $v=0$ memberi semua $m$ jika $T=0$, selainnya kosong.

106. $w=F/3-u$.

107. Jika $h\ne0$, $k=3B/h-j$; bila $h=0$, setiap $k$ jika $B=0$, selainnya kosong.

108. Jika $At\ne0$, $d=(G-A)/(At)$; bila nol, semua $d$ jika $G=A$, selainnya kosong.

109. $s\ne0$; jika $s\ne2$, $z=Ys/(s-2)$; jika $s=2$, semua $z$ jika $Y=0$, selainnya kosong.

110. $V_2\ne0$; jika $G,V_1$ nonnol, $V_2=V_1/G$; keduanya nol, semua $V_2\ne0$; tepat satu nol, kosong.

111. $U,V,W\ne0$; $W(2V-U)=UV$, maka $W=UV/(2V-U)$ jika $2V\ne U$; bila sama tidak ada solusi.

112. $s_2=K/(3h)-s_1$ jika $h\ne0$; bila nol, semua jika $K=0$, selainnya kosong.

113. $s+t\ne0$; jika $Z,mn$ nonnol, $s=4mn/Z-t$; keduanya nol, semua $s\ne-t$; tepat satu nol, kosong.

114. $b^2=5V/\pi-2a^2$. Untuk $b$ real, jika kanan positif dua tanda akar; nol satu akar 0; negatif kosong.

115. $S+s\ne0$; jika $J,A$ nonnol, $S=A/J-s$; keduanya nol, semua $S\ne-s$; tepat satu nol, kosong.

116. $u^4/(25v^6)$, $u,v\ne0$.

117. $(x-4)(x+4)(x^2+16)$.

118. Perubahan vertikal −2 per kenaikan horizontal 1.

119. $(x+5)/(x+1)$ dengan $x\ne3,2,-1$.

120. $(2x^2+5x-6)/((x-2)(x+1))$, $x\ne2,-1$.

## 9. Evaluasi penguasaan (25 soal)

Kerjakan sebelum membaca kunci; catat domain dan tunjukkan langkah.

1. $\\frac{3}{x - 2}=\\frac{2}{x + 3}$

2. $\\frac{4}{x - 3}+\\frac{x + 2}{x + 4}=\\frac{x^{2} - 2}{x^{2} + x - 12}$

3. $\\frac{20}{x^{2}}+\\frac{-1}{x}=1$

4. $\\frac{6}{x - 5}=\\frac{5}{x + 6}$

5. $\\frac{7}{x - 6}+\\frac{x + 5}{x + 7}=\\frac{x^{2} - 5}{x^{2} + x - 42}$

6. $\\frac{14}{x^{2}}+\\frac{5}{x}=1$

7. $\\frac{9}{x - 1}=\\frac{3}{x + 3}$

8. $\\frac{10}{x - 2}+\\frac{x + 8}{x + 4}=\\frac{x^{2} - 8}{x^{2} + 2 x - 8}$

9. $\\frac{15}{x^{2}}+\\frac{-2}{x}=1$

10. $\\frac{12}{x - 4}=\\frac{1}{x + 6}$

11. $\\frac{13}{x - 5}+\\frac{x + 11}{x + 7}=\\frac{x^{2} - 11}{x^{2} + 2 x - 35}$

12. $\\frac{12}{x^{2}}+\\frac{4}{x}=1$

13. $\\frac{15}{x - 7}=\\frac{4}{x + 3}$

14. $\\frac{16}{x - 1}+\\frac{x + 14}{x + 4}=\\frac{x^{2} - 14}{x^{2} + 3 x - 4}$

15. $\\frac{10}{x^{2}}+\\frac{-3}{x}=1$

16. $\\frac{18}{x - 3}=\\frac{2}{x + 6}$

17. $\\frac{19}{x - 4}+\\frac{x + 17}{x + 7}=\\frac{x^{2} - 17}{x^{2} + 3 x - 28}$

18. $\\frac{10}{x^{2}}+\\frac{3}{x}=1$

19. Mengapa mengalikan persamaan asli oleh faktor yang dapat nol perlu batas?

20. $U=kAB/D$ untuk $D$.

21. $Y=z-2z/s$ untuk $z$.

22. $2/U=1/V+1/W$ untuk $W$.

23. $V=(\pi/5)(2a^2+b^2)$ untuk $b^2$ dan lalu $b$ real.

24. Apakah $1/(x-2)=1/(x-2)$ mempunyai solusi $x=2$?

25. Apakah kandidat yang dikeluarkan dari domain bisa diterima jika hasil bentuk baru bernilai nol?

## 10. Pembahasan evaluasi (buka sesudah selesai)

1. $\mathcal D=\mathbb R\\setminus \left\{-3, 2\right\}$. LCD $x^{2} + x - 6$ memberi $x + 13=0$. Kandidat $\left\{-13\right\}$, solusi $\left\{-13\right\}$.

2. $\mathcal D=\mathbb R\\setminus \left\{-4, 3\right\}$. LCD $x^{2} + x - 12$ memberi $3 x + 12=0$. Kandidat $\left\{-4\right\}$, solusi $\\varnothing$.

3. $\mathcal D=\mathbb R\\setminus \left\{0\right\}$. LCD $x^{2}$ memberi $- x^{2} - x + 20=0$. Kandidat $\left\{-5, 4\right\}$, solusi $\left\{-5, 4\right\}$.

4. $\mathcal D=\mathbb R\\setminus \left\{-6, 5\right\}$. LCD $x^{2} + x - 30$ memberi $x + 61=0$. Kandidat $\left\{-61\right\}$, solusi $\left\{-61\right\}$.

5. $\mathcal D=\mathbb R\\setminus \left\{-7, 6\right\}$. LCD $x^{2} + x - 42$ memberi $6 x + 24=0$. Kandidat $\left\{-4\right\}$, solusi $\left\{-4\right\}$.

6. $\mathcal D=\mathbb R\\setminus \left\{0\right\}$. LCD $x^{2}$ memberi $- x^{2} + 5 x + 14=0$. Kandidat $\left\{-2, 7\right\}$, solusi $\left\{-2, 7\right\}$.

7. $\mathcal D=\mathbb R\\setminus \left\{-3, 1\right\}$. LCD $x^{2} + 2 x - 3$ memberi $6 x + 30=0$. Kandidat $\left\{-5\right\}$, solusi $\left\{-5\right\}$.

8. $\mathcal D=\mathbb R\\setminus \left\{-4, 2\right\}$. LCD $x^{2} + 2 x - 8$ memberi $16 x + 32=0$. Kandidat $\left\{-2\right\}$, solusi $\left\{-2\right\}$.

9. $\mathcal D=\mathbb R\\setminus \left\{0\right\}$. LCD $x^{2}$ memberi $- x^{2} - 2 x + 15=0$. Kandidat $\left\{-5, 3\right\}$, solusi $\left\{-5, 3\right\}$.

10. $\mathcal D=\mathbb R\\setminus \left\{-6, 4\right\}$. LCD $x^{2} + 2 x - 24$ memberi $11 x + 76=0$. Kandidat $\left\{- \frac{76}{11}\right\}$, solusi $\left\{- \frac{76}{11}\right\}$.

11. $\mathcal D=\mathbb R\\setminus \left\{-7, 5\right\}$. LCD $x^{2} + 2 x - 35$ memberi $19 x + 47=0$. Kandidat $\left\{- \frac{47}{19}\right\}$, solusi $\left\{- \frac{47}{19}\right\}$.

12. $\mathcal D=\mathbb R\\setminus \left\{0\right\}$. LCD $x^{2}$ memberi $- x^{2} + 4 x + 12=0$. Kandidat $\left\{-2, 6\right\}$, solusi $\left\{-2, 6\right\}$.

13. $\mathcal D=\mathbb R\\setminus \left\{-3, 7\right\}$. LCD $x^{2} - 4 x - 21$ memberi $11 x + 73=0$. Kandidat $\left\{- \frac{73}{11}\right\}$, solusi $\left\{- \frac{73}{11}\right\}$.

14. $\mathcal D=\mathbb R\\setminus \left\{-4, 1\right\}$. LCD $x^{2} + 3 x - 4$ memberi $29 x + 64=0$. Kandidat $\left\{- \frac{64}{29}\right\}$, solusi $\left\{- \frac{64}{29}\right\}$.

15. $\mathcal D=\mathbb R\\setminus \left\{0\right\}$. LCD $x^{2}$ memberi $- x^{2} - 3 x + 10=0$. Kandidat $\left\{-5, 2\right\}$, solusi $\left\{-5, 2\right\}$.

16. $\mathcal D=\mathbb R\\setminus \left\{-6, 3\right\}$. LCD $x^{2} + 3 x - 18$ memberi $16 x + 114=0$. Kandidat $\left\{- \frac{57}{8}\right\}$, solusi $\left\{- \frac{57}{8}\right\}$.

17. $\mathcal D=\mathbb R\\setminus \left\{-7, 4\right\}$. LCD $x^{2} + 3 x - 28$ memberi $32 x + 82=0$. Kandidat $\left\{- \frac{41}{16}\right\}$, solusi $\left\{- \frac{41}{16}\right\}$.

18. $\mathcal D=\mathbb R\\setminus \left\{0\right\}$. LCD $x^{2}$ memberi $- x^{2} + 3 x + 10=0$. Kandidat $\left\{-2, 5\right\}$, solusi $\left\{-2, 5\right\}$.

19. Arah balik memerlukan pembagian faktor nonnol. Nol baru dapat menciptakan calon yang salah.

20. $D\ne0$, $UD=kAB$. Jika $U,kAB$ nonnol, $D=kAB/U$; keduanya nol: semua $D\ne0$; tepat satu nol: kosong.

21. $s\ne0$; jika $s\ne2$, $z=Ys/(s-2)$; jika $s=2$, semua $z$ jika $Y=0$, selainnya kosong.

22. $U,V,W\ne0$; $W(2V-U)=UV$, maka $W=UV/(2V-U)$ jika $2V\ne U$; bila sama tidak ada solusi.

23. $b^2=5V/\pi-2a^2$. Untuk $b$ real, jika kanan positif dua tanda akar; nol satu akar 0; negatif kosong.

24. Tidak; seluruh real kecuali 2 adalah solusi.

25. Tidak. Bentuk baru tidak mendefinisikan ulang domain asal.

## 11. Remediasi dan arah berikutnya

Target 22 dari 25; tidak boleh salah pada soal domain atau ekuivalensi. Ulangi 4.1 A/C bila salah menentukan denominator. Ulangi 3.2 bila salah faktorisasi. Jika mengambil akar satu tanda saja, ulangi §4. Berikutnya 4.2 B, terjemahan model laju dan konteks.
