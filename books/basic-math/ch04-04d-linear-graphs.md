# Bab 4.4 D — Grafik persamaan linear dua peubah

> Prasyarat: 4.4 A (pasangan solusi), 4.4 C (koordinat). Di sini kita menemui grafik sebagai **himpunan solusi lengkap**, bukan gambar yang dihasilkan kebetulan oleh beberapa titik.

## 1. Dari persamaan menuju garis

Misalkan sebuah kartu memiliki dua tempat kosong, untuk bilangan \(x\) dan \(y\). Aturannya \(2x+y=4\). Bila kita isi \(x=1\), maka \(2+y=4\), sehingga \(y=2\). Kartu \((1,2)\) lulus. Kartu \((1,3)\) gagal karena \(2+3=5\). Kini pindah ke bidang: setiap kartu adalah satu titik. **Grafik** persamaan adalah semua titik yang lulus, dan hanya titik yang lulus.

| \(x\) | \(y=4-2x\) | titik |
|---:|---:|---|
| -1 | 6 | \((-1,6)\) |
| 0 | 4 | \((0,4)\) |
| 1 | 2 | \((1,2)\) |
| 2 | 0 | \((2,0)\) |
| 3 | -2 | \((3,-2)\) |
| 4 | -4 | \((4,-4)\) |

Menggambar enam titik membantu melihat pola. Namun keenam titik bukan seluruh solusi: \((1/2,3)\) juga lulus, demikian pula tak terhingga banyak yang lain. Kita menggambar garis kontinu untuk mewakili himpunan real itu, bukan karena enam titik sudah membuktikan bahwa seluruh titik lain terletak di sana.

**Etimologi.** *Linear* berasal dari Latin *linearis* (berkenaan dengan garis), dari *linea*, garis. *Grafik* berakar pada Yunani *graphein*, menulis atau menggambar. *Koefisien* berkaitan dengan Latin *co-* (bersama) dan *efficere* (menghasilkan): bilangan yang mengalikan peubah. Istilah *general form*, bentuk umum, berarti satu pola penulisan yang menaungi banyak persamaan, bukan bentuk yang selalu paling praktis dihitung.

**Epistemologi.** Menebak pola dari titik adalah pengamatan, sedangkan menyatakan semua solusi berada pada garis membutuhkan alasan umum. Kita memakai fakta geometri bahwa satu garis lurus melalui \(P_0\) dengan arah tetap tak nol dapat ditulis sebagai semua \(P_0+t v\), \(t\in\mathbb R\); geometri mendalam menyusul di Bagian C.

## 2. Bentuk umum dan pembuktian dua arah

Bentuk umum persamaan linear dua peubah ialah

\[
Ax+By=C,\qquad A,B,C\in\mathbb R,\quad (A,B)\ne(0,0).
\]

Jika \(B\ne0\), pilih titik \(P_0=(0,C/B)\). Jika \(B=0\), tentu \(A\ne0\); pilih \(P_0=(C/A,0)\). Kedua konstruksi memenuhi persamaan. Tulis \(P_0=(x_0,y_0)\). Sekarang ambil setiap real \(t\) dan bentuk titik

\[
P(t)=(x_0+Bt,y_0-At).
\]

Substitusi memberi

\[
A(x_0+Bt)+B(y_0-At)=Ax_0+By_0+ABt-BAt=C.
\]

Jadi setiap titik pada garis dengan arah \((B,-A)\) lulus. Arah itu tak nol. Sebaliknya, jika \(P=(x,y)\) lulus, kurangkan persamaan titik dasar dari persamaannya:

\[
A(x-x_0)+B(y-y_0)=0.
\]

Apabila \(B\ne0\), pilih \(t=(x-x_0)/B\). Selisih ordinat harus \(-At\), sehingga \(P=P(t)\). Apabila \(B=0\), selisih absis nol karena \(A\ne0\); pilih \(t=-(y-y_0)/A\). Lagi-lagi \(P=P(t)\). Kedua arah terbukti: solusi → titik garis dan titik garis → solusi.

Apa yang terjadi jika \(A=B=0\)? Bila \(C=0\), semua pasangan memenuhi \(0=0\); grafiknya seluruh bidang. Bila \(C\ne0\), tidak ada titik yang memenuhi. Kedua benda itu bukan garis. Itulah alasan syarat bentuk umum penting.

Menulis \(3(x-2y)=9\) sebagai \(3x-6y=9\) atau membaginya menjadi \(x-2y=3\) tidak mengubah himpunan selama operasi dapat dibalik. Demikian juga \(3y-2x+7=0\) menjadi \(-2x+3y=-7\). Perhatikan tanda konstanta ketika pindah ruas.

## 3. Intersep dan cara menggambar dengan dua titik

*Intersep* (Inggris *intercept*, dari Latin *intercipere*, memotong atau menyela) adalah titik tempat grafik bertemu sumbu. Intersep-\(x\) berbentuk \((p,0)\), sebab ordinat setiap titik sumbu-\(x\) adalah nol. Intersep-\(y\) berbentuk \((0,q)\).

Untuk \(Ax+By=C\), ketika \(A,B\ne0\):

\[
p=C/A,\qquad q=C/B.
\]

Rumus itu bukan tebakan. Pada sumbu-\(x\), tetapkan \(y=0\); persamaan menyusut menjadi \(Ax=C\). Pada sumbu-\(y\), tetapkan \(x=0\); persamaan menyusut menjadi \(By=C\). Bila \(C\ne0\), kedua titik berbeda dan menentukan garis.

**Contoh A.** Gambar \(-3x+2y=5\).

1. Tetapkan \(y=0\): \(-3x=5\), maka \(x=-5/3\).
2. Tetapkan \(x=0\): \(2y=5\), maka \(y=5/2\).
3. Plot \((-5/3,0)\) dan \((0,5/2)\). Garis melewati keduanya.
4. Cek tambahan \(x=1\): \(-3+2y=5\), sehingga \(y=4\). Titik \((1,4)\) harus berada pada garis.

**Contoh B.** \(5x-4y=10\). Intersep \((2,0)\) dan \((0,-5/2)\). Cek \(x=-2\) memberi \(-10-4y=10\Rightarrow y=-5\). Jangan menaruh titik potong negatif pada sisi kanan atau atas.

**Metode intersep gagal menyediakan dua titik berbeda** bila \(C=0\) dan \(A,B\ne0\). Contoh \(2x+3y=0\) memiliki kedua intersep \((0,0)\). Banyak garis melalui titik asal; untuk membedakannya kita perlu titik lain.

## 4. Tabel titik: bebas, tetapi pilih secara cerdas

Untuk \(4x+3y=7\), selesaikan terhadap \(y\):

\[
y=\frac{7-4x}{3}.
\]

Kita dapat memilih \(x\) sembarang, misalnya \(0,1,2\). Diperoleh \(7/3,1,-1/3\). Tetapi jika ingin tiga titik berkoordinat bulat, pilih \(x=-2,1,4\): pembilang berturut-turut 15,3,-9 dan ordinat 5,1,-3. Dua titik cukup untuk menentukan garis; titik ketiga memeriksa kesalahan aritmetika atau plotting.

Jangan mengira pecahan dilarang. Untuk \(x+4y=9\), pilih \(x=-1,2,5\), sehingga \(y=5/2,7/4,1\). \(7/4=1+3/4\) adalah bilangan campuran \(1\frac34\); titik yang sama dapat ditulis dalam dua bentuk. Skala harus konsisten. Jangan membulatkan \(7/4\) menjadi 2 jika kertas memberi ruang untuk pecahan.

