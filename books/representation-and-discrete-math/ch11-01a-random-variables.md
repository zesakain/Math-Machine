# Bab 11.1 A — Variabel acak dan distribusi diskret

## RDI11.01 — Variabel acak, kejadian dan indikator

Pada Bab 9, hasil lengkap percobaan adalah anggota ruang sampel. Tetapi kita sering tidak ingin mencatat seluruh hasil. Kita ingin mencatat satu besaran yang diturunkan dari hasil tersebut.

Dua panel biner memberikan hasil $00,01,10,11$. Misalkan X menghitung banyak panel bernilai 1:

```math
X(00)=0,\quad X(01)=X(10)=1,\quad X(11)=2.
```

X adalah fungsi dari ruang sampel ke himpunan bilangan real. Ia disebut **variabel acak** (*random variable*). Istilah variabel berasal dari Latin *variabilis*, dapat berubah; kata acak di sini menandai bahwa nilai fungsi bergantung pada hasil percobaan yang belum diketahui.

Fungsinya sendiri tetap. Yang belum diketahui adalah input $\omega$.

Secara formal, untuk ruang sampel diskret:

```math
X:\Omega\longrightarrow\mathbb R.
```

Notasi $P(X=x)$ merupakan singkatan untuk peluang kejadian $\{\omega:X(\omega)=x\}$. Begitu pula $P(X\leq x)$ adalah peluang bahwa hasil fungsi tidak melebihi x.

Jika empat hasil panel sama peluang, $P(X=1)=1/2$, walaupun ada tiga kemungkinan nilai X. Jangan menyamakan himpunan nilai X dengan ruang sampel asli.

**Indikator** kejadian A adalah variabel yang bernilai 1 apabila A benar dan 0 jika tidak:

```math
I_A(\omega)=
\begin{cases}1,&\omega\in A,\\0,&\omega\notin A.\end{cases}
```

Kata indikator berasal dari Latin *indicare*, menunjukkan. Kita dapat memakai indikator untuk mengubah pertanyaan logis menjadi penjumlahan.

Jika A berarti panel pertama menyala dan B berarti panel kedua menyala, X sama dengan $I_A+I_B$. Identitas ini berlaku pada setiap hasil, tanpa membutuhkan independensi.

Lebih lanjut, $I_{A^c}=1-I_A$ dan $I_{A\cap B}=I_AI_B$. Uji empat kemungkinan status A,B untuk membuktikan kedua identitas. Kita akan memakai fakta ini ketika menghitung rata-rata pada bagian selanjutnya.

## RDI11.02 — Distribusi gabungan, independensi dan transformasi

Dua variabel X,Y pada ruang sampel yang sama dapat dicatat bersamaan. Distribusi gabungannya menyatakan peluang setiap pasangan nilai.

Misalkan empat hasil berurutan $00,01,10,11$ mempunyai bobot $1/8,1/4,3/8,1/4$. X adalah nilai pertama, Y nilai kedua. Peluang marginal X=1 adalah $3/8+1/4=5/8$. Peluang marginal Y=1 adalah $1/4+1/4=1/2$.

Marginal diperoleh dengan menjumlahkan terhadap nilai variabel lainnya, misalnya

```math
P(X=x)=\sum_yP(X=x,Y=y).
```

X dan Y independen jika, untuk semua nilai x,y,

```math
P(X=x,Y=y)=P(X=x)P(Y=y).
```

Pada contoh, massa pasangan (1,1) adalah $1/4$, sedangkan hasil kali marginal $5/16$. Jadi tidak independen.

Distribusi gabungan menentukan distribusi fungsi dari kedua variabel. Misalnya $Z=X+Y$ memiliki peluang $P(Z=0)=1/8$, $P(Z=1)=5/8$, $P(Z=2)=1/4$.

Untuk fungsi g dan variabel diskret X, peluang transformasi diperoleh dengan mengumpulkan semua praimaj:

