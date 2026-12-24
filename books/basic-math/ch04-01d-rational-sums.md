# Bab 4.1 D — Penjumlahan dan pengurangan ekspresi rasional

**Sumber akademik:** R2 Ellis–Burzynski (2009/PDF 2010), §8.6 hlm. 581–591 (PDF 589–599, sampai heading §8.7), jawaban hlm. 645–648. Visual hlm. 582,584,589 dan jawaban grafik 648 diperiksa untuk tanda dan susunan suku. Dasar definisi, domain, pencoretan, LCD dan perluasan di 4.1 A–C. Istilah numerator/denominator, operasi tambah/kurang dan distribusi mendapat kredit di 0.3, 1.1, 2.1 B, 3.1 dan 4.1 A–C. Penjelasan, contoh dan latihan ditulis ulang secara orisinal.

## 1. Mengapa denominator disamakan?

Jika kita memiliki tiga bagian seperlima dan satu bagian seperlima, jumlah adalah empat bagian seperlima, $3/5+1/5=4/5$. Bukan $4/10$. Denominator menyatakan ukuran unit tiap bagian, bukan banyak bagian yang akan dijumlahkan.

Secara aljabar, untuk $C\ne0$,

```math
\frac AC+\frac BC=AC^{-1}+BC^{-1}=(A+B)C^{-1}=\frac{A+B}{C}.
```

Untuk pengurangan, $A-B=A+(-B)$, maka $\frac AC-\frac BC=\frac{A-B}C$. Bukti berasal dari distribusi dan invers. Syarat $C\ne0$ selalu berlaku.

Pecahan denominator berbeda dapat langsung ditulis

```math
\frac AB\pm\frac CD=\frac{AD\pm BC}{BD}, \qquad B,D\ne0.
```

Ini sah karena perkalian pembilang/denominator dengan faktor nonnol. Jika denominator punya faktor bersama, $BD$ mungkin lebih besar dari yang dibutuhkan. LCD membantu menjaga algebra lebih pendek. Keduanya menghasilkan nilai sama pada domain awal; LCD bukan satu-satunya jalan.

**Algoritme umum:**
1. Tentukan domain irisan semua denominator awal.
2. Faktorkan denominator dan normalkan tanda (kelompok terbalik).
3. Tentukan LCD dengan pangkat maksimum tiap faktor.
4. Perluas tiap pecahan ke LCD (kalikan numerator dan denominator dengan faktor yang sama).
5. Gabungkan **seluruh** numerator, beri kurung pada numerator yang dikurangi.
6. Gabungkan suku sejenis; faktorkan hasil dan reduksi jika ada faktor bersama.
7. Pertahankan domain awal, termasuk titik yang tampak sah setelah faktor hilang.
8. Periksa lewat identitas cross-multiplication atau beberapa input sah. Contoh saja tidak membuktikan identitas umum.

## 2. Denominator sama, tanda dan suku panjang

```math
\frac{7x+5}{3x-2}+\frac{2x-4}{3x-2}
=\frac{9x+1}{3x-2},\quad x\ne2/3.
```

Pengurangan membutuhkan kurung:

```math
\frac{5u^2-3u+1}{u+4}-\frac{2u^2+6u-7}{u+4}
=\frac{5u^2-3u+1-(2u^2+6u-7)}{u+4}
=\frac{3u^2-9u+8}{u+4}.
```

Domain $u\ne-4$. Perhatikan konstanta $-(-7)=+7$; menjadi 8, bukan -6. Tanda minus beroperasi pada seluruh numerator kedua.

Denominator dapat sama walaupun penulisannya berbeda:

```math
\frac{2x^2+4x-1}{(x+3)(x-5)}
+\frac{x^2-2x+6}{x^2-2x-15}
-\frac{x^2+3x-4}{x^2-2x-15}.
```

Faktorkan denominator kedua/ketiga menjadi $(x+3)(x-5)$; numerator gabung $2x^2-x+9$. Hasil $\frac{2x^2-x+9}{(x+3)(x-5)}$, $x\ne-3,5$. Tidak perlu memperbesar denominator karena sebenarnya sama.

Contoh reduksi setelah penjumlahan:

```math
\frac{2x-6}{x-4}+\frac{x-6}{x-4}
=\frac{3x-12}{x-4}=3,\quad x\ne4.
```

Kedua numerator bisa bernilai 0 di titik berbeda, tidak relevan bagi domain. Jika numerator total 0, misal $(x+1)/(x-9)-(x+1)/(x-9)=0$, hasil nol tetap hanya pada $x\ne9$.

## 3. Denominator monomial berbeda dan tanda terbalik

```math
\frac{5}{6u^2}-\frac{3}{10u^4}
=\frac{25u^2-9}{30u^4},\quad u\ne0.
```

LCD 30u⁴; faktor 5u² dan 3. Jangan mencoret $u^2$ dari suku $25u^2-9$ karena ia tidak faktor seluruh numerator.

Pada $\frac{3x}{8a^3}+\frac{5x}{12a^2}$, KPK koefisien 24, LCD $24a^3$; numerator baru $9x+10ax$, jadi $x(9+10a)/(24a^3)$, $a\ne0$. Faktor $x$ tidak perlu dilarang karena hanya numerator.

Denominator terbalik tanda:

```math
\frac{4x+3}{6-x}-\frac{2x-7}{x-6}
=\frac{-4x-3-(2x-7)}{x-6}
=\frac{-6x+4}{x-6},\quad x\ne6.
```

Tanda awal quotient pertama berpindah ke seluruh numerator. Memilih denominator $6-x$ juga boleh, tetapi numerator akhir akan bertanda berlawanan; nilai sama.

## 4. Denominator linear berbeda, faktor berulang dan trinomial

```math
\frac{x+2}{x-5}+\frac{3x-1}{x+4}
=\frac{(x+2)(x+4)+(3x-1)(x-5)}{(x-5)(x+4)}.
```

Ekspansi numerator pertama $x^2+6x+8$; kedua $3x^2-16x+5$; total $4x^2-10x+13$. Domain $x\ne5,-4$.

Jika salah satu denominator adalah faktor denominator lain, gunakan yang lebih besar:

```math
\frac{2a+5}{(a+2)(a-7)}-\frac{3a-1}{a-7}
=\frac{2a+5-(3a-1)(a+2)}{(a+2)(a-7)}
=\frac{-3a^2-3a+7}{(a+2)(a-7)}.
```

LCD $(a+2)(a-7)$, denominator awal melarang $a=-2,7$. Perhitungannya tidak mengalikan denominator yang sama berulang.

