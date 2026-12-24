# Bab 10.1 B — Uji integral, perbandingan laju, dan deret dengan tanda

Pada bagian A, kita mendefinisikan jumlah deret tak hingga sebagai limit jumlah parsial. Kita juga mempelajari deret nonnegatif dan uji perbandingan.

Sekarang kita ingin memperluas alat pemeriksaan. Ada deret yang mudah dibandingkan dengan integral, ada yang memiliki faktorial, ada yang mengandung pangkat dengan indeks berubah, dan ada yang memiliki tanda bergantian.

Kita harus selalu membedakan tiga pertanyaan:

- Apakah deret mempunyai jumlah berhingga?
- Jika ya, seberapa besar galat setelah menjumlahkan sejumlah suku?
- Apakah perubahan urutan suku mempertahankan jumlah yang sama?

Menjawab satu pertanyaan tidak otomatis menjawab pertanyaan yang lain.

## Uji integral dan batas sisa (CII10.06)

Kita mulai dari deret nonnegatif

```math
\sum_{n=N_0}^{\infty}a_n.
```

Misalkan terdapat fungsi $f$ pada $[N_0,\infty)$ yang kontinu, nonnegatif, dan tidak meningkat, dengan $a_n=f(n)$ untuk semua bilangan bulat $n\ge N_0$.

**Uji integral** menyatakan:

```math
\sum_{n=N_0}^{\infty}a_n
\text{ konvergen}
\quad\Longleftrightarrow\quad
\int_{N_0}^{\infty}f(x)\,dx
\text{ konvergen}.
```

Tidak meningkat (*nonincreasing*) berarti $f(y)\le f(x)$ jika $y\gt x$. Ia boleh memiliki bagian datar dan boleh bernilai nol.

Hipotesis boleh berlaku mulai suatu indeks besar $N_0$ saja. Suku awal yang jumlahnya berhingga tidak mengubah status konvergensi.

### Mengapa grafik yang menurun penting?

Untuk setiap $n\ge N_0$ dan $x\in[n,n+1]$,

```math
f(n+1)\le f(x)\le f(n).
```

Karena interval ini memiliki lebar satu,

```math
f(n+1)\le\int_n^{n+1}f(x)\,dx\le f(n).
```

Maknanya geometris: luas di bawah grafik pada interval kecil berada di antara luas persegi panjang yang tingginya diambil pada ujung kanan dan ujung kiri.

Jumlahkan untuk $n=N_0,\ldots,m$.

```math
\sum_{n=N_0+1}^{m+1}a_n
\le\int_{N_0}^{m+1}f(x)\,dx
\le\sum_{n=N_0}^{m}a_n.
```

Jika integral tak wajar konvergen maka jumlah kiri terbatas; karena sukunya nonnegatif, deret kiri konvergen, dan penambahan $a_{N_0}$ tidak mengubah hal tersebut.

Sebaliknya, jika deret kanan konvergen, integral yang meningkat terhadap batas atasnya terbatas. Maka integral tak wajar konvergen. Untuk batas atas real yang bukan bilangan bulat, gunakan bilangan bulat di sebelah kiri dan kanannya; tidak diperlukan asumsi bahwa batas hanya mengambil nilai bulat.

Ini membuktikan teorema.

### Integral tidak harus sama dengan jumlah deret

Uji integral membandingkan konvergensi, bukan menyamakan nilai.

Misalnya

```math
\int_1^\infty\frac{dx}{x^2}=1.
```

Tetapi $\sum_{n=1}^{\infty}1/n^2$ lebih besar dari 1 karena suku pertama saja sudah 1 dan ada suku positif lain. Jadi kedua objek konvergen, namun nilainya berbeda.

### Deret pangkat p

Untuk $p\gt 0$, fungsi $x^{-p}$ positif dan menurun pada $x\ge1$.

Jika $p\ne1$,

```math
\int_1^R x^{-p}dx
=\frac{R^{1-p}-1}{1-p}.
```

Untuk $p=1$, integralnya $\ln R$.

- Jika $p\gt 1$, limit integral berhingga, yakni $1/(p-1)$.
- Jika $0\lt p\lt 1$, integral divergen menuju $+\infty$.
- Jika $p=1$, integral juga divergen karena $\ln R\to+\infty$.
- Jika $p\le0$, suku $1/n^p$ bahkan tidak menuju nol.

Jadi deret-p memenuhi kriteria

```math
\boxed{\sum_{n=1}^{\infty}\frac1{n^p}
\text{ konvergen jika dan hanya jika }p\gt 1}.
```

### Contoh 1: logaritma memperlambat peluruhan

Tentukan konvergensi

```math
\sum_{n=3}^{\infty}\frac1{n(\ln n)^q}
```

untuk $q$ real.

Fungsi $f(x)=1/[x(\ln x)^q]$ positif untuk $x\gt 1$. Turunannya dapat ditulis

```math
f'(x)=-\frac{1+q/\ln x}{x^2(\ln x)^q}.
```

Untuk $q$ negatif, pembilang mungkin belum positif ketika $x$ kecil. Namun untuk $x$ cukup besar dengan $\ln x\gt |q|$, pembilang positif; jadi $f$ akhirnya menurun.

Gunakan $u=\ln x$:

```math
\int_{N_0}^{\infty}\frac{dx}{x(\ln x)^q}
=\int_{\ln N_0}^{\infty}u^{-q}du.
```

Hasilnya konvergen tepat jika $q\gt 1$.

Jangan hanya melihat faktor tambahan $\ln n$ dan menebak bahwa semua deret dengan penyebut $n\ln n$ pasti konvergen. Pada $q=1$, integral berbentuk logaritma dari logaritma dan tetap divergen.

### Mengestimasi sisa deret

Misalkan deret di atas konvergen dan $S_m=\sum_{n=N_0}^m a_n$. Definisikan sisa $R_m=S-S_m$.

Karena suku nonnegatif, $R_m\ge0$. Dengan perbandingan persegi panjang tadi, mulai dari indeks yang tepat kita memperoleh

```math
\boxed{
\int_{m+1}^{\infty}f(x)\,dx
\le R_m
\le\int_m^{\infty}f(x)\,dx.
}
```

Rumus ini membantu kita berhenti menghitung jumlah parsial ketika galat sudah dijamin kecil.

Contoh:

```math
\sum_{n=1}^{\infty}\frac1{n^3}.
```

Jika kita menggunakan 20 suku pertama, sisa memenuhi

```math
\frac1{2(21)^2}\le R_{20}\le\frac1{2(20)^2}.
```

Jadi galat absolut paling besar $1/800=0{,}00125$.

Untuk menjamin galat kurang dari $10^{-4}$, perlu

```math
\frac1{2m^2}\lt 10^{-4}.
```

Ini setara dengan $m^2\gt 5000$. Pilihan bilangan bulat $m=71$ cukup. Batas ini merupakan jaminan; tidak selalu indeks terkecil yang sebenarnya bisa dicapai.

### Mengapa syarat monoton tidak boleh dihilangkan?

Buat fungsi kontinu nonnegatif $f$ pada $[1,\infty)$ yang memiliki puncak segitiga di setiap bilangan bulat $n\ge2$. Tinggi tiap segitiga adalah 1, dan setengah lebarnya $2^{-n}$; di tempat lain nilainya nol.

Karena penyangga semua segitiga tidak bertumpang tindih, luas total paling besar $\sum_{n=2}^\infty 2^{-n}$, yang berhingga.

Tetapi $f(n)=1$ untuk setiap $n\ge2$, sehingga $\sum f(n)$ divergen.

Sebaliknya, $f(x)=\sin^2(\pi x)$ kontinu nonnegatif, dan $f(n)=0$ untuk setiap bilangan bulat. Deret nilai sampel konvergen ke nol, sedangkan integral pada setiap interval satuan bernilai $1/2$, sehingga integral sampai tak hingga divergen.

