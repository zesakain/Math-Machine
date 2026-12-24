# Bab 4.1 B — Perkalian dan pembagian ekspresi rasional

**Sumber akademik:** R2 Ellis–Burzynski (2009/PDF 2010), §8.4 hlm. 561–568 (PDF 569–576 hingga heading §8.5), jawaban hlm. 640–642. Visual hlm. 563,567–568,642 diperiksa terutama tanda, posisi numerator/denominator dan bentuk jawaban. Bab 4.1 A memberi dasar faktor nol, quotient, tanda dan domain; H36 memberi kredit bahasa pencoretan. Contoh/latihan baru.

## 1. Produk pecahan: mengapa numerator dengan numerator?

Untuk bilangan real $A,B,C,D$ dengan $B,D\ne0$,

```math
\frac AB\cdot\frac CD=(AB^{-1})(CD^{-1})=AC(BD)^{-1}=\frac{AC}{BD}.
```

Langkah tengah memakai asosiatif dan komutatif; $B^{-1}D^{-1}=(BD)^{-1}$ karena $(BD)(B^{-1}D^{-1})=1$ dan invers unik. Ini bukti, bukan aturan yang muncul karena kebiasaan susunan simbol.

Ketika $A,B,C,D$ adalah ekspresi polinomial, mereka bernilai real pada input yang diberikan. Maka identitas sama berlaku **pada domain kedua pecahan**. Tidak ada aturan bahwa denominator dapat nol asal pembilang dari pecahan lain juga nol. Produk tidak pernah mendefinisikan nilai yang tidak dimiliki faktor.

Contoh bilangan: $14/15\cdot9/28=(1/2)(3/5)=3/10$ setelah mencoret faktor bersama lintas pecahan. Cara cepat: sebelum mengalikan 14×9 dan 15×28, bagi 14 dan 28 dengan 14, bagi 9 dan 15 dengan 3.

Contoh polinomial:

```math
\frac{3x}{7y}\cdot\frac{14y^2}{9x^2}
=\frac{2y}{3x},\quad x,y\ne0.
```

Kita boleh mencoret $x$ lintas pecahan karena faktor denominator asal $x^2$ nonnol. Kita tidak boleh menyatakan $y=0$ sekarang sah, karena denominator asal $7y$ memerlukan $y\ne0$.

Prosedur:

1. Simpan semua denominator asal dan daftar nilai terlarang.
2. Faktorkan pembilang dan denominator di tiap pecahan.
3. Coret faktor numerator dengan denominator (baik dari pecahan yang sama atau berbeda), jangan coret suku di dalam jumlah.
4. Kalikan sisa numerator dan denominator, rapikan tanda.
5. Tulis domain asal. Cek ekspansi atau nilai contoh sah jika perlu.

## 2. Produk berbagai bentuk: kelompok, trinomial, tanda, tiga faktor

```math
\frac{x+6}{x-4}\cdot\frac{x-2}{x+6}
=\frac{x-2}{x-4},\qquad x\ne4,-6.
```

Faktor $x+6$ berada atas pecahan pertama dan bawah kedua.

Untuk dua quotient kuadrat,

```math
\begin{aligned}
\frac{x^2+x-20}{x^2-7x+12}\cdot
\frac{x^2-2x-15}{x^2+3x-4}
&=\frac{(x+5)(x-4)}{(x-4)(x-3)}
\frac{(x-5)(x+3)}{(x+4)(x-1)}\\
&=\frac{(x+5)(x-5)(x+3)}{(x-3)(x+4)(x-1)},
\end{aligned}
```

domain $x\ne4,3,-4,1$. Tidak semua kelompok yang tampak serupa adalah faktor sama. Dalam soal ini hanya $x-4$ yang hilang.

Contoh dengan faktor silang dan tanda:

```math
\frac{-x^2-5x-6}{x^2+7x+10}\cdot\frac{6x+30}{x^2+3x}
=\frac{-(x+2)(x+3)}{(x+2)(x+5)}
\frac{6(x+5)}{x(x+3)}
=-\frac6x,
```

domain $x\ne-2,-5,0,-3$. Hasil akhir pendek, tetapi semua empat larangan tetap diperlukan.

Satu polinomial dapat ditulis dengan denominator 1:

```math
(2x+5)\frac{x-3}{(2x+5)^2}
=\frac{x-3}{2x+5},\quad x\ne-5/2.
```

Atau $4x^3\cdot\frac{3ab}{x}=12abx^2$ dengan $x\ne0$.

Untuk tiga pecahan,

```math
\frac{x+4}{x-5}\cdot\frac{x-5}{x+2}\cdot\frac{x-3}{x+4}
=\frac{x-3}{x+2},\quad x\ne5,-2,-4.
```

Asosiatif mengizinkan dua hasil kali dahulu atau semua faktor dianalisis bersama. Domain mencakup denominator dari ketiga faktor.

**Kelompok berpeubah banyak:**

```math
\frac{u-2v}{u+v}\cdot\frac{u+3v}{u-4v}\cdot\frac{u-4v}{u-2v}
=\frac{u+3v}{u+v},
```

dengan $u+v\ne0$, $u-4v\ne0$, $u-2v\ne0$. Kumpulan input terlarang bukan angka tunggal, melainkan tiga garis pada bidang.

**Faktor yang tidak dapat difaktorkan rasional.** Untuk $(u^2+u-3)/(u-2)\cdot(u-2)/(u+5)$, hasil $(u^2+u-3)/(u+5)$, domain $u\ne2,-5$. Tidak perlu memaksa faktorisasi kuadrat ke koefisien integer; hanya faktor bersama yang diperlukan. Jika denominator memuat kuadrat tanpa pasangan integer, cari akar real (lengkapi kuadrat dari 4.1 A), bukan menganggap semua nilai sah.

