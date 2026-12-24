# Bab PC 11.1 A — Aksioma bilangan real, urutan, dan kelengkapan

Selama ini kita memakai aturan bilangan real ketika menghitung pecahan, membuktikan ketaksamaan, dan membandingkan fungsi. Sekarang kita akan mengambil satu langkah mundur: aturan mana yang harus dianggap sebagai titik awal, dan aturan mana yang dapat dibuktikan dari titik awal tersebut?

Tujuannya bukan menghafal daftar aksioma. Kita ingin membedakan struktur aljabar, struktur urutan, dan sifat kelengkapan. Ketiganya menjadi fondasi penting bagi limit dan kalkulus.

**Prasyarat:** aljabar dasar, himpunan, bilangan rasional/irasional, penalaran kontradiksi, bilangan asli dan induksi dasar. Kita belum membuktikan teorema kalkulus.

## 1. Aksioma, definisi, dan teorema

Aksioma adalah pernyataan dasar yang disepakati dalam suatu teori. Definisi memberikan makna pada kata atau simbol. Teorema adalah pernyataan yang diturunkan melalui penalaran dari aksioma, definisi, dan hasil yang sudah terbukti.

Misalnya kita dapat mengambil keberadaan unsur $0$ yang memenuhi $a+0=a$ sebagai aksioma. Dari aksioma itu dan hukum penjumlahan lain, kita dapat membuktikan $a\cdot0=0$. Dua pernyataan ini terlihat sama-sama sederhana, tetapi kedudukannya dalam pembuktian berbeda.

Satu sistem digunakan sebagai model dari aksioma apabila semua aksioma tersebut benar di sistem itu. Jika sebuah pernyataan kemudian gagal pada model yang memenuhi semua aksioma yang dipakai, pernyataan tersebut tidak dapat menjadi konsekuensi logis dari aksioma itu saja.

Dalam bab ini kita memakai bilangan real sebagai sistem yang sudah dikenal, kemudian merumuskan sifat dasar yang berlaku padanya. Kita tidak mulai dari teori himpunan untuk membangun seluruh bilangan real dari nol.

### Operasi biner

Operasi biner mengambil dua unsur dalam himpunan dan menghasilkan satu unsur dalam himpunan yang sama. Misalnya penjumlahan dan perkalian pada $\mathbb R$ terdefinisi bagi setiap pasangan real dan hasilnya real.

Sifat ini disebut ketertutupan. Kita berbeda dengan operasi pembagian, yang tidak terdefinisi pada semua pasangan karena penyebut nol harus dikecualikan.

### Aksioma medan: P1–P9

Kita memakai penomoran Spivak agar rujukan mudah dilacak.

| Nomor | Sifat | Bentuk |
| --- | --- | --- |
| P1 | Asosiatif penjumlahan | $(a+b)+c=a+(b+c)$ |
| P2 | Identitas aditif | $a+0=0+a=a$ |
| P3 | Invers aditif | $a+(-a)=(-a)+a=0$ |
| P4 | Komutatif penjumlahan | $a+b=b+a$ |
| P5 | Asosiatif perkalian | $(ab)c=a(bc)$ |
| P6 | Identitas perkalian | $a1=1a=a$, dengan $1\ne0$ |
| P7 | Invers perkalian | $aa^{-1}=a^{-1}a=1$ bila $a\ne0$ |
| P8 | Komutatif perkalian | $ab=ba$ |
| P9 | Distributif | $a(b+c)=ab+ac$ |

P2 dan P6 menyatakan adanya unsur yang sama untuk seluruh $a$. P3 dan P7 menyatakan adanya invers untuk unsur yang memenuhi syarat. P7 tidak berlaku pada nol.

Sebuah medan (*field*) adalah himpunan dengan operasi biner penjumlahan dan perkalian yang memenuhi ketentuan ini. Syarat $0\ne1$ mengecualikan sistem yang hanya memiliki satu unsur.

Medan belum memiliki urutan sampai kita menambahkan aksioma yang berkaitan dengan positif dan negatif. $\mathbb C$, misalnya, merupakan medan tetapi tidak dapat diberi urutan yang memenuhi aturan positif seperti pada real.

**Kredit:** R4 Michael Spivak, *Calculus*, edisi keempat 2008, Bab 1 hlm. 3–9, P1–P9 serta konsekuensi aljabar. Penjelasan aksioma/model disusun untuk membedakan asumsi dan teorema.

## 2. Pembuktian konsekuensi operasi

Kita akan menulis alasan setiap langkah pada beberapa pembuktian, meskipun dalam hitungan biasa alasannya sering tidak dituliskan.

### Keunikan identitas dan invers aditif

Andaikan sebuah bilangan $x$ memenuhi $a+x=a$ untuk suatu $a$. Tambahkan $-a$ pada kedua ruas.

```math
(-a)+(a+x)=(-a)+a.
```

Gunakan asosiativitas P1 dan invers aditif P3:

```math
((-a)+a)+x=0,
\qquad 0+x=0.
```

Dari identitas P2, $x=0$. Jadi bilangan 0 dapat dikenali melalui sifat ini.

Sebagai akibat, jika terdapat dua identitas aditif, keduanya harus sama.

Jika $u,v$ sama-sama invers aditif dari $a$, maka $u+a=0$ dan $a+v=0$.

```math
u=u+0=u+(a+v)=(u+a)+v=0+v=v.
```

Keunikan invers aditif membuat simbol $-a$ tidak ambigu. Karena $a$ juga invers aditif dari $-a$, kita memperoleh $-(-a)=a$.

### Pencoretan penjumlahan dan definisi pengurangan

Jika $a+b=a+c$, tambahkan $-a$ pada kedua ruas. Pengelompokan ulang memberi $0+b=0+c$, sehingga $b=c$.

Pencoretan penjumlahan tidak membutuhkan asumsi $a\ne0$. Elemen nol memiliki invers aditif, yaitu nol sendiri.

Kita mendefinisikan pengurangan melalui penjumlahan:

```math
a-b:=a+(-b).
```

Maka $a-b=0$ iff $a=b$. Begitu pula persamaan $a+x=b$ mempunyai satu solusi $x=b-a$.

Namun pengurangan tidak harus komutatif. Jika $a-b=b-a$, maka $a-b$ sama dengan negatifnya, sehingga $2(a-b)=0$. Pada real, $2=1+1\ne0$, jadi $a=b$. Nanti kita lihat bahwa pada medan modulo dua, $1+1=0$; simpulan tersebut tidak berlaku di setiap medan.

### Mengapa perkalian dengan nol menghasilkan nol?

Dari identitas aditif, $0+0=0$. Gunakan P9:

```math
a0=a(0+0)=a0+a0.
```

Pencoretan aditif memberi $a0=0$. Ini adalah pembuktian, bukan syarat tambahan dalam daftar.

Keunikan identitas perkalian dapat diperiksa: jika $u$ juga identitas perkalian, $u1=1$ menurut definisi $u$, sedangkan $u1=u$ menurut P6. Maka $u=1$.

Jika $u,v$ merupakan dua invers perkalian suatu $a\ne0$, asosiativitas memberi $u=u(av)=(ua)v=v$, sehingga invers juga unik.

### Pencoretan perkalian dan hasil kali nol

Jika $ab=ac$ dan $a\ne0$, kalikan kedua ruas dengan $a^{-1}$ yang dijamin P7.

```math
(a^{-1}a)b=(a^{-1}a)c,
\qquad b=c.
```

Jika $a=0$, langkah tersebut tidak sah. Persamaan awal $0b=0c$ selalu benar bahkan jika $b\ne c$.

Selanjutnya, bila $ab=0$, ada dua kemungkinan. Jika $a=0$, salah satu faktor memang nol. Jika $a\ne0$, kalikan dengan $a^{-1}$ dan gunakan aturan nol untuk mendapat $b=0$.

Jadi

```math
ab=0\quad\Longleftrightarrow\quad a=0\text{ atau }b=0.
```

Kata “atau” memungkinkan keduanya nol. Arah sebaliknya mengikuti $a0=0$.

Tanpa invers perkalian nonnol, sifat ini tidak harus berlaku. Sebagai contoh, pada bilangan bulat modulo 6, unsur 2 dan 3 berbeda dari nol, tetapi hasil kalinya 0 modulo 6. Karena itu sistem tersebut bukan medan.

### Pembagian dan nol

Untuk $b\ne0$, definisikan

```math
\frac ab=ab^{-1}.
```

Maka $bx=a$ mempunyai solusi unik $x=a/b$ jika $b\ne0$.

Jika $b=0$ dan $a\ne0$, persamaan $0x=a$ tidak punya solusi. Jika $a=b=0$, persamaan $0x=0$ punya semua unsur sebagai solusi. Dalam kedua kasus tidak ada solusi unik yang dapat mendefinisikan $a/0$ dengan aturan pembagian biasa.

Jadi “nol dibagi nol” bukan bilangan yang boleh dipilih sesuka hati sebagai hasil hitung. Ekspresi $0/0$ tidak didefinisikan. Istilah bentuk tak tentu dalam kalkulus nanti berkaitan dengan, tetapi tidak sama dengan, pembagian nol tersebut.

### Tanda negatif dan sifat distributif

Kita buktikan identitas $(-a)b=-(ab)$ menggunakan distributivitas:

```math
(-a)b+ab=((-a)+a)b=0b=0.
```

Karena invers aditif dari $ab$ unik, $(-a)b=-(ab)$.

Kemudian

```math
(-a)(-b)+(-a)b=(-a)((-b)+b)=0.
```

Maka $(-a)(-b)=-((-a)b)=-(-(ab))=ab$. Ini identitas aljabar yang berlaku di setiap medan, tanpa harus terlebih dulu memiliki urutan atau konsep bilangan positif.

Jika kita ingin menyimpulkan hasil kali dua bilangan negatif **positif**, kita memerlukan aksioma urutan juga. Hal ini akan diperjelas pada bagian 4.

