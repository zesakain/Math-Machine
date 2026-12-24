# Bab 3.2 A — Membalik arah perkalian: faktor yang hilang dan distribusi balik

> **Tujuan:** menemukan faktor monomial atau faktor kelompok yang belum diketahui jika faktor lain diberikan; membagi semua kontribusi polinomial dengan monomial yang sah; menguji hasil dengan perkalian kembali; membedakan hasil bagi angka yang membutuhkan penyebut tak nol dari identitas faktorisasi polinomial yang tetap berlaku pada akar faktornya.

Ini langkah pertama faktorisasi. Kita belum harus menebak sendiri semua faktor dari bentuk jumlah. Pertanyaan kali ini memberi petunjuk berupa satu faktor. Setelah mampu menentukan faktor lain, kita akan belajar memilih faktor terbaik (Bab 3.2 B).

Prasyarat: [Bab 0.2](ch00-02-arithmetic.md) untuk faktor bilangan dan perkalian, [Bab 2.3 A](ch02-03-exponents.md) dan [2.3 B](ch02-03b-integer-powers.md) untuk pangkat serta syarat pembagian, [Bab 3.1 A](ch03-01-polynomials.md) untuk bentuk baku dan derajat polinomial, [3.1 B](ch03-01b-polynomial-products.md) untuk distribusi dan [3.1 D](ch03-01d-structure-evaluation.md) untuk koefisien relatif terhadap suatu kelompok faktor.

**Sumber:** R2 Wade Ellis dan Denny Burzynski, *Elementary Algebra*, revisi koleksi 2009/PDF 2010, §6.2 hlm. 354–357 dan §6.3 hlm. 357–362 (hingga heading berikutnya); tujuan Bab 6 dibaca pada hlm. 353–354 sebagai orientasi.

Seluruh contoh, latihan dan review dibaca; hlm. 356–358, 360–361 dan 401 diperiksa visual, termasuk pecahan, eksponen dengan indeks simbolik, dan ilustrasi pembagian suku demi suku. Bagian jawaban terkait hlm. 400–402 dibaca untuk memastikan peran istilah dan variasi jawaban rasional; audit paket E6/S6 lengkap masih menyusul.

