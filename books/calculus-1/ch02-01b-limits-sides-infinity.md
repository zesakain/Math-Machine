# Bab CI 2.1 B — Limit trigonometri, satu sisi, dan tak hingga

## 2.1 B.1 Mulai dari pertanyaan yang berbeda

Pada bagian sebelumnya, kita telah menetapkan makna limit berhingga dengan lingkungan berlubang dan $\varepsilon$–$\delta$. Sekarang kita memperluas metode itu. Kita akan menemukan limit yang bergantung pada geometri, fungsi yang sangat tidak teratur, dan perilaku ketika masukan atau keluaran membesar tanpa batas.

Seluruh argumen berikut mengasumsikan domain yang memuat titik-titik pendekatan yang relevan. Misalnya, untuk membahas limit kiri dan kanan bersama, titik yang sedang didekati merupakan titik akumulasi domain pada kedua sisi. Kita tidak menetapkan limit secara kosong ketika tidak ada titik domain yang mendekat.

## 2.1 B.2 Sudut dalam radian dan limit trigonometri

Kata *radian* berkaitan dengan Latin *radius*, jari-jari. Sudut $u$ dalam radian adalah perbandingan panjang busur terhadap jari-jari. Pada lingkaran satuan, panjang busur yang bersesuaian dengan sudut positif $u$ adalah $u$.

Ambil $0<u<\pi/2$. Dalam lingkaran satuan, misalkan $O$ pusat, $A=(1,0)$ dan $B=(\cos u,\sin u)$. Garis singgung vertikal di $A$ bertemu perpanjangan $OB$ di $C=(1,\tan u)$.

Segitiga $OAB$ termuat dalam juring $OAB$, yang pada gilirannya termuat di segitiga $OAC$. Bandingkan luas ketiganya.

```math
\frac12\sin u\le\frac12 u\le\frac12\tan u.
```

Di sini kita memakai rumus luas juring $u/2$ lingkaran satuan, yang sudah didasarkan pada pengukuran radian dalam geometri. Karena $\sin u>0$ dan $\cos u>0$, kita dapat membagi tanpa membalik tanda.

```math
\cos u\le\frac{\sin u}{u}\le1.
```

Kita perlu mengetahui $\cos u\to1$, bukan sekadar mengasumsikannya. Dari ketaksamaan di atas, $0\le\sin u\le u$. Dengan sifat ganjil sinus, $\lvert\sin u\rvert\le\lvert u\rvert$ untuk semua $u$ dekat nol. Maka dari identitas setengah sudut:

```math
0\le1-\cos u=2\sin^2(u/2)\le u^2/2.
```

Teorema apit memberikan $\cos u\to1$. Karena sinus ganjil, rasio $\sin u/u$ adalah fungsi genap pada $u\ne0$. Ketaksamaan yang sama berlaku dari kiri.

```math
\lim_{u\to0}\frac{\sin u}{u}=1.
```

Bukti ini tidak menggunakan turunan atau aturan L'Hôpital. Keduanya belum dibangun. Pemakaian radian menentukan angka 1. Apabila $v$ menyatakan derajat, maka

```math
\lim_{v\to0}\frac{\sin(\pi v/180)}{v}=\frac{\pi}{180}.
```

Satuan sudut adalah bagian dari asumsi model.

### Perubahan skala dan kuosien lain

Jika $c\ne0$ dan $F(u)/u\to L$, substitusi $u=cx$ mempertahankan pendekatan dua sisi ke nol.

```math
\frac{F(cx)}{x}=c\frac{F(cx)}{cx}\longrightarrow cL.
```

Untuk $c=0$, ruas kiri menjadi $F(0)/x$ jika $F(0)$ terdefinisi. Limitnya nol hanya jika $F(0)=0$; bila $F(0)$ tidak terdefinisi, ekspresi sendiri tidak sah. Bila $F(0)\ne0$, kedua arah berlainan tak hingga. Kita tidak boleh menerapkan rumus dengan pembagi $cx=0$.

Contoh menggunakan radian:

```math
\lim_{x\to0}\frac{\sin(5x)}{\sin(3x)}
=\frac53
```

Alasannya, pembilang dan penyebut dibagi dengan $x$, lalu gunakan limit skala dan aturan kuosien; limit penyebut setelah pembagian adalah 3, bukan nol.

Untuk ekspresi kosinus, kalikan sekawan atau gunakan identitas setengah sudut:

```math
\frac{1-\cos x}{x^2}
=\frac12\left(\frac{\sin(x/2)}{x/2}\right)^2
\longrightarrow\frac12.
```

Maka $(1-\cos x)/x\to0$. Demikian juga $\tan x/x=(\sin x/x)/\cos x\to1$.

Contoh bertingkat: jika $x\to2$,

```math
\frac{\sin(x^2-4)}{x-2}
=\frac{\sin(x^2-4)}{x^2-4}(x+2)
\longrightarrow4.
```

Pada lingkungan cukup kecil dan berlubang, $x\ne-2$ serta $x\ne2$, sehingga pembagian sah.

Dengan identitas penjumlahan sudut:

```math
\frac{\sin(a+h)-\sin a}{h}
=\sin a\frac{\cos h-1}{h}+\cos a\frac{\sin h}{h}.
```

Limitnya $\cos a$. Ini baru perhitungan limit yang kelak digunakan untuk membuktikan turunan sinus, bukan alasan untuk menggunakan aturan turunan sekarang. Contoh lain: $x\sin x/(1-\cos x)\to2$ dengan membagi pembilang dan penyebut oleh $x^2$.

### Lingkaran dan poligon

Poligon beraturan $n$ sisi terinskripsi pada lingkaran berjari-jari $r$ mempunyai sisi $2r\sin(\pi/n)$. Kelilingnya

```math
P_n=2nr\sin(\pi/n)=2\pi r\frac{\sin(\pi/n)}{\pi/n}.
```

Saat $n$ membesar, $P_n\to2\pi r$. Ini konsisten dengan ukuran lingkaran. Argumen geometri awal memakai ukuran busur dan luas juring yang telah diterima; jangan menganggap contoh poligon tadi merupakan pembuktian independen seluruh teori ukuran busur.

## 2.1 B.3 Osilasi dan dua cara untuk gagal

*Osilasi* berasal dari Latin *oscillare*, berayun. Fungsi yang berosilasi dapat mempunyai limit bila amplitudonya mengecil, atau tidak mempunyai limit bila perbedaan nilai bertahan.

Contoh pertama adalah $F(x)=\sin(2/x)$, untuk $x\ne0$. Untuk setiap bilangan bulat positif $n$, tentukan

