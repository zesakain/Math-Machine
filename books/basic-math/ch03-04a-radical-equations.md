# Bab 3.4 A — Persamaan akar: pembatasan domain, pengkuadratan dan model

**Sumber akademik:** Ellis–Burzynski, *Elementary Algebra* (2009/PDF 2010), §9.7 hlm. 699–704 (PDF 707–712), jawaban hlm. 723–724; Serge Lang, *Basic Mathematics*, Bab 3 §2 hlm. 64–70 (latihan persamaan beberapa akar, khususnya hlm. 70). H34 (akar utama) digunakan kembali; istilah *extraneous* (H35) berasal dari Latin *extraneus*, dari luar, di sini maksudnya calon yang berada di luar himpunan solusi persamaan awal.

Kredit istilah persamaan dan logika telah diberikan pada Bab 1.3–1.4. Penjelasan, soal, dan model angka berikut orisinal.

## 1. Akar di dalam persamaan: ia adalah fungsi dengan syarat

Persamaan akar (*radical equation*) adalah persamaan yang memuat peubah di dalam radikan. Bentuk $\sqrt{3x+1}=4$ meminta kita mencari semua real $x$ yang membuat sisi kiri terdefinisi dan sama dengan sisi kanan. Bentuk $x+\sqrt5=8$ mempunyai akar, tetapi peubah tidak berada di dalamnya; ia dapat diselesaikan seperti persamaan linear.

Tanda akar kuadrat tanpa minus adalah akar utama. Jadi $\sqrt{3x+1}\ge0$ selama terdefinisi. **Dua syarat** muncul sebelum melakukan operasi: $3x+1\ge0$ dan sisi kanan $4\ge0$. Dengan mengkuadratkan:

```math
3x+1=16,\quad 3x=15,\quad x=5.
```

Cek persamaan asli: $\sqrt{16}=4$. Karena domain memenuhi, himpunan solusi $\{5\}$.

Bandingkan $\sqrt{3x+1}=-4$. Sisi kiri nonnegatif, kanan negatif. Tidak ada solusi, bahkan sebelum kuadrat dilakukan. Jika tetap dikuadratkan, akan diperoleh calon $5$, tetapi $\sqrt{16}\ne-4$. Inilah *solusi semu* (lebih tepat, calon semu, bukan solusi sejati). Kuadrat kedua sisi dapat menghilangkan informasi tanda.

## 2. Mengapa mengkuadratkan tidak selalu dapat dibalik?

Untuk real $A,B$, $A=B$ menyiratkan $A^2=B^2$. Tetapi dari $A^2=B^2$ kita hanya tahu $(A-B)(A+B)=0$, sehingga $A=B$ **atau** $A=-B$.

Jika diketahui $A\ge0,B\ge0$, maka dari $A^2=B^2$ boleh kembali ke $A=B$. Bukti: bila $A+B=0$ maka keduanya nol; bila tidak nol, bagi produk nol dengan $A+B$, sehingga $A-B=0$. Hal serupa bila kedua sisi diketahui nonpositif.

Untuk fungsi sembarang $F,G$,

```math
\sqrt{F(x)}=G(x)
\quad\Longleftrightarrow\quad
F(x)=G(x)^2,\quad G(x)\ge0
```

di titik ketika $F,G$ terdefinisi dan real. Bukti kiri ke kanan: kuadrat dan nonnegativitas akar utama. Dari kanan: $F=G^2\ge0$ dan $\sqrt F=\sqrt{G^2}=|G|=G$.

Versi menyelesaikan dengan aman:

1. Tentukan domain semua ekspresi asal (akar, denominator, batas model).
2. Isolasi satu akar jika perlu.
3. Catat tanda sisi lain yang wajib nonnegatif.
4. Kuadratkan dan sederhanakan. Jika masih ada akar, isolasi lagi; catat tanda baru.
5. Selesaikan persamaan calon; mungkin kosong, satu, beberapa, atau seluruh suatu domain.
6. Substitusikan setiap calon pada **persamaan asal**, bukan hanya hasil kuadrat.
7. Tulis himpunan solusi. Bila hanya mencari calon dari persamaan baru, laporkan bahwa belum semua terverifikasi.

Cek tidak dapat dilewati walaupun proses kuadrat biasa berhasil pada banyak contoh. Ia menguji arah balik yang mungkin hilang. Bila setiap langkah benar-benar ekuivalensi dengan syarat tercatat, cek asli masih berguna sebagai pengaman aritmetika.

## 3. Bentuk satu akar dan pergeseran

### Isolasi sebelum kuadrat

```math
2\sqrt{5x-4}-8=0
\Longleftrightarrow \sqrt{5x-4}=4.
```

Domain $x\ge4/5$. Kuadrat memberi $5x-4=16$, $x=4$. Cek asli: $2(4)-8=0$.

Untuk $\sqrt{9-2u}=0$, domain $u\le9/2$. Akar utama nol persis bila radikan nol, jadi $u=9/2$.

Bandingkan:

- $\sqrt{x-7}=0$ berarti $x=7$.
- $\sqrt{x}-7=0$ berarti $\sqrt x=7$, sehingga $x=49$.
- $\sqrt{x-7}=-2$ tidak ada solusi.
- $\sqrt{x}-7=-2$ memberi $\sqrt x=5$, sehingga $x=25$.

Cakupan garis akar adalah bagian penting notasi, berbeda meskipun huruf dan angka sama.

### Sisi kanan peubah

$\sqrt{2x+3}=x$ mensyaratkan $x\ge0$. Kuadrat $x^2=2x+3$, faktorkan $(x-3)(x+1)=0$. Calon 3 dan -1. Cek 3: $\sqrt9=3$. Cek -1: $\sqrt1=1\ne-1$. Jadi hanya 3.

Untuk $\sqrt{4u+5}=u+2$, syarat $u\ge-5/4$ dan $u+2\ge0$. Kuadrat menghasilkan $u^2+4u+4=4u+5$, yakni $u^2=1$. Cek keduanya: $u=1$ memberi $\sqrt9=3$, kanan 3; $u=-1$ memberi $\sqrt1=1$, kanan 1. Kedua calon lolos. Persamaan akar dapat punya lebih dari satu solusi.

## 4. Dua akar utama: kesamaan, selisih, domain dan identitas

Untuk $F,G$ terdefinisi, $\sqrt{F}=\sqrt{G}$ iff $F=G$ dengan $F,G\ge0$. Kedua sisi nonnegatif, sehingga pengkuadratan aman pada domain.

