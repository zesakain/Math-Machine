# Bab PC 8.1 D — Estimasi trigonometri dan evaluasi identitas, persamaan, serta invers

> **Pertanyaan utama:** bagaimana kita membuktikan bahwa sebuah pendekatan trigonometri cukup akurat tanpa menganggap gambar atau kalkulator sebagai bukti?

Bagian A–C telah membangun identitas, rumus penjumlahan sudut, kategori solusi persamaan, dan cabang invers. Kita sekarang memakai hasil tersebut untuk memperoleh **batas galat** (batas terhadap selisih nilai yang sebenarnya dan nilai pendekatan).

Istilah *estimasi* berarti penilaian atau perkiraan, sedangkan *galat* adalah selisih antara hasil sebenarnya dan hasil yang kita gunakan sebagai pendekatan. Dalam matematika, sebuah perkiraan lebih bernilai jika disertai alasan mengapa galatnya tidak melebihi batas tertentu.

Kita belum menyusun teori limit dan turunan. Fokus bagian ini adalah ketaksamaan yang sah pada masukan tertentu. Jangan mengganti ketaksamaan berhingga dengan pernyataan limit umum tanpa menjelaskan langkah tambahannya.

## 1. Ketaksamaan dari geometri lingkaran

Ambil lingkaran berjari-jari 1, pusat O=(0,0). Titik A=(1,0), dan titik B pada sudut x terhadap sumbu mendatar, dengan $0<x<\pi/2$.

Tarik garis singgung lingkaran di A, yaitu garis dengan absis 1. Sinar OB memotong garis ini di titik C. Dengan koordinat $B=(\cos x,\sin x)$, titik C adalah $(1,\tan x)$.

Tiga daerah berada dalam hubungan inklusi yang ketat:

1. Segitiga OAB berada dalam sektor OAB.
2. Sektor OAB berada dalam segitiga OAC.

Bagian-bagian ini tidak sama luas ketika sudut berada ketat di antara 0 dan $\pi/2$. Luas segitiga pertama ialah setengah tinggi B, yaitu $\frac12\sin x$. Luas sektor dalam radian ialah $\frac12x$. Luas segitiga luar ialah $\frac12\tan x$.

```math
\frac12\sin x<\frac12x<\frac12\tan x.
```

Kalikan dua.

```math
\sin x<x<\tan x
\qquad(0<x<\pi/2).
```

Ketaksamaan ini bergantung pada penggunaan **radian**. Jika x adalah angka dalam derajat, luas sektor tidak sama dengan x/2. Maka bentuk ketaksamaan tidak boleh diterapkan tanpa konversi.

### 1.1 Mengubah batas tersebut untuk hasil bagi

Pada interval ini, $\cos x>0$. Gunakan $\tan x=\sin x/\cos x$. Dari $x<\tan x$, kita memperoleh $\cos x<\sin x/x$. Dari $\sin x<x$, hasil bagi itu kurang dari 1.

```math
\cos x<\frac{\sin x}{x}<1
\qquad(0<x<\pi/2).
```

Untuk x negatif dengan $-\pi/2<x<0$, sifat sinus ganjil memberi

```math
\frac{\sin(-x)}{-x}=\frac{\sin x}{x}.
```

Kosinus genap. Dengan demikian batas yang sama berlaku untuk semua $0<|x|<\pi/2$.

Jangan menyisipkan x=0 dalam hasil bagi tersebut. Pembilang dan penyebut keduanya nol di situ; bentuk $0/0$ tidak didefinisikan. Nilai pendekatan 1 bukan hasil membagi 0 dengan 0.

Ketaksamaan ini berhubungan dengan teorema apit dalam kalkulus. Dua fungsi batas dapat mendekati nilai sama, memaksa fungsi di antaranya mendekati nilai tersebut. Bukti umum teorema dan penerapan limit formal tetap ditempatkan di Calculus I. Di sini kita membangun perangkat aljabar untuk mengukur kedekatan.

## 2. Menghasilkan batas galat eksplisit

Dari rumus sudut ganda,

```math
1-\cos x=2\sin^2(x/2).
```

Untuk $|x|<\pi$, berlaku $|\sin(x/2)|\le|x|/2$ dari kaitan segitiga dan busur tadi, termasuk x=0.

Maka

```math
0\le1-\cos x\le \frac{x^2}{2}.
```

Ini berarti pada rentang sudut kecil, mengganti kosinus dengan 1 memiliki galat yang dikendalikan kuadrat x.

Gabungkan batas hasil bagi dari Bagian 1 dengan ketaksamaan tersebut.

```math
0\le 1-\frac{\sin x}{x}\le 1-\cos x
\le \frac{x^2}{2},
\qquad 0<|x|<\frac\pi2.
```

Karena $x\ne0$, kalikan besaran galat dengan $|x|$.

