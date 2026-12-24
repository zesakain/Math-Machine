# Bab PC 10.1 C — Deret geometri tak hingga dan cara mengendalikan jumlah

Di bagian sebelumnya, kita telah mempelajari barisan, jumlah parsial, dan gagasan konvergensi. Kini kita ingin menjumlahkan suku-suku berjumlah tak hingga secara bertanggung jawab.

Kita akan membuktikan rumus deret geometri menggunakan jumlah berhingga dan batas galat. Kemudian kita akan melihat mengapa bilangan desimal berulang merupakan pecahan, mengapa gerak yang dibagi menjadi banyak bagian dapat berlangsung selama waktu total yang berhingga, serta mengapa deret yang sukunya mendekati nol belum tentu mempunyai jumlah berhingga.

## 1. Deret geometri tak hingga dari jumlah parsial

**Kredit sumber:** R7, Richard Courant dan Herbert Robbins, direvisi Ian Stewart, *What Is Mathematics?*, edisi kedua (1996), Bab II §2, khususnya artikel 2–4 hlm. cetak 61–68 (PDF 86–93), dan Bab VI §2 hlm. 289–303 (PDF 314–328). R3, Silvanus P. Thompson dan Martin Gardner, *Calculus Made Easy* edisi 1998, Preliminary Chapter 2 hlm. 18–29 (PDF 25–36).

### 1.1 Jumlah tak hingga bukan operasi aritmetika tunggal

Suatu deret ditulis:

```math
a_0+a_1+a_2+\cdots.
```

Notasi tiga titik menunjukkan bahwa aturan sukunya berlanjut. Tetapi kita tidak perlu membayangkan satu operasi yang menambahkan semua suku sekaligus.

Untuk setiap bilangan bulat $N\ge0$, definisikan jumlah parsial:

```math
S_N=\sum_{k=0}^N a_k.
```

Di sini ada tepat $N+1$ suku, jadi penjumlahannya berhingga.

Kita mengatakan deret mempunyai jumlah $S$ jika barisan $S_N$ berkonvergensi ke bilangan real $S$:

```math
\sum_{k=0}^{\infty}a_k=S
\quad\text{berarti}\quad
\lim_{N\to\infty}S_N=S.
```

Dengan bahasa toleransi, ini berarti untuk setiap $\varepsilon>0$ ada indeks $N_0$ sedemikian sehingga $|S_N-S|<\varepsilon$ bagi setiap $N\ge N_0$.

Kata *limit* berasal dari Latin *limes*, batas, tetapi nilai limit tidak harus menjadi batas atas. Suatu barisan dapat mendekati limit dari bawah, dari atas, atau kedua sisi secara bergantian. Kata konvergensi terkait gagasan bergerak ke arah yang sama. Definisi matematisnya adalah syarat toleransi di atas, bukan sekadar arti kata atau bentuk gambar.

### 1.2 Mengingat jumlah geometri berhingga

Deret geometri mempunyai rasio suku berturut-turut yang tetap, misalkan $q$. Untuk suku pertama $a$, tulis:

```math
S_N=a+aq+aq^2+\cdots+aq^N.
```

Kalikan dengan $q$:

```math
qS_N=aq+aq^2+\cdots+aq^{N+1}.
```

Kurangkan kedua identitas, yang masing-masing masih berisi banyak suku berhingga.

```math
(1-q)S_N=a-aq^{N+1}.
```

Jika $q\ne1$, pembagian sah:

```math
\boxed{S_N=\frac{a(1-q^{N+1})}{1-q}.}
```

Jika $q=1$, tidak boleh membagi dengan $1-q$. Semua $N+1$ suku sama dengan $a$, sehingga $S_N=(N+1)a$.

### 1.3 Membuktikan pangkat rasio kecil menuju nol

Agar rumus jumlah berhingga menghasilkan jumlah tak hingga, kita harus memahami $q^{N+1}$.

Jika $q=0$, pangkat positif nol secara langsung. Untuk $0<|q|<1$, definisikan $p=1/|q|-1>0$ sehingga $|q|=1/(1+p)$.

Dengan ketaksamaan Bernoulli (atau ekspansi binomial), untuk bilangan asli $n$:

```math
(1+p)^n\ge1+np.
```

Kedua ruas positif. Mengambil kebalikan membalik ketaksamaan:

```math
|q|^n=\frac1{(1+p)^n}
\le\frac1{1+np}.
```

Bagi setiap toleransi $\delta>0$, pilih $n>1/(p\delta)$. Batas kanan lebih kecil dari $\delta$. Jumlah indeks berikutnya juga memenuhi batas karena $n$ semakin besar.

Maka $|q|^n\to0$, sehingga $q^n\to0$ pula, baik untuk rasio positif maupun negatif.

Ini bukti aljabar, bukan asumsi bahwa semakin dekat akhirnya “menjadi nol”. Untuk setiap indeks berhingga dan $q\ne0$, pangkat $q^n$ tidak nol.

### 1.4 Rumus tak hingga dan batas galat eksak

Dengan $|q|<1$, suku $q^{N+1}$ cenderung nol. Rumus jumlah parsial memberi calon limit $a/(1-q)$.

Hitung galat secara eksak:

```math
\begin{aligned}
S-S_N
&=\frac a{1-q}-\frac{a(1-q^{N+1})}{1-q}\\
&=\frac{aq^{N+1}}{1-q}.
\end{aligned}
```

Maka:

```math
\boxed{\sum_{k=0}^{\infty}aq^k=\frac a{1-q}
\quad (|q|<1),}
```

```math
\boxed{|S-S_N|=\frac{|a||q|^{N+1}}{|1-q|}.}
```

Bukti konvergensi lengkap: jika $a=0$, galat identik nol. Jika $a\ne0$, pilih indeks dengan $|q|^{N+1}<\varepsilon|1-q|/|a|$. Keberadaan ambang tersebut telah dibuktikan di bagian sebelumnya. Kemudian $|S-S_N|<\varepsilon$ untuk semua indeks yang lebih besar.

Ini juga memberikan batas pada banyaknya suku yang diperlukan untuk mencapai toleransi, bukan sekadar jawaban simbolik.

### 1.5 Contoh positif dan negatif

Untuk deret $6+2+2/3+2/9+\cdots$, suku awal enam dan rasio sepertiga. Jumlahnya $6/(1-1/3)=9$.

Jika ingin galat kurang dari $0.01$, jumlah sampai indeks $N$ mempunyai galat $9/3^{N+1}$. Dengan $N=6$, galat $9/2187=1/243$ kurang dari $0.01$. Ingat bahwa sampai indeks enam berarti tujuh suku.

Rasio negatif membuat tanda berganti. Contoh:

```math
2-1+\frac12-\frac14+\cdots
=\frac{2}{1-(-1/2)}=\frac43.
```

Jumlah parsial pertama lebih besar dari $4/3$, jumlah kedua lebih kecil, jumlah ketiga lebih besar. Galatnya makin kecil dalam nilai mutlak. Jadi konvergensi tidak memerlukan jumlah parsial selalu meningkat atau selalu berada di bawah limit.

Untuk bentuk dengan tanda berganti yang memiliki rasio efektif $-q$, $|q|<1$, rumusnya menggunakan penyebut $1+q$. Kita tidak perlu menemukan aturan baru.

### 1.6 Mengapa syarat |q|<1 tidak boleh dihapus?

Untuk $a\ne0$ dan $|q|\ge1$, suku $aq^n$ tidak mendekati nol. Bagian 4 akan membuktikan bahwa suku yang menuju nol diperlukan bagi konvergensi suatu deret. Maka deret tersebut tidak mempunyai jumlah real berhingga.

Khusus $q=-1$, deret $a-a+a-a+\cdots$ memiliki jumlah parsial yang berganti antara $a$ dan nol. Jika $a\ne0$, tidak ada satu limit.

Menuliskan $a/(1-q)=a/2$ untuk $q=-1$ bukanlah penggunaan yang sah dari rumus deret geometri tak hingga. Metode lain kadang-kadang memberikan nilai regularisasi untuk deret tertentu, tetapi itu bukan jumlah menurut definisi jumlah parsial yang kita gunakan.

Pengecualian trivial: jika $a=0$, deret identik nol untuk rasio berapa pun.

## 2. Desimal berulang sebagai deret geometri