Contoh $\sqrt{5u+2}=\sqrt{3u+12}$. Domain $u\ge-2/5$ (batas dari kedua akar). Kuadrat memberi $2u=10$, $u=5$. Kedua radikan 27. Solusi $\{5\}$.

Contoh $\sqrt{3u-9}-\sqrt{2u-16}=0$. Domain $u\ge8$; samakan akar dan kuadrat memberi $3u-9=2u-16$, $u=-7$. Calon di luar domain; solusi kosong. Substitusi numerik ke ekspresi tak terdefinisi bukan cek lulus.

Jika $\sqrt{2u-4}=\sqrt{2u-4}$, persamaan adalah identitas **pada domain $u\ge2$**, bukan semua real. Jika $\sqrt{2u-4}=\sqrt{2u-7}$, domain $u\ge7/2$ tetapi $-4=-7$ mustahil: kontradiksi pada domain. Definisi identitas/kontradiksi/bersyarat di Bab 1.3 selalu terkait domain.

## 5. Akar di kedua sisi dengan konstanta: dua tahap dan tanda (R1)

Jika $\sqrt{x-3}=4+\sqrt x$, domain $x\ge3$. Kiri lebih kecil daripada $\sqrt x$, kanan lebih besar, sehingga mustahil. Ini bukti urutan; tidak perlu menghitung calon.

Jika $\sqrt{x-3}=3-\sqrt x$, domain $x\ge3$ dan $3-\sqrt x\ge0$ yakni $x\le9$. Kuadrat:

```math
x-3=9-6\sqrt x+x,\qquad 6\sqrt x=12.
```

Maka $\sqrt x=2$ dan $x=4$. Cek $\sqrt1=3-2=1$.

Jika $\sqrt{x-3}=4+2\sqrt x$, lagi tidak ada solusi karena kiri kurang dari $\sqrt x$, kanan lebih besar. Tetapi bila tanda berubah menjadi $\sqrt{x-3}=5-2\sqrt x$, perhitungan juga berubah. Letakkan $t=\sqrt x$; ini substitusi, dengan syarat $\sqrt3\le t\le5/2$. Kuadrat:

```math
t^2-3=(5-2t)^2=25-20t+4t^2,
```

```math
3t^2-20t+28=(t-2)(3t-14)=0.
```

$t=2$ atau $14/3$. Yang kedua melanggar batas $5/2$. Untuk $t=2$, $x=4$, cek asli 1 = 5−4. Dengan substitusi $t$ yang terikat nonnegatif, kita tidak kehilangan arti akar utama.

Untuk pergeseran **plus**, $\sqrt{x+8}=2+\sqrt x$: domain $x\ge0$, kanan positif. Kuadratkan $x+8=4+4\sqrt x+x$, sehingga $\sqrt x=1$, $x=1$. Cek $\sqrt9=2+1=3$. Jika tanda minus $\sqrt{x+8}=2-\sqrt x$, tidak ada solusi: kiri sekurang-kurangnya $\sqrt8>2$, kanan paling besar 2. 

Variasi dengan solusi rasional bukan integer: $\sqrt{x-5}=4-\sqrt x$ memerlukan $5\le x\le16$. Kuadrat $x-5=16-8\sqrt x+x$, sehingga $\sqrt x=21/8$, $x=441/64$. Cek $\sqrt{441/64-5}=\sqrt{121/64}=11/8=4-21/8$. Versi plus $4+\sqrt x$ tak mungkin.

### Dua tahap eksplisit

Selesaikan $\sqrt{x+5}+\sqrt{x-2}=7$. Domain $x\ge2$. Isolasi: $\sqrt{x+5}=7-\sqrt{x-2}$ dengan $x\le51$. Kuadrat:

```math
x+5=49-14\sqrt{x-2}+x-2
\quad\Rightarrow\quad14\sqrt{x-2}=42.
```

Akar yang tersisa 3; kuadrat lagi memberi $x-2=9$, $x=11$. Cek $\sqrt{16}+\sqrt9=4+3=7$. Selisih dua radikan tetap adalah 7; proses tidak harus selalu menghasilkan kuadrat tingkat tinggi. Jika persamaan yang lebih panjang muncul, pecah langkah, simpan batas tanda dan kerjakan sampai calon dapat dicek.

## 6. Tujuh keluarga aplikasi: model bukan hukum tanpa batas

Di setiap model, peubah memiliki satuan, domain fisik, dan kadang batas integer. Aljabar menghasilkan konsekuensi **jika model diasumsikan berlaku**; ia tidak membuktikan model cocok dengan kenyataan. Angka berikut baru, bukan salinan sumber.

### Produksi dengan jumlah pekerja

Misalkan keluaran harian diperkirakan dengan model

```math
Q=300+12\sqrt{A+64},
```

dengan A jumlah pekerja, yaitu bilangan bulat nonnegatif. Jika A=36, perhitungan memberikan $Q=300+120=420$.

Untuk mencapai keluaran 480, susun persamaan. Kurangi 300 dari kedua ruas, lalu bagi dengan 12:

```math
12\sqrt{A+64}=180,\qquad \sqrt{A+64}=15.
```

Kuadratkan kedua ruas (keduanya nonnegatif):

```math
A+64=225,\qquad A=161.
```

Cek substitusi pada model asli. Jika target lain menghasilkan jumlah pekerja yang bukan bilangan bulat, tidak ada solusi jumlah pekerja tepat pada model. Membulatkan untuk mencapai target minimal perlu mempertimbangkan apakah fungsi meningkat serta kemampuan nyata.

### Penjualan toko

$S=80+8\sqrt{E+9}$ adalah model taksiran jumlah transaksi harian dengan $E$ karyawan nonnegatif integer. Jika $E=16$, $S=120$. Jika $E=11$, $\sqrt{20}\approx4.472$, $S\approx115.8$ (sekitar 116). Target 144 memberi $\sqrt{E+9}=8$, $E=55$. Ini bukan jaminan transaksi karena model adalah perkiraan.

### Frekuensi resonansi LC ideal

Dalam model rangkaian LC ideal, $f=1/(2\pi\sqrt{LC})$ untuk induktansi $L>0$ (henry), kapasitansi $C>0$ (farad) dan frekuensi $f>0$ (hertz). Untuk $L=1/4$ H, $C=1/100$ F, $\sqrt{LC}=1/20$, jadi $f=10/\pi\approx3.18$ Hz. Sebaliknya jika $f=5/\pi$ Hz dan $C=1/100$ F, isolasi akar:

```math
\sqrt{LC}=\frac1{2\pi f}=\frac1{10},\quad
LC=\frac1{100},\quad L=1\text{ H}.
```

Ini contoh matematika dari model ideal, tanpa memperkirakan rugi-rugi, parasitik atau pengukuran aktual.

### Model ideal gaya dengan jarak

Ambil model hipotetis $F=k/r^2$ dengan $k=240$ unit yang sesuai, $r>0$. Untuk $r=4$ cm, $F=15$ unit gaya. Bila $F=60$, $r^2=4$, hanya $r=2$ cm karena jarak positif. Sumber menuliskan model pole magnetik ideal $F=mm'/r^2$; ia digunakan sebagai latihan invers kuadrat, bukan klaim bahwa monopole magnetik terisolasi ada dalam dunia nyata.

### Kecepatan aliran keluar

Dalam model satuan imperial sederhana $V=8\sqrt h$ ft/s dengan $h\ge0$ ft, tinggi $h=25$ ft memberi $V=40$ ft/s. Kecepatan 32 ft/s memberi $\sqrt h=4$, $h=16$ ft. Nilai tinggi nol memberi kecepatan model nol. Penyederhanaan ini bergantung pada model gravitasi/fluida ideal.

### Pendulum sudut kecil

Model periode $T=2\pi\sqrt{L/32}$ detik untuk panjang $L>0$ ft mendekati pendulum sudut kecil. $L=8$ ft memberi $T=\pi$ s. Jika periode $T=3\pi/2$ s, $\sqrt{L/32}=3/4$, sehingga $L=18$ ft. Hasil dalam kaki, bukan sentimeter; konversi satuan bila diminta. Model tidak menyatakan periode sama persis untuk amplitudo arbitrer.

### Energi kinetik klasik

$K=mv^2/2$ dengan massa $m>0$. Bila $m=3$ kg, kelajuan $v=4$ m/s, $K=24$ J. Bila $K=54$ J dan $m=3$, $v^2=36$, kelajuan 6 m/s (nonnegatif). Jika $v$ adalah komponen kecepatan bertanda, kemungkinan $v=6$ atau $v=-6$; energi tidak mengandung arah. Rumus klasik ini model mekanika pada wilayah berlakunya, bukan pengganti teori relativistik.

## 7. Review lima keterampilan sebelumnya

- Eksponen: $(x^3(x-2)^2)^2/[x^{-2}(x-2)^{-1}]=x^8(x-2)^5$ pada $x\ne0,2$. Penyebut asli tetap menentukan domain.
- Persamaan $y+4=y+9$ kontradiksi; $2y+4=2(y+2)$ identitas semua real; $3y+4=10$ bersyarat, hanya 2.
- Kemiringan positif: garis naik ke kanan; negatif: turun. Garis horizontal kemiringan nol dan vertikal tidak terdefinisi, bukan negatif/positif.
- $\sqrt{(u-4)^6(u+1)^4}=|u-4|^3(u+1)^2$ untuk semua real. Keduanya pangkat genap, sehingga domain semua real; tanda mutlak tepat.
- $(3+\sqrt7)(5-\sqrt7)=8+2\sqrt7$. Distribusi menghasilkan empat kontribusi $15-3\sqrt7+5\sqrt7-7$.

**Epistemologi:** suatu persamaan meminta himpunan input; suatu identitas adalah pernyataan universal atas domain. Mengkuadratkan sering memberi kondisi perlu, tetapi bukan kondisi cukup tanpa tanda. Model empiris memiliki batas penggunaan; solusi aljabar eksak di dalam model tidak membuktikan model benar pada setiap situasi nyata.

## 8. Latihan bertingkat (123 soal)

Kerjakan tanpa kunci terlebih dahulu. Nyatakan domain jika ada peubah; bentuk ekuivalen yang berbeda tetap benar apabila domain identik.

### Tingkat 1 — Satu akar, syarat tanda dan isolasi

1. Selesaikan $\sqrt{2x-3}=3$.
2. Selesaikan $\sqrt{3x-2}=4$.
3. Selesaikan $\sqrt{4x-1}=5$.
4. Selesaikan $\sqrt{5x+0}=6$.
5. Selesaikan $\sqrt{6x+1}=3$.
6. Selesaikan $\sqrt{2x+2}=4$.
7. Selesaikan $\sqrt{3x+3}=5$.
8. Selesaikan $\sqrt{4x-3}=6$.
9. Selesaikan $\sqrt{5x-2}=3$.
10. Selesaikan $\sqrt{6x-1}=4$.
11. Selesaikan $\sqrt{2x+0}=5$.
12. Selesaikan $\sqrt{3x+1}=6$.
13. Selesaikan $\sqrt{4x+2}=3$.
14. Selesaikan $\sqrt{5x+3}=4$.
15. Selesaikan $\sqrt{6x-3}=5$.
16. Selesaikan $\sqrt{2x-2}=6$.
17. Selesaikan $\sqrt{3x-1}=3$.
18. Selesaikan $\sqrt{4x+0}=4$.
19. Selesaikan $\sqrt{5x+1}=5$.
20. Selesaikan $\sqrt{6x+2}=6$.
21. Selesaikan $\sqrt{2x+3}=-2$.
22. Selesaikan $\sqrt{3x+4}=-3$.
23. Selesaikan $\sqrt{4x+5}=-4$.
24. Selesaikan $\sqrt{5x+6}=-5$.
25. Selesaikan $\sqrt{2x+7}=-6$.
26. Selesaikan $\sqrt{3x+8}=-2$.
27. Selesaikan $\sqrt{4x+9}=-3$.
28. Selesaikan $\sqrt{5x+10}=-4$.
29. Selesaikan $\sqrt{2x+11}=-5$.
30. Selesaikan $\sqrt{3x+12}=-6$.
31. Selesaikan $2\sqrt{x-2}-4=0$.
32. Selesaikan $3\sqrt{x-3}-9=0$.
33. Selesaikan $4\sqrt{x-4}-16=0$.
34. Selesaikan $5\sqrt{x-5}-25=0$.
35. Selesaikan $6\sqrt{x-6}-12=0$.
36. Selesaikan $2\sqrt{x-7}-6=0$.
37. Selesaikan $3\sqrt{x-8}-12=0$.
38. Selesaikan $4\sqrt{x-9}-20=0$.
39. Selesaikan $5\sqrt{x-10}-10=0$.
40. Selesaikan $6\sqrt{x-11}-18=0$.
41. Selesaikan $2\sqrt{x-12}-8=0$.
42. Selesaikan $3\sqrt{x-13}-15=0$.
43. Bandingkan solusi $\sqrt{x-5}=0$ dan $\sqrt x-5=0$.
44. Bandingkan solusi $\sqrt{x-6}=0$ dan $\sqrt x-6=0$.
45. Bandingkan solusi $\sqrt{x-7}=0$ dan $\sqrt x-7=0$.
46. Bandingkan solusi $\sqrt{x-8}=0$ dan $\sqrt x-8=0$.
47. Bandingkan solusi $\sqrt{x-9}=0$ dan $\sqrt x-9=0$.
48. Bandingkan solusi $\sqrt{x-10}=0$ dan $\sqrt x-10=0$.
49. Bandingkan solusi $\sqrt{x-11}=0$ dan $\sqrt x-11=0$.
50. Bandingkan solusi $\sqrt{x-12}=0$ dan $\sqrt x-12=0$.
51. Bandingkan solusi $\sqrt{x-13}=0$ dan $\sqrt x-13=0$.
52. Bandingkan solusi $\sqrt{x-14}=0$ dan $\sqrt x-14=0$.
### Tingkat 2 — Dua akar dan domain