## 3. Pembagian: invert **pembagi**, lalu kalikan

Untuk $A/B\div C/D$, tiga syarat:

```math
B\ne0,\quad D\ne0,\quad C\ne0.
```

Syarat pertama dan kedua memastikan kedua quotient awal ada. Ketiga memastikan pembagi $C/D\ne0$. Dengan itu:

```math
\frac AB\div\frac CD=\frac AB\cdot\frac DC=\frac{AD}{BC}.
```

Bukti: hasil kali dengan $C/D$ harus kembali $A/B$; $D/C$ adalah invers pembagi karena $(C/D)(D/C)=1$. Jangan membalik quotient pertama; jangan membalik kedua quotient.

Contoh angka $8/9\div 4/15=8/9\cdot15/4=10/3$. Jika pembagi 0/15, tidak ada hasil. Jika pembagi 4/0, quotient pembagi sendiri tidak ada. Dua kesalahan berbeda, keduanya dilarang.

Contoh aljabar:

```math
\frac{6x^2}{5a}\div\frac{3x}{10a^3}
=\frac{6x^2}{5a}\frac{10a^3}{3x}=4a^2x.
```

Domain $a,x\ne0$: $a\ne0$ karena dua denominator awal, $x\ne0$ karena numerator pembagi. Bentuk akhir adalah polinomial yang hidup pada 0, tetapi **ekspresi awal** tidak.

```math
\frac{x^2-16}{x^2+2x-8}\div
\frac{x^2+x-6}{x^2+7x+12}
=\frac{(x-4)(x+4)}{(x+4)(x-2)}
\frac{(x+3)(x+4)}{(x+3)(x-2)}
=\frac{(x-4)(x+4)}{(x-2)^2}.
```

Domain: denominator pertama $x\ne-4,2$; denominator pembagi $x\ne-3,-4$; numerator pembagi $x\ne-3,2$. Gabung $x\ne-4,-3,2$. Perhatikan faktor $x+4$ yang semula dilarang tetapi muncul lagi di numerator akhir.

Pembagi polinomial $x-7$ berarti $(x-7)/1$. Contoh $\frac{(x-7)(x+1)}{(x-4)(x+2)}\div(x-7)=\frac{x+1}{(x-4)(x+2)}$, dengan $x\ne7,4,-2$. Syarat $x\ne7$ tidak datang dari denominator 1, melainkan dari pembagi nonnol.

Jika quotient dibagi konstanta nonnol, tinggal kalikan invers. Jika polinomial dibagi quotient:

```math
(4x+3)\div\frac{3(4x+3)}{x-2}
=\frac{x-2}{3},\qquad x\ne2,-3/4.
```

Saat $x=-3/4$, pembagi nol; saat $x=2$, pembagi tak terdefinisi. Bentuk akhir tidak membatalkan kedua larangan itu.

## 4. Bentuk bertingkat dan tanda

Pangkat memberi banyak peluang mencoret faktor, tetapi juga banyak kemungkinan lupa domain.

```math
(x+3)^4\cdot\frac{(x-7)^2}{(x+3)^3}
=(x+3)(x-7)^2,\quad x\ne-3.
```

Untuk

```math
(x^2+4)^3\cdot\frac{(x-5)^2}{(x^2+4)^2}
=(x^2+4)(x-5)^2
```

domain semua real karena $x^2+4>0$. Bentuk kelompok yang tampak rumit bukan otomatis denominator dapat nol.

```math
(u-3v)^5\div\frac{(u-3v)^2}{u+2v}
=(u-3v)^3(u+2v),
```

tetapi syarat $u+2v\ne0$ dan $u-3v\ne0$. Tanda pada pangkat tidak mengubah aturan nonnol.

Contoh tanda: $\frac{-15a^2b^3}{6c}\div\frac{5ab}{-4c^2}=2ab^2c$, dengan $a,b,c\ne0$. Dua negatif saling meniadakan. Pencoretan tanda -1 dapat dilakukan dengan faktor bersama seperti koefisien lain.

Contoh faktor beda tanda:

```math
\frac{6(x+2)}{x-8}\cdot\frac{8-x}{3(x+5)}
=-\frac{2(x+2)}{x+5},\quad x\ne8,-5.
```

Karena $(8-x)=-(x-8)$, satu negatif tertinggal.

### Pembagi nol versus hasil nol

Hasil produk boleh nol jika numerator salah satu faktor nol dan semua denominator nonnol. Pembagian memiliki syarat tambahan: bukan semua nol numerator dilarang, hanya numerator dari **pembagi**. Pada $(x-1)/(x+2)\div 4/(x-3)$, nilai $x=1$ sah dan hasil nol; $x=-2,3$ tidak sah. Pada $4/(x-3)\div (x-1)/(x+2)$, justru $x=1$ juga terlarang. Operasi bagi tidak komutatif; menukar dua ekspresi mengubah domain.

## 5. Review lima keterampilan sumber dan audit editorial

1. Jika $a<0$, maka $|a|=-a$ karena jarak dari nol tak negatif.
2. $5xy+7y$ binomial (dua suku), derajat total 2, koefisien numerik 5 dan 7.
3. $t^3(3t-2)(3t+2)=t^3(9t^2-4)=9t^5-4t^3$.
4. “Lima kurang dari tiga kali suatu bilangan sama dengan tujuh lebih dari bilangan itu”: $3x-5=x+7$.
5. $\frac{x^2-8x+16}{x^2-16}=\frac{x-4}{x+4}$, $x\ne4,-4$.

Sumber contoh 8.46 hlm. 563 memperoleh bentuk faktor $-4(x+1)$ tetapi bentuk ekspansi tercetak $-4x-1$; distribusi yang benar memberi $-4x-4$. Kunci 8.185 pada hlm. 642 tidak cocok dengan faktor dari soal hlm. 567; setelah faktorisasi dan pencoretan yang benar, sisa $(2a+1)(a-3)/[(3a+1)(a-1)]$, domain $a\ne2,-1/3,-3,1$.

