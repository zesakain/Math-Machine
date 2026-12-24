# Bab 2.4 B / E3 — Penguasaan operasi bertanda, eksponen negatif dan notasi ilmiah

**Sumber akademik:** R2 Ellis–Burzynski *Elementary Algebra* (2009/PDF 2010), §3.1 hlm. 121, §§3.9–3.11 hlm. 170–178, S3 hlm. 179–196 (PDF 129,178–204, Bab 4 mulai hlm. 197). Semua 90 butir suplementasi dan 25 ujian, serta 433 entri jawaban unik (45 suplementasi, semua 25 ujian) diperiksa menurut keluarga.

Referensi isi utama sudah diberikan pada 2.1 A–C dan 2.3 A–C; H33 untuk suplementasi/kompetensi, H6 dan kredit istilah bilangan bertanda, magnitudo, invers, pangkat/eksponen dan notasi ilmiah pada bab tersebut. Penjelasan, soal dan kunci di paket ini baru.

## 1. Tujuh sasaran untuk bisa bekerja mandiri

| Sasaran | Bukti yang diperlukan |
|---|---|
| Bilangan bertanda | Bedakan minus sebagai lawan/tanda/operasi; tentukan lawan dari ekspresi bertingkat |
| Nilai mutlak | Jelaskan definisi jarak dari nol, bentuk per kasus dan tanda yang berada di luar |
| Penjumlahan | Tambah tanda sejenis atau berbeda, nol, lawan, besar/desimal/pecahan |
| Pengurangan | Ubah menjadi tambah invers aditif, lalu lakukan urutan operasi |
| Perkalian/pembagian | Jelaskan alasan tabel tanda, prioritas, pembagi nonnol, evaluasi rumus |
| Eksponen negatif | Tafsirkan sebagai invers, ubah bentuk, pindah faktor, pangkat majemuk dan kelompok dengan domain |
| Notasi ilmiah | Konversi dua arah besar/kecil, normalisasi hasil kali, model besaran, kuadrat |

Tes di akhir tidak hanya menanyakan definisi. Ia memberi operasi campur, model, pangkat negatif pada pembilang dan penyebut, serta notasi ilmiah dengan skala ekstrem. Penjelasan lembut di bab terdahulu tetap menjadi tempat remediasi.

## 2. Ringkasan prinsip dan batas pengetahuan

Bilangan positif $a>0$, negatif $a<0$; nol tak positif dan tak negatif. Lawan $-a$ adalah invers aditif: $a+(-a)=0$, sehingga $-(-a)=a$. Tanda minus pada sebuah simbol tidak menunjukkan nilai pasti negatif: bila $a=-7$, $-a=7$. Ringkasan sumber mengenai tanda tertulis berguna untuk angka bertanda eksplisit, tetapi tidak menggantikan definisi urutan bagi ekspresi dan variabel.

Nilai mutlak $|a|$ adalah jarak dari nol; secara aljabar $a$ jika $a\ge0$ dan $-a$ jika $a<0$. Hasil tidak negatif; tanda **di luar** pagar bisa menghasilkan negatif. Misalnya $-|{-17}|=-17$.

Penjumlahan bertanda sejenis: tambahkan magnitudo dan pertahankan tanda. Jika tanda berbeda, ambil selisih magnitudo dan tanda magnitudo lebih besar; jika sama hasil nol. Ini dapat dijelaskan dengan pasangan lawan yang saling meniadakan. Pengurangan adalah $a-b=a+(-b)$. Untuk $a-(-b)$ hasil $a+b$, tetapi jangan mengubah semua minus sekaligus tanpa mengikuti posisi kurung.

Tanda hasil kali/pembagian nonnol: tanda sama positif, tanda berbeda negatif. Bukti aturan perkalian dari distribusi dan keunikan lawan di 2.1 B; pembagian sama dengan mengalikan invers, yang tandanya sama dengan pembagi. Jika pembilang nol dan denominator nonnol, hasil nol. Nol tidak memiliki invers perkalian. Ini bukan aturan yang bermula dari tabel empat kasus saja; tabel berasal dari hukum operasi.