Jadi kontinuitas dan nonnegativitas saja tidak cukup. Monotonitas mengendalikan apa yang terjadi di antara titik-titik sampel.

## Uji rasio dan faktorial (CII10.07)

Kata **rasio** berasal dari Latin *ratio*, perhitungan atau perbandingan. Dalam uji ini kita membandingkan dua suku berturutan.

Untuk deret $\sum a_n$, asumsikan $a_n\ne0$ mulai suatu indeks. Definisikan

```math
r_n=\left|\frac{a_{n+1}}{a_n}\right|.
```

Jika limit $r=\lim_{n\to\infty}r_n$ ada (boleh $+\infty$), berlaku:

- Jika $r\lt 1$, deret konvergen mutlak.
- Jika $r\gt 1$, deret divergen.
- Jika $r=1$, uji ini tidak memberikan keputusan.

Nilai mutlak penting. Untuk deret bertanda, rasio negatif yang secara aljabar lebih kecil daripada satu tidak berarti magnitudo mengecil.

### Bukti kasus r kurang dari satu

Pilih $\rho$ dengan $r\lt \rho\lt 1$.

Berdasarkan definisi limit, ada $N$ sehingga untuk semua $n\ge N$,

```math
|a_{n+1}|\le\rho|a_n|.
```

Ulangi ketaksamaan:

```math
|a_{N+k}|\le |a_N|\rho^k.
```

Deret geometri di kanan konvergen karena $0\lt \rho\lt 1$. Uji perbandingan memberi konvergensi $\sum|a_n|$. Ini adalah **konvergensi mutlak**; nanti kita buktikan bahwa konvergensi mutlak menjamin konvergensi deret semula.

### Bukti kasus r lebih dari satu

Ambil $\rho$ dengan $1\lt \rho\lt r$ (pilih sembarang $\rho\gt 1$ jika $r=+\infty$).

Pada indeks besar,

```math
|a_{N+k}|\ge|a_N|\rho^k.
```

Suku-sukunya tidak menuju nol. Maka deret divergen menurut syarat perlu konvergensi.

### Contoh 2: eksponensial dibagi faktorial

Tentukan konvergensi

```math
\sum_{n=1}^{\infty}\frac{5^n}{n!}.
```

Rasio berturut-turut

```math
\frac{5^{n+1}/(n+1)!}{5^n/n!}
=\frac5{n+1}\to0.
```

Deret konvergen. Uji rasio sangat cocok ketika faktorial di indeks $n+1$ dan $n$ berbeda hanya dengan faktor $n+1$.

Bandingkan dengan $\sum n!/5^n$. Rasionya $(n+1)/5\to+\infty$. Deret ini divergen.

### Contoh 3: pangkat dan polinomial

Untuk $a_n=(-1)^n n^3/4^n$,

```math
\left|\frac{a_{n+1}}{a_n}\right|
=\frac{(n+1)^3}{4n^3}\to\frac14.
```

Deret konvergen mutlak. Alternasi tanda tidak diperlukan untuk membuktikan konvergensinya.

### Kasus batas satu tidak pasti

Untuk $a_n=1/n$,

```math
\frac{a_{n+1}}{a_n}=\frac n{n+1}\to1.
```

Untuk $b_n=1/n^2$,

```math
\frac{b_{n+1}}{b_n}=\left(\frac n{n+1}\right)^2\to1.
```

Yang pertama divergen; yang kedua konvergen. Karena keduanya memiliki limit rasio sama, tidak ada keputusan yang dapat dibuat hanya dari nilai 1.

### Limsup dan liminf untuk rasio yang berosilasi

Pada domain sebelumnya kita telah mengenal batas atas dan bawah limit.

Untuk deret bilangan nonnegatif $r_n$,

```math
\limsup r_n=\lim_{N\to\infty}\sup_{n\ge N}r_n,
\qquad
\liminf r_n=\lim_{N\to\infty}\inf_{n\ge N}r_n.
```

Definisi dapat memakai bilangan real diperluas jika diperlukan.

Rasio tidak perlu memiliki limit biasa untuk memberikan keputusan.

- Jika $\limsup r_n\lt 1$, pilih $\rho\lt 1$ lebih besar dari limsup. Semua rasio akhirnya kurang dari $\rho$; bukti perbandingan geometri masih berlaku.
- Jika $\liminf r_n\gt 1$, semua rasio akhirnya lebih besar daripada suatu $\rho\gt 1$; bukti divergensi masih berlaku.

Namun $\limsup r_n\gt 1$ **sendirian** tidak membuktikan divergensi. Misalnya definisikan untuk $k\ge1$,

```math
a_{2k-1}=2^{-2k},\qquad a_{2k}=2^{-k}.
```

Deret terdiri dari dua deret geometri yang konvergen. Rasio $a_{2k}/a_{2k-1}=2^k$ membesar tanpa batas; rasio pada langkah berikutnya sangat kecil. Ini menunjukkan mengapa kita memerlukan batas bawah rasio untuk inferensi pertumbuhan pada setiap langkah.

Untuk kasus $a_n=0$ tak hingga kali, rasio mungkin tidak terdefinisi. Jangan membagi dengan nol. Gunakan uji lain, atau analisis indeks tak nol secara eksplisit.

## Uji akar dan laju eksponensial per indeks (CII10.08)

Uji rasio memeriksa langkah dari $n$ ke $n+1$. Uji akar mengukur besarnya seluruh suku terhadap skala pangkat ke-$n$.

Untuk setiap deret $\sum a_n$, definisikan

```math
u_n=\sqrt[n]{|a_n|},\qquad
L=\limsup_{n\to\infty}u_n.
```

Akar diambil dari bilangan nonnegatif, jadi selalu terdefinisi bahkan jika sebagian $a_n$ nol.

**Uji akar**:

- Jika $L\lt 1$, deret konvergen mutlak.
- Jika $L\gt 1$, deret divergen.
- Jika $L=1$, uji tidak memberikan keputusan.

Jika limit biasa dari $u_n$ ada, maka nilainya sama dengan limsup.

### Bukti

Jika $L\lt 1$, pilih $\rho$ dengan $L\lt \rho\lt 1$. Untuk semua $n$ cukup besar, $u_n\le\rho$. Pangkatkan kedua sisi dengan $n$:

```math
|a_n|\le\rho^n.
```

Deret kanan geometri konvergen. Jadi $\sum|a_n|$ konvergen.

Jika $L\gt 1$, pilih $\rho\gt 1$ yang lebih kecil dari $L$. Terdapat tak hingga banyak indeks $n$ dengan $u_n\gt \rho$; jika hanya finit banyak, semua ekor cukup jauh akan memiliki supremum tidak lebih besar dari $\rho$, bertentangan dengan definisi limsup.

Pada indeks-indeks itu,

```math
|a_n|\gt \rho^n.
```

Jadi suku-suku tidak menuju nol, bahkan memiliki subsekuens magnitudo tak terbatas. Deret divergen.

### Contoh 4: pangkat yang berubah

Tentukan konvergensi

```math
\sum_{n=1}^{\infty}\left(\frac{2n+1}{3n}\right)^n.
```

Akar ke-$n$ langsung menghilangkan pangkat luar:

```math
u_n=\frac{2n+1}{3n}\to\frac23.
```

Deret konvergen.

### Contoh 5: suku nol yang berulang

Ambil

```math
a_n=\begin{cases}
0,& n\text{ ganjil},\\
3^{-n},&n\text{ genap}.
\end{cases}
```

Rasio tidak terdefinisi pada semua indeks ganjil.

Akar ke-$n$ bernilai 0 pada indeks ganjil dan $1/3$ pada indeks genap, sehingga limsup $1/3\lt 1$. Deret konvergen mutlak.

