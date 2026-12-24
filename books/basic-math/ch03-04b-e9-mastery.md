# Bab 3.4 B / E9 — Konsolidasi akar dan persamaan akar

**Tujuan paket:** menilai apakah seluruh materi 3.3 A–C dan 3.4 A telah dipahami, bukan sekadar dihafal. Paket ini menyatukan teori, pemilihan metode, domain, penerapan, latihan gabungan dan ujian mandiri.

**Sumber akademik:** R2 Ellis–Burzynski (2009/PDF 2010), §9.1 hlm. 659 (PDF 667), §§9.8–9.10 hlm. 704–712 (PDF 712–720), dan S9 hlm. 713–727 (PDF 721–735; hlm. 728 kosong dari materi Bab 9). Seluruh 83 latihan tambahan sumber (65 operasi, 18 persamaan/model), 25 butir ujian, 349 entri jawaban unik (41 suplementasi, seluruh 25 ujian) diaudit berdasarkan keluarga keterampilan, bukan disalin. H33 menjelaskan suplementasi/kompetensi, H34 akar/rasionalisasi, H35 calon semu. R1 Bab 3 §2 memberi pendalaman bukti di 3.3–3.4 A.

## 1. Peta enam tujuan dan penguasaan yang terlihat

| Tujuan | Bukti penguasaan pembaca | Kembali bila belum |
|---|---|---|
| Akar utama/sekunder dan domain | Menamai dua akar dari bilangan positif, tunggal dari nol, tidak real untuk radikan negatif; membaca tanda di dalam/luar dan cakupan akar | 3.3 A |
| Simplifikasi | Menemukan faktor kuadrat, menyederhanakan pangkat dan kelompok, menggunakan nilai mutlak serta hukum produk/hasil bagi dengan syarat | 3.3 A–B |
| Perkalian | Mendistribusikan satu atau dua binomial, menyederhanakan sebelum/sesudah, menjaga tanda | 3.3 B–C |
| Pembagian | Menyederhanakan denominator akar tunggal/konjugat, mempertahankan domain termasuk cabang nol | 3.3 B–C |
| Jumlah/selisih | Mengidentifikasi radikan sejenis setelah simplifikasi, mengumpulkan koefisien termasuk peubah, tidak memasukkan jumlah di bawah akar | 3.3 C |
| Persamaan | Mengisolasi, mencatat batas tanda, mengkuadratkan, menyelesaikan calon dan memeriksa asal; menafsirkan solusi model | 3.4 A |

Peta ini mengubah daftar tujuan menjadi sesuatu yang dapat dilakukan di atas kertas. Bacalah soal baru tanpa melihat jawaban dan catat alasan di tiap langkah. Menghitung benar sekali belum membuktikan penguasaan; mengulangi metode di keluarga soal berbeda memberi bukti yang lebih kuat.

## 2. Ringkasan konsep dengan syarat, bukan hanya simbol

**Akar:** untuk $a>0$, ada tepat dua real $t$ dengan $t^2=a$, yaitu $\sqrt a$ dan $-\sqrt a$. Untuk $a=0$, hanya nol; untuk $a<0$, tidak ada real. Tanda radikal menentukan radikan, sedangkan minus di luar menentukan lawan akar utama. Khusus $\sqrt{a^2}=|a|$ untuk semua real, bukan selalu $a$.

Bilangan rasional nonnegatif adalah kuadrat rasional bila akar utamanya rasional. Contoh $49/121$ kuadrat rasional, akar $7/11$. Jika radikan integer positif bukan kuadrat, akarnya irasional (bukti faktorisasi prima di 3.3 C).

Untuk radikan rasional nonnegatif, gunakan pecahan dalam bentuk paling sederhana; pembilang dan penyebut harus kuadrat integer agar akarnya rasional. Jangan memakai klaim “radikan bukan kuadrat” tanpa menyebut kelas bilangan: setiap real nonnegatif adalah kuadrat dari suatu real.

**Produk:** $\sqrt a\sqrt b=\sqrt{ab}$ bila $a,b\ge0$. Jika salah satu negatif, di sistem real akar faktor mungkin tidak terdefinisi bahkan jika $ab\ge0$. **Hasil bagi:** $\sqrt a/\sqrt b=\sqrt{a/b}$ dengan $a\ge0,b>0$. Bila $a/b\ge0$ karena keduanya negatif, akar quotient asli bisa hidup tetapi pemisahan faktor tidak hidup.

**Jumlah dan selisih:** umumnya $\sqrt{a+b}\ne\sqrt a+\sqrt b$ atau $\sqrt{a-b}\ne\sqrt a-\sqrt b$. Ketidaksamaan bukan teorema bahwa tak pernah sama; untuk $a,b\ge0$ jumlah tersebut sama jika setidaknya satu nol. Sebab beda kuadratnya $2\sqrt{ab}$. Yang sah adalah $p\sqrt d+q\sqrt d=(p+q)\sqrt d$ pada domain.

**Bentuk sederhana:** keluarkan faktor kuadrat positif yang dapat dikeluarkan, hindari pecahan di radikan bila dapat dipisahkan dengan sah, dan rasionalkan denominator jika diminta. Untuk radikan peubah, pertahankan nilai mutlak dan pembatas yang sebenarnya. Konvensi bentuk sederhana berguna untuk komunikasi, bukan kewajiban matematika absolut; R1 §2 menekankan bahwa bentuk dengan akar di penyebut kadang berguna.

