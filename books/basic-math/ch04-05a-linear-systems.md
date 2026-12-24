# Bab 4.5 A — Sistem persamaan linear: grafik, substitusi, eliminasi, dan tiga peubah

> Prasyarat: 4.4 tentang grafik. Satu persamaan tidak selalu menentukan satu pasangan. Dua kondisi dapat menentukan satu pasangan, atau ternyata berlebihan, atau saling bertentangan.

## 1. Apa yang dimaksud sistem dan solusi simultan?

Kata *sistem* berasal dari Yunani *systēma*, sesuatu yang disusun bersama. *Simultan*, dari Latin *simul*, bersamaan. Dalam matematika, kurung kurawal menandakan kondisi yang berlaku bersama, bukan pilihan "salah satu":

\[
\begin{cases}x+2y=8\\2x-y=1.\end{cases}
\]

Uji pasangan \((2,3)\) dengan memasukkan \(x=2\) dan \(y=3\) pada masing-masing persamaan:

- Pertama: \(2+2(3)=8\).
- Kedua: \(2(2)-3=1\).

Jadi \((2,3)\) adalah solusi sistem. Sebaliknya, \((8,0)\) hanya memenuhi persamaan pertama. Ia bukan solusi sistem.

Secara himpunan, solusi sistem ialah **irisan** himpunan solusi masing-masing persamaan, yaitu pasangan yang termasuk di keduanya.

Setiap persamaan linear dua peubah yang koefisien peubahnya tidak keduanya nol mempunyai grafik berupa garis. Dua garis di bidang mempunyai tiga kemungkinan:

- **Independen:** bertemu di satu titik. Kondisi memberi informasi berbeda yang cukup untuk menentukan satu pasangan.
- **Inkonsisten:** sejajar dan berbeda; tidak ada titik pertemuan. Kondisi tidak mungkin dipenuhi bersama.
- **Dependen:** berimpit. Kondisi kedua tidak menambah syarat, sehingga setiap titik pada garis itu merupakan solusi.

Kontradiksi tidak memiliki solusi. Syarat yang berulang, sebaliknya, dapat memiliki tak hingga banyak solusi. Kedua situasi itu tidak boleh disamakan.

Jumlah persamaan yang sama dengan jumlah peubah tidak menjamin solusi tunggal. Yang menentukan ialah hubungan antarkondisi: dua persamaan identik dapat ditulis seribu kali, tetapi tetap hanya menyampaikan satu kondisi.

Sebaliknya, \(x+y=2\) dan \(x+y=3\) tidak mungkin benar secara bersamaan.

**Domain juga menentukan kelayakan jawaban.** Contoh: dua bilangan genap memiliki jumlah 10 dan selisih 0. Secara real jawabannya \((5,5)\). Karena 5 bukan bilangan genap, masalah awal tidak memiliki solusi yang memenuhi domain. Syarat tambahan itu tidak mengubah grafik dua garis di ruang real.

Persamaan \(xy=K\) bukan linear. Karena itu metode sistem linear tidak dapat langsung diterapkan.

## 2. Menyelesaikan lewat grafik

Contoh \(\{x+y=5,\ 2x-y=1\}\). Garis pertama \(y=5-x\) melalui \((0,5),(5,0)\); kedua \(y=2x-1\) melalui \((0,-1),(1,1)\). Plot pada **kisi yang sama**; pertemuan terlihat \((2,3)\). Cek \(2+3=5\), \(2(2)-3=1\). Bentuk slope berbeda membuktikan hanya ada satu pertemuan.

Contoh sejajar: \(\{2x-y=1,\ 4x-2y=10\}\). Garis pertama \(y=2x-1\), kedua \(y=2x-5\). Slope sama dan intersep berbeda; tidak ada solusi. Contoh berimpit: \(\{3x+2y=6,\ -6x-4y=-12\}\), kedua ekuivalen; seluruh garis memenuhi, contoh \((0,3)\) dan \((2,0)\). Bentuk parameternya \((t,(6-3t)/2)\), setiap real \(t\).

Garis horizontal dan vertikal juga mudah: \(\{y=-2,\ x=3\}\) bertemu \((3,-2)\). Dua garis vertikal berbeda tidak bertemu. Bila titik pertemuan tidak tepat pada kisi, misalnya

\[
\begin{cases}3x+2y=1\\x-4y=5,\end{cases}
\]

hasil sebenarnya \(x=1,y=-1\), masih bulat; jika konstanta kedua berubah menjadi 4, titik pertemuan \((6/7,-11/14)\) (cek kedua persamaan). Pada skala biasa, titik itu sulit dibaca persis. Bahkan dua garis berpotongan jauh di luar jendela bisa tampak sejajar; gunakan metode eksak sebelum menyimpulkan. Grafik berguna untuk intuisi dan pemeriksaan, bukan pengganti bukti aljabar.

![Tiga kemungkinan dua garis dan kasus tegak–mendatar.](assets/system-graphs.svg)

## 3. Eliminasi dengan substitusi

*Eliminasi* berakar dari Latin *eliminare*, mengeluarkan atau menyingkirkan; *substitusi* dari *substituere*, mengganti. Kita menyingkirkan peubah dari satu persamaan dengan menggantinya oleh bentuk ekuivalen, sambil mempertahankan hubungan awal. Jika \(y=E(x)\), mengganti \(y\) pada persamaan kedua dengan \(E(x)\) benar untuk semua pasangan yang memenuhi pertama. Sebaliknya, bila \(x\) memenuhi persamaan hasil, dan kita tetapkan \(y=E(x)\), kedua persamaan asli benar. Itu bukti dua arah, bukan trik.

Metode nyaman bila ada koefisien 1 atau -1, atau satu baris dapat dibagi faktor sekutu tanpa pecahan. Langkah:

1. Isolasi satu peubah pada satu persamaan.
2. Substitusikan seluruh ekspresi ke persamaan lain, dengan tanda kurung.
3. Selesaikan persamaan satu peubah.
4. Masukkan nilai ke ekspresi pertama untuk mencari peubah lain.
5. Periksa **kedua** persamaan asli.
6. Nyatakan pasangan dalam urutan yang diminta atau klasifikasi sistem.

**Contoh koefisien bulat.** \(2x+3y=16,\ y=5-2x\). Substitusi: \(2x+3(5-2x)=16\), \(-4x+15=16\), \(x=-1/4\), \(y=11/2\). Cek \(2(-1/4)+3(11/2)=16\), dan \(5-2(-1/4)=11/2\). Contoh ini menunjukkan koefisien bulat tidak menjamin jawaban bulat. Untuk hasil bulat, ganti konstanta 16 menjadi 7: \(x=2,y=1\).

**Contoh isolasi \(x\).** \(4x+8y=12,\ 2x-3y=4\). Baris pertama dibagi 4: \(x=3-2y\). Substitusi ke kedua, \(6-4y-3y=4\Rightarrow -7y=-2\Rightarrow y=2/7\). \(x=3-4/7=17/7\). Cek \(4(17/7)+8(2/7)=84/7=12\), \(2(17/7)-3(2/7)=28/7=4\).

**Contoh pecahan tidak perlu dihindari.** \(4x+3y=2,\ 5x-2y=1\). Dari pertama \(y=(2-4x)/3\). Kedua menjadi \(5x-2(2-4x)/3=1\), kalikan seluruh ruas dengan 3: \(15x-4+8x=3\), sehingga \(x=7/23\), lalu \(y=(46-28)/69=6/23\). Langkah pecahan sah, hanya lebih panjang daripada beberapa pilihan eliminasi.

**Kontradiksi dan identitas.** \(y=2x+3,\ 4x-2y=1\) memberi \(4x-2(2x+3)=1\Rightarrow-6=1\), mustahil. Sistem kosong. Jika konstanta kedua -6, hasil \(-6=-6\), benar untuk semua \(x\), tetapi tidak berarti semua pasangan \((x,y)\) memenuhi: masih harus tepat \(y=2x+3\). Ini sistem dependen dengan satu parameter bebas. 

## 4. Eliminasi dengan penjumlahan atau pengurangan

Jika \(A=B\) dan \(C=D\), maka \(A+C=B+D\). Selain itu \(ax+(-ax)=0\). Kita dapat mengalikan seluruh persamaan dengan bilangan tak nol, menjumlahkan atau mengurangkan persamaan, lalu memilih satu persamaan asal ditambah persamaan hasil agar informasi tidak hilang.

**Invarian** (Latin *in-* negasi, *variare*, berubah) adalah sesuatu yang dipertahankan sepanjang proses: di sini himpunan solusi. Mengganti baris kedua dengan baris kedua ditambah \(k\) kali baris pertama dapat dibalik dengan mengurangi \(k\) kali baris pertama. Mengganti baris dengan kelipatan nonnol juga dapat dibalik. Menyimpan hanya persamaan jumlah dan membuang kedua baris asal tidak ekuivalen, sebab satu persamaan mungkin mempunyai terlalu banyak solusi.

Contoh koefisien berlawanan: \(x-y=3,\ 2x+y=9\). Tambah: \(3x=12\Rightarrow x=4\), lalu \(y=1\). Cek \(4-1=3,8+1=9\).

Contoh kalikan satu baris: \(4a-3b=11,\ 2a+b=3\). Kalikan kedua dengan -2: \(-4a-2b=-6\). Tambah pertama, \(-5b=5\Rightarrow b=-1\), kemudian \(2a-1=3\Rightarrow a=2\). Periksa \(8+3=11\).

**Contoh mengalikan kedua persamaan.** Mulai dari sistem

$3x+4y=7,\qquad 5x-6y=1.$

Kalikan persamaan pertama dengan 3 dan kedua dengan 2 agar koefisien \(y\) berlawanan.

$9x+12y=21,\qquad 10x-12y=2.$

Jumlahkan. Suku \(y\) lenyap.

$19x=23,\qquad x=\frac{23}{19}.$

Substitusi ke persamaan pertama:

$4y=7-\frac{69}{19}=\frac{64}{19},\qquad y=\frac{16}{19}.$