```math
x_n=\frac2{\pi/2+2n\pi},
\qquad y_n=\frac2{3\pi/2+2n\pi}.
```

Kedua deret masukan menuju nol dari kanan, tetapi $F(x_n)=1$ dan $F(y_n)=-1$. Jika limit berhingga ada, kedua nilai harus menuju limit yang sama. Misalnya pilih $\varepsilon=1/2$; tidak ada satu interval keluaran sepanjang 1 yang memuat sekaligus 1 dan $-1$. Karena kedua jenis masukan dapat dibuat sedekat mungkin ke nol, negasi definisi limit terpenuhi.

Sebaliknya,

```math
-\lvert x\rvert^2\le x^2\sin(2/x)\le\lvert x\rvert^2.
```

Kedua pembatas menuju nol, sehingga fungsi yang diapit menuju nol. Secara umum, jika $g(x)\to0$ dan $\lvert h(x)\rvert\le M$ di sekitar berlubang, maka $\lvert g(x)h(x)\rvert\le M\lvert g(x)\rvert\to0$. Untuk $M>0$ ambil toleransi $\varepsilon/M$ bagi $g$; jika $M=0$ hasil langsung.

### Fungsi Dirichlet dan fungsi berbobot rasional

Kepadatan bilangan rasional dan irasional telah dibuktikan dalam Precalculus. Artinya setiap interval terbuka tidak kosong mengandung keduanya.

Fungsi Dirichlet (dinamai menurut matematikawan Peter Gustav Lejeune Dirichlet) mengambil dua nilai, misalnya 1 pada rasional dan 0 pada irasional. Di sekitar setiap titik, baik dari kiri maupun kanan, kedua nilai muncul. Dengan toleransi $1/3$, tidak ada bilangan $L$ yang dapat memenuhi $\lvert L-1\rvert<1/3$ dan $\lvert L\rvert<1/3$ sekaligus. Jadi tidak ada limit berhingga di setiap titik.

Tetapi fungsi $G(x)=x^2$ pada rasional dan $-x^2$ pada irasional mempunyai limit nol di nol, karena $\lvert G(x)\rvert=x^2$. Di titik $a\ne0$, nilai sepanjang masukan rasional mendekati $a^2$ dan sepanjang irasional mendekati $-a^2$; keduanya berbeda.

### Fungsi Thomae dan prinsip himpunan berhingga

Fungsi Thomae, dinamai menurut Carl Johannes Thomae, memberikan nilai nol pada irasional, dan pada rasional $p/q$ dalam bentuk paling sederhana dengan $q>0$ memberikan nilai $1/q$.

Pada interval terbatas, hanya ada sejumlah berhingga pecahan dengan penyebut tidak melebihi batas tetap. Alasannya: pilihan $q$ berhingga; untuk tiap $q$, pilihan bilangan bulat $p$ agar $p/q$ berada dalam interval juga berhingga.

Bukti $\lim_{x\to a}T(x)=0$ pada domain real:

1. Pilih lingkungan terbatas $[a-1,a+1]$ dan $\varepsilon>0$.
2. Ambil bilangan asli $N$ sehingga $1/N<\varepsilon$.
3. Daftar semua rasional di lingkungan itu dengan penyebut $q\le N$, selain $a$. Daftarnya berhingga.
4. Jika daftar tidak kosong, pilih $\delta$ sebagai minimum 1 dan jarak terkecil dari $a$ ke anggota daftar. Jika kosong, pilih $\delta=1$.
5. Untuk $0<\lvert x-a\rvert<\delta$, masukan tidak ada dalam daftar. Jika irasional, keluarannya nol. Jika rasional, penyebutnya $q>N$ sehingga $T(x)<1/N<\varepsilon$.

Nilai $T(a)$ sendiri dapat positif; limit berlubang tidak mengharuskannya sama dengan nol. Tidak diperlukan formula eksplisit untuk jarak minimum itu; argumen keberadaan sudah cukup.

Prinsip tersebut lebih umum. Misal $A_n$ adalah himpunan berhingga yang saling lepas dalam interval terbatas dan $H(x)=1/n$ pada $A_n$, nol di luar seluruhnya. Untuk $\varepsilon>0$, hanya gabungan berhingga $A_1,\ldots,A_N$ yang mungkin menimbulkan nilai di atas toleransi. Jauhi titik-titik itu selain $a$ dengan lingkungan berlubang yang cukup kecil. Maka $H(x)\to0$ untuk setiap titik akumulasi domain. Pernyataan tetap sah bagi bobot $w_n\to0$ yang dapat bertanda, menggunakan $\lvert w_n\rvert$.

## 2.1 B.4 Fungsi tangga dan digit: limit membutuhkan konvensi

Fungsi lantai (*floor*) $\lfloor x\rfloor$ adalah bilangan bulat terbesar yang tidak melebihi $x$. Dalam interval terbuka $(n,n+1)$, fungsi itu konstan $n$. Pada $n$ bulat, limit kiri $n-1$ dan limit kanan $n$. Maka limit dua sisi tidak ada.

Bagian pecahan $R(x)=x-\lfloor x\rfloor$ menuju 1 dari kiri dan 0 dari kanan di setiap bilangan bulat. Fungsi $\sqrt{R(x)}$ memiliki perilaku yang sama. Fungsi $\lfloor x\rfloor+\sqrt{R(x)}$ justru mempunyai limit dua sisi $n$ di bilangan bulat $n$: dari kiri, $n-1+\sqrt{1}=n$; dari kanan, $n+\sqrt{0}=n$.

Untuk fungsi $\lfloor 1/x\rfloor$, $x\ne0$, titik loncatan nonnol terjadi saat $1/x$ adalah bilangan bulat. Fungsi $1/x$ menurun pada masing-masing sisi nol. Karena itu arah loncatan fungsi lantai terbalik dibanding lantai langsung. Pada nol, belum ada limit berhingga.

Fungsi jarak menuju bilangan bulat terdekat $d(x)=\min_{n\in\mathbb Z}\lvert x-n\rvert$ memenuhi

```math
\lvert d(x)-d(y)\rvert\le\lvert x-y\rvert.
```

Buktinya: ambil bilangan bulat terdekat dengan $y$, sebut $k$. Maka $d(x)\le\lvert x-k\rvert\le\lvert x-y\rvert+d(y)$. Tukar $x,y$ untuk arah sebaliknya. Akibatnya $d$ mempunyai limit $d(a)$ di setiap titik $a$. Penjumlahan berhingga fungsi seperti $d(x)+\tfrac12d(2x)+\tfrac14d(4x)$ juga memenuhi aturan limit biasa, walau grafiknya berkali-kali membentuk sudut.