```math
|\sin x-x|
=|x|\left|\frac{\sin x}{x}-1\right|
\le\frac{|x|^3}{2}.
```

Jadi mengganti sinus x dengan x pada sudut kecil mempunyai batas galat absolut kubik. Kita tidak mengklaim koefisien 1/2 adalah batas terbaik. Deret Taylor akan menghasilkan estimasi yang lebih tajam di domain kalkulus.

### 2.1 Contoh pemakaian toleransi

Kita ingin menghitung $\sin0.06$ radian tanpa kalkulator trigonometri. Gunakan pendekatan 0,06. Batas galatnya

```math
\frac{0.06^3}{2}=0.000108.
```

Jadi nilai sebenarnya berada di antara 0,059892 dan 0,060108. Karena x positif dan $\sin x<x$, batas atas dapat diperketat menjadi 0,06.

Kita tidak mengetahui digit persis dari sinus tanpa alat atau pendekatan tambahan. Namun, kita mempunyai jaminan tentang rentang nilainya.

Untuk kosinus pada x=0,04 radian, galat memakai nilai 1 paling besar $0.04^2/2=0.0008$. Maka

```math
0.9992\le\cos0.04\le1.
```

Jika kita diminta galat mutlak kurang dari $0.001$ bagi pendekatan $\cos x\approx1$, cukup memilih $|x|<\sqrt{0.002}$ dengan tetap berada pada rentang valid. Ini cara memilih masukan berdasarkan toleransi, bukan mencoba beberapa sudut sampai kalkulator terlihat cocok.

### 2.2 Batas perubahan lintas sudut

Dari identitas selisih kosinus dan sinus, kita dapat memperoleh taksiran antara dua sudut yang tidak harus dekat 0.

```math
\begin{aligned}
\sin u-\sin v
&=2\cos\left(\frac{u+v}{2}\right)
\sin\left(\frac{u-v}{2}\right),\\
\cos u-\cos v
&=-2\sin\left(\frac{u+v}{2}\right)
\sin\left(\frac{u-v}{2}\right).
\end{aligned}
```

Faktor sinus atau kosinus dari setengah jumlah sudut memiliki magnitudo paling besar 1.

Untuk setiap real h, berlaku $|\sin h|\le|h|$: jika $|h|<\pi/2$, gunakan pembuktian geometri; jika $|h|\ge\pi/2>1$, gunakan $|\sin h|\le1\le|h|$.

Dengan mengambil nilai mutlak,

```math
|\sin u-\sin v|\le|u-v|,
\qquad
|\cos u-\cos v|\le|u-v|.
```

Sifat ini disebut batas *Lipschitz* dengan konstanta 1, menurut nama Rudolf Lipschitz. Maknanya konkret: perubahan keluaran tidak melebihi besar perubahan argumen (dalam radian).

Contoh: bila sudut yang kita ukur $u$ berbeda dari sudut aktual v tidak lebih dari 0,002 radian, galat sinus dan kosinus akibat selisih sudut tersebut tidak melebihi 0,002. Ini bukan analisis seluruh galat alat ukur; hanya pengaruh galat argumen pada fungsi ideal.

## 3. Hasil bagi dan perilaku dekat nol

### 3.1 Skala argumen

Ambil bilangan real tetap k. Jika k=0 dan $x\ne0$, maka $\sin(kx)/x=0$. Jika k taknol, kita dapat menuliskan

```math
\frac{\sin(kx)}x=k\frac{\sin(kx)}{kx}.
```

Bila $0<|kx|<\pi/2$, batas dari Bagian 2 memberi

```math
\left|\frac{\sin(kx)}x-k\right|
\le \frac{|k|^3x^2}{2}.
```

Semakin kecil x, semakin kecil batas galat untuk parameter k tetap.

Contoh k=-4 dan x=0,01 memberi

```math
\left|\frac{\sin(-4x)}x+4\right|
\le32x^2=0.0032.
```

Membagi dengan x tidak menghapus tanda k. Konstanta k negatif menghasilkan hasil bagi yang dekat dengan k, bukan |k|.

### 3.2 Rasio dua sinus

Untuk a dan b tetap dengan $b\ne0$, ambil x taknol dan cukup kecil sehingga $|ax|,|bx|<\pi/2$. Jika a=0, pembilang nol. Jika a taknol, bentuk rasio adalah

```math
\frac{\sin(ax)}{\sin(bx)}
=\frac ab\cdot
\frac{\sin(ax)/(ax)}{\sin(bx)/(bx)}.
```

Kedua hasil bagi terakhir dekat 1 berdasarkan batas kuadrat sebelumnya. Kita harus memastikan penyebut di ruas kanan tidak mendekati nol.

Jika $|bx|\le1$, maka

```math
\frac{\sin(bx)}{bx}\ge1-\frac{b^2x^2}{2}\ge\frac12.
```

