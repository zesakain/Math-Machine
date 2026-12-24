# Bab PC 6.1 A — Eksponensial dan logaritma: memperluas pangkat, membentuk invers

> **Pertanyaan utama:** bagaimana pangkat yang semula dihitung dengan perkalian berulang dapat diberi arti untuk setiap bilangan real, dan bagaimana kita membalik operasi tersebut?

Kita telah mengenal $2^3=8$, $2^{-3}=1/8$, dan $2^{1/2}=\sqrt2$. Tetapi tidak ada operasi perkalian "sebanyak $\sqrt2$ kali" yang bisa kita lakukan secara harfiah. Apakah $2^{\sqrt2}$ memiliki arti yang tepat?

Bab ini membangun alasan matematis untuk perluasan tersebut. Sesudahnya kita akan memperoleh fungsi eksponensial dan inversnya, yakni logaritma. Kita juga belajar menyelesaikan persamaan dengan tetap memeriksa domain asli.

## 1. Pangkat real dan syarat pada basis

### 1.1 Dari perkalian berulang menuju pangkat rasional

Dalam $a^x$, $a$ disebut basis atau bilangan pokok (*base*, dari Yunani *basis*, tempat berpijak), sedangkan $x$ disebut eksponen. Kata *exponent* berkaitan dengan Latin *exponere*, memperlihatkan atau meletakkan di depan. Eksponen menentukan pangkat.

Untuk bilangan bulat positif $n$, makna $a^n$ adalah produk $n$ faktor $a$.

```math
a^n=\underbrace{a\cdot a\cdots a}_{n\text{ faktor}}.
```

Untuk $a\ne0$, tetapkan $a^0=1$ dan $a^{-n}=1/a^n$. Pilihan ini mempertahankan identitas $a^r a^s=a^{r+s}$ ketika eksponen nol atau negatif.

Untuk $a>0$, bilangan bulat $m$, dan bilangan bulat positif $n$, kita definisikan

```math
a^{m/n}=\left(\sqrt[n]{a}\right)^m.
```

Akar pangkat $n$ di sini adalah akar real **positif**. Karena itu hasilnya positif meskipun $m$ negatif.

Contoh:

```math
8^{-2/3}=\frac1{(\sqrt[3]8)^2}=\frac14.
```

Mengapa representasi pecahan tidak menimbulkan ambiguitas? Jika $m/n=p/q$, maka $mq=np$. Pangkat $nq$ dari kedua kandidat positif $a^{m/n}$ dan $a^{p/q}$ sama, yakni $a^{mq}=a^{np}$. Akar positif dari suatu bilangan positif unik, sehingga kedua kandidat sama.

Dengan alasan serupa, hukum pangkat yang dikembangkan dalam Basic Math berlaku untuk eksponen rasional dan basis positif.

Jika $a>1$ dan $r>0$ rasional, tulis $r=m/n$ dengan $m,n>0$. Karena akar pangkat $n$ dari $a$ lebih besar dari 1, kita memperoleh $a^r>1$. Jika $s>r$, maka $a^s=a^r a^{s-r}>a^r$. Jadi pangkat rasional meningkat ketat ketika basis lebih besar dari 1.

### 1.2 Mengapa pangkat irasional perlu dibangun?

Pilih $a=3$ dan eksponen $x=\sqrt2$. Kita bisa mengurung eksponen dengan rasional:

```math
1<1{,}4<1{,}41<1{,}414<\sqrt2
<1{,}415<1{,}42<1{,}5<2.
```

Karena $3^r$ meningkat pada eksponen rasional, kita memperoleh interval kandidat seperti $[3^{1{,}414},3^{1{,}415}]$.

Namun tabel desimal tidak membuktikan bahwa ada tepat satu nilai di balik seluruh interval yang lebih rapat. Kita perlu sifat bilangan real yang memastikan adanya nilai tersebut.

Kita akan memakai sifat **kelengkapan real**: setiap himpunan real tak kosong yang mempunyai batas atas memiliki supremum (batas atas terkecil). Kata supremum berasal dari Latin *supremus*, paling atas.

Sifat kelengkapan bukan akibat definisi polinomial atau sekadar hukum aljabar. Ia merupakan sifat dasar sistem bilangan real, yang dapat dipelajari dengan pembuktian fondasional pada teori bilangan real. Di bab ini kita menggunakannya sebagai dasar konstruksi. Kontinuitas fungsi eksponensial tidak diasumsikan terlebih dahulu.

### 1.3 Akar kecil mempersempit jarak

Untuk $a>1$ dan bilangan bulat positif $n$, tulis $a^{1/n}=1+c_n$ dengan $c_n>0$. Ketaksamaan Bernoulli, yang dapat dibuktikan dengan induksi, menyatakan

```math
(1+c)^n\ge1+nc,\qquad c\ge0.
```

Dari $(1+c_n)^n=a$ diperoleh

```math
0<c_n\le\frac{a-1}{n}.
```

Jadi

```math
1<a^{1/n}\le1+\frac{a-1}{n}.
```

Artinya faktor perkalian untuk perubahan eksponen sebesar $1/n$ semakin mendekati 1. Untuk setiap $\varepsilon>0$, pilih bilangan bulat $n>(a-1)/\varepsilon$ agar $a^{1/n}-1<\varepsilon$.

Kita tidak memerlukan turunan atau limit eksponensial formal untuk estimasi ini.

### 1.4 Definisi melalui supremum untuk $a>1$

Untuk setiap $x$ real, tetapkan

```math
E_a(x)=\sup\{a^r:r\in\mathbb Q,\ r\le x\}.
```

Himpunan tersebut tak kosong karena ada bilangan bulat $m\le x$. Ia dibatasi atas oleh $a^M$ untuk sembarang bilangan bulat $M>x$, karena semua eksponen $r\le x<M$.

Jadi supremumnya ada dan positif.

Untuk $x$ rasional, elemen $a^x$ termasuk himpunan dan merupakan elemen terbesar. Karena itu definisi baru sama dengan pangkat rasional lama.

Untuk $x$ umum, ambil $r_n=\lfloor nx\rfloor/n$. Kita memiliki

```math
r_n\le x<r_n+\frac1n.
```

Karena pangkat rasional meningkat, $a^{r_n}$ merupakan batas bawah bagi $E_a(x)$, dan $a^{r_n+1/n}$ merupakan batas atas:

```math
a^{r_n}\le E_a(x)\le a^{r_n+1/n}.
```

Lebar interval tersebut ialah

```math
a^{r_n}\big(a^{1/n}-1\big)
\le a^M\frac{a-1}{n},
```

dengan bilangan bulat tetap $M>x$. Lebarnya dapat dibuat sekecil apa pun. Maka hanya satu nilai yang mungkin memenuhi seluruh batas yang semakin rapat.

Itulah alasan estimasi dengan eksponen desimal bukan sekadar tebakan. Kita telah menentukan satu bilangan positif untuk setiap eksponen real, konsisten dengan pangkat yang sudah dikenal. Kita selanjutnya menulis $a^x=E_a(x)$.

### 1.5 Basis antara nol dan satu serta basis satu

Jika $0<a<1$, maka $1/a>1$. Kita definisikan

```math
a^x=(1/a)^{-x}.
```

Pada eksponen rasional definisi ini sama dengan hukum pangkat lama. Karena $-x$ menurun ketika $x$ meningkat, kita memperoleh fungsi menurun ketat setelah ketatnya fungsi basis $1/a$ dibuktikan.

Jika $a=1$, tetapkan $1^x=1$ untuk semua real. Ini fungsi konstan, bukan bijeksi menuju semua bilangan positif.

