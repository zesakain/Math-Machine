# Bab 4.3 C — Rumus kuadrat, diskriminan dan perluasan bilangan

**Prasyarat:** Bab 4.3 A–B, operasi akar dan pecahan. Di sini kita tidak menerima formula hanya sebagai hafalan; kita menurunkannya dari operasi yang telah terbukti.

## 1. Kenali koefisien sebelum menggunakan formula

Bentuk baku $ax^2+bx+c=0$ dengan $a\ne0$. Bila kedua ruas tidak nol, pindahkan semua suku dan gabungkan. 

| Hubungan awal | Bentuk baku | $(a,b,c)$ |
|---|---|---|
| $x^2=7x-10$ | $x^2-7x+10=0$ | $(1,-7,10)$ |
| $8x^2+9=0$ | $8x^2+0x+9=0$ | $(8,0,9)$ |
| $-5x^2+3x=0$ | sama | $(-5,3,0)$ |
| $4x-8=-2x^2$ | $2x^2+4x-8=0$ | $(2,4,-8)$ |
| $3x^2+2x-1=x^2+5x$ | $2x^2-3x-1=0$ | $(2,-3,-1)$ |

Jika setelah penggabungan $a=0$, bukan persamaan kuadrat; gunakan metode linear (jika $b\ne0$) atau cek identitas/kontradiksi. Nilai koefisien dapat pecahan, desimal atau irasional. Rumus berlaku pada setiap koefisien real, bukan hanya integer.

## 2. Derivasi formula: dari apa yang sudah diketahui

Mulai $ax^2+bx+c=0$; kurangi $c$, lalu bagi $a\ne0$:

```math
x^2+\frac ba x=-\frac ca.
```

Setengah koefisien linear adalah $b/(2a)$; kuadratkan dan tambahkan ke **kedua** ruas.

```math
x^2+\frac ba x+\frac{b^2}{4a^2}=-\frac ca+\frac{b^2}{4a^2}.
```

Maka

```math
\left(x+\frac b{2a}\right)^2=\frac{b^2-4ac}{4a^2}.
```

Setiap langkah ekuivalen. Denominator $4a^2>0$. Jika pembilang negatif, ruas kanan negatif dan tidak ada real yang memenuhi. Jika pembilang nonnegatif, kita boleh mengambil kedua cabang. Hati-hati: $\sqrt{4a^2}=2|a|$, bukan $2a$ ketika $a<0$, dan bukan akar utama dengan dua tanda.

Karena tanda $\pm$ luar menghasilkan satu himpunan dua cabang, mengganti $2|a|$ oleh $2a$ hanya menukar label cabang jika $a<0$; himpunannya sama. Untuk menghindari kebingungan, kalikan persamaan kuadrat di atas oleh $4a^2$ sebelum mengekstrak:

```math
(2ax+b)^2=b^2-4ac.
```

Jika kanan nonnegatif, $2ax+b=\pm\sqrt{b^2-4ac}$, sehingga

```math
\boxed{x=\frac{-b\pm\sqrt{b^2-4ac}}{2a}.}
```

Ini **quadratic formula** (rumus umum kuadrat). Kata *formula* dari Latin *formula*, bentuk kecil atau aturan bentuk. Formula bukan mantra; keluar dari sebuah rantai kesetaraan, sehingga tidak hanya menghasilkan kandidat tetapi membuktikan semua solusi.

Bukti kedua yang juga berguna untuk verifikasi: perluas $(2ax+b)^2-(b^2-4ac)$. Hasilnya $4a^2x^2+4abx+4ac=4a(ax^2+bx+c)$. Karena $4a\ne0$, kedua bentuk nol benar-benar ekuivalen. 

Sumber R1 hlm. 86 menuliskan denominator $2a$ saat mengekstrak; syarat $a<0$ ditangani lewat himpunan ± atau melalui pengalian sebelum ekstraksi di sini. Pada R1 contoh 4 hlm. 87, numerator setelah substitusi mencetak 4 padahal $-(-2)=2$; simpulan tidak ada akar real tetap benar karena diskriminan negatif. R2 contoh 10.44 menuliskan $2|a|=\pm2a$; akar utama tidak sama dengan dua nilai sekaligus, tapi himpunan akhir formula benar.

## 3. Diskriminan: satu bilangan menentukan jumlah akar real

Definisikan

```math
\Delta=b^2-4ac.
```

**Discriminant** (diskriminan) dari Latin *discriminare*, membedakan; ia membedakan kasus banyaknya akar. **Delta** adalah huruf Yunani $\Delta$; di sini ia simbol untuk besaran tertentu, bukan perubahan waktu atau selisih otomatis.

| Nilai $\Delta$ | Solusi real | Alasan |
|---|---|---|
| positif | dua berbeda | akar utama positif, dua tanda menghasilkan nilai berbeda |
| nol | satu, $-b/(2a)$ | kedua cabang berimpit |
| negatif | kosong | kuadrat real tidak dapat negatif |

Jika $\Delta=0$, sebenarnya $ax^2+bx+c=a(x+b/(2a))^2$. Jika $\Delta>0$, selisih antara kedua akar dalam urutan dari kecil ke besar adalah $\sqrt\Delta/|a|$. Jika $a<0$, cabang dengan tanda plus dalam formula dapat menjadi akar **lebih kecil** karena denominator negatif. Jangan menganggap tanda plus selalu berarti akar terbesar.

Jika $a,b,c$ rasional dan $\Delta>0$, kedua akar rasional tepat bila $\sqrt\Delta$ rasional. Bukti arah maju langsung substitusi formula; arah balik, dari satu akar rasional $x$, $2ax+b$ rasional dan kuadratnya $\Delta$, sehingga nilai mutlaknya $\sqrt\Delta$ rasional. Jika koefisien irasional, simpulan ini perlu syarat baru; jangan menggeneralisasi tanpa bukti.

## 4. Contoh perlahan

### 4.1 Dua akar rasional

$6x^2+7x-3=0$: $a=6,b=7,c=-3$. Hitung $\Delta=49+72=121$; $\sqrt{121}=11$. Maka $x=(-7+11)/12=1/3$ atau $x=(-7-11)/12=-3/2$. Cek faktor $(3x-1)(2x+3)=6x^2+7x-3$. Jika akar rasional dan faktor mudah, faktorisasi lebih cepat; formula tetap benar.

### 4.2 Dua akar irasional dan penyederhanaan benar

$10x^2-4x-1=0$. $\Delta=(-4)^2-4(10)(-1)=56$. Maka

```math
x=\frac{4\pm\sqrt{56}}{20}=\frac{4\pm2\sqrt{14}}{20}=\frac{2\pm\sqrt{14}}{10}.
```

Boleh membagi 2 karena **seluruh numerator** mempunyai faktor 2. Tidak boleh membagi hanya suku 4 dan denominator lalu membiarkan radikal tetap. Untuk cek eksak, $2ax+b=20x-4=\pm2\sqrt{14}$, kuadratnya 56, sehingga polinomial nol sesuai identitas §2.

### 4.3 Koefisien negatif dan konstanta nol

$-7x^2+9x=0$. $\Delta=81$. Formula $x=(-9\pm9)/(-14)$ memberi 0 dan $9/7$. Jika membagi dengan $x$, akar nol hilang. Jika $b=0$ dan $c=-8$ untuk $2x^2-8=0$, $\Delta=64$, formula memberi $\pm2$.

### 4.4 Diskriminan nol atau negatif

$9x^2-12x+4=0$: $\Delta=144-144=0$, akar $12/18=2/3$. Faktor $(3x-2)^2$ memverifikasi akar ulang. 

$4x^2+2x+3=0$: $\Delta=4-48=-44$, tidak ada real. Tidak perlu menghitung akar dari bilangan negatif pada kalkulator real (ia mungkin menunjukkan domain error). Itu bukan bukti dari mesin; bukti berasal dari sifat kuadrat real.

### 4.5 Produk, dua ruas, kelompok dan ekspansi

$(4x-3)(x+2)=2x^2+3x+5$. Ekspansi kiri $4x^2+5x-6$; bentuk baku $2x^2+2x-11=0$. $\Delta=4+88=92$, $x=(-2\pm2\sqrt{23})/4=(-1\pm\sqrt{23})/2$.

$-2(x^2+4)+1=3$ memberi $-2x^2-10=0$, kosong real. $(5-x)^2=6$ dapat langsung ekstraksi, atau bentuk $x^2-10x+19=0$ dan formula memberi $x=5\pm\sqrt6$. Kedua metode setara.

## 5. Koefisien irasional dan tanda

Sumber Lang Bab 4 menuntut bukan hanya koefisien integer. Contoh original:

