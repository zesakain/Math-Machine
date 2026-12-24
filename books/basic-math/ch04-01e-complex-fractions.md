# Bab 4.1 E — Pecahan rasional kompleks: dua metode dan domain berlapis

**Sumber akademik:** R2 Ellis–Burzynski (2009/PDF 2010), §8.9 hlm. 610–618 (PDF 618–626, sampai heading §8.10), jawaban hlm. 650–652. Visual hlm. 613,617 memastikan susunan quotient bertingkat, latihan dua metode dan model.

Istilah *complex* berasal dari Latin *complexus* (H37), berkaitan dengan bagian yang saling terjalin. Di sini *complex fraction* berarti pecahan bertingkat, **bukan bilangan kompleks** seperti yang akan dipelajari pada Bab 13.1. Konsep denominator, LCD dan invers dari 4.1 A–D dipakai kembali. Penjelasan dan soal baru.

## 1. Pecahan sederhana versus pecahan bertingkat

Pada $\frac{x+2}{x-5}$, numerator dan denominator polinomial. Pada

```math
\frac{1+\frac2x}{3-\frac1{x-2}},
```

numerator dan denominator berisi pecahan lagi. Garis pecahan terluar berarti membagi seluruh bagian atas oleh seluruh bagian bawah. Jika tidak memperhatikan panjang garis pecahan, kita bisa membaca struktur yang berbeda.

Ekspresi $\frac{a/b}{c/d}$ dibaca $(a/b)\div(c/d)$, tidak sama dengan $a/(bc/d)$ secara umum. Struktur kelompok menentukan operasi. Untuk pecahan bertingkat, syarat domain berasal dari semua simpul: setiap denominator kecil harus nonnol, lalu hasil denominator terluar juga harus nonnol. Jika ada pecahan di dalam pecahan lagi, cek dari lapisan paling dalam.

Contoh $\frac{2/x}{3/y}$ memerlukan $x\ne0,y\ne0$ serta $3/y\ne0$ (otomatis jika $y\ne0$). Hasil $2y/(3x)$; bentuk baru bisa menerima $y=0$ tetapi asal tidak. Contoh $\frac{x/4}{(x-3)/5}$ memerlukan $x\ne3$ karena quotient pembagi nol di 3; numerator nol pada $x=0$ sah.

**Domain berlapis** bukan istilah yang menambah aturan baru. Ia mengulang aturan quotient: setiap yang dibagi harus ada, setiap yang membagi harus ada dan nonnol. Ketika mengevaluasi ekspresi tingkat tiga, lakukan secara rekursif dari dalam ke luar.

## 2. Metode gabungkan–bagi (combine-divide)

1. Gabungkan semua suku di numerator menjadi satu quotient $P/Q$.
2. Gabungkan semua suku di denominator menjadi satu quotient $R/S$.
3. Bagi kedua quotient: $(P/Q)\div(R/S)=PS/(QR)$.
4. Faktorkan/reduksi dan pertahankan seluruh denominator asal serta pembagi $R/S$ nonnol.

Untuk $Q,S,R\ne0$, metode ini dibuktikan oleh invers quotient dan distribusi: setiap gabungan sah pada domain masing-masing, pembagian terakhir mengalikan $S/R$. Jika pembagi awal berupa jumlah pecahan, numerator $R$ setelah gabungan dapat memiliki beberapa akar nol. Mereka harus dilarang, walaupun akhirnya tercoret.

### Dua pecahan langsung

```math
\frac{21x^2/10}{14x^3/15}
=\frac{21x^2}{10}\cdot\frac{15}{14x^3}
=\frac9{4x},\quad x\ne0.
```

### Numerator dan denominator berupa jumlah

```math
\frac{1-\frac3x}{1-\frac9{x^2}}.
```

Domain awal $x\ne0$ dan $1-9/x^2\ne0$, yakni $x\ne\pm3$. Gabungkan:

```math
\frac{(x-3)/x}{(x^2-9)/x^2}=\frac{x-3}{x}\frac{x^2}{(x-3)(x+3)}=\frac{x}{x+3}.
```

Domain tetap $x\ne0,3,-3$. Nilai pecahan pada x=3 bukan 1/2 karena pembagi awal nol. Ini kasus klasik titik hilang karena pencoretan.

### Dua peubah

```math
\frac{1+\frac {2u}v}{2u-\frac{v^2}{2u}}
=\frac{(2u+v)/v}{(4u^2-v^2)/(2u)}
=\frac{2u}{v(2u-v)}.
```

Syarat $u,v\ne0$ serta $4u^2-v^2\ne0$, yaitu $2u\ne v$ dan $2u\ne-v$. Pembatalan faktor $2u+v$ tidak membolehkan $2u=-v$.

### Tiga suku di setiap sisi

```math
\frac{3-\frac{17}{t}-\frac6{t^2}}
     {3+\frac5t+\frac2{t^2}}.
```

Gabungkan numerator $(3t^2-17t-6)/t^2=(3t+1)(t-6)/t^2$. Denominator $(3t^2+5t+2)/t^2=(3t+2)(t+1)/t^2$. Bagi dan hasil $\frac{(3t+1)(t-6)}{(3t+2)(t+1)}$, $t\ne0,-2/3,-1$. Tidak setiap contoh perlu pencoretan selain $t^2$. Jika denominator polinomial tidak punya pasangan integer, cari akar real atau laporkan larangan sebagai persamaan denominator nonnol; jangan menganggap tidak ada akar tanpa bukti.

