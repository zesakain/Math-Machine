# Bab 4.1 A — Ekspresi rasional, domain dan reduksi faktor

**Sumber akademik:** Ellis–Burzynski, *Elementary Algebra* (2009/PDF 2010), §§8.2–8.3 hlm. 546–561 (PDF 554–569, sampai heading §8.4), jawaban terkait hlm. 638–640. Hlm. 546,552,556–557,639–640 diperiksa visual untuk cakupan akar, koefisien, tanda dan notasi.

Kredit rasional/pecahan, faktor dan domain telah diberikan pada 0.3, 1.1–1.2, 3.1–3.2; *cancel* secara historis terkait mencoret melalui tanda (H36), matematika di sini berarti membagi faktor nonnol yang sama. Uraian, contoh dan latihan baru.

## 1. Dari pecahan angka menjadi ekspresi rasional

Pada pecahan $5/7$, pembilang dan penyebut adalah bilangan bulat, denominator 7 bukan nol. Pada

```math
\frac{2x+7}{x^2-4}
```

yang berada atas dan bawah sekarang polinomial (bentuk jumlah suku dengan pangkat peubah integer nonnegatif). Nilai pecahan bergantung pada $x$. Ini **ekspresi**, bukan persamaan: belum ada dua ruas yang harus dibandingkan.

Definisi: ekspresi rasional adalah ekspresi yang dapat ditulis $P/Q$ dengan $P,Q$ polinomial dan $Q$ bukan polinomial nol. Pada evaluasi, **Q(input) tidak boleh nol**. Ini dua syarat berbeda: polinomial $x^2-4$ bukan polinomial nol (koefisien tidak semuanya nol), namun bernilai nol pada ±2.

Contoh:

- $7/11$ rasional (dua polinomial konstan).
- $2t^3-5t+6$ rasional sebagai $P/1$.
- $x^{-2}$ bukan monomial dengan pangkat nonnegatif seperti bentuk polinomial, tetapi ekspresi rasional karena $1/x^2$ dengan $x\ne0$.
- $\sqrt x$ bukan polinomial dan bukan fungsi rasional pada ray positif. Pada tingkat ini, yang terpenting adalah tidak menganggap setiap quotient sebagai quotient dua polinomial. $\frac{\sqrt{x^2}}{x}$ perlu perlakuan domain dan tanda, bukan otomatis 1.
- $\frac{1}{x-x}$ bukan ekspresi rasional yang terdefinisi karena denominator polinomial nol.
- $\frac{0}{x-3}$ adalah ekspresi rasional dengan nilai nol pada $x\ne3$, tetapi tidak pada 3.

Mengapa $\sqrt x$ tidak dapat ditulis $P(x)/Q(x)$ dengan polinomial real pada semua $x>0$? Jika demikian, kuadrat memberi $P^2=xQ^2$ pada setiap titik positif dalam domain. Polinomial yang sama pada tak hingga titik identik (dari batas jumlah akar polinomial, akan dibuktikan pada bab pembagian polinomial); derajat kiri genap, kanan ganjil, bertentangan jika P,Q nonnol. Ini penjelasan batas definisi yang tidak dipakai sebagai prasyarat menyelesaikan latihan saat ini.

## 2. Domain: jangan hanya membaca bentuk yang sudah disederhanakan

Domain adalah himpunan input yang membuat ekspresi bermakna. Pada quotient polinomial real tanpa batas model lain, semua nilai real sah kecuali yang menjadikan denominator nol. Cari larangan dari **bentuk asal**:

1. Ambil denominator.
2. Tulis persamaan denominator = 0.
3. Selesaikan seluruh persamaan; nilai yang ditemukan adalah nilai terlarang, bukan nilai solusi ekspresi rasional.
4. Laporkan himpunan real selain semua nilai tersebut; bila ada syarat model, iriskan.

Contoh $f(x)=(3x+2)/(4x-5)$. Denominator nol jika $4x-5=0$, yakni $x=5/4$. Domain $\mathbb R\setminus\{5/4\}$. Pembilang nol di $x=-2/3$; nilai pecahan nol di sana dan itu sah karena denominator nonnol. Nol pembilang bukan otomatis terlarang.

Jika denominator $x^2+9$, tidak pernah nol karena $x^2\ge0$ dan $x^2+9\ge9$. Domain semua real. Jika denominator konstanta 8, juga semua real. Jika denominator nol identik, domain kosong.

## 3. Sifat faktor nol: alasan memfaktorkan denominator

Jika real $A,B$ memenuhi $AB=0$, maka setidaknya satu nol. Bukti: bila $A=0$, selesai. Bila $A\ne0$, kalikan kedua sisi dengan $A^{-1}$; maka $B=0$. Sebaliknya jika setidaknya satu nol, hasil kali nol.

Induksi sederhana secara berulang menunjukkan produk berhingga nol iff setidaknya satu faktor nol. Ini berlaku di real; tidak dapat diasumsikan di setiap sistem abstrak (contoh sistem modulo komposit dapat mempunyai pembagi nol). Pada unit ini kita bekerja di real.

Contoh domain:

```math
\frac{7x-3}{x(x+4)(3x-2)(x-8)}.
```

Produk denominator nol jika $x=0,-4,2/3,8$. Seluruhnya dilarang. Jangan hanya mengambil nilai 0 karena melihat faktor $x$.

Untuk $\frac{3x+1}{x^2-x-12}$ denominator belum terfaktor. Cari pasangan dengan hasil kali −12 dan jumlah −1: −4 dan 3. Maka $(x-4)(x+3)$ dan domain $x\ne4,-3$.

Untuk $\frac{5}{6x^2+7x-3}$, faktor $(3x-1)(2x+3)$ (cek ekspansi: $6x^2+9x-2x-3$). Larangan $1/3,-3/2$. Untuk denominator $2x^3+x^2-3x=x(2x+3)(x-1)$ larangan $0,-3/2,1$.

Pangkat faktor tidak menciptakan akar baru: $(x-2)^4=0$ iff $x=2$. Jika denominator $u(u-3)^2(5-u)$, larangan $u=0,3,5$. Untuk multipeubah, larangan adalah hubungan: denominator $6v(v+2w)$ bukan nol iff $v\ne0$ dan $v\ne-2w$.

### Bila tidak bisa difaktorkan menjadi faktor integer