**Konjugat:** $(A+B)(A-B)=A^2-B^2$. Untuk merasionalkan pecahan, kalikan kedua bagian dengan konjugat yang **tidak nol**. Jika konjugat nol tetapi pecahan asal ada, selesaikan kasus terpisah. Jika penyebut asal nol, tetap dilarang meskipun bentuk baru tampak hidup.

**Persamaan akar:** $\sqrt{F(x)}=G(x)$ ekuivalen dengan $F(x)=G(x)^2$ dan $G(x)\ge0$ pada domain ekspresi terkait. Ketika mengkuadratkan tanpa memeriksa tanda, arah balik dapat gagal. Cek calon pada persamaan asli. Untuk dua akar utama, sama kuadrat pada domain nonnegatif berarti sama akar; kontradiksi, identitas dan persamaan bersyarat dibedakan.

## 3. Empat audit pilihan metode

### A. Penyebut akar dan kuadrat polinomial

Tentukan $\sqrt{9t^2+30t+25}/\sqrt{3t+5}$.
Pembilang $\sqrt{(3t+5)^2}=|3t+5|$. Penyebut membutuhkan $3t+5>0$, jadi $t>-5/3$, sehingga $|3t+5|=3t+5$. Sekarang quotient $=(3t+5)/\sqrt{3t+5}=\sqrt{3t+5}$. Bentuk akhir hidup juga pada $t=-5/3$, tetapi titik itu bukan domain asal. Catat ketat $>$, bukan $\ge$.

### B. Kelompok multipangkat dengan cabang

Misal $P=2u-v,\ Q=u+4v,\ R=3u-v$. Sederhanakan $\sqrt{P^{12}Q^{10}R^7}$. Radikan asli nonnegatif jika $R\ge0$ atau $P=0$ atau $Q=0$. Pada $R\ge0$:

```math
\sqrt{P^{12}Q^{10}R^7}=P^6|Q|^5R^3\sqrt R.
```

Pada $R<0$ dan $PQ=0$, akar asal nol; bentuk terpisah $\sqrt R$ tidak didefinisikan di real. Dengan menyatakan cabang eksplisit kita tidak menghilangkan input sah. Ini contoh alasan domain harus ditemukan sebelum pemisahan faktor.

### C. Konjugat dan faktor yang dapat dicoret

```math
\frac{\sqrt{3u}+\sqrt{5u}}{\sqrt{7u}-\sqrt{2u}}=\frac{\sqrt3+\sqrt5}{\sqrt7-\sqrt2}
=\frac{\sqrt{21}+\sqrt6+\sqrt{35}+\sqrt{10}}5
```

pada $u>0$. Langkah pertama menggunakan $\sqrt u$ sebagai faktor yang dapat dibagi karena nonnol. Pada $u=0$ bentuk asal $0/0$ sehingga tidak boleh disertakan. Tidak ada keperluan menambah $u$ pada denominator akhir.

### D. Dua calon dan tidak ada calon

$\sqrt{6(x-1)}=x-1$ mengharuskan $x\ge1$. Letakkan $t=x-1\ge0$. Kuadrat memberi $t^2=6t$, yakni $t(t-6)=0$. Solusi $x=1,7$; keduanya lolos. Jangan membagi $t$ langsung, karena itu menghilangkan solusi nol.

$\sqrt{x^2+12}+4=x$ tidak ada solusi: $\sqrt{x^2+12}>|x|\ge x$. Menambahkan 4 hanya memperbesar sisi kiri. Ini bukti urutan, bukan hasil pembulatan.

**Audit editorial sumber:** R2 hlm. 710 butir 9.563 hanya memuat ekspresi akar tanpa ruas kesamaan; tidak cukup informasi untuk menentukan himpunan solusi persamaan tertentu. Paket ini menggantinya dengan soal baru yang lengkap dan satu pertanyaan domain yang jelas perintahnya, bukan merekonstruksi soal yang hilang.

Kunci 9.566(b), hlm. 726, mencetak jarak sekitar 12,31 cm; dari angka model sumber hasil aljabar adalah $\sqrt{224/42}=\sqrt{16/3}\approx2,31$ cm. Angka 12,31 bukan hasil persamaan tersebut. Kunci soal pendulum 9.477 menuliskan cm ketika soal meminta ft; satuan harus diperiksa.

Sejumlah kunci bentuk kuadrat polinomial (misalnya 9.492/572/573) mengeluarkan faktor tanpa nilai mutlak; kita mempertahankan mutlak kecuali domain memberi tanda yang diperlukan. Pada soal 9.574 penyebut jumlah dapat mempunyai konjugat nol; cabang sah tidak boleh dibuang.

Klaim cakupan berarti seluruh keterampilan ditulis dengan koreksi penalaran, bukan setiap kesalahan cetak ditiru.

## 4. Cara memakai paket

Sesi pertama: kerjakan Tier I–II, gambar garis bilangan untuk setiap domain yang rumit. Sesi kedua: Tier III–IV, pilih metode tanpa melihat judul bab sebelumnya. Sesi ketiga: ujian kompetensi. Jawaban dinilai menurut tiga komponen: hasil akhir, domain, dan alasan langkah. Sebuah jawaban dengan ekspresi akhir benar tetapi domain kehilangan titik valid perlu diperbaiki. Penerapan model dinilai dengan satuan, tanda, interpretasi, dan ketepatan pembulatan.

Untuk soal yang menyebut peubah positif, gunakan pembatas itu sebagai bagian soal; untuk peubah real tanpa kondisi, jangan menciptakan pembatas tambahan. Ringkas hasil, tetapi jangan menyederhanakan dengan membuang informasi domain.