Definisikan $U=\sin(ax)/(ax)$ dan $V=\sin(bx)/(bx)$. Dengan syarat tadi,

```math
\left|\frac UV-1\right|
=\frac{|U-V|}{|V|}
\le2\left(|U-1|+|V-1|\right)
\le(a^2+b^2)x^2.
```

Hasilnya sebuah batas eksplisit:

```math
\left|\frac{\sin(ax)}{\sin(bx)}-\frac ab\right|
\le \left|\frac ab\right|(a^2+b^2)x^2.
```

Ini berlaku ketika semua pembagi sah. Kita tidak boleh menggunakan rasio jika b=0 atau jika x merupakan salah satu titik nol penyebut.

### 3.3 Pangkat dan rasionalisasi identitas

Identitas

```math
\frac{1-\cos x}{x^2}
=\frac12\left(\frac{\sin(x/2)}{x/2}\right)^2
\qquad (x\ne0)
```

menunjukkan mengapa hasil bagi tersebut dekat 1/2 untuk sudut kecil, bukan 0. Kuadrat di pembilang membuat perilakunya berbeda dengan $(1-\cos x)/x$.

Ambil $z=x/2$. Untuk $0<|x|<\pi$, nilai $W=\sin z/z$ berada antara $\cos z$ dan 1, sehingga $0<W\le1$. Maka

```math
\left| \frac12 W^2-\frac12\right|
=\frac12(1-W)(1+W)
\le1-W
\le\frac{x^2}{8}.
```

Sebaliknya,

```math
\left|\frac{1-\cos x}{x}\right|
\le \frac{|x|}{2}.
```

Bentuk pertama mendekati 1/2 dengan batas galat kuadrat, yang kedua mendekati nol dengan batas galat linear.

Periksa domain: kedua hasil bagi tidak terdefinisi di x=0. Kita belum mengatakan bahwa nilai fungsi di titik itu ada.

### 3.4 Osilasi dikalikan faktor kecil

Pada PC 7, kita melihat $\sin(1/x)$ berosilasi sangat rapat dekat nol dan tidak mempunyai satu nilai pendekatan. Sebagai contoh baru, ambil $F(x)=x^4\cos(3/x)$ untuk x taknol.

Karena kosinus terbatas,

```math
|F(x)|\le |x|^4.
```

Jadi jika toleransi $\varepsilon>0$, pilih $0<|x|<\varepsilon^{1/4}$. Magnitudo hasil akan di bawah epsilon, tidak peduli seberapa cepat argumen kosinus berubah.

Kesimpulan ini tidak mengikuti hanya dari tampilan kurva. Kita memiliki batas yang berlaku untuk semua masukan dalam interval tertusuk tersebut. Istilah interval tertusuk berarti titik tengahnya dikeluarkan.

Jika faktor kecil tidak menuju nol, hasil dapat berbeda. Fungsi $2+\sin(1/x)$ tetap berosilasi antara 1 dan 3; garis tengah 2 tidak menjadi satu hasil pendekatan. Dua barisan berbeda membuktikan kegagalan tersebut seperti pada PC 7.

## 4. Latihan estimasi

Latihan berikut menguji batas, bukan menghitung digit lengkap fungsi trig. Nyatakan domain setiap hasil bagi.

1. Buktikan $0<\sin h<h<\tan h$ untuk $0<h<\pi/2$ melalui luas daerah. Jelaskan titik di mana ketaksamaan tidak boleh dipakai ketat.
2. Berikan batas galat $\sin 0.2\approx0.2$.
3. Berikan interval yang dijamin memuat $\cos 0.1$.
4. Pilih rentang |x| agar galat $\sin x\approx x$ kurang dari 0,0005 menggunakan batas kubik.
5. Untuk $u=0.31$ dan $v=0.32$, beri batas galat $|\cos u-\cos v|$ tanpa menghitung kedua kosinus.
6. Sudut terukur melenceng paling besar 0,004 radian. Berapa batas galat pada $3\sin x+2$ akibat selisih argumen itu?
7. Beri batas galat $\sin(5x)/x$ terhadap 5 pada x=0,02.
8. Beri batas galat $\sin(-2x)/x$ terhadap -2 pada $x=0.01$.
9. Gunakan estimasi bagian 3.2 untuk membatasi galat $\sin(2x)/\sin(3x)$ terhadap 2/3 pada $x=0.01$.
10. Mengapa $\sin(2x)/\sin(0x)$ tidak dapat dianalisis melalui rumus rasio tadi?
11. Tunjukkan $(1-\cos x)/x^2$ berada dekat 1/2; beri batas pada x=0,08.
12. Beri batas $|(1-\cos x)/x|$ ketika $0<|x|<0.03$.
13. Buktikan $|\sin u-\sin v|\le|u-v|$ menggunakan rumus jumlah ke produk.
14. Beri toleransi masukan agar $|x^2\sin(5/x)|<0.0001$.
15. Untuk $\sqrt{|x|}\cos(1/x)$, pilih rentang x taknol agar nilai absolut kurang dari 0,02.
16. Berikan dua barisan menuju nol yang menunjukkan $\cos(4/x)$ tidak memiliki nilai pendekatan tunggal.
17. Jelaskan kesalahan pada klaim $\sin0/0=1$.
18. Jelaskan mengapa $\sin 30^\circ\approx30$ bukan pemakaian sah dari $\sin x\approx x$.
19. Dengan radian, beri batas galat $|4\sin(2x)-8x|$ bila $|x|<0.05$.
20. Untuk $x>0$, tunjukkan bahwa $|\sin(1/x)|\le1/x$. Pilih x agar magnitudo kurang dari $10^{-3}$, dan jelaskan perbedaan dari osilasi ketika x dekat nol.

