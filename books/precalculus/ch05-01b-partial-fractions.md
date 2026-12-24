# Bab PC 5.1 B — Pecahan parsial: mengurai fungsi rasional

> **Pertanyaan utama:** jika beberapa pecahan sederhana dapat digabungkan, bagaimana kita mengetahui bahwa pecahan yang panjang dapat diuraikan kembali, dan apakah hasil penguraiannya unik?

Basic Math telah mengajarkan penyebut bersama, pembatalan faktor, dan pembagian polinomial. PC 4 memperkuat pembagian polinomial serta teorema faktor. Kini kita membalik proses penjumlahan pecahan secara sistematis.

**Pecahan parsial** kelak berguna dalam teknik integrasi. Dalam bab ini kita hanya menggunakan aljabar dan identitas fungsi; tidak ada operasi integral.

Kata *partial* berasal dari Latin *partialis*, berkaitan dengan bagian, dan pecahan (*fraction*) dengan Latin *frangere*, memecah. Pecahan parsial adalah bentuk yang menguraikan satu fungsi rasional menjadi penjumlahan bagian-bagian yang lebih sederhana.

## 1. Kapan sebuah pecahan siap diuraikan?

Fungsi rasional diberikan oleh rumus

```math
R(x)=\frac{P(x)}{D(x)},
\qquad D(x)\ne0,
```

dengan P dan D polinomial dan D bukan polinomial nol.

Bila derajat P lebih kecil daripada derajat D, kita menyebut bentuk itu pecahan **sejati** (*proper rational fraction*). Polinomial pembilang nol juga dianggap memenuhi syarat sisa yang sah. Bila derajat P lebih besar atau sama dengan D, kita terlebih dahulu membagi.

Sebagai contoh,

```math
\frac{x^3+2x+1}{x^2-4}
=x+\frac{6x+1}{x^2-4}.
```

Verifikasi dengan mengalikan kembali $x(x^2-4)+(6x+1)=x^3+2x+1$. Domain tetap $\mathbb R\setminus\{-2,2\}$.

Penguraian menjadi pecahan parsial diterapkan pada sisa pecahan, bukan pada bagian polinomial $x$.

### 1.1 Penyebut harus diketahui faktornya

Penguraian yang kita pelajari memasukkan faktor-faktor penyebut. Di bilangan real, kita menggunakan faktor linear dan faktor kuadrat tanpa akar real. Namun, dalam bab ini kita **memulai dari faktorisasi yang diberikan atau dibuktikan**.

Kita belum akan menggunakan klaim bahwa setiap polinomial real dapat selalu difaktorkan penuh menjadi linear dan kuadrat tanpa membuktikan teorema yang mendasarinya. Jika faktorisasi belum ditemukan, penguraian terminal belum siap dikerjakan.

Untuk penyebut $(x-2)(x+3)$, ada dua faktor linear berbeda. Untuk $(x-2)^2(x+3)$, ada satu faktor linear berulang. Untuk $x^2+4$, diskriminannya negatif, sehingga ia tidak mempunyai akar real; faktor kuadrat tersebut tidak dapat difaktorkan menjadi dua faktor linear real.

Sumber konsep: R3 Thompson–Gardner, *Calculus Made Easy* (1998), Bab XIII hlm. 139–147. Referensi ini mengambil pecahan parsial untuk persiapan turunan dan integral; kita memisahkan aljabar dari aturan kalkulus.

## 2. Dua faktor linear berbeda

Tentukan penguraian

```math
\frac{5x+4}{(x-1)(x+2)}.
```

Karena penyebut memiliki dua faktor linear berbeda, kita mencari dua konstanta A dan B sehingga

```math
\frac{5x+4}{(x-1)(x+2)}
=\frac A{x-1}+\frac B{x+2}.
```

Tanda plus tidak menjamin kedua konstanta positif. Jika salah satu bernilai negatif, penjumlahan dengan nilai negatif menghasilkan pengurangan.

**Langkah 1. Tentukan domain persamaan rasional.** Masukan $x=1$ dan $x=-2$ tidak diterima pada kedua ruas.

**Langkah 2. Ubah menjadi identitas polinomial.** Pada setiap masukan sah, kalikan dengan penyebut bersama.

```math
5x+4=A(x+2)+B(x-1).
```

Ini adalah persamaan antara polinomial. Kita mencari konstanta yang membuatnya benar **untuk semua** real, bukan hanya masukan yang berada pada domain pecahan.

Mengapa kita boleh menggunakan $x=1$ setelah sebelumnya melarangnya? Karena yang sekarang kita evaluasi ialah polinomial, bukan pecahan. Jika dua polinomial sama pada seluruh domain pecahan (tak berhingga titik), selisihnya adalah polinomial dengan tak berhingga akar. Dari teorema batas jumlah akar di PC 4, selisih itu harus polinomial nol, sehingga identitas polinomial berlaku pada seluruh real.

**Langkah 3. Pilih masukan yang menghilangkan satu suku.**

Untuk $x=1$,

```math
9=3A,\qquad A=3.
```

Untuk $x=-2$,

```math
-6=-3B,\qquad B=2.
```

**Langkah 4. Verifikasi identitas penuh.**

```math
3(x+2)+2(x-1)=5x+4.
```

Jadi hasil penguraian

```math
\frac{5x+4}{(x-1)(x+2)}
=\frac3{x-1}+\frac2{x+2},
\qquad x\ne1,-2.
```

### 2.1 Dua metode penyelesaian koefisien

Metode tadi sering dinamakan *cover-up*: dalam bentuk polinomial kita menghilangkan suku-suku yang tidak sedang dicari dengan memilih masukan khusus.

Metode lain ialah menyamakan koefisien tiap pangkat.

