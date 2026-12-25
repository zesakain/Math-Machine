# Bab 11.1 B — Ekspektasi dan pencacahan probabilistik

## RDI11.06 — Ekspektasi dan transformasi nonlinear

Kita sering ingin merangkum distribusi angka dengan satu besaran. **Ekspektasi** (nilai harapan, *expectation*) adalah rata-rata berbobot dari nilai variabel acak.

Kata ekspektasi berasal dari Latin *exspectare*, menantikan. Dalam matematika, nilai harapan bukan jaminan bahwa nilai tersebut akan muncul dalam satu percobaan.

Untuk X diskret dengan massa $p_X(x)$, definisi:

```math
E[X]=\sum_x x p_X(x).
```

Jika ruang sampel hingga, penjumlahan selalu terdefinisi untuk X bernilai real. Untuk ruang terhitung, kita memerlukan kehati-hatian tentang konvergensi.

Contoh: alat menghasilkan nilai 2,5,10 dengan massa 1/2,1/4,1/4. Ekspektasinya

```math
E[X]=2(1/2)+5(1/4)+10(1/4)=19/4.
```

Nilai 19/4 bukan salah satu hasil yang mungkin. Ia adalah rata-rata teoretis.

Kita juga dapat menghitung dari ruang sampel:

```math
E[X]=\sum_{\omega\in\Omega}X(\omega)p(\omega).
```

Mengelompokkan hasil dengan nilai X sama menghasilkan rumus PMF, selama penjumlahan hingga atau syarat konvergensi yang sesuai terpenuhi.

Ekspektasi fungsi $g(X)$ adalah $\sum_xg(x)p_X(x)$. Tidak berlaku secara umum $E[g(X)]=g(E[X])$.

Misalnya X bernilai 1 dan 3 secara seragam. Maka $E[X]=2$, $E[1/X]=2/3$, tetapi $1/E[X]=1/2$.

Ketika fungsi g linear atau affine, ada hubungan tepat yang kita buktikan di bagian 11.09. Untuk fungsi nonlinear seperti kuadrat, invers, pangkat atau logaritma, jangan memindahkan ekspektasi masuk ke fungsi tanpa syarat khusus.

Untuk variabel nonnegatif diskret, ekspektasi dapat bernilai $+\infty$. Jika X memiliki kedua tanda, definisikan bagian positif $X^+=\max(X,0)$ dan negatif $X^-=\max(-X,0)$. Ekspektasi berhingga terdefinisi jika $E[|X|]\lt\infty$, sehingga $E[X]=E[X^+]-E[X^-]$. Jika keduanya tak hingga, ekspresi ini tidak terdefinisi.

## RDI11.07 — Ekspektasi bersyarat dan hukum total

Jika B adalah kejadian bermassa positif, gunakan distribusi bersyarat untuk menghitung rata-rata X:

```math
E[X\mid B]=\sum_x xP(X=x\mid B).
```

Definisi membutuhkan syarat konvergensi serupa dengan ekspektasi biasa.

Misalkan sistem memilih mode A dengan peluang 0.3. Pada mode A, waktu respons 2 atau 4 satuan, masing-masing sama peluang. Pada mode B, waktu respons 10 satuan pasti.

```math
E[X\mid A]=3,\qquad E[X\mid B]=10.
```

Karena mode membentuk partisi, ekspektasi keseluruhan adalah

```math
E[X]=0.3(3)+0.7(10)=7.9.
```

Hukum ekspektasi total mengikuti hukum peluang total. Untuk partisi hingga $B_1,\ldots,B_k$ bermassa positif,

```math
\begin{aligned}
E[X]&=\sum_xxP(X=x)\\
&=\sum_xx\sum_iP(B_i)P(X=x\mid B_i)\\
&=\sum_iP(B_i)E[X\mid B_i].
\end{aligned}
```

Pertukaran penjumlahan sah untuk jumlah hingga; untuk ruang terhitung, gunakan nonnegativitas atau integrabilitas absolut. Komponen bermassa nol dikeluarkan.

Jika kondisi berasal dari nilai variabel Y, maka $E[X\mid Y=y]$ merupakan angka untuk y tertentu dengan massa positif. Sebagai fungsi dari Y, $E[X\mid Y]$ sendiri adalah variabel acak.