Jika suku genap diganti dengan $2^n$, limsup akar menjadi 2; deret divergen meski tak hingga banyak suku bernilai nol.

### Kasus batas

Untuk $a_n=1/n^p$ dan $p\gt 0$,

```math
\sqrt[n]{a_n}=\exp\left(-\frac{p\ln n}{n}\right)\to1.
```

Uji akar tidak dapat membedakan $p=1/2$ dan $p=2$. Uji integral sudah memberi dua keputusan berbeda.

### Hubungan antara uji rasio dan uji akar

Kedua uji menggunakan perbandingan dengan deret geometri. Namun uji akar dapat berhasil ketika rasio biasa tidak berlimit.

Misalnya ambil

```math
a_n=\begin{cases}
(1/3)^n,& n\text{ ganjil},\\
(1/2)^n,& n\text{ genap}.
\end{cases}
```

Akar ke-$n$ bergantian antara $1/3$ dan $1/2$; limsup $1/2$ dan deret konvergen.

Sementara itu, rasio dari indeks ganjil ke genap membesar, dan pada langkah balik menuju nol. Jadi limit rasio tidak ada.

Lebih umum, jika limit rasio absolut $r$ ada dan suku akhirnya tak nol, maka limit akar juga $r$.

Untuk $0\lt r\lt \infty$, pilih $\varepsilon\gt 0$ dengan $r-\varepsilon\gt 0$. Pada ekor,

```math
r-\varepsilon
\le\left|\frac{a_{n+1}}{a_n}\right|
\le r+\varepsilon.
```

Dengan mengalikan ketaksamaan dari indeks $N$ ke $n-1$,

```math
|a_N|(r-\varepsilon)^{n-N}
\le |a_n|
\le|a_N|(r+\varepsilon)^{n-N}.
```

Ambil akar ke-$n$ dan limit. Batas bawah dan atas masing-masing mendekati $r-\varepsilon$ dan $r+\varepsilon$. Karena $\varepsilon$ dapat diperkecil, $\sqrt[n]{|a_n|}\to r$.

Jika $r=0$, gunakan setiap batas atas $\varepsilon\gt 0$ pada rasio; akar dibatasi di atas secara limit oleh $\varepsilon$, sehingga menuju nol.

Jika $r=+\infty$, gunakan setiap batas bawah $M\gt 0$ pada rasio; akar akhirnya memiliki liminf setidaknya $M$, sehingga menuju tak hingga.

Kesimpulannya: ketika limit rasio menentukan keputusan, limit akar juga menentukan keputusan yang sama. Tetapi uji akar dengan limsup dapat menangani kasus rasio tidak terdefinisi atau berosilasi.

## Deret berselang-seling dan batas galat Leibniz (CII10.09)

Deret **berselang-seling** (*alternating series*) adalah deret yang tandanya bergantian secara teratur.

Bentuk standar:

```math
\sum_{n=1}^{\infty}(-1)^{n+1}b_n,
\qquad b_n\ge0.
```

Deret dengan pola sebaliknya $\sum(-1)^nb_n$ juga berselang-seling.

Memiliki tak hingga banyak suku positif dan negatif belum cukup untuk menyebut pola tersebut berselang-seling secara ketat. Misalnya pola $+,+,-,+,+,-,\dots$ memiliki tanda campuran, tetapi bukan bentuk standar di atas.

### Teorema Leibniz

Jika $b_n\ge0$, $b_{n+1}\le b_n$ mulai indeks tertentu, dan $b_n\to0$, maka

```math
\sum_{n=1}^{\infty}(-1)^{n+1}b_n
```

konvergen.

Kita boleh membuang sejumlah finit suku sehingga mulai saat itu magnitudo tidak meningkat, kemudian menambahkan kembali jumlah awal. Untuk pembuktian, anggap syarat tersebut mulai indeks satu.

### Bukti dengan dua barisan jumlah parsial

Tuliskan

```math
S_n=\sum_{k=1}^n(-1)^{k+1}b_k.
```

Jumlah parsial berindeks genap memenuhi

```math
S_{2m+2}-S_{2m}=b_{2m+1}-b_{2m+2}\ge0.
```

Jadi barisan $S_2,S_4,\ldots$ tidak menurun.

Jumlah parsial berindeks ganjil memenuhi

```math
S_{2m+3}-S_{2m+1}=-b_{2m+2}+b_{2m+3}\le0.
```

Jadi barisan $S_1,S_3,\ldots$ tidak meningkat.

Selain itu $S_{2m}\le S_{2m-1}$ karena $b_{2m}\ge0$. Digabungkan dengan monotonitas, setiap jumlah parsial genap tidak lebih besar daripada setiap jumlah parsial ganjil.

Maka barisan genap terbatas di atas dan naik, sedangkan barisan ganjil terbatas di bawah dan turun. Keduanya konvergen (teorema monoton terbatas).

Jarak antara pasangan bersebelahan adalah

```math
S_{2m+1}-S_{2m}=b_{2m+1}\to0.
```

Jadi kedua limit harus sama. Seluruh barisan $S_n$ pun konvergen ke nilai yang sama.

### Batas galat suku pertama yang diabaikan

Jika kita menghentikan penjumlahan di $S_N$, jumlah sebenarnya $S$ berada di antara $S_N$ dan $S_{N+1}$ (asalkan kondisi monoton sudah berlaku pada ekor tersebut).

Jarak di antara kedua nilai itu adalah $b_{N+1}$.

```math
\boxed{|S-S_N|\le b_{N+1}.}
```

Lebih tepat, jika suku berikutnya positif maka $S-S_N\ge0$; jika negatif maka $S-S_N\le0$. Galat mempunyai tanda suku pertama yang diabaikan, kecuali jika galat nol.

Batas ini tidak mengharuskan kita mengetahui nilai eksak $S$.

### Contoh 6: deret harmonik berselang-seling

```math
\sum_{n=1}^\infty\frac{(-1)^{n+1}}n.
```

Magnitudo $1/n$ menurun dan menuju nol, sehingga deret konvergen. Tetapi deret magnitudonya, harmonik, divergen.

Jika kita memakai 100 suku, galat dijamin tidak lebih dari $1/101$.

Jika kita menginginkan galat kurang dari $0{,}001$, cukup pilih $N$ sehingga $1/(N+1)\lt 0{,}001$. Maka $N=1000$ cukup.

### Contoh 7: monoton setelah beberapa suku

Pertimbangkan

```math
\sum_{n=2}^{\infty}(-1)^n\frac{\ln n}{n}.
```

Fungsi $f(x)=\ln x/x$ memiliki turunan $(1-\ln x)/x^2$. Ia menurun ketika $x\gt e$, sehingga magnitudo akhirnya menurun mulai indeks 3.

Karena $\ln n/n\to0$, deret berselang-seling konvergen.

Deret magnitudo $\sum\ln n/n$ divergen melalui uji integral: antiturunannya $(\ln x)^2/2$, yang bertambah tanpa batas.

Pernyataan bahwa $\ln n/n$ menurun sejak indeks 2 tidak benar; tetapi itu tidak menghalangi penerapan teorema pada ekor.

### Jika syarat monoton gagal

Kegagalan syarat perlu $a_n\to0$ membuktikan divergensi. Tetapi kegagalan monotonitas saja tidak membuktikan divergensi.

Contoh konvergen: pilih $b_{2k-1}=1/(10k^2)$ dan $b_{2k}=1/k^2$. Magnitudo melonjak di setiap langkah ganjil ke genap. Namun $\sum b_n$ konvergen sebagai jumlah dua deret-p dengan $p=2$, sehingga deret bertanda konvergen mutlak.

Contoh divergen: untuk $k\ge1$ pilih

```math
a_{2k-1}=1/k,\qquad a_{2k}=-1/(2^k).
```

Semua suku menuju nol, tanda bergantian, tetapi jumlah parsial genap adalah