Faktor bersama pada dua trinomial:

```math
\frac{2t}{t^2-8t+15}-\frac{t+1}{t^2+t-12}.
```

Denominator $(t-3)(t-5)$ dan $(t-3)(t+4)$. LCD $(t-3)(t-5)(t+4)$. Numerator

```math
2t(t+4)-(t+1)(t-5)
=2t^2+8t-(t^2-4t-5)=t^2+12t+5.
```

Domain $t\ne3,5,-4$.

Pangkat berulang:

```math
\frac6{(b+4)^2}-\frac2{(b-3)^2}
=\frac{6(b-3)^2-2(b+4)^2}{(b+4)^2(b-3)^2}
=\frac{4b^2-52b+22}{(b+4)^2(b-3)^2},
```

$b\ne-4,3$. Gunakan rumus kuadrat binomial, bukan hanya mengkuadratkan suku akhir.

## 5. Tiga pecahan dan denominator pangkat tinggi

Mulai dengan dua atau tiga pecahan sekaligus jika semua denominator dapat dijadikan LCD. Contoh:

```math
\frac{x+1}{(x-2)(x-5)}+\frac{2x}{(x-5)(x+3)}-\frac{3x-1}{(x+3)(x-2)}.
```

$L=(x-2)(x-5)(x+3)$. Numerator:

```math
(x+1)(x+3)+2x(x-2)-(3x-1)(x-5)
=16x-2.
```

Jadi $\frac{16x-2}{L}$, $x\ne2,5,-3$.

Untuk denominator tinggi, pecah terlebih dahulu:

```math
\frac4{3x^5-9x^4}-\frac2{6x^3+12x^2}
=\frac4{3x^4(x-3)}-\frac2{6x^2(x+2)}.
```

LCD $6x^4(x-3)(x+2)$. Numerator $8(x+2)-2x^2(x-3)=-2x^3+6x^2+8x+16$. Setelah faktor 2 dicoret, hasil $(-x^3+3x^2+4x+8)/[3x^4(x-3)(x+2)]$, domain $x\ne0,3,-2$.

Tiga denominator lebih rumit:

```math
\frac{x+3}{6x^3}+\frac{x-1}{3(x+2)(x-1)}-\frac{x+4}{4(x-1)^2}.
```

LCD $12x^3(x+2)(x-1)^2$. Numerator gabung

```math
2(x+3)(x+2)(x-1)^2+4x^3(x-1)^2-3x^3(x+2)(x+4).
```

Suku kedua muncul dari faktor $4x^3(x-1)$ dikalikan numerator $x-1$. Bentuk faktor ini sangat berguna untuk pemeriksaan; ekspansi bukan syarat nilai, tetapi jika ingin menyatakan bentuk polinomial hasil, ekspansi terkontrol demi koefisien. Domain $x\ne0,-2,1$. Memulai dengan reduksi pecahan kedua juga sah **jika** larangan $x=1$ tetap tercatat. Jangan menghapus titik domain karena LCD bentuk yang tereduksi berbeda.

## 6. Polinomial/konstanta bersama pecahan

Polinomial $P$ ialah $P/1$. Untuk $5+3/(u-2)$, ubah 5 menjadi $5(u-2)/(u-2)$, lalu hasil $(5u-7)/(u-2)$, $u\ne2$.

Untuk $3u-5-(u^2+2u+4)/(u+3)$,

```math
\frac{(3u-5)(u+3)-(u^2+2u+4)}{u+3}
=\frac{2u^2+2u-19}{u+3},\quad u\ne-3.
```

Kurung seluruh numerator pecahan yang dikurangkan, bukan hanya suku pertamanya.

Untuk pecahan lebih dulu: $\frac{5x+2}{x+4}-7=\frac{5x+2-7(x+4)}{x+4}=\frac{-2x-26}{x+4}$, domain $x\ne-4$. Urutan pengurangan jangan ditukar.

Jika denominator polinomial tingkat dua, LCD sama dengan denominator itu: $2t+\frac{3t^2+1}{t^2-4}=\frac{2t(t^2-4)+3t^2+1}{t^2-4}=\frac{2t^3+3t^2-8t+1}{t^2-4}$, $t\ne\pm2$. Untuk $x+3+\frac{x^2+1}{x-1}$, bentuk $[(x+3)(x-1)+x^2+1]/(x-1)=(2x^2+2x-2)/(x-1)$, $x\ne1$.

## 7. Lima review sumber, epistemologi dan koreksi editorial

- Pangkat: $(x^2y^3z^4)^3(x^4yz)^2=x^{14}y^{11}z^{14}$.
- Eksponen negatif: $(8a^{-2}b^4c^{-3})(a^{-3}b^{-6}c^5)=8c^2/(a^5b^2)$, $a,b,c\ne0$.
- Grafik $y=-3x+6$: intersep y=6 pada $(0,6)$, intersep x=2 pada $(2,0)$; titik-titik contoh $(1,3)$ dan $(3,-3)$. Gambar garis lurus melewati semua titik (sketsa; satu kolom = satu unit x, satu baris = tiga unit y):

~~~text
     y
  6  ●
  3  │    ●
  0  ┼────┼────●────┼── x
 -3  │         │    ●
     0    1    2    3
~~~

Tarik satu garis lurus melalui keempat titik, bukan menghubungkan sebagai tangga. Pembahasan geometri analitik lengkap berada pada 4.4.
- Produk: $\frac{x^2-6x+8}{x^2+7x+12}\cdot\frac{x^2+5x+6}{x^2-6x+8}=\frac{(x+2)(x+3)}{(x+3)(x+4)}=\frac{x+2}{x+4}$, domain $x\ne2,4,-3,-4$.
- Target numerator: $(x+4)/(x-3)=N/(x^2-5x+6)$, denominator target $(x-3)(x-2)$, maka $N=(x+4)(x-2)$ pada $x\ne3,2$.

Contoh 8.84 hlm. 582 menuliskan tanda konstanta berbeda pada satu langkah kurung numerator terakhir; gunakan tanda dari soal asli. Contoh 8.86 hlm. 584 mencetak denominator akhir $(b-3)(b-2)$ yang tidak konsisten dengan LCD $(b-3)(b+2)$; bentuk yang benar mempertahankan LCD.

Contoh 8.87 di halaman sama menyebut LCD tanpa koefisien 4, tetapi perhitungan integer memakainya; konvensi koefisien perlu jelas. Soal 8.390–392 diperiksa visual untuk cakupan denominator dan tanda. Seperti bab sebelumnya, setiap kesetaraan di sini berlaku pada domain irisan asal, bukan klaim bahwa ekspresi yang berbeda mempunyai domain sama secara otomatis.