Eksponen negatif $a^{-n}=1/a^n$ jika $a\ne0$, $n$ integer positif. Jadi $(-2)^{-3}=-1/8$, tetapi $-2^{-2}=-1/4$. Pangkat kelompok memakai $(ab)^n=a^nb^n$ pada domain, $(a^m)^n=a^{mn}$, quotient basis sama mengurangkan eksponen. Dalam hasil akhir boleh menulis pangkat positif saja, dengan memindah faktor melalui garis pecahan **sebagai invers perkalian**, bukan karena tanda eksponen berarti tanda negatif pada nilai.

Notasi ilmiah untuk $a\ne0$ menulis $a=c\times10^k$, $1\le|c|<10$, $k$ integer, menyimpan tanda pada $c$. Bilangan kecil positif punya $k$ negatif, bukan koefisien negatif; bilangan besar dapat memiliki tanda negatif pula.

Nol ditulis sebagai nol, karena tidak ada $c$ nonnol yang memberi nol. Eksponen positif menggeser titik desimal ke kanan saat kembali ke standar, eksponen negatif ke kiri. Dalam perkalian, kalikan koefisien, jumlah pangkat 10, lalu normalisasi; dalam kuadrat, kuadratkan koefisien dan gandakan eksponen. Satuan fisik tidak berpindah hanya karena notasi berubah.

## 3. Empat audit bentuk yang mirip

### Tanda, pagar, kuadrat

```math
-\bigl[|-13|-8\bigr]^2=-(13-8)^2=-25,
```

sedangkan $(-[|-13|-8])^2=(-5)^2=25$. Tanda pertama berada di luar pengkuadratan; yang kedua ikut basis. Cek dengan menulis operasi dalam urutan prioritas.

### Kalkulasi rumus bertanda

Untuk $P=R-C$ dengan $R=1250,C=1475$, hasil $P=-225$. Jika $P$ didefinisikan laba, hasil negatif berarti rugi 225 satuan, bukan laba positif. Untuk $z=(x-u)/s$, $x=17,u=26,s=3$ memberi $z=-3$; $s=0$ selalu tidak sah. Untuk $P=n(n-1)(n-2)$, $n=-2$ memberi $(-2)(-3)(-4)=-24$ (tiga faktor negatif menghasilkan negatif). Ketiga keluarga substitusi menilai tanda dan struktur rumus, bukan model fisik baru.

### Eksponen negatif pada dua sisi

```math
\frac{4a^{-3}b^5}{2a^2b^{-4}}=2a^{-5}b^9=\frac{2b^9}{a^5}
```

untuk $a,b\ne0$. Meskipun bentuk akhir tampak mengizinkan $b=0$, bentuk asal memiliki $b^{-4}$ dalam denominator, jadi tetap dilarang. Contoh kelompok:

```math
\left[\frac{3m^{-2}n^4}{p^3q^{-1}}\right]^{-2}
=\frac{m^4p^6}{9n^8q^2}
```

untuk $m,n,p,q\ne0$. Pangkat negatif luar membalik pecahan; distribusi pangkat dalam membalik setiap faktor sesuai hukum. Semua syarat asal perlu dibawa.

### Normalisasi notasi ilmiah dan kuadrat

$(8.2\times10^{-12})(3\times10^5)=24.6\times10^{-7}=2.46\times10^{-6}$. Menggeser koefisien satu tempat ke kiri berarti menambah eksponen satu. Kuadrat $(6\times10^{-18})^2=36\times10^{-36}=3.6\times10^{-35}$. Kuadrat tidak sama dengan mengalikan koefisien dua. Jika massa tiap partikel model $2.4\times10^{-12}$ g dan ada $7\times10^5$ partikel identik, total $1.68\times10^{-6}$ g. Nilai ini konsekuensi model, bukan klaim pengukuran aktual.

## 4. Menyiapkan evaluasi

Tingkat awal menekankan lawan dan pagar; tingkat operasi menggabungkan tanda, pembagi serta rumus. Pangkat memerlukan salinan domain sebelum penyederhanaan. Notasi ilmiah membutuhkan dua cek: koefisien sudah normal dan besar relatif masuk akal.

Misalnya hasil kali dua bilangan lebih kecil dari 1 tidak mungkin mencapai orde $10^{+80}$. Beri tanda $\approx$ hanya saat membulatkan; mempertahankan angka semua digit dari model eksak tidak boleh disalahartikan sebagai presisi alat ukur.