Garis \(2x+3y=0\) misalnya dapat digambar lewat \((0,0)\) dan \((3,-2)\); \((-3,2)\) menjadi pemeriksaan. Garis tidak berhenti pada titik yang kita pilih: perpanjang sesuai jendela grafik dengan tanda panah bila diperlukan.

## 5. Garis mendatar, tegak, miring, dan yang berimpit dengan sumbu

Jika \(A=0\) dan \(B\ne0\), \(By=C\) menjadi \(y=C/B\). Nilai \(x\) bebas, sehingga tinggi selalu sama. Semua titik ada pada garis **horizontal** (mendatar). Contoh \(-2y=6\) memberi \(y=-3\), dan \((-2,-3),(0,-3),(4,-3)\) lulus. Jika \(C=0\) garisnya tepat sumbu-\(x\), bukan garis yang tidak memiliki intersep-\(x\).

Jika \(B=0\) dan \(A\ne0\), \(x=C/A\). Nilai \(y\) bebas, sehingga posisi kiri-kanan tetap. Garis **vertikal**. Contoh \(5x=10\) memberi \(x=2\), dan \((2,-3),(2,0),(2,3)\) lulus. Jika \(C=0\) garisnya tepat sumbu-\(y\).

*Horizontal* terkait *horizon* (Yunani *horizōn*, pembatas pandangan); *vertikal* terkait Latin *vertex*, titik tertinggi atau arah tegak. Kata ini menjelaskan orientasi gambar, bukan nama peubah.

| Bentuk | Orientasi | Pertemuan sumbu-\(x\) | Pertemuan sumbu-\(y\) |
|---|---|---|---|
| \(A,B,C\ne0\) | miring | satu | satu berbeda |
| \(A,B\ne0,C=0\) | miring | asal | asal |
| \(y=k\ne0\) | mendatar | tidak ada | \((0,k)\) |
| \(x=k\ne0\) | tegak | \((k,0)\) | tidak ada |
| \(y=0\) | mendatar | seluruh sumbu-\(x\) | asal |
| \(x=0\) | tegak | asal | seluruh sumbu-\(y\) |

![Empat grafik garis yang berbeda dengan intersep dan titik cek.](assets/linear-graphs.svg)

Gambar adalah ilustrasi dari persamaan di atas dan contoh di bawah. Sumbu horizontal selalu mewakili \(x\); fakta bahwa bentuk \(x=2\) menghasilkan garis vertikal sering terasa aneh. Coba baca persamaan sebagai aturan: semua titik harus berada dua satuan kanan dari sumbu-\(y\), tetapi boleh naik atau turun bebas.

Himpunan seluruh \((a,a)\), \(a\in\mathbb R\), ialah garis \(y=x\): setiap pasangan memiliki koordinat sama, dan setiap titik dengan \(y=x\) dapat ditulis \((x,x)\). Ini contoh membangun grafik dari deskripsi himpunan, bukan dari persamaan yang langsung diberikan.

## 6. Desimal, kalkulator dan pemilihan jendela

Misalkan \(2.40x-3.60y=7.20\). Desimal berhingga ini persis pecahan, bukan otomatis pendekatan. Kalikan seluruh persamaan dengan 100 dan bagi 120: kita memperoleh \(2x-3y=6\). Intersep \((3,0),(0,-2)\).

Untuk \(4.37x+2.18y=8.61\), intersep eksaknya

\[
(861/437,0),\qquad(0,861/218).
\]

Kalkulator membantu memperoleh \(861/437\approx1.97\) dan \(861/218\approx3.95\), dengan pembulatan perseratus. Gunakan nilai eksak dalam pemeriksaan dan beri simbol \(\approx\) pada nilai pendekatan. Jangan menganggap titik \((1.97,0)\) lulus persis: nilai kiri \(4.37(1.97)=8.6089\), bukan 8.61.

Contoh koefisien lebih besar \(438.25x-721.50y=1931.75\) memberi intersep \(x=193175/43825=7727/1753\approx4.41\), \(y=-193175/72150=-7727/2886\approx-2.68\). Koefisien besar tidak otomatis memerlukan kertas berskala ratusan; lihat kisaran koordinat yang dihasilkan dulu. Jika dua intersep berdekatan, perbesar tampilan atau pilih titik lain. Dalam analisis eksak, titik-titik dari persamaan yang sama harus lulus substitusi; pada grafik fisik ada toleransi visual.

## 7. Lima review dan kesalahan yang patut dihindari

- Komutatif penjumlahan: \(8+t=t+8\), urutan operand boleh ditukar; pengurangan tidak memenuhi aturan itu.
- Mutlak: \(|-7|=7\) karena jarak dari -7 ke nol adalah 7, bukan karena setiap tanda minus boleh dihapus.
- Produk binomial: \((2x-5)(x+3)=2x^2+x-15\). Distribusikan empat produk.
- Persamaan bertingkat: \(2[4(x-1)+x]-12=0\Rightarrow10x-20=0\Rightarrow x=2\). Semua operasi dibalik atau dicek.
- Kuadran: \((-2,5)\) ada di II; titik \((0,5)\) berada pada sumbu, bukan pada kuadran.

Kesalahan utama: menggunakan dua titik yang sama, membalik peran \(x=0\) dan \(y=0\), menarik garis dari data yang tidak semuanya memenuhi, melupakan kasus koefisien nol, dan menyamakan persamaan garis dengan segmen berujung dua titik. Bila domain dibatasi oleh konteks, grafik dapat benar-benar berupa segmen; dalam bab ini persamaan tak dibatasi, sehingga seluruh garis di bidang real.

## 8. Latihan bertingkat (84 soal)

Mulai dari intersep; setelah itu garis dengan satu peubah, bentuk tersamar dan desimal. Gambar dengan dua titik yang berbeda, lalu uji titik ketiga. Gunakan skala yang dapat memuat titik terpilih atau pilih titik yang lebih dekat.