```math
S_{2m}=\sum_{k=1}^m\frac1k-\sum_{k=1}^m2^{-k}\to+\infty.
```

Pasangan suku positif membentuk harmonik dan pasangan negatif membentuk geometri konvergen. Analisis jumlah parsial ini sah karena kita melihat jumlah berhingga, bukan mengurangi dua ketakhinggaan.

Kedua contoh menunjukkan bahwa ketika uji Leibniz gagal karena magnitudo tidak monoton, kita harus mencari bukti lain.

## Konvergensi mutlak, bersyarat, dan pengurutan kembali (CII10.10)

Sebuah deret $\sum a_n$ disebut **konvergen mutlak** jika $\sum|a_n|$ konvergen.

Deret disebut **konvergen bersyarat** jika $\sum a_n$ konvergen, tetapi $\sum|a_n|$ divergen.

Kata *bersyarat* di sini tidak mengacu pada peluang. Ia mengacu pada fakta bahwa konvergensi bergantung pada struktur tanda dan urutan.

### Bukti bahwa konvergensi mutlak menjamin konvergensi

Dari kriteria Cauchy, jika $\sum|a_n|$ konvergen, maka untuk setiap $\varepsilon\gt 0$ terdapat $N$ sehingga

```math
\sum_{k=n+1}^m|a_k|\lt \varepsilon
\quad\text{untuk semua }m\gt n\ge N.
```

Ketaksamaan segitiga memberi

```math
\left|\sum_{k=n+1}^m a_k\right|
\le\sum_{k=n+1}^m|a_k|
\lt \varepsilon.
```

Jadi deret semula memenuhi kriteria Cauchy. Karena bilangan real lengkap, barisan jumlah parsial konvergen.

Ini lebih kuat daripada mengatakan bahwa semua jumlah parsial terbatas. Keterbatasan jumlah parsial saja tidak menjamin konvergensi jika sukunya dapat berubah tanda. Contoh $1-1+1-1+\cdots$ memiliki jumlah parsial 0 dan 1, tetapi tidak memiliki limit.

### Bagian positif dan negatif

Untuk setiap suku $a_n$, definisikan

```math
p_n=\max(a_n,0),\qquad q_n=\max(-a_n,0).
```

Keduanya nonnegatif, dan

```math
a_n=p_n-q_n,\qquad |a_n|=p_n+q_n.
```

Jika $\sum|a_n|$ konvergen, uji perbandingan memberi bahwa $\sum p_n$ dan $\sum q_n$ konvergen. Sebaliknya, jika kedua deret nonnegatif ini konvergen, jumlahnya $\sum|a_n|$ konvergen.

Untuk deret bersyarat, berlaku fenomena berbeda:

```math
\sum_{n=1}^{\infty}p_n=+\infty,
\qquad
\sum_{n=1}^{\infty}q_n=+\infty.
```

Buktinya: setidaknya satu harus divergen, karena jika keduanya konvergen maka deret mutlak juga konvergen. Jika hanya satu divergen, sedangkan yang lain konvergen, selisih jumlah parsial $P_N-Q_N$ menuju salah satu ketakhinggaan, bertentangan dengan konvergensi deret asal. Jadi keduanya divergen.

Kita tidak boleh menuliskan jumlah deret bersyarat sebagai $+\infty-(+\infty)$. Ekspresi tersebut tidak menentukan bilangan real. Yang memiliki limit adalah selisih jumlah parsial yang dipasangkan pada indeks sama.

### Pengelompokan mempertahankan urutan

Jika deret $\sum a_n$ konvergen, kita dapat mengelompokkan suku berurutan menjadi blok-blok berhingga tanpa mengubah urutan semula. Pilih indeks

```math
0=n_0\lt n_1\lt n_2\lt \cdots
```

dan definisikan $c_j=\sum_{n=n_{j-1}+1}^{n_j}a_n$.

Jumlah parsial deret blok $\sum c_j$ sama dengan $S_{n_j}$. Karena ini subsekuens jumlah parsial semula, limitnya sama. Pengelompokan ini sah bahkan untuk deret bersyarat.

Tetapi arah sebaliknya tidak selalu benar. Misalnya $1-1+1-1+\cdots$ menjadi $(1-1)+(1-1)+\cdots=0+0+\cdots$ jika digabungkan berpasangan. Deret blok konvergen, namun deret asal tidak. Di dalam setiap blok, jumlah parsial masih bergerak sejauh 1.

### Pengurutan kembali berbeda dari pengelompokan

Suatu **permutasi** adalah bijeksi dari himpunan bilangan asli ke dirinya sendiri. Dalam pengurutan kembali deret, setiap suku asal tampil tepat sekali, tetapi urutannya dapat berubah.

Jika $\sum a_n$ konvergen mutlak, setiap permutasi mempertahankan jumlahnya.

**Bukti.** Misalkan $S=\sum a_n$ dan $\pi$ merupakan permutasi. Definisikan $T_m=\sum_{j=1}^m a_{\pi(j)}$.

Untuk $\varepsilon\gt 0$, pilih $N$ sehingga

```math
\sum_{n\gt N}|a_n|\lt \frac{\varepsilon}{2}
\quad\text{dan}\quad
|S-S_N|\lt \frac{\varepsilon}{2}.
```

Karena $\pi$ bijektif, terdapat indeks $M$ sehingga semua suku asal $a_1,\dots,a_N$ sudah muncul di antara $M$ suku pertama permutasi.

Untuk setiap $m\ge M$, jumlah $T_m-S_N$ merupakan jumlah berhingga beberapa suku asal dengan indeks lebih besar dari $N$.

Maka

```math
|T_m-S_N|\le\sum_{n\gt N}|a_n|
\lt \frac{\varepsilon}{2}.
```

Dengan demikian $|T_m-S|\lt \varepsilon$. Jadi $T_m\to S$.

Konvergensi mutlak permutasi juga terjamin: jumlah parsial $\sum_{j=1}^m|a_{\pi(j)}|$ tidak menurun dan dibatasi oleh seluruh jumlah $\sum|a_n|$; setelah memasukkan setiap kelompok finit awal, limitnya harus sama dengan jumlah mutlak asal.

### Contoh 8: pengurutan dapat mengubah jumlah

Misalkan $S$ adalah jumlah harmonik berselang-seling.

Alih-alih pola satu positif satu negatif, buat urutan satu positif dan dua negatif:

```math
1-\frac12-\frac14+
\frac13-\frac16-\frac18+
\frac15-\frac1{10}-\frac1{12}+\cdots.
```

Setiap suku positif asli muncul sekali dalam urutannya, dan setiap suku negatif juga muncul sekali.

Pada blok ke-$k$, positifnya $1/(2k-1)$ dan negatifnya $-1/(4k-2)$ serta $-1/(4k)$.

Gabungkan dua suku awal blok:

```math
\frac1{2k-1}-\frac1{2(2k-1)}
-\frac1{4k}
=\frac12\left(\frac1{2k-1}-\frac1{2k}\right).
```

Jumlah setelah $m$ blok sama dengan setengah jumlah parsial genap harmonik berselang-seling. Limitnya $S/2$.

Untuk indeks di tengah blok, perubahan relatif terhadap jumlah di ujung blok menuju nol karena semua suku individual menuju nol dan blok hanya mempunyai tiga suku. Maka permutasi baru memang konvergen ke $S/2$.

Karena $S\ge S_2=1/2\gt 0$, nilai baru berbeda dari $S$.

Kesalahan yang harus dihindari: tidak boleh langsung menyamakan deret hasil permutasi dengan deret asal hanya karena semua suku muncul. Kesamaan tersebut berlaku otomatis hanya pada konvergensi mutlak.

### Teorema pengurutan kembali Riemann

Untuk deret real yang konvergen bersyarat, kita dapat membentuk suatu permutasi yang konvergen ke **sembarang bilangan real target** $c$.