### Digit desimal

Pada $0<x<1$, desimal yang berakhir dengan nol atau sembilan berulang dapat menyatakan bilangan sama. Kita harus menetapkan satu representasi kanonik. Di sini gunakan representasi yang berakhir nol jika ada pilihan; konvensi Spivak memakai sembilan berulang. Fungsi digit bergantung pada konvensi tepat di titik batas desimal, tetapi limit berlubang fungsi berhingga-digit tidak bergantung pada nilai fungsi pada batas itu sendiri.

Digit tempat ke-$k$ setelah koma dapat diperoleh dari

```math
D_k(x)=\lfloor10^kx\rfloor-10\lfloor10^{k-1}x\rfloor.
```

Di setiap interval terbuka antara $j/10^k$ dan $(j+1)/10^k$, $D_k$ konstan. Pada batas interior $j/10^k$, digit kanan adalah sisa $j$ modulo 10; digit kiri adalah sisa $j-1$ modulo 10. Keduanya berbeda. Jadi limit kiri dan kanan ada tetapi tidak sama. Mengganti konvensi sembilan berulang mengubah nilai pada batas, bukan dua limit ini.

Penghitungan kemunculan digit mempunyai perilaku lain. Ambil digit target 6. Setiap interval terbuka memuat desimal dengan ekor tanpa 6 dan desimal dengan ekor berisi tak hingga 6. Mengapa? Ada interval prefiks desimal yang termuat dalam interval itu; setelah prefiks tetap, pilih ekor 444... atau 666.... Keduanya bukan desimal berakhir nol/sembilan.

Akibatnya indikator “digit 6 muncul tak hingga kali” tidak memiliki limit di setiap titik interior, bahkan satu sisi. Fungsi yang menghitung berapa kali 6 muncul jika jumlahnya berhingga, tetapi bernilai nol jika tak hingga, juga tidak memiliki limit. Kita dapat memilih nilai nol melalui ekor tak hingga, atau menambah jumlah kemunculan 6 sebanyak yang diinginkan sebelum ekor 444....

Fungsi indeks kemunculan pertama memiliki analisis lokal. Tetapkan $I(x)=n$ jika digit 6 pertama kali muncul pada posisi $n$, dan $I(x)=0$ jika tidak pernah muncul.

- Bila titik bukan batas desimal dan digit 6 sudah muncul dalam prefiks berhingga, ada lingkungan yang mempertahankan prefiks tersebut. Fungsi $I$ konstan di sana.
- Bila tidak pernah muncul, kita dapat membuat kemunculan pertama semakin jauh melalui prefiks makin panjang, dan juga memilih ekor tanpa 6. Tidak ada limit berhingga.
- Pada batas desimal, periksa prefiks dari sisi kiri (desimal sembilan berulang) dan kanan (nol berulang) secara terpisah. Bila masing-masing mengandung 6, limit sisi ialah indeks pertama pada prefiksnya; bila sisi tidak mengandung 6, titik-titik pendekatan dari sisi itu dapat memiliki indeks arbitrer besar dan juga nilai nol, sehingga limit sisi tak berhingga maupun berhingga gagal.

Contoh $x=0{,}36$. Dari kiri, prefiks menuju $0{,}35999\ldots$ tanpa 6, sedangkan dari kanan menuju $0{,}36000\ldots$. Jadi limit kanan $I=2$, sedangkan dari kiri tidak ada limit.

Sekarang definisikan pemotongan desimal $C(x)$ yang mengganti seluruh digit setelah 6 pertama dengan nol. Bila 6 tidak muncul, biarkan $C(x)=x$. Jika 6 telah muncul pada posisi $n$, nilai $C$ tetap di lingkungan yang mempertahankan prefiks sampai $n$. Bila tidak pernah muncul, kita dapat mempertahankan prefiks sepanjang $m$ pada titik nonbatas. Pemotongan yang terjadi setelah posisi $m$ hanya mengubah nilai kurang dari $10^{-m}$. Jadi limitnya $x$.

Di batas desimal, periksa dua prefiks kanonik tadi; bila salah satu mengandung 6 pada posisi pertama $n$, limit sisi adalah potongan prefiks itu, sedangkan bila tidak, limit sisi adalah titik batas sendiri. Dua limit dapat berbeda: pada $0{,}67$, dari kiri prefiks $0{,}66999\ldots$ dan dari kanan $0{,}67000\ldots$ keduanya memiliki 6 pertama pada tempat pertama sehingga kedua potongan bernilai $0{,}6$. Tetapi di $0{,}7$, dari kiri prefiks $0{,}69999\ldots$ terpotong menjadi $0{,}6$, dari kanan prefiks $0{,}70000\ldots$ tidak memuat 6 sehingga limitnya $0{,}7$.

Ini bukan upaya menggambar seluruh grafik digit secara mekanis. Kita mencari struktur lingkungan, membuktikan kestabilan prefiks atau menunjukkan pilihan ekor yang berbeda.

## 2.1 B.5 Limit satu sisi dan aturan transformasi

Limit kanan $L_+$ didefinisikan menggunakan $0<x-a<\delta$; limit kiri $L_-$ menggunakan $0<a-x<\delta$. Untuk masing-masing, syaratnya $\lvert f(x)-L_{\pm}\rvert<\varepsilon$ bagi setiap masukan domain yang memenuhi kondisi.

Jika limit dua sisi $L$ ada, definisi segera memberi kedua limit sisi bernilai $L$. Sebaliknya jika kedua limit sisi ada dan sama $L$, pilih $\delta=\min(\delta_+,\delta_-)$. Setiap $x$ dengan $0<\lvert x-a\rvert<\delta$ terletak pada salah satu sisi, sehingga memenuhi toleransi. Jadi limit dua sisi ada tepat bila kedua limit satu sisi ada dan sama (dengan syarat akumulasi kedua sisi tadi).

Bila $f$ didefinisikan hanya pada $[0,\infty)$, kita dapat membahas limit relatif domain di 0, sama dengan limit kanan. Kita tidak menyimpulkan adanya limit kiri dari definisi kosong.

**Transformasi.** Substitusi $x=-t$ memberikan korespondensi tepat $0<x<\delta$ dengan $-\delta<t<0$. Jadi $\lim_{x\to0^+}f(x)=L$ jika dan hanya jika $\lim_{t\to0^-}f(-t)=L$.