## 8. Latihan bertingkat (128 soal)

### Tingkat I — Denominator sama dan tanda numerator

1. Hitung $\frac{3}{3x}-\frac{2}{3x}$.
2. Hitung $\frac{4}{4x}+\frac{3}{4x}$.
3. Hitung $\frac{5}{5x}-\frac{4}{5x}$.
4. Hitung $\frac{6}{6x}+\frac{5}{6x}$.
5. Hitung $\frac{7}{7x}-\frac{2}{7x}$.
6. Hitung $\frac{8}{3x}+\frac{3}{3x}$.
7. Hitung $\frac{9}{4x}-\frac{4}{4x}$.
8. Hitung $\frac{10}{5x}+\frac{5}{5x}$.
9. Hitung $\frac{11}{6x}-\frac{2}{6x}$.
10. Hitung $\frac{12}{7x}+\frac{3}{7x}$.
11. Hitung $\frac{13}{3x}-\frac{4}{3x}$.
12. Hitung $\frac{14}{4x}+\frac{5}{4x}$.
13. Hitung $\frac{15}{5x}-\frac{2}{5x}$.
14. Hitung $\frac{16}{6x}+\frac{3}{6x}$.
15. Hitung $\frac{2x+2}{x-6}-\frac{3x+1}{x-6}$.
16. Hitung $\frac{3x+3}{x-7}+\frac{4x+2}{x-7}$.
17. Hitung $\frac{4x+4}{x-8}-\frac{5x+3}{x-8}$.
18. Hitung $\frac{5x+5}{x-6}+\frac{6x+4}{x-6}$.
19. Hitung $\frac{6x+2}{x-7}-\frac{7x+1}{x-7}$.
20. Hitung $\frac{7x+3}{x-8}+\frac{3x+2}{x-8}$.
21. Hitung $\frac{8x+4}{x-6}-\frac{4x+3}{x-6}$.
22. Hitung $\frac{9x+5}{x-7}+\frac{5x+4}{x-7}$.
23. Hitung $\frac{10x+2}{x-8}-\frac{6x+1}{x-8}$.
24. Hitung $\frac{11x+3}{x-6}+\frac{7x+2}{x-6}$.
25. Hitung $\frac{12x+4}{x-7}-\frac{3x+3}{x-7}$.
26. Hitung $\frac{13x+5}{x-8}+\frac{4x+4}{x-8}$.
### Tingkat II — Denominator monomial dan linear

27. Hitung $\frac{3}{2x^{2}}-\frac{1}{3x^{2}}$.
28. Hitung $\frac{4}{3x^{3}}+\frac{2}{4x^{3}}$.
29. Hitung $\frac{5}{4x^{4}}-\frac{3}{5x^{4}}$.
30. Hitung $\frac{6}{5x^{2}}+\frac{4}{6x^{5}}$.
31. Hitung $\frac{7}{2x^{3}}-\frac{5}{7x^{2}}$.
32. Hitung $\frac{8}{3x^{4}}+\frac{1}{3x^{3}}$.
33. Hitung $\frac{9}{4x^{2}}-\frac{2}{4x^{4}}$.
34. Hitung $\frac{10}{5x^{3}}+\frac{3}{5x^{5}}$.
35. Hitung $\frac{11}{2x^{4}}-\frac{4}{6x^{2}}$.
36. Hitung $\frac{12}{3x^{2}}+\frac{5}{7x^{3}}$.
37. Hitung $\frac{13}{4x^{3}}-\frac{1}{3x^{4}}$.
38. Hitung $\frac{14}{5x^{4}}+\frac{2}{4x^{5}}$.
39. Hitung $\frac{3}{x-2}-\frac{2}{x+6}$.
40. Hitung $\frac{4}{x-3}+\frac{3}{x+7}$.
41. Hitung $\frac{5}{x-4}-\frac{4}{x+8}$.
42. Hitung $\frac{6}{x-5}+\frac{2}{x+9}$.
43. Hitung $\frac{7}{x-6}-\frac{3}{x+6}$.
44. Hitung $\frac{8}{x-2}+\frac{4}{x+7}$.
45. Hitung $\frac{9}{x-3}-\frac{2}{x+8}$.
46. Hitung $\frac{10}{x-4}+\frac{3}{x+9}$.
47. Hitung $\frac{11}{x-5}-\frac{4}{x+6}$.
48. Hitung $\frac{12}{x-6}+\frac{2}{x+7}$.
49. Hitung $\frac{13}{x-2}-\frac{3}{x+8}$.
50. Hitung $\frac{14}{x-3}+\frac{4}{x+9}$.
### Tingkat III — Faktor bersama dan pangkat berulang

51. Hitung $\frac{2x+1}{(x-2)(x+6)}-\frac{3x-2}{(x-2)(x-11)}$.
52. Hitung $\frac{3x+1}{(x-3)(x+7)}+\frac{4x-2}{(x-3)(x-12)}$.
53. Hitung $\frac{4x+1}{(x-4)(x+8)}-\frac{5x-2}{(x-4)(x-13)}$.
54. Hitung $\frac{5x+1}{(x-5)(x+9)}+\frac{3x-2}{(x-5)(x-14)}$.
55. Hitung $\frac{6x+1}{(x-2)(x+6)}-\frac{4x-2}{(x-2)(x-15)}$.
56. Hitung $\frac{7x+1}{(x-3)(x+7)}+\frac{5x-2}{(x-3)(x-11)}$.
57. Hitung $\frac{8x+1}{(x-4)(x+8)}-\frac{3x-2}{(x-4)(x-12)}$.
58. Hitung $\frac{9x+1}{(x-5)(x+9)}+\frac{4x-2}{(x-5)(x-13)}$.
59. Hitung $\frac{10x+1}{(x-2)(x+6)}-\frac{5x-2}{(x-2)(x-14)}$.
60. Hitung $\frac{11x+1}{(x-3)(x+7)}+\frac{3x-2}{(x-3)(x-15)}$.
61. Hitung $\frac{12x+1}{(x-4)(x+8)}-\frac{4x-2}{(x-4)(x-11)}$.
62. Hitung $\frac{13x+1}{(x-5)(x+9)}+\frac{5x-2}{(x-5)(x-12)}$.
63. Hitung $\frac{2}{(x+2)^2}-\frac{1}{(x-6)^2}$.
64. Hitung $\frac{3}{(x+3)^2}+\frac{2}{(x-7)^2}$.
65. Hitung $\frac{4}{(x+4)^2}-\frac{3}{(x-8)^2}$.
66. Hitung $\frac{5}{(x+5)^2}+\frac{4}{(x-6)^2}$.
67. Hitung $\frac{6}{(x+2)^2}-\frac{1}{(x-7)^2}$.
68. Hitung $\frac{7}{(x+3)^2}+\frac{2}{(x-8)^2}$.
69. Hitung $\frac{8}{(x+4)^2}-\frac{3}{(x-6)^2}$.
70. Hitung $\frac{9}{(x+5)^2}+\frac{4}{(x-7)^2}$.
71. Hitung $\frac{10}{(x+2)^2}-\frac{1}{(x-8)^2}$.
72. Hitung $\frac{11}{(x+3)^2}+\frac{2}{(x-6)^2}$.
73. Hitung $\frac{12}{(x+4)^2}-\frac{3}{(x-7)^2}$.
74. Hitung $\frac{13}{(x+5)^2}+\frac{4}{(x-8)^2}$.
### Tingkat IV — Tiga pecahan, polinomial dan beda tanda