53. Selesaikan $\sqrt{3x+2}=\sqrt{1x+4}$.
54. Selesaikan $\sqrt{4x+3}=\sqrt{2x+7}$.
55. Selesaikan $\sqrt{5x+4}=\sqrt{3x+10}$.
56. Selesaikan $\sqrt{6x+5}=\sqrt{4x+13}$.
57. Selesaikan $\sqrt{7x+6}=\sqrt{5x+16}$.
58. Selesaikan $\sqrt{3x+7}=\sqrt{1x+19}$.
59. Selesaikan $\sqrt{4x+8}=\sqrt{2x+22}$.
60. Selesaikan $\sqrt{5x+9}=\sqrt{3x+11}$.
61. Selesaikan $\sqrt{6x+10}=\sqrt{4x+14}$.
62. Selesaikan $\sqrt{7x+11}=\sqrt{5x+17}$.
63. Selesaikan $\sqrt{3x+12}=\sqrt{1x+20}$.
64. Selesaikan $\sqrt{4x+13}=\sqrt{2x+23}$.
65. Selesaikan $\sqrt{5x+14}=\sqrt{3x+26}$.
66. Selesaikan $\sqrt{6x+15}=\sqrt{4x+29}$.
67. Selesaikan $\sqrt{7x+16}=\sqrt{5x+18}$.
68. Selesaikan $\sqrt{3x+17}=\sqrt{1x+21}$.
69. Selesaikan $\sqrt{4x+18}=\sqrt{2x+24}$.
70. Selesaikan $\sqrt{5x+19}=\sqrt{3x+27}$.
71. Selesaikan $\sqrt{6x+20}=\sqrt{4x+30}$.
72. Selesaikan $\sqrt{7x+21}=\sqrt{5x+33}$.
73. Selesaikan $\sqrt{3x+3}-\sqrt{1x-3}=0$.
74. Selesaikan $\sqrt{4x+4}-\sqrt{2x-4}=0$.
75. Selesaikan $\sqrt{5x+5}-\sqrt{3x-5}=0$.
76. Selesaikan $\sqrt{6x+6}-\sqrt{4x-6}=0$.
77. Selesaikan $\sqrt{7x+7}-\sqrt{5x-7}=0$.
78. Selesaikan $\sqrt{3x+8}-\sqrt{1x-8}=0$.
79. Selesaikan $\sqrt{4x+9}-\sqrt{2x-9}=0$.
80. Selesaikan $\sqrt{5x+10}-\sqrt{3x-10}=0$.
81. Selesaikan $\sqrt{6x+11}-\sqrt{4x-11}=0$.
82. Selesaikan $\sqrt{7x+12}-\sqrt{5x-12}=0$.
83. Selesaikan $\sqrt{4x-1}=\sqrt{4x-1}$ dan $\sqrt{4x-1}=\sqrt{4x-2}$.
84. Selesaikan $\sqrt{5x-2}=\sqrt{5x-2}$ dan $\sqrt{5x-2}=\sqrt{5x-3}$.
85. Selesaikan $\sqrt{6x-3}=\sqrt{6x-3}$ dan $\sqrt{6x-3}=\sqrt{6x-4}$.
86. Selesaikan $\sqrt{7x-1}=\sqrt{7x-1}$ dan $\sqrt{7x-1}=\sqrt{7x-2}$.
87. Selesaikan $\sqrt{8x-2}=\sqrt{8x-2}$ dan $\sqrt{8x-2}=\sqrt{8x-3}$.
88. Selesaikan $\sqrt{9x-3}=\sqrt{9x-3}$ dan $\sqrt{9x-3}=\sqrt{9x-4}$.
89. Selesaikan $\sqrt{10x-1}=\sqrt{10x-1}$ dan $\sqrt{10x-1}=\sqrt{10x-2}$.
90. Selesaikan $\sqrt{11x-2}=\sqrt{11x-2}$ dan $\sqrt{11x-2}=\sqrt{11x-3}$.
91. Selesaikan $\sqrt{12x-3}=\sqrt{12x-3}$ dan $\sqrt{12x-3}=\sqrt{12x-4}$.
92. Selesaikan $\sqrt{13x-1}=\sqrt{13x-1}$ dan $\sqrt{13x-1}=\sqrt{13x-2}$.
### Tingkat 3 — Pergeseran dan tanda berlawanan