## 5. Latihan tambahan (138 soal)

### Tingkat I — Lawan dan nilai mutlak

1. Cari lawan dari $-4$ dan tentukan $-(-(-4))$.
2. Cari lawan dari $5$ dan tentukan $-(-(5))$.
3. Cari lawan dari $-6$ dan tentukan $-(-(-6))$.
4. Cari lawan dari $7$ dan tentukan $-(-(7))$.
5. Cari lawan dari $-8$ dan tentukan $-(-(-8))$.
6. Cari lawan dari $9$ dan tentukan $-(-(9))$.
7. Cari lawan dari $-10$ dan tentukan $-(-(-10))$.
8. Cari lawan dari $11$ dan tentukan $-(-(11))$.
9. Cari lawan dari $-12$ dan tentukan $-(-(-12))$.
10. Cari lawan dari $13$ dan tentukan $-(-(13))$.
11. Hitung $- [|- 5|-2]^2$.
12. Hitung $- [|- 6|-3]^2$.
13. Hitung $- [|- 7|-4]^2$.
14. Hitung $- [|- 8|-5]^2$.
15. Hitung $- [|- 9|-6]^2$.
16. Hitung $- [|- 10|-2]^2$.
17. Hitung $- [|- 11|-3]^2$.
18. Hitung $- [|- 12|-4]^2$.
19. Hitung $- [|- 13|-5]^2$.
20. Hitung $- [|- 14|-6]^2$.
21. Hitung $- [|- 15|-2]^2$.
22. Hitung $- [|- 16|-3]^2$.
### Tingkat II — Operasi bertanda dan quotient

23. Hitung $-3+(-7)-(-2)+2$.
24. Hitung $-4+(-8)-(-3)+3$.
25. Hitung $-5+(-9)-(-4)+4$.
26. Hitung $-6+(-10)-(-5)+2$.
27. Hitung $-7+(-11)-(-2)+3$.
28. Hitung $-3+(-12)-(-3)+4$.
29. Hitung $-4+(-13)-(-4)+2$.
30. Hitung $-5+(-14)-(-5)+3$.
31. Hitung $-6+(-15)-(-2)+4$.
32. Hitung $-7+(-16)-(-3)+2$.
33. Hitung $-3+(-17)-(-4)+3$.
34. Hitung $-4+(-18)-(-5)+4$.
35. Hitung $\frac{(-3)(-2)-1}{-2}$.
36. Hitung $\frac{(-4)(-3)-2}{-3}$.
37. Hitung $\frac{(-5)(-4)-3}{-4}$.
38. Hitung $\frac{(-6)(-5)-4}{-2}$.
39. Hitung $\frac{(-7)(-6)-1}{-3}$.
40. Hitung $\frac{(-8)(-2)-2}{-4}$.
41. Hitung $\frac{(-9)(-3)-3}{-2}$.
42. Hitung $\frac{(-10)(-4)-4}{-3}$.
43. Hitung $\frac{(-11)(-5)-1}{-4}$.
44. Hitung $\frac{(-12)(-6)-2}{-2}$.
45. Hitung $\frac{(-13)(-2)-3}{-3}$.
46. Hitung $\frac{(-14)(-3)-4}{-4}$.
### Tingkat III — Eksponen negatif dan pangkat majemuk