Demikian pula, syarat $0<\lvert x\rvert<\delta$ berubah menjadi $0<u<\delta$ ketika $u=\lvert x\rvert$. Semua $u$ positif kecil tercapai. Oleh sebab itu $\lim_{x\to0}f(\lvert x\rvert)=L$ setara dengan $\lim_{u\to0^+}f(u)=L$.

Untuk $u=x^2$, gunakan $\delta_x=\sqrt{\delta_u}$ pada arah pertama; pada arah balik pilih $x=\sqrt u$. Maka limit dua sisi $f(x^2)$ di nol setara dengan limit kanan $f(u)$ di nol, bukan limit dua sisi $f$.

Untuk $u=x^3$, kedua arah tercakup dan fungsi pemetaan memiliki invers akar kubik. Limit $f(x^3)$ di nol setara dengan limit dua sisi $f$. Translasi $u=x-a$ juga bijektif terhadap lingkungan berlubang yang bersesuaian.

**Nilai mutlak dan keterurutan.** Ketaksamaan terbalik segitiga $\big|\lvert f(x)\rvert-\lvert L\rvert\big|\le\lvert f(x)-L\rvert$ membuktikan limit nilai mutlak. Identitas $\max(f,g)=(f+g+\lvert f-g\rvert)/2$ dan $\min(f,g)=(f+g-\lvert f-g\rvert)/2$ memberi aturan limit maksimum dan minimum saat limit kedua fungsi ada.

Bila $f(x)\le g(x)$ di lingkungan berlubang dan kedua limit berhingga ada, limitnya juga terurut. Ketaksamaan ketat tidak harus bertahan: $0<x^2$ bagi $x\ne0$, tetapi limit keduanya nol.

Bila $L_-<L_+$, pilih toleransi $\eta=(L_+-L_-)/3$. Pada kedua sisi cukup dekat, $f(x)<L_-+\eta<L_+-\eta<f(y)$ untuk $x<a<y$. Ini adalah pemisahan nilai antarsisi. Konversnya salah: $f(x)=x$ di sekitar nol memiliki $f(x)<f(y)$ setiap $x<0<y$, tetapi kedua limit sama. Bahkan pemisahan urutan saja tidak menjamin tiap limit ada; misalnya nilai sisi kiri $-3+\sin(1/x)$ dan sisi kanan $3+\sin(1/x)$.

## 2.1 B.6 Masukan menuju tak hingga

Kata *infinity* berasal dari Latin *infinitus*, tidak terbatas. $\infty$ bukan bilangan real yang dapat disubstitusikan ke dalam polinom. Ungkapan $x\to+\infty$ berarti masukan positif semakin besar, bukan bahwa fungsi dievaluasi di sebuah titik bernama tak hingga.

Definisi $\lim_{x\to+\infty}f(x)=L$: untuk setiap $\varepsilon>0$ terdapat $M$ sehingga bagi semua $x>M$ dalam domain berlaku $\lvert f(x)-L\rvert<\varepsilon$. Domain harus tak terbatas ke kanan. Untuk $x\to-\infty$, pilih $M>0$ dengan syarat $x<-M$.

Contoh: untuk $k$ bulat positif, $\lim_{x\to+\infty}x^{-k}=0$ karena cukup pilih $M>\varepsilon^{-1/k}$. Untuk $\lvert x\rvert>M$ bukti yang sama memberi limit nol di arah negatif.

Aturan jumlah, produk, kuosien dan apit berlaku bagi limit berhingga di tak hingga, dengan memakai ambang terbesar dari masing-masing syarat, bukan radius terkecil. Batas hingga tidak otomatis terbukti hanya dari sebuah tabel angka yang besar.

### Fungsi rasional

Misalkan $P,Q$ polinom bukan nol berderajat $n,m$ dengan koefisien utama $a_n,b_m$ bukan nol. Untuk $x$ cukup jauh dari nol, pembagi $Q$ tidak nol (lihat bukti melalui normalisasi). Bagi polinom oleh pangkat terbesarnya.

```math
\frac{P(x)}{Q(x)}
=x^{n-m}\frac{a_n+a_{n-1}/x+\cdots+a_0/x^n}
{b_m+b_{m-1}/x+\cdots+b_0/x^m}.
```

Kuosien dinormalisasi menuju $a_n/b_m$ yang bukan nol; penyebut mendekati $b_m\ne0$ sehingga akhirnya tidak nol.

- Jika $n<m$, faktor $x^{n-m}\to0$; limit nol pada kedua arah.
- Jika $n=m$, limit $a_n/b_m$ di kedua arah.
- Jika $n>m$, tidak ada limit real berhingga. Tanda tak hingga untuk $+\infty$ ditentukan tanda $a_n/b_m$; untuk $-\infty$ juga bergantung pada paritas $n-m$.

Misalnya $(2x^3+1)/(x-4)$ membesar positif di kedua arah karena selisih derajat 2; $-(x^3+2)/(2x^2-5)$ membesar negatif ketika $x\to+\infty$ tetapi positif ketika $x\to-\infty$.

### Transformasi resiprokal

Pemetaan $u=1/x$ mengubah $0<x<\delta$ menjadi $u>1/\delta$. Karena korespondensi itu bijektif, limit $f(1/x)$ saat $x\to0^+$ setara dengan limit $f(u)$ saat $u\to+\infty$. Dari sisi negatif, $-\delta<x<0$ setara dengan $u<-1/\delta$. Refleksi $u=-x$ mengubah $+\infty$ menjadi $-\infty$.

Contoh:

```math
\lim_{x\to+\infty}x\sin(4/x)
=4\lim_{u\to0^+}\frac{\sin u}{u}=4,
\quad u=4/x.
```

Fungsi $\sin x/x$ menuju nol di kedua arah tak hingga karena diapit magnitudo $1/\lvert x\rvert$.

Fungsi lantai juga dapat diapit. Karena $0\le x-\lfloor x\rfloor<1$, untuk $x\ne0$ berlaku $\lvert\lfloor x\rfloor/x-1\rvert<1/\lvert x\rvert$. Jadi $\lfloor x\rfloor/x\to1$ pada kedua arah tak hingga. Dengan cara serupa, $0<\sqrt{x}/x=1/\sqrt{x}\to0$ pada sisi positif.

Perhatikan akar. $\sqrt{x^2}=|x|$, bukan selalu $x$. Untuk $x>0$,

```math
\sqrt{x^2+6x}-x
=\frac{6x}{\sqrt{x^2+6x}+x}
=\frac6{\sqrt{1+6/x}+1}\longrightarrow3.
```