1. $x^2-\sqrt3 x+2=0$: $\Delta=3-8=-5$, tidak ada real.
2. $x^2+\sqrt5 x-2=0$: $\Delta=5+8=13$, $x=(-\sqrt5\pm\sqrt{13})/2$.
3. $x^2+4x-\sqrt3=0$: $\Delta=16+4\sqrt3>0$, $x=-2\pm\sqrt{4+\sqrt3}$.
4. $x^2-5x-\sqrt7=0$: $\Delta=25+4\sqrt7>0$, $x=(5\pm\sqrt{25+4\sqrt7})/2$.
5. $x^2-4x+\sqrt5=0$: $\Delta=16-4\sqrt5>0$ karena $\sqrt5<4$. Akar $2\pm\sqrt{4-\sqrt5}$.
6. $x^2-3x-\sqrt6=0$: $\Delta=9+4\sqrt6>0$, akar $(3\pm\sqrt{9+4\sqrt6})/2$.

Perhatikan akar bertingkat tidak harus dapat disederhanakan menjadi jumlah akar yang lebih kecil; jangan memaksa pola yang tidak benar. Untuk tanda, kita bisa memakai perbandingan kuadrat positif. Contoh $x^2-2x+\sqrt3=0$: $\Delta=4-4\sqrt3<0$ karena $\sqrt3>1$. 

Jika koefisien merupakan parameter $a$, jangan lupa kasus $a=0$. Contoh $kx^2+4x+1=0$: $k=0$ memberi $x=-1/4$; $k\ne0$ memakai $\Delta=16-4k$. Jika $k<4$ (dan $k\ne0$) dua real; $k=4$ satu; $k>4$ kosong.

## 6. Pengantar bilangan kompleks: apa yang dilakukan saat tidak ada akar real?

Tujuan R1 Bab 4 juga meminta nilai akar dalam sistem yang lebih besar ketika diskriminan negatif. Bagian ini memberi jembatan minimal, bukan pengganti pembelajaran bilangan kompleks lengkap di bab khusus nanti.

Definisikan bilangan kompleks (*complex*, dari Latin *complexus*, terjalin) sebagai pasangan real $(u,v)$, biasa ditulis $u+vi$. Di sini $i=(0,1)$, real $u=(u,0)$; operasi disepakati:

```math
(u+vi)+(s+ti)=(u+s)+(v+t)i,
```

```math
(u+vi)(s+ti)=(us-vt)+(ut+vs)i.
```

Dengan definisi tersebut, $i^2=-1$. Ini sistem formal yang konsisten; bukan klaim ada bilangan real dengan kuadrat negatif. Untuk bilangan kompleks nonnol, $(u+vi)(u-vi)=u^2+v^2>0$, sehingga invers ada: $(u-vi)/(u^2+v^2)$. Karena invers nonnol ada, sifat faktor nol tetap berlaku. 

**Imaginary** (imajiner), dari Latin *imaginarius*, berkaitan dengan gambaran, adalah nama historis komponen $vi$, bukan berarti tidak dapat didefinisikan atau tidak valid. Jika $K>0$, maka $(i\sqrt K)^2=-K$ dan $(-i\sqrt K)^2=-K$. Ini dua akar kompleks dari $-K$; mereka bukan akar real. Bukti kelengkapan: $(z-i\sqrt K)(z+i\sqrt K)=z^2+K$ dan sifat faktor nol pada kompleks.

Jika $\Delta<0$, persamaan $(2ax+b)^2=\Delta$ memberi $2ax+b=\pm i\sqrt{-\Delta}$, maka

```math
x=\frac{-b\pm i\sqrt{-\Delta}}{2a}.
```

Contoh $x^2-6x+13=0$: $\Delta=36-52=-16$, solusi kompleks $(6\pm4i)/2=3\pm2i$. Cek $(3+2i)^2-6(3+2i)+13=(5+12i)-(18+12i)+13=0$; konjugat sama. **Conjugate** (konjugat) dari Latin *conjugare*, memasangkan, di kompleks berarti $u-vi$ untuk $u+vi$. Jika koefisien real, dua akar kompleks nonreal selalu berpasangan konjugat karena bentuk formula.

Contoh $-3x^2-2x-4=0$: $\Delta=4-48=-44$, $x=(2\pm2i\sqrt{11})/(-6)$ yaitu $(-1\pm i\sqrt{11})/3$ sebagai himpunan. Contoh koefisien irasional $x^2-\sqrt3 x+2=0$: tidak ada real, tetapi kompleks $x=(\sqrt3\pm i\sqrt5)/2$. Bab bilangan kompleks kelak membahas representasi, modul, argumen dan operasi lebih mendalam; tidak ditutup oleh pengantar ini.

## 7. Hubungan dengan grafik dan bukti bagian berikut

Identitas $ax^2+bx+c=a(x+b/(2a))^2-\Delta/(4a)$ memperlihatkan bagaimana diskriminan mengatur potongan sumbu horizontal. Ketika $a>0$, nilai minimum berada di $x=-b/(2a)$; ketika $a<0$, maksimum di titik yang sama. Ini dapat dibuktikan langsung dari kuadrat nonnegatif; tidak memerlukan turunan kalkulus. Grafik dan model akan dikembangkan terpisah sesuai R2 §§10.7–10.8 dan R1 bab geometri analitik. 

## 8. Lima review R2 §10.6

- $\left(\frac{x^9y^6z^7}{x^5y^2z^3}\right)^2=x^8y^8z^8$, $x,y,z\ne0$.
- $5a^{-4}b^3c^2a^2b^{-5}=5c^2/(a^2b^2)$, $a,b\ne0$.
- $(3y+8)(2y-5)=6y^2+y-40$.
- $\sqrt{108}-\sqrt{75}=6\sqrt3-5\sqrt3=\sqrt3$.
- Dengan melengkapkan kuadrat, $x^2-6x-16=0$ menjadi $(x-3)^2=25$, akar 8, −2.

Kredit sumber: R2 Ellis–Burzynski §10.6 hlm. 755–763, jawaban 803–805; R1 Serge Lang Basic Mathematics Bab 4 hlm. 83–89 (seluruh derivasi melengkapkan kuadrat, rumus dan 16 latihan termasuk koefisien irasional serta permintaan solusi dalam sistem lebih besar).

Koreksi mutlak, derivasi alternatif, pembuktian invers kompleks dan klasifikasi tanda merupakan pendalaman independen. Pengantar kompleks di sini memenuhi kewajiban latihan R1 Bab 4; seksinya sendiri pada R1 Bab 15 tetap terbuka untuk pembacaan dan audit penuh.

## 9. Latihan bertingkat (137 soal)

1–16 koefisien baku; 17–74 formula umum integer/rasional dan tiga kelas diskriminan; 75–92 bentuk produk, kelompok dan dua ruas; 93–118 koefisien irasional; 119–137 variasi konsep, kompleks dan review. Untuk kasus tanpa solusi real, jelaskan tanda diskriminan. Bila diminta akar kompleks, jawab kelas real terlebih dahulu kemudian perluasan. Cek identitas atau substitusi exact.

1. Koefisien baku dari $- 2 x^{2} - 3 x - 4=0$.

2. Koefisien baku dari $3 x^{2} - 2 x - 3=0$.

3. Koefisien baku dari $- 4 x^{2} - x - 2=3 x + 2$.

4. Koefisien baku dari $5 x^{2} - 1=0$.

5. Koefisien baku dari $- 6 x^{2} + x=0$.

6. Koefisien baku dari $7 x^{2} + 2 x + 1=x + 2$.

7. Koefisien baku dari $- x^{2} + 3 x + 2=0$.

8. Koefisien baku dari $2 x^{2} - 4 x + 3=0$.

9. Koefisien baku dari $- 3 x^{2} - 3 x - 5=4 x + 2$.

10. Koefisien baku dari $4 x^{2} - 2 x - 4=0$.

11. Koefisien baku dari $- 5 x^{2} - x - 3=0$.

12. Koefisien baku dari $6 x^{2} - 2=2 x + 2$.

13. Koefisien baku dari $- 7 x^{2} + x - 1=0$.

14. Koefisien baku dari $x^{2} + 2 x=0$.

15. Koefisien baku dari $- 2 x^{2} + 3 x + 1=2$.

16. Koefisien baku dari $3 x^{2} - 4 x + 2=0$.

17. $- x^{2} + 2 x + 3=0$.

18. $x^{2} - 3 x + 4=0$.

19. $x^{2} - 4 x - 5=0$. Tentukan juga solusi kompleks jika tidak ada real.

20. $5 x^{2} + 7 x - 5=2 x + 1$.

21. $- 3 x^{2} + 6 x - 7=0$.

22. $x^{2} - 7 x + 8=0$. Tentukan juga solusi kompleks jika tidak ada real.

23. $9 - 2 x^{2}=0$.

24. $9 x^{2} + 10 x + 8=x - 2$.

25. $x^{2} + 10 x - 11=0$. Tentukan juga solusi kompleks jika tidak ada real.