## 5. Pembahasan latihan estimasi

1. Segitiga dalam luas $\sin h/2$, sektor $h/2$, segitiga luar $\tan h/2$. Inklusi ketat pada interval yang diminta. Pada h=0 kedua luas pertama nol dan ketaksamaan ketat gagal; di $\pi/2$ tangen tak terdefinisi.
2. Batas $0.2^3/2=0.004$; karena x positif dan sin x < x, nilai berada di $[0.196,0.2]$.
3. $1-0.1^2/2=0.995$, jadi $[0.995,1]$.
4. Cukup $|x|<(0.001)^{1/3}=0.1$. Pada x=0, pendekatan tepat; gunakan rentang ini dalam syarat sudut kecil.
5. $|u-v|=0.01$.
6. Faktor 3 mengalikan galat, translasi 2 tidak menambah galat. Batas 0,012.
7. Batas $5^3(0.02)^2/2=0.025$. Syarat $0<5x<\pi/2$ terpenuhi.
8. Batas $2^3(0.01)^2/2=0.0004$. Tanda target -2, bukan +2.
9. Syarat $|3x|=0.03\le1$ sah. Batas $(2/3)(4+9)(0.01)^2=13/15000\approx0.000866667$.
10. $\sin(0x)=0$ pada seluruh real. Tidak terdapat masukan sah bagi hasil bagi itu.
11. Identitas setengah sudut memberi $\frac12(\sin(x/2)/(x/2))^2$. Batas galat $x^2/8$. Pada x=0,08, hasil batas 0,0008.
12. Batas $|x|/2<0.015$.
13. $|\sin u-\sin v|=2|\cos((u+v)/2)||\sin((u-v)/2)|\le2|(u-v)/2|=|u-v|$.
14. Karena hasil tidak melebihi $x^2$, gunakan $0<|x|<0.01$.
15. Magnitudo tidak melebihi $\sqrt{|x|}$, jadi gunakan $0<|x|<0.0004$.
16. Pilih $x_n=4/(2\pi n)$ dan $z_n=4/(\pi+2\pi n)$, n bulat positif. Keduanya menuju nol, keluaran cos masing-masing 1 dan -1.
17. Pada nol, pembagian $0/0$ tak sah. Pernyataan pendekatan 1 berdasar batas untuk x taknol, tidak menetapkan nilai rumus di x=0.
18. Rumus kecil memakai radian. Sudut 30° adalah $\pi/6$ radian; 30 dalam ukuran derajat bukan argumen yang dapat langsung dipakai. Bahkan $\pi/6$ tidak sangat kecil, sehingga harus periksa batas galat.
19. Gunakan galat kubik pada $2x$. Hasil paling besar $4|2x|^3/2=16|x|^3<16(0.05)^3=0.002$.
20. Ketaksamaan global $|\sin h|\le|h|$ memberi $|\sin(1/x)|\le1/x$. Cukup $x>1000$. Ketika x dekat nol, argumen 1/x besar sehingga ketaksamaan ini tidak menyediakan batas kecil; fungsi justru dapat mencapai kedua ekstremum arbitrer dekat nol.

## 6. Evaluasi integratif PC 8 (24 soal)

Selesaikan seluruh soal utama tanpa melihat kunci. Setiap soal bernilai empat poin; total 96. Empat soal tantangan sesudahnya opsional.

### Bagian A — identitas, rotasi, dan pembuktian

