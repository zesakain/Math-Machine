# Bab PC 11.1 C — Limit fungsi, kontinuitas, dan iterasi

Kita telah menggunakan limit untuk membicarakan barisan, deret, dan perubahan suatu besaran. Sekarang kita membangun bahasa limit bagi fungsi dengan masukan real.

Tujuannya adalah memahami bagaimana sebuah fungsi berperilaku di sekitar suatu titik, bahkan ketika nilai fungsi pada titik tersebut hilang atau berbeda. Setelah itu kita akan menghubungkan limit dengan kontinuitas, keberadaan solusi persamaan, dan perilaku iterasi.

Bab ini merupakan persiapan ketat untuk Calculus I. Kita membuktikan estimasi lokal secara langsung, tetapi menunda pembuktian penuh beberapa teorema global yang memerlukan fondasi lebih lanjut.

## 1. Limit fungsi: yang diamati adalah sekitar titik

**Kredit sumber:** R4, Michael Spivak, *Calculus*, edisi keempat (2008), Bab 5 hlm. cetak 90–114 (PDF 109–133); R7, Richard Courant dan Herbert Robbins, direvisi Ian Stewart, *What Is Mathematics?* edisi kedua (1996), Bab VI §3 hlm. 303–310 (PDF 328–335); R3, Silvanus P. Thompson dan Martin Gardner, *Calculus Made Easy*, edisi 1998, Preliminary Chapter 2 hlm. 18–29 (PDF 25–36).

### 1.1 Dari barisan ke fungsi real

Untuk barisan, kita memeriksa anggota dengan indeks bulat yang semakin besar. Jika barisan mempunyai limit, maka mulai suatu indeks tertentu, semua anggota berikutnya berada di dalam toleransi yang diinginkan.

Untuk fungsi real, gagasan serupa digunakan, tetapi kita mengamati **semua masukan sah yang cukup dekat** dengan suatu titik $a$.

Contoh:

```math
f(x)=2x+3.
```

Ketika masukan $x$ mendekati empat, hasil $2x+3$ mendekati sebelas. Kita dapat menjelaskan hubungan galatnya:

```math
|f(x)-11|=2|x-4|.
```

Jika kita menginginkan hasil berbeda dari sebelas kurang dari $0.01$, cukup meminta masukan berbeda dari empat kurang dari $0.005$.

Notasi matematisnya:

```math
\lim_{x\to4}(2x+3)=11.
```

Kata *limit*, terkait Latin *limes* (batas), bukan berarti nilai yang tidak boleh dilampaui. Fungsi bisa mendekati nilai itu dari bawah, dari atas, bergantian, atau sejak awal bernilai sama dengan limitnya.

### 1.2 Limit tidak selalu sama dengan nilai fungsi

Pertimbangkan tiga fungsi:

```math
f(x)=x+5,
```

```math
g(x)=\frac{x^2-25}{x-5},\qquad x\ne5,
```

```math
h(x)=
\begin{cases}
x+5,&x\ne5,\\
-8,&x=5.
\end{cases}
```

Pada semua masukan $x\ne5$, ketiga fungsi memberi hasil yang sama, yaitu $x+5$. Untuk $g$, ini mengikuti pembatalan faktor $x-5$ yang hanya sah ketika $x\ne5$.

Di titik lima, statusnya berbeda: $f(5)=10$, $g(5)$ tidak terdefinisi, dan $h(5)=-8$.

Namun ketiga limitnya di lima sama dengan sepuluh. Yang menentukan limit adalah nilai di sekitar titik, bukan nilai tepat pada titik itu.

Kemungkinan ini penting untuk persamaan rasional. Pembatalan faktor membantu mengetahui perilaku sekitar titik, tetapi tidak otomatis mengubah domain awal.

### 1.3 Limit merupakan sifat lokal

Jika dua fungsi mempunyai nilai yang sama bagi semua masukan yang cukup dekat dengan $a$ tetapi bukan $a$, limit keduanya di $a$ sama jika salah satunya mempunyai limit itu.

Misalnya, ubah $f(x)=2x$ menjadi suatu fungsi yang bernilai $2x$ pada $-1<x<1$, tetapi bernilai $1000$ bagi $x\ge1$ atau $x\le-1$. Perubahan yang jauh dari nol tidak memengaruhi limit pada nol.

Kita tidak mengatakan dua fungsi itu identik pada seluruh domain. Kita mengatakan bahwa persoalan limit pada satu titik hanya membutuhkan informasi yang lokal terhadap titik tersebut.

### 1.4 Mendekati bukan peristiwa waktu

Frasa “$x$ mendekati $a$” adalah bahasa singkat yang membantu intuisi. Pada garis real, tidak ada satu titik yang menjadi titik berikutnya untuk setiap titik. Di antara dua real yang berbeda selalu ada real lain.

Definisi limit tidak mengharuskan suatu benda menempuh semua nilai real dalam urutan waktu. Ia menyatakan hubungan antara dua toleransi jarak: jarak masukan dari $a$ dan jarak hasil dari $L$.

R7 mengembangkan gagasan ini sebagai cara mengganti intuisi gerak yang ambigu dengan pernyataan matematis statis. Kita sudah melihat pada persoalan Zeno bahwa pembagian lintasan menjadi banyak potongan tidak menentukan aturan waktu secara otomatis.

## 2. Epsilon, delta, urutan kuantifier, dan penyangkalan

**Kredit sumber:** R4 Bab 5 hlm. 90–114, terutama hlm. 96–105; R7 VI §3 hlm. 303–310.

### 2.1 Menentukan domain pendekatan

Misalkan $f:D\to\mathbb R$ dan $a$ suatu titik akumulasi domain $D$. Artinya, di setiap lingkungan terbuka $a$ terdapat sedikitnya satu masukan dari $D$ yang berbeda dari $a$, sekecil apa pun lingkungan itu dipilih.

Kita tidak meminta $a$ sendiri termasuk $D$. Sebuah titik lubang dapat menjadi titik akumulasi walaupun fungsi tidak didefinisikan tepat di sana.

R4 pada mulanya memakai fungsi yang terdefinisi pada seluruh lingkungan berlubang, kemudian membahas pendekatan satu sisi secara terpisah. Di sini kita memakai formulasi relatif terhadap domain $D$, yang mencakup bentuk tersebut dan situasi domain terbatas.

Jika $a$ tidak merupakan titik akumulasi, kondisi universal di bawah dapat menjadi hampa karena tidak ada masukan lain yang memenuhi syarat. Tanpa hipotesis akumulasi, setiap nilai tampak memenuhi kondisi limit; kita tidak menyebut hal itu sebagai limit tunggal yang bermakna.

### 2.2 Definisi formal

Pilih $L$ real. Kita mengatakan:

```math
\lim_{\substack{x\to a\\x\in D}}f(x)=L
```

jika:

```math
\boxed{
\forall\varepsilon>0\ \exists\delta>0\ \forall x\in D:
\quad
0<|x-a|<\delta\ \Longrightarrow\ |f(x)-L|<\varepsilon.
}
```

Simbol $\varepsilon$ (epsilon) dan $\delta$ (delta) adalah huruf Yunani yang digunakan sebagai penanda dua besaran positif.

Makna peran keduanya:

- $\varepsilon$ adalah toleransi hasil yang harus dapat kita penuhi, sekecil apa pun.
- $\delta$ adalah jarak masukan yang kita pilih sebagai respons terhadap toleransi tersebut.
- Setelah $\delta$ dipilih, **setiap** masukan sah dalam jarak yang ditentukan harus menghasilkan nilai dalam toleransi.

Pada definisi, ketaksamaan $0<|x-a|$ mengeluarkan titik $a$ dengan sengaja. Itulah alasan perubahan nilai fungsi pada titik $a$ tidak mengubah limitnya.

### 2.3 Urutan kuantifier adalah isi definisi

Kuantifier adalah penanda cakupan suatu pernyataan, misalnya “untuk setiap” atau “ada”.

Definisi limit menyebut setiap toleransi $\varepsilon$ terlebih dahulu. Kita kemudian boleh memilih $\delta$ yang bergantung pada $\varepsilon$, titik $a$, dan fungsi yang sedang dibuktikan. Setelah itu semua $x$ dalam lingkungan harus diuji menggunakan satu $\delta$ tersebut.

Jangan menukar pernyataan menjadi “untuk setiap $\delta>0$ ada $\varepsilon>0$”. Pernyataan yang terbalik hanya meminta toleransi yang mungkin sangat besar.

Contoh: fungsi $f(x)=4$ tidak memiliki limit nol di titik asal. Namun definisi yang terbalik dapat terpenuhi dengan memilih $\varepsilon=5$ untuk setiap $\delta$. Jadi kuantifier terbalik tidak membedakan calon limit yang salah.

Demikian pula, kita tidak boleh memilih $\delta$ setelah melihat satu $x$ bermasalah lalu mengecilkannya hanya untuk mengeluarkan masukan tersebut. Definisi menuntut satu radius masukan yang cocok untuk semua masukan di dalamnya.

### 2.4 Negasi definisi yang tepat

Untuk menyangkal bahwa limitnya $L$, negasikan definisi secara berurutan.

```math
\exists\varepsilon_0>0\ \forall\delta>0\ \exists x\in D:
\quad
0<|x-a|<\delta
\quad\text{dan}\quad
|f(x)-L|\ge\varepsilon_0.
```

Kuantifier di depan setiap besaran berbalik. Penyangkalan terhadap implikasi berarti hipotesisnya benar, tetapi kesimpulannya salah. Tanda $<$ pada toleransi hasil berubah menjadi $\ge$.

Contoh: sangkal $\lim_{x\to0}3x=1$. Pilih $\varepsilon_0=1/2$. Untuk setiap $\delta>0$, ambil $x=\min\{\delta/2,1/12\}>0$.

Kita mempunyai $0<x<\delta$, tetapi $3x\le1/4$. Jadi $|3x-1|\ge3/4\ge1/2$. Calon limit satu ditolak, walaupun fungsi sebenarnya memiliki limit nol.

Menolak satu calon limit tidak berarti fungsi tidak mempunyai limit sama sekali. Untuk kesimpulan kedua, kita harus menolak semua calon limit, misalnya dengan dua barisan pendekatan yang memberi hasil berbeda.

### 2.5 Limit tunggal

Andaikan $f$ mempunyai dua limit $L$ dan $M$ di titik akumulasi yang sama. Jika $L\ne M$, pilih $\varepsilon=|L-M|/3>0$.

Kedua asumsi limit memberi radius positif $\delta_1,\delta_2$. Ambil $\delta=\min\{\delta_1,\delta_2\}$.

Karena $a$ titik akumulasi $D$, terdapat $x\in D$ dengan $0<|x-a|<\delta$. Maka:

```math
\begin{aligned}
|L-M|
&\le |L-f(x)|+|f(x)-M|\\
&<2\varepsilon=\frac23|L-M|.
\end{aligned}
```

Mustahil bagi bilangan positif. Jadi $L=M$.

Di sinilah pentingnya keberadaan masukan sah selain $a$ yang mendekati titik tersebut. Tanpa itu, kita tidak bisa memilih $x$ yang digunakan dalam kontradiksi.

### 2.6 Mengubah syarat sederhana tanpa mengubah makna

Notasi $\lim_{x\to a}f(x)$ menggunakan huruf $x$ sebagai variabel pengikat; huruf tersebut dapat diganti. Misalnya $\lim_{t\to a}f(t)$ menyatakan hal yang sama.

Jika $h=x-a$, maka $0<|x-a|<\delta$ setara dengan $0<|h|<\delta$. Karena itu:

```math
\lim_{x\to a}f(x)=\lim_{h\to0}f(a+h),
```

dengan domain $h$ yang sesuai, yakni $a+h\in D$.

Definisi dengan kesimpulan $|f(x)-L|\le\varepsilon$ untuk setiap toleransi positif juga ekuivalen dengan definisi tegas: untuk mendapatkan $<\varepsilon$, terapkan versi lemah pada toleransi $\varepsilon/2$.

Sebaliknya, syarat “jika hasil dekat dengan limit, maka masukan dekat dengan titik” tidak setara. Fungsi konstan dapat mempunyai hasil sama di semua masukan termasuk masukan yang jauh dari $a$. Definisi limit adalah implikasi dari kedekatan masukan ke kedekatan hasil, bukan kebalikannya.