Untuk $x<0$ besar magnitudonya, $\sqrt{x^2+6x}+x=\frac{6x}{\sqrt{x^2+6x}-x}\to-3$. Ekspresi pertama, $\sqrt{x^2+6x}-x$, justru menuju $+\infty$ saat $x\to-\infty$.

### Akar ke-n dari konstanta

Untuk $c>1$ tetap, misalkan $c^{1/n}\ge1+\varepsilon$ bagi suatu $\varepsilon>0$. Dengan ketaksamaan Bernoulli/binomial untuk $n$ asli, $c\ge(1+\varepsilon)^n\ge1+n\varepsilon$. Ini mustahil untuk $n$ cukup besar. Karena $c^{1/n}\ge1$, disimpulkan $c^{1/n}\to1$. Untuk $0<c<1$, gunakan kebalikan dari $(1/c)^{1/n}$; $c=1$ langsung. Ini limit barisan, bukan substitusi $n=\infty$.

## 2.1 B.7 Keluaran membesar tanpa batas

Definisi $\lim_{x\to a}f(x)=+\infty$: untuk setiap $B>0$ terdapat $\delta>0$ sehingga $0<\lvert x-a\rvert<\delta$ mengakibatkan $f(x)>B$ bagi $x$ pada domain. Untuk $-\infty$, ganti kesimpulan menjadi $f(x)<-B$.

Untuk pendekatan satu sisi, ganti syarat lingkungan berlubang dengan $0<x-a<\delta$ atau $0<a-x<\delta$. Untuk masukan tak hingga, ganti syarat tersebut dengan $x>M$ atau $x<-M$. Dengan demikian kita dapat mendeskripsikan 10 kombinasi (lima jenis pendekatan, dua arah keluaran). Perlu syarat akumulasi atau domain tak terbatas yang relevan.

Limit tak hingga merupakan pernyataan ketakterbatasan dengan arah yang pasti, **bukan** limit real berhingga. Fungsi tak terbatas dalam suatu lingkungan belum tentu menuju tak hingga. Misalnya $x^{-1}$ dekat nol memiliki arah berbeda pada kedua sisi: untuk kanan menuju $+\infty$ dan untuk kiri $-\infty$. Magnitudonya, $1/\lvert x\rvert$, menuju $+\infty$ dari kedua sisi.

Bukti $\lim_{x\to4}(x-4)^{-2}=+\infty$: pilih $\delta=1/\sqrt B$. Dengan $0<\lvert x-4\rvert<\delta$, kita mendapat $1/(x-4)^2>B$.

Jika $\lvert f(x)\rvert\to+\infty$, maka $1/f(x)\to0$ sebab untuk $\varepsilon>0$ pilih ambang $B=1/\varepsilon$. Fungsi akhirnya tak nol. Sebaliknya jika $g(x)\to0$ dan $g(x)\ne0$ pada lingkungan berlubang, maka $1/\lvert g(x)\rvert\to+\infty$. Tanda $1/g(x)$ hanya dapat ditentukan bila tanda $g(x)$ diketahui akhirnya.

Lebih umum: bila $f(x)\ge c>0$ dan $g(x)\to0$, untuk titik tempat $g(x)\ne0$,

```math
\frac{f(x)}{\lvert g(x)\rvert}\ge\frac c{\lvert g(x)\rvert}\longrightarrow+\infty.
```

Bila $g$ memiliki nol-nol di dekat titik, domain kuosien harus diperiksa; tidak boleh mendefinisikan pembagian nol sebagai tak hingga.

**Bentuk tak tentu.** Notasi seperti $\infty-\infty$, $0\cdot\infty$ dan $\infty/\infty$ bukan operasi bilangan real dengan hasil tetap. Bandingkan pada $x\to+\infty$:

- $x-x=0$, sedangkan $(2x)-x=x\to+\infty$.
- $(1/x)x=1$, sedangkan $(1/x^2)x\to0$ dan $(1/\sqrt x)x\to+\infty$.
- $x/x=1$, $x/x^2\to0$, dan $x^2/x\to+\infty$.

Kita menghitung ekspresi asli, bukan menebak dari bentuk simboliknya. Sebagai contoh, $x(1+\sin x)\ge0$ bagi $x>0$, tetapi memiliki nilai nol sepanjang $x=3\pi/2+2n\pi$ dan nilai membesar sepanjang $x=\pi/2+2n\pi$. Jadi tidak menuju limit berhingga maupun $+\infty$. Sebaliknya $x(2+\sin x)\ge x\to+\infty$.

## 2.1 B.8 Kapan dua fungsi yang gagal berlimit dapat saling membatalkan?

Bahasan berikut memperdalam logika kuantor, bukan teknik hitung cepat. Semua limit pada bagian ini adalah limit real berhingga di nol, dengan fungsi real terdefinisi pada lingkungan berlubang penuh (atau domain bersama yang cukup di kedua sisi). Kata "gagal" mencakup osilasi maupun pertumbuhan tak hingga.

### Jumlah: karakterisasi tepat

Sebuah fungsi $f$ memiliki sifat: **untuk setiap fungsi $g$ yang gagal mempunyai limit berhingga, jumlah $f+g$ juga gagal mempunyai limit berhingga**, jika dan hanya jika $f$ memiliki limit berhingga.

Bukti arah maju: jika $f$ mempunyai limit berhingga tetapi $f+g$ juga demikian, aturan selisih memberi $g=(f+g)-f$ mempunyai limit berhingga. Ini bertentangan dengan asumsi $g$.

Arah sebaliknya: jika $f$ sendiri gagal berlimit, ambil $g=-f$. Maka $g$ gagal berlimit (jika berlimit, $-g=f$ juga berlimit). Tetapi $f+g=0$ berlimit nol. Jadi sifat tersebut gagal.

Dua fungsi gagal bukan berarti jumlahnya selalu gagal; mereka dapat saling hapus.

### Produk: dua syarat yang tepat

Untuk sifat analog produk, yakni setiap $g$ yang gagal berlimit menghasilkan $fg$ yang gagal berlimit, terdapat dua kemungkinan bagi $f$:

1. $f$ memiliki limit berhingga **bukan nol**; atau
2. $\lvert f(x)\rvert\to+\infty$.

Kita buktikan arah cukup dahulu.

Kasus 1: seandainya $fg$ berlimit berhingga, karena $f$ akhirnya tak nol, $g=(fg)/f$ berlimit berhingga. Kontradiksi.

Kasus 2: seandainya $fg$ berlimit berhingga, maka $fg$ terbatas dekat nol, sedangkan $1/f\to0$. Produk $(fg)(1/f)=g$ berlimit nol, juga kontradiksi. Perhatikan bahwa tanda $f$ boleh berganti sesering apa pun asal magnitudonya menuju tak hingga.