## 3. Metode LCD–kali–reduksi

Metode kedua memilih satu LCD $L$ untuk semua denominator kecil dari numerator **dan** denominator utama. Kalikan numerator utama dan denominator utama dengan $L$:

```math
\frac{U}{V}\cdot\frac LL=\frac{LU}{LV}
```

pada domain $V,L\ne0$. Karena $L$ merupakan kelipatan denominator kecil, tiap quotient di dalam $LU$ dan $LV$ berubah menjadi polinomial. Distribusikan $L$ ke setiap suku, jangan hanya yang pertama. Reduksi hasil dengan faktor bersama dan pertahankan domain awal.

Untuk contoh $1-3/x$ dibagi $1-9/x^2$ tadi, $L=x^2$. Jadi

```math
\frac{x^2-3x}{x^2-9}=\frac{x(x-3)}{(x-3)(x+3)}=\frac{x}{x+3}
```

pada domain sama $x\ne0,\pm3$.

Dua metode memberi hasil nilai identik sebab keduanya transformasi ekuivalen yang dibuktikan. Pilih berdasarkan panjang perhitungan. Gabungkan–bagi berguna jika kedua bagian sudah satu pecahan; LCD–kali berguna jika banyak suku kecil dengan denominator berbeda.

### Contoh perbandingan kedua metode

```math
E=\frac{2+\frac3u-\frac5{u^2}}{1+\frac4u+\frac3{u^2}}.
```

Metode gabungkan–bagi: numerator $(2u^2+3u-5)/u^2$, denominator $(u^2+4u+3)/u^2$. Jadi $E=(2u^2+3u-5)/(u^2+4u+3)$.
Metode LCD–kali: $L=u^2$, langsung numerator $2u^2+3u-5$ dan denominator $u^2+4u+3$. Faktor $(2u+5)(u-1)$ dan $(u+1)(u+3)$. Hasil $\frac{(2u+5)(u-1)}{(u+1)(u+3)}$ pada $u\ne0,-1,-3$.

## 4. Pecahan bertingkat, invers dan faktor yang tampak sama

Untuk $\frac{3+\frac2x}{\frac{3x+2}{x^2}}$, denominator gabung bukan nol jika $x\ne0,-2/3$. Numerator $(3x+2)/x$ dan denominator $(3x+2)/x^2$ sehingga hasil x; domain tetap $x\ne0,-2/3$.

Untuk $\frac{\frac2{x+4}-\frac2{x-4}}{\frac2{x+4}+\frac2{x-4}}$, gunakan LCD $(x+4)(x-4)$. Numerator $2(x-4)-2(x+4)=-16$; denominator $2(x-4)+2(x+4)=4x$. Hasil $-4/x$, $x\ne-4,4,0$. Akar sebuah jumlah pembagi ($x=0$) bukan berasal dari denominator kecil semata.

Dengan denominator terluar mengandung quotient yang juga berselisih:

```math
R=4-\frac{3}{1-\frac1{m+2}}.
```

Mula-mula $m\ne-2$. Denominator quotient di tengah $1-1/(m+2)=(m+1)/(m+2)$ harus nonnol, jadi $m\ne-1$. Sederhanakan dari dalam: $R=4-3(m+2)/(m+1)=(m-2)/(m+1)$ pada $m\ne-2,-1$. Bukan semua operasi harus dibawa ke satu LCD global bila struktur bersarang; sederhanakan lapisan secara berurutan, teruskan daftar syarat.

Contoh tingkat tiga:

```math
\frac{x-\frac2{1-\frac2x}}{x+\frac2{1+\frac2x}}.
```

Pertama $x\ne0$. Denominator di dalam $1-2/x$ dan $1+2/x$ harus nonnol, jadi $x\ne2,-2$. Lalu bagian atas $x-2x/(x-2)=x(x-4)/(x-2)$. Bagian bawah $x+2x/(x+2)=x(x+4)/(x+2)$, sehingga $x\ne-4$ juga. Bagi:

```math
\frac{(x-4)(x+2)}{(x-2)(x+4)},\qquad x\ne0,2,-2,-4.
```

Hanya domain penuh yang menjamin formula hasil terhubung ke ekspresi asli.

## 5. Dua model sumber: listrik dan relativitas

Untuk dua resistor ideal pasif dengan resistansi $R_1,R_2>0$ ohm dalam paralel, model rangkaian memberi

```math
R=\frac1{\frac1{R_1}+\frac1{R_2}}
=\frac{R_1R_2}{R_1+R_2}.
```

Pembuktian aljabar: LCD $R_1R_2$, penyebut $(R_1+R_2)/(R_1R_2)$ positif, sehingga dapat dibalik. Contoh $R_1=9\Omega,R_2=18\Omega$ memberi $R=162/27=6\Omega$, lebih kecil dari kedua resistor seperti yang dapat dicek dari model. Ini latihan model ideal, bukan petunjuk membuat perangkat listrik.

Untuk komposisi kecepatan satu dimensi relativitas khusus, dengan $c>0$ kelajuan cahaya,

```math
v=\frac{v_1+v_2}{1+v_1v_2/c^2}
=\frac{c^2(v_1+v_2)}{c^2+v_1v_2}.
```