### 2.7 Densitas rasional dan irasional sebagai penyangkal

Kita telah mengenal bahwa bilangan rasional dan irasional keduanya padat pada garis real.

Definisikan $f(x)=2$ pada masukan rasional dan $f(x)=-1$ pada masukan irasional. Di lingkungan sekecil apa pun sekitar titik $a$, terdapat masukan berbeda dari $a$ dari kedua golongan.

Seandainya sebuah limit $L$ ada, dengan $\varepsilon=1$ kedua nilai harus berada di antara $L-1$ dan $L+1$. Tetapi jarak antara dua dan negatif satu adalah tiga, lebih besar daripada panjang interval tersebut (dua). Kontradiksi.

Jadi fungsi tidak mempunyai limit pada titik real mana pun. Ini bukan sekadar grafik yang bergerigi; kita telah memberikan penyangkalan universal menggunakan densitas.

## 3. Estimasi delta: linear, kuadrat, resiprokal, dan akar

**Kredit sumber:** R4 Bab 5 hlm. 92–105 dan latihan hlm. 107–108; R7 VI §3 hlm. 303–307. Pendekatan estimasi fungsi rasional di interval terbatas juga bersumber pada R7 Supplement VI §2 hlm. 327–328.

Pertanyaan utama dalam pembuktian limit adalah bagaimana memilih $\delta$ setelah $\varepsilon$ diberikan. Untuk fungsi sederhana kita dapat mencari hubungan aljabar yang mengubah galat hasil menjadi faktor jarak masukan.

### 3.1 Fungsi linear

Buktikan:

```math
\lim_{x\to2}(7x-4)=10.
```

Ambil sembarang $\varepsilon>0$. Hitung:

```math
|(7x-4)-10|=7|x-2|.
```

Pilih $\delta=\varepsilon/7$. Jika $0<|x-2|<\delta$, maka $7|x-2|<7\delta=\varepsilon$.

Ini membuktikan definisi limit.

Untuk bentuk umum $f(x)=mx+b$ di $a$, galatnya $|m||x-a|$. Jika $m\ne0$, pilih $\delta=\varepsilon/|m|$. Jika $m=0$, fungsi konstan; galat selalu nol sehingga radius positif sembarang dapat dipilih.

### 3.2 Fungsi kuadrat dan dua pembatasan sekaligus

Buktikan $\lim_{x\to-2}x^2=4$.

Faktorkan:

```math
|x^2-4|=|x+2||x-2|.
```

Faktor $|x+2|$ adalah jarak masukan dari $a=-2$. Faktor lainnya juga bergantung pada $x$. Agar dapat mengontrolnya, pertama-tama batasi $|x+2|<1$. Dari ketaksamaan segitiga:

```math
|x-2|=|(x+2)-4|\le |x+2|+4<5.
```

Dengan pembatasan itu, galat $|x^2-4|<5|x+2|$.

Pilih:

```math
\delta=\min\left\{1,\frac{\varepsilon}{5}\right\}.
```

Jika $0<|x+2|<\delta$, maka kedua kebutuhan dipenuhi sekaligus: faktor kedua dibatasi lima, dan $5|x+2|<\varepsilon$.

Secara umum, untuk membuktikan $\lim_{x\to a}x^2=a^2$, dengan $|x-a|<1$ kita memperoleh $|x+a|\le|x-a|+2|a|<1+2|a|$. Jadi pilihan yang cukup:

```math
\delta=\min\left\{1,\frac{\varepsilon}{1+2|a|}\right\}.
```

Kita tidak perlu mencari $\delta$ terbesar. Satu pilihan positif yang memenuhi definisi sudah memadai.

### 3.3 Resiprokal: menjauhkan penyebut dari nol

Buktikan $\lim_{x\to-4}1/x=-1/4$.

Untuk $x\ne0$:

```math
\left|\frac1x+\frac14\right|
=\frac{|x+4|}{4|x|}.
```

Kita tidak boleh membatasi pecahan ini hanya dengan membuat pembilang kecil; penyebut juga harus tidak terlalu kecil.

Tetapkan $|x+4|<2$. Ketaksamaan segitiga terbalik memberi $|x|\ge4-|x+4|>2$. Maka:

```math
\frac{|x+4|}{4|x|}
<\frac{|x+4|}{8}.
```

Pilih $\delta=\min\{2,8\varepsilon\}$. Jika $0<|x+4|<\delta$, penyebut bukan nol dan galat kurang dari $\varepsilon$.

Untuk $a\ne0$, bentuk umum serupa. Batasi $|x-a|<|a|/2$, sehingga $|x|>|a|/2$.

```math
\left|\frac1x-\frac1a\right|
=\frac{|x-a|}{|x||a|}
<\frac{2|x-a|}{|a|^2}.
```

Maka cukup pilih:

```math
\delta=\min\left\{\frac{|a|}{2},
\frac{\varepsilon |a|^2}{2}\right\}.
```

Syarat $a\ne0$ penting. Rumus ini bukan bukti bahwa limit $1/x$ pada nol mempunyai nilai berhingga.

### 3.4 Fungsi rasional dan estimasi penyebut

Ambil $r(x)=(x+1)/(x+3)$ di dekat $a=2$. Nilai calon limit $3/5$.

```math
\left|\frac{x+1}{x+3}-\frac35\right|
=\frac{2|x-2|}{5|x+3|}.
```

Jika $|x-2|<1$, maka $x+3>4$. Jadi galat lebih kecil dari $|x-2|/10$.

Dengan pilihan $\delta=\min\{1,10\varepsilon\}$, limit $3/5$ terbukti.

Perhatikan bahwa penyebut yang mendekati bilangan bukan nol dapat dipertahankan jauh dari nol melalui pembatasan lingkungan. Ketika calon limit penyebut nol, metode pembagian limit secara otomatis tidak berlaku.

### 3.5 Rasionalisasi dan domain akar

Untuk membuktikan $\lim_{x\to9}\sqrt{x}=3$, gunakan identitas:

```math
|\sqrt{x}-3|=\frac{|x-9|}{\sqrt{x}+3},\qquad x\ge0.
```

Penyebut paling kecil tiga. Tentukan $\delta=\min\{1,3\varepsilon\}$. Jika $0<|x-9|<\delta$, masukan berada dekat sembilan dan tetap positif, serta galat paling besar $|x-9|/3<\varepsilon$.

Secara umum, jika $a>0$, kita dapat merasionalisasikan:

```math
|\sqrt{x}-\sqrt a|
=\frac{|x-a|}{\sqrt{x}+\sqrt a}
\le\frac{|x-a|}{\sqrt a}
\quad(x\ge0).
```

Pilihan $\delta=\min\{a/2,\varepsilon\sqrt a\}$ cukup. Untuk $a=0$, jangan membagi dengan $\sqrt a=0$. Pada domain $x\ge0$, gunakan langsung $\sqrt{x}<\varepsilon$ jika $0\le x<\varepsilon^2$.

### 3.6 Lubang yang disederhanakan

Pertimbangkan:

```math
\lim_{x\to4}\frac{\sqrt{x}-2}{x-4}.
```

Pada $x\ge0$ dan $x\ne4$, kalikan pembilang dan penyebut dengan $\sqrt{x}+2$, yang tidak nol.

```math
\frac{\sqrt{x}-2}{x-4}=\frac1{\sqrt{x}+2}.
```

Rumus kanan terdefinisi pada empat, bernilai $1/4$. Tetapi kita belum menambahkan titik itu ke domain fungsi awal; kita hanya menganalisis limit lokalnya.

Bahkan dapat dibuktikan langsung:

```math
\begin{aligned}
\left|\frac1{\sqrt{x}+2}-\frac14\right|
&=\frac{|\sqrt{x}-2|}{4(\sqrt{x}+2)}\\
&=\frac{|x-4|}{4(\sqrt{x}+2)^2}\\
&\le\frac{|x-4|}{16}.
\end{aligned}
```

Maka pilih $\delta=\min\{1,16\varepsilon\}$. Ini membuktikan limit $1/4$ tanpa memasukkan nilai yang tidak sah.

### 3.7 Hukum limit dan alasan syaratnya

Jika limit berhingga $f(x)\to L$ dan $g(x)\to M$ di titik yang sama, pada domain pendekatan bersama berlaku:

```math
\begin{aligned}
f(x)+g(x)&\to L+M,\\
f(x)g(x)&\to LM,\\
f(x)/g(x)&\to L/M\qquad(M\ne0).
\end{aligned}
```

Untuk jumlah, beri masing-masing galat paling tinggi $\varepsilon/2$, lalu gunakan ketaksamaan segitiga pada jumlah.

Untuk produk, uraikan:

```math
f(x)g(x)-LM=f(x)(g(x)-M)+M(f(x)-L).
```

Karena $f(x)\to L$, kita dapat lebih dahulu membatasi $|f(x)-L|<1$, sehingga $|f(x)|<|L|+1$. Kemudian pilih toleransi $|g(x)-M|<\varepsilon/[2(|L|+1)]$ dan $|f(x)-L|<\varepsilon/[2(|M|+1)]$. Ambil radius minimum dari semua kebutuhan. Ketaksamaan segitiga membuat galat produk kurang dari $\varepsilon$.

Untuk kebalikan, $g(x)\to M\ne0$ memungkinkan $|g(x)-M|<|M|/2$. Maka $|g(x)|>|M|/2$ dan:

```math
|1/g(x)-1/M|\le\frac{2|g(x)-M|}{|M|^2}.
```

Dengan memilih toleransi yang cukup kecil, kebalikan mempunyai limit $1/M$. Hukum bagi mengikuti hukum produk dengan kebalikan.

Kondisi ini cukup untuk menghitung banyak limit. Tetapi tidak semua operasi yang hasilnya memiliki limit mengharuskan setiap komponennya mempunyai limit.

Misalnya, biarkan $f(x)=\sin(1/x)$ dan $g(x)=-\sin(1/x)$ pada $x\ne0$. Keduanya tidak mempunyai limit di nol, tetapi jumlahnya identik nol dan memiliki limit nol.

### 3.8 Batas lokal dan teorema apit

Jika limit $f(x)\to L$ berhingga, pilih $\varepsilon=1$. Dalam lingkungan yang cukup kecil, $|f(x)|\le|L|+|f(x)-L|<|L|+1$. Jadi fungsi terbatas secara lokal pada lingkungan berlubang. Nilai di titik lubang sendiri tidak memengaruhi kesimpulan tersebut.

Jika $u(x)\le f(x)\le v(x)$ pada lingkungan berlubang yang sesuai, dan kedua pembatas mempunyai limit sama $L$, maka $f(x)\to L$.

Alasannya: untuk toleransi $\varepsilon>0$, pilih radius yang memastikan kedua pembatas berada antara $L-\varepsilon$ dan $L+\varepsilon$. Ambil radius minimum. Karena $f$ terkurung di antara keduanya, $|f(x)-L|<\varepsilon$.

Ini **teorema apit** (*squeeze theorem*), yang telah dikenalkan dalam konteks barisan. Kita tidak memerlukan rumus eksplisit bagi fungsi tengah selama batas-batasnya sah.

Contoh:

```math
f(x)=x^2\cos(3/x),\qquad x\ne0.
```

Karena $|\cos(3/x)|\le1$, berlaku $|f(x)|\le x^2$. Jika $0<|x|<\sqrt\varepsilon$, maka $|f(x)|<\varepsilon$. Jadi limit nol, walaupun faktor kosinus berosilasi tanpa henti di dekat nol.

Lebih umum, jika $g(x)\to0$ dan $|h(x)|\le M$ secara lokal untuk suatu konstanta berhingga $M$, maka $g(x)h(x)\to0$. Jika $M>0$, kendalikan $|g(x)|<\varepsilon/M$. Bila $M=0$, produknya identik nol pada lingkungan itu. Jadi faktor yang berosilasi tidak selalu merusak limit ketika amplitudonya dapat dikendalikan.

## 4. Limit satu sisi, tak hingga, dan osilasi