### Produk: mengapa kedua syarat perlu?

Andaikan $f$ tidak memenuhi kedua syarat itu. Ada dua kasus yang mencakup semua kemungkinan.

**Kasus A:** ada $c>0$ sehingga $\lvert f(x)\rvert\ge c$ bagi semua $x$ cukup dekat nol, selain nol. Ambil $g=1/f$ pada lingkungan itu. Maka $fg=1$, jadi produk berlimit 1.

Mengapa $g$ gagal? Jika $g$ berlimit berhingga $K\ne0$, aturan resiprokal memberi $f\to1/K$, bertentangan dengan syarat 1 yang dianggap salah. Jika $K=0$, fakta resiprokal memberi $\lvert f\rvert\to+\infty$, bertentangan dengan syarat 2. Jadi $g$ tidak berlimit berhingga.

**Kasus B:** tidak ada batas bawah positif bagi $\lvert f\rvert$ pada seluruh lingkungan berlubang cukup kecil. Secara logis, untuk setiap $c>0$ dan setiap $\delta>0$ ada $x$ dengan $0<\lvert x\rvert<\delta$ dan $\lvert f(x)\rvert<c$.

Pilih titik $x_n$ secara berturut-turut sehingga

```math
0<\lvert x_n\rvert<1/n,\qquad
\lvert f(x_n)\rvert<1/n,\qquad
\lvert x_{n+1}\rvert<\lvert x_n\rvert/2.
```

Untuk memilih titik berikutnya, gunakan radius minimum dari $1/(n+1)$ dan $\lvert x_n\rvert/2$. Maka titik-titik berbeda dan menuju nol. Definisikan $g(x)=1$ jika $x$ salah satu titik $x_n$, dan nol di tempat lain.

Sepanjang $x_n$, nilai $g$ selalu 1. Di antara dua magnitudo berturut-turut, ambil titik dengan magnitudo tengah; titik itu bukan anggota daftar dan menuju nol, sehingga $g=0$ sepanjang pilihan ini. Jadi $g$ tidak memiliki limit berhingga.

Tetapi $fg$ berlimit nol. Untuk $\varepsilon>0$, pilih $N$ dengan $1/N<\varepsilon$. Ambil $\delta$ lebih kecil dari jarak semua anggota berhingga $x_1,\ldots,x_N$ ke nol. Pada titik di luar daftar, $fg=0$. Pada titik dalam daftar dengan indeks $n>N$, berlaku $\lvert fg\rvert=\lvert f(x_n)\rvert<1/n<\varepsilon$.

Kedua kasus membangun fungsi $g$ yang gagal berlimit tetapi $fg$ berlimit. Ini membuktikan bahwa dua syarat tadi juga perlu. Untuk domain yang tidak memuat lingkungan penuh, pembuktian membutuhkan penyesuaian agar komplemen barisan pilihan tetap mengakumulasi nol; di sini asumsi lingkungan penuh menjamin itu.

**Contoh penguji:**

- $f=x$, $g=\sin(1/x)$: $fg\to0$ walaupun $g$ gagal berlimit.
- $f=2+\sin(1/x)$: $f$ tidak memiliki limit berhingga, magnitudo tidak menuju tak hingga, dan $f\ge1$. Ambil $g=1/f$; produk 1.
- $f=1/x$: magnitudo menuju tak hingga, walaupun limit bertanda berbeda. Jika $g$ gagal berlimit berhingga, $fg$ tidak mungkin berlimit berhingga.
- $f=5+x^2$: limit berhingga bukan nol, sehingga produk tidak dapat menyembunyikan kegagalan limit $g$.

Epistemologi: karakterisasi ini berbicara tentang **semua** fungsi $g$. Satu contoh saja tidak membuktikan sifat universal. Sebaliknya, untuk membantah sifat universal, tepat satu contoh lawan yang sah sudah cukup.

## 2.1 B.9 Latihan bertingkat

Semua sudut memakai radian kecuali disebutkan lain. Jika limit tidak ada di bilangan real, tentukan pula apakah limit tak hingga dapat dinyatakan. Pada soal bukti, tuliskan syarat domain.

### A — trigonometri

1. $\lim_{x\to0}\sin(7x)/x$.
2. $\lim_{x\to0}\sin(4x)/\sin(9x)$.
3. $\lim_{x\to0}\sin^2(3x)/x$.
4. $\lim_{x\to0}\sin^2(3x)/x^2$.
5. $\lim_{x\to0}(1-\cos(4x))/x^2$.
6. $\lim_{x\to0}(\tan^2(2x)+5x)/(x+x^2)$.
7. $\lim_{x\to0}x\sin(3x)/(1-\cos(2x))$.
8. $\lim_{x\to3}\sin(x^2-9)/(x-3)$.
9. $\lim_{h\to0}[\sin(2+h)-\sin2]/h$.
10. $\lim_{x\to0} x^2(4+\sin x)/(2x+\sin x)^2$.
11. $\lim_{v\to0}\sin(2\pi v/180)/v$, dengan $v$ derajat.
12. Jika $F(u)/u\to8$ tetapi $F(0)=2$, hitung $\lim_{x\to0}F(-3x)/x$ dan jelaskan kasus $c=0$.

### B — patologi, lantai, dan digit

13. $\lim_{x\to0} x^3\cos(5/x)$.
14. Buktikan $\cos(3/x)$ gagal berlimit kanan di nol.
15. $f(x)=2x$ pada rasional dan 0 selainnya. Tentukan titik limit berhingga.
16. Untuk fungsi Thomae pada $a=1/2$, berapa nilai dan limit?
17. Pada $[0,1]$, ambil $A_n=\{1/(n+1)\}$ dan bobot $1/n^2$. Definisikan nol di luar gabungan. Buktikan limit di setiap titik akumulasi.
18. $\lim_{x\to0^-}\lfloor x\rfloor$ dan $\lim_{x\to0^+}\lfloor x\rfloor$.
19. Di $a=3$, tentukan dua limit bagian pecahan $x-\lfloor x\rfloor$.
20. Tentukan limit $\lfloor x\rfloor+\sqrt{x-\lfloor x\rfloor}$ di $a=-2$.
21. Tentukan limit kiri/kanan $\lfloor 1/x\rfloor$ di $x=1/3$.
22. Bila digit kedua didefinisikan dengan konvensi berakhir nol, apa dua limit di $0{,}42$?
23. Mengapa indikator tak hingga kemunculan digit 8 tidak berlimit di $0{,}291$?
24. Untuk fungsi indeks pertama digit 6, tentukan limit di desimal nonterminasi $0{,}126444\ldots$.
25. Untuk pemotongan sesudah 6 pertama, dua limit di $0{,}3$?