**Kredit:** R4 Bab 1 hlm. 4–9, pembatalan, invers, hasil kali nol, distributivitas, dan tanda negatif. Langkah-langkah diatur ulang agar pembuktian perkalian nol muncul sebelum memakainya pada hasil kali nol.

## 3. Model alternatif modulo dua

Untuk memahami pernyataan “tidak mengikuti dari aksioma medan”, kita perlu contoh sistem selain real. Ambil himpunan $F=\{0,1\}$ dengan operasi penjumlahan dan perkalian modulo 2.

Modulus 2 berarti kita mengambil sisa pembagian bilangan bulat oleh 2. Tabel operasi:

| $+$ | 0 | 1 |
| --- | --- | --- |
| 0 | 0 | 1 |
| 1 | 1 | 0 |

| $\cdot$ | 0 | 1 |
| --- | --- | --- |
| 0 | 0 | 0 |
| 1 | 0 | 1 |

Perhatikan $1+1=0$ dalam sistem ini. Namun simbol 0 dan 1 masih menyatakan dua unsur berbeda.

Mengapa P1–P9 berlaku?

- Ketertutupan terlihat dari tabel: setiap keluaran adalah anggota $F$.
- Komutativitas terlihat dari simetri tabel pada diagonal.
- Unsur 0 dan 1 memberi identitas masing-masing.
- Invers aditif dari 0 adalah 0; invers aditif dari 1 adalah 1.
- Satu-satunya unsur nonnol adalah 1, yang merupakan invers perkaliannya sendiri.
- Asosiativitas penjumlahan dan perkalian, serta distributivitas, mengikuti dari operasi bilangan bulat: mengganti sebuah bilangan dengan bilangan yang berselisih kelipatan 2 tidak mengubah hasil operasi modulo 2.

Untuk memperjelas butir terakhir, jika $u\equiv v\pmod2$ dan $s\equiv t\pmod2$, maka $u-v$ dan $s-t$ genap. Selisih jumlah $(u+s)-(v+t)$ juga genap. Selisih hasil kali

```math
us-vt=(u-v)s+v(s-t)
```

genap. Karena itu urutan mengambil sisa dan melakukan operasi tidak mengubah hasil akhir modulo 2. Hukum yang benar dalam bilangan bulat turun ke sistem sisa ini.

Medan tersebut biasa ditulis $\mathbb F_2$.

### Konsekuensi logis dari contoh

Dalam $\mathbb R$, jika $a-b=b-a$, maka $a=b$. Kita tadi menggunakan fakta $1+1\ne0$. Tetapi di $\mathbb F_2$, ambil $a=1,b=0$. Maka $a-b=1$ dan $b-a=-1=1$. Keduanya sama, padahal $a\ne b$.

Karena model $\mathbb F_2$ memenuhi P1–P9 namun gagal pada simpulan tersebut, P1–P9 saja tidak cukup membuktikannya untuk setiap medan.

Contoh bukan sekadar permainan simbol. Ia menjelaskan mengapa suatu pembuktian memerlukan asumsi tambahan. Kita akan melihat bahwa aksioma urutan pada real menjamin $1+1\ne0$.

**Kredit:** R4 Bab 1 problem 25 hlm. 20, contoh operasi pada $\{0,1\}$ yang memenuhi P1–P9 walau $1+1=0$. Bukti penurunan operasi dari bilangan bulat dan contoh pengurangan dijelaskan di sini.

## 4. Menambahkan aksioma urutan

Tidak setiap medan dapat diurutkan seperti real. Untuk mendefinisikan urutan yang konsisten dengan operasi, kita mulai dengan himpunan unsur positif, dilambangkan $P$.

Tiga aksioma urutan:

- **P10 (trikotomi):** untuk setiap $a$, tepat salah satu dari $a=0$, $a\in P$, atau $-a\in P$ berlaku.
- **P11 (tertutup pada penjumlahan):** jika $a,b\in P$, maka $a+b\in P$.
- **P12 (tertutup pada perkalian):** jika $a,b\in P$, maka $ab\in P$.

Definisikan $a>0$ bila $a\in P$, dan

```math
a<b\quad\Longleftrightarrow\quad b-a\in P.
```

Tanda $a>b$ berarti $b<a$. Tanda $a\le b$ berarti $a<b$ atau $a=b$.

Medan yang memiliki himpunan positif dengan ketentuan ini disebut medan terurut. Ini lebih dari sekadar menempatkan unsur dalam suatu urutan: urutan tersebut harus kompatibel dengan penjumlahan dan perkalian.

### Trikotomi untuk pasangan bilangan dan transitivitas

Terapkan P10 pada $b-a$. Tepat satu dari $b-a=0$, $b-a\in P$, atau $a-b\in P$ berlaku. Itu setara dengan tepat satu dari $a=b$, $a<b$, atau $a>b$.

Jika $a<b$ dan $b<c$, maka $b-a,c-b\in P$. Dengan P11,

```math
(c-b)+(b-a)=c-a\in P.
```

Jadi $a<c$. Ini transitivitas.

### Menggeser dan mengalikan ketaksamaan

Jika $a<b$, maka $b-a\in P$. Tambahkan sembarang $c$ pada kedua bilangan:

```math
(b+c)-(a+c)=b-a\in P.
```

Maka $a+c<b+c$. Penambahan besaran yang sama tidak mengubah arah urutan.

Jika $c>0$, hasil kali $c(b-a)\in P$ dari P12, sehingga $ca<cb$.

Jika $c<0$, maka $-c>0$. Dari kasus positif, $(-c)a<(-c)b$. Membalik tanda kedua ruas membalik urutan, karena $v-u\in P$ iff $(-u)-(-v)\in P$. Maka $ca>cb$.

Jika $c=0$, kedua hasil sama. Karena itu tidak benar mempertahankan ketaksamaan ketat setelah perkalian dengan nol.

### Persegi, tanda satu, dan kebalikan

Untuk $a\ne0$, P10 menjamin $a$ atau $-a$ positif. Dari P12, kuadrat bilangan positif juga positif. Karena $(-a)^2=a^2$, maka $a^2>0$ untuk setiap nonnol $a$.

Khusus $a=1$, kita memperoleh $1=1^2>0$. Jadi $1+1>0$ oleh P11, dan $2\ne0$.

Jika $a>0$, inversnya juga positif. Ia tidak nol karena perkalian dengan $a$ menghasilkan 1. Jika invers negatif, $-a^{-1}>0$; P12 akan memberi $a(-a^{-1})=-1>0$. Ini bertentangan dengan $1>0$ serta trikotomi. Maka $a^{-1}>0$.

Jika $a<b$ dengan keduanya positif, kita dapat mengalikan dengan bilangan positif $1/(ab)$:

```math
\frac1b<\frac1a.
```

Mengambil kebalikan pada bilangan positif membalik urutan.

### Mengapa medan modulo dua bukan medan terurut?

Dalam $\mathbb F_2$, kita membuktikan $1+1=0$. Pada medan terurut, $1>0$ dan $1+1>0$. Ketentuan tersebut bertentangan, sehingga tidak ada urutan yang memenuhi P10–P12 pada medan modulo dua.

Hal serupa berlaku untuk kompleks: jika suatu urutan medan kompleks ada, $i\ne0$ mengharuskan $i^2>0$, tetapi $i^2=-1$ dan $1>0$ memaksa $-1<0$. Kontradiksi.

Jadi $\mathbb R$ memiliki struktur lebih banyak daripada struktur medan saja.

**Kredit:** R4 Bab 1 hlm. 9–11, P10–P12, definisi urutan dan sifat tanda; hlm. 20, model modulo dua. Bukti ketidakmungkinan urutan medan pada $\mathbb F_2,\mathbb C$ disusun dari sifat kuadrat positif.

## 5. Nilai mutlak, jarak, dan ketaksamaan segitiga

Untuk real $x$, definisikan

```math
|x|=
\begin{cases}
x,&x\ge0,\\
-x,&x<0.
\end{cases}
```

Nilai mutlak selalu nonnegatif dan bernilai nol tepat ketika $x=0$. Makna geometrisnya adalah jarak dari $x$ ke nol pada garis real.

Dengan definisi ini, untuk semua $x$,

```math
-|x|\le x\le|x|.
```

Pada kasus $x\ge0$, ruas kanan sama dengan $x$; ruas kiri $-x\le x$. Pada kasus $x<0$, ruas kiri sama dengan $x$; ruas kanan $-x>x$.

Untuk $c\ge0$, berlaku ekuivalensi

```math
|x|\le c\quad\Longleftrightarrow\quad -c\le x\le c.
```

Arah kiri ke kanan mengikuti batas $-|x|\le x\le|x|$. Arah sebaliknya mengikuti definisi melalui dua kasus $x\ge0$ atau $x<0$.

Jika $c>0$, berlaku pula ekuivalensi ketat $|x|<c$ iff $-c<x<c$. Jika $c=0$, tidak ada solusi ketat, dan untuk $|x|\le0$, satu-satunya solusi nol. Jika $c<0$, nilai mutlak tidak pernah $\le c$.

### Nilai mutlak hasil kali

Karena $|x|^2=x^2$, kita mendapatkan

```math
|xy|^2=(xy)^2=x^2y^2=(|x||y|)^2.
```

Kedua besaran $|xy|$ dan $|x||y|$ nonnegatif. Jika dua bilangan nonnegatif memiliki kuadrat sama, bilangan itu sama (faktorkan selisih kuadrat dan gunakan hasil kali nol).

Jadi

```math
|xy|=|x||y|.
```

Jika $y\ne0$, gunakan $|x|=|(x/y)y|=|x/y||y|$ untuk memperoleh $|x/y|=|x|/|y|$.

### Ketaksamaan segitiga

Tambahkan dua batas

```math
-|x|\le x\le|x|,\qquad
-|y|\le y\le|y|.
```

Hasilnya

```math
-(|x|+|y|)\le x+y\le|x|+|y|.
```

Karena ruas pembatas nonnegatif, ekuivalensi nilai mutlak memberi

```math
|x+y|\le|x|+|y|.
```