```math
P(g(X)=u)=\sum_{x:g(x)=u}P(X=x).
```

Praimaj adalah himpunan input yang menghasilkan keluaran tertentu; awalan *pra-* berarti sebelum. Transformasi tidak harus satu-satu. Misalnya $g(x)=x^2$ menyatukan nilai x dan −x.

Fungsi dari dua variabel independen tetap independen apabila masing-masing hanya menggunakan salah satu variabel. Untuk X,Y independen:

```math
\begin{aligned}
P(g(X)=u,h(Y)=v)
&=\sum_{g(x)=u}\sum_{h(y)=v}P(X=x,Y=y)\\
&=\left(\sum_{g(x)=u}P(X=x)\right)
\left(\sum_{h(y)=v}P(Y=y)\right).
\end{aligned}
```

Ini membuktikan klaim. Namun $g(X)$ dan $h(X)$ tidak otomatis independen; keduanya berbagi input X. Jika X adalah bit adil, X dan $1-X$ justru selalu berlawanan.

Apabila dua variabel independen ditambahkan, formula distribusi jumlah disebut **konvolusi diskret**:

```math
P(X+Y=s)=\sum_xP(X=x)P(Y=s-x).
```

Konvolusi berasal dari Latin *convolvere*, menggulung bersama. Dalam kasus ini, kita menjumlahkan bobot untuk semua pasangan nilai dengan jumlah s. Tanpa independensi, gunakan massa gabungan, bukan hasil kali marginal.

## RDI11.03 — PMF, CDF dan dukungan

**Probability mass function** (PMF), atau fungsi massa peluang, adalah fungsi $p_X(x)=P(X=x)$. Ia bernilai nonnegatif dan jumlah massa pada seluruh nilai diskret adalah 1. Istilah massa membedakannya dari kerapatan probabilitas kontinu; sebuah titik diskret dapat memiliki massa positif.

**Dukungan** (*support*) diskret adalah himpunan nilai x dengan $p_X(x)\gt 0$. Himpunan nilai yang mungkin secara formal dapat lebih luas bila terdapat hasil dengan bobot nol.

**Cumulative distribution function** (CDF), atau fungsi distribusi kumulatif, menjumlahkan massa sampai ke suatu batas.

```math
F_X(t)=P(X\leq t)=\sum_{x\leq t}p_X(x).
```

Kata kumulatif berasal dari Latin *cumulare*, menimbun. Untuk contoh X dengan nilai −1,2,4 dan massa $1/4,1/2,1/4$, CDF adalah

```math
F_X(t)=
\begin{cases}
0,&t\lt -1,\\
1/4,&-1\leq t\lt 2,\\
3/4,&2\leq t\lt 4,\\
1,&4\leq t.
\end{cases}
```

Perhatikan bahwa batas kiri inklusif: ketika t tepat sama dengan nilai diskret, massa di titik tersebut sudah dihitung.

CDF tidak menurun, berada antara 0 dan 1, memiliki limit 0 pada arah negatif tak hingga dan 1 pada arah positif tak hingga. Sifat monoton berasal dari inklusi kejadian. Sifat limit berasal dari total massa satu.

CDF bersifat kontinu dari kanan: apabila $t_n$ turun menuju t, kejadian $X\leq t_n$ turun menuju $X\leq t$. Pada distribusi diskret, massa bagian yang tersisa dapat dibuat kecil dengan mengambil kumpulan hingga yang massanya mendekati 1; maka peluangnya ikut turun menuju $F_X(t)$.

Lompatan pada titik x adalah massa di titik tersebut:

```math
p_X(x)=F_X(x)-F_X(x^-).
```

Di sini $F_X(x^-)$ adalah limit dari kiri. Contohnya pada titik 2, massa $3/4-1/4=1/2$.

Dua variabel pada ruang sampel berbeda dapat memiliki PMF dan CDF yang sama. Misalnya bit adil dari sebuah koin ideal dan indikator apakah sebuah pilihan seragam dari empat label berada pada dua label awal. Distribusi yang sama tidak membuktikan mekanisme fisiknya sama.