Dari

```math
5x+4=(A+B)x+(2A-B),
```

identitas polinomial memerlukan

```math
A+B=5,\qquad 2A-B=4.
```

Selesaikan sistem tersebut: A=3 dan B=2.

Metode ini juga bisa digunakan ketika substitusi akar tidak menghilangkan cukup banyak suku, misalnya pada faktor kuadrat tanpa akar real.

### 2.2 Tiga faktor linear berbeda

Tentukan penguraian

```math
\frac{x^2+8x-5}{(x+1)(x-2)(x+3)}.
```

Tetapkan

```math
\frac A{x+1}+\frac B{x-2}+\frac C{x+3}.
```

Kalikan dengan penyebut bersama untuk memperoleh identitas polinomial:

```math
x^2+8x-5=A(x-2)(x+3)
+B(x+1)(x+3)+C(x+1)(x-2).
```

Evaluasi di $-1$ memberikan $-12=A(-3)(2)$, maka A=2.

Evaluasi di 2 memberikan $15=B(3)(5)$, maka B=1.

Evaluasi di $-3$ memberikan $-20=C(-2)(-5)$, maka C=$-2$.

Verifikasi dengan mengembangkan pembilang hasil gabungan:

```math
2(x-2)(x+3)+(x+1)(x+3)-2(x+1)(x-2)
=x^2+8x-5.
```

Hasilnya

```math
\frac2{x+1}+\frac1{x-2}-\frac2{x+3},
```

pada seluruh real kecuali $-1,2,-3$.

Jika faktor linear berkoefisien selain 1, misalnya $2x+3$, gunakan akar faktor tersebut $-3/2$ pada persamaan polinomial. Tidak perlu mengubah semua faktor menjadi monik, asalkan bentuk yang digunakan konsisten.

## 3. Faktor linear berulang

Sekarang penyebut memiliki faktor $(x-2)^2$.

```math
\frac{2x^2-5x+8}{(x-2)^2(x+1)}.
```

Kita tidak boleh memasukkan hanya satu pecahan dengan penyebut $(x-2)^2$. Kita harus memberi ruang untuk **semua pangkat** faktor berulang sampai pangkat terbesar.

Bentuk kandidat adalah

```math
\frac A{x-2}+\frac B{(x-2)^2}+\frac C{x+1}.
```

Mengapa numerator untuk $(x-2)^2$ dipilih konstan, bukan linear? Karena setiap bentuk linear di atas kuadrat faktor dapat dipecah menjadi kedua pangkat tersebut.

Misalnya,

```math
\frac{u x+v}{(x-2)^2}
=\frac u{x-2}+\frac{2u+v}{(x-2)^2}.
```

Jika kita sekaligus menaruh numerator linear pada kuadrat dan menaruh pecahan/pangkat pertama, bentuk kandidat menjadi berlebih. Koefisiennya tidak unik. Menggunakan hanya konstanta pada tiap pangkat faktor linear menghilangkan ambiguitas itu.

### 3.1 Perhitungan contoh

Kalikan bentuk kandidat dengan $(x-2)^2(x+1)$.

```math
2x^2-5x+8
=A(x-2)(x+1)+B(x+1)+C(x-2)^2.
```

Pada $x=2$, persamaan menjadi $6=3B$, sehingga B=2.

Pada $x=-1$, persamaan menjadi $15=9C$, sehingga C=5/3.

Untuk mendapatkan A, kita bisa memilih $x=0$ pada identitas yang sama.

```math
8=-2A+2+4\left(\frac53\right).
```

Maka $-2A=-2/3$, sehingga A=1/3.

Verifikasi jumlah koefisien $x^2$: $A+C=1/3+5/3=2$. Koefisien x: $-A+B-4C=-1/3+2-20/3=-5$. Konstanta: $-2A+B+4C=-2/3+2+20/3=8$.

Hasil akhir

```math
\frac{2x^2-5x+8}{(x-2)^2(x+1)}
=\frac{1}{3(x-2)}+\frac2{(x-2)^2}
+\frac{5}{3(x+1)},
```

dengan $x\ne2,-1$.

### 3.2 Bila seluruh penyebut adalah satu faktor berpangkat

Untuk

```math
\frac{3x^2-4x+5}{(x+2)^4},
```

kita bisa menggunakan pergantian variabel $u=x+2$, sehingga $x=u-2$.

Pembilang menjadi

```math
3(u-2)^2-4(u-2)+5=3u^2-16u+25.
```

Bagi setiap suku dengan $u^4$:

```math
\frac3{u^2}-\frac{16}{u^3}+\frac{25}{u^4}.
```

Kembalikan $u=x+2$.

```math
\frac3{(x+2)^2}-\frac{16}{(x+2)^3}
+\frac{25}{(x+2)^4}.
```

Koefisien pecahan dengan pangkat satu ternyata nol; tidak ada keharusan setiap pangkat benar-benar muncul dalam hasil.

Domain tetap $x\ne-2$. Substitusi u bukan izin memasukkan u=0 ke penyebut.

## 4. Faktor kuadrat tanpa akar real

Pertimbangkan

```math
\frac{4x^2+2x+7}{(x-1)(x^2+4)}.
```

Faktor kuadrat $x^2+4$ tidak dapat diuraikan menjadi faktor linear real. Untuk sebuah pecahan sejati dengan penyebut kuadrat, numerator boleh berbentuk konstanta ditambah suku linear.

Maka kita cari

```math
\frac A{x-1}+\frac{Bx+C}{x^2+4}.
```

Huruf A,B,C adalah konstanta, bukan fungsi baru dari x.

Kalikan dengan penyebut bersama:

```math
4x^2+2x+7=A(x^2+4)+(Bx+C)(x-1).
```