47. Gunakan eksponen positif: $3x^{-1}y^{2}$.
48. Gunakan eksponen positif: $4x^{-2}y^{3}$.
49. Gunakan eksponen positif: $5x^{-3}y^{4}$.
50. Gunakan eksponen positif: $6x^{-4}y^{5}$.
51. Gunakan eksponen positif: $7x^{-1}y^{6}$.
52. Gunakan eksponen positif: $8x^{-2}y^{2}$.
53. Gunakan eksponen positif: $9x^{-3}y^{3}$.
54. Gunakan eksponen positif: $10x^{-4}y^{4}$.
55. Gunakan eksponen positif: $11x^{-1}y^{5}$.
56. Gunakan eksponen positif: $12x^{-2}y^{6}$.
57. Sederhanakan $\frac{2x^{-2}y^{1}}{2x^{1}y^{-3}}$ dengan eksponen positif.
58. Sederhanakan $\frac{3x^{-3}y^{2}}{3x^{2}y^{-4}}$ dengan eksponen positif.
59. Sederhanakan $\frac{4x^{-4}y^{3}}{4x^{3}y^{-5}}$ dengan eksponen positif.
60. Sederhanakan $\frac{5x^{-5}y^{1}}{5x^{4}y^{-6}}$ dengan eksponen positif.
61. Sederhanakan $\frac{6x^{-6}y^{2}}{2x^{1}y^{-7}}$ dengan eksponen positif.
62. Sederhanakan $\frac{7x^{-2}y^{3}}{3x^{2}y^{-3}}$ dengan eksponen positif.
63. Sederhanakan $\frac{8x^{-3}y^{1}}{4x^{3}y^{-4}}$ dengan eksponen positif.
64. Sederhanakan $\frac{9x^{-4}y^{2}}{5x^{4}y^{-5}}$ dengan eksponen positif.
65. Sederhanakan $\frac{10x^{-5}y^{3}}{2x^{1}y^{-6}}$ dengan eksponen positif.
66. Sederhanakan $\frac{11x^{-6}y^{1}}{3x^{2}y^{-7}}$ dengan eksponen positif.
67. Sederhanakan $\frac{12x^{-2}y^{2}}{4x^{3}y^{-3}}$ dengan eksponen positif.
68. Sederhanakan $\frac{13x^{-3}y^{3}}{5x^{4}y^{-4}}$ dengan eksponen positif.
69. Gunakan pangkat positif $\left(\frac{x^{-2}y^{1}}{1z^{-2}}\right)^{-2}$.
70. Gunakan pangkat positif $\left(\frac{x^{-3}y^{2}}{2z^{-3}}\right)^{-2}$.
71. Gunakan pangkat positif $\left(\frac{x^{-4}y^{3}}{3z^{-4}}\right)^{-2}$.
72. Gunakan pangkat positif $\left(\frac{x^{-5}y^{1}}{4z^{-2}}\right)^{-2}$.
73. Gunakan pangkat positif $\left(\frac{x^{-2}y^{2}}{5z^{-3}}\right)^{-2}$.
74. Gunakan pangkat positif $\left(\frac{x^{-3}y^{3}}{1z^{-4}}\right)^{-2}$.
75. Gunakan pangkat positif $\left(\frac{x^{-4}y^{1}}{2z^{-2}}\right)^{-2}$.
76. Gunakan pangkat positif $\left(\frac{x^{-5}y^{2}}{3z^{-3}}\right)^{-2}$.
77. Gunakan pangkat positif $\left(\frac{x^{-2}y^{3}}{4z^{-4}}\right)^{-2}$.
78. Gunakan pangkat positif $\left(\frac{x^{-3}y^{1}}{5z^{-2}}\right)^{-2}$.
### Tingkat IV — Notasi ilmiah dan normalisasi

79. Tulis 12340 dalam notasi ilmiah.
80. Tulis 0.0001305 dalam notasi ilmiah.
81. Tulis 1376000 dalam notasi ilmiah.
82. Tulis 0.000001447 dalam notasi ilmiah.
83. Tulis 151800000 dalam notasi ilmiah.
84. Tulis 0.00000001589 dalam notasi ilmiah.
85. Tulis 16600000000 dalam notasi ilmiah.
86. Tulis 0.0000000001731 dalam notasi ilmiah.
87. Tulis 1802000000000 dalam notasi ilmiah.
88. Tulis 0.000000000001873 dalam notasi ilmiah.
89. Tulis 194400000000000 dalam notasi ilmiah.
90. Tulis 0.00000000000002015 dalam notasi ilmiah.
91. Tulis $2.35\times10^{5}$ dalam bentuk biasa.
92. Tulis $2.52\times10^{-4}$ dalam bentuk biasa.
93. Tulis $2.69\times10^{7}$ dalam bentuk biasa.
94. Tulis $2.86\times10^{-6}$ dalam bentuk biasa.
95. Tulis $3.03\times10^{9}$ dalam bentuk biasa.
96. Tulis $3.20\times10^{-8}$ dalam bentuk biasa.
97. Tulis $3.37\times10^{11}$ dalam bentuk biasa.
98. Tulis $3.54\times10^{-10}$ dalam bentuk biasa.
99. Tulis $3.71\times10^{13}$ dalam bentuk biasa.
100. Tulis $3.88\times10^{-12}$ dalam bentuk biasa.
101. Hitung $(1.3\times10^{-3})(2.1\times10^{9})$.
102. Hitung $(1.6\times10^{7})(2.3\times10^{-7})$.
103. Hitung $(1.9\times10^{-5})(2.5\times10^{-6})$.
104. Hitung $(2.2\times10^{9})(2.7\times10^{15})$.
105. Hitung $(2.5\times10^{-7})(2.9\times10^{-4})$.
106. Hitung $(2.8\times10^{11})(3.1\times10^{-3})$.
107. Hitung $(3.1\times10^{-9})(3.3\times10^{21})$.
108. Hitung $(3.4\times10^{13})(3.5\times10^{-1})$.
109. Hitung $(3.7\times10^{-11})(3.7\times10^{0})$.
110. Hitung $(4.0\times10^{15})(3.9\times10^{27})$.
111. Hitung $(4.3\times10^{-13})(4.1\times10^{2})$.
112. Hitung $(4.6\times10^{17})(4.3\times10^{3})$.
### Latihan silang — Rumus, operasi, tanda dan skala