## RDI11.04 — Bernoulli, uniform diskret dan binomial

Variabel **Bernoulli** dinamai dari Jacob Bernoulli. Di sini konvensi kita adalah X=1 untuk sukses, X=0 untuk gagal, dengan parameter $p=P(X=1)$. Maka $P(X=0)=1-p$.

Parameter p berada dalam interval tertutup [0,1]. Parameter 0 dan 1 menghasilkan variabel konstan. Sebagian buku memilih label atau parameter terbalik; selalu baca definisinya.

Distribusi **uniform diskret** memberi massa yang sama kepada seluruh n nilai yang berbeda pada dukungannya. Masing-masing bermassa $1/n$. Nama uniform berkaitan dengan bentuk yang sama (*uniformis* dalam Latin).

Misalkan kita mempunyai n percobaan Bernoulli independen dengan parameter p yang sama. Jumlah sukses $S=X_1+\cdots+X_n$ berdistribusi binomial.

```math
P(S=k)=\binom nkp^k(1-p)^{n-k},\qquad 0\leq k\leq n.
```

Kata binomial berarti dua suku; identitas normalisasi berasal dari teorema binomial. Pembuktiannya: setiap konfigurasi k sukses mempunyai massa $p^k(1-p)^{n-k}$, dan ada $\binom nk$ konfigurasi seperti itu. Dengan menjumlahkan semua k, kita mendapat $(p+(1-p))^n=1$.

Pada p=0, semua massa terkumpul di 0; pada p=1, di n. Ini menghindari kebingungan jika notasi $0^0$ muncul pada rumus batas.

Contoh: empat pesan diperiksa independen, dengan peluang masing-masing bertanda T sebesar $1/4$. Peluang tepat dua T adalah

```math
\binom42\left(\frac14\right)^2
\left(\frac34\right)^2=\frac{27}{128}.
```

Peluang setidaknya satu T adalah komplemen dari tidak ada T: $1-(3/4)^4=175/256$.

Jika parameter berbeda atau percobaan tidak independen, distribusi jumlah tidak otomatis binomial. Contoh ekstrem: empat bit selalu sama. Masing-masing Bernoulli adil tetapi jumlah hanya 0 atau 4, bukan binomial dengan n=4 dan p=1/2.

## RDI11.05 — Ambang acak dan perbandingan distribusi

Terkadang variabel acak digunakan sebagai bagian dari prosedur keputusan, bukan sekadar sesuatu yang diamati.

Pertimbangkan dua angka integer tersembunyi yang berbeda, L dan H, dengan $0\leq L\lt H\leq n$. Algoritma hendak menentukan apakah angka yang diperlihatkan adalah yang lebih tinggi. Satu dari kedua angka diperlihatkan dengan peluang sama. Kita juga memilih ambang T secara seragam dari n bilangan setengah-integer $1/2,3/2,\ldots,n-1/2$.

Prosedur: jika angka yang terlihat melampaui T, duga bahwa ia adalah H; jika tidak, duga bahwa ia adalah L.

Jika T berada di antara L dan H, dugaan selalu tepat. Terdapat H−L ambang semacam itu. Kalau T berada di luar interval, dugaan tepat hanya ketika angka yang kebetulan diperlihatkan sesuai dengan arah keputusan; peluangnya 1/2.

Dengan hukum peluang total:

```math
P(\text{tepat})=\frac{H-L}{n}+
\frac12\left(1-\frac{H-L}{n}\right)
=\frac12+\frac{H-L}{2n}.
```

Contoh, n=8, L=2, H=5. Peluang tepat adalah $1/2+3/16=11/16$.

Algoritma memberikan lebih dari 1/2 pada setiap pasangan tetap, dengan asumsi pilihan angka yang terlihat adil dan ambang independen darinya. Kesimpulan tidak berlaku jika sumber observasi sengaja memilih angka setelah mengetahui ambang.