Kita juga dapat mengeliminasi \(x\) lebih dahulu: lima kali persamaan pertama dikurangi tiga kali persamaan kedua menghasilkan \(38y=32\), sehingga \(y=16/19\) lagi. Kedua cara konsisten.

Contoh tersamar dan pecahan: \(x/2+y/3=2,\ 3x/4=y/2+1\). Bersihkan denominator dengan 6 dan 4: \(3x+2y=12,\ 3x-2y=4\). Tambah \(6x=16\Rightarrow x=8/3\). Substitusi pertama memberi \(y=2\). Cek pecahan **asli**: \(4/3+2/3=2\); \(2=1+1\).

Jika hasil eliminasi \(0=8\), sistem mustahil. Jika hasil \(0=0\), satu persamaan tersisa; sajikan seluruh solusinya. Contoh \(2x-3y=7,\ -4x+6y=-14\) memberi identitas, garis parameter \(x=(7+3t)/2,y=t\). Jika ruas kanan kedua -12, hasil \(0=2\), tidak ada solusi.

## 5. Kriteria umum dua peubah: mengapa rumus bekerja

Untuk sistem

\[
ax+by=u,\qquad cx+dy=v,
\]

definisikan \(\Delta=ad-bc\). *Determinan*, dari Latin *determinare*, menetapkan batas atau menentukan; dalam ukuran dua, \(\Delta\) menentukan apakah kedua arah koefisien bebas. Kalikan pertama dengan \(d\), kedua dengan \(b\), kurangkan:

\[
(ad-bc)x=du-bv.
\]

Kalikan kedua dengan \(a\), pertama dengan \(c\), kurangkan:

\[
(ad-bc)y=av-cu.
\]

Jadi bila \(\Delta\ne0\),

\[
\boxed{x=\frac{du-bv}{\Delta},\quad y=\frac{av-cu}{\Delta}}.
\]

Untuk membuktikan **eksistensi**, bukan hanya keharusan, substitusi:

\[
ax+by=\frac{adu-abv+abv-bcu}{\Delta}=u,
\qquad
cx+dy=\frac{cdu-bcv+adv-cdu}{\Delta}=v.
\]

Keunikan: setiap solusi harus memenuhi dua persamaan hasil eliminasi dengan koefisien nonnol, sehingga hanya satu pasangan. Sistem homogen (ruas kanan keduanya 0; *homogen* dari Yunani *homos*, sama, dan *genos*, jenis) dengan \(\Delta\ne0\) hanya solusi \((0,0)\).

Jika \(\Delta=0\), jangan membagi. Periksa bentuk sistemnya.

- Bila kedua baris koefisien tidak nol, keduanya proporsional. Pilih komponen yang tidak nol; rasionya menentukan baris kedua karena \(ad=bc\). Jika konstanta mengikuti rasio yang sama, sistem dependen. Jika tidak, sistem inkonsisten.
- Bila satu baris koefisien semua nol, periksa konstantanya. Jika \(0=K\ne0\), tidak ada solusi. Jika \(0=0\), baris itu tidak menambah kondisi.
- Jika semua koefisien dan konstanta nol, seluruh bidang merupakan himpunan solusi.

Kasus terakhir memperluas pembahasan dua garis nondegenerat.

Contoh parameter: \(\{kx+y=2,\ x+ky=3\}\). \(\Delta=k^2-1\); bila \(k\ne\pm1\), \(x=(2k-3)/(k^2-1)\), \(y=(3k-2)/(k^2-1)\). Bila \(k=1\), jumlah \(x+y\) harus 2 dan 3 sekaligus, mustahil. Bila \(k=-1\), \(-x+y=2\) dan \(x-y=3\) menuntut nol sama dengan 5, mustahil. Parameter dengan konstanta \(2,2\) pada \(k=1\) akan dependen.

## 6. Tiga peubah: kurangi dimensi secara bertahap

R1 memperluas eliminasi ke tiga peubah. Setiap persamaan nondegenerat menggambarkan sebuah bidang dalam ruang tiga dimensi; solusi adalah irisan ketiganya. Jangan bergantung pada visualisasi 3D untuk hitungan eksak.

\[
\begin{aligned}
x+2y-z&=3 &(1)\\
-x+y+2z&=4 &(2)\\
2x-y+z&=0 &(3)
\end{aligned}
\]

**Langkah 1: hilangkan \(x\) dari dua persamaan.** Jumlahkan (1) dan (2), lalu kurangi dua kali (1) dari (3).

$3y+z=7,\qquad -5y+3z=-6.$

Kedua persamaan baru tidak lagi memuat \(x\), tetapi simpan (1) agar informasi tentang \(x\) tidak hilang.

**Langkah 2: selesaikan sistem dua peubah.** Dari \(z=7-3y\), substitusikan ke persamaan kedua.

$-5y+3(7-3y)=-6$

$-14y=-27,\qquad y=\frac{27}{14}.$

$z=7-3\left(\frac{27}{14}\right)=\frac{17}{14}.$

**Langkah 3: kembalikan \(x\).** Gunakan persamaan (1).

$x=3-\frac{54}{14}+\frac{17}{14}=\frac{5}{14}.$

Periksa ketiga persamaan asli, bukan hanya baris hasil eliminasi.

$\frac5{14}+\frac{54}{14}-\frac{17}{14}=\frac{42}{14}=3$

$-\frac5{14}+\frac{27}{14}+\frac{34}{14}=\frac{56}{14}=4$

$\frac{10}{14}-\frac{27}{14}+\frac{17}{14}=0.$

Jadi solusi tunggalnya adalah \((5/14,27/14,17/14)\).

Bila baris awal tidak mempunyai koefisien yang nyaman, tukar urutan, lalu pilih peubah lain. *Pivot* (istilah Prancis untuk poros) adalah koefisien tak nol yang kita gunakan sebagai dasar menghilangkan komponen. Tidak membagi pivot nol; pilih baris atau peubah lain.

Pada tiga peubah dengan pecahan, kalikan tiap baris dengan KPK denominator sebelum eliminasi. Contoh

\[
x/2+y+z=2,\quad x-y/3+z=1,\quad x+y-z/2=1.
\]

Kalikan persamaan pertama dengan 2, kedua dengan 3, dan ketiga dengan 2 untuk menghilangkan penyebut.

$\begin{aligned}
x+2y+2z&=4\\
3x-y+3z&=3\\
2x+2y-z&=2
\end{aligned}$

Kurangi tiga kali baris pertama dari baris kedua. Kurangi dua kali baris pertama dari baris ketiga.

$-7y-3z=-9,\qquad -2y-5z=-6.$

Kalikan kedua persamaan dengan \(-1\), sehingga diperoleh

$7y+3z=9,\qquad 2y+5z=6.$

Untuk menghilangkan \(y\), kalikan persamaan pertama dengan 2 dan persamaan kedua dengan 7. Koefisien \(y\) pada keduanya menjadi 14. Kurangkan persamaan kedua dari yang pertama:

$-29z=-24,\qquad z=\frac{24}{29}.$

Substitusikan nilai ini ke \(7y+3z=9\).

$y=\frac{9-72/29}{7}=\frac{27}{29}.$

Dari baris pertama, peroleh

$x=4-\frac{54}{29}-\frac{48}{29}=\frac{14}{29}.$

Pemeriksaan pada tiga persamaan asli:

$\frac7{29}+\frac{27}{29}+\frac{24}{29}=2$

$\frac{14}{29}-\frac9{29}+\frac{24}{29}=1$

$\frac{14}{29}+\frac{27}{29}-\frac{12}{29}=1.$


Sistem tiga peubah juga dapat memiliki solusi tak hingga: \(x+y+z=3,\ 2x+2y+2z=6,\ x-y=1\). Setelah eliminasi, pilih \(y=t\), \(x=t+1\), \(z=2-2t\). Jika ruas kanan kedua 7, sistem kosong. Sistem \(0=0\) semua baris memberi seluruh ruang.

Prinsip sama: setiap operasi harus dapat dibalik sambil menyimpan baris pivot. Algoritme matriks lengkap menyusul, bukan diperlukan untuk memahami tiga persamaan ini.

## 7. Review kumulatif dan pemeriksaan pelajar

- Notasi ilmiah \(0.000381=3.81\times10^{-4}\).
- \((5x-2)^2=25x^2-20x+4\).
- Slope mengukur arah dan besarnya perubahan per satuan \(x\).
- \(ax^2+bx+c=0\) dengan \(a\ne0\) adalah persamaan kuadrat; \(y=x^2-2\) memiliki puncak \((0,-2)\), titik simetris \((\pm1,-1)\), \((\pm2,2)\).
- Quotient rasional: \(\frac{x^2-9}{x^2-4}\div\frac{x-3}{x+2}=\frac{x+3}{x-2}\), domain \(x\ne-2,2,3\).
- Selisih rasional: \(1/(x+1)-1/(x+3)=2/((x+1)(x+3))\), domain \(x\ne-1,-3\).
- Untuk \(-\sqrt{16x^4y^3z^2}\), jika \(y\ge0\), hasil \(-4x^2y|z|\sqrt y\). Pada \(y<0\) radikan hanya dapat nol bila \(x=0\) atau \(z=0\), sehingga hasil 0 pada titik tersebut; bentuk sederhana dengan \(\sqrt y\) tidak mencakup cabang itu.
- Kuadrat \(3x^2+x-2=0\) dengan rumus memberi \((-1\pm5)/6\), yakni \(2/3,-1\).
- Pangkat \((3x^{-2}y)^2(3xy^{-1})^{-2}=x^{-6}y^4=y^4/x^6\), domain \(xy\ne0\).
- \(\sqrt{18}+2\sqrt{32}=3\sqrt2+8\sqrt2=11\sqrt2\).
- \(\sqrt{3x+4}+2=6\Rightarrow3x+4=16\Rightarrow x=4\), cek \(\sqrt{16}+2=6\).
- Selesaikan sistem \(x+y=7,\ 2x-y=2\) lewat grafik atau substitusi: \((3,4)\).

## 8. Latihan bertingkat (145 soal)