113. Temukan lawan $-7/12$, $-(-9)$ dan $k$.
114. Hitung $-|0|$ serta $-(-|-19|)$.
115. Hitung $-7.35+2.14$ dan $-2/3-(-5/7)$.
116. Hitung $-14+(-19)$ dan $18-(-11)$.
117. Hitung $4(-3)$, $(-4)(-7)$, $(-32)/8$, $(-45)/(-9)$.
118. Hitung $-2(-5+3)-7$ dibagi $6(-1)-(-2)$.
119. Hitung $0-7(-3)(-2)$.
120. $P=R-C$, $R=7800,C=8100$. Tentukan $P$.
121. $z=(x-u)/s$, $x=19,u=34,s=5$.
122. $P=n(n-1)(n-2)$, $n=-4$.
123. Ubah $a^{-1}$, $b^{-7}$, $(-3)^{-2}$ menjadi eksponen positif.
124. Ubah $3^{-2}a^{-4}b^7$ menjadi eksponen positif.
125. Ubah $(u+8)^{-4}$ dan $1/(u-5)^{-3}$.
126. Sederhanakan $2(x-2)^{-3}x^4y^{-5}z^{-2}(3x+1)^2(x+7)^{-1}$.
127. Sederhanakan $\frac{3^{-2}a^{-4}b^{-7}c^2}{x^3y^{-2}z^{-5}}$.
128. Sederhanakan $\frac{(z-4)^{-3}}{(z+2)^{-5}}$.
129. Sederhanakan $\frac{-24x^4y^{-3}z^{-5}}{-6x^{-2}y^{-7}z^{-5}}$.
130. Sederhanakan $(c^{-3})^{-2}$ dan $(u^{-1})^{-1}$.
131. Sederhanakan $(x^2y^{-5}z^{-3})^{-4}$.
132. Sederhanakan $(x^{-4}/y^{-2})^{-3}$.
133. Sederhanakan $\left(\frac{3a^{-3}b^{-4}c^2}{u^{-5}v^4w}\right)^{-3}$.
134. Tulis -0.00000000000345 dalam notasi ilmiah.
135. Tulis $7.03\times10^{19}$ biasa.
136. Hitung $(7\times10^{-10})^2$ dalam ilmiah.
137. Hitung $(1.2\times10^{-5})(9.06\times10^{-9})$.
138. Jika jumlah unit $3.2\times10^9$ dan massa per unit $4\times10^{-6}$ g, cari massa total model.

## 6. Pembahasan latihan tambahan