Ini bukan pengetahuan pasti bahwa angka yang tidak terlihat lebih besar atau lebih kecil. Ini adalah batas performa rata-rata pada mekanisme acak yang dinyatakan.

Epistemologi: distribusi massa adalah objek matematis, ditentukan oleh model. Kesamaan distribusi dapat dibuktikan dengan menyamakan PMF. Klaim bahwa perangkat fisik mengikuti distribusi tertentu membutuhkan pemeriksaan mekanisme atau pengukuran.

## Latihan berjenjang

**1.** Dua bit independen adil. X menghitung nilai 1. Tulis X untuk semua hasil.

**2.** Pada 1, cari $P(X=1)$.

**3.** X adalah indikator kejadian A dengan $P(A)=0.3$. Tulis PMF.

**4.** Jika A,B keduanya terjadi, cari $I_A+I_B$ dan $I_AI_B$.

**5.** Tulis indikator gabungan A,B menggunakan indikator masing-masing.

**6.** Pada 3, cari distribusi $1-X$.

**7.** Empat hasil seragam diberi nilai X=2,2,5,7. Cari dukungan dan massa.

**8.** X bernilai −2,0,2 dengan peluang 0.2,0.3,0.5. Cari distribusi $X^2$.

**9.** Pada 8, cari distribusi $X+1$.

**10.** Berikan dua variabel pada ruang sampel berbeda dengan distribusi Bernoulli adil.

**11.** Massa gabungan 00,01,10,11 adalah 0.1,0.2,0.3,0.4. Cari kedua marginal nilai 1.

**12.** Pada 11, apakah kedua variabel independen?

**13.** Pada 11, cari distribusi jumlah.

**14.** Dua variabel independen Bernoulli dengan p=0.3 dan q=0.6. Cari massa pasangan 11.

**15.** Pada 14, cari massa 00.

**16.** Pada 14, cari peluang jumlah 1.

**17.** X dan Y independen uniform pada $\{1,2\}$. Cari distribusi XY.

**18.** X dan Y independen uniform pada $\{1,2,3\}$. Cari peluang jumlah 4.

**19.** Jika X,Y independen, jelaskan mengapa $X^2$ dan $3Y+7$ independen.

**20.** Berikan noncontoh independensi X dan transformasinya.

**21.** Massa X pada 0,2,3 adalah 0.25,0.25,0.5. Cari $F_X(1)$.

**22.** Pada 21, cari $F_X(2)$ dan $F_X(2^-)$.

**23.** Pada 21, cari $P(1\lt X\leq3)$.

**24.** Jika CDF melompat dari 0.3 ke 0.8 di 5, cari massa 5.

**25.** Dapatkah CDF bernilai 0.6 di 0 tetapi 0.5 di 1?

**26.** CDF bernilai 0 sebelum 1, 0.4 pada $1\leq t\lt 3$, lalu 1 setelah dan termasuk 3. Tulis PMF.

**27.** Untuk variabel konstan 7, tulis CDF.

**28.** Sebuah variabel memiliki nilai 0,1,2 dengan massa 1/2,0,1/2. Cari dukungan.

**29.** Massa pada integer positif adalah $2^{-k}$. Apakah memenuhi normalisasi?

**30.** Pada 29, hitung $P(X\gt 3)$.

**31.** Bernoulli p=0.65. Cari peluang gagal.

**32.** Uniform pada 10 bilangan berbeda. Cari massa setiap nilai.

**33.** Binomial n=5,p=1/2. Cari peluang semua sukses.

**34.** Pada 33, cari peluang tepat dua sukses.

**35.** Pada 33, cari peluang setidaknya satu sukses.

**36.** Binomial n=4,p=0.2. Cari peluang tepat satu sukses.

**37.** Pada 36, cari peluang tidak sukses.

**38.** Binomial n=3,p=1. Cari dukungan.

**39.** Tiga bit selalu sama tetapi marginal adil. Apakah jumlah binomial?

