# Bab PC 4.1 A — Polinomial dan parabola: dari koefisien hingga tanda fungsi

> **Pertanyaan utama:** bagaimana kita mengenali suatu fungsi sebagai polinomial, dan bagaimana koefisien fungsi kuadrat menentukan seluruh bentuk grafiknya tanpa kalkulus?

Pada Basic Math kita sudah mempelajari operasi polinomial, pemfaktoran, persamaan kuadrat, dan grafik parabola. Pada Precalculus sekarang kita melihat kembali semua itu dari sudut pandang fungsi.

Ada perbedaan penting. Menyelesaikan persamaan kuadrat berarti mencari masukan yang membuat suatu persamaan benar. Mempelajari fungsi kuadrat berarti memahami setiap pasangan masukan dan keluaran, termasuk tanda keluaran dan nilai paling tinggi atau rendah.

Kita akan memulai dari definisi yang berlaku untuk semua polinomial. Setelah itu, kita fokus pada derajat dua. Teorema umum tentang akar, pembagian polinomial, dan perilaku ujung grafik akan memperoleh pembuktian tersendiri pada bagian berikutnya.

## 1. Polinomial sebagai fungsi dan keunikan koefisien

### 1.1 Definisi

Sebuah **polinomial** real adalah fungsi $P:\mathbb R\to\mathbb R$ yang dapat ditulis sebagai

```math
P(x)=\sum_{j=0}^{n}a_jx^j
```

dengan $n$ bilangan bulat taknegatif dan semua $a_j$ bilangan real. Istilah *polynomial* dibentuk dari unsur Yunani *poly-* (banyak) dan bagian akhir *binomial*, yang berasal dari Latin akhir *binomius* (mempunyai dua nama) dan *nomen* (nama). Secara matematis, istilah ini menunjukkan jumlah berhingga suku berpangkat bulat taknegatif, bukan sembarang ekspresi dengan banyak suku.

Notasi sigma berarti kita menjumlahkan satu suku untuk setiap indeks $j$ dari 0 sampai $n$. Secara diperluas:

```math
P(x)=a_0+a_1x+a_2x^2+\cdots+a_nx^n.
```

Suku dengan indeks nol didefinisikan sebagai konstanta $a_0$, termasuk ketika $x=0$. Kita tidak perlu menafsirkan suatu operasi numerik $0^0$ dalam definisi ini.

**Koefisien** $a_j$ adalah bilangan tetap yang mengalikan pangkat bersangkutan. Nama *coefficient* berasal dari Latin *co-* (bersama) dan *efficere* (menghasilkan). Variabel $x$ adalah masukan yang dapat berubah. Jika kita mengganti $x$ dengan huruf $t$, kita belum tentu mengubah aturan fungsi: yang penting adalah hubungan masukan dan keluarannya.

Contoh:

```math
P(x)=4x^5-3x^2+\sqrt{2}.
```

Koefisien dari pangkat nol sampai lima berturut-turut adalah $\sqrt2,0,-3,0,0,4$. Tidak ada suku $x^4$, tetapi koefisien pangkat empat tetap terdefinisi, yaitu nol.

Koefisien tidak harus bulat atau rasional. Bilangan seperti $\sqrt2$ dan $\pi$ boleh dipakai selama tetap real dan tidak bergantung pada masukan.

### 1.2 Apa yang bukan polinomial?

Ekspresi berikut bukan polinomial pada domain real penuh:

- $1/x$: tidak terdefinisi di nol.
- $\sqrt x$: hanya terdefinisi untuk $x\ge0$ dalam bilangan real.
- $\lvert x\rvert$: terdefinisi di semua bilangan real, tetapi tidak berupa jumlah berhingga pangkat bulat taknegatif.
- $2^x$: masukan berada di eksponen, bukan sebagai basis berpangkat tetap.

Untuk pernyataan terakhir dan nilai mutlak, sekadar melihat formula belum menjadi bukti bahwa tidak ada representasi polinomial lain. Kita akan memberi bukti yang sesuai dengan definisi.

Perhatikan pula ekspresi

```math
Q(x)=\frac{x^2-9}{x-3}.
```

Untuk $x\ne3$, nilainya sama dengan $x+3$. Tetapi $Q$ sebagai aturan dengan domain asal tidak terdefinisi di $3$. Jadi $Q$ tidak sama sebagai fungsi dengan polinomial $x\mapsto x+3$ pada seluruh $\mathbb R$.

Jika kita mengisi nilai $Q(3)$ dengan 6, kita membuat perluasan fungsi yang merupakan polinomial. Mengisi lubang itu adalah keputusan definisi, bukan akibat pembagian dengan nol.

### 1.3 Derajat, koefisien utama, dan polinomial nol

Derajat (*degree*, dari akar Latin *gradus*, langkah atau tingkat) suatu polinomial bukan nol ialah indeks terbesar yang koefisiennya tidak nol.

Jika

```math
P(x)=a_nx^n+\cdots+a_0,
\qquad a_n\ne0,
```

kita menulis $\deg P=n$. Koefisien $a_n$ disebut koefisien utama. Suku $a_0=P(0)$ disebut suku konstan.

Contoh:

| Polinomial | Derajat | Koefisien utama | Suku konstan |
| --- | ---: | ---: | ---: |
| $-7x^6+5x-1$ | 6 | $-7$ | $-1$ |
| $3x^2+8$ | 2 | 3 | 8 |
| $-4x$ | 1 | $-4$ | 0 |
| $11$ | 0 | 11 | 11 |

Polinomial nol adalah fungsi yang bernilai nol untuk **setiap** masukan. Kita menyatakannya dengan $P\equiv0$. Tanda ekuivalensi ini di sini bermakna identik, bukan hanya sama pada sebuah titik.

Polinomial nol tidak memiliki koefisien bukan nol. Oleh sebab itu derajatnya tidak didefinisikan dalam bab ini. Ada buku yang menetapkan $\deg0=-\infty$ sebagai konvensi; kita tidak memerlukan konvensi tersebut sekarang.

Jangan menyamakan polinomial nol dengan polinomial yang memiliki akar. Fungsi $x^2-16$ bernilai nol di $x=4$, tetapi nilainya di $x=0$ adalah $-16$.

### 1.4 Mengapa daftar koefisien harus unik?

Apabila suatu fungsi memiliki dua ekspresi polinomial yang berbeda, apakah kita masih boleh menentukan derajatnya? Kita perlu memastikan bahwa koefisien bukan sekadar hasil dari cara kita menuliskan rumus.

Kita buktikan dulu sebuah fakta sederhana tanpa memakai teorema jumlah akar atau limit.

**Lema.** Jika

```math
Q(x)=b_mx^m+\cdots+b_0,\qquad b_m\ne0,
```

maka ada masukan real yang membuat $Q(x)\ne0$.

Untuk $m=0$, jelas $Q(x)=b_0\ne0$ di setiap masukan. Untuk $m\ge1$, kita memilih masukan $t\ge1$. Tetapkan bilangan tetap

```math
S=\sum_{j=0}^{m-1}\lvert b_j\rvert.
```

Karena $t^j\le t^{m-1}$ untuk setiap $j<m$, ketaksamaan segitiga memberikan

```math
\left\lvert\sum_{j=0}^{m-1}b_jt^j\right\rvert
\le S t^{m-1}.
```

Pilih, misalnya, $t=2+S/\lvert b_m\rvert$. Maka

```math
\lvert b_m\rvert t^m>S t^{m-1}.
```