**Kredit sumber:** R4 Bab 5 hlm. 95–99, 106–114; R7 VI §3 hlm. 303–310; R7 Supplement VI §1 hlm. 322–327.

### 4.1 Pendekatan dari satu sisi

Limit sisi kanan $\lim_{x\to a^+}f(x)=L$ berarti untuk setiap $\varepsilon>0$ ada $\delta>0$ sehingga bagi setiap masukan sah dengan $0<x-a<\delta$, berlaku $|f(x)-L|<\varepsilon$.

Untuk sisi kiri $\lim_{x\to a^-}f(x)=L$, ganti kondisi menjadi $0<a-x<\delta$.

Keduanya perlu mempunyai masukan yang mendekati $a$ pada sisi yang diperiksa. Jika tidak ada masukan sisi kiri yang cukup dekat, kita tidak menetapkan limit kiri secara hampa.

Contoh:

```math
f(x)=
\begin{cases}
2x+1,&x<1,\\
5,&x=1,\\
x+4,&x>1.
\end{cases}
```

Limit kiri di satu adalah tiga, sedangkan limit kanan lima. Nilai pada satu adalah lima. Karena kedua limit sisi berbeda, limit dua sisi tidak ada.

Jika kedua sisi memiliki masukan yang mendekati titik tersebut, limit dua sisi ada tepat ketika kedua limit sisi ada dan sama. Untuk membuktikan arah cukup, ambil minimum dari radius sisi kiri dan kanan, sehingga seluruh masukan di lingkungan berlubang memenuhi toleransi yang sama.

Dalam contoh $\sqrt{x}$ pada domain $[0,\infty)$, limit relatif di nol sama dengan limit kanan, yakni nol. Tidak ada pendekatan kiri dalam domain real. Ini berbeda dari fungsi yang terdefinisi di kedua sisi tetapi memiliki limit kiri dan kanan berbeda.

### 4.2 Menilai osilasi dengan dua barisan pendekatan

Pertimbangkan $f(x)=\cos(1/x)$ pada $x\ne0$. Pilih:

```math
u_n=\frac1{2\pi n},\qquad
v_n=\frac1{(2n+1)\pi},\qquad n=1,2,\ldots.
```

Keduanya positif dan menuju nol. Tetapi $f(u_n)=1$ dan $f(v_n)=-1$ untuk setiap $n$.

Jika limit berhingga $L$ ada bahkan dari kanan saja, maka dengan memilih $\varepsilon=1/2$, semua hasil pada kedua barisan yang cukup dekat nol harus berada di dalam $(L-1/2,L+1/2)$. Interval sepanjang satu ini tidak dapat menampung dua bilangan yang berjarak dua.

Jadi limit kanan tidak ada, dan limit dua sisi juga tidak ada.

Secara umum, jika $\lim_{x\to a}f(x)=L$ dan $x_n$ adalah barisan masukan sah yang menuju $a$ tetapi setiap $x_n\ne a$, maka $f(x_n)\to L$. Buktinya, barisan akhirnya masuk ke setiap radius $\delta$ yang dipilih dari definisi limit, sehingga hasilnya memenuhi toleransi $\varepsilon$.

Satu barisan yang hasilnya mendekati $L$ tidak cukup membuktikan limit fungsi. Dua barisan dengan hasil limit berbeda cukup untuk menyangkal adanya limit tunggal.

### 4.3 Fungsi Thomae: limit meskipun grafik tampak bertitik-titik

Sumber R4 membahas fungsi yang bernilai nol di titik irasional, dan bernilai kebalikan penyebut pecahan sederhana di titik rasional. Pada domain $D=(0,1)$, definisikan:

```math
T(x)=
\begin{cases}
1/q,& x=p/q\in\mathbb Q,\ q>0,\ \gcd(p,q)=1,\\
0,&x\notin\mathbb Q.
\end{cases}
```

Meskipun ada titik rasional dan irasional dalam setiap interval, kita dapat membuktikan $\lim_{x\to a}T(x)=0$ untuk setiap $a\in(0,1)$.

Pilih $\varepsilon>0$. Ada bilangan asli $N$ dengan $1/N<\varepsilon$. Semua titik yang mungkin mempunyai nilai $T(x)\ge\varepsilon$ mesti mempunyai penyebut tidak lebih dari $N$. Di domain $(0,1)$, hanya ada berhingga banyak pecahan sederhana dengan penyebut demikian, sebab untuk setiap $q$ pembilangnya salah satu dari $1,\ldots,q-1$.

Keluarkan $a$ dari kumpulan berhingga itu jika ia termasuk. Jika masih terdapat anggota, ambil radius positif kurang dari atau sama dengan jarak terkecil dari $a$ ke anggota lain (semua jarak positif), dan kurang dari jarak ke kedua ujung domain. Jika kumpulan kosong, cukup ambil radius positif di dalam domain.

Maka setiap $x\ne a$ dalam radius tidak termasuk pecahan berpenyebut kecil, sehingga $T(x)<\varepsilon$. Limit nol terbukti.

Definisi tidak meminta formula $\delta$ yang mudah dihitung. Sebuah konstruksi yang menjamin radius positif sesuai toleransi sudah memenuhi definisi.

Kita akan kembali melihat fungsi ini pada pembahasan kontinuitas.

### 4.4 Limit berhingga di tak hingga

Notasi $\lim_{x\to+\infty} f(x)=L$ berarti: untuk setiap $\varepsilon>0$, ada real $M$ sehingga bagi semua masukan sah $x>M$, berlaku $|f(x)-L|<\varepsilon$.

Untuk $x\to-\infty$, kita meminta $x<-M$ dengan $M>0$.

Di sini kita tidak memasukkan “$x=\infty$” ke fungsi. Simbol tak hingga menandakan bahwa masukan melampaui ambang yang sebesar apa pun dapat dipilih.

Contoh:

```math
\lim_{x\to+\infty}\frac{3}{x}=0.
```

Pilih $M>\max\{1,3/\varepsilon\}$. Untuk $x>M$, berlaku $3/|x|<\varepsilon$. Pembuktian ujung negatif serupa dengan besar mutlak.

Untuk fungsi rasional, bagi pembilang dan penyebut dengan pangkat tertinggi yang sesuai, lalu gunakan aturan limit yang sudah dibuktikan. Misalnya:

```math
\frac{5x^2-1}{2x^2+3x+7}
=\frac{5-1/x^2}{2+3/x+7/x^2}\to\frac52
\quad(x\to+\infty).
```

Penyebut limitnya dua, bukan nol, sehingga pembagian limit sah.

### 4.5 Limit dengan hasil menuju tak hingga

Bandingkan dua notasi:

```math
\lim_{x\to+\infty}f(x)=L,\qquad
\lim_{x\to a}f(x)=+\infty.
```

Yang pertama membicarakan masukan besar dan hasil mendekati bilangan real. Yang kedua membicarakan masukan dekat titik berhingga, tetapi hasil akhirnya melampaui setiap batas positif.

Definisi $f(x)\to+\infty$ ketika $x\to a$ adalah: untuk setiap $K>0$ ada $\delta>0$ sehingga bagi setiap masukan sah $0<|x-a|<\delta$, berlaku $f(x)>K$.

Untuk $-\infty$, minta $f(x)<-K$. Untuk limit satu sisi, batasi masukan sebagaimana definisi sebelumnya.

Contoh:

```math
\lim_{x\to2}\frac1{(x-2)^2}=+\infty.
```

Untuk $K>0$, pilih $\delta=1/\sqrt K$. Maka $0<|x-2|<\delta$ memberi $(x-2)^2<1/K$ dan fungsi melebihi $K$.

Sebaliknya, $1/x$ menuju $+\infty$ dari kanan dan $-\infty$ dari kiri ketika $x\to0$. Jadi tidak memiliki limit dua sisi, baik berhingga maupun sebagai salah satu arah tak hingga yang sama.

Kondisi $|f(x)|\to+\infty$ hanya memastikan besar mutlak melebihi batas. Ia tidak memastikan nilai bertanda menuju $+\infty$ atau $-\infty$.

### 4.6 Contoh limit trigonometri dengan teorema apit

Ambil $0<t<\pi/2$ dalam radian. Dalam lingkaran satuan, luas segitiga di dalam sektor, sektor, dan segitiga luar dari garis singgung memberikan:

```math
\sin t<t<\tan t.
```

Alasannya, luas segitiga dalam adalah $\sin t/2$, luas sektor $t/2$, dan luas segitiga luar $\tan t/2$. Ketiga daerah berada dalam urutan inklusi yang sesuai. Ukuran radian diperlukan bagi formula luas sektor itu.

Bagi ketaksamaan dengan $t>0$ dan gunakan $\cos t>0$:

```math
\cos t<\frac{\sin t}{t}<1.
```

Untuk menunjukkan kosinus mendekati satu, gunakan identitas:

```math
0\le1-\cos t
=\frac{\sin^2 t}{1+\cos t}
\le t^2.
```

Di sini penyebut sedikitnya satu dan $|\sin t|\le |t|$ pada lingkungan tersebut. Maka $\cos t\to1$ ketika $t\to0^+$. Dari teorema apit, sinus dibagi $t$ mendekati satu dari kanan.

Karena $\sin(-t)/(-t)=\sin t/t$, hasil yang sama berlaku dari kiri. Jadi:

```math
\lim_{t\to0}\frac{\sin t}{t}=1
\qquad(t\text{ dalam radian}).
```

Jika masukan diukur dalam derajat dan dibandingkan langsung dengan angka derajatnya, faktor konversi $\pi/180$ muncul. Karena itu satuan sudut bukan detail yang dapat diabaikan ketika membuktikan limit ini.

Ini merupakan contoh geometris dari sumber R7 VI §3. Kita belum menghitung turunan sinus; kita telah memperoleh satu limit dasar yang akan berguna ketika definisi turunan diperkenalkan.

## 5. Kontinuitas pada titik, domain, dan jembatan teorema global

**Kredit sumber:** R4 Bab 6–8 hlm. cetak 115–146 (PDF 134–165), termasuk Appendix Uniform Continuity; R7 VI §§4–6 hlm. 310–321 (PDF 335–346). Teorema global pada bagian ini dinyatakan dan dipakai dengan hipotesis eksplisit; pembuktian lengkap akan dikerjakan dalam Calculus I.

### 5.1 Definisi pada domain

Fungsi $f:D\to\mathbb R$ kontinu di $a\in D$ jika untuk setiap $\varepsilon>0$ ada $\delta>0$ sehingga:

```math
x\in D,\quad |x-a|<\delta
\quad\Longrightarrow\quad |f(x)-f(a)|<\varepsilon.
```

Istilah kontinu berasal dari gagasan sesuatu yang tersambung atau tidak terputus. Tetapi definisi matematisnya bukan “bisa digambar tanpa mengangkat pensil”; gambar beresolusi terbatas dan domain dapat terpisah atau hanya mempunyai beberapa titik.

Jika $a$ merupakan titik akumulasi domain, definisi ekuivalen dengan:

```math
\boxed{\lim_{\substack{x\to a\\x\in D}}f(x)=f(a).}
```

Di titik terisolasi $a\in D$, kontinuitas relatif otomatis terpenuhi: pilih radius yang hanya mengandung $a$ dari domain, maka galat nol. Tetapi limit berlubang di titik itu tidak didefinisikan secara tunggal dalam konvensi kita.

### 5.2 Empat kemungkinan kegagalan ketika mengharapkan perpanjangan

Untuk fungsi di sekitar titik $a$, bedakan keadaan berikut:

1. Fungsi tidak didefinisikan di $a$, tetapi limit berhingga tersedia. Kita dapat memperluas fungsi dengan nilai limit untuk membuatnya kontinu di titik itu.
2. Fungsi didefinisikan di $a$, limit berhingga tersedia, tetapi nilai fungsi berbeda dari limit. Mengubah nilai satu titik dapat memperbaiki diskontinuitas.
3. Limit satu sisi berhingga tetapi berbeda. Mengubah satu nilai titik tidak dapat memperbaiki lompatan.
4. Fungsi tidak mempunyai limit berhingga karena tak terbatas atau berosilasi. Menambah atau mengubah nilai satu titik juga tidak dapat memperbaikinya.