Kunci 8.207 pada hlm. 642 tidak sesuai dengan pembagian polinomial $(x+3)$ dalam soal hlm. 568; hasil $1/(x+4)$ dengan $x\ne-1,-4,-3$. Posisi numerator/denominator pada 8.200–201 diverifikasi visual agar tidak menukar komponen dari ekstraksi teks.

Soal 8.205 memuat denominator kuadrat dengan akar real irasional; domain mesti tetap mencatat akar-akar tersebut. Seluruh penalaran di contoh dan latihan baru mengikuti identitas, bukan menyalin jawaban sumber.

## 6. Latihan bertingkat (124 soal)

### Tingkat I — Produk dan quotient monomial

1. Hitung $\frac{2x^{2}}{2y^{2}}\cdot\frac{2x^{1}y^{1}}{3}$.
2. Hitung $\frac{3x^{3}}{3y^{3}}\cdot\frac{3x^{2}y^{2}}{4}$.
3. Hitung $\frac{4x^{4}}{4y^{4}}\cdot\frac{4x^{3}y^{3}}{5}$.
4. Hitung $\frac{5x^{5}}{5y^{5}}\cdot\frac{5x^{1}y^{4}}{3}$.
5. Hitung $\frac{6x^{2}}{6y^{2}}\cdot\frac{2x^{2}y^{5}}{4}$.
6. Hitung $\frac{7x^{3}}{2y^{3}}\cdot\frac{3x^{3}y^{1}}{5}$.
7. Hitung $\frac{8x^{4}}{3y^{4}}\cdot\frac{4x^{1}y^{2}}{3}$.
8. Hitung $\frac{9x^{5}}{4y^{5}}\cdot\frac{5x^{2}y^{3}}{4}$.
9. Hitung $\frac{10x^{2}}{5y^{2}}\cdot\frac{2x^{3}y^{4}}{5}$.
10. Hitung $\frac{11x^{3}}{6y^{3}}\cdot\frac{3x^{1}y^{5}}{3}$.
11. Hitung $\frac{12x^{4}}{2y^{4}}\cdot\frac{4x^{2}y^{1}}{4}$.
12. Hitung $\frac{13x^{5}}{3y^{5}}\cdot\frac{5x^{3}y^{2}}{5}$.
13. Hitung $\frac{2x^{2}y^{1}}{2}\div\frac{2x^{1}}{3y^{2}}$.
14. Hitung $\frac{3x^{3}y^{2}}{3}\div\frac{3x^{2}}{4y^{3}}$.
15. Hitung $\frac{4x^{4}y^{3}}{4}\div\frac{4x^{3}}{5y^{4}}$.
16. Hitung $\frac{5x^{5}y^{4}}{5}\div\frac{5x^{1}}{3y^{5}}$.
17. Hitung $\frac{6x^{2}y^{5}}{6}\div\frac{2x^{2}}{4y^{2}}$.
18. Hitung $\frac{7x^{3}y^{1}}{2}\div\frac{3x^{3}}{5y^{3}}$.
19. Hitung $\frac{8x^{4}y^{2}}{3}\div\frac{4x^{1}}{3y^{4}}$.
20. Hitung $\frac{9x^{5}y^{3}}{4}\div\frac{5x^{2}}{4y^{5}}$.
21. Hitung $\frac{10x^{2}y^{4}}{5}\div\frac{2x^{3}}{5y^{2}}$.
22. Hitung $\frac{11x^{3}y^{5}}{6}\div\frac{3x^{1}}{3y^{3}}$.
23. Hitung $\frac{12x^{4}y^{1}}{2}\div\frac{4x^{2}}{4y^{4}}$.
24. Hitung $\frac{13x^{5}y^{2}}{3}\div\frac{5x^{3}}{5y^{5}}$.
### Tingkat II — Kelompok linear dan domain pembagi

25. Sederhanakan $\frac{x+2}{x-6}\cdot\frac{x-10}{x+2}$.
26. Sederhanakan $\frac{x+3}{x-7}\cdot\frac{x-11}{x+3}$.
27. Sederhanakan $\frac{x+4}{x-8}\cdot\frac{x-12}{x+4}$.
28. Sederhanakan $\frac{x+5}{x-9}\cdot\frac{x-10}{x+5}$.
29. Sederhanakan $\frac{x+2}{x-10}\cdot\frac{x-11}{x+2}$.
30. Sederhanakan $\frac{x+3}{x-6}\cdot\frac{x-12}{x+3}$.
31. Sederhanakan $\frac{x+4}{x-7}\cdot\frac{x-10}{x+4}$.
32. Sederhanakan $\frac{x+5}{x-8}\cdot\frac{x-11}{x+5}$.
33. Sederhanakan $\frac{x+2}{x-9}\cdot\frac{x-12}{x+2}$.
34. Sederhanakan $\frac{x+3}{x-10}\cdot\frac{x-10}{x+3}$.
35. Sederhanakan $\frac{x+4}{x-6}\cdot\frac{x-11}{x+4}$.
36. Sederhanakan $\frac{x+5}{x-7}\cdot\frac{x-12}{x+5}$.
37. Sederhanakan $\frac{x-2}{x+6}\div\frac{x-2}{x-11}$.
38. Sederhanakan $\frac{x-3}{x+7}\div\frac{x-3}{x-12}$.
39. Sederhanakan $\frac{x-4}{x+8}\div\frac{x-4}{x-13}$.
40. Sederhanakan $\frac{x-5}{x+9}\div\frac{x-5}{x-14}$.
41. Sederhanakan $\frac{x-6}{x+6}\div\frac{x-6}{x-15}$.
42. Sederhanakan $\frac{x-2}{x+7}\div\frac{x-2}{x-11}$.
43. Sederhanakan $\frac{x-3}{x+8}\div\frac{x-3}{x-12}$.
44. Sederhanakan $\frac{x-4}{x+9}\div\frac{x-4}{x-13}$.
45. Sederhanakan $\frac{x-5}{x+6}\div\frac{x-5}{x-14}$.
46. Sederhanakan $\frac{x-6}{x+7}\div\frac{x-6}{x-15}$.
47. Sederhanakan $\frac{x-2}{x+8}\div\frac{x-2}{x-11}$.
48. Sederhanakan $\frac{x-3}{x+9}\div\frac{x-3}{x-12}$.
### Tingkat III — Polinomial berpangkat dalam produk dan pembagian