1. Buktikan $\sin^2x+\cos^2x=1$ dari lingkaran satuan, lalu turunkan $\sec^2x-\tan^2x=1$ dengan domain eksplisit.
2. Periksa klaim $(\sin x+\cos x)^2=1$. Berikan penyangkal, kemudian cari seluruh x yang membuat persamaan itu benar.
3. Gunakan hasil kali titik dua vektor satuan pada sudut a dan b untuk menurunkan $\cos(a-b)$. Jelaskan bahwa rumus ini tidak memerlukan asumsi a,b hanya sudut lancip.
4. Untuk rotasi dengan sudut $2\pi/3$, tulis matriksnya dan terapkan pada titik (4,-2). Periksa jarak kuadrat sebelum dan setelah rotasi.
5. Buktikan matriks $R_\theta R_{-\theta}$ merupakan identitas. Jelaskan mengapa $R_\theta$ mempertahankan luas berarah, bukan sekadar luas biasa.
6. Titik P=(4,1) diputar $\pi/2$ terhadap pusat C=(2,-3). Hitung titik akhir dengan translasi ke asal, rotasi dan translasi balik.

### Bagian B — identitas turunan dan tanda

7. Turunkan $\sin(2x)$ dan dua bentuk $\cos(2x)$ dari rumus jumlah sudut.
8. Diberi $\sin x=5/13$ dan x pada kuadran II. Hitung $\cos x$, $\sin2x$ dan $\cos2x$.
9. Diberi $\cos x=-7/25$ dan $3\pi/2<x<2\pi$. Apakah data ini konsisten? Jika tidak, jelaskan sebelum memakai rumus setengah sudut.
10. Diberi $\cos x=-7/25$, $\pi<x<3\pi/2$. Hitung $\sin(x/2)$ dan $\cos(x/2)$ dengan memastikan tanda yang benar.
11. Turunkan $2\cos a\sin b=\sin(a+b)-\sin(a-b)$ dengan identitas penjumlahan. Gunakan untuk mengubah $2\cos(5x)\sin(2x)$.
12. Uraikan $3\cos x-4\sin x$ menjadi $R\cos(x+\phi)$ dengan R positif, dan nyatakan kuadran $\phi$. Tentukan nilai maksimum serta minimum.

### Bagian C — persamaan dan cabang invers

13. Cari seluruh solusi $\sin x=-\sqrt3/2$ dalam $[0,4\pi]$.
14. Cari semua solusi real $2\cos^2x-\cos x-1=0$. Tulis solusi di $[-\pi,\pi]$ tanpa duplikasi.
15. Selesaikan $\tan x=\sin x$ pada $[0,2\pi]$. Jangan membagi dengan sinus sebelum memeriksa kasus nol.
16. Cari seluruh x real yang memenuhi $\sec x=2\cos x$. Nyatakan larangan awal dan verifikasi.
17. Tentukan $\arcsin(\sin(7\pi/6))$, $\arccos(\cos(-7\pi/6))$, dan $\arctan(\tan(7\pi/6))$. Jelaskan pilihan cabang.
18. Tentukan nilai eksak $\cos(\arcsin(-3/5))$, $\sin(\arccos(-5/13))$, dan $\tan(\arccos(-4/5))$.

### Bagian D — estimasi, domain, serta integrasi konsep

19. Selesaikan $\arcsin(2x)=\arccos(1/2)$. Tentukan syarat domain dan verifikasi solusi.
20. Tentukan apakah $\arctan(\tan x)=x$ berlaku untuk semua x dalam domain tangen. Beri satu penyangkal, kemudian sebutkan interval utama ketika identitas benar.
21. Gunakan ketaksamaan pada Bagian 2 untuk memperoleh batas galat $\sin(0.12)\approx0.12$. Jelaskan mengapa radian diperlukan.
22. Gunakan batas perubahan fungsi untuk memperkirakan galat $5\cos u-5\cos v$ ketika $|u-v|\le0.003$.
23. Berikan batas galat $\sin(3x)/\sin(2x)$ terhadap $3/2$ pada x=0,01. Nyatakan alasan penyebut tidak nol.
24. Untuk $H(x)=(1-\cos(2x))/x^2$ pada x taknol dekat 0, tulis kembali menggunakan identitas sudut ganda, perkirakan nilai yang didekati dan berikan batas galat eksplisit pada $0<|x|<0.1$.

## 7. Tantangan opsional

**T1.** Buktikan $\cos3x=4\cos^3x-3\cos x$, kemudian cari seluruh solusi $\cos3x=\cos x$ di $[0,2\pi]$ dengan pemfaktoran. Bandingkan hasil ketika persamaan diperlakukan sebagai kesamaan dua kosinus.

**T2.** Untuk $f(x)=\arccos(\cos x)$ pada $[-2\pi,2\pi]$, tulis rumus bagian demi bagian dengan interval yang tepat. Jelaskan bagaimana grafik terlipat pada ujung setiap cabang.

**T3.** Buktikan untuk $x\in(-1,1)$,

```math
\tan(\arcsin x)=\frac{x}{\sqrt{1-x^2}}.
```

Mengapa interval tidak boleh diperluas ke kedua ujungnya? Jelaskan cara memperoleh invers dari fungsi hasil tersebut dan nyatakan domain serta citranya.