26. $\frac{2 x^{2}}{3} - 11 x - 12=0$.

27. $- \frac{3 x^{2}}{4} - 12 x=0$.

28. $x^{2} + 13 x + 5=2$. Tentukan juga solusi kompleks jika tidak ada real.

29. $- \frac{5 x^{2}}{2} + x - \frac{1}{10}=0$.

30. $2 x^{2} + 5=0$.

31. $x^{2} - 3 x - 6=0$. Tentukan juga solusi kompleks jika tidak ada real.

32. $8 x^{2} + 3 x - 8=- x - 1$.

33. $- \frac{9 x^{2}}{2} + 5 x - 8=0$.

34. $x^{2} - 6 x + 9=0$. Tentukan juga solusi kompleks jika tidak ada real.

35. $- \frac{x^{2}}{2} - 7 x + 10=0$.

36. $3 x^{2} + 6 x + 14=3 - 2 x$.

37. $x^{2} - 12=0$. Tentukan juga solusi kompleks jika tidak ada real.

38. $\frac{5 x^{2}}{3} - 10 x=0$.

39. $- \frac{3 x^{2}}{2} - 11 x - 3=0$.

40. $x^{2} + 14 x + 4=2 x$. Tentukan juga solusi kompleks jika tidak ada real.

41. $- 4 x^{2} + 13 x + 5=0$.

42. $3 x^{2} - x + \frac{1}{12}=0$.

43. $x^{2} - 2 x - 7=0$. Tentukan juga solusi kompleks jika tidak ada real.

44. $2 x^{2} + x - 11=x - 3$.

45. $- \frac{3 x^{2}}{2} + 4 x - 9=0$.

46. $x^{2} - 5 x + 10=0$. Tentukan juga solusi kompleks jika tidak ada real.

47. $- \frac{5 x^{2}}{4} - 6 x + 11=0$.

48. $6 x^{2} + 7 x + 13=1$.

49. $x^{2} + 8 x=0$. Tentukan juga solusi kompleks jika tidak ada real.

50. $\frac{8 x^{2}}{3} - 9 x - 3=0$.

51. $- \frac{9 x^{2}}{4} - 4=0$.

52. $x^{2} + 10 x + 3=- x - 2$. Tentukan juga solusi kompleks jika tidak ada real.

53. $- x^{2} + 12 x + 6=0$.

54. $x^{2} - 13 x + 7=0$.

55. $x^{2} - x + \frac{1}{4}=0$. Tentukan juga solusi kompleks jika tidak ada real.

56. $5 x^{2} - 7=2 - 2 x$.

57. $- 3 x^{2} + 3 x - 10=0$.

58. $x^{2} + 11=0$. Tentukan juga solusi kompleks jika tidak ada real.

59. $- 2 x^{2} - 5 x + 12=0$.

60. $9 x^{2} + 8 x - 1=2 x - 1$.

61. $x^{2} + 7 x - 3=0$. Tentukan juga solusi kompleks jika tidak ada real.

62. $\frac{2 x^{2}}{3} - 8 x - 4=0$.

63. $- \frac{3 x^{2}}{4} - 9 x - 5=0$.

64. $x^{2} + 11 x + 9=x + 3$. Tentukan juga solusi kompleks jika tidak ada real.

65. $7 - \frac{5 x^{2}}{2}=0$.

66. $2 x^{2} - 12 x + 8=0$.

67. $x^{2} - 13 x - 9=0$. Tentukan juga solusi kompleks jika tidak ada real.

68. $8 x^{2} + x + \frac{1}{32}=0$.

69. $- \frac{9 x^{2}}{2} + 2 x - 11=0$.

70. $x^{2} - 3 x + 12=0$. Tentukan juga solusi kompleks jika tidak ada real.

71. $- \frac{x^{2}}{2} - 4 x=0$.

72. $3 x^{2} - x=- x - 3$.

73. $x^{2} + 6 x - 4=0$. Tentukan juga solusi kompleks jika tidak ada real.

74. $\frac{5 x^{2}}{3} - 7 x - 5=0$.

75. $\left(x + 3\right) \left(2 x - 1\right)=x^{2} + 1$. Tentukan juga solusi kompleks jika tidak ada real.

76. $\left(x - 2\right)^{2}=4$. Tentukan juga solusi kompleks jika tidak ada real.

77. $4 x^{2} + 12=3 x + 3$. Tentukan juga solusi kompleks jika tidak ada real.

78. $\left(x - 4\right) \left(x + 6\right)=4$. Tentukan juga solusi kompleks jika tidak ada real.

79. $\left(x - 5\right)^{2}=7$. Tentukan juga solusi kompleks jika tidak ada real.

80. $2 x^{2} + 12=6 x + 3$. Tentukan juga solusi kompleks jika tidak ada real.

81. $\left(x + 9\right) \left(4 x - 7\right)=x^{2} + 7$. Tentukan juga solusi kompleks jika tidak ada real.

82. $\left(x - 8\right)^{2}=3$. Tentukan juga solusi kompleks jika tidak ada real.

83. $5 x^{2} + 45=9 x + 3$. Tentukan juga solusi kompleks jika tidak ada real.

84. $\left(x + 12\right) \left(3 x - 10\right)=x^{2} + 10$. Tentukan juga solusi kompleks jika tidak ada real.

85. $\left(x - 11\right)^{2}=6$. Tentukan juga solusi kompleks jika tidak ada real.

86. $3 x^{2} + 36=12 x + 3$. Tentukan juga solusi kompleks jika tidak ada real.

87. $\left(x + 15\right) \left(2 x - 13\right)=x^{2} + 13$. Tentukan juga solusi kompleks jika tidak ada real.

88. $\left(x - 14\right)^{2}=2$. Tentukan juga solusi kompleks jika tidak ada real.

89. $x^{2} + 15=15 x + 3$. Tentukan juga solusi kompleks jika tidak ada real.

90. $\left(x - 16\right) \left(x + 18\right)=16$. Tentukan juga solusi kompleks jika tidak ada real.

91. $\left(x - 17\right)^{2}=5$. Tentukan juga solusi kompleks jika tidak ada real.

92. $4 x^{2} + 72=18 x + 3$. Tentukan juga solusi kompleks jika tidak ada real.

93. $x^{2} - 2 x + \sqrt{3}=0$. Tentukan juga solusi kompleks jika tidak ada real.

94. $x^{2} + \sqrt{5} x + 5=0$. Tentukan juga solusi kompleks jika tidak ada real.

95. $x^{2} + \sqrt{6} x - 4=0$. Tentukan juga solusi kompleks jika tidak ada real.

96. $x^{2} - x + \sqrt{7}=0$. Tentukan juga solusi kompleks jika tidak ada real.

97. $x^{2} + \sqrt{11} x + 3=0$. Tentukan juga solusi kompleks jika tidak ada real.

98. $x^{2} + \sqrt{2} x - 3=0$. Tentukan juga solusi kompleks jika tidak ada real.

99. $x^{2} - 4 x + \sqrt{3}=0$. Tentukan juga solusi kompleks jika tidak ada real.

100. $x^{2} + \sqrt{5} x + 6=0$. Tentukan juga solusi kompleks jika tidak ada real.

101. $x^{2} + \sqrt{6} x - 2=0$. Tentukan juga solusi kompleks jika tidak ada real.

102. $x^{2} - 3 x + \sqrt{7}=0$. Tentukan juga solusi kompleks jika tidak ada real.

103. $x^{2} + \sqrt{11} x + 4=0$. Tentukan juga solusi kompleks jika tidak ada real.

104. $x^{2} + \sqrt{2} x - 1=0$. Tentukan juga solusi kompleks jika tidak ada real.

105. $x^{2} - 2 x + \sqrt{3}=0$. Tentukan juga solusi kompleks jika tidak ada real.

106. $x^{2} + \sqrt{5} x + 7=0$. Tentukan juga solusi kompleks jika tidak ada real.

107. $x^{2} + \sqrt{6} x - 4=0$. Tentukan juga solusi kompleks jika tidak ada real.

108. $x^{2} - x + \sqrt{7}=0$. Tentukan juga solusi kompleks jika tidak ada real.

109. $x^{2} + \sqrt{11} x + 5=0$. Tentukan juga solusi kompleks jika tidak ada real.

110. $x^{2} + \sqrt{2} x - 3=0$. Tentukan juga solusi kompleks jika tidak ada real.

111. $x^{2} - 2 x - \sqrt{3}=0$. Tentukan juga solusi kompleks jika tidak ada real.

112. $x^{2} + 3 x - 2=0$. Tentukan juga solusi kompleks jika tidak ada real.

113. $x^{2} - 4 x - \sqrt{5}=0$. Tentukan juga solusi kompleks jika tidak ada real.

114. $x^{2} + 5 x - \sqrt{6}=0$. Tentukan juga solusi kompleks jika tidak ada real.