Ikuti metode yang disebutkan, bukan hanya menyalin formula. Pada tiga peubah bersihkan denominator per baris, lalu simpan persamaan pivot. Jika eliminasi menghasilkan identitas, tulis kondisi yang tersisa; jika kontradiksi, jelaskan mengapa tidak ada solusi.

1. **L1.** Selesaikan dengan grafik: $\begin{cases}x-2y=-4\\2x-4y=-8\end{cases}$
2. **L2.** Selesaikan dengan grafik: $\begin{cases}2x-y=-3\\-2x+2y=-2\end{cases}$
3. **L3.** Selesaikan dengan grafik: $\begin{cases}3x=-2\\-x+3y=-1\end{cases}$
4. **L4.** Selesaikan dengan grafik: $\begin{cases}4x+y=-1\\4y=0\end{cases}$
5. **L5.** Selesaikan dengan grafik: $\begin{cases}x+2y=0\\x+y=1\end{cases}$
6. **L6.** Selesaikan dengan grafik: $\begin{cases}2x-2y=1\\2x+2y=2\end{cases}$
7. **L7.** Selesaikan dengan grafik: $\begin{cases}3x-y=2\\6x-2y=5\end{cases}$
8. **L8.** Selesaikan dengan grafik: $\begin{cases}4x=3\\-2x+4y=-3\end{cases}$
9. **L9.** Selesaikan dengan grafik: $\begin{cases}x+y=4\\-x+y=-2\end{cases}$
10. **L10.** Selesaikan dengan grafik: $\begin{cases}2x+2y=-4\\2y=-1\end{cases}$
11. **L11.** Selesaikan dengan grafik: $\begin{cases}3x-2y=-3\\x+3y=0\end{cases}$
12. **L12.** Selesaikan dengan grafik: $\begin{cases}4x-y=-2\\2x+4y=1\end{cases}$
13. **L13.** Selesaikan dengan grafik: $\begin{cases}x=-1\\2x=-2\end{cases}$
14. **L14.** Selesaikan dengan grafik: $\begin{cases}2x+y=0\\-2x+2y=3\end{cases}$
15. **L15.** Selesaikan dengan grafik: $\begin{cases}3x+2y=1\\-x+3y=-3\end{cases}$
16. **L16.** Selesaikan dengan grafik: $\begin{cases}4x-2y=2\\4y=-2\end{cases}$
17. **L17.** Selesaikan dengan grafik: $\begin{cases}x-y=3\\x+y=-1\end{cases}$
18. **L18.** Selesaikan dengan grafik: $\begin{cases}2x=4\\2x+2y=0\end{cases}$
19. **L19.** Selesaikan dengan grafik: $\begin{cases}3x+y=-4\\6x+2y=-7\end{cases}$
20. **L20.** Selesaikan dengan grafik: $\begin{cases}4x+2y=-3\\-2x+4y=2\end{cases}$
21. **L21.** Selesaikan dengan grafik: $\begin{cases}x-2y=-2\\-x+y=3\end{cases}$
22. **L22.** Selesaikan dengan grafik: $\begin{cases}2x-y=-1\\2y=-3\end{cases}$
23. **L23.** Selesaikan dengan grafik: $\begin{cases}3x=0\\x+3y=-2\end{cases}$
24. **L24.** Selesaikan dengan grafik: $\begin{cases}4x+y=1\\2x+4y=-1\end{cases}$
25. **L25.** Selesaikan dengan substitusi: $\begin{cases}-3x+y=-5\\-9x+3y=-13\end{cases}$
26. **L26.** Selesaikan dengan substitusi: $\begin{cases}-2x-y=-4\\-x-2y=-2\end{cases}$
27. **L27.** Selesaikan dengan substitusi: $\begin{cases}-x=-3\\-y=-1\end{cases}$
28. **L28.** Selesaikan dengan substitusi: $\begin{cases}y=-2\\x=0\end{cases}$
29. **L29.** Selesaikan dengan substitusi: $\begin{cases}x+2y=-1\\2x+y=1\end{cases}$
30. **L30.** Selesaikan dengan substitusi: $\begin{cases}2x-2y=0\\-2x+2y=2\end{cases}$
31. **L31.** Selesaikan dengan substitusi: $\begin{cases}3x+y=1\\-x-3y=3\end{cases}$
32. **L32.** Selesaikan dengan substitusi: $\begin{cases}-3x=2\\-9x=6\end{cases}$
33. **L33.** Selesaikan dengan substitusi: $\begin{cases}-2x+y=3\\x-y=-3\end{cases}$
34. **L34.** Selesaikan dengan substitusi: $\begin{cases}-x+y=4\\2x=-2\end{cases}$
35. **L35.** Selesaikan dengan substitusi: $\begin{cases}-2y=5\\-2x+y=-1\end{cases}$
36. **L36.** Selesaikan dengan substitusi: $\begin{cases}x-y=-5\\-x+2y=0\end{cases}$
37. **L37.** Selesaikan dengan substitusi: $\begin{cases}2x+y=-4\\-3y=1\end{cases}$
38. **L38.** Selesaikan dengan substitusi: $\begin{cases}3x+y=-3\\x-2y=2\end{cases}$
39. **L39.** Selesaikan dengan substitusi: $\begin{cases}-3x+2y=-2\\-9x+6y=-4\end{cases}$
40. **L40.** Selesaikan dengan substitusi: $\begin{cases}-2x+y=-1\\-2x=4\end{cases}$
41. **L41.** Selesaikan dengan substitusi: $\begin{cases}-x-y=0\\-x+y=-3\end{cases}$
42. **L42.** Selesaikan dengan substitusi: $\begin{cases}y=1\\2y=-2\end{cases}$
43. **L43.** Selesaikan dengan substitusi: $\begin{cases}x+y=2\\x-3y=-1\end{cases}$
44. **L44.** Selesaikan dengan substitusi: $\begin{cases}2x+2y=3\\2x-2y=0\end{cases}$
45. **L45.** Selesaikan dengan substitusi: $\begin{cases}3x-2y=4\\-2x-y=1\end{cases}$
46. **L46.** Selesaikan dengan substitusi: $\begin{cases}-3x+y=5\\-9x+3y=15\end{cases}$
47. **L47.** Selesaikan dengan substitusi: $\begin{cases}-2x=-5\\y=3\end{cases}$
48. **L48.** Selesaikan dengan substitusi: $\begin{cases}-x+y=-4\\x+2y=4\end{cases}$
49. **L49.** Selesaikan dengan substitusi: $\begin{cases}y=-3\\2x-3y=-3\end{cases}$
50. **L50.** Selesaikan dengan substitusi: $\begin{cases}x-2y=-2\\-2x-2y=-2\end{cases}$
51. **L51.** Selesaikan dengan substitusi: $\begin{cases}2x-y=-1\\-x-y=-1\end{cases}$
52. **L52.** Selesaikan dengan substitusi: $\begin{cases}3x+y=0\\y=0\end{cases}$
53. **L53.** Selesaikan dengan substitusi: $\begin{cases}-3x+y=1\\-9x+3y=5\end{cases}$
54. **L54.** Selesaikan dengan substitusi: $\begin{cases}-2x+2y=2\\2x+2y=2\end{cases}$
55. **L55.** Selesaikan dengan substitusi: $\begin{cases}-x+y=3\\-2x-3y=3\end{cases}$
56. **L56.** Selesaikan dengan substitusi: $\begin{cases}-y=4\\-x-2y=4\end{cases}$
57. **L57.** Selesaikan dengan substitusi: $\begin{cases}x=5\\-y=-3\end{cases}$
58. **L58.** Selesaikan dengan substitusi: $\begin{cases}2x+y=-5\\x=-2\end{cases}$
59. **L59.** Selesaikan dengan eliminasi penjumlahan: $\begin{cases}-4x+y=-6\\8x-2y=12\end{cases}$
60. **L60.** Selesaikan dengan eliminasi penjumlahan: $\begin{cases}-3x+2y=-5\\-2x-2y=-3\end{cases}$
61. **L61.** Selesaikan dengan eliminasi penjumlahan: $\begin{cases}-2x+3y=-4\\-x+3y=-2\end{cases}$
62. **L62.** Selesaikan dengan eliminasi penjumlahan: $\begin{cases}-x+4y=-3\\-4y=-1\end{cases}$
63. **L63.** Selesaikan dengan eliminasi penjumlahan: $\begin{cases}5y=-2\\x+5y=0\end{cases}$
64. **L64.** Selesaikan dengan eliminasi penjumlahan: $\begin{cases}x+y=-1\\2x-y=1\end{cases}$
65. **L65.** Selesaikan dengan eliminasi penjumlahan: $\begin{cases}2x+2y=0\\3x+y=2\end{cases}$
66. **L66.** Selesaikan dengan eliminasi penjumlahan: $\begin{cases}3x+3y=1\\-6x-6y=-1\end{cases}$
67. **L67.** Selesaikan dengan eliminasi penjumlahan: $\begin{cases}-4x+4y=2\\-2x+3y=4\end{cases}$
68. **L68.** Selesaikan dengan eliminasi penjumlahan: $\begin{cases}-3x+5y=3\\-x-5y=-4\end{cases}$
69. **L69.** Selesaikan dengan eliminasi penjumlahan: $\begin{cases}-2x+y=4\\5y=-3\end{cases}$
70. **L70.** Selesaikan dengan eliminasi penjumlahan: $\begin{cases}-x+2y=-6\\x-2y=-2\end{cases}$
71. **L71.** Selesaikan dengan eliminasi penjumlahan: $\begin{cases}3y=-5\\2x+y=-1\end{cases}$
72. **L72.** Selesaikan dengan eliminasi penjumlahan: $\begin{cases}x+4y=-4\\3x-4y=0\end{cases}$
73. **L73.** Selesaikan dengan eliminasi penjumlahan: $\begin{cases}2x+5y=-3\\-4x-10y=6\end{cases}$
74. **L74.** Selesaikan dengan eliminasi penjumlahan: $\begin{cases}3x+y=-2\\-2x-y=2\end{cases}$
75. **L75.** Selesaikan dengan eliminasi penjumlahan: $\begin{cases}-4x+2y=-1\\-x+5y=3\end{cases}$
76. **L76.** Selesaikan dengan eliminasi penjumlahan: $\begin{cases}-3x+3y=0\\-3y=4\end{cases}$
77. **L77.** Selesaikan dengan eliminasi penjumlahan: $\begin{cases}-2x+4y=1\\x+y=-4\end{cases}$
78. **L78.** Selesaikan dengan eliminasi penjumlahan: $\begin{cases}-x+5y=2\\2x-5y=-3\end{cases}$
79. **L79.** Selesaikan dengan eliminasi penjumlahan: $\begin{cases}y=3\\3x+3y=-2\end{cases}$
80. **L80.** Selesaikan dengan eliminasi penjumlahan: $\begin{cases}x+2y=4\\-2x-4y=-7\end{cases}$
81. **L81.** Selesaikan dengan eliminasi penjumlahan: $\begin{cases}2x+3y=-6\\-2x+5y=0\end{cases}$
82. **L82.** Selesaikan dengan eliminasi penjumlahan: $\begin{cases}3x+4y=-5\\-x-4y=1\end{cases}$
83. **L83.** Selesaikan dengan eliminasi penjumlahan: $\begin{cases}-4x+5y=-4\\y=2\end{cases}$
84. **L84.** Selesaikan dengan eliminasi penjumlahan: $\begin{cases}-3x+y=-3\\x-y=3\end{cases}$
85. **L85.** Selesaikan dengan eliminasi penjumlahan: $\begin{cases}-2x+2y=-2\\2x+3y=4\end{cases}$
86. **L86.** Selesaikan dengan eliminasi penjumlahan: $\begin{cases}-x+3y=-1\\3x-3y=-4\end{cases}$
87. **L87.** Selesaikan dengan eliminasi penjumlahan: $\begin{cases}4y=0\\-8y=0\end{cases}$
88. **L88.** Selesaikan dengan eliminasi penjumlahan: $\begin{cases}x+5y=1\\-2x-5y=-2\end{cases}$
89. **L89.** Selesaikan dengan eliminasi penjumlahan: $\begin{cases}2x+y=2\\-x+y=-1\end{cases}$
90. **L90.** Selesaikan dengan eliminasi penjumlahan: $\begin{cases}3x+2y=3\\-2y=0\end{cases}$
91. **L91.** Selesaikan dengan eliminasi penjumlahan: $\begin{cases}\frac{2x-2y}{3}=\frac{-3}{3}\\\frac{-3x+y}{5}=\frac{-2}{5}\end{cases}$
92. **L92.** Selesaikan dengan substitusi: $\begin{cases}\frac{3x-y}{3}=\frac{-2}{3}\\\frac{-2x+2y}{5}=\frac{-1}{5}\end{cases}$
93. **L93.** Selesaikan dengan eliminasi penjumlahan: $\begin{cases}\frac{4x}{3}=\frac{-1}{3}\\\frac{-x+3y}{5}=\frac{0}{5}\end{cases}$
94. **L94.** Selesaikan dengan substitusi: $\begin{cases}\frac{5x+y}{3}=\frac{0}{3}\\\frac{4y}{5}=\frac{1}{5}\end{cases}$
95. **L95.** Selesaikan dengan eliminasi penjumlahan: $\begin{cases}\frac{6x-2y}{3}=\frac{1}{3}\\\frac{x+5y}{5}=\frac{2}{5}\end{cases}$
96. **L96.** Selesaikan dengan substitusi: $\begin{cases}\frac{2x-y}{3}=\frac{2}{3}\\\frac{2x+6y}{5}=\frac{-2}{5}\end{cases}$
97. **L97.** Selesaikan dengan eliminasi penjumlahan: $\begin{cases}\frac{3x}{3}=\frac{3}{3}\\\frac{-3x+7y}{5}=\frac{-1}{5}\end{cases}$
98. **L98.** Selesaikan dengan substitusi: $\begin{cases}\frac{4x+y}{3}=\frac{4}{3}\\\frac{-2x+y}{5}=\frac{0}{5}\end{cases}$
99. **L99.** Selesaikan dengan eliminasi penjumlahan: $\begin{cases}\frac{5x-2y}{3}=\frac{-3}{3}\\\frac{-x+2y}{5}=\frac{1}{5}\end{cases}$
100. **L100.** Selesaikan dengan substitusi: $\begin{cases}\frac{6x-y}{3}=\frac{-2}{3}\\\frac{3y}{5}=\frac{2}{5}\end{cases}$
101. **L101.** Selesaikan dengan eliminasi penjumlahan: $\begin{cases}\frac{2x}{3}=\frac{-1}{3}\\\frac{x+4y}{5}=\frac{-2}{5}\end{cases}$
102. **L102.** Selesaikan dengan substitusi: $\begin{cases}\frac{3x+y}{3}=\frac{0}{3}\\\frac{2x+5y}{5}=\frac{-1}{5}\end{cases}$
103. **L103.** Selesaikan sistem $\begin{cases}x-2y-3z=-4\\2x-4y-6z=-8\\-2x-3y+z=-3\end{cases}$ dengan eliminasi bertahap.
104. **L104.** Selesaikan sistem $\begin{cases}2x-y-2z=-3\\-2x+2y-z=-1\\-x-2y+2z=-2\end{cases}$ dengan eliminasi bertahap.
105. **L105.** Selesaikan sistem $\begin{cases}3x-z=-2\\-x+3y=0\\-y+3z=-1\end{cases}$ dengan eliminasi bertahap.
106. **L106.** Selesaikan sistem $\begin{cases}4x+y=-1\\y+z=1\\x+4z=0\end{cases}$ dengan eliminasi bertahap.
107. **L107.** Selesaikan sistem $\begin{cases}x+2y+z=0\\x+2y-2z=2\\2x+y+z=1\end{cases}$ dengan eliminasi bertahap.
108. **L108.** Selesaikan sistem $\begin{cases}2x-2y+2z=1\\2x+3y-z=-2\\-2x+2y+2z=2\end{cases}$ dengan eliminasi bertahap.
109. **L109.** Selesaikan sistem $\begin{cases}3x-y+3z=2\\-3x+y=-1\\-x+3y+3z=3\end{cases}$ dengan eliminasi bertahap.
110. **L110.** Selesaikan sistem $\begin{cases}4x-3z=3\\-2x+2y+z=0\\-3y+4z=-3\end{cases}$ dengan eliminasi bertahap.
111. **L111.** Selesaikan sistem $\begin{cases}x+y-2z=4\\2x+2y-4z=9\\x-2y+z=-2\end{cases}$ dengan eliminasi bertahap.
112. **L112.** Selesaikan sistem $\begin{cases}2x+2y-z=-4\\y-z=2\\2x-y+2z=-1\end{cases}$ dengan eliminasi bertahap.
113. **L113.** Selesaikan sistem $\begin{cases}3x-2y=-3\\x+2y=-2\\-2x+3z=0\end{cases}$ dengan eliminasi bertahap.
114. **L114.** Selesaikan sistem $\begin{cases}4x-y+z=-2\\2x+3y+z=-1\\-x+y+4z=1\end{cases}$ dengan eliminasi bertahap.
115. **L115.** Selesaikan sistem $\begin{cases}x+2z=-1\\-3x+y-2z=0\\2y+z=2\end{cases}$ dengan eliminasi bertahap.
116. **L116.** Selesaikan sistem $\begin{cases}2x+y+3z=0\\-2x+2y-z=1\\x+3y+2z=3\end{cases}$ dengan eliminasi bertahap.
117. **L117.** Selesaikan sistem $\begin{cases}3x+2y-3z=1\\-x+3y=2\\2x-3y+3z=-3\end{cases}$ dengan eliminasi bertahap.
118. **L118.** Selesaikan sistem $\begin{cases}4x-2y-2z=2\\y+z=-2\\-2x-2y+4z=-2\end{cases}$ dengan eliminasi bertahap.
119. **L119.** Selesaikan sistem $\begin{cases}x-y-z=3\\2x-2y-2z=6\\-x-y+z=-1\end{cases}$ dengan eliminasi bertahap.
120. **L120.** Selesaikan sistem $\begin{cases}2x=4\\2x+3y-z=0\\2z=0\end{cases}$ dengan eliminasi bertahap.
121. **L121.** Selesaikan sistem $\begin{cases}\frac{3x+y+z}{2}=\frac{-4}{2}\\\frac{-3x+y}{3}=\frac{1}{3}\\\frac{x+y+3z}{4}=\frac{1}{4}\end{cases}$ dengan eliminasi bertahap.
122. **L122.** Selesaikan sistem $\begin{cases}\frac{4x+2y+2z}{2}=\frac{-3}{2}\\\frac{-2x+2y+z}{3}=\frac{2}{3}\\\frac{2x+2y+4z}{4}=\frac{2}{4}\end{cases}$ dengan eliminasi bertahap.
123. **L123.** Selesaikan sistem $\begin{cases}\frac{x-2y+3z}{2}=\frac{-2}{2}\\\frac{-x+3y-2z}{3}=\frac{-2}{3}\\\frac{-2x+3y+z}{4}=\frac{3}{4}\end{cases}$ dengan eliminasi bertahap.
124. **L124.** Selesaikan sistem $\begin{cases}\frac{2x-y-3z}{2}=\frac{-1}{2}\\\frac{y-z}{3}=\frac{-1}{3}\\\frac{-x-3y+2z}{4}=\frac{-3}{4}\end{cases}$ dengan eliminasi bertahap.
125. **L125.** Selesaikan sistem $\begin{cases}\frac{3x-2z}{2}=\frac{0}{2}\\\frac{x+2y}{3}=\frac{0}{3}\\\frac{-2y+3z}{4}=\frac{-2}{4}\end{cases}$ dengan eliminasi bertahap.
126. **L126.** Selesaikan sistem $\begin{cases}\frac{4x+y-z}{2}=\frac{1}{2}\\\frac{2x+3y+z}{3}=\frac{1}{3}\\\frac{x-y+4z}{4}=\frac{-1}{4}\end{cases}$ dengan eliminasi bertahap.
127. **L127.** Selesaikan sistem $\begin{cases}\frac{x+2y}{2}=\frac{2}{2}\\\frac{2x+4y}{3}=\frac{5}{3}\\\frac{2x+z}{4}=\frac{0}{4}\end{cases}$ dengan eliminasi bertahap.
128. **L128.** Selesaikan sistem $\begin{cases}\frac{2x-2y+z}{2}=\frac{3}{2}\\\frac{-2x+2y-z}{3}=\frac{-2}{3}\\\frac{-2x+y+2z}{4}=\frac{1}{4}\end{cases}$ dengan eliminasi bertahap.
129. **L129.** Sistem $ax+by=1,cx+dy=-3$ dengan $ad-bc\ne0$, cari solusi simbolik.
130. **L130.** Sistem $ax+by=-2,cx+dy=5$ dengan $ad-bc\ne0$.
131. **L131.** Buktikan solusi homogen unik jika determinan nonnol.
132. **L132.** Apa solusi $0x+0y=0,0x+0y=0$?
133. **L133.** Apa solusi $0x+0y=1,x+y=4$?
134. **L134.** Apa arti identitas setelah eliminasi?
135. **L135.** Notasi ilmiah 0.000271.
136. **L136.** Kembangkan $(4x-3)^2$.
137. **L137.** Tentukan puncak dan dua titik simetris $y=x^2+3$.
138. **L138.** Apa domain $\frac{x+1}{x-2}\div\frac{x-3}{x+2}$?
139. **L139.** Kurangkan $1/(x-1)-1/(x+1)$.
140. **L140.** Sederhanakan $-\sqrt{25x^2y^2}$.
141. **L141.** Rumus kuadrat untuk $2x^2-x-3=0$.
142. **L142.** Sederhanakan $(2x^{-1}y)^2(2xy^{-1})^{-2}$.
143. **L143.** Sederhanakan $\sqrt{12}+2\sqrt{27}$.
144. **L144.** Selesaikan $\sqrt{2x+1}+2=5$.
145. **L145.** Apa kelemahan grafik untuk pertemuan sangat jauh?