49. Sederhanakan $(x+2)^{3}\cdot\frac{(x-6)^{1}}{(x+2)^{1}}$.
50. Sederhanakan $(x+3)^{4}\cdot\frac{(x-7)^{2}}{(x+3)^{2}}$.
51. Sederhanakan $(x+4)^{5}\cdot\frac{(x-8)^{3}}{(x+4)^{3}}$.
52. Sederhanakan $(x+5)^{3}\cdot\frac{(x-9)^{4}}{(x+5)^{1}}$.
53. Sederhanakan $(x+6)^{4}\cdot\frac{(x-6)^{1}}{(x+6)^{2}}$.
54. Sederhanakan $(x+2)^{5}\cdot\frac{(x-7)^{2}}{(x+2)^{3}}$.
55. Sederhanakan $(x+3)^{3}\cdot\frac{(x-8)^{3}}{(x+3)^{1}}$.
56. Sederhanakan $(x+4)^{4}\cdot\frac{(x-9)^{4}}{(x+4)^{2}}$.
57. Sederhanakan $(x+5)^{5}\cdot\frac{(x-6)^{1}}{(x+5)^{3}}$.
58. Sederhanakan $(x+6)^{3}\cdot\frac{(x-7)^{2}}{(x+6)^{1}}$.
59. Sederhanakan $(x-2)^{3}\div\frac{(x-2)^{1}}{(x+6)^{1}}$.
60. Sederhanakan $(x-3)^{4}\div\frac{(x-3)^{2}}{(x+7)^{2}}$.
61. Sederhanakan $(x-4)^{5}\div\frac{(x-4)^{3}}{(x+8)^{3}}$.
62. Sederhanakan $(x-5)^{3}\div\frac{(x-5)^{1}}{(x+9)^{4}}$.
63. Sederhanakan $(x-6)^{4}\div\frac{(x-6)^{2}}{(x+6)^{1}}$.
64. Sederhanakan $(x-2)^{5}\div\frac{(x-2)^{3}}{(x+7)^{2}}$.
65. Sederhanakan $(x-3)^{3}\div\frac{(x-3)^{1}}{(x+8)^{3}}$.
66. Sederhanakan $(x-4)^{4}\div\frac{(x-4)^{2}}{(x+9)^{4}}$.
67. Sederhanakan $(x-5)^{5}\div\frac{(x-5)^{3}}{(x+6)^{1}}$.
68. Sederhanakan $(x-6)^{3}\div\frac{(x-6)^{1}}{(x+7)^{2}}$.
### Tingkat IV — Trinomial, faktor silang dan tiga pecahan

69. Hitung $\frac{x^2+5x-14}{x^2-14x+24}\cdot\frac{x^2+-9x-36}{x^2+10x+21}$.
70. Hitung $\frac{x^2+5x-24}{x^2-16x+39}\cdot\frac{x^2+-9x-52}{x^2+12x+32}$.
71. Hitung $\frac{x^2+5x-36}{x^2-18x+56}\cdot\frac{x^2+-9x-70}{x^2+14x+45}$.
72. Hitung $\frac{x^2+5x-50}{x^2-20x+75}\cdot\frac{x^2+-12x-45}{x^2+13x+30}$.
73. Hitung $\frac{x^2+5x-14}{x^2-18x+32}\cdot\frac{x^2+-12x-64}{x^2+11x+28}$.
74. Hitung $\frac{x^2+5x-24}{x^2-15x+36}\cdot\frac{x^2+-7x-60}{x^2+13x+40}$.
75. Hitung $\frac{x^2+5x-36}{x^2-17x+52}\cdot\frac{x^2+-10x-39}{x^2+12x+27}$.
76. Hitung $\frac{x^2+5x-50}{x^2-19x+70}\cdot\frac{x^2+-10x-56}{x^2+14x+40}$.
77. Hitung $\frac{x^2+5x-14}{x^2-17x+30}\cdot\frac{x^2+-10x-75}{x^2+12x+35}$.
78. Hitung $\frac{x^2+5x-24}{x^2-19x+48}\cdot\frac{x^2+-13x-48}{x^2+11x+24}$.
79. Hitung $\frac{x^2+5x-36}{x^2-16x+48}\cdot\frac{x^2+-8x-48}{x^2+13x+36}$.
80. Hitung $\frac{x^2+5x-50}{x^2-18x+65}\cdot\frac{x^2+-8x-65}{x^2+15x+50}$.
81. Hitung $\frac{x^2+5x-14}{x^2-14x+24}\div\frac{x^2+10x+21}{x^2-9x-36}$.
82. Hitung $\frac{x^2+5x-24}{x^2-16x+39}\div\frac{x^2+12x+32}{x^2-9x-52}$.
83. Hitung $\frac{x^2+5x-36}{x^2-18x+56}\div\frac{x^2+14x+45}{x^2-9x-70}$.
84. Hitung $\frac{x^2+5x-50}{x^2-20x+75}\div\frac{x^2+13x+30}{x^2-12x-45}$.
85. Hitung $\frac{x^2+5x-14}{x^2-18x+32}\div\frac{x^2+11x+28}{x^2-12x-64}$.
86. Hitung $\frac{x^2+5x-24}{x^2-15x+36}\div\frac{x^2+13x+40}{x^2-7x-60}$.
87. Hitung $\frac{x^2+5x-36}{x^2-17x+52}\div\frac{x^2+12x+27}{x^2-10x-39}$.
88. Hitung $\frac{x^2+5x-50}{x^2-19x+70}\div\frac{x^2+14x+40}{x^2-10x-56}$.
89. Hitung $\frac{x^2+5x-14}{x^2-17x+30}\div\frac{x^2+12x+35}{x^2-10x-75}$.
90. Hitung $\frac{x^2+5x-24}{x^2-19x+48}\div\frac{x^2+11x+24}{x^2-13x-48}$.
91. Hitung $\frac{x^2+5x-36}{x^2-16x+48}\div\frac{x^2+13x+36}{x^2-8x-48}$.
92. Hitung $\frac{x^2+5x-50}{x^2-18x+65}\div\frac{x^2+15x+50}{x^2-8x-65}$.
93. Sederhanakan $\frac{x+2}{x-6}\cdot\frac{x-6}{x+10}\cdot\frac{x-15}{x+2}$.
94. Sederhanakan $\frac{x+3}{x-7}\cdot\frac{x-7}{x+11}\cdot\frac{x-16}{x+3}$.
95. Sederhanakan $\frac{x+4}{x-8}\cdot\frac{x-8}{x+12}\cdot\frac{x-17}{x+4}$.
96. Sederhanakan $\frac{x+5}{x-6}\cdot\frac{x-6}{x+13}\cdot\frac{x-18}{x+5}$.
97. Sederhanakan $\frac{x+2}{x-7}\cdot\frac{x-7}{x+14}\cdot\frac{x-15}{x+2}$.
98. Sederhanakan $\frac{x+3}{x-8}\cdot\frac{x-8}{x+10}\cdot\frac{x-16}{x+3}$.
99. Sederhanakan $\frac{x+4}{x-6}\cdot\frac{x-6}{x+11}\cdot\frac{x-17}{x+4}$.
100. Sederhanakan $\frac{x+5}{x-7}\cdot\frac{x-7}{x+12}\cdot\frac{x-18}{x+5}$.
### Latihan silang — Nonmonik, tanda, multipeubah, akar irasional dan review