Ini lebih mengejutkan daripada satu contoh harmonik; kita akan membuktikan konstruksinya secara umum.

Tuliskan daftar semua suku positif sebagai $P_1,P_2,\ldots$ dengan $P_i\gt 0$, dan magnitudo semua suku negatif sebagai $Q_1,Q_2,\ldots$ dengan $Q_i\gt 0$ (suku asalnya $-Q_i$). Dalam kedua daftar, pertahankan urutan relatif asli.

Dari hasil sebelumnya,

```math
\sum P_i=+\infty,\quad \sum Q_i=+\infty,
\qquad P_i\to0,\quad Q_i\to0.
```

Mulai pada jumlah 0. Jika 0 lebih besar atau sama dengan target $c$, terlebih dahulu ambil suku negatif berurutan sampai jumlah berada di bawah $c$ (langkah ini berhingga karena deret magnitudo negatif divergen ke $+\infty$).

Sekarang ulangi dua tahap:

1. Tambahkan suku positif berikutnya satu demi satu sampai jumlah **pertama kali** melebihi $c$.
2. Tambahkan suku negatif berikutnya satu demi satu sampai jumlah **pertama kali** kurang dari $c$.

Setiap tahap selalu selesai, karena sisa daftar positif dan negatif tetap memiliki jumlah magnitudo tak hingga.

Di akhir tahap positif, nilai yang diperoleh $U_k\gt c$ dan kelebihannya tidak lebih dari suku positif terakhir yang dipakai:

```math
0\lt U_k-c\le P_{i_k}.
```

Di akhir tahap negatif, diperoleh $D_k\lt c$, dengan

```math
0\lt c-D_k\le Q_{j_k}.
```

Indeks $i_k$ dan $j_k$ menuju tak hingga karena setiap putaran menggunakan setidaknya satu suku dari masing-masing daftar. Maka kedua batas kelebihan tersebut menuju nol.

Jadi $U_k\to c$ dan $D_k\to c$. Semua jumlah parsial di tengah tahap berada di antara kedua nilai lintasan akhir karena penambahan suku pada tahap positif bersifat naik dan pada tahap negatif bersifat turun.

Dengan demikian seluruh jumlah parsial permutasi menuju $c$.

Setiap suku positif dan negatif pada daftar akhirnya digunakan karena kita mengambilnya berurutan dan indeks kedua daftar bertambah tanpa batas. Jika ada suku nol, sisipkan satu suku nol yang belum dipakai setelah setiap siklus sampai habis atau seterusnya jika tak hingga banyak; nol tidak mengubah jumlah.

Ini benar-benar permutasi dari seluruh deret asal, bukan pemilihan sebagian suku.

Teorema ini menunjukkan batas penting bagi aljabar deret tak hingga. Pada banyak bagian analisis berikutnya, kita akan membutuhkan konvergensi mutlak sebelum mengubah urutan jumlah, termasuk ketika mengalikan deret dan mengintegralkan deret. Teorema tambahan akan menetapkan syarat yang lebih tepat.

## Latihan bertingkat

Setiap kali memilih uji, sebutkan syarat dan hasil uji. Jika satu uji tidak memberikan keputusan, gunakan uji lain. Jangan menyebut deret konvergen bersyarat sebelum memeriksa deret asal dan deret magnitudo.

### A. Uji integral dan sisa (1–10)

1. Buktikan dengan uji integral bahwa $\sum_{n=1}^\infty n^{-3/2}$ konvergen.
2. Tentukan konvergensi $\sum_{n=1}^\infty n^{-2/3}$.
3. Tentukan konvergensi $\sum_{n=2}^\infty 1/(n\ln n)$.
4. Tentukan konvergensi $\sum_{n=2}^\infty 1/[n(\ln n)^3]$.
5. Buktikan bahwa $\sum_{n=3}^\infty \ln n/n^2$ konvergen dengan integral.
6. Tentukan konvergensi $\sum_{n=3}^\infty 1/[n\ln n(\ln\ln n)^2]$.
7. Untuk $\sum n^{-2}$, berikan batas atas dan bawah sisa setelah 30 suku.
8. Untuk $\sum n^{-4}$, berapa indeks cukup agar batas atas galat kurang dari $10^{-5}$?
9. Gunakan uji integral untuk membuktikan bahwa $\sum_{n=1}^\infty1/(n+2)^2$ konvergen; berikan batas sisa setelah $N$ suku.
10. Bentuklah fungsi kontinu nonnegatif yang memiliki integral dari 1 ke tak hingga divergen, tetapi deret sampel pada bilangan bulat konvergen. Jelaskan syarat uji integral yang gagal.

### B. Uji rasio (11–20)

11. Tentukan konvergensi $\sum_{n=1}^\infty 7^n/n!$.
12. Tentukan konvergensi $\sum_{n=1}^\infty (n!)^2/(2n)!$.
13. Tentukan konvergensi $\sum_{n=1}^\infty n!/8^n$.
14. Tentukan konvergensi mutlak atau divergensi $\sum_{n=1}^\infty(-1)^n n^2/3^n$.
15. Tentukan konvergensi $\sum_{n=1}^\infty n^n/(n+1)^{n+1}$ dengan uji yang tepat setelah melihat rasio.
16. Tentukan konvergensi $\sum_{n=1}^\infty 2^n/(n+2)!$.
17. Tentukan konvergensi $\sum_{n=1}^\infty(-3)^n/n!$.
18. Jika $a_n\ne0$ dan mulai $n\ge20$ berlaku $|a_{n+1}/a_n|\le0{,}6$, berikan batas sisa mutlak $\sum_{n\gt 20}|a_n|$ dalam $|a_{20}|$.
19. Jika $a_n\ne0$ dan mulai $n\ge10$ berlaku $|a_{n+1}/a_n|\ge1{,}1$, buktikan deret divergen.
20. Tunjukkan dua deret dengan limit rasio 1, satu konvergen dan satu divergen. Gunakan contoh berbeda dari bentuk $1/n$ dan $1/n^2$ yang langsung dipakai sebelumnya.

### C. Uji akar (21–29)

21. Tentukan konvergensi $\sum_{n=1}^\infty((3n-1)/(5n))^n$.
22. Tentukan konvergensi $\sum_{n=1}^\infty((4n+1)/(2n+1))^n$.
23. Tentukan konvergensi mutlak $\sum_{n=1}^\infty(-1)^n(n/(n+2))^{n^2}$ menggunakan uji akar.
24. Tentukan konvergensi $\sum_{n=1}^\infty(\ln(n+1)/(n+1))^n$.
25. Misalkan $a_n=2^{-n}$ pada indeks kelipatan tiga dan nol pada indeks lain. Hitung limsup akar dan tentukan konvergensi.
26. Misalkan $a_n=(1/4)^n$ jika $n$ genap dan $(3/4)^n$ jika $n$ ganjil. Hitung limsup akar.
27. Misalkan $a_n=1/n$ pada indeks genap dan nol pada indeks ganjil. Uji akar memberikan hasil apa? Tentukan konvergensi dengan cara lain.
28. Buktikan bahwa jika limit rasio absolut $0\lt r\lt 1$ ada, limit akar juga $r$.
29. Beri contoh deret yang konvergen meskipun limsup rasio absolutnya tak hingga, lalu jelaskan mengapa tidak bertentangan dengan teorema.

### D. Deret berselang-seling (30–40)