Model untuk pasangan kecepatan kolinear subluminal $|v_1|,|v_2|<c$; denominator positif karena $|v_1v_2|<c^2$. Untuk $v_1=c/3,v_2=c/4$ hasil $v=(7/12)c/(1+1/12)=7c/13<c$. Jika kedua kecepatan jauh lebih kecil dari $c$, suku $v_1v_2/c^2$ sangat kecil dan penjumlahan biasa menjadi pendekatan sangat baik. Formulanya tidak hanya berlaku “dekat kelajuan cahaya”; relativitas khusus berlaku juga pada kecepatan rendah, di mana perbedaannya kecil. Gunakan satuan yang konsisten.

## 6. Lima review dan audit editorial

- Nilai mutlak menjawab “seberapa jauh dari nol”, bukan arah.
- $(4x+3)^2=16x^2+24x+9$.
- $u^4-v^4=(u-v)(u+v)(u^2+v^2)$.
- Persamaan $\frac4{x-2}-\frac3{x+5}=0$ dengan $x\ne2,-5$: perkalian silang $4(x+5)=3(x-2)$, sehingga $x=-26$; substitusi $4/(-28)=3/(-21)=-1/7$. Metode persamaan rasional lengkap di 4.2.
- Dua pipa mengisi satu tangki masing-masing 12 dan 8 menit. Dengan laju ideal tetap, total $1/12+1/8=5/24$ tangki per menit; waktu satu tangki $24/5$ menit. Asumsi laju independen, tanpa kebocoran. Model lengkap menyusul 4.2.

Contoh 8.111 hlm. 613 mencetak denominator intermediate $2m^2+3m-1$ meskipun gabungan denominator sesungguhnya $2m^2+3m+1$; langkah selanjutnya dan hasil memakai tanda plus benar. Kunci 8.539–548 meminta dua metode pada contoh yang sama; paket ini memberi pasangan latihan yang harus diselesaikan dua kali, bukan menganggap satu metode cukup.

Hlm. 617 §8.9 pada model relativitas mengatakan hanya berlaku dekat kelajuan cahaya; di sini diperjelas bahwa hukum relativistik juga berlaku di bawahnya, dengan penjumlahan klasik sebagai aproksimasi. Setiap denominator kecil dan utama diperiksa; hasil sederhana tetap merujuk domain asli.

## 7. Latihan bertingkat (90 soal)

### Tingkat I — Dua metode pada soal yang sama

1. Sederhanakan $\frac{4x^{1}/3}{2x^{2}/3}$. Gunakan gabungkan–bagi dan LCD–kali, bandingkan.
2. Sederhanakan $\frac{5x^{2}/4}{3x^{3}/4}$. Gunakan gabungkan–bagi dan LCD–kali, bandingkan.
3. Sederhanakan $\frac{6x^{3}/5}{4x^{4}/5}$. Gunakan gabungkan–bagi dan LCD–kali, bandingkan.
4. Sederhanakan $\frac{7x^{4}/6}{2x^{5}/6}$. Gunakan gabungkan–bagi dan LCD–kali, bandingkan.
5. Sederhanakan $\frac{8x^{1}/3}{3x^{2}/7}$. Gunakan gabungkan–bagi dan LCD–kali, bandingkan.
6. Sederhanakan $\frac{9x^{2}/4}{4x^{3}/3}$. Gunakan gabungkan–bagi dan LCD–kali, bandingkan.
7. Sederhanakan $\frac{10x^{3}/5}{2x^{4}/4}$. Gunakan gabungkan–bagi dan LCD–kali, bandingkan.
8. Sederhanakan $\frac{11x^{4}/6}{3x^{5}/5}$. Gunakan gabungkan–bagi dan LCD–kali, bandingkan.
9. Sederhanakan $\frac{12x^{1}/3}{4x^{2}/6}$. Gunakan gabungkan–bagi dan LCD–kali, bandingkan.
10. Sederhanakan $\frac{13x^{2}/4}{2x^{3}/7}$. Gunakan gabungkan–bagi dan LCD–kali, bandingkan.
11. Sederhanakan $\frac{1-2/x}{1-4/x^2}$. Tuliskan kedua metode.
12. Sederhanakan $\frac{1-3/x}{1-9/x^2}$. Tuliskan kedua metode.
13. Sederhanakan $\frac{1-4/x}{1-16/x^2}$. Tuliskan kedua metode.
14. Sederhanakan $\frac{1-5/x}{1-25/x^2}$. Tuliskan kedua metode.
15. Sederhanakan $\frac{1-6/x}{1-36/x^2}$. Tuliskan kedua metode.
16. Sederhanakan $\frac{1-2/x}{1-4/x^2}$. Tuliskan kedua metode.
17. Sederhanakan $\frac{1-3/x}{1-9/x^2}$. Tuliskan kedua metode.
18. Sederhanakan $\frac{1-4/x}{1-16/x^2}$. Tuliskan kedua metode.
19. Sederhanakan $\frac{1-5/x}{1-25/x^2}$. Tuliskan kedua metode.
20. Sederhanakan $\frac{1-6/x}{1-36/x^2}$. Tuliskan kedua metode.
21. Sederhanakan $\frac{1-2/x}{1-4/x^2}$. Tuliskan kedua metode.
22. Sederhanakan $\frac{1-3/x}{1-9/x^2}$. Tuliskan kedua metode.
### Tingkat II — Denominator kecil seragam atau berbeda