115. $x^{2} - 6 x - \sqrt{7}=0$. Tentukan juga solusi kompleks jika tidak ada real.

116. $x^{2} + 7 x - 2 \sqrt{2}=0$. Tentukan juga solusi kompleks jika tidak ada real.

117. $x^{2} - 8 x - 3=0$. Tentukan juga solusi kompleks jika tidak ada real.

118. $x^{2} + 9 x - \sqrt{10}=0$. Tentukan juga solusi kompleks jika tidak ada real.

119. Identifikasi koefisien $6x-2=-7x^2$.

120. Identifikasi koefisien $4y^2-3y=2$.

121. Identifikasi koefisien $x^2+5x-8=x^2+1$.

122. Selesaikan $x^2-\sqrt7x+3=0$ real dan kompleks.

123. Selesaikan $x^2+\sqrt6x-3=0$.

124. Selesaikan $x^2+5x-\sqrt2=0$.

125. Selesaikan $x^2-4x-\sqrt{11}=0$.

126. Selesaikan $x^2-4x+\sqrt7=0$.

127. Selesaikan $x^2-5x-\sqrt3=0$.

128. Selesaikan $x^2+2x+\sqrt5=0$ real dan kompleks.

129. Hitung $(2-3i)(2+3i)$.

130. Hitung invers $2+i$.

131. Selesaikan $x^2+9=0$ real dan kompleks.

132. Sederhanakan $\left(\frac{x^7y^8z^9}{x^4y^3z^4}\right)^2$.

133. Tuliskan $7a^{-7}b^4c^3a^6b^{-6}$ dengan eksponen positif.

134. Hitung $(4y+5)(2y-7)$.

135. Sederhanakan $\sqrt{147}-\sqrt{48}$.

136. Selesaikan $x^2-8x-9=0$ dengan melengkapkan kuadrat.

137. Untuk $tx^2+6x+2=0$, klasifikasikan jumlah akar real untuk setiap real $t$.

## 10. Pembahasan latihan

1. $(a,b,c)=(-2,-3,-4)$.

2. $(a,b,c)=(3,-2,-3)$.

3. $(a,b,c)=(-4,-4,-4)$.

4. $(a,b,c)=(5,0,-1)$.

5. $(a,b,c)=(-6,1,0)$.

6. $(a,b,c)=(7,1,-1)$.

7. $(a,b,c)=(-1,3,2)$.

8. $(a,b,c)=(2,-4,3)$.

9. $(a,b,c)=(-3,-7,-7)$.

10. $(a,b,c)=(4,-2,-4)$.

11. $(a,b,c)=(-5,-1,-3)$.

12. $(a,b,c)=(6,-2,-4)$.

13. $(a,b,c)=(-7,1,-1)$.

14. $(a,b,c)=(1,2,0)$.

15. $(a,b,c)=(-2,3,-1)$.

16. $(a,b,c)=(3,-4,2)$.

17. Bentuk baku $- x^{2} + 2 x + 3=0$, $(a,b,c)=(-1,2,3)$, $\Delta=16$. Solusi real $\left\{-1, 3\right\}$.

18. Bentuk baku $x^{2} - 3 x + 4=0$, $(a,b,c)=(1,-3,4)$, $\Delta=-7$. Solusi real $\emptyset$.

19. Bentuk baku $x^{2} - 4 x - 5=0$, $(a,b,c)=(1,-4,-5)$, $\Delta=36$. Solusi real $\left\{-1, 5\right\}$.

20. Bentuk baku $5 x^{2} + 5 x - 6=0$, $(a,b,c)=(5,5,-6)$, $\Delta=145$. Solusi real $\left\{- \frac{1}{2} + \frac{\sqrt{145}}{10}, - \frac{\sqrt{145}}{10} - \frac{1}{2}\right\}$.

21. Bentuk baku $- 3 x^{2} + 6 x - 7=0$, $(a,b,c)=(-3,6,-7)$, $\Delta=-48$. Solusi real $\emptyset$.

22. Bentuk baku $x^{2} - 7 x + 8=0$, $(a,b,c)=(1,-7,8)$, $\Delta=17$. Solusi real $\left\{\frac{7}{2} - \frac{\sqrt{17}}{2}, \frac{\sqrt{17}}{2} + \frac{7}{2}\right\}$.

23. Bentuk baku $9 - 2 x^{2}=0$, $(a,b,c)=(-2,0,9)$, $\Delta=72$. Solusi real $\left\{- \frac{3 \sqrt{2}}{2}, \frac{3 \sqrt{2}}{2}\right\}$.

24. Bentuk baku $9 x^{2} + 9 x + 10=0$, $(a,b,c)=(9,9,10)$, $\Delta=-279$. Solusi real $\emptyset$.

25. Bentuk baku $x^{2} + 10 x - 11=0$, $(a,b,c)=(1,10,-11)$, $\Delta=144$. Solusi real $\left\{-11, 1\right\}$.

26. Bentuk baku $\frac{2 x^{2}}{3} - 11 x - 12=0$, $(a,b,c)=(\frac{2}{3},-11,-12)$, $\Delta=153$. Solusi real $\left\{\frac{33}{4} - \frac{9 \sqrt{17}}{4}, \frac{33}{4} + \frac{9 \sqrt{17}}{4}\right\}$.

27. Bentuk baku $- \frac{3 x^{2}}{4} - 12 x=0$, $(a,b,c)=(- \frac{3}{4},-12,0)$, $\Delta=144$. Solusi real $\left\{-16, 0\right\}$.

28. Bentuk baku $x^{2} + 13 x + 3=0$, $(a,b,c)=(1,13,3)$, $\Delta=157$. Solusi real $\left\{- \frac{13}{2} - \frac{\sqrt{157}}{2}, - \frac{13}{2} + \frac{\sqrt{157}}{2}\right\}$.

29. Bentuk baku $- \frac{5 x^{2}}{2} + x - \frac{1}{10}=0$, $(a,b,c)=(- \frac{5}{2},1,- \frac{1}{10})$, $\Delta=0$. Solusi real $\left\{\frac{1}{5}\right\}$.

30. Bentuk baku $2 x^{2} + 5=0$, $(a,b,c)=(2,0,5)$, $\Delta=-40$. Solusi real $\emptyset$.

31. Bentuk baku $x^{2} - 3 x - 6=0$, $(a,b,c)=(1,-3,-6)$, $\Delta=33$. Solusi real $\left\{\frac{3}{2} - \frac{\sqrt{33}}{2}, \frac{3}{2} + \frac{\sqrt{33}}{2}\right\}$.

32. Bentuk baku $8 x^{2} + 4 x - 7=0$, $(a,b,c)=(8,4,-7)$, $\Delta=240$. Solusi real $\left\{- \frac{1}{4} + \frac{\sqrt{15}}{4}, - \frac{\sqrt{15}}{4} - \frac{1}{4}\right\}$.

33. Bentuk baku $- \frac{9 x^{2}}{2} + 5 x - 8=0$, $(a,b,c)=(- \frac{9}{2},5,-8)$, $\Delta=-119$. Solusi real $\emptyset$.

34. Bentuk baku $x^{2} - 6 x + 9=0$, $(a,b,c)=(1,-6,9)$, $\Delta=0$. Solusi real $\left\{3\right\}$.

35. Bentuk baku $- \frac{x^{2}}{2} - 7 x + 10=0$, $(a,b,c)=(- \frac{1}{2},-7,10)$, $\Delta=69$. Solusi real $\left\{-7 + \sqrt{69}, - \sqrt{69} - 7\right\}$.

36. Bentuk baku $3 x^{2} + 8 x + 11=0$, $(a,b,c)=(3,8,11)$, $\Delta=-68$. Solusi real $\emptyset$.

37. Bentuk baku $x^{2} - 12=0$, $(a,b,c)=(1,0,-12)$, $\Delta=48$. Solusi real $\left\{- 2 \sqrt{3}, 2 \sqrt{3}\right\}$.

38. Bentuk baku $\frac{5 x^{2}}{3} - 10 x=0$, $(a,b,c)=(\frac{5}{3},-10,0)$, $\Delta=100$. Solusi real $\left\{0, 6\right\}$.

39. Bentuk baku $- \frac{3 x^{2}}{2} - 11 x - 3=0$, $(a,b,c)=(- \frac{3}{2},-11,-3)$, $\Delta=103$. Solusi real $\left\{- \frac{11}{3} - \frac{\sqrt{103}}{3}, - \frac{11}{3} + \frac{\sqrt{103}}{3}\right\}$.

40. Bentuk baku $x^{2} + 12 x + 4=0$, $(a,b,c)=(1,12,4)$, $\Delta=128$. Solusi real $\left\{-6 - 4 \sqrt{2}, -6 + 4 \sqrt{2}\right\}$.