## 9. Pembahasan latihan

1. **L1.** Dependen; seluruh garis $x-2y=-4$, atau $(t,(-4-(1)t)/(-2))$, $t\in\mathbb R$.
2. **L2.** Gambar kedua garis pada kisi sama; titik pertemuan eksak $( -4,-5 )$. Eliminasi memberi $2x=-8$ dan $2y=-10$; solusi $( -4,-5 )$. Kedua baris asli lulus.
3. **L3.** Gambar kedua garis pada kisi sama; titik pertemuan eksak $( \frac{-2}{3},\frac{-5}{9} )$. Eliminasi memberi $9x=-6$ dan $9y=-5$; solusi $( \frac{-2}{3},\frac{-5}{9} )$. Kedua baris asli lulus.
4. **L4.** Gambar kedua garis pada kisi sama; titik pertemuan eksak $( \frac{-1}{4},0 )$. Eliminasi memberi $16x=-4$ dan $16y=0$; solusi $( \frac{-1}{4},0 )$. Kedua baris asli lulus.
5. **L5.** Gambar kedua garis pada kisi sama; titik pertemuan eksak $( 2,-1 )$. Eliminasi memberi $-1x=-2$ dan $-1y=1$; solusi $( 2,-1 )$. Kedua baris asli lulus.
6. **L6.** Gambar kedua garis pada kisi sama; titik pertemuan eksak $( \frac{3}{4},\frac{1}{4} )$. Eliminasi memberi $8x=6$ dan $8y=2$; solusi $( \frac{3}{4},\frac{1}{4} )$. Kedua baris asli lulus.
7. **L7.** Inkonsisten; eliminasi menghasilkan $0=1$, tidak ada pasangan. 
8. **L8.** Gambar kedua garis pada kisi sama; titik pertemuan eksak $( \frac{3}{4},\frac{-3}{8} )$. Eliminasi memberi $16x=12$ dan $16y=-6$; solusi $( \frac{3}{4},\frac{-3}{8} )$. Kedua baris asli lulus.
9. **L9.** Gambar kedua garis pada kisi sama; titik pertemuan eksak $( 3,1 )$. Eliminasi memberi $2x=6$ dan $2y=2$; solusi $( 3,1 )$. Kedua baris asli lulus.
10. **L10.** Gambar kedua garis pada kisi sama; titik pertemuan eksak $( \frac{-3}{2},\frac{-1}{2} )$. Eliminasi memberi $4x=-6$ dan $4y=-2$; solusi $( \frac{-3}{2},\frac{-1}{2} )$. Kedua baris asli lulus.
11. **L11.** Gambar kedua garis pada kisi sama; titik pertemuan eksak $( \frac{-9}{11},\frac{3}{11} )$. Eliminasi memberi $11x=-9$ dan $11y=3$; solusi $( \frac{-9}{11},\frac{3}{11} )$. Kedua baris asli lulus.
12. **L12.** Gambar kedua garis pada kisi sama; titik pertemuan eksak $( \frac{-7}{18},\frac{4}{9} )$. Eliminasi memberi $18x=-7$ dan $18y=8$; solusi $( \frac{-7}{18},\frac{4}{9} )$. Kedua baris asli lulus.
13. **L13.** Dependen; $x=-1$, $y$ bebas.
14. **L14.** Gambar kedua garis pada kisi sama; titik pertemuan eksak $( \frac{-1}{2},1 )$. Eliminasi memberi $6x=-3$ dan $6y=6$; solusi $( \frac{-1}{2},1 )$. Kedua baris asli lulus.
15. **L15.** Gambar kedua garis pada kisi sama; titik pertemuan eksak $( \frac{9}{11},\frac{-8}{11} )$. Eliminasi memberi $11x=9$ dan $11y=-8$; solusi $( \frac{9}{11},\frac{-8}{11} )$. Kedua baris asli lulus.
16. **L16.** Gambar kedua garis pada kisi sama; titik pertemuan eksak $( \frac{1}{4},\frac{-1}{2} )$. Eliminasi memberi $16x=4$ dan $16y=-8$; solusi $( \frac{1}{4},\frac{-1}{2} )$. Kedua baris asli lulus.
17. **L17.** Gambar kedua garis pada kisi sama; titik pertemuan eksak $( 1,-2 )$. Eliminasi memberi $2x=2$ dan $2y=-4$; solusi $( 1,-2 )$. Kedua baris asli lulus.
18. **L18.** Gambar kedua garis pada kisi sama; titik pertemuan eksak $( 2,-2 )$. Eliminasi memberi $4x=8$ dan $4y=-8$; solusi $( 2,-2 )$. Kedua baris asli lulus.
19. **L19.** Inkonsisten; eliminasi menghasilkan $0=-1$, tidak ada pasangan. 
20. **L20.** Gambar kedua garis pada kisi sama; titik pertemuan eksak $( \frac{-4}{5},\frac{1}{10} )$. Eliminasi memberi $20x=-16$ dan $20y=2$; solusi $( \frac{-4}{5},\frac{1}{10} )$. Kedua baris asli lulus.
21. **L21.** Gambar kedua garis pada kisi sama; titik pertemuan eksak $( -4,-1 )$. Eliminasi memberi $-1x=4$ dan $-1y=1$; solusi $( -4,-1 )$. Kedua baris asli lulus.
22. **L22.** Gambar kedua garis pada kisi sama; titik pertemuan eksak $( \frac{-5}{4},\frac{-3}{2} )$. Eliminasi memberi $4x=-5$ dan $4y=-6$; solusi $( \frac{-5}{4},\frac{-3}{2} )$. Kedua baris asli lulus.
23. **L23.** Gambar kedua garis pada kisi sama; titik pertemuan eksak $( 0,\frac{-2}{3} )$. Eliminasi memberi $9x=0$ dan $9y=-6$; solusi $( 0,\frac{-2}{3} )$. Kedua baris asli lulus.
24. **L24.** Gambar kedua garis pada kisi sama; titik pertemuan eksak $( \frac{5}{14},\frac{-3}{7} )$. Eliminasi memberi $14x=5$ dan $14y=-6$; solusi $( \frac{5}{14},\frac{-3}{7} )$. Kedua baris asli lulus.
25. **L25.** Inkonsisten; eliminasi menghasilkan $0=-2$, tidak ada pasangan. 
26. **L26.** Dari baris pertama $y=(-4-(-2)x)/(-1)$; substitusikan ke baris kedua. Eliminasi memberi $3x=6$ dan $3y=0$; solusi $( 2,0 )$. Kedua baris asli lulus.
27. **L27.** Dari baris pertama $x=3$; substitusikan ke baris kedua. Eliminasi memberi $1x=3$ dan $1y=1$; solusi $( 3,1 )$. Kedua baris asli lulus.
28. **L28.** Dari baris pertama $y=(-2-(0)x)/(1)$; substitusikan ke baris kedua. Eliminasi memberi $-1x=0$ dan $-1y=2$; solusi $( 0,-2 )$. Kedua baris asli lulus.
29. **L29.** Dari baris pertama $y=(-1-(1)x)/(2)$; substitusikan ke baris kedua. Eliminasi memberi $-3x=-3$ dan $-3y=3$; solusi $( 1,-1 )$. Kedua baris asli lulus.
30. **L30.** Inkonsisten; eliminasi menghasilkan $0=4$, tidak ada pasangan. 
31. **L31.** Dari baris pertama $y=(1-(3)x)/(1)$; substitusikan ke baris kedua. Eliminasi memberi $-8x=-6$ dan $-8y=10$; solusi $( \frac{3}{4},\frac{-5}{4} )$. Kedua baris asli lulus.
32. **L32.** Dependen; $x=\frac{-2}{3}$, $y$ bebas.
33. **L33.** Dari baris pertama $y=(3-(-2)x)/(1)$; substitusikan ke baris kedua. Eliminasi memberi $1x=0$ dan $1y=3$; solusi $( 0,3 )$. Kedua baris asli lulus.
34. **L34.** Dari baris pertama $y=(4-(-1)x)/(1)$; substitusikan ke baris kedua. Eliminasi memberi $-2x=2$ dan $-2y=-6$; solusi $( -1,3 )$. Kedua baris asli lulus.
35. **L35.** Dari baris pertama $y=(5-(0)x)/(-2)$; substitusikan ke baris kedua. Eliminasi memberi $-4x=3$ dan $-4y=10$; solusi $( \frac{-3}{4},\frac{-5}{2} )$. Kedua baris asli lulus.
36. **L36.** Dari baris pertama $y=(-5-(1)x)/(-1)$; substitusikan ke baris kedua. Eliminasi memberi $1x=-10$ dan $1y=-5$; solusi $( -10,-5 )$. Kedua baris asli lulus.
37. **L37.** Dari baris pertama $y=(-4-(2)x)/(1)$; substitusikan ke baris kedua. Eliminasi memberi $-6x=11$ dan $-6y=2$; solusi $( \frac{-11}{6},\frac{-1}{3} )$. Kedua baris asli lulus.
38. **L38.** Dari baris pertama $y=(-3-(3)x)/(1)$; substitusikan ke baris kedua. Eliminasi memberi $-7x=4$ dan $-7y=9$; solusi $( \frac{-4}{7},\frac{-9}{7} )$. Kedua baris asli lulus.
39. **L39.** Inkonsisten; eliminasi menghasilkan $0=-4$, tidak ada pasangan. 
40. **L40.** Dari baris pertama $y=(-1-(-2)x)/(1)$; substitusikan ke baris kedua. Eliminasi memberi $2x=-4$ dan $2y=-10$; solusi $( -2,-5 )$. Kedua baris asli lulus.
41. **L41.** Dari baris pertama $y=(0-(-1)x)/(-1)$; substitusikan ke baris kedua. Eliminasi memberi $-2x=-3$ dan $-2y=3$; solusi $( \frac{3}{2},\frac{-3}{2} )$. Kedua baris asli lulus.
42. **L42.** Inkonsisten; eliminasi menghasilkan $0=4$, tidak ada pasangan. 
43. **L43.** Dari baris pertama $y=(2-(1)x)/(1)$; substitusikan ke baris kedua. Eliminasi memberi $-4x=-5$ dan $-4y=-3$; solusi $( \frac{5}{4},\frac{3}{4} )$. Kedua baris asli lulus.
44. **L44.** Dari baris pertama $y=(3-(2)x)/(2)$; substitusikan ke baris kedua. Eliminasi memberi $-8x=-6$ dan $-8y=-6$; solusi $( \frac{3}{4},\frac{3}{4} )$. Kedua baris asli lulus.
45. **L45.** Dari baris pertama $y=(4-(3)x)/(-2)$; substitusikan ke baris kedua. Eliminasi memberi $-7x=-2$ dan $-7y=11$; solusi $( \frac{2}{7},\frac{-11}{7} )$. Kedua baris asli lulus.
46. **L46.** Dependen; seluruh garis $-3x+y=5$, atau $(t,(5-(-3)t)/(1))$, $t\in\mathbb R$.
47. **L47.** Dari baris pertama $x=\frac{5}{2}$; substitusikan ke baris kedua. Eliminasi memberi $-2x=-5$ dan $-2y=-6$; solusi $( \frac{5}{2},3 )$. Kedua baris asli lulus.
48. **L48.** Dari baris pertama $y=(-4-(-1)x)/(1)$; substitusikan ke baris kedua. Eliminasi memberi $-3x=-12$ dan $-3y=0$; solusi $( 4,0 )$. Kedua baris asli lulus.
49. **L49.** Dari baris pertama $y=(-3-(0)x)/(1)$; substitusikan ke baris kedua. Eliminasi memberi $-2x=12$ dan $-2y=6$; solusi $( -6,-3 )$. Kedua baris asli lulus.
50. **L50.** Dari baris pertama $y=(-2-(1)x)/(-2)$; substitusikan ke baris kedua. Eliminasi memberi $-6x=0$ dan $-6y=-6$; solusi $( 0,1 )$. Kedua baris asli lulus.
51. **L51.** Dari baris pertama $y=(-1-(2)x)/(-1)$; substitusikan ke baris kedua. Eliminasi memberi $-3x=0$ dan $-3y=-3$; solusi $( 0,1 )$. Kedua baris asli lulus.
52. **L52.** Dari baris pertama $y=(0-(3)x)/(1)$; substitusikan ke baris kedua. Eliminasi memberi $3x=0$ dan $3y=0$; solusi $( 0,0 )$. Kedua baris asli lulus.
53. **L53.** Inkonsisten; eliminasi menghasilkan $0=-2$, tidak ada pasangan. 
54. **L54.** Dari baris pertama $y=(2-(-2)x)/(2)$; substitusikan ke baris kedua. Eliminasi memberi $-8x=0$ dan $-8y=-8$; solusi $( 0,1 )$. Kedua baris asli lulus.
55. **L55.** Dari baris pertama $y=(3-(-1)x)/(1)$; substitusikan ke baris kedua. Eliminasi memberi $5x=-12$ dan $5y=3$; solusi $( \frac{-12}{5},\frac{3}{5} )$. Kedua baris asli lulus.
56. **L56.** Dari baris pertama $y=(4-(0)x)/(-1)$; substitusikan ke baris kedua. Eliminasi memberi $-1x=-4$ dan $-1y=4$; solusi $( 4,-4 )$. Kedua baris asli lulus.
57. **L57.** Dari baris pertama $x=5$; substitusikan ke baris kedua. Eliminasi memberi $-1x=-5$ dan $-1y=-3$; solusi $( 5,3 )$. Kedua baris asli lulus.
58. **L58.** Dari baris pertama $y=(-5-(2)x)/(1)$; substitusikan ke baris kedua. Eliminasi memberi $-1x=2$ dan $-1y=1$; solusi $( -2,-1 )$. Kedua baris asli lulus.
59. **L59.** Dependen; seluruh garis $-4x+y=-6$, atau $(t,(-6-(-4)t)/(1))$, $t\in\mathbb R$.
60. **L60.** Eliminasi memberi $10x=16$ dan $10y=-1$; solusi $( \frac{8}{5},\frac{-1}{10} )$. Kedua baris asli lulus.
61. **L61.** Eliminasi memberi $-3x=-6$ dan $-3y=0$; solusi $( 2,0 )$. Kedua baris asli lulus.
62. **L62.** Eliminasi memberi $4x=16$ dan $4y=1$; solusi $( 4,\frac{1}{4} )$. Kedua baris asli lulus.
63. **L63.** Eliminasi memberi $-5x=-10$ dan $-5y=2$; solusi $( 2,\frac{-2}{5} )$. Kedua baris asli lulus.
64. **L64.** Eliminasi memberi $-3x=0$ dan $-3y=3$; solusi $( 0,-1 )$. Kedua baris asli lulus.
65. **L65.** Eliminasi memberi $-4x=-4$ dan $-4y=4$; solusi $( 1,-1 )$. Kedua baris asli lulus.
66. **L66.** Inkonsisten; eliminasi menghasilkan $0=-3$, tidak ada pasangan. 
67. **L67.** Eliminasi memberi $-4x=-10$ dan $-4y=-12$; solusi $( \frac{5}{2},3 )$. Kedua baris asli lulus.
68. **L68.** Eliminasi memberi $20x=5$ dan $20y=15$; solusi $( \frac{1}{4},\frac{3}{4} )$. Kedua baris asli lulus.
69. **L69.** Eliminasi memberi $-10x=23$ dan $-10y=6$; solusi $( \frac{-23}{10},\frac{-3}{5} )$. Kedua baris asli lulus.
70. **L70.** Inkonsisten; eliminasi menghasilkan $0=16$, tidak ada pasangan. 
71. **L71.** Eliminasi memberi $-6x=-2$ dan $-6y=10$; solusi $( \frac{1}{3},\frac{-5}{3} )$. Kedua baris asli lulus.
72. **L72.** Eliminasi memberi $-16x=16$ dan $-16y=12$; solusi $( -1,\frac{-3}{4} )$. Kedua baris asli lulus.
73. **L73.** Dependen; seluruh garis $2x+5y=-3$, atau $(t,(-3-(2)t)/(5))$, $t\in\mathbb R$.
74. **L74.** Eliminasi memberi $-1x=0$ dan $-1y=2$; solusi $( 0,-2 )$. Kedua baris asli lulus.
75. **L75.** Eliminasi memberi $-18x=-11$ dan $-18y=-13$; solusi $( \frac{11}{18},\frac{13}{18} )$. Kedua baris asli lulus.
76. **L76.** Eliminasi memberi $9x=-12$ dan $9y=-12$; solusi $( \frac{-4}{3},\frac{-4}{3} )$. Kedua baris asli lulus.
77. **L77.** Eliminasi memberi $-6x=17$ dan $-6y=7$; solusi $( \frac{-17}{6},\frac{-7}{6} )$. Kedua baris asli lulus.
78. **L78.** Eliminasi memberi $-5x=5$ dan $-5y=-1$; solusi $( -1,\frac{1}{5} )$. Kedua baris asli lulus.
79. **L79.** Eliminasi memberi $-3x=11$ dan $-3y=-9$; solusi $( \frac{-11}{3},3 )$. Kedua baris asli lulus.
80. **L80.** Inkonsisten; eliminasi menghasilkan $0=-2$, tidak ada pasangan. 
81. **L81.** Eliminasi memberi $16x=-30$ dan $16y=-12$; solusi $( \frac{-15}{8},\frac{-3}{4} )$. Kedua baris asli lulus.
82. **L82.** Eliminasi memberi $-8x=16$ dan $-8y=-2$; solusi $( -2,\frac{1}{4} )$. Kedua baris asli lulus.
83. **L83.** Eliminasi memberi $-4x=-14$ dan $-4y=-8$; solusi $( \frac{7}{2},2 )$. Kedua baris asli lulus.
84. **L84.** Eliminasi memberi $2x=0$ dan $2y=-6$; solusi $( 0,-3 )$. Kedua baris asli lulus.
85. **L85.** Eliminasi memberi $-10x=-14$ dan $-10y=-4$; solusi $( \frac{7}{5},\frac{2}{5} )$. Kedua baris asli lulus.
86. **L86.** Eliminasi memberi $-6x=15$ dan $-6y=7$; solusi $( \frac{-5}{2},\frac{-7}{6} )$. Kedua baris asli lulus.
87. **L87.** Dependen; seluruh garis $4y=0$, atau $(t,(0-(0)t)/(4))$, $t\in\mathbb R$.
88. **L88.** Eliminasi memberi $5x=5$ dan $5y=0$; solusi $( 1,0 )$. Kedua baris asli lulus.
89. **L89.** Eliminasi memberi $3x=3$ dan $3y=0$; solusi $( 1,0 )$. Kedua baris asli lulus.
90. **L90.** Eliminasi memberi $-6x=-6$ dan $-6y=0$; solusi $( 1,0 )$. Kedua baris asli lulus.
91. **L91.** Eliminasi memberi $-4x=-7$ dan $-4y=-13$; solusi $( \frac{7}{4},\frac{13}{4} )$. Kedua baris asli lulus.
92. **L92.** Dari baris pertama $y=(-2-(3)x)/(-1)$; substitusikan ke baris kedua. Eliminasi memberi $4x=-5$ dan $4y=-7$; solusi $( \frac{-5}{4},\frac{-7}{4} )$. Kedua baris asli lulus.
93. **L93.** Eliminasi memberi $12x=-3$ dan $12y=-1$; solusi $( \frac{-1}{4},\frac{-1}{12} )$. Kedua baris asli lulus.
94. **L94.** Dari baris pertama $y=(0-(5)x)/(1)$; substitusikan ke baris kedua. Eliminasi memberi $20x=-1$ dan $20y=5$; solusi $( \frac{-1}{20},\frac{1}{4} )$. Kedua baris asli lulus.
95. **L95.** Eliminasi memberi $32x=9$ dan $32y=11$; solusi $( \frac{9}{32},\frac{11}{32} )$. Kedua baris asli lulus.
96. **L96.** Dari baris pertama $y=(2-(2)x)/(-1)$; substitusikan ke baris kedua. Eliminasi memberi $14x=10$ dan $14y=-8$; solusi $( \frac{5}{7},\frac{-4}{7} )$. Kedua baris asli lulus.
97. **L97.** Eliminasi memberi $21x=21$ dan $21y=6$; solusi $( 1,\frac{2}{7} )$. Kedua baris asli lulus.
98. **L98.** Dari baris pertama $y=(4-(4)x)/(1)$; substitusikan ke baris kedua. Eliminasi memberi $6x=4$ dan $6y=8$; solusi $( \frac{2}{3},\frac{4}{3} )$. Kedua baris asli lulus.
99. **L99.** Eliminasi memberi $8x=-4$ dan $8y=2$; solusi $( \frac{-1}{2},\frac{1}{4} )$. Kedua baris asli lulus.
100. **L100.** Dari baris pertama $y=(-2-(6)x)/(-1)$; substitusikan ke baris kedua. Eliminasi memberi $18x=-4$ dan $18y=12$; solusi $( \frac{-2}{9},\frac{2}{3} )$. Kedua baris asli lulus.
101. **L101.** Eliminasi memberi $8x=-4$ dan $8y=-3$; solusi $( \frac{-1}{2},\frac{-3}{8} )$. Kedua baris asli lulus.
102. **L102.** Dari baris pertama $y=(0-(3)x)/(1)$; substitusikan ke baris kedua. Eliminasi memberi $13x=1$ dan $13y=-3$; solusi $( \frac{1}{13},\frac{-3}{13} )$. Kedua baris asli lulus.
103. **L103.** Dependen; z bebas. $1x+\frac{-11}{7}z=\frac{-6}{7}$; $1y+\frac{5}{7}z=\frac{11}{7}$
104. **L104.** Eliminasi bertahap hingga tiga pivot: $(x,y,z)=(\frac{22}{13},\frac{29}{13},\frac{27}{13})$. substitusi ke tiga baris asli menghasilkan $-3, -1, -2$.
105. **L105.** Eliminasi bertahap hingga tiga pivot: $(x,y,z)=(\frac{-21}{26},\frac{-7}{26},\frac{-11}{26})$. substitusi ke tiga baris asli menghasilkan $-2, 0, -1$.
106. **L106.** Eliminasi bertahap hingga tiga pivot: $(x,y,z)=(\frac{-8}{17},\frac{15}{17},\frac{2}{17})$. substitusi ke tiga baris asli menghasilkan $-1, 1, 0$.
107. **L107.** Eliminasi bertahap hingga tiga pivot: $(x,y,z)=(\frac{8}{9},\frac{-1}{9},\frac{-2}{3})$. tukar baris 2 dan 3; substitusi ke tiga baris asli menghasilkan $0, 2, 1$.
108. **L108.** Eliminasi bertahap hingga tiga pivot: $(x,y,z)=(\frac{-2}{5},\frac{-3}{20},\frac{3}{4})$. substitusi ke tiga baris asli menghasilkan $1, -2, 2$.
109. **L109.** Eliminasi bertahap hingga tiga pivot: $(x,y,z)=(\frac{5}{8},\frac{7}{8},\frac{1}{3})$. tukar baris 2 dan 3; substitusi ke tiga baris asli menghasilkan $2, -1, 3$.
110. **L110.** Eliminasi bertahap hingga tiga pivot: $(x,y,z)=(\frac{15}{26},\frac{9}{13},\frac{-3}{13})$. substitusi ke tiga baris asli menghasilkan $3, 0, -3$.
111. **L111.** Inkonsisten; setelah eliminasi terdapat baris dengan koefisien nol dan konstanta tak nol.
112. **L112.** Inkonsisten; setelah eliminasi terdapat baris dengan koefisien nol dan konstanta tak nol.
113. **L113.** Eliminasi bertahap hingga tiga pivot: $(x,y,z)=(\frac{-5}{4},\frac{-3}{8},\frac{-5}{6})$. substitusi ke tiga baris asli menghasilkan $-3, -2, 0$.
114. **L114.** Eliminasi bertahap hingga tiga pivot: $(x,y,z)=(\frac{-31}{58},\frac{-1}{58},\frac{7}{58})$. substitusi ke tiga baris asli menghasilkan $-2, -1, 1$.
115. **L115.** Eliminasi bertahap hingga tiga pivot: $(x,y,z)=(\frac{9}{7},\frac{11}{7},\frac{-8}{7})$. substitusi ke tiga baris asli menghasilkan $-1, 0, 2$.
116. **L116.** Eliminasi bertahap hingga tiga pivot: $(x,y,z)=(2,\frac{11}{7},\frac{-13}{7})$. substitusi ke tiga baris asli menghasilkan $0, 1, 3$.
117. **L117.** Eliminasi bertahap hingga tiga pivot: $(x,y,z)=(\frac{-2}{7},\frac{4}{7},\frac{-5}{21})$. substitusi ke tiga baris asli menghasilkan $1, 2, -3$.
118. **L118.** Eliminasi bertahap hingga tiga pivot: $(x,y,z)=(\frac{-1}{2},\frac{-5}{6},\frac{-7}{6})$. substitusi ke tiga baris asli menghasilkan $2, -2, -2$.
119. **L119.** Dependen; z bebas. $1x+-1z=2$; $1y=-1$
120. **L120.** Eliminasi bertahap hingga tiga pivot: $(x,y,z)=(2,\frac{-4}{3},0)$. substitusi ke tiga baris asli menghasilkan $4, 0, 0$.
121. **L121.** Eliminasi bertahap hingga tiga pivot: $(x,y,z)=(\frac{-15}{14},\frac{-31}{14},\frac{10}{7})$. substitusi ke tiga baris asli menghasilkan $-4, 1, 1$.
122. **L122.** Eliminasi bertahap hingga tiga pivot: $(x,y,z)=(\frac{-15}{14},\frac{-11}{14},\frac{10}{7})$. substitusi ke tiga baris asli menghasilkan $-3, 2, 2$.
123. **L123.** Eliminasi bertahap hingga tiga pivot: $(x,y,z)=(\frac{-55}{8},\frac{-27}{8},\frac{-5}{8})$. substitusi ke tiga baris asli menghasilkan $-2, -2, 3$.
124. **L124.** Eliminasi bertahap hingga tiga pivot: $(x,y,z)=(\frac{11}{3},\frac{4}{3},\frac{7}{3})$. substitusi ke tiga baris asli menghasilkan $-1, -1, -3$.
125. **L125.** Eliminasi bertahap hingga tiga pivot: $(x,y,z)=(\frac{-4}{11},\frac{2}{11},\frac{-6}{11})$. substitusi ke tiga baris asli menghasilkan $0, 0, -2$.
126. **L126.** Eliminasi bertahap hingga tiga pivot: $(x,y,z)=(\frac{3}{25},\frac{8}{25},\frac{-1}{5})$. substitusi ke tiga baris asli menghasilkan $1, 1, -1$.
127. **L127.** Inkonsisten; setelah eliminasi terdapat baris dengan koefisien nol dan konstanta tak nol.
128. **L128.** Inkonsisten; setelah eliminasi terdapat baris dengan koefisien nol dan konstanta tak nol.
129. **L129.** $x=(d+3b)/(ad-bc), y=(-3a-c)/(ad-bc)$.
130. **L130.** $x=(-2d-5b)/(ad-bc), y=(5a+2c)/(ad-bc)$.
131. **L131.** Eliminasi menghasilkan $\Delta x=0,\Delta y=0$; keduanya nol dan memenuhi.
132. **L132.** Seluruh bidang.
133. **L133.** Kosong.
134. **L134.** Baris hasil tidak menambah syarat; baris asal tetap berlaku.
135. **L135.** $2.71\times10^{-4}$.
136. **L136.** $16x^2-24x+9$.
137. **L137.** $(0,3),(-1,4),(1,4)$.
138. **L138.** $x\ne2,-2,3$.
139. **L139.** $2/(x^2-1)$, $x\ne\pm1$.
140. **L140.** $-5|xy|$.
141. **L141.** $(1\pm5)/4$, yaitu $3/2,-1$.
142. **L142.** $y^4/x^4$, domain $xy\ne0$.
143. **L143.** $2\sqrt3+6\sqrt3=8\sqrt3$.
144. **L144.** $2x+1=9$, $x=4$, cek $3+2=5$.
145. **L145.** Jendela mungkin tidak memperlihatkan pertemuan; aljabar eksak diperlukan.