Jangan menyatakan tidak punya akar real hanya karena tidak menemukan pasangan integer. Misal $t^2-5t+2=0$. Lengkapi kuadrat:

```math
t^2-5t=-2,\quad (t-5/2)^2=25/4-2=17/4.
```

Ambil dua akar dari Bab 3.3: $t=(5\pm\sqrt{17})/2$. Kedua nilai real harus dilarang. Ini contoh lokal yang cukup untuk menemukan domain, metode lengkap kuadrat akan dibahas di 4.3. Jika setelah melengkapkan kuadrat sisi kanan negatif, tidak ada akar real.

## 4. Kesamaan pecahan dan tanda: bukti dua arah

Untuk real $A,B,C,D$ dengan $B,D\ne0$,

```math
\frac AB=\frac CD\quad\Longleftrightarrow\quad AD=BC.
```

Arah maju: kalikan kedua ruas dengan $BD$. Arah balik: bagi kedua ruas $AD=BC$ dengan $BD$ dan gunakan invers faktor. Jika $B=0$ atau $D=0$, perkalian silang mungkin menghasilkan kesamaan benar namun pecahan asal tidak ada; kondisi wajib, bukan hiasan.

Contoh $\frac{2u}{3}=\frac{8u^2}{12u}$ pada $u\ne0$ karena produk silang keduanya $24u^2$. Untuk $u=0$, bentuk kiri 0 tetapi kanan tidak terdefinisi, sehingga kedua ekspresi tidak memiliki domain sama bila batas tidak dibawa.

Untuk $B\ne0$:

```math
-\frac AB=\frac{-A}{B}=\frac A{-B}.
```

Bukti: $-A=(-1)A$ dan $(-B)^{-1}=-B^{-1}$; ketiganya $-AB^{-1}$. Memindahkan minus ke seluruh pembilang atau denominator memakai distribusi pada semua suku: $-(x-6)=-x+6$, bukan $-x-6$.

Contoh $-\frac{3u-5}{2u+7}=\frac{-3u+5}{2u+7}$ untuk $u\ne-7/2$. Jika denominator $4-v$, maka

```math
-\frac{7}{4-v}=\frac{7}{v-4},\quad v\ne4.
```

Karena $4-v=-(v-4)$ dan ada dua negatif, keduanya hilang. Contoh dua perbedaan tanda $-\frac{4+w}{-w-9}=\frac{w+4}{w+9}$, $w\ne-9$. Tuliskan faktor -1 secara eksplisit jika bingung.

## 5. Mengapa mencoret faktor sah dan tidak sah mencoret suku

*Reduksi* berarti menulis bentuk quotient yang lebih sederhana tanpa mengubah nilai pada domain asal. *Cancel/cancelling* berarti mencoret faktor bersama; bukan menghapus simbol karena tampak sama posisi kiri/kanan. Jika $U,V,K$ real, $V,K\ne0$,

```math
\frac{UK}{VK}=\frac UV\cdot\frac KK=\frac UV,
```

karena $K/K=1$. Untuk polinomial faktor $K(x)$, identitas berlaku saat $K(x)\ne0$. Itulah alasan mencatat domain sebelum mencoret.

Bandingkan:

```math
\frac{3x(x+4)}{6x(x-2)}
=\frac{x+4}{2(x-2)},\qquad x\ne0,2.
```

Pada $x=0$, bentuk baru tampak bernilai -1, tetapi asal $0/0$ tidak bermakna. Jika memakai bentuk baru untuk mengevaluasi ekspresi asal, tetap tolak 0.

Tidak sah: $(x+4)/(x+6)$ “coret x” menjadi 4/6. Ambil $x=2$; asal 6/8=3/4, hasil salah 2/3. Karena $x$ merupakan suku, bukan faktor dari seluruh numerator/denominator. Satu counterexample menyangkal aturan tak sah.

## 6. Reduksi menurut keluarga

**Konstanta dan monomial.**

```math
\frac{14a^4b^5}{21a^2b^2c}
=\frac{2a^2b^3}{3c},\qquad a,b,c\ne0.
```

Koefisien dibagi FPB 7, eksponen basis sama dikurangkan. Syarat semua basis di denominator asal harus nonnol. Untuk $\frac{6}{9x-18}$, keluarkan 9 dari denominator, kurangi faktor integer 3: $\frac2{3(x-2)}$, domain $x\ne2$.

**Kelompok berulang dan faktor invers tanda.**

```math
\frac{(x-4)^3(x+5)^2}{(x-4)(x+5)^5}
=\frac{(x-4)^2}{(x+5)^3},\quad x\ne4,-5.
```

Untuk $\frac{3u-2v}{2v-3u}$, denominator $=-(3u-2v)$, hasil -1 dengan syarat $3u\ne2v$. Konstanta -1 bukan berlaku pada semua pasangan.

**Trinomial monik/nonmonik.** 

```math
\frac{x^2+4x-12}{x^2-5x+6}
=\frac{(x+6)(x-2)}{(x-2)(x-3)}
=\frac{x+6}{x-3},\quad x\ne2,3.
```

Untuk

```math
\frac{6u^2+5u-4}{6u^2-7u+2}
=\frac{(3u+4)(2u-1)}{(3u-2)(2u-1)}
=\frac{3u+4}{3u-2},\quad u\ne1/2,2/3.
```

Pastikan faktor diekspansi kembali; memilih sebarang faktor yang tampak sama tidak cukup.

**Faktor global dan kuadrat.**

```math
\frac{-12x^3a(x^2-25)}{3x^3-9x^2-30x}
=\frac{-12x^3a(x-5)(x+5)}{3x(x-5)(x+2)}
=-\frac{4x^2a(x+5)}{x+2},\quad x\ne0,5,-2.
```

Cek denominator $3x(x^2-3x-10)$ benar. Pada $x=0$ atau 5, bentuk tereduksi memiliki nilai, namun tidak sah untuk asal.

**Homogen dua peubah.**

```math
\frac{15x^2+23xy+4y^2}{9x^2+6xy+y^2}
=\frac{(3x+4y)(5x+y)}{(3x+y)^2}.
```

Di sini tidak ada faktor bersama secara umum. Saat pembilang dirancang $(3x+y)(5x+4y)=15x^2+17xy+4y^2$, maka quotient dapat direduksi menjadi $(5x+4y)/(3x+y)$ dengan syarat $3x+y\ne0$. Memeriksa bentuk faktor menghindari pencoretan yang salah.