**Kredit sumber:** R7 II §2 artikel 2–4 hlm. 61–68; R3 Preliminary Chapter 2 hlm. 25–26. R7 mengembangkan bentuk desimal, perluasan periodik, dan proses pembagian dengan sisa. Kita memperluas metode yang sama dengan contoh berbeda dan memisahkan status kelengkapan real dari hitungan deret.

### 2.1 Potongan berhingga dan ekor desimal

Misalkan suatu bilangan antara nol dan satu mempunyai digit desimal $d_1,d_2,\ldots$. Masukan berhingga yang pertama $N$ digit menyatakan:

```math
x_N=\frac{d_1}{10}+\frac{d_2}{10^2}+\cdots+\frac{d_N}{10^N}.
```

Setiap digit berada di antara nol dan sembilan. Maka ekor setelah indeks $N$ tidak melebihi:

```math
\sum_{k=N+1}^{\infty}\frac9{10^k}
=\frac{9/10^{N+1}}{1-1/10}=10^{-N}.
```

Jadi prefiks desimal menentukan bilangan dalam interval panjang $10^{-N}$. Semakin banyak digit, semakin sempit interval tersebut.

Pada Basic Math dan bagian limit, kita telah membedakan eksistensi nilai real dari pendekatan rasionalnya. Pada topik selanjutnya mengenai kelengkapan, interval tertutup bersarang yang lebarnya menuju nol akan dipakai untuk menjelaskan fondasi yang lebih ketat. Di sini kita memakai hasil konvergensi deret geometri untuk memastikan batas ekor.

### 2.2 Desimal berhingga dan faktor penyebut

Suatu pecahan $p/q$ dalam bentuk paling sederhana, $q>0$, dapat ditulis sebagai desimal berhingga tepat ketika $q$ membagi $10^N$ untuk suatu $N\ge0$.

Buktinya, jika pecahan memiliki $N$ digit desimal berhingga maka ia dapat ditulis sebagai bilangan bulat dibagi $10^N$. Karena $p,q$ relatif prima satu sama lain, $q$ harus membagi $10^N$.

Sebaliknya, jika $q$ membagi $10^N$, kita dapat mengalikan pembilang dan penyebut sehingga penyebutnya $10^N$. Bentuk demikian langsung memiliki desimal berhingga.

Karena $10^N=2^N5^N$, penyebut sebuah pecahan sederhana memiliki desimal berhingga jika dan hanya jika faktor primanya hanya dua dan lima, dengan penyebut satu juga diperbolehkan.

Contoh: $7/40$ berakhir karena $40=2^3\cdot5$. Dengan mengubah penyebut menjadi 1000, kita memperoleh $175/1000=0.175$.

Pecahan $4/15$ tidak berakhir karena penyebut sederhana mempunyai faktor tiga.

### 2.3 Mengubah blok digit yang berulang menjadi pecahan

Misalkan:

```math
x=0.\overline{27}=0.272727\ldots.
```

Blok berulangnya mempunyai dua digit. Nilai setiap blok berturut-turut menyatakan:

```math
x=\frac{27}{100}+\frac{27}{100^2}+\frac{27}{100^3}+\cdots.
```

Rasio $1/100$, sehingga:

```math
x=\frac{27/100}{1-1/100}
=\frac{27}{99}=\frac3{11}.
```

Secara umum, jika blok terdiri dari $m$ digit dan nilai bulat bloknya $B$ (angka nol di awal tetap dihitung dalam panjang $m$), maka:

```math
\boxed{0.\overline{B}=\frac{B}{10^m-1}.}
```

Contoh: untuk blok $004$, panjangnya tiga walaupun nilai bulatnya empat. Maka $0.\overline{004}=4/999$, bukan $4/9$.

Jika ada bagian desimal yang tidak berulang di awal, pisahkan kontribusinya. Contoh:

```math
x=0.3\overline{18}.
```

Bagian awal $3/10$. Blok 18 dimulai setelah satu tempat desimal, sehingga ekor berulangnya $10^{-1}(18/99)$. Maka:

```math
x=\frac3{10}+\frac1{10}\frac{18}{99}
=\frac3{10}+\frac1{55}
=\frac7{22}.
```

Pembuktian ini tidak mengasumsikan bahwa tanda tiga titik boleh langsung diperlakukan sebagai jumlah aljabar tanpa memeriksa konvergensi. Ekor merupakan deret geometri konvergen yang sudah kita buktikan.

### 2.4 Kebalikan: setiap bilangan rasional akhirnya periodik

Misalkan $0\le p/q<1$ dengan $q>0$ bilangan bulat. Pembagian panjang desimal bergantung pada sisa.

Pada setiap tahap, sisa $r$ memenuhi $0\le r<q$. Untuk memperoleh digit berikutnya, kalikan sisa dengan sepuluh, lalu bagi hasilnya dengan $q$. Digit baru adalah hasil bagi bulat; sisa baru menentukan tahap selanjutnya.

Ada dua kemungkinan.

- Jika suatu sisa menjadi nol, semua digit setelahnya nol. Desimal berhenti atau dapat diperluas dengan nol tak hingga.
- Jika sisa tidak pernah nol, ia hanya dapat mengambil $q-1$ kemungkinan nilai bukan nol. Setelah paling banyak $q$ tahap penyimpanan sisa, suatu sisa pasti terulang.

Karena sisa yang sama menghasilkan digit berikutnya dan sisa baru yang sama, seluruh proses setelah pengulangan mengulang pola sebelumnya.

Maka setiap bilangan rasional memiliki ekspansi desimal yang akhirnya periodik. Bagian sebelum kemunculan periode mungkin tidak berulang.

Contoh pembagian $2/15$: mula-mula $20=1(15)+5$, sehingga digit pertama satu dan sisa lima. Selanjutnya $50=3(15)+5$ kembali pada sisa lima yang sama. Digit tiga akan berulang selamanya:

```math
2/15=0.1\overline3.
```

Sebaliknya, bagian 2.3 telah membuktikan desimal yang akhirnya berulang merupakan pecahan rasional. Jadi rasional tepat sama dengan bilangan real yang memiliki ekspansi desimal akhirnya periodik, dengan konvensi representasi yang kita jelaskan berikutnya. Bilangan rasional negatif atau lebih besar dari satu dapat ditangani dengan memisahkan tanda dan bagian bulatnya.

### 2.5 Dua representasi desimal bagi titik yang sama

Pertimbangkan:

```math
0.999\ldots=\sum_{k=1}^{\infty}\frac9{10^k}.
```

Rumus deret geometri memberi:

```math
\frac{9/10}{1-1/10}=1.
```

Interpretasi yang sama melalui jumlah parsial: setelah $N$ digit sembilan, nilai $x_N=1-10^{-N}$. Selisihnya dari satu adalah $10^{-N}$, yang menjadi sekecil yang diinginkan.

Maka:

```math
\boxed{0.999\ldots=1.}
```

Tidak ada selisih positif real yang lebih kecil dari $10^{-N}$ untuk setiap bilangan asli $N$, karena jika selisihnya $\delta>0$, kita dapat memilih $N$ dengan $10^{-N}<\delta$. Satu dan desimal tak berhingga itu adalah bilangan real yang sama.

Ini berbeda dari desimal **berhingga** seperti $0.999$, yang masih lebih kecil dari satu sebesar $0.001$.

Demikian pula, $2.46000\ldots=2.45999\ldots$. Untuk membuktikan, bagian yang berulang sembilan setelah digit lima menyumbang tepat $0.01$, sehingga $2.45+0.01=2.46$.

Jika ingin representasi tunggal, kita dapat memilih konvensi untuk menghindari ekor sembilan selamanya, dan memakai ekspansi yang berakhir nol untuk desimal berhingga.

### 2.6 Mengapa tidak harus basis sepuluh?

Pembagian dengan sisa berlaku juga bagi basis bulat $b\ge2$. Pada setiap langkah, kalikan sisa dengan $b$, bukan sepuluh. Banyak kemungkinan sisa tetap berhingga, sehingga pembuktian akhirnya periodik tidak berubah.

Jika blok panjang $m$ mempunyai nilai bulat $B$ dalam basis tersebut, maka:

```math
0.\overline{B}_b=\frac{B}{b^m-1}.
```

Dalam formula ini $B$ di pembilang adalah nilai bulat dari blok yang ditulis dalam basis $b$, dan bilangan di ruas kanan kita tafsirkan sebagai pecahan biasa.

Contoh: $0.\overline{101}_2$. Blok biner $101$ bernilai lima, panjang tiga, sehingga hasilnya $5/(2^3-1)=5/7$.