41. Bentuk baku $- 4 x^{2} + 13 x + 5=0$, $(a,b,c)=(-4,13,5)$, $\Delta=249$. Solusi real $\left\{\frac{13}{8} - \frac{\sqrt{249}}{8}, \frac{13}{8} + \frac{\sqrt{249}}{8}\right\}$.

42. Bentuk baku $3 x^{2} - x + \frac{1}{12}=0$, $(a,b,c)=(3,-1,\frac{1}{12})$, $\Delta=0$. Solusi real $\left\{\frac{1}{6}\right\}$.

43. Bentuk baku $x^{2} - 2 x - 7=0$, $(a,b,c)=(1,-2,-7)$, $\Delta=32$. Solusi real $\left\{1 - 2 \sqrt{2}, 1 + 2 \sqrt{2}\right\}$.

44. Bentuk baku $2 x^{2} - 8=0$, $(a,b,c)=(2,0,-8)$, $\Delta=64$. Solusi real $\left\{-2, 2\right\}$.

45. Bentuk baku $- \frac{3 x^{2}}{2} + 4 x - 9=0$, $(a,b,c)=(- \frac{3}{2},4,-9)$, $\Delta=-38$. Solusi real $\emptyset$.

46. Bentuk baku $x^{2} - 5 x + 10=0$, $(a,b,c)=(1,-5,10)$, $\Delta=-15$. Solusi real $\emptyset$. Kompleks $\left\{\frac{5}{2} - \frac{\sqrt{15} i}{2}, \frac{5}{2} + \frac{\sqrt{15} i}{2}\right\}$.

47. Bentuk baku $- \frac{5 x^{2}}{4} - 6 x + 11=0$, $(a,b,c)=(- \frac{5}{4},-6,11)$, $\Delta=91$. Solusi real $\left\{- \frac{12}{5} + \frac{2 \sqrt{91}}{5}, - \frac{2 \sqrt{91}}{5} - \frac{12}{5}\right\}$.

48. Bentuk baku $6 x^{2} + 7 x + 12=0$, $(a,b,c)=(6,7,12)$, $\Delta=-239$. Solusi real $\emptyset$.

49. Bentuk baku $x^{2} + 8 x=0$, $(a,b,c)=(1,8,0)$, $\Delta=64$. Solusi real $\left\{-8, 0\right\}$.

50. Bentuk baku $\frac{8 x^{2}}{3} - 9 x - 3=0$, $(a,b,c)=(\frac{8}{3},-9,-3)$, $\Delta=113$. Solusi real $\left\{\frac{27}{16} - \frac{3 \sqrt{113}}{16}, \frac{27}{16} + \frac{3 \sqrt{113}}{16}\right\}$.

51. Bentuk baku $- \frac{9 x^{2}}{4} - 4=0$, $(a,b,c)=(- \frac{9}{4},0,-4)$, $\Delta=-36$. Solusi real $\emptyset$.

52. Bentuk baku $x^{2} + 11 x + 5=0$, $(a,b,c)=(1,11,5)$, $\Delta=101$. Solusi real $\left\{- \frac{11}{2} - \frac{\sqrt{101}}{2}, - \frac{11}{2} + \frac{\sqrt{101}}{2}\right\}$.

53. Bentuk baku $- x^{2} + 12 x + 6=0$, $(a,b,c)=(-1,12,6)$, $\Delta=168$. Solusi real $\left\{6 - \sqrt{42}, 6 + \sqrt{42}\right\}$.

54. Bentuk baku $x^{2} - 13 x + 7=0$, $(a,b,c)=(1,-13,7)$, $\Delta=141$. Solusi real $\left\{\frac{13}{2} - \frac{\sqrt{141}}{2}, \frac{\sqrt{141}}{2} + \frac{13}{2}\right\}$.

55. Bentuk baku $x^{2} - x + \frac{1}{4}=0$, $(a,b,c)=(1,-1,\frac{1}{4})$, $\Delta=0$. Solusi real $\left\{\frac{1}{2}\right\}$.

56. Bentuk baku $5 x^{2} + 2 x - 9=0$, $(a,b,c)=(5,2,-9)$, $\Delta=184$. Solusi real $\left\{- \frac{1}{5} + \frac{\sqrt{46}}{5}, - \frac{\sqrt{46}}{5} - \frac{1}{5}\right\}$.

57. Bentuk baku $- 3 x^{2} + 3 x - 10=0$, $(a,b,c)=(-3,3,-10)$, $\Delta=-111$. Solusi real $\emptyset$.

58. Bentuk baku $x^{2} + 11=0$, $(a,b,c)=(1,0,11)$, $\Delta=-44$. Solusi real $\emptyset$. Kompleks $\left\{- \sqrt{11} i, \sqrt{11} i\right\}$.

59. Bentuk baku $- 2 x^{2} - 5 x + 12=0$, $(a,b,c)=(-2,-5,12)$, $\Delta=121$. Solusi real $\left\{-4, \frac{3}{2}\right\}$.

60. Bentuk baku $9 x^{2} + 6 x=0$, $(a,b,c)=(9,6,0)$, $\Delta=36$. Solusi real $\left\{- \frac{2}{3}, 0\right\}$.

61. Bentuk baku $x^{2} + 7 x - 3=0$, $(a,b,c)=(1,7,-3)$, $\Delta=61$. Solusi real $\left\{- \frac{7}{2} + \frac{\sqrt{61}}{2}, - \frac{\sqrt{61}}{2} - \frac{7}{2}\right\}$.

62. Bentuk baku $\frac{2 x^{2}}{3} - 8 x - 4=0$, $(a,b,c)=(\frac{2}{3},-8,-4)$, $\Delta=\frac{224}{3}$. Solusi real $\left\{6 - \sqrt{42}, 6 + \sqrt{42}\right\}$.

63. Bentuk baku $- \frac{3 x^{2}}{4} - 9 x - 5=0$, $(a,b,c)=(- \frac{3}{4},-9,-5)$, $\Delta=66$. Solusi real $\left\{-6 - \frac{2 \sqrt{66}}{3}, -6 + \frac{2 \sqrt{66}}{3}\right\}$.

64. Bentuk baku $x^{2} + 10 x + 6=0$, $(a,b,c)=(1,10,6)$, $\Delta=76$. Solusi real $\left\{-5 - \sqrt{19}, -5 + \sqrt{19}\right\}$.

65. Bentuk baku $7 - \frac{5 x^{2}}{2}=0$, $(a,b,c)=(- \frac{5}{2},0,7)$, $\Delta=70$. Solusi real $\left\{- \frac{\sqrt{70}}{5}, \frac{\sqrt{70}}{5}\right\}$.

66. Bentuk baku $2 x^{2} - 12 x + 8=0$, $(a,b,c)=(2,-12,8)$, $\Delta=80$. Solusi real $\left\{3 - \sqrt{5}, \sqrt{5} + 3\right\}$.

67. Bentuk baku $x^{2} - 13 x - 9=0$, $(a,b,c)=(1,-13,-9)$, $\Delta=205$. Solusi real $\left\{\frac{13}{2} - \frac{\sqrt{205}}{2}, \frac{13}{2} + \frac{\sqrt{205}}{2}\right\}$.

68. Bentuk baku $8 x^{2} + x + \frac{1}{32}=0$, $(a,b,c)=(8,1,\frac{1}{32})$, $\Delta=0$. Solusi real $\left\{- \frac{1}{16}\right\}$.

69. Bentuk baku $- \frac{9 x^{2}}{2} + 2 x - 11=0$, $(a,b,c)=(- \frac{9}{2},2,-11)$, $\Delta=-194$. Solusi real $\emptyset$.

70. Bentuk baku $x^{2} - 3 x + 12=0$, $(a,b,c)=(1,-3,12)$, $\Delta=-39$. Solusi real $\emptyset$. Kompleks $\left\{\frac{3}{2} - \frac{\sqrt{39} i}{2}, \frac{3}{2} + \frac{\sqrt{39} i}{2}\right\}$.

71. Bentuk baku $- \frac{x^{2}}{2} - 4 x=0$, $(a,b,c)=(- \frac{1}{2},-4,0)$, $\Delta=16$. Solusi real $\left\{-8, 0\right\}$.

72. Bentuk baku $3 x^{2} + 3=0$, $(a,b,c)=(3,0,3)$, $\Delta=-36$. Solusi real $\emptyset$.

73. Bentuk baku $x^{2} + 6 x - 4=0$, $(a,b,c)=(1,6,-4)$, $\Delta=52$. Solusi real $\left\{-3 + \sqrt{13}, - \sqrt{13} - 3\right\}$.

74. Bentuk baku $\frac{5 x^{2}}{3} - 7 x - 5=0$, $(a,b,c)=(\frac{5}{3},-7,-5)$, $\Delta=\frac{247}{3}$. Solusi real $\left\{\frac{21}{10} - \frac{\sqrt{741}}{10}, \frac{21}{10} + \frac{\sqrt{741}}{10}\right\}$.