Besar suku terakhir lebih tinggi daripada jumlah besar seluruh suku di bawahnya. Suku terakhir tidak mungkin dibatalkan oleh sisanya. Jadi $Q(t)\ne0$.

Sekarang anggap dua representasi $P$ sama sebagai fungsi pada seluruh $\mathbb R$. Tambahkan koefisien nol pada representasi yang lebih pendek sehingga kedua daftar mempunyai panjang yang sama. Selisih kedua ekspresi bernilai nol untuk setiap masukan.

Jika ada satu saja koefisien yang berbeda, pilih indeks terbesar $m$ yang berbeda. Selisih akan menjadi bentuk $Q$ yang baru saja kita bahas. Menurut lema, ada masukan dengan selisih bukan nol. Ini kontradiksi.

Maka semua koefisien bersesuaian harus sama. Bukti selesai.

**Dasar epistemologis.** Kita tidak memperoleh keunikan dengan menguji seratus titik. Bukti konstruktif tadi menjamin ada suatu titik yang membedakan dua daftar koefisien yang tidak sama. Teorema ini berlaku untuk seluruh bilangan real. Persamaan nilai hanya pada himpunan masukan kecil tidak cukup.

Sebagai contoh, $x^2$ dan $x$ mempunyai keluaran sama di 0 dan 1 tetapi berbeda di 2.

### 1.5 Bukti untuk dua noncontoh

Untuk $P(x)=\lvert x\rvert$ andaikan $P$ adalah polinomial. Maka $P(x)-x$ bernilai nol untuk setiap $x>0$. Apabila selisih memiliki koefisien bukan nol, pembuktian lema tadi memilih suatu $t>0$ dengan selisih bukan nol.

Jadi $P(x)-x\equiv0$. Ini memaksa $P(-1)=-1$, berlawanan dengan $\lvert-1\rvert=1$. Nilai mutlak bukan polinomial.

Untuk $2^x$, cukup menggunakan masukan bulat negatif. Andaikan bentuk ini polinomial bukan nol. Jika derajat $m\ge1$, untuk $t>1$ kita dapat menaksir suku-suku $P(-t)$ seperti lema dan memperoleh

```math
\lvert P(-t)\rvert\ge t^{m-1}(\lvert a_m\rvert t-S).
```

Untuk bilangan bulat positif $t$ yang cukup besar, ruas kanan lebih besar daripada 1. Tetapi $2^{-t}<1$, sebuah kontradiksi. Derajat nol juga tidak mungkin karena $2^0\ne2^1$. Jadi $2^x$ bukan polinomial.

## 2. Operasi polinomial dan hukum derajat

### 2.1 Penjumlahan, pengurangan, dan perkalian skalar

Sifat bahwa operasi menghasilkan objek dalam kelas yang sama disebut **ketertutupan** (*closure*, dari Latin *claudere*, menutup). Jumlah dan selisih dua polinomial kembali polinomial karena kita hanya menjumlahkan atau mengurangkan koefisien pada pangkat yang sama.

Jika $P$ dan $Q$ tidak nol dan jumlahnya tidak nol, maka

```math
\deg(P+Q)\le\max(\deg P,\deg Q).
```

Jika derajat keduanya berbeda, tanda sama dengan pasti berlaku. Alasannya, hanya satu polinomial memiliki suku dengan pangkat tertinggi.

Jika derajatnya sama, kita harus memeriksa koefisien utama. Contoh:

```math
\begin{aligned}
P(x)&=6x^4+x^2-4,\\
Q(x)&=-6x^4+3x+2.
\end{aligned}
```

Jumlah keduanya adalah

```math
(P+Q)(x)=x^2+3x-2.
```

Derajat turun dari 4 menjadi 2 karena koefisien pangkat empat saling meniadakan. Jika $Q=-P$, jumlah menjadi polinomial nol.

Perkalian dengan skalar $c\ne0$ mempertahankan derajat. Perkalian dengan skalar nol menghasilkan polinomial nol.

### 2.2 Derajat produk sebagai teorema

Perkalian polinomial dilakukan dengan sifat distributif yang telah dikuasai pada Basic Math. Untuk memahami derajat produk, kita tidak perlu mengembangkan setiap suku.

Misalkan $P$ berderajat $m$ dan $Q$ berderajat $n$, dengan koefisien utama masing-masing $a_m$ dan $b_n$. Hasil kali suku utama keduanya ialah

```math
a_m b_n x^{m+n}.
```

Semua hasil kali lain memiliki pangkat lebih kecil daripada $m+n$. Sebagai contoh, pangkat $i+j$ dengan $i<m$ dan $j\le n$ paling tinggi $m+n-1$.

Karena $a_m$ dan $b_n$ real bukan nol, produk $a_mb_n$ juga bukan nol. Jadi tidak ada pembatalan suku utama.

```math
\deg(PQ)=\deg P+\deg Q.
```

Contoh: carilah derajat $(2x^3-7)(-5x^4+x)$.

Kedua derajat adalah 3 dan 4, sehingga derajat produk 7. Koefisien utama $2(-5)=-10$. Kita tidak perlu menurunkan seluruh ekspresi untuk memperoleh dua fakta ini.

### 2.3 Komposisi sebagai pengayaan

Misalkan $P$ dan $Q$ polinomial tak konstan dengan derajat $m,n\ge1$. Komposisi juga polinomial:

```math
(P\circ Q)(x)=\sum_{j=0}^{m}a_j(Q(x))^j.
```

Dengan hukum produk, pangkat $j$ dari $Q$ memiliki derajat $jn$. Hanya suku dengan $j=m$ berderajat $mn$, dan koefisiennya bukan nol.

```math
\deg(P\circ Q)=mn.
```

Contoh:

```math
P(u)=3u^2-5,\qquad Q(x)=-2x^3+1.
```

Komposisinya memiliki derajat $2(3)=6$ dan koefisien utama $3(-2)^2=12$.

Syarat tak konstan membantu menghindari kasus khusus. Jika $Q$ konstan, $P(Q(x))$ menjadi konstan dan mungkin menjadi nol. Jika $P$ konstan, hasil komposisinya konstan pula.

Pembagian tidak selalu menghasilkan polinomial. Pembagian polinomial, sisa, faktor umum, dan analisis akar berderajat tinggi akan dibuktikan pada PC 4.1 B dan kelanjutannya.

## 3. Bentuk kuadrat dan koordinat puncak parabola

### 3.1 Tiga bentuk yang menjawab pertanyaan berbeda

Sebuah fungsi kuadrat mempunyai bentuk umum

```math
f(x)=ax^2+bx+c,\qquad a\ne0.
```

Istilah *quadratic* berasal dari Latin *quadratus*, berbentuk persegi atau dikuadratkan. Suku pangkat dua harus memiliki koefisien bukan nol. Jika $a=0$ kita mendapatkan fungsi linear atau konstan, bukan parabola nondegenerat.

Parabola adalah grafik fungsi kuadrat pada seluruh $\mathbb R$. Nama *parabola* berasal dari Yunani *parabolē*, perbandingan atau peletakan di samping; dalam sejarah geometri istilah ini juga dipakai untuk irisan kerucut. Definisi fokus dan direktriks telah diaudit dalam Basic Math dan akan dihubungkan kembali dengan persamaan koordinat pada pembahasan konik.

Tiga bentuk aljabar berikut bermanfaat:

- Bentuk umum: memperlihatkan koefisien dan titik potong sumbu $y$.
- Bentuk puncak: memperlihatkan posisi puncak, arah buka, dan skala.
- Bentuk faktor real, jika tersedia: memperlihatkan akar dan memudahkan analisis tanda.

Masing-masing adalah representasi dari fungsi yang sama, bukan tiga grafik berbeda.

### 3.2 Melengkapi kuadrat secara bertahap

Kita ingin mencari real $h,k$ sehingga

```math
ax^2+bx+c=a(x-h)^2+k.
```

Cara pertama: kembangkan ruas kanan.

```math
a(x-h)^2+k=ax^2-2ahx+ah^2+k.
```

Dengan keunikan koefisien, kita tahu

```math
b=-2ah,\qquad c=ah^2+k.
```

Selesaikan persamaan yang pertama untuk $h$.

```math
h=-\frac{b}{2a}.
```

Masukkan $h$ ke persamaan yang kedua.

```math
k=c-\frac{b^2}{4a}.
```

Sekarang kita turunkan bentuk yang sama memakai teknik melengkapi kuadrat. Keluarkan koefisien $a$ dari suku yang memuat $x$.

```math
ax^2+bx+c
=a\left(x^2+\frac ba x\right)+c.
```

Ingat identitas $(x+d)^2=x^2+2dx+d^2$. Untuk membuat koefisien $x$ menjadi $b/a$, pilih $d=b/(2a)$.

Tambah dan kurangi $d^2$ di tempat yang sama agar nilai tidak berubah.

```math
a\left[x^2+\frac ba x+
\left(\frac{b}{2a}\right)^2-
\left(\frac{b}{2a}\right)^2\right]+c.
```

Tiga suku pertama membentuk kuadrat sempurna.

```math
f(x)=a\left(x+\frac{b}{2a}\right)^2+
 c-\frac{b^2}{4a}.
```

Dengan demikian bentuk puncaknya adalah $a(x-h)^2+k$.

**Contoh 1.** Ubah $3x^2-12x+7$.

```math
\begin{aligned}
f(x)&=3(x^2-4x)+7\\
&=3\left[(x-2)^2-4\right]+7\\
&=3(x-2)^2-5.
\end{aligned}
```

Kita melihat $h=2$ dan $k=-5$.

**Contoh 2.** Tanda negatif pada $a$ tidak mengubah tekniknya. Ambil $g(x)=-2x^2-8x+1$.

```math
\begin{aligned}
g(x)&=-2(x^2+4x)+1\\
&=-2\left[(x+2)^2-4\right]+1\\
&=-2(x+2)^2+9.
\end{aligned}
```

Puncaknya berada di $(-2,9)$, bukan $(2,9)$.

### 3.3 Puncak dan ekstremum global tanpa turunan

Kata *vertex* dari Latin *vertex*, puncak atau titik putar. Dalam konteks parabola vertikal, puncak adalah titik $(h,k)$ tempat fungsi mencapai nilai minimum atau maksimum global.

Buktinya hanya menggunakan fakta bahwa kuadrat real selalu taknegatif. Untuk semua $x$,

```math
(x-h)^2\ge0,
```

dengan kesamaan tepat ketika $x=h$.

Jika $a>0$, maka $f(x)\ge k$ dan $f(h)=k$. Jadi $k$ adalah nilai minimum global dan dicapai tepat di $h$.

Jika $a<0$, maka $f(x)\le k$ dan $f(h)=k$. Jadi $k$ adalah nilai maksimum global, sekali lagi dicapai tepat di $h$.

Istilah *ekstremum* dari Latin *extremus* (paling ujung). Kata global menunjukkan bahwa pembandingan dilakukan dengan **seluruh domain**, bukan hanya dengan masukan yang dekat.

Bentuk puncak tidak hanya menghasilkan ketaksamaan. Ia juga membuktikan jangkauan fungsi (range) secara tepat. Jika $a>0$ dan $y\ge k$, pilih

```math
x=h+\sqrt{\frac{y-k}{a}}.
```

Maka $f(x)=y$. Untuk $a<0$ dan $y\le k$, pilihan yang sama sah karena hasil bagi taknegatif. Jadi setiap nilai yang memenuhi batas tersebut sungguh dicapai.

```math
\operatorname{range}(f)=
\begin{cases}
[k,\infty),&a>0,\\
(-\infty,k],&a<0.
\end{cases}
```

Kita belum membatasi domain. Jika fungsi dipakai sebagai model panjang, waktu atau bilangan cacah, ekstremum dan jangkauan mungkin berubah.

### 3.4 Sumbu simetri dan perubahan monoton

Untuk sembarang $u$ real,

```math
f(h+u)=au^2+k=f(h-u).
```

Maka pasangan titik pada jarak horizontal yang sama dari garis $x=h$ mempunyai tinggi yang sama. Garis ini adalah sumbu simetri.

Kita dapat membuktikan arah perubahan tanpa turunan. Jika $x_1<x_2\le h$, maka $h-x_1>h-x_2\ge0$. Setelah dikuadratkan, urutan tetap sama.

Jika $a>0$, kita memperoleh $f(x_1)>f(x_2)$. Artinya fungsi menurun ketat pada $(-\infty,h]$.

Untuk $h\le x_1<x_2$, jarak ke $h$ justru meningkat. Jika $a>0$, fungsi naik ketat pada $[h,\infty)$. Jika $a<0$, kedua arah perubahan terbalik karena perkalian dengan bilangan negatif membalik urutan.

Inilah alasan aljabar yang mendukung sketsa parabola, bukan hanya hasil melihat gambar.

### 3.5 Skala, pantulan, dan translasi grafik

Ambil grafik dasar $g(u)=u^2$. Untuk setiap titik $(u,u^2)$, bentuk puncak memberikan transformasi berikut:

```math
(u,u^2)\longmapsto(h+u,\;k+au^2).
```

Operasinya dapat diuraikan secara eksplisit:

1. Kalikan koordinat vertikal dengan $a$.
2. Geser koordinat horizontal sebesar $h$.
3. Geser koordinat vertikal sebesar $k$.

Jika $a<0$, langkah pertama mencakup pantulan terhadap sumbu horizontal. Jika $\lvert a\rvert>1$, jarak vertikal dari grafik dasar menuju sumbu horizontal diperbesar. Jika $0<\lvert a\rvert<1$, jarak itu diperkecil.

Perhatikan bahwa kata "lebih sempit" selalu mengandaikan skala koordinat yang sama. Secara matematis, pada jarak horizontal $d$ dari puncak, besar perubahan tinggi adalah $\lvert a\rvert d^2$. Pada perubahan tinggi tetap $v>0$, jarak horizontal dari puncak ialah

```math
d=\sqrt{\frac{v}{\lvert a\rvert}}.
```

Jadi grafik dengan $\lvert a\rvert$ lebih besar memiliki lebar lebih kecil pada perubahan tinggi yang sama. Ini membuktikan makna geometris skala, bukan kesan visual akibat zoom.

Contoh: sketsa $q(x)=-\tfrac12(x-3)^2+2$.

| $x$ | $q(x)$ |
| ---: | ---: |
| 1 | 0 |
| 2 | $3/2$ |
| 3 | 2 |
| 4 | $3/2$ |
| 5 | 0 |

Tandai kelima titik pada bidang koordinat. Puncaknya $(3,2)$, garis simetrinya $x=3$, arah bukanya ke bawah. Dibandingkan grafik $-x^2$, grafik ini lebih lebar pada skala yang sama.