Untuk representasi berhingga, penyebut sederhana harus membagi suatu pangkat $b$. Ini menjelaskan mengapa, misalnya, $1/3$ tidak berakhir dalam basis 10 tetapi berakhir dalam basis 12, karena $1/3=4/12$.

Identitas duplikasi endpoint juga berlaku dalam setiap basis: $0.\overline{(b-1)}_b=1$.

### 2.7 Pola siklik pada digit

Proses periodik kadang memberi kaitan menarik antara perkalian bilangan rasional dan rotasi blok digit.

Contohnya, $1/13=0.\overline{076923}$. Mengalikan dengan sepuluh memindahkan digit pertama ke bagian bulat dan memutar blok desimal menjadi $0.\overline{769230}$ pada bagian pecahannya. Bagian pecahan itu sebenarnya $10/13$.

Secara umum, setiap perkalian dengan suatu pangkat basis dan pengambilan bagian pecahan memindahkan posisi awal blok secara siklik. Tidak semua kelipatan pembilang otomatis memberi permutasi siklik; itu tergantung pada sisa pembagian yang muncul dari perkalian dengan basis.

Kita memperoleh pola tersebut dari mekanisme sisa, bukan dari suatu keajaiban tentang digit yang berdiri sendiri.

## 3. Zeno, perjalanan berhingga, dan benda memantul

**Kredit sumber:** R3 Preliminary Chapter 2 hlm. 19–21 dan 26–29. Sumber menggunakan model halving, lampu yang berulang kali berganti keadaan, serta bola yang tinggi pantulnya mengecil. Contoh numerik berikut disusun orisinal.

### 3.1 Jarak berhingga tidak berarti jumlah langkah berhingga

Misalkan seseorang bergerak dari titik asal menuju tujuan yang berjarak 18 meter.

Bagi garis menjadi bagian-bagian dengan panjang:

```math
9,\quad \frac92,\quad \frac94,\quad \frac98,\ldots
```

Setelah $N+1$ bagian, total jarak yang ditempuh:

```math
S_N=18(1-2^{-(N+1)}).
```

Limitnya 18 meter. Ini hasil matematis dari deret geometri.

Jika orang bergerak dengan kecepatan tetap tiga meter per detik tanpa berhenti, waktu untuk setiap bagian sama dengan panjang dibagi tiga. Total waktu:

```math
3+\frac32+\frac34+\cdots=6\,\mathrm{s}.
```

Dalam model gerak kontinu $x(t)=3t$ untuk $0\le t\le6$, orang benar-benar mencapai posisi tujuan pada enam detik.

Pada gerak nyata, kecepatan mungkin berubah. Hasil enam detik memerlukan asumsi model kecepatan tetap, bukan semata-mata karena jaraknya telah dibagi dua tak hingga kali.

### 3.2 Jika setiap tahap menambahkan jeda tetap

Ubah model sebelumnya: pada akhir setiap bagian, orang berhenti selama satu detik sebelum melanjutkan.

Jarak antar tahap masih membentuk deret geometri yang sama. Tetapi waktu setelah $N+1$ tahap sedikitnya $N+1$ detik akibat jeda. Maka waktu total tidak terbatas.

Dengan demikian dua model memiliki jumlah jarak yang sama, tetapi berbeda dalam waktu mencapai tujuan. Paradoks Zeno menjadi lebih jelas ketika kita memisahkan pembagian geometri dari aturan waktu.

Zeno dari Elea dikenal dalam sejarah filsafat karena persoalan mengenai gerak dan ketakterhinggaan. Dalam kerangka real yang kita gunakan, sebuah proses kontinu tidak harus menyelesaikan tugas-tugas diskret dengan jeda terpisah hanya karena kita dapat membagi jaraknya menjadi tak hingga banyak bagian.

### 3.3 Suatu akumulasi waktu belum menentukan keadaan akhir

Bayangkan indikator digital yang mulai pada keadaan mati. Setelah 4 detik ia berubah menjadi menyala. Setelah 2 detik berikutnya ia berubah menjadi mati lagi, lalu setelah 1 detik berubah, dan interval terus dibagi dua.

Jumlah waktu menuju batas proses adalah:

```math
4+2+1+\frac12+\cdots=8\,\mathrm{s}.
```

Namun keadaan setelah setiap perubahan bergantian antara menyala dan mati. Jika kita menyatakan keadaan sebagai nol dan satu, barisan hasil itu tidak konvergen.

Maka konvergensi deret waktu tidak membuktikan adanya limit keadaan perangkat. Untuk memberi nilai tepat pada waktu delapan detik, model harus menyediakan aturan tambahan. Tidak ada “perubahan terakhir” yang dapat kita pakai untuk menentukan keadaan akhir dari jadwal tak hingga tersebut.

### 3.4 Bola memantul dan total panjang lintasan

Misalkan bola dilepas dari ketinggian $H>0$. Setiap pantulan mempunyai tinggi $q$ kali tinggi sebelumnya, dengan $0<q<1$.

Jarak jatuh pertama adalah $H$. Pantulan pertama naik sejauh $Hq$ dan turun sejauh $Hq$. Pantulan berikutnya naik dan turun sejauh masing-masing $Hq^2$.

Total panjang lintasan ideal:

```math
\begin{aligned}
D&=H+2Hq+2Hq^2+\cdots\\
 &=H+2H\frac q{1-q}\\
 &=H\frac{1+q}{1-q}.
\end{aligned}
```

Contoh: $H=3$ meter dan $q=2/3$. Total lintasan ideal $3(1+2/3)/(1-2/3)=15$ meter.

Perhatikan bahwa jarak jatuh pertama hanya dihitung sekali. Setiap tinggi pantulan setelah itu dihitung dua kali karena bola naik lalu turun.

Apakah model menyatakan waktu gerak juga berhingga? Itu memerlukan aturan gerak. Pada model jatuh bebas ideal dengan percepatan tetap dan tanpa jeda, waktu untuk menempuh suatu tinggi dari keadaan diam sebanding dengan akar tinggi. Maka rasio durasi tiap pantulan menjadi $\sqrt q<1$, sehingga jumlah durasi pantulan juga berhingga. Kesimpulan itu bergantung pada hukum gerak tambahan; menurunnya jarak atau durasi menuju nol saja bukan bukti bahwa jumlah seluruh durasi berhingga.

Jika setiap benturan mempunyai jeda tetap positif, jumlah waktu kembali tidak berhingga. Ini menunjukkan batas dari model, bukan kontradiksi matematika.

### 3.5 Mendekati nol tidak sama dengan menghapus suatu besaran

Dalam diskusi sejarah, R3 hlm. 21–24 membahas kontroversi mengenai *infinitesimal* (besaran sangat kecil dalam pendekatan awal kalkulus), dari perdebatan George Berkeley dan tokoh lain hingga analisis nonstandar yang dikembangkan Abraham Robinson.

Pembahasan itu menggambarkan bahwa matematika dapat membangun kerangka yang berbeda untuk memahami perubahan. Namun pada bilangan real standar dalam kursus ini, $2^{-n}$ positif untuk setiap bilangan asli berhingga $n$. Kita tidak menyatakan $2^{-n}=0$ pada indeks berhingga.

Analisis nonstandar memberikan definisi tersendiri dalam sistem bilangan yang diperluas; ia bukan izin untuk menghapus suku real positif tanpa pengendalian galat. Kita akan menggunakan pendekatan limit real yang eksplisit melalui toleransi.

## 4. Harmonik, syarat suku menuju nol, dan tanda berselang-seling

**Kredit sumber:** R3 Preliminary Chapter 2 hlm. 24–25, yang membedakan deret harmonik, harmonik dengan penyebut ganjil, dan deret yang sukunya mendekati nol. Pembuktian pengelompokan berikut dipaparkan sebagai penurunan orisinal.

### 4.1 Syarat perlu konvergensi

Misalkan $\sum_{k=1}^{\infty}a_k$ konvergen ke $S$. Jumlah parsial $S_n$ memenuhi:

```math
a_n=S_n-S_{n-1}.
```

Untuk $\varepsilon>0$, jika $n$ cukup besar sehingga $S_n$ dan $S_{n-1}$ keduanya berbeda dari $S$ kurang dari $\varepsilon/2$, maka:

```math
|a_n|
=|S_n-S_{n-1}|
\le|S_n-S|+|S_{n-1}-S|
<\varepsilon.
```