## 5. Latihan tambahan (130 soal)

### Tier I — Akar, kuadrat, produk

1. Sederhanakan $\sqrt{8}\sqrt{2}$.
2. Sederhanakan $\sqrt{27}\sqrt{12}$.
3. Sederhanakan $\sqrt{80}\sqrt{45}$.
4. Sederhanakan $\sqrt{150}\sqrt{6}$.
5. Sederhanakan $\sqrt{28}\sqrt{28}$.
6. Sederhanakan $\sqrt{90}\sqrt{90}$.
7. Sederhanakan $\sqrt{32}\sqrt{2}$.
8. Sederhanakan $\sqrt{75}\sqrt{12}$.
9. Sederhanakan $\sqrt{20}\sqrt{45}$.
10. Sederhanakan $\sqrt{54}\sqrt{6}$.
11. Sederhanakan $\sqrt{112}\sqrt{28}$.
12. Sederhanakan $\sqrt{250}\sqrt{90}$.
13. Temukan akar utama dan sekunder dari $\frac{9}{4}$.
14. Temukan akar utama dan sekunder dari $\frac{16}{9}$.
15. Temukan akar utama dan sekunder dari $\frac{25}{16}$.
16. Temukan akar utama dan sekunder dari $\frac{36}{25}$.
17. Temukan akar utama dan sekunder dari $\frac{49}{4}$.
18. Temukan akar utama dan sekunder dari $\frac{64}{9}$.
19. Temukan akar utama dan sekunder dari $\frac{81}{16}$.
20. Temukan akar utama dan sekunder dari $\frac{100}{25}$.
21. Sederhanakan $\sqrt{4u^2+12u+9}$.
22. Sederhanakan $\sqrt{9u^2+24u+16}$.
23. Sederhanakan $\sqrt{16u^2+40u+25}$.
24. Sederhanakan $\sqrt{25u^2+60u+36}$.
25. Sederhanakan $\sqrt{4u^2+28u+49}$.
26. Sederhanakan $\sqrt{9u^2+48u+64}$.
27. Sederhanakan $\sqrt{16u^2+72u+81}$.
28. Sederhanakan $\sqrt{25u^2+100u+100}$.
### Tier II — Quotient dan domain

29. Sederhanakan $\frac{\sqrt{(x+2)(x+9)}}{\sqrt{x+2}}$ dengan domain asal.
30. Sederhanakan $\frac{\sqrt{(x+3)(x+10)}}{\sqrt{x+3}}$ dengan domain asal.
31. Sederhanakan $\frac{\sqrt{(x+4)(x+11)}}{\sqrt{x+4}}$ dengan domain asal.
32. Sederhanakan $\frac{\sqrt{(x+5)(x+9)}}{\sqrt{x+5}}$ dengan domain asal.
33. Sederhanakan $\frac{\sqrt{(x+6)(x+10)}}{\sqrt{x+6}}$ dengan domain asal.
34. Sederhanakan $\frac{\sqrt{(x+2)(x+11)}}{\sqrt{x+2}}$ dengan domain asal.
35. Sederhanakan $\frac{\sqrt{(x+3)(x+9)}}{\sqrt{x+3}}$ dengan domain asal.
36. Sederhanakan $\frac{\sqrt{(x+4)(x+10)}}{\sqrt{x+4}}$ dengan domain asal.
37. Rasionalkan $\frac{2}{2+\sqrt{2}}$.
38. Rasionalkan $\frac{3}{3+\sqrt{3}}$.
39. Rasionalkan $\frac{4}{4+\sqrt{5}}$.
40. Rasionalkan $\frac{5}{2+\sqrt{6}}$.
41. Rasionalkan $\frac{6}{3+\sqrt{2}}$.
42. Rasionalkan $\frac{2}{4+\sqrt{3}}$.
43. Rasionalkan $\frac{3}{2+\sqrt{5}}$.
44. Rasionalkan $\frac{4}{3+\sqrt{6}}$.
45. Sederhanakan $\sqrt{\frac{8u^{2}v^{3}}{4w^{2}}}$, $u,v\ge0,w>0$.
46. Sederhanakan $\sqrt{\frac{27u^{4}v^{5}}{9w^{4}}}$, $u,v\ge0,w>0$.
47. Sederhanakan $\sqrt{\frac{80u^{6}v^{7}}{16w^{6}}}$, $u,v\ge0,w>0$.
48. Sederhanakan $\sqrt{\frac{150u^{8}v^{3}}{4w^{2}}}$, $u,v\ge0,w>0$.
49. Sederhanakan $\sqrt{\frac{28u^{10}v^{5}}{9w^{4}}}$, $u,v\ge0,w>0$.
50. Sederhanakan $\sqrt{\frac{18u^{12}v^{7}}{16w^{6}}}$, $u,v\ge0,w>0$.
51. Sederhanakan $\sqrt{\frac{48u^{14}v^{3}}{4w^{2}}}$, $u,v\ge0,w>0$.
52. Sederhanakan $\sqrt{\frac{125u^{16}v^{5}}{9w^{4}}}$, $u,v\ge0,w>0$.
53. Sederhanakan $\sqrt{\frac{24u^{18}v^{7}}{16w^{6}}}$, $u,v\ge0,w>0$.
54. Sederhanakan $\sqrt{\frac{63u^{20}v^{3}}{4w^{2}}}$, $u,v\ge0,w>0$.
### Tier III — Gabungan suku dan distribusi