Contoh bentuk pertama dan kedua telah kita lihat pada bagian limit lubang. Pada bentuk ketiga, fungsi tangga yang berubah dari satu ke empat di $x=0$ mempunyai dua limit sisi berbeda. Pada bentuk keempat, $1/x$ dan $\cos(1/x)$ memperlihatkan dua jenis kegagalan yang berlainan.

Jika suatu titik bukan anggota domain, kita tidak mengatakan bahwa fungsi gagal kontinu **pada anggota domain tersebut**. Kita mengatakan ada titik lubang atau titik yang tidak dapat diperluas secara kontinu, tergantung perilaku limitnya.

### 5.3 Kontinuitas di batas interval

Fungsi $\sqrt{x}$ kontinu pada domain $[0,\infty)$, termasuk nol secara relatif terhadap domain. Di nol, untuk masukan sah $0\le x<\varepsilon^2$, kita mendapat $\sqrt{x}<\varepsilon$. Tidak ada kebutuhan memeriksa masukan negatif yang tidak termasuk domain.

Fungsi kontinu pada interval tertutup $[a,b]$ berarti kontinu pada setiap titik interior, kontinu kanan di $a$, dan kontinu kiri di $b$. Kontinuitas di ujung harus sesuai dengan nilai fungsi pada ujung itu.

Kontinuitas pada seluruh domain tidak mengharuskan domain berupa satu interval. Misalnya $1/x$ kontinu pada setiap masukan $x\ne0$, tetapi domainnya terpisah menjadi dua bagian. Kita tidak dapat menghubungkan kedua bagian itu dengan satu garis kontinu yang tetap mengikuti rumus di nol.

### 5.4 Operasi dan komposisi fungsi kontinu

Dari hukum limit, jika $f,g$ kontinu di $a$, maka $f+g$ dan $fg$ juga kontinu di $a$. Jika $g(a)\ne0$, hasil bagi $f/g$ kontinu di $a$.

Contoh: setiap polinomial kontinu pada seluruh real, dan setiap fungsi rasional kontinu pada domain alaminya. Ini mengikuti kontinuitas konstanta, fungsi identitas, serta hukum jumlah, produk, dan kebalikan.

Untuk komposisi $f(g(x))$, syarat yang digunakan adalah $g$ kontinu di $a$ dan $f$ kontinu di **$g(a)$**, bukan harus kontinu di $a$.

Bukti langsung: berikan $\varepsilon>0$ kepada $f$ di titik $g(a)$. Kontinuitas $f$ memberikan radius $\eta>0$ sehingga $|y-g(a)|<\eta$ menjamin $|f(y)-f(g(a))|<\varepsilon$ pada domainnya.

Sekarang jadikan $\eta$ sebagai toleransi hasil bagi $g$. Kontinuitas $g$ memberi $\delta>0$ sehingga $|x-a|<\delta$ menjamin $|g(x)-g(a)|<\eta$. Gabungkan kedua implikasi. Kita memerlukan pula domain komposisi yang sah.

Akibat yang lebih umum: jika $g(x)\to L$ dan $f$ kontinu di $L$, dengan komposisi sah secara lokal, maka $f(g(x))\to f(L)$. Jika $f$ tidak kontinu di $L$, kesimpulan ini tidak otomatis benar.

Sebagai contoh, ambil $g(x)=x$ untuk $x\ne0$ dan $f(y)=2$ jika $y\ne0$, $f(0)=9$. Limit $g$ di nol adalah nol, tetapi $f(g(x))=2$ di masukan sekitar nol. Limitnya dua, bukan $f(0)=9$.

### 5.5 Kontinuitas yang hanya muncul pada suatu titik

Pada contoh Thomae di bagian 4.3, kita membuktikan limit $T(x)$ selalu nol untuk $a\in(0,1)$. Jika $a$ irasional, nilai $T(a)=0$ sehingga kontinu. Jika $a$ rasional, nilai di titik itu $1/q>0$ sehingga tidak kontinu, tetapi limit berhingga tersedia.

Contoh lain:

```math
F(x)=
\begin{cases}
x-2,&x\in\mathbb Q,\\
0,&x\notin\mathbb Q.
\end{cases}
```

Pada $a=2$, kita mempunyai $|F(x)|\le|x-2|$, sehingga limit nol dan nilai fungsi di sana juga nol. Maka kontinu di dua.

Untuk $a\ne2$, masukan rasional yang mendekati $a$ menghasilkan nilai menuju $a-2$, sedangkan masukan irasional menghasilkan nol. Kedua hasil berbeda, sehingga tidak ada limit dua sisi. Ini contoh fungsi yang kontinu tepat di satu titik.

### 5.6 Tanda lokal dan kesamaan pada himpunan padat

Jika $f$ kontinu di $a$ dan $f(a)>0$, ambil toleransi $f(a)/2$. Maka untuk masukan cukup dekat, galat kurang dari setengah nilai awal, sehingga $f(x)>f(a)/2>0$. Jika $f(a)<0$, gunakan $|f(a)|/2$ untuk memperoleh tanda negatif secara lokal.

Teorema kecil ini berguna dalam pembahasan akar fungsi. Kontinuitas tidak menjamin bahwa fungsi tidak dapat berubah tanda di tempat lain. Ia hanya menjamin tanda tidak berubah seketika di sekitar titik yang nilainya bukan nol.

Jika dua fungsi kontinu pada seluruh real mempunyai nilai sama pada seluruh bilangan rasional, maka keduanya sama pada seluruh real. Andaikan berbeda di suatu titik. Selisih fungsi kontinu dan tidak nol di titik itu, sehingga menurut sifat tanda lokal selisih memiliki tanda tetap bukan nol di suatu lingkungan. Tetapi lingkungan tersebut mengandung titik rasional, tempat selisih seharusnya nol. Kontradiksi.

Hal ini memberi syarat yang tepat untuk memperluas fakta pada himpunan padat. Tanpa kontinuitas, nilai yang cocok pada semua rasional tidak harus cocok pada semua irasional.

### 5.7 Teorema nilai antara dan pencarian akar

**Teorema nilai antara** (*Intermediate Value Theorem*, IVT): jika $f$ kontinu pada interval tertutup $[a,b]$, maka setiap nilai yang berada di antara $f(a)$ dan $f(b)$ diambil sebagai nilai $f(c)$ untuk sedikitnya satu $c\in[a,b]$.

Khususnya, jika $f(a)<0<f(b)$ atau sebaliknya, ada $c\in(a,b)$ dengan $f(c)=0$. Kasus khusus ini sering disebut teorema Bolzano.

Contoh $f(x)=x^3+x-4$. Ini polinomial, jadi kontinu pada $[1,2]$. Karena $f(1)=-2$ dan $f(2)=6$, ada akar real di $(1,2)$.

Teorema menjamin keberadaan, bukan rumus eksplisit atau keunikan. Jika kita juga membuktikan fungsi naik tegas pada interval, barulah keunikan akar menyusul. Dalam model ini, misalnya, $x^3+x$ memang naik tegas secara global; tetapi bukti itu merupakan argumen tambahan.

Metode bagi dua dapat membuat interval berisi akar semakin sempit: evaluasi titik tengah, pilih separuh dengan tanda ujung berlawanan, dan ulangi. Jika titik tengah sudah merupakan akar, proses selesai. Setelah $n$ pembagian, lebar interval paling banyak $(b-a)/2^n$. Pembuktian bahwa rangkaian interval bersarang menghasilkan satu titik akar memakai kelengkapan real dan kontinuitas; pembuktian penuh IVT akan disampaikan pada Calculus I.

Sebagai penyangkal jika kontinuitas hilang, fungsi yang bernilai $-2$ untuk $x<0$ dan $3$ untuk $x\ge0$ mempunyai nilai ujung berlainan tanda pada $[-1,1]$, tetapi tidak pernah bernilai nol.

### 5.8 Teorema nilai ekstrem dan peran kekompakan

**Teorema nilai ekstrem** (*Extreme Value Theorem*, EVT): jika $f$ kontinu pada interval tertutup berhingga tak kosong $[a,b]$, maka $f$ mencapai nilai minimum dan maksimum pada interval itu.

Artinya terdapat $p,q\in[a,b]$ sehingga:

```math
f(p)\le f(x)\le f(q)\qquad\text{untuk semua }x\in[a,b].
```

Kedua titik dijamin berada di dalam domain. Hal ini lebih kuat daripada fungsi hanya terbatas.

Contoh: $f(x)=x$ pada $(0,1)$ kontinu dan terbatas, tetapi tidak mempunyai nilai minimum maupun maksimum; infimum nol dan supremum satu tidak tercapai karena kedua ujung dikeluarkan.

Contoh pada interval tertutup dengan kontinuitas yang gagal: definisikan $f(x)=x$ untuk $0\le x<1$, dan $f(1)=0$. Fungsi terbatas pada $[0,1]$, tetapi supremum satu tidak tercapai.

Dalam garis real, himpunan tertutup dan terbatas disebut kompak. Salah satu bentuk sifat kompak adalah bahwa setiap barisan titik di dalamnya mempunyai subsekuens konvergen yang limitnya berada dalam himpunan tersebut.

Bukan setiap himpunan tertutup kompak. Seluruh garis real tertutup tetapi tidak terbatas; barisan bilangan asli tidak memiliki subsekuens berlimit real. Interval terbuka terbatas seperti $(0,1)$ juga tidak kompak karena barisan $1/(n+1)$ memiliki limit nol yang berada di luar domain.

Teorema Bolzano–Weierstrass menjamin bahwa setiap barisan real terbatas memiliki subsekuens konvergen. Bila seluruh anggota berada dalam himpunan tertutup, limit subsekuens tetap ada di himpunan tersebut. Inilah salah satu hubungan antara kelengkapan, kekompakan, dan pencapaian ekstrem.

Pernyataan umum EVT berlaku pada himpunan kompak tak kosong bagi fungsi real kontinu. IVT, sebaliknya, membutuhkan keterhubungan domain berupa interval (atau generalisasi yang sesuai), bukan kekompakan saja. Contohnya, himpunan $\{0,2\}$ kompak, tetapi fungsi identitas di himpunan itu tidak mengambil nilai satu walaupun satu di antara kedua nilai hasil.

### 5.9 Kontinuitas seragam bukan sekadar kontinu di setiap titik

Untuk kontinuitas biasa, radius $\delta$ boleh bergantung pada titik $a$.

Definisi **kontinuitas seragam** pada $D$ adalah:

```math
\forall\varepsilon>0\ \exists\delta>0\ \forall x,y\in D:
\quad|x-y|<\delta\Longrightarrow|f(x)-f(y)|<\varepsilon.
```

Sekarang radius yang sama harus bekerja untuk semua pasangan titik dalam domain.

Contoh: $f(x)=x^2$ pada $[-M,M]$ dengan $M>0$ memenuhi $|x^2-y^2|\le2M|x-y|$. Maka $\delta=\varepsilon/(2M)$ bekerja seragam.

Pada seluruh real, fungsi kuadrat kontinu tetapi tidak kontinu seragam. Ambil toleransi $\varepsilon_0=1$. Untuk setiap $\delta>0$, pilih $y=x+\delta/2$. Jarak kedua masukan $\delta/2<\delta$, tetapi:

```math
y^2-x^2=x\delta+\frac{\delta^2}{4}.
```

Pilih $x>1/\delta$; selisih hasil melebihi satu. Tidak ada satu radius universal pada seluruh real untuk toleransi itu.

Teorema Heine–Cantor menyatakan fungsi kontinu pada himpunan kompak adalah kontinu seragam. Ini menjelaskan peran tambahan batas domain pada contoh kuadrat tersebut. Pembuktian formal teorema tetap berada di materi kalkulus yang menggunakan kekompakan.

### 5.10 Aplikasi intuitif dengan asumsi yang diperiksa

R7 VI §6 menerapkan nilai antara pada masalah geometris membagi luas daerah melalui gerakan garis. Misalnya, untuk daerah bidang terbatas dengan luas biasa, geser garis vertikal dari luar sisi kiri daerah ke luar sisi kanannya. Jika luas bagian yang terletak di kiri garis berubah kontinu terhadap posisi garis, nilai awal nol dan nilai akhir luas total. IVT memberikan suatu posisi yang membagi luas menjadi dua bagian sama.