101. Hitung $15/28\cdot14/25$ dan $9/14\div3/7$.
102. Hitung $\frac{a^3}{b^5}\cdot\frac{b^2}{a}$.
103. Hitung $\frac{9a^3b^7}{15a^2c^4}\div\frac{3ab^2}{5c^3}$.
104. Hitung $2x^5\cdot4ab/x$.
105. Hitung $3a^4\div\frac{9a^2}{5b}$.
106. Hitung $(2u^2+3)^4\frac{(u-5)^3}{(2u^2+3)^2}$.
107. Hitung $(u-5v)^3\div\frac{u-5v}{u+4v}$.
108. Hitung $\frac{4x^2+x-3}{6x^2-x-2}\cdot\frac{3x+1}{x+1}$.
109. Hitung $\frac{6u^2+7u+2}{2u^2+5u+2}\div\frac{3u+2}{u+4}$.
110. Hitung $\frac{2x^3y-2x^2y^2}{2xy-2y^2}\cdot\frac{x-y}{x-xy}$.
111. Hitung $\frac{3a^3b-3a^2b^2}{10a-5}\cdot\frac{2a-1}{6ab-3b^2}$.
112. Hitung tiga pecahan $\frac{u-3v}{u+v}\cdot\frac{u+5v}{u-2v}\cdot\frac{u-2v}{u-3v}$.
113. Hitung $\frac{-8x^3y^2}{5y}\cdot\frac{-15}{4x}$.
114. Hitung $\frac{-5a^3}{9b}\div\frac{10a}{-3b^2}$.
115. Hitung $\frac{5x+15}{2x-14}\cdot\frac{7-x}{3x+6}$.
116. Hitung $\frac{-(u^2-5u+6)}{3u-9}\div\frac{-(u^2+4u-12)}{u+8}$.
117. Hitung $\frac{x^2-4}{x^2-3x-2}\cdot\frac{x^2-3x-2}{x+6}$.
118. Hitung $\frac{4-t}{t^2+2t+2}\div\frac{t-4}{t+1}$.
119. Hitung $\frac{(x+3)(x+7)}{(x+3)(x-1)}\div(x+7)$.
120. Jika $a<0$, tentukan $|a|$.
121. Klasifikasikan $7uv+2v$, derajat dan koefisien numerik.
122. Hitung $u^2(4u-3)(4u+3)$.
123. Terjemahkan: enam kurang dari dua kali bilangan sama dengan lima lebih dari bilangan.
124. Reduksi $\frac{x^2-12x+36}{x^2-36}$.

## 7. Pembahasan latihan