1. **L1.** Gambar $x+y=0$; tentukan intersep bila ada dan dua titik berbeda serta cek satu titik lain.
2. **L2.** Gambar $-2x-2y=4$; tentukan intersep bila ada dan dua titik berbeda serta cek satu titik lain.
3. **L3.** Gambar $3x-3y=-5$; tentukan intersep bila ada dan dua titik berbeda serta cek satu titik lain.
4. **L4.** Gambar $-4x+4y=6$; tentukan intersep bila ada dan dua titik berbeda serta cek satu titik lain.
5. **L5.** Gambar $5x-5y=-7$; tentukan intersep bila ada dan dua titik berbeda serta cek satu titik lain.
6. **L6.** Gambar $-x-6y=8$; tentukan intersep bila ada dan dua titik berbeda serta cek satu titik lain.
7. **L7.** Gambar $2x+7y=0$; tentukan intersep bila ada dan dua titik berbeda serta cek satu titik lain.
8. **L8.** Gambar $-3x-y=10$; tentukan intersep bila ada dan dua titik berbeda serta cek satu titik lain.
9. **L9.** Gambar $4x-2y=-11$; tentukan intersep bila ada dan dua titik berbeda serta cek satu titik lain.
10. **L10.** Gambar $-5x+3y=12$; tentukan intersep bila ada dan dua titik berbeda serta cek satu titik lain.
11. **L11.** Gambar $x-4y=-13$; tentukan intersep bila ada dan dua titik berbeda serta cek satu titik lain.
12. **L12.** Gambar $-2x-5y=14$; tentukan intersep bila ada dan dua titik berbeda serta cek satu titik lain.
13. **L13.** Gambar $3x+6y=0$; tentukan intersep bila ada dan dua titik berbeda serta cek satu titik lain.
14. **L14.** Gambar $-4x-7y=16$; tentukan intersep bila ada dan dua titik berbeda serta cek satu titik lain.
15. **L15.** Gambar $5x-y=-17$; tentukan intersep bila ada dan dua titik berbeda serta cek satu titik lain.
16. **L16.** Gambar $-x+2y=18$; tentukan intersep bila ada dan dua titik berbeda serta cek satu titik lain.
17. **L17.** Gambar $2x-3y=-19$; tentukan intersep bila ada dan dua titik berbeda serta cek satu titik lain.
18. **L18.** Gambar $-3x-4y=20$; tentukan intersep bila ada dan dua titik berbeda serta cek satu titik lain.
19. **L19.** Gambar $4x+5y=0$; tentukan intersep bila ada dan dua titik berbeda serta cek satu titik lain.
20. **L20.** Gambar $-5x-6y=22$; tentukan intersep bila ada dan dua titik berbeda serta cek satu titik lain.
21. **L21.** Gambar $x-7y=-23$; tentukan intersep bila ada dan dua titik berbeda serta cek satu titik lain.
22. **L22.** Gambar $-2x+y=24$; tentukan intersep bila ada dan dua titik berbeda serta cek satu titik lain.
23. **L23.** Gambar $3x-2y=-25$; tentukan intersep bila ada dan dua titik berbeda serta cek satu titik lain.
24. **L24.** Gambar $-4x-3y=26$; tentukan intersep bila ada dan dua titik berbeda serta cek satu titik lain.
25. **L25.** Gambar $5x+4y=0$; tentukan intersep bila ada dan dua titik berbeda serta cek satu titik lain.
26. **L26.** Gambar $-x-5y=28$; tentukan intersep bila ada dan dua titik berbeda serta cek satu titik lain.
27. **L27.** Gambar $2x-6y=-29$; tentukan intersep bila ada dan dua titik berbeda serta cek satu titik lain.
28. **L28.** Gambar $-3x+7y=30$; tentukan intersep bila ada dan dua titik berbeda serta cek satu titik lain.
29. **L29.** Gambar $4x-y=-31$; tentukan intersep bila ada dan dua titik berbeda serta cek satu titik lain.
30. **L30.** Gambar $-5x-2y=32$; tentukan intersep bila ada dan dua titik berbeda serta cek satu titik lain.
31. **L31.** Gambar $2x=0$; tentukan intersep bila ada dan dua titik berbeda serta cek satu titik lain.
32. **L32.** Gambar $-3y=-7$; tentukan intersep bila ada dan dua titik berbeda serta cek satu titik lain.
33. **L33.** Gambar $-4x=-6$; tentukan intersep bila ada dan dua titik berbeda serta cek satu titik lain.
34. **L34.** Gambar $5y=-5$; tentukan intersep bila ada dan dua titik berbeda serta cek satu titik lain.
35. **L35.** Gambar $-6x=0$; tentukan intersep bila ada dan dua titik berbeda serta cek satu titik lain.
36. **L36.** Gambar $-2y=-3$; tentukan intersep bila ada dan dua titik berbeda serta cek satu titik lain.
37. **L37.** Gambar $3x=-2$; tentukan intersep bila ada dan dua titik berbeda serta cek satu titik lain.
38. **L38.** Gambar $-4y=-1$; tentukan intersep bila ada dan dua titik berbeda serta cek satu titik lain.
39. **L39.** Gambar $-5x=0$; tentukan intersep bila ada dan dua titik berbeda serta cek satu titik lain.
40. **L40.** Gambar $6y=1$; tentukan intersep bila ada dan dua titik berbeda serta cek satu titik lain.
41. **L41.** Gambar $-2x=2$; tentukan intersep bila ada dan dua titik berbeda serta cek satu titik lain.
42. **L42.** Gambar $-3y=3$; tentukan intersep bila ada dan dua titik berbeda serta cek satu titik lain.
43. **L43.** Gambar $2x-1y+5=0$; tentukan intersep bila ada dan dua titik berbeda serta cek satu titik lain.
44. **L44.** Gambar $3x-2y+4=0$; tentukan intersep bila ada dan dua titik berbeda serta cek satu titik lain.
45. **L45.** Gambar $4x-3y+3=0$; tentukan intersep bila ada dan dua titik berbeda serta cek satu titik lain.
46. **L46.** Gambar $5x-4y+2=0$; tentukan intersep bila ada dan dua titik berbeda serta cek satu titik lain.
47. **L47.** Gambar $2x-5y+1=0$; tentukan intersep bila ada dan dua titik berbeda serta cek satu titik lain.
48. **L48.** Gambar $3x-1y-0=0$; tentukan intersep bila ada dan dua titik berbeda serta cek satu titik lain.
49. **L49.** Gambar $4x-2y-1=0$; tentukan intersep bila ada dan dua titik berbeda serta cek satu titik lain.
50. **L50.** Gambar $5x-3y-2=0$; tentukan intersep bila ada dan dua titik berbeda serta cek satu titik lain.
51. **L51.** Gambar $2x-4y-3=0$; tentukan intersep bila ada dan dua titik berbeda serta cek satu titik lain.
52. **L52.** Gambar $3x-5y-4=0$; tentukan intersep bila ada dan dua titik berbeda serta cek satu titik lain.
53. **L53.** Gambar $4x-1y-5=0$; tentukan intersep bila ada dan dua titik berbeda serta cek satu titik lain.
54. **L54.** Gambar $5x-2y-6=0$; tentukan intersep bila ada dan dua titik berbeda serta cek satu titik lain.
55. **L55.** Gambar $2(2x+3y)=-14$; tentukan intersep bila ada dan dua titik berbeda serta cek satu titik lain.
56. **L56.** Gambar $2(3x+4y)=-8$; tentukan intersep bila ada dan dua titik berbeda serta cek satu titik lain.
57. **L57.** Gambar $2(4x+5y)=-2$; tentukan intersep bila ada dan dua titik berbeda serta cek satu titik lain.
58. **L58.** Gambar $2(5x+6y)=4$; tentukan intersep bila ada dan dua titik berbeda serta cek satu titik lain.
59. **L59.** Gambar $2(2x+7y)=10$; tentukan intersep bila ada dan dua titik berbeda serta cek satu titik lain.
60. **L60.** Gambar $2(3x+3y)=16$; tentukan intersep bila ada dan dua titik berbeda serta cek satu titik lain.
61. **L61.** Gambar $2(4x+4y)=22$; tentukan intersep bila ada dan dua titik berbeda serta cek satu titik lain.
62. **L62.** Gambar $2(5x+5y)=28$; tentukan intersep bila ada dan dua titik berbeda serta cek satu titik lain.
63. **L63.** Gambar $2(2x+6y)=34$; tentukan intersep bila ada dan dua titik berbeda serta cek satu titik lain.
64. **L64.** Gambar $2(3x+7y)=40$; tentukan intersep bila ada dan dua titik berbeda serta cek satu titik lain.
65. **L65.** Gambar $1.73x-2.51y=4.41$; gunakan intersep eksak; jika perlu pilih skala sesuai.
66. **L66.** Gambar $1.96x-2.70y=4.58$; gunakan intersep eksak; jika perlu pilih skala sesuai.
67. **L67.** Gambar $2.19x-2.89y=4.75$; gunakan intersep eksak; jika perlu pilih skala sesuai.
68. **L68.** Gambar $2.42x-3.08y=4.92$; gunakan intersep eksak; jika perlu pilih skala sesuai.
69. **L69.** Gambar $2.65x-3.27y=5.09$; gunakan intersep eksak; jika perlu pilih skala sesuai.
70. **L70.** Gambar $2.88x-3.46y=5.26$; gunakan intersep eksak; jika perlu pilih skala sesuai.
71. **L71.** Gambar $3.11x-3.65y=5.43$; gunakan intersep eksak; jika perlu pilih skala sesuai.
72. **L72.** Gambar $3.34x-3.84y=5.60$; gunakan intersep eksak; jika perlu pilih skala sesuai.
73. **L73.** Gambar $3.57x-4.03y=5.77$; gunakan intersep eksak; jika perlu pilih skala sesuai.
74. **L74.** Gambar $3.80x-4.22y=5.94$; gunakan intersep eksak; jika perlu pilih skala sesuai.
75. **L75.** Mengapa titik ketiga berguna tetapi tidak diperlukan untuk menentukan garis?
76. **L76.** Gambar seluruh pasangan $(t,t)$.
77. **L77.** Gambar seluruh pasangan $(-t,t)$.
78. **L78.** Tentukan grafik $0x+0y=0$.
79. **L79.** Tentukan grafik $0x+0y=5$.
80. **L80.** Jelaskan arti $|{-13}|$.
81. **L81.** Sebut sifat $9+v=v+9$.
82. **L82.** Perluas $(3x-4)(x+2)$.
83. **L83.** Selesaikan $3[2(x-2)+x]-9=0$.
84. **L84.** Kuadran $(7,-2)$, dan posisi $(0,-2)$?