Untuk suatu daerah yang termuat dalam persegi panjang dengan tinggi $H$ dan luas yang terukur, perubahan luas ketika garis digeser sejauh $h$ tidak melebihi luas strip $H|h|$. Ini memberi alasan konkret kontinuitas luas potongan dalam model itu.

Masalah ini tidak menuntut adanya satu titik pembagi yang unik. Bisa ada rentang posisi garis yang memberikan luas sama apabila daerah memiliki celah. Variasi seperti mengorientasikan garis atau membagi beberapa daerah secara bersamaan memerlukan kondisi dan argumen tambahan. Kita tidak menyimpulkan seluruh variasi itu dari satu ilustrasi.

## 6. Iterasi, titik tetap, dan limit fungsi bertingkat

**Kredit sumber:** R7 Supplement VI §§1–2 hlm. cetak 322–328 (PDF 347–353). Hasil mengenai konvergensi barisan monotone dan deret geometri menggunakan prasyarat PC10.

### 6.1 Iterasi dan titik tetap

**Iterasi** berarti menerapkan prosedur yang sama berulang kali. Dalam bentuk fungsi:

```math
x_{n+1}=F(x_n),
```

dengan suatu nilai awal $x_0$.

Suatu **titik tetap** adalah masukan $L$ yang memenuhi $F(L)=L$. Jika iterasi mulai tepat dari titik ini, semua nilai berikutnya sama.

Jika suatu iterasi konvergen ke $L$, maka $x_{n+1}$ juga mendekati $L$. Apabila $F$ kontinu di $L$ dan $L$ berada dalam domain, kita boleh mengambil limit hubungan iterasi:

```math
L=\lim_{n\to\infty}x_{n+1}
=\lim_{n\to\infty}F(x_n)=F(L).
```

Jadi titik limit harus merupakan titik tetap di bawah syarat tersebut.

Ini **kondisi perlu**, bukan pembuktian bahwa barisan pasti konvergen. Untuk menghitung limit dengan menyelesaikan persamaan titik tetap, kita masih harus menunjukkan iterasi memang mencapai suatu limit.

### 6.2 Keberadaan titik tetap tidak sama dengan konvergensi iterasi

Jika $F$ kontinu pada $[a,b]$ dan memetakan setiap masukan dalam interval itu kembali ke interval yang sama, definisikan $G(x)=F(x)-x$.

Karena $F(a)\ge a$, diperoleh $G(a)\ge0$. Karena $F(b)\le b$, diperoleh $G(b)\le0$. Jika salah satu nilai ujung nol, titik tetap sudah ditemukan. Jika tidak, IVT menjamin ada $L\in(a,b)$ dengan $G(L)=0$.

Jadi ada sedikitnya satu titik tetap. Tetapi iterasi belum tentu mendekatinya.

Contoh: $F(x)=1-x$ pada $[0,1]$ kontinu dan memetakan interval ke dirinya sendiri. Titik tetapnya $1/2$. Jika nilai awal $x_0=1/4$, maka iterasi berganti antara $1/4$ dan $3/4$, tidak konvergen.

Jadi keberadaan, keunikan, dan ketercapaian melalui iterasi adalah tiga pertanyaan berbeda.

### 6.3 Contoh iterasi dengan bukti galat tepat

Ambil:

```math
x_{n+1}=\frac{x_n+6}{3},\qquad x_0=0.
```

Titik tetap memenuhi $L=(L+6)/3$, sehingga $L=3$.

Kurangkan hubungan titik tetap dari hubungan iterasi:

```math
x_{n+1}-3=\frac{x_n-3}{3}.
```

Dengan induksi, galat pada langkah $n$ adalah:

```math
x_n-3=\left(\frac13\right)^n(x_0-3)
=-3\left(\frac13\right)^n.
```

Karena pangkat $(1/3)^n$ menuju nol, kita sekarang **membuktikan** bahwa $x_n\to3$. Kita tidak hanya menemukan calon limit.

Jika ingin galat kurang dari $0.01$, ambil $n=6$. Galat besar mutlaknya $3/729=1/243<0.01$.

### 6.4 Jaminan konvergensi melalui kontraksi

Kita dapat memperluas gagasan tadi. Misalkan $F:[a,b]\to[a,b]$ memenuhi syarat:

```math
|F(u)-F(v)|\le q|u-v|
\quad\text{untuk setiap }u,v\in[a,b],
\qquad 0\le q<1.
```

Fungsi demikian disebut **kontraksi** (*contraction*), karena jarak dua hasil tidak melebihi pecahan tetap jarak dua masukan.

Pertama, syarat ini menjamin kontinuitas, karena galat hasil dibatasi konstanta kali jarak masukan. Jika $q=0$, semua hasil sama dan iterasi menjadi konstan setelah satu langkah.

Untuk $0<q<1$, pilih $x_0$ dalam interval. Karena fungsi memetakan interval ke dirinya, semua iterasi tetap sah.

Dari syarat kontraksi:

```math
|x_{n+1}-x_n|\le q^n|x_1-x_0|.
```

Bukti dengan induksi dimulai di $n=0$, kemudian terapkan syarat kontraksi pada pasangan $x_n,x_{n-1}$.

Untuk $m>n$, ketaksamaan segitiga memberi:

```math
\begin{aligned}
|x_m-x_n|
&\le\sum_{j=n}^{m-1}|x_{j+1}-x_j|\\
&\le|x_1-x_0|\sum_{j=n}^{m-1}q^j\\
&\le\frac{|x_1-x_0|q^n}{1-q}.
\end{aligned}
```

Batas terakhir cenderung nol. Jadi barisan adalah Cauchy: anggota yang cukup jauh dalam barisan menjadi saling dekat.

Karena real lengkap, barisan Cauchy konvergen ke suatu $L$ real. Interval tertutup, sehingga $L\in[a,b]$. Kontinuitas $F$ memberi $F(L)=L$.

Jika ada dua titik tetap $L,M$, syarat kontraksi memberi $|L-M|=|F(L)-F(M)|\le q|L-M|$. Karena $q<1$, kasus $L\ne M$ mustahil. Jadi titik tetap unik.

Batas galat terhadap titik tetap diperoleh dengan membiarkan $m$ membesar dalam ketaksamaan sebelumnya:

```math
|x_n-L|\le\frac{|x_1-x_0|q^n}{1-q}.
```

Dengan demikian ada bukti keberadaan, keunikan, konvergensi, dan pengendalian galat berdasarkan syarat khusus ini. Ini bukan jaminan untuk semua fungsi kontinu.

### 6.5 Iterasi lain dan counterexample

Ambil $F(x)=(x+1)/4$ pada $[0,1]$. Fungsi membawa interval ke $[1/4,1/2]$, bagian dari interval awal, dan memenuhi $|F(u)-F(v)|=|u-v|/4$. Jadi kontraksi dengan $q=1/4$.

Titik tetapnya $L=(L+1)/4$ sehingga $L=1/3$. Dari bukti di atas, iterasi konvergen ke nilai ini untuk setiap titik awal dalam interval.

Sebaliknya, $F(x)=x^2$ pada $[0,1]$ memiliki titik tetap nol dan satu. Jika $0<x_0<1$, iterasinya $x_n=x_0^{2^n}$ menuju nol. Tetapi jika $x_0=1$, iterasi tetap satu. Fungsi kontinu yang memetakan interval ke dirinya tidak menjamin seluruh nilai awal menuju titik tetap yang sama.

Contoh lain mengapa kontinuitas pada titik limit diperlukan:

```math
F(x)=
\begin{cases}
x/2,&x\ne0,\\
1,&x=0.
\end{cases}
```

Dengan $x_0=1$, iterasi memberi $x_n=2^{-n}\to0$. Namun $F(0)=1\ne0$. Persamaan titik tetap gagal dipenuhi oleh limit karena fungsi tidak kontinu pada nol.

Pada PC10 kita telah membahas iterasi akar bersarang dan contoh persamaan kubik dalam sumber R7. Pola pembuktian di sini memperjelas syarat yang digunakan dalam pendekatan semacam itu: stabilitas domain, konvergensi, dan kontinuitas saat melewatkan limit ke dalam fungsi.

### 6.6 Limit titik demi titik dari barisan fungsi

Kini indeks $n$ menentukan fungsi, bukan hanya bilangan tunggal. Kita dapat mempunyai barisan fungsi $f_1,f_2,\ldots$ pada domain yang sama.

Kita mengatakan $f_n$ konvergen **titik demi titik** (*pointwise*) ke $f$ jika pada setiap masukan tetap $x$, barisan bilangan $f_n(x)$ menuju $f(x)$:

```math
\forall x\in D,\qquad f(x)=\lim_{n\to\infty}f_n(x).
```

Dalam bentuk toleransi:

```math
\forall x\in D\ \forall\varepsilon>0\
\exists N(x,\varepsilon)\
\forall n\ge N:\quad |f_n(x)-f(x)|<\varepsilon.
```

Indeks awal yang dibutuhkan boleh berbeda untuk setiap masukan.

### 6.7 Limit titik demi titik dari fungsi kontinu dapat terputus

Ambil $f_n(x)=x^n$ pada $[0,1]$. Setiap fungsi tersebut kontinu.

Jika $0\le x<1$, pangkatnya menuju nol. Tetapi jika $x=1$, nilainya selalu satu. Jadi:

```math
f(x)=\lim_{n\to\infty}x^n=
\begin{cases}
0,&0\le x<1,\\
1,&x=1.
\end{cases}
```

Fungsi limit tidak kontinu pada ujung satu. Mengapa?

Limit sisi kiri dari fungsi limit adalah nol, tetapi nilainya di satu adalah satu. Jadi dua operasi berikut memberikan hasil berbeda:

```math
\lim_{x\to1^-}\lim_{n\to\infty}x^n=0,
\qquad
\lim_{n\to\infty}\lim_{x\to1^-}x^n=1.
```

Untuk setiap $n$ tetap, fungsi $x^n$ kontinu pada satu sehingga limit dalam kedua sama dengan satu. Perbedaan hasil menunjukkan bahwa pertukaran dua limit tidak otomatis sah.

R7 Supplement hlm. 325 menggunakan fungsi rasional berbentuk $1/(1+x^{2n})$ untuk memperlihatkan jenis kegagalan serupa pada dua batas. Kita dapat mempertahankan gagasannya dengan contoh bergeser:

```math
g_n(x)=\frac1{1+(x-2)^{2n}}.
```

Setiap $g_n$ kontinu pada seluruh real. Limit titik demi titik:

```math
g(x)=
\begin{cases}
1,&|x-2|<1,\\
1/2,&|x-2|=1,\\
0,&|x-2|>1.
\end{cases}
```

Kontinuitas gagal di kedua batas $x=1$ dan $x=3$.

### 6.8 Deret geometri fungsi dan lubang pada limit

Bentuk lain dalam R7 hlm. 325 adalah jumlah parsial geometri fungsi dengan perilaku khusus pada nol. Gunakan contoh yang berbeda secara numerik:

```math
H_n(x)=\sum_{j=0}^{n}\frac{x^2}{(2+x^2)^j}
\qquad (x\in\mathbb R).
```

Setiap $H_n$ merupakan jumlah berhingga fungsi rasional dengan penyebut tidak nol, sehingga kontinu.

Di $x=0$, setiap suku nol. Untuk $x\ne0$, rasionya $1/(2+x^2)<1$, sehingga jumlah limit:

```math
\frac{x^2}{1-1/(2+x^2)}
=\frac{x^2(2+x^2)}{1+x^2}.
```

Rumus ini juga bernilai nol pada $x=0$, sehingga pada contoh tersebut limitnya kontinu. Ini menunjukkan bahwa deret geometri fungsi tidak selalu menghasilkan diskontinuitas.

Sekarang ubah rasio menjadi $1/(1+x^2)$:

```math
K_n(x)=\sum_{j=0}^{n}\frac{2x^2}{(1+x^2)^j}.
```

Untuk $x=0$ semua suku tetap nol. Untuk $x\ne0$, rasio kurang dari satu dan jumlah deret adalah:

```math
K(x)=\frac{2x^2}{1-1/(1+x^2)}=2(1+x^2).
```