Basis $a>0$ diperlukan untuk fungsi eksponensial real dengan domain seluruh real dan keluaran positif. Untuk $a=0$, pangkat positif tertentu dapat dimaknai, tetapi $0^{-1}$ tidak terdefinisi. Untuk $a<0$, pangkat bulat masih bermakna dan pangkat rasional tertentu (penyebut ganjil dalam bentuk paling sederhana) masih memiliki nilai real. Contoh $(-8)^{1/3}=-2$.

Akan tetapi $(-8)^{1/2}$ tidak memiliki nilai real. Kita tidak dapat memperpanjang basis negatif ke fungsi bernilai real pada seluruh eksponen sambil mempertahankan hukum yang diinginkan. Bahkan $a=(a^{1/2})^2$ akan menuntut $a\ge0$. Bilangan kompleks memiliki teori tersendiri dan tidak menghapus pembatasan real ini.

## 2. Hukum pangkat real, monotonisitas dan jangkauan

### 2.1 Hukum penjumlahan eksponen

Kita ingin membuktikan bahwa identitas yang dikenal untuk pangkat rasional,

```math
a^{x+y}=a^xa^y,
```

tetap berlaku untuk setiap eksponen real.

Untuk $a>1$, pilih rasional $r_n=\lfloor nx\rfloor/n$ dan $s_n=\lfloor ny\rfloor/n$. Maka

```math
r_n+s_n\le x+y<r_n+s_n+\frac2n.
```

Dari definisi, $a^{x+y}$ terkurung di antara $a^{r_n+s_n}$ dan $a^{r_n+s_n+2/n}$.

Secara terpisah kita juga memiliki

```math
a^{r_n}\le a^x\le a^{r_n+1/n},
\qquad a^{s_n}\le a^y\le a^{s_n+1/n}.
```

Semua besaran positif, sehingga boleh mengalikan batas bawah dan batas atas. Dengan hukum pangkat rasional, produk $a^xa^y$ terkurung dalam interval yang sama dengan $a^{x+y}$.

Lebar intervalnya dapat dibuat sekecil apa pun: faktor tambahan $a^{2/n}=(a^{1/n})^2$ mendekati 1 berdasarkan estimasi §1.3, sedangkan $a^{r_n+s_n}$ dibatasi di atas oleh konstanta tetap. Oleh sebab itu kedua real yang selalu berada dalam interval tersebut harus sama.

Untuk basis $0<a<1$, gunakan definisi melalui $1/a$:

```math
a^{x+y}=(1/a)^{-x-y}
=(1/a)^{-x}(1/a)^{-y}
=a^xa^y.
```

Untuk $a=1$ hukum ini langsung berlaku.

Karena $a^0=1$, kita memperoleh hukum kebalikan

```math
a^{-x}=\frac1{a^x}.
```

### 2.2 Ketatnya fungsi eksponensial

Ambil $a>1$ dan $x>0$ real. Ada rasional $q$ dengan $0<q<x$ karena rasional rapat pada garis real. Definisi supremum memberi $a^x\ge a^q>1$.

Jika $x<y$, maka $y-x>0$. Dengan hukum penjumlahan,

```math
a^y=a^x a^{y-x}>a^x.
```

Ini membuktikan bahwa $x\mapsto a^x$ naik ketat.

Sebaliknya, jika $0<a<1$, tulis $a^x=(1/a)^{-x}$. Fungsi $x\mapsto -x$ menurun, sedangkan fungsi basis $1/a$ naik ketat. Maka komposisinya menurun ketat.

Jadi $a^x$ injektif jika $a>0$ dan $a\ne1$: dua masukan berbeda tidak mungkin menghasilkan keluaran sama. Untuk basis 1, semua keluaran sama.

### 2.3 Pangkat dari pangkat dan pangkat produk

Hukum kedua ialah

```math
(a^x)^y=a^{xy}.
```

Untuk $y=m/n$ rasional, $n>0$, gunakan hukum penjumlahan eksponen real berulang kali:

```math
(a^{x/n})^n=a^x.
```

Kedua basis positif, maka $a^{x/n}$ adalah akar positif pangkat $n$ dari $a^x$. Menaikkannya ke pangkat bulat $m$ (termasuk negatif) menghasilkan hukum tersebut untuk $y$ rasional.

Untuk $y$ real, ambil rasional $r_n\le y<r_n+1/n$ dari pendekatan sebelumnya. Fungsi $t\mapsto(a^x)^t$ monoton atau konstan. Fungsi $t\mapsto a^{xt}$ memiliki arah monoton yang sama: jika $a^x>1$, ia naik; jika $a^x<1$, ia turun; jika $a^x=1$, ia konstan.

Nilai kedua fungsi di batas rasional itu sama karena hukum untuk $t$ rasional telah dibuktikan. Maka nilainya di $y$ terkurung di antara dua nilai yang sama.

Lebar kurung mengecil karena faktor perubahan di sisi pertama adalah $(a^x)^{1/n}$, yang mendekati 1; jika basis lebih kecil dari 1, gunakan kebalikan. Jadi kedua nilai sama.

Hukum ketiga ialah

```math
(ab)^x=a^xb^x,\qquad a,b>0.
```

Untuk $x$ rasional ini berasal dari keunikan akar positif. Untuk $x$ real, pilih batas rasional $r_n$ dan $r_n+1/n$. Ketiga fungsi basis $a,b,ab$ monoton atau konstan, sehingga nilai masing-masing terkurung oleh nilai pada batas, dengan urutan yang sesuai dengan basis.

Besar selisih antara kedua keluaran batas dari setiap fungsi dapat diperkecil tanpa batas dengan estimasi §1.3 dan aturan kebalikan. Semua keluaran batas juga tetap terbatas oleh konstanta positif yang tidak bergantung pada $n$. Karena identitas produk berlaku pada $r_n$, hasil kali kedua nilai basis $a,b$ dan nilai basis $ab$ pada $x$ berbeda paling banyak sebesar jumlah error yang dapat dibuat sekecil apa pun.

Secara eksplisit, jika $U_n=a^{r_n}$, $V_n=b^{r_n}$ dan $U=a^x,V=b^x$, maka

```math
UV-U_nV_n=(U-U_n)V+U_n(V-V_n).
```

Kedua selisih terhadap nilai rasional dapat dibuat kecil, sementara $V$ dan $U_n$ terbatas. Sisi $(ab)^x$ juga semakin dekat kepada $(ab)^{r_n}=U_nV_n$. Jadi kesamaan berlaku.

Akibat langsung, untuk $b>0$:

```math
\left(\frac ab\right)^x=\frac{a^x}{b^x}.
```

### 2.4 Ringkasan hukum dan syarat

| Identitas | Syarat bab ini |
| --- | --- |
| $a^{x+y}=a^xa^y$ | $a>0$, $x,y$ real |
| $a^{x-y}=a^x/a^y$ | $a>0$, $x,y$ real |
| $(a^x)^y=a^{xy}$ | $a>0$, $x,y$ real |
| $(ab)^x=a^xb^x$ | $a,b>0$, $x$ real |
| $(a/b)^x=a^x/b^x$ | $a,b>0$, $x$ real |

Tidak ada hukum umum untuk $(a+b)^x=a^x+b^x$. Ambil $a=b=1,x=2$: ruas kiri 4, ruas kanan 2.

Tidak ada pula hukum $a^x+a^y=a^{x+y}$. Ambil $a=3,x=y=1$: ruas kiri 6 dan ruas kanan 9.

### 2.5 Keluaran kecil, besar, dan ketiadaan lompatan

Untuk $a>1$, tulis $a=1+c$ dengan $c>0$. Bernoulli memberikan $a^n\ge1+nc$ pada $n$ bulat positif. Nilai ini dapat melebihi sembarang ambang positif $B$ dengan memilih $n$ cukup besar.