**T4.** Untuk $F(h)=[\sin(a+h)-\sin a]/h$ pada h taknol, gunakan identitas penjumlahan untuk menuliskan F sebagai jumlah dua suku. Dapatkan batas terhadap $\cos a$ pada $0<|h|<\pi/2$ tanpa menggunakan turunan.

## 8. Pembahasan evaluasi integratif

### A. Identitas, rotasi, dan pembuktian

1. Titik lingkaran satuan $(\cos x,\sin x)$ berjarak 1 dari asal, sehingga jumlah kuadratnya 1. Pada $\cos x\ne0$, bagi kedua ruas dengan $\cos^2 x$; ruas kiri menjadi $1+\tan^2 x$ dan ruas kanan $\sec^2 x$. Pindahkan $\tan^2 x$. Domain mengecualikan $\pi/2+k\pi$ untuk k bulat.

2. Kembangkan kuadrat ruas kiri, diperoleh $1+2\sin x\cos x$. Pada $x=\pi/4$, hasil 2, bukan 1. Persamaan berlaku ketika $\sin x\cos x=0$, yaitu $x=k\pi/2$ dengan k bulat. Tidak semua x memenuhi; ini persamaan, bukan identitas.

3. Dua vektor adalah $U=(\cos a,\sin a)$ dan $V=(\cos b,\sin b)$. Hasil kali titik didefinisikan sebagai $\cos a\cos b+\sin a\sin b$. Rotasi yang mengirim V ke $(1,0)$ mempertahankan hasil kali titik karena mempertahankan jarak dan panjang. U menjadi vektor arah a-b, sehingga hasil kali baru $\cos(a-b)$. Rotasi sudut berarah berlaku pada seluruh real, dan periodisitas mengurus seluruh putaran.

4. Matriksnya

```math
R_{2\pi/3}=\begin{pmatrix}
-1/2&-\sqrt3/2\\
\sqrt3/2&-1/2
\end{pmatrix}.
```

Perkalian menghasilkan $(-2+\sqrt3,\,2\sqrt3+1)$. Kuadrat jaraknya

```math
(-2+\sqrt3)^2+(2\sqrt3+1)^2
=(7-4\sqrt3)+(13+4\sqrt3)=20,
```

sama dengan $4^2+(-2)^2=20$.

5. Tulis $c=\cos\theta$ dan $s=\sin\theta$. Matriks rotasi biasa mempunyai baris $(c,-s)$ dan $(s,c)$; rotasi negatif mempunyai baris $(c,s)$ dan $(-s,c)$. Hasil kali kedua matriks diagonal dengan elemen $c^2+s^2=1$ dan elemen luar diagonal nol. Determinan rotasi juga $c^2+s^2=1$, bukan -1. Karena determinan pasangan vektor setelah transformasi dikalikan determinan rotasi, luas berarah tetap sama.

6. Vektor dari C ke P ialah $(2,4)$. Rotasi positif $\pi/2$ mengubahnya menjadi $(-4,2)$. Tambahkan C sehingga titik akhir $(-2,-1)$. Jarak dari pusat tetap $\sqrt{20}$.

### B. Identitas turunan dan tanda

7. Substitusi kedua sudut sama memberi $\sin2x=2\sin x\cos x$ dan $\cos2x=\cos^2x-\sin^2x$. Ganti $\sin^2x=1-\cos^2x$ sehingga $\cos2x=2\cos^2x-1$; ganti sebaliknya untuk bentuk $1-2\sin^2x$.

8. Karena kuadran II, kosinus negatif. Dari identitas kuadrat, $\cos x=-12/13$. Maka

```math
\sin2x=-\frac{120}{169},\qquad
\cos2x=\frac{144-25}{169}=\frac{119}{169}.
```

9. Pada kuadran IV, kosinus positif. Data memberi kosinus negatif. Tidak ada x yang memenuhi keduanya; memakai rumus setengah sudut tanpa memeriksa domain akan menghasilkan angka yang tidak merepresentasikan masalah.

10. Karena $\pi/2<x/2<3\pi/4$, sinus positif dan kosinus negatif. Rumus setengah sudut memberi

```math
\sin(x/2)=\sqrt{\frac{1+7/25}{2}}=\frac45,\quad
\cos(x/2)=-\sqrt{\frac{1-7/25}{2}}=-\frac35.
```

11. Kurangkan $\sin(a+b)=\sin a\cos b+\cos a\sin b$ dan $\sin(a-b)=\sin a\cos b-\cos a\sin b$. Hasilnya $2\cos a\sin b$. Ambil a=5x, b=2x: $2\cos5x\sin2x=\sin7x-\sin3x$.

12. Kembangkan $R\cos(x+\phi)=R\cos x\cos\phi-R\sin x\sin\phi$. Samakan koefisien: $R\cos\phi=3$ dan $R\sin\phi=4$, sehingga R=5, $\cos\phi=3/5$, $\sin\phi=4/5$. Pilih $\phi$ pada kuadran I. Nilai maksimum 5 dan minimum -5, karena kosinus mengambil seluruh interval $[-1,1]$.