75. Hitung $\frac{x+1}{(x-2)(x-6)}+\frac{2x}{(x-6)(x+10)}-\frac{x-3}{(x+10)(x-2)}$.
76. Hitung $\frac{x+1}{(x-3)(x-7)}+\frac{2x}{(x-7)(x+11)}-\frac{x-3}{(x+11)(x-3)}$.
77. Hitung $\frac{x+1}{(x-4)(x-8)}+\frac{2x}{(x-8)(x+12)}-\frac{x-3}{(x+12)(x-4)}$.
78. Hitung $\frac{x+1}{(x-5)(x-9)}+\frac{2x}{(x-9)(x+10)}-\frac{x-3}{(x+10)(x-5)}$.
79. Hitung $\frac{x+1}{(x-2)(x-10)}+\frac{2x}{(x-10)(x+11)}-\frac{x-3}{(x+11)(x-2)}$.
80. Hitung $\frac{x+1}{(x-3)(x-6)}+\frac{2x}{(x-6)(x+12)}-\frac{x-3}{(x+12)(x-3)}$.
81. Hitung $\frac{x+1}{(x-4)(x-7)}+\frac{2x}{(x-7)(x+10)}-\frac{x-3}{(x+10)(x-4)}$.
82. Hitung $\frac{x+1}{(x-5)(x-8)}+\frac{2x}{(x-8)(x+11)}-\frac{x-3}{(x+11)(x-5)}$.
83. Hitung $\frac{x+1}{(x-2)(x-9)}+\frac{2x}{(x-9)(x+12)}-\frac{x-3}{(x+12)(x-2)}$.
84. Hitung $\frac{x+1}{(x-3)(x-10)}+\frac{2x}{(x-10)(x+10)}-\frac{x-3}{(x+10)(x-3)}$.
85. Hitung $3x-2-\frac{x^2+3x-1}{x+2}$.
86. Hitung $4x-2+\frac{x^2+3x-1}{x+3}$.
87. Hitung $5x-2-\frac{x^2+3x-1}{x+4}$.
88. Hitung $6x-2+\frac{x^2+3x-1}{x+5}$.
89. Hitung $7x-2-\frac{x^2+3x-1}{x+6}$.
90. Hitung $8x-2+\frac{x^2+3x-1}{x+2}$.
91. Hitung $9x-2-\frac{x^2+3x-1}{x+3}$.
92. Hitung $10x-2+\frac{x^2+3x-1}{x+4}$.
93. Hitung $11x-2-\frac{x^2+3x-1}{x+5}$.
94. Hitung $12x-2+\frac{x^2+3x-1}{x+6}$.
95. Hitung $\frac{3x}{2-x}-\frac{2x}{x-2}$.
96. Hitung $\frac{4x}{3-x}+\frac{3x}{x-3}$.
97. Hitung $\frac{5x}{4-x}-\frac{4x}{x-4}$.
98. Hitung $\frac{6x}{5-x}+\frac{5x}{x-5}$.
99. Hitung $\frac{7x}{2-x}-\frac{6x}{x-2}$.
100. Hitung $\frac{8x}{3-x}+\frac{2x}{x-3}$.
101. Hitung $\frac{9x}{4-x}-\frac{3x}{x-4}$.
102. Hitung $\frac{10x}{5-x}+\frac{4x}{x-5}$.
103. Hitung $\frac{11x}{2-x}-\frac{5x}{x-2}$.
104. Hitung $\frac{12x}{3-x}+\frac{6x}{x-3}$.
### Latihan silang — Faktor tinggi, domain multipeubah, reduksi dan review

105. Hitung $3/8+5/12$.
106. Hitung $7/15-2/9$.
107. Hitung $\frac{5a}{3b}+\frac{4a}{3b}$.
108. Hitung $\frac{x+y}{x-y}-\frac{3x-2y}{x-y}$.
109. Hitung $\frac{x(x+3)}{x(5x+2)}+\frac{4x^2-3x+1}{5x^2+2x}$.
110. Hitung $\frac{2a^2+a-3}{(a+2)(a-4)}+\frac{5a^2-2a+7}{a^2-2a-8}-\frac{3a^2+4a-2}{a^2-2a-8}$.
111. Hitung $\frac{3x-6}{x-8}-\frac{2x+2}{x-8}$.
112. Hitung $\frac{2u+5}{(u-3)(u+4)}+\frac{u-2}{u+4}$.
113. Hitung $\frac{4x+1}{x^2-5x+6}-\frac2{x-3}$.
114. Hitung $\frac{x-4}{x^2+8x+15}+\frac{x+1}{x^2-2x-15}$.
115. Hitung $\frac3{2x^5-6x^4}+\frac{-4}{6x^3+12x^2}$.
116. Hitung $\frac{x+1}{6x^3}+\frac{x-2}{3x^2+3x-18}-\frac{x+3}{4(x-2)^2}$.
117. Hitung $\frac{2x}{x^2-4}-\frac{x+3}{6x^2-12x}-\frac{x-5}{9x^3}$.
118. Hitung $7-\frac{5}{x+3}$.
119. Hitung $\frac{3y+2}{y-6}-9$.
120. Hitung $2u^2+\frac{3u-5}{u^2-4}$.
121. Hitung $\frac{5x^3+2x^2+3}{x^2+7x+12}+4x$.
122. Hitung $3y-4-\frac{2y^2+5y-7}{y+3}$.
123. Hitung $\frac{2u+5}{4-u}-\frac{3u-1}{u-4}$.
124. Review $(a^3b^2c^4)^5(a^2bc)^3$.
125. Review $(5a^{-2}b^3c^{-4})(a^{-3}b^{-5}c^2)$.
126. Review: gambar $y=-2x+8$.
127. Review $\frac{x^2-25}{x^2+6x+5}\cdot\frac{x^2+4x+3}{x^2-25}$.
128. Review: $\frac{x+5}{x-6}=\frac{N}{x^2-8x+12}$.