## 10. Evaluasi penguasaan (25 soal)

1. **U1.** Selesaikan dengan grafik: $\begin{cases}x-2y=-7\\x-2y=-7\end{cases}$
2. **U2.** Selesaikan dengan substitusi: $\begin{cases}2x-y=-6\\2y=-1\end{cases}$
3. **U3.** Selesaikan dengan eliminasi penjumlahan: $\begin{cases}3x=-5\\x+3y=0\end{cases}$
4. **U4.** Selesaikan dengan grafik: $\begin{cases}4x+y=-4\\-x+4y=1\end{cases}$
5. **U5.** Selesaikan dengan substitusi: $\begin{cases}5x-2y=-3\\5y=-2\end{cases}$
6. **U6.** Selesaikan dengan eliminasi penjumlahan: $\begin{cases}x-y=-2\\x-y=-1\end{cases}$
7. **U7.** Selesaikan dengan grafik: $\begin{cases}2x=-1\\-x+2y=0\end{cases}$
8. **U8.** Selesaikan dengan substitusi: $\begin{cases}3x+y=0\\3y=1\end{cases}$
9. **U9.** Selesaikan dengan eliminasi penjumlahan: $\begin{cases}4x-2y=1\\x+4y=-2\end{cases}$
10. **U10.** Selesaikan dengan grafik: $\begin{cases}5x-y=2\\-x+5y=-1\end{cases}$
11. **U11.** Selesaikan dengan substitusi: $\begin{cases}x=3\\x=3\end{cases}$
12. **U12.** Selesaikan dengan eliminasi penjumlahan: $\begin{cases}2x+y=4\\x+2y=1\end{cases}$
13. **U13.** Selesaikan dengan grafik: $\begin{cases}3x-2y=5\\-x+3y=-2\end{cases}$
14. **U14.** Selesaikan dengan substitusi: $\begin{cases}4x-y=6\\4y=-1\end{cases}$
15. **U15.** Selesaikan sistem $\begin{cases}x+y-2z=-2\\2x-y=3\\-x+3y+z=1\end{cases}$ dengan eliminasi bertahap.
16. **U16.** Selesaikan sistem $\begin{cases}x+2y-2z=-1\\2x-y+z=4\\3y+z=1\end{cases}$ dengan eliminasi bertahap.
17. **U17.** Selesaikan sistem $\begin{cases}x+3y-2z=0\\2x-y+2z=5\\x+3y+z=1\end{cases}$ dengan eliminasi bertahap.
18. **U18.** Selesaikan sistem $\begin{cases}x+4y-2z=1\\2x-y+3z=6\\2x+3y+z=1\end{cases}$ dengan eliminasi bertahap.
19. **U19.** Selesaikan sistem $\begin{cases}x+5y-2z=2\\2x-y+4z=7\\3x+3y+z=1\end{cases}$ dengan eliminasi bertahap.
20. **U20.** Selesaikan sistem $\begin{cases}x+6y-2z=3\\2x-y+5z=8\\4x+3y+z=1\end{cases}$ dengan eliminasi bertahap.
21. **U21.** Sistem $ax+by=1,cx+dy=-3$ dengan $ad-bc\ne0$, cari solusi simbolik.
22. **U22.** Sistem $ax+by=-2,cx+dy=5$ dengan $ad-bc\ne0$.
23. **U23.** Buktikan solusi homogen unik jika determinan nonnol.
24. **U24.** Apa solusi $0x+0y=0,0x+0y=0$?
25. **U25.** Apa solusi $0x+0y=1,x+y=4$?