23. Sederhanakan $\frac{2+2/x}{2-2/x}$.
24. Sederhanakan $\frac{3+3/x}{3-3/x}$.
25. Sederhanakan $\frac{4+4/x}{4-4/x}$.
26. Sederhanakan $\frac{5+5/x}{5-5/x}$.
27. Sederhanakan $\frac{2+6/x}{2-6/x}$.
28. Sederhanakan $\frac{3+2/x}{3-2/x}$.
29. Sederhanakan $\frac{4+3/x}{4-3/x}$.
30. Sederhanakan $\frac{5+4/x}{5-4/x}$.
31. Sederhanakan $\frac{2+5/x}{2-5/x}$.
32. Sederhanakan $\frac{3+6/x}{3-6/x}$.
33. Sederhanakan $\frac{1+2/(x-1)}{1-2/(x-1)}$.
34. Sederhanakan $\frac{1+3/(x-2)}{1-3/(x-2)}$.
35. Sederhanakan $\frac{1+4/(x-3)}{1-4/(x-3)}$.
36. Sederhanakan $\frac{1+5/(x-4)}{1-5/(x-4)}$.
37. Sederhanakan $\frac{1+6/(x-1)}{1-6/(x-1)}$.
38. Sederhanakan $\frac{1+2/(x-2)}{1-2/(x-2)}$.
39. Sederhanakan $\frac{1+3/(x-3)}{1-3/(x-3)}$.
40. Sederhanakan $\frac{1+4/(x-4)}{1-4/(x-4)}$.
41. Sederhanakan $\frac{1+5/(x-1)}{1-5/(x-1)}$.
42. Sederhanakan $\frac{1+6/(x-2)}{1-6/(x-2)}$.
### Tingkat III — Jumlah dua quotient, faktor dan kuadrat

43. Sederhanakan $\frac{{2}/{(x+3)}-{2}/{(x-3)}}{{2}/{(x+3)}+{2}/{(x-3)}}$.
44. Sederhanakan $\frac{{3}/{(x+4)}-{3}/{(x-4)}}{{3}/{(x+4)}+{3}/{(x-4)}}$.
45. Sederhanakan $\frac{{4}/{(x+5)}-{4}/{(x-5)}}{{4}/{(x+5)}+{4}/{(x-5)}}$.
46. Sederhanakan $\frac{{5}/{(x+6)}-{5}/{(x-6)}}{{5}/{(x+6)}+{5}/{(x-6)}}$.
47. Sederhanakan $\frac{{2}/{(x+7)}-{2}/{(x-7)}}{{2}/{(x+7)}+{2}/{(x-7)}}$.
48. Sederhanakan $\frac{{3}/{(x+3)}-{3}/{(x-3)}}{{3}/{(x+3)}+{3}/{(x-3)}}$.
49. Sederhanakan $\frac{{4}/{(x+4)}-{4}/{(x-4)}}{{4}/{(x+4)}+{4}/{(x-4)}}$.
50. Sederhanakan $\frac{{5}/{(x+5)}-{5}/{(x-5)}}{{5}/{(x+5)}+{5}/{(x-5)}}$.
51. Sederhanakan $\frac{{2}/{(x+6)}-{2}/{(x-6)}}{{2}/{(x+6)}+{2}/{(x-6)}}$.
52. Sederhanakan $\frac{{3}/{(x+7)}-{3}/{(x-7)}}{{3}/{(x+7)}+{3}/{(x-7)}}$.
53. Sederhanakan $\frac{1-3/x-10/x^2}{1+7/x+10/x^2}$.
54. Sederhanakan $\frac{1-3/x-18/x^2}{1+9/x+18/x^2}$.
55. Sederhanakan $\frac{1-3/x-28/x^2}{1+11/x+28/x^2}$.
56. Sederhanakan $\frac{1-3/x-40/x^2}{1+13/x+40/x^2}$.
57. Sederhanakan $\frac{1-7/x-18/x^2}{1+11/x+18/x^2}$.
58. Sederhanakan $\frac{1-2/x-15/x^2}{1+8/x+15/x^2}$.
59. Sederhanakan $\frac{1-2/x-24/x^2}{1+10/x+24/x^2}$.
60. Sederhanakan $\frac{1-2/x-35/x^2}{1+12/x+35/x^2}$.
61. Sederhanakan $\frac{1-6/x-16/x^2}{1+10/x+16/x^2}$.
62. Sederhanakan $\frac{1-6/x-27/x^2}{1+12/x+27/x^2}$.
### Tingkat IV — Multipeubah, bertingkat, model dan review