### C. Persamaan dan cabang invers

13. Dalam satu putaran, sinus negatif dengan nilai yang diminta pada $4\pi/3$ dan $5\pi/3$. Tambahkan $2k\pi$ dan batasi sampai $4\pi$. Solusinya $4\pi/3,5\pi/3,10\pi/3,11\pi/3$.

14. Dengan u=cos x, polinomial $(2u+1)(u-1)=0$. Maka u=-1/2 atau u=1. Semua real: $x=2k\pi\pm2\pi/3$ atau $x=2k\pi$. Pada $[-\pi,\pi]$, solusi hanya $-2\pi/3,0,2\pi/3$.

15. Domain awal mengecualikan $\pi/2$ dan $3\pi/2$. Kalikan persamaan dengan cos x pada domain sah.

```math
\sin x=\sin x\cos x
\quad\Longleftrightarrow\quad
\sin x(1-\cos x)=0.
```

Kasus pertama memberi $0,\pi,2\pi$ pada interval. Kasus kedua memberi $0,2\pi$ yang sudah ada. Semua tiga titik berada pada domain dan memenuhi persamaan.

16. Domain $\cos x\ne0$. Kalikan dengan cos x, sehingga $1=2\cos^2 x$. Artinya $\cos x=\pm1/\sqrt2$. Semua solusi dapat ditulis $x=\pi/4+k\pi/2$ dengan k bulat. Pada tiap solusi, cos x taknol, dan $1/\cos x=2\cos x$ dari kuadratnya 1/2.

17. Sinus $7\pi/6$ adalah -1/2; cabang arcsin $[-\pi/2,\pi/2]$ memberi $-\pi/6$. Kosinus $-7\pi/6$ adalah $-\sqrt3/2$; cabang arccos $[0,\pi]$ memberi $5\pi/6$. Tangen $7\pi/6$ adalah $1/\sqrt3$; cabang arctan $(-\pi/2,\pi/2)$ memberi $\pi/6$.

18. Jika $\theta=\arcsin(-3/5)$, kosinus tidak negatif pada cabang utama, jadi $\cos\theta=4/5$. Jika $\phi=\arccos(-5/13)$, sinus tidak negatif, jadi $\sin\phi=12/13$. Untuk $\psi=\arccos(-4/5)$, sinus 3/5 dan kosinus -4/5, sehingga $\tan\psi=-3/4$.

### D. Estimasi, domain, serta integrasi konsep

19. Domain kiri menuntut $|2x|\le1$, sehingga $x\in[-1/2,1/2]$. Ruas kanan adalah $\pi/3$, terletak dalam citra arcsin. Ambil sinus pada kedua ruas untuk memperoleh $2x=\sqrt3/2$, yaitu $x=\sqrt3/4$. Nilai ini berada dalam domain, dan arcsin dari $\sqrt3/2$ tepat $\pi/3$.

20. Salah. Ambil $x=3\pi/4$. Tangennya -1, sehingga arctan bernilai $-\pi/4$, bukan $3\pi/4$. Persamaan asli benar untuk $-\pi/2<x<\pi/2$, yaitu cabang tangen yang dipakai untuk invers.

21. Batas kubik $0.12^3/2=0.000864$. Nilai sin 0,12 berada di antara 0,119136 dan 0,12. Pembuktian memakai luas sektor berukuran x/2 pada radius satu, yang mensyaratkan angka x dinyatakan dalam radian.

22. $|5\cos u-5\cos v|=5|\cos u-\cos v|\le5|u-v|\le0.015$.

23. Syarat $0<|2x|=0.02<\pi/2$ memastikan sinus penyebut taknol. Batas dari bagian 3.2,

```math
\frac32(9+4)(0.01)^2=0.00195.
```

Jadi nilai hasil bagi menyimpang dari 1,5 paling besar 0,00195 menurut batas ini.

24. Karena $1-\cos2x=2\sin^2x$, pada x taknol

```math
H(x)=2\left(\frac{\sin x}{x}\right)^2.
```

Tulis $W=\sin x/x$, sehingga $0<W\le1$ dan $1-W\le x^2/2$. Maka

```math
|H(x)-2|=2(1-W)(1+W)\le2x^2<0.02.
```

Nilai yang didekati ialah 2, bukan nilai rumus awal di x=0.

## 9. Pembahasan tantangan opsional

**T1.** Gunakan $\cos3x=\cos(2x+x)=\cos2x\cos x-\sin2x\sin x$. Ganti rumus sudut ganda:

```math
\cos3x=(2c^2-1)c-2(1-c^2)c
=4c^3-3c,\qquad c=\cos x.
```