30. Tentukan apakah $\sum(-1)^n/n^{1/3}$ konvergen mutlak, bersyarat, atau divergen.
31. Tentukan status $\sum(-1)^n/n^{5/2}$.
32. Tentukan status $\sum(-1)^n(n+1)/(2n+1)$.
33. Tentukan status $\sum_{n=2}^\infty(-1)^n/(n\ln n)$.
34. Tentukan status $\sum_{n=2}^\infty(-1)^n\ln n/n$.
35. Tentukan status $\sum_{n=1}^\infty(-1)^n n^2/2^n$. Apakah monoton dari suku pertama?
36. Untuk deret $\sum_{n=1}^\infty(-1)^{n+1}/n^2$, berikan batas galat dan tanda galat jika berhenti setelah $N=10$ suku.
37. Untuk $\sum_{n=1}^\infty(-1)^{n+1}/\sqrt n$, tentukan $N$ cukup agar galat kurang dari $0{,}01$.
38. Misalkan $b_{2k-1}=1/k^3$, $b_{2k}=2/k^3$. Tentukan status $\sum(-1)^{n+1}b_n$ meskipun magnitudo tidak monoton.
39. Misalkan $a_{2k-1}=1/k$, $a_{2k}=-1/(k+2)^2$. Tentukan apakah deret konvergen, walaupun suku menuju nol.
40. Jelaskan mengapa pola tanda $+,+,-,+,+,-,\dots$ tidak memenuhi bentuk standar uji Leibniz. Apakah deret demikian pasti divergen?

### E. Mutlak, bersyarat, pengelompokan dan permutasi (41–50)

41. Buktikan bahwa jika $\sum |a_n|$ konvergen, maka $\sum a_n$ memenuhi kriteria Cauchy.
42. Untuk $a_n=(-1)^n/n^2$, tentukan apakah kedua deret bagian positif dan magnitudo negatif konvergen.
43. Untuk $a_n=(-1)^{n+1}/n$, buktikan bahwa jumlah bagian positif dan magnitudo negatif masing-masing divergen.
44. Berikan contoh jumlah parsial yang terbatas, tetapi tidak konvergen, dari suatu deret bertanda.
45. Jelaskan mengapa pengelompokan suku berturutan dari deret konvergen tidak mengubah jumlahnya.
46. Berikan contoh deret divergen yang menjadi konvergen setelah pengelompokan, lalu jelaskan mengapa hal itu tidak berlawanan dengan soal 45.
47. Misalkan $a_n=(-1)^{n+1}/n^2$. Buktikan permutasi sembarang tidak mengubah jumlah.
48. Misalkan $S$ jumlah harmonik berselang-seling. Urutkan dua suku positif diikuti satu suku negatif secara berulang. Buktikan jumlah hasil permutasi $3S/2$.
49. Untuk deret bersyarat, mengapa daftar positif dan negatif masing-masing harus memiliki tak hingga banyak suku? Jelaskan dengan bukti.
50. Dalam algoritme pengurutan Riemann untuk target $c$, jelaskan mengapa setiap fase selesai, mengapa semua suku akhirnya dipakai, dan mengapa jumlah parsial di tengah fase juga menuju $c$.

## Pembahasan latihan

### A. Uji integral

1. $f(x)=x^{-3/2}$ positif menurun pada $[1,\infty)$. Integral $[-2x^{-1/2}]_1^\infty=2$. Jadi deret konvergen.
2. Integral $\int_1^R x^{-2/3}dx=3(R^{1/3}-1)$ divergen, maka deret divergen.
3. $u=\ln x$ mengubah integral menjadi $\int_{\ln2}^\infty du/u$, divergen. Fungsi positif menurun untuk $x\gt 1$.
4. Substitusi sama memberi $\int_{\ln2}^\infty u^{-3}du=1/[2(\ln2)^2]$, berhingga; jadi konvergen.
5. Fungsi $\ln x/x^2$ positif dan turunan $(1-2\ln x)/x^3\lt 0$ pada $x\ge3$. Integrasi parsial: $\int (\ln x)/x^2dx=-(\ln x+1)/x+C$. Integral dari 3 ke tak hingga berhingga, maka deret konvergen.
6. Untuk $x\ge3$, semua faktor penyebut positif dan meningkat. Ganti $u=\ln\ln x$, $du=dx/(x\ln x)$; integral menjadi $\int_{\ln\ln3}^{\infty}u^{-2}du$, berhingga, sehingga konvergen.
7. Batas sisa $1/(30+1)\le R_{30}\le1/30$. Tidak perlu mengetahui jumlah eksaknya.
8. Batas atas $\int_N^\infty x^{-4}dx=1/(3N^3)$. Kita perlu $N^3\gt 100000/3$; karena $33^3=35937$, pilihan $N=33$ cukup (bahkan $32^3=32768$ belum memberi jaminan).
9. $f(x)=(x+2)^{-2}$ positif menurun. Integral dari 1 ke tak hingga $1/3$. Sisa memenuhi $1/(N+3)\le R_N\le1/(N+2)$.
10. Contoh $f(x)=|\sin(\pi x)|$. Pada bilangan bulat $f(n)=0$, tetapi setiap interval satuan mempunyai integral $2/\pi$, sehingga integral tak hingga divergen. Monotonitas tidak berlaku.

### B. Uji rasio

11. Rasio $7/(n+1)\to0\lt 1$. Konvergen.
12. Rasio $(n+1)^2/[(2n+2)(2n+1)]\to1/4\lt 1$. Konvergen.
13. Rasio $(n+1)/8\to+\infty$. Divergen.
14. Rasio absolut $(n+1)^2/(3n^2)\to1/3$. Konvergen mutlak.
15. $a_n=(n/(n+1))^n/(n+1)$. Karena $(1+1/n)^n\to e$, maka $(n+1)a_n\to e^{-1}\gt 0$. Uji perbandingan limit dengan $1/(n+1)$ menunjukkan divergensi. Uji rasio memberi limit 1: dengan perbandingan $a_n\sim e^{-1}/(n+1)$, $a_{n+1}/a_n\to1$, sehingga tidak memberikan keputusan.
16. Rasio $2/(n+3)\to0$, konvergen.
17. Rasio absolut $3/(n+1)\to0$, konvergen mutlak.
18. Untuk $k\ge1$, $|a_{20+k}|\le|a_{20}|(0{,}6)^k$. Jumlah kanan $|a_{20}|\cdot0{,}6/(1-0{,}6)=1{,}5|a_{20}|$.
19. $|a_{10+k}|\ge|a_{10}|(1{,}1)^k$, yang tidak menuju nol karena $a_{10}\ne0$. Deret divergen.
20. Misalnya $\sum1/\sqrt n$ divergen, $\sum1/n^3$ konvergen, berdasarkan kriteria deret-p. Rasio berturut-turut untuk keduanya menuju 1.

### C. Uji akar

21. Akar ke-$n$ $(3n-1)/(5n)\to3/5\lt 1$, konvergen.
22. Akar ke-$n$ menuju $2\gt 1$, divergen.
23. Akar absolut $(n/(n+2))^n=(1+2/n)^{-n}\to e^{-2}\lt 1$. Konvergen mutlak.
24. Akar ke-$n$ $\ln(n+1)/(n+1)\to0$, konvergen.
25. Akar 0 atau $1/2$, sehingga limsup $1/2$. Konvergen.
26. Limsup $3/4$, konvergen.
27. Akar pada indeks genap $(1/n)^{1/n}\to1$, pada indeks ganjil nol. Limsup 1, uji akar tidak pasti. Jumlah deret sama dengan $\sum_{k\ge1}1/(2k)$, divergen.
28. Pilih $\eta\gt 0$ cukup kecil sehingga $r-\eta\gt 0$. Semua rasio pada ekor ada di antara $r-\eta$ dan $r+\eta$. Kalikan sampai indeks $n$, ambil akar ke-$n$, dan gunakan $|a_N|^{1/n}\to1$ serta $(n-N)/n\to1$. Batas limit bawah/atas adalah $r-\eta$ dan $r+\eta$. Karena $\eta$ arbitrer, limitnya $r$.
29. Misalnya $a_{2k-1}=3^{-2k}$, $a_{2k}=3^{-k}$. Kedua subderet geometri konvergen, sedangkan rasio dari ganjil ke genap adalah $3^k\to\infty$. Teorema divergensi memerlukan limit rasio $\gt 1$ atau liminf $\gt 1$, bukan hanya limsup $\gt 1$.