Pada $x=1$, diperoleh $13=5A$, sehingga $A=13/5$.

Sekarang samakan koefisien. Koefisien $x^2$ adalah $A+B=4$, sehingga $B=7/5$.

Koefisien x adalah $C-B=2$, sehingga $C=17/5$.

Periksa konstanta: $4A-C=52/5-17/5=35/5=7$.

Jadi hasil penguraiannya

```math
\frac{13}{5(x-1)}+
\frac{7x+17}{5(x^2+4)}.
```

Domain real melarang hanya $x=1$, karena $x^2+4$ tidak pernah nol.

### 4.1 Dua faktor kuadrat berbeda

Tentukan penguraian

```math
\frac{3x^3+4x^2+2x-7}{(x^2+1)(x^2+3)}.
```

Bentuk kandidat ialah

```math
\frac{Ax+B}{x^2+1}+\frac{Cx+E}{x^2+3}.
```

Kita menggunakan E untuk konstanta terakhir agar huruf D tetap dapat dipakai menyebut penyebut.

Kalikan dan kembangkan:

```math
\begin{aligned}
3x^3+4x^2+2x-7
&=(Ax+B)(x^2+3)\\
&\quad +(Cx+E)(x^2+1)\\
&=(A+C)x^3+(B+E)x^2\\
&\quad +(3A+C)x+3B+E.
\end{aligned}
```

Maka sistem koefisien adalah

```math
A+C=3,\qquad 3A+C=2,
```

```math
B+E=4,\qquad 3B+E=-7.
```

Kurangkan persamaan pertama dari kedua: $2A=-1$, $A=-1/2$, sehingga $C=7/2$.

Untuk pasangan lainnya, $2B=-11$, $B=-11/2$ dan $E=19/2$.

Hasilnya

```math
\frac{-x-11}{2(x^2+1)}+\frac{7x+19}{2(x^2+3)}.
```

Kedua penyebut positif pada seluruh real, sehingga domain seluruh real.

## 5. Faktor kuadrat berulang

Jika faktor kuadrat $Q(x)$ muncul berpangkat m, bentuk kandidat harus menyediakan numerator berderajat kurang dari 2 di setiap pangkat $Q,Q^2,\ldots,Q^m$.

Untuk menyelesaikan secara sistematis, kita dapat memperlakukan faktor kuadrat itu sebagai unit pembagian. Ini adalah versi pencatatan pangkat, mirip teknik satu faktor linear.

Contoh:

```math
\frac{2x^3+3x^2+5x+7}{(x^2+2)^2}.
```

Pembilang dapat dibagi dengan $x^2+2$. Hasil bagi adalah $2x+3$, karena

```math
(2x+3)(x^2+2)=2x^3+3x^2+4x+6.
```

Kurangkan hasil kali tersebut dari pembilang: sisanya $x+1$.

Maka

```math
\frac{2x^3+3x^2+5x+7}{(x^2+2)^2}
=\frac{2x+3}{x^2+2}
+\frac{x+1}{(x^2+2)^2}.
```

Kedua numerator berderajat kurang dari 2, sesuai syarat.

### 5.1 Campuran faktor linear dan kuadrat berulang

Pertimbangkan

```math
\frac{3x^4+3x^3+14x^2+8x+15}{(x+1)(x^2+2)^2}.
```

Bentuk yang cukup adalah

```math
\frac A{x+1}+\frac{Bx+C}{x^2+2}
+\frac{Ex+F}{(x^2+2)^2}.
```

Kalikan seluruh identitas dengan penyebut. Pada $x=-1$, pembilang bernilai $3-3+14-8+15=21$, dan $(x^2+2)^2=9$, maka A=7/3.

Kurangkan suku $A(x^2+2)^2$ dari pembilang awal.

Untuk mempersingkat, kalikan hasil selisih dengan 3 dan faktorkan $(x+1)$:

```math
\begin{aligned}
3P(x)-7(x^2+2)^2
&=2x^4+9x^3+14x^2+24x+17\\
&=(x+1)(2x^3+7x^2+7x+17).
\end{aligned}
```

Jadi

```math
3\left[(Bx+C)(x^2+2)+Ex+F\right]
=2x^3+7x^2+7x+17.
```

Samakan koefisien: $B=2/3$, $C=7/3$, $6B+3E=7$ sehingga E=1, dan $6C+3F=17$ sehingga F=1.

Hasil akhir adalah

```math
\frac7{3(x+1)}+
\frac{2x+7}{3(x^2+2)}+
\frac{x+1}{(x^2+2)^2}.
```

Syarat domain $x\ne-1$. Verifikasi dengan mengalikan kembali penyebut bersama atau memeriksa setiap koefisien identitas polinomial.

R3 hlm. 145 memberi contoh dengan faktor kuadrat berpangkat. Beberapa faktor kuadrat dapat sengaja dikelompokkan meskipun masih bisa difaktorkan real. Penguraian kelompok seperti itu dapat sah sebagai identitas, tetapi untuk bentuk akhir baku kita menggunakan faktor yang tak dapat direduksi dalam sistem bilangan yang dipilih.

## 6. Mengapa bentuk penguraian cukup dan unik?

Contoh perhitungan menunjukkan cara memperoleh koefisien. Tetapi pertanyaan utama kita masih tersisa: jika penyebut diketahui sudah terfaktor, mengapa bentuk kandidat dapat dipakai dan tidak menimbulkan banyak jawaban yang berbeda?

Kita akan membuktikan hal tersebut untuk penyebut yang merupakan hasil kali pangkat faktor-faktor polinomial real yang berbeda dan tak dapat direduksi. Faktor berbeda maksudnya bukan faktor yang hanya berbeda dengan kelipatan konstanta taknol. Kita dapat menormalkannya menjadi koefisien terdepan satu.