Karena fungsi naik, untuk semua $x\ge n$, $a^x\ge a^n>B$. Di arah sebaliknya,

```math
a^{-n}=\frac1{a^n}\le\frac1{1+nc}.
```

Bilangan di ruas kanan bisa diperkecil sampai di bawah sembarang toleransi positif. Jika $x\le-n$, maka $a^x\le a^{-n}$.

Maka grafik mempunyai perilaku ujung membesar ke kanan dan mendekati garis horizontal $y=0$ di kiri. Untuk $0<a<1$ arah tersebut terbalik. Kita tidak menggunakan "tak hingga" sebagai bilangan eksponen; maksudnya adalah pengendalian terhadap ambang.

Selain itu, untuk $|h|<1/n$ dan $a>1$,

```math
a^{-1/n}\le a^h\le a^{1/n}.
```

Kedua batas mendekati 1 ketika $n$ membesar. Dengan $a^{x+h}=a^x a^h$, selisih dapat dikendalikan:

```math
|a^{x+h}-a^x|=a^x|a^h-1|.
```

Untuk setiap toleransi positif, kita dapat memilih $n$ sehingga selisih lebih kecil dari toleransi pada setiap $|h|<1/n$. Ini pembenaran langsung bagi ketiadaan lompatan lokal. Basis antara 0 dan 1 mengikuti dari definisi kebalikannya, dan basis 1 konstan.

Definisi lengkap kontinuitas, kelas fungsi kontinu, dan aturan limit umum akan dipelajari dalam Calculus I. Kita belum memakai teorema-teorema kalkulus tersebut sebagai alasan untuk mengesahkan konstruksi pangkat real.

### 2.6 Mengapa semua bilangan positif tercapai?

Kita tahu setiap $a^x$ positif. Tetapi untuk mengatakan jangkauan fungsi tepat $(0,\infty)$, kita harus membuktikan juga arah sebaliknya.

Untuk $a>1$ dan target $Y>0$, bentuk himpunan

```math
S=\{x\in\mathbb R:a^x\le Y\}.
```

Himpunan tidak kosong karena pangkat negatif besar menghasilkan nilai kecil. Himpunan dibatasi atas karena pangkat positif besar melampaui $Y$. Maka terdapat $c=\sup S$.

Andaikan $a^c<Y$. Karena kita dapat memilih $n$ besar dengan $a^{1/n}$ sangat dekat dengan 1, ada $n$ sehingga

```math
a^{c+1/n}=a^c a^{1/n}<Y.
```

Berarti $c+1/n\in S$, bertentangan dengan $c$ sebagai batas atas.

Andaikan sebaliknya $a^c>Y$. Pilih $n$ besar sehingga $a^{c-1/n}=a^c/a^{1/n}>Y$. Karena fungsi naik, seluruh anggota $S$ harus kurang dari $c-1/n$. Maka $c-1/n$ merupakan batas atas yang lebih kecil daripada $c$, juga bertentangan.

Jadi satu-satunya kemungkinan ialah $a^c=Y$.

Ketatnya fungsi memastikan bahwa $c$ unik. Untuk $0<a<1$, basis $1/a$ sudah terbukti mencapai seluruh positif; mengganti eksponen dengan negatifnya tidak mengubah jangkauan.

Dengan demikian, untuk $a>0,a\ne1$,

```math
E_a:\mathbb R\longrightarrow(0,\infty)
```

merupakan bijeksi, yaitu fungsi yang injektif dan surjektif. Inilah fakta yang diperlukan untuk mendefinisikan invers logaritma.

## 3. Grafik eksponensial dan transformasinya

### 3.1 Membaca grafik dasar

Eksponensial (*exponential*) berarti bahwa masukan berada pada eksponen dari basis tetap. Ini berbeda dari fungsi pangkat seperti $x^3$, tempat masukan menjadi basis.

Sebagai contoh, tabel nilai untuk basis 4:

| $x$ | $4^x$ |
| ---: | ---: |
| $-2$ | $1/16$ |
| $-1$ | $1/4$ |
| $-1/2$ | $1/2$ |
| 0 | 1 |
| $1/2$ | 2 |
| 1 | 4 |
| 2 | 16 |

Grafik naik ketat, selalu di atas sumbu $x$, memotong sumbu $y$ di $(0,1)$, tidak mempunyai akar real, dan mendekati $y=0$ pada ujung kiri. Tabel ini hanya titik orientasi; semua sifat telah dibuktikan.

Untuk basis $1/4$, berlaku $(1/4)^x=4^{-x}$. Grafik merupakan refleksi melalui sumbu $y$ dari grafik $4^x$. Ia menurun ketat dan memiliki asimtot horizontal yang sama, sekarang didekati pada ujung kanan.

### 3.2 Membandingkan basis

Jika $1<a<b$ dan $x>0$, kita mempunyai

```math
\frac{b^x}{a^x}=\left(\frac ba\right)^x>1.
```

Maka $b^x>a^x$ di kanan 0. Di kiri 0, karena $x<0$, faktor yang sama kurang dari 1, sehingga $b^x<a^x$. Di 0 keduanya sama dengan 1.

Dalam percakapan sehari-hari kita sering berkata basis $b$ menghasilkan grafik yang "lebih curam". Sebelum teori turunan, kita dapat mengatakan secara eksak bahwa pada eksponen positif yang sama, keluaran $b^x$ lebih besar, dan bahwa perubahan satu unit eksponen mengalikan keluaran dengan faktor $b>a$. Ini bukan klaim tentang perbandingan kemiringan turunan pada setiap $x$.

Untuk basis $0<a<b<1$ dan $x>0$, $a^x<b^x$. Basis yang lebih kecil meluruh lebih cepat dalam pengertian faktor per unit yang lebih kecil.

### 3.3 Transformasi horizontal dan vertikal

Ambil

```math
F(x)=C\,a^{k(x-h)}+d,
\qquad a>0.
```

Pemetaan titik grafik dasar dapat diperoleh untuk $k\ne0$ dari $u=k(x-h)$. Maka

```math
(u,a^u)\longmapsto
\left(h+\frac uk,\ d+C a^u\right).
```

Faktor $1/k$ mengubah skala horizontal dan mencakup refleksi jika $k<0$. Faktor $C$ mengubah skala vertikal dan mencakup refleksi jika $C<0$. Bilangan $h,d$ menggeser koordinat.

Jika $C\ne0,k\ne0,a\ne1$, domain tetap $\mathbb R$. Jangkauan $(d,\infty)$ bila $C>0$, dan $(-\infty,d)$ bila $C<0$. Asimtot horizontal $y=d$, pada ujung ketika $a^{k(x-h)}$ mengecil.

Untuk arah monoton, mulai dengan basis:

- Basis $a>1$ naik; basis $0<a<1$ turun.
- $k<0$ membalik arah.
- $C<0$ membalik sekali lagi.
- Translasi tidak mengubah arah.

Jika $C=0$, fungsi konstan $d$. Jika $k=0$ atau $a=1$, fungsi konstan $C+d$. Kasus konstan ini merupakan pengecualian terhadap pembahasan asimtot dan jangkauan terbuka.

Contoh pertama:

```math
F(x)=3\cdot2^{x-4}-5.
```

Grafik naik, jangkauan $(-5,\infty)$, asimtot $y=-5$ di kiri. Nilai di $x=4$ adalah $-2$; nilai di $x=5$ adalah 1. Grafik dapat memotong sumbu $x$ karena translasi vertikal.

Contoh kedua:

```math
G(x)=-2\cdot3^{-x+1}+6.
```