63. Sederhanakan $(1+1/6)/(1-1/6)$.
64. Sederhanakan $(1-2/7)/(1+2/7)$.
65. Sederhanakan $\frac{a+2/x}{a-2/x}$.
66. Sederhanakan $\frac{2a/b+3c/b}{2a/b-3c/b}$.
67. Sederhanakan $\frac{1+3u/v}{3u-v^2/(3u)}$.
68. Sederhanakan $\frac{4+3/x}{(4x+3)/x^2}$.
69. Sederhanakan $\frac{1+u/(u+v)}{1-u/(u+v)}$.
70. Sederhanakan $\frac{3+7/(x+2)}{3-7/(x+2)}$.
71. Sederhanakan $\frac{9-4/x^2}{3+2/x}$.
72. Sederhanakan $\frac{x-4/x}{(x+2)/x}$.
73. Sederhanakan $\frac{u/(u+3)-1}{(u+3)/4}$.
74. Sederhanakan $\frac{3xy/(3x-y)-y}{(3x-y)/4}$.
75. Sederhanakan $\frac{1/(u+2v)-1/(u-2v)}{1/(u+2v)+1/(u-2v)}$.
76. Sederhanakan $\frac{2x+1}{x+3}$ dibagi $2/(x-3)^2$.
77. Sederhanakan $\frac{4/u^2-9/v^2}{2/u+3/v}$.
78. Sederhanakan $\frac{4n/m-3-m/n}{4n/m+5+m/n}$.
79. Sederhanakan $\frac{x-6/(4x-2)}{1-(3x-4)/(4x-2)}$.
80. Sederhanakan $\frac{v/(u+v)-u/(u-v)}{u/(u+v)+v/(u-v)}$.
81. Sederhanakan $5-\frac4{1-\frac1{x+3}}$.
82. Sederhanakan $\frac{x-\frac3{1-3/x}}{x+\frac3{1+3/x}}$.
83. Model dua resistor positif paralel $R=1/(1/R_1+1/R_2)$. Tulis pecahan sederhana dan hitung untuk $R_1=12,R_2=24$ ohm.
84. Model komposisi kecepatan $v=(v_1+v_2)/(1+v_1v_2/c^2)$. Sederhanakan dan hitung jika $v_1=c/2,v_2=c/5$.
85. Review: apa yang dinyatakan oleh nilai mutlak?
86. Review: kembangkan $(5x-3)^2$.
87. Review: faktorkan $t^4-s^4$.
88. Review: selesaikan $5/(x-2)-2/(x+4)=0$.
89. Review: dua pipa ideal mengisi tangki dalam 15 dan 10 menit; waktu bersama?
90. Sederhanakan $\frac{3+1/(x-4)}{2/x+1/5}$.

## 8. Pembahasan latihan