### 6.1 Persiapan: faktor koprima

Dua polinomial disebut *koprima* (relatif prima) bila faktor persekutuan terbesar keduanya merupakan konstanta taknol.

Kita pernah menggunakan algoritma Euclid untuk bilangan bulat. Pada polinomial, algoritmanya bekerja dengan pembagian yang menyisakan polinomial berderajat lebih kecil.

Misalnya, $A=x-1$ dan $B=x^2+3$. Bagi B dengan A.

```math
B=(x+1)A+4.
```

Sisa 4 merupakan konstanta taknol. Atur kembali:

```math
1=\frac14B-\frac{x+1}{4}A.
```

Bentuk $UA+VB=1$ merupakan **identitas Bézout** untuk dua polinomial koprima. Namanya merujuk pada Bézout; yang penting adalah bagaimana hubungan ini diperoleh.

Secara umum, ulangi pembagian dari dua polinomial. Derajat sisa yang taknol selalu menurun, sehingga proses berhenti. Sisa terakhir taknol adalah FPB polinomial, hingga faktor skalar. Jika koprima, ia konstanta taknol dan dapat dinormalkan menjadi 1.

Pada setiap tahap, sisa adalah selisih suatu polinomial dengan hasil kali pembagi dan hasil bagi. Karena itu substitusi balik menyatakan sisa terakhir sebagai kombinasi dari A dan B. Ini membuktikan adanya $U,V$ yang memenuhi $UA+VB=1$.

### 6.2 Memisahkan dua penyebut koprima

Andaikan $D=AB$ dan kedua faktor koprima. Untuk pecahan sejati $P/(AB)$, identitas Bézout di atas memberi

```math
\frac{P}{AB}
=\frac{P(UA+VB)}{AB}
=\frac{PU}{B}+\frac{PV}{A}.
```

Numerator PU atau PV mungkin terlalu besar derajatnya. Bagi masing-masing dengan penyebut yang sesuai sehingga kita memperoleh bagian polinomial dan dua pecahan sejati.

Gabungan bagian polinomial harus nol. Alasannya, pecahan asal sejati dan jumlah dua pecahan sejati juga sejati setelah penyebut bersama AB: derajat tiap numerator hasil gabungan lebih rendah daripada derajat AB.

Jika bagian polinomial tidak nol, mengalikan dengan AB akan memberi suku berderajat setidaknya derajat AB yang tidak dapat dibatalkan oleh numerator sejati. Itu bertentangan dengan asal yang sejati.

Maka ada dekomposisi menjadi dua pecahan sejati dengan penyebut A dan B.

Jika D memiliki lebih dari dua faktor pangkat yang saling koprima, pisahkan satu faktor pangkat dan hasil kali sisanya. Ulangi argumen untuk bagian sisanya. Proses berhenti karena jumlah kelompok faktor berkurang.

### 6.3 Mengurai satu faktor pangkat

Ambil satu kelompok pecahan $N/F^m$ dengan $\deg N<m\deg F$.

Bagi N oleh F:

```math
N=FN_1+R_0,\qquad \deg R_0<\deg F
```

(dengan sisa nol diperbolehkan).

Maka

```math
\frac N{F^m}=\frac{N_1}{F^{m-1}}+\frac{R_0}{F^m}.
```

Ulangi pembagian terhadap $N_1$, lalu hasil berikutnya. Karena derajat awal lebih rendah daripada $m\deg F$, setelah m tahap tidak ada bagian polinomial tersisa.

Kita memperoleh pecahan dengan penyebut $F,F^2,\ldots,F^m$ dan setiap numerator berderajat kurang dari derajat F.

Jika F linear, numerator harus konstan. Jika F kuadrat, numerator boleh linear. Ini menjelaskan bentuk kandidat yang kita gunakan dalam seluruh contoh.

### 6.4 Keunikan

Andaikan dua penguraian berbeda memakai daftar faktor yang sama dan syarat derajat numerator yang sama. Kurangkan kedua penguraian sehingga jumlah pecahan sejati sama dengan nol.

Kelompokkan pecahan menurut faktor pangkat, sehingga bentuknya

```math
\frac{N_1}{F_1^{m_1}}+\cdots+
\frac{N_k}{F_k^{m_k}}=0
```

dengan $\deg N_i<\deg(F_i^{m_i})$ atau $N_i=0$.

Kalikan dengan seluruh penyebut. Untuk satu indeks i, semua suku kecuali suku i mengandung faktor $F_i^{m_i}$. Maka $F_i^{m_i}$ membagi

```math
N_i\prod_{j\ne i}F_j^{m_j}.
```

Karena faktor pangkat tersebut koprima dengan hasil kali faktor lain, identitas Bézout menunjukkan ia harus membagi $N_i$ sendiri.

Namun derajat numerator lebih kecil daripada derajat pembagi. Satu-satunya kemungkinan adalah $N_i=0$. Ini berlaku untuk setiap i.

Untuk setiap kelompok, pembagian berulang dengan faktor F memiliki hasil bagi dan sisa yang unik (teorema pembagian polinomial dari PC 4). Maka setiap numerator pangkat juga unik.

Jadi penguraian terminal dengan faktor terpilih dan syarat derajat tersebut ada dan unik. Kita tidak memakai pengujian pada satu masukan sebagai bukti identitas.

## 7. Kesalahan yang sering terjadi