93. Selesaikan $\sqrt{x+0}+\sqrt x=4$.
94. Selesaikan $\sqrt{x+0}+\sqrt x=6$.
95. Selesaikan $\sqrt{x+0}+\sqrt x=8$.
96. Selesaikan $\sqrt{x+0}+\sqrt x=10$.
97. Selesaikan $\sqrt{x+32}+\sqrt x=8$.
98. Selesaikan $\sqrt{x-5}+\sqrt x=5$.
99. Selesaikan $\sqrt{x-7}+\sqrt x=7$.
100. Selesaikan $\sqrt{x-9}+\sqrt x=9$.
101. Selesaikan $\sqrt{x+21}+\sqrt x=7$.
102. Selesaikan $\sqrt{x+27}+\sqrt x=9$.
103. Selesaikan $\sqrt{x-8}=5+\sqrt x$.
104. Selesaikan $\sqrt{x-8}=4-\sqrt x$.
105. Selesaikan $\sqrt{x+15}=3+\sqrt x$.
106. Selesaikan $\sqrt{x+15}=3-\sqrt x$.
107. Selesaikan $\sqrt{x-7}=2+2\sqrt x$.
108. Selesaikan $\sqrt{x-7}=10-2\sqrt x$.
109. Selesaikan $\sqrt{x-4}=3-\sqrt x$.
110. Selesaikan $\sqrt{3x+4}=x$.
111. Selesaikan $\sqrt{6x+13}=x+3$.
### Tingkat 4 — Model dan review

112. Model $Q=200+15\sqrt{A+25}$. Berapa $Q$ untuk $A=39$, dan $A$ jika target 380?
113. Model $S=40+9\sqrt{E+16}$. Hitung $S$ untuk $E=20$ dan $E$ untuk $S=130$.
114. Model $f=1/(2\pi\sqrt{LC})$. Hitung $f$ jika $L=1/4$ H dan $C=1/400$ F, lalu $L$ jika $C=1/400$ F dan $f=5/\pi$ Hz.
115. Model $F=360/r^2$ dengan $r>0$. Berapa $F$ untuk $r=6$ cm dan $r$ jika $F=40$?
116. Model aliran $V=8\sqrt h$ ft/s, $h$ ft. Hitung untuk $h=49$ serta tinggi saat $V=48$ ft/s.
117. Pendulum $T=2\pi\sqrt{L/32}$ s. Hitung jika $L=2$ ft dan panjang saat $T=2\pi$ s.
118. $K=mv^2/2$. Berapa energi untuk $m=8$ kg dan kelajuan 3 m/s? Jika $K=100$ J, massa sama, berapa kelajuan?
119. Sederhanakan $(x^2(x+1)^3)^3/[x^{-1}(x+1)^{-2}]$ dengan domain.
120. Klasifikasikan $x+8=x+8$, $x+8=x+7$, $2x+8=12$.
121. Apa tanda kemiringan garis turun ke kanan, horizontal, naik ke kanan dan vertikal?
122. Sederhanakan $\sqrt{(x-6)^8(x+3)^6}$.
123. Kalikan $(6-\sqrt{11})(2+\sqrt{11})$.

## 9. Pembahasan latihan