## 9. Pembahasan latihan

1. Numerator 3-2=1; hasil $\frac{1}{3x}$ (reduksi koefisien jika mungkin), $x\ne0$.
2. Numerator 4+3=7; hasil $\frac{7}{4x}$ (reduksi koefisien jika mungkin), $x\ne0$.
3. Numerator 5-4=1; hasil $\frac{1}{5x}$ (reduksi koefisien jika mungkin), $x\ne0$.
4. Numerator 6+5=11; hasil $\frac{11}{6x}$ (reduksi koefisien jika mungkin), $x\ne0$.
5. Numerator 7-2=5; hasil $\frac{5}{7x}$ (reduksi koefisien jika mungkin), $x\ne0$.
6. Numerator 8+3=11; hasil $\frac{11}{3x}$ (reduksi koefisien jika mungkin), $x\ne0$.
7. Numerator 9-4=5; hasil $\frac{5}{4x}$ (reduksi koefisien jika mungkin), $x\ne0$.
8. Numerator 10+5=15; hasil $\frac{15}{5x}$ (reduksi koefisien jika mungkin), $x\ne0$. Faktor bersama $5$ dapat dibagi, bentuk rendah $\frac{3}{x}$ pada domain asal.
9. Numerator 11-2=9; hasil $\frac{9}{6x}$ (reduksi koefisien jika mungkin), $x\ne0$. Faktor bersama $3$ dapat dibagi, bentuk rendah $\frac{3}{2 x}$ pada domain asal.
10. Numerator 12+3=15; hasil $\frac{15}{7x}$ (reduksi koefisien jika mungkin), $x\ne0$.
11. Numerator 13-4=9; hasil $\frac{9}{3x}$ (reduksi koefisien jika mungkin), $x\ne0$. Faktor bersama $3$ dapat dibagi, bentuk rendah $\frac{3}{x}$ pada domain asal.
12. Numerator 14+5=19; hasil $\frac{19}{4x}$ (reduksi koefisien jika mungkin), $x\ne0$.
13. Numerator 15-2=13; hasil $\frac{13}{5x}$ (reduksi koefisien jika mungkin), $x\ne0$.
14. Numerator 16+3=19; hasil $\frac{19}{6x}$ (reduksi koefisien jika mungkin), $x\ne0$.
15. Gabungkan dengan kurung, hasil $\frac{-1x+1}{x-6}$, $x\ne6$.
16. Gabungkan dengan kurung, hasil $\frac{7x+5}{x-7}$, $x\ne7$.
17. Gabungkan dengan kurung, hasil $\frac{-1x+1}{x-8}$, $x\ne8$.
18. Gabungkan dengan kurung, hasil $\frac{11x+9}{x-6}$, $x\ne6$.
19. Gabungkan dengan kurung, hasil $\frac{-1x+1}{x-7}$, $x\ne7$.
20. Gabungkan dengan kurung, hasil $\frac{10x+5}{x-8}$, $x\ne8$.
21. Gabungkan dengan kurung, hasil $\frac{4x+1}{x-6}$, $x\ne6$.
22. Gabungkan dengan kurung, hasil $\frac{14x+9}{x-7}$, $x\ne7$.
23. Gabungkan dengan kurung, hasil $\frac{4x+1}{x-8}$, $x\ne8$.
24. Gabungkan dengan kurung, hasil $\frac{18x+5}{x-6}$, $x\ne6$.
25. Gabungkan dengan kurung, hasil $\frac{9x+1}{x-7}$, $x\ne7$.
26. Gabungkan dengan kurung, hasil $\frac{17x+9}{x-8}$, $x\ne8$.
27. LCD $6x^{2}$. Numerator $9x^{0}-2x^{0}$, denominator LCD; $x\ne0$. Reduksi bila ada faktor bersama.
28. LCD $12x^{3}$. Numerator $16x^{0}+6x^{0}$, denominator LCD; $x\ne0$. Reduksi bila ada faktor bersama. Faktor bersama $2$ dapat dibagi, bentuk rendah $\frac{11}{6 x^{3}}$ pada domain asal.
29. LCD $20x^{4}$. Numerator $25x^{0}-12x^{0}$, denominator LCD; $x\ne0$. Reduksi bila ada faktor bersama.
30. LCD $30x^{5}$. Numerator $36x^{3}+20x^{0}$, denominator LCD; $x\ne0$. Reduksi bila ada faktor bersama. Faktor bersama $2$ dapat dibagi, bentuk rendah $\frac{18 x^{3} + 10}{15 x^{5}}$ pada domain asal.
31. LCD $14x^{3}$. Numerator $49x^{0}-10x^{1}$, denominator LCD; $x\ne0$. Reduksi bila ada faktor bersama.
32. LCD $3x^{4}$. Numerator $8x^{0}+1x^{1}$, denominator LCD; $x\ne0$. Reduksi bila ada faktor bersama.
33. LCD $4x^{4}$. Numerator $9x^{2}-2x^{0}$, denominator LCD; $x\ne0$. Reduksi bila ada faktor bersama.
34. LCD $5x^{5}$. Numerator $10x^{2}+3x^{0}$, denominator LCD; $x\ne0$. Reduksi bila ada faktor bersama.
35. LCD $6x^{4}$. Numerator $33x^{0}-4x^{2}$, denominator LCD; $x\ne0$. Reduksi bila ada faktor bersama.
36. LCD $21x^{3}$. Numerator $84x^{1}+15x^{0}$, denominator LCD; $x\ne0$. Reduksi bila ada faktor bersama. Faktor bersama $3$ dapat dibagi, bentuk rendah $\frac{28 x + 5}{7 x^{3}}$ pada domain asal.
37. LCD $12x^{4}$. Numerator $39x^{1}-4x^{0}$, denominator LCD; $x\ne0$. Reduksi bila ada faktor bersama.
38. LCD $20x^{5}$. Numerator $56x^{1}+10x^{0}$, denominator LCD; $x\ne0$. Reduksi bila ada faktor bersama. Faktor bersama $2$ dapat dibagi, bentuk rendah $\frac{28 x + 5}{10 x^{5}}$ pada domain asal.
39. LCD $(x-2)(x+6)$, numerator 3$(x+6)-2(x-2)$; hasil $\frac{1x+22}{(x-2)(x+6)}$, $x\ne2,-6$.
40. LCD $(x-3)(x+7)$, numerator 4$(x+7)+3(x-3)$; hasil $\frac{7x+19}{(x-3)(x+7)}$, $x\ne3,-7$.
41. LCD $(x-4)(x+8)$, numerator 5$(x+8)-4(x-4)$; hasil $\frac{1x+56}{(x-4)(x+8)}$, $x\ne4,-8$.
42. LCD $(x-5)(x+9)$, numerator 6$(x+9)+2(x-5)$; hasil $\frac{8x+44}{(x-5)(x+9)}$, $x\ne5,-9$.
43. LCD $(x-6)(x+6)$, numerator 7$(x+6)-3(x-6)$; hasil $\frac{4x+60}{(x-6)(x+6)}$, $x\ne6,-6$.
44. LCD $(x-2)(x+7)$, numerator 8$(x+7)+4(x-2)$; hasil $\frac{12x+48}{(x-2)(x+7)}$, $x\ne2,-7$.
45. LCD $(x-3)(x+8)$, numerator 9$(x+8)-2(x-3)$; hasil $\frac{7x+78}{(x-3)(x+8)}$, $x\ne3,-8$.
46. LCD $(x-4)(x+9)$, numerator 10$(x+9)+3(x-4)$; hasil $\frac{13x+78}{(x-4)(x+9)}$, $x\ne4,-9$.
47. LCD $(x-5)(x+6)$, numerator 11$(x+6)-4(x-5)$; hasil $\frac{7x+86}{(x-5)(x+6)}$, $x\ne5,-6$.
48. LCD $(x-6)(x+7)$, numerator 12$(x+7)+2(x-6)$; hasil $\frac{14x+72}{(x-6)(x+7)}$, $x\ne6,-7$.
49. LCD $(x-2)(x+8)$, numerator 13$(x+8)-3(x-2)$; hasil $\frac{10x+110}{(x-2)(x+8)}$, $x\ne2,-8$.
50. LCD $(x-3)(x+9)$, numerator 14$(x+9)+4(x-3)$; hasil $\frac{18x+114}{(x-3)(x+9)}$, $x\ne3,-9$.
51. LCD $(x-2)(x+6)(x-11)$, numerator $(2x+1)(x-11)-(3x-2)(x+6)$. Domain $x\ne2,-6,11$; faktor numerator lalu reduksi jika memungkinkan.
52. LCD $(x-3)(x+7)(x-12)$, numerator $(3x+1)(x-12)+(4x-2)(x+7)$. Domain $x\ne3,-7,12$; faktor numerator lalu reduksi jika memungkinkan.
53. LCD $(x-4)(x+8)(x-13)$, numerator $(4x+1)(x-13)-(5x-2)(x+8)$. Domain $x\ne4,-8,13$; faktor numerator lalu reduksi jika memungkinkan.
54. LCD $(x-5)(x+9)(x-14)$, numerator $(5x+1)(x-14)+(3x-2)(x+9)$. Domain $x\ne5,-9,14$; faktor numerator lalu reduksi jika memungkinkan.
55. LCD $(x-2)(x+6)(x-15)$, numerator $(6x+1)(x-15)-(4x-2)(x+6)$. Domain $x\ne2,-6,15$; faktor numerator lalu reduksi jika memungkinkan.
56. LCD $(x-3)(x+7)(x-11)$, numerator $(7x+1)(x-11)+(5x-2)(x+7)$. Domain $x\ne3,-7,11$; faktor numerator lalu reduksi jika memungkinkan.
57. LCD $(x-4)(x+8)(x-12)$, numerator $(8x+1)(x-12)-(3x-2)(x+8)$. Domain $x\ne4,-8,12$; faktor numerator lalu reduksi jika memungkinkan.
58. LCD $(x-5)(x+9)(x-13)$, numerator $(9x+1)(x-13)+(4x-2)(x+9)$. Domain $x\ne5,-9,13$; faktor numerator lalu reduksi jika memungkinkan.
59. LCD $(x-2)(x+6)(x-14)$, numerator $(10x+1)(x-14)-(5x-2)(x+6)$. Domain $x\ne2,-6,14$; faktor numerator lalu reduksi jika memungkinkan.
60. LCD $(x-3)(x+7)(x-15)$, numerator $(11x+1)(x-15)+(3x-2)(x+7)$. Domain $x\ne3,-7,15$; faktor numerator lalu reduksi jika memungkinkan.
61. LCD $(x-4)(x+8)(x-11)$, numerator $(12x+1)(x-11)-(4x-2)(x+8)$. Domain $x\ne4,-8,11$; faktor numerator lalu reduksi jika memungkinkan.
62. LCD $(x-5)(x+9)(x-12)$, numerator $(13x+1)(x-12)+(5x-2)(x+9)$. Domain $x\ne5,-9,12$; faktor numerator lalu reduksi jika memungkinkan.
63. $\frac{2(x-6)^2-1(x+2)^2}{(x+2)^2(x-6)^2}$, $x\ne-2,6$.
64. $\frac{3(x-7)^2+2(x+3)^2}{(x+3)^2(x-7)^2}$, $x\ne-3,7$.
65. $\frac{4(x-8)^2-3(x+4)^2}{(x+4)^2(x-8)^2}$, $x\ne-4,8$.
66. $\frac{5(x-6)^2+4(x+5)^2}{(x+5)^2(x-6)^2}$, $x\ne-5,6$.
67. $\frac{6(x-7)^2-1(x+2)^2}{(x+2)^2(x-7)^2}$, $x\ne-2,7$.
68. $\frac{7(x-8)^2+2(x+3)^2}{(x+3)^2(x-8)^2}$, $x\ne-3,8$.
69. $\frac{8(x-6)^2-3(x+4)^2}{(x+4)^2(x-6)^2}$, $x\ne-4,6$.
70. $\frac{9(x-7)^2+4(x+5)^2}{(x+5)^2(x-7)^2}$, $x\ne-5,7$.
71. $\frac{10(x-8)^2-1(x+2)^2}{(x+2)^2(x-8)^2}$, $x\ne-2,8$.
72. $\frac{11(x-6)^2+2(x+3)^2}{(x+3)^2(x-6)^2}$, $x\ne-3,6$.
73. $\frac{12(x-7)^2-3(x+4)^2}{(x+4)^2(x-7)^2}$, $x\ne-4,7$.
74. $\frac{13(x-8)^2+4(x+5)^2}{(x+5)^2(x-8)^2}$, $x\ne-5,8$.
75. LCD $(x-2)(x-6)(x+10)$; numerator $(x+1)(x+10)+2x(x-2)-(x-3)(x-6)$, $x\ne2,6,-10$.
76. LCD $(x-3)(x-7)(x+11)$; numerator $(x+1)(x+11)+2x(x-3)-(x-3)(x-7)$, $x\ne3,7,-11$.
77. LCD $(x-4)(x-8)(x+12)$; numerator $(x+1)(x+12)+2x(x-4)-(x-3)(x-8)$, $x\ne4,8,-12$.
78. LCD $(x-5)(x-9)(x+10)$; numerator $(x+1)(x+10)+2x(x-5)-(x-3)(x-9)$, $x\ne5,9,-10$.
79. LCD $(x-2)(x-10)(x+11)$; numerator $(x+1)(x+11)+2x(x-2)-(x-3)(x-10)$, $x\ne2,10,-11$.
80. LCD $(x-3)(x-6)(x+12)$; numerator $(x+1)(x+12)+2x(x-3)-(x-3)(x-6)$, $x\ne3,6,-12$.
81. LCD $(x-4)(x-7)(x+10)$; numerator $(x+1)(x+10)+2x(x-4)-(x-3)(x-7)$, $x\ne4,7,-10$.
82. LCD $(x-5)(x-8)(x+11)$; numerator $(x+1)(x+11)+2x(x-5)-(x-3)(x-8)$, $x\ne5,8,-11$.
83. LCD $(x-2)(x-9)(x+12)$; numerator $(x+1)(x+12)+2x(x-2)-(x-3)(x-9)$, $x\ne2,9,-12$.
84. LCD $(x-3)(x-10)(x+10)$; numerator $(x+1)(x+10)+2x(x-3)-(x-3)(x-10)$, $x\ne3,10,-10$. Faktor bersama $x + 10$ dapat dibagi, bentuk rendah $\frac{2 x - 2}{x^{2} - 13 x + 30}$ pada domain asal.
85. $\frac{(3x-2)(x+2)-(x^2+3x-1)}{x+2}$, $x\ne-2$.
86. $\frac{(4x-2)(x+3)+(x^2+3x-1)}{x+3}$, $x\ne-3$.
87. $\frac{(5x-2)(x+4)-(x^2+3x-1)}{x+4}$, $x\ne-4$.
88. $\frac{(6x-2)(x+5)+(x^2+3x-1)}{x+5}$, $x\ne-5$.
89. $\frac{(7x-2)(x+6)-(x^2+3x-1)}{x+6}$, $x\ne-6$.
90. $\frac{(8x-2)(x+2)+(x^2+3x-1)}{x+2}$, $x\ne-2$.
91. $\frac{(9x-2)(x+3)-(x^2+3x-1)}{x+3}$, $x\ne-3$.
92. $\frac{(10x-2)(x+4)+(x^2+3x-1)}{x+4}$, $x\ne-4$.
93. $\frac{(11x-2)(x+5)-(x^2+3x-1)}{x+5}$, $x\ne-5$.
94. $\frac{(12x-2)(x+6)+(x^2+3x-1)}{x+6}$, $x\ne-6$.
95. Pindahkan minus dari denominator pertama, numerator $(-3-2)x=-5x$. Hasil $\frac{-5x}{x-2}$, $x\ne2$.
96. Pindahkan minus dari denominator pertama, numerator $(-4+3)x=-1x$. Hasil $\frac{-1x}{x-3}$, $x\ne3$.
97. Pindahkan minus dari denominator pertama, numerator $(-5-4)x=-9x$. Hasil $\frac{-9x}{x-4}$, $x\ne4$.
98. Pindahkan minus dari denominator pertama, numerator $(-6+5)x=-1x$. Hasil $\frac{-1x}{x-5}$, $x\ne5$.
99. Pindahkan minus dari denominator pertama, numerator $(-7-6)x=-13x$. Hasil $\frac{-13x}{x-2}$, $x\ne2$.
100. Pindahkan minus dari denominator pertama, numerator $(-8+2)x=-6x$. Hasil $\frac{-6x}{x-3}$, $x\ne3$.
101. Pindahkan minus dari denominator pertama, numerator $(-9-3)x=-12x$. Hasil $\frac{-12x}{x-4}$, $x\ne4$.
102. Pindahkan minus dari denominator pertama, numerator $(-10+4)x=-6x$. Hasil $\frac{-6x}{x-5}$, $x\ne5$.
103. Pindahkan minus dari denominator pertama, numerator $(-11-5)x=-16x$. Hasil $\frac{-16x}{x-2}$, $x\ne2$.
104. Pindahkan minus dari denominator pertama, numerator $(-12+6)x=-6x$. Hasil $\frac{-6x}{x-3}$, $x\ne3$.
105. $9/24+10/24=19/24$.
106. $21/45-10/45=11/45$.
107. $3a/b$, $b\ne0$.
108. $(-2x+3y)/(x-y)$, $x\ne y$.
109. $(5x^2+1)/(x(5x+2))$, $x\ne0,-2/5$.
110. $(4a^2-5a+6)/[(a+2)(a-4)]$, $a\ne-2,4$.
111. $\frac{x-8}{x-8}=1$, $x\ne8$.
112. $\frac{2u+5+(u-2)(u-3)}{(u-3)(u+4)}=(u^2-3u+11)/[(u-3)(u+4)]$, $u\ne3,-4$.
113. $(4x+1-2(x-2))/[(x-2)(x-3)]=(2x+5)/[(x-2)(x-3)]$, $x\ne2,3$.
114. LCD $(x+3)(x+5)(x-5)$; numerator $(x-4)(x-5)+(x+1)(x+3)=2x^2-3x+25$, $x\ne-3,-5,5$.
115. LCD $6x^4(x-3)(x+2)$, numerator $9(x+2)-4x^2(x-3)$; domain $x\ne0,3,-2$.
116. LCD $12x^3(x+3)(x-2)^2$; numerator $2(x+1)(x+3)(x-2)^2+4x^3(x-2)^2-3x^3(x+3)^2$, domain $x\ne0,-3,2$.
117. LCD $18x^3(x-2)(x+2)$, numerator $36x^4-3x^2(x+3)(x+2)-2(x-5)(x-2)(x+2)$, domain $x\ne0,\pm2$.
118. $(7x+16)/(x+3)$, $x\ne-3$.
119. $(-6y+56)/(y-6)$, $y\ne6$.
120. $(2u^4-8u^2+3u-5)/(u^2-4)$, $u\ne\pm2$.
121. $(9x^3+30x^2+48x+3)/[(x+3)(x+4)]$, $x\ne-3,-4$.
122. $(y^2-5)/(y+3)$, $y\ne-3$.
123. $(-5u-4)/(u-4)$, $u\ne4$.
124. $a^{21}b^{13}c^{23}$.
125. $5/(a^5b^2c^2)$, $a,b,c\ne0$.
126. Garis melalui $(0,8)$, $(4,0)$, $(2,4)$, kemiringan -2.
127. $(x+3)/(x+5)$, $x\ne5,-5,-1$.
128. $N=(x+5)(x-2)$, $x\ne6,2$.