### D. Deret berselang-seling

30. Magnitudo menurun ke nol, maka Leibniz berlaku. Deret magnitudo divergen karena $p=1/3\le1$. Konvergen bersyarat.
31. Deret magnitudo konvergen karena $p=5/2\gt 1$. Konvergen mutlak.
32. Magnitudo $(n+1)/(2n+1)\to1/2\ne0$. Divergen.
33. Magnitudo positif menurun menuju nol, maka deret konvergen. Deret magnitudo divergen karena uji integral dengan $q=1$. Konvergen bersyarat.
34. Magnitudo akhirnya menurun karena $x\gt e$; limit nol. Uji Leibniz memberi konvergensi; integral $\int\ln x/x\,dx=(\ln x)^2/2+C$ divergen. Konvergen bersyarat.
35. Rasio absolut $(n+1)^2/(2n^2)\to1/2\lt 1$, maka konvergen mutlak. Tidak monoton dari awal: $b_1=1/2$, $b_2=1$, $b_3=9/8$.
36. $|S-S_{10}|\le1/11^2=1/121$. Suku ke-11 positif, sehingga $S-S_{10}\ge0$.
37. Batas galat $1/\sqrt{N+1}\lt 1/100$ memerlukan $N+1\gt 10000$. Pilihan $N=10000$ cukup.
38. Deret magnitudo $3\sum_{k=1}^\infty k^{-3}$ konvergen. Jadi konvergen mutlak meskipun pada setiap pasangan genap magnitudonya melonjak.
39. Jumlah parsial genap $\sum_{k=1}^m1/k-\sum_{k=1}^m1/(k+2)^2\to+\infty$. Divergen, walaupun masing-masing suku menuju nol.
40. Pola tanda tidak berganti setiap langkah. Uji Leibniz standar tidak langsung berlaku. Tetapi jika magnitudonya memiliki jumlah mutlak berhingga, deret tetap konvergen, misalnya tanda tersebut ditempel pada $2^{-n}$. Pola tanda saja tidak menentukan hasil.

### E. Mutlak, bersyarat, pengelompokan dan permutasi

41. Untuk setiap $\varepsilon\gt 0$, pilih $N$ sehingga ekor magnitudo $\sum_{k\gt N}|a_k|\lt \varepsilon$. Jika $m\gt n\ge N$, maka $|\sum_{k=n+1}^m a_k|\le\sum_{k=n+1}^m|a_k|\le\sum_{k\gt N}|a_k|\lt \varepsilon$. Itulah kriteria Cauchy.
42. Ya. Deret magnitudo adalah deret-p dengan $p=2$. Bagian positif dan magnitudo negatif keduanya dibatasi deret magnitudo tersebut.
43. Suku negatif berasal dari indeks genap, magnitudonya $1/(2k)$, jumlah divergen. Bagian positif $1/(2k-1)\ge1/(2k)$ juga divergen.
44. $1-1+1-1+\cdots$ memiliki jumlah parsial $1,0,1,0,\ldots$, terbatas tapi tidak konvergen.
45. Jika blok pertama sampai ke-$j$ berakhir pada indeks $n_j$, jumlah parsial blok adalah persis $S_{n_j}$. Subsequence dari barisan konvergen memiliki limit sama.
46. Deret pada soal 44 menjadi $(1-1)+(1-1)+\cdots=0$. Teorema soal 45 dimulai dari *deret asal konvergen*, sedangkan di sini deret asal divergen. Tidak ada kontradiksi.
47. Magnitudonya berjumlah berhingga. Untuk setiap $\varepsilon\gt 0$, pilih himpunan awal indeks sampai $N$ dengan ekor mutlak kurang dari $\varepsilon/2$. Permutasi akan memasukkan semua indeks tersebut setelah jumlah suku cukup besar; suku tambahan hanya berasal dari ekor dan kontribusinya paling besar $\varepsilon/2$. Maka limit jumlah baru sama dengan limit asal.
48. Definisikan $H_m=\sum_{k=1}^m1/k$. Jumlah setelah $m$ blok dua positif satu negatif adalah

```math
T_m=\sum_{k=1}^{2m}\frac1{2k-1}
-\frac12H_m.
```

Jumlah harmonik berselang-seling setelah $4m$ suku adalah

```math
S_{4m}=\sum_{k=1}^{2m}\frac1{2k-1}
-\frac12H_{2m}.
```

Maka $T_m=S_{4m}+\frac12(H_{2m}-H_m)$. Perhatikan pula $S_{2m}=H_{2m}-H_m$, dengan memisahkan suku genap dalam $H_{2m}$. Jadi $T_m=S_{4m}+\frac12S_{2m}\to3S/2$. Jumlah parsial di tengah blok berbeda dengan jumlah ujung blok paling banyak beberapa suku yang menuju nol; seluruh permutasi konvergen ke $3S/2$.

49. Karena deret mutlak divergen tetapi deret semula konvergen, kedua deret nonnegatif bagian positif dan magnitudo negatif divergen. Jika satu bagian hanya memiliki finit banyak suku tak nol, jumlahnya berhingga. Kontradiksi. Jadi keduanya tak hingga.
50. Setiap fase memakai daftar yang sisa jumlahnya tak hingga, sehingga melampaui target dalam finit langkah. Dalam suatu fase yang benar-benar mulai dari sisi berlawanan, setidaknya satu suku terpakai. Maka indeks kedua daftar tumbuh tanpa batas dan setiap suku akhirnya masuk; nol disisipkan teratur. Selisih dari target saat fase berakhir dibatasi magnitudo suku terakhir yang menuju nol. Di tengah fase, jumlah bergerak monoton di antara kedua nilai akhir fase yang keduanya mendekati target. Karena itu limit seluruh jumlah parsial adalah $c$.

## Evaluasi penguasaan

1. Buktikan uji integral beserta dua batas sisa dengan diagram persegi panjang dalam pikiran atau ketaksamaan pada $[n,n+1]$. Nyatakan hipotesis secara tepat.
2. Tentukan konvergensi $\sum_{n=3}^\infty1/[n(\ln n)^2]$. Berikan batas atas sisa setelah $N$ suku indeks terakhir $N$.
3. Tentukan konvergensi mutlak atau divergensi $\sum_{n=1}^\infty(-1)^n 4^n/(n!)^2$.
4. Jika $a_n=(2/3)^n$ untuk $n$ ganjil dan $a_n=0$ untuk $n$ genap, tentukan status deret melalui limsup akar dan jelaskan mengapa rasio tidak cocok.
5. Tentukan konvergensi $\sum_{n=1}^\infty((n+1)/(n+3))^{2n^2}$.
6. Buktikan uji deret berselang-seling menggunakan kedua barisan jumlah parsial. Turunkan batas sisa.
7. Tentukan apakah $\sum_{n=1}^\infty(-1)^n/n^{3/4}$ konvergen mutlak atau bersyarat. Berikan indeks $N$ yang menjamin galat absolut kurang dari $0{,}01$.
8. Berikan contoh ketika uji Leibniz gagal karena magnitudo tidak monoton, tetapi deret tetap konvergen bersyarat. Buktikan konvergensi dan kegagalan konvergensi mutlak.
9. Buktikan bahwa semua permutasi dari deret konvergen mutlak mempunyai jumlah sama. Jelaskan mengapa pembuktian ini tidak berlaku untuk deret bersyarat.
10. Buktikan Teorema Pengurutan Kembali Riemann untuk target $c=-2$ dengan prosedur umum, dan jelaskan apa yang terjadi dengan suku nol yang mungkin muncul tak hingga kali.

### Pembahasan evaluasi