Tidak perlu mengasumsikan bahwa kedua bilangan bertanda sama. Ketaksamaan bisa ketat jika sebagian perpindahan saling menghapus. Kesamaan berlaku jika $x,y$ mempunyai tanda yang sama atau salah satunya nol; jika keduanya nonnol dan bertanda berbeda, magnitudo hasil penjumlahan lebih kecil daripada jumlah magnitudo.

Terapkan hasil yang sama pada $x=(x-y)+y$:

```math
|x|\le|x-y|+|y|.
```

Maka $|x|-|y|\le|x-y|$. Tukar $x$ dan $y$ untuk mendapat arah sebaliknya. Dengan $|y-x|=|x-y|$,

```math
\bigl||x|-|y|\bigr|\le|x-y|.
```

Ini ketaksamaan segitiga terbalik. Ia sangat berguna saat memperkirakan perbedaan magnitudo dua nilai.

### Jarak pada garis real

Untuk $a,b\in\mathbb R$, definisikan jarak

```math
d(a,b)=|a-b|.
```

Sifat dasar:

- Jarak nonnegatif dan bernilai nol tepat jika $a=b$.
- Jarak simetris: $d(a,b)=d(b,a)$.
- Ketaksamaan segitiga: $d(a,c)\le d(a,b)+d(b,c)$.

Sifat terakhir mengikuti karena $a-c=(a-b)+(b-c)$.

Contoh jarak antara -4.5 dan 2.5 ialah $|-4.5-2.5|=7$. Menyebut jarak -7 tidak tepat, karena jarak berbeda dari perpindahan bertanda.

**Kredit:** R4 Bab 1 hlm. 11–13, nilai mutlak dan ketaksamaan segitiga. Pembuktian ketaksamaan terbalik dan sifat jarak menggunakan definisi tersebut.

## 6. Estimasi dengan toleransi epsilon

Dalam matematika, kita sering tidak memerlukan nilai yang sama persis. Kita ingin mengendalikan seberapa jauh suatu bilangan dari nilai target.

Tulis toleransi sebagai $\varepsilon>0$. Pernyataan

```math
|x-a|<\varepsilon
```

berarti jarak dari $x$ ke $a$ kurang dari toleransi yang diberikan. Dari ekuivalensi nilai mutlak, ini sama dengan

```math
a-\varepsilon<x<a+\varepsilon.
```

Ini interval terbuka berpusat di $a$. Jika tanda ketat diganti $\le$, ujung interval ikut diterima.

Dengan demikian $\varepsilon$ adalah batas kesalahan yang dipilih, bukan bilangan mistis dekat nol. Kita dapat memilih nilai positif apa pun, misalnya $0.1$, $10^{-6}$, atau $1/137$.

### Menjamin galat jumlah

Jika $|x-a|<\varepsilon/2$ dan $|y-b|<\varepsilon/2$, maka

```math
|(x+y)-(a+b)|
\le|x-a|+|y-b|
<\varepsilon.
```

Pembagian toleransi menjadi dua bagian setara hanyalah pilihan yang mudah. Kita juga bisa membaginya secara tidak sama selama jumlah kedua bagian tidak melebihi $\varepsilon$.

Contoh: ingin jumlah dua pendekatan memiliki kesalahan kurang dari 0.01. Cukup memastikan masing-masing memiliki kesalahan kurang dari 0.005.

### Mengendalikan galat produk

Jika $x$ mendekati $a$ dan $y$ mendekati $b$, kita tidak dapat hanya menjumlahkan galat. Gunakan identitas

```math
xy-ab=x(y-b)+b(x-a).
```

Maka

```math
|xy-ab|\le|x||y-b|+|b||x-a|.
```

Untuk membuat batas eksplisit, misalkan $|x-a|<1$. Ketaksamaan segitiga memberi $|x|<|a|+1$.

Jika kedua galat kurang dari $\delta$, dan $\delta\le1$, maka

```math
|xy-ab|<(|a|+|b|+1)\delta.
```

Untuk toleransi $\varepsilon>0$, pilihan

```math
\delta=\min\left(1,\frac{\varepsilon}{|a|+|b|+1}\right)
```

cukup untuk memastikan galat produk kurang dari $\varepsilon$. Penyebut pada pilihan ini selalu positif.

Kita baru membuktikan suatu perkiraan ketaksamaan, bukan teorema limit fungsi hasil kali. Perkiraan ini kelak akan menjadi bahan pembuktian tersebut.

### Menjaga penyebut menjauh dari nol

Misalkan $a\ne0$ dan $|x-a|<|a|/2$. Dari ketaksamaan segitiga terbalik,

```math
|x|\ge|a|-|x-a|>|a|/2.
```

Jadi $x\ne0$. Kita boleh menghitung selisih kebalikan:

```math
\left|\frac1x-\frac1a\right|
=\frac{|x-a|}{|ax|}
\le\frac{2}{|a|^2}|x-a|.
```

Untuk target galat $\varepsilon>0$, cukup memilih

```math
|x-a|<\min\left(\frac{|a|}{2},\frac{\varepsilon |a|^2}{2}\right).
```

Syarat pertama memastikan pembagian tetap sah, syarat kedua mengendalikan galat.

Contoh $a=2$, $\varepsilon=0.01$. Ambang cukup adalah $\min(1,0.02)=0.02$. Maka setiap $x$ dengan $|x-2|<0.02$ mempunyai kebalikan yang berbeda dari $1/2$ kurang dari 0.01.

Kita tidak menyatakan bahwa 0.02 adalah ambang terbesar. Ia hanya pilihan yang dijamin oleh pembuktian.

**Kredit:** R4 Bab 1 hlm. 11–20, nilai mutlak, interval dan ketaksamaan. Estimasi jumlah, hasil kali dan kebalikan merupakan jembatan aljabar eksplisit ke definisi limit yang akan dibahas kemudian.

## 7. Bilangan rasional dan lubang yang tidak dapat diisi dengan pecahan

Kita membedakan himpunan bilangan yang sering dipakai:

- $\mathbb N$ adalah bilangan asli; dalam bab ini $0,1,2,\ldots$. Bila memerlukan bilangan asli positif, gunakan $\mathbb N_{>0}$.
- $\mathbb Z$ adalah bilangan bulat.
- $\mathbb Q$ adalah semua $m/n$ dengan $m,n$ bulat dan $n\ne0$.
- $\mathbb R$ adalah medan terurut yang memiliki sifat kelengkapan yang akan dinyatakan.
- Bilangan real yang tidak termasuk $\mathbb Q$ disebut irasional.

Ingat perbedaan konvensi simbol $\mathbb N$: R4 memulai $1,2,\ldots$; buku ini menyebut indeks positif secara eksplisit jika perlu.

Bilangan asli tidak tertutup terhadap pengurangan, dan bilangan bulat tidak tertutup terhadap pembagian nonnol. Misalnya invers perkalian 2 adalah $1/2$, bukan bilangan bulat.

Bilangan rasional tertutup terhadap penjumlahan, pengurangan, perkalian, dan pembagian dengan rasional nonnol. Hukum P1–P12 berlaku pada $\mathbb Q$ dengan urutan biasanya. Tetapi itu tidak menjadikannya lengkap.

### Bukti irasionalitas akar dua tanpa mengandaikan keberadaan realnya

Kita buktikan dahulu bahwa tidak ada rasional yang kuadratnya 2.

Andaikan $m/n$ dengan $m,n$ bulat, $n>0$, $\gcd(|m|,n)=1$, memenuhi $(m/n)^2=2$. Maka

```math
m^2=2n^2.
```

Jadi $m^2$ genap, sehingga $m$ genap. Alasannya, bila $m=2k+1$, kuadratnya $4k^2+4k+1$ ganjil.

Tuliskan $m=2k$. Maka $4k^2=2n^2$, atau $n^2=2k^2$, sehingga $n$ juga genap.

Kontradiksi: pembilang dan penyebut memiliki faktor bersama 2, padahal sudah dibentuk paling sederhana.

Jadi tidak ada rasional dengan kuadrat 2. Ini pernyataan nonkeberadaan pada $\mathbb Q$. Keberadaan akar positif di $\mathbb R$ akan kita buktikan dari kelengkapan, bukan dari asumsi bahwa gambar diagonal otomatis menyediakan bilangan yang sesuai.

### Rasional dan irasional dalam operasi

Jika $r$ rasional dan $s$ irasional, maka $r+s$ irasional. Jika jumlahnya rasional, pengurangan rasional $r$ akan membuat $s$ rasional, kontradiksi.

Jika $r\ne0$ rasional dan $s$ irasional, maka $rs$ irasional. Jika hasilnya rasional, bagi dengan $r$ untuk memperoleh $s$ rasional. Syarat $r\ne0$ penting karena $0s=0$ rasional.

Dua irasional dapat mempunyai jumlah rasional, misalnya $\sqrt2+(-\sqrt2)=0$, dan hasil kali rasional, misalnya $\sqrt2\cdot\sqrt2=2$. Oleh karena itu “irasional” bukan himpunan yang tertutup terhadap semua operasi. Keberadaan $\sqrt2$ real dibenarkan pada bagian 9; contoh di sini dibaca dengan hasil tersebut.

### Mencari celah pada medan rasional

Pertimbangkan himpunan rasional

```math
A=\{q\in\mathbb Q:q\ge0,\ q^2<2\}.
```

Himpunan ini tidak kosong karena 1 adalah anggotanya. Ia dibatasi atas oleh 2, karena jika $q>2$, kuadratnya melebihi 4 dan tidak memenuhi syarat.

Pertanyaannya: apakah ada rasional yang menjadi batas atas terkecil dari $A$?

Jika ada rasional tersebut, sebut $s$. Karena 1 anggota himpunan dan 2 batas atas, $1\le s\le2$. Ia tidak bisa memenuhi $s^2=2$ menurut bukti irasionalitas.

Jika $s^2<2$, pilih rasional positif

```math
h=\min\left(\frac12,\frac{2-s^2}{2(2s+1)}\right).
```

Memakai $0<h\le1$, kita memperoleh

```math
(s+h)^2=s^2+2sh+h^2
\le s^2+(2s+1)h<2.
```