**Konstanta sebagai denominator dan suku panjang.**

```math
\frac{8x-12}{-4}=-2x+3,\qquad
\frac{x^5-x^3}{x^2}=x^3-x,\quad x\ne0.
```

Pada kedua contoh, pembilang dapat difaktorkan dahulu, atau bagi setiap suku dengan denominator (distribusi perkalian invers). Untuk $\frac{x}{x^3+4x}$, denominator $x(x^2+4)$, hasil $1/(x^2+4)$ dengan $x\ne0$. Jika denominator $x^2+4$ tidak punya akar, bentuk tereduksi berlaku pada semua real sebagai ekspresi baru, namun bukan domain asal.

### Bentuk paling sederhana dan kelas koefisien

Dalam polinomial rasional/integer yang biasa kita kerjakan, pecahan mencapai bentuk rendah bila numerator dan denominator tidak berbagi faktor nonkonstan; faktor konstan dapat dinormalisasi (misal penyebut terdepan positif).

Pada polinomial real, semua konstanta nonnol unit, sehingga faktor konstan bukan penghalang. Pada peubah tunggal, jika ada faktor bersama tidak konstan, setiap penghilangan menurunkan derajat denominator, sehingga proses berhenti.

Bukti formal algoritme FPB polinomial menyusul pembagian. Jangan mengklaim bentuk unik tanpa menentukan konvensi dan kelas koefisien. Numerator nol selalu dapat dinyatakan 0 dengan domain asal, sekalipun penulisan baru tidak punya denominator.

## 7. Sepuluh review sumber dan catatan editorial

Review §8.2:
1. Eksponen: $[(12x^{-3}y^3)/(4x^2y^{-2})]^{-2}=x^{10}/(9y^{10})$ untuk $x,y\ne0$.
2. Pertidaksamaan majemuk $2\le5x-3<17$ memberi $5\le5x<20$, jadi $1\le x<4$.
3. Faktor nonmonik $6x^2-7x-3=(3x+1)(2x-3)$.
4. Faktor kuadrat $x^2-14x+49=(x-7)^2$.
5. Grafik persamaan secara geometris menunjukkan himpunan solusi, bukan hanya koefisien atau satu titik.

Review §8.3:
1. $[(6a^4b^9)/(2a^2b^3)]^{-1}=1/(3a^2b^6)$, $a,b\ne0$.
2. $y^4-81=(y^2-9)(y^2+9)=(y-3)(y+3)(y^2+9)$ dalam real.
3. $12x^2-11x+2=(3x-2)(4x-1)$.
4. Bentuk $ax+by=c$ disebut bentuk standar persamaan linear dua peubah bila $a,b$ tidak keduanya nol.
5. Domain $5/(x^2-2x-35)$ mengecualikan $x=7,-5$.

**Audit editorial:** contoh 8.32 hlm. 556 berhasil mencoret faktor dan memperoleh pembilang $x+2$ tetapi kalimat selanjutnya mencetak $x-2$; alasan faktor tetap menunjukkan bentuk pertama benar. Contoh 8.35 di halaman sama mencetak denominator akhir $x-1$ meskipun faktor yang tersisa adalah $x+1$, serta tidak mengecualikan $x=0$; bentuk yang benar mengikuti faktor actual denominator $2x(x-6)(x+1)$.

Soal 8.26 hlm. 552 memiliki diskriminan positif bukan kuadrat, jadi penyelesaian domain memerlukan akar real irasional, bukan hanya faktor integer. Banyak jawaban reduksi hlm. 639–640 menuliskan bentuk akhir tanpa batas; kita selalu memelihara domain asal. Sumber dibaca, diuji, dan penjelasan matematika dipakai sebagai dasar, bukan otoritas teks semata.

## 8. Latihan bertingkat (160 soal)

### Tingkat I — Domain linear, faktorisasi dan faktor nol

1. Tentukan domain $\frac{1x+1}{2x-3}$.
2. Tentukan domain $\frac{2x+1}{3x-4}$.
3. Tentukan domain $\frac{3x+1}{4x-5}$.
4. Tentukan domain $\frac{4x+1}{5x-6}$.
5. Tentukan domain $\frac{1x+1}{6x-7}$.
6. Tentukan domain $\frac{2x+1}{2x-8}$.
7. Tentukan domain $\frac{3x+1}{3x-9}$.
8. Tentukan domain $\frac{4x+1}{4x-10}$.
9. Tentukan domain $\frac{1x+1}{5x-11}$.
10. Tentukan domain $\frac{2x+1}{6x-12}$.
11. Tentukan domain $\frac{3x+1}{2x-13}$.
12. Tentukan domain $\frac{4x+1}{3x-14}$.
13. Tentukan domain $\frac{1x+1}{4x-15}$.
14. Tentukan domain $\frac{2x+1}{5x-16}$.
15. Tentukan domain $\frac{3x-1}{(x-2)(x+5)}$.
16. Tentukan domain $\frac{4x-1}{(x-3)(x+6)}$.
17. Tentukan domain $\frac{5x-1}{(x-4)(x+7)}$.
18. Tentukan domain $\frac{6x-1}{(x-5)(x+8)}$.
19. Tentukan domain $\frac{7x-1}{(x-6)(x+5)}$.
20. Tentukan domain $\frac{8x-1}{(x-2)(x+6)}$.
21. Tentukan domain $\frac{9x-1}{(x-3)(x+7)}$.
22. Tentukan domain $\frac{10x-1}{(x-4)(x+8)}$.
23. Tentukan domain $\frac{11x-1}{(x-5)(x+5)}$.
24. Tentukan domain $\frac{12x-1}{(x-6)(x+6)}$.
25. Tentukan domain $\frac{13x-1}{(x-2)(x+7)}$.
26. Tentukan domain $\frac{14x-1}{(x-3)(x+8)}$.
27. Tentukan domain $\frac{15x-1}{(x-4)(x+5)}$.
28. Tentukan domain $\frac{16x-1}{(x-5)(x+6)}$.
29. Tentukan domain $\frac{2u+3}{u^2+3u-10}$.
30. Tentukan domain $\frac{2u+4}{u^2+3u-18}$.
31. Tentukan domain $\frac{2u+5}{u^2+3u-28}$.
32. Tentukan domain $\frac{2u+6}{u^2+3u-40}$.
33. Tentukan domain $\frac{2u+7}{u^2+7u-18}$.
34. Tentukan domain $\frac{2u+8}{u^2+2u-15}$.
35. Tentukan domain $\frac{2u+9}{u^2+2u-24}$.
36. Tentukan domain $\frac{2u+10}{u^2+2u-35}$.
37. Tentukan domain $\frac{2u+11}{u^2+6u-16}$.
38. Tentukan domain $\frac{2u+12}{u^2+6u-27}$.
39. Tentukan domain $\frac{2u+13}{u^2+1u-20}$.
40. Tentukan domain $\frac{2u+14}{u^2+1u-30}$.
41. Tentukan domain $\frac{x+1}{x(x-2)^2(3-2x)}$.
42. Tentukan domain $\frac{x+1}{x(x-3)^2(4-3x)}$.
43. Tentukan domain $\frac{x+1}{x(x-4)^2(5-4x)}$.
44. Tentukan domain $\frac{x+1}{x(x-5)^2(6-2x)}$.
45. Tentukan domain $\frac{x+1}{x(x-2)^2(7-3x)}$.
46. Tentukan domain $\frac{x+1}{x(x-3)^2(8-4x)}$.
47. Tentukan domain $\frac{x+1}{x(x-4)^2(9-2x)}$.
48. Tentukan domain $\frac{x+1}{x(x-5)^2(10-3x)}$.
49. Tentukan domain $\frac{2u-4}{u^2+4}$.
50. Tentukan domain $\frac{3u-5}{u^2+5}$.
51. Tentukan domain $\frac{4u-6}{u^2+6}$.
52. Tentukan domain $\frac{5u-7}{u^2+7}$.
53. Tentukan domain $\frac{2u-8}{u^2+8}$.
54. Tentukan domain $\frac{3u-9}{u^2+9}$.
55. Tentukan domain $\frac{4u-10}{u^2+10}$.
56. Tentukan domain $\frac{5u-11}{u^2+11}$.
### Tingkat II — Kesamaan quotient dan tanda