1. Asumsikan $f$ kontinu, nonnegatif, tidak meningkat pada ekor interval dan $a_n=f(n)$. Untuk $x\in[n,n+1]$, $f(n+1)\le f(x)\le f(n)$. Integrasikan, jumlahkan sampai $m$, dan gunakan keterbatasan jumlah parsial/monotonitas integral untuk dua arah konvergensi. Jika jumlah berhingga, mulai perbandingan dari $n=N$ atau $n=N+1$ sesuai persegi panjang atas/bawah lalu ambil limit. Hasil $\int_{N+1}^\infty f\le R_N\le\int_N^\infty f$.
2. Substitusi $u=\ln x$ pada integral menghasilkan $\int u^{-2}du$, berhingga. Batas sisa untuk indeks akhir $N\ge3$ adalah $R_N\le1/\ln N$.
3. Rasio magnitudo $4/(n+1)^2\to0$. Konvergen mutlak.
4. Akar magnitudo bergantian antara $2/3$ dan 0; limsup $2/3\lt 1$, sehingga konvergen mutlak. Rasio pada indeks genap memerlukan pembagian oleh nol.
5. Akar ke-$n$ adalah $((n+1)/(n+3))^{2n}=(1+2/(n+1))^{-2n}\to e^{-4}\lt 1$. Deret konvergen.
6. Jika $b_n$ akhirnya tidak meningkat dan menuju nol, setelah membuang finit banyak suku, selisih jumlah parsial genap berturut-turut nonnegatif; selisih jumlah parsial ganjil berturut-turut nonpositif. Genap berada di bawah ganjil. Kedua barisan monoton terbatas konvergen; jarak antara keduanya menuju nol karena besar suku menuju nol. Jadi limit sama, dan jumlah sebenarnya berada antara dua jumlah parsial berturutan. Lebar intervalnya $b_{N+1}$, memberi batas sisa.
7. Leibniz berlaku karena $n^{-3/4}$ menurun menuju nol. Deret magnitudo divergen karena $p=3/4\le1$, jadi bersyarat. Batas galat $(N+1)^{-3/4}\lt 1/100$ meminta $N+1\gt 100^{4/3}$. Pilihan $N=465$ cukup karena $466^{3/4}\gt 100$.
8. Definisikan $b_{2k-1}=1/k$ dan $b_{2k}=1/k+1/k^2$, lalu $a_n=(-1)^{n+1}b_n$. Magnitudo meningkat pada setiap langkah ganjil ke genap, sehingga syarat monoton akhirnya gagal. Namun pasangan suku berurutan memberi $a_{2k-1}+a_{2k}=-1/k^2$, deret pasangan konvergen. Jumlah parsial ganjil berbeda dari genap tetangga sebesar suku yang menuju nol; jadi seluruh jumlah parsial konvergen. Magnitudo memiliki jumlah divergen karena setidaknya memuat harmonik pada indeks ganjil. Maka konvergen bersyarat.
9. Pilih $N$ agar ekor mutlak kurang dari $\varepsilon/2$ dan $|S-S_N|\lt \varepsilon/2$. Karena permutasi mencakup setiap indeks sekali, untuk semua $m$ cukup besar, jumlah permutasi $T_m$ mengandung seluruh indeks 1 sampai $N$. Selisih $T_m-S_N$ berasal hanya dari ekor dan dibatasi jumlah mutlak ekor. Maka $|T_m-S|\lt \varepsilon$. Pada deret bersyarat tidak ada ekor mutlak berhingga, sehingga langkah pengendalian selisih gagal.
10. Deret bersyarat mempunyai daftar positif $P_i$ dan negatif $-Q_i$ dengan $\sum P_i$ dan $\sum Q_i$ divergen ke $+\infty$, sementara $P_i,Q_i\to0$. Mulai dari nol, ambil suku negatif sampai kurang dari $-2$, lalu positif sampai melebihi $-2$, lalu negatif sampai di bawahnya, dan ulangi. Lintasan ujung fase melampaui target paling besar suku terakhir pada fase tersebut, yang menuju nol. Fase selalu berhingga dan memakai setidaknya satu suku, sehingga setiap daftar digunakan seluruhnya. Jumlah parsial tengah fase berada di antara dua nilai ujung yang menuju $-2$. Suku nol dapat disisipkan satu per fase tanpa mengubah jumlah. Maka seluruh permutasi konvergen ke $-2$.

## Pemeriksaan diri

- Dapatkah saya menyebutkan kapan uji integral berlaku dan kapan hanya membuktikan konvergensi, bukan nilai jumlah?
- Apakah saya menggunakan indeks sisa yang tepat ketika mengestimasi galat?
- Jika ada suku negatif atau nol, apakah uji rasio masih sah?
- Apakah saya membedakan limsup dan liminf pada rasio, dan memakai limsup yang tepat pada uji akar?
- Jika uji tidak memberikan keputusan, dapatkah saya memilih bukti lain?
- Apakah syarat monoton akhirnya dibedakan dari monoton sejak suku pertama?
- Dapatkah saya menjelaskan mengapa konvergensi mutlak menjamin perubahan urutan, sedangkan bersyarat tidak?
- Dapatkah saya membuktikan jumlah hasil pengelompokan sah tanpa memakai hasil yang justru belum dibuktikan?

## Kredit sumber dan batas cakupan

- **R6, Mark Zegarelli, *Calculus II For Dummies* (2008), Bab 12, hlm. 261–282 (khususnya 270–282):** uji integral, rasio, akar, deret berselang-seling, klasifikasi mutlak dan bersyarat. Hlm. 271 tidak menyatakan syarat positif/monoton integral secara lengkap; contoh penyangkal diberikan di sini. Hlm. 273–275 menulis rasio dan akar tanpa nilai mutlak untuk konteks positif; bagian ini memperjelas penggunaan nilai mutlak dan syarat penyebut rasio tidak nol. Hlm. 275 menggunakan definisi alternating terlalu luas (tak hingga banyak suku positif dan negatif); uji Leibniz memerlukan pola tanda yang teratur. Hlm. 277 memakai keterbatasan jumlah parsial sebagai alasan konvergensi; alasan yang benar adalah kriteria Cauchy dari konvergensi mutlak. Hlm. 278, $\ln n/n$ belum menurun sejak indeks 2 tetapi menurun pada ekor. Hlm. 282 mengusulkan pemisahan suku berdasarkan tanda; di sini analisis dilakukan melalui jumlah parsial dan tidak mengurangi dua ketakhinggaan.
- **R4, Michael Spivak, *Calculus*, edisi keempat, Bab 23, hlm. 471–488:** definisi deret, kriteria Cauchy, uji rasio/integral (476–479), konvergensi mutlak dan teorema Leibniz (480–482), contoh perubahan urutan, teorema pengurutan kembali Riemann serta invariansi mutlak (482–486). Latihan 1–6 hlm. 489–492: keluarga deret positif, logaritma, faktorial serta implikasi konvergensi; latihan 9 hlm. 493: uji akar dan hubungan rasio; latihan 22–26 hlm. 495–496: uji Dirichlet/Abel dan keterbatasan jumlah parsial. Uji Dirichlet/Abel, perkalian Cauchy (hlm. 486–488), dan perluasan deret tak hingga akan didalami pada bagian lanjut.
- **R7, Richard Courant dan Herbert Robbins, *What Is Mathematics?*, edisi kedua, Supplement VIII §3, hlm. 472–482 (khususnya 472–475 dan 479–481):** arti deret sebagai limit jumlah parsial, deret tanda bergantian, perkiraan galat suku pertama yang dibuang pada contoh trigonometrik, harmonik dan deret-p. Bagian zeta, Euler product, deret fungsi, dan Taylor akan digunakan pada bab analisis berikutnya.

Semua contoh, latihan dan pembahasan disusun mandiri. Bagian ini mencakup CII10.06–10.