Contoh, bukti, latihan, jawaban serta pembahasan domain dalam Math-Machine merupakan komposisi orisinal. [Register akademik](../../REFERENCES.md#r2).

## 1. Dari dua faktor menuju hasil; dari hasil mencari faktor

Kamu mempunyai 48 kotak pensil. Setiap kotak diisi sama banyak, dan jumlah keseluruhan 576 pensil. Jika jumlah tiap kotak kita lambangkan dengan $q$, maka

```math
48q=576.
```

Untuk mencari $q$, pikirkan kebalikan operasi yang sudah diketahui: $576/48=12$. Jadi 576 dapat ditulis sebagai $48\cdot12$. Model penataan barang menunjukkan intuisi, yaitu mencari potongan yang belum diketahui dari suatu struktur hasil kali. Ia hanya model untuk hitungan diskret; di aljabar, faktor dapat berupa bilangan bertanda, pecahan, atau polinomial.

Bandingkan dua arah berikut.

| Yang diberikan | Yang dicari | Operasi contoh |
|---|---|---|
| Faktor 12 dan 7 | Hasil | $12\cdot7=84$ |
| Hasil 84 dan faktor 12 | Faktor lain | $84/12=7$ |
| Faktor $5x$ dan $(2x-7)$ | Hasil | $10x^2-35x$ |
| Hasil $10x^2-35x$ dan faktor $5x$ | Faktor lain | $2x-7$ setelah pembagian suku demi suku |

Perkalian polinomial di Bab 3.1 B bergerak dari faktor menuju bentuk ekspansi; faktorisasi bergerak dari bentuk ekspansi menuju hasil kali. Karena distribusi adalah kesetaraan, kedua arah sah. Kita tidak mengubah bilangan atau membuang informasi; kita mengubah **representasi** ekspresi. Hasil $10x^2-35x$ dan hasil kali $5x(2x-7)$ memiliki nilai yang sama pada semua real $x$.

### Kartu istilah: faktor, faktorisasi dan hasil bagi

- **Factor** (faktor) berasal dari Latin *factor*, terkait *facere*, berbuat atau menghasilkan. Bentuk pelaku itu memberi intuisi: suatu faktor ikut membentuk hasil kali. Definisi matematis lebih khusus: $F$ adalah faktor $P$ dalam suatu kelas objek apabila terdapat $Q$ dalam kelas tersebut dengan $P=FQ$. Contoh dalam polinomial real, $3x$ adalah faktor dari $6x^2$, karena $Q=2x$ merupakan polinomial. Tetapi $x$ bukan faktor polinomial dari konstanta 2, sebab tidak ada polinomial $Q$ dengan $xQ=2$ pada semua real $x$.
- **Factorization** (faktorisasi): Merriam-Webster menelusuri kata ini melalui *factorize*, bentukan *factor* + *-ize*, ditambah *-ation*. Yang dimaksud dalam bab ini adalah proses menemukan representasi hasil kali yang tepat. $4x^2+12x=4x(x+3)$ adalah faktorisasi. Sebaliknya, distribusi $4x(x+3)=4x^2+12x$ menghasilkan bentuk ekspansi. Istilah “faktorisasi prima” yang telah dipelajari untuk integer adalah konteks khusus, bukan seluruh makna faktorisasi polinomial.
- **Quotient** (hasil bagi): melalui Inggris Pertengahan *quocient* dari Latin *quotiens*, berkaitan dengan pertanyaan berapa kali. Dalam pembagian angka real dengan pembagi nonnol, hasil bagi adalah bilangan unik $q$ yang memenuhi $dq=a$. Contoh $\frac{9}{4}$ adalah hasil bagi 9 dan 4; hasilnya bukan 2 dengan mengabaikan sisa, karena kita menggunakan pembagian real. Pembagian integer bersisa adalah operasi yang terpisah (Bab 0.2).
- **Common factor** (faktor bersama): faktor yang dapat digunakan untuk menulis setiap suku yang dipertimbangkan sebagai hasil kali; istilah dan konteksnya telah dibahas di [Bab 3.1 D](ch03-01d-structure-evaluation.md). Faktor bersama $u$ pada $3u^2-8uv$ sah, tetapi $v$ bukan faktor monomial dari $3u^2$.

Kredit leksikal: [H6](../../REFERENCES.md#h6), [H28](../../REFERENCES.md#h28). Sejarah kata menerangkan nama; hukum distributif dan definisi perkalian memberi landasan matematis.

## 2. Mengapa mencari faktor lain dengan pembagian?

Mulai dengan angka, bukan huruf. Jika $D\ne0$ dan $DQ=P$, maka perkalian kedua ruas dengan $1/D$ memberi

```math
\begin{aligned}
D^{-1}(DQ)&=D^{-1}P\\
(D^{-1}D)Q&=D^{-1}P\\
Q&=P/D.
\end{aligned}
```

Kebalikan $D^{-1}$ ada karena $D$ adalah bilangan real nonnol. Kita tidak dapat melakukan langkah ini saat $D=0$. Jika $D=0$ dan $P\ne0$, sekarang persamaan $0Q=P$ tidak mempunyai solusi angka. Jika $D=P=0$, setiap bilangan $Q$ memenuhi persamaan tersebut, sehingga pembagian $0/0$ tidak menyediakan satu jawaban unik.

### Contoh 1: faktor integer yang bertanda

Hasil kali adalah $-132$; salah satu faktor adalah $11$.

```math
Q=\frac{-132}{11}=-12.
```

Periksa: $11(-12)=-132$.

Jika faktor yang diketahui adalah $-11$, hasil baginya $12$ karena kedua tanda negatif saling meniadakan dalam pembagian. Jika faktor yang diketahui $-11$, tetapi produknya $132$, maka hasil bagi kembali $-12$.

Tanda yang dicari ditentukan oleh persamaan faktor × faktor = hasil, bukan aturan hafalan yang dipakai tanpa memahami operand.

### Contoh 2: pecahan sebagai faktor

Hasil kali $\frac{14}{15}$ memiliki faktor $\frac{7}{10}$.

```math
Q=\frac{14/15}{7/10}
=\frac{14}{15}\cdot\frac{10}{7}
=\frac{4}{3}.
```

Faktor pemeriksaan: $(7/10)(4/3)=28/30=14/15$. Ini sah di bilangan rasional/real. Tidak perlu memaksa $Q$ menjadi bilangan bulat jika kelas yang digunakan memang mengizinkan pecahan.

### Contoh 3: desimal tepat

Hasil $0{,}0924$ dan faktor $-0{,}14$.

```math
Q=\frac{924/10000}{-14/100}=-\frac{33}{50}=-0{,}66.
```

Periksa $(-0{,}14)(-0{,}66)=0{,}0924$. Pada contoh ini desimal diberikan sebagai bilangan tepat, bukan pengukuran yang perlu dibulatkan. Mengganti $-0{,}66$ menjadi $-0{,}7$ akan merusak identitas hasil kali.

**Kredit:** R2 §6.2.2–6.2.4 hlm. 354–355. Kasus pembagi nol dan pembedaan kelas integer/rasional/real dijelaskan kembali sebagai elaborasi dasar aljabar.

## 3. Monomial: cari pengali angka dan sisa pangkat secara terpisah

Monomial bukan hanya angka yang diikuti huruf. Kita menggunakan kelas polinomial dengan koefisien real dan pangkat peubah integer nonnegatif. Monomial nonnol berbentuk

```math
c\,x_1^{m_1}\cdots x_k^{m_k},
\qquad c\ne0,\quad m_i\in\{0,1,2,\ldots\}.
```

Tuliskan monomial produk $P=Cx_1^{p_1}\cdots x_k^{p_k}$ dan monomial faktor yang diberikan $D=dx_1^{r_1}\cdots x_k^{r_k}$, dengan $d,C\ne0$. Suatu peubah yang tidak muncul dianggap memiliki eksponen formal nol dalam catatan koefisien.

Untuk mencari monomial $Q$ dengan $DQ=P$:

1. Koefisiennya harus $C/d$.
2. Untuk setiap peubah $x_i$, jika pangkat yang dicari $s_i$, persamaan eksponennya $r_i+s_i=p_i$.
3. Jadi $s_i=p_i-r_i$.
4. Agar $Q$ menjadi polinomial, semua selisih harus integer nonnegatif.
5. Pastikan dengan perkalian kembali.

Secara formal:

```math
Q=\frac{C}{d}x_1^{p_1-r_1}\cdots x_k^{p_k-r_k}
\quad\text{jika setiap }p_i\geq r_i.
```

Perhatikan arah penalarannya. Kita tidak sedang mengatakan pembagian angka oleh $dx_1^{r_1}\cdots x_k^{r_k}$ boleh dilakukan di semua titik real. Kita sedang **mencocokkan koefisien dan eksponen** dua monomial formal. Jika $Q$ berhasil dibentuk, identitas perkalian $DQ=P$ dapat dicek di semua real. Syarat ekstra untuk ekspresi pecahan dibicarakan di bagian 5.

### Contoh 4: tiga peubah, tanda negatif

Diketahui hasil $-84a^6b^4c^9$ dan faktor $-12a^2bc^7$.

| Komponen | Dari produk | Dari faktor diketahui | Komponen faktor lain |
|---|---:|---:|---:|
| Koefisien | $-84$ | $-12$ | $7$ |
| Pangkat $a$ | 6 | 2 | 4 |
| Pangkat $b$ | 4 | 1 | 3 |
| Pangkat $c$ | 9 | 7 | 2 |

Maka $Q=7a^4b^3c^2$. Pemeriksaan:

```math
(-12a^2bc^7)(7a^4b^3c^2)
=-84a^{2+4}b^{1+3}c^{7+2}
=-84a^6b^4c^9.
```

### Contoh 5: ketika sebagian peubah menghilang

Diberi $P=30r^5s^8t^2$ dan $D=30r^5s^3t^2$. Koefisien yang tersisa 1, pangkat $r$ tersisa nol, $s$ tersisa 5, dan $t$ tersisa nol. Hasil $Q=s^5$. Kita tidak menulis $1r^0s^5t^0$ di bentuk baku. Dalam pembagian angka yang asal tertulis sebagai pecahan, syarat $r,s,t\ne0$ masih berlaku; sebagai identitas produk polinomial, persamaan $30r^5s^3t^2\cdot s^5=30r^5s^8t^2$ juga sah saat satu dari peubah itu nol.

Jika $P=D=9u^4v^2w^3$, faktor lain $Q=1$. Angka 1 adalah faktor yang identitas perkaliannya tidak mengubah polinomial. Dalam konteks angka, $P/D=1$ hanya pada titik evaluasi saat $D\ne0$; jangan menafsirkan $0/0=1$.

### Contoh 6: faktor yang tidak dapat diberikan dalam kelas polinomial

Apakah $12x^3y^2$ merupakan hasil kali $4x^5y$ dan suatu monomial polinomial? Perhitungan koefisien memberi 3; pangkat $x$ memberi $3-5=-2$; pangkat $y$ memberi $2-1=1$. Bentuk hasil bagi angka adalah $3y/x^2$, dengan $x\ne0$ dan, jika benar-benar berasal dari pecahan asli penyebut $4x^5y$, juga $y\ne0$. Eksponen $x$ negatif membuat faktor lain bukan polinomial.

Karena semua monomial polinomial menggunakan pangkat nonnegatif, tidak ada monomial polinomial penyelesaian. Bahkan tidak ada polinomial dengan banyak suku yang dapat menjadi $Q$: setiap suku dalam $DQ$ pasti memiliki pangkat $x$ minimal 5, sedangkan $P$ memiliki pangkat $x$ tepat 3. Hasil bagi rasional dan faktorisasi di kelas polinomial adalah dua pertanyaan berbeda.

**Kredit:** R2 §6.2.4–6.2.6 hlm. 355–357. Pembeda formal dan numerik, syarat semua eksponen nonnegatif, serta kontra-contoh faktor tak sah merupakan elaborasi orisinal.

## 4. Pangkat kelompok dan indeks simbolik

### Perlakukan kelompok sebagai satu bagian dahulu

Saat melihat $(x+4)^6$, jangan langsung membuka enam faktor. Tanyakan apakah kelompok itu juga muncul sebagai faktor yang diberikan. Misalnya

```math
P=35(x+4)^6(x-9)^3,\qquad
D=-5(x+4)^2(x-9).
```

Untuk mencari $Q$, perhatikan dua kelompok tetap terpisah.

- Koefisien: $35/(-5)=-7$.
- Pangkat kelompok $x+4$: $6-2=4$.
- Pangkat kelompok $x-9$: $3-1=2$.

Maka

```math
Q=-7(x+4)^4(x-9)^2.
```

Perkalian kembali memulihkan koefisien 35 dan kedua pangkat asli. Tidak perlu mengembangkan puluhan suku. Jika ini dibaca sebagai pembagian angka, larang $x=-4$ dan $x=9$ di antara lain karena faktor diketahui nol pada titik-titik tersebut. Jika ini identitas polinomial, perkalian kembali berlaku di titik tersebut juga.

### Kelompok dengan tanda yang berlawanan

Dua kelompok yang tampak berbeda dapat berhubungan oleh tanda. Contoh $(4-p)=-(p-4)$. Jadi $(4-p)^3=-(p-4)^3$ sedangkan $(4-p)^4=(p-4)^4$. Jangan menyamakan kelompok sebelum memperhatikan tanda pangkat ganjil dan genap.

Diberi

```math
P=18(4-p)^5(p+6)^2,\qquad
D=6(p-4)^2(p+6).
```

Tulis $P=-18(p-4)^5(p+6)^2$; faktornya $Q=-3(p-4)^3(p+6)$. Pemeriksaan dengan mengalikan bentuk yang telah diseragamkan memberi kembali $-18(p-4)^5(p+6)^2=P$.

Di sini kita menyamakan **isi kelompok**, bukan menyamakan semata-mata bentuk penulisannya. Jika kelompok ternyata berbeda tanpa hubungan tanda sederhana, teknik pangkat kelompok tidak bisa langsung dipakai.

### Indeks yang berupa huruf

Diberikan

```math
P_n=-45a^7 b^{n+2},\qquad D=9a^2b^5.
```

Berapa pangkat $b$ yang tersisa? Selisihnya $(n+2)-5=n-3$. Maka kandidat faktor adalah $-5a^5b^{n-3}$. Tetapi soal ini mempunyai dua syarat:

1. Jika $P_n$ hendak menjadi monomial polinomial, pangkat $n+2$ harus integer nonnegatif.
2. Jika faktor lain juga monomial polinomial, pangkat $n-3$ harus integer nonnegatif.

Bila $n$ integer, kedua syarat terpenuhi tepat ketika $n\geq3$. Saat $n=3$, faktor menjadi $-5a^5$; saat $n=2$, $P_n$ masih polinomial tetapi faktor lain mempunyai pangkat $-1$ pada $b$. Pembagian rasional tetap mungkin pada domain tertentu, tetapi bukan faktor polinomial.

Contoh lain:

```math
P_n=0{,}0036\,x^{3n+2}y^{2n+4}z^5,\qquad
D=0{,}12\,x^{2n+1}y^{n+3}.
```

Koefisien hasil bagi $0{,}0036/0{,}12=0{,}03$. Pangkat tersisa $x^{n+1}y^{n+1}z^5$. Jika $n$ integer, seluruh pangkat dalam produk, faktor diketahui, dan faktor lain nonnegatif untuk $n\geq0$: dari $2n+1\geq0$ sudah didapat $n\geq0$ dalam integer. Jadi $Q_n=0{,}03x^{n+1}y^{n+1}z^5$ untuk keluarga tersebut. Jika memilih $n=2$, perkalian $D Q_n$ memberi $0{,}0036x^8y^8z^5$, tepat sama dengan $P_2$.

Mengapa kita sengaja menyebut integer? Karena pangkat rasional pada Bab 2.3 D mungkin memiliki domain dan makna lain. Menyelesaikan masalah faktorisasi polinomial tidak boleh diam-diam mengubah kelas pangkat menjadi real sembarang.

**Kredit:** R2 §6.2.6 hlm. 356–357 memuat variasi kelompok berulang, koefisien pecahan, indeks simbolik dan desimal. Penyeragaman kelompok yang berlawanan tanda, kondisi indeks yang diperlukan, serta batas klaim polinomial merupakan pendalaman orisinal.

## 5. Identitas formal tidak sama dengan kelonggaran domain

Mari kita pertajam gagasan yang sering membingungkan.

Pertimbangkan dua pernyataan berikut:

```math
\frac{12x^3}{4x}=3x^2
\qquad\text{dan}\qquad
12x^3=(4x)(3x^2).
```

Keduanya berhubungan, tetapi domain pernyataannya berbeda. Pernyataan pertama adalah kesetaraan dua ekspresi angka dan harus dibatasi $x\ne0$ karena penyebutnya $4x$. Pernyataan kedua adalah identitas produk polinomial pada semua real $x$, termasuk $x=0$, sebab $0=0\cdot0$.

Apa yang terjadi saat kita mencari faktor lain dari $12x^3$ jika faktor diketahui $4x$?

- Untuk nilai $x=0$ saja, persamaan angka $0\cdot Q(0)=0$ tidak menentukan nilai $Q(0)$.
- Sebagai masalah mencari satu **polinomial** $Q$ yang berlaku untuk semua $x$, syarat identitas seluruhnya menentukan $Q=3x^2$.

Ini bukan kontradiksi. Kita mencari suatu objek matematis yang sama untuk semua input, bukan memilih faktor yang berbeda sesuka hati untuk setiap input.

### Keunikan dalam kelas polinomial

Andaikan $D$ adalah polinomial tak nol dan terdapat dua polinomial $Q_1,Q_2$ dengan $DQ_1=DQ_2=P$. Kurangkan kedua ruas:

```math
D(Q_1-Q_2)=0.
```

Bila $Q_1-Q_2$ polinomial tak nol, hasil kali dua polinomial tak nol juga tak nol, sebagaimana dibuktikan melalui suku utama pada [Bab 3.1 B](ch03-01b-polynomial-products.md). Maka $Q_1-Q_2$ harus polinomial nol, sehingga $Q_1=Q_2$.

Bukti ini menggunakan sifat polinomial atas bilangan real, bukan mencoret angka yang mungkin nol pada suatu titik. Ia tetap sah walaupun $D$ memiliki akar. Jika $D$ sendiri polinomial nol dan $P$ nol, faktor lain tidak unik; jika $P$ nonnol, tidak ada faktor lainnya.

Untuk memperoleh faktor formal, boleh menggunakan hasil bagi koefisien dan selisih eksponen sebagai **metode penemuan**. Untuk membuktikan identitas, gunakan perkalian kembali dan hukum operasi. Cara itu menjaga pembagian numerik dan faktorisasi tidak tertukar.

### Apakah sama dengan menyelesaikan persamaan?

Persamaan $6x^2-18x=0$ dapat difaktorkan menjadi $6x(x-3)=0$. Faktorisasi menghasilkan identitas $6x^2-18x=6x(x-3)$; menyelesaikan persamaan membutuhkan langkah tambahan hukum produk nol. Nilai $x=0$ dan $x=3$ memenuhi persamaan itu. Jika sejak awal membagi kedua ruas dengan $x$ tanpa menangani $x=0$, salah satu solusi hilang.

Dalam bab ini fokusnya menemukan faktor lain. Contoh tersebut menunjukkan mengapa pembatasan domain berpengaruh terhadap langkah berikutnya, bukan memperkenalkan metode kuadrat lengkap yang belum waktunya.

## 6. Membagi setiap suku polinomial dengan monomial yang diketahui

Kita telah memecahkan masalah $D\cdot Q=P$ saat $P$ satu monomial. Bagaimana jika $P$ adalah jumlah beberapa monomial?

Diberi

```math
P=24u^4-18u^3+30u^2,\qquad D=6u^2.
```

Jika $D$ diketahui sebagai faktor polinomial, kita berharap

```math
(6u^2)(Q_1+Q_2+Q_3)
=(6u^2)Q_1+(6u^2)Q_2+(6u^2)Q_3.
```

Masing-masing kontribusi harus memulihkan satu suku $P$. Berkat distribusi, kita dapat mencari tiga bagian terpisah.

| Suku produk | Koefisien tersisa | Pangkat tersisa | Suku hasil bagi formal |
|---|---:|---:|---|
| $24u^4$ | $24/6=4$ | $4-2=2$ | $4u^2$ |
| $-18u^3$ | $-18/6=-3$ | $3-2=1$ | $-3u$ |
| $30u^2$ | $30/6=5$ | $2-2=0$ | $5$ |

Maka $Q=4u^2-3u+5$. Periksa:

```math
6u^2(4u^2-3u+5)
=24u^4-18u^3+30u^2
=P.
```

**Epistemologi:** untuk angka, pembagian dalam $P/D$ terhadap setiap suku sah jika $D\ne0$, karena mengalikan dengan $1/D$ dapat didistribusikan. Untuk polinomial formal kita mempunyai aturan lebih kuat: setiap suku hasil yang diketahui dapat ditulis sebagai $D Q_i$; sehingga dengan distribusi balik $\sum_i DQ_i=D\sum_iQ_i$, sebuah identitas produk polinomial. Tidak perlu menangguhkan titik nol faktor asal.

### Teorema monomial: semua suku harus dapat dibagi

Misalkan polinomial $P$ ditulis dalam bentuk baku sebagai jumlah berhingga suku tak nol yang bagian peubahnya berbeda, dan $D=dx_1^{r_1}\cdots x_k^{r_k}$ sebuah monomial nonnol. Untuk setiap suku $P$, tulis $c_jx_1^{p_{j1}}\cdots x_k^{p_{jk}}$.

**Klaim:** $D$ merupakan faktor polinomial dari $P$ tepat jika setiap suku tak nol di bentuk baku memiliki $p_{ji}\geq r_i$ untuk semua peubah $i$.

**Arah cukup.** Jika semua selisih pangkat nonnegatif, buat $Q$ dengan koefisien $c_j/d$ dan pangkat $p_{ji}-r_i$. Perkalian kembali secara distributif memulihkan semua suku $P$, sehingga $D$ memang faktor.

**Arah perlu.** Jika $P=DQ$ untuk polinomial $Q$ baku, setiap suku $Q$ memiliki pangkat nonnegatif. Mengalikannya dengan $D$ menambah vektor pangkat tetap $(r_1,\ldots,r_k)$ dan mengalikan koefisien dengan bilangan nonnol.

Dua vektor pangkat berbeda tidak menjadi sama karena ditambahkan vektor yang sama. Jadi tidak ada dua suku yang sebelumnya berbeda menjadi sejenis dan saling meniadakan setelah perkalian monomial. Setiap suku dari $P$ harus mengandung sedikitnya $r_i$ salinan peubah ke-$i$ dalam pengertian eksponen.

Konsekuensinya, jika $P$ tak nol dan $D$ adalah monomial nonnol, jumlah suku tak nol **setelah dinormalisasi** dalam $P$ sama dengan jumlah suku tak nol di $Q$. Bukan berarti jumlah potongan teks sebelum penyederhanaan selalu sama.

Misalnya $9x^3+12x^3-6x=3x(7x^2-2)$. Bentuk tertulis di kiri memuat tiga suku; bentuk bakunya dua suku. Bentuk faktor yang diperoleh mempunyai dua suku di dalam kurung. Jika kita membagi setiap suku sebelum menggabungkan, hasil $3x(3x^2+4x^2-2)$ tetap benar, tetapi bentuk baku lebih ringkas.

Untuk polinomial nol, setiap monomial nonnol membagi nol dengan faktor lain polinomial nol; syarat terhadap suku tak nol terpenuhi otomatis karena tidak ada suku seperti itu.

**Batas koefisien:** bila kelas yang diminta adalah polinomial koefisien real, $d$ cukup nonnol. Bila kelas diminta koefisien integer, setiap $c_j/d$ juga harus integer. Contoh $P=9z+6,D=2$ memiliki faktor lain $\frac92z+3$ dalam polinomial rasional/real, tetapi bukan polinomial koefisien integer. Pertanyaan faktor terbesar integer akan dibahas di 3.2 B.

### Contoh 7: empat suku dan faktor multipeubah

Diketahui

```math
P=28x^6y^4-21x^4y^6+14x^3y^9-35x^3y^2,\qquad
D=7x^3y^2.
```

Alih-alih berulang kali menulis pecahan panjang, catat koefisien dan selisih pangkat pada setiap suku.

1. $28/7=4$, $x^{6-3}=x^3$, $y^{4-2}=y^2$: $4x^3y^2$.
2. $-21/7=-3$, $x^{4-3}=x$, $y^{6-2}=y^4$: $-3xy^4$.
3. $14/7=2$, pangkat $x$ tersisa nol, $y^{9-2}=y^7$: $2y^7$.
4. $-35/7=-5$, kedua pangkat tersisa nol: $-5$.

Jadi

```math
P=7x^3y^2(4x^3y^2-3xy^4+2y^7-5).
```

Cek semua empat suku. Periksa pula jumlah suku kurung, tetapi ingat bahwa jumlah suku hanya pemeriksaan tambahan, bukan bukti bahwa koefisien dan pangkatnya benar.

### Contoh 8: pembagi negatif

Jika $P=-35a^4b^3+20a^3b^2-15a^2b^2$ dan $D=-5a^2b^2$, hasil bagian-bagian adalah

```math
7a^2b,\quad -4a,\quad 3.
```

Maka $P=-5a^2b^2(7a^2b-4a+3)$. Angka 20 positif di produk menjadi koefisien $-4$ di dalam kurung karena kita membagi dengan pengali negatif. Perkalian kembali mengubah tandanya sekali lagi menjadi positif.

Kasus khusus $D=-1$:

```math
-8p^3+7q-12=-1(8p^3-7q+12)=-(8p^3-7q+12).
```

Mengeluarkan tanda negatif membalik **semua** tanda internal, bukan hanya tanda suku pertama. Ini merupakan hukum distributif, bukan aturan baru.

### Contoh 9: faktor yang tidak dapat ditarik

Dapatkah $6x^4+9x+3$ ditulis sebagai $3xQ(x)$ dengan $Q$ polinomial? Suku pertama dan kedua masing-masing mengandung $x$, tetapi konstanta 3 memiliki pangkat $x$ nol. Jika $Q$ polinomial, $3xQ$ harus bernilai nol saat $x=0$, sementara $P(0)=3$. Jadi faktor itu tidak sah. Namun faktor konstan 3 sah: $P=3(2x^4+3x+1)$.

Uji pada $x=0$ merupakan penyangkal yang cukup terhadap klaim universal $P=3xQ$. Uji pada $x=1$ yang kebetulan cocok tidak akan membuktikan faktorisasi.

**Kredit:** R2 §6.3.2–6.3.5 hlm. 357–361, termasuk faktor $\pm1$, faktor numerik, monomial multipeubah dan hasil bagi koefisien pecahan. Masalah dengan suku sejenis di R2 hlm. 360 menunjukkan alasan menyebut bentuk baku. Bukti perlu dan cukup serta kasus nol merupakan perluasan orisinal.

## 7. Prosedur yang dapat dipakai tanpa menebak

Gunakan daftar keputusan ini sampai menjadi kebiasaan:

1. Baca apa yang diminta: pembagian angka, hasil bagi ekspresi dengan domain, atau faktorisasi dalam polinomial.
2. Nyatakan kelas koefisien dan pangkat. Dalam latihan default kita adalah polinomial koefisien real dengan pangkat integer nonnegatif, kecuali disebut lain.
3. Pastikan faktor yang diberikan bukan polinomial nol. Jika nol, bedakan produk nol dengan produk nonnol.
4. Susun produk bentuk baku. Gabungkan dahulu bagian yang sejenis, dan perhatikan bila suku tertinggi membatalkan.
5. Untuk monomial, bagi koefisien dengan koefisien faktor, dan kurangi pangkat peubah satu per satu. Untuk kelompok berulang, identifikasi isi kelompok dan tanda sebelum menggunakan hukum pangkat.
6. Untuk polinomial dengan monomial faktor, lakukan pada **setiap** suku. Jika satu suku baku tidak habis secara formal menjadi polinomial, faktor yang diberikan tidak cocok dengan klaim.
7. Kalikan kembali. Bila hasil perkalian identik dengan bentuk asal, kita memiliki bukti, bukan sekadar perkiraan.
8. Bila soal adalah pecahan angka, pertahankan domain asal walaupun faktor hasil bagi terlihat lebih sederhana.

| Kesalahan | Perbaikan |
|---|---|
| Menjumlahkan eksponen saat mencari faktor lain | Pembagian formal mengurangi pangkat; penjumlahan pangkat terjadi pada pemeriksaan perkalian. |
| Membagi hanya suku pertama | Distribusi berlaku terhadap seluruh jumlah. |
| Menukar tanda pada satu suku saja saat membagi dengan $-1$ | Semua suku terkena pengali negatif. |
| Menganggap $x^0$ sebagai bukti bahwa pembagian angka boleh di $x=0$ | Bedakan faktor formal pangkat nol dan pecahan asal. |
| Memaksakan semua hasil bagi menjadi polinomial | Periksa pangkat nonnegatif; periksa juga jenis koefisien jika koefisien integer diwajibkan. |
| Menganggap hasil kali benar hanya karena satu substitusi cocok | Substitusi satu titik dapat membantu menemukan kesalahan; identitas umum harus dibuktikan dengan distribusi/koefisien. |
| Menyamakan $(a-b)^4$ dengan $(b-a)^3$ sebelum membagi | Isi kelompok boleh diseragamkan melalui tanda, tetapi pangkat dan tanda harus dihitung tepat. |

Bagian berikutnya memperluas masalah: saat faktor yang mungkin belum diketahui, bagaimana memilih faktor bersama terbesar? Untuk sekarang jangan buru-buru menebak faktor terbesar. Pastikan kamu benar-benar mampu menemukan faktor yang hilang, termasuk pada kelompok berpangkat dan semua kontribusi suatu polinomial.

## 8. Latihan bertingkat

Kerjakan kelompok A–G. Untuk soal faktor polinomial, pecahan dalam langkah pembagian suku adalah notasi untuk menemukan faktor formal dengan identitas perkalian kembali. Bila soal secara eksplisit menanyakan hasil bagi angka, catat domain asal. Usahakan menulis setiap langkah selisih eksponen sebelum memakai perhitungan mental.

### A. Faktor lain dalam monomial (koefisien dan pangkat)

Cari faktor polinomial lain dan catat selisih semua eksponen. Gunakan pecahan tepat; soal desimal menggunakan angka tepat. Tampilkan minimal koefisien, bagian peubah dan pemeriksaan.

1. Produk $126$, faktor diketahui $9$. Cari faktor lain.

2. Produk $-168$, faktor diketahui $14$. Cari faktor lain.

3. Produk $225$, faktor diketahui $-15$. Cari faktor lain.

4. Produk $-132$, faktor diketahui $-22$. Cari faktor lain.

5. Produk $96x$, faktor diketahui $12$. Cari faktor lain.

6. Produk $105a$, faktor diketahui $21a$. Cari faktor lain.

7. Produk $63y^{5}$, faktor diketahui $9$. Cari faktor lain.

8. Produk $64z^{7}$, faktor diketahui $8z^{2}$. Cari faktor lain.

9. Produk $84r^{4}s^{3}$, faktor diketahui $7r^{2}$. Cari faktor lain.

10. Produk $95m^{3}n^{8}$, faktor diketahui $5m^{3}$. Cari faktor lain.

11. Produk $-144a^{8}b^{5}c^{2}$, faktor diketahui $12a^{2}b^{3}$. Cari faktor lain.

12. Produk $150x^{7}y^{3}z^{6}$, faktor diketahui $-15yz^{4}$. Cari faktor lain.

13. Produk $-175p^{9}q^{7}r^{5}$, faktor diketahui $-25p^{2}q^{7}r^{2}$. Cari faktor lain.

14. Produk $357a^{18}b^{11}c^{4}d^{8}$, faktor diketahui $21a^{6}b^{3}d^{5}$. Cari faktor lain.

15. Produk $-253u^{7}v^{12}w^{9}$, faktor diketahui $11v^{8}w^{3}$. Cari faktor lain.

16. Produk $88k^{4}l^{2}$, faktor diketahui $8k^{4}l^{2}$. Cari faktor lain.

17. Produk $-99x^{8}y^{3}z^{9}$, faktor diketahui $-99x^{8}y^{3}z^{9}$. Cari faktor lain.

18. Produk $27d$, faktor diketahui $27$. Cari faktor lain.

19. Produk $72a^{2}b^{8}c^{4}$, faktor diketahui $24a^{2}b^{8}c^{3}$. Cari faktor lain.

20. Produk $147h^{2}k^{13}$, faktor diketahui $21hk^{9}$. Cari faktor lain.

21. Produk $\frac{7}{12}x^{7}y^{4}$, faktor diketahui $\frac{7}{3}x^{2}y^{4}$. Cari faktor lain.

22. Produk $-\frac{8}{15}p^{5}q^{2}$, faktor diketahui $\frac{4}{9}p^{5}$. Cari faktor lain.

23. Produk $\frac{11}{18}a^{6}b^{4}$, faktor diketahui $-\frac{11}{6}a^{3}b^{2}$. Cari faktor lain.

24. Produk $\frac{13}{20}v^{5}w^{10}$, faktor diketahui $\frac{7}{10}v^{4}w^{6}$. Cari faktor lain.

25. Produk $-\frac{3}{7}r^{8}$, faktor diketahui $-\frac{6}{5}r^{5}$. Cari faktor lain.

26. Produk $\frac{45}{16}c^{9}d^{7}$, faktor diketahui $\frac{9}{8}c^{4}d^{7}$. Cari faktor lain.

27. Produk $0$, faktor diketahui $-7$. Tentukan faktor lain dalam real.

28. Produk $0{,}0072x^{8}y^{4}$, faktor diketahui $0{,}09x^{2}y^{3}$. Cari faktor lain.

29. Produk $-0{,}0275a^{6}b^{7}c^{2}$, faktor diketahui $0{,}125a^{4}b^{2}$. Cari faktor lain.

30. Produk $0{,}0112r^{4}s^{9}$, faktor diketahui $-0{,}28r^{4}s^{2}$. Cari faktor lain.

31. Produk $-2{,}75t^{3}u^{12}$, faktor diketahui $-0{,}55tu^{10}$. Cari faktor lain.

### B. Faktor kelompok berulang dan tanda berlawanan

Jangan perluas kelompok berpangkat. Cocokkan isi kelompok dan pangkatnya. Jika perlu, ubah kelompok yang terbalik tanda menjadi bentuk yang sama.

32. Produk $21\left(x+7\right)^{4}\left(x-5\right)^{3}$, faktor diketahui $7\left(x+7\right)^{2}$. Temukan faktor lain tanpa membuka pangkat.

33. Produk $32\left(a+4b\right)^{2}\left(a-2b\right)^{7}$, faktor diketahui $4\left(a-2b\right)^{5}$. Temukan faktor lain tanpa membuka pangkat.

34. Produk $-45\left(r+3s\right)^{6}\left(r-4s\right)^{2}$, faktor diketahui $9\left(r+3s\right)^{2}\left(r-4s\right)$. Temukan faktor lain tanpa membuka pangkat.

35. Produk $66\left(p-8\right)^{9}\left(p+3\right)^{8}$, faktor diketahui $-11\left(p-8\right)^{7}\left(p+3\right)^{3}$. Temukan faktor lain tanpa membuka pangkat.

36. Produk $77\left(5u+v\right)^{10}\left(2u-v\right)^{12}$, faktor diketahui $7\left(5u+v\right)^{8}\left(2u-v\right)^{9}$. Temukan faktor lain tanpa membuka pangkat.

37. Produk $36\left(-\left(w+2\right)\right)^{3}\left(w-11\right)^{6}$, faktor diketahui $9\left(w+2\right)^{2}\left(w-11\right)^{2}$. Temukan faktor lain tanpa membuka pangkat.

38. Produk $16\left(x+7\right)\left(x-5\right)$, faktor diketahui $16\left(x-5\right)$. Temukan faktor lain tanpa membuka pangkat.

39. Produk $\left(a+4b\right)^{3}\left(a-2b\right)^{2}$, faktor diketahui $\left(a+4b\right)^{3}\left(a-2b\right)^{2}$. Temukan faktor lain tanpa membuka pangkat.

40. Produk $-10\left(-\left(r+3s\right)\right)^{4}\left(-\left(r-4s\right)\right)^{5}$, faktor diketahui $-5\left(r-4s\right)^{3}\left(-\left(r+3s\right)\right)^{2}$. Temukan faktor lain tanpa membuka pangkat.

41. Produk $\frac{3}{7}\left(p-8\right)^{7}\left(-\left(p+3\right)\right)^{3}$, faktor diketahui $\frac{9}{14}\left(p-8\right)^{5}\left(p+3\right)$. Temukan faktor lain tanpa membuka pangkat.

42. Produk $17\left(w-11\right)^{8}\left(w+2\right)$, faktor diketahui $17\left(w-11\right)^{8}$. Temukan faktor lain tanpa membuka pangkat.

43. Produk $-25\left(5u+v\right)^{3}\left(2u-v\right)^{4}$, faktor diketahui $5\left(5u+v\right)^{3}\left(2u-v\right)^{4}$. Temukan faktor lain tanpa membuka pangkat.

### C. Indeks simbolik dan batas keluarga polinomial

Asumsikan $n$ integer. Nyatakan faktor lain, lalu semua nilai $n$ yang mengizinkan produk, faktor diketahui dan faktor lain semuanya menjadi polinomial. Jika koefisien desimal, perlakukan sebagai tepat.

44. Produk $-56a^{9}b^{n+1}$, faktor diketahui $7a^{3}b^{6}$. Temukan $Q_n$ dan batas integer $n$ untuk ketiga polinomial.

45. Produk $90x^{n+5}y^{2n+1}$, faktor diketahui $-15x^{2}y^{n+7}$. Temukan $Q_n$ dan batas integer $n$ untuk ketiga polinomial.

46. Produk $84u^{3n+2}v^{4n-3}$, faktor diketahui $12u^{n+2}v^{2n+5}$. Temukan $Q_n$ dan batas integer $n$ untuk ketiga polinomial.

47. Produk $0{,}0048x^{4n+1}y^{3n+2}z^{7}$, faktor diketahui $0{,}06x^{2n+1}y^{n+2}$. Temukan $Q_n$ dan batas integer $n$ untuk ketiga polinomial.

48. Produk $-144a^{4n+3}b^{2n+5}c^{n+4}$, faktor diketahui $-12a^{2n}b^{n+6}c^{4}$. Temukan $Q_n$ dan batas integer $n$ untuk ketiga polinomial.

49. Produk $\frac{3}{8}m^{3n+4}y^{2n}$, faktor diketahui $\frac{9}{4}m^{n+2}y^{6}$. Temukan $Q_n$ dan batas integer $n$ untuk ketiga polinomial.

50. Produk $96p^{2n+7}q^{3n+1}r^{4}$, faktor diketahui $24p^{n+5}q^{2n+5}$. Temukan $Q_n$ dan batas integer $n$ untuk ketiga polinomial.

51. Produk $0{,}0175u^{2n+3}v^{3n+5}$, faktor diketahui $0{,}07u^{n+3}v^{n+1}$. Temukan $Q_n$ dan batas integer $n$ untuk ketiga polinomial.

### D. Polinomial dengan faktor numerik yang diketahui

Bagi setiap suku dengan faktor tersebut. Koefisien hasil boleh pecahan tepat, kecuali jika soal meminta integer.

52. Produk $9x+27$, faktor diketahui $3$. Cari faktor lain.

53. Produk $16y-28$, faktor diketahui $4$. Cari faktor lain.

54. Produk $-25a+15$, faktor diketahui $5$. Cari faktor lain.

55. Produk $35b+14$, faktor diketahui $7$. Cari faktor lain.

56. Produk $11r^{2}-22r+33$, faktor diketahui $11$. Cari faktor lain.

57. Produk $21t^{2}+6t-9$, faktor diketahui $3$. Cari faktor lain.

58. Produk $15p^{2}-10p+35$, faktor diketahui $5$. Cari faktor lain.

59. Produk $9h^{2}+21h-15$, faktor diketahui $6$. Cari faktor lain.

60. Produk $14a^{3}+21a^{2}-28a+35$, faktor diketahui $7$. Cari faktor lain.

61. Produk $24x^{3}-18x^{2}+30x-12$, faktor diketahui $6$. Cari faktor lain.

62. Produk $55z^{3}-11z+44$, faktor diketahui $11$. Cari faktor lain.

63. Produk $18q^{4}-27q^{2}+6$, faktor diketahui $-3$. Cari faktor lain.

64. Produk $-42w^{3}+35w-21$, faktor diketahui $-7$. Cari faktor lain.

65. Produk $15p-8q^{2}+12r$, faktor diketahui $-1$. Cari faktor lain.

66. Produk $-17a+9b^{3}-11c^{4}$, faktor diketahui $-1$. Cari faktor lain.

67. Produk $6x^{2}-x+13$, faktor diketahui $-1$. Cari faktor lain.

68. Produk $-8m-9n-5p$, faktor diketahui $-1$. Cari faktor lain.

69. Produk $\frac{5}{9}x^{3}-\frac{10}{27}x+\frac{25}{18}$, faktor diketahui $\frac{5}{6}$. Cari faktor lain.

### E. Polinomial dengan faktor monomial peubah

Gunakan satu baris per suku, kurangi eksponen dan cek hasil. Sebagian polinomial mula-mula belum baku.

70. Produk $15a^{2}+40a$, faktor diketahui $5a$. Cari faktor lain.

71. Produk $36b^{2}-28b$, faktor diketahui $4b$. Cari faktor lain.

72. Produk $32x^{2}-40x$, faktor diketahui $-8x$. Cari faktor lain.

73. Produk $63y^{3}+27y$, faktor diketahui $9y$. Cari faktor lain.

74. Produk $24r^{5}-16r^{4}+40r^{2}$, faktor diketahui $8r^{2}$. Cari faktor lain.

75. Produk $25m^{4}-15m^{2}+10m$, faktor diketahui $5m$. Cari faktor lain.

76. Produk $77n^{6}-55n^{5}+44n^{3}+33n^{2}$, faktor diketahui $11n^{2}$. Cari faktor lain.

77. Produk $36x^{9}-30x^{6}+24x^{2}$, faktor diketahui $6x^{2}$. Cari faktor lain.

78. Produk $12a^{7}+18a^{7}-9a^{5}+15a^{2}$, faktor diketahui $3a^{2}$. Cari faktor lain.

79. Produk $20b^{6}-20b^{6}+4b^{2}$, faktor diketahui $4b^{2}$. Cari faktor lain.

80. Produk $18x^{5}y^{4}+24x^{3}y^{5}$, faktor diketahui $6x^{3}y^{4}$. Cari faktor lain.

81. Produk $28a^{4}b^{5}-42a^{3}b^{6}$, faktor diketahui $14a^{3}b^{5}$. Cari faktor lain.

82. Produk $36x^{6}y^{8}z^{7}+48x^{3}y^{7}z^{4}-60x^{4}y^{5}z^{6}$, faktor diketahui $12x^{3}y^{5}z^{4}$. Cari faktor lain.

83. Produk $21a^{7}b^{6}c^{4}-35a^{6}b^{8}c^{5}+49a^{5}b^{4}c^{7}+14a^{5}b^{4}c^{4}$, faktor diketahui $7a^{5}b^{4}c^{4}$. Cari faktor lain.

84. Produk $9p^{5}q^{2}-3p^{2}+12p$, faktor diketahui $3p$. Cari faktor lain.

85. Produk $18h^{4}k^{3}-24h^{6}k+6h^{2}k+12hk$, faktor diketahui $6hk$. Cari faktor lain.

86. Produk $27a^{4}b^{6}-45a^{2}b^{3}+9a^{2}b^{2}$, faktor diketahui $-9a^{2}b^{2}$. Cari faktor lain.

87. Produk $-16x^{4}y^{2}-24x^{2}y^{5}+40x^{2}y^{2}$, faktor diketahui $-8x^{2}y^{2}$. Cari faktor lain.

88. Produk $39t^{3}u^{12}-26t^{5}u^{7}+13tu^{6}$, faktor diketahui $13tu^{6}$. Cari faktor lain.

89. Produk $3x^{7}-11x^{6}+19x^{3}-2x^{2}$, faktor diketahui $x^{2}$. Cari faktor lain.

90. Produk $\frac{7}{12}p^{5}q^{4}-\frac{14}{9}p^{3}q^{2}+\frac{21}{8}p^{3}q$, faktor diketahui $\frac{7}{6}p^{3}q$. Cari faktor lain.

91. Produk $30x^{7}y^{2}+18x^{6}y^{5}-12x^{4}y^{2}$, faktor diketahui $-6x^{4}y^{2}$. Cari faktor lain.

92. Produk $8a^{8}b^{3}c^{12}-16a^{7}b^{5}c^{8}+24a^{5}b^{4}c^{6}-32a^{5}b^{2}c^{5}$, faktor diketahui $8a^{5}b^{2}c^{5}$. Cari faktor lain.

93. Produk $4u^{3}-4u^{3}$, faktor diketahui $2u$. Cari faktor lain.

### F. Diagnosis kelas dan domain

Jawablah dengan alasan: periksa apakah faktor diketahui benar-benar merupakan faktor polinomial, domain pecahan atau kasus pembagi nol.

94. Apakah $5x^3$ faktor polinomial dari $15x^2$? Jika bukan, tulis hasil bagi rasional dengan domain asal.

95. Carilah faktor lain $Q$ sehingga $9y^2Q=9y$ dalam kelas polinomial, atau jelaskan bahwa tidak ada.

96. Apakah $4x^2y$ faktor polinomial dari $12x^4y^3+8x^2$?

97. Tentukan domain asli $\frac{15u^3v}{5uv}$ dan tulis hasilnya. Apakah $5uv(3u^2)=15u^3v$ juga benar saat $u=0$?

98. Apakah polinomial nol memiliki faktor lain yang unik ketika faktor diketahui $7a^2$?

99. Apakah $0$ faktor polinomial yang dapat digunakan untuk mencari faktor lain dari $0$ secara unik?

100. Carilah faktor lain dalam persamaan polinomial $0Q=8x^2-1$.

101. Apakah $5$ faktor dari $12x+20$ dalam polinomial real? Bagaimana dalam kelas koefisien integer?

102. Temanmu membagi kedua ruas $4x(x-6)=0$ dengan $x$ dan menyatakan solusi hanya 6. Apa yang keliru?

103. Tunjukkan contoh faktorisasi dengan jumlah suku tertulis berbeda sebelum dan setelah di dalam kurung.

### G. Review kumulatif

Ulangi tujuh keterampilan review sumber §§6.2.7 dan 6.3.6; pertahankan domain jika ada.

104. Sederhanakan $(p^3q^0r^5)^4$ pada domain angka asal.

105. Tentukan nilai $-\{-[-(-|{-11}|)]\}$.

106. Ekspansikan $(3x-9)^2$.

107. Berapa koefisien relatif terhadap $7x^2$ dalam $35x^4y^6$?

108. Ekspansikan $(5w-7)^2$.

109. Selesaikan $3(2t-5)-2t=9$.

110. Produk $42m^6n^5$, faktor diketahui $7m^2n^3$. Cari faktor lain.

## 9. Pembahasan latihan

Jangan baca sebelum menyelesaikan latihan. Bentuk kurung yang setara tetap benar, walaupun urutan suku berbeda. Kunci berikut mempertahankan pecahan tepat dan menjelaskan cara memulihkan produk, sehingga kamu dapat mendeteksi faktor yang terlewat atau kesalahan tanda. Selalu pertahankan kondisi domain jika objek awal adalah pembagian angka.

### A. Faktor lain dalam monomial (koefisien dan pangkat)

1. Koefisien $126/9=14$. Faktor lain $Q=14$. Cek produk $9\left(14\right)=126$.

2. Koefisien $-168/14=-12$. Faktor lain $Q=-12$. Cek produk $14\left(-12\right)=-168$.

3. Koefisien $225/(-15)=-15$. Faktor lain $Q=-15$. Cek produk $-15\left(-15\right)=225$.

4. Koefisien $-132/(-22)=6$. Faktor lain $Q=6$. Cek produk $-22\left(6\right)=-132$.

5. Koefisien $96/12=8$; selisih pangkat $x:1-0=1$. Faktor lain $Q=8x$. Cek produk $12\left(8x\right)=96x$.

6. Koefisien $105/21=5$; selisih pangkat $a:1-1=0$. Faktor lain $Q=5$. Cek produk $21a\left(5\right)=105a$.

7. Koefisien $63/9=7$; selisih pangkat $y:5-0=5$. Faktor lain $Q=7y^{5}$. Cek produk $9\left(7y^{5}\right)=63y^{5}$.

8. Koefisien $64/8=8$; selisih pangkat $z:7-2=5$. Faktor lain $Q=8z^{5}$. Cek produk $8z^{2}\left(8z^{5}\right)=64z^{7}$.

9. Koefisien $84/7=12$; selisih pangkat $r:4-2=2$, $s:3-0=3$. Faktor lain $Q=12r^{2}s^{3}$. Cek produk $7r^{2}\left(12r^{2}s^{3}\right)=84r^{4}s^{3}$.

10. Koefisien $95/5=19$; selisih pangkat $m:3-3=0$, $n:8-0=8$. Faktor lain $Q=19n^{8}$. Cek produk $5m^{3}\left(19n^{8}\right)=95m^{3}n^{8}$.

11. Koefisien $-144/12=-12$; selisih pangkat $a:8-2=6$, $b:5-3=2$, $c:2-0=2$. Faktor lain $Q=-12a^{6}b^{2}c^{2}$. Cek produk $12a^{2}b^{3}\left(-12a^{6}b^{2}c^{2}\right)=-144a^{8}b^{5}c^{2}$.

12. Koefisien $150/(-15)=-10$; selisih pangkat $x:7-0=7$, $y:3-1=2$, $z:6-4=2$. Faktor lain $Q=-10x^{7}y^{2}z^{2}$. Cek produk $-15yz^{4}\left(-10x^{7}y^{2}z^{2}\right)=150x^{7}y^{3}z^{6}$.

13. Koefisien $-175/(-25)=7$; selisih pangkat $p:9-2=7$, $q:7-7=0$, $r:5-2=3$. Faktor lain $Q=7p^{7}r^{3}$. Cek produk $-25p^{2}q^{7}r^{2}\left(7p^{7}r^{3}\right)=-175p^{9}q^{7}r^{5}$.

14. Koefisien $357/21=17$; selisih pangkat $a:18-6=12$, $b:11-3=8$, $c:4-0=4$, $d:8-5=3$. Faktor lain $Q=17a^{12}b^{8}c^{4}d^{3}$. Cek produk $21a^{6}b^{3}d^{5}\left(17a^{12}b^{8}c^{4}d^{3}\right)=357a^{18}b^{11}c^{4}d^{8}$.

15. Koefisien $-253/11=-23$; selisih pangkat $u:7-0=7$, $v:12-8=4$, $w:9-3=6$. Faktor lain $Q=-23u^{7}v^{4}w^{6}$. Cek produk $11v^{8}w^{3}\left(-23u^{7}v^{4}w^{6}\right)=-253u^{7}v^{12}w^{9}$.

16. Koefisien $88/8=11$; selisih pangkat $k:4-4=0$, $l:2-2=0$. Faktor lain $Q=11$. Cek produk $8k^{4}l^{2}\left(11\right)=88k^{4}l^{2}$.

17. Koefisien $-99/(-99)=1$; selisih pangkat $x:8-8=0$, $y:3-3=0$, $z:9-9=0$. Faktor lain $Q=1$. Cek produk $-99x^{8}y^{3}z^{9}\left(1\right)=-99x^{8}y^{3}z^{9}$.

18. Koefisien $27/27=1$; selisih pangkat $d:1-0=1$. Faktor lain $Q=d$. Cek produk $27\left(d\right)=27d$.

19. Koefisien $72/24=3$; selisih pangkat $a:2-2=0$, $b:8-8=0$, $c:4-3=1$. Faktor lain $Q=3c$. Cek produk $24a^{2}b^{8}c^{3}\left(3c\right)=72a^{2}b^{8}c^{4}$.

20. Koefisien $147/21=7$; selisih pangkat $h:2-1=1$, $k:13-9=4$. Faktor lain $Q=7hk^{4}$. Cek produk $21hk^{9}\left(7hk^{4}\right)=147h^{2}k^{13}$.

21. Koefisien $\frac{7}{12}/(\frac{7}{3})=\frac{1}{4}$; selisih pangkat $x:7-2=5$, $y:4-4=0$. Faktor lain $Q=\frac{1}{4}x^{5}$. Cek produk $\frac{7}{3}x^{2}y^{4}\left(\frac{1}{4}x^{5}\right)=\frac{7}{12}x^{7}y^{4}$.

22. Koefisien $-\frac{8}{15}/(\frac{4}{9})=-\frac{6}{5}$; selisih pangkat $p:5-5=0$, $q:2-0=2$. Faktor lain $Q=-\frac{6}{5}q^{2}$. Cek produk $\frac{4}{9}p^{5}\left(-\frac{6}{5}q^{2}\right)=-\frac{8}{15}p^{5}q^{2}$.

23. Koefisien $\frac{11}{18}/(-\frac{11}{6})=-\frac{1}{3}$; selisih pangkat $a:6-3=3$, $b:4-2=2$. Faktor lain $Q=-\frac{1}{3}a^{3}b^{2}$. Cek produk $-\frac{11}{6}a^{3}b^{2}\left(-\frac{1}{3}a^{3}b^{2}\right)=\frac{11}{18}a^{6}b^{4}$.

24. Koefisien $\frac{13}{20}/(\frac{7}{10})=\frac{13}{14}$; selisih pangkat $v:5-4=1$, $w:10-6=4$. Faktor lain $Q=\frac{13}{14}vw^{4}$. Cek produk $\frac{7}{10}v^{4}w^{6}\left(\frac{13}{14}vw^{4}\right)=\frac{13}{20}v^{5}w^{10}$.

25. Koefisien $-\frac{3}{7}/(-\frac{6}{5})=\frac{5}{14}$; selisih pangkat $r:8-5=3$. Faktor lain $Q=\frac{5}{14}r^{3}$. Cek produk $-\frac{6}{5}r^{5}\left(\frac{5}{14}r^{3}\right)=-\frac{3}{7}r^{8}$.

26. Koefisien $\frac{45}{16}/(\frac{9}{8})=\frac{5}{2}$; selisih pangkat $c:9-4=5$, $d:7-7=0$. Faktor lain $Q=\frac{5}{2}c^{5}$. Cek produk $\frac{9}{8}c^{4}d^{7}\left(\frac{5}{2}c^{5}\right)=\frac{45}{16}c^{9}d^{7}$.

27. $0/(-7)=0$, dan $(-7)0=0$.

28. Koefisien $\frac{9}{1250}/(\frac{9}{100})=\frac{2}{25}$; selisih pangkat $x:8-2=6$, $y:4-3=1$. Faktor lain $Q=\frac{2}{25}x^{6}y$. Cek produk $0{,}09x^{2}y^{3}\left(\frac{2}{25}x^{6}y\right)=\frac{9}{1250}x^{8}y^{4}$.

29. Koefisien $-\frac{11}{400}/(\frac{1}{8})=-\frac{11}{50}$; selisih pangkat $a:6-4=2$, $b:7-2=5$, $c:2-0=2$. Faktor lain $Q=-\frac{11}{50}a^{2}b^{5}c^{2}$. Cek produk $0{,}125a^{4}b^{2}\left(-\frac{11}{50}a^{2}b^{5}c^{2}\right)=-\frac{11}{400}a^{6}b^{7}c^{2}$.

30. Koefisien $\frac{7}{625}/(-\frac{7}{25})=-\frac{1}{25}$; selisih pangkat $r:4-4=0$, $s:9-2=7$. Faktor lain $Q=-\frac{1}{25}s^{7}$. Cek produk $-0{,}28r^{4}s^{2}\left(-\frac{1}{25}s^{7}\right)=\frac{7}{625}r^{4}s^{9}$.

31. Koefisien $-\frac{11}{4}/(-\frac{11}{20})=5$; selisih pangkat $t:3-1=2$, $u:12-10=2$. Faktor lain $Q=5t^{2}u^{2}$. Cek produk $-0{,}55tu^{10}\left(5t^{2}u^{2}\right)=-\frac{11}{4}t^{3}u^{12}$.

### B. Faktor kelompok berulang dan tanda berlawanan

32. Koefisien setelah penyeragaman tanda: $21/7=3$. Pangkat sisa: $\left(x+7\right):4-2=2$, $\left(x-5\right):3-0=3$. Faktor lain $Q=3\left(x+7\right)^{2}\left(x-5\right)^{3}$. Cek: perkalian faktor diketahui dengan $Q$ mengembalikan koefisien dan pangkat setelah penyeragaman tanda.

33. Koefisien setelah penyeragaman tanda: $32/4=8$. Pangkat sisa: $\left(a+4b\right):2-0=2$, $\left(a-2b\right):7-5=2$. Faktor lain $Q=8\left(a+4b\right)^{2}\left(a-2b\right)^{2}$. Cek: perkalian faktor diketahui dengan $Q$ mengembalikan koefisien dan pangkat setelah penyeragaman tanda.

34. Koefisien setelah penyeragaman tanda: $-45/9=-5$. Pangkat sisa: $\left(r+3s\right):6-2=4$, $\left(r-4s\right):2-1=1$. Faktor lain $Q=-5\left(r+3s\right)^{4}\left(r-4s\right)$. Cek: perkalian faktor diketahui dengan $Q$ mengembalikan koefisien dan pangkat setelah penyeragaman tanda.

35. Koefisien setelah penyeragaman tanda: $66/(-11)=-6$. Pangkat sisa: $\left(p-8\right):9-7=2$, $\left(p+3\right):8-3=5$. Faktor lain $Q=-6\left(p-8\right)^{2}\left(p+3\right)^{5}$. Cek: perkalian faktor diketahui dengan $Q$ mengembalikan koefisien dan pangkat setelah penyeragaman tanda.

36. Koefisien setelah penyeragaman tanda: $77/7=11$. Pangkat sisa: $\left(5u+v\right):10-8=2$, $\left(2u-v\right):12-9=3$. Faktor lain $Q=11\left(5u+v\right)^{2}\left(2u-v\right)^{3}$. Cek: perkalian faktor diketahui dengan $Q$ mengembalikan koefisien dan pangkat setelah penyeragaman tanda.

37. Gunakan $(-U)^j=(-1)^j U^j$ sebelum menghitung. Koefisien setelah penyeragaman tanda: $-36/9=-4$. Pangkat sisa: $\left(w+2\right):3-2=1$, $\left(w-11\right):6-2=4$. Faktor lain $Q=-4\left(w+2\right)\left(w-11\right)^{4}$. Cek: perkalian faktor diketahui dengan $Q$ mengembalikan koefisien dan pangkat setelah penyeragaman tanda.

38. Koefisien setelah penyeragaman tanda: $16/16=1$. Pangkat sisa: $\left(x+7\right):1-0=1$, $\left(x-5\right):1-1=0$. Faktor lain $Q=\left(x+7\right)$. Cek: perkalian faktor diketahui dengan $Q$ mengembalikan koefisien dan pangkat setelah penyeragaman tanda.

39. Koefisien setelah penyeragaman tanda: $1/1=1$. Pangkat sisa: $\left(a+4b\right):3-3=0$, $\left(a-2b\right):2-2=0$. Faktor lain $Q=1$. Cek: perkalian faktor diketahui dengan $Q$ mengembalikan koefisien dan pangkat setelah penyeragaman tanda.

40. Gunakan $(-U)^j=(-1)^j U^j$ sebelum menghitung. Koefisien setelah penyeragaman tanda: $10/(-5)=-2$. Pangkat sisa: $\left(r+3s\right):4-2=2$, $\left(r-4s\right):5-3=2$. Faktor lain $Q=-2\left(r+3s\right)^{2}\left(r-4s\right)^{2}$. Cek: perkalian faktor diketahui dengan $Q$ mengembalikan koefisien dan pangkat setelah penyeragaman tanda.

41. Gunakan $(-U)^j=(-1)^j U^j$ sebelum menghitung. Koefisien setelah penyeragaman tanda: $-\frac{3}{7}/(\frac{9}{14})=-\frac{2}{3}$. Pangkat sisa: $\left(p-8\right):7-5=2$, $\left(p+3\right):3-1=2$. Faktor lain $Q=-\frac{2}{3}\left(p-8\right)^{2}\left(p+3\right)^{2}$. Cek: perkalian faktor diketahui dengan $Q$ mengembalikan koefisien dan pangkat setelah penyeragaman tanda.

42. Koefisien setelah penyeragaman tanda: $17/17=1$. Pangkat sisa: $\left(w+2\right):1-0=1$, $\left(w-11\right):8-8=0$. Faktor lain $Q=\left(w+2\right)$. Cek: perkalian faktor diketahui dengan $Q$ mengembalikan koefisien dan pangkat setelah penyeragaman tanda.

43. Koefisien setelah penyeragaman tanda: $-25/5=-5$. Pangkat sisa: $\left(5u+v\right):3-3=0$, $\left(2u-v\right):4-4=0$. Faktor lain $Q=-5$. Cek: perkalian faktor diketahui dengan $Q$ mengembalikan koefisien dan pangkat setelah penyeragaman tanda.

### C. Indeks simbolik dan batas keluarga polinomial

44. Koefisien $-56/7=-8$. Selisih pangkat $a:(9)-(3)=6$, $b:(n+1)-(6)=n-5$. Faktor lain $-8a^{6}b^{n-5}$. Syarat pangkat: $n+1\geq0\Rightarrow n\geq-1$ (untuk bilangan bulat), $n-5\geq0\Rightarrow n\geq5$ (untuk bilangan bulat). Irisannya $n\geq5$. Perkalian kembali menjumlahkan pangkat sehingga memulihkan indeks awal.

45. Koefisien $90/(-15)=-6$. Selisih pangkat $x:(n+5)-(2)=n+3$, $y:(2n+1)-(n+7)=n-6$. Faktor lain $-6x^{n+3}y^{n-6}$. Syarat pangkat: $n+5\geq0\Rightarrow n\geq-5$ (untuk bilangan bulat), $2n+1\geq0\Rightarrow n\geq0$ (untuk bilangan bulat), $n+7\geq0\Rightarrow n\geq-7$ (untuk bilangan bulat), $n-6\geq0\Rightarrow n\geq6$ (untuk bilangan bulat), $n+3\geq0\Rightarrow n\geq-3$ (untuk bilangan bulat). Irisannya $n\geq6$. Perkalian kembali menjumlahkan pangkat sehingga memulihkan indeks awal.

46. Koefisien $84/12=7$. Selisih pangkat $u:(3n+2)-(n+2)=2n$, $v:(4n-3)-(2n+5)=2n-8$. Faktor lain $7u^{2n}v^{2n-8}$. Syarat pangkat: $3n+2\geq0\Rightarrow n\geq0$ (untuk bilangan bulat), $4n-3\geq0\Rightarrow n\geq1$ (untuk bilangan bulat), $n+2\geq0\Rightarrow n\geq-2$ (untuk bilangan bulat), $2n+5\geq0\Rightarrow n\geq-2$ (untuk bilangan bulat), $2n-8\geq0\Rightarrow n\geq4$ (untuk bilangan bulat), $2n\geq0\Rightarrow n\geq0$ (untuk bilangan bulat). Irisannya $n\geq4$. Perkalian kembali menjumlahkan pangkat sehingga memulihkan indeks awal.

47. Koefisien $\frac{3}{625}/(\frac{3}{50})=\frac{2}{25}$. Selisih pangkat $x:(4n+1)-(2n+1)=2n$, $y:(3n+2)-(n+2)=2n$, $z:(7)-(0)=7$. Faktor lain $\frac{2}{25}x^{2n}y^{2n}z^{7}$. Syarat pangkat: $4n+1\geq0\Rightarrow n\geq0$ (untuk bilangan bulat), $3n+2\geq0\Rightarrow n\geq0$ (untuk bilangan bulat), $2n+1\geq0\Rightarrow n\geq0$ (untuk bilangan bulat), $n+2\geq0\Rightarrow n\geq-2$ (untuk bilangan bulat), $2n\geq0\Rightarrow n\geq0$ (untuk bilangan bulat). Irisannya $n\geq0$. Perkalian kembali menjumlahkan pangkat sehingga memulihkan indeks awal.

48. Koefisien $-144/(-12)=12$. Selisih pangkat $a:(4n+3)-(2n)=2n+3$, $b:(2n+5)-(n+6)=n-1$, $c:(n+4)-(4)=n$. Faktor lain $12a^{2n+3}b^{n-1}c^{n}$. Syarat pangkat: $4n+3\geq0\Rightarrow n\geq0$ (untuk bilangan bulat), $2n+5\geq0\Rightarrow n\geq-2$ (untuk bilangan bulat), $n+4\geq0\Rightarrow n\geq-4$ (untuk bilangan bulat), $2n\geq0\Rightarrow n\geq0$ (untuk bilangan bulat), $n+6\geq0\Rightarrow n\geq-6$ (untuk bilangan bulat), $n\geq0\Rightarrow n\geq0$ (untuk bilangan bulat), $n-1\geq0\Rightarrow n\geq1$ (untuk bilangan bulat), $2n+3\geq0\Rightarrow n\geq-1$ (untuk bilangan bulat). Irisannya $n\geq1$. Perkalian kembali menjumlahkan pangkat sehingga memulihkan indeks awal.

49. Koefisien $\frac{3}{8}/(\frac{9}{4})=\frac{1}{6}$. Selisih pangkat $m:(3n+4)-(n+2)=2n+2$, $n:(0)-(0)=0$, $y:(2n)-(6)=2n-6$. Faktor lain $\frac{1}{6}m^{2n+2}y^{2n-6}$. Syarat pangkat: $3n+4\geq0\Rightarrow n\geq-1$ (untuk bilangan bulat), $2n\geq0\Rightarrow n\geq0$ (untuk bilangan bulat), $n+2\geq0\Rightarrow n\geq-2$ (untuk bilangan bulat), $2n-6\geq0\Rightarrow n\geq3$ (untuk bilangan bulat), $2n+2\geq0\Rightarrow n\geq-1$ (untuk bilangan bulat). Irisannya $n\geq3$. Perkalian kembali menjumlahkan pangkat sehingga memulihkan indeks awal.

50. Koefisien $96/24=4$. Selisih pangkat $p:(2n+7)-(n+5)=n+2$, $q:(3n+1)-(2n+5)=n-4$, $r:(4)-(0)=4$. Faktor lain $4p^{n+2}q^{n-4}r^{4}$. Syarat pangkat: $2n+7\geq0\Rightarrow n\geq-3$ (untuk bilangan bulat), $3n+1\geq0\Rightarrow n\geq0$ (untuk bilangan bulat), $n+5\geq0\Rightarrow n\geq-5$ (untuk bilangan bulat), $2n+5\geq0\Rightarrow n\geq-2$ (untuk bilangan bulat), $n-4\geq0\Rightarrow n\geq4$ (untuk bilangan bulat), $n+2\geq0\Rightarrow n\geq-2$ (untuk bilangan bulat). Irisannya $n\geq4$. Perkalian kembali menjumlahkan pangkat sehingga memulihkan indeks awal.

51. Koefisien $\frac{7}{400}/(\frac{7}{100})=\frac{1}{4}$. Selisih pangkat $u:(2n+3)-(n+3)=n$, $v:(3n+5)-(n+1)=2n+4$. Faktor lain $\frac{1}{4}u^{n}v^{2n+4}$. Syarat pangkat: $2n+3\geq0\Rightarrow n\geq-1$ (untuk bilangan bulat), $3n+5\geq0\Rightarrow n\geq-1$ (untuk bilangan bulat), $n+3\geq0\Rightarrow n\geq-3$ (untuk bilangan bulat), $n+1\geq0\Rightarrow n\geq-1$ (untuk bilangan bulat), $2n+4\geq0\Rightarrow n\geq-2$ (untuk bilangan bulat), $n\geq0\Rightarrow n\geq0$ (untuk bilangan bulat). Irisannya $n\geq0$. Perkalian kembali menjumlahkan pangkat sehingga memulihkan indeks awal.

### D. Polinomial dengan faktor numerik yang diketahui

52. Bagi setiap suku secara formal: $\frac{9x}{3}=3x$, $\frac{27}{3}=9$. Faktor lain $Q=3x+9$. Cek produk $3\left(3x+9\right)=9x+27$.

53. Bagi setiap suku secara formal: $\frac{16y}{4}=4y$, $\frac{-28}{4}=-7$. Faktor lain $Q=4y-7$. Cek produk $4\left(4y-7\right)=16y-28$.

54. Bagi setiap suku secara formal: $\frac{-25a}{5}=-5a$, $\frac{15}{5}=3$. Faktor lain $Q=-5a+3$. Cek produk $5\left(-5a+3\right)=-25a+15$.

55. Bagi setiap suku secara formal: $\frac{35b}{7}=5b$, $\frac{14}{7}=2$. Faktor lain $Q=5b+2$. Cek produk $7\left(5b+2\right)=35b+14$.

56. Bagi setiap suku secara formal: $\frac{11r^{2}}{11}=r^{2}$, $\frac{-22r}{11}=-2r$, $\frac{33}{11}=3$. Faktor lain $Q=r^{2}-2r+3$. Cek produk $11\left(r^{2}-2r+3\right)=11r^{2}-22r+33$.

57. Bagi setiap suku secara formal: $\frac{21t^{2}}{3}=7t^{2}$, $\frac{6t}{3}=2t$, $\frac{-9}{3}=-3$. Faktor lain $Q=7t^{2}+2t-3$. Cek produk $3\left(7t^{2}+2t-3\right)=21t^{2}+6t-9$.

58. Bagi setiap suku secara formal: $\frac{15p^{2}}{5}=3p^{2}$, $\frac{-10p}{5}=-2p$, $\frac{35}{5}=7$. Faktor lain $Q=3p^{2}-2p+7$. Cek produk $5\left(3p^{2}-2p+7\right)=15p^{2}-10p+35$.

59. Bagi setiap suku secara formal: $\frac{9h^{2}}{6}=\frac{3}{2}h^{2}$, $\frac{21h}{6}=\frac{7}{2}h$, $\frac{-15}{6}=-\frac{5}{2}$. Faktor lain $Q=\frac{3}{2}h^{2}+\frac{7}{2}h-\frac{5}{2}$. Cek produk $6\left(\frac{3}{2}h^{2}+\frac{7}{2}h-\frac{5}{2}\right)=9h^{2}+21h-15$.

60. Bagi setiap suku secara formal: $\frac{14a^{3}}{7}=2a^{3}$, $\frac{21a^{2}}{7}=3a^{2}$, $\frac{-28a}{7}=-4a$, $\frac{35}{7}=5$. Faktor lain $Q=2a^{3}+3a^{2}-4a+5$. Cek produk $7\left(2a^{3}+3a^{2}-4a+5\right)=14a^{3}+21a^{2}-28a+35$.

61. Bagi setiap suku secara formal: $\frac{24x^{3}}{6}=4x^{3}$, $\frac{-18x^{2}}{6}=-3x^{2}$, $\frac{30x}{6}=5x$, $\frac{-12}{6}=-2$. Faktor lain $Q=4x^{3}-3x^{2}+5x-2$. Cek produk $6\left(4x^{3}-3x^{2}+5x-2\right)=24x^{3}-18x^{2}+30x-12$.

62. Bagi setiap suku secara formal: $\frac{55z^{3}}{11}=5z^{3}$, $\frac{-11z}{11}=-z$, $\frac{44}{11}=4$. Faktor lain $Q=5z^{3}-z+4$. Cek produk $11\left(5z^{3}-z+4\right)=55z^{3}-11z+44$.

63. Bagi setiap suku secara formal: $\frac{18q^{4}}{-3}=-6q^{4}$, $\frac{-27q^{2}}{-3}=9q^{2}$, $\frac{6}{-3}=-2$. Faktor lain $Q=-6q^{4}+9q^{2}-2$. Cek produk $-3\left(-6q^{4}+9q^{2}-2\right)=18q^{4}-27q^{2}+6$.

64. Bagi setiap suku secara formal: $\frac{-42w^{3}}{-7}=6w^{3}$, $\frac{35w}{-7}=-5w$, $\frac{-21}{-7}=3$. Faktor lain $Q=6w^{3}-5w+3$. Cek produk $-7\left(6w^{3}-5w+3\right)=-42w^{3}+35w-21$.

65. Bagi setiap suku secara formal: $\frac{15p}{-1}=-15p$, $\frac{-8q^{2}}{-1}=8q^{2}$, $\frac{12r}{-1}=-12r$. Faktor lain $Q=-15p+8q^{2}-12r$. Cek produk $-1\left(-15p+8q^{2}-12r\right)=15p-8q^{2}+12r$.

66. Bagi setiap suku secara formal: $\frac{-17a}{-1}=17a$, $\frac{9b^{3}}{-1}=-9b^{3}$, $\frac{-11c^{4}}{-1}=11c^{4}$. Faktor lain $Q=17a-9b^{3}+11c^{4}$. Cek produk $-1\left(17a-9b^{3}+11c^{4}\right)=-17a+9b^{3}-11c^{4}$.

67. Bagi setiap suku secara formal: $\frac{6x^{2}}{-1}=-6x^{2}$, $\frac{-x}{-1}=x$, $\frac{13}{-1}=-13$. Faktor lain $Q=-6x^{2}+x-13$. Cek produk $-1\left(-6x^{2}+x-13\right)=6x^{2}-x+13$.

68. Bagi setiap suku secara formal: $\frac{-8m}{-1}=8m$, $\frac{-9n}{-1}=9n$, $\frac{-5p}{-1}=5p$. Faktor lain $Q=8m+9n+5p$. Cek produk $-1\left(8m+9n+5p\right)=-8m-9n-5p$.

69. Bagi setiap suku secara formal: $\frac{\frac{5}{9}x^{3}}{\frac{5}{6}}=\frac{2}{3}x^{3}$, $\frac{-\frac{10}{27}x}{\frac{5}{6}}=-\frac{4}{9}x$, $\frac{\frac{25}{18}}{\frac{5}{6}}=\frac{5}{3}$. Faktor lain $Q=\frac{2}{3}x^{3}-\frac{4}{9}x+\frac{5}{3}$. Cek produk $\frac{5}{6}\left(\frac{2}{3}x^{3}-\frac{4}{9}x+\frac{5}{3}\right)=\frac{5}{9}x^{3}-\frac{10}{27}x+\frac{25}{18}$.

### E. Polinomial dengan faktor monomial peubah

70. Bagi setiap suku secara formal: $\frac{15a^{2}}{5a}=3a$, $\frac{40a}{5a}=8$. Faktor lain $Q=3a+8$. Cek produk $5a\left(3a+8\right)=15a^{2}+40a$.

71. Bagi setiap suku secara formal: $\frac{36b^{2}}{4b}=9b$, $\frac{-28b}{4b}=-7$. Faktor lain $Q=9b-7$. Cek produk $4b\left(9b-7\right)=36b^{2}-28b$.

72. Bagi setiap suku secara formal: $\frac{32x^{2}}{-8x}=-4x$, $\frac{-40x}{-8x}=5$. Faktor lain $Q=-4x+5$. Cek produk $-8x\left(-4x+5\right)=32x^{2}-40x$.

73. Bagi setiap suku secara formal: $\frac{63y^{3}}{9y}=7y^{2}$, $\frac{27y}{9y}=3$. Faktor lain $Q=7y^{2}+3$. Cek produk $9y\left(7y^{2}+3\right)=63y^{3}+27y$.

74. Bagi setiap suku secara formal: $\frac{24r^{5}}{8r^{2}}=3r^{3}$, $\frac{-16r^{4}}{8r^{2}}=-2r^{2}$, $\frac{40r^{2}}{8r^{2}}=5$. Faktor lain $Q=3r^{3}-2r^{2}+5$. Cek produk $8r^{2}\left(3r^{3}-2r^{2}+5\right)=24r^{5}-16r^{4}+40r^{2}$.

75. Bagi setiap suku secara formal: $\frac{25m^{4}}{5m}=5m^{3}$, $\frac{-15m^{2}}{5m}=-3m$, $\frac{10m}{5m}=2$. Faktor lain $Q=5m^{3}-3m+2$. Cek produk $5m\left(5m^{3}-3m+2\right)=25m^{4}-15m^{2}+10m$.

76. Bagi setiap suku secara formal: $\frac{77n^{6}}{11n^{2}}=7n^{4}$, $\frac{-55n^{5}}{11n^{2}}=-5n^{3}$, $\frac{44n^{3}}{11n^{2}}=4n$, $\frac{33n^{2}}{11n^{2}}=3$. Faktor lain $Q=7n^{4}-5n^{3}+4n+3$. Cek produk $11n^{2}\left(7n^{4}-5n^{3}+4n+3\right)=77n^{6}-55n^{5}+44n^{3}+33n^{2}$.

77. Bagi setiap suku secara formal: $\frac{36x^{9}}{6x^{2}}=6x^{7}$, $\frac{-30x^{6}}{6x^{2}}=-5x^{4}$, $\frac{24x^{2}}{6x^{2}}=4$. Faktor lain $Q=6x^{7}-5x^{4}+4$. Cek produk $6x^{2}\left(6x^{7}-5x^{4}+4\right)=36x^{9}-30x^{6}+24x^{2}$.

78. Gabungkan dahulu menjadi $30a^{7}-9a^{5}+15a^{2}$. Bagi setiap suku secara formal: $\frac{30a^{7}}{3a^{2}}=10a^{5}$, $\frac{-9a^{5}}{3a^{2}}=-3a^{3}$, $\frac{15a^{2}}{3a^{2}}=5$. Faktor lain $Q=10a^{5}-3a^{3}+5$. Cek produk $3a^{2}\left(10a^{5}-3a^{3}+5\right)=30a^{7}-9a^{5}+15a^{2}$.

79. Koefisien $4/4=1$; selisih pangkat $b:2-2=0$. Faktor lain $Q=1$. Cek produk $4b^{2}\left(1\right)=4b^{2}$.

80. Bagi setiap suku secara formal: $\frac{18x^{5}y^{4}}{6x^{3}y^{4}}=3x^{2}$, $\frac{24x^{3}y^{5}}{6x^{3}y^{4}}=4y$. Faktor lain $Q=3x^{2}+4y$. Cek produk $6x^{3}y^{4}\left(3x^{2}+4y\right)=18x^{5}y^{4}+24x^{3}y^{5}$.

81. Bagi setiap suku secara formal: $\frac{28a^{4}b^{5}}{14a^{3}b^{5}}=2a$, $\frac{-42a^{3}b^{6}}{14a^{3}b^{5}}=-3b$. Faktor lain $Q=2a-3b$. Cek produk $14a^{3}b^{5}\left(2a-3b\right)=28a^{4}b^{5}-42a^{3}b^{6}$.

82. Bagi setiap suku secara formal: $\frac{36x^{6}y^{8}z^{7}}{12x^{3}y^{5}z^{4}}=3x^{3}y^{3}z^{3}$, $\frac{48x^{3}y^{7}z^{4}}{12x^{3}y^{5}z^{4}}=4y^{2}$, $\frac{-60x^{4}y^{5}z^{6}}{12x^{3}y^{5}z^{4}}=-5xz^{2}$. Faktor lain $Q=3x^{3}y^{3}z^{3}+4y^{2}-5xz^{2}$. Cek produk $12x^{3}y^{5}z^{4}\left(3x^{3}y^{3}z^{3}+4y^{2}-5xz^{2}\right)=36x^{6}y^{8}z^{7}+48x^{3}y^{7}z^{4}-60x^{4}y^{5}z^{6}$.

83. Bagi setiap suku secara formal: $\frac{21a^{7}b^{6}c^{4}}{7a^{5}b^{4}c^{4}}=3a^{2}b^{2}$, $\frac{-35a^{6}b^{8}c^{5}}{7a^{5}b^{4}c^{4}}=-5ab^{4}c$, $\frac{49a^{5}b^{4}c^{7}}{7a^{5}b^{4}c^{4}}=7c^{3}$, $\frac{14a^{5}b^{4}c^{4}}{7a^{5}b^{4}c^{4}}=2$. Faktor lain $Q=3a^{2}b^{2}-5ab^{4}c+7c^{3}+2$. Cek produk $7a^{5}b^{4}c^{4}\left(3a^{2}b^{2}-5ab^{4}c+7c^{3}+2\right)=21a^{7}b^{6}c^{4}-35a^{6}b^{8}c^{5}+49a^{5}b^{4}c^{7}+14a^{5}b^{4}c^{4}$.

84. Bagi setiap suku secara formal: $\frac{9p^{5}q^{2}}{3p}=3p^{4}q^{2}$, $\frac{-3p^{2}}{3p}=-p$, $\frac{12p}{3p}=4$. Faktor lain $Q=3p^{4}q^{2}-p+4$. Cek produk $3p\left(3p^{4}q^{2}-p+4\right)=9p^{5}q^{2}-3p^{2}+12p$.

85. Bagi setiap suku secara formal: $\frac{18h^{4}k^{3}}{6hk}=3h^{3}k^{2}$, $\frac{-24h^{6}k}{6hk}=-4h^{5}$, $\frac{6h^{2}k}{6hk}=h$, $\frac{12hk}{6hk}=2$. Faktor lain $Q=3h^{3}k^{2}-4h^{5}+h+2$. Cek produk $6hk\left(3h^{3}k^{2}-4h^{5}+h+2\right)=18h^{4}k^{3}-24h^{6}k+6h^{2}k+12hk$.

86. Bagi setiap suku secara formal: $\frac{27a^{4}b^{6}}{-9a^{2}b^{2}}=-3a^{2}b^{4}$, $\frac{-45a^{2}b^{3}}{-9a^{2}b^{2}}=5b$, $\frac{9a^{2}b^{2}}{-9a^{2}b^{2}}=-1$. Faktor lain $Q=-3a^{2}b^{4}+5b-1$. Cek produk $-9a^{2}b^{2}\left(-3a^{2}b^{4}+5b-1\right)=27a^{4}b^{6}-45a^{2}b^{3}+9a^{2}b^{2}$.

87. Bagi setiap suku secara formal: $\frac{-16x^{4}y^{2}}{-8x^{2}y^{2}}=2x^{2}$, $\frac{-24x^{2}y^{5}}{-8x^{2}y^{2}}=3y^{3}$, $\frac{40x^{2}y^{2}}{-8x^{2}y^{2}}=-5$. Faktor lain $Q=2x^{2}+3y^{3}-5$. Cek produk $-8x^{2}y^{2}\left(2x^{2}+3y^{3}-5\right)=-16x^{4}y^{2}-24x^{2}y^{5}+40x^{2}y^{2}$.

88. Bagi setiap suku secara formal: $\frac{39t^{3}u^{12}}{13tu^{6}}=3t^{2}u^{6}$, $\frac{-26t^{5}u^{7}}{13tu^{6}}=-2t^{4}u$, $\frac{13tu^{6}}{13tu^{6}}=1$. Faktor lain $Q=3t^{2}u^{6}-2t^{4}u+1$. Cek produk $13tu^{6}\left(3t^{2}u^{6}-2t^{4}u+1\right)=39t^{3}u^{12}-26t^{5}u^{7}+13tu^{6}$.

89. Bagi setiap suku secara formal: $\frac{3x^{7}}{x^{2}}=3x^{5}$, $\frac{-11x^{6}}{x^{2}}=-11x^{4}$, $\frac{19x^{3}}{x^{2}}=19x$, $\frac{-2x^{2}}{x^{2}}=-2$. Faktor lain $Q=3x^{5}-11x^{4}+19x-2$. Cek produk $x^{2}\left(3x^{5}-11x^{4}+19x-2\right)=3x^{7}-11x^{6}+19x^{3}-2x^{2}$.

90. Bagi setiap suku secara formal: $\frac{\frac{7}{12}p^{5}q^{4}}{\frac{7}{6}p^{3}q}=\frac{1}{2}p^{2}q^{3}$, $\frac{-\frac{14}{9}p^{3}q^{2}}{\frac{7}{6}p^{3}q}=-\frac{4}{3}q$, $\frac{\frac{21}{8}p^{3}q}{\frac{7}{6}p^{3}q}=\frac{9}{4}$. Faktor lain $Q=\frac{1}{2}p^{2}q^{3}-\frac{4}{3}q+\frac{9}{4}$. Cek produk $\frac{7}{6}p^{3}q\left(\frac{1}{2}p^{2}q^{3}-\frac{4}{3}q+\frac{9}{4}\right)=\frac{7}{12}p^{5}q^{4}-\frac{14}{9}p^{3}q^{2}+\frac{21}{8}p^{3}q$.

91. Bagi setiap suku secara formal: $\frac{30x^{7}y^{2}}{-6x^{4}y^{2}}=-5x^{3}$, $\frac{18x^{6}y^{5}}{-6x^{4}y^{2}}=-3x^{2}y^{3}$, $\frac{-12x^{4}y^{2}}{-6x^{4}y^{2}}=2$. Faktor lain $Q=-5x^{3}-3x^{2}y^{3}+2$. Cek produk $-6x^{4}y^{2}\left(-5x^{3}-3x^{2}y^{3}+2\right)=30x^{7}y^{2}+18x^{6}y^{5}-12x^{4}y^{2}$.

92. Bagi setiap suku secara formal: $\frac{8a^{8}b^{3}c^{12}}{8a^{5}b^{2}c^{5}}=a^{3}bc^{7}$, $\frac{-16a^{7}b^{5}c^{8}}{8a^{5}b^{2}c^{5}}=-2a^{2}b^{3}c^{3}$, $\frac{24a^{5}b^{4}c^{6}}{8a^{5}b^{2}c^{5}}=3b^{2}c$, $\frac{-32a^{5}b^{2}c^{5}}{8a^{5}b^{2}c^{5}}=-4$. Faktor lain $Q=a^{3}bc^{7}-2a^{2}b^{3}c^{3}+3b^{2}c-4$. Cek produk $8a^{5}b^{2}c^{5}\left(a^{3}bc^{7}-2a^{2}b^{3}c^{3}+3b^{2}c-4\right)=8a^{8}b^{3}c^{12}-16a^{7}b^{5}c^{8}+24a^{5}b^{4}c^{6}-32a^{5}b^{2}c^{5}$.

93. Semua suku saling membatalkan; bentuk baku polinomial nol. Karena faktor diketahui nonnol, faktor lain polinomial nol. Faktor lain $Q=0$. Cek produk $2u\left(0\right)=0$.

### F. Diagnosis kelas dan domain

94. Bukan, karena pangkat sisa $x$ adalah $-1$. Hasil bagi angka $3/x$ untuk $x\ne0$.

95. Tidak ada: setiap suku produk akan mempunyai pangkat $y$ minimal 2. Untuk $y\ne0$, hasil bagi rasional adalah $1/y$.

96. Tidak: suku $8x^2$ tidak mengandung $y$. Jika $y=0$, produk hipotetis bernilai nol untuk semua $x$ tetapi polinomial asal $8x^2$ tidak selalu nol.

97. Domain pecahan $u\ne0$ dan $v\ne0$, hasil $3u^2$. Identitas perkalian tetap sah untuk semua real termasuk $u=0$.

98. Ya, faktor lain polinomial nol. Karena produk polinomial tak nol dengan polinomial tak nol tidak nol. Pada titik $a=0$ saja, persamaan angka tidak menentukan $Q(0)$.

99. Tidak unik, sebab $0Q=0$ untuk setiap polinomial $Q$.

100. Tidak ada. Produk dengan polinomial nol selalu polinomial nol.

101. Ya untuk real/rasional, faktor lain $\frac{12}{5}x+4$; tidak untuk koefisien integer, karena $12/5$ tidak integer.

102. Pembagian dengan $x$ hanya sah jika $x\ne0$. Nilai $x=0$ juga memenuhi persamaan asal, sehingga solusi 0 dan 6.

103. Misalnya $6t^2+9t^2-3t=3t(5t-1)$: tiga suku tertulis sebelum disederhanakan, dua suku baku di kedua sisi faktor. Tidak bertentangan dengan distribusi.

### G. Review kumulatif

104. $p^{12}r^{20}$, dengan $q\ne0$.

105. Nilai mutlak selalu 11 dalam contoh ini; empat perubahan tanda di luar nilai mutlak memberi 11.

106. $9x^2-54x+81$.

107. $5x^2y^6$ karena produk memulihkan monomial asal.

108. $25w^2-70w+49$.

109. $6t-15-2t=9$; $4t=24$ sehingga $t=6$. Cek $3(12-5)-12=9$.

110. Koefisien $42/7=6$, pangkat sisa 4 dan 2. Faktor $6m^4n^2$.

## 10. Evaluasi penguasaan

Kerjakan 20 soal baru tanpa melihat pembahasan bagian berikut. Nilai penuh untuk jawaban dan alasan yang benar, termasuk domain dan batas indeks ketika diminta. Bila salah pada konsep kritis tentang pembagi nol atau keunikan faktor, ulangi meski skor total tinggi.

1. Produk $-168x^{9}y^{11}z^{4}$, faktor diketahui $21x^{4}y^{9}$. Cari faktor lain.

2. Produk $\frac{7}{16}p^{8}q^{5}$, faktor diketahui $-\frac{7}{12}p^{2}q^{5}$. Cari faktor lain.

3. Produk $0{,}0054a^{6}b^{9}$, faktor diketahui $-0{,}09a^{5}b^{7}$. Cari faktor lain.

4. Produk $-41r^{4}s^{6}$, faktor diketahui $-41r^{4}s^{6}$. Cari faktor lain.

5. Produk $135\left(a+4b\right)^{8}\left(a-2b\right)^{5}$, faktor diketahui $-15\left(a+4b\right)^{4}\left(a-2b\right)$. Temukan faktor lain tanpa membuka pangkat.

6. Produk $-64\left(-\left(w+2\right)\right)^{5}\left(w-11\right)^{9}$, faktor diketahui $8\left(w+2\right)^{2}\left(w-11\right)^{3}$. Temukan faktor lain tanpa membuka pangkat.

7. Produk $70p^{3n+2}q^{2n+3}$, faktor diketahui $-14p^{2n+1}q^{n+8}$. Temukan $Q_n$ dan batas integer $n$ untuk ketiga polinomial.

8. Produk $0{,}00315a^{4n+3}b^{2n+5}c^{6}$, faktor diketahui $0{,}045a^{3n+2}b^{n+1}$. Temukan $Q_n$ dan batas integer $n$ untuk ketiga polinomial.

9. Produk $16w^{3}-12w+20$, faktor diketahui $4$. Cari faktor lain.

10. Produk $-27m^{5}+18m^{2}-36$, faktor diketahui $-9$. Cari faktor lain.

11. Produk $35x^{5}-49x^{3}+21x^{2}$, faktor diketahui $7x^{2}$. Cari faktor lain.

12. Produk $-28a^{6}b^{5}+42a^{4}b^{7}+14a^{3}b^{3}$, faktor diketahui $-7a^{3}b^{3}$. Cari faktor lain.

13. Produk $12p^{6}q^{4}r^{10}+8p^{3}q^{5}r^{7}-20p^{4}q^{2}r^{6}+16p^{3}q^{2}r^{6}$, faktor diketahui $4p^{3}q^{2}r^{6}$. Cari faktor lain.

14. Produk $10t^{8}-6t^{8}+15t^{3}-5t^{2}$, faktor diketahui $2t^{2}$. Cari faktor lain.

15. Produk $13x^{4}-21y^{2}-1$, faktor diketahui $-1$. Cari faktor lain.

16. Tentukan domain asli $\frac{36x^6y^4}{9x^2y^4}$ dan hasil baginya. Tulis pula identitas produk polinomial yang berlaku tanpa larangan itu.

17. Apakah $8u^3$ faktor polinomial dari $24u^5+16u^2$? Berikan alasan.

18. Buktikan dengan sifat hasil kali polinomial tak nol mengapa faktor lain unik jika faktor yang diketahui polinomial tak nol.

19. Jika $0Q=0$ sebagai persamaan polinomial, apakah menentukan faktor lain secara unik? Bandingkan dengan $5rQ=0$.

20. Tuliskan distribusi balik pada $dA+dB+dC$ dan jelaskan mengapa pembagian angka $(dA+dB+dC)/d$ memerlukan syarat tambahan.

## 11. Pembahasan evaluasi (buka sesudah selesai)

Gunakan bukti perkalian kembali untuk memperbaiki kesalahan. Untuk persoalan formal, jangan menyimpulkan pembagian numerik oleh nol menjadi sah.

1. Koefisien $-168/21=-8$; selisih pangkat $x:9-4=5$, $y:11-9=2$, $z:4-0=4$. Faktor lain $Q=-8x^{5}y^{2}z^{4}$. Cek produk $21x^{4}y^{9}\left(-8x^{5}y^{2}z^{4}\right)=-168x^{9}y^{11}z^{4}$.

2. Koefisien $\frac{7}{16}/(-\frac{7}{12})=-\frac{3}{4}$; selisih pangkat $p:8-2=6$, $q:5-5=0$. Faktor lain $Q=-\frac{3}{4}p^{6}$. Cek produk $-\frac{7}{12}p^{2}q^{5}\left(-\frac{3}{4}p^{6}\right)=\frac{7}{16}p^{8}q^{5}$.

3. Koefisien $\frac{27}{5000}/(-\frac{9}{100})=-\frac{3}{50}$; selisih pangkat $a:6-5=1$, $b:9-7=2$. Faktor lain $Q=-\frac{3}{50}ab^{2}$. Cek produk $-0{,}09a^{5}b^{7}\left(-\frac{3}{50}ab^{2}\right)=\frac{27}{5000}a^{6}b^{9}$.

4. Koefisien $-41/(-41)=1$; selisih pangkat $r:4-4=0$, $s:6-6=0$. Faktor lain $Q=1$. Cek produk $-41r^{4}s^{6}\left(1\right)=-41r^{4}s^{6}$.

5. Koefisien setelah penyeragaman tanda: $135/(-15)=-9$. Pangkat sisa: $\left(a+4b\right):8-4=4$, $\left(a-2b\right):5-1=4$. Faktor lain $Q=-9\left(a+4b\right)^{4}\left(a-2b\right)^{4}$. Cek: perkalian faktor diketahui dengan $Q$ mengembalikan koefisien dan pangkat setelah penyeragaman tanda.

6. Gunakan $(-U)^j=(-1)^j U^j$ sebelum menghitung. Koefisien setelah penyeragaman tanda: $64/8=8$. Pangkat sisa: $\left(w+2\right):5-2=3$, $\left(w-11\right):9-3=6$. Faktor lain $Q=8\left(w+2\right)^{3}\left(w-11\right)^{6}$. Cek: perkalian faktor diketahui dengan $Q$ mengembalikan koefisien dan pangkat setelah penyeragaman tanda.

7. Koefisien $70/(-14)=-5$. Selisih pangkat $p:(3n+2)-(2n+1)=n+1$, $q:(2n+3)-(n+8)=n-5$. Faktor lain $-5p^{n+1}q^{n-5}$. Syarat pangkat: $3n+2\geq0\Rightarrow n\geq0$ (untuk bilangan bulat), $2n+3\geq0\Rightarrow n\geq-1$ (untuk bilangan bulat), $2n+1\geq0\Rightarrow n\geq0$ (untuk bilangan bulat), $n+8\geq0\Rightarrow n\geq-8$ (untuk bilangan bulat), $n-5\geq0\Rightarrow n\geq5$ (untuk bilangan bulat), $n+1\geq0\Rightarrow n\geq-1$ (untuk bilangan bulat). Irisannya $n\geq5$. Perkalian kembali menjumlahkan pangkat sehingga memulihkan indeks awal.

8. Koefisien $\frac{63}{20000}/(\frac{9}{200})=\frac{7}{100}$. Selisih pangkat $a:(4n+3)-(3n+2)=n+1$, $b:(2n+5)-(n+1)=n+4$, $c:(6)-(0)=6$. Faktor lain $\frac{7}{100}a^{n+1}b^{n+4}c^{6}$. Syarat pangkat: $4n+3\geq0\Rightarrow n\geq0$ (untuk bilangan bulat), $2n+5\geq0\Rightarrow n\geq-2$ (untuk bilangan bulat), $3n+2\geq0\Rightarrow n\geq0$ (untuk bilangan bulat), $n+1\geq0\Rightarrow n\geq-1$ (untuk bilangan bulat), $n+4\geq0\Rightarrow n\geq-4$ (untuk bilangan bulat). Irisannya $n\geq0$. Perkalian kembali menjumlahkan pangkat sehingga memulihkan indeks awal.

9. Bagi setiap suku secara formal: $\frac{16w^{3}}{4}=4w^{3}$, $\frac{-12w}{4}=-3w$, $\frac{20}{4}=5$. Faktor lain $Q=4w^{3}-3w+5$. Cek produk $4\left(4w^{3}-3w+5\right)=16w^{3}-12w+20$.

10. Bagi setiap suku secara formal: $\frac{-27m^{5}}{-9}=3m^{5}$, $\frac{18m^{2}}{-9}=-2m^{2}$, $\frac{-36}{-9}=4$. Faktor lain $Q=3m^{5}-2m^{2}+4$. Cek produk $-9\left(3m^{5}-2m^{2}+4\right)=-27m^{5}+18m^{2}-36$.

11. Bagi setiap suku secara formal: $\frac{35x^{5}}{7x^{2}}=5x^{3}$, $\frac{-49x^{3}}{7x^{2}}=-7x$, $\frac{21x^{2}}{7x^{2}}=3$. Faktor lain $Q=5x^{3}-7x+3$. Cek produk $7x^{2}\left(5x^{3}-7x+3\right)=35x^{5}-49x^{3}+21x^{2}$.

12. Bagi setiap suku secara formal: $\frac{-28a^{6}b^{5}}{-7a^{3}b^{3}}=4a^{3}b^{2}$, $\frac{42a^{4}b^{7}}{-7a^{3}b^{3}}=-6ab^{4}$, $\frac{14a^{3}b^{3}}{-7a^{3}b^{3}}=-2$. Faktor lain $Q=4a^{3}b^{2}-6ab^{4}-2$. Cek produk $-7a^{3}b^{3}\left(4a^{3}b^{2}-6ab^{4}-2\right)=-28a^{6}b^{5}+42a^{4}b^{7}+14a^{3}b^{3}$.

13. Bagi setiap suku secara formal: $\frac{12p^{6}q^{4}r^{10}}{4p^{3}q^{2}r^{6}}=3p^{3}q^{2}r^{4}$, $\frac{8p^{3}q^{5}r^{7}}{4p^{3}q^{2}r^{6}}=2q^{3}r$, $\frac{-20p^{4}q^{2}r^{6}}{4p^{3}q^{2}r^{6}}=-5p$, $\frac{16p^{3}q^{2}r^{6}}{4p^{3}q^{2}r^{6}}=4$. Faktor lain $Q=3p^{3}q^{2}r^{4}+2q^{3}r-5p+4$. Cek produk $4p^{3}q^{2}r^{6}\left(3p^{3}q^{2}r^{4}+2q^{3}r-5p+4\right)=12p^{6}q^{4}r^{10}+8p^{3}q^{5}r^{7}-20p^{4}q^{2}r^{6}+16p^{3}q^{2}r^{6}$.

14. Gabungkan dahulu menjadi $4t^{8}+15t^{3}-5t^{2}$. Bagi setiap suku secara formal: $\frac{4t^{8}}{2t^{2}}=2t^{6}$, $\frac{15t^{3}}{2t^{2}}=\frac{15}{2}t$, $\frac{-5t^{2}}{2t^{2}}=-\frac{5}{2}$. Faktor lain $Q=2t^{6}+\frac{15}{2}t-\frac{5}{2}$. Cek produk $2t^{2}\left(2t^{6}+\frac{15}{2}t-\frac{5}{2}\right)=4t^{8}+15t^{3}-5t^{2}$.

15. Bagi setiap suku secara formal: $\frac{13x^{4}}{-1}=-13x^{4}$, $\frac{-21y^{2}}{-1}=21y^{2}$, $\frac{-1}{-1}=1$. Faktor lain $Q=-13x^{4}+21y^{2}+1$. Cek produk $-1\left(-13x^{4}+21y^{2}+1\right)=13x^{4}-21y^{2}-1$.

16. Domain $x\ne0,y\ne0$; hasil $4x^4$. Identitas produk $36x^6y^4=9x^2y^4(4x^4)$ benar pada semua real $x,y$.

17. Tidak; suku kedua memiliki pangkat 2 lebih rendah daripada 3. Dalam polinomial hasil $8u^3Q$ setiap suku baku harus memiliki pangkat $u\geq3$.

18. Jika $DQ_1=DQ_2$, maka $D(Q_1-Q_2)=0$. Karena $D$ tak nol, $Q_1-Q_2$ harus polinomial nol. Jadi $Q_1=Q_2$.

19. Tidak untuk faktor nol: semua $Q$ cocok. Jika faktor $5r$ bukan polinomial nol, maka hanya polinomial nol yang menjadi faktor lain.

20. $d(A+B+C)$ selalu identitas produk; pembagian angka memerlukan $d\ne0$. Pencarian faktor formal dibuktikan dengan mengalikan kembali, bukan memberi nilai pada pembagian oleh nol.

## 12. Ringkasan dan arah berikutnya

- Faktorisasi mencari hasil kali yang sama dengan produk yang diberikan. Jika faktor diketahui, cari faktor lain melalui pengali koefisien dan pembagian pangkat, lalu buktikan lewat perkalian kembali.
- Untuk kelompok yang sama, manfaatkan pangkat tanpa ekspansi yang tidak diperlukan. Jika dua kelompok berlawanan tanda, seragamkan dan hitung paritas pangkat.
- Untuk faktor polinomial, pangkat sisa harus integer nonnegatif. Jika koefisien integer juga diminta, hasil bagi koefisien harus integer; polinomial real dapat memiliki faktor dengan koefisien pecahan.
- Untuk polinomial bentuk baku dengan faktor monomial nonnol, distribusi balik bekerja suku demi suku. Tidak ada izin mengabaikan satu suku atau memperluas domain hasil bagi.
- Identitas produk polinomial dapat berlaku di titik yang tidak termasuk domain bentuk pecahan awal; keunikan faktor formal tidak berarti pembagian angka nol boleh dilakukan.

**Kriteria penguasaan:** target 16/20 dengan seluruh konsep kritis pada soal 16–20 dipahami. Jika salah soal 1–4, ulangi bagian 2–3. Jika salah soal 5–8, ulangi bagian 4 serta Bab 2.3 A–B. Jika salah soal 9–15, ulangi bagian 6 dan cek setiap kontribusi dengan perkalian. Jika salah soal 16–20, ulangi pembeda domain, keunikan dan pembagi nol pada bagian 5–7; buat penyangkal baru untuk klaim yang salah.

**Arah berikutnya (Bab 3.2 B):** kita akan mencari faktor bersama yang belum diberikan, memilih faktor bersama terbesar dan membuktikan kapan pilihan itu sah; R2 §6.4 hlm. 362 dst, dengan pembahasan faktor bersama kelompok dan tanda, lalu §6.5 pengelompokan pada installment sesuai panjang sumber.

**Kredit:** [R2](../../REFERENCES.md#r2) §§6.2–6.3 hlm. 354–362, jawaban terkait hlm. 400–402; [H6](../../REFERENCES.md#h6) dan [H28](../../REFERENCES.md#h28) untuk etimologi. Seluruh soal dan pembahasan dibuat orisinal.