1. Domain $2x-3\ge0$. Kuadrat: $2x=12$. $x=\frac{12}{2}$; radikan 9, akar 3, cocok.
2. Domain $3x-2\ge0$. Kuadrat: $3x=18$. $x=\frac{18}{3}$; radikan 16, akar 4, cocok.
3. Domain $4x-1\ge0$. Kuadrat: $4x=26$. $x=\frac{26}{4}$; radikan 25, akar 5, cocok.
4. Domain $5x+0\ge0$. Kuadrat: $5x=36$. $x=\frac{36}{5}$; radikan 36, akar 6, cocok.
5. Domain $6x+1\ge0$. Kuadrat: $6x=8$. $x=\frac{8}{6}$; radikan 9, akar 3, cocok.
6. Domain $2x+2\ge0$. Kuadrat: $2x=14$. $x=\frac{14}{2}$; radikan 16, akar 4, cocok.
7. Domain $3x+3\ge0$. Kuadrat: $3x=22$. $x=\frac{22}{3}$; radikan 25, akar 5, cocok.
8. Domain $4x-3\ge0$. Kuadrat: $4x=39$. $x=\frac{39}{4}$; radikan 36, akar 6, cocok.
9. Domain $5x-2\ge0$. Kuadrat: $5x=11$. $x=\frac{11}{5}$; radikan 9, akar 3, cocok.
10. Domain $6x-1\ge0$. Kuadrat: $6x=17$. $x=\frac{17}{6}$; radikan 16, akar 4, cocok.
11. Domain $2x+0\ge0$. Kuadrat: $2x=25$. $x=\frac{25}{2}$; radikan 25, akar 5, cocok.
12. Domain $3x+1\ge0$. Kuadrat: $3x=35$. $x=\frac{35}{3}$; radikan 36, akar 6, cocok.
13. Domain $4x+2\ge0$. Kuadrat: $4x=7$. $x=\frac{7}{4}$; radikan 9, akar 3, cocok.
14. Domain $5x+3\ge0$. Kuadrat: $5x=13$. $x=\frac{13}{5}$; radikan 16, akar 4, cocok.
15. Domain $6x-3\ge0$. Kuadrat: $6x=28$. $x=\frac{28}{6}$; radikan 25, akar 5, cocok.
16. Domain $2x-2\ge0$. Kuadrat: $2x=38$. $x=\frac{38}{2}$; radikan 36, akar 6, cocok.
17. Domain $3x-1\ge0$. Kuadrat: $3x=10$. $x=\frac{10}{3}$; radikan 9, akar 3, cocok.
18. Domain $4x+0\ge0$. Kuadrat: $4x=16$. $x=\frac{16}{4}$; radikan 16, akar 4, cocok.
19. Domain $5x+1\ge0$. Kuadrat: $5x=24$. $x=\frac{24}{5}$; radikan 25, akar 5, cocok.
20. Domain $6x+2\ge0$. Kuadrat: $6x=34$. $x=\frac{34}{6}$; radikan 36, akar 6, cocok.
21. Domain $x\ge-3/2$, tetapi akar utama tak negatif dan kanan negatif. Himpunan kosong; calon hasil kuadrat akan gagal.
22. Domain $x\ge-4/3$, tetapi akar utama tak negatif dan kanan negatif. Himpunan kosong; calon hasil kuadrat akan gagal.
23. Domain $x\ge-5/4$, tetapi akar utama tak negatif dan kanan negatif. Himpunan kosong; calon hasil kuadrat akan gagal.
24. Domain $x\ge-6/5$, tetapi akar utama tak negatif dan kanan negatif. Himpunan kosong; calon hasil kuadrat akan gagal.
25. Domain $x\ge-7/2$, tetapi akar utama tak negatif dan kanan negatif. Himpunan kosong; calon hasil kuadrat akan gagal.
26. Domain $x\ge-8/3$, tetapi akar utama tak negatif dan kanan negatif. Himpunan kosong; calon hasil kuadrat akan gagal.
27. Domain $x\ge-9/4$, tetapi akar utama tak negatif dan kanan negatif. Himpunan kosong; calon hasil kuadrat akan gagal.
28. Domain $x\ge-10/5$, tetapi akar utama tak negatif dan kanan negatif. Himpunan kosong; calon hasil kuadrat akan gagal.
29. Domain $x\ge-11/2$, tetapi akar utama tak negatif dan kanan negatif. Himpunan kosong; calon hasil kuadrat akan gagal.
30. Domain $x\ge-12/3$, tetapi akar utama tak negatif dan kanan negatif. Himpunan kosong; calon hasil kuadrat akan gagal.
31. Isolasi akar $=\ 2$, sehingga $x=6$. Cek: akar 2, sisi asli 4-4=0.
32. Isolasi akar $=\ 3$, sehingga $x=12$. Cek: akar 3, sisi asli 9-9=0.
33. Isolasi akar $=\ 4$, sehingga $x=20$. Cek: akar 4, sisi asli 16-16=0.
34. Isolasi akar $=\ 5$, sehingga $x=30$. Cek: akar 5, sisi asli 25-25=0.
35. Isolasi akar $=\ 2$, sehingga $x=10$. Cek: akar 2, sisi asli 12-12=0.
36. Isolasi akar $=\ 3$, sehingga $x=16$. Cek: akar 3, sisi asli 6-6=0.
37. Isolasi akar $=\ 4$, sehingga $x=24$. Cek: akar 4, sisi asli 12-12=0.
38. Isolasi akar $=\ 5$, sehingga $x=34$. Cek: akar 5, sisi asli 20-20=0.
39. Isolasi akar $=\ 2$, sehingga $x=14$. Cek: akar 2, sisi asli 10-10=0.
40. Isolasi akar $=\ 3$, sehingga $x=20$. Cek: akar 3, sisi asli 18-18=0.
41. Isolasi akar $=\ 4$, sehingga $x=28$. Cek: akar 4, sisi asli 8-8=0.
42. Isolasi akar $=\ 5$, sehingga $x=38$. Cek: akar 5, sisi asli 15-15=0.
43. Pertama $x=5$ (radikan nol); kedua $x=25$ (akar 5). Keduanya memenuhi domain masing-masing.
44. Pertama $x=6$ (radikan nol); kedua $x=36$ (akar 6). Keduanya memenuhi domain masing-masing.
45. Pertama $x=7$ (radikan nol); kedua $x=49$ (akar 7). Keduanya memenuhi domain masing-masing.
46. Pertama $x=8$ (radikan nol); kedua $x=64$ (akar 8). Keduanya memenuhi domain masing-masing.
47. Pertama $x=9$ (radikan nol); kedua $x=81$ (akar 9). Keduanya memenuhi domain masing-masing.
48. Pertama $x=10$ (radikan nol); kedua $x=100$ (akar 10). Keduanya memenuhi domain masing-masing.
49. Pertama $x=11$ (radikan nol); kedua $x=121$ (akar 11). Keduanya memenuhi domain masing-masing.
50. Pertama $x=12$ (radikan nol); kedua $x=144$ (akar 12). Keduanya memenuhi domain masing-masing.
51. Pertama $x=13$ (radikan nol); kedua $x=169$ (akar 13). Keduanya memenuhi domain masing-masing.
52. Pertama $x=14$ (radikan nol); kedua $x=196$ (akar 14). Keduanya memenuhi domain masing-masing.
53. Samakan radikan pada irisan domain: $2x=2$, jadi $x=1$. Kedua radikan 5, positif, sehingga cek lulus.
54. Samakan radikan pada irisan domain: $2x=4$, jadi $x=2$. Kedua radikan 11, positif, sehingga cek lulus.
55. Samakan radikan pada irisan domain: $2x=6$, jadi $x=3$. Kedua radikan 19, positif, sehingga cek lulus.
56. Samakan radikan pada irisan domain: $2x=8$, jadi $x=4$. Kedua radikan 29, positif, sehingga cek lulus.
57. Samakan radikan pada irisan domain: $2x=10$, jadi $x=5$. Kedua radikan 41, positif, sehingga cek lulus.
58. Samakan radikan pada irisan domain: $2x=12$, jadi $x=6$. Kedua radikan 25, positif, sehingga cek lulus.
59. Samakan radikan pada irisan domain: $2x=14$, jadi $x=7$. Kedua radikan 36, positif, sehingga cek lulus.
60. Samakan radikan pada irisan domain: $2x=2$, jadi $x=1$. Kedua radikan 14, positif, sehingga cek lulus.
61. Samakan radikan pada irisan domain: $2x=4$, jadi $x=2$. Kedua radikan 22, positif, sehingga cek lulus.
62. Samakan radikan pada irisan domain: $2x=6$, jadi $x=3$. Kedua radikan 32, positif, sehingga cek lulus.
63. Samakan radikan pada irisan domain: $2x=8$, jadi $x=4$. Kedua radikan 24, positif, sehingga cek lulus.
64. Samakan radikan pada irisan domain: $2x=10$, jadi $x=5$. Kedua radikan 33, positif, sehingga cek lulus.
65. Samakan radikan pada irisan domain: $2x=12$, jadi $x=6$. Kedua radikan 44, positif, sehingga cek lulus.
66. Samakan radikan pada irisan domain: $2x=14$, jadi $x=7$. Kedua radikan 57, positif, sehingga cek lulus.
67. Samakan radikan pada irisan domain: $2x=2$, jadi $x=1$. Kedua radikan 23, positif, sehingga cek lulus.
68. Samakan radikan pada irisan domain: $2x=4$, jadi $x=2$. Kedua radikan 23, positif, sehingga cek lulus.
69. Samakan radikan pada irisan domain: $2x=6$, jadi $x=3$. Kedua radikan 30, positif, sehingga cek lulus.
70. Samakan radikan pada irisan domain: $2x=8$, jadi $x=4$. Kedua radikan 39, positif, sehingga cek lulus.
71. Samakan radikan pada irisan domain: $2x=10$, jadi $x=5$. Kedua radikan 50, positif, sehingga cek lulus.
72. Samakan radikan pada irisan domain: $2x=12$, jadi $x=6$. Kedua radikan 63, positif, sehingga cek lulus.
73. Kuadrat setelah isolasi: $2x=-6$, calon $x=-3$. Radikan kedua negatif pada calon itu, jadi kosong.
74. Kuadrat setelah isolasi: $2x=-8$, calon $x=-4$. Radikan kedua negatif pada calon itu, jadi kosong.
75. Kuadrat setelah isolasi: $2x=-10$, calon $x=-5$. Radikan kedua negatif pada calon itu, jadi kosong.
76. Kuadrat setelah isolasi: $2x=-12$, calon $x=-6$. Radikan kedua negatif pada calon itu, jadi kosong.
77. Kuadrat setelah isolasi: $2x=-14$, calon $x=-7$. Radikan kedua negatif pada calon itu, jadi kosong.
78. Kuadrat setelah isolasi: $2x=-16$, calon $x=-8$. Radikan kedua negatif pada calon itu, jadi kosong.
79. Kuadrat setelah isolasi: $2x=-18$, calon $x=-9$. Radikan kedua negatif pada calon itu, jadi kosong.
80. Kuadrat setelah isolasi: $2x=-20$, calon $x=-10$. Radikan kedua negatif pada calon itu, jadi kosong.
81. Kuadrat setelah isolasi: $2x=-22$, calon $x=-11$. Radikan kedua negatif pada calon itu, jadi kosong.
82. Kuadrat setelah isolasi: $2x=-24$, calon $x=-12$. Radikan kedua negatif pada calon itu, jadi kosong.
83. Identitas pertama pada $x\ge1/4$; kedua kontradiksi 1≠2 setelah menyamakan radikan, sehingga kosong.
84. Identitas pertama pada $x\ge2/5$; kedua kontradiksi 2≠3 setelah menyamakan radikan, sehingga kosong.
85. Identitas pertama pada $x\ge3/6$; kedua kontradiksi 3≠4 setelah menyamakan radikan, sehingga kosong.
86. Identitas pertama pada $x\ge1/7$; kedua kontradiksi 1≠2 setelah menyamakan radikan, sehingga kosong.
87. Identitas pertama pada $x\ge2/8$; kedua kontradiksi 2≠3 setelah menyamakan radikan, sehingga kosong.
88. Identitas pertama pada $x\ge3/9$; kedua kontradiksi 3≠4 setelah menyamakan radikan, sehingga kosong.
89. Identitas pertama pada $x\ge1/10$; kedua kontradiksi 1≠2 setelah menyamakan radikan, sehingga kosong.
90. Identitas pertama pada $x\ge2/11$; kedua kontradiksi 2≠3 setelah menyamakan radikan, sehingga kosong.
91. Identitas pertama pada $x\ge3/12$; kedua kontradiksi 3≠4 setelah menyamakan radikan, sehingga kosong.
92. Identitas pertama pada $x\ge1/13$; kedua kontradiksi 1≠2 setelah menyamakan radikan, sehingga kosong.
93. Domain kedua akar; isolasi akar pertama, sisi kanan harus nonnegatif. Kuadrat: $2(4)\sqrt x=16$, maka $\sqrt x=2$ dan $x=4$. Cek: akar pertama 2, kedua 2, jumlah 4.
94. Domain kedua akar; isolasi akar pertama, sisi kanan harus nonnegatif. Kuadrat: $2(6)\sqrt x=36$, maka $\sqrt x=3$ dan $x=9$. Cek: akar pertama 3, kedua 3, jumlah 6.
95. Domain kedua akar; isolasi akar pertama, sisi kanan harus nonnegatif. Kuadrat: $2(8)\sqrt x=64$, maka $\sqrt x=4$ dan $x=16$. Cek: akar pertama 4, kedua 4, jumlah 8.
96. Domain kedua akar; isolasi akar pertama, sisi kanan harus nonnegatif. Kuadrat: $2(10)\sqrt x=100$, maka $\sqrt x=5$ dan $x=25$. Cek: akar pertama 5, kedua 5, jumlah 10.
97. Domain kedua akar; isolasi akar pertama, sisi kanan harus nonnegatif. Kuadrat: $2(8)\sqrt x=32$, maka $\sqrt x=2$ dan $x=4$. Cek: akar pertama 6, kedua 2, jumlah 8.
98. Domain kedua akar; isolasi akar pertama, sisi kanan harus nonnegatif. Kuadrat: $2(5)\sqrt x=30$, maka $\sqrt x=3$ dan $x=9$. Cek: akar pertama 2, kedua 3, jumlah 5.
99. Domain kedua akar; isolasi akar pertama, sisi kanan harus nonnegatif. Kuadrat: $2(7)\sqrt x=56$, maka $\sqrt x=4$ dan $x=16$. Cek: akar pertama 3, kedua 4, jumlah 7.
100. Domain kedua akar; isolasi akar pertama, sisi kanan harus nonnegatif. Kuadrat: $2(9)\sqrt x=90$, maka $\sqrt x=5$ dan $x=25$. Cek: akar pertama 4, kedua 5, jumlah 9.
101. Domain kedua akar; isolasi akar pertama, sisi kanan harus nonnegatif. Kuadrat: $2(7)\sqrt x=28$, maka $\sqrt x=2$ dan $x=4$. Cek: akar pertama 5, kedua 2, jumlah 7.
102. Domain kedua akar; isolasi akar pertama, sisi kanan harus nonnegatif. Kuadrat: $2(9)\sqrt x=54$, maka $\sqrt x=3$ dan $x=9$. Cek: akar pertama 6, kedua 3, jumlah 9.
103. $x\ge8$, kiri lebih kecil dari $\sqrt x$, kanan lebih besar, jadi kosong.
104. $8\le x\le16$. Kuadrat $x-8=16-8\sqrt x+x$, jadi $\sqrt x=3,x=9$. Cek $1=4-3$.
105. Kuadrat $x+15=x+9+6\sqrt x$, $\sqrt x=1,x=1$. Cek $\sqrt{16}=4$.
106. Kiri setidaknya $\sqrt{15}>3$, kanan paling besar 3: kosong.
107. Domain $x\ge7$, kiri lebih kecil dari $\sqrt x$ dan kanan lebih besar: kosong.
108. $t=\sqrt x\ge\sqrt7,t\le5$. Kuadrat $3t^2-40t+107=0$, akar $t=(20\pm\sqrt{79})/3$. Yang plus lebih besar 5; yang minus antara $\sqrt7$ dan 5. Solusi $x=((20-\sqrt{79})/3)^2$; kuadrat ekuivalen karena kedua sisi nonnegatif pada domain.
109. $4\le x\le9$, kuadrat $\sqrt x=13/6$, $x=169/36$. Cek $\sqrt{25/36}=5/6=3-13/6$.
110. $x\ge0$; kuadrat $(x-4)(x+1)=0$. Hanya $4$ lolos: $\sqrt{16}=4$.
111. Kuadrat $x^2=4$, calon ±2. Untuk $2$, $\sqrt{25}=5$; untuk $-2$, $\sqrt1=1$. Keduanya lolos.
112. $Q=200+15(8)=320$; target akar 12, $A=144-25=119$, cek $Q=380$.
113. $S=94$; akar target 10, $E=100-16=84$.
114. $\sqrt{LC}=1/40$, $f=20/\pi$ Hz. Akar target $1/10$; $L=(1/100)/(1/400)=4$ H.
115. $F=10$; $r^2=9$, jarak positif $r=3$ cm.
116. $V=56$ ft/s; $h=(48/8)^2=36$ ft.
117. $T=\pi/2$ s; akar 1, $L=32$ ft.
118. $K=36$ J; $v^2=25$, kelajuan 5 m/s, komponen bertanda dapat ±5.
119. $x^7(x+1)^{11}$; $x\ne0,-1$.
120. Identitas; kontradiksi; bersyarat dengan $x=2$.
121. Negatif; nol; positif; tidak terdefinisi.
122. $(x-6)^4|x+3|^3$ untuk semua real.
123. $12+6\sqrt{11}-2\sqrt{11}-11=1+4\sqrt{11}$.