Perhatikan bahwa tiga titik saja dapat menentukan koefisien sebuah fungsi kuadrat apabila absisnya berbeda. Namun tiga titik tidak menentukan fungsi umum. Gambar sketsa kita sah karena bentuk aljabar telah ditentukan sebelumnya.

### 3.6 Memulihkan persamaan dari informasi grafik

Jika puncak diketahui bersama satu titik lain yang absisnya tidak sama dengan absis puncak, kita dapat menghitung $a$.

Misalkan puncak $(-1,4)$ dan grafik memuat $(2,-5)$. Mulailah dengan

```math
f(x)=a(x+1)^2+4.
```

Pada $x=2$:

```math
-5=9a+4.
```

Jadi $a=-1$. Fungsi tersebut adalah

```math
f(x)=-(x+1)^2+4.
```

Jika titik kedua memiliki absis sama dengan puncak, tidak ada informasi baru mengenai $a$. Jika titik itu bahkan memiliki ordinat berbeda, kedua data bertentangan karena satu masukan tidak dapat mempunyai dua keluaran.

## 4. Diskriminan, akar real dan tanda parabola

### 4.1 Diskriminan muncul dari bentuk puncak

Diskriminan (*discriminant*, dari Latin *discriminare*, membedakan) adalah besaran

```math
\Delta=b^2-4ac.
```

Nama ini mencerminkan kegunaannya: membedakan jumlah akar real. Kita tidak perlu menerima rumus tersebut begitu saja. Lihat bentuk puncak yang telah diperoleh.

```math
k=c-\frac{b^2}{4a}=-\frac{\Delta}{4a}.
```

Maka

```math
f(x)=a\left(x+\frac{b}{2a}\right)^2-\frac{\Delta}{4a}.
```

Akar real adalah masukan yang menghasilkan nol; kata akar berkaitan dengan Latin *radix*, akar. Grafik berpotongan dengan atau menyentuh sumbu $x$ pada akar-akar tersebut.

Untuk mencari akar, kita setarakan fungsi dengan nol. Karena $a\ne0$,

```math
\left(x+\frac b{2a}\right)^2=\frac{\Delta}{4a^2}.
```

Penyebut $4a^2$ selalu positif. Oleh karena itu tanda ruas kanan ditentukan tepat oleh tanda $\Delta$.

- Jika $\Delta<0$, tidak ada masukan real yang memiliki kuadrat negatif.
- Jika $\Delta=0$, satu-satunya solusi ialah $x=-b/(2a)$.
- Jika $\Delta>0$, ada dua solusi real berbeda.

Persamaan terakhir memberikan rumus kuadrat:

```math
x=\frac{-b\pm\sqrt{\Delta}}{2a}
\quad\text{jika }\Delta\ge0.
```

Tanda $\pm$ menunjukkan dua kemungkinan tanda, bukan satu tanda baru. Jika $a<0$, solusi dengan tanda plus pada pembilang mungkin merupakan akar yang lebih kecil. Untuk analisis urutan, hitung atau bandingkan kedua nilai, jangan asumsikan urutan.

### 4.2 Memilih teknik memecahkan persamaan

Untuk menyelesaikan $2(x-4)^2=18$, ekstraksi akar langsung memberikan $x=4\pm3$. Untuk persamaan $x^2-8x+15=0$, pemfaktoran cepat memberi $(x-3)(x-5)=0$.

Hukum hasil kali nol menyatakan bahwa produk dua bilangan real sama dengan nol jika dan hanya jika paling sedikit satu faktornya nol. Sifat ini mengizinkan kita berpindah dari persamaan produk menuju persamaan setiap faktor.

Tetapi pemfaktoran tidak selalu mudah. Untuk $2x^2+x-4=0$, rumus kuadrat memberikan

```math
x=\frac{-1\pm\sqrt{33}}4.
```

Ini adalah jawaban eksak. Tidak perlu menebak faktor dengan koefisien bulat yang mungkin tidak ada.

Sebagai pembuktian hubungan bentuk faktor dengan akar kuadrat, misalkan $\Delta\ge0$ dan kedua nilai rumus adalah $r_1,r_2$ (mungkin sama). Dengan menghitung jumlah dan produknya,

```math
r_1+r_2=-\frac ba,\qquad r_1r_2=\frac ca.
```

Kembangkan produk berikut.

```math
a(x-r_1)(x-r_2)=ax^2+bx+c.
```

Identitas ini telah dibuktikan khusus untuk kuadrat dari rumus akar dan ekspansi. Kita tidak memakai teorema faktor umum, yang baru akan dipelajari sesudah bab ini.

### 4.3 Tanda fungsi jika ada dua akar

Misalkan $\Delta>0$ dan kita urutkan kedua akar sebagai $r<s$. Maka

```math
f(x)=a(x-r)(x-s).
```

Untuk menentukan tanda, pisahkan garis real menjadi interval berdasarkan kedua akar tersebut.

| Wilayah | Tanda $x-r$ | Tanda $x-s$ | Tanda produk |
| --- | --- | --- | --- |
| $x<r$ | negatif | negatif | positif |
| $r<x<s$ | positif | negatif | negatif |
| $x>s$ | positif | positif | positif |

Pada $x=r$ atau $x=s$, produk nol. Jika $a>0$, tanda $f$ sama dengan kolom terakhir. Jika $a<0$, semua tanda bukan nol terbalik.

Jadi untuk $a>0$, fungsi positif di luar kedua akar dan negatif di antaranya. Untuk $a<0$, fungsi negatif di luar dan positif di antaranya.

Contoh:

```math
f(x)=-(x+4)(x-2).
```

Akar adalah $-4,2$. Pertidaksamaan $f(x)\ge0$ mempunyai solusi $[-4,2]$, karena tanda di tengah positif dan kedua batas menghasilkan nol.

Jika pertidaksamaan ketat $f(x)>0$, jawaban menjadi $(-4,2)$. Titik ujung tidak masuk karena menghasilkan nol.

### 4.4 Tanda jika akar tunggal atau tidak ada akar

Jika $\Delta=0$, bentuk puncak menjadi

```math
f(x)=a(x-h)^2.
```

Untuk semua $x\ne h$, tanda $f$ sama dengan tanda $a$. Pada $x=h$, fungsi nol. Grafik menyentuh sumbu horizontal pada puncak dan tidak berganti sisi.

Jika $\Delta<0$,

```math
f(x)=a\left[(x-h)^2-\frac{\Delta}{4a^2}\right].
```

Bilangan $-\Delta/(4a^2)$ positif. Seluruh isi kurung positif, sehingga tanda fungsi sama dengan tanda $a$ pada setiap masukan real.

Contoh:

```math
g(x)=-3x^2+6x-7=-3(x-1)^2-4.
```

Fungsi ini negatif untuk setiap masukan. Kita tidak perlu memplot ribuan titik untuk menemukan fakta tersebut.

Ringkasan yang perlu dipahami, bukan dihafalkan tanpa alasan:

| Kondisi | Akar real | $a>0$ | $a<0$ |
| --- | --- | --- | --- |
| $\Delta>0$ | dua berbeda | positif di luar, negatif di tengah | negatif di luar, positif di tengah |
| $\Delta=0$ | satu | positif kecuali akar | negatif kecuali akar |
| $\Delta<0$ | tidak ada | positif di semua real | negatif di semua real |

Tanda nol pada akar berlaku pada dua baris pertama.

### 4.5 Membuat sketsa yang dapat dijelaskan

Misalkan

```math
f(x)=2x^2-3x-2.
```