Jadi $s+h$ anggota $A$ yang lebih besar dari $s$, bertentangan dengan sifat batas atas.

Jika $s^2>2$, pilih rasional positif

```math
h=\min\left(\frac s2,\frac{s^2-2}{4s}\right).
```

Karena $s-h>0$ dan

```math
(s-h)^2=s^2-2sh+h^2
\ge s^2-2sh>2,
```

setiap rasional $q\ge0$ dengan $q^2<2$ memenuhi $q<s-h$. Alasannya, jika $q\ge s-h>0$, maka $q^2\ge(s-h)^2>2$. Jadi $s-h$ merupakan batas atas yang lebih kecil daripada $s$.

Kedua kemungkinan menghasilkan kontradiksi. Tidak ada rasional yang menjadi batas atas terkecil himpunan tersebut **di dalam $\mathbb Q$**.

Ini bukti konkret mengapa medan terurut rasional tidak lengkap. P1–P12 berlaku pada $\mathbb Q$, tetapi sifat kelengkapan yang dibutuhkan nanti tidak berlaku.

**Kredit:** R4 Bab 2 hlm. 25–28, rasional/irasional dan akar dua; Bab 8 hlm. 133–135, kegagalan batas atas terkecil di $\mathbb Q$; R7 II §2 hlm. 58–72, kebutuhan memperluas rasional. Bukti perturbasi untuk kedua kemungkinan disusun dengan nilai rasional eksplisit.

## 8. Batas atas, batas bawah, supremum dan infimum

Ambil himpunan real $A$.

Suatu bilangan $u$ disebut batas atas bagi $A$ jika $a\le u$ untuk setiap $a\in A$. Himpunan disebut terbatas di atas bila mempunyai setidaknya satu batas atas.

Batas atas terkecil (supremum) adalah bilangan $s$ yang memenuhi:

1. $s$ merupakan batas atas $A$.
2. Jika $u$ adalah batas atas $A$, maka $s\le u$.

Kita tulis $s=\sup A$ bila ia ada. Keunikan langsung mengikuti definisi; jika $s$ dan $t$ keduanya supremum, masing-masing adalah batas atas dan tidak melebihi yang lain, jadi $s=t$.

Contoh $A=[1,4)$. Batas atasnya mencakup 4, 5, 100 dan setiap bilangan real $\ge4$. Tidak ada bilangan kurang dari 4 yang menjadi batas atas: bila $u<4$ dan $u\ge1$, titik $(u+4)/2$ berada di $A$ serta lebih besar dari $u$; jika $u<1$, cukup gunakan anggota 1.

Maka $\sup A=4$, tetapi 4 bukan anggota $A$.

### Supremum dan maksimum berbeda

Maksimum adalah anggota himpunan yang lebih besar atau sama dengan semua anggota lain. Jika maksimum ada, ia juga supremum.

Namun supremum tidak harus merupakan anggota. Pada $[1,4)$, supremum 4 tidak termasuk interval, maka maksimum tidak ada.

Infimum adalah batas bawah terbesar. Suatu $v$ menjadi batas bawah jika $v\le a$ untuk setiap anggota $a$. Ia menjadi infimum jika ia tidak lebih kecil daripada batas bawah lainnya.

Pada contoh $[1,4)$, $\inf A=1$, dan 1 anggota himpunan; jadi minimum ada.

### Himpunan kosong dan himpunan tak berbatas

Jika $A$ kosong, setiap real adalah batas atas dan batas bawah, karena tidak ada anggota yang melanggar syarat universal. Tetapi tidak ada batas atas yang paling kecil di seluruh real: untuk kandidat $u$, bilangan $u-1$ juga batas atas dan lebih kecil.

Demikian pula tidak ada batas bawah terbesar.

Jika $A$ tidak terbatas di atas, tidak ada batas atas real, maka tidak ada supremum real. Simbol $\infty$ bukan bilangan real; dalam konteks real biasa, jangan menganggapnya sebagai supremum yang memenuhi definisi ini.

### Aksioma kelengkapan (P13)

Sekarang kita nyatakan sifat tambahan untuk $\mathbb R$:

**P13.** Setiap himpunan real tidak kosong yang terbatas di atas mempunyai batas atas terkecil di dalam $\mathbb R$.

Pernyataan ini disebut sifat batas atas terkecil atau kelengkapan urutan. Dalam kerangka bab ini, ia diambil sebagai aksioma khas bilangan real. Kita tidak mencoba membuktikannya dari P1–P12 karena contoh $\mathbb Q$ menunjukkan hal tersebut mustahil.

P13 juga menjamin infimum bagi setiap himpunan real tidak kosong yang terbatas di bawah. Definisikan $-A=\{-a:a\in A\}$. Jika $A$ dibatasi di bawah, $-A$ dibatasi di atas. Maka $s=\sup(-A)$ ada. Bilangan $-s$ adalah batas bawah $A$: dari $-a\le s$ mengikuti $a\ge-s$. Jika $v$ batas bawah $A$, $-v$ adalah batas atas $-A$, jadi $s\le -v$, atau $-s\ge v$. Jadi

```math
\inf A=-\sup(-A).
```

### Ciri supremum dengan pendekatan dari bawah

Jika $s=\sup A$, maka untuk setiap $\varepsilon>0$ terdapat $a\in A$ dengan

```math
s-\varepsilon<a\le s.
```

Mengapa? $s$ batas atas, jadi $a\le s$. Jika tidak ada anggota lebih besar dari $s-\varepsilon$, bilangan itu menjadi batas atas yang lebih kecil dari $s$, bertentangan dengan definisi.

Sebaliknya, jika $s$ batas atas dan syarat tersebut berlaku untuk setiap $\varepsilon>0$, maka $s$ adalah supremum. Andaikan $u<s$ juga batas atas. Pilih $\varepsilon=s-u>0$. Ada anggota $a>u$, kontradiksi.

Ciri ini menghubungkan kelengkapan dengan ketelitian pendekatan tanpa membutuhkan definisi limit.

**Kredit:** R4 Bab 8 hlm. 133–139, definisi batas atas/infimum, P13, dan exercises 1–2. R7 II §2 hlm. 58–72 mendukung konteks real sebagai perluasan dari rasional.

## 9. Keberadaan akar dua dari kelengkapan

Kita sudah membuktikan bahwa $\sqrt2$ tidak bisa berupa rasional jika ia ada. Sekarang gunakan P13 untuk membuktikan adanya bilangan real positif yang kuadratnya 2.

Ambil

```math
B=\{x\in\mathbb R:x\ge0,\ x^2<2\}.
```

Himpunan ini tidak kosong (1 anggota), dan 2 adalah batas atas. Maka menurut P13, $s=\sup B$ ada, dengan $1\le s\le2$.

Andaikan $s^2<2$. Seperti pada argumen rasional, pilih

```math
h=\min\left(\frac12,\frac{2-s^2}{2(2s+1)}\right)>0.
```

Ketaksamaan $(s+h)^2\le s^2+(2s+1)h<2$ memberi anggota $s+h\in B$, lebih besar daripada batas atas. Kontradiksi.

Andaikan $s^2>2$. Pilih

```math
h=\min\left(\frac s2,\frac{s^2-2}{4s}\right)>0.
```

Maka $s-h>0$ dan $(s-h)^2>2$. Setiap anggota $B$ berada di bawah $s-h$, sehingga $s-h$ menjadi batas atas yang lebih kecil daripada supremum. Kontradiksi.

Jadi satu-satunya kemungkinan ialah $s^2=2$. Karena $s\ge1>0$, kita menyebutnya $\sqrt2$.

Akar positif ini unik: jika $u,v>0$ dan $u^2=v^2$, identitas $(u-v)(u+v)=0$ dengan $u+v>0$ memberi $u=v$.

Dengan menggabungkan bukti irasionalitas bagian 7, kita mendapatkan bahwa $\sqrt2$ adalah real irasional. Keberadaannya berasal dari kelengkapan real, bukan dari teorema nilai antara yang belum dibuktikan.

Metode yang serupa dapat dikembangkan untuk akar positif lainnya, tetapi pembuktian umum memerlukan estimasi pangkat yang sesuai. Kita tidak menyatakan semua teorema keberadaan akar dari kalkulus telah terbukti.

### Potongan Dedekind sebagai gagasan konstruksi real

Salah satu cara historis untuk memandang bilangan real ialah melalui potongan Dedekind (*Dedekind cut*), yang terkait dengan Richard Dedekind.

Bayangkan membagi semua rasional menjadi bagian bawah dan bagian atas. Bagian bawah $L\subset\mathbb Q$ memenuhi:

- tidak kosong dan bukan seluruh $\mathbb Q$;
- jika $r\in L$ dan $q<r$, maka $q\in L$;
- tidak memiliki anggota terbesar.

Untuk rasional $t$, himpunan $L_t=\{q\in\mathbb Q:q<t\}$ memenuhi kondisi tersebut.

Untuk batas akar dua, kita dapat memilih potongan

```math
L=\{q\in\mathbb Q:q<0\text{ atau }q^2<2\}.
```

Kondisi bahwa setiap anggota positif dengan kuadrat kurang dari 2 dapat ditingkatkan sedikit secara rasional telah kita buktikan pada bagian 7. Karena itu potongan ini tidak memiliki anggota terbesar. Ia tidak kosong (negatif termasuk) dan bukan semua rasional (2 tidak termasuk). Ia menutup lubang yang tidak dapat diisi oleh bilangan rasional.

Dalam konstruksi formal Dedekind, potongan seperti ini diperlakukan sebagai bilangan dan operasi serta urutan didefinisikan di atas potongan. Kemudian P1–P13 harus dibuktikan untuk sistem tersebut.

Di bab ini kita hanya memberi ide serta contoh potongan. Kita tidak melakukan seluruh konstruksi medan real dan pembuktian ekuivalensinya dengan konstruksi lain.

**Kredit:** R4 Bab 2 hlm. 25–28 dan Bab 8 hlm. 133–135, lubang akar dua; R7 II §2 hlm. 58–72, pendekatan bilangan irasional dan konstruksi potongan Dedekind. Bukti supremum dengan perturbasi khusus disajikan aljabar tanpa teorema kalkulus.