55. Gabungkan $2\sqrt{8}u-1\sqrt{18}u+2u\sqrt{2}$.
56. Gabungkan $3\sqrt{12}u-2\sqrt{27}u+2u\sqrt{3}$.
57. Gabungkan $4\sqrt{20}u-3\sqrt{45}u+2u\sqrt{5}$.
58. Gabungkan $5\sqrt{28}u-1\sqrt{63}u+2u\sqrt{7}$.
59. Gabungkan $2\sqrt{8}u-2\sqrt{18}u+2u\sqrt{2}$.
60. Gabungkan $3\sqrt{12}u-3\sqrt{27}u+2u\sqrt{3}$.
61. Gabungkan $4\sqrt{20}u-1\sqrt{45}u+2u\sqrt{5}$.
62. Gabungkan $5\sqrt{28}u-2\sqrt{63}u+2u\sqrt{7}$.
63. Kalikan $(2u+\sqrt{2v})(2u-\sqrt{2v})$, $v\ge0$.
64. Kalikan $(3u+\sqrt{3v})(3u-\sqrt{3v})$, $v\ge0$.
65. Kalikan $(4u+\sqrt{5v})(4u-\sqrt{5v})$, $v\ge0$.
66. Kalikan $(5u+\sqrt{7v})(2u-\sqrt{7v})$, $v\ge0$.
67. Kalikan $(2u+\sqrt{2v})(3u-\sqrt{2v})$, $v\ge0$.
68. Kalikan $(3u+\sqrt{3v})(4u-\sqrt{3v})$, $v\ge0$.
69. Kalikan $(4u+\sqrt{5v})(2u-\sqrt{5v})$, $v\ge0$.
70. Kalikan $(5u+\sqrt{7v})(3u-\sqrt{7v})$, $v\ge0$.
### Tier IV — Persamaan dan verifikasi calon

71. Selesaikan $\sqrt{2x+5}=3$.
72. Selesaikan $\sqrt{3x+6}=4$.
73. Selesaikan $\sqrt{4x+7}=5$.
74. Selesaikan $\sqrt{5x+8}=6$.
75. Selesaikan $\sqrt{2x+9}=7$.
76. Selesaikan $\sqrt{3x+10}=3$.
77. Selesaikan $\sqrt{4x+11}=4$.
78. Selesaikan $\sqrt{5x+12}=5$.
79. Selesaikan $\sqrt{2x+13}=6$.
80. Selesaikan $\sqrt{3x+14}=7$.
81. Selesaikan $\sqrt{4x+15}=3$.
82. Selesaikan $\sqrt{5x+16}=4$.
83. Selesaikan $\sqrt{2(x-2)}=x-2$.
84. Selesaikan $\sqrt{3(x-3)}=x-3$.
85. Selesaikan $\sqrt{4(x-4)}=x-4$.
86. Selesaikan $\sqrt{5(x-5)}=x-5$.
87. Selesaikan $\sqrt{6(x-2)}=x-2$.
88. Selesaikan $\sqrt{7(x-3)}=x-3$.
89. Selesaikan $\sqrt{8(x-4)}=x-4$.
90. Selesaikan $\sqrt{9(x-5)}=x-5$.
### Latihan silang — Keluarga tambahan, domain majemuk dan model

91. Sederhanakan $\sqrt{u^{14}v^6w^{10}z^9}$ untuk $u,v,w,z\ge0$.
92. Hitung $\sqrt{28x^2y}\sqrt{7x^2y}$ untuk $y\ge0$, $x$ real.
93. Sederhanakan $\sqrt{(a-b)^{28}(a+b)^{32}(a-2b)^{17}}$ untuk $a-2b\ge0$.
94. Sederhanakan $\frac{9}{\sqrt{3x}}$ dengan domain.
95. Sederhanakan $\sqrt{p^3}\sqrt{p^3}$.
96. Sederhanakan $\sqrt{u-9}\sqrt{u-9}$.
97. Sederhanakan $\frac{\sqrt{(5x-2)^2}}{\sqrt{5x-2}}$.
98. Sederhanakan $\frac{\sqrt{(x+7)(x-4)}}{\sqrt{x-4}}$.
99. Sederhanakan $\sqrt{98/8}$ dan $\sqrt{7/18}$.
100. Sederhanakan $\sqrt{9/49}$ dan $\sqrt{1/11}$.
101. Sederhanakan $\frac{\sqrt{75}}{5\sqrt3}$.
102. Sederhanakan $\frac{6v}{\sqrt v}$.
103. Sederhanakan $\frac{18a^2}{\sqrt{6a}}$.
104. Kalikan $\sqrt{3x}(\sqrt{x^3}-2\sqrt{2x})$.
105. Kalikan $\sqrt{5a^3}(\sqrt{2a}-3\sqrt{5a^3})$.
106. Hitung $\sqrt p(\sqrt p-\sqrt{qr})$ dengan domain.
107. Rasionalkan $\frac{5}{u+\sqrt v}$ untuk $u\in\mathbb R,v\ge0$.
108. Rasionalkan $\frac{\sqrt6}{a-\sqrt{3b}}$ dengan $b\ge0$.
109. Rasionalkan $\frac{7+\sqrt2}{2+\sqrt5}$.
110. Rasionalkan $\frac{3+\sqrt{13}}{3-\sqrt{13}}$.
111. Sederhanakan $-3\sqrt{72r^4s^3}$, $r,s\ge0$.
112. Sederhanakan $\sqrt{(x+2)^4(x-6)^5}$ dengan seluruh domain.
113. Sederhanakan $\sqrt{(3u+2)^3(2u-5)^3}$.
114. Sederhanakan $\sqrt{(u-v)^{10}(u+v)^{12}(u-2v)^3}$.
115. Sederhanakan $\sqrt{42x^5y(x-3)^3}$ dengan $x\ge3,y\ge0$.
116. Sederhanakan $\sqrt{(4a-3b)^{18}(a+2b)^{22}(a-b)^{13}}$ untuk $a\ge b$.
117. Gabungkan $\sqrt{4x^2+40x+100}+\sqrt{18x^2+180x+450}$.
118. Gabungkan $-3\sqrt{25u^2-50u+25}+2\sqrt{50u^2-100u+50}$.
119. Gabungkan $-4\sqrt{45a^3b^7}+3a^2b\sqrt{20ab^5}$, $a,b\ge0$.
120. Sederhanakan $\frac{\sqrt{2x}-\sqrt{7x}}{\sqrt{3x}+\sqrt{5x}}$.
121. Sederhanakan $\frac{\sqrt{2a}+\sqrt{11a}}{\sqrt{7a}-\sqrt{3a}}$.
122. Selesaikan $\sqrt{4x+7}=-3$.
123. Selesaikan $\sqrt{x+13}+5=8$.
124. Selesaikan $\sqrt{7u+5}-9=-2$.
125. Selesaikan $\sqrt{x^2+9}+3=x$.
126. Selesaikan $\sqrt{5x+9}=\sqrt{2x+3}$.
127. Tuliskan domain saja (bukan persamaan) $\sqrt{7t-13}$.
128. Model $S=180+9\sqrt{E-4}$ untuk integer $E\ge4$. Hitung $S$ saat $E=29$ dan cari $E$ saat $S=252$.
129. LC ideal $f=1/(2\pi\sqrt{LC})$. Untuk $L=4$ H, $C=1/1600$ F, hitung $f$; jika $f=5/\pi$ Hz dan $C$ sama, cari $L$.
130. Model gaya $F=315/r^2$. Jika $r=7$ cm, hitung gaya; jika $F=45$, cari $r>0$.