Pertama, titik potong sumbu $y$ adalah $(0,-2)$. Kedua, diskriminannya

```math
\Delta=(-3)^2-4(2)(-2)=25.
```

Akar realnya $-1/2$ dan $2$.

Ketiga, koordinat puncak:

```math
h=\frac34,\qquad
k=-\frac{25}{8}.
```

Grafik membuka ke atas karena $a=2>0$. Tandai kedua akar, puncak, dan titik potong sumbu $y$.

Titik simetris dari $(0,-2)$ terhadap $x=3/4$ adalah $(3/2,-2)$. Kini kita mempunyai lima titik yang memiliki alasan aljabar jelas.

Terakhir, fungsi negatif pada $(-1/2,2)$, nol tepat pada batas interval tersebut, positif di luar. Sketsa tidak boleh melanggar informasi ini.

Grafik sebenarnya adalah himpunan titik yang ideal, tanpa ketebalan garis. Sketsa pensil atau layar hanya representasi. Kita dapat membuktikan fakta simetri, tanda dan monotonisitas sekarang; teori kontinuitas dan kemiringan grafik yang lebih umum akan dipelajari dalam Calculus I.

## 5. Memakai parabola dalam model dengan domain nyata

### 5.1 Optimasi sederhana tanpa kalkulus

Kata optimasi berasal dari Latin *optimus*, terbaik. Dalam matematika, kita harus menjelaskan apa yang dianggap terbaik: fungsi tujuan, domain sah, dan apakah yang dicari nilai terbesar atau terkecil.

Suatu bengkel memiliki pagar 28 meter untuk membuat persegi panjang, dan seluruh keliling harus dipagari. Sebut panjang salah satu sisi $x$ meter. Sisi lain adalah $14-x$ meter. Luas model:

```math
A(x)=x(14-x)=49-(x-7)^2.
```

Domain fisiknya $0<x<14$, sebab kedua sisi harus positif. Nilai maksimum 49 dicapai di $x=7$, yang berada dalam domain. Dengan demikian persegi berukuran $7$ meter kali $7$ meter memberikan luas maksimum 49 meter persegi dalam model ini.

Jika ada batas tambahan $2\le x\le5$, solusi berubah. Pada interval ini jarak dari $x=7$ semakin kecil ketika $x$ meningkat. Maka luas maksimum tercapai di $x=5$, yaitu 45, bukan 49.

Jika domain merupakan interval tertutup, kita memeriksa puncak bila terdapat dalam interval dan titik ujung. Jika puncak di luar interval, monotonisitas yang telah dibuktikan menentukan titik ujung yang tepat. Pada interval terbuka, batas tertentu mungkin tidak dicapai.

### 5.2 Model waktu dan penyaringan akar

Tinggi ideal suatu bola selama lintasan vertikal dimodelkan dalam meter oleh

```math
H(t)=-5t^2+15t+20,
```

dengan $t$ dalam detik sejak dilepaskan. Anggap gerak model berakhir ketika bola menyentuh tanah.

Awalnya $H(0)=20$. Bentuk puncaknya:

```math
H(t)=-5\left(t-\frac32\right)^2+\frac{125}{4}.
```

Tinggi terbesar model adalah $125/4=31{,}25$ meter pada $t=3/2$ detik.

Untuk waktu saat tinggi nol:

```math
-5(t-4)(t+1)=0.
```

Akar matematis ialah $t=4$ dan $t=-1$. Waktu negatif tidak sesuai dengan arti variabel "sejak dilepaskan". Maka domain perjalanan yang dimaksud $[0,4]$ dan waktu menyentuh tanah 4 detik.

Pemodelan berbeda dari teorema murni. Nilai percepatan dan hambatan udara dalam peristiwa sungguhan memerlukan pengukuran atau asumsi fisik. Kita hanya menetapkan solusi pasti untuk fungsi model yang diberikan.

### 5.3 Ketika variabel harus bulat

Jumlah unit barang yang dibuat setiap hari dinyatakan dengan $n\in\{0,1,\ldots,20\}$. Sebuah model laba (ribu rupiah) adalah

```math
L(n)=-4n^2+44n+6.
```

Bentuk puncaknya

```math
L(n)=127-4\left(n-\frac{11}{2}\right)^2.
```

Sebagai fungsi real tanpa batas diskret, maksimum adalah 127 untuk $n=11/2$. Namun $11/2$ bukan jumlah unit yang sah.

Bilangan bulat terdekat dengan $11/2$ adalah 5 dan 6. Keduanya memberi laba sama, 126 ribu rupiah. Semua bilangan bulat lainnya lebih jauh sehingga memberikan laba lebih kecil.

Jangan membulatkan puncak sembarangan. Periksa domain serta kandidat integer terdekat. Jika salah satu kandidat dilarang, pilih dari yang memang sah.

### 5.4 Menilai kemungkinan target

Sebuah kurva model produksi dinyatakan dengan

```math
N(p)=-(p-8)^2+64,\qquad 0\le p\le16.
```

Untuk target $N=55$, kita memperoleh

```math
(p-8)^2=9.
```

Maka $p=5$ atau $p=11$. Keduanya berada dalam domain dan memenuhi model.

Untuk target $N=65$, tidak ada solusi real karena maksimum fungsi 64. Solusi tidak boleh diciptakan dengan pembulatan atau mengganti tanda pada akar kuadrat.

Jika model juga mengharuskan produksi bulat dan parameter $p$ terbatas pada bilangan bulat, target tertentu yang terletak dalam range fungsi real tetap mungkin tidak dapat dicapai. Misalnya $N=62$ menuntut $(p-8)^2=2$, bukan kuadrat bilangan bulat.

## 6. Ringkasan pengetahuan dan batas klaim

Apa yang telah dibuktikan?

- Representasi koefisien polinomial real pada domain penuh unik.
- Hukum derajat produk berlaku untuk polinomial yang tidak nol.
- Bentuk puncak setiap kuadrat dengan $a\ne0$ ditentukan secara unik.
- Tanda diskriminan menentukan jumlah akar real kuadrat.
- Tanda fungsi kuadrat pada setiap interval dapat diketahui tanpa plot dan tanpa kalkulus.

Apa yang belum kita buktikan?

- Teorema jumlah akar untuk polinomial umum.
- Algoritma pembagian polinomial dan keseluruhan teorema faktor.
- Keteraturan, perilaku ujung, dan jumlah titik balik untuk derajat umum.
- Rumus umum akar untuk kubik, kuartik, atau derajat lebih tinggi.
- Hubungan sifat visual "halus" dengan kontinuitas dan turunan.

Pemisahan ini penting. Kita dapat memakai fakta khusus kuadrat karena telah membuktikannya. Kita tidak melakukan generalisasi hanya karena beberapa gambar kubik dan kuartik tampak serupa.

**Kredit sumber.** R1 Serge Lang, *Basic Mathematics* (1971), §§13.2–13.3 hlm. 318–333: definisi polinomial, koefisien, kasus nol, hukum derajat dan tanda grafik.

R4 Michael Spivak, *Calculus*, edisi 4 (2008), Bab 3 hlm. 42–43 dan Bab 4 hlm. 60–65, Problem 13 hlm. 71 dan Problem 15 hlm. 72: polinomial sebagai fungsi, hubungan bentuk kuadrat dengan grafik dan batas pembenaran sketsa.