## 10. Prinsip Archimedes dan keberadaan bilangan bulat pembatas

Kita sudah mengenal intuisi bahwa bilangan asli terus bertambah. Tetapi intuisi gambar garis real saja tidak cukup untuk membuktikan bahwa tidak ada real yang lebih besar dari semua bilangan asli.

Dari P13, kita buktikan **prinsip Archimedes**: untuk setiap real $x$, ada bilangan asli positif $n$ dengan $n>x$.

Andaikan $\mathbb N_{>0}$ terbatas di atas. Maka ia mempunyai supremum $s$. Karena jika $n$ asli positif maka $n+1$ juga asli positif, untuk setiap $n$,

```math
n+1\le s,\qquad n\le s-1.
```

Jadi $s-1$ juga batas atas, lebih kecil dari $s$. Kontradiksi dengan definisi supremum.

Kesimpulannya $\mathbb N_{>0}$ tak terbatas di atas. Untuk setiap real $x$ ada $n>x$.

### Bentuk ekuivalen: pecahan yang sekecil yang diinginkan

Jika $\varepsilon>0$, pilih bilangan asli positif $n>1/\varepsilon$. Karena keduanya positif, mengambil kebalikan membalik urutan:

```math
0<1/n<\varepsilon.
```

Ini menjelaskan mengapa kesalahan yang sudah dibatasi oleh $1/n$ dapat dibuat sekecil yang diinginkan dengan memperbesar $n$. Kita tidak perlu menyisipkan objek bernama “bilangan tak hingga” ke dalam real.

Untuk pangkat 2, induksi sederhana memberi $2^n\ge n+1$ bagi $n\ge0$. Jadi $2^{-n}\le1/(n+1)$ dan dapat dibuat kurang dari toleransi positif apa pun. Ini akan digunakan pada interval bersarang.

### Lantai dan langit-langit

Prinsip Archimedes juga menjamin keberadaan bilangan bulat $m$ yang memenuhi

```math
m\le x<m+1.
```

Untuk membuktikan, pilih bilangan asli positif $N>|x|+1$. Himpunan bilangan bulat antara $-N$ dan $N$ yang $\le x$ tidak kosong dan berhingga. Ambil anggota terbesar $m$ (keberadaan maksimum pada himpunan bulat berhingga dapat diperiksa dengan perbandingan atau induksi dasar).

Karena $m$ terbesar, $m+1$ tidak memenuhi $m+1\le x$; jadi $x<m+1$. Keunikan mengikuti fakta bahwa dua bilangan bulat berbeda terpisah paling sedikit satu satuan.

Bilangan $m=\lfloor x\rfloor$ disebut lantai. Analog yang paling kecil tidak kurang dari $x$ disebut langit-langit $\lceil x\rceil=-\lfloor-x\rfloor$.

Kita telah menggunakan fungsi lantai sebelumnya. Bukti ini menjelaskan dasar sistem real yang membuat fungsi tersebut terdefinisi untuk semua real.

### Prinsip Archimedes bukan sinonim kelengkapan

Medan rasional juga Archimedean: setiap pecahan $p/q$ dengan $q>0$ berada di bawah bilangan asli positif cukup besar (misalnya $|p|+1$). Namun kita telah membuktikan bahwa ia tidak lengkap.

Jadi kelengkapan mengimplikasikan prinsip Archimedes pada medan terurut, tetapi prinsip Archimedes sendiri tidak mengimplikasikan kelengkapan.

**Kredit:** R4 Bab 8 hlm. 138–140, Theorem 2–3 dan problem 5, prinsip Archimedes dan pecahan kecil; R7 II §2 hlm. 58–72, pengukuran dan pendekatan.

## 11. Kerapatan rasional, irasional, dan pendekatan desimal

Suatu himpunan $D\subseteq\mathbb R$ disebut rapat (dense) jika setiap interval terbuka tak kosong memuat anggota $D$.

Kerapatan bukan berarti himpunan tersebut berisi semua real. Ia berarti kita tidak dapat menemukan interval terbuka dengan lebar positif yang tidak mengandung anggota himpunan itu.

### Rasional rapat di real

Ambil sembarang real $a<b$. Gunakan prinsip Archimedes untuk memilih bilangan asli positif $n$ dengan

```math
1/n<b-a.
```

Definisikan bilangan bulat $m=\lfloor na\rfloor+1$. Maka

```math
na<m\le na+1<nb.
```

Bagi dengan $n>0$. Diperoleh

```math
a<\frac mn<b.
```

Bilangan $m/n$ rasional karena $m,n$ bulat dan $n\ne0$. Jadi setiap interval terbuka mengandung rasional.

Penting: kita memilih $m=\lfloor na\rfloor+1$, bukan hanya $\lfloor na\rfloor$, karena kita ingin ketaksamaan kiri ketat, termasuk jika $na$ kebetulan bulat.

### Irasional juga rapat

Kita sudah membuktikan keberadaan irasional $\sqrt2$.

Pakai kerapatan rasional pada interval $(a-\sqrt2,b-\sqrt2)$ yang tidak kosong. Ada rasional $q$ dalam interval tersebut. Maka $q+\sqrt2$ berada di $(a,b)$.

Jika $q+\sqrt2$ rasional, mengurangi $q$ (rasional) akan membuat $\sqrt2$ rasional. Kontradiksi. Maka $q+\sqrt2$ irasional, sehingga irasional juga rapat.

Kedua himpunan rapat sekalipun saling lepas. Sifat rapat tidak mengukur banyak anggota secara kardinal atau seberapa besar panjang himpunan. Teori jumlah anggota tak berhingga dan ukuran akan dibahas terpisah.

### Aproksimasi desimal berhingga

Ambil $x$ real sembarang. Untuk bilangan bulat $n\ge1$, letakkan

```math
m_n=\lfloor10^n x\rfloor.
```

Karena $m_n\le10^n x<m_n+1$, pembagian dengan $10^n>0$ memberi

```math
\frac{m_n}{10^n}\le x<
\frac{m_n+1}{10^n}.
```

Jadi sebuah interval rasional yang panjangnya $10^{-n}$ memuat $x$. Ujung kirinya merupakan pendekatan desimal dari bawah. Jika $x<0$, pendekatan dari bawah bisa lebih negatif daripada tampilan yang hanya dipotong menuju nol.

Contoh $x=-\sqrt2$. Untuk $n=2$, $-142<100x<-141$, sehingga $m_2=-142$. Diperoleh $-1.42\le x<-1.41$, bukan $-1.41$ sebagai pendekatan bawah.

Untuk $n$ cukup besar, $10^{-n}$ dapat dibuat kurang dari setiap toleransi positif: karena $10^n\ge n+1$, kita gunakan prinsip Archimedes seperti pada pangkat 2.

Metode ini memperlihatkan bahwa real dapat didekati dengan interval rasional sesempit yang kita inginkan. Ia belum mengklaim bahwa setiap tulisan digit tanpa akhir sudah merupakan definisi formal real. Hubungan arah tersebut akan dijelaskan melalui interval bersarang.

**Kredit:** R4 Bab 8 problem 5–6 hlm. 140, kerapatan rasional dan irasional; R7 II §2 hlm. 58–72, aproksimasi rasional/desimal. Pembuktian menggunakan translasi oleh $\sqrt2$ dan pendekatan desimal ditulis eksplisit.

## 12. Interval bersarang dan gagasan Cantor

Interval tertutup $I_n=[a_n,b_n]$ disebut bersarang bila

```math
I_{n+1}\subseteq I_n
\quad\text{untuk setiap }n.
```

Kita mengasumsikan setiap interval tidak kosong, yaitu $a_n\le b_n$. Dari kondisi bersarang, ujung kiri tidak turun dan ujung kanan tidak naik.

Kita ingin membuktikan bahwa semua interval tersebut mempunyai setidaknya satu titik bersama pada real.

Himpunan $A=\{a_n:n\ge1\}$ tidak kosong dan dibatasi atas oleh $b_1$. Karena P13, $s=\sup A$ ada.

Untuk setiap $n$, berlaku $a_n\le s$. Kita juga harus membuktikan $s\le b_n$ untuk setiap $n$.

Ambil tetap suatu $n$. Jika $k\ge n$, karena $I_k\subseteq I_n$, maka $a_k\le b_n$. Jika $k<n$, ujung kiri tidak turun, jadi $a_k\le a_n\le b_n$. Jadi $b_n$ batas atas bagi **semua** ujung kiri, bukan hanya sebagian. Karena $s$ batas atas terkecil, $s\le b_n$.

Maka

```math
a_n\le s\le b_n\qquad\text{untuk semua }n.
```

Jadi $s$ berada di setiap interval. Ini adalah sifat interval tertutup bersarang pada real.

### Jika lebar menyusut sampai sekecil yang diinginkan

Tambahkan syarat berikut: untuk setiap $\varepsilon>0$, ada $n$ sehingga $b_n-a_n<\varepsilon$.

Andaikan dua titik $u,v$ berada pada semua interval, dengan $u<v$. Ambil $\varepsilon=v-u>0$. Pilih interval yang lebarnya kurang dari $v-u$. Tetapi kedua titik berada di dalamnya, sehingga $b_n-a_n\ge v-u$, kontradiksi.

Maka tepat satu titik berada dalam semua interval tersebut.

Tidak diperlukan teori limit formal untuk membuktikan dua hasil ini. Kita hanya memakai P13, urutan, dan kondisi lebar yang dinyatakan secara eksplisit.

### Pembagian interval berulang

Mulai dari interval tertutup $[1,2]$ yang mengandung akar positif dari $x^2=2$. Bagilah pada titik tengah $m=(1+2)/2=3/2$. Karena $m^2=9/4>2$, akar berada dalam $[1,3/2]$.

Bagi lagi pada $5/4$. Karena $(5/4)^2=25/16<2$, ambil $[5/4,3/2]$.