1. **Tidak membagi polinomial terlebih dahulu:** jika pembilang tidak lebih rendah derajatnya, bagian polinomial perlu dikeluarkan. Kandidat pecahan sejati saja tidak mencakupnya.
2. **Menghilangkan pangkat faktor berulang:** harus memberi tempat untuk semua pangkat sampai yang tertinggi, meskipun beberapa koefisien akhir bisa nol.
3. **Menggunakan konstanta untuk semua faktor:** pada faktor kuadrat tanpa akar real, numerator dapat berbentuk $Ax+B$.
4. **Mengevaluasi pecahan pada titik terlarang:** substitusi akar faktor dilakukan pada identitas polinomial yang telah diperoleh, bukan bentuk pecahan.
5. **Menganggap cek satu titik membuktikan kesamaan:** cek satu titik membantu mendeteksi beberapa kesalahan, tetapi bukti identitas memerlukan koefisien yang sama atau pembuktian polinomial identik.
6. **Menghapus domain ketika faktor dibatalkan:** jika kita menguraikan rumus yang memiliki lubang, hasil penguraian mewakili fungsi asli hanya pada domain aslinya.

Kredit: R3 Bab XIII, hlm. 139–147 mencakup gagasan penguraian, tiga bentuk utama, faktor pangkat, metode koefisien, substitusi pergeseran dan latihan. Pembuktian keberadaan dan keunikan di atas menggunakan algoritma Euclid polinomial dan teorema pembagian PC 4 sebagai pendalaman orisinal.

## 8. Latihan bertahap

### A. Faktor linear dan pembagian

1. Nyatakan apakah $(x+2)/(x^2-9)$ merupakan pecahan sejati.
2. Nyatakan apakah $(x^3+1)/(x^2+4)$ merupakan pecahan sejati. Jika tidak, pisahkan bagian polinomial.
3. Uraikan $(5x+1)/[(x-2)(x+3)]$ menjadi pecahan parsial.
4. Uraikan $(x+5)/[(x+1)(x-4)]$.
5. Uraikan $(7x-2)/[(2x-1)(x+4)]$.
6. Uraikan $(x+8)/[(x-3)(x+2)]$, lalu periksa identitas pembilang.
7. Uraikan $(2x^2+9x-5)/[(x-1)(x+2)(x+3)]$.
8. Uraikan $(4x^2-x-10)/[(x+1)(x-2)(x-5)]$.
9. Uraikan $x^3/(x^2-25)$ dengan melakukan pembagian terlebih dahulu.
10. Uraikan $(x^2+2)/(x^2-1)$ menjadi bagian polinomial dan pecahan parsial.

### B. Faktor berulang

11. Tuliskan bentuk kandidat untuk $P(x)/[(x-2)^3(x+4)]$ jika pecahan sejati.
12. Uraikan $(4x+1)/(x-3)^2$.
13. Uraikan $(2x^2+5x+8)/(x+1)^3$ menggunakan substitusi pergeseran.
14. Uraikan $(x^2-2x+5)/[(x-1)^2(x+2)]$.
15. Uraikan $(3x^2+2x+1)/[(x+2)^2(x-1)]$.
16. Uraikan $1/[x^2(x+1)]$.
17. Uraikan $(x^2+4)/[x(x-2)^2]$.
18. Jelaskan mengapa $(Ax+B)/(x+1)^2+C/(x+1)$ mempunyai bentuk parameter berlebih.
19. Uraikan $(9x^2-1)/(3x+2)^4$ dengan mengganti variabel $u=3x+2$.
20. Tentukan domain dari $(x^2-9)/[(x-3)^2(x+3)]$ sebelum menguraikannya. Bandingkan dengan domain bentuk sederhana.

### C. Faktor kuadrat

21. Uraikan $(x^2+3x+5)/[(x+2)(x^2+1)]$.
22. Uraikan $(4x^2-2x+6)/[(x-1)(x^2+3)]$.
23. Uraikan $(2x^3+x^2+3x+4)/[(x^2+1)(x^2+2)]$.
24. Uraikan $(x^3+4x^2-2x+5)/[(x^2+2)(x^2+5)]$.
25. Uraikan $(2x^3+5x^2+x+7)/(x^2+2)^2$ melalui pembagian.
26. Uraikan $(x^3+3x^2+7x+8)/(x^2+4)^2$.
27. Bentuk kandidat untuk $P(x)/[(x-1)^2(x^2+1)^3]$ yang sejati harus mempunyai berapa konstanta bebas? Tulis lengkap.
28. Uraikan $(x^4+2x^3+5x^2+4x+7)/[(x+1)(x^2+1)^2]$.
29. Jelaskan mengapa $2x^2-8$ bukan faktor irreducibel real, sedangkan $2x^2+8$ merupakan faktor kuadrat tanpa akar real.
30. Jika dua faktor kuadrat memiliki akar real yang sama, apa yang harus diperiksa sebelum menerapkan pemisahan dua faktor koprima?

### D. Bukti dan domain

31. Untuk $A=x+2$, $B=x^2+1$, cari identitas $UA+VB=1$ dengan pembagian B oleh A.
32. Gunakan identitas nomor 31 untuk menunjukkan bahwa $1/(AB)$ dapat dipisah menjadi dua pecahan sejati.
33. Buktikan bahwa jika sebuah identitas polinomial benar untuk semua $x\ne a$, maka ia juga benar pada a.
34. Jelaskan mengapa pembilang polinomial yang berderajat lebih kecil daripada pembagi dan habis dibagi pembagi harus nol.
35. Tunjukkan bahwa $1/(x^2-4)$ dan $\frac14[(x-2)^{-1}-(x+2)^{-1}]$ sama pada domain asli; verifikasi dengan identitas pembilang.
36. Beri dua pecahan dengan rumus yang dapat disederhanakan sama, tetapi domain asli berbeda. Jelaskan alasannya.
37. Apakah pengujian dua rumus rasional pada satu masukan yang sah cukup membuktikan kesamaan fungsi? Beri penyangkal.
38. Untuk pecahan sejati dengan penyebut $(x-1)^2$, buktikan koefisien A,B pada bentuk $A/(x-1)+B/(x-1)^2$ unik.
39. Untuk pecahan sejati dengan penyebut $(x-1)(x+2)$, buktikan koefisien penguraian unik menggunakan dua evaluasi identitas polinomial.
40. Jelaskan mengapa untuk bentuk penguraian terminal, sebuah faktor kuadrat berulang m kali memiliki tepat 2m konstanta bebas pada numerator-numerator yang terkait.