75. Bentuk baku $x^{2} + 5 x - 4=0$, $(a,b,c)=(1,5,-4)$, $\Delta=41$. Solusi real $\left\{- \frac{5}{2} + \frac{\sqrt{41}}{2}, - \frac{\sqrt{41}}{2} - \frac{5}{2}\right\}$.

76. Bentuk baku $x^{2} - 4 x=0$, $(a,b,c)=(1,-4,0)$, $\Delta=16$. Solusi real $\left\{0, 4\right\}$.

77. Bentuk baku $4 x^{2} - 3 x + 9=0$, $(a,b,c)=(4,-3,9)$, $\Delta=-135$. Solusi real $\emptyset$. Kompleks $\left\{\frac{3}{8} - \frac{3 \sqrt{15} i}{8}, \frac{3}{8} + \frac{3 \sqrt{15} i}{8}\right\}$.

78. Bentuk baku $x^{2} + 2 x - 28=0$, $(a,b,c)=(1,2,-28)$, $\Delta=116$. Solusi real $\left\{-1 + \sqrt{29}, - \sqrt{29} - 1\right\}$.

79. Bentuk baku $x^{2} - 10 x + 18=0$, $(a,b,c)=(1,-10,18)$, $\Delta=28$. Solusi real $\left\{5 - \sqrt{7}, \sqrt{7} + 5\right\}$.

80. Bentuk baku $2 x^{2} - 6 x + 9=0$, $(a,b,c)=(2,-6,9)$, $\Delta=-36$. Solusi real $\emptyset$. Kompleks $\left\{\frac{3}{2} - \frac{3 i}{2}, \frac{3}{2} + \frac{3 i}{2}\right\}$.

81. Bentuk baku $3 x^{2} + 29 x - 70=0$, $(a,b,c)=(3,29,-70)$, $\Delta=1681$. Solusi real $\left\{- \frac{35}{3}, 2\right\}$.

82. Bentuk baku $x^{2} - 16 x + 61=0$, $(a,b,c)=(1,-16,61)$, $\Delta=12$. Solusi real $\left\{8 - \sqrt{3}, \sqrt{3} + 8\right\}$.

83. Bentuk baku $5 x^{2} - 9 x + 42=0$, $(a,b,c)=(5,-9,42)$, $\Delta=-759$. Solusi real $\emptyset$. Kompleks $\left\{\frac{9}{10} - \frac{\sqrt{759} i}{10}, \frac{9}{10} + \frac{\sqrt{759} i}{10}\right\}$.

84. Bentuk baku $2 x^{2} + 26 x - 130=0$, $(a,b,c)=(2,26,-130)$, $\Delta=1716$. Solusi real $\left\{- \frac{13}{2} + \frac{\sqrt{429}}{2}, - \frac{\sqrt{429}}{2} - \frac{13}{2}\right\}$.

85. Bentuk baku $x^{2} - 22 x + 115=0$, $(a,b,c)=(1,-22,115)$, $\Delta=24$. Solusi real $\left\{11 - \sqrt{6}, \sqrt{6} + 11\right\}$.

86. Bentuk baku $3 x^{2} - 12 x + 33=0$, $(a,b,c)=(3,-12,33)$, $\Delta=-252$. Solusi real $\emptyset$. Kompleks $\left\{2 - \sqrt{7} i, 2 + \sqrt{7} i\right\}$.

87. Bentuk baku $x^{2} + 17 x - 208=0$, $(a,b,c)=(1,17,-208)$, $\Delta=1121$. Solusi real $\left\{- \frac{17}{2} + \frac{\sqrt{1121}}{2}, - \frac{\sqrt{1121}}{2} - \frac{17}{2}\right\}$.

88. Bentuk baku $x^{2} - 28 x + 194=0$, $(a,b,c)=(1,-28,194)$, $\Delta=8$. Solusi real $\left\{14 - \sqrt{2}, \sqrt{2} + 14\right\}$.

89. Bentuk baku $x^{2} - 15 x + 12=0$, $(a,b,c)=(1,-15,12)$, $\Delta=177$. Solusi real $\left\{\frac{15}{2} - \frac{\sqrt{177}}{2}, \frac{\sqrt{177}}{2} + \frac{15}{2}\right\}$.

90. Bentuk baku $x^{2} + 2 x - 304=0$, $(a,b,c)=(1,2,-304)$, $\Delta=1220$. Solusi real $\left\{-1 + \sqrt{305}, - \sqrt{305} - 1\right\}$.

91. Bentuk baku $x^{2} - 34 x + 284=0$, $(a,b,c)=(1,-34,284)$, $\Delta=20$. Solusi real $\left\{17 - \sqrt{5}, \sqrt{5} + 17\right\}$.

92. Bentuk baku $4 x^{2} - 18 x + 69=0$, $(a,b,c)=(4,-18,69)$, $\Delta=-780$. Solusi real $\emptyset$. Kompleks $\left\{\frac{9}{4} - \frac{\sqrt{195} i}{4}, \frac{9}{4} + \frac{\sqrt{195} i}{4}\right\}$.

93. Bentuk baku $x^{2} - 2 x + \sqrt{3}=0$, $(a,b,c)=(1,-2,\sqrt{3})$, $\Delta=4 - 4 \sqrt{3}$. Solusi real $\emptyset$. Kompleks $\left\{1 - \sqrt{1 - \sqrt{3}}, 1 + \sqrt{1 - \sqrt{3}}\right\}$.

94. Bentuk baku $x^{2} + \sqrt{5} x + 5=0$, $(a,b,c)=(1,\sqrt{5},5)$, $\Delta=-15$. Solusi real $\emptyset$. Kompleks $\left\{- \frac{\sqrt{5}}{2} - \frac{\sqrt{15} i}{2}, - \frac{\sqrt{5}}{2} + \frac{\sqrt{15} i}{2}\right\}$.

95. Bentuk baku $x^{2} + \sqrt{6} x - 4=0$, $(a,b,c)=(1,\sqrt{6},-4)$, $\Delta=22$. Solusi real $\left\{- \frac{\sqrt{22}}{2} - \frac{\sqrt{6}}{2}, - \frac{\sqrt{6}}{2} + \frac{\sqrt{22}}{2}\right\}$.

96. Bentuk baku $x^{2} - x + \sqrt{7}=0$, $(a,b,c)=(1,-1,\sqrt{7})$, $\Delta=1 - 4 \sqrt{7}$. Solusi real $\emptyset$. Kompleks $\left\{\frac{1}{2} - \frac{\sqrt{1 - 4 \sqrt{7}}}{2}, \frac{1}{2} + \frac{\sqrt{1 - 4 \sqrt{7}}}{2}\right\}$.

97. Bentuk baku $x^{2} + \sqrt{11} x + 3=0$, $(a,b,c)=(1,\sqrt{11},3)$, $\Delta=-1$. Solusi real $\emptyset$. Kompleks $\left\{- \frac{\sqrt{11}}{2} - \frac{i}{2}, - \frac{\sqrt{11}}{2} + \frac{i}{2}\right\}$.

98. Bentuk baku $x^{2} + \sqrt{2} x - 3=0$, $(a,b,c)=(1,\sqrt{2},-3)$, $\Delta=14$. Solusi real $\left\{- \frac{\sqrt{14}}{2} - \frac{\sqrt{2}}{2}, - \frac{\sqrt{2}}{2} + \frac{\sqrt{14}}{2}\right\}$.

99. Bentuk baku $x^{2} - 4 x + \sqrt{3}=0$, $(a,b,c)=(1,-4,\sqrt{3})$, $\Delta=16 - 4 \sqrt{3}$. Solusi real $\left\{2 - \sqrt{4 - \sqrt{3}}, \sqrt{4 - \sqrt{3}} + 2\right\}$.

100. Bentuk baku $x^{2} + \sqrt{5} x + 6=0$, $(a,b,c)=(1,\sqrt{5},6)$, $\Delta=-19$. Solusi real $\emptyset$. Kompleks $\left\{- \frac{\sqrt{5}}{2} - \frac{\sqrt{19} i}{2}, - \frac{\sqrt{5}}{2} + \frac{\sqrt{19} i}{2}\right\}$.

101. Bentuk baku $x^{2} + \sqrt{6} x - 2=0$, $(a,b,c)=(1,\sqrt{6},-2)$, $\Delta=14$. Solusi real $\left\{- \frac{\sqrt{14}}{2} - \frac{\sqrt{6}}{2}, - \frac{\sqrt{6}}{2} + \frac{\sqrt{14}}{2}\right\}$.