1. Gabung sudah selesai: balik pembagi, hasil $\frac{2}{x}$. Penyebut bersama kecil 9 (bukan harus minimum), bagian atas 12x^{1}, bawah 6x^{2}. Keduanya hasil sama, $x\ne0$.
2. Gabung sudah selesai: balik pembagi, hasil $\frac{\frac{5}{3}}{x}$. Penyebut bersama kecil 16 (bukan harus minimum), bagian atas 20x^{2}, bawah 12x^{3}. Keduanya hasil sama, $x\ne0$.
3. Gabung sudah selesai: balik pembagi, hasil $\frac{\frac{3}{2}}{x}$. Penyebut bersama kecil 25 (bukan harus minimum), bagian atas 30x^{3}, bawah 20x^{4}. Keduanya hasil sama, $x\ne0$.
4. Gabung sudah selesai: balik pembagi, hasil $\frac{\frac{7}{2}}{x}$. Penyebut bersama kecil 36 (bukan harus minimum), bagian atas 42x^{4}, bawah 12x^{5}. Keduanya hasil sama, $x\ne0$.
5. Gabung sudah selesai: balik pembagi, hasil $\frac{\frac{56}{9}}{x}$. Penyebut bersama kecil 21 (bukan harus minimum), bagian atas 56x^{1}, bawah 9x^{2}. Keduanya hasil sama, $x\ne0$.
6. Gabung sudah selesai: balik pembagi, hasil $\frac{\frac{27}{16}}{x}$. Penyebut bersama kecil 12 (bukan harus minimum), bagian atas 27x^{2}, bawah 16x^{3}. Keduanya hasil sama, $x\ne0$.
7. Gabung sudah selesai: balik pembagi, hasil $\frac{4}{x}$. Penyebut bersama kecil 20 (bukan harus minimum), bagian atas 40x^{3}, bawah 10x^{4}. Keduanya hasil sama, $x\ne0$.
8. Gabung sudah selesai: balik pembagi, hasil $\frac{\frac{55}{18}}{x}$. Penyebut bersama kecil 30 (bukan harus minimum), bagian atas 55x^{4}, bawah 18x^{5}. Keduanya hasil sama, $x\ne0$.
9. Gabung sudah selesai: balik pembagi, hasil $\frac{6}{x}$. Penyebut bersama kecil 18 (bukan harus minimum), bagian atas 72x^{1}, bawah 12x^{2}. Keduanya hasil sama, $x\ne0$.
10. Gabung sudah selesai: balik pembagi, hasil $\frac{\frac{91}{8}}{x}$. Penyebut bersama kecil 28 (bukan harus minimum), bagian atas 91x^{2}, bawah 8x^{3}. Keduanya hasil sama, $x\ne0$.
11. Gabung: $(x-2)/x$ dibagi $(x-2)(x+2)/x^2$. LCD $x^2$: bagian atas $x(x-2)$, bawah $(x-2)(x+2)$. Keduanya memberi $x/(x+2)$, $x\ne0,\pm2$.
12. Gabung: $(x-3)/x$ dibagi $(x-3)(x+3)/x^2$. LCD $x^2$: bagian atas $x(x-3)$, bawah $(x-3)(x+3)$. Keduanya memberi $x/(x+3)$, $x\ne0,\pm3$.
13. Gabung: $(x-4)/x$ dibagi $(x-4)(x+4)/x^2$. LCD $x^2$: bagian atas $x(x-4)$, bawah $(x-4)(x+4)$. Keduanya memberi $x/(x+4)$, $x\ne0,\pm4$.
14. Gabung: $(x-5)/x$ dibagi $(x-5)(x+5)/x^2$. LCD $x^2$: bagian atas $x(x-5)$, bawah $(x-5)(x+5)$. Keduanya memberi $x/(x+5)$, $x\ne0,\pm5$.
15. Gabung: $(x-6)/x$ dibagi $(x-6)(x+6)/x^2$. LCD $x^2$: bagian atas $x(x-6)$, bawah $(x-6)(x+6)$. Keduanya memberi $x/(x+6)$, $x\ne0,\pm6$.
16. Gabung: $(x-2)/x$ dibagi $(x-2)(x+2)/x^2$. LCD $x^2$: bagian atas $x(x-2)$, bawah $(x-2)(x+2)$. Keduanya memberi $x/(x+2)$, $x\ne0,\pm2$.
17. Gabung: $(x-3)/x$ dibagi $(x-3)(x+3)/x^2$. LCD $x^2$: bagian atas $x(x-3)$, bawah $(x-3)(x+3)$. Keduanya memberi $x/(x+3)$, $x\ne0,\pm3$.
18. Gabung: $(x-4)/x$ dibagi $(x-4)(x+4)/x^2$. LCD $x^2$: bagian atas $x(x-4)$, bawah $(x-4)(x+4)$. Keduanya memberi $x/(x+4)$, $x\ne0,\pm4$.
19. Gabung: $(x-5)/x$ dibagi $(x-5)(x+5)/x^2$. LCD $x^2$: bagian atas $x(x-5)$, bawah $(x-5)(x+5)$. Keduanya memberi $x/(x+5)$, $x\ne0,\pm5$.
20. Gabung: $(x-6)/x$ dibagi $(x-6)(x+6)/x^2$. LCD $x^2$: bagian atas $x(x-6)$, bawah $(x-6)(x+6)$. Keduanya memberi $x/(x+6)$, $x\ne0,\pm6$.
21. Gabung: $(x-2)/x$ dibagi $(x-2)(x+2)/x^2$. LCD $x^2$: bagian atas $x(x-2)$, bawah $(x-2)(x+2)$. Keduanya memberi $x/(x+2)$, $x\ne0,\pm2$.
22. Gabung: $(x-3)/x$ dibagi $(x-3)(x+3)/x^2$. LCD $x^2$: bagian atas $x(x-3)$, bawah $(x-3)(x+3)$. Keduanya memberi $x/(x+3)$, $x\ne0,\pm3$.
23. Kalikan dua bagian dengan $x$, hasil $\frac{2x+2}{2x-2}$, $x\ne0,1$.
24. Kalikan dua bagian dengan $x$, hasil $\frac{3x+3}{3x-3}$, $x\ne0,1$.
25. Kalikan dua bagian dengan $x$, hasil $\frac{4x+4}{4x-4}$, $x\ne0,1$.
26. Kalikan dua bagian dengan $x$, hasil $\frac{5x+5}{5x-5}$, $x\ne0,1$.
27. Kalikan dua bagian dengan $x$, hasil $\frac{2x+6}{2x-6}$, $x\ne0,3$.
28. Kalikan dua bagian dengan $x$, hasil $\frac{3x+2}{3x-2}$, $x\ne0,\frac{2}{3}$.
29. Kalikan dua bagian dengan $x$, hasil $\frac{4x+3}{4x-3}$, $x\ne0,\frac{3}{4}$.
30. Kalikan dua bagian dengan $x$, hasil $\frac{5x+4}{5x-4}$, $x\ne0,\frac{4}{5}$.
31. Kalikan dua bagian dengan $x$, hasil $\frac{2x+5}{2x-5}$, $x\ne0,\frac{5}{2}$.
32. Kalikan dua bagian dengan $x$, hasil $\frac{3x+6}{3x-6}$, $x\ne0,2$.
33. LCD $x-1$, hasil $(x-1+2)/(x-1-2)$, domain $x\ne1,3$.
34. LCD $x-2$, hasil $(x-2+3)/(x-2-3)$, domain $x\ne2,5$.
35. LCD $x-3$, hasil $(x-3+4)/(x-3-4)$, domain $x\ne3,7$.
36. LCD $x-4$, hasil $(x-4+5)/(x-4-5)$, domain $x\ne4,9$.
37. LCD $x-1$, hasil $(x-1+6)/(x-1-6)$, domain $x\ne1,7$.
38. LCD $x-2$, hasil $(x-2+2)/(x-2-2)$, domain $x\ne2,4$.
39. LCD $x-3$, hasil $(x-3+3)/(x-3-3)$, domain $x\ne3,6$.
40. LCD $x-4$, hasil $(x-4+4)/(x-4-4)$, domain $x\ne4,8$.
41. LCD $x-1$, hasil $(x-1+5)/(x-1-5)$, domain $x\ne1,6$.
42. LCD $x-2$, hasil $(x-2+6)/(x-2-6)$, domain $x\ne2,8$.
43. LCD $(x+3)(x-3)$, atas $-2\cdot2\cdot3$, bawah $2\cdot2x$, hasil $-3/x$, $x\ne\pm3,0$.
44. LCD $(x+4)(x-4)$, atas $-2\cdot3\cdot4$, bawah $2\cdot3x$, hasil $-4/x$, $x\ne\pm4,0$.
45. LCD $(x+5)(x-5)$, atas $-2\cdot4\cdot5$, bawah $2\cdot4x$, hasil $-5/x$, $x\ne\pm5,0$.
46. LCD $(x+6)(x-6)$, atas $-2\cdot5\cdot6$, bawah $2\cdot5x$, hasil $-6/x$, $x\ne\pm6,0$.
47. LCD $(x+7)(x-7)$, atas $-2\cdot2\cdot7$, bawah $2\cdot2x$, hasil $-7/x$, $x\ne\pm7,0$.
48. LCD $(x+3)(x-3)$, atas $-2\cdot3\cdot3$, bawah $2\cdot3x$, hasil $-3/x$, $x\ne\pm3,0$.
49. LCD $(x+4)(x-4)$, atas $-2\cdot4\cdot4$, bawah $2\cdot4x$, hasil $-4/x$, $x\ne\pm4,0$.
50. LCD $(x+5)(x-5)$, atas $-2\cdot5\cdot5$, bawah $2\cdot5x$, hasil $-5/x$, $x\ne\pm5,0$.
51. LCD $(x+6)(x-6)$, atas $-2\cdot2\cdot6$, bawah $2\cdot2x$, hasil $-6/x$, $x\ne\pm6,0$.
52. LCD $(x+7)(x-7)$, atas $-2\cdot3\cdot7$, bawah $2\cdot3x$, hasil $-7/x$, $x\ne\pm7,0$.
53. LCD $x^2$: atas $(x+2)(x-5)$, bawah $(x+2)(x+5)$; hasil $(x-5)/(x+5)$, $x\ne0,-2,-5$.
54. LCD $x^2$: atas $(x+3)(x-6)$, bawah $(x+3)(x+6)$; hasil $(x-6)/(x+6)$, $x\ne0,-3,-6$.
55. LCD $x^2$: atas $(x+4)(x-7)$, bawah $(x+4)(x+7)$; hasil $(x-7)/(x+7)$, $x\ne0,-4,-7$.
56. LCD $x^2$: atas $(x+5)(x-8)$, bawah $(x+5)(x+8)$; hasil $(x-8)/(x+8)$, $x\ne0,-5,-8$.
57. LCD $x^2$: atas $(x+2)(x-9)$, bawah $(x+2)(x+9)$; hasil $(x-9)/(x+9)$, $x\ne0,-2,-9$.
58. LCD $x^2$: atas $(x+3)(x-5)$, bawah $(x+3)(x+5)$; hasil $(x-5)/(x+5)$, $x\ne0,-3,-5$.
59. LCD $x^2$: atas $(x+4)(x-6)$, bawah $(x+4)(x+6)$; hasil $(x-6)/(x+6)$, $x\ne0,-4,-6$.
60. LCD $x^2$: atas $(x+5)(x-7)$, bawah $(x+5)(x+7)$; hasil $(x-7)/(x+7)$, $x\ne0,-5,-7$.
61. LCD $x^2$: atas $(x+2)(x-8)$, bawah $(x+2)(x+8)$; hasil $(x-8)/(x+8)$, $x\ne0,-2,-8$.
62. LCD $x^2$: atas $(x+3)(x-9)$, bawah $(x+3)(x+9)$; hasil $(x-9)/(x+9)$, $x\ne0,-3,-9$.
63. $(7/6)/(5/6)=7/5$.
64. $(5/7)/(9/7)=5/9$.
65. $(ax+2)/(ax-2)$, $x\ne0,ax\ne2$.
66. $(2a+3c)/(2a-3c)$, $b\ne0,2a\ne3c$.
67. $3u/[v(3u-v)]$, $u,v\ne0,3u\ne\pm v$.
68. $x$, $x\ne0,-3/4$.
69. $(2u+v)/v$, $u+v\ne0,v\ne0$.
70. $(3x+13)/(3x-1)$, $x\ne-2,1/3$.
71. $(3x-2)/x$, $x\ne0,-2/3$.
72. $x-2$, $x\ne0,-2$.
73. $-12/(u+3)^2$, $u\ne-3$.
74. $4y^2/(3x-y)^2$, $3x-y\ne0$.
75. $-2v/u$, $u\ne0,u\ne\pm2v$.
76. $(2x+1)(x-3)^2/[2(x+3)]$, $x\ne-3,3$.
77. $(2v-3u)/(uv)$, $u,v\ne0,2v+3u\ne0$.
78. LCD mn: atas $4n^2-3mn-m^2=(n-m)(4n+m)$, bawah $(4n+m)(n+m)$. Hasil $(n-m)/(n+m)$, $m,n\ne0,4n+m\ne0,n+m\ne0$.
79. Atas numerator $4x^2-2x-6=(2x-3)(2x+2)$, bawah numerator $x+2$; hasil $(4x^2-2x-6)/(x+2)$, $x\ne1/2,-2$.
80. LCD $(u+v)(u-v)$; atas $-(u^2+v^2)$, bawah $u^2+v^2$, hasil -1, $u\ne\pm v$ (membuat $(u,v)\ne(0,0)$), pembagi nonnol.
81. $5-4(x+3)/(x+2)=(x-2)/(x+2)$, $x\ne-3,-2$.
82. Atas $x(x-6)/(x-3)$, bawah $x(x+6)/(x+3)$, hasil $(x-6)(x+3)/[(x-3)(x+6)]$, $x\ne0,\pm3,-6$.
83. $R_1R_2/(R_1+R_2)=288/36=8$ ohm.
84. $c^2(v_1+v_2)/(c^2+v_1v_2)$; $v=(7/10)c/(11/10)=7c/11$.
85. Jarak dari nol, bukan arah.
86. $25x^2-30x+9$.
87. $(t-s)(t+s)(t^2+s^2)$.
88. $5(x+4)=2(x-2)$, $3x=-24$, x=-8; domain $x\ne2,-4$. Cek keduanya $-1/2$.
89. $1/(1/15+1/10)=6$ menit.
90. Numerator utama $(3x-11)/(x-4)$, denominator utama $(x+10)/(5x)$; hasil $5x(3x-11)/[(x-4)(x+10)]$, $x\ne0,4,-10$.