1. Lawan 4; lawan dua kali kembali -4.
2. Lawan -5; lawan dua kali kembali 5.
3. Lawan 6; lawan dua kali kembali -6.
4. Lawan -7; lawan dua kali kembali 7.
5. Lawan 8; lawan dua kali kembali -8.
6. Lawan -9; lawan dua kali kembali 9.
7. Lawan 10; lawan dua kali kembali -10.
8. Lawan -11; lawan dua kali kembali 11.
9. Lawan 12; lawan dua kali kembali -12.
10. Lawan -13; lawan dua kali kembali 13.
11. $-(5-2)^2=-9$.
12. $-(6-3)^2=-9$.
13. $-(7-4)^2=-9$.
14. $-(8-5)^2=-9$.
15. $-(9-6)^2=-9$.
16. $-(10-2)^2=-64$.
17. $-(11-3)^2=-64$.
18. $-(12-4)^2=-64$.
19. $-(13-5)^2=-64$.
20. $-(14-6)^2=-64$.
21. $-(15-2)^2=-169$.
22. $-(16-3)^2=-169$.
23. Ubah pengurangan lawan: $-3-7+2+2=-6$.
24. Ubah pengurangan lawan: $-4-8+3+3=-6$.
25. Ubah pengurangan lawan: $-5-9+4+4=-6$.
26. Ubah pengurangan lawan: $-6-10+5+2=-9$.
27. Ubah pengurangan lawan: $-7-11+2+3=-13$.
28. Ubah pengurangan lawan: $-3-12+3+4=-8$.
29. Ubah pengurangan lawan: $-4-13+4+2=-11$.
30. Ubah pengurangan lawan: $-5-14+5+3=-11$.
31. Ubah pengurangan lawan: $-6-15+2+4=-15$.
32. Ubah pengurangan lawan: $-7-16+3+2=-18$.
33. Ubah pengurangan lawan: $-3-17+4+3=-13$.
34. Ubah pengurangan lawan: $-4-18+5+4=-13$.
35. Pembilang 5, penyebut -2, hasil $\frac{-5}{2}$.
36. Pembilang 10, penyebut -3, hasil $\frac{-10}{3}$.
37. Pembilang 17, penyebut -4, hasil $\frac{-17}{4}$.
38. Pembilang 26, penyebut -2, hasil $-13$.
39. Pembilang 41, penyebut -3, hasil $\frac{-41}{3}$.
40. Pembilang 14, penyebut -4, hasil $\frac{-7}{2}$.
41. Pembilang 24, penyebut -2, hasil $-12$.
42. Pembilang 36, penyebut -3, hasil $-12$.
43. Pembilang 54, penyebut -4, hasil $\frac{-27}{2}$.
44. Pembilang 70, penyebut -2, hasil $-35$.
45. Pembilang 23, penyebut -3, hasil $\frac{-23}{3}$.
46. Pembilang 38, penyebut -4, hasil $\frac{-19}{2}$.
47. $\frac{3y^{2}}{x^{1}}$, $x\ne0$.
48. $\frac{4y^{3}}{x^{2}}$, $x\ne0$.
49. $\frac{5y^{4}}{x^{3}}$, $x\ne0$.
50. $\frac{6y^{5}}{x^{4}}$, $x\ne0$.
51. $\frac{7y^{6}}{x^{1}}$, $x\ne0$.
52. $\frac{8y^{2}}{x^{2}}$, $x\ne0$.
53. $\frac{9y^{3}}{x^{3}}$, $x\ne0$.
54. $\frac{10y^{4}}{x^{4}}$, $x\ne0$.
55. $\frac{11y^{5}}{x^{1}}$, $x\ne0$.
56. $\frac{12y^{6}}{x^{2}}$, $x\ne0$.
57. $1\frac{y^{4}}{x^{3}}$, $x,y\ne0$.
58. $1\frac{y^{6}}{x^{5}}$, $x,y\ne0$.
59. $1\frac{y^{8}}{x^{7}}$, $x,y\ne0$.
60. $1\frac{y^{7}}{x^{9}}$, $x,y\ne0$.
61. $3\frac{y^{9}}{x^{7}}$, $x,y\ne0$.
62. $\frac{7}{3}\frac{y^{6}}{x^{4}}$, $x,y\ne0$.
63. $2\frac{y^{5}}{x^{6}}$, $x,y\ne0$.
64. $\frac{9}{5}\frac{y^{7}}{x^{8}}$, $x,y\ne0$.
65. $5\frac{y^{9}}{x^{6}}$, $x,y\ne0$.
66. $\frac{11}{3}\frac{y^{8}}{x^{8}}$, $x,y\ne0$.
67. $3\frac{y^{5}}{x^{5}}$, $x,y\ne0$.
68. $\frac{13}{5}\frac{y^{7}}{x^{7}}$, $x,y\ne0$.
69. $\frac{1x^{4}}{y^{2}z^{4}}$, $x,y,z\ne0$.
70. $\frac{4x^{6}}{y^{4}z^{6}}$, $x,y,z\ne0$.
71. $\frac{9x^{8}}{y^{6}z^{8}}$, $x,y,z\ne0$.
72. $\frac{16x^{10}}{y^{2}z^{4}}$, $x,y,z\ne0$.
73. $\frac{25x^{4}}{y^{4}z^{6}}$, $x,y,z\ne0$.
74. $\frac{1x^{6}}{y^{6}z^{8}}$, $x,y,z\ne0$.
75. $\frac{4x^{8}}{y^{2}z^{4}}$, $x,y,z\ne0$.
76. $\frac{9x^{10}}{y^{4}z^{6}}$, $x,y,z\ne0$.
77. $\frac{16x^{4}}{y^{6}z^{8}}$, $x,y,z\ne0$.
78. $\frac{25x^{6}}{y^{2}z^{4}}$, $x,y,z\ne0$.
79. $1.234\times10^{4}$.
80. $1.305\times10^{-4}$.
81. $1.376\times10^{6}$.
82. $1.447\times10^{-6}$.
83. $1.518\times10^{8}$.
84. $1.589\times10^{-8}$.
85. $1.660\times10^{10}$.
86. $1.731\times10^{-10}$.
87. $1.802\times10^{12}$.
88. $1.873\times10^{-12}$.
89. $1.944\times10^{14}$.
90. $2.015\times10^{-14}$.
91. 235000.
92. 0.000252.
93. 26900000.
94. 0.00000286.
95. 3030000000.
96. 0.0000000320.
97. 337000000000.
98. 0.000000000354.
99. 37100000000000.
100. 0.00000000000388.
101. $2.73\times10^{6}$ setelah normalisasi.
102. $3.68\times10^{0}$ setelah normalisasi.
103. $4.75\times10^{-11}$ setelah normalisasi.
104. $5.94\times10^{24}$ setelah normalisasi.
105. $7.25\times10^{-11}$ setelah normalisasi.
106. $8.68\times10^{8}$ setelah normalisasi.
107. $1.023\times10^{13}$ setelah normalisasi.
108. $1.190\times10^{13}$ setelah normalisasi.
109. $1.369\times10^{-10}$ setelah normalisasi.
110. $1.560\times10^{43}$ setelah normalisasi.
111. $1.763\times10^{-10}$ setelah normalisasi.
112. $1.978\times10^{21}$ setelah normalisasi.
113. $7/12,-9,-k$. Tanpa nilai $k$, tanda terakhir tidak pasti.
114. 0 dan 19.
115. $-5.21$ dan $1/21$.
116. -33 dan 29.
117. -12,28,-4,5.
118. Pembilang -3, penyebut -4, hasil 3/4.
119. $0-42=-42$.
120. -300, rugi 300 jika P ditafsirkan laba.
121. -3.
122. $(-4)(-5)(-6)=-120$.
123. $1/a,1/b^7,1/9$; $a,b\ne0$.
124. $b^7/(9a^4)$, $a\ne0$.
125. $1/(u+8)^4$ dengan $u\ne-8$; $(u-5)^3$ dengan $u\ne5$.
126. $\frac{2x^4(3x+1)^2}{(x-2)^3y^5z^2(x+7)}$, $x\ne2,-7$ dan $y,z\ne0$.
127. $\frac{c^2y^2z^5}{9a^4b^7x^3}$, $a,b,x,y,z\ne0$.
128. $(z+2)^5/(z-4)^3$, $z\ne4,-2$.
129. $4x^6y^4$, $x,y,z\ne0$.
130. $c^6,u$ dengan basis nonnol.
131. $y^{20}z^{12}/x^8$, $x,y,z\ne0$.
132. $x^{12}/y^6$, $x,y\ne0$.
133. $a^9b^{12}v^{12}w^3/(27c^6u^{15})$, semua peubah nonnol.
134. $-3.45\times10^{-12}$.
135. 70300000000000000000.
136. $4.9\times10^{-19}$.
137. $1.0872\times10^{-13}$.
138. $1.28\times10^4$ g.