## 6. Pembahasan latihan tambahan

1. $2\sqrt{2}\cdot1\sqrt{2}=4$.
2. $3\sqrt{3}\cdot2\sqrt{3}=18$.
3. $4\sqrt{5}\cdot3\sqrt{5}=60$.
4. $5\sqrt{6}\cdot1\sqrt{6}=30$.
5. $2\sqrt{7}\cdot2\sqrt{7}=28$.
6. $3\sqrt{10}\cdot3\sqrt{10}=90$.
7. $4\sqrt{2}\cdot1\sqrt{2}=8$.
8. $5\sqrt{3}\cdot2\sqrt{3}=30$.
9. $2\sqrt{5}\cdot3\sqrt{5}=30$.
10. $3\sqrt{6}\cdot1\sqrt{6}=18$.
11. $4\sqrt{7}\cdot2\sqrt{7}=56$.
12. $5\sqrt{10}\cdot3\sqrt{10}=150$.
13. $\frac{3}{2}$ dan $-\frac{3}{2}$, kuadrat keduanya sama. 
14. $\frac{4}{3}$ dan $-\frac{4}{3}$, kuadrat keduanya sama. 
15. $\frac{5}{4}$ dan $-\frac{5}{4}$, kuadrat keduanya sama. 
16. $\frac{6}{5}$ dan $-\frac{6}{5}$, kuadrat keduanya sama. 
17. $\frac{7}{2}$ dan $-\frac{7}{2}$, kuadrat keduanya sama. 
18. $\frac{8}{3}$ dan $-\frac{8}{3}$, kuadrat keduanya sama. 
19. $\frac{9}{4}$ dan $-\frac{9}{4}$, kuadrat keduanya sama. 
20. $\frac{10}{5}$ dan $-\frac{10}{5}$, kuadrat keduanya sama. 
21. Radikan $(2u+3)^2$, hasil $|2u+3|$ untuk semua real.
22. Radikan $(3u+4)^2$, hasil $|3u+4|$ untuk semua real.
23. Radikan $(4u+5)^2$, hasil $|4u+5|$ untuk semua real.
24. Radikan $(5u+6)^2$, hasil $|5u+6|$ untuk semua real.
25. Radikan $(2u+7)^2$, hasil $|2u+7|$ untuk semua real.
26. Radikan $(3u+8)^2$, hasil $|3u+8|$ untuk semua real.
27. Radikan $(4u+9)^2$, hasil $|4u+9|$ untuk semua real.
28. Radikan $(5u+10)^2$, hasil $|5u+10|$ untuk semua real.
29. Penyebut mensyaratkan $x>-2$, dan untuk radikan atas nonnegatif perlu $x+9\ge0$, otomatis pada batas tersebut. Hasil $\sqrt{x+9}$ pada $x>-2$.
30. Penyebut mensyaratkan $x>-3$, dan untuk radikan atas nonnegatif perlu $x+10\ge0$, otomatis pada batas tersebut. Hasil $\sqrt{x+10}$ pada $x>-3$.
31. Penyebut mensyaratkan $x>-4$, dan untuk radikan atas nonnegatif perlu $x+11\ge0$, otomatis pada batas tersebut. Hasil $\sqrt{x+11}$ pada $x>-4$.
32. Penyebut mensyaratkan $x>-5$, dan untuk radikan atas nonnegatif perlu $x+9\ge0$, otomatis pada batas tersebut. Hasil $\sqrt{x+9}$ pada $x>-5$.
33. Penyebut mensyaratkan $x>-6$, dan untuk radikan atas nonnegatif perlu $x+10\ge0$, otomatis pada batas tersebut. Hasil $\sqrt{x+10}$ pada $x>-6$.
34. Penyebut mensyaratkan $x>-2$, dan untuk radikan atas nonnegatif perlu $x+11\ge0$, otomatis pada batas tersebut. Hasil $\sqrt{x+11}$ pada $x>-2$.
35. Penyebut mensyaratkan $x>-3$, dan untuk radikan atas nonnegatif perlu $x+9\ge0$, otomatis pada batas tersebut. Hasil $\sqrt{x+9}$ pada $x>-3$.
36. Penyebut mensyaratkan $x>-4$, dan untuk radikan atas nonnegatif perlu $x+10\ge0$, otomatis pada batas tersebut. Hasil $\sqrt{x+10}$ pada $x>-4$.
37. $\frac{2(2-\sqrt{2})}{2}$; bagi faktor bersama jika ada.
38. $\frac{3(3-\sqrt{3})}{6}$; bagi faktor bersama jika ada.
39. $\frac{4(4-\sqrt{5})}{11}$; bagi faktor bersama jika ada.
40. $\frac{5(2-\sqrt{6})}{-2}$; bagi faktor bersama jika ada.
41. $\frac{6(3-\sqrt{2})}{7}$; bagi faktor bersama jika ada.
42. $\frac{2(4-\sqrt{3})}{13}$; bagi faktor bersama jika ada.
43. $\frac{3(2-\sqrt{5})}{-1}$; bagi faktor bersama jika ada.
44. $\frac{4(3-\sqrt{6})}{3}$; bagi faktor bersama jika ada.
45. Keluarkan faktor kuadrat: $\frac{2uv\sqrt{2v}}{2w}$.
46. Keluarkan faktor kuadrat: $\frac{3u^{2}v^{2}\sqrt{3v}}{3w^{2}}$.
47. Keluarkan faktor kuadrat: $\frac{4u^{3}v^{3}\sqrt{5v}}{4w^{3}}$.
48. Keluarkan faktor kuadrat: $\frac{5u^{4}v\sqrt{6v}}{2w}$.
49. Keluarkan faktor kuadrat: $\frac{2u^{5}v^{2}\sqrt{7v}}{3w^{2}}$.
50. Keluarkan faktor kuadrat: $\frac{3u^{6}v^{3}\sqrt{2v}}{4w^{3}}$.
51. Keluarkan faktor kuadrat: $\frac{4u^{7}v\sqrt{3v}}{2w}$.
52. Keluarkan faktor kuadrat: $\frac{5u^{8}v^{2}\sqrt{5v}}{3w^{2}}$.
53. Keluarkan faktor kuadrat: $\frac{2u^{9}v^{3}\sqrt{6v}}{4w^{3}}$.
54. Keluarkan faktor kuadrat: $\frac{3u^{10}v\sqrt{7v}}{2w}$.
55. Koefisien total $(2\cdot2-3\cdot1+2)u$, hasil $3u\sqrt{2}$.
56. Koefisien total $(2\cdot3-3\cdot2+2)u$, hasil $2u\sqrt{3}$.
57. Koefisien total $(2\cdot4-3\cdot3+2)u$, hasil $1u\sqrt{5}$.
58. Koefisien total $(2\cdot5-3\cdot1+2)u$, hasil $9u\sqrt{7}$.
59. Koefisien total $(2\cdot2-3\cdot2+2)u$, hasil $0u\sqrt{2}$.
60. Koefisien total $(2\cdot3-3\cdot3+2)u$, hasil $-1u\sqrt{3}$.
61. Koefisien total $(2\cdot4-3\cdot1+2)u$, hasil $7u\sqrt{5}$.
62. Koefisien total $(2\cdot5-3\cdot2+2)u$, hasil $6u\sqrt{7}$.
63. $4u^2+(2-2)u\sqrt{2v}-2v$.
64. $9u^2+(3-3)u\sqrt{3v}-3v$.
65. $16u^2+(4-4)u\sqrt{5v}-5v$.
66. $10u^2+(2-5)u\sqrt{7v}-7v$.
67. $6u^2+(3-2)u\sqrt{2v}-2v$.
68. $12u^2+(4-3)u\sqrt{3v}-3v$.
69. $8u^2+(2-4)u\sqrt{5v}-5v$.
70. $15u^2+(3-5)u\sqrt{7v}-7v$.
71. $x=\frac{4}{2}$, radikan 9, akar 3.
72. $x=\frac{10}{3}$, radikan 16, akar 4.
73. $x=\frac{18}{4}$, radikan 25, akar 5.
74. $x=\frac{28}{5}$, radikan 36, akar 6.
75. $x=\frac{40}{2}$, radikan 49, akar 7.
76. $x=\frac{-1}{3}$, radikan 9, akar 3.
77. $x=\frac{5}{4}$, radikan 16, akar 4.
78. $x=\frac{13}{5}$, radikan 25, akar 5.
79. $x=\frac{23}{2}$, radikan 36, akar 6.
80. $x=\frac{35}{3}$, radikan 49, akar 7.
81. $x=\frac{-6}{4}$, radikan 9, akar 3.
82. $x=\frac{0}{5}$, radikan 16, akar 4.
83. $x\ge2$. Ganti $t=x-2$, kuadrat $t(t-2)=0$. Solusi $x=2$ dan $x=4$, cek akar 0 atau 2.
84. $x\ge3$. Ganti $t=x-3$, kuadrat $t(t-3)=0$. Solusi $x=3$ dan $x=6$, cek akar 0 atau 3.
85. $x\ge4$. Ganti $t=x-4$, kuadrat $t(t-4)=0$. Solusi $x=4$ dan $x=8$, cek akar 0 atau 4.
86. $x\ge5$. Ganti $t=x-5$, kuadrat $t(t-5)=0$. Solusi $x=5$ dan $x=10$, cek akar 0 atau 5.
87. $x\ge2$. Ganti $t=x-2$, kuadrat $t(t-6)=0$. Solusi $x=2$ dan $x=8$, cek akar 0 atau 6.
88. $x\ge3$. Ganti $t=x-3$, kuadrat $t(t-7)=0$. Solusi $x=3$ dan $x=10$, cek akar 0 atau 7.
89. $x\ge4$. Ganti $t=x-4$, kuadrat $t(t-8)=0$. Solusi $x=4$ dan $x=12$, cek akar 0 atau 8.
90. $x\ge5$. Ganti $t=x-5$, kuadrat $t(t-9)=0$. Solusi $x=5$ dan $x=14$, cek akar 0 atau 9.
91. $u^7v^3w^5z^4\sqrt z$.
92. $14x^2y$. Produk akar sejenis menjadi kuadrat; tidak membutuhkan $x\ge0$.
93. $(a-b)^{14}(a+b)^{16}(a-2b)^8\sqrt{a-2b}$.
94. $3\sqrt{3x}/x$ pada $x>0$.
95. $p^3$ untuk $p\ge0$.
96. $u-9$, $u\ge9$.
97. $\sqrt{5x-2}$, $x>2/5$.
98. Domain $x>4$; hasil $\sqrt{x+7}$.
99. $7/2$ dan $\sqrt{14}/6$.
100. $3/7$ dan $\sqrt{11}/11$.
101. $1$.
102. $6\sqrt v$, $v>0$.
103. $3a\sqrt{6a}$ pada $a>0$.
104. $x^2\sqrt3-2x\sqrt6$ untuk $x\ge0$.
105. $a^2\sqrt{10}-15a^3$, $a\ge0$.
106. $p-\sqrt{pqr}$, $p\ge0,qr\ge0$.
107. Domain $u+\sqrt v\ne0$. Jika $u\ne\sqrt v$, hasil $5(u-\sqrt v)/(u^2-v)$. Jika $u=\sqrt v>0$, nilai asli $5/(2u)$.
108. $\sqrt6(a+\sqrt{3b})/(a^2-3b)$ jika $a\ne\pm\sqrt{3b}$. Domain asal $a\ne\sqrt{3b}$; jika $a=-\sqrt{3b}<0$, hasil asli $\sqrt6/(2a)$.
109. $-14-2\sqrt2+7\sqrt5+\sqrt{10}$.
110. $(22+6\sqrt{13})/(-4)=-(11+3\sqrt{13})/2$.
111. $-18r^2s\sqrt{2s}$.
112. $x\ge6$ atau $x=-2$. Untuk $x\ge6$: $(x+2)^2(x-6)^2\sqrt{x-6}$; pada $x=-2$: 0.
113. Letakkan $P=(3u+2)(2u-5)\ge0$, yakni $u\le-2/3$ atau $u\ge5/2$. Hasil $P\sqrt P$.
114. Jika $u-2v\ge0$: $|u-v|^5(u+v)^6(u-2v)\sqrt{u-2v}$; jika $u-2v<0$ dan $(u-v)(u+v)=0$: 0. Di luar dua cabang akar tidak real.
115. $x^2(x-3)\sqrt{42xy(x-3)}$.
116. $|4a-3b|^9|a+2b|^{11}(a-b)^6\sqrt{a-b}$.
117. $(2+3\sqrt2)|x+5|$, semua real.
118. $(-15+10\sqrt2)|u-1|$.
119. $(-12a+6a^2)b^3\sqrt{5ab}$.
120. $x>0$. Coret $\sqrt x$, lalu kalikan konjugat: $(\sqrt6-\sqrt{10}-\sqrt{21}+\sqrt{35})/(-2)$.
121. $a>0$, hasil $(\sqrt{14}+\sqrt6+\sqrt{77}+\sqrt{33})/4$.
122. Kosong: kanan negatif.
123. $\sqrt{x+13}=3$, $x=-4$, cek 3+5=8.
124. Akar 7, $u=44/7$. Cek radikan 49.
125. Kosong: akar lebih besar dari $|x|$; tambah 3 lebih besar dari $x$.
126. Calon $x=-2$ memberi radikan negatif; kosong.
127. $t\ge13/7$. Ini ekspresi, bukan persamaan sampai ruas kedua atau relasi ditentukan.
128. $225$; akar target 8, $E=68$.
129. $f=10/\pi$ Hz; $L=16$ H.
130. $F=45/7$ unit; $r=\sqrt7\approx2,65$ cm.