R2 Wade Ellis dan Denny Burzynski, *Elementary Algebra*, koleksi col10614 (PDF pengguna), §§10.2–10.8 hlm. 730–787: sifat hasil kali nol, pemfaktoran, ekstraksi akar, melengkapi kuadrat, rumus kuadrat, pemodelan, dan transformasi grafik. Materi aljabar dan jenis latihan R2 juga telah diaudit dalam Basic Math; bagian ini mengintegrasikannya dengan analisis fungsi. Pembahasan umum faktor, pembagian, fungsi rasional, periodisitas, dan limit tidak diklaim selesai pada bab ini.

Asal istilah dapat ditelusuri melalui entri [polynomial](https://www.etymonline.com/word/polynomial), [coefficient](https://www.etymonline.com/word/coefficient), [degree](https://www.etymonline.com/word/degree), [closure](https://www.etymonline.com/word/closure), [quadratic](https://www.etymonline.com/word/quadratic), [parabola](https://www.etymonline.com/word/parabola), [vertex](https://www.etymonline.com/word/vertex), [extreme](https://www.etymonline.com/word/extreme), [discriminate](https://www.etymonline.com/word/discriminate), [radix](https://www.etymonline.com/word/radix) dan [optimum](https://www.etymonline.com/word/optimum). Etimologi membantu mengenali istilah, tetapi tidak menggantikan definisi atau bukti.

## 7. Latihan bertingkat

Tutup bagian solusi sebelum mengerjakan. Pada soal grafik, buat sketsa sendiri memakai sumbu berskala sama; tuliskan puncak, sumbu simetri, arah buka, titik potong, dan tanda fungsi bila diminta. Tidak perlu kalkulator untuk jawaban eksak.

### A. Definisi, koefisien, dan representasi

1. Untuk $P(x)=7x^5-4x^3+x-6$, tuliskan koefisien dari pangkat nol sampai lima, koefisien utama, derajat, serta $P(-1)$.
2. Untuk $Q(u)=\pi u^4-2\sqrt3 u^2+8$, apakah koefisien irasional diperbolehkan? Apa derajat dan suku konstannya?
3. Tentukan derajat $R(x)=5x^3-2x+7-5x^3$.
4. Tentukan bentuk polinomial $S(x)=3x^2-4x-3x^2+4x$. Apakah derajatnya nol?
5. Tentukan mana yang merupakan polinomial pada domain real penuh: $3x^4-2$, $x^{-2}+1$, $\sqrt{x+4}$, $\lvert x\rvert$, dan $8$.
6. Fungsi $U(x)=(x^2-25)/(x-5)$ mempunyai domain alami. Bandingkan $U$ dengan $V(x)=x+5$ sebagai fungsi.
7. Apakah kesamaan $P(0)=Q(0)$ serta $P(2)=Q(2)$ memaksa koefisien sama? Berikan contoh tandingan.
8. Jika $ux^3+vx+w=5x^3-2x+11$ untuk seluruh real, tentukan $u,v,w$ dan alasan.
9. Gunakan lema §1.4 untuk memilih $t>0$ yang menjamin $7t^3-90t^2+4t-21\ne0$. Jangan mengandalkan percobaan.
10. Tunjukkan, tanpa teorema akar umum, bahwa tidak ada polinomial yang sama dengan $\lvert x-6\rvert$ pada seluruh real.

### B. Operasi dan derajat

11. Untuk $P=2x^4+3x^2-6$ dan $Q=-2x^4-5x^2+7$, cari $P+Q$ dan derajatnya.
12. Dengan $P,Q$ pada soal 11, tentukan derajat dan koefisien utama $P-Q$.
13. Hitung derajat serta koefisien utama $(5x^6+2x)(-3x^4+1)$ tanpa mengembangkan semua suku.
14. Hitung derajat serta koefisien utama $(4x^3-x+5)^4$.
15. Jika $P,Q$ bukan nol dan $\deg P=3,\deg(PQ)=11$, berapakah $\deg Q$?
16. Ambil $P(u)=2u^3+u$ dan $Q(x)=-4x^2+3$. Tentukan derajat dan koefisien utama $P\circ Q$ serta $Q\circ P$.
17. Beri contoh dua polinomial berderajat 4 yang jumlahnya berderajat tepat 1.
18. Beri contoh $P$ tak konstan dan $Q$ konstan sehingga $P\circ Q$ menjadi polinomial nol.

### C. Bentuk puncak, sketsa, dan sifat grafik

19. Ubah $2x^2+16x+13$ menjadi bentuk puncak; tulis puncak, sumbu, arah buka, dan jangkauan.
20. Lakukan tugas yang sama untuk $-3x^2+18x-11$.
21. Lakukan tugas yang sama untuk $\tfrac12x^2-5x+8$.
22. Ekspansi $-4(x-\tfrac32)^2+7$ menjadi bentuk umum.
23. Buat tabel grafik $q(x)=\tfrac14(x+2)^2-4$ untuk $x=-6,-4,-2,0,2$. Tulis jangkauannya.
24. Parabola $f(x)=a(x-5)^2+9$ memuat $(3,-3)$. Cari $a$.
25. Grafik kuadrat mempunyai puncak $(4,-7)$ dan melalui $(6,1)$. Tentukan titik yang simetris dengan $(6,1)$ serta fungsi kuadratnya.
26. Bandingkan lebar $y=2x^2$ dan $y=\tfrac12x^2$ pada tinggi $y=8$. Hitung jarak antara dua titik setiap grafik di garis tersebut.
27. Untuk $f(x)=-2(x+1)^2+7$, tentukan interval naik dan turun ketat dengan alasan jarak ke puncak.
28. Carilah semua $x$ dengan $4(x-1)^2-9=7$. Jangan memperkenalkan diskriminan.

### D. Akar dan tanda

29. Untuk $3x^2-10x+3$, cari diskriminan, kedua akar dan interval $f(x)\le0$.
30. Untuk $-2x^2+5x+3$, cari diskriminan, akar terurut dan interval $f(x)>0$.
31. Untuk $9x^2+12x+4$, cari diskriminan, akar dan interval $f(x)\ge0$.
32. Untuk $-4x^2-4x-1$, cari diskriminan, akar dan interval $f(x)<0$.
33. Untuk $2x^2-4x+7$, tentukan akar real dan tanda fungsi pada seluruh real.
34. Untuk $-x^2+2x-6$, jawab pertanyaan yang sama.
35. Tentukan diskriminan dan akar eksak $3x^2+2x-5$; susun bentuk faktor dari akar.
36. Untuk $p(x)=x^2-2x+d$, tentukan semua nilai parameter $d$ yang membuatnya mempunyai dua akar real berbeda, tepat satu akar real, dan tidak memiliki akar real.

### E. Pemodelan

37. Persegi panjang memakai 36 meter pagar untuk seluruh keliling. Bentuk fungsi luas dari panjang salah satu sisi, tentukan domain, serta ukuran dan luas maksimum.
38. Model tinggi benda $h(t)=-4t^2+8t+12$ meter berlaku sejak $t=0$ sampai menyentuh tanah. Tentukan domain fisik, waktu tinggi maksimum, dan nilai maksimum.
39. Sebuah model biaya (ribu rupiah) $C(n)=3(n-7{,}4)^2+20$ memakai jumlah benda bulat $n$ dengan $1\le n\le10$. Cari jumlah benda dengan biaya minimum dan biaya model tersebut.
40. Kurva model pendapatan $R(p)=100-(p-10)^2$ hanya sah untuk $0\le p\le8$. Tentukan pendapatan maksimum dan semua harga dalam domain yang menghasilkan pendapatan 91.

## 8. Pembahasan latihan

### A. Definisi, koefisien, dan representasi

**1.** Daftarnya $(-6,1,0,-4,0,7)$. Koefisien utama 7 dan derajat 5. Masukkan $x=-1$: $-7+4-1-6=-10$.

**2.** Koefisien real irasional diperbolehkan. Derajat 4 karena $\pi\ne0$. Suku konstan 8.

**3.** Suku kubik saling menghapus. Hasilnya $-2x+7$, derajat 1.

**4.** Semua koefisien saling menghapus, sehingga $S\equiv0$. Dalam konvensi bab ini derajat tidak didefinisikan, bukan nol.

**5.** Polinomial: $3x^4-2$ dan $8$. Bentuk kedua tidak terdefinisi di nol, bentuk ketiga tidak terdefinisi untuk $x<-4$, dan nilai mutlak bukan polinomial berdasarkan bukti §1.5.

**6.** Untuk $x\ne5$, $U(x)=x+5$. Namun $U(5)$ tidak terdefinisi, sedangkan $V(5)=10$. Domain berbeda berarti fungsi berbeda.

**7.** Tidak. Ambil $P(x)=0$ dan $Q(x)=x(x-2)$. Keduanya bernilai nol di 0 dan 2, tetapi $Q(1)=-1$.

**8.** $u=5,v=-2,w=11$. Berdasarkan keunikan representasi koefisien, setiap koefisien pada pangkat yang sama harus sama.

**9.** Nilai $S=90+4+21=115$ dan besar koefisien utama 7. Pilih $t=18$, karena $7(18)=126>115$. Maka suku utama mempunyai besar lebih besar daripada jumlah besar suku lainnya, sehingga polinomial bukan nol.

**10.** Andaikan $P(x)=\lvert x-6\rvert$ adalah polinomial. Untuk seluruh $x>6$, $P(x)-(x-6)=0$. Jika selisih bukan polinomial nol, pilih $t>\max(6,1+S/\lvert b_m\rvert)$ menggunakan lema. Ini memberi kontradiksi.

Jadi selisih harus identik nol. Di $x=5$, hal itu memaksa $P(5)=-1$, tetapi nilai mutlaknya 1. Maka polinomial tersebut tidak ada.

### B. Operasi dan derajat

**11.** Jumlahnya

```math
P+Q=-2x^2+1.
```

Derajat 2 karena suku derajat empat saling membatalkan.

**12.** Selisih $4x^4+8x^2-13$. Jadi derajat 4, koefisien utama 4.

**13.** Derajat $6+4=10$ dan koefisien utama $5(-3)=-15$.

**14.** Derajat $3(4)=12$. Koefisien utama $4^4=256$.

**15.** Hukum derajat produk memberi $3+\deg Q=11$. Jadi $\deg Q=8$.

**16.** Derajat kedua komposisi 6. Koefisien utama $P\circ Q=2(-4)^3=-128$, sedangkan koefisien utama $Q\circ P=-4(2)^2=-16$. Komposisi umumnya tidak komutatif.

**17.** Contoh $P=x^4+3x$ dan $Q=-x^4+2$. Jumlahnya $3x+2$, tepat berderajat 1.

**18.** Pilih $P(x)=x-5$ dan $Q(x)=5$. Maka $P(Q(x))=0$ untuk seluruh $x$.

### C. Bentuk puncak, sketsa, dan sifat grafik

**19.** Lengkapi kuadrat.

```math
2x^2+16x+13=2(x+4)^2-19.
```

Puncaknya $(-4,-19)$, sumbu $x=-4$, membuka ke atas, jangkauan $[-19,\infty)$.

**20.**

```math
-3x^2+18x-11=-3(x-3)^2+16.
```

Puncaknya $(3,16)$, sumbu $x=3$, membuka ke bawah, jangkauan $(-\infty,16]$.

**21.**

```math
\frac12x^2-5x+8=\frac12(x-5)^2-\frac92.
```

Puncak $(5,-9/2)$, sumbu $x=5$, arah buka ke atas, jangkauan $[-9/2,\infty)$.

**22.** Kembangkan kuadrat lebih dahulu:

```math
-4\left(x^2-3x+\frac94\right)+7=-4x^2+12x-2.
```

**23.** Kelima pasangan berturut-turut ialah $(-6,0),(-4,-3),(-2,-4),(0,-3),(2,0)$. Puncaknya $(-2,-4)$, jangkauan $[-4,\infty)$. Grafik membuka ke atas dan lebih lebar dari $x^2$ pada skala koordinat sama.

**24.** Masukkan titik:

```math
-3=a(3-5)^2+9.
```

Maka $4a=-12$ dan $a=-3$.

**25.** Titik simetris adalah $(2,1)$, karena berjarak dua satuan dari sumbu di kedua sisi. Dari bentuk $a(x-4)^2-7$ dan nilai 1 ketika $x=6$, diperoleh $4a=8$. Maka $f(x)=2(x-4)^2-7$.

**26.** Untuk $2x^2=8$, titik memiliki absis $-2$ dan 2, sehingga lebarnya 4. Untuk $\tfrac12x^2=8$, absis $-4$ dan 4, lebar 8. Grafik kedua dua kali lebih lebar pada tinggi itu.

**27.** Puncak memiliki absis $-1$. Pada $(-\infty,-1]$, jarak ke $-1$ berkurang ketika $x$ meningkat, kuadrat berkurang, lalu perkalian $-2$ membalik arah. Maka fungsi naik ketat pada interval tersebut. Dengan alasan kebalikan, fungsi turun ketat pada $[-1,\infty)$.

**28.**

```math
4(x-1)^2=16.
```

Maka $(x-1)^2=4$, sehingga $x-1=\pm2$. Jawabannya $x=-1$ atau $x=3$.

### D. Akar dan tanda

**29.** Diskriminan $100-36=64$. Bentuk faktor:

```math
3x^2-10x+3=(3x-1)(x-3).
```

Akar $1/3,3$. Koefisien utama positif, maka $f\le0$ pada $[1/3,3]$.

**30.** Diskriminan $25+24=49$. Bentuk faktor

```math
-2x^2+5x+3=-(2x+1)(x-3).
```

Akar terurut $-1/2,3$. Tanda positif hanya di antaranya, jadi $(-1/2,3)$.

**31.** Diskriminan $144-144=0$. Bentuk $(3x+2)^2$, akar $-2/3$. Nilainya taknegatif pada seluruh real, maka solusi $\mathbb R$.

**32.** Diskriminan $16-16=0$. Bentuk $-(2x+1)^2$, akar $-1/2$. Solusi pertidaksamaan ketat $\mathbb R\setminus\{-1/2\}$.

**33.** Diskriminan $16-56=-40<0$. Tidak ada akar real. Bentuk $2(x-1)^2+5$ menunjukkan fungsi positif pada seluruh real.

**34.** Diskriminan $4-24=-20<0$. Tidak ada akar real. Bentuk $-(x-1)^2-5$ menunjukkan fungsi negatif pada seluruh real.

**35.** Diskriminan $4+60=64$. Akar $(-2+8)/6=1$ dan $(-2-8)/6=-5/3$.

```math
3x^2+2x-5=3(x-1)\left(x+\frac53\right).
```

Bentuk ini sama dengan $(x-1)(3x+5)$.

**36.** Diskriminan $4-4d=4(1-d)$. Dua akar berbeda apabila $d<1$, satu akar apabila $d=1$, dan tidak ada akar real apabila $d>1$.

### E. Pemodelan

**37.** Jumlah kedua panjang sisi 18. Dengan $0<x<18$,

```math
A(x)=x(18-x)=81-(x-9)^2.
```

Maksimum 81 meter persegi saat kedua sisi 9 meter.

**38.** Bentuk puncak $h(t)=-4(t-1)^2+16$. Maksimum 16 meter saat $t=1$. Untuk mencari waktu menyentuh tanah:

```math
-4(t-3)(t+1)=0.
```

Akar yang sah ialah 3 detik, sehingga domain fisik $[0,3]$.

**39.** Puncak kontinu di $n=7{,}4$. Bilangan bulat terdekat ialah 7 (jarak $0{,}4$), kemudian 8 (jarak $0{,}6$). Pada 7:

```math
C(7)=3(0{,}4)^2+20=20{,}48.
```

Pada 8 biayanya $21{,}08$. Biaya minimum model adalah 20,48 ribu rupiah pada 7 benda.

**40.** Domain hanya $[0,8]$, tidak memuat puncak $p=10$. Fungsi naik sepanjang domain, sehingga maksimum $R(8)=96$. Target 91 menuntut $(p-10)^2=9$ sehingga $p=7$ atau $13$. Hanya 7 berada dalam domain.

## 9. Evaluasi penguasaan

Kerjakan tanpa melihat pembahasan. Perlihatkan alasan, terutama ketika menolak solusi dari domain model. Sketsa tidak dinilai berdasarkan kerapian artistik, melainkan berdasarkan kebenaran titik dan sifat grafik.

1. Diketahui $T(x)=6x^4-(2x^2)^2-9x+5$. Tentukan bentuk umum, derajat, dan koefisien utamanya.
2. Andaikan $P(x)=x^2$ untuk semua $x\ge0$ dan $P(x)=-x^2$ untuk $x<0$. Buktikan bahwa $P$ tidak merupakan polinomial pada seluruh real dengan metode §1.4.
3. Tentukan derajat dan koefisien utama dari $(-2x^5+x)(3x^4-7)^2$.
4. Ubah $-5x^2-10x+4$ ke bentuk puncak. Tulis nilai maksimum dan titik pencapaiannya, jangkauan, serta interval naik dan turun.
5. Carilah persamaan parabola dengan puncak $(2,6)$ yang melalui $(5,-12)$. Berapa ordinat pada $x=-1$?
6. Sketsakan $f(x)=\tfrac12(x+4)^2-8$. Tulis akar, titik potong sumbu $y$, puncak dan tanda pada setiap interval.
7. Selesaikan $-3x^2+4x+4\ge0$ menggunakan diskriminan dan tanda faktor.
8. Tentukan semua nilai parameter $m$ sehingga $f(x)=4x^2+mx+9$ positif untuk seluruh real.
9. Tali sepanjang 24 meter dipakai mengelilingi persegi panjang. Salah satu sisi harus paling panjang 4 meter dan paling pendek 1 meter. Cari dimensi yang memaksimalkan luas serta nilai maksimum di domain ini.
10. Fungsi laba $L(n)=-2(n-4{,}5)^2+38$ dinyatakan dalam satuan tertentu dan hanya berlaku bagi jumlah barang $n\in\{0,1,\ldots,8\}$. Cari semua jumlah barang yang memaksimalkan laba. Apakah laba 38 mungkin?

## 10. Solusi evaluasi dan diagnosis

**1.** $(2x^2)^2=4x^4$. Jadi

```math
T(x)=2x^4-9x+5.
```

Derajat 4 dan koefisien utama 2. Jika jawabannya 8, pangkat pada ekspresi awal sudah diterapkan keliru.

**2.** Andaikan $Q=P-x^2$ polinomial. Ia bernilai nol pada setiap $x\ge0$. Lema §1.4 menjamin bahwa jika ada koefisien bukan nol, ada $t>0$ dengan $Q(t)\ne0$, kontradiksi. Jadi $P=x^2$ di seluruh real. Akan tetapi $P(-1)$ berdasarkan definisi adalah $-1$, bukan 1.

**3.** Derajat $5+2(4)=13$. Koefisien utama $(-2)(3^2)=-18$.

**4.**

```math
f(x)=-5(x+1)^2+9.
```

Maksimum 9 dicapai di $x=-1$. Jangkauan $(-\infty,9]$. Fungsi naik ketat pada $(-\infty,-1]$ dan turun ketat pada $[-1,\infty)$.

**5.** Bentuk puncak $f(x)=a(x-2)^2+6$. Evaluasi di 5 memberikan $-12=9a+6$. Jadi $a=-2$. Persamaan $f(x)=-2(x-2)^2+6$. Karena $-1$ simetris dengan 5 terhadap $x=2$, ordinatnya $-12$.

**6.** Puncak $(-4,-8)$; akar diperoleh dari $(x+4)^2=16$, yaitu $-8$ dan 0. Titik potong sumbu $y$ adalah $(0,0)$, dan absisnya juga merupakan akar. Fungsi membuka ke atas dan positif pada $(-\infty,-8)\cup(0,\infty)$; negatif pada $(-8,0)$; nol di batas.

**7.** Diskriminan $16+48=64$. Kedua akar terurut $-2/3$ dan 2. Bentuk faktor

```math
-3x^2+4x+4=-(3x+2)(x-2).
```

Maka solusi $[-2/3,2]$. Kedua ujung disertakan karena pertidaksamaan tak ketat.

**8.** Karena $a=4>0$, syarat positif di seluruh real adalah diskriminan negatif:

```math
m^2-144<0.
```

Jadi $-12<m<12$. Pada $m=\pm12$ terdapat akar tunggal, sehingga tidak positif secara ketat di semua titik.

**9.** Jika sisi yang dibatasi $x$, sisi lainnya $12-x$. Luas

```math
A(x)=36-(x-6)^2,\qquad 1\le x\le4.
```

Puncak kontinu berada di 6, di luar domain. Fungsi naik di interval tersebut; maksimum di $x=4$. Dimensi $4$ dan $8$ meter, luas 32 meter persegi.

**10.** Bilangan bulat terdekat dengan $4{,}5$ ialah 4 dan 5. Keduanya memberikan $38-2(0{,}5)^2=37{,}5$. Tidak ada jumlah barang sah yang menghasilkan 38 karena itu memerlukan $n=4{,}5$.

### Gerbang kesiapan

Sebelum menuju pembagian polinomial dan teorema faktor, pastikan Anda dapat:

- Menjelaskan mengapa polinomial nol tidak berderajat nol menurut konvensi bab ini.
- Membuktikan dengan satu ketaksamaan bahwa koefisien polinomial unik.
- Menentukan derajat produk tanpa ekspansi penuh dan menjelaskan kapan penjumlahan membatalkan suku utama.
- Mengubah bentuk umum kuadrat menjadi bentuk puncak serta membaca jangkauan fungsi dan arah monotonisitasnya.
- Menyelesaikan ketiga kasus diskriminan dan memeriksa tanda secara eksak.
- Membedakan akar matematis, nilai ekstrem pada domain penuh, serta solusi yang benar-benar sah dalam sebuah model.

Jika kesulitan ada pada langkah melengkapi kuadrat, ulangi §3.2 dahulu. Apabila masalahnya adalah tanda fungsi, buat garis bilangan dan tanda setiap faktor seperti pada §4.3. Pembagian polinomial berikutnya memakai konsep derajat yang sekarang sudah memiliki pembenaran.