**40.** Buktikan normalisasi binomial dengan teorema binomial.

**41.** Dua Bernoulli independen parameter 0.2 dan 0.8. Cari distribusi jumlah.

**42.** Pada prosedur ambang, n=10,L=2,H=8. Cari peluang tepat.

**43.** n=20,L=6,H=7. Cari peluang tepat.

**44.** n=12,L=0,H=12. Cari peluang tepat.

**45.** Dengan prosedur ambang, untuk n tetap, pasangan mana yang memberi keuntungan terkecil di atas 1/2?

**46.** Jika ambang selalu berada di bawah L, berapa peluang tepat?

**47.** Jika ambang selalu berada antara L dan H, berapa peluang tepat?

**48.** Jelaskan perlunya angka yang diperlihatkan dipilih secara adil.

**49.** Dapatkah dua variabel dengan PMF sama mempunyai ketergantungan berbeda pada variabel ketiga?

**50.** Jika X,Y marginal sama, apakah pasti X=Y pada setiap hasil?

## Kunci latihan

**1.** 00→0,01→1,10→1,11→2.

**2.** $1/2$.

**3.** Massa 1=0.3, 0=0.7.

**4.** 2 dan 1.

**5.** $I_A+I_B-I_AI_B$.

**6.** Massa 1=0.7, 0=0.3.

**7.** Dukungan $\{2,5,7\}$, massa $1/2,1/4,1/4$.

**8.** Massa 0=0.3, 4=0.7.

**9.** Nilai −1,1,3; massa 0.2,0.3,0.5.

**10.** Satu hasil koin ideal; indikator label pertama dari dua label seragam.

**11.** X=1 bermassa 0.7; Y=1 bermassa 0.6.

**12.** Tidak, $P(11)=0.4$ berbeda dari $0.7(0.6)=0.42$.

**13.** Massa 0=0.1,1=0.5,2=0.4.

**14.** 0.18.

**15.** $0.7(0.4)=0.28$.

**16.** $0.3(0.4)+0.7(0.6)=0.54$.

**17.** Massa 1=1/4,2=1/2,4=1/4.

**18.** Tiga dari sembilan pasangan, $1/3$.

**19.** Gunakan pengelompokan praimaj independen: setiap pasangan massa hasil kali dan penjumlahan terpisah menjadi hasil kali jumlah.

**20.** X bit adil, Y=X; massa pasangan 11 adalah 1/2, bukan 1/4.

**21.** 0.25.

**22.** 0.5 dan 0.25.

**23.** $0.25+0.5=0.75$.

**24.** 0.5.

**25.** Tidak, CDF tidak menurun.

**26.** Massa 1=0.4, 3=0.6.

**27.** Nol sebelum 7, satu sejak 7.

**28.** $\{0,2\}$.

**29.** Ya, deret geometri jumlahnya 1.

**30.** $\sum_{k=4}^{\infty}2^{-k}=1/8$.

**31.** 0.35.

**32.** $1/10$.

**33.** $1/32$.

**34.** $\binom52/32=5/16$.

**35.** $31/32$.

**36.** $4(0.2)(0.8)^3=0.4096$.

**37.** $(0.8)^4=0.4096$.

**38.** $\{3\}$.

**39.** Tidak; hanya 0 dan 3 mungkin.

**40.** $\sum_{k=0}^n\binom nk p^k(1-p)^{n-k}=(p+1-p)^n=1$; parameter ujung ditangani sebagai distribusi konstan.

**41.** Massa 0=0.16,2=0.16,1=0.68.

**42.** $1/2+6/20=0.8$.

**43.** $1/2+1/40=21/40$.

**44.** 1.

**45.** Pasangan bertetangga, selisih 1, karena keuntungan tepat $(H-L)/(2n)$.

**46.** 1/2; prosedur selalu menduga angka terlihat adalah H.

**47.** 1.