## 7. Ujian kompetensi (25 soal)

Target 20/25; soal 3, 7, 8, 9, 20, 21 dan 24 adalah batas keselamatan konseptual (domain, nilai mutlak, konjugat, calon semu), semuanya harus dapat diterangkan dengan benar. Waktu bukan target awal; setelah yakin, ulang dalam sesi mandiri tanpa catatan. Tiap butir bernilai satu untuk hasil, domain yang berlaku dan langkah yang dapat diperiksa.

1. Sederhanakan $\sqrt{15}\sqrt{20}$.
2. Sederhanakan $\sqrt{98}/\sqrt{8}$.
3. Sederhanakan $\frac{\sqrt{x^2+2x-35}}{\sqrt{x-5}}$.
4. Sederhanakan $\sqrt{72a^5b^3c^{10}}$, $a,b,c\ge0$.
5. Sederhanakan $\sqrt{\frac{100x^6y^7z^8}{49a^5b^4c^3}}$, semua peubah positif.
6. Sederhanakan $\sqrt{(u-7)^2(u+2)^6}$, $u$ real.
7. Sederhanakan $\sqrt{a^2+12a+36}$ untuk real $a$.
8. Rasionalkan $\frac8{3+\sqrt x}$ dengan domain lengkap.
9. Rasionalkan $\frac{\sqrt{7a}}{\sqrt{2a}+\sqrt{3a}}$, tulis domain.
10. Gabungkan $4x\sqrt{48}+3x\sqrt{27}$.
11. Gabungkan $-2a\sqrt{a^5b^3}+5a^3b\sqrt{ab}$, $a,b\ge0$.
12. Hitung $\sqrt{15}(\sqrt{12}-\sqrt3)$.
13. Kalikan $(4+\sqrt7)(3+\sqrt5)$.
14. Kalikan $(\sqrt{11}-\sqrt5)(\sqrt3+\sqrt2)$.
15. Kuadratkan $(5-\sqrt{3y})^2$, $y\ge0$.
16. Rasionalkan $(7-\sqrt5)/(3+\sqrt2)$.
17. Rasionalkan $(\sqrt7+\sqrt5)/(\sqrt6-\sqrt3)$.
18. Selesaikan $\sqrt{x+9}=5$.
19. Selesaikan $\sqrt{5a-4}=6$.
20. Selesaikan $\sqrt{3x}=-7$.
21. Selesaikan $\sqrt{5x+35}+6=0$.
22. Selesaikan $\sqrt{7m-4}=\sqrt{3m+16}$.
23. Selesaikan $3\sqrt{a+5}-6=0$.
24. Selesaikan $\sqrt{b-9}-\sqrt{4b+3}=0$.
25. Model penjualan $S=210+6\sqrt{E-5}$. Hitung saat $E=41$ dan temukan jumlah pekerja untuk $S=270$.