57. Pindahkan tanda minus ke pembilang $-\frac{2x-2}{3x+1}$.
58. Pindahkan tanda minus ke pembilang $-\frac{3x-3}{4x+1}$.
59. Pindahkan tanda minus ke pembilang $-\frac{4x-4}{5x+1}$.
60. Pindahkan tanda minus ke pembilang $-\frac{5x-5}{6x+1}$.
61. Pindahkan tanda minus ke pembilang $-\frac{6x-2}{7x+1}$.
62. Pindahkan tanda minus ke pembilang $-\frac{7x-3}{3x+1}$.
63. Pindahkan tanda minus ke pembilang $-\frac{8x-4}{4x+1}$.
64. Pindahkan tanda minus ke pembilang $-\frac{9x-5}{5x+1}$.
65. Pindahkan tanda minus ke pembilang $-\frac{10x-2}{6x+1}$.
66. Pindahkan tanda minus ke pembilang $-\frac{11x-3}{7x+1}$.
67. Sederhanakan tanda $-\frac{3x+2}{-x-3}$.
68. Sederhanakan tanda $-\frac{4x+3}{-x-4}$.
69. Sederhanakan tanda $-\frac{5x+4}{-x-5}$.
70. Sederhanakan tanda $-\frac{6x+5}{-x-6}$.
71. Sederhanakan tanda $-\frac{7x+6}{-x-7}$.
72. Sederhanakan tanda $-\frac{8x+2}{-x-8}$.
73. Sederhanakan tanda $-\frac{9x+3}{-x-9}$.
74. Sederhanakan tanda $-\frac{10x+4}{-x-10}$.
75. Sederhanakan tanda $-\frac{11x+5}{-x-11}$.
### Tingkat III — Reduksi monomial, kelompok dan pangkat

76. Reduksi $\frac{2x^{4}y^{3}}{2x^{1}y^{1}}$.
77. Reduksi $\frac{3x^{5}y^{4}}{3x^{2}y^{2}}$.
78. Reduksi $\frac{4x^{6}y^{5}}{4x^{3}y^{1}}$.
79. Reduksi $\frac{5x^{7}y^{6}}{5x^{1}y^{2}}$.
80. Reduksi $\frac{6x^{4}y^{7}}{2x^{2}y^{1}}$.
81. Reduksi $\frac{7x^{5}y^{3}}{3x^{3}y^{2}}$.
82. Reduksi $\frac{8x^{6}y^{4}}{4x^{1}y^{1}}$.
83. Reduksi $\frac{9x^{7}y^{5}}{5x^{2}y^{2}}$.
84. Reduksi $\frac{10x^{4}y^{6}}{2x^{3}y^{1}}$.
85. Reduksi $\frac{11x^{5}y^{7}}{3x^{1}y^{2}}$.
86. Reduksi $\frac{12x^{6}y^{3}}{4x^{2}y^{1}}$.
87. Reduksi $\frac{13x^{7}y^{4}}{5x^{3}y^{2}}$.
88. Reduksi $\frac{(x-2)(x+6)}{(x-2)(x-11)}$.
89. Reduksi $\frac{(x-3)(x+7)}{(x-3)(x-12)}$.
90. Reduksi $\frac{(x-4)(x+8)}{(x-4)(x-13)}$.
91. Reduksi $\frac{(x-5)(x+9)}{(x-5)(x-14)}$.
92. Reduksi $\frac{(x-6)(x+10)}{(x-6)(x-11)}$.
93. Reduksi $\frac{(x-2)(x+11)}{(x-2)(x-12)}$.
94. Reduksi $\frac{(x-3)(x+12)}{(x-3)(x-13)}$.
95. Reduksi $\frac{(x-4)(x+13)}{(x-4)(x-14)}$.
96. Reduksi $\frac{(x-5)(x+14)}{(x-5)(x-11)}$.
97. Reduksi $\frac{(x-6)(x+15)}{(x-6)(x-12)}$.
98. Reduksi $\frac{(x-2)(x+16)}{(x-2)(x-13)}$.
99. Reduksi $\frac{(x-3)(x+17)}{(x-3)(x-14)}$.
100. Reduksi $\frac{(x-4)(x+18)}{(x-4)(x-11)}$.
101. Reduksi $\frac{(x-5)(x+19)}{(x-5)(x-12)}$.
102. Reduksi $\frac{(x+2)^{3}(x-3)^{1}}{(x+2)^{1}(x-3)^{3}}$.
103. Reduksi $\frac{(x+3)^{4}(x-4)^{2}}{(x+3)^{2}(x-4)^{4}}$.
104. Reduksi $\frac{(x+4)^{5}(x-5)^{3}}{(x+4)^{3}(x-5)^{5}}$.
105. Reduksi $\frac{(x+5)^{6}(x-6)^{4}}{(x+5)^{1}(x-6)^{6}}$.
106. Reduksi $\frac{(x+6)^{3}(x-3)^{5}}{(x+6)^{2}(x-3)^{3}}$.
107. Reduksi $\frac{(x+2)^{4}(x-4)^{1}}{(x+2)^{3}(x-4)^{4}}$.
108. Reduksi $\frac{(x+3)^{5}(x-5)^{2}}{(x+3)^{1}(x-5)^{5}}$.
109. Reduksi $\frac{(x+4)^{6}(x-6)^{3}}{(x+4)^{2}(x-6)^{6}}$.
110. Reduksi $\frac{(x+5)^{3}(x-3)^{4}}{(x+5)^{3}(x-3)^{3}}$.
111. Reduksi $\frac{(x+6)^{4}(x-4)^{5}}{(x+6)^{1}(x-4)^{4}}$.
112. Reduksi $\frac{(x+2)^{5}(x-5)^{1}}{(x+2)^{2}(x-5)^{5}}$.
113. Reduksi $\frac{(x+3)^{6}(x-6)^{2}}{(x+3)^{3}(x-6)^{6}}$.
### Tingkat IV — Polinomial berkembang