## 7. Ujian kompetensi (25 soal)

Target 20/25 serta penjelasan tanpa kesalahan kritis pada tanda di luar kuadrat, penyebut nonnol dan domain pangkat negatif/nol (butir 3, 5, 10–20). Kerjakan tanpa kunci dahulu, tulis bentuk eksak atau notasi ilmiah yang ternormalisasi sesuai perintah.

1. Hitung $-\{-[-(-7)]\}$.
2. Hitung $-|-18|$.
3. Hitung $-[|-16|-11]^2$.
4. Hitung $-4(-7)+5(-6)-|-9|$.
5. Hitung $\frac{4(-7)-(-3)(-2-6)}{(-2)(-4)}$.
6. Hitung $-|8|-3^2+(-3)^2$.
7. Hitung $\frac{-5(4)(-3)}{-(-7-5)}$.
8. Hitung $\frac{-4[(-3-2)(-2)]}{-2(8-3)}$.
9. $z=(x-u)/s$, $x=18,u=39,s=7$.
10. Ubah $-\frac1{(-4)^{-3}}$ menjadi nilai eksak.
11. Sederhanakan $\frac{6x^4y^{-3}}{z^{-5}}$.
12. Sederhanakan $3^{-2}m^5(n-6)^{-4}$.
13. Sederhanakan $5a^{-4}(3a^{-7})$.
14. Sederhanakan $\frac{4^{-1}x^3y^{-4}x^{-2}}{xy^{-4}}$.
15. Sederhanakan $\frac{(k-4)^3(k-4)^{-7}}{(k-4)^2(k-4)^1}$.
16. Sederhanakan $\frac{(y+2)^2(y-5)^3}{(y+2)^6(y-5)^{-4}}$.
17. Sederhanakan $\frac{(5^{-4})(5^3)(5^{-7})}{(5^{-2})(5^{-6})}$.
18. Sederhanakan $(a^5)^{-2}$.
19. Sederhanakan $[m^4r^{-3}n^{-2}s^5]^{-3}$.
20. Sederhanakan $(c^0)^{-4}$.
21. Tulis 0.0000732 dalam ilmiah.
22. Tulis $6.08\times10^7$ biasa.
23. Hitung $(4\times10^6)(3\times10^{-3})$.
24. Hitung $(8\times10^{-14})^2$.
25. Jika $k$ negatif integer, apa tanda $-k$?