Jadi jika deret konvergen, sukunya harus menuju nol.

Kontraposisi memberi uji divergensi yang berguna: jika suku **tidak** menuju nol, deret tidak dapat konvergen.

Tetapi implikasi sebaliknya salah. Suku menuju nol saja tidak menjamin deret konvergen. Kata *harmonik* pada deret berikut berasal dari tradisi perbandingan harmonik dan musik; yang akan kita gunakan sekarang adalah definisi suku yang tepat.

### 4.2 Deret harmonik divergen

Deret harmonik adalah:

```math
1+\frac12+\frac13+\frac14+\frac15+\cdots.
```

Sukunya $1/n$ memang menuju nol. Namun lihat jumlah parsial pada indeks berupa pangkat dua.

Kelompokkan penyebut dari $2^{j-1}+1$ sampai $2^j$, untuk $j=1,2,\ldots$. Di setiap kelompok terdapat $2^{j-1}$ suku, dan masing-masing sedikitnya $1/2^j$.

Maka jumlah setiap kelompok sedikitnya:

```math
2^{j-1}\frac1{2^j}=\frac12.
```

Akibatnya:

```math
H_{2^m}
=\sum_{n=1}^{2^m}\frac1n
\ge1+\frac m2.
```

Bagi setiap bilangan besar $M$, kita dapat memilih $m$ cukup besar sehingga $1+m/2>M$. Karena jumlah parsial harmonik tidak menurun, semua jumlah parsial setelah indeks itu juga melampaui $M$.

Jadi deret harmonik divergen menuju $+\infty$. Pertumbuhannya mungkin sangat lambat, tetapi tidak berhenti pada batas berhingga.

### 4.3 Penyebut ganjil saja juga tidak cukup

Pertimbangkan:

```math
1+\frac13+\frac15+\frac17+\cdots.
```

Suku ke-$n$ adalah $1/(2n-1)$, dengan $n\ge1$. Karena $2n-1<2n$:

```math
\frac1{2n-1}>\frac1{2n}=\frac12\frac1n.
```

Jumlahkan sampai $N$:

```math
\sum_{n=1}^N\frac1{2n-1}>\frac12 H_N.
```

Ruas kanan tumbuh tanpa batas karena deret harmonik divergen. Oleh sebab itu deret harmonik ganjil juga divergen.

Hal yang sama memperlihatkan deret harmonik penyebut genap $\sum 1/(2n)=\frac12\sum1/n$ divergen. Jadi menghapus separuh suku berdasarkan paritas belum membuat deret mempunyai jumlah berhingga.

### 4.4 Deret berselang-seling dan konvergensi absolut

Untuk deret geometri dengan rasio $-r$, $0<r<1$, nilai mutlak sukunya membentuk deret geometri positif dengan rasio $r$, yang konvergen. Maka deret aslinya konvergen **secara absolut**: jumlah nilai mutlak setiap sukunya berhingga.

Konvergensi bersyarat berbeda. Suatu deret konvergen bersyarat jika deret aslinya konvergen tetapi deret nilai mutlaknya divergen.

Pertimbangkan contoh harmonik berselang-seling:

```math
1-\frac12+\frac13-\frac14+\cdots.
```

Untuk jumlah parsial genap, setiap pasangan memberi nilai positif:

```math
A_{2m}=\sum_{j=1}^m\left(\frac1{2j-1}-\frac1{2j}\right).
```

Ketika $m$ bertambah, jumlah genap tidak menurun.

Jumlah parsial ganjil berikutnya adalah $A_{2m+1}=A_{2m}+1/(2m+1)$. Barisan jumlah ganjil tidak menaik karena perubahan dari satu indeks ganjil ke indeks ganjil selanjutnya adalah $-1/(2m+2)+1/(2m+3)<0$.

Kedua barisan tetap berurutan, setiap jumlah genap paling tinggi satu, dan setiap jumlah ganjil tidak kurang dari jumlah genap yang berdekatan. Dengan teorema barisan monoton terbatas (yang sudah diperkenalkan pada bagian konvergensi awal), masing-masing mempunyai limit.

Selisih antara jumlah ganjil dan genap yang terkait adalah $1/(2m+1)$, yang menuju nol. Jadi kedua limit sama dan seluruh deret konvergen.

Kita tidak perlu mencari nilai tepat limit tersebut sekarang. Ketika semua tanda diganti positif, deret menjadi harmonik yang divergen. Maka ini contoh konvergensi bersyarat.

Aturan pengelompokan harus menghormati urutan suku. Kita hanya membandingkan jumlah parsial genap dan ganjil yang dibentuk secara berurutan, bukan menyusun ulang suku-suku tak hingga menurut selera. Analisis perubahan urutan pada deret tak hingga akan ditempatkan pada bagian deret yang lebih lanjut.

## 5. Deret harmonik dengan digit yang dihilangkan

**Kredit sumber:** R3 Preliminary Chapter 2 hlm. 25. Sumber melaporkan bahwa menghapus semua penyebut yang memuat digit tertentu mengubah deret harmonik menjadi deret konvergen. Kita membuktikan hasilnya dan memperluasnya melalui penghitungan digit, tanpa menyalin tabel pendekatan numerik sumber.

### 5.1 Mengapa jenis penghapusan penting?

Dua deret berikut terdengar mirip:

- menghapus semua penyebut genap dari deret harmonik;
- menghapus semua penyebut yang mengandung digit tujuh, pada posisi mana pun.

Tetapi efeknya berbeda. Deret penyebut ganjil tetap divergen, seperti yang baru dibuktikan. Deret tanpa digit tujuh konvergen. Kita akan mengukur perbedaan tersebut melalui penghitungan banyak penyebut dalam setiap kelompok panjang digit.

### 5.2 Menghitung penyebut dengan tepat k digit

Gunakan sistem basis sepuluh dan abaikan bilangan nol sebagai penyebut.

Pada bilangan asli dengan tepat $k$ digit, digit pertama tidak boleh nol. Jika digit tujuh juga dilarang, digit pertama memiliki delapan pilihan: sembilan digit bukan nol dikurangi tujuh.

Untuk setiap dari $k-1$ posisi lainnya, terdapat sembilan pilihan (semua digit kecuali tujuh).

Maka banyak bilangan dengan tepat $k$ digit dan tanpa digit tujuh adalah:

```math
8\cdot9^{k-1}.
```

Setiap penyebut dalam kelompok itu paling kecil $10^{k-1}$, sehingga setiap suku kebalikannya paling besar $10^{-(k-1)}$.

Karena itu jumlah suku untuk kelompok tersebut paling besar:

```math
8\cdot9^{k-1}\cdot10^{-(k-1)}
=8\left(\frac9{10}\right)^{k-1}.
```

### 5.3 Konvergensi dan batas ekor

Susun suku-suku yang dipertahankan menurut urutan penyebut yang semakin besar. Semua suku positif, sehingga jumlah parsial tidak menurun.

Jumlah semua kelompok digit dibatasi oleh deret geometri:

```math
\sum_{k=1}^{\infty}8(9/10)^{k-1}
=\frac8{1-9/10}=80.
```

Jadi setiap jumlah parsial dibatasi di atas oleh 80. Dengan teorema monoton terbatas, deret tanpa digit tujuh konvergen.

Bilangan 80 adalah **batas atas kasar**, bukan nilai tepat dari deret. Kita mengganti setiap penyebut dalam kelompok dengan penyebut terkecil yang mungkin, sehingga sebagian besar suku asli lebih kecil daripada batas yang digunakan.

Jika kita menyelesaikan semua kelompok yang memiliki paling banyak $K$ digit, ekor yang tersisa paling besar:

```math
\sum_{k=K+1}^{\infty}8(9/10)^{k-1}
=80(9/10)^K.
```

Ini memberi jaminan praktis. Untuk suatu toleransi tertentu, pilih $K$ cukup besar agar batas tersebut kurang dari toleransi. Metode mungkin sangat konservatif, tetapi ia menjamin galat tanpa perlu mengetahui nilai tepat seluruh jumlah.

### 5.4 Digit nol adalah kasus berbeda dalam penghitungan

Jika digit nol dilarang, digit pertama masih memiliki sembilan pilihan (satu hingga sembilan), dan tiap digit selanjutnya juga sembilan pilihan.

Maka banyak penyebut dengan tepat $k$ digit tanpa nol adalah $9\cdot9^{k-1}$. Batas jumlahnya menjadi $9(9/10)^{k-1}$ dan batas seluruh deret 90.