## 9. Pembahasan latihan

1. **L1.** Intersep $(0,0)$ dan $(0,0)$. Keduanya sama; gunakan titik berbeda. Titik yang lulus: $(0,0)$, $(1,-1)$, $(-1,1)$. Hubungkan dua titik berbeda, cek yang ketiga dengan substitusi ke $x+y=0$.
2. **L2.** Intersep $(-2,0)$ dan $(0,-2)$.  Titik yang lulus: $(0,-2)$, $(-2,0)$, $(2,-4)$. Hubungkan dua titik berbeda, cek yang ketiga dengan substitusi ke $-2x-2y=4$.
3. **L3.** Intersep $(\frac{-5}{3},0)$ dan $(0,\frac{5}{3})$.  Titik yang lulus: $(0,\frac{5}{3})$, $(-3,\frac{-4}{3})$, $(3,\frac{14}{3})$. Hubungkan dua titik berbeda, cek yang ketiga dengan substitusi ke $3x-3y=-5$.
4. **L4.** Intersep $(\frac{-3}{2},0)$ dan $(0,\frac{3}{2})$.  Titik yang lulus: $(0,\frac{3}{2})$, $(4,\frac{11}{2})$, $(-4,\frac{-5}{2})$. Hubungkan dua titik berbeda, cek yang ketiga dengan substitusi ke $-4x+4y=6$.
5. **L5.** Intersep $(\frac{-7}{5},0)$ dan $(0,\frac{7}{5})$.  Titik yang lulus: $(0,\frac{7}{5})$, $(-5,\frac{-18}{5})$, $(5,\frac{32}{5})$. Hubungkan dua titik berbeda, cek yang ketiga dengan substitusi ke $5x-5y=-7$.
6. **L6.** Intersep $(-8,0)$ dan $(0,\frac{-4}{3})$.  Titik yang lulus: $(0,\frac{-4}{3})$, $(-6,\frac{-1}{3})$, $(6,\frac{-7}{3})$. Hubungkan dua titik berbeda, cek yang ketiga dengan substitusi ke $-x-6y=8$.
7. **L7.** Intersep $(0,0)$ dan $(0,0)$. Keduanya sama; gunakan titik berbeda. Titik yang lulus: $(0,0)$, $(7,-2)$, $(-7,2)$. Hubungkan dua titik berbeda, cek yang ketiga dengan substitusi ke $2x+7y=0$.
8. **L8.** Intersep $(\frac{-10}{3},0)$ dan $(0,-10)$.  Titik yang lulus: $(0,-10)$, $(-1,-7)$, $(1,-13)$. Hubungkan dua titik berbeda, cek yang ketiga dengan substitusi ke $-3x-y=10$.
9. **L9.** Intersep $(\frac{-11}{4},0)$ dan $(0,\frac{11}{2})$.  Titik yang lulus: $(0,\frac{11}{2})$, $(-2,\frac{3}{2})$, $(2,\frac{19}{2})$. Hubungkan dua titik berbeda, cek yang ketiga dengan substitusi ke $4x-2y=-11$.
10. **L10.** Intersep $(\frac{-12}{5},0)$ dan $(0,4)$.  Titik yang lulus: $(0,4)$, $(3,9)$, $(-3,-1)$. Hubungkan dua titik berbeda, cek yang ketiga dengan substitusi ke $-5x+3y=12$.
11. **L11.** Intersep $(-13,0)$ dan $(0,\frac{13}{4})$.  Titik yang lulus: $(0,\frac{13}{4})$, $(-4,\frac{9}{4})$, $(4,\frac{17}{4})$. Hubungkan dua titik berbeda, cek yang ketiga dengan substitusi ke $x-4y=-13$.
12. **L12.** Intersep $(-7,0)$ dan $(0,\frac{-14}{5})$.  Titik yang lulus: $(0,\frac{-14}{5})$, $(-5,\frac{-4}{5})$, $(5,\frac{-24}{5})$. Hubungkan dua titik berbeda, cek yang ketiga dengan substitusi ke $-2x-5y=14$.
13. **L13.** Intersep $(0,0)$ dan $(0,0)$. Keduanya sama; gunakan titik berbeda. Titik yang lulus: $(0,0)$, $(6,-3)$, $(-6,3)$. Hubungkan dua titik berbeda, cek yang ketiga dengan substitusi ke $3x+6y=0$.
14. **L14.** Intersep $(-4,0)$ dan $(0,\frac{-16}{7})$.  Titik yang lulus: $(0,\frac{-16}{7})$, $(-7,\frac{12}{7})$, $(7,\frac{-44}{7})$. Hubungkan dua titik berbeda, cek yang ketiga dengan substitusi ke $-4x-7y=16$.
15. **L15.** Intersep $(\frac{-17}{5},0)$ dan $(0,17)$.  Titik yang lulus: $(0,17)$, $(-1,12)$, $(1,22)$. Hubungkan dua titik berbeda, cek yang ketiga dengan substitusi ke $5x-y=-17$.
16. **L16.** Intersep $(-18,0)$ dan $(0,9)$.  Titik yang lulus: $(0,9)$, $(2,10)$, $(-2,8)$. Hubungkan dua titik berbeda, cek yang ketiga dengan substitusi ke $-x+2y=18$.
17. **L17.** Intersep $(\frac{-19}{2},0)$ dan $(0,\frac{19}{3})$.  Titik yang lulus: $(0,\frac{19}{3})$, $(-3,\frac{13}{3})$, $(3,\frac{25}{3})$. Hubungkan dua titik berbeda, cek yang ketiga dengan substitusi ke $2x-3y=-19$.
18. **L18.** Intersep $(\frac{-20}{3},0)$ dan $(0,-5)$.  Titik yang lulus: $(0,-5)$, $(-4,-2)$, $(4,-8)$. Hubungkan dua titik berbeda, cek yang ketiga dengan substitusi ke $-3x-4y=20$.
19. **L19.** Intersep $(0,0)$ dan $(0,0)$. Keduanya sama; gunakan titik berbeda. Titik yang lulus: $(0,0)$, $(5,-4)$, $(-5,4)$. Hubungkan dua titik berbeda, cek yang ketiga dengan substitusi ke $4x+5y=0$.
20. **L20.** Intersep $(\frac{-22}{5},0)$ dan $(0,\frac{-11}{3})$.  Titik yang lulus: $(0,\frac{-11}{3})$, $(-6,\frac{4}{3})$, $(6,\frac{-26}{3})$. Hubungkan dua titik berbeda, cek yang ketiga dengan substitusi ke $-5x-6y=22$.
21. **L21.** Intersep $(-23,0)$ dan $(0,\frac{23}{7})$.  Titik yang lulus: $(0,\frac{23}{7})$, $(-7,\frac{16}{7})$, $(7,\frac{30}{7})$. Hubungkan dua titik berbeda, cek yang ketiga dengan substitusi ke $x-7y=-23$.
22. **L22.** Intersep $(-12,0)$ dan $(0,24)$.  Titik yang lulus: $(0,24)$, $(1,26)$, $(-1,22)$. Hubungkan dua titik berbeda, cek yang ketiga dengan substitusi ke $-2x+y=24$.
23. **L23.** Intersep $(\frac{-25}{3},0)$ dan $(0,\frac{25}{2})$.  Titik yang lulus: $(0,\frac{25}{2})$, $(-2,\frac{19}{2})$, $(2,\frac{31}{2})$. Hubungkan dua titik berbeda, cek yang ketiga dengan substitusi ke $3x-2y=-25$.
24. **L24.** Intersep $(\frac{-13}{2},0)$ dan $(0,\frac{-26}{3})$.  Titik yang lulus: $(0,\frac{-26}{3})$, $(-3,\frac{-14}{3})$, $(3,\frac{-38}{3})$. Hubungkan dua titik berbeda, cek yang ketiga dengan substitusi ke $-4x-3y=26$.
25. **L25.** Intersep $(0,0)$ dan $(0,0)$. Keduanya sama; gunakan titik berbeda. Titik yang lulus: $(0,0)$, $(4,-5)$, $(-4,5)$. Hubungkan dua titik berbeda, cek yang ketiga dengan substitusi ke $5x+4y=0$.
26. **L26.** Intersep $(-28,0)$ dan $(0,\frac{-28}{5})$.  Titik yang lulus: $(0,\frac{-28}{5})$, $(-5,\frac{-23}{5})$, $(5,\frac{-33}{5})$. Hubungkan dua titik berbeda, cek yang ketiga dengan substitusi ke $-x-5y=28$.
27. **L27.** Intersep $(\frac{-29}{2},0)$ dan $(0,\frac{29}{6})$.  Titik yang lulus: $(0,\frac{29}{6})$, $(-6,\frac{17}{6})$, $(6,\frac{41}{6})$. Hubungkan dua titik berbeda, cek yang ketiga dengan substitusi ke $2x-6y=-29$.
28. **L28.** Intersep $(-10,0)$ dan $(0,\frac{30}{7})$.  Titik yang lulus: $(0,\frac{30}{7})$, $(7,\frac{51}{7})$, $(-7,\frac{9}{7})$. Hubungkan dua titik berbeda, cek yang ketiga dengan substitusi ke $-3x+7y=30$.
29. **L29.** Intersep $(\frac{-31}{4},0)$ dan $(0,31)$.  Titik yang lulus: $(0,31)$, $(-1,27)$, $(1,35)$. Hubungkan dua titik berbeda, cek yang ketiga dengan substitusi ke $4x-y=-31$.
30. **L30.** Intersep $(\frac{-32}{5},0)$ dan $(0,-16)$.  Titik yang lulus: $(0,-16)$, $(-2,-11)$, $(2,-21)$. Hubungkan dua titik berbeda, cek yang ketiga dengan substitusi ke $-5x-2y=32$.
31. **L31.** Garis vertikal $x=0$. Sumbu-$y$. Titik yang lulus: $(0,0)$, $(0,-2)$, $(0,2)$. Hubungkan dua titik berbeda, cek yang ketiga dengan substitusi ke $2x=0$.
32. **L32.** Garis horizontal $y=\frac{7}{3}$. Potong sumbu-$y$, tidak potong sumbu-$x$. Titik yang lulus: $(0,\frac{7}{3})$, $(-3,\frac{7}{3})$, $(3,\frac{7}{3})$. Hubungkan dua titik berbeda, cek yang ketiga dengan substitusi ke $-3y=-7$.
33. **L33.** Garis vertikal $x=\frac{3}{2}$. Potong sumbu-$x$, tidak potong sumbu-$y$. Titik yang lulus: $(\frac{3}{2},0)$, $(\frac{3}{2},4)$, $(\frac{3}{2},-4)$. Hubungkan dua titik berbeda, cek yang ketiga dengan substitusi ke $-4x=-6$.
34. **L34.** Garis horizontal $y=-1$. Potong sumbu-$y$, tidak potong sumbu-$x$. Titik yang lulus: $(0,-1)$, $(5,-1)$, $(-5,-1)$. Hubungkan dua titik berbeda, cek yang ketiga dengan substitusi ke $5y=-5$.
35. **L35.** Garis vertikal $x=0$. Sumbu-$y$. Titik yang lulus: $(0,0)$, $(0,6)$, $(0,-6)$. Hubungkan dua titik berbeda, cek yang ketiga dengan substitusi ke $-6x=0$.
36. **L36.** Garis horizontal $y=\frac{3}{2}$. Potong sumbu-$y$, tidak potong sumbu-$x$. Titik yang lulus: $(0,\frac{3}{2})$, $(-2,\frac{3}{2})$, $(2,\frac{3}{2})$. Hubungkan dua titik berbeda, cek yang ketiga dengan substitusi ke $-2y=-3$.
37. **L37.** Garis vertikal $x=\frac{-2}{3}$. Potong sumbu-$x$, tidak potong sumbu-$y$. Titik yang lulus: $(\frac{-2}{3},0)$, $(\frac{-2}{3},-3)$, $(\frac{-2}{3},3)$. Hubungkan dua titik berbeda, cek yang ketiga dengan substitusi ke $3x=-2$.
38. **L38.** Garis horizontal $y=\frac{1}{4}$. Potong sumbu-$y$, tidak potong sumbu-$x$. Titik yang lulus: $(0,\frac{1}{4})$, $(-4,\frac{1}{4})$, $(4,\frac{1}{4})$. Hubungkan dua titik berbeda, cek yang ketiga dengan substitusi ke $-4y=-1$.
39. **L39.** Garis vertikal $x=0$. Sumbu-$y$. Titik yang lulus: $(0,0)$, $(0,5)$, $(0,-5)$. Hubungkan dua titik berbeda, cek yang ketiga dengan substitusi ke $-5x=0$.
40. **L40.** Garis horizontal $y=\frac{1}{6}$. Potong sumbu-$y$, tidak potong sumbu-$x$. Titik yang lulus: $(0,\frac{1}{6})$, $(6,\frac{1}{6})$, $(-6,\frac{1}{6})$. Hubungkan dua titik berbeda, cek yang ketiga dengan substitusi ke $6y=1$.
41. **L41.** Garis vertikal $x=-1$. Potong sumbu-$x$, tidak potong sumbu-$y$. Titik yang lulus: $(-1,0)$, $(-1,2)$, $(-1,-2)$. Hubungkan dua titik berbeda, cek yang ketiga dengan substitusi ke $-2x=2$.
42. **L42.** Garis horizontal $y=-1$. Potong sumbu-$y$, tidak potong sumbu-$x$. Titik yang lulus: $(0,-1)$, $(-3,-1)$, $(3,-1)$. Hubungkan dua titik berbeda, cek yang ketiga dengan substitusi ke $-3y=3$.
43. **L43.** Intersep $(\frac{-5}{2},0)$ dan $(0,5)$.  Titik yang lulus: $(0,5)$, $(-1,3)$, $(1,7)$. Hubungkan dua titik berbeda, cek yang ketiga dengan substitusi ke $2x-y=-5$.
44. **L44.** Intersep $(\frac{-4}{3},0)$ dan $(0,2)$.  Titik yang lulus: $(0,2)$, $(-2,-1)$, $(2,5)$. Hubungkan dua titik berbeda, cek yang ketiga dengan substitusi ke $3x-2y=-4$.
45. **L45.** Intersep $(\frac{-3}{4},0)$ dan $(0,1)$.  Titik yang lulus: $(0,1)$, $(-3,-3)$, $(3,5)$. Hubungkan dua titik berbeda, cek yang ketiga dengan substitusi ke $4x-3y=-3$.
46. **L46.** Intersep $(\frac{-2}{5},0)$ dan $(0,\frac{1}{2})$.  Titik yang lulus: $(0,\frac{1}{2})$, $(-4,\frac{-9}{2})$, $(4,\frac{11}{2})$. Hubungkan dua titik berbeda, cek yang ketiga dengan substitusi ke $5x-4y=-2$.
47. **L47.** Intersep $(\frac{-1}{2},0)$ dan $(0,\frac{1}{5})$.  Titik yang lulus: $(0,\frac{1}{5})$, $(-5,\frac{-9}{5})$, $(5,\frac{11}{5})$. Hubungkan dua titik berbeda, cek yang ketiga dengan substitusi ke $2x-5y=-1$.
48. **L48.** Intersep $(0,0)$ dan $(0,0)$. Keduanya sama; gunakan titik berbeda. Titik yang lulus: $(0,0)$, $(-1,-3)$, $(1,3)$. Hubungkan dua titik berbeda, cek yang ketiga dengan substitusi ke $3x-y=0$.
49. **L49.** Intersep $(\frac{1}{4},0)$ dan $(0,\frac{-1}{2})$.  Titik yang lulus: $(0,\frac{-1}{2})$, $(-2,\frac{-9}{2})$, $(2,\frac{7}{2})$. Hubungkan dua titik berbeda, cek yang ketiga dengan substitusi ke $4x-2y=1$.
50. **L50.** Intersep $(\frac{2}{5},0)$ dan $(0,\frac{-2}{3})$.  Titik yang lulus: $(0,\frac{-2}{3})$, $(-3,\frac{-17}{3})$, $(3,\frac{13}{3})$. Hubungkan dua titik berbeda, cek yang ketiga dengan substitusi ke $5x-3y=2$.
51. **L51.** Intersep $(\frac{3}{2},0)$ dan $(0,\frac{-3}{4})$.  Titik yang lulus: $(0,\frac{-3}{4})$, $(-4,\frac{-11}{4})$, $(4,\frac{5}{4})$. Hubungkan dua titik berbeda, cek yang ketiga dengan substitusi ke $2x-4y=3$.
52. **L52.** Intersep $(\frac{4}{3},0)$ dan $(0,\frac{-4}{5})$.  Titik yang lulus: $(0,\frac{-4}{5})$, $(-5,\frac{-19}{5})$, $(5,\frac{11}{5})$. Hubungkan dua titik berbeda, cek yang ketiga dengan substitusi ke $3x-5y=4$.
53. **L53.** Intersep $(\frac{5}{4},0)$ dan $(0,-5)$.  Titik yang lulus: $(0,-5)$, $(-1,-9)$, $(1,-1)$. Hubungkan dua titik berbeda, cek yang ketiga dengan substitusi ke $4x-y=5$.
54. **L54.** Intersep $(\frac{6}{5},0)$ dan $(0,-3)$.  Titik yang lulus: $(0,-3)$, $(-2,-8)$, $(2,2)$. Hubungkan dua titik berbeda, cek yang ketiga dengan substitusi ke $5x-2y=6$.
55. **L55.** Intersep $(\frac{-7}{2},0)$ dan $(0,\frac{-7}{3})$.  Titik yang lulus: $(0,\frac{-7}{3})$, $(3,\frac{-13}{3})$, $(-3,\frac{-1}{3})$. Hubungkan dua titik berbeda, cek yang ketiga dengan substitusi ke $2x+3y=-7$.
56. **L56.** Intersep $(\frac{-4}{3},0)$ dan $(0,-1)$.  Titik yang lulus: $(0,-1)$, $(4,-4)$, $(-4,2)$. Hubungkan dua titik berbeda, cek yang ketiga dengan substitusi ke $3x+4y=-4$.
57. **L57.** Intersep $(\frac{-1}{4},0)$ dan $(0,\frac{-1}{5})$.  Titik yang lulus: $(0,\frac{-1}{5})$, $(5,\frac{-21}{5})$, $(-5,\frac{19}{5})$. Hubungkan dua titik berbeda, cek yang ketiga dengan substitusi ke $4x+5y=-1$.
58. **L58.** Intersep $(\frac{2}{5},0)$ dan $(0,\frac{1}{3})$.  Titik yang lulus: $(0,\frac{1}{3})$, $(6,\frac{-14}{3})$, $(-6,\frac{16}{3})$. Hubungkan dua titik berbeda, cek yang ketiga dengan substitusi ke $5x+6y=2$.
59. **L59.** Intersep $(\frac{5}{2},0)$ dan $(0,\frac{5}{7})$.  Titik yang lulus: $(0,\frac{5}{7})$, $(7,\frac{-9}{7})$, $(-7,\frac{19}{7})$. Hubungkan dua titik berbeda, cek yang ketiga dengan substitusi ke $2x+7y=5$.
60. **L60.** Intersep $(\frac{8}{3},0)$ dan $(0,\frac{8}{3})$.  Titik yang lulus: $(0,\frac{8}{3})$, $(3,\frac{-1}{3})$, $(-3,\frac{17}{3})$. Hubungkan dua titik berbeda, cek yang ketiga dengan substitusi ke $3x+3y=8$.
61. **L61.** Intersep $(\frac{11}{4},0)$ dan $(0,\frac{11}{4})$.  Titik yang lulus: $(0,\frac{11}{4})$, $(4,\frac{-5}{4})$, $(-4,\frac{27}{4})$. Hubungkan dua titik berbeda, cek yang ketiga dengan substitusi ke $4x+4y=11$.
62. **L62.** Intersep $(\frac{14}{5},0)$ dan $(0,\frac{14}{5})$.  Titik yang lulus: $(0,\frac{14}{5})$, $(5,\frac{-11}{5})$, $(-5,\frac{39}{5})$. Hubungkan dua titik berbeda, cek yang ketiga dengan substitusi ke $5x+5y=14$.
63. **L63.** Intersep $(\frac{17}{2},0)$ dan $(0,\frac{17}{6})$.  Titik yang lulus: $(0,\frac{17}{6})$, $(6,\frac{5}{6})$, $(-6,\frac{29}{6})$. Hubungkan dua titik berbeda, cek yang ketiga dengan substitusi ke $2x+6y=17$.
64. **L64.** Intersep $(\frac{20}{3},0)$ dan $(0,\frac{20}{7})$.  Titik yang lulus: $(0,\frac{20}{7})$, $(7,\frac{-1}{7})$, $(-7,\frac{41}{7})$. Hubungkan dua titik berbeda, cek yang ketiga dengan substitusi ke $3x+7y=20$.
65. **L65.** Intersep $(\frac{441}{173},0)$ dan $(0,\frac{-441}{251})$.  Titik yang lulus: $(0,\frac{-441}{251})$, $(-251,\frac{-43864}{251})$, $(251,\frac{42982}{251})$. Hubungkan dua titik berbeda, cek yang ketiga dengan substitusi ke $173x-251y=441$.
66. **L66.** Intersep $(\frac{229}{98},0)$ dan $(0,\frac{-229}{135})$.  Titik yang lulus: $(0,\frac{-229}{135})$, $(-270,\frac{-26689}{135})$, $(270,\frac{26231}{135})$. Hubungkan dua titik berbeda, cek yang ketiga dengan substitusi ke $196x-270y=458$.
67. **L67.** Intersep $(\frac{475}{219},0)$ dan $(0,\frac{-475}{289})$.  Titik yang lulus: $(0,\frac{-475}{289})$, $(-289,\frac{-63766}{289})$, $(289,\frac{62816}{289})$. Hubungkan dua titik berbeda, cek yang ketiga dengan substitusi ke $219x-289y=475$.
68. **L68.** Intersep $(\frac{246}{121},0)$ dan $(0,\frac{-123}{77})$.  Titik yang lulus: $(0,\frac{-123}{77})$, $(-308,\frac{-18757}{77})$, $(308,\frac{18511}{77})$. Hubungkan dua titik berbeda, cek yang ketiga dengan substitusi ke $242x-308y=492$.
69. **L69.** Intersep $(\frac{509}{265},0)$ dan $(0,\frac{-509}{327})$.  Titik yang lulus: $(0,\frac{-509}{327})$, $(-327,\frac{-87164}{327})$, $(327,\frac{86146}{327})$. Hubungkan dua titik berbeda, cek yang ketiga dengan substitusi ke $265x-327y=509$.
70. **L70.** Intersep $(\frac{263}{144},0)$ dan $(0,\frac{-263}{173})$.  Titik yang lulus: $(0,\frac{-263}{173})$, $(-346,\frac{-50087}{173})$, $(346,\frac{49561}{173})$. Hubungkan dua titik berbeda, cek yang ketiga dengan substitusi ke $288x-346y=526$.
71. **L71.** Intersep $(\frac{543}{311},0)$ dan $(0,\frac{-543}{365})$.  Titik yang lulus: $(0,\frac{-543}{365})$, $(-365,\frac{-114058}{365})$, $(365,\frac{112972}{365})$. Hubungkan dua titik berbeda, cek yang ketiga dengan substitusi ke $311x-365y=543$.
72. **L72.** Intersep $(\frac{280}{167},0)$ dan $(0,\frac{-35}{24})$.  Titik yang lulus: $(0,\frac{-35}{24})$, $(-384,\frac{-8051}{24})$, $(384,\frac{7981}{24})$. Hubungkan dua titik berbeda, cek yang ketiga dengan substitusi ke $334x-384y=560$.
73. **L73.** Intersep $(\frac{577}{357},0)$ dan $(0,\frac{-577}{403})$.  Titik yang lulus: $(0,\frac{-577}{403})$, $(-403,\frac{-144448}{403})$, $(403,\frac{143294}{403})$. Hubungkan dua titik berbeda, cek yang ketiga dengan substitusi ke $357x-403y=577$.
74. **L74.** Intersep $(\frac{297}{190},0)$ dan $(0,\frac{-297}{211})$.  Titik yang lulus: $(0,\frac{-297}{211})$, $(-422,\frac{-80477}{211})$, $(422,\frac{79883}{211})$. Hubungkan dua titik berbeda, cek yang ketiga dengan substitusi ke $380x-422y=594$.
75. **L75.** Dua titik berbeda menentukan satu garis; titik ketiga dapat menyingkap salah hitung.
76. **L76.** Garis $y=x$; misalnya $(0,0),(1,1),(-2,-2)$.
77. **L77.** Garis $y=-x$.
78. **L78.** Seluruh bidang.
79. **L79.** Himpunan kosong.
80. **L80.** Jarak dari -13 ke nol, yakni 13.
81. **L81.** Komutatif penjumlahan.
82. **L82.** $3x^2+2x-8$.
83. **L83.** $9x-21=0$, jadi $x=7/3$.
84. **L84.** IV, dan sumbu-$y$ negatif.