Bagi lagi pada $11/8$. Karena $121/64<2$, ambil $[11/8,3/2]$.

Pada setiap langkah, pilih setengah interval yang memuat $\sqrt2$. Panjang setelah $n$ pembagian adalah $2^{-n}$, yang dapat dibuat sangat kecil. Semua ujung rasional, tetapi titik bersama tunggal $\sqrt2$ irasional.

Pendekatan ini memberi algoritma menghampiri akar: pada tahap tertentu kita mempunyai interval yang memuat akar dengan kepastian matematis, bukan tebakan dari angka desimal.

### Apa kaitannya dengan Cantor dan representasi desimal?

Gagasan membangun real dari proses pendekatan rasional dikaitkan dengan perkembangan teori real pada abad ke-19, termasuk Cantor dan Dedekind.

Sebagai ilustrasi, untuk suatu urutan digit $d_1,d_2,\ldots$ dengan $0\le d_j\le9$, buat jumlah parsial desimal

```math
s_n=\sum_{j=1}^n d_j10^{-j}.
```

Interval $[s_n,s_n+10^{-n}]$ bersarang. Alasannya, $s_{n+1}=s_n+d_{n+1}10^{-(n+1)}$ dan $d_{n+1}\le9$, sehingga ujung kanan berikutnya tidak melampaui ujung kanan sebelumnya.

Lebar interval $10^{-n}$ menjadi sekecil yang diinginkan; berdasarkan sifat di atas ada satu titik real bersama. Dengan cara ini suatu deretan digit menentukan satu nilai real.

Namun representasi balik tidak selalu unik. Contohnya deretan $0.4999\ldots$ dan $0.5000\ldots$ menentukan titik yang sama, yaitu $1/2$: interval yang dibangun dari kedua pola menyusut menuju nilai itu. Salah satu konvensi memilih ekor nol; sumber R4 di bab grafik menggunakan ekor sembilan. Keduanya bisa dipakai asalkan konsisten.

Konstruksi Cantor yang lebih formal menggunakan barisan rasional, kelas kesetaraan, serta operasi pada kelas tersebut. Gambaran interval di sini bukan seluruh konstruksi Cantor, dan kita tidak membuktikan seluruh teori kardinalitas himpunan real.

### Mengapa syarat tertutup penting?

Himpunan interval terbuka $(0,1/n)$ untuk $n\ge1$ juga bersarang, dan lebar menyusut. Tetapi tidak ada titik yang termasuk semuanya: jika $x>0$, pilih $n>1/x$, sehingga $1/n<x$. Titik nol tidak termasuk interval mana pun.

Jadi tidak boleh menyimpulkan bahwa semua interval bersarang, tertutup ataupun terbuka, pasti memiliki titik bersama. Jenis interval adalah bagian dari hipotesis.

Hal serupa menunjukkan perbedaan real dan rasional: gunakan interval pembagian akar dua di atas tetapi hanya izinkan anggota rasional. Setiap interval memuat banyak rasional, namun tidak ada rasional yang berada di seluruh interval, karena titik bersamanya dalam real ialah $\sqrt2$. P13 memang membedakan kedua struktur.

**Kredit:** R7 II §2 hlm. 58–72, aproksimasi dan ide konstruksi real dengan interval/Dedekind–Cantor, dibaca penuh melalui OCR oleh tim; R4 Bab 8 hlm. 133–143, supremum dan prinsip Archimedes. Bukti interval bersarang, contoh bisection, serta representasi digit disusun dari prinsip tersebut tanpa teorema kalkulus.

## 13. Catatan istilah dan cara mengetahui hasil

- **Aksioma** berasal dari Yunani *axioma*, sesuatu yang dianggap layak atau benar sebagai dasar. Di sini ia pernyataan awal dalam teori.
- **Teorema** terkait Yunani *theorema*, sesuatu yang diamati atau dipertimbangkan. Dalam matematika ia hasil pembuktian yang mengikuti asumsi tertentu.
- **Medan** (*field*) ialah nama struktur aljabar; definisinya tidak mengandung aturan urutan sebelum aksioma tambahan dimasukkan.
- **Trikotomi** berasal dari akar Yunani yang mengacu pada pembagian menjadi tiga bagian. Ketiga kemungkinan pada P10 harus saling eksklusif dan lengkap.
- **Rasional** berkaitan dengan rasio, yaitu perbandingan dua bilangan; dalam sistem bilangan berarti dapat ditulis sebagai hasil bagi bulat dengan penyebut nonnol.
- **Supremum** berasal dari Latin dengan makna tertinggi; secara matematis ialah batas atas terkecil, bukan sembarang maksimum.
- **Infimum** berasal dari Latin terkait yang terendah; secara matematis ialah batas bawah terbesar.
- **Kelengkapan** berarti tidak adanya lubang dalam arti sifat P13, bukan bahwa setiap himpunan real mempunyai maksimum.
- **Archimedean** adalah eponim yang berkaitan dengan Archimedes. Prinsipnya telah kita buktikan dari P13.
- **Rapat** (*dense*) menunjukkan bahwa setiap interval terbuka memuat unsur himpunan; bukan klaim bahwa semua titik adalah anggota himpunan itu.
- **Epsilon** adalah nama huruf Yunani yang digunakan sebagai simbol toleransi positif.
- **Dedekind dan Cantor** adalah eponim terkait gagasan konstruksi bilangan real; di sini kita memperkenalkan ide dan batas klaimnya.