Ini tidak bertentangan dengan konvergensi untuk digit bukan nol. Perbedaan berasal dari aturan digit pertama.

### 5.5 Perluasan ke basis lain dan lebih dari satu digit terlarang

Dalam basis bulat $b\ge2$, jika satu digit bukan nol dilarang, digit pertama mempunyai $b-2$ pilihan. Setiap posisi lainnya mempunyai $b-1$ pilihan.

Untuk penyebut dengan tepat $k$ digit basis $b$, minimal penyebutnya $b^{k-1}$. Maka batas jumlah kelompoknya adalah:

```math
(b-2)\left(\frac{b-1}{b}\right)^{k-1}.
```

Karena rasio $(b-1)/b<1$, jumlah kelompok mempunyai batas berhingga. Jika $b=2$ dan digit satu dilarang, tidak ada penyebut positif yang tersisa, sehingga jumlahnya nol; rumus jumlah pilihan sesuai dengan kasus ini.

Jika digit nol dilarang, digit pertama dan semua posisi lain mempunyai $b-1$ pilihan; konstanta di depan berubah, tetapi rasio tetap kurang dari satu.

Kita juga dapat menghapus lebih dari satu digit. Dalam desimal, jika digit dua dan lima dilarang, terdapat tujuh pilihan untuk digit pertama dan delapan untuk setiap posisi berikutnya. Deret batasnya $7(8/10)^{k-1}$ dengan jumlah 35.

Secara umum, semakin sedikit digit yang diizinkan, semakin kecil laju pertumbuhan jumlah penyebut per panjang digit. Penghitungan ini adalah alasan matematis mengapa penghapusan berdasarkan digit dapat memengaruhi konvergensi dengan cara berbeda dari sekadar menghapus penyebut genap.

## 6. Jumlah geometri berbobot tanpa turunan

**Kredit sumber:** R7 II §2 artikel 3 hlm. 63–66, khususnya latihan 4–5 hlm. 66, serta R3 Preliminary Chapter 2 hlm. 29 (PDF 36). Sumber memperlihatkan bagaimana pembobotan linear dapat diselesaikan melalui pergeseran dan penjumlahan. Kita menggunakan identitas berhingga dan batas ekor agar pembuktian tidak mengasumsikan jumlah yang sedang dicari.

Deret berikut bukan deret geometri biasa:

```math
1+2q+3q^2+4q^3+\cdots.
```

Walaupun ada faktor $q^k$, koefisiennya juga bertambah dengan indeks. Mari kita turunkan hasilnya tanpa diferensiasi.

### 6.1 Identitas berhingga dengan koefisien yang bertambah

Definisikan:

```math
W_N=1+2q+3q^2+\cdots+(N+1)q^N.
```

Perkalian jumlah ini dengan $q$:

```math
qW_N=q+2q^2+3q^3+\cdots+(N+1)q^{N+1}.
```

Kurangkan suku yang memiliki pangkat sama. Pada setiap pangkat dari satu hingga $N$, koefisien hanya berbeda satu. Maka:

```math
(1-q)W_N=1+q+q^2+\cdots+q^N-(N+1)q^{N+1}.
```

Jika $q\ne1$, gunakan jumlah geometri berhingga:

```math
(1-q)W_N=\frac{1-q^{N+1}}{1-q}-(N+1)q^{N+1}.
```

Kalikan kedua ruas dengan $1-q$ dan bagi untuk memperoleh:

```math
\boxed{
W_N=\frac{1-(N+2)q^{N+1}+(N+1)q^{N+2}}{(1-q)^2}.
}
```

Semua manipulasi terjadi pada polinomial dan jumlah berhingga, sehingga sah sebelum kita berbicara tentang konvergensi.

### 6.2 Apakah faktor N dapat mengalahkan pangkat yang mengecil?

Kita telah membuktikan $|q|^n$ menuju nol untuk $|q|<1$. Tetapi di sini kita masih memiliki faktor indeks yang membesar. Kita harus membuktikan bahwa $n|q|^n$ juga menuju nol.

Jika $q=0$, hasil langsung. Untuk $0<|q|<1$, tulis $|q|=1/(1+p)$ dengan $p>0$.

Untuk bilangan asli $n\ge2$, teorema binomial memberi:

```math
(1+p)^n\ge\binom n2p^2
=\frac{n(n-1)}2p^2.
```

Karena ruas kanan positif:

```math
n|q|^n
=\frac{n}{(1+p)^n}
\le\frac{2}{(n-1)p^2}.
```

Ruas kanan mendekati nol. Maka $n|q|^n\to0$. Bukti ini menunjukkan mekanisme eksplisit mengapa pertumbuhan linear pada koefisien kalah dari peluruhan geometri.

Dalam hasil untuk $W_N$, suku $(N+2)q^{N+1}$ menuju nol karena $(N+2)=(N+1)+1$ dan kedua komponen yang terkait pangkat tersebut menuju nol. Hal yang sama berlaku bagi $(N+1)q^{N+2}$.

Akibatnya:

```math
\boxed{\sum_{k=0}^{\infty}(k+1)q^k
=\frac1{(1-q)^2},\qquad |q|<1.}
```

### 6.3 Batas mutlak ekor deret berbobot

Dari rumus eksak jumlah parsial:

```math
W-W_N
=\frac{(N+2)q^{N+1}-(N+1)q^{N+2}}{(1-q)^2}.
```

Oleh sebab itu:

```math
|W-W_N|
\le
\frac{(N+2)|q|^{N+1}+(N+1)|q|^{N+2}}{|1-q|^2}.
```

Kita dapat pula membatasi jumlah seluruh nilai mutlak ekor melalui rumus positif.

Tuliskan $r=|q|<1$. Ekor setelah $W_N$ adalah suku berindeks $N+1$ dan seterusnya. Pindahkan indeks dengan $k=N+1+j$:

```math
\sum_{k=N+1}^{\infty}(k+1)r^k
=r^{N+1}\sum_{j=0}^{\infty}(N+2+j)r^j.
```

Karena jumlah $\sum r^j=1/(1-r)$ dan $\sum jr^j=r/(1-r)^2$ (menggeser indeks pada rumus berbobot yang telah terbukti), maka:

```math
\boxed{
\sum_{k=N+1}^{\infty}(k+1)r^k
=r^{N+1}
\left(\frac{N+2}{1-r}
+\frac r{(1-r)^2}\right).
}
```

Semua deret di sini sudah terbukti konvergen; penggeseran indeks hanya memindahkan batas awal daftar suku dan dapat dibaca melalui jumlah parsial.

Ini merupakan batas yang pasti bagi galat deret dengan rasio $q$, baik positif maupun negatif, karena nilai mutlak dari jumlah ekor tidak melebihi jumlah nilai mutlak ekornya.

### 6.4 Mengubah koefisien tanpa memulai dari awal

Ambil:

```math
\sum_{k=0}^{\infty}(3k+2)\left(\frac14\right)^k.
```

Karena $3k+2=3(k+1)-1$, gunakan gabungan formula berbobot dan formula geometri biasa:

```math
\begin{aligned}
S&=\frac3{(1-1/4)^2}-\frac1{1-1/4}\\
&=\frac{16}{3}-\frac43=4.
\end{aligned}
```

Kombinasi linear deret ini sah karena kedua deret pembentuk telah terbukti konvergen; pada setiap jumlah parsial kita dapat menerapkan distributivitas, kemudian mengambil limit.

Untuk deret berbobot dengan rasio negatif, misalnya:

```math
\sum_{k=0}^{\infty}(k+1)(-1/3)^k,
```

gunakan bentuk yang sama dengan $q=-1/3$. Hasilnya $1/(4/3)^2=9/16$. Nilai mutlak sukunya menghasilkan deret berbobot dengan $r=1/3$, yang sudah kita buktikan konvergen. Jadi deret ini konvergen absolut walaupun tandanya berganti.

### 6.5 Hubungan dengan latihan limit aljabar R7

Pada akhir pembahasan geometri, R7 hlm. 66 juga memberikan keluarga latihan limit rasio polinomial dan jumlah pangkat yang dinormalisasi. Mereka berkaitan dengan dominasi pangkat yang kita pelajari sebelumnya, bukan deret tak hingga dengan suku individu.

Contoh dengan konstanta yang berbeda:

```math
\frac{2n^2+3n-1}{n^2+5}\to2.
```