Eksponen menurun ketika $x$ meningkat. Basis $3$ naik, sehingga bagian eksponensial menurun. Perkalian $-2$ membalik arah, jadi $G$ naik ketat dan jangkauannya $(-\infty,6)$. Asimtot $y=6$ didekati dari bawah pada ujung kanan.

Perhatikan juga bahwa translasi horizontal dapat diserap ke koefisien:

```math
C a^{k(x-h)}=(Ca^{-kh})a^{kx}.
```

Artinya dua parameter dapat menghasilkan keluarga fungsi yang sama. Jika kita kelak memodelkan data dan hendak menaksir parameter, kita perlu mengetahui apakah parameternya sungguh dapat diidentifikasi secara unik.

## 4. Logaritma sebagai invers

### 4.1 Definisi dan domain

Kata *logarithm* diperkenalkan pada awal abad ke-17 dan dibentuk dari unsur Yunani *logos* (rasio atau perhitungan) dan *arithmos* (bilangan). Definisi modern yang akan digunakan bukan sekadar tabel perkalian.

Tetapkan basis $a>0$, $a\ne1$. Karena fungsi eksponensial merupakan bijeksi dari $\mathbb R$ ke $(0,\infty)$, fungsi inversnya ada dan unik.

```math
\log_a:(0,\infty)\longrightarrow\mathbb R.
```

Definisi:

```math
\log_a y=x\quad\Longleftrightarrow\quad a^x=y.
```

Yang dicari oleh logaritma ialah **eksponen**, bukan akar.

Contoh $\log_4 64=3$ karena $4^3=64$. Contoh $\log_4(1/16)=-2$ karena $4^{-2}=1/16$. Contoh $\log_{1/3}9=-2$ karena $(1/3)^{-2}=9$.

Argumen logaritma harus positif. Tidak terdapat real $x$ sehingga $a^x=0$ ataupun $a^x<0$. Jadi $\log_a0$ dan $\log_a(-5)$ tidak terdefinisi sebagai logaritma real.

Basis 1 tidak boleh dipakai, karena $1^x=1$ untuk setiap $x$. Tidak ada pemulihan unik dari keluaran 1 ke eksponen. Basis nol atau negatif tidak memenuhi syarat fungsi eksponensial real yang dibangun di sini.

### 4.2 Identitas invers dan grafik logaritma

Dua identitas invers harus dibaca dengan domain yang tepat:

```math
\log_a(a^x)=x,\qquad x\in\mathbb R,
```

```math
a^{\log_a y}=y,\qquad y>0.
```

Grafik $\log_a$ adalah refleksi grafik $a^x$ melalui garis $y=x$, karena pasangan $(x,a^x)$ bertukar koordinat menjadi $(a^x,x)$.

Grafik log mempunyai domain positif, jangkauan seluruh $\mathbb R$, melalui $(1,0)$, dan tidak mempunyai titik potong sumbu $y$. Garis $x=0$ adalah asimtot vertikal. Untuk $a>1$, invers dari fungsi naik ketat kembali naik ketat; untuk $0<a<1$, inversnya menurun ketat.

Jika $a>1$, $\log_a y$ negatif saat $0<y<1$, nol saat $y=1$, positif saat $y>1$. Untuk basis antara 0 dan 1, tanda bukan nol terbalik. Dari perilaku eksponensial, untuk setiap $M>0$,

```math
0<y<a^{-M}\quad\Longrightarrow\quad \log_a y<-M.
```

Hal tersebut menjelaskan arah menuju $-\infty$ ketika $y\to0^+$ untuk $a>1$, tanpa menyatakan bahwa logaritma bernilai $-\infty$ pada nol. Untuk $y>a^M$, fungsi log lebih besar dari $M$. Basis di bawah 1 membalik kedua arah.

### 4.3 Hukum produk dan hasil bagi

Untuk $u,v>0$, tulis $p=\log_a u$ dan $q=\log_a v$. Maka $u=a^p,v=a^q$ dan

```math
uv=a^pa^q=a^{p+q}.
```

Dengan definisi invers,

```math
\log_a(uv)=\log_a u+\log_a v.
```

Untuk hasil bagi:

```math
\frac uv=a^{p-q}.
```

Sehingga

```math
\log_a(u/v)=\log_a u-\log_a v.
```

Syarat $u>0,v>0$ wajib untuk menulis ruas kanan. Misalnya $\log_a((-2)(-3))=\log_a 6$ terdefinisi, tetapi $\log_a(-2)+\log_a(-3)$ tidak terdefinisi. Jadi persamaan hukum produk tidak boleh diterapkan tanpa syarat.

### 4.4 Hukum pangkat dan nilai dasar

Untuk $u>0,r$ real, tulis $u=a^p$. Maka $u^r=(a^p)^r=a^{pr}$, sehingga

```math
\log_a(u^r)=r\log_a u.
```

Dari $a^0=1,a^1=a$:

```math
\log_a1=0,\qquad\log_a a=1.
```

Dari hukum hasil bagi,

```math
\log_a(1/u)=-\log_a u.
```

Untuk $x\ne0$, ekspresi $\log_a(x^2)$ selalu terdefinisi, termasuk $x<0$. Bentuk yang sah pada seluruh domain ini adalah

```math
\log_a(x^2)=2\log_a|x|.
```

Menggantinya dengan $2\log_a x$ akan menghapus semua masukan negatif yang semula sah.

Tidak ada hukum umum $\log_a(u+v)=\log_a u+\log_a v$. Ambil $a=2,u=v=2$: ruas kiri $\log_2 4=2$ kebetulan sama dengan ruas kanan 2, tetapi contoh yang kebetulan benar tidak membuktikan hukum. Uji $u=v=1$: ruas kiri 1, ruas kanan 0. Maka hukum itu tidak berlaku umum.

### 4.5 Perubahan basis dan notasi $e$

Basis dapat diganti dengan basis $b>0,b\ne1$. Untuk $y>0$, tulis $x=\log_a y$, sehingga $a^x=y$. Ambil $\log_b$ pada kedua ruas dan gunakan hukum pangkat:

```math
\log_b y=x\log_b a.
```

Karena $a\ne1$, maka $\log_b a\ne0$. Jadi

```math
\log_a y=\frac{\log_b y}{\log_b a}.
```

Ini alasan pembuktian rumus perubahan basis, bukan formula hafalan yang terpisah.

Dua akibat yang berguna:

```math
\log_a b=\frac1{\log_b a},
\qquad
\log_{1/a}y=-\log_a y.
```

Dalam buku modern, $\ln x$ menunjukkan logaritma dengan basis tetap $e$, suatu bilangan real positif yang kira-kira $2{,}71828$. $\log_{10}x$ disebut logaritma desimal. Notasi $\log x$ tanpa subskrip bergantung pada konvensi penulis atau perangkat lunak, sehingga kita menyatakan basis bila tidak jelas.

Pada R1 hlm. 341, simbol $e$ mula-mula dipakai sebagai sembarang basis tetap lebih besar dari 1 untuk berlatih hukum logaritma; sumber itu belum membangun konstanta natural khusus. Pada Math-Machine, ketika menulis $e$ dan $\ln$ kita mengikuti konvensi modern. Definisi khusus $e$ serta alasan perannya dalam kalkulus dibahas pada kelanjutan PC 6 dan Calculus I, bukan dianggap telah dibuktikan di sini.

Jika diberikan $\log_b2=L$ untuk suatu basis $b$, kita langsung dapat menghitung $\log_b8=3L$ dan $\log_b \sqrt2=L/2$. Tidak perlu mengetahui nilai basis $b$ secara desimal.

## 5. Persamaan dan pertidaksamaan eksponensial atau logaritmik

### 5.1 Basis yang sama

Untuk $a>0,a\ne1$, injektivitas memberi