**48.** Di luar interval, keputusan sudah tetap arahnya. Jika observasi tidak adil, peluang angka yang sesuai tidak lagi pasti 1/2.

**49.** Ya. X,Y,Z bit; ambil X=Z dan Y independen dari Z, seluruhnya marginal adil.

**50.** Tidak. Dua bit independen adil memiliki marginal sama tetapi berbeda dengan peluang 1/2.

## Evaluasi mandiri

**E1.** Tiga bit adil independen. Cari PMF jumlah dan CDF pada t=1.

**E2.** X memiliki massa $1/8,3/8,1/2$ pada −2,1,2. Tentukan PMF $X^2$.

**E3.** X,Y bit dengan marginal 1/2 masing-masing, dan massa 11=0.1. Cari massa pasangan lain dan uji independensi.

**E4.** X,Y independen uniform pada 1,2,3,4. Cari peluang jumlah 5 dan jumlah setidaknya 7.

**E5.** CDF di titik 1,2,5 bernilai 0.2,0.7,1, konstan di antara titik dan nol sebelum 1. Cari PMF dan peluang X melebihi 2.

**E6.** Buktikan $I_{A\cup B}=I_A+I_B-I_AI_B$.

**E7.** Binomial n=6,p=1/3. Hitung peluang tepat dua sukses.

**E8.** Pada E7, cari peluang setidaknya satu sukses.

**E9.** Prosedur ambang dengan n=16 dan pasangan 3,11. Hitung peluang tepat, lalu jelaskan bagaimana aturan observasi yang bergantung pada T dapat merusak bukti.

**E10.** Jelaskan perbedaan kesamaan PMF dengan kesamaan variabel, dan berikan pasangan variabel yang memenuhi satu tetapi tidak yang lain.

## Pembahasan evaluasi

**E1.** PMF 0,1,2,3 berturut-turut $1/8,3/8,3/8,1/8$. CDF di 1 adalah 1/2.

**E2.** Massa 1 adalah $3/8$; massa 4 adalah $1/8+1/2=5/8$.

**E3.** Massa 10=0.4,01=0.4,00=0.1. Hasil kali marginal 11 seharusnya 0.25; jadi tidak independen.

**E4.** Jumlah 5 memiliki empat pasangan, peluang 1/4. Jumlah 7 atau 8 mempunyai tiga pasangan, peluang 3/16.

**E5.** Lompatan CDF: massa 1=0.2,2=0.5,5=0.3. Peluang melebihi 2 adalah 0.3.

**E6.** Jika tak satu pun terjadi, kedua ruas nol. Jika tepat satu terjadi, kedua ruas satu. Jika keduanya terjadi, ruas kanan $2-1=1$.

**E7.** $\binom62(1/3)^2(2/3)^4=80/243$.

**E8.** $1-(2/3)^6=665/729$.

**E9.** $1/2+8/32=3/4$. Jika pengamat memilih angka terlihat setelah melihat ambang, ia dapat memilih L ketika ambang di bawah L, lalu prosedur selalu salah pada kasus itu. Kondisi pemilihan adil independen tidak lagi terpenuhi.

**E10.** Kesamaan PMF menyamakan bobot nilai, bukan nilai pada setiap hasil. X bit adil dan Y=1−X memiliki PMF sama tetapi selalu berbeda.

## Sumber

Eric Lehman, F. Thomson Leighton, Albert R. Meyer, *Mathematics for Computer Science*, revisi 18 Mei 2015, Bab 18 §§18.1–18.3, hlm. 739–750, keluarga soal terkait pada hlm. 772–788. [PDF resmi MIT OCW](https://ocw.mit.edu/courses/6-042j-mathematics-for-computer-science-spring-2015/mit6_042js15_textbook.pdf). Massa diskret diistilahkan PMF untuk membedakannya dari densitas kontinu; parameter Bernoulli dinyatakan eksplisit karena konvensi penamaan nilai sukses pada sumber bisa berbeda. Semua contoh, tabel dan soal disusun asli.