## 10. Evaluasi penguasaan (25 soal)

Target minimal 20/25 dengan domain asal dan pengurangan seluruh numerator ditulis benar, termasuk butir 3–4, 9, 11–13, 18–20. Apabila domain atau tanda salah, remediasi walaupun hasil akhir tampak benar. Kerjakan tanpa kunci dahulu.

1. Hitung $5/9+1/9$.
2. Hitung $\frac{7b}{4c}-\frac{3b}{4c}$.
3. Hitung $\frac{x+7}{x-2}+\frac{x-11}{x-2}$.
4. Hitung $\frac{6u^2+2u-1}{u+4}-\frac{4u^2-3u+5}{u+4}$.
5. Hitung $\frac{3}{4x^2}+\frac{5}{6x^3}$.
6. Hitung $\frac{7u}{u+3}-\frac{2u}{u-5}$.
7. Hitung $\frac{x-3}{x+2}+\frac{x+7}{x-2}$.
8. Hitung $\frac{3a+2}{(a-3)(a+4)}-\frac{2a-5}{a+4}$.
9. Hitung $\frac{5u}{u^2-9u+20}+\frac{2}{u-4}$.
10. Hitung $\frac{3}{(x-2)^2}-\frac1{(x+3)^2}$.
11. Hitung $\frac{x+3}{(x-1)(x+5)}+\frac{2x}{(x+5)(x-2)}-\frac{x-2}{(x-2)(x-1)}$.
12. Hitung $\frac{x+1}{x^3+2x^2}+\frac3{x^2-x-6}$.
13. Hitung $\frac{5}{2x^4(x-3)}-\frac1{3x^2(x+4)}$.
14. Hitung $6+\frac{5}{x-7}$.
15. Hitung $3x-2-\frac{x^2+4x-1}{x+5}$.
16. Hitung $\frac{4y+3}{y+2}-8$.
17. Hitung $2u+\frac{u^2-3}{u^2+4}$.
18. Hitung $\frac{5x}{2-x}+\frac{7x}{x-2}$.
19. Hitung $\frac{x-4}{4-x}-\frac3{x-4}$.
20. Hitung $\frac{x+8}{x^2+8x+16}-\frac{x+8}{(x+4)^2}$.
21. Review $(u^3v^4)^2(u^2v)^3$.
22. Review $(3a^{-3}b^5)(a^2b^{-8})$.
23. Review grafik $y=-4x+8$.
24. Review $\frac{u^2-16}{u^2-4u}\cdot\frac{u}{u+4}$.
25. Review $\frac{t+4}{t-2}=N/(t^2-t-2)$.