## 8. Pembahasan ujian (buka sesudah selesai)

1. Dari dalam: $-(-7)=7$, $-[7]=-7$, $-\{-7\}=7$. Jadi 7.
2. -18.
3. -25.
4. $28-30-9=-11$.
5. $(-28-24)/8=-13/2$.
6. -8.
7. 60/12=5.
8. -40/(-10)=4.
9. -3.
10. 64 (invers dari $-1/64$ dengan tanda minus luar).
11. $6x^4z^5/y^3$, $y,z\ne0$.
12. $m^5/[9(n-6)^4]$, $n\ne6$.
13. $15/a^{11}$, $a\ne0$.
14. $1/4$, $x,y\ne0$.
15. $1/(k-4)^7$, $k\ne4$.
16. $(y-5)^7/(y+2)^4$, $y\ne-2,5$.
17. $5^{-8}/5^{-8}=1$.
18. $1/a^{10}$, $a\ne0$.
19. $r^9n^6/(m^{12}s^{15})$, semua peubah nonnol.
20. 1 jika $c\ne0$.
21. $7.32\times10^{-5}$.
22. 60800000.
23. $1.2\times10^4$.
24. $6.4\times10^{-27}$.
25. Positif.

## 9. Rute remediasi dan audit

- Butir 1–3: 2.1 A, baca tanda dan nilai mutlak, cek cakupan kuadrat.
- Butir 4–9: 2.1 B–C, operasi bertanda dan rumus, domain pembagi.
- Butir 10–20: 2.3 B, invers, kekuatan majemuk dan pengecualian domain.
- Butir 21–25: 2.3 C, konversi, normalisasi dan tanda eksponen versus tanda bilangan.

Audit paket: 138 latihan tambahan, 25 soal evaluasi, 163 pembahasan, 166 cek simbolik/numerik eksak, 498 substitusi eksak, serta tinjauan narasi, tanda, unit model, domain dan normalisasi. Paket lengkap menurut keluarga sumber; penguasaan seorang pembaca tetap harus diuji.