## 9. Evaluasi penguasaan

1. Uraikan $(x^3+3x+2)/(x^2-4)$ menjadi bagian polinomial dan pecahan parsial.
2. Uraikan $(6x+1)/[(x-1)(x+4)]$ dan tentukan domain.
3. Uraikan $(2x^2+3x-7)/[(x-2)(x+1)(x+3)]$.
4. Uraikan $(3x^2-4x+7)/[(x-1)^2(x+2)]$.
5. Uraikan $(5x^2+3x+2)/(x+3)^3$ melalui substitusi pergeseran.
6. Uraikan $(2x^2-5x+6)/[(x+1)(x^2+1)]$.
7. Uraikan $(x^3+2x^2+5x+7)/[(x^2+1)(x^2+3)]$.
8. Uraikan $(4x^3+3x^2+x+8)/(x^2+2)^2$.
9. Uraikan $(x^2-4)/[(x-2)^2(x+2)]$ dan jelaskan mengapa domain asli harus tetap diperhatikan.
10. Buktikan keunikan penguraian pecahan sejati yang penyebutnya $(x-a)(x-b)$, dengan $a\ne b$. Jelaskan mengapa substitusi $a,b$ sah pada identitas polinomial, bukan pada pecahan asal.

## 10. Pembahasan latihan

### A. Faktor linear dan pembagian

1. Sejati, karena derajat pembilang 1 lebih rendah dari derajat penyebut 2.
2. Tidak sejati. Bagi $x^3+1=x(x^2+4)+(-4x+1)$, sehingga hasil $x+(-4x+1)/(x^2+4)$.
3. Di $x=2$, pembilang 11 dan faktor tersisa 5, sehingga A=11/5. Di $x=-3$, pembilang $-14$ dan faktor tersisa $-5$, sehingga B=14/5. Hasil $11/[5(x-2)]+14/[5(x+3)]$.
4. Di $x=-1$ didapat $4=-5A$, jadi A=$-4/5$. Di $x=4$ didapat $9=5B$, jadi B=$9/5$. Hasil $-4/[5(x+1)]+9/[5(x-4)]$.
5. Akar pertama $1/2$ memberikan $3/2=A(9/2)$, sehingga A=$1/3$. Pada $x=-4$, $-30=B(-9)$, sehingga B=$10/3$. Hasil $1/[3(2x-1)]+10/[3(x+4)]$.
6. Di $x=3$, A=$11/5$; pada $x=-2$, B=$-6/5$. Pembilang setelah digabung $(11/5)(x+2)-(6/5)(x-3)=x+8$, sesuai.
7. Untuk faktor $x-1$, A=$6/(3\cdot4)=1/2$. Untuk $x+2$, B=$-15/[(-3)(1)]=5$. Untuk $x+3$, C=$-14/[(-4)(-1)]=-7/2$. Hasil $1/[2(x-1)]+5/(x+2)-7/[2(x+3)]$.
8. Untuk $x+1$, A=$-5/[(-3)(-6)]=-5/18$. Untuk $x-2$, B=$4/(3\cdot(-3))=-4/9$. Untuk $x-5$, C=$85/(6\cdot3)=85/18$. Hasil $-5/[18(x+1)]-4/[9(x-2)]+85/[18(x-5)]$.
9. $x^3=x(x^2-25)+25x$. Pecahan sejatinya $25x/[(x-5)(x+5)]$ memberi A=B=$25/2$. Hasil $x+25/[2(x-5)]+25/[2(x+5)]$.
10. Bagi: $x^2+2=(x^2-1)+3$. Uraikan $3/(x^2-1)$ sehingga hasil $1+3/[2(x-1)]-3/[2(x+1)]$.

### B. Faktor berulang

11. $A/(x-2)+B/(x-2)^2+C/(x-2)^3+E/(x+4)$.
12. Gunakan $u=x-3$, sehingga numerator $4u+13$. Hasil $4/(x-3)+13/(x-3)^2$.
13. $u=x+1$ memberi numerator $2(u-1)^2+5(u-1)+8=2u^2+u+5$. Hasil $2/(x+1)+1/(x+1)^2+5/(x+1)^3$.
14. Tetapkan $A/(x-1)+B/(x-1)^2+C/(x+2)$. Evaluasi pada 1 memberi $4=3B$, sehingga B=$4/3$. Pada $-2$, $13=9C$, C=$13/9$. Dari koefisien kuadrat $A+C=1$, A=$-4/9$. Hasil $-4/[9(x-1)]+4/[3(x-1)^2]+13/[9(x+2)]$.
15. Kandidat $A/(x+2)+B/(x+2)^2+C/(x-1)$. Pada $-2$, $9=-3B$, B=$-3$. Pada 1, $6=9C$, C=$2/3$. Koefisien kuadrat $A+C=3$, A=$7/3$. Hasil $7/[3(x+2)]-3/(x+2)^2+2/[3(x-1)]$.
16. Ambil $A/x+B/x^2+C/(x+1)$. Pada 0, B=1; pada $-1$, C=1; koefisien kuadrat memberi A=$-1$. Hasil $-1/x+1/x^2+1/(x+1)$.
17. Kandidat $A/x+B/(x-2)+C/(x-2)^2$. Pada 0, $4=4A$, A=1; pada 2, $8=2C$, C=4. Koefisien kuadrat $A+B=1$, B=0. Hasil $1/x+4/(x-2)^2$.
18. Karena $Ax+B=A(x+1)+(B-A)$, pecahan pertama sama dengan $A/(x+1)+(B-A)/(x+1)^2$. Setelah menambah $C/(x+1)$ hanya jumlah A+C yang menentukan koefisien pangkat satu. Parameter terpisah itu tidak unik.
19. Dengan $u=3x+2$, maka $9x^2=(u-2)^2$, sehingga numerator $u^2-4u+3$. Hasil $1/(3x+2)^2-4/(3x+2)^3+3/(3x+2)^4$.
20. Domain asli melarang $x=3,-3$. Bentuk yang disederhanakan $1/(x-3)$ secara alami hanya melarang 3, namun ketika merepresentasikan fungsi asli, $-3$ tetap dikecualikan.