## 10. Evaluasi penguasaan (25 soal)

1. **U1.** Gambar $-2x+y=0$; tentukan intersep bila ada dan dua titik berbeda serta cek satu titik lain.
2. **U2.** Gambar $-3x-2y=5$; tentukan intersep bila ada dan dua titik berbeda serta cek satu titik lain.
3. **U3.** Gambar $-4x+3y=6$; tentukan intersep bila ada dan dua titik berbeda serta cek satu titik lain.
4. **U4.** Gambar $-5x-4y=0$; tentukan intersep bila ada dan dua titik berbeda serta cek satu titik lain.
5. **U5.** Gambar $-6x+y=8$; tentukan intersep bila ada dan dua titik berbeda serta cek satu titik lain.
6. **U6.** Gambar $-2x-2y=9$; tentukan intersep bila ada dan dua titik berbeda serta cek satu titik lain.
7. **U7.** Gambar $-3x+3y=0$; tentukan intersep bila ada dan dua titik berbeda serta cek satu titik lain.
8. **U8.** Gambar $-4x-4y=11$; tentukan intersep bila ada dan dua titik berbeda serta cek satu titik lain.
9. **U9.** Gambar $-5x+y=12$; tentukan intersep bila ada dan dua titik berbeda serta cek satu titik lain.
10. **U10.** Gambar $-6x-2y=0$; tentukan intersep bila ada dan dua titik berbeda serta cek satu titik lain.
11. **U11.** Gambar $2y=-2$; tentukan intersep bila ada dan dua titik berbeda serta cek satu titik lain.
12. **U12.** Gambar $2x=-1$; tentukan intersep bila ada dan dua titik berbeda serta cek satu titik lain.
13. **U13.** Gambar $4y=0$; tentukan intersep bila ada dan dua titik berbeda serta cek satu titik lain.
14. **U14.** Gambar $4x=1$; tentukan intersep bila ada dan dua titik berbeda serta cek satu titik lain.
15. **U15.** Gambar $6y=2$; tentukan intersep bila ada dan dua titik berbeda serta cek satu titik lain.
16. **U16.** Mengapa titik ketiga berguna tetapi tidak diperlukan untuk menentukan garis?
17. **U17.** Gambar seluruh pasangan $(t,t)$.
18. **U18.** Gambar seluruh pasangan $(-t,t)$.
19. **U19.** Tentukan grafik $0x+0y=0$.
20. **U20.** Tentukan grafik $0x+0y=5$.
21. **U21.** Jelaskan arti $|{-13}|$.
22. **U22.** Sebut sifat $9+v=v+9$.
23. **U23.** Perluas $(3x-4)(x+2)$.
24. **U24.** Selesaikan $3[2(x-2)+x]-9=0$.
25. **U25.** Kuadran $(7,-2)$, dan posisi $(0,-2)$?