## 9. Evaluasi penguasaan (20 soal)

Target 16/20, dan wajib memiliki daftar semua denominator kecil dan utama yang dilarang pada butir 2,4,7,11–13,16–17. Untuk butir 2 tunjukkan kedua metode; perbedaan bentuk akhir tidak masalah bila nilai dan domain sama. Kerjakan terlebih dahulu tanpa kunci.

1. Sederhanakan $(5/8)/(15/16)$.
2. Sederhanakan $\frac{1-5/x}{1-25/x^2}$ dengan dua metode.
3. Sederhanakan $\frac{4+1/x}{4-1/x}$.
4. Sederhanakan $\frac{1+2/(x+4)}{1-2/(x+4)}$.
5. Sederhanakan $\frac{1+3/x-10/x^2}{1+7/x+10/x^2}$.
6. Sederhanakan $\frac{1+2u/v}{1-2u/v}$.
7. Sederhanakan $\frac{3/(x+5)-3/(x-5)}{3/(x+5)+3/(x-5)}$.
8. Sederhanakan $\frac{2+4/x}{(2x+4)/x^2}$.
9. Sederhanakan $\frac{16-9/u^2}{4+3/u}$.
10. Sederhanakan $\frac{u-9/u}{(u+3)/u}$.
11. Sederhanakan $\frac{9/x^2-4/y^2}{3/x+2/y}$.
12. Sederhanakan $6-2/(1-1/(x+5))$.
13. Sederhanakan $\frac{u-4/(1-4/u)}{u+4/(1+4/u)}$.
14. Model resistor paralel 10 dan 15 ohm, R total?
15. Komposisi relativistik kolinear $v_1=c/4,v_2=c/2$, cari v.
16. Apakah pembagi $\frac0{x-2}$ bisa dipakai dalam pecahan kompleks?
17. Apakah domain hasil $x$ dari $\frac{2/x}{2/x^2}$ sama dengan domain polinomial x?
18. Selesaikan $\frac2{x+2}=\frac5{x-1}$.
19. Dua pipa mengisi dalam 6 dan 9 menit, waktu bersama?
20. Kembangkan $(2u+7)^2$ dan faktorkan $x^4-81$.