### C. Faktor kuadrat

21. Kandidat $A/(x+2)+(Bx+C)/(x^2+1)$. Pada $-2$, $3=5A$, A=$3/5$. Koefisien kuadrat $A+B=1$, B=$2/5$. Koefisien x $2B+C=3$, C=$11/5$. Hasil $3/[5(x+2)]+(2x+11)/[5(x^2+1)]$.
22. Pada $x=1$, A=$8/4=2$. Koefisien kuadrat B=2, koefisien x $C-B=-2$, C=0. Hasil $2/(x-1)+2x/(x^2+3)$.
23. Kandidat $(Ax+B)/(x^2+1)+(Cx+D)/(x^2+2)$. Sistem $A+C=2,\ 2A+C=3$ memberi A=1,C=1. Sistem $B+D=1,\ 2B+D=4$ memberi B=3,D=$-2$. Hasil $(x+3)/(x^2+1)+(x-2)/(x^2+2)$.
24. Kandidat $(Ax+B)/(x^2+2)+(Cx+D)/(x^2+5)$. Dari $A+C=1$, $5A+2C=-2$ diperoleh A=$-4/3$, C=$7/3$. Dari $B+D=4$, $5B+2D=5$ diperoleh B=$-1$, D=5. Hasil $(-4x-3)/[3(x^2+2)]+(7x+15)/[3(x^2+5)]$.
25. Pembagian numerator oleh $x^2+2$ memberi hasil bagi $2x+5$ dan sisa $-3x-3$. Hasil $(2x+5)/(x^2+2)+(-3x-3)/(x^2+2)^2$.
26. Hasil bagi $x+3$ dan sisa $3x-4$. Hasil $(x+3)/(x^2+4)+(3x-4)/(x^2+4)^2$.
27. Dua konstanta untuk kedua pangkat linear; enam konstanta untuk tiga pangkat faktor kuadrat. Total delapan. Bentuk $A/(x-1)+B/(x-1)^2+(Cx+D)/(x^2+1)+(Ex+F)/(x^2+1)^2+(Gx+H)/(x^2+1)^3$.
28. Tetapkan $A/(x+1)+(Bx+C)/(x^2+1)+(Ex+F)/(x^2+1)^2$. Pada $-1$, numerator $1-2+5-4+7=7$, sehingga A=$7/4$. Kurangkan $A(x^2+1)^2$ dan bagi dengan $x+1$: hasil $(-3x^3+11x^2-5x+21)/4$. Membagi numerator ini oleh $x^2+1$ menghasilkan $(-3x+11)/4$ dengan sisa $(-2x+10)/4$. Jadi $7/[4(x+1)]+(-3x+11)/[4(x^2+1)]+(-x+5)/[2(x^2+1)^2]$.
29. $2x^2-8=2(x-2)(x+2)$ dapat difaktorkan linear. $2x^2+8=2(x^2+4)>0$ pada setiap real, sehingga tidak mempunyai akar real; kuadrat tersebut tak dapat difaktorkan ke linear dalam real.
30. Periksa apakah keduanya benar-benar koprima. Akar real bersama menghasilkan faktor linear bersama. Gabungkan faktor yang berulang ke pangkat yang sesuai sebelum memisahkan kelompok koprima.

### D. Bukti dan domain

31. $x^2+1=(x-2)(x+2)+5$. Jadi $1=(1/5)B-(x-2)A/5$. Kita dapat memilih U=$-(x-2)/5$, V=$1/5$.
32. Dengan identitas itu, $1/(AB)=1/[5(x+2)]-(x-2)/[5(x^2+1)]$. Kedua pecahan sejati; domain melarang $x=-2$.
33. Selisih dua polinomial memiliki tak berhingga akar berbeda jika keduanya sama untuk setiap $x\ne a$. Polinomial taknol berderajat hingga mempunyai jumlah akar terbatas. Maka selisih identik nol, termasuk di a.
34. Jika pembilang tidak nol dan sama dengan pembagi kali suatu polinomial taknol, derajat hasil kali sekurangnya derajat pembagi. Ini bertentangan dengan syarat derajat yang lebih kecil; pembilang harus nol.
35. Gabungkan kedua pecahan:
     
```math
\frac14\left(\frac1{x-2}-\frac1{x+2}\right)
=\frac{(x+2)-(x-2)}{4(x-2)(x+2)}
=\frac1{x^2-4}.
```