## 11. Pembahasan evaluasi (buka sesudah selesai)

1. **U1.** Intersep $(0,0)$ dan $(0,0)$. Keduanya sama; gunakan titik berbeda. Titik yang lulus: $(0,0)$, $(1,2)$, $(-1,-2)$. Hubungkan dua titik berbeda, cek yang ketiga dengan substitusi ke $-2x+y=0$.
2. **U2.** Intersep $(\frac{-5}{3},0)$ dan $(0,\frac{-5}{2})$.  Titik yang lulus: $(0,\frac{-5}{2})$, $(-2,\frac{1}{2})$, $(2,\frac{-11}{2})$. Hubungkan dua titik berbeda, cek yang ketiga dengan substitusi ke $-3x-2y=5$.
3. **U3.** Intersep $(\frac{-3}{2},0)$ dan $(0,2)$.  Titik yang lulus: $(0,2)$, $(3,6)$, $(-3,-2)$. Hubungkan dua titik berbeda, cek yang ketiga dengan substitusi ke $-4x+3y=6$.
4. **U4.** Intersep $(0,0)$ dan $(0,0)$. Keduanya sama; gunakan titik berbeda. Titik yang lulus: $(0,0)$, $(-4,5)$, $(4,-5)$. Hubungkan dua titik berbeda, cek yang ketiga dengan substitusi ke $-5x-4y=0$.
5. **U5.** Intersep $(\frac{-4}{3},0)$ dan $(0,8)$.  Titik yang lulus: $(0,8)$, $(1,14)$, $(-1,2)$. Hubungkan dua titik berbeda, cek yang ketiga dengan substitusi ke $-6x+y=8$.
6. **U6.** Intersep $(\frac{-9}{2},0)$ dan $(0,\frac{-9}{2})$.  Titik yang lulus: $(0,\frac{-9}{2})$, $(-2,\frac{-5}{2})$, $(2,\frac{-13}{2})$. Hubungkan dua titik berbeda, cek yang ketiga dengan substitusi ke $-2x-2y=9$.
7. **U7.** Intersep $(0,0)$ dan $(0,0)$. Keduanya sama; gunakan titik berbeda. Titik yang lulus: $(0,0)$, $(3,3)$, $(-3,-3)$. Hubungkan dua titik berbeda, cek yang ketiga dengan substitusi ke $-3x+3y=0$.
8. **U8.** Intersep $(\frac{-11}{4},0)$ dan $(0,\frac{-11}{4})$.  Titik yang lulus: $(0,\frac{-11}{4})$, $(-4,\frac{5}{4})$, $(4,\frac{-27}{4})$. Hubungkan dua titik berbeda, cek yang ketiga dengan substitusi ke $-4x-4y=11$.
9. **U9.** Intersep $(\frac{-12}{5},0)$ dan $(0,12)$.  Titik yang lulus: $(0,12)$, $(1,17)$, $(-1,7)$. Hubungkan dua titik berbeda, cek yang ketiga dengan substitusi ke $-5x+y=12$.
10. **U10.** Intersep $(0,0)$ dan $(0,0)$. Keduanya sama; gunakan titik berbeda. Titik yang lulus: $(0,0)$, $(-2,6)$, $(2,-6)$. Hubungkan dua titik berbeda, cek yang ketiga dengan substitusi ke $-6x-2y=0$.
11. **U11.** Garis horizontal $y=-1$. Potong sumbu-$y$, tidak potong sumbu-$x$. Titik yang lulus: $(0,-1)$, $(2,-1)$, $(-2,-1)$. Hubungkan dua titik berbeda, cek yang ketiga dengan substitusi ke $2y=-2$.
12. **U12.** Garis vertikal $x=\frac{-1}{2}$. Potong sumbu-$x$, tidak potong sumbu-$y$. Titik yang lulus: $(\frac{-1}{2},0)$, $(\frac{-1}{2},-2)$, $(\frac{-1}{2},2)$. Hubungkan dua titik berbeda, cek yang ketiga dengan substitusi ke $2x=-1$.
13. **U13.** Garis horizontal $y=0$. Sumbu-$x$. Titik yang lulus: $(0,0)$, $(4,0)$, $(-4,0)$. Hubungkan dua titik berbeda, cek yang ketiga dengan substitusi ke $4y=0$.
14. **U14.** Garis vertikal $x=\frac{1}{4}$. Potong sumbu-$x$, tidak potong sumbu-$y$. Titik yang lulus: $(\frac{1}{4},0)$, $(\frac{1}{4},-4)$, $(\frac{1}{4},4)$. Hubungkan dua titik berbeda, cek yang ketiga dengan substitusi ke $4x=1$.
15. **U15.** Garis horizontal $y=\frac{1}{3}$. Potong sumbu-$y$, tidak potong sumbu-$x$. Titik yang lulus: $(0,\frac{1}{3})$, $(6,\frac{1}{3})$, $(-6,\frac{1}{3})$. Hubungkan dua titik berbeda, cek yang ketiga dengan substitusi ke $6y=2$.
16. **U16.** Dua titik berbeda menentukan satu garis; titik ketiga dapat menyingkap salah hitung.
17. **U17.** Garis $y=x$; misalnya $(0,0),(1,1),(-2,-2)$.
18. **U18.** Garis $y=-x$.
19. **U19.** Seluruh bidang.
20. **U20.** Himpunan kosong.
21. **U21.** Jarak dari -13 ke nol, yakni 13.
22. **U22.** Komutatif penjumlahan.
23. **U23.** $3x^2+2x-8$.
24. **U24.** $9x-21=0$, jadi $x=7/3$.
25. **U25.** IV, dan sumbu-$y$ negatif.

## 12. Remediasi dan arah berikutnya

Jika grafik terbalik, baca kembali nomor sumbu dan kasus $x=k$ versus $y=k$. Bila dua intersep berimpit, gunakan tabel; bila pembagian tidak mungkin, jangan paksa rumus intersep. Ulangi pembuktian dua arah sampai dapat menerangkannya tanpa sekadar menunjuk gambar. Selanjutnya kita ukur perubahan arah lewat kemiringan.

**Kredit sumber:** Ellis dan Burzynski, *Elementary Algebra* (R2), §7.4 hlm. 428–448, jawaban hlm. 516–523. Semua contoh, pembuktian pedagogis, data, soal dan gambar di sini ditulis ulang secara orisinal. Bentuk tabel vertikal sumber hlm. 436 pada pasangan dengan ordinat 2 salah cetak; definisi pasangan mengharuskan ordinat 2, bukan 0. Kasus garis berimpit dengan sumbu dan pembuktian parameterisasi merupakan pendalaman. R8 dan R1 tetap diaudit pada unit geometri masing-masing.