## 10. Pembahasan evaluasi (buka sesudah selesai)

1. $2/3$.
2. Gabung numerator $(x-5)/x$, denominator $(x-5)(x+5)/x^2$. Alternatif LCD $x^2$, atas $x(x-5)$, bawah $(x-5)(x+5)$. Hasil $x/(x+5)$, $x\ne0,\pm5$.
3. $(4x+1)/(4x-1)$, $x\ne0,1/4$.
4. $(x+6)/(x+2)$, $x\ne-4,-2$.
5. $(x+5)(x-2)/[(x+5)(x+2)]=(x-2)/(x+2)$, $x\ne0,-5,-2$.
6. $(v+2u)/(v-2u)$, $v\ne0,v\ne2u$.
7. $-5/x$, $x\ne0,\pm5$.
8. x, $x\ne0,-2$.
9. $(4u-3)/u$, $u\ne0,-3/4$.
10. $u-3$, $u\ne0,-3$.
11. $(3y-2x)/(xy)$, $x,y\ne0,3y+2x\ne0$.
12. $(4x+14)/(x+4)$, $x\ne-5,-4$.
13. $(u-8)(u+4)/[(u-4)(u+8)]$, $u\ne0,\pm4,-8$.
14. $150/25=6$ ohm.
15. $(3c/4)/(1+1/8)=2c/3$.
16. Tidak; pada x=2 ekspresi itu tidak terdefinisi, di titik lain pembagi nol.
17. Tidak, asal mensyaratkan $x\ne0$.
18. $2(x-1)=5(x+2)$, x=-4, domain $x\ne-2,1$; cek $-1=-1$.
19. $1/(1/6+1/9)=18/5$ menit.
20. $4u^2+28u+49$; $(x-3)(x+3)(x^2+9)$.

## 11. Remediasi dan arah berikutnya

Kebingungan membaca garis pecahan: §1 dan 1.1. Gabungkan denominator/kurang tanda: §2 dan 4.1 D. Distribusi LCD: §3. Domain bertingkat: §4. Model dan satuan: §§5–6. Berikutnya 4.1 F: pembagian polinomial oleh monomial atau polinomial, hasil bagi dan sisa.

Audit: 90 latihan,20 evaluasi,110 pembahasan;109 identitas eksak,327 substitusi mentah pada domain sah,83 himpunan larangan real eksak; soal konsep, pembuktian dua metode, domain multipeubah dan model/perhitungan unit diperiksa terpisah. Tidak mengklaim penguasaan pembaca.