```math
E[E[X\mid Y]]=E[X].
```

Contoh: Y adalah mode; variabel $E[X\mid Y]$ bernilai 3 atau 10, dengan bobot 0.3 dan 0.7. Rata-ratanya 7.9.

Rata-rata bersyarat dapat menunjukkan pola prediksi, bukan membuktikan efek kausal. Menyesuaikan bobot populasi dengan hukum total juga tidak membuat suatu model eksperimen otomatis benar.

## RDI11.08 — Waktu tunggu geometrik dan kegagalan

Variabel geometrik menghitung berapa kali percobaan Bernoulli independen diperlukan sampai sukses pertama. Nama geometrik merujuk pada bobot yang membentuk deret geometri.

Kita memakai konvensi T menghitung seluruh percobaan, termasuk percobaan sukses. Untuk $0\lt p\leq1$,

```math
P(T=k)=(1-p)^{k-1}p,\quad k=1,2,\ldots.
```

Variabel F yang hanya menghitung kegagalan sebelum sukses memenuhi F=T−1. Jangan mencampur kedua konvensi.

Untuk T integer positif, tuliskan $T=\sum_{j\geq0}I_{\{T\gt j\}}$. Pada setiap hasil dengan T=n, tepat n indikator bernilai 1. Karena semuanya nonnegatif, penjumlahan dapat dipertukarkan dengan ekspektasi:

```math
E[T]=\sum_{j=0}^\infty P(T\gt j)
=\sum_{j=0}^\infty(1-p)^j=\frac1p.
```

Pada p=1, T=1; jika p=0, T tak hingga dengan peluang satu. Dalam kasus p=0 kita tidak dapat menyebut distribusi pada bilangan asli sebagai ternormalisasi.

Bukti alternatif melalui pembaruan (*renewal*): sudah tentu satu uji dilakukan. Jika gagal, situasi kembali sama secara independen. Oleh karena itu, setelah membuktikan ekspektasi berhingga,

```math
E[T]=1+(1-p)E[T].
```

Persamaan ini menghasilkan $E[T]=1/p$. Jangan memakai persamaan formal ini untuk menyimpulkan ekspektasi berhingga tanpa alasan; $\infty=1+\infty$ tidak dapat diselesaikan dengan pengurangan biasa.

Sifat tanpa ingatan (*memorylessness*) adalah

```math
P(T\gt m+n\mid T\gt m)=(1-p)^n=P(T\gt n),
```

untuk m,n integer nonnegatif dan kondisi bermassa positif. Sifat ini berasal dari independensi percobaan berikutnya, bukan dari asumsi bahwa alat fisik tidak pernah berubah.

## RDI11.09 — Linearitas, produk independen dan pencacahan indikator

**Linearitas** berarti operasi ekspektasi mempertahankan penjumlahan dan perkalian skalar. Untuk variabel dengan ekspektasi berhingga,

```math
E[aX+bY]=aE[X]+bE[Y].
```

Bukti langsung:

```math
\begin{aligned}
E[aX+bY]&=\sum_\omega(aX(\omega)+bY(\omega))p(\omega)\\
&=a\sum_\omega X(\omega)p(\omega)+b\sum_\omega Y(\omega)p(\omega).
\end{aligned}
```

Tidak diperlukan independensi. Pada jumlah terhitung, perlu kehati-hatian: jika semua variabel nonnegatif, hukum berlaku juga dengan nilai tak hingga. Jika bertanda campuran, syarat cukup untuk pertukaran jumlah adalah $\sum_iE[|X_i|]\lt\infty$. Hal ini mencegah penjumlahan positif dan negatif tak hingga yang tidak terdefinisi.

Indikator memiliki ekspektasi $E[I_A]=P(A)$. Jika S menghitung banyak kejadian $A_i$ yang terjadi,

```math
S=\sum_{i=1}^nI_{A_i},\quad E[S]=\sum_{i=1}^nP(A_i).
```

Misalkan n label ditata sebagai permutasi seragam. Label i disebut titik tetap jika berada tepat di posisi i. Masing-masing memiliki peluang 1/n, sehingga ekspektasi banyak titik tetap adalah 1 untuk n positif, walaupun kejadian titik tetap tidak independen.