Bagi pembilang dan penyebut dengan $n^2$ untuk melihat bahwa bagian berpangkat lebih rendah cenderung nol, sedangkan penyebut hasil pembagian menuju satu dan akhirnya bukan nol.

Contoh lain, gunakan formula jumlah pangkat yang sudah dibuktikan melalui induksi pada bagian sebelumnya:

```math
\frac{\sum_{k=1}^n k}{n^2}=\frac{1+1/n}{2}\to\frac12,
```

```math
\frac{\sum_{k=1}^n k^2}{n^3}
=\frac{(1+1/n)(2+1/n)}6\to\frac13,
```

```math
\frac{\sum_{k=1}^n k^3}{n^4}
=\frac{(1+1/n)^2}{4}\to\frac14.
```

Kita menuliskan hasil tersebut sebagai limit barisan **jumlah yang dinormalisasi**. Ia tidak berarti deret $1+2+3+\cdots$ mempunyai jumlah $1/2$, atau deret pangkat lain konvergen. Faktor normalisasi mengubah masalah matematis yang sedang diteliti.

Bentuk limit ini juga memberi persiapan untuk jumlah yang muncul pada kalkulus integral, tetapi kita tidak mengklaim telah membuktikan hubungan tersebut di sini.

## 7. Latihan bertahap

Untuk soal toleransi, pertahankan perbedaan antara  $N$ sebagai indeks terakhir dan jumlah suku yang dihitung. Untuk desimal berulang, catat panjang blok termasuk nol di depannya.

### A — deret geometri dan galat

1. Jumlahkan $\sum_{k=0}^{\infty}5(1/4)^k$.
2. Jumlahkan $3-1+1/3-1/9+\cdots$.
3. Jumlahkan $\sum_{k=1}^{\infty}2(1/5)^k$ dengan memperhatikan indeks awal.
4. Apakah deret $4+4+4+\cdots$ mempunyai jumlah real berhingga?
5. Tentukan apakah deret $2-2+2-2+\cdots$ konvergen, dengan memeriksa jumlah parsial.
6. Untuk $q=-3/5$, gunakan $p=1/|q|-1$ dan batas Bernoulli guna membuktikan $q^n\to0$.
7. Untuk deret $\sum_{k=0}^{\infty}4(1/2)^k$, tulis galat eksak setelah indeks $N$.
8. Dari soal 7, temukan indeks yang cukup agar galat kurang dari $0.02$.
9. Jumlahkan $\sum_{k=0}^{\infty}7(-1/4)^k$ dan hitung besar galat setelah indeks tiga.
10. Mengapa kita tidak boleh membuktikan deret geometri tak hingga dengan langsung menamai seluruh deret $S$ lalu menggesernya tanpa memastikan konvergensi?

### B — desimal, basis, dan interpretasi gerak

11. Ubah $0.\overline{42}$ menjadi pecahan sederhana.
12. Ubah $0.\overline{006}$ menjadi pecahan sederhana.
13. Ubah $0.2\overline7$ menjadi pecahan sederhana.
14. Ubah $1.04\overline{12}$ menjadi pecahan atau bentuk jumlah pecahan eksak.
15. Buktikan melalui deret geometri bahwa $0.4999\ldots=0.5$.
16. Tentukan apakah pecahan $9/250$, $11/60$, dan $5/16$ mempunyai desimal berhingga.
17. Lakukan pembagian panjang untuk $1/11$ dan tunjukkan pengulangan sisa.
18. Ubah $0.\overline{21}_3$ menjadi pecahan biasa.
19. Benda bergerak sepanjang 24 meter dengan kecepatan konstan empat meter per detik. Bagilah lintasan menjadi separuh, separuh sisa, dan seterusnya. Jumlahkan waktu pada bagian-bagian tersebut.
20. Pada soal 19, jika ada jeda setengah detik setelah setiap bagian, apakah total waktu tetap berhingga?
21. Bola dijatuhkan dari delapan meter dan tiap tinggi pantul adalah seperempat tinggi sebelumnya. Tentukan panjang lintasan total ideal.
22. Suatu indikator berganti keadaan pada interval waktu $2,1,1/2,1/4,\ldots$ detik. Hitung total waktu dan jelaskan apakah keadaan indikator pada waktu limit otomatis diketahui.

### C — harmonik dan digit dihilangkan

23. Tunjukkan jumlah suku harmonik untuk penyebut 9 sampai 16 sedikitnya $1/2$.
24. Dengan pengelompokan hingga indeks $2^m$, temukan $m$ yang cukup untuk menjamin $H_{2^m}>10$.
25. Buktikan deret $\sum_{n=1}^{\infty}1/(3n)$ divergen.
26. Buktikan deret $\sum_{n=1}^{\infty}1/(3n-2)$ divergen dengan pembandingan langsung.
27. Dari definisi konvergensi jumlah parsial, buktikan bahwa suku harus menuju nol.
28. Berikan dua contoh deret berbeda yang sukunya menuju nol tetapi hanya salah satunya konvergen. Jelaskan alasannya.
29. Jelaskan mengapa deret harmonik berselang-seling bukan contoh konvergensi absolut.
30. Hitung banyak bilangan asli yang mempunyai tepat tiga digit dan tidak memuat digit enam.
31. Untuk deret harmonik yang membuang penyebut yang mengandung digit enam, berikan batas atas bagi kelompok tiga digit.
32. Untuk deret yang membuang penyebut dengan digit nol, berikan batas atas kasar bagi seluruh deret.
33. Dalam basis lima, bila digit dua dilarang, berapa banyak penyebut positif dengan tepat $k$ digit? Berikan batas jumlah kelompok dan simpulkan konvergensi.
34. Untuk desimal yang melarang digit satu dan delapan sekaligus, berikan batas atas kasar bagi seluruh deret kebalikan penyebut yang diizinkan.

### D — deret berbobot dan batas ekor

35. Jumlahkan $\sum_{k=0}^{\infty}(k+1)(1/3)^k$.
36. Jumlahkan $\sum_{k=0}^{\infty}(k+1)(-1/2)^k$.
37. Jumlahkan $\sum_{k=1}^{\infty}k(1/5)^k$.
38. Jumlahkan $\sum_{k=0}^{\infty}(2k+5)(1/3)^k$.
39. Untuk $q=1/2$, hitung galat eksak $W-W_N$ saat $N=4$.
40. Untuk deret berbobot dengan $q=-1/4$, hitung batas jumlah nilai mutlak ekor setelah indeks $N=3$.
41. Gunakan suku binomial berderajat dua untuk membuktikan $n(4/5)^n\to0$.
42. Tentukan limit $\bigl(\sum_{k=1}^n 3k^2\bigr)/n^3$. Jelaskan mengapa hasilnya bukan jumlah deret $3+12+27+\cdots$.

## 8. Pembahasan latihan

### A

1. Suku awal lima, rasio $1/4$. Jumlah $5/(1-1/4)=20/3$.
2. Suku awal tiga, rasio $-1/3$. Jumlah $3/(1+1/3)=9/4$.
3. Indeks mulai satu, sehingga suku awal $2/5$. Jumlah $(2/5)/(1-1/5)=1/2$.
4. Jumlah parsial pada indeks $N$ adalah $4(N+1)$, yang tumbuh tanpa batas. Jadi divergen.
5. Jumlah parsial bergantian antara dua dan nol, sehingga tidak ada satu limit real.
6. $p=5/3-1=2/3$. Bernoulli memberi $|q|^n\le1/(1+(2/3)n)$, yang menuju nol. Karena $|q^n|=|q|^n$, pangkat asal juga menuju nol.
7. Jumlah lengkap delapan. Galat setelah indeks $N$ adalah $8(1/2)^{N+1}$.
8. Untuk $N=8$, galat $8/512=1/64=0.015625<0.02$. Jadi jumlah sembilan suku cukup.
9. Jumlah $7/(1+1/4)=28/5$. Setelah indeks tiga, besar galat $(28/5)(1/4)^4=7/320$.
10. Jika deret belum terbukti konvergen, simbol $S$ belum tentu merujuk pada bilangan real berhingga. Menggeser atau mengurangkan “jumlah” yang tidak ada bukan operasi yang dibenarkan. Gunakan jumlah parsial berhingga, baru ambil limit dengan batas yang sah.

### B