Persamaan $\cos3x=\cos x$ menjadi $4c^3-4c=4c(c-1)(c+1)=0$. Maka c adalah 0,1,-1. Pada satu putaran tertutup solusi $0,\pi/2,\pi,3\pi/2,2\pi$. Cara lain: kesamaan kosinus berarti $3x=2k\pi\pm x$, sehingga $x=k\pi$ atau $x=k\pi/2$. Gabung keduanya, dengan pembatasan interval, memberi hasil sama.

**T2.** Cabang arccos mengembalikan sudut dari 0 sampai $\pi$. Gunakan periodisitas dan refleksi kosinus:

```math
f(x)=
\begin{cases}
x+2\pi,&-2\pi\le x\le-\pi,\\
-x,&-\pi\le x\le0,\\
x,&0\le x\le\pi,\\
2\pi-x,&\pi\le x\le2\pi.
\end{cases}
```

Pada batas bersama, kedua rumus memberi nilai sama. Setiap interval mencitrakan sudut kembali ke $[0,\pi]$ dengan absis yang sesuai pada lingkaran satuan.

**T3.** Jika $\theta=\arcsin x$, maka $\sin\theta=x$ dan $\cos\theta=\sqrt{1-x^2}$ karena kosinus positif untuk $-1<x<1$ pada cabang itu. Ambil hasil bagi untuk mendapatkan rumus. Pada $x=\pm1$, $\cos\theta=0$, sehingga tangen tidak sah.

Fungsi yang dicari adalah komposisi naik ketat dari arcsin pada $(-1,1)$ ke $(-\pi/2,\pi/2)$ lalu tangen ke seluruh real, sehingga bijektif. Invers untuk y real dapat diperoleh dengan $\sin(\arctan y)=y/\sqrt{1+y^2}$. Domain invers seluruh real, citranya $(-1,1)$.

**T4.** Rumus penjumlahan memberi

```math
F(h)=\cos a\frac{\sin h}{h}
+\sin a\frac{\cos h-1}{h}.
```

Kurangi $\cos a$, ambil nilai mutlak dan gunakan ketaksamaan segitiga serta estimasi sebelumnya.

```math
|F(h)-\cos a|
\le|\cos a|\frac{h^2}{2}
+|\sin a|\frac{|h|}{2}.
```

Ini batas eksplisit, tanpa turunan. Batas menjadi sangat kecil saat h kecil. Pembuktian formal bahwa ini mendefinisikan turunan sinus melalui limit, dan pengembangan kalkulus diferensial, merupakan materi berikutnya, bukan klaim telah selesai di sini.

## 10. Penilaian, kredit, dan batas cakupan

Berikan satu poin per unsur: struktur matematika tepat, domain/tanda tepat, perhitungan tepat, alasan yang sah. Untuk soal identitas dan pembuktian, pernyataan jawaban tanpa derivasi tidak mendapat nilai penuh. Ambang penguasaan adalah 77 dari 96 dan minimal 17 dari 24 pada setiap bagian. Empat tantangan tidak masuk nilai utama.

Jika A belum lulus, ulangi PC 8.1 A dan buat ulang gambar rotasi. Jika B belum lulus, turunkan setiap identitas dari rumus penjumlahan, bukan hanya menghafal. Jika C belum lulus, tulis domain dan interval cabang sebelum menghitung. Jika D belum lulus, gunakan batas aljabar dan sebutkan syarat sebelum menyebut pendekatan.

R1 Serge Lang, *Basic Mathematics*, §§11.1–11.6 hlm.249–280 (PDF265–296) telah dibaca kembali, termasuk keluarga nilai eksak, penjumlahan/selisih, pangkat ganda dan setengah beserta tanda, rumus produk-jumlah dan rotasi. R7 Courant–Robbins, *What Is Mathematics?*, VI §§1,3 hlm.273–289,303–310, telah diaudit pada pemetaan untuk invers, fungsi dan perilaku limit.

R4 Michael Spivak, *Calculus*, Ch5 hlm.90–114 (PDF109–133) telah dibaca kembali seluruhnya. Contoh osilasi, kuantifier pendekatan, ketaksamaan apit (Problem 13), penggantian skala (14), hasil bagi trig bersyarat (15), faktor terbatas (21) dan poligon terinskripsi (40) menjadi bahan persiapan. Bab sumber itu mengembangkan definisi dan teori limit secara lengkap; di PC kita mengambil estimasi aljabar dan geometri yang diperlukan, dengan pemisahan jelas dari bukti umum kalkulus. Pembuktian geometri sektor–segitiga dan batas kuantitatif di bagian ini diturunkan dari fondasi Basic Math/PC7, dan bukan reproduksi soal atau teks sumber.

Semua contoh, soal latihan, evaluasi, dan pembahasan dibuat orisinal.

[Kembali ke peta Precalculus](README.md).