1. $\frac{2}{3}x^{3}/y^{1}$, $y\ne0$.
2. $\frac{3}{4}x^{5}/y^{1}$, $y\ne0$.
3. $\frac{4}{5}x^{7}/y^{1}$, $y\ne0$.
4. $\frac{5}{3}x^{6}/y^{1}$, $y\ne0$.
5. $\frac{1}{2}x^{4}y^{3}$, $y\ne0$.
6. $\frac{21}{10}x^{6}/y^{2}$, $y\ne0$.
7. $\frac{32}{9}x^{5}/y^{2}$, $y\ne0$.
8. $\frac{45}{16}x^{7}/y^{2}$, $y\ne0$.
9. $\frac{4}{5}x^{5}y^{2}$, $y\ne0$.
10. $\frac{11}{6}x^{4}y^{2}$, $y\ne0$.
11. $6x^{6}/y^{3}$, $y\ne0$.
12. $\frac{13}{3}x^{8}/y^{3}$, $y\ne0$.
13. $\frac{3}{2}x^{1}y^{3}$, $x,y\ne0$.
14. $\frac{4}{3}x^{1}y^{5}$, $x,y\ne0$.
15. $\frac{5}{4}x^{1}y^{7}$, $x,y\ne0$.
16. $\frac{3}{5}x^{4}y^{9}$, $x,y\ne0$.
17. $2y^{7}$, $x,y\ne0$.
18. $\frac{35}{6}y^{4}$, $x,y\ne0$.
19. $2x^{3}y^{6}$, $x,y\ne0$.
20. $\frac{9}{5}x^{3}y^{8}$, $x,y\ne0$.
21. $5\frac{y^{6}}{x^{1}}$, $x,y\ne0$.
22. $\frac{11}{6}x^{2}y^{8}$, $x,y\ne0$.
23. $6x^{2}y^{5}$, $x,y\ne0$.
24. $\frac{13}{3}x^{2}y^{7}$, $x,y\ne0$.
25. $\frac{x-10}{x-6}$, $x\ne6,-2$.
26. $\frac{x-11}{x-7}$, $x\ne7,-3$.
27. $\frac{x-12}{x-8}$, $x\ne8,-4$.
28. $\frac{x-10}{x-9}$, $x\ne9,-5$.
29. $\frac{x-11}{x-10}$, $x\ne10,-2$.
30. $\frac{x-12}{x-6}$, $x\ne6,-3$.
31. $\frac{x-10}{x-7}$, $x\ne7,-4$.
32. $\frac{x-11}{x-8}$, $x\ne8,-5$.
33. $\frac{x-12}{x-9}$, $x\ne9,-2$.
34. $\frac{x-10}{x-10}$, $x\ne10,-3$.
35. $\frac{x-11}{x-6}$, $x\ne6,-4$.
36. $\frac{x-12}{x-7}$, $x\ne7,-5$.
37. $\frac{x-11}{x+6}$, $x\ne2,-6,11$.
38. $\frac{x-12}{x+7}$, $x\ne3,-7,12$.
39. $\frac{x-13}{x+8}$, $x\ne4,-8,13$.
40. $\frac{x-14}{x+9}$, $x\ne5,-9,14$.
41. $\frac{x-15}{x+6}$, $x\ne6,-6,15$.
42. $\frac{x-11}{x+7}$, $x\ne2,-7,11$.
43. $\frac{x-12}{x+8}$, $x\ne3,-8,12$.
44. $\frac{x-13}{x+9}$, $x\ne4,-9,13$.
45. $\frac{x-14}{x+6}$, $x\ne5,-6,14$.
46. $\frac{x-15}{x+7}$, $x\ne6,-7,15$.
47. $\frac{x-11}{x+8}$, $x\ne2,-8,11$.
48. $\frac{x-12}{x+9}$, $x\ne3,-9,12$.
49. $(x+2)^{2}(x-6)^{1}$, $x\ne-2$.
50. $(x+3)^{2}(x-7)^{2}$, $x\ne-3$.
51. $(x+4)^{2}(x-8)^{3}$, $x\ne-4$.
52. $(x+5)^{2}(x-9)^{4}$, $x\ne-5$.
53. $(x+6)^{2}(x-6)^{1}$, $x\ne-6$.
54. $(x+2)^{2}(x-7)^{2}$, $x\ne-2$.
55. $(x+3)^{2}(x-8)^{3}$, $x\ne-3$.
56. $(x+4)^{2}(x-9)^{4}$, $x\ne-4$.
57. $(x+5)^{2}(x-6)^{1}$, $x\ne-5$.
58. $(x+6)^{2}(x-7)^{2}$, $x\ne-6$.
59. $(x-2)^{2}(x+6)^{1}$, $x\ne2,-6$.
60. $(x-3)^{2}(x+7)^{2}$, $x\ne3,-7$.
61. $(x-4)^{2}(x+8)^{3}$, $x\ne4,-8$.
62. $(x-5)^{2}(x+9)^{4}$, $x\ne5,-9$.
63. $(x-6)^{2}(x+6)^{1}$, $x\ne6,-6$.
64. $(x-2)^{2}(x+7)^{2}$, $x\ne2,-7$.
65. $(x-3)^{2}(x+8)^{3}$, $x\ne3,-8$.
66. $(x-4)^{2}(x+9)^{4}$, $x\ne4,-9$.
67. $(x-5)^{2}(x+6)^{1}$, $x\ne5,-6$.
68. $(x-6)^{2}(x+7)^{2}$, $x\ne6,-7$.
69. Faktor numerator $(x-2)(x+7)$ dan $(x-12)(x+3)$, denominator $(x-2)(x-12)$ dan $(x+7)(x+3)$. Semua tercoret, 1, $x\ne2,12,-7,-3$.
70. Faktor numerator $(x-3)(x+8)$ dan $(x-13)(x+4)$, denominator $(x-3)(x-13)$ dan $(x+8)(x+4)$. Semua tercoret, 1, $x\ne3,13,-8,-4$.
71. Faktor numerator $(x-4)(x+9)$ dan $(x-14)(x+5)$, denominator $(x-4)(x-14)$ dan $(x+9)(x+5)$. Semua tercoret, 1, $x\ne4,14,-9,-5$.
72. Faktor numerator $(x-5)(x+10)$ dan $(x-15)(x+3)$, denominator $(x-5)(x-15)$ dan $(x+10)(x+3)$. Semua tercoret, 1, $x\ne5,15,-10,-3$.
73. Faktor numerator $(x-2)(x+7)$ dan $(x-16)(x+4)$, denominator $(x-2)(x-16)$ dan $(x+7)(x+4)$. Semua tercoret, 1, $x\ne2,16,-7,-4$.
74. Faktor numerator $(x-3)(x+8)$ dan $(x-12)(x+5)$, denominator $(x-3)(x-12)$ dan $(x+8)(x+5)$. Semua tercoret, 1, $x\ne3,12,-8,-5$.
75. Faktor numerator $(x-4)(x+9)$ dan $(x-13)(x+3)$, denominator $(x-4)(x-13)$ dan $(x+9)(x+3)$. Semua tercoret, 1, $x\ne4,13,-9,-3$.
76. Faktor numerator $(x-5)(x+10)$ dan $(x-14)(x+4)$, denominator $(x-5)(x-14)$ dan $(x+10)(x+4)$. Semua tercoret, 1, $x\ne5,14,-10,-4$.
77. Faktor numerator $(x-2)(x+7)$ dan $(x-15)(x+5)$, denominator $(x-2)(x-15)$ dan $(x+7)(x+5)$. Semua tercoret, 1, $x\ne2,15,-7,-5$.
78. Faktor numerator $(x-3)(x+8)$ dan $(x-16)(x+3)$, denominator $(x-3)(x-16)$ dan $(x+8)(x+3)$. Semua tercoret, 1, $x\ne3,16,-8,-3$.
79. Faktor numerator $(x-4)(x+9)$ dan $(x-12)(x+4)$, denominator $(x-4)(x-12)$ dan $(x+9)(x+4)$. Semua tercoret, 1, $x\ne4,12,-9,-4$.
80. Faktor numerator $(x-5)(x+10)$ dan $(x-13)(x+5)$, denominator $(x-5)(x-13)$ dan $(x+10)(x+5)$. Semua tercoret, 1, $x\ne5,13,-10,-5$.
81. Balik pembagi, faktor yang sama habis; hasil 1, $x\ne2,12,-7,-3$.
82. Balik pembagi, faktor yang sama habis; hasil 1, $x\ne3,13,-8,-4$.
83. Balik pembagi, faktor yang sama habis; hasil 1, $x\ne4,14,-9,-5$.
84. Balik pembagi, faktor yang sama habis; hasil 1, $x\ne5,15,-10,-3$.
85. Balik pembagi, faktor yang sama habis; hasil 1, $x\ne2,16,-7,-4$.
86. Balik pembagi, faktor yang sama habis; hasil 1, $x\ne3,12,-8,-5$.
87. Balik pembagi, faktor yang sama habis; hasil 1, $x\ne4,13,-9,-3$.
88. Balik pembagi, faktor yang sama habis; hasil 1, $x\ne5,14,-10,-4$.
89. Balik pembagi, faktor yang sama habis; hasil 1, $x\ne2,15,-7,-5$.
90. Balik pembagi, faktor yang sama habis; hasil 1, $x\ne3,16,-8,-3$.
91. Balik pembagi, faktor yang sama habis; hasil 1, $x\ne4,12,-9,-4$.
92. Balik pembagi, faktor yang sama habis; hasil 1, $x\ne5,13,-10,-5$.
93. $\frac{x-15}{x+10}$, $x\ne6,-10,-2$.
94. $\frac{x-16}{x+11}$, $x\ne7,-11,-3$.
95. $\frac{x-17}{x+12}$, $x\ne8,-12,-4$.
96. $\frac{x-18}{x+13}$, $x\ne6,-13,-5$.
97. $\frac{x-15}{x+14}$, $x\ne7,-14,-2$.
98. $\frac{x-16}{x+10}$, $x\ne8,-10,-3$.
99. $\frac{x-17}{x+11}$, $x\ne6,-11,-4$.
100. $\frac{x-18}{x+12}$, $x\ne7,-12,-5$.
101. $3/10$ dan $3/2$.
102. $a^2/b^3$, $a,b\ne0$.
103. $b^5/c$, $a,b,c\ne0$.
104. $8abx^4$, $x\ne0$.
105. $5a^2b/3$, $a,b\ne0$.
106. $(2u^2+3)^2(u-5)^3$, domain semua real.
107. $(u-5v)^2(u+4v)$ dengan $u\ne5v,-4v$.
108. Faktor numerator $(4x-3)(x+1)$, denominator $(3x-2)(2x+1)$; hasil $(4x-3)(3x+1)/[(3x-2)(2x+1)]$, $x\ne2/3,-1/2,-1$.
109. $(3u+2)(2u+1)/[(2u+1)(u+2)] \cdot (u+4)/(3u+2)$; hasil $(u+4)/(u+2)$, domain $u\ne-1/2,-2,-4,-2/3$.
110. Faktor $x^2$ dan $2y(x-y)$ memberi $x^2$; hasil $x(x-y)/(1-y)$, $y\ne0,1,x\ne0,x\ne y$.
111. $\frac{a^2(a-b)}{5(2a-b)}$, $a\ne1/2,b\ne0,2a\ne b$.
112. $(u+5v)/(u+v)$, $u+v,u-2v,u-3v$ nonnol.
113. $6x^2y$, $x,y\ne0$.
114. $a^2b/6$, $a,b\ne0$.
115. $-5(x+3)/[6(x+2)]$, $x\ne7,-2$.
116. $\frac{u+8}{3(u+6)}$, $u\ne3,-8,2,-6$.
117. $(x^2-4)/(x+6)$, $x\ne-6,(3\pm\sqrt{17})/2$.
118. $-(t+1)/(t^2+2t+2)$, $t\ne-1,4$.
119. $1/(x-1)$, $x\ne-3,1,-7$.
120. $-a>0$.
121. Binomial, derajat total 2, koefisien 7 dan 2.
122. $16u^4-9u^2$.
123. $2x-6=x+5$.
124. $(x-6)/(x+6)$, $x\ne6,-6$.