Jadi:

```math
K(x)=
\begin{cases}
2(1+x^2),&x\ne0,\\
0,&x=0.
\end{cases}
```

Limit fungsi mempunyai diskontinuitas yang dapat diperbaiki pada nol. Penyebabnya adalah kontrol ekor tidak seragam di dekat masukan yang membuat rasio menjadi satu.

Ini bukan kesalahan hukum deret geometri: rumus jumlah tak hingga digunakan tepat pada $x\ne0$ saja. Pada $x=0$, kita menghitung jumlah dengan menilai setiap suku, bukan dengan membagi oleh $1-1/(1+x^2)=0$.

### 6.9 Kontrol seragam atas barisan fungsi

Konvergensi **seragam** (*uniform convergence*) berbeda dari kontinuitas seragam, walaupun keduanya memakai gagasan satu ambang bersama.

Konvergensi fungsi $f_n\to f$ disebut seragam pada $D$ jika:

```math
\forall\varepsilon>0\ \exists N\
\forall n\ge N\ \forall x\in D:
\quad |f_n(x)-f(x)|<\varepsilon.
```

Perbedaannya dari konvergensi titik demi titik adalah indeks $N$ dipilih **sebelum** masukan $x$ diperiksa, sehingga bekerja untuk seluruh domain.

Contoh positif: $f_n(x)=x/n$ pada $[-3,3]$. Karena $|f_n(x)|\le3/n$ untuk setiap masukan, pilih $N>3/\varepsilon$. Maka $f_n$ konvergen seragam ke fungsi nol.

Contoh lain, $x^n$ pada $[0,r]$ dengan $0<r<1$. Di sana $0\le x^n\le r^n$, sehingga konvergensi ke nol seragam.

Tetapi pada $[0,1]$, fungsi $x^n$ tidak konvergen seragam ke limit titik demi titik di bagian 6.7. Pilih $x_n=(1/2)^{1/n}$, yang selalu berada di $(0,1)$. Maka $f(x_n)=0$, tetapi $f_n(x_n)=1/2$. Bahkan untuk indeks sebesar apa pun, terdapat masukan yang menghasilkan galat setengah.

### 6.10 Mengapa batas seragam membantu mempertahankan kontinuitas

Misalkan semua $f_n$ kontinu pada $D$, konvergen ke $f$ secara seragam, dan $a\in D$. Kita ingin membuktikan $f$ kontinu di $a$.

Pilih sembarang $\varepsilon>0$. Dari konvergensi seragam, kita dapat memilih **satu** indeks $n$ cukup besar sehingga untuk semua $x\in D$:

```math
|f_n(x)-f(x)|<\varepsilon/3.
```

Khususnya hal ini berlaku juga di $a$. Karena $f_n$ kontinu di $a$, ada $\delta>0$ dengan $|f_n(x)-f_n(a)|<\varepsilon/3$ bila $x\in D$ dan $|x-a|<\delta$.

Gunakan ketaksamaan segitiga:

```math
\begin{aligned}
|f(x)-f(a)|
&\le |f(x)-f_n(x)|\\
&\quad+|f_n(x)-f_n(a)|\\
&\quad+|f_n(a)-f(a)|\\
&<\varepsilon.
\end{aligned}
```

Ini membuktikan kontinuitas limit fungsi di $a$.

Dengan konvergensi titik demi titik saja, indeks yang mencukupi di $a$ mungkin tidak mencukupi bagi semua masukan di lingkungannya. Contoh $x^n$ sebelumnya menunjukkan mengapa struktur pembuktian ini gagal tanpa kontrol seragam.

Kita tidak menyatakan bahwa konvergensi seragam membenarkan semua pertukaran operasi seperti turunan dan integral tanpa syarat tambahan. Hasil yang dibuktikan di sini khusus mempertahankan kontinuitas.

## 7. Latihan bertahap

Gunakan definisi yang telah dituliskan. Jika diminta membuktikan limit, nyatakan pilihan radius terhadap toleransi. Jika diminta menolak calon limit, berikan toleransi tetap dan masukan yang melanggar.

### A — limit lokal dan kuantifier

1. Hitung limit $(x^2-16)/(x-4)$ ketika $x\to4$. Apakah fungsi terdefinisi di empat?
2. Fungsi bernilai $3x-1$ di semua titik kecuali di $x=2$ nilainya sepuluh. Tentukan nilai fungsi dan limitnya pada dua.
3. Jelaskan mengapa perubahan fungsi hanya di $x=100$ tidak memengaruhi limit pada nol.
4. Jelaskan perbedaan antara limit fungsi dan limit barisan pada konteks masukan.
5. Jelaskan mengapa titik akumulasi domain diperlukan agar limit berlubang unik. Beri contoh domain terisolasi.
6. Tuliskan negasi tepat dari $\lim_{x\to a}f(x)=L$.
7. Sangkal $\lim_{x\to0}2x=1$ dengan toleransi tetap dan pilihan masukan eksplisit untuk setiap radius.
8. Beri contoh yang menunjukkan susunan “untuk setiap $\delta>0$ ada $\varepsilon>0$” tidak cukup mendefinisikan limit.
9. Buktikan bahwa jika limit $f(x)$ di $a$ ada, ia sama dengan limit $f(a+h)$ ketika $h\to0$, dengan domain yang sesuai.

### B — estimasi delta

10. Buktikan $\lim_{x\to3}(5x+2)=17$ dengan memilih $\delta$.
11. Buktikan limit fungsi konstan empat di sembarang titik domain akumulasi.
12. Buktikan $\lim_{x\to3}x^2=9$ dengan awal pembatasan $|x-3|<2$.
13. Buktikan $\lim_{x\to-5}x^2=25$ dengan awal pembatasan $|x+5|<1$.
14. Buktikan $\lim_{x\to6}(1/x)=1/6$ dengan mengontrol penyebut.
15. Buktikan $\lim_{x\to-2}(1/x)=-1/2$ tanpa mengasumsikan penyebut positif.
16. Untuk $f(x)=(x-1)/(x+4)$, tentukan apakah calon limit $1/3$ di $x=3$ benar. Buktikan limit yang benar dengan memilih $\delta$ yang cukup.
17. Buktikan $\lim_{x\to16}\sqrt{x}=4$ dengan rasionalisasi.
18. Buktikan limit relatif $\sqrt{x}$ pada nol dari domain $[0,\infty)$.
19. Hitung dan buktikan $\lim_{x\to9}(\sqrt{x}-3)/(x-9)$ menggunakan rasionalisasi dan batas galat.
20. Jika $f(x)\to2$ dan $g(x)\to-3$ di titik yang sama, tentukan limit jumlah, produk, dan hasil bagi $f/g$.
21. Beri contoh kedua fungsi tanpa limit di nol tetapi produknya mempunyai limit. Jelaskan mengapa ini bukan kontradiksi dari hukum limit produk.

### C — pendekatan sisi, apit, dan tak hingga

22. Untuk fungsi $F(x)=x+5$ jika $x<2$, dan $F(x)=3x$ jika $x\ge2$, tentukan kedua limit sisi pada dua dan apakah limit dua sisi ada.
23. Buktikan kedua limit sisi di nol bagi $1/x$, dengan hasil menuju tak hingga yang sesuai.
24. Buktikan $\lim_{x\to5}1/(x-5)^2=+\infty$ dengan ambang $K>0$.
25. Buktikan $\lim_{x\to-\infty}2/x=0$.
26. Hitung limit $(3x^3+x)/(x^3+1)$ ketika $x\to+\infty$.
27. Gunakan dua barisan untuk menyangkal limit $\sin(2/x)$ ketika $x\to0^+$.
28. Buktikan $\lim_{x\to0}x^4\sin(2/x)=0$ dengan teorema apit.
29. Jika $g(x)\to0$ dan $|h(x)|\le7$ secara lokal, buktikan $g(x)h(x)\to0$.
30. Buktikan bahwa fungsi dengan limit berhingga di $a$ harus terbatas secara lokal pada lingkungan berlubang.
31. Gunakan limit dasar sinus untuk menghitung $\lim_{x\to0}\sin(4x)/x$ dengan sudut dalam radian.
32. Hitung $\lim_{x\to+\infty}x\sin(1/x)$ menggunakan substitusi dan limit dasar sinus.
33. Jelaskan secara rigoris mengapa indikator rasional (satu pada rasional, nol pada irasional) tidak memiliki limit di titik mana pun.
34. Untuk fungsi Thomae pada $(0,1)$, jelaskan cara memilih $\delta$ bagi $\varepsilon=1/4$ di titik $a=1/2$.

### D — kontinuitas dan teorema global

35. Tentukan nilai $A$ agar fungsi $f(x)=(x^2-9)/(x-3)$ untuk $x\ne3$ dan $f(3)=A$ kontinu pada tiga.
36. Apakah fungsi $f(x)=\cos(1/x)$ untuk $x\ne0$ dapat diperluas menjadi fungsi kontinu di nol? Jelaskan.
37. Untuk fungsi pada soal 22, apakah ia kontinu di dua? Apa yang menyebabkan kegagalannya?
38. Misalkan fungsi pada domain $[0,2]$ diberi oleh $x^2$. Buktikan kontinuitas relatif di ujung dua.
39. Beri contoh fungsi yang kontinu pada domainnya tetapi tidak dapat diperluas secara kontinu ke seluruh real.
40. Jika $g$ kontinu di $a$, pada titik mana fungsi luar $f$ harus kontinu untuk menjamin $f\circ g$ kontinu di $a$? Buktikan gagasannya.
41. Jika $f,g$ kontinu pada real dan sama pada bilangan rasional, buktikan keduanya sama di seluruh real.
42. Gunakan IVT untuk menunjukkan ada akar dari $x^3+x-7=0$ pada $(1,2)$. Apakah IVT sendiri membuktikan keunikan?
43. Untuk fungsi $f(x)=1/(x-1)$ pada domain $[2,3]$, jelaskan mengapa EVT berlaku. Tentukan minimum dan maksimum aktual dengan menggunakan sifat tanda/monotonisitas yang telah dipelajari.
44. Beri contoh fungsi kontinu pada interval terbuka terbatas yang terbatas tetapi tidak mencapai maksimum.
45. Beri contoh fungsi kontinu pada interval tertutup yang kompak, tetapi tidak konstan. Apakah EVT mengatakan fungsi harus konstan?
46. Buktikan $f(x)=4x+1$ kontinu seragam pada seluruh real.
47. Untuk $f(x)=x^2$ pada $[-4,4]$, temukan radius yang cukup bagi kontinuitas seragam.

### E — iterasi dan barisan fungsi

48. Misalkan $x_{n+1}=(x_n+8)/5$ dengan $x_0=0$. Tentukan titik tetap, formula galat, dan buktikan konvergensi.
49. Tentukan titik tetap $F(x)=1-x$ dan tunjukkan bahwa iterasi dengan $x_0=0$ tidak konvergen.
50. Untuk fungsi kontinu $F:[0,3]\to[0,3]$, buktikan ada titik tetap dengan IVT.
51. Buktikan $F(x)=(x+2)/5$ adalah kontraksi pada $[0,1]$ yang memetakan interval ke dirinya. Temukan titik tetap.
52. Berikan contoh fungsi tak kontinu $F$ dan iterasi yang konvergen ke $L$, tetapi $F(L)\ne L$.
53. Tentukan limit titik demi titik $f_n(x)=(x/2)^n$ pada $[0,2]$. Apakah fungsi limit kontinu di dua?
54. Buktikan $f_n(x)=x/n^2$ konvergen seragam ke nol pada $[-5,5]$.
55. Untuk $f_n(x)=x^n$ pada $[0,1]$, pilih masukan bergantung indeks yang menghasilkan galat terhadap limit titik demi titik sedikitnya $1/3$. Jelaskan konsekuensinya bagi konvergensi seragam.
56. Hitung limit titik demi titik dari $\sum_{j=0}^n x^2/(1+x^2)^j$, perlakukan $x=0$ terpisah. Apakah fungsi limit kontinu?
57. Bandingkan $\lim_{x\to1^-}\lim_{n\to\infty}x^n$ dan $\lim_{n\to\infty}\lim_{x\to1^-}x^n$ pada $[0,1]$.
58. Jika semua $f_n$ kontinu dan barisannya konvergen seragam ke $f$ pada $D$, buktikan $f$ kontinu relatif pada setiap titik domain dengan strategi tiga galat.