## 11. Pembahasan evaluasi (buka sesudah selesai)

1. **U1.** Dependen; seluruh garis $x-2y=-7$, atau $(t,(-7-(1)t)/(-2))$, $t\in\mathbb R$.
2. **U2.** Dari baris pertama $y=(-6-(2)x)/(-1)$; substitusikan ke baris kedua. Eliminasi memberi $4x=-13$ dan $4y=-2$; solusi $( \frac{-13}{4},\frac{-1}{2} )$. Kedua baris asli lulus.
3. **U3.** Eliminasi memberi $9x=-15$ dan $9y=5$; solusi $( \frac{-5}{3},\frac{5}{9} )$. Kedua baris asli lulus.
4. **U4.** Gambar kedua garis pada kisi sama; titik pertemuan eksak $( -1,0 )$. Eliminasi memberi $17x=-17$ dan $17y=0$; solusi $( -1,0 )$. Kedua baris asli lulus.
5. **U5.** Dari baris pertama $y=(-3-(5)x)/(-2)$; substitusikan ke baris kedua. Eliminasi memberi $25x=-19$ dan $25y=-10$; solusi $( \frac{-19}{25},\frac{-2}{5} )$. Kedua baris asli lulus.
6. **U6.** Inkonsisten; eliminasi menghasilkan $0=1$, tidak ada pasangan. 
7. **U7.** Gambar kedua garis pada kisi sama; titik pertemuan eksak $( \frac{-1}{2},\frac{-1}{4} )$. Eliminasi memberi $4x=-2$ dan $4y=-1$; solusi $( \frac{-1}{2},\frac{-1}{4} )$. Kedua baris asli lulus.
8. **U8.** Dari baris pertama $y=(0-(3)x)/(1)$; substitusikan ke baris kedua. Eliminasi memberi $9x=-1$ dan $9y=3$; solusi $( \frac{-1}{9},\frac{1}{3} )$. Kedua baris asli lulus.
9. **U9.** Eliminasi memberi $18x=0$ dan $18y=-9$; solusi $( 0,\frac{-1}{2} )$. Kedua baris asli lulus.
10. **U10.** Gambar kedua garis pada kisi sama; titik pertemuan eksak $( \frac{3}{8},\frac{-1}{8} )$. Eliminasi memberi $24x=9$ dan $24y=-3$; solusi $( \frac{3}{8},\frac{-1}{8} )$. Kedua baris asli lulus.
11. **U11.** Dependen; $x=3$, $y$ bebas.
12. **U12.** Eliminasi memberi $3x=7$ dan $3y=-2$; solusi $( \frac{7}{3},\frac{-2}{3} )$. Kedua baris asli lulus.
13. **U13.** Gambar kedua garis pada kisi sama; titik pertemuan eksak $( \frac{11}{7},\frac{-1}{7} )$. Eliminasi memberi $7x=11$ dan $7y=-1$; solusi $( \frac{11}{7},\frac{-1}{7} )$. Kedua baris asli lulus.
14. **U14.** Dari baris pertama $y=(6-(4)x)/(-1)$; substitusikan ke baris kedua. Eliminasi memberi $16x=23$ dan $16y=-4$; solusi $( \frac{23}{16},\frac{-1}{4} )$. Kedua baris asli lulus.
15. **U15.** Eliminasi bertahap hingga tiga pivot: $(x,y,z)=(\frac{21}{13},\frac{3}{13},\frac{25}{13})$. substitusi ke tiga baris asli menghasilkan $-2, 3, 1$.
16. **U16.** Eliminasi bertahap hingga tiga pivot: $(x,y,z)=(\frac{7}{5},\frac{-1}{20},\frac{23}{20})$. substitusi ke tiga baris asli menghasilkan $-1, 4, 1$.
17. **U17.** Eliminasi bertahap hingga tiga pivot: $(x,y,z)=(\frac{41}{21},\frac{-3}{7},\frac{1}{3})$. substitusi ke tiga baris asli menghasilkan $0, 5, 1$.
18. **U18.** Eliminasi bertahap hingga tiga pivot: $(x,y,z)=(6,\frac{-27}{10},\frac{-29}{10})$. substitusi ke tiga baris asli menghasilkan $1, 6, 1$.
19. **U19.** Eliminasi bertahap hingga tiga pivot: $(x,y,z)=(\frac{-85}{19},\frac{61}{19},\frac{91}{19})$. substitusi ke tiga baris asli menghasilkan $2, 7, 1$.
20. **U20.** Eliminasi bertahap hingga tiga pivot: $(x,y,z)=(\frac{-29}{18},\frac{13}{8},\frac{185}{72})$. substitusi ke tiga baris asli menghasilkan $3, 8, 1$.
21. **U21.** $x=(d+3b)/(ad-bc), y=(-3a-c)/(ad-bc)$.
22. **U22.** $x=(-2d-5b)/(ad-bc), y=(5a+2c)/(ad-bc)$.
23. **U23.** Eliminasi menghasilkan $\Delta x=0,\Delta y=0$; keduanya nol dan memenuhi.
24. **U24.** Seluruh bidang.
25. **U25.** Kosong.