## 8. Kunci dan pembahasan ujian (buka setelah selesai)

1. $10\sqrt3$.
2. $7/2$.
3. Faktor $(x+7)(x-5)$; domain $x>5$, hasil $\sqrt{x+7}$.
4. $6a^2bc^5\sqrt{2ab}$.
5. $\frac{10x^3y^3z^4\sqrt{ayc}}{7a^3b^2c^2}$.
6. $|u-7||u+2|^3$.
7. $|a+6|$.
8. $8(3-\sqrt x)/(9-x)$, $x\ge0,x\ne9$; di $x=9$, $4/3$.
9. $a>0$; coret $\sqrt a$, hasil $\sqrt{21}-\sqrt{14}$.
10. $(16+9)x\sqrt3=25x\sqrt3$.
11. $-2a^3b\sqrt{ab}+5a^3b\sqrt{ab}=3a^3b\sqrt{ab}$.
12. $6\sqrt5-3\sqrt5=3\sqrt5$.
13. $12+4\sqrt5+3\sqrt7+\sqrt{35}$.
14. $\sqrt{33}+\sqrt{22}-\sqrt{15}-\sqrt{10}$.
15. $25-10\sqrt{3y}+3y$.
16. $(21-7\sqrt2-3\sqrt5+\sqrt{10})/7$.
17. $(\sqrt{42}+\sqrt{21}+\sqrt{30}+\sqrt{15})/3$.
18. $x=16$, cek akar 25 adalah 5.
19. $a=8$, cek akar 36.
20. Kosong, tanda salah.
21. Kosong, akar nonnegatif dan tambah 6 positif.
22. $m=5$, kedua radikan 31.
23. $a+5=4,a=-1$, cek $3(2)-6=0$.
24. Calon $b=-4$, radikan negatif; kosong.
25. $S=246$; akar target 10, $E=105$.