### C — sisi dan transformasi

26. Jika $\lim_{x\to0^+}f(x)=5$, tentukan $\lim_{x\to0^-}f(-x)$.
27. Jika $f$ merupakan tanda $x$ untuk $x\ne0$, tentukan $\lim_{x\to0}f(x^2)$ dan $\lim_{x\to0}f(x^3)$.
28. Jika $f(x)\to-4$ dan $g(x)\to2$, tentukan limit $\min(f,g)$ dan $\lvert f-g\rvert$.
29. Jika limit kiri $-2$ dan kanan 7, berikan toleransi yang memisahkan keluaran kiri dan kanan.
30. Berikan fungsi dengan nilai kiri selalu di bawah kanan dekat nol tetapi limit kedua sisi sama.
31. Jika $R(x)\to7$ di $x=5$, tentukan $\lim_{h\to0}R(5+h)$ dengan definisi singkat.
32. Buktikan $f(x)\to L$ mengakibatkan $f$ terbatas lokal.

### D — masukan tanpa batas

33. $\lim_{x\to+\infty}(7x^2-x)/(3x^2+1)$.
34. $\lim_{x\to-\infty}(x+4)/(x^3-2)$.
35. Tentukan dua limit tak hingga dari $(2x^5+1)/(-3x^2+4)$.
36. $\lim_{x\to+\infty} (x^3+\sin x)/(4x^3+2)$.
37. $\lim_{x\to-\infty}\sin x/x$.
38. $\lim_{x\to+\infty}(\sqrt{x^2+8x}-x)$.
39. $\lim_{x\to+\infty} x(\sqrt{x^2+5}-x)$.
40. $\lim_{x\to+\infty} x\sin(6/x)$.
41. $\lim_{x\to+\infty}(1+\sin x)x^2/(x+\sin x)^2$.
42. $\lim_{n\to\infty}16^{1/n}$, buktikan dengan Bernoulli.
43. Jika $\lim_{u\to-\infty}f(u)=3$, tentukan $\lim_{x\to0^-}f(1/x)$.

### E — keluaran tanpa batas dan pembatalan

44. Buktikan $4/(x+1)^2\to+\infty$ di $-1$ dengan definisi.
45. Tentukan limit kiri dan kanan $-2/(x-2)^3$ di $2$.
46. $\lim_{x\to+\infty} x(\sqrt{x+3}-\sqrt x)$.
47. Jika $g(x)\to0$ tetapi berganti tanda sepanjang pendekatan kanan, apakah $1/g(x)\to+\infty$? Anggap g tidak nol.
48. Tentukan apakah $f=\sin(1/x)$ memiliki sifat universal jumlah pada B.8 dan beri contoh lawan.
49. Tentukan apakah $f=1/(x^2)$ memiliki sifat universal produk pada B.8.
50. Untuk $f=3+\cos(1/x)$, konstruksi $g$ gagal berlimit tetapi $fg$ berlimit.
51. Berikan contoh dua fungsi gagal berlimit berhingga, tetapi produknya berlimit nol.

## 2.1 B.10 Solusi latihan

1. 7, dari substitusi $u=7x$.
2. $4/9$; bagi kedua bagian oleh $x$.
3. $9x[\sin(3x)/(3x)]^2\to0$.
4. 9.
5. $16/2=8$, gunakan identitas setengah sudut.
6. Bagi dengan $x$; $\tan^2(2x)/x\to0$, jadi 5.
7. Bagi dengan $x^2$; pembilang menuju 3, penyebut 2, hasil $3/2$.
8. Faktorkan $x^2-9$; hasil $6$.
9. Dengan penjumlahan sudut, $\sin2(\cos h-1)/h+\cos2\sin h/h\to\cos2$.
10. Bagi penyebut dengan $x^2$; hasil $4/9$.
11. $\pi/90$; faktor konversi tidak boleh dihilangkan.
12. Limit pertama $-24$. Untuk $F(0)/x=2/x$, tidak ada limit dua sisi berhingga atau tak hingga bertanda seragam.
13. Nol sebab magnitudo paling besar $|x|^3$.
14. Pilih $x_n=3/(2\pi n)$ dan $y_n=3/((2n+1)\pi)$; nilainya 1 dan $-1$.
15. Hanya nol, karena $|f(x)|\le2|x|$. Di $a\ne0$, kandidat dari dua golongan ialah $2a$ dan 0.
16. Nilai $T(1/2)=1/2$; limit berlubang nol.
17. Untuk $\varepsilon$ pilih $N$ sehingga $1/N^2<\varepsilon$. Singkirkan anggota $A_1$–$A_N$ selain titik melalui jarak minimum; semua bobot tersisa $<\varepsilon$.
18. $-1$ dan 0.
19. Kiri 1, kanan 0.
20. Kiri $-3+1=-2$; kanan $-2+0=-2$.
21. Kiri: $1/x>3$ dekat 3 jadi lantai 3; kanan: $1/x<3$ dekat 3 jadi lantai 2.
22. Kiri 1, kanan 2. Konvensi berakhir sembilan mengubah nilai titik menjadi 1, bukan kedua limit.
23. Dalam setiap lingkungan berlubang prefiks dapat diperpanjang dengan ekor 444... (nilai 0) atau 888... (nilai 1).
24. Limit 3; prefiks 126 stabil pada lingkungan cukup kecil.
25. Prefiks kiri 0,2999... dan kanan 0,3000... tidak memuat 6; keduanya menuju 0,3 karena digit pertama 6 jika ada semakin jauh.
26. 5, refleksi menukar sisi.
27. Yang pertama 1; yang kedua tidak ada karena kubik mempertahankan tanda.
28. $-4$ dan 6.
29. Ambil $(7-(-2))/3=3$. Keluaran kiri kurang dari 1, kanan lebih dari 4.
30. $f(x)=x$; kedua limit nol.
31. 7 karena $|5+h-5|=|h|$; radius sama cocok.
32. Gunakan $\varepsilon=1$; $|f(x)|\le|L|+|f(x)-L|<|L|+1$.
33. $7/3$, bagi dengan $x^2$.
34. 0, selisih derajat $-2$.
35. Selisih derajat 3, koefisien utama negatif; arah positif $-\infty$, arah negatif $+\infty$.
36. $1/4$, karena $\sin x/x^3\to0$.
37. 0 melalui magnitudo $\le1/|x|$.
38. Rasionalkan: $8/(\sqrt{1+8/x}+1)\to4$.
39. $5x/(\sqrt{x^2+5}+x)\to5/2$.
40. 6 dari substitusi $u=6/x$.
41. Tidak ada: penyebut dinormalisasi menuju 1, pembilang dinormalisasi mengambil 2 dan 0 pada dua barisan menuju tak hingga.
42. Untuk $\varepsilon>0$, $1+n\varepsilon>16$ akhirnya, sehingga $1\le16^{1/n}<1+\varepsilon$.
43. 3, karena $1/x<-1/\delta$ ketika $-\delta<x<0$.
44. Untuk $B>0$, pilih $\delta=2/\sqrt B$.
45. Kiri $+\infty$, kanan $-\infty$.
46. Rasionalkan menjadi $3x/(\sqrt{x+3}+\sqrt x)=3\sqrt x/(\sqrt{1+3/x}+1)\to+\infty$.
47. Tidak. Magnitudo menuju tak hingga; tanda berbeda berulang mencegah limit bertanda seragam.
48. Tidak; $g=-f$ juga gagal tetapi $f+g=0$.
49. Ya, magnitudo menuju $+\infty$, sehingga produk berlimit berhingga akan memaksa $g=(fg)x^2\to0$.
50. $g=1/f$ mengambil $1/4$ dan $1/2$ berulang, sehingga gagal; $fg=1$.
51. $f=\sin(1/x)$ dan $g$ bernilai 1 pada $x=1/(n\pi)$, nol di luar itu. Keduanya gagal; $fg=0$.