## 12. Remediasi dan lanjut

Jika hanya satu persamaan teruji, uji yang lain. Jika mengganti dua baris dengan satu jumlah, rekonstruksi operasi ekuivalen sambil mempertahankan satu baris. Jika muncul identitas, cari peubah bebas. R2 §11.5 dan aplikasi dua peubah R1 §2.1 menyusul; sesudah itu paket E11.

**Kredit:** Ellis–Burzynski, *Elementary Algebra*, R2 §§11.2–11.4, hlm. 817–845, jawaban 857–862. Serge Lang, *Basic Mathematics*, R1 Bab 2 §§1–2 hlm. 53–59 (termasuk latihan simbolik dan tiga peubah). Contoh R2 11.4 awal hlm. 820 tanpa tanda minus pada baris pertama, sedangkan perhitungan dan grafik menggunakan minus; di sini contoh dibangun baru dan diuji agar konsisten. Contoh R2 11.12 satu langkah mencetak konstanta tanpa tanda minus; operasi harus memakai konstanta asli. Contoh data nonlinier dan batas genap pada sumber diperjelas. Materi metode, contoh, ilustrasi, latihan, dan pembuktian ditulis secara orisinal. Penutupan R1 §2.1 menunggu aplikasi dua peubah pada bab berikutnya.