114. Reduksi $\frac{x^2+3x-10}{x^2-9x+14}$.
115. Reduksi $\frac{x^2+3x-18}{x^2-11x+24}$.
116. Reduksi $\frac{x^2+3x-28}{x^2-13x+36}$.
117. Reduksi $\frac{x^2+3x-40}{x^2-12x+35}$.
118. Reduksi $\frac{x^2+7x-18}{x^2-10x+16}$.
119. Reduksi $\frac{x^2+2x-15}{x^2-12x+27}$.
120. Reduksi $\frac{x^2+2x-24}{x^2-11x+28}$.
121. Reduksi $\frac{x^2+2x-35}{x^2-13x+40}$.
122. Reduksi $\frac{x^2+6x-16}{x^2-11x+18}$.
123. Reduksi $\frac{x^2+6x-27}{x^2-10x+21}$.
124. Reduksi $\frac{x^2+1x-20}{x^2-12x+32}$.
125. Reduksi $\frac{x^2+1x-30}{x^2-14x+45}$.
### Latihan silang — Domain, tanda, multipeubah dan seluruh review

126. Klasifikasikan $7/13, x^2+3, x^{-3}, \sqrt x, 1/(x-x)$ dengan alasan.
127. Tentukan domain $t/(t^2-7t+3)$.
128. Tentukan domain $1/(3x^2+5x-2)$.
129. Tentukan domain $x/(5x^3+3x^2-2x)$.
130. Tentukan domain $3/(a^3(a-4)(9-a))$.
131. Tentukan domain $(u-v)/(2u(u-3v))$.
132. Tentukan domain $0/(x+4)$ dan $(x+4)/0$.
133. Buktikan $\frac{-7}{9}=\frac{7}{-9}$ menggunakan perkalian silang.
134. Buktikan $\frac{4u}{7}=\frac{12u^2}{21u}$ pada domain bersama.
135. Isi pembilang: $\frac{x-7}{4-x}=\frac{\square}{x-4}$.
136. Reduksi $\frac{12}{18(x-2)}$.
137. Reduksi $\frac{4(y-5)(y+6)}{4(y+6)(y-5)}$.
138. Reduksi $\frac{8x^3y^5(x+4)(x-1)}{-4xy^2(x+4)}$.
139. Reduksi $\frac{(a+5)^7}{(a+5)^2}$.
140. Reduksi $\frac{6u^2+u-2}{6u^2-5u+1}$.
141. Reduksi $\frac{25a^2-16}{5a^2+16a+12}$.
142. Reduksi $\frac{12x^2+11xy+2y^2}{9x^2+12xy+4y^2}$.
143. Reduksi $\frac{-4a^4+64a^2}{3a^3-21a^2+36a}$.
144. Reduksi $\frac{x^2-2x-15}{-x^2+8x-15}$.
145. Reduksi $\frac{x+5}{x+7}$ jika mungkin.
146. Reduksi $\frac{6a+15}{3}$ dan $\frac{4u-8}{-4}$.
147. Reduksi $\frac{3u-8}{-8}$.
148. Reduksi $\frac{5x-2y}{2y-5x}$.
149. Reduksi $\frac{x^4-x^2}{x}$ dan $\frac{x^7-x^5}{x^3}$.
150. Reduksi $\frac{a^4+3a}{a}$.
151. Reduksi $\frac{y^5}{y^6+2y^2}$.
152. Reduksi $\frac{-u}{-u^2-3u}$.
153. Review: $[(10x^{-2}y^4)/(5x^3y^{-1})]^{-2}$.
154. Review: $-2\le4x+2<14$.
155. Review: faktorkan $6x^2-x-2$ dan $x^2+18x+81$.
156. Review: apa yang digambar ketika membuat grafik persamaan?
157. Review: $[(9a^7b^5)/(3a^3b^2)]^{-1}$.
158. Review: faktorkan $u^4-256$ dan $12u^2-7u-10$.
159. Review: apa nama bentuk $ax+by=c$ bila $a,b$ tidak keduanya nol?
160. Review: domain $\frac9{x^2+3x-28}$.

## 9. Pembahasan latihan