## 10. Evaluasi penguasaan (25 soal)

Kerjakan secara mandiri; syarat lulus yang disarankan 80% serta tanpa kesalahan kritis domain/tanda. Bila perlu ulangi bagian remediasi.

1. Selesaikan $\sqrt{6u-8}=5$.
2. Selesaikan $\sqrt{7u-9}=6$.
3. Selesaikan $\sqrt{8u-10}=7$.
4. Selesaikan $\sqrt{9u-11}=8$.
5. Selesaikan $\sqrt{10u-12}=5$.
6. Selesaikan $\sqrt{11u-13}=6$.
7. Selesaikan $\sqrt{12u-14}=7$.
8. Selesaikan $\sqrt{13u-15}=8$.
9. Selesaikan $\sqrt{3z+4}-\sqrt{1z+18}=0$.
10. Selesaikan $\sqrt{4z+5}-\sqrt{2z+21}=0$.
11. Selesaikan $\sqrt{5z+6}-\sqrt{3z+24}=0$.
12. Selesaikan $\sqrt{6z+7}-\sqrt{4z+27}=0$.
13. Selesaikan $\sqrt{7z+8}-\sqrt{5z+30}=0$.
14. Selesaikan $\sqrt{8z+9}-\sqrt{6z+33}=0$.
15. Selesaikan $\sqrt{4u-1}=-8$.
16. Selesaikan $\sqrt{x-9}=5-\sqrt x$.
17. Selesaikan $\sqrt{x+21}=3-\sqrt x$.
18. Selesaikan $\sqrt{x+21}=3+\sqrt x$.
19. Model produksi $Q=500+5\sqrt{A+49}$; cari $A$ untuk 560 dan tentukan apakah target 501 bisa dicapai tepat oleh pekerja nonnegatif.
20. Model $f=1/(2\pi\sqrt{LC})$; $f=2/\pi$ Hz, $C=1/64$ F; cari $L$.
21. Model $F=720/r^2$; $F=20$, cari jarak positif.
22. Model $V=8\sqrt h$; tinggi saat $V=72$ ft/s.
23. Model $T=2\pi\sqrt{L/32}$; periode $\pi/4$ s, cari panjang.
24. Energi 96 J, massa 12 kg. Kelajuan dan kemungkinan komponen kecepatan?
25. Sederhanakan $\sqrt{(a+7)^4(a-2)^{10}}$.