## 8. Evaluasi penguasaan (25 soal)

Target 20/25 dengan semua denominator asal dan numerator pembagi nonnol tercatat. Setiap jawaban yang menghilangkan nilai terlarang harus diremediasi, meskipun bentuk akhir benar. Perhatikan butir 2,4,6,8,10,13,17–20 untuk domain kritis. Kerjakan tanpa kunci.

1. Hitung $\frac{6x^4}{7y^3}\cdot\frac{14y^5}{3x^2}$.
2. Hitung $\frac{12a^5}{7b^2}\div\frac{18a}{14b^3}$.
3. Hitung $\frac{x-8}{x+9}\cdot\frac{x+9}{x-5}$.
4. Hitung $\frac{x+6}{x-3}\div\frac{x+6}{x+4}$.
5. Hitung $4u^2\cdot5/(3u)$.
6. Hitung $6u^4\div\frac{9u^2}{4v}$.
7. Hitung $(x-8)^5\cdot\frac{(x+2)^3}{(x-8)^2}$.
8. Hitung $(x+6)^5\div\frac{(x+6)^2}{x-2}$.
9. Hitung $\frac{x^2+5x-14}{x^2-5x+6}\cdot\frac{x^2-2x-3}{x^2+8x+7}$.
10. Hitung $\frac{x^2-4}{x^2+5x+6}\div\frac{x^2-4x+4}{x^2+2x-3}$.
11. Hitung $\frac{-3x-12}{x^2+5x+4}\cdot\frac{x+1}{x-7}$.
12. Hitung $\frac{4x^2-9}{8x^2+2x-3}\cdot\frac{4x+3}{2x+3}$.
13. Hitung $\frac{5x^2+7x+2}{5x^2-3x-2}\div\frac{x+1}{x+8}$.
14. Hitung $\frac{x-4}{x+5}\cdot\frac{x+5}{x-2}\cdot\frac{x+4}{x-4}$.
15. Hitung $\frac{a+b}{a-2b}\cdot\frac{a-2b}{a+3b}$.
16. Hitung $\frac{-3a^3b^2}{4r}\div\frac{6a^2b}{-8r^2}$.
17. Hitung $\frac{4-x}{x^2+9}\div\frac{x-4}{x-6}$.
18. Hitung $\frac{x^2-2x-3}{x^2-2x-2}\cdot\frac{x^2-2x-2}{x+7}$.
19. Apakah $1/x\cdot x$ bernilai 1 pada x=0?
20. Apakah $(x+2)\div (x+2)$ bernilai 1 pada x=-2?
21. Kapan $|u|=-u$?
22. Klasifikasikan $4xy+7y^2+5$ dan derajatnya.
23. Hitung $x^2(5x+2)(5x-2)$.
24. Terjemahkan: tujuh kurang dari empat kali bilangan sama dengan sembilan lebih dari bilangan.
25. Reduksi $(x^2-16x+64)/(x^2-64)$.