Contoh lain: S adalah jumlah bit sukses dari n percobaan, masing-masing marginal p. Maka $E[S]=np$, sekalipun bit saling bergantung. Untuk menyimpulkan distribusi binomial, kita memerlukan independensi bersama.

Perkalian berbeda dari penjumlahan. Jika X,Y independen dan integrabel:

```math
\begin{aligned}
E[XY]&=\sum_x\sum_yxyP(X=x,Y=y)\\
&=\left(\sum_xxP(X=x)\right)
\left(\sum_yyP(Y=y)\right)\\
&=E[X]E[Y].
\end{aligned}
```

Untuk variabel diskret independen integrabel, jumlah absolut produk juga berhingga karena $E[|XY|]=E[|X|]E[|Y|]$.

Kesamaan $E[XY]=E[X]E[Y]$ tidak membuktikan independensi. Ambil X uniform pada −1,0,1 dan Y=$X^2$. Ekspektasi X nol, ekspektasi XY=$E[X^3]=0$. Persamaan produk benar, tetapi Y ditentukan oleh X.

Untuk lebih dari dua variabel, independensi pasangan tidak cukup untuk faktorisasi produk seluruh keluarga. Contoh XOR pada bab sebelumnya membuktikannya melalui indikator ketiga bit bernilai satu.

## RDI11.10 — Coupon collector dan ekspektasi tak hingga

**Coupon collector** adalah masalah waktu pengumpulan seluruh jenis. Nama historisnya berasal dari pengumpulan kupon; di sini konteksnya netral, yaitu penguji yang ingin melihat semua label dari generator acak.

Ada n label. Setiap pembacaan independen dan seragam pada seluruh label. Berapa rata-rata jumlah pembacaan untuk melihat semuanya sedikitnya sekali?

Bagi proses menjadi n tahap. Setelah melihat i label berbeda, peluang satu pembacaan berikutnya menghasilkan label baru adalah

```math
p_i=\frac{n-i}{n}.
```

Waktu sampai mendapatkan label baru pada tahap i mengikuti distribusi geometrik dengan parameter $p_i$. Ekspektasinya $n/(n-i)$, terlepas dari identitas label yang sudah terlihat.

Jumlah waktu total merupakan penjumlahan semua tahap:

```math
E[T]=\sum_{i=0}^{n-1}\frac{n}{n-i}=nH_n,
\qquad H_n=\sum_{j=1}^n\frac1j.
```

Deret harmonik hingga H_n bukan konstanta. Dari perbandingan integral fungsi $1/x$ yang menurun, kita dapat memperoleh $\ln(n+1)\leq H_n\leq1+\ln n$ untuk n positif. Maka rata-rata pengumpulan tumbuh sebanding dengan $n\ln n$ ketika n membesar. Ini berbeda dari n pembacaan tanpa pengembalian, yang selalu mencakup seluruh label.

Jika peluang label tidak seragam tetapi semua positif, masa label yang belum ditemukan bergantung pada identitasnya. Rumus nH_n tidak berlaku langsung. Untuk label dua jenis dengan bobot p,1−p (keduanya positif), pengambilan pertama menentukan jenis yang masih dibutuhkan. Hukum total memberi

```math
E[T]=1+\frac{p}{1-p}+\frac{1-p}{p}.
```

Jika satu label memiliki peluang nol, pengumpulan lengkap tidak akan selesai.

### Hampir pasti selesai dengan ekspektasi tak hingga

Ambil variabel waktu integer T dengan

```math
P(T=n)=\frac1{n(n+1)},\qquad n=1,2,\ldots.
```

Jumlah massanya satu karena deret menelescop:

```math
\sum_{n=1}^N\left(\frac1n-\frac1{n+1}\right)=1-\frac1{N+1}.
```

Setiap hasil adalah integer berhingga. Namun

```math
E[T]=\sum_{n=1}^\infty\frac1{n+1}=+\infty.
```

Tidak ada kontradiksi. Peristiwa $T=\infty$ bermassa nol; kejadian waktu sangat besar tetap cukup berat untuk membuat rata-rata divergen.