Domain $\mathbb R\setminus\{-2,2\}$ tetap sama.
36. Contoh $(x^2-1)/(x-1)$ pada $\mathbb R\setminus\{1\}$ dan $x+1$ pada seluruh real. Keduanya bernilai sama untuk $x\ne1$ tetapi fungsi dengan domain alami berbeda.
37. Tidak. Fungsi $f(x)=1/(x^2+1)$ dan $g(x)=1/(2x^2+1)$ sama pada $x=0$ (keduanya 1), tetapi pada $x=1$ hasilnya $1/2$ dan $1/3$.
38. Kurangkan dua ekspansi. Setelah mengalikan dengan $(x-1)^2$, diperoleh $(A-A')(x-1)+(B-B')=0$ sebagai polinomial. Pada 1, B=B'. Suku yang tersisa memaksa A=A'. Jadi unik.
39. Kurangkan representasi dan kalikan dengan $(x-1)(x+2)$. Identitas $0=(A-A')(x+2)+(B-B')(x-1)$. Pada 1, $3(A-A')=0$; pada $-2$, $-3(B-B')=0$. Kedua koefisien sama.
40. Setiap pangkat memerlukan numerator polinomial berderajat paling tinggi satu, sehingga menyediakan dua konstanta. Ada m pangkat, total 2m parameter. Nilai sebagian parameter boleh nol; jumlah parameter bukan klaim semuanya taknol.

## 11. Pembahasan evaluasi

1. $x^3+3x+2=x(x^2-4)+(7x+2)$. Uraikan bagian sejati: pada 2, A=$16/4=4$; pada $-2$, B=$-12/(-4)=3$. Jadi $x+4/(x-2)+3/(x+2)$, dengan $x\ne\pm2$.
2. Pada 1, A=$7/5$; pada $-4$, B=$-23/(-5)=23/5$. Hasil $7/[5(x-1)]+23/[5(x+4)]$. Domain melarang 1 dan $-4$.
3. Pada 2, A=$7/(3\cdot5)=7/15$; pada $-1$, B=$-8/[(-3)(2)]=4/3$; pada $-3$, C=$2/[(-5)(-2)]=1/5$. Hasil $7/[15(x-2)]+4/[3(x+1)]+1/[5(x+3)]$.
4. Kandidat $A/(x-1)+B/(x-1)^2+C/(x+2)$. Pada 1, $6=3B$ memberi B=2. Pada $-2$, $27=9C$ memberi C=3. Koefisien kuadrat $A+C=3$, A=0. Hasil $2/(x-1)^2+3/(x+2)$.
5. Dengan $u=x+3$, pembilang $5(u-3)^2+3(u-3)+2=5u^2-27u+38$. Hasil $5/(x+3)-27/(x+3)^2+38/(x+3)^3$.
6. Pada $x=-1$, A=$13/2$. Koefisien $x^2$ memberi $A+B=2$, B=$-9/2$. Koefisien x memberi $B+C=-5$, C=$-1/2$. Hasil $13/[2(x+1)]+(-9x-1)/[2(x^2+1)]$.
7. Kandidat $(Ax+B)/(x^2+1)+(Cx+D)/(x^2+3)$. Sistem $A+C=1,3A+C=5$ memberi A=2,C=$-1$. Sistem $B+D=2,3B+D=7$ memberi B=$5/2$, D=$-1/2$. Hasil $(4x+5)/[2(x^2+1)]+(-2x-1)/[2(x^2+3)]$.
8. Bagi numerator dengan $x^2+2$: hasil bagi $4x+3$, sisa $-7x+2$. Hasil $(4x+3)/(x^2+2)+(-7x+2)/(x^2+2)^2$.
9. Faktorkan numerator $x^2-4=(x-2)(x+2)$. Hasil sederhana $1/(x-2)$. Namun domain asli melarang kedua $x=2,-2$. Titik $-2$ tidak dapat dipulihkan hanya karena faktor dibatalkan.
10. Jika dua representasi menghasilkan pecahan sama pada domain asli, kurangkan dan kalikan penyebut. Diperoleh identitas polinomial $(A-A')(x-b)+(B-B')(x-a)=0$. Pada a, tersisa $(A-A')(a-b)=0$, sehingga A=A'. Pada b, tersisa $(B-B')(b-a)=0$, sehingga B=B'. Evaluasi sah karena identitas polinomial berlaku di semua real, termasuk pole asal, setelah kesamaannya di domain tak berhingga dibuktikan. Ini membuktikan keunikan.

## 12. Kredit dan titik berhenti

Pastikan Anda mampu memilih bentuk kandidat dengan melihat faktor penyebut, menulis domain awal, dan mengubah masalah menjadi identitas polinomial sebelum memilih substitusi.

Sumber utama ialah R3 Thompson–Gardner, *Calculus Made Easy* (1998), Bab XIII hlm. 139–147 (PDF 146–154) yang telah dibaca utuh, termasuk pembagian pecahan tidak sejati, faktor linear berbeda, faktor kuadrat, faktor berpangkat, pergeseran variabel dan keluarga latihan. Bagian turunan fungsi invers hlm. 147–149 dipetakan ke Calculus I; teknik integral dari pecahan parsial ke Calculus II.

R2 Ellis–Burzynski, *Elementary Algebra*, §§8.2–8.10 hlm. 546–628 merupakan prasyarat operasi pecahan rasional; R4 Spivak, *Calculus* (2008), Ch3 latihan 7 hlm. 49–50 menjadi dasar teorema pembagian/faktor dan kesamaan polinomial. R7 Courant–Robbins, VI §1 menyediakan konteks fungsi rasional, bukan acuan penguraian penuh.

Seluruh contoh, penjelasan dan soal dibuat orisinal. Argumen Euclid–Bézout dan pembagian berulang membangun alasan matematis penguraian yang tidak diperoleh dari sekadar memakai contoh sumber.

[Kembali ke peta Precalculus](README.md).