## 9. Pembahasan evaluasi (buka sesudah selesai)

1. $4x^2y^2$, $x,y\ne0$.
2. $4a^4b/3$, $a,b\ne0$.
3. $(x-8)/(x-5)$, $x\ne-9,5$.
4. $(x+4)/(x-3)$, $x\ne-6,3,-4$.
5. $20u/3$, $u\ne0$.
6. $8u^2v/3$, $u,v\ne0$.
7. $(x-8)^3(x+2)^3$, $x\ne8$.
8. $(x+6)^3(x-2)$, $x\ne-6,2$.
9. Faktor $(x+7)(x-2)/[(x-2)(x-3)]\cdot (x-3)(x+1)/[(x+7)(x+1)]$, hasil 1, $x\ne2,3,-7,-1$.
10. $\frac{(x-2)(x+2)}{(x+2)(x+3)}\frac{(x+3)(x-1)}{(x-2)^2}=\frac{x-1}{x-2}$, $x\ne-2,-3,1,2$.
11. $-3/(x-7)$, $x\ne-4,-1,7$.
12. $(2x-3)(2x+3)/[(4x+3)(2x-1)]\cdot(4x+3)/(2x+3)=(2x-3)/(2x-1)$, $x\ne-3/4,1/2,-3/2$.
13. $(5x+2)(x+1)/[(5x+2)(x-1)]\cdot(x+8)/(x+1)=(x+8)/(x-1)$, $x\ne-2/5,1,-8,-1$.
14. $(x+4)/(x-2)$, $x\ne-5,2,4$.
15. $(a+b)/(a+3b)$, $a\ne2b,-3b$.
16. $abr$, $a,b,r\ne0$.
17. $-(x-6)/(x^2+9)$, $x\ne6,4$.
18. $(x^2-2x-3)/(x+7)$, $x\ne-7,1\pm\sqrt3$.
19. Tidak, faktor $1/x$ tidak terdefinisi di nol.
20. Tidak, pembagi nol.
21. Untuk $u\le0$.
22. Trinomial, derajat total 2; koefisien 4,7,5.
23. $25x^4-4x^2$.
24. $4x-7=x+9$.
25. $(x-8)/(x+8)$, $x\ne8,-8$.

## 10. Remediasi dan arah berikutnya

Untuk kesalahan produk, kembali §§1–2 dan tulis semua faktor. Untuk membalik pembagi yang salah atau lupa domain, ulangi §§3–4, cek denominator awal dan numerator pembagi. Untuk tanda/kuadrat faktor, Bab 3.2. Berikutnya 4.1 C, penyebut bersama minimum dan perluasan quotient yang sah.

Audit: 124 latihan,25 evaluasi,149 pembahasan;155 pemeriksaan identitas eksak,465 substitusi mentah pada input sah (menghitung setiap operand asli secara terpisah),105 himpunan larangan real eksak (denominator operand dan numerator pembagi), soal konsep/domain multipeubah dan review ditinjau.