1. Denominator nol jika $x=\frac{3}{2}$; semua real kecuali nilai itu.
2. Denominator nol jika $x=\frac{4}{3}$; semua real kecuali nilai itu.
3. Denominator nol jika $x=\frac{5}{4}$; semua real kecuali nilai itu.
4. Denominator nol jika $x=\frac{6}{5}$; semua real kecuali nilai itu.
5. Denominator nol jika $x=\frac{7}{6}$; semua real kecuali nilai itu.
6. Denominator nol jika $x=4$; semua real kecuali nilai itu.
7. Denominator nol jika $x=3$; semua real kecuali nilai itu.
8. Denominator nol jika $x=\frac{5}{2}$; semua real kecuali nilai itu.
9. Denominator nol jika $x=\frac{11}{5}$; semua real kecuali nilai itu.
10. Denominator nol jika $x=2$; semua real kecuali nilai itu.
11. Denominator nol jika $x=\frac{13}{2}$; semua real kecuali nilai itu.
12. Denominator nol jika $x=\frac{14}{3}$; semua real kecuali nilai itu.
13. Denominator nol jika $x=\frac{15}{4}$; semua real kecuali nilai itu.
14. Denominator nol jika $x=\frac{16}{5}$; semua real kecuali nilai itu.
15. Produk nol pada $x=2$ atau $x=-5$; keduanya dilarang.
16. Produk nol pada $x=3$ atau $x=-6$; keduanya dilarang.
17. Produk nol pada $x=4$ atau $x=-7$; keduanya dilarang.
18. Produk nol pada $x=5$ atau $x=-8$; keduanya dilarang.
19. Produk nol pada $x=6$ atau $x=-5$; keduanya dilarang.
20. Produk nol pada $x=2$ atau $x=-6$; keduanya dilarang.
21. Produk nol pada $x=3$ atau $x=-7$; keduanya dilarang.
22. Produk nol pada $x=4$ atau $x=-8$; keduanya dilarang.
23. Produk nol pada $x=5$ atau $x=-5$; keduanya dilarang.
24. Produk nol pada $x=6$ atau $x=-6$; keduanya dilarang.
25. Produk nol pada $x=2$ atau $x=-7$; keduanya dilarang.
26. Produk nol pada $x=3$ atau $x=-8$; keduanya dilarang.
27. Produk nol pada $x=4$ atau $x=-5$; keduanya dilarang.
28. Produk nol pada $x=5$ atau $x=-6$; keduanya dilarang.
29. Faktor $(u-2)(u+5)$; domain $u\ne2,-5$.
30. Faktor $(u-3)(u+6)$; domain $u\ne3,-6$.
31. Faktor $(u-4)(u+7)$; domain $u\ne4,-7$.
32. Faktor $(u-5)(u+8)$; domain $u\ne5,-8$.
33. Faktor $(u-2)(u+9)$; domain $u\ne2,-9$.
34. Faktor $(u-3)(u+5)$; domain $u\ne3,-5$.
35. Faktor $(u-4)(u+6)$; domain $u\ne4,-6$.
36. Faktor $(u-5)(u+7)$; domain $u\ne5,-7$.
37. Faktor $(u-2)(u+8)$; domain $u\ne2,-8$.
38. Faktor $(u-3)(u+9)$; domain $u\ne3,-9$.
39. Faktor $(u-4)(u+5)$; domain $u\ne4,-5$.
40. Faktor $(u-5)(u+6)$; domain $u\ne5,-6$.
41. $x\ne0,2,\frac{3}{2}$.
42. $x\ne0,3,\frac{4}{3}$.
43. $x\ne0,4,\frac{5}{4}$.
44. $x\ne0,5,3$.
45. $x\ne0,2,\frac{7}{3}$.
46. $x\ne0,3,2$.
47. $x\ne0,4,\frac{9}{2}$.
48. $x\ne0,5,\frac{10}{3}$.
49. Denominator ≥4>0; domain semua real.
50. Denominator ≥5>0; domain semua real.
51. Denominator ≥6>0; domain semua real.
52. Denominator ≥7>0; domain semua real.
53. Denominator ≥8>0; domain semua real.
54. Denominator ≥9>0; domain semua real.
55. Denominator ≥10>0; domain semua real.
56. Denominator ≥11>0; domain semua real.
57. $\frac{-2x+2}{3x+1}$, $x\ne-\frac{1}{3}$.
58. $\frac{-3x+3}{4x+1}$, $x\ne-\frac{1}{4}$.
59. $\frac{-4x+4}{5x+1}$, $x\ne-\frac{1}{5}$.
60. $\frac{-5x+5}{6x+1}$, $x\ne-\frac{1}{6}$.
61. $\frac{-6x+2}{7x+1}$, $x\ne-\frac{1}{7}$.
62. $\frac{-7x+3}{3x+1}$, $x\ne-\frac{1}{3}$.
63. $\frac{-8x+4}{4x+1}$, $x\ne-\frac{1}{4}$.
64. $\frac{-9x+5}{5x+1}$, $x\ne-\frac{1}{5}$.
65. $\frac{-10x+2}{6x+1}$, $x\ne-\frac{1}{6}$.
66. $\frac{-11x+3}{7x+1}$, $x\ne-\frac{1}{7}$.
67. $\frac{3x+2}{x+3}$, $x\ne-3$.
68. $\frac{4x+3}{x+4}$, $x\ne-4$.
69. $\frac{5x+4}{x+5}$, $x\ne-5$.
70. $\frac{6x+5}{x+6}$, $x\ne-6$.
71. $\frac{7x+6}{x+7}$, $x\ne-7$.
72. $\frac{8x+2}{x+8}$, $x\ne-8$.
73. $\frac{9x+3}{x+9}$, $x\ne-9$.
74. $\frac{10x+4}{x+10}$, $x\ne-10$.
75. $\frac{11x+5}{x+11}$, $x\ne-11$.
76. $\frac{1x^{3}y^{2}}{1}$, $x,y\ne0$.
77. $\frac{1x^{3}y^{2}}{1}$, $x,y\ne0$.
78. $\frac{1x^{3}y^{4}}{1}$, $x,y\ne0$.
79. $\frac{1x^{6}y^{4}}{1}$, $x,y\ne0$.
80. $\frac{3x^{2}y^{6}}{1}$, $x,y\ne0$.
81. $\frac{7x^{2}y^{1}}{3}$, $x,y\ne0$.
82. $\frac{2x^{5}y^{3}}{1}$, $x,y\ne0$.
83. $\frac{9x^{5}y^{3}}{5}$, $x,y\ne0$.
84. $\frac{5x^{1}y^{5}}{1}$, $x,y\ne0$.
85. $\frac{11x^{4}y^{5}}{3}$, $x,y\ne0$.
86. $\frac{3x^{4}y^{2}}{1}$, $x,y\ne0$.
87. $\frac{13x^{4}y^{2}}{5}$, $x,y\ne0$.
88. $\frac{x+6}{x-11}$, $x\ne2,11$.
89. $\frac{x+7}{x-12}$, $x\ne3,12$.
90. $\frac{x+8}{x-13}$, $x\ne4,13$.
91. $\frac{x+9}{x-14}$, $x\ne5,14$.
92. $\frac{x+10}{x-11}$, $x\ne6,11$.
93. $\frac{x+11}{x-12}$, $x\ne2,12$.
94. $\frac{x+12}{x-13}$, $x\ne3,13$.
95. $\frac{x+13}{x-14}$, $x\ne4,14$.
96. $\frac{x+14}{x-11}$, $x\ne5,11$.
97. $\frac{x+15}{x-12}$, $x\ne6,12$.
98. $\frac{x+16}{x-13}$, $x\ne2,13$.
99. $\frac{x+17}{x-14}$, $x\ne3,14$.
100. $\frac{x+18}{x-11}$, $x\ne4,11$.
101. $\frac{x+19}{x-12}$, $x\ne5,12$.
102. $\frac{(x+2)^{2}}{(x-3)^{2}}$, $x\ne-2,3$.
103. $\frac{(x+3)^{2}}{(x-4)^{2}}$, $x\ne-3,4$.
104. $\frac{(x+4)^{2}}{(x-5)^{2}}$, $x\ne-4,5$.
105. $\frac{(x+5)^{5}}{(x-6)^{2}}$, $x\ne-5,6$.
106. $(x+6)^{1}(x-3)^{2}$, $x\ne-6,3$.
107. $\frac{(x+2)^{1}}{(x-4)^{3}}$, $x\ne-2,4$.
108. $\frac{(x+3)^{4}}{(x-5)^{3}}$, $x\ne-3,5$.
109. $\frac{(x+4)^{4}}{(x-6)^{3}}$, $x\ne-4,6$.
110. $(x+5)^{0}(x-3)^{1}$, $x\ne-5,3$.
111. $(x+6)^{3}(x-4)^{1}$, $x\ne-6,4$.
112. $\frac{(x+2)^{3}}{(x-5)^{4}}$, $x\ne-2,5$.
113. $\frac{(x+3)^{3}}{(x-6)^{4}}$, $x\ne-3,6$.
114. Faktor $(x-2)(x+5)$ dan $(x-2)(x-7)$; hasil $\frac{x+5}{x-7}$, $x\ne2,7$.
115. Faktor $(x-3)(x+6)$ dan $(x-3)(x-8)$; hasil $\frac{x+6}{x-8}$, $x\ne3,8$.
116. Faktor $(x-4)(x+7)$ dan $(x-4)(x-9)$; hasil $\frac{x+7}{x-9}$, $x\ne4,9$.
117. Faktor $(x-5)(x+8)$ dan $(x-5)(x-7)$; hasil $\frac{x+8}{x-7}$, $x\ne5,7$.
118. Faktor $(x-2)(x+9)$ dan $(x-2)(x-8)$; hasil $\frac{x+9}{x-8}$, $x\ne2,8$.
119. Faktor $(x-3)(x+5)$ dan $(x-3)(x-9)$; hasil $\frac{x+5}{x-9}$, $x\ne3,9$.
120. Faktor $(x-4)(x+6)$ dan $(x-4)(x-7)$; hasil $\frac{x+6}{x-7}$, $x\ne4,7$.
121. Faktor $(x-5)(x+7)$ dan $(x-5)(x-8)$; hasil $\frac{x+7}{x-8}$, $x\ne5,8$.
122. Faktor $(x-2)(x+8)$ dan $(x-2)(x-9)$; hasil $\frac{x+8}{x-9}$, $x\ne2,9$.
123. Faktor $(x-3)(x+9)$ dan $(x-3)(x-7)$; hasil $\frac{x+9}{x-7}$, $x\ne3,7$.
124. Faktor $(x-4)(x+5)$ dan $(x-4)(x-8)$; hasil $\frac{x+5}{x-8}$, $x\ne4,8$.
125. Faktor $(x-5)(x+6)$ dan $(x-5)(x-9)$; hasil $\frac{x+6}{x-9}$, $x\ne5,9$.
126. Tiga pertama rasional (yang ketiga $1/x^3$ dan domain $x\ne0$); $\sqrt x$ bukan quotient polinomial, terakhir denominator polinomial nol, ekspresi tidak terdefinisi.
127. $(t-7/2)^2=37/4$ memberi larangan $(7\pm\sqrt{37})/2$.
128. $(3x-1)(x+2)$ memberi larangan $1/3,-2$.
129. $x(5x-2)(x+1)$ memberi larangan $0,2/5,-1$.
130. $a\ne0,4,9$.
131. Semua pasangan real kecuali $u=0$ atau $u=3v$.
132. Pertama $x\ne-4$ dengan nilai 0; kedua tidak terdefinisi.
133. Produk silang 63 dan 63; kedua denominator nonnol.
134. $84u^2$ pada kedua silang; $u\ne0$. Bentuk kiri sendiri sah saat 0, kanan tidak.
135. $-x+7$; $x\ne4$.
136. $\frac2{3(x-2)}$, $x\ne2$.
137. 1, $y\ne5,-6$.
138. $-2x^2y^3(x-1)$, $x\ne0,-4$, $y\ne0$.
139. $(a+5)^5$, $a\ne-5$.
140. $\frac{(3u+2)(2u-1)}{(3u-1)(2u-1)}=\frac{3u+2}{3u-1}$, $u\ne1/2,1/3$.
141. $(5a-4)(5a+4)/[(5a+6)(a+2)]$ sebenarnya ekspansi denominator $5a^2+16a+12$, tidak ada faktor bersama; domain $a\ne-6/5,-2$.
142. Numerator $(3x+2y)(4x+y)$, denominator $(3x+2y)^2$; $\frac{4x+y}{3x+2y}$, $3x+2y\ne0$.
143. $-4a^2(a-4)(a+4)/[3a(a-4)(a-3)]=-4a(a+4)/[3(a-3)]$, $a\ne0,4,3$.
144. $(x-5)(x+3)/[-(x-5)(x-3)]=-(x+3)/(x-3)$, $x\ne5,3$.
145. Tidak ada faktor nonkonstan yang sama, ini sudah paling rendah; $x\ne-7$.
146. $2a+5$ dan $-u+2$, domain semua real.
147. $-(3u-8)/8=(-3u+8)/8$, domain semua real; tidak dapat mencoret u atau konstanta 8 dari jumlah.
148. -1 pada $5x\ne2y$.
149. $x^3-x$ dan $x^4-x^2$, $x\ne0$.
150. $a^3+3$, $a\ne0$.
151. $y^3/(y^4+2)$, $y\ne0$.
152. $1/(u+3)$, $u\ne0,-3$.
153. $x^{10}/(4y^{10})$, $x,y\ne0$.
154. $-1\le x<3$.
155. $(3x-2)(2x+1)$ dan $(x+9)^2$.
156. Titik-titik yang memenuhi persamaan, yaitu himpunan solusinya.
157. $1/(3a^4b^3)$, $a,b\ne0$.
158. $(u-4)(u+4)(u^2+16)$; $(3u+2)(4u-5)$.
159. Bentuk standar persamaan linear dua variabel.
160. $(x+7)(x-4)$; $x\ne-7,4$.