11. $42/99=14/33$.
12. Panjang blok tiga, sehingga $6/999=2/333$.
13. $2/10+10^{-1}(7/9)=1/5+7/90=25/90=5/18$.
14. Pisahkan bagian bulat, awalan, dan blok berulang: $1+4/100+(1/100)(12/99)=1+1/25+1/825$. Ini sama dengan $859/825$.
15. Bagian awal $4/10$ dan ekor $\sum_{k=2}^{\infty}9/10^k=(9/100)/(1-1/10)=1/10$. Jumlahnya $5/10=0.5$.
16. $9/250$ sudah sederhana dan $250=2\cdot5^3$, sehingga berhingga. $11/60$ sudah sederhana dengan faktor tiga pada penyebut, sehingga tidak berhingga. $5/16$ mempunyai penyebut $2^4$, sehingga berhingga.
17. Mula-mula $10=0(11)+10$, lalu $100=9(11)+1$. Sisa satu kembali seperti keadaan awal. Digit nol dan sembilan berulang, sehingga $1/11=0.\overline{09}$.
18. Blok $21$ dalam basis tiga bernilai $2(3)+1=7$. Penyebut $3^2-1=8$. Maka nilai $7/8$.
19. Bagian pertama panjang 12 meter, sehingga waktu tiga detik. Rasio waktu selanjutnya $1/2$. Jumlah $3/(1-1/2)=6$ detik.
20. Tidak. Jumlah jeda setelah $N$ tahap adalah $N/2$ detik, yang tidak terbatas, walaupun jumlah durasi bergerak berhingga.
21. $D=H(1+q)/(1-q)=8(5/4)/(3/4)=40/3$ meter.
22. Jumlah waktu $2/(1-1/2)=4$ detik. Tetapi keadaan berganti terus, sehingga tidak mempunyai limit yang ditentukan oleh jadwal tersebut. Diperlukan aturan tambahan untuk memberi keadaan pada waktu tepat empat detik.

### C

23. Ada delapan suku dan setiap suku sedikitnya $1/16$. Jumlahnya sedikitnya $8/16=1/2$.
24. Batas $1+m/2$. Supaya lebih besar dari sepuluh, pilih $m=19$; batas menjadi $10.5$. Indeks $2^{19}$ cukup menurut batas ini.
25. Jumlah parsialnya $(1/3)H_N$. Karena $H_N$ tidak terbatas, kelipatan positifnya juga tidak terbatas.
26. Untuk $n\ge1$, $3n-2<3n$, sehingga $1/(3n-2)>1/(3n)$. Jumlah pembanding divergen, maka jumlah asli juga tidak terbatas.
27. Jika $S_n\to S$, maka $S_{n-1}\to S$. Untuk toleransi $\varepsilon$, pilih indeks cukup besar agar kedua selisih dari $S$ kurang dari $\varepsilon/2$. Ketaksamaan segitiga memberi $|a_n|=|S_n-S_{n-1}|<\varepsilon$, sehingga suku menuju nol.
28. Deret $\sum_{n=1}^{\infty} 1/2^n$ dan $\sum_{n=1}^{\infty}1/n$ sama-sama memiliki suku menuju nol. Yang pertama geometri dengan rasio setengah sehingga konvergen; yang kedua divergen melalui pengelompokan dyadik.
29. Nilai mutlak suku dari harmonik berselang-seling adalah $1/n$. Deret nilai mutlak itu divergen, sementara deret asli konvergen karena pasangan jumlah parsial genap dan ganjil monoton terbatas dengan selisih menuju nol.
30. Digit pertama delapan pilihan, dua digit berikutnya masing-masing sembilan pilihan. Jumlah $8\cdot9^2=648$ bilangan.
31. Setiap penyebut tiga digit sedikitnya 100, maka jumlah kelompok dibatasi $648/100=6.48$.
32. Batas jumlah kelompok panjang $k$ ialah $9(9/10)^{k-1}$; jumlah batas geometri $9/(1-0.9)=90$.
33. Digit pertama punya tiga pilihan, setiap digit berikutnya empat. Jumlah penyebut $3\cdot4^{k-1}$. Setiap penyebut sedikitnya $5^{k-1}$, sehingga kelompoknya dibatasi $3(4/5)^{k-1}$. Semua kelompok dibatasi jumlah geometri 15, sehingga deret konvergen.
34. Digit pertama punya tujuh pilihan, setiap posisi berikutnya delapan. Batas kelompok $7(8/10)^{k-1}$, sehingga batas seluruh deret $7/(1-0.8)=35$.

### D

35. $1/(1-1/3)^2=9/4$.
36. $1/(1+1/2)^2=4/9$. Deret nilai mutlak juga konvergen.
37. Dari $\sum_{j=0}^{\infty}(j+1)q^j=1/(1-q)^2$, kalikan $q$ dan gunakan indeks $k=j+1$. Maka $\sum_{k=1}^{\infty}kq^k=q/(1-q)^2$. Untuk $q=1/5$, hasil $(1/5)/(4/5)^2=5/16$.
38. $2k+5=2(k+1)+3$. Jumlah $2/(1-1/3)^2+3/(1-1/3)=9/2+9/2=9$.
39. Jumlah penuh $W=4$. Rumus galat memberi:

```math
   W-W_4=\frac{6(1/2)^5-5(1/2)^6}{(1/2)^2}
   =\frac7{16}.
```

   Ini galat tepat, bukan sekadar batas.
40. Ambil $r=1/4$. Ekor mutlak:

```math
   r^4\left(\frac5{1-r}+\frac r{(1-r)^2}\right)
   =\frac1{256}\left(\frac{20}{3}+\frac49\right)
   =\frac1{36}.
```

   Karena ini jumlah nilai mutlak ekor, besar galat deret bertanda tidak melebihi $1/36$.
41. Tulis $4/5=1/(1+1/4)$. Binomial memberi $(1+1/4)^n\ge n(n-1)/32$, sehingga $n(4/5)^n\le32/(n-1)$ untuk $n\ge2$. Batas menuju nol.
42. Formula jumlah kuadrat memberi $3\sum k^2/n^3=(1+1/n)(2+1/n)/2$, yang menuju satu. Deret $\sum 3k^2$ tanpa faktor normalisasi justru mempunyai suku yang tidak menuju nol, sehingga divergen.

## 9. Evaluasi mandiri PC 10.1 C

1. Untuk $|q|<1$, buktikan formula $\sum_{k=0}^{\infty}aq^k=a/(1-q)$ melalui jumlah parsial dan batas toleransi. Tangani $q=0$ atau $a=0$ secara langsung jika diperlukan.
2. Tentukan jumlah $\sum_{k=0}^{\infty}9(-1/3)^k$ dan indeks yang cukup agar galat kurang dari $0.001$.
3. Ubah $0.45\overline{06}$ menjadi pecahan eksak. Pertahankan nol pertama pada blok berulang.
4. Buktikan setiap pecahan rasional mempunyai ekspansi yang akhirnya periodik pada basis bulat $b\ge2$. Gunakan sisa pembagian yang mungkin muncul.
5. Buktikan $0.24999\ldots=0.25$ tanpa menggunakan pendekatan desimal sebagai bukti kesamaan.
6. Sebuah bola dilepas dari lima meter dan rasio tinggi pantulan $3/5$. Hitung total panjang lintasan ideal. Jika tiap benturan menambahkan jeda tetap sepersepuluh detik, apa yang dapat kita simpulkan tentang waktu ideal total pada skenario tak hingga pantulan itu?
7. Buktikan deret harmonik ganjil divergen dengan membandingkannya terhadap deret harmonik, dan jelaskan mengapa fakta bahwa sukunya menuju nol tidak cukup.
8. Pada deret kebalikan bilangan bulat positif, semua penyebut yang memuat digit tiga dihapus. Buktikan konvergensinya dengan mengelompokkan menurut panjang desimal dan tuliskan batas ekor setelah semua penyebut paling banyak $K$ digit telah dijumlahkan.
9. Buktikan formula berbobot $\sum_{k=0}^{\infty}(k+1)q^k=1/(1-q)^2$ melalui identitas jumlah berhingga. Jelaskan alasan faktor indeks dikali pangkat kecil menuju nol.
10. Hitung $\sum_{k=0}^{\infty}(4k+3)(-1/2)^k$, dan jelaskan mengapa kombinasi aljabarnya sah serta apakah deret konvergen absolut.

## 10. Kunci evaluasi dan gerbang penguasaan