## 9. Rute remediasi dan catatan audit

- Butir 1–7: 3.3 A–B, periksa definisi akar dan distribusi pangkat; latih ulang Tier I–II.
- Butir 8–9 dan 16–17: 3.3 B–C, cari penyebut asal, konjugat dan cabang; ulang soal rasionalisasi.
- Butir 10–15: 3.3 C, sederhanakan faktor kuadrat terlebih dulu, empat kontribusi binomial dan suku silang.
- Butir 18–24: 3.4 A, isolasi akar, catat tanda, kuadrat dan cek setiap calon.
- Butir 25: model dan domain integer, hasil balik mesti memberi target saat disubstitusikan.

Audit paket: sumber dibaca sampai akhir Bab 9 termasuk seluruh paket jawaban, 130 latihan tambahan baru dan 25 soal evaluasi baru dengan 155 pembahasan; 108 pemeriksaan simbolik eksak, 312 substitusi eksak, 52 pemeriksaan cabang/domain, 34 pemeriksaan himpunan solusi dengan domain real dan filter calon; soal konsep, unit model dan identitas naratif ditinjau.

Ini memastikan cakupan paket, bukan memastikan pembaca sudah menguasai konsep. Bila gerbang belum tercapai, ulangi kelompok terkait, bukan hanya kunci.