Jika tanda positif dan negatif dicampur tanpa integrabilitas, hasil dapat tidak terdefinisi. Sebagai contoh, beri massa $1/(2n(n+1))$ masing-masing pada n dan −n. Jumlah seluruh massa satu. Ekspektasi bagian positif dan negatif keduanya tak hingga. Mengelompokkan pasangan menjadi nol tidak mendefinisikan ekspektasi.

Kita akan menggunakan batas ekor dan varians di Bab 12 untuk membedakan distribusi dengan rata-rata serupa tetapi perilaku kejadian ekstrem berbeda.

## Latihan berjenjang

**1.** X bernilai 0,2,6 dengan massa 0.2,0.3,0.5. Cari E[X].

**2.** X uniform pada 1,2,3,4. Cari E[X].

**3.** X bernilai 1 atau 5 seragam. Apakah E[X] merupakan nilai yang mungkin?

**4.** Pada 3, hitung E[X²] dan (E[X])².

**5.** X bernilai 2 atau 4 seragam. Bandingkan E[1/X] dan 1/E[X].

**6.** E[X]=3. Cari E[5X−2].

**7.** X Bernoulli p=0.7. Cari E[X].

**8.** X konstan −8. Cari ekspektasi dan E[|X|].

**9.** Distribusi $P(X=n)=2^{-n}$, n≥1. Tulis rumus ekspektasi.

**10.** Jika $E[X^+]=\infty,E[X^-]=2$, apa nilai ekspektasi diperluas?

**11.** Jika keduanya tak hingga, apakah ekspektasi nol?

**12.** Mode A,B berbobot 0.25,0.75 dengan rata-rata respons 2,6. Cari rata-rata campuran.

**13.** Mode A berbobot a dan rata-rata 4, B berbobot 1−a dan rata-rata 10. Jika total 7, cari a.

**14.** Tiga mode setara dengan rata-rata 1,3,8. Cari E[X].

**15.** Sebuah variabel indikator dengan peluang sukses 0.4. Cari ekspektasi setelah kondisi yang menjamin sukses.

**16.** Geometrik dengan p=1/5. Cari E[T].

**17.** Pada 16, cari rata-rata kegagalan F.

**18.** Pada 16, cari peluang T=3.

**19.** Pada 16, cari peluang T>4.

**20.** Pada 16, cari peluang T>7 dengan syarat T>4.

**21.** Jika p=1, cari rata-rata T dan F.

**22.** Jika p=0, mengapa formula waktu tunggu tidak dapat digunakan sebagai distribusi integer positif?

**23.** Geometrik dengan p=1/3. Cari peluang sukses dalam dua upaya pertama.

**24.** Buktikan formula tail-sum untuk variabel integer nonnegatif berhingga.

**25.** E[X]=5,E[Y]=−2. Cari E[3X−Y+4].

**26.** Jika Y=X dan E[X]=3, cari E[X+Y]. Apakah independensi diperlukan?

**27.** Lima indikator memiliki peluang sukses 0.2 masing-masing. Cari ekspektasi jumlah, tanpa asumsi independensi.

**28.** Pada 27, jika indikator selalu identik, apakah distribusi jumlah binomial?

**29.** Permutasi seragam 8 label. Cari ekspektasi titik tetap.

**30.** Dalam permutasi seragam n label, berapa peluang posisi i memuat label j tertentu?

**31.** Jika ada 10 pilihan dengan peluang masing-masing 0.6 memiliki atribut tertentu, berapa ekspektasi jumlah beratribut?

**32.** X,Y independen, ekspektasi 2,−3. Cari E[XY].

**33.** X bit adil, Y=X. Hitung E[XY] dan E[X]E[Y].

**34.** X uniform pada −2,0,2; Y=X². Hitung E[X],E[XY], dan jelaskan ketergantungan.

**35.** Dua bit adil independen X,Y, Z adalah XOR. Hitung E[XYZ].

**36.** Pada 35, bandingkan hasil kali tiga marginal.

**37.** Tiga label seragam independen. Cari ekspektasi pembacaan untuk mengumpulkan semua.