## 2.1 B.11 Evaluasi penguasaan

1. $\lim_{x\to0}\sin(2x)(1-\cos(6x))/x^3$.
2. Buktikan limit $x\cos(9/x)$ di nol dengan toleransi eksplisit.
3. Buktikan fungsi bernilai 5 untuk rasional dan 2 untuk irasional tidak memiliki limit kiri di titik mana pun.
4. Di interval $[0,2]$, fungsi bernilai $1/q^2$ pada $p/q$ sederhana, nol pada irasional. Buktikan limitnya nol pada $a=1$.
5. Tentukan kedua limit $\lfloor2x\rfloor$ di $x=3/2$ dan limit dua sisi.
6. $\lim_{x\to-\infty}(3x^4-1)/(2x^3+7)$.
7. $\lim_{x\to+\infty} (\sqrt{x^2+10x}-x)$ serta ekspresi sama saat $x\to-\infty$.
8. Jelaskan mengapa $\lim_{x\to0} f(x^2)$ dapat ada walaupun $f(x)$ gagal berlimit di nol.
9. Buktikan jika $f\to3$ dan $fg\to6$ maka $g$ berlimit. Mengapa kesimpulan dapat gagal jika $f\to0$?
10. Untuk $f$ yang tidak berlimit dan memiliki $|f(x)|\ge2$ dekat nol, serta $|f|$ tidak menuju tak hingga, buat $g$ yang gagal namun produknya berlimit dan buktikan.

## 2.1 B.12 Kunci evaluasi

1. Tulis sebagai $[\sin(2x)/x][(1-\cos(6x))/x^2]$; hasil $2\cdot18=36$.
2. $|x\cos(9/x)|\le|x|$; ambil $\delta=\varepsilon$.
3. Setiap lingkungan kiri memuat kedua jenis; $\varepsilon=1$ tidak mengizinkan satu $L$ dekat 5 dan 2 sekaligus.
4. Ambil $N$ dengan $1/N^2<\varepsilon$. Hanya berhingga rasional penyebut $\le N$; singkirkan semua selain 1 dengan radius minimum. Nilai lain nol atau $<\varepsilon$.
5. Kiri 2, kanan 3, sehingga limit dua sisi tidak ada.
6. Normalisasi memberi $x(3-1/x^4)/(2+7/x^3)$; kuosien dalam faktor kedua menuju $3/2>0$, sehingga hasil menuju $-\infty$.
7. Positif: rasionalkan, hasil 5. Negatif: $\sqrt{x^2+10x}-x\ge -x\to+\infty$.
8. Kuadrat hanya mengambil masukan positif. Ambil $f(u)=1$ bila $u>0$, $0$ bila $u<0$; limit komposisi 1, tetapi limit f dua sisi tidak ada.
9. Karena f akhirnya tidak nol, $g=(fg)/f\to2$. Jika f=x, g=sin(1/x), produk menuju nol namun g gagal.
10. Ambil $g=1/f$. Produk 1. Jika $g\to K\ne0$, f menuju $1/K$, kontradiksi; jika $g\to0$, $|f|\to+\infty$, juga kontradiksi.

Jika belum bisa menjelaskan mengapa $0\cdot\infty$ tidak menentukan nilai, membedakan definisi satu sisi, dan membuktikan satu kegagalan limit melalui pilihan masukan, ulangi bagian tersebut sebelum melanjutkan.

## 2.1 B.13 Kredit dan cakupan sumber

- R4: Michael Spivak, *Calculus*, edisi keempat (2008), Chapter 5, pp. 90–114, khususnya pp. 95–100 (osilasi, rasional/irasional, Thomae), pp. 106–107 (limit satu sisi dan tak hingga), pp. 108–114 (latihan skala/rasio trigonometri, nilai mutlak dan keterurutan, pembatalan jumlah/produk, himpunan berhingga, transformasi limit, pertumbuhan rasional, limit tak hingga, poligon, akar ke-n). Chapter 4, pp. 72–73, problem 17–20 diperiksa kembali untuk fungsi lantai, jarak ke bilangan bulat, dan digit. Bagian ini memperdalam jenis masalah tersebut, bukan mengulang soal sumber. Konvensi digit secara eksplisit berbeda dari Spivak; kedua konvensi pada batas dibahas.
- R7: Richard Courant dan Herbert Robbins, direvisi Ian Stewart, *What Is Mathematics?*, edisi kedua (1996), VI §3, pp. 303–310, berdasarkan audit halaman PDF lengkap oleh tim penulis. Landasan limit pada bagian ini memakai pelajaran tersebut sebagai jembatan, sedangkan bukti, contoh, latihan dan kunci di sini disusun secara orisinal.

Bagian A telah membahas definisi dan aturan limit berhingga; bagian B ini melengkapi aplikasi lanjut. Tidak ada klaim bahwa pembaca telah menguasai materi hanya karena naskah selesai. Evaluasi lintas bab menyusul.