102. Bentuk baku $x^{2} - 3 x + \sqrt{7}=0$, $(a,b,c)=(1,-3,\sqrt{7})$, $\Delta=9 - 4 \sqrt{7}$. Solusi real $\emptyset$. Kompleks $\left\{\frac{3}{2} - \frac{\sqrt{9 - 4 \sqrt{7}}}{2}, \frac{3}{2} + \frac{\sqrt{9 - 4 \sqrt{7}}}{2}\right\}$.

103. Bentuk baku $x^{2} + \sqrt{11} x + 4=0$, $(a,b,c)=(1,\sqrt{11},4)$, $\Delta=-5$. Solusi real $\emptyset$. Kompleks $\left\{- \frac{\sqrt{11}}{2} - \frac{\sqrt{5} i}{2}, - \frac{\sqrt{11}}{2} + \frac{\sqrt{5} i}{2}\right\}$.

104. Bentuk baku $x^{2} + \sqrt{2} x - 1=0$, $(a,b,c)=(1,\sqrt{2},-1)$, $\Delta=6$. Solusi real $\left\{- \frac{\sqrt{2}}{2} + \frac{\sqrt{6}}{2}, - \frac{\sqrt{6}}{2} - \frac{\sqrt{2}}{2}\right\}$.

105. Bentuk baku $x^{2} - 2 x + \sqrt{3}=0$, $(a,b,c)=(1,-2,\sqrt{3})$, $\Delta=4 - 4 \sqrt{3}$. Solusi real $\emptyset$. Kompleks $\left\{1 - \sqrt{1 - \sqrt{3}}, 1 + \sqrt{1 - \sqrt{3}}\right\}$.

106. Bentuk baku $x^{2} + \sqrt{5} x + 7=0$, $(a,b,c)=(1,\sqrt{5},7)$, $\Delta=-23$. Solusi real $\emptyset$. Kompleks $\left\{- \frac{\sqrt{5}}{2} - \frac{\sqrt{23} i}{2}, - \frac{\sqrt{5}}{2} + \frac{\sqrt{23} i}{2}\right\}$.

107. Bentuk baku $x^{2} + \sqrt{6} x - 4=0$, $(a,b,c)=(1,\sqrt{6},-4)$, $\Delta=22$. Solusi real $\left\{- \frac{\sqrt{22}}{2} - \frac{\sqrt{6}}{2}, - \frac{\sqrt{6}}{2} + \frac{\sqrt{22}}{2}\right\}$.

108. Bentuk baku $x^{2} - x + \sqrt{7}=0$, $(a,b,c)=(1,-1,\sqrt{7})$, $\Delta=1 - 4 \sqrt{7}$. Solusi real $\emptyset$. Kompleks $\left\{\frac{1}{2} - \frac{\sqrt{1 - 4 \sqrt{7}}}{2}, \frac{1}{2} + \frac{\sqrt{1 - 4 \sqrt{7}}}{2}\right\}$.

109. Bentuk baku $x^{2} + \sqrt{11} x + 5=0$, $(a,b,c)=(1,\sqrt{11},5)$, $\Delta=-9$. Solusi real $\emptyset$. Kompleks $\left\{- \frac{\sqrt{11}}{2} - \frac{3 i}{2}, - \frac{\sqrt{11}}{2} + \frac{3 i}{2}\right\}$.

110. Bentuk baku $x^{2} + \sqrt{2} x - 3=0$, $(a,b,c)=(1,\sqrt{2},-3)$, $\Delta=14$. Solusi real $\left\{- \frac{\sqrt{14}}{2} - \frac{\sqrt{2}}{2}, - \frac{\sqrt{2}}{2} + \frac{\sqrt{14}}{2}\right\}$.

111. Bentuk baku $x^{2} - 2 x - \sqrt{3}=0$, $(a,b,c)=(1,-2,- \sqrt{3})$, $\Delta=4 + 4 \sqrt{3}$. Solusi real $\left\{1 - \sqrt{1 + \sqrt{3}}, 1 + \sqrt{1 + \sqrt{3}}\right\}$.

112. Bentuk baku $x^{2} + 3 x - 2=0$, $(a,b,c)=(1,3,-2)$, $\Delta=17$. Solusi real $\left\{- \frac{3}{2} + \frac{\sqrt{17}}{2}, - \frac{\sqrt{17}}{2} - \frac{3}{2}\right\}$.

113. Bentuk baku $x^{2} - 4 x - \sqrt{5}=0$, $(a,b,c)=(1,-4,- \sqrt{5})$, $\Delta=4 \sqrt{5} + 16$. Solusi real $\left\{2 - \sqrt{\sqrt{5} + 4}, 2 + \sqrt{\sqrt{5} + 4}\right\}$.

114. Bentuk baku $x^{2} + 5 x - \sqrt{6}=0$, $(a,b,c)=(1,5,- \sqrt{6})$, $\Delta=4 \sqrt{6} + 25$. Solusi real $\left\{- \frac{5}{2} + \frac{\sqrt{4 \sqrt{6} + 25}}{2}, - \frac{\sqrt{4 \sqrt{6} + 25}}{2} - \frac{5}{2}\right\}$.

115. Bentuk baku $x^{2} - 6 x - \sqrt{7}=0$, $(a,b,c)=(1,-6,- \sqrt{7})$, $\Delta=4 \sqrt{7} + 36$. Solusi real $\left\{3 - \sqrt{\sqrt{7} + 9}, 3 + \sqrt{\sqrt{7} + 9}\right\}$.

116. Bentuk baku $x^{2} + 7 x - 2 \sqrt{2}=0$, $(a,b,c)=(1,7,- 2 \sqrt{2})$, $\Delta=8 \sqrt{2} + 49$. Solusi real $\left\{- \frac{7}{2} + \frac{\sqrt{8 \sqrt{2} + 49}}{2}, - \frac{\sqrt{8 \sqrt{2} + 49}}{2} - \frac{7}{2}\right\}$.

117. Bentuk baku $x^{2} - 8 x - 3=0$, $(a,b,c)=(1,-8,-3)$, $\Delta=76$. Solusi real $\left\{4 - \sqrt{19}, 4 + \sqrt{19}\right\}$.

118. Bentuk baku $x^{2} + 9 x - \sqrt{10}=0$, $(a,b,c)=(1,9,- \sqrt{10})$, $\Delta=4 \sqrt{10} + 81$. Solusi real $\left\{- \frac{9}{2} + \frac{\sqrt{4 \sqrt{10} + 81}}{2}, - \frac{\sqrt{4 \sqrt{10} + 81}}{2} - \frac{9}{2}\right\}$.

119. Bentuk baku $7x^2+6x-2=0$, $(7,6,-2)$.

120. $4y^2-3y-2=0$, $(4,-3,-2)$.

121. Bentuk linear $5x-9=0$, bukan kuadrat.

122. $\Delta=7-12=-5$, kosong real; kompleks $(\sqrt7\pm i\sqrt5)/2$.

123. $\Delta=18$, $x=(-\sqrt6\pm3\sqrt2)/2$.

124. $\Delta=25+4\sqrt2$, $x=(-5\pm\sqrt{25+4\sqrt2})/2$.

125. $\Delta=16+4\sqrt{11}$, $x=2\pm\sqrt{4+\sqrt{11}}$.

126. $\Delta=16-4\sqrt7>0$; $x=2\pm\sqrt{4-\sqrt7}$.

127. $x=(5\pm\sqrt{25+4\sqrt3})/2$.

128. $\Delta=4-4\sqrt5<0$; kosong real, kompleks $-1\pm i\sqrt{\sqrt5-1}$.

129. $4+9=13$, nonnol.

130. $(2-i)/5$, perkalian balik 1.

131. Real kosong; kompleks $x=\pm3i$.

132. $x^6y^{10}z^{10}$, $x,y,z\ne0$.

133. $7c^3/(ab^2)$, $a,b\ne0$.

134. $8y^2-18y-35$.

135. $7\sqrt3-4\sqrt3=3\sqrt3$.

136. $(x-4)^2=25$, akar $9,-1$.

137. $t=0$: linear akar −1/3. $t\ne0$, $\Delta=36-8t$: $t<9/2$ dua; $t=9/2$ satu; $t>9/2$ kosong.

## 11. Evaluasi penguasaan (25 soal)

1. $- 2 x^{2} - 2 x + 2=0$. Tentukan juga solusi kompleks jika tidak ada real.

2. $3 x^{2} - x - 3=0$. Tentukan juga solusi kompleks jika tidak ada real.

3. $- 4 x^{2} - 4=0$. Tentukan juga solusi kompleks jika tidak ada real.

4. $5 x^{2} + x + \frac{1}{20}=0$. Tentukan juga solusi kompleks jika tidak ada real.

5. $- 6 x^{2} + 2 x + 1=0$. Tentukan juga solusi kompleks jika tidak ada real.

6. $x^{2} + 3 x - 2=0$. Tentukan juga solusi kompleks jika tidak ada real.

7. $- 2 x^{2} - 3 x - 3=0$. Tentukan juga solusi kompleks jika tidak ada real.