```math
a^{F(x)}=a^{G(x)}
\quad\Longleftrightarrow\quad F(x)=G(x),
```

pada domain kedua fungsi eksponen.

Contoh:

```math
8^{x-1}=2^{2x+3}.
```

Ubah basis 8 menjadi $2^3$:

```math
2^{3x-3}=2^{2x+3}.
```

Maka $3x-3=2x+3$, sehingga $x=6$. Verifikasi: kedua eksponen basis 2 menjadi 15.

Kasus basis 1 harus dianalisis berbeda. $1^{F(x)}=1^{G(x)}$ berlaku setiap masukan sah, bukan hanya ketika $F(x)=G(x)$.

### 5.2 Menggunakan logaritma ketika basis tidak sama

Untuk $a>0,a\ne1$ dan $Y>0$, persamaan $a^{mx+n}=Y$ ekuivalen dengan

```math
mx+n=\log_aY.
```

Jika $m\ne0$, solusi tunggal ialah $(\log_aY-n)/m$. Jika $m=0$, ruas kiri konstan: semua masukan sah menjadi solusi bila $a^n=Y$, dan tidak ada solusi jika tidak.

Contoh $5^{2x+3}=17$:

```math
x=\frac{\log_5 17-3}{2}.
```

Jawaban eksak ini sudah lengkap. Jika memerlukan angka desimal, gunakan perubahan basis atau kalkulator, lalu nyatakan ketelitian.

Jika ruas kanan nol atau negatif, tidak ada solusi eksponensial real. Sebagai contoh, $3^{2x}=-4$ mustahil.

Untuk $2^{x+1}=7^x$:

```math
(x+1)\ln2=x\ln7.
```

Maka $x=\ln2/(\ln7-\ln2)=\ln2/\ln(7/2)$. Penyebut tidak nol karena $7/2\ne1$.

### 5.3 Substitusi pangkat dan kandidat terlarang

Selesaikan

```math
4^x-6\cdot2^x+8=0.
```

Gunakan $t=2^x>0$. Karena $4^x=(2^x)^2=t^2$, persamaan menjadi $t^2-6t+8=0$. Faktorkan:

```math
(t-2)(t-4)=0.
```

Kandidat $t=2,4$, keduanya positif. Maka $x=1,2$.

Sekarang contoh yang menunjukkan mengapa substitusi datang dengan domain:

```math
9^x+2\cdot3^x-3=0.
```

Dengan $t=3^x>0$, persamaan $t^2+2t-3=(t-1)(t+3)=0$. Kandidat $t=1,-3$. Hanya 1 berada dalam jangkauan eksponensial. Jadi $x=0$ satu-satunya solusi.

### 5.4 Persamaan logaritma dan akar semu

Selesaikan

```math
\log_2(x-1)+\log_2(x-3)=3.
```

Syarat masing-masing argumen positif:

```math
x-1>0,\qquad x-3>0,
```

maka $x>3$.

Pada domain ini, hukum produk dapat dipakai:

```math
\log_2((x-1)(x-3))=3.
```

Dengan definisi invers, $(x-1)(x-3)=8$, atau

```math
x^2-4x-5=(x-5)(x+1)=0.
```

Kandidat $5,-1$. Hanya 5 sah. Pada $x=-1$, kedua log asal tidak terdefinisi meskipun produk kedua argumen positif.

Syarat domain bukan pemeriksaan opsional. Ia merupakan bagian dari persamaan asli. Kandidat yang diperoleh dari transformasi namun tidak memenuhi persamaan asli disebut akar semu atau solusi ekstraneous (*extraneous*, Latin *extraneus*, dari luar).

Untuk persamaan

```math
\log_3(x+5)=\log_3(2x+1),
```

domain $x>-1/2$. Injektivitas log memberi $x+5=2x+1$, maka $x=4$, sah.

### 5.5 Basis variabel dan persamaan bersyarat

Jika basis sendiri merupakan fungsi masukan, syarat pada basis harus diperiksa pada setiap titik.

Contoh:

```math
\log_x 16=2.
```

Domain basis $x>0,x\ne1$. Definisi log memberikan $x^2=16$. Kandidat $4,-4$. Solusi hanya $x=4$.

Contoh:

```math
\log_{x-1}(x+5)=1.
```

Syarat $x-1>0,x-1\ne1,x+5>0$, sehingga $x>1$ dan $x\ne2$. Persamaan menjadi $x-1=x+5$, mustahil. Tidak ada solusi.

Jika persamaan memuat $a^x=B$ dan $a$ parameter, kita tidak boleh langsung memakai $\log_a B$ sebelum memenuhi $a>0,a\ne1,B>0$. Untuk $a=1$, solusi seluruh real hanya bila $B=1$; untuk $B\ne1$ tidak ada solusi. Untuk $a\le0$ ekspresi tidak mendefinisikan fungsi eksponensial real domain penuh; beberapa eksponen khusus pada basis negatif masih dapat memiliki arti, tetapi masalahnya bukan lagi jenis yang sedang dibahas.

### 5.6 Pertidaksamaan dan arah monoton

Jika $a>1$, karena fungsi naik ketat,

```math
a^u>a^v\quad\Longleftrightarrow\quad u>v.
```

Jika $0<a<1$, karena fungsi menurun ketat,

```math
a^u>a^v\quad\Longleftrightarrow\quad u<v.
```

Contoh:

```math
(1/3)^{2x-1}>(1/3)^5.
```

Arah berbalik: $2x-1<5$, sehingga $x<3$.

Untuk pertidaksamaan log, mula-mula tentukan domain. Contoh:

```math
\log_{1/2}(x-2)\ge-3.
```

Syarat $x>2$. Karena basis di bawah 1, ketaksamaan argumen terbalik:

```math
x-2\le(1/2)^{-3}=8.
```

Jadi solusi $(2,10]$. Batas 2 tidak masuk karena argumen nol.

### 5.7 Jembatan ke penggunaan model

Sebagai contoh awal, fungsi $A(t)=C\,b^{kt}$ dengan $C>0$, $b>0,b\ne1$ merepresentasikan sebuah besaran positif yang berubah menurut faktor tetap. Jika diberikan $A(t_0)=Y>0$ dengan $C$ diketahui dan $t_0\ne0$, maka

```math
k=\frac{\log_b(Y/C)}{t_0}.
```

Jika yang diminta waktu ketika besaran mencapai fraksi $r>0$ dari nilai awal, maka

```math
C b^{kt}=rC
\quad\Longrightarrow\quad
t=\frac{\log_b r}{k},\qquad k\ne0.
```

Untuk model yang valid hanya setelah waktu awal, kita perlu memeriksa $t\ge0$. Pada model jumlah benda, hasil real bisa merupakan prediksi model, bukan cacah aktual.

Pada bab berikutnya kita akan membahas cara membaca faktor per satuan waktu, waktu paruh, pertumbuhan populasi, penentuan parameter dari data, satuan eksponen, serta batas validitas asumsi. Kita tidak membuktikan hukum alam hanya dari bentuk fungsi eksponensial.

**Dasar epistemologis:** keberadaan pangkat real memakai kelengkapan $\mathbb R$; hukum pangkat dan jangkauan telah dibuktikan melalui batas rasional dan estimasi. Logaritma berasal dari invers bijeksi, bukan dari asumsi bahwa kita selalu bisa "mengambil log" suatu bilangan. Model empiris perlu pembuktian yang berbeda dari identitas simbolik.