**38.** Empat label seragam. Cari ekspektasi waktu tahap setelah tiga label ditemukan.

**39.** Empat label seragam. Cari total ekspektasi pengumpulan.

**40.** Jika pembacaan tanpa pengembalian dari n label berbeda, berapa waktu kumpul?

**41.** Dua label bobot 0.2 dan 0.8. Cari ekspektasi waktu kumpul.

**42.** Dua label bobot 1 dan 0. Apakah pengumpulan selesai hampir pasti?

**43.** Untuk $P(T=n)=1/[n(n+1)]$, hitung peluang T=2.

**44.** Pada 43, hitung P(T≤5).

**45.** Pada 43, hitung P(T>5).

**46.** Pada 43, apakah ekspektasi berhingga? Jelaskan.

**47.** X mengambil ±n masing-masing bermassa $1/[2n(n+1)]$. Apa masalah menghitung ekspektasi dengan meniadakan pasangan?

**48.** Jika $X_i$ adalah indikator kejadian yang saling lepas, masing-masing bermassa $2^{-i}$ untuk i≥1, cari ekspektasi jumlah.

**49.** Jika variabel $X_i$ nonnegatif dengan E[$X_i$]=$1/i$, apakah ekspektasi jumlah berhingga?

**50.** Jelaskan syarat yang cukup untuk pertukaran penjumlahan terhitung dan ekspektasi variabel bertanda.

## Kunci latihan

**1.** $0+0.6+3=3.6$.

**2.** 2.5.

**3.** 3, bukan nilai yang mungkin.

**4.** $(1+25)/2=13$ dan 9.

**5.** $(1/2+1/4)/2=3/8$, sedangkan 1/3.

**6.** 13.

**7.** 0.7.

**8.** −8 dan 8.

**9.** $\sum_{n\geq1}n2^{-n}=2$ (tail-sum memberi $\sum_{j\geq0}2^{-j}$).

**10.** $+\infty$.

**11.** Tidak; bentuk $\infty-\infty$ tak terdefinisi.

**12.** $0.25(2)+0.75(6)=5$.

**13.** $4a+10(1-a)=7$, jadi $a=1/2$.

**14.** $(1+3+8)/3=4$.

**15.** 1, asalkan kondisi bermassa positif.

**16.** 5.

**17.** 4.

**18.** $(4/5)^2(1/5)=16/125$.

**19.** $(4/5)^4=256/625$.

**20.** $(4/5)^3=64/125$.

**21.** 1 dan 0.

**22.** Massa untuk setiap k berhingga nol. Tambahkan keadaan waktu tak hingga; T tidak berhenti.

**23.** $1-(2/3)^2=5/9$.

**24.** Untuk setiap hasil T=n, $\sum_{j=0}^{\infty}I_{\{T\gt j\}}=n$. Jumlah suku nonnegatif dapat ditukar dengan ekspektasi, memberi formula.

**25.** $15+2+4=21$.

**26.** 6; linearitas tidak memerlukan independensi.

**27.** 1.

**28.** Tidak, hanya nilai 0 atau 5.

**29.** $8(1/8)=1$.

**30.** 1/n, sebab setiap label memiliki jumlah permutasi sama untuk posisi i.

**31.** 6.

**32.** −6.

**33.** X²=X, maka E[XY]=1/2 tetapi hasil kali ekspektasi 1/4.

**34.** E[X]=0,E[XY]=0, namun Y secara deterministik ditentukan X.

**35.** 0, tidak ada hasil 111.

**36.** 1/8, menunjukkan bahwa independensi pasangan tidak cukup.

**37.** $3(1+1/2+1/3)=11/2$.

**38.** 4 pembacaan.

**39.** $4(1+1/2+1/3+1/4)=25/3$.

**40.** Tepat n.

**41.** $1+0.2/0.8+0.8/0.2=21/4$.

**42.** Tidak, label kedua tidak mungkin terlihat.

**43.** 1/6.

**44.** $1-1/6=5/6$.

**45.** 1/6.

**46.** Tidak; $\sum_{n\geq1}1/(n+1)$ divergen.

**47.** Ekspektasi bagian positif dan bagian negatif masing-masing divergen. Mengelompokkan pasangan melakukan pengaturan deret yang tidak sah.