8. $3 x^{2} - 2 x + \frac{1}{3}=0$. Tentukan juga solusi kompleks jika tidak ada real.

9. $- 4 x^{2} - x + 5=0$. Tentukan juga solusi kompleks jika tidak ada real.

10. $5 x^{2} - 1=0$. Tentukan juga solusi kompleks jika tidak ada real.

11. $- 6 x^{2} + x - 2=0$. Tentukan juga solusi kompleks jika tidak ada real.

12. $x^{2} + 2 x + 1=0$. Tentukan juga solusi kompleks jika tidak ada real.

13. $- 2 x^{2} + 3 x + 4=0$. Tentukan juga solusi kompleks jika tidak ada real.

14. $3 x^{2} - 3 x - 5=0$. Tentukan juga solusi kompleks jika tidak ada real.

15. $- 4 x^{2} - 2 x - 1=0$. Tentukan juga solusi kompleks jika tidak ada real.

16. $5 x^{2} - x + \frac{1}{20}=0$. Tentukan juga solusi kompleks jika tidak ada real.

17. $3 - 6 x^{2}=0$. Tentukan juga solusi kompleks jika tidak ada real.

18. $x^{2} + x - 4=0$. Tentukan juga solusi kompleks jika tidak ada real.

19. Buktikan rumus umum melalui identitas $(2ax+b)^2=\Delta$.

20. Kenapa $\sqrt{4a^2}$ tidak boleh diganti langsung $2a$?

21. Jika $a,b,c$ rasional dan $\Delta>0$, kapan akar rasional?

22. Klasifikasikan $px^2+2x+3=0$ untuk semua $p$ real.

23. Selesaikan $2x^2-\sqrt5x+2=0$ di real dan kompleks.

24. Buktikan setiap kompleks nonnol $u+vi$ mempunyai invers.

25. Jika $\Delta>0$ dan $a<0$, apakah cabang plus selalu akar lebih besar?

## 12. Pembahasan evaluasi (buka sesudah selesai)

1. Bentuk baku $- 2 x^{2} - 2 x + 2=0$, $(a,b,c)=(-2,-2,2)$, $\Delta=20$. Solusi real $\left\{- \frac{1}{2} + \frac{\sqrt{5}}{2}, - \frac{\sqrt{5}}{2} - \frac{1}{2}\right\}$.

2. Bentuk baku $3 x^{2} - x - 3=0$, $(a,b,c)=(3,-1,-3)$, $\Delta=37$. Solusi real $\left\{\frac{1}{6} - \frac{\sqrt{37}}{6}, \frac{1}{6} + \frac{\sqrt{37}}{6}\right\}$.

3. Bentuk baku $- 4 x^{2} - 4=0$, $(a,b,c)=(-4,0,-4)$, $\Delta=-64$. Solusi real $\emptyset$. Kompleks $\left\{- i, i\right\}$.

4. Bentuk baku $5 x^{2} + x + \frac{1}{20}=0$, $(a,b,c)=(5,1,\frac{1}{20})$, $\Delta=0$. Solusi real $\left\{- \frac{1}{10}\right\}$.

5. Bentuk baku $- 6 x^{2} + 2 x + 1=0$, $(a,b,c)=(-6,2,1)$, $\Delta=28$. Solusi real $\left\{\frac{1}{6} - \frac{\sqrt{7}}{6}, \frac{1}{6} + \frac{\sqrt{7}}{6}\right\}$.

6. Bentuk baku $x^{2} + 3 x - 2=0$, $(a,b,c)=(1,3,-2)$, $\Delta=17$. Solusi real $\left\{- \frac{3}{2} + \frac{\sqrt{17}}{2}, - \frac{\sqrt{17}}{2} - \frac{3}{2}\right\}$.

7. Bentuk baku $- 2 x^{2} - 3 x - 3=0$, $(a,b,c)=(-2,-3,-3)$, $\Delta=-15$. Solusi real $\emptyset$. Kompleks $\left\{- \frac{3}{4} - \frac{\sqrt{15} i}{4}, - \frac{3}{4} + \frac{\sqrt{15} i}{4}\right\}$.

8. Bentuk baku $3 x^{2} - 2 x + \frac{1}{3}=0$, $(a,b,c)=(3,-2,\frac{1}{3})$, $\Delta=0$. Solusi real $\left\{\frac{1}{3}\right\}$.

9. Bentuk baku $- 4 x^{2} - x + 5=0$, $(a,b,c)=(-4,-1,5)$, $\Delta=81$. Solusi real $\left\{- \frac{5}{4}, 1\right\}$.

10. Bentuk baku $5 x^{2} - 1=0$, $(a,b,c)=(5,0,-1)$, $\Delta=20$. Solusi real $\left\{- \frac{\sqrt{5}}{5}, \frac{\sqrt{5}}{5}\right\}$.

11. Bentuk baku $- 6 x^{2} + x - 2=0$, $(a,b,c)=(-6,1,-2)$, $\Delta=-47$. Solusi real $\emptyset$. Kompleks $\left\{\frac{1}{12} - \frac{\sqrt{47} i}{12}, \frac{1}{12} + \frac{\sqrt{47} i}{12}\right\}$.

12. Bentuk baku $x^{2} + 2 x + 1=0$, $(a,b,c)=(1,2,1)$, $\Delta=0$. Solusi real $\left\{-1\right\}$.

13. Bentuk baku $- 2 x^{2} + 3 x + 4=0$, $(a,b,c)=(-2,3,4)$, $\Delta=41$. Solusi real $\left\{\frac{3}{4} - \frac{\sqrt{41}}{4}, \frac{3}{4} + \frac{\sqrt{41}}{4}\right\}$.

14. Bentuk baku $3 x^{2} - 3 x - 5=0$, $(a,b,c)=(3,-3,-5)$, $\Delta=69$. Solusi real $\left\{\frac{1}{2} - \frac{\sqrt{69}}{6}, \frac{1}{2} + \frac{\sqrt{69}}{6}\right\}$.

15. Bentuk baku $- 4 x^{2} - 2 x - 1=0$, $(a,b,c)=(-4,-2,-1)$, $\Delta=-12$. Solusi real $\emptyset$. Kompleks $\left\{- \frac{1}{4} - \frac{\sqrt{3} i}{4}, - \frac{1}{4} + \frac{\sqrt{3} i}{4}\right\}$.

16. Bentuk baku $5 x^{2} - x + \frac{1}{20}=0$, $(a,b,c)=(5,-1,\frac{1}{20})$, $\Delta=0$. Solusi real $\left\{\frac{1}{10}\right\}$.

17. Bentuk baku $3 - 6 x^{2}=0$, $(a,b,c)=(-6,0,3)$, $\Delta=72$. Solusi real $\left\{- \frac{\sqrt{2}}{2}, \frac{\sqrt{2}}{2}\right\}$.

18. Bentuk baku $x^{2} + x - 4=0$, $(a,b,c)=(1,1,-4)$, $\Delta=17$. Solusi real $\left\{- \frac{1}{2} + \frac{\sqrt{17}}{2}, - \frac{\sqrt{17}}{2} - \frac{1}{2}\right\}$.

19. Selisih kedua ruas sama dengan $4a(ax^2+bx+c)$, faktor $4a\ne0$. Jika $\Delta\ge0$, ekstraksi memberi kedua cabang, lalu bagi $2a$. Jika negatif, tidak ada real.

20. Akar utama nonnegatif, tepat $2|a|$. Untuk $a<0$ tanda cabang bertukar; formula akhir himpunannya tetap sama.

21. Jika dan hanya jika $\sqrt\Delta$ rasional; arah balik dari akar $x$ rasional memberi $2ax+b$ rasional yang kuadratnya $\Delta$.

22. $p=0$ linear akar −3/2. $p\ne0$, $\Delta=4-12p$; dua bila $p<1/3$, satu bila $p=1/3$, kosong bila $p>1/3$.

23. $\Delta=5-16=-11$, kosong real; kompleks $(\sqrt5\pm i\sqrt{11})/4$.

24. $(u+vi)(u-vi)=u^2+v^2>0$; bagi konjugat oleh nilai itu. Perkalian memberi 1.

25. Tidak. Numerator plus lebih besar, pembagian oleh $2a<0$ membalik urutan, jadi cabang plus lebih kecil.

## 13. Remediasi dan arah berikutnya

Target 22 dari 25 dengan seluruh konsep 19–25 benar. Jika salah menentukan koefisien, kembali ke 4.3 A. Jika lupa asal rumus, turunkan kembali menggunakan identitas kuadrat. Jika memperlakukan akar negatif sebagai real, baca §3 dan §6. Selanjutnya aplikasi kuadrat dan grafik. Bab kompleks lengkap dan geometri analitik tetap memiliki kewajiban terpisah; jangan menandainya selesai hanya karena rumus ini dipelajari.