**Kredit sumber:** R1 Serge Lang, *Basic Mathematics* (1971), §13.4 hlm. 333–338 sifat eksponensial, grafik, contoh pertumbuhan/peluruhan; §13.5 hlm. 338–343 definisi logaritma, hukum, invers, perubahan basis dan keluarga persamaan/model; §14.2 hlm. 353 komposisi invers. Lang menyatakan sifat eksponen irasional dan keberadaan keluaran positif sebagai asumsi pada bagian tersebut; konstruksi supremum dan pembuktian estimasi di sini merupakan pengayaan dari fondasi kelengkapan bilangan real. R7 Courant, Robbins dan Stewart, *What Is Mathematics?* edisi 2, VI §1 hlm. 273–289 (sumber telah diaudit tim sebelumnya): fungsi, grafik, keterbalikan. Penerapan ilmiah pada hlm. 335–338 dan 340–343 menjadi lingkup kelanjutan PC06.05–07; contoh parameter dasar di sini hanya jembatan.

Asal istilah dapat ditelusuri melalui [base](https://www.etymonline.com/word/base), [exponent](https://www.etymonline.com/word/exponent), [supreme](https://www.etymonline.com/word/supreme), [logarithm](https://www.etymonline.com/word/logarithm) dan [extraneous](https://www.etymonline.com/word/extraneous). Seluruh uraian dan latihan berikut disusun orisinal.

## 6. Latihan bertingkat

Kerjakan dengan nilai eksak kecuali jika diminta pendekatan. Untuk setiap persamaan, tuliskan syarat domain setelah membaca bentuk awal. Saat membuat grafik, catat minimal dua atau tiga titik serta alasan arah monoton dan asimtotnya.

### A. Pangkat dan konstruksi bilangan real

1. Hitung $81^{3/4}$ dan $81^{-1/4}$.
2. Hitung $(1/32)^{2/5}$ dan $(1/32)^{-3/5}$.
3. Buktikan bahwa definisi $27^{2/3}$ mempunyai nilai sama dengan $27^{4/6}$ tanpa menghitung desimal.
4. Tentukan mana yang mempunyai nilai real dalam makna pangkat yang telah didefinisikan: $(-27)^{1/3}$, $(-27)^{2/3}$, $(-27)^{1/2}$, $0^{-2}$, dan $1^{\sqrt7}$.
5. Untuk $a=5,n=200$, berikan batas atas eksplisit untuk $5^{1/200}-1$ menurut §1.3.
6. Untuk $x=\sqrt3$, berikan dua bilangan rasional berpenyebut 100 yang mengurung $x$. Gunakan keduanya untuk mengurung $2^{\sqrt3}$. Anda boleh membandingkan kuadrat bilangan positif.
7. Apakah $2^{1{,}7}<2^{\sqrt3}<2^{1{,}8}$? Jelaskan tanpa kalkulator.
8. Dengan konstruksi supremum, mengapa himpunan $\{4^r:r\in\mathbb Q,r\le-3{,}2\}$ mempunyai batas atas? Beri satu batas atas dan satu anggotanya.
9. Jelaskan mengapa mengetahui $a^r$ pada rasional saja belum mendefinisikan nilai pangkat irasional. Sifat bilangan real apa yang dipakai untuk membangun perluasannya?
10. Jika $a=3$, carilah syarat bilangan bulat $n$ yang menjamin $3^{1/n}-1<10^{-3}$ melalui estimasi kita.

### B. Hukum eksponensial dan grafik

11. Sederhanakan $(5^{x-2})(5^{3x+1})$.
12. Sederhanakan $(7^{x})^{2x-1}/7^{x^2}$.
13. Ubah $(2/5)^{-x}$ menjadi pangkat dengan basis lebih dari 1.
14. Jika $a,b>0$, sederhanakan $[(a/b)^{2x}](ab)^x$.
15. Bandingkan $3^{-\sqrt5}$ dan $7^{-\sqrt5}$, lalu bandingkan $3^{\sqrt5}$ dan $7^{\sqrt5}$.
16. Sketsakan $6^x$, gunakan tabel untuk $x=-2,-1,0,1,2$, serta tentukan jangkauan dan asimtot.
17. Sketsakan $(1/5)^x$ dengan informasi yang sama.
18. Tentukan domain, jangkauan, arah monoton, asimtot dan keluaran di $x=3$ untuk $F(x)=2\cdot3^{x-3}+4$.
19. Lakukan tugas yang sama untuk $G(x)=-3\cdot2^{2-x}-1$ dan titik $x=2$.
20. Tentukan arah monoton dan jangkauan $4a^{2x-1}+7$ dalam kasus $a>1$, $0<a<1$, dan $a=1$.

### C. Logaritma dasar dan transformasi

21. Hitung $\log_5 625,\log_5(1/125),\log_{1/5}125$.
22. Hitung $\log_{16}2,\log_9(1/3),\log_{1/4}8$.
23. Tentukan mana yang terdefinisi: $\log_2(-1)$, $\log_0 5$, $\log_1 9$, $\log_{-2}4$, $\log_{1/4}1$.
24. Sederhanakan $\log_3 81+\log_3(1/9)-\log_3 3$.
25. Tuliskan $\log_a(u^3/v^2)$ sebagai kombinasi log untuk $a>0,a\ne1,u,v>0$.
26. Perbaiki pernyataan "untuk seluruh $x\ne0$, $\log_2 x^4=4\log_2 x$". Berikan rumus benar pada domain tersebut.
27. Gunakan perubahan basis untuk menulis $\log_7 15$ memakai log basis 3. Apakah penyebut bukan nol?
28. Misalkan $\log_b3=0{,}7$. Hitung $\log_b27$, $\log_b\sqrt3$, dan $\log_b(1/9)$.
29. Sketsakan $\log_5 x$ (gunakan $x=1/25,1/5,1,5,25$) serta jelaskan hubungannya dengan $5^x$.
30. Sketsakan $\log_{1/3}x$ (gunakan $x=1/9,1/3,1,3,9$), termasuk tanda keluaran.
31. Tentukan domain, jangkauan, asimtot vertikal, arah monoton, serta titik potong sumbu $x$ dari $\log_2(x+3)-2$.
32. Temukan invers $F(x)=3^{x-2}+4$ dengan kodomain $(4,\infty)$.

### D. Persamaan dan pertidaksamaan

33. Selesaikan $16^{x+1}=4^{3x-1}$.
34. Selesaikan $(1/2)^{3x-2}=8^{x+1}$.
35. Selesaikan $3^{2x-4}=11$ dalam bentuk logaritma.
36. Selesaikan $7^{x-2}=2^{x+1}$ tanpa pendekatan desimal.
37. Selesaikan $25^x-7\cdot5^x+10=0$.
38. Selesaikan $16^x+3\cdot4^x-4=0$.
39. Selesaikan $\log_3(x-2)+\log_3(x-4)=2$ dengan memeriksa kandidat.
40. Selesaikan $\log_2(x+5)-\log_2(x-1)=2$.
41. Selesaikan $\log_{x+1}25=2$.
42. Selesaikan $\log_{x-2}(x+2)=0$. Mengapa solusi harus diperiksa berdasarkan basis?
43. Selesaikan $5^{2x-1}\le125$ dan $(1/5)^{2x-1}\le1/125$. Bandingkan hasil.
44. Selesaikan $\log_3(2x-1)<2$.
45. Selesaikan $\log_{1/4}(x+3)>-1$.

### E. Jembatan model dan logaritma

46. Model $A(t)=12\cdot2^{kt}$ dengan $t$ dalam satuan waktu. Jika $A(2)=3$, tentukan $k$.
47. Model $N(t)=C\,3^{-2t}$, $C>0$. Pada saat berapa model mencapai $C/9$?
48. Model $M(t)=20\cdot5^{t/4}$ hanya berlaku pada $t\ge0$. Cari waktu prediksi ketika besaran mencapai 100 dan periksa apakah target 4 mungkin dicapai.

## 7. Pembahasan latihan

### A. Pangkat dan konstruksi bilangan real

**1.** Akar pangkat empat dari 81 adalah 3. Maka $81^{3/4}=3^3=27$, sedangkan $81^{-1/4}=1/3$.

**2.** Akar positif pangkat lima dari $1/32$ adalah $1/2$. Pangkat dua menghasilkan $1/4$, pangkat negatif tiga menghasilkan 8.

**3.** Kedua pecahan $2/3$ dan $4/6$ sama. Secara konkret, jika kedua hasil dipangkatkan enam, hasil keduanya adalah $27^4$. Karena kandidatnya positif, akar positif pangkat enam unik. Jadi keduanya sama.

**4.** $(-27)^{1/3}=-3$ dan $(-27)^{2/3}=9$ jika memakai akar real ganjil dalam makna pangkat rasional yang sesuai. $(-27)^{1/2}$ tidak memiliki nilai real. $0^{-2}$ meminta pembagian dengan nol. Terakhir $1^{\sqrt7}=1$.

**5.**

```math
0<5^{1/200}-1\le\frac{4}{200}=\frac1{50}.
```

Kita memperoleh batas atas langsung, bukan nilai eksak akar.

**6.** $1{,}73^2=2{,}9929<3$, sedangkan $1{,}74^2=3{,}0276>3$. Karena keduanya positif, $1{,}73<\sqrt3<1{,}74$. Maka

```math
2^{173/100}<2^{\sqrt3}<2^{174/100}.
```

**7.** Benar. Kuadrat $1{,}7$ dan $1{,}8$ berturut-turut 2,89 dan 3,24, sehingga eksponennya berurutan seperti soal. Basis 2 menghasilkan fungsi naik ketat.

**8.** Satu anggota adalah $4^{-4}$ karena $-4\le-3{,}2$. Satu batas atas adalah $4^{-3}$ karena setiap $r\le-3{,}2<-3$.

**9.** Nilai pada rasional memberi batas kandidat tetapi belum memastikan adanya bilangan tepat di antara semua batas. Sifat kelengkapan real menjamin supremum ada. Estimasi akar kecil memastikan perluasan yang kompatibel dengan urutan rasional bersifat unik.

**10.**

```math
3^{1/n}-1\le\frac2n.
```

Jika $n>2000$, ruas kanan kurang dari $10^{-3}$. Bilangan bulat $n=2001$ cukup.

### B. Hukum eksponensial dan grafik

**11.** $5^{x-2+3x+1}=5^{4x-1}$.

**12.** Pembilang $7^{x(2x-1)}$. Setelah dikurangi eksponen penyebut diperoleh $7^{x^2-x}$.

**13.** $(2/5)^{-x}=(5/2)^x$. Basisnya $5/2>1$.

**14.** Kembangkan pangkat hasil bagi dan produk:

```math
a^{2x}b^{-2x}a^xb^x
=a^{3x}b^{-x}=\frac{a^{3x}}{b^x}.
```

**15.** Karena $\sqrt5>0$ dan $7/3>1$, $7^{\sqrt5}>3^{\sqrt5}$. Kebalikannya membalik urutan positif, maka $7^{-\sqrt5}<3^{-\sqrt5}$.

**16.** Nilai berturut-turut $1/36,1/6,1,6,36$. Domain real penuh, jangkauan $(0,\infty)$, asimtot $y=0$ di kiri, grafik naik ketat.

**17.** Nilai berturut-turut $25,5,1,1/5,1/25$. Domain real, jangkauan $(0,\infty)$, grafik menurun ketat, asimtot $y=0$ di kanan.

**18.** Domain $\mathbb R$ dan jangkauan $(4,\infty)$. Grafik naik ketat, asimtot $y=4$ di kiri. Nilai pada 3 ialah $2\cdot1+4=6$.

**19.** Domain $\mathbb R$, jangkauan $(-\infty,-1)$. Bagian $2^{2-x}$ menurun, faktor negatif membaliknya, sehingga grafik naik ketat. Asimtot $y=-1$ di kanan, nilai pada 2 ialah $-3-1=-4$.

**20.** Untuk $a>1$, fungsi naik, jangkauan $(7,\infty)$. Untuk $0<a<1$, fungsi turun, jangkauan sama. Untuk $a=1$, fungsi konstan 11, jangkauan $\{11\}$.

### C. Logaritma dasar dan transformasi

**21.** $625=5^4$, $1/125=5^{-3}$ dan $125=(1/5)^{-3}$. Jadi $4,-3,-3$.

**22.** Karena $16^{1/4}=2$, $9^{-1/2}=1/3$, dan $(1/4)^{-3/2}=8$, jawabannya $1/4,-1/2,-3/2$.

**23.** Hanya $\log_{1/4}1=0$ terdefinisi. Yang pertama berargumen negatif; tiga berikutnya memiliki basis tidak sah.

**24.** $\log_3 81=4$, $\log_3(1/9)=-2$, dan $\log_3 3=1$. Hasil $4-2-1=1$.

**25.** $3\log_a u-2\log_a v$. Syarat positif menjamin semua log yang dipakai sah.

**26.** Formula yang berlaku untuk seluruh $x\ne0$ adalah $\log_2(x^4)=4\log_2|x|$ karena $x^4=|x|^4$.

**27.**

```math
\log_7 15=\frac{\log_3 15}{\log_3 7}.
```

Penyebut tidak nol karena $7\ne1$, bahkan positif karena basis 3 lebih besar dari 1.

**28.** $\log_b27=3(0{,}7)=2{,}1$. $\log_b\sqrt3=0{,}35$. $\log_b(1/9)=-2(0{,}7)=-1{,}4$.

**29.** Ordinatnya $-2,-1,0,1,2$. Grafik naik, domain $(0,\infty)$, range real, asimtot $x=0$ dibaca dari kanan. Refleksi grafik $5^x$ melalui $y=x$ menukar semua pasangan koordinatnya.

**30.** Ordinat $2,1,0,-1,-2$. Grafik turun ketat, argumen antara 0 dan 1 memberikan keluaran positif; argumen lebih besar dari 1 memberikan keluaran negatif. Saat mendekati nol dari kanan, nilai melampaui sembarang ambang positif.

**31.** Domain $x>-3$ dan jangkauan $\mathbb R$. Fungsi naik, asimtot vertikal $x=-3$. Untuk keluaran nol, $\log_2(x+3)=2$ berarti $x+3=4$ dan $x=1$. Titik potong sumbu $x$ adalah $(1,0)$.

**32.** Jika $y=3^{x-2}+4$, maka $y-4>0$ dan $x-2=\log_3(y-4)$. Maka

```math
F^{-1}(y)=2+\log_3(y-4),\qquad y>4.
```

Mengevaluasi kedua komposisi mengembalikan $x$ atau $y$ pada domain yang sesuai.

### D. Persamaan dan pertidaksamaan

**33.** $16=4^2$. Maka $2x+2=3x-1$, sehingga $x=3$.

**34.** Gunakan basis 2: eksponen kiri $-3x+2$, kanan $3x+3$. Jadi $-6x=1$ dan $x=-1/6$.

**35.** Ambil log basis 3:

```math
2x-4=\log_3 11.
```

Maka $x=2+\tfrac12\log_3 11$.

**36.** Ambil log basis natural (basis lain juga sah):

```math
(x-2)\ln7=(x+1)\ln2.
```

Hasil

```math
x=\frac{2\ln7+\ln2}{\ln7-\ln2}.
```

Penyebut bukan nol karena 7 dan 2 berbeda.

**37.** Tetapkan $t=5^x>0$. Persamaan $t^2-7t+10=(t-2)(t-5)=0$. Kedua akar positif, sehingga $x=\log_5 2$ atau $x=1$.

**38.** Tetapkan $t=4^x>0$. Persamaan $t^2+3t-4=(t-1)(t+4)=0$. Kandidat $-4$ tidak sah. Hanya $t=1$ yang memberi $x=0$.

**39.** Syarat $x>4$. Produk argumen harus 9:

```math
(x-2)(x-4)=9
\quad\Longrightarrow\quad
x^2-6x-1=0.
```

Akar $x=3\pm\sqrt{10}$. Kandidat minus tidak memenuhi domain. Solusi $3+\sqrt{10}$.

**40.** Syarat $x>1$. Hukum hasil bagi memberi

```math
\frac{x+5}{x-1}=4.
```

Maka $x+5=4x-4$, sehingga $x=3$, yang sah.

**41.** Basis $x+1>0,x+1\ne1$, jadi $x>-1,x\ne0$. Persamaan $(x+1)^2=25$ memberi $x=4$ atau $x=-6$. Hanya 4 memenuhi domain basis.

**42.** Syarat $x-2>0$, $x-2\ne1$, dan $x+2>0$, jadi $x>2$ serta $x\ne3$. Agar log bernilai 0, argumen harus 1. Ini memaksa $x=-1$, dilarang. Tidak ada solusi.

**43.** Soal pertama $2x-1\le3$, sehingga $x\le2$. Soal kedua mempunyai basis menurun; $(1/5)^3=1/125$, maka $2x-1\ge3$ sehingga $x\ge2$. Arah berbalik.

**44.** Domain $x>1/2$. Karena basis meningkat, $2x-1<9$ sehingga $x<5$. Solusi $(1/2,5)$.

**45.** Domain $x>-3$. Basis menurun, sehingga $x+3<(1/4)^{-1}=4$, yaitu $x<1$. Solusi $(-3,1)$.

### E. Jembatan model

**46.** $12\cdot2^{2k}=3$ sehingga $2^{2k}=1/4=2^{-2}$. Maka $k=-1$ dalam satuan kebalikan satuan waktu.

**47.** Karena $C>0$, kita dapat membagi kedua ruas dengan $C$. Persamaan menjadi $3^{-2t}=3^{-2}$, maka $t=1$ satuan waktu.

**48.** $20\cdot5^{t/4}=100$ berarti $5^{t/4}=5$, sehingga $t=4$. Untuk target 4, persamaan $5^{t/4}=1/5$ menghasilkan $t=-4$, di luar domain model. Target 4 tidak tercapai pada $t\ge0$.

## 8. Evaluasi penguasaan

1. Untuk $a=10$, gunakan Bernoulli untuk menemukan bilangan bulat $n$ yang menjamin $10^{1/n}-1<0{,}001$; jelaskan mengapa estimasi ini berguna dalam mendefinisikan pangkat real.
2. Buktikan $a^y>a^x$ untuk $a>1,x<y$ menggunakan hukum pangkat dan adanya rasional positif di antara 0 dan $y-x$.
3. Sederhanakan $[(3^{2x})^{x+1}]/3^{x^2+2x}$. Tentukan apakah nilainya boleh nol.
4. Buat sketsa $H(x)=-4\cdot(1/2)^{x+3}+7$. Tentukan domain, jangkauan, arah monoton, asimtot dan nilai di $x=-3$.
5. Tentukan invers $F(x)=5^{2x-1}-3$ dan domain invers serta buktikan salah satu komposisi.
6. Hitung $\log_8(1/2)$ dan $\log_{1/9}27$. Jika $\log_b5=0{,}8$, hitung $\log_b(5^{-3/2})$.
7. Selesaikan $3^{x+1}=11^{2x-1}$ dalam bentuk logaritma.
8. Selesaikan $\log_2(x+4)+\log_2(x-2)=4$. Tuliskan seluruh kandidat dan periksa syarat.
9. Selesaikan $\log_{x-1}36=2$ dan $\log_{1/3}(x+4)\le-2$.
10. Selesaikan $36^x-5\cdot6^x-6=0$. Jelaskan mengapa setiap kandidat substitusi yang negatif tidak boleh menjadi solusi.

## 9. Solusi evaluasi dan diagnosis

**1.** Estimasi $10^{1/n}-1\le9/n$. Pilih $n=9001$ atau bilangan bulat lebih besar. Estimasi membuat lebar interval kandidat bagi $10^x$ mengecil di antara batas pangkat rasional, sehingga bersama dengan kelengkapan real membantu menjamin satu nilai yang konsisten.

**2.** Karena $y-x>0$, terdapat rasional $q$ dengan $0<q<y-x$. Definisi supremum menjamin $a^{y-x}\ge a^q>1$. Oleh hukum eksponen,

```math
a^y=a^x a^{y-x}>a^x.
```

**3.** Eksponen pembilang $2x(x+1)=2x^2+2x$. Kurangi eksponen penyebut untuk memperoleh $3^{x^2}$. Nilainya selalu positif, bahkan paling kecil 1 di $x=0$.

**4.** Domain $\mathbb R$, jangkauan $(-\infty,7)$. Basis $1/2$ menurun; faktor $-4$ membaliknya sehingga fungsi naik. Asimtot $y=7$ di kanan, nilai di $-3$ adalah 3.

**5.** Jika $y=5^{2x-1}-3$, maka $y+3=5^{2x-1}>0$. Dengan log basis 5,

```math
F^{-1}(y)=\frac{1+\log_5(y+3)}2,\qquad y>-3.
```

Untuk $y>-3$, substitusi memberi

```math
F(F^{-1}(y))
=5^{\log_5(y+3)}-3=y.
```

**6.** Karena $8^{-1/3}=1/2$ dan $(1/9)^{-3/2}=27$, jawaban kedua log adalah $-1/3,-3/2$. Log yang ketiga ialah $(-3/2)(0{,}8)=-1{,}2$.

**7.**

```math
(x+1)\ln3=(2x-1)\ln11.
```

Susun ulang sehingga

```math
x=\frac{\ln3+\ln11}{2\ln11-\ln3}.
```

Penyebut positif karena $11^2>3$.

**8.** Domain $x>2$. Produk $(x+4)(x-2)=16$ menghasilkan $x^2+2x-24=(x+6)(x-4)=0$. Kandidat $-6$ dilarang dan 4 sah.

**9.** Persamaan pertama mempunyai syarat $x>1,x\ne2$. Dari $(x-1)^2=36$ diperoleh $x=7$ atau $-5$. Hanya 7 sah. Pertidaksamaan kedua mempunyai domain $x>-4$, dan karena basis menurun,

```math
x+4\ge(1/3)^{-2}=9.
```

Maka $x\ge5$.

**10.** Dengan $t=6^x>0$, persamaan menjadi $t^2-5t-6=(t-6)(t+1)=0$. Kandidat $-1$ mustahil menjadi keluaran fungsi eksponensial. Kandidat 6 memberi $x=1$.

### Gerbang kesiapan

Anda siap melanjutkan jika mampu menjelaskan mengapa perluasan dari eksponen rasional membutuhkan kelengkapan real, membedakan basis positif di atas dan di bawah 1, serta membuktikan hukum log dengan menulis argumen sebagai pangkat.

Berlatihlah mengamati domain sejak baris pertama persamaan. Apabila jawaban Anda berbeda karena kandidat akar semu, jangan hanya mengulang manipulasi aljabar; tuliskan domain asli dan periksa mengapa satu transformasi memerlukan syarat tertentu.

Pada bagian berikutnya kita akan menggunakan fungsi yang sama untuk membaca faktor perubahan dan waktu dalam sebuah model kuantitatif.