## 10. Evaluasi penguasaan (25 soal)

Target 20/25 serta semua syarat denominator asal diperiksa. Tulis langkah faktor, bukan hanya bentuk akhir; jangan melihat kunci dulu. Butir 2, 6, 7, 8, 11, 16, 18, 21, 22 menguji kesalahan kritis domain dan pencoretan.

1. Domain $\frac{2t+3}{5t-8}$.
2. Domain $\frac{4x}{x(x+7)(x-9)}$.
3. Domain $\frac{x+2}{x^2-11x+24}$.
4. Domain $\frac7{4x^2-7x-2}$.
5. Domain $\frac{x-3}{3x^2+7}$.
6. Domain $\frac3{x^2-4x-1}$.
7. Domain $\frac{u+v}{u(2u-v)}$.
8. Tunjukkan kesamaan $\frac{3a}{5}=\frac{9a^2}{15a}$ dengan perkalian silang.
9. Tulis $-\frac{2x-3}{-x+7}$ dengan denominator $x-7$.
10. Reduksi $\frac{21u^5v^3}{35u^2v^2}$.
11. Reduksi $\frac{(x+6)(x-8)}{(x+6)(x+7)}$.
12. Reduksi $\frac{(u-3)^5(u+4)^2}{(u-3)^2(u+4)^4}$.
13. Reduksi $\frac{x^2-9x+14}{x^2-5x+6}$.
14. Reduksi $\frac{10a^2-3a-1}{10a^2-19a+6}$.
15. Reduksi $\frac{16b^2-25}{4b^2+b-5}$.
16. Reduksi $\frac{8x^3(x^2-16)}{-4x(x-4)(x+9)}$.
17. Reduksi $\frac{8a^2+18ab+9b^2}{4a^2+12ab+9b^2}$.
18. Reduksi $\frac{3x-2}{2-3x}$.
19. Reduksi $\frac{12u-18}{-6}$.
20. Reduksi $\frac{x^6-x^4}{x^3}$.
21. Reduksi $\frac{a^3}{a^4+5a^2}$.
22. Apakah $\frac{x+3}{x+8}=3/8$ identitas?
23. Faktorkan $z^4-16$.
24. Sederhanakan $[(5a^{-2}b^3)/(15a^2b^{-3})]^{-1}$.
25. Selesaikan $3\le7x-4<24$.