**48.** $\sum_i2^{-i}=1$.

**49.** Tak hingga; hukum penjumlahan nonnegatif mengubahnya menjadi deret harmonik.

**50.** Cukup jika $\sum_iE[|X_i|]\lt\infty$, sehingga pertukaran terjamin oleh konvergensi absolut dalam jumlah gabungan.

## Evaluasi mandiri

**E1.** X bernilai −2 dengan massa 1/4, 1 dengan massa 1/2, dan 5 dengan massa 1/4. Cari E[X] dan E[X²].

**E2.** X positif mengambil 1 atau 9 seragam. Uji apakah $E[1/X]=1/E[X]$.

**E3.** Mode A,B,C memiliki bobot 0.2,0.5,0.3 dan rata-rata waktu 2,5,9. Cari E[T].

**E4.** Geometrik p=1/6. Cari peluang sukses pertama pada upaya ketiga, E[T], serta E[F].

**E5.** Buktikan ekspektasi geometrik melalui tail-sum dan jelaskan kasus p=0.

**E6.** Suatu permutasi seragam memiliki 12 label. Hitung ekspektasi banyak label di posisi asal dan jelaskan mengapa tidak memerlukan independensi.

**E7.** X,Y,Z bit adil dengan $Z=X\oplus Y$ dan X,Y independen. Cari E[X+Y+Z] dan E[XYZ].

**E8.** Lima label seragam independen. Cari ekspektasi jumlah pembacaan untuk semua label.

**E9.** Dua label dengan peluang 1/3 dan 2/3. Cari ekspektasi jumlah pembacaan sampai keduanya terlihat.

**E10.** T mempunyai massa $1/[n(n+1)]$ di n≥1. Buktikan normalisasi, selesai hampir pasti dan ekspektasi tak hingga.

## Pembahasan evaluasi

**E1.** E[X]=−1/2+1/2+5/4=5/4. E[X²]=1+1/2+25/4=31/4.

**E2.** $E[1/X]=(1+1/9)/2=5/9$ sedangkan $E[X]=5$, inversnya 1/5.

**E3.** $0.4+2.5+2.7=5.6$.

**E4.** Massa $P(T=3)=(5/6)^2(1/6)=25/216$. E[T]=6 dan E[F]=5.

**E5.** T adalah jumlah indikator T lebih besar dari j, untuk j≥0. Ekspektasi menjadi $\sum_{j\geq0}(1-p)^j=1/p$ jika p positif. Jika p=0, seluruh tail bernilai 1, T tak hingga dan ekspektasi tak hingga.

**E6.** Indikator label i berada di posisi semula memiliki ekspektasi 1/12. Jumlah 12 indikator berekspektasi 1 melalui linearitas, walaupun indikator dapat berkorelasi.

**E7.** E[X+Y+Z]=3/2. Seluruh bit 1 serentak tidak mungkin, jadi E[XYZ]=0.

**E8.** $5(1+1/2+1/3+1/4+1/5)=137/12$.

**E9.** $1+(1/3)/(2/3)+(2/3)/(1/3)=7/2$.

**E10.** Jumlah massa parsial $1-1/(N+1)$ menuju 1. Tidak ada massa yang tersisa pada waktu tak hingga. Namun E[T] sama dengan deret harmonik mulai dari 1/2, sehingga divergen. Hampir pasti berhenti berbeda dari waktu rata-rata berhingga.

## Sumber

Eric Lehman, F. Thomson Leighton, Albert R. Meyer, *Mathematics for Computer Science*, revisi 18 Mei 2015, Bab 18 §§18.4–18.5, hlm. 751–771, keluarga soal hlm. 772–788. [PDF resmi MIT OCW](https://ocw.mit.edu/courses/6-042j-mathematics-for-computer-science-spring-2015/mit6_042js15_textbook.pdf). Distribusi waktu tunggu, indikator permutasi, ekspektasi nonlinear dan bersyarat, linearitas tanpa independensi, produk independen dan pengumpulan jenis diderivasi ulang. Syarat integrabilitas dan kasus degenerat dinyatakan eksplisit. Contoh, latihan dan pembahasan adalah asli.