1. Jumlah parsial $S_N=a(1-q^{N+1})/(1-q)$, karena pengurangan $S_N-qS_N$ membatalkan suku tengah. Untuk $0<|q|<1$, tulis $|q|=1/(1+p)$ dengan $p>0$. Bernoulli memberi $|q|^{N+1}\le1/(1+(N+1)p)\to0$. Galat terhadap $a/(1-q)$ adalah $|a||q|^{N+1}/|1-q|$, yang dapat dibuat lebih kecil dari setiap $\varepsilon>0$. Jika $q=0$, deret hanya memiliki suku awal yang mungkin bukan nol; jika $a=0$, semua suku nol. Jadi formula berlaku tanpa operasi tak berhingga yang belum dijamin.
2. Jumlah $9/(1+1/3)=27/4$. Galat setelah indeks $N$ ialah $(27/4)(1/3)^{N+1}$. Pilih $N=8$, memberi galat $27/(4\cdot3^9)=1/2916<0.001$. Sembilan suku cukup.
3. Bagian awal $45/100$. Blok $06$ panjang dua dan bernilai enam, dimulai setelah dua digit. Maka:

```math
   0.45\overline{06}=\frac{45}{100}+\frac1{100}\frac6{99}
   =\frac{1487}{3300}.
```

4. Untuk pecahan dengan penyebut $q>0$, setiap sisa pembagian posisi baru berada dalam $\{0,\ldots,q-1\}$. Digit berikut diperoleh dari membagi $br$ dengan $q$, sehingga sisa yang sama selalu melahirkan tahap berikutnya yang sama. Jika sisa nol, ekspansi dapat diperpanjang nol terus. Jika tidak, ada hanya $q-1$ kemungkinan sisa dan suatu sisa pasti terulang setelah berhingga banyak langkah. Maka digit selanjutnya berulang secara deterministis. Bagian bulat dan tanda tidak mengubah argumen ini.
5. $0.24999\ldots$ adalah $24/100+\sum_{k=3}^{\infty}9/10^k$. Ekor geometri tersebut bernilai $(9/1000)/(1-1/10)=1/100$. Jumlah $25/100=0.25$.
6. Total panjang ideal $5(1+3/5)/(1-3/5)=20$ meter. Namun jika ada jeda tetap $0.1$ detik pada setiap benturan dalam skenario tak hingga, jumlah jedanya tumbuh tanpa batas. Waktu total tidak berhingga meskipun jumlah panjang lintasan berhingga.
7. Karena $1/(2n-1)>1/(2n)$, jumlah parsial harmonik ganjil melebihi setengah jumlah parsial harmonik biasa. Yang terakhir tak terbatas dari pengelompokan pangkat dua, sehingga yang pertama juga tak terbatas. Konvergensi deret memerlukan suku menuju nol, tetapi kondisi itu bukan syarat cukup; contoh ini memenuhi syarat suku tetapi gagal konvergen.
8. Untuk kelompok $k$ digit tanpa tiga, banyak penyebutnya $8\cdot9^{k-1}$. Masing-masing paling kecil $10^{k-1}$, sehingga kelompoknya dibatasi $8(9/10)^{k-1}$. Jumlah semua kelompok dibatasi oleh deret geometri bernilai 80, dan jumlah parsial tidak menurun karena suku positif. Maka deret konvergen. Ekor sesudah kelompok $K$ paling besar $80(9/10)^K$.
9. Jika $W_N=\sum_{k=0}^N(k+1)q^k$, pengurangan $qW_N$ dari $W_N$ memberi $(1-q)W_N=\sum_{k=0}^Nq^k-(N+1)q^{N+1}$. Gunakan jumlah geometri berhingga untuk memperoleh $W_N=[1-(N+2)q^{N+1}+(N+1)q^{N+2}]/(1-q)^2$. Untuk $0<|q|<1$, tulis $|q|=1/(1+p)$, $p>0$. Suku binomial orde dua memberi $n|q|^n\le2/((n-1)p^2)\to0$. Maka semua suku koreksi pembilang hilang dalam limit, menghasilkan $1/(1-q)^2$. Kasus $q=0$ hanya memberi suku awal satu.
10. Gunakan $4k+3=4(k+1)-1$:

```math
    S=\frac4{(1+1/2)^2}-\frac1{1+1/2}
    =\frac{16}9-\frac23=\frac{10}9.
```

    Kedua deret pembentuk konvergen, sehingga linearitas jumlah parsial dan limit membenarkan operasi. Deret nilai mutlaknya $\sum(4k+3)(1/2)^k$ juga konvergen sebagai kombinasi deret berbobot dan geometri dengan rasio setengah. Jadi konvergensinya absolut.

Gerbang penguasaan:

- Dapat menjelaskan arti jumlah tak hingga melalui jumlah parsial dan membuktikan galatnya menuju nol.
- Dapat mengubah desimal berulang dengan prefiks menjadi pecahan, menjelaskan dua representasi endpoint, dan menunjukkan mekanisme sisa berhingga.
- Dapat membedakan jumlah jarak, jumlah waktu, dan limit keadaan dalam model Zeno atau pantulan.
- Dapat membuktikan divergensi harmonik dengan pengelompokan dan menyebut syarat suku menuju nol sebagai syarat perlu, bukan cukup.
- Dapat membuktikan konvergensi deret digit terhapus melalui penghitungan kelompok dan memberi batas ekor yang sah.
- Dapat menurunkan rumus berbobot dari penjumlahan berhingga, mengendalikan faktor indeks melalui binomial, dan membedakan konvergensi absolut serta bersyarat.

Jika belum dapat menjelaskan alasan tersebut, ulangi pembuktian terkait sebelum bergerak ke estimasi bilangan $e$, pecahan berlanjut, dan iterasi akar.

## 11. Atribusi, audit sumber, dan batas cakupan

- **R3:** Silvanus P. Thompson dan Martin Gardner, *Calculus Made Easy*, edisi perluasan 1998, Preliminary Chapter 2 hlm. cetak 18–29 (PDF 25–36), dibaca langsung sepenuhnya. Bagian konvergensi, Zeno, proses perubahan keadaan, harmonik, digit terhapus, desimal periodik, bola pantul dan deret berbobot menjadi landasan materi. Pembuktian batas digit, geometri dengan toleransi, pengelompokan divergensi, dan contoh numerik ditulis orisinal.
- **R7:** Richard Courant dan Herbert Robbins, direvisi Ian Stewart, *What Is Mathematics?*, edisi kedua, Oxford University Press, 1996. Bab II §2 telah diperiksa lengkap melalui OCR dari PDF asli 591 halaman, dengan halaman cetak 58–72 (PDF 83–97; halaman terakhir berbagi dengan §3). Formula latihan pada hlm. 66 diperiksa visual. Artikel 2–4 hlm. 61–68 tentang desimal, deret geometri, pangkat rasio kecil dengan Bernoulli, limit rasio, jumlah berbobot, dua representasi desimal, dan periodisitas melalui sisa menjadi sumber langsung bab ini. Artikel 1 tentang incommensurability dan artikel 5–6 tentang interval bersarang, potongan Dedekind dan barisan Cauchy telah dibaca, tetapi pendalaman fondasi tersebut tidak dinyatakan selesai di PC10.12; ia tetap menjadi lingkup PC11 yang relevan.
- **R7 VI §2:** hlm. 289–303 (PDF 314–328), telah diaudit sebelumnya melalui OCR dan pemeriksaan visual. Konvergensi, batas toleransi, monoton terbatas dan pendekatan numerik menjadi landasan. Pendalaman bilangan $e$, $\pi$, pecahan berlanjut dan iterasi akar dilanjutkan pada PC10.15–16.
- R3 hlm. 21–24 membahas sejarah infinitesimal serta analisis nonstandar. Kita mencatat perbedaan pendekatan, tetapi tidak mengklaim membuktikan teori analisis nonstandar. Pendekatan bab ini menggunakan limit dalam bilangan real standar.
- Semua contoh, formula yang diturunkan langkah demi langkah, tabel penalaran, latihan, dan pembahasan dibuat secara orisinal; tidak ada reproduksi soal, tabel angka, atau isi bacaan yang lengkap.

Bab ini memperkenalkan konvergensi bersyarat dengan contoh harmonik berselang-seling, tetapi tidak mengklaim menuntaskan seluruh uji deret atau teori perubahan urutan suku. Materi itu tetap membutuhkan pembahasan tersendiri ketika mencapai deret tak hingga pada kalkulus.