## 11. Pembahasan evaluasi (buka sesudah selesai)

1. $u=\frac{33}{6}$; radikan 25, akar 5, lolos.
2. $u=\frac{45}{7}$; radikan 36, akar 6, lolos.
3. $u=\frac{59}{8}$; radikan 49, akar 7, lolos.
4. $u=\frac{75}{9}$; radikan 64, akar 8, lolos.
5. $u=\frac{37}{10}$; radikan 25, akar 5, lolos.
6. $u=\frac{49}{11}$; radikan 36, akar 6, lolos.
7. $u=\frac{63}{12}$; radikan 49, akar 7, lolos.
8. $u=\frac{79}{13}$; radikan 64, akar 8, lolos.
9. $2z=14$ sehingga $z=7$. Kedua radikan 25; cek lolos.
10. $2z=16$ sehingga $z=8$. Kedua radikan 37; cek lolos.
11. $2z=18$ sehingga $z=9$. Kedua radikan 51; cek lolos.
12. $2z=20$ sehingga $z=10$. Kedua radikan 67; cek lolos.
13. $2z=22$ sehingga $z=11$. Kedua radikan 85; cek lolos.
14. $2z=24$ sehingga $z=12$. Kedua radikan 105; cek lolos.
15. Kosong: akar utama tidak negatif.
16. $9\le x\le25$; kuadrat $\sqrt x=17/5$, $x=289/25$, cek $\sqrt{64/25}=8/5=5-17/5$.
17. Kosong: kiri ≥$\sqrt{21}>3$, kanan ≤3.
18. $\sqrt x=2$, $x=4$, cek 5=3+2.
19. Akar target 12, $A=95$. Target 501 butuh akar 1/5, $A=1/25-49<0$; mustahil.
20. Akar 1/4, $LC=1/16$, $L=4$ H.
21. $r^2=36$, $r=6$.
22. $h=81$ ft.
23. Akar $1/8$, $L=32/64=1/2$ ft.
24. $v^2=16$; kelajuan 4 m/s, komponen ±4 m/s.
25. $(a+7)^2|a-2|^5$ untuk semua real.

## 12. Ringkasan dan remediasi

Kesalahan kritis adalah mengkuadratkan tanpa menyeleksi calon, membuang titik domain asal atau menganggap angka model adalah pengukuran. Ulangi §2 untuk tanda; §3–5 untuk isolasi; §6 untuk domain fisik; §7 untuk review. Berikutnya paket E9 yang menghubungkan semua operasi akar dan persamaan dengan asesmen terintegrasi.