## 8. Pembahasan latihan

### A

1. Untuk $x\ne4$, faktorisasi memberi $(x-4)(x+4)/(x-4)=x+4$. Limitnya delapan. Fungsi awal tidak terdefinisi di empat.
2. Nilai fungsi pada dua adalah sepuluh. Limit dua sisinya $3(2)-1=5$, karena rumus sekitar titik sama dengan fungsi linear.
3. Ada lingkungan nol, misalnya $(-1,1)$, yang tidak mengandung titik 100. Karena limit hanya menguji masukan cukup dekat, perubahan tersebut tidak berpengaruh.
4. Pada limit barisan, indeks bulat harus melampaui suatu ambang. Pada limit fungsi di titik berhingga, setiap masukan sah yang jaraknya kurang dari suatu radius dan bukan titik itu harus memenuhi toleransi.
5. Misalnya $D=\{2\}$ dan titik $a=2$. Tidak ada masukan lain pada domain yang memenuhi $0<|x-a|<\delta$. Jika kita tetap menyatakan kondisi berlubang, semua calon hasil tampak benar secara hampa, sehingga limit tidak tunggal. Kita mensyaratkan titik akumulasi untuk menghindarinya.
6. Ada $\varepsilon_0>0$ sehingga untuk setiap $\delta>0$ ada $x\in D$ dengan $0<|x-a|<\delta$ dan $|f(x)-L|\ge\varepsilon_0$.
7. Pilih $\varepsilon_0=1/2$. Untuk setiap $\delta>0$, ambil $x=\min\{\delta/2,1/8\}$. Maka $0<x<\delta$ tetapi $2x\le1/4$, sehingga $|2x-1|\ge3/4$.
8. Fungsi konstan $f(x)=6$ tidak menuju nol, tetapi untuk setiap radius $\delta>0$ kita dapat memilih toleransi tujuh. Syarat terbalik akan lolos untuk calon limit salah nol.
9. Transformasi $h=x-a$ memberi $|h|=|x-a|$ dan $h\ne0$ ekuivalen dengan $x\ne a$. Radius yang sama bekerja dalam kedua definisi; domain baru adalah semua $h$ dengan $a+h\in D$.

### B

10. $|(5x+2)-17|=5|x-3|$. Pilih $\delta=\varepsilon/5$.
11. Untuk sembarang radius positif, galat hasil terhadap empat selalu nol, sehingga kurang dari setiap $\varepsilon>0$.
12. Jika $|x-3|<2$, maka $|x+3|\le|x-3|+6<8$. Pilih $\delta=\min\{2,\varepsilon/8\}$, sehingga $|x^2-9|<8|x-3|<\varepsilon$.
13. Jika $|x+5|<1$, maka $|x-5|=|(x+5)-10|<11$. Pilih $\delta=\min\{1,\varepsilon/11\}$.
14. Jika $|x-6|<3$, maka $|x|>3$. Galat $|1/x-1/6|=|x-6|/(6|x|)<|x-6|/18$. Pilih $\delta=\min\{3,18\varepsilon\}$.
15. Jika $|x+2|<1$, maka $|x|>1$. Galat $|1/x+1/2|=|x+2|/(2|x|)<|x+2|/2$. Pilih $\delta=\min\{1,2\varepsilon\}$.
16. $(3-1)/(3+4)=2/7$, bukan $1/3$. Karena ekspresi rasional kontinu di tiga, calon limit dalam soal ternyata salah. Untuk membuktikan limit yang benar, gunakan:

```math
\left|\frac{x-1}{x+4}-\frac27\right|
=\frac{5|x-3|}{7|x+4|}.
```

Jika $|x-3|<1$, penyebut $|x+4|>6$. Maka galat lebih kecil dari $5|x-3|/42$. Radius $\min\{1,42\varepsilon/5\}$ membuktikan limit $2/7$. Ini juga menunjukkan pentingnya memeriksa calon limit sebelum menyusun estimasi.
17. Untuk $x\ge0$, $|\sqrt{x}-4|=|x-16|/(\sqrt{x}+4)\le|x-16|/4$. Pilih $\delta=\min\{1,4\varepsilon\}$.
18. Pada $x\ge0$, jika $0\le x<\varepsilon^2$, maka $\sqrt{x}<\varepsilon$. Radius $\delta=\varepsilon^2$ cukup untuk limit (dan kontinuitas) relatif.
19. Pada $x\ne9$ dan $x\ge0$, bentuk sederhana $1/(\sqrt{x}+3)$ mempunyai calon limit $1/6$. Galat:

```math
\left|\frac1{\sqrt{x}+3}-\frac16\right|
=\frac{|x-9|}{6(\sqrt{x}+3)^2}
\le\frac{|x-9|}{54}.
```

Pilih $\delta=\min\{1,54\varepsilon\}$. Limit $1/6$ terbukti.
20. Limit jumlah $-1$, produk $-6$, dan hasil bagi $-2/3$. Penyebut limit bukan nol sehingga hukum bagi sah.
21. Ambil fungsi indikator bertanda $f$ yang bernilai satu pada rasional dan negatif satu pada irasional, lalu ambil $g=f$. Keduanya tidak mempunyai limit karena densitas, tetapi produknya $f^2=1$ memiliki limit satu. Hukum produk menyatakan kondisi cukup ketika kedua limit individu ada; ia tidak menyatakan kondisi itu diperlukan.

### C

22. Limit kiri $2+5=7$, limit kanan $3(2)=6$. Karena berbeda, limit dua sisi tidak ada.
23. Dari kanan, untuk $K>0$ pilih $\delta=1/K$. Jika $0<x<\delta$, maka $1/x>K$. Dari kiri, jika $-\delta<x<0$, maka $1/x<-K$. Jadi hasil kanan menuju $+\infty$, hasil kiri menuju $-\infty$.
24. Pilih $\delta=1/\sqrt K$. Jika $0<|x-5|<\delta$, kuadrat penyebut kurang dari $1/K$, sehingga kebalikannya melebihi $K$.
25. Untuk $\varepsilon>0$, pilih $M>2/\varepsilon$. Bila $x<-M$, berlaku $|2/x|<2/M<\varepsilon$.
26. Bagi dengan $x^3$; hasil $(3+1/x^2)/(1+1/x^3)$ menuju tiga.
27. Ambil $u_n=2/(\pi/2+2\pi n)$ dan $v_n=2/(3\pi/2+2\pi n)$. Keduanya menuju nol dari kanan, dengan hasil sinus masing-masing satu dan negatif satu. Satu limit kanan tidak mungkin memuat keduanya.
28. $|x^4\sin(2/x)|\le|x|^4$. Pilih $\delta=\varepsilon^{1/4}$.
29. Karena $g(x)\to0$, beri toleransi $\varepsilon/7$ untuk $g$. Dalam radius yang dihasilkan, dan radius batas lokal $h$, berlaku $|gh|\le7|g|<\varepsilon$. Pilih minimum kedua radius jika perlu.
30. Jika limitnya $L$, pilih toleransi satu. Untuk masukan dalam radius yang sesuai, $|f(x)|\le|L|+|f(x)-L|<|L|+1$.
31. Tulis $\sin(4x)/x=4[\sin(4x)/(4x)]$ untuk $x\ne0$. Karena $4x\to0$, limitnya empat.
32. Substitusi $t=1/x>0$ ketika $x>0$. Maka $x\sin(1/x)=\sin t/t$, dengan $t\to0^+$. Limit satu.
33. Densitas menjamin setiap lingkungan berlubang $a$ mengandung bilangan rasional dan irasional. Jika limit $L$ ada, pilih toleransi $1/3$. Nilai nol dan satu harus sama-sama berada dalam interval panjang $2/3$, mustahil karena jaraknya satu.
34. Pecahan di $(0,1)$ dengan penyebut sederhana paling banyak empat, selain $a=1/2$, adalah $1/3,2/3,1/4,3/4$. Jarak minimum dari $1/2$ ke kumpulan itu adalah $1/6$. Pilih $\delta=1/6$. Jika $0<|x-1/2|<1/6$, semua masukan rasional yang tersisa mempunyai penyebut lebih besar dari empat, sehingga $T(x)<1/4$. Masukan irasional memberi nol.

### D

35. Untuk $x\ne3$, fungsi sederhana $x+3$ mempunyai limit enam. Pilih $A=6$.
36. Tidak. Dua barisan masukan mendekati nol dapat menghasilkan nilai satu dan negatif satu. Tiada nilai yang dapat ditetapkan di nol untuk menyamakan dengan limit yang tidak ada.
37. Tidak kontinu. Nilai di dua adalah enam, limit kanan enam, tetapi limit kiri tujuh. Mengganti nilai di satu titik saja tidak menyamakan kedua limit sisi.
38. Untuk $x\in[0,2]$, $|x^2-4|=|x-2||x+2|\le4|x-2|$. Pilih $\delta=\varepsilon/4$. Ini berlaku pada pendekatan kiri di domain, termasuk galat nol pada ujung itu sendiri.
39. $f(x)=1/x$ pada $(0,1)$. Ia kontinu pada domain, tetapi nilai tumbuh menuju $+\infty$ saat $x\to0^+$; tidak ada nilai real di nol yang membuat perpanjangan kontinu.
40. Fungsi luar harus kontinu di $g(a)$. Beri toleransi $\varepsilon$ pada kontinuitas $f$ untuk mendapatkan toleransi masukan $\eta$. Beri toleransi $\eta$ pada kontinuitas $g$ di $a$ untuk mendapat radius $\delta$. Maka $|x-a|<\delta$ memaksa $|g(x)-g(a)|<\eta$ dan akhirnya galat komposisi kurang dari $\varepsilon$. Domain komposisi harus sah.
41. Selisih fungsi $h=f-g$ kontinu dan nol pada rasional. Jika pada suatu $a$ hasilnya bukan nol, kontinuitas mempertahankan tanda bukan nol dalam suatu lingkungan $a$. Densitas rasional memberi titik rasional dalam lingkungan yang seharusnya bernilai nol, kontradiksi.
42. Polinomial kontinu pada $[1,2]$. Nilai di satu $-5$ dan di dua tiga; IVT menjamin akar di $(1,2)$. IVT saja tidak membuktikan keunikan; untuk itu diperlukan argumen lain, misalnya bahwa fungsi naik tegas.
43. Penyebut tidak nol pada interval tertutup $[2,3]$. Fungsi kontinu di sana, jadi EVT berlaku. Jika $u<v$ di interval, $u-1$ dan $v-1$ positif, sehingga kebalikan pertama lebih besar dari kedua. Fungsi turun tegas; maksimum $f(2)=1$ dan minimum $f(3)=1/2$.
44. Fungsi identitas pada $(0,1)$. Setiap nilai kurang dari satu; untuk setiap titik, ada titik lebih besar di interval. Maka supremum satu tidak tercapai.
45. $f(x)=x^2$ pada $[0,2]$ kontinu dan tidak konstan. EVT menjamin nilai minimum dan maksimum mencapai titik domain, tidak menjamin semua nilai sama.
46. $|(4x+1)-(4y+1)|=4|x-y|$. Untuk setiap $\varepsilon>0$, pilih $\delta=\varepsilon/4$ yang bekerja untuk semua pasangan real.
47. Untuk $|x|,|y|\le4$, $|x^2-y^2|=|x-y||x+y|\le8|x-y|$. Pilih $\delta=\varepsilon/8$ yang tidak bergantung pada titik.

### E