Rujukan leksikal: [axiom](https://www.merriam-webster.com/dictionary/axiom), [theorem](https://www.merriam-webster.com/dictionary/theorem), [trichotomy](https://www.merriam-webster.com/dictionary/trichotomy), [rational](https://www.merriam-webster.com/dictionary/rational), [supremum](https://www.collinsdictionary.com/dictionary/english/supremum), [infimum](https://www.collinsdictionary.com/dictionary/english/infimum), [dense](https://www.merriam-webster.com/dictionary/dense). Riwayat matematikawan: [MacTutor, Dedekind](https://mathshistory.st-andrews.ac.uk/Biographies/Dedekind/), [Cantor](https://mathshistory.st-andrews.ac.uk/Biographies/Cantor/), [Archimedes](https://mathshistory.st-andrews.ac.uk/Biographies/Archimedes/).

Perbedaan cara mengetahui hasil:

- Aksioma adalah asumsi struktur yang kita pakai. Model lain dapat menunjukkan suatu kesimpulan tidak mengikuti dari asumsi tersebut saja.
- P1–P9 memberi banyak hukum aljabar, tetapi tidak menentukan urutan atau kelengkapan real.
- P10–P12 memberi urutan yang sejalan dengan operasi. $\mathbb Q$ memiliki sifat itu tetapi gagal pada P13.
- P13 menjamin supremum bagi himpunan yang memenuhi hipotesis. Dari sana kita membuktikan akar dua, Archimedes, kerapatan dan interval bersarang.
- Aproksimasi memberi interval terjamin. Tabel angka tidak membuktikan keberadaan bilangan tanpa prinsip struktural.
- Teorema nilai antara, keterbatasan dan maksimum fungsi kontinu pada interval tertutup, serta teori limit lengkap belum dibuktikan. R4 Bab 8 menggunakannya lebih lanjut; bagian itu tetap menunggu tahap Kalkulus I.

## 14. Latihan bertingkat

**Tingkat A — hukum operasi dan model.**

1. Klasifikasikan P2, definisi $a-b=a+(-b)$, dan hasil $a0=0$ sebagai aksioma, definisi, atau teorema.

2. Buktikan jika $x+0=x$ untuk semua $x$ dan $x+e=x$ untuk semua $x$, maka $e=0$.

3. Buktikan jika $x+u=0$ dan $x+v=0$, maka $u=v$.

4. Buktikan $-(a+b)=(-a)+(-b)$.

5. Buktikan $(a+b)-(a+c)=b-c$.

6. Buktikan $0a=0$ tanpa memakai sifat hasil kali nol.

7. Buktikan $(a-b)c=ac-bc$.

8. Jika $ab=ac$ dan $b\ne c$, apa yang harus benar tentang a?

9. Selesaikan $0x=5$ dan $0x=0$ pada real. Mengapa keduanya tidak menentukan pembagian?

10. Buktikan $(-a)(-b)=ab$ dengan sifat distributif.

11. Buktikan $(a^{-1})^{-1}=a$ untuk $a\ne0$.

12. Sederhanakan $3(x-2)+2(x+5)$ menggunakan distributivitas.

13. Tentukan apakah pengurangan komutatif pada real. Jika $a-b=b-a$, buktikan hasilnya.

14. Hitung $1+1$, $1-1$, $-1$, dan $1\cdot1$ di $\mathbb F_2$.

15. Periksa distributivitas $a(b+c)=ab+ac$ di $\mathbb F_2$ untuk $a=b=c=1$.

16. Jelaskan mengapa $\mathbb F_2$ mempunyai invers perkalian bagi setiap unsur nonnol.

17. Tunjukkan pernyataan $1+1\ne0$ tidak mengikuti dari P1–P9.

18. Buktikan bahwa $\mathbb F_2$ tidak dapat diurutkan sebagai medan.

19. Buktikan bahwa $\mathbb C$ tidak dapat memenuhi P10–P12 sebagai medan terurut.

**Tingkat B — urutan, nilai mutlak, dan toleransi.**

20. Jika $a<b<c$, buktikan $c-a>0$ hanya dengan aksioma positif.

21. Buktikan jika $a<b$ dan $d<0$, maka $ad>bd$.

22. Jika $0<a<b$, buktikan $a^2<b^2$.

23. Jika $0<a<b$, buktikan $1/b<1/a$.

24. Selesaikan $-3x+2>8$ dengan alasan arah ketaksamaan.

25. Selesaikan $|2x-1|<5$.

26. Selesaikan $|3x+2|\le4$.

27. Selesaikan $|x-3|<-1$; lalu $|x-3|\le0$.

28. Buktikan $|a/b|=|a|/|b|$ untuk $b\ne0$.

29. Buktikan $||a|-|b||\le|a-b|$ dari ketaksamaan segitiga.

30. Hitung jarak antara -7/3 dan 5/6.

31. Tentukan parameter epsilon untuk interval terbuka $(-2.1,-1.9)$.

32. Jika $|x-2|<0.01$ dan $|y+3|<0.02$, beri batas galat jumlah terhadap -1.

33. Untuk target produk $ab=6$ dengan $a=2,b=3$, beri batas cukup pada kedua galat agar $|xy-6|<0.06$.

34. Beri jarak cukup dari a=-4 agar $|1/x+1/4|<0.01$.

35. Jika $|x-5|<2$, buktikan $x\ne0$.

**Tingkat C — rasional, supremum dan kelengkapan.**

36. Mana yang merupakan medan: bilangan asli, bulat, atau rasional di bawah operasi biasanya?

37. Buktikan bahwa tidak ada rasional yang kuadratnya 2.

38. Jika $r$ rasional nonnol dan $s$ irasional, mungkinkah $rs$ rasional?

39. Berikan dua irasional yang jumlahnya rasional dan hasil kalinya rasional.

40. Untuk $A=\{q\in\mathbb Q:q\ge0,q^2<2\}$, tunjukkan 2 batas atas dan 1 anggota.

41. Beri satu rasional lebih besar dari $7/5$ yang masih memiliki kuadrat kurang dari 2.

42. Cari supremum, infimum, maksimum, minimum dari $A=(-3,5]$.

43. Cari supremum dan infimum himpunan $A=\{1/n:n\in\mathbb N_{>0}\}$. Apakah keduanya anggota?

44. Apa batas atas terkecil himpunan kosong pada real?

45. Jika s merupakan maksimum A, buktikan s supremum A.

46. Jika A dibatasi bawah dan tidak kosong, buktikan $\inf A=-\sup(-A)$.

**Tingkat D — Archimedes, kerapatan dan interval.**

47. Dari asumsi P13, jelaskan kontradiksi jika semua bilangan asli positif dibatasi oleh supremum s.

48. Temukan satu n asli positif dengan $1/n<0.0003$.

49. Tentukan lantai dan langit-langit dari $-7/3$.

50. Temukan rasional antara $-0.17$ dan $-0.16$ melalui konstruksi kerapatan.

51. Temukan irasional di interval $(3,3.1)$.

52. Beri interval desimal panjang $0.01$ yang memuat $\sqrt2$.

53. Mengapa bilangan rasional rapat tetapi tidak lengkap?

54. Periksa apakah himpunan $\{q\in\mathbb Q:q<3\}$ merupakan potongan Dedekind.

55. Apakah himpunan $\{q\in\mathbb Q:q\le3\}$ merupakan potongan sesuai konvensi bab ini?

56. Untuk interval tertutup $I_n=[2-1/n,2]$ dengan n≥1, tentukan titik bersama seluruh interval.

57. Beri alasan mengapa interval terbuka $(0,1/n)$ tidak mempunyai titik bersama seluruh n.

58. Lakukan dua pembagian interval awal [2,3] yang memuat $\sqrt5$.

59. Tulis interval desimal bersarang untuk tiga digit awal 0.375 dan digit berikut yang belum diketahui.

60. Beri contoh interval tertutup bersarang yang tidak memiliki titik bersama tunggal, dan jelaskan hipotesis yang tidak terpenuhi.

## 15. Pembahasan latihan

1. P2 aksioma dalam kerangka yang dipilih; pengurangan definisi dari operasi dasar; $a0=0$ konsekuensi teorema yang memerlukan distributivitas dan pembatalan aditif.

2. Ambil $x=0$. Persamaan $0+e=0$ dan identitas $0+e=e$ memberi $e=0$.

3. $u=u+0=u+(x+v)=(u+x)+v=0+v=v$. Gunakan asosiatif dan komutatif.

4. Jumlah $(a+b)+((-a)+(-b))$ dapat diatur ulang menjadi $(a+(-a))+(b+(-b))=0$. Keunikan invers aditif memberi hasil.

5. Ubah pengurangan menjadi penjumlahan invers, lalu gunakan invers jumlah: $(a+b)+(-a)+(-c)=(a+(-a))+(b-c)=b-c$.

6. Distributivitas memberi $(0+0)a=0a+0a$, sedangkan $0+0=0$. Batalkan satu $0a$ secara aditif sehingga $0a=0$.

7. $(a+(-b))c=ac+(-b)c=ac+(-(bc))=ac-bc$.

8. Jika $a\ne0$, pencoretan memberi $b=c$, bertentangan. Maka $a=0$.

9. Pertama tanpa solusi, kedua semua real. Tidak ada tepat satu solusi untuk mendefinisikan $5/0$ atau $0/0$.

10. Dari $(-a)b=-(ab)$, gunakan $(-a)(-b)+(-a)b=0$ sehingga $(-a)(-b)=-(-(ab))=ab$.

11. Invers $a$ tidak nol karena $aa^{-1}=1$. Unsur $a$ merupakan invers dari $a^{-1}$; keunikan invers memberi hasil.

12. $3x-6+2x+10=5x+4$.

13. Tidak secara umum. Dari persamaan, $2(a-b)=0$. Pada real $2>0$, sehingga pencoretan memberi $a-b=0$, yaitu $a=b$. Langkah $2\ne0$ memerlukan urutan, bukan medan saja.

14. Berturut-turut 0,0,1,1. Invers aditif 1 adalah dirinya sendiri.

15. Ruas kiri $1(1+1)=1\cdot0=0$. Ruas kanan $1+1=0$.

16. Satu-satunya unsur nonnol 1; perkaliannya dengan 1 adalah 1, jadi inversnya 1.

17. Model $\mathbb F_2$ memenuhi semua aksioma medan tetapi $1+1=0$. Konsekuensi logis P1–P9 seharusnya berlaku pada setiap model, sehingga pernyataan tersebut bukan konsekuensi.

18. Dalam medan terurut, $1=1^2>0$, sehingga $1+1>0$. Di $\mathbb F_2$, jumlah itu 0. Kontradiksi.

19. Dalam medan terurut kuadrat unsur nonnol positif. Karena $i\ne0$, $i^2=-1>0$, tetapi $1>0$ mengharuskan $-1<0$. Kontradiksi.

20. $b-a$ dan $c-b$ positif menurut definisi. P11 memberi jumlahnya $c-a>0$.

21. $-d>0$. Kalikan ketaksamaan dengan $-d$ untuk memperoleh $-ad<-bd$. Negasi membalik urutan, jadi $ad>bd$.

22. $b^2-a^2=(b-a)(b+a)$. Kedua faktor positif sehingga hasil positif.

23. Karena $ab>0$, invers $1/(ab)>0$. Kalikan ketaksamaan awal dengan bilangan positif tersebut.

24. Kurangkan 2: $-3x>6$. Bagi -3 yang negatif sehingga arah terbalik: $x<-2$.

25. Setara $-5<2x-1<5$. Tambah 1 dan bagi 2: $-2<x<3$.

26. $-4\le3x+2\le4$, sehingga $-2\le x\le2/3$.

27. Pertama tidak ada solusi, karena nilai mutlak nonnegatif. Kedua hanya $x=3$.

28. Dari $a=(a/b)b$, modulus hasil kali memberi $|a|=|a/b||b|$. Karena $|b|>0$, dapat dibagi.

29. $|a|=|(a-b)+b|\le|a-b|+|b|$. Tukar a,b lalu gunakan $|b-a|=|a-b|$. Kedua batas memberi nilai mutlak selisih.

30. $|-14/6-5/6|=19/6$.

31. Pusat $a=-2$, jari-jari $\varepsilon=0.1$. Bentuk $|x+2|<0.1$.

32. $|(x+y)+1|\le|x-2|+|y+3|<0.03$.

33. Pilih $\delta=\min(1,0.06/(2+3+1))=0.01$. Jika kedua galat kurang dari 0.01, estimasi hasil kali menjamin target.

34. $\delta=\min(2,0.01\cdot16/2)=0.08$. Maka $|x+4|<0.08$ menjaga penyebut taknol dan menjamin galat.

35. $|x|\ge5-|x-5|>3$, maka $x$ nonnol.

36. Rasional. Asli tidak mempunyai semua invers aditif/pengurangan; bulat tidak mempunyai invers perkalian untuk unsur seperti 2.

37. Andaikan $m/n$ paling sederhana, $m^2=2n^2$. Paritas memberi m genap, lalu substitusi memberi n genap. Bertentangan dengan relatif prima.

38. Tidak, sebab jika $rs$ rasional, bagi dengan r untuk mendapatkan s rasional.

39. $\sqrt2$ dan $-\sqrt2$. Jumlah 0, hasil kali -2.

40. $1^2=1<2$. Bila $q\ge2$, $q^2\ge4$, sehingga q bukan anggota. Maka 2 batas atas.

41. Contoh $141/100=1.41>1.4$. Kuadrat $19881/10000<2$.

42. Supremum 5 dan maksimum 5 (anggota). Infimum -3, minimum tidak ada. Setiap nilai di antara ujung dapat didekati dari dalam.

43. Supremum 1 (anggota). Infimum 0, sebab semua anggota positif dan prinsip Archimedes menghasilkan $1/n$ di bawah setiap bilangan positif. Nol bukan anggota.

44. Tidak ada. Semua real batas atas secara kosong, tetapi kandidat u selalu memiliki batas atas lain yang lebih kecil, u-1.

45. Karena maksimum, s batas atas dan s anggota A. Setiap batas atas u wajib memenuhi s≤u. Jadi s batas atas terkecil.

46. Sebab $-A$ dibatasi atas, supremumnya s ada. Untuk a anggota A, $-a\le s$ memberi $a\ge-s$. Jika v batas bawah A, $-v$ batas atas -A sehingga $s\le-v$, atau $v\le-s$. Jadi -s batas bawah terbesar.

47. Untuk setiap n asli positif, n+1 juga anggota sehingga $n+1\le s$; maka $n\le s-1$. Ini menjadikan s-1 batas atas yang lebih kecil daripada s.

48. Pilih n=4000, sebab $1/4000=0.00025<0.0003$.

49. $-3\le-7/3<-2$. Lantai -3, langit-langit -2.

50. Ambil n=200 sehingga $1/n=0.005<0.01$. $na=-34$, maka $m=-33$. Rasional $-33/200=-0.165$ berada di antara keduanya.

51. Contoh $3+\sqrt2/100$. Karena $1<\sqrt2<2$, nilai berada antara 3.01 dan 3.02, sehingga sah. Jumlah rasional dan irasional tetap irasional.

52. $1.41^2=1.9881<2$ dan $1.42^2=2.0164>2$. Maka $1.41<\sqrt2<1.42$.

53. Kerapatan: setiap interval real terbuka memiliki rasional, terbukti dengan lantai dan prinsip Archimedes. Tidak lengkap: himpunan rasional nonnegatif dengan kuadrat kurang dari 2 tidak memiliki supremum dalam rasional.

54. Ya. Tidak kosong dan bukan seluruh rasional, tertutup ke bawah, serta tidak memiliki anggota terbesar karena jika q<3, $(q+3)/2$ rasional dan lebih besar dari q tetapi masih <3.

55. Tidak, karena memiliki anggota terbesar 3. Pilihan konvensi potongan di sini menuntut tidak ada anggota terbesar.

56. Titik 2 adalah anggota semua interval. Lebarnya $1/n$ menjadi lebih kecil daripada toleransi positif apa pun, sehingga titik bersama tunggal 2.

57. Jika x anggota semua, x>0. Pilih $n>1/x$ sehingga $1/n<x$, bertentangan dengan x<1/n.

58. Titik tengah 5/2: kuadrat $25/4>5$, jadi interval [2,5/2]. Titik tengah berikut 9/4: kuadrat $81/16>5$, jadi interval [2,9/4]. Keberadaan akar positif dapat dibuktikan dengan supremum seperti pada akar dua.

59. $[0.3,0.4]$, lalu $[0.37,0.38]$, lalu $[0.375,0.376]$. Ketiganya tertutup, bersarang dan setiap tambahan digit mengurangi lebar dengan faktor 10.

60. Ambil $I_n=[0,1+1/n]$ untuk $n\ge1$. Irisan seluruhnya $[0,1]$: setiap titik di dalamnya diterima; jika $x>1$, pilih n dengan $1/n<x-1$ untuk mengeluarkan x. Lebarnya tidak menyusut ke nol.

## 16. Evaluasi mandiri

Tuliskan aksioma yang dipakai, bedakan definisi dari konsekuensi, serta periksa semua asumsi domain atau tanda. Untuk perkiraan galat, tulis toleransi positif dan ambang yang terbukti cukup.

1. Mulai dari P1–P4, buktikan pencoretan aditif $a+x=a+y\Rightarrow x=y$, lalu gunakan untuk membuktikan $a0=0$ dengan P9.

2. Buktikan hasil kali nol dari P5–P7 dan hasil $a0=0$. Jelaskan perbedaannya dengan pencoretan ketika faktor nol.

3. Dalam $\mathbb F_2$, hitung $1+1,1-0,0-1$, lalu jelaskan mengapa medan terurut tidak mungkin memiliki tabel itu.

4. Buktikan $a^{-1}>0$ jika $a>0$, kemudian turunkan bahwa $0<a<b\Rightarrow1/b<1/a$.

5. Beri batas cukup pada $|x-3|,|y-4|$ agar $|xy-12|<0.08$. Juga beri batas berbeda pada $|x-3|$ agar $|1/x-1/3|<0.01$.

6. Buktikan tidak ada rasional yang kuadratnya 2, lalu jelaskan mengapa itu belum membuktikan adanya real dengan kuadrat 2.

7. Untuk $A=\{x\in\mathbb R:1<x<4\}$, tentukan supremum/infimum dan buktikan tidak ada maksimum/minimum.

8. Buktikan kerapatan rasional pada real dari prinsip Archimedes dan lantai. Beri contoh untuk interval $(0.27,0.28)$.

9. Jelaskan mengapa prinsip Archimedes tidak sama dengan kelengkapan, dan buktikan irasional rapat.

10. Buktikan interval tertutup bersarang yang tidak kosong memiliki titik bersama real dan unik bila lebar dapat dibuat sekecil yang diinginkan. Tunjukkan apa yang gagal pada interval terbuka.

## 17. Pembahasan evaluasi dan audit sumber

1. Tambah $-a$ pada dua ruas dan kelompokkan sehingga $(-a+a)+x=(-a+a)+y$, jadi $x=y$. Selanjutnya $a0=a(0+0)=a0+a0$. Pencoretan aditif memberi $0=a0$.

2. Jika $ab=0$ dan $a=0$, selesai. Jika a nonnol, kalikan dengan $a^{-1}$: $(a^{-1}a)b=a^{-1}0=0$, jadi b=0. Pencoretan faktor nol tidak sah karena inversnya tidak ada dan setiap $0x=0$.

3. Hasilnya 0,1,1. Pada medan terurut, persegi nonnol positif sehingga $1>0$; penjumlahan positif memberi $1+1>0$, yang bertentangan dengan hasil 0.

4. Invers nonnol; jika negatif, $-a^{-1}>0$ dan $a(-a^{-1})=-1>0$, berlawanan dengan $1>0$. Maka invers positif. Karena $ab>0$, kalikan $a<b$ dengan $1/(ab)>0$ untuk memperoleh $1/b<1/a$.

5. Untuk hasil kali $C=|3|+|4|+1=8$. Ambil kedua galat <0.01, sehingga galat hasil kali <0.08. Untuk kebalikan ambil $\min(3/2,0.01\cdot9/2)=0.045$. Galat x yang lebih kecil dari 0.045 menjamin penyebut nonnol dan batas kebalikan.

6. Andaikan $m/n$ paling sederhana dan $m^2=2n^2$. Kuadrat genap memaksa m genap; substitusi memberi n genap, kontradiksi. Bukti ini hanya menolak kandidat rasional. Keberadaan akar real memerlukan kelengkapan atau argumen keberadaan lain, yang diberikan melalui supremum himpunan $\{x\ge0:x^2<2\}$.

7. Supremum 4, infimum 1. Batas 4 dan 1 jelas. Jika $u<4$ kandidat batas atas, bila $u\ge1$, titik $(u+4)/2$ berada di A dan melebihi u; bila u<1 setiap titik A melebihinya. Argumen simetris untuk batas bawah. Kedua ujung tidak anggota, sehingga maksimum/minimum tidak ada.

8. Pilih n asli positif dengan $1/n<b-a$, lalu $m=\lfloor na\rfloor+1$. Maka $na<m\le na+1<nb$, sehingga $a<m/n<b$. Untuk interval tersebut, pilih n=200, $na=54$, m=55, sehingga rasional $55/200=0.275$.

9. Rasional merupakan medan Archimedean tetapi tidak lengkap, misalnya tidak ada supremum rasional bagi himpunan rasional nonnegatif dengan kuadrat kurang dari 2. Untuk interval $(a,b)$, kerapatan rasional memberi $q\in(a-\sqrt2,b-\sqrt2)$. Bilangan $q+\sqrt2$ berada pada $(a,b)$ dan irasional karena jika rasional, pengurangan q membuat akar dua rasional.

10. Ambil $s=\sup\{a_n\}$, ada karena ujung kiri dibatasi $b_1$. Setiap $b_n$ batas atas semua $a_k$ dari syarat bersarang, maka $a_n\le s\le b_n$. Jika dua titik bersama $u<v$, pilih interval berlebar kurang dari $v-u$; kontradiksi. Interval terbuka $(0,1/n)$ tidak memiliki titik bersama: nol terlarang dan setiap positif x akhirnya dikeluarkan.

### Audit cakupan dan sumber

- **PC11.01:** Bagian 1–3 memuat aksioma, definisi, teorema/model, P1–P9, keunikan identitas/invers, pembatalan aditif/multiplikatif, perkalian nol, hasil kali nol, pengurangan/pembagian, distributivitas dan model modulo dua.
- **PC11.02:** Bagian 4–6 memuat aksioma positif P10–P12, trikotomi, transitivitas, penambahan/perkalian ketaksamaan dan pembalikan arah, kuadrat/invers positif, ketidakmungkinan urutan medan pada $\mathbb F_2$ dan kompleks, absolut/segitiga/segitiga terbalik/jarak, serta estimasi toleransi jumlah/hasil kali/kebalikan.
- **PC11.03:** Bagian 7–9 memuat hierarki bilangan, rasional/irasional, bukti celah akar dua di rasional, supremum/infimum dan keunikan, perbedaan maksimum/minimum, kasus kosong/tak berbatas, karakteristik pendekatan, P13 sebagai aksioma real, keberadaan akar dua dari P13 dan gagasan potongan Dedekind.
- **PC11.04:** Bagian 10–12 memuat prinsip Archimedes dari P13 dan bentuk pecahan kecil, keberadaan lantai/langit-langit, perbedaan Archimedean vs lengkap, bukti kerapatan rasional/irasional, pendekatan desimal berhingga, interval bersarang dan keunikan ketika lebar menyusut, pembagian interval serta ide pendekatan Cantor. Bukti umum limit dan kontinuitas tetap pada tahap yang sesuai.
- **Bukti sumber:** R4 Bab 1 hlm. 3–20 (PDF Library 22–39), Bab 2 hlm. 21–35 (PDF 40–54), Bab 8 hlm. 133–143 (PDF 152–162) dibaca ulang. R7 II §2 hlm. 58–72 telah dibaca penuh melalui OCR oleh tim pada pembaruan penelitian, meliputi kerapatan, representasi real, pemotongan dan pendekatan interval. Materi induksi kuat/well-ordering/rekursi dari R4 Bab 2 dialokasikan PC11.05; teorema fungsi kontinu dari Bab 8 dialokasikan Kalkulus I. Tidak dihitung selesai di bab ini.
- 60 latihan dan 10 evaluasi mempunyai 70 pembahasan terpisah. Seluruh contoh dan derivasi ditulis orisinal.