## 11. Pembahasan evaluasi (buka sesudah selesai)

1. $t\ne8/5$.
2. $x\ne0,-7,9$.
3. $(x-3)(x-8)$; $x\ne3,8$.
4. $(4x+1)(x-2)$; $x\ne-1/4,2$.
5. Semua real.
6. $(x-2)^2=5$ memberi $x\ne2\pm\sqrt5$.
7. $u\ne0$, $2u\ne v$.
8. Kedua silang $45a^2$; $a\ne0$.
9. $\frac{2x-3}{x-7}$, $x\ne7$.
10. $3u^3v/5$, $u,v\ne0$.
11. $(x-8)/(x+7)$, $x\ne-6,-7$.
12. $(u-3)^3/(u+4)^2$, $u\ne3,-4$.
13. $(x-7)(x-2)/[(x-2)(x-3)]=(x-7)/(x-3)$, $x\ne2,3$.
14. $(5a+1)(2a-1)/[(5a-2)(2a-3)]$; tidak ada faktor bersama; $a\ne2/5,3/2$.
15. $(4b-5)(4b+5)/[(4b+5)(b-1)]$; $(4b-5)/(b-1)$, $b\ne-5/4,1$.
16. $-2x^2(x+4)/(x+9)$, $x\ne0,4,-9$.
17. $(2a+3b)(4a+3b)/(2a+3b)^2=(4a+3b)/(2a+3b)$; $2a+3b\ne0$.
18. -1, $x\ne2/3$.
19. $-2u+3$, semua real.
20. $x^3-x$, $x\ne0$.
21. $a/(a^2+5)$, $a\ne0$.
22. Tidak. Ambil x=1, asal 4/9 berbeda dari 3/8. Suku bukan faktor.
23. $(z-2)(z+2)(z^2+4)$.
24. $3a^4/b^6$, $a,b\ne0$.
25. $7\le7x<28$, $1\le x<4$.

## 12. Remediasi dan arah berikutnya

Kesalahan domain: ulangi §§1–3. Kesalahan tanda/perkalian silang: §4. Pencoretan suku: §5; faktorisasi dan syarat nonnol: §6 serta Bab 3.2. Jika review belum dikuasai, kembali ke bab yang tertera. Berikutnya 4.1 B: kali dan bagi ekspresi rasional, yang menambahkan syarat pembagi tidak nol sekaligus domain denominator masing-masing.

Audit: 160 latihan,25 evaluasi,185 pembahasan; 134 pemeriksaan simbolik eksak,402 substitusi pada identitas,122 himpunan larangan real eksak dari denominator sebelum pembatalan. Soal konsep, domain multipeubah, tanda dan review dinilai terpisah. Kelengkapan naskah bukan kelulusan pembaca.