48. Titik tetap $L=(L+8)/5$ memberi $L=2$. Galat memenuhi $x_{n+1}-2=(x_n-2)/5$, sehingga $x_n-2=-2(1/5)^n$. Karena pangkat tersebut menuju nol, limitnya dua.
49. Titik tetap memenuhi $x=1-x$, yaitu $1/2$. Dari nilai awal nol, iterasi adalah $0,1,0,1,\ldots$, tidak memiliki limit tunggal.
50. Fungsi $G(x)=F(x)-x$ kontinu pada $[0,3]$. Karena hasil $F$ berada dalam interval, $G(0)\ge0$ dan $G(3)\le0$. Jika salah satu nol, titik tetap ditemukan di ujung. Jika tidak, IVT menjamin akar $G$ di interior. Akar ini memenuhi $F(x)=x$.
51. Untuk $x\in[0,1]$, hasil berada dalam $[2/5,3/5]$, bagian dari interval awal. Selisih hasil adalah $|x-y|/5$, jadi kontraksi $q=1/5$. Titik tetap $L=(L+2)/5$ ialah $1/2$, dan bukti kontraksi menjamin konvergensi dari setiap nilai awal dalam interval.
52. Ambil $F(x)=x/3$ untuk $x\ne0$ dan $F(0)=2$. Dari $x_0=1$, iterasi $x_n=3^{-n}$ menuju nol, tetapi $F(0)=2$, bukan nol.
53. Untuk $0\le x<2$, rasio $x/2$ berada dalam $[0,1)$, sehingga limit nol. Pada dua, nilai setiap fungsi satu. Fungsi limit mempunyai limit kiri nol di dua, tetapi nilai pada dua satu, sehingga tidak kontinu di ujung tersebut.
54. Untuk $|x|\le5$, $|x/n^2|\le5/n^2$. Pilih indeks $N>\sqrt{5/\varepsilon}$. Indeks ini berlaku untuk semua masukan, sehingga konvergensi seragam ke nol.
55. Pilih $x_n=(1/3)^{1/n}$ yang berada di $(0,1)$. Limit titik demi titik pada masukan itu nol, tetapi $f_n(x_n)=1/3$. Jadi tidak ada indeks yang bekerja bagi seluruh masukan dengan toleransi lebih kecil dari sepertiga. Konvergensi tidak seragam.
56. Untuk $x=0$, seluruh jumlah nol. Untuk $x\ne0$, rasio $1/(1+x^2)<1$ dan suku pertama $x^2$. Jumlah limit $x^2/[1-1/(1+x^2)]=1+x^2$. Jadi hasil fungsi mendekati satu di nol tetapi bernilai nol di sana. Limit titik demi titik tidak kontinu di nol.
57. Limit titik demi titik dari $x^n$ adalah nol untuk $x<1$ dan satu di $x=1$. Maka limit kiri fungsi limit adalah nol. Jika urutan dibalik, untuk setiap $n$ tetap limit kiri $x^n$ di satu adalah satu, sehingga limit luar juga satu. Kedua hasil berbeda.
58. Untuk $\varepsilon>0$, pilih satu $n$ dari konvergensi seragam yang membuat $|f_n(x)-f(x)|<\varepsilon/3$ pada seluruh domain. Pada titik $a$ syarat itu juga berlaku. Kontinuitas $f_n$ memberi $\delta$ sehingga $|f_n(x)-f_n(a)|<\varepsilon/3$ apabila $|x-a|<\delta$ dan masukan sah. Ketaksamaan segitiga pada ketiga beda memberi $|f(x)-f(a)|<\varepsilon$. Maka $f$ kontinu relatif di $a$.

## 9. Evaluasi mandiri PC 11.1 C

1. Fungsi $f(x)=(x^2-4)/(x-2)$ untuk $x\ne2$ dan $f(2)=9$. Tentukan limit di dua, nilai fungsi, dan cara memperbaiki kontinuitas jika mungkin.
2. Tuliskan definisi limit relatif di titik akumulasi dan negasinya. Jelaskan mengapa kuantifier untuk $\delta$ berada setelah $\varepsilon$.
3. Buktikan $\lim_{x\to-3}(x^2-2x)=15$ dengan estimasi delta langsung.
4. Buktikan $\lim_{x\to5}1/(x-2)=1/3$, dengan pembatasan penyebut yang eksplisit.
5. Hitung dan buktikan $\lim_{x\to25}(\sqrt{x}-5)/(x-25)$ tanpa memakai turunan.
6. Definisikan $g(x)=|x-1|/(x-1)$ untuk $x\ne1$. Tentukan kedua limit sisi dan berikan argumen mengapa limit dua sisi tidak ada.
7. Gunakan teorema apit untuk membuktikan $\lim_{x\to0}|x|\cos(5/x)=0$. Jelaskan mengapa osilasi kosinus tidak merusak hasil.
8. Beri contoh fungsi kontinu pada interval terbuka terbatas tetapi tidak mencapai maksimum. Sebutkan hipotesis EVT, lalu gunakan IVT untuk menunjukkan polinomial $x^3-5x+1$ mempunyai sedikitnya satu akar pada $[0,1]$.
9. Untuk iterasi $x_{n+1}=(x_n+4)/3$ dengan $x_0=5$, tentukan calon titik tetap, buktikan limit, dan cari langkah yang cukup untuk galat kurang dari $0.01$.
10. Untuk $f_n(x)=x^{2n}$ pada $[-1,1]$, tentukan limit titik demi titik dan kontinuitas fungsi limit. Apakah konvergensi seragam? Jelaskan melalui pilihan masukan bergantung pada indeks, dan berikan satu subinterval pada mana konvergensinya seragam.

## 10. Kunci evaluasi

1. Pada $x\ne2$, rumus sederhana adalah $x+2$. Jadi limit empat. Nilai fungsi pada dua adalah sembilan. Ganti hanya nilai di dua dengan empat untuk membuat fungsi kontinu.
2. Definisinya: $\forall\varepsilon>0\ \exists\delta>0\ \forall x\in D$, jika $0<|x-a|<\delta$ maka $|f(x)-L|<\varepsilon$. Negasinya: ada $\varepsilon_0>0$ sehingga untuk setiap $\delta>0$ ada $x\in D$ dengan $0<|x-a|<\delta$ dan $|f(x)-L|\ge\varepsilon_0$. Radius dipilih sebagai respons terhadap toleransi hasil. Jika urutan dibalik, definisi terlalu lemah, misalnya fungsi konstan yang tidak sama dengan calon limit dapat memenuhi toleransi besar.
3. Selisih hasil:

```math
|x^2-2x-15|=|(x+3)(x-5)|.
```

Jika $|x+3|<1$, maka $|x-5|\le|x+3|+8<9$. Pilih $\delta=\min\{1,\varepsilon/9\}$ dan galat kurang dari $\varepsilon$.
4. Untuk $|x-5|<1$, $|x-2|>2$. Maka:

```math
\left|\frac1{x-2}-\frac13\right|
=\frac{|x-5|}{3|x-2|}<\frac{|x-5|}6.
```

Pilih $\delta=\min\{1,6\varepsilon\}$. Penyebut dijaga jauh dari nol. Limitnya $1/3$.
5. Rasionalisasi memberi $1/(\sqrt{x}+5)$ pada domain lokal berlubang. Calon limit $1/10$. Galat:

```math
\left|\frac1{\sqrt{x}+5}-\frac1{10}\right|
=\frac{|x-25|}{10(\sqrt{x}+5)^2}
\le\frac{|x-25|}{250}.
```

Pilih $\delta=\min\{1,250\varepsilon\}$.
6. Untuk $x>1$, $g(x)=1$. Untuk $x<1$, $g(x)=-1$. Limit kanan satu dan kiri negatif satu; keduanya berbeda sehingga tidak ada limit dua sisi.
7. Karena $|\cos(5/x)|\le1$, berlaku $0\le||x|\cos(5/x)|\le|x|$. Pilih $\delta=\varepsilon$. Osilasi tidak dapat membuat besar hasil melampaui amplitudo $|x|$, yang dapat dikendalikan menuju nol.
8. Contoh $f(x)=x$ pada $(0,1)$, yang tidak mencapai supremum satu. EVT menjamin maksimum dan minimum untuk fungsi real kontinu pada domain kompak tak kosong, misalnya interval tertutup berhingga. Untuk $p(x)=x^3-5x+1$, $p(0)=1>0$ dan $p(1)=-3<0$. Polinomial kontinu pada $[0,1]$, sehingga IVT memberi akar dalam $(0,1)$.
9. Calon titik tetap memenuhi $L=(L+4)/3$, sehingga $L=2$. Galat $x_{n+1}-2=(x_n-2)/3$. Dari $x_0=5$, diperoleh $x_n-2=3(1/3)^n\to0$. Jadi limit benar-benar dua. Untuk $n=6$, galat $3/729<0.01$.
10. Untuk $|x|<1$, limit nol; pada $x=\pm1$, limit satu. Fungsi limit tidak kontinu pada kedua ujung. Pilih $x_n=(1/2)^{1/(2n)}$ yang berada di $(0,1)$; limit titik demi titik pada masukan itu nol, tetapi $f_n(x_n)=1/2$. Maka tidak ada konvergensi seragam pada $[-1,1]$. Pada $[-r,r]$ untuk $0<r<1$, berlaku $|f_n(x)|\le r^{2n}$ dan batas menuju nol secara independen dari masukan, sehingga konvergensi seragam.

Gerbang penguasaan:

- Dapat menyatakan limit relatif, urutan kuantifier, dan penyangkalan dengan benar.
- Dapat menunjukkan limit lokal tidak bergantung nilai titik yang dikeluarkan.
- Dapat menghitung delta dengan mengontrol faktor tambahan dan penyebut, serta membedakan pembuktian dari calon limit yang ditebak.
- Dapat menganalisis sisi, tak hingga, osilasi, dan batas apit.
- Dapat merumuskan kontinuitas pada domain, dan memakai IVT serta EVT hanya ketika hipotesisnya terpenuhi.
- Dapat membuktikan konvergensi iterasi dengan galat atau kontraksi, bukan sekadar menyelesaikan persamaan titik tetap.
- Dapat membedakan konvergensi titik demi titik dari seragam, dan memberi contoh mengapa penukaran limit membutuhkan syarat.

## 11. Atribusi dan batas pembahasan

- **R4:** Michael Spivak, *Calculus*, edisi keempat, Publish or Perish, 2008. Bab 5 hlm. cetak 90–114 (PDF 109–133) dibaca langsung. Bab 6–8 hlm. 115–146 (PDF 134–165), termasuk Appendix Uniform Continuity, dibaca langsung pula. Konsep definisi limit, kuantifier, negasi, fungsi yang sulit digambar, estimasi dan lemma aljabar, kontinuitas, teorema global, kelengkapan, serta kontinuitas seragam digunakan sebagai dasar. Formulasi relatif terhadap domain dibuat eksplisit. Bukti penuh IVT/EVT dan teorema Heine–Cantor tidak dianggap selesai di sini.
- **R7:** Richard Courant dan Herbert Robbins, revisi Ian Stewart, *What Is Mathematics?*, edisi kedua, Oxford University Press, 1996. Bab VI §§3–6 hlm. cetak 303–321 (PDF 328–346), dan Supplement VI §§1–2 hlm. 322–328 (PDF 347–353) telah dibaca dari PDF scan 591 halaman dengan OCR dan inspeksi visual. Rumus contoh limit titik demi titik pada hlm. 325 diperiksa visual kembali. Konsep limit statis, limit trigonometri dengan geometri, IVT/EVT dan kekompakan, iterasi serta limit fungsi kontinu menuju fungsi terputus menjadi landasan. Contoh kontraksi dan kuantifier konvergensi seragam dikembangkan sebagai pendalaman dari hasil yang telah tersedia.
- **R3:** Silvanus P. Thompson dan Martin Gardner, *Calculus Made Easy*, edisi perluasan 1998, Preliminary Chapter 2 hlm. 18–29 (PDF 25–36), dibaca langsung pada bagian deret sebelumnya dan menjadi sumber intuisi pendekatan serta pemisahan jumlah berhingga dan limit.
- Penjelasan, contoh numerik, estimasi, dan seluruh soal dikembangkan secara orisinal. Tidak ada penyalinan rangkaian soal dari buku sumber.

Pembuktian penuh kelengkapan dan teorema global kontinuitas, teori limit lanjut serta diferensiasi dan integrasi berada pada pembahasan yang relevan. Bab ini telah memberi landasan yang diperlukan, tanpa mengklaim menghabiskan seluruh soal dan teorema Bab 5–8 Spivak atau seluruh aplikasi VI §§4–6 Courant–Robbins.