## 11. Pembahasan evaluasi (buka sesudah selesai)

1. $2/3$.
2. $b/c$, $c\ne0$.
3. 2, $x\ne2$.
4. $(2u^2+5u-6)/(u+4)$, $u\ne-4$.
5. $(9x+10)/(12x^3)$, $x\ne0$.
6. $(5u^2-41u)/[(u+3)(u-5)]$, $u\ne-3,5$.
7. $(2x^2+4x+20)/[(x+2)(x-2)]$, $x\ne\pm2$.
8. $(-2a^2+14a-13)/[(a-3)(a+4)]$, $a\ne3,-4$.
9. $(7u-10)/[(u-4)(u-5)]$, $u\ne4,5$.
10. $(2x^2+22x+23)/[(x-2)^2(x+3)^2]$, $x\ne2,-3$.
11. Numerator $(x+3)(x-2)+2x(x-1)-(x-2)(x+5)=2x^2-4x+4$. Denominator $(x-1)(x+5)(x-2)$; $x\ne1,-5,2$.
12. LCD $x^2(x+2)(x-3)$, numerator $(x+1)(x-3)+3x^2=4x^2-2x-3$, $x\ne0,-2,3$.
13. Numerator $15(x+4)-2x^2(x-3)$, denominator $6x^4(x-3)(x+4)$; $x\ne0,3,-4$.
14. $(6x-37)/(x-7)$, $x\ne7$.
15. $(2x^2+9x-9)/(x+5)$, $x\ne-5$.
16. $(-4y-13)/(y+2)$, $y\ne-2$.
17. $(2u^3+u^2+8u-3)/(u^2+4)$, semua real.
18. $2x/(x-2)$, $x\ne2$.
19. $-1-3/(x-4)=(-x+1)/(x-4)$, $x\ne4$.
20. 0, $x\ne-4$.
21. $u^{12}v^{11}$.
22. $3/(ab^3)$, $a,b\ne0$.
23. Garis melalui $(0,8),(2,0),(1,4)$, kemiringan -4.
24. 1, $u\ne0,4,-4$.
25. $N=(t+4)(t+1)$, $t\ne2,-1$.

## 12. Remediasi dan arah berikutnya

Jika denominator dibagi/tambah secara salah, ulangi §1 dan Bab 0.3. Jika tanda minus tidak terdistribusi, §2–3. Untuk penyebut bersama/faktor berulang, §4–5 dan 4.1 C. Untuk polinomial dengan quotient, §6. Berikutnya 4.1 E: pecahan kompleks bertingkat, yakni numerator atau denominator yang memuat quotient lain.

Audit: 128 latihan,25 evaluasi,153 pembahasan;104 pemeriksaan identitas eksak dan 104 domain real,312 substitusi mentah pada input sah,30 cek tambahan formula manual dengan SymPy, serta tinjauan narasi, tanda, domain multipeubah dan review. Delapan bentuk dengan faktor bersama diberi bentuk rendah setelah audit FPB polinomial; domain asal tidak berubah.
