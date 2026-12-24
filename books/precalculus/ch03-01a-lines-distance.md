# Bab PC 3.1 A — Garis, koordinat, jarak dan kemiringan

> **Pertanyaan utama:** bagaimana kita membuktikan sifat suatu garis dari persamaan, tanpa bergantung pada bagaimana garis digambar?

Pada Basic Math kita menggunakan koordinat untuk menentukan kedudukan titik, panjang ruas, dan persamaan garis. Contoh-konsep tersebut menjadi prasyarat di sini.

Dalam bab ini kita menyelidiki garis sebagai himpunan titik dengan sifat aljabar tertentu. Kita akan membuktikan hubungan antara perubahan koordinat, arah, kemiringan, normal, dan jarak. Hubungan tersebut penting ketika nanti kita menganalisis perubahan fungsi melalui turunan.

## 1. Posisi, perpindahan, dan jarak bukan benda yang sama

Ambil dua titik $P=(2,-1)$ dan $Q=(5,3)$ di bidang koordinat.

Perpindahan dari $P$ ke $Q$ adalah pasangan perubahan kedua koordinat:

```math
Q-P=(5-2,3-(-1))=(3,4).
```

Komponen bertanda positif berarti perubahan ke arah positif sumbu masing-masing. Perpindahan dari $Q$ ke $P$ adalah $(-3,-4)$.

Jarak tidak mempunyai arah. Jarak kedua titik didefinisikan sebagai panjang perubahan koordinat:

```math
d(P,Q)=\sqrt{3^2+4^2}=5.
```

Kita memperoleh jarak 5 pula ketika titik-titik dipertukarkan.

Kata **koordinat**, dari gagasan pengaturan bersama, telah dijelaskan pada PC 2. Perpindahan merupakan vektor perubahan; kata *vector* berkaitan dengan Latin *vehere*, membawa. Sebuah **norma** ialah ukuran panjang vektor dalam konteks ini. Kata *norm* berasal dari Latin *norma*, standar atau alat pengukur siku. Istilahnya telah diperkenalkan di [Basic Math, High School Geometry](../basic-math/geometry/README.md).

Jika $V=(a,b)$, kita gunakan

```math
\|V\|=\sqrt{a^2+b^2}.
```

Notasi dua garis vertikal menunjuk norma vektor. Untuk bilangan tunggal kita memakai nilai mutlak satu garis vertikal.

Sumber bahasa: [vector](https://www.etymonline.com/word/vector), [norm](https://www.etymonline.com/word/norm). Acuan matematika: R4 Ch4 hlm. 56–60 dan latihan 9 hlm. 70–71; R7 II §3 hlm. 72–77; R1 §§10.1–10.2 hlm. 229–236.

### 1.1 Dari kuadrat jarak ke identitas Cauchy–Schwarz

Kita membutuhkan jaminan bahwa perjalanan langsung dari satu titik ke titik lain tidak lebih panjang daripada perjalanan melalui titik ketiga.

Untuk mempelajarinya, ambil dua vektor sembarang

```math
U=(a,b),\qquad V=(c,d).
```

Perkalian skalar (*dot product*) yang pernah dipelajari pada geometri sekolah adalah

```math
U\cdot V=ac+bd.
```

Sekarang perhatikan identitas

```math
(a^2+b^2)(c^2+d^2)-(ac+bd)^2=(ad-bc)^2.
```

Kita dapat memverifikasinya melalui distributivitas. Di ruas kiri, suku $a^2c^2$ dan $b^2d^2$ hilang ketika dilakukan pengurangan; sisanya $a^2d^2+b^2c^2-2abcd$, tepat sama dengan kuadrat di ruas kanan.

Kuadrat bilangan real tidak negatif. Oleh karena itu,

```math
(U\cdot V)^2\le \|U\|^2\|V\|^2.
```

Karena norma taknegatif, mengambil akar kedua ruas memberikan

```math
|U\cdot V|\le\|U\|\|V\|.
```

Inilah ketaksamaan Cauchy–Schwarz untuk vektor dua komponen. Nama Cauchy–Schwarz merupakan eponim; pembahasan sejarah rinci berada di luar pembuktian ini. Kasus dimensi lebih tinggi dipelajari pada Linear Algebra.

Di sini ketaksamaan bukan hasil pengamatan atas gambar dua panah. Kita menurunkannya dari identitas bilangan yang selalu benar.

### 1.2 Ketaksamaan segitiga

Sekarang gunakan penjumlahan vektor:

```math
\|U+V\|^2=\|U\|^2+2(U\cdot V)+\|V\|^2.
```

Menurut ketaksamaan sebelumnya, $U\cdot V\le\|U\|\|V\|$. Maka

```math
\|U+V\|^2
\le\|U\|^2+2\|U\|\|V\|+\|V\|^2.
```

Ruas kanan adalah $(\|U\|+\|V\|)^2$. Kedua sisi yang dibandingkan merupakan kuadrat besaran taknegatif, sehingga

```math
\|U+V\|\le\|U\|+\|V\|.
```

Jika $P,Q,R$ tiga titik, ambil $U=Q-P$ dan $V=R-Q$. Karena $U+V=R-P$,

```math
d(P,R)\le d(P,Q)+d(Q,R).
```

Inilah ketaksamaan segitiga dalam geometri koordinat.

**Kapan kesamaan terjadi?** Bila salah satu vektor nol, kesamaan langsung berlaku.

Bila keduanya bukan nol, kesamaan menuntut $U\cdot V=\|U\|\|V\|>0$. Dari identitas di bagian 1.1, kesamaan kuadrat memerlukan $ad-bc=0$, sehingga kedua vektor sejajar. Syarat dot product positif berarti arahnya sama, bukan berlawanan.

Jadi perjalanan melalui $Q$ mempunyai panjang sama dengan perjalanan langsung hanya bila kedua perpindahan sejajar searah, atau salah satunya nol. Secara geometris, $Q$ berada pada ruas $PR$, termasuk ujungnya.

Kata *strict inequality* berarti ketaksamaan ketat, yaitu lambang $<$ tanpa kesamaan. Jika syarat kesamaan gagal, ketaksamaan segitiga menjadi ketat.

## 2. Fungsi linear dan fungsi afin

Dalam banyak buku kalkulus elementer, fungsi berbentuk $f(x)=mx+b$ disebut fungsi linear karena mempunyai grafik garis jika domain seluruh real.

Dalam aljabar linear, istilah **linear** biasanya mempunyai syarat lebih ketat: fungsi harus mempertahankan penjumlahan dan perkalian skalar. Fungsi dari real ke real yang linear dalam pengertian ini berbentuk $f(x)=mx$.

Kata *linear* berasal dari Latin *linearis*, berkaitan dengan garis. Kata *affine* berkaitan dengan Latin *affinis*, berdekatan atau berhubungan. Di sini kita memakai istilah **fungsi afin** untuk bentuk $mx+b$, sehingga perbedaan kedua makna jelas.

Sumber bahasa: [linear](https://www.etymonline.com/word/linear), [affine](https://www.etymonline.com/word/affine).

### 2.1 Mengapa konstanta mengubah sifat linearitas?

Ambil $f(x)=3x+2$.

Evaluasi penjumlahan masukan:

```math
f(x+y)=3x+3y+2.
```

Penjumlahan hasil terpisah adalah

```math
f(x)+f(y)=3x+3y+4.
```

Kedua ruas berbeda. Selain itu $f(0)=2\ne0$. Fungsi bukan linear dalam arti mempertahankan operasi, tetapi tetap afin.

Sebaliknya, $g(x)=3x$ memenuhi $g(x+y)=g(x)+g(y)$ dan $g(cx)=cg(x)$ untuk setiap real $c,x,y$.

Kita tidak mempermasalahkan konvensi buku yang menyebut semua fungsi afin “linear”. Yang penting kita mengetahui kondisi formal mana yang sedang digunakan.

### 2.2 Grafik afin mempunyai perubahan yang konstan

Tetapkan $f(x)=mx+b$. Untuk dua masukan berbeda $x_1,x_2$,

```math
f(x_2)-f(x_1)=m(x_2-x_1).
```

Jika $x_2\ne x_1$, bagi kedua ruas dengan selisih masukan:

```math
\frac{f(x_2)-f(x_1)}{x_2-x_1}=m.
```

Nilai rasio tidak bergantung pada pasangan masukan. Inilah yang membedakan grafik afin dari grafik fungsi yang kemiringannya berubah.

Bilangan $m$ disebut **kemiringan** (*slope*). Kita tidak mengukur sudut dari gambar; kita membandingkan perubahan vertikal dengan perubahan horizontal.

### 2.3 Kebalikan: perubahan konstan memaksa bentuk afin

Andaikan sebuah fungsi $f:\mathbb R\to\mathbb R$ memenuhi untuk setiap dua masukan berbeda

```math
\frac{f(x_2)-f(x_1)}{x_2-x_1}=m.
```

Pilih $x_1=0$ dan $x_2=x$ untuk $x\ne0$.

```math
f(x)-f(0)=mx.
```

Maka $f(x)=mx+f(0)$ untuk $x\ne0$, dan persamaan yang sama juga benar di nol.

Jadi fungsi dengan rasio perubahan yang sama untuk setiap pasangan masukan harus afin. Ini adalah pernyataan dua arah, yang telah kita buktikan, bukan sekadar deskripsi visual.

Kita juga dapat menerapkannya pada domain sembarang yang memiliki setidaknya satu titik $a$: untuk setiap $x$, hasilnya $f(x)=f(a)+m(x-a)$, dengan kasus $x=a$ langsung benar. Bila domain hanya berisi satu masukan, nilai kemiringan tidak ditentukan unik oleh data tersebut.

## 3. Garis melalui satu atau dua titik

Dalam geometri koordinat, garis nonvertikal melalui $P=(a,b)$ dengan kemiringan $m$ terdiri dari titik-titik yang memiliki rasio perubahan konstan terhadap $P$.

Untuk titik $(x,y)$ dengan $x\ne a$,

```math
\frac{y-b}{x-a}=m.
```

Kalikan dengan $x-a$.

```math
y-b=m(x-a).
```

Persamaan ini juga benar untuk titik awal $(a,b)$. Ia disebut **bentuk titik–kemiringan** (*point–slope form*).

### 3.1 Menentukan garis dari dua titik

Ambil $P=(-2,3)$ dan $Q=(4,-9)$.

Selisih koordinat horizontal adalah 6, dan selisih vertikal $-12$. Jadi

```math
m=\frac{-9-3}{4-(-2)}=-2.
```

Pakai bentuk titik–kemiringan pada P:

```math
y-3=-2(x+2).
```

Sederhanakan bila diperlukan:

```math
y=-2x-1.
```

Cek titik kedua: pada $x=4$, hasil $-8-1=-9$, sesuai Q.

Untuk dua titik umum $P=(a,b)$ dan $Q=(c,d)$ dengan $a\ne c$, pembuktian yang sama memberi

```math
y=b+\frac{d-b}{c-a}(x-a).
```

Persamaan ini lebih bermakna daripada sekadar menghafal konstanta intersep, karena kita dapat melihat titik awal dan perubahan dari titik itu.

### 3.2 Garis vertikal dan dua titik berimpit

Jika $a=c$ tetapi $b\ne d$, kemiringan tidak berupa bilangan real, karena pembagi nol. Garis yang menghubungkan kedua titik adalah $x=a$, bukan fungsi $y=f(x)$ pada proyeksi horizontalnya.

Jika $P=Q$, informasi hanya menentukan satu titik. Tak terhingga garis melewati titik itu. Kita memerlukan satu titik berbeda, arah, atau kemiringan untuk menentukan garis secara unik.

**Epistemologi:** keberadaan dan keunikan solusi bergantung pada informasi yang diberikan. Persamaan garis bukan prosedur yang selalu dapat dijalankan tanpa memeriksa data.

Kredit: R4 Ch4 hlm. 57–59 dan problem 6 hlm. 70; R7 II §3 hlm. 72–77.

## 4. Kemiringan sebagai laju perubahan

*Rate* berarti rasio perubahan terhadap besaran lain, biasanya dengan satuan. Laju perubahan rata-rata fungsi pada dua masukan adalah

```math
\frac{f(b)-f(a)}{b-a},\qquad a\ne b.
```

Jika masukan adalah waktu dalam detik dan hasil adalah jarak dalam meter, satuan laju adalah meter per detik. Bila hasil adalah biaya rupiah dan masukan banyak barang, satuannya rupiah per barang.

Untuk fungsi afin, laju perubahan rata-rata sama pada setiap pasangan masukan. Untuk fungsi bukan afin, dua pasangan masukan dapat memberikan rasio berbeda.

Misalnya $s(t)=t^2$ meter, waktu $t$ dalam detik. Dari $t=1$ ke $t=3$,

```math
\frac{s(3)-s(1)}{3-1}=\frac{9-1}{2}=4.
```

Dari $t=3$ ke $t=5$, rasionya

```math
\frac{s(5)-s(3)}{5-3}=\frac{25-9}{2}=8.
```

Keduanya adalah laju perubahan rata-rata pada interval tertentu, bukan laju sesaat. Kita belum memakai turunan.

### 4.1 Pengaruh skala sumbu dan satuan

Jika koordinat horizontal lama $x$ dinyatakan dalam kilometer dan koordinat vertikal lama $y$ dalam kilometer, kemiringan geometris dapat dibaca sebagai rasio dua perubahan panjang.

Sekarang buat koordinat numerik baru $X=\alpha x$, $Y=\beta y$, dengan $\alpha,\beta>0$.

Untuk garis dengan gradien $m$ pada koordinat lama,

```math
\frac{\Delta Y}{\Delta X}
=\frac{\beta\Delta y}{\alpha\Delta x}
=\frac{\beta}{\alpha}m.
```

Misalnya, kemiringan lama $m=2$ kilometer vertikal per kilometer horizontal. Jika nilai horizontal ditulis dalam meter ($\alpha=1000$) tetapi vertikal tetap dalam kilometer ($\beta=1$), nilai numeriknya menjadi $0.002$ kilometer per meter.

Ini bukan perubahan lintasan fisik. Kita mengganti satuan angka. Mengukur sudut dari tampilan yang memperbesar satu sumbu berbeda dari sumbu lain dapat memberikan kesan menyesatkan tentang kemiringan.

### 4.2 Garis yang sejajar

Dua garis nonvertikal diberikan oleh

```math
y=m_1x+b_1,\qquad y=m_2x+b_2.
```

Jika $m_1=m_2$, keduanya memiliki arah sama. Jika juga $b_1=b_2$, mereka merupakan garis yang sama. Jika intersep berbeda, tidak mungkin keduanya memiliki titik perpotongan karena persamaan $m_1x+b_1=m_1x+b_2$ akan memaksa $b_1=b_2$.

Jika $m_1\ne m_2$, selesaikan persamaan perpotongan dan dapatkan tepat satu nilai horizontal:

```math
x=\frac{b_2-b_1}{m_1-m_2}.
```

Kita membahas sistem perpotongan yang lebih umum dan keluarga garis di bab berikutnya.

## 5. Bentuk implisit garis dan vektor normal

Garis tidak harus ditulis sebagai fungsi $y=f(x)$.

Bentuk umum persamaannya adalah

```math
Ax+By+C=0,
\qquad (A,B)\ne(0,0).
```

Koefisien $A,B$ tidak boleh keduanya nol. Bila keduanya nol, persamaan menjadi $C=0$, yang menentukan seluruh bidang jika $C=0$, atau himpunan kosong jika $C\ne0$.

Jika $B\ne0$, persamaan dapat diselesaikan terhadap $y$:

```math
y=-\frac ABx-\frac CB.
```

Maka garis nonvertikal, kemiringannya $-A/B$.

Jika $B=0$, kita tahu $A\ne0$ dan $x=-C/A$ adalah garis vertikal. Kedua kasus mencakup semua garis yang didefinisikan oleh persamaan umum tersebut.

### 5.1 Vektor arah dan vektor normal

Vektor arah suatu garis adalah vektor taknol yang menunjukkan arah yang sejajar dengan garis; penambahan kelipatannya pada satu titik garis menghasilkan titik garis yang lain.

Vektor **normal** adalah vektor taknol yang tegak lurus terhadap arah garis. Kata normal berasal dari Latin *normalis*, berkaitan dengan standar atau alat siku; di sini maknanya geometris, bukan “biasa”.

Untuk garis $Ax+By+C=0$, ambil

```math
N=(A,B),\qquad V=(-B,A).
```

Hitung dot product:

```math
N\cdot V=A(-B)+BA=0.
```

Karena $A,B$ tidak keduanya nol, kedua vektor taknol. Jadi N adalah normal dan V adalah arah.

Kita dapat membuktikan bentuk ini tanpa menebak dari gambar. Jika $P=(x_0,y_0)$ berada pada garis dan $X=P+tV$, maka perubahan ekspresi di ruas kiri persamaan adalah

```math
A(-tB)+B(tA)=0.
```

Maka $X$ tetap berada pada garis. Sebaliknya, selisih dua titik garis $(r,s)$ memenuhi $Ar+Bs=0$. Bila $A\ne0$, tulis $t=s/A$. Persamaan memberi $r=-Bt$, sehingga $(r,s)=t(-B,A)$. Bila $A=0$, kita tahu $B\ne0$, maka $s=0$ dan $t=-r/B$ memberi representasi yang sama. Jadi setiap selisih memang kelipatan V.

### 5.2 Bentuk vektor parametris

Jika $P$ salah satu titik garis dan V arah taknol, semua titik garis dapat dinyatakan dengan

```math
X(t)=P+tV,\qquad t\in\mathbb R.
```

Parameter $t$ menyatakan perpindahan relatif terhadap vektor arah, bukan selalu jarak riil. Jika V bukan vektor satuan, perpindahan dari $P$ ke $X(t)$ mempunyai panjang $|t|\|V\|$.

Untuk contoh garis $3x+2y-6=0$, pilih $P=(2,0)$, $V=(-2,3)$.

```math
X(t)=(2-2t,3t).
```

Substitusi memberi $3(2-2t)+2(3t)-6=0$ untuk setiap real $t$. Sebaliknya, setiap titik garis dapat diwakili oleh suatu parameter karena vektornya dari P tegak lurus terhadap $(3,2)$.

Parametrisasi menunjukkan bahwa garis vertikal pun tetap dapat dipelajari melalui suatu fungsi $t\mapsto(x(t),y(t))$, walau tidak dapat dinyatakan sebagai fungsi tunggal $y=f(x)$.

![Vektor arah, normal, dan proyeksi](assets/pc03-01a-normal.svg)

## 6. Tegak lurus dan normal

Dua vektor taknol U,V tegak lurus jika dot product-nya nol. Hubungan ini telah diperkenalkan dalam geometri sekolah melalui sudut dan proyeksi; kita menjadikannya definisi aljabar dalam model koordinat.

Garis nonvertikal dengan gradien $m$ mempunyai arah $(1,m)$. Dua garis nonvertikal bergradien $m,n$ tegak lurus bila

```math
(1,m)\cdot(1,n)=1+mn=0.
```

Jadi $mn=-1$.

Syarat ini tidak boleh digunakan untuk garis vertikal, karena garis tersebut tidak mempunyai gradien real.

### 6.1 Bukti menggunakan panjang segitiga

Ambil vektor arah $U=(1,m)$ dan $V=(1,n)$ dari titik asal.

Panjang kuadrat masing-masing ialah $1+m^2$ dan $1+n^2$. Selisih vektornya $V-U=(0,n-m)$ mempunyai panjang kuadrat $(n-m)^2$.

Jika keduanya tegak lurus, teorema Pythagoras memberi

```math
1+m^2+1+n^2=(n-m)^2.
```

Buka kuadrat ruas kanan sehingga diperoleh $2=-2mn$, atau $mn=-1$.

Sebaliknya, bila $mn=-1$, kesamaan Pythagoras berlaku dan membenarkan bahwa kedua arah tegak lurus. Dengan cara aljabar, kondisi itu setara dengan dot product nol.

Menerjemahkan garis ke titik asal tidak mengubah arah vektornya. Maka pembuktian berlaku pula jika kedua garis tidak melewati asal.

### 6.2 Rumus umum yang meliputi garis vertikal

Misalkan

```math
L_1:A_1x+B_1y+C_1=0,
```

```math
L_2:A_2x+B_2y+C_2=0.
```

Vektor arahnya masing-masing $(-B_1,A_1)$ dan $(-B_2,A_2)$.

Hasil dot product arah adalah

```math
B_1B_2+A_1A_2.
```

Jadi kedua garis tegak lurus tepat jika

```math
A_1A_2+B_1B_2=0.
```

Perhatikan bahwa itu juga dot product kedua vektor normal. Kita tidak membagi dengan $B_1$ atau $B_2$, sehingga rumus tetap berlaku untuk garis vertikal.

Contoh: garis $x=5$ memiliki normal $(1,0)$, sedangkan $y=-2$ normal $(0,1)$. Dot product nol, jadi keduanya tegak lurus.

Kredit: R4 Ch4 problem 7–8 hlm. 70 dan Appendix 1 hlm. 75–79; R7 Appendix geometri analitik hlm. 526–532.

## 7. Jarak titik ke garis dengan proyeksi ortogonal

Sekarang ambil titik $P=(u,v)$ yang belum tentu berada pada garis

```math
L:Ax+By+C=0.
```

Untuk titik mana pun di L, nilai ekspresi $Ax+By+C$ sama dengan nol. Nilai pada P ialah

```math
e=Au+Bv+C.
```

Nilai e mengukur ketidakcocokan koordinat P dengan persamaan garis. Tetapi e bukan jarak, karena menggandakan semua koefisien garis akan menggandakan e walaupun garis tetap sama.

Kita perlu melakukan normalisasi, yakni mengubah vektor normal menjadi panjang satu.

### 7.1 Menurunkan kaki proyeksi

Misalkan $N=(A,B)$ adalah normal garis. Kita mencari titik $Q$ pada garis dengan bentuk

```math
Q=P-tN.
```

Pergeseran itu berjalan pada arah normal, sehingga ruas PQ tegak lurus garis. Tentukan t agar Q benar-benar ada pada L.

```math
A(u-tA)+B(v-tB)+C=0.
```

Kelompokkan suku:

```math
e-t(A^2+B^2)=0.
```

Karena $A,B$ tak keduanya nol, $A^2+B^2>0$. Maka

```math
t=\frac{e}{A^2+B^2}.
```

Jadi kaki proyeksi adalah

```math
Q=P-\frac{Au+Bv+C}{A^2+B^2}(A,B).
```

*Proyeksi* berarti menentukan komponen atau bayangan yang sesuai pada suatu garis/arah; istilah ini telah dipakai di geometri sekolah. Q merupakan kaki garis tegak lurus dari P ke L.

### 7.2 Mengapa titik itu yang terdekat?

Ambil sembarang titik $Z$ pada garis dan titik Q yang kita temukan.

Vektor $Q-Z$ sejajar garis, sementara $P-Q$ tegak lurus garis. Kedua vektor ortogonal.

Dari identitas kuadrat panjang,

```math
\|P-Z\|^2=\|P-Q\|^2+\|Q-Z\|^2.
```

Karena suku kedua taknegatif, jarak P ke Z paling sedikit sama dengan jarak P ke Q. Bila $Z\ne Q$, suku kedua positif dan jarak lebih panjang.

Maka Q benar-benar satu-satunya titik terdekat pada L. Kita tidak mengandalkan gambar yang kebetulan terlihat tegak lurus atau metode kalkulus ekstremum.

### 7.3 Rumus jarak

Perpindahan $P-Q=tN$. Panjangnya

```math
\|P-Q\|=|t|\sqrt{A^2+B^2}.
```

Substitusikan rumus t:

```math
\boxed{d(P,L)=\frac{|Au+Bv+C|}{\sqrt{A^2+B^2}}}.
```

Rumus ini berlaku untuk setiap orientasi garis, termasuk garis horizontal dan vertikal.

**Contoh:** P=$(4,1)$, L=$3x+4y-5=0$.

```math
e=3(4)+4(1)-5=11.
```

Norma normal adalah 5. Maka jarak P ke L ialah $11/5$.

Nilai $t=11/25$ dan kaki proyeksi

```math
Q=\left(4-\frac{33}{25},1-\frac{44}{25}\right)
=\left(\frac{67}{25},-\frac{19}{25}\right).
```

Cek persamaan garis: $3(67/25)+4(-19/25)-5=(201-76)/25-5=0$.

### 7.4 Bukti silang dengan melengkapi kuadrat

Cara lain memeriksa jarak berlaku bila garis tidak vertikal. Misalkan garis $y=mx+b$ dan P=$(u,v)$.

Titik sembarang pada garis adalah $Z(x)=(x,mx+b)$. Kuadrat jarak dari P ialah

```math
D(x)^2=(x-u)^2+(mx+b-v)^2.
```

Kembangkan kedua kuadrat:

```math
D(x)^2=(1+m^2)x^2-2[u+m(v-b)]x+u^2+(v-b)^2.
```

Koefisien kuadrat positif. Maka minimum dicapai pada

```math
x_0=\frac{u+m(v-b)}{1+m^2}.
```

Untuk melihat nilai minimumnya, tulis $w=v-b$, $M=1+m^2$, $B_0=u+mw$. Bentuk kuadrat lengkapnya

```math
D(x)^2=M\left(x-\frac{B_0}{M}\right)^2
+u^2+w^2-\frac{B_0^2}{M}.
```

Suku pertama minimum pada $x=B_0/M$ dan bernilai nol. Kalikan suku sisa dengan penyebut M; identitas dari bagian 1.1 memberi

```math
M(u^2+w^2)-(u+mw)^2=(mu-w)^2.
```

Maka nilai minimum kuadrat jaraknya adalah

```math
\frac{(mu+b-v)^2}{1+m^2}.
```

Mengambil akar taknegatif memberikan

```math
d(P,L)=\frac{|mu+b-v|}{\sqrt{1+m^2}}.
```

Rumus tersebut sama dengan rumus umum karena $mx-y+b=0$. Metode proyeksi berlaku juga untuk garis vertikal; metode melengkapi kuadrat memberikan pemeriksaan silang yang berguna untuk garis nonvertikal.

## 8. Jarak bertanda dan orientasi normal

Kadang kita ingin mengetahui bukan hanya jarak titik ke garis, melainkan di sisi mana titik tersebut berada.

Pilih normal satuan

```math
\widehat N=\frac{(A,B)}{\sqrt{A^2+B^2}}.
```

Definisikan jarak bertanda terhadap normal pilihan sebagai

```math
s(P,L)=\frac{Au+Bv+C}{\sqrt{A^2+B^2}}.
```

Nilai positif berarti P berada di sisi ke arah $\widehat N$ dari garis. Nilai negatif berarti berada di sisi berlawanan. Nilai nol berarti P tepat pada garis.

Jarak biasa selalu $|s(P,L)|$.

Persamaan garis bisa dikalikan dengan sembarang konstanta taknol. Jika konstanta positif, arah normal dan tanda jarak tetap; jika konstanta negatif, arah normal dibalik sehingga tanda juga berubah. Jarak biasa tidak berubah dalam kedua kasus.

**Contoh:** garis horizontal $y=3$. Gunakan normal $(0,1)$, sehingga $s(P,L)=v-3$. Titik $(5,7)$ memiliki jarak bertanda 4; titik $(5,1)$ bertanda $-2$.

Bila kita mengarahkan garis ke kanan dengan vektor $(1,0)$, normal kiri adalah $(0,1)$. Maka sisi kiri dari arah berjalan adalah bagian atas. Untuk arah $V=(p,q)$, **normal kiri** adalah $(-q,p)/\|V\|$, diperoleh dari rotasi berlawanan arah jarum jam 90 derajat.

Dalam penggunaan jarak bertanda penting menyebut pilihan normal. Sumber R7 Appendix memiliki konvensi arah normal/“sisi kiri” yang perlu dibaca hati-hati dan tidak boleh digabung secara tidak konsisten. Kita menetapkan normal kiri melalui rotasi eksplisit sehingga makna positif tidak berubah diam-diam.

Kredit: R4 Ch4 problem 22 hlm. 73–74; R7 Appendix geometri analitik hlm. 526–532. Proyeksi, pembuktian jarak minimum dan pilihan orientasi di atas merupakan uraian orisinal.

## 9. Latihan bertahap

### A. Jarak, norma dan bukti

1. Untuk $P=(-3,4)$ dan $Q=(1,-2)$, tentukan perpindahan $Q-P$, perpindahan $P-Q$, dan jaraknya.
2. Hitung norma vektor $(5,-12)$.
3. Untuk $U=(2,3)$ dan $V=(4,-1)$, hitung dot product dan kedua norma. Periksa ketaksamaan Cauchy–Schwarz dengan membandingkan kuadrat.
4. Untuk $U=(2,6)$ dan $V=(-1,-3)$, apakah kesamaan dalam Cauchy–Schwarz berlaku? Apakah kesamaan dalam ketaksamaan segitiga juga berlaku?
5. Untuk $U=(3,1)$ dan $V=(6,2)$, periksa kedua kesamaan pada soal 4.
6. Buktikan $|ac+bd|\le\sqrt{a^2+b^2}\sqrt{c^2+d^2}$ dari identitas kuadrat yang diajarkan.
7. Jika $P=(0,0)$, $Q=(1,2)$ dan $R=(3,6)$, apakah jarak langsung sama dengan jumlah jarak melalui Q? Buktikan dengan perpindahan.
8. Jika $P=(0,0)$, $Q=(1,0)$, $R=(1,1)$, hitung kedua panjang di soal 7 dan tentukan jenis ketaksamaannya.

### B. Garis dan kemiringan

9. Tentukan apakah $f(x)=5x-7$ afin dan linear dalam arti mempertahankan operasi. Buktikan dengan nilai di nol.
10. Untuk $f(x)=4x$, buktikan linearitas terhadap jumlah dan skalar.
11. Tentukan gradien dan garis melalui $(-1,8)$ serta $(3,-4)$.
12. Garis melalui $(2,-3)$ dengan gradien $5/2$; tentukan bentuk titik–kemiringan dan bentuk $mx+b$.
13. Dua titik $(4,2)$ dan $(4,9)$ diberikan. Tentukan garis dan jelaskan mengapa rumus rasio gradien tidak dapat dipakai.
14. Apakah titik yang sama $(3,3)$ diberikan dua kali menentukan satu garis unik? Jelaskan.
15. Untuk $f(x)=x^2+1$, hitung laju rata-rata pada $[0,3]$ dan $[3,5]$.
16. Harga Rp22.000 ditetapkan per satu unit barang, dengan ongkos awal Rp15.000. Tentukan fungsi model, domain yang masuk akal, dan laju perubahan rata-rata untuk pembelian 2 sampai 6 unit.
17. Sebuah garis memiliki gradien lama $3/4$. Koordinat baru $X=2x$, $Y=5y$. Tentukan gradien baru.
18. Untuk garis $y=2x-1$ dan $y=-3x+9$, tentukan titik perpotongan.
19. Jika fungsi $f$ menerima semua real dan laju perubahan antara setiap dua masukan berbeda selalu 6, serta $f(2)=9$, tentukan rumusnya melalui bentuk titik–kemiringan.
20. Tentukan hubungan garis $y=-2x+4$ dan $y=-2x-1$.

### C. Bentuk implisit, arah dan jarak

21. Tentukan gradien, vektor normal dan satu vektor arah untuk $4x-2y+7=0$.
22. Tentukan garis $5x+0y-20=0$. Apakah mempunyai gradien real?
23. Deskripsikan solusi persamaan $0x+0y+0=0$ dan $0x+0y+3=0$.
24. Tentukan normal dan satu arah garis $3x+4y-12=0$. Berikan parameter garis melalui titik $(4,0)$.
25. Periksa apakah garis $y=2x+3$ dan $y=-x/2+7$ tegak lurus.
26. Periksa apakah garis $x-5=0$ dan $y+1=0$ tegak lurus dengan metode normal.
27. Periksa apakah kedua garis $2x+3y=1$, $3x-2y=8$ tegak lurus.
28. Hitung jarak titik $P=(3,-1)$ ke garis $4x-3y-5=0$.
29. Tentukan kaki proyeksi titik $P=(2,6)$ ke garis $x+y-4=0$. Periksa hasil pada persamaan garis.
30. Hitung jarak $(6,2)$ ke garis vertikal $x=-1$.
31. Hitung jarak $(1,-4)$ ke garis $y=3x+2$ dengan rumus umum, kemudian dengan rumus khusus untuk $y=mx+b$.
32. Untuk garis $y=-2$ dengan normal $(0,1)$, tentukan jarak bertanda titik $(3,5)$ dan $(1,-6)$.
33. Untuk garis $x+y=0$ dan titik $P=(1,1)$, hitung jarak bertanda dengan normal $(1,1)$ maupun $(-1,-1)$. Apakah jarak tak bertanda berubah?
34. Buktikan bahwa jika persamaan garis dikalikan konstanta negatif, maka jarak biasa tetap sama, sedangkan jarak bertanda berbalik.

## 10. Evaluasi penguasaan

1. Untuk $U=(1,4)$ dan $V=(-2,5)$, periksa Cauchy–Schwarz serta tentukan apakah ketaksamaan segitiga ketat.
2. Buktikan secara singkat bahwa fungsi dengan laju perubahan sama pada setiap pasangan masukan berbeda adalah afin.
3. Tentukan garis melalui $(-4,7)$ dan $(2,-5)$, serta intersep vertikalnya.
4. Untuk fungsi $s(t)=2t^2+1$ pada $t\ge0$, hitung laju rata-rata pada $[1,4]$ dan satuannya jika $s$ meter dan t detik.
5. Tentukan gradien baru jika koordinat $X=3x$ dan $Y=y/2$, sementara gradien lama $m=-6$.
6. Tentukan normal dan arah garis $x-7=0$. Buat bentuk parametris dan jelaskan sifat vertikalnya.
7. Periksa apakah $5x+2y-7=0$ tegak lurus dengan $2x-5y+9=0$.
8. Hitung jarak dan kaki proyeksi P=$(3,2)$ ke garis $x+2y-1=0$.
9. Tentukan jarak bertanda P=$(2,-5)$ ke garis $y=1$ dengan dua pilihan normal berlawanan. Jelaskan perbedaan tandanya.
10. Buktikan bahwa kaki proyeksi Q dari titik P ke garis L adalah satu-satunya titik di L yang meminimalkan jarak dari P, menggunakan ortogonalitas.

## 11. Pembahasan latihan

### A. Jarak dan norma

1. $Q-P=(4,-6)$; $P-Q=(-4,6)$. Jarak $\sqrt{16+36}=\sqrt{52}=2\sqrt{13}$.
2. $\sqrt{25+144}=13$.
3. Dot product $2(4)+3(-1)=5$. Norma $\sqrt{13}$ dan $\sqrt{17}$. Kuadrat 25 tidak melebihi $13\cdot17=221$; ketaksamaan ketat.
4. Vektor sejajar karena $V=-U/2$. Dot product negatif, sehingga Cauchy–Schwarz berlaku dengan kesamaan melalui nilai mutlak. Ketaksamaan segitiga ketat karena arah berlawanan dan keduanya bukan nol.
5. $V=2U$, arah sama dan keduanya taknol. Maka Cauchy–Schwarz dan ketaksamaan segitiga sama-sama berlaku dengan kesamaan.
6. Kembangkan produk kuadrat dikurangi kuadrat dot menjadi $(ad-bc)^2\ge0$. Kedua sisi yang didekatkan berasal dari kuadrat besaran taknegatif, sehingga mengambil akar memberi hasil yang diminta.
7. $U=Q-P=(1,2)$ dan $V=R-Q=(2,4)=2U$. Perpindahan sejajar searah; panjang $\sqrt5+2\sqrt5=3\sqrt5$, sama dengan $d(P,R)=\sqrt{9+36}=3\sqrt5$.
8. Jarak melalui Q adalah $1+1=2$, sedangkan jarak langsung $\sqrt2$. Ketaksamaan ketat; dua vektor arah berbeda.

### B. Garis dan gradien

9. Afin karena berbentuk $mx+b$. Tidak linear dalam arti aljabar linear karena $f(0)=-7$ bukan nol.
10. $f(x+y)=4x+4y=f(x)+f(y)$ dan $f(cx)=4cx=c(4x)=cf(x)$ untuk setiap real.
11. Gradien $(-4-8)/(3-(-1))=-12/4=-3$. Persamaan $y-8=-3(x+1)$ atau $y=-3x+5$.
12. $y+3=(5/2)(x-2)$, sehingga $y=(5/2)x-8$.
13. Garis vertikal $x=4$. Selisih horizontal nol, jadi rasio dengan penyebut nol tidak didefinisikan.
14. Tidak. Satu titik dapat dilalui banyak garis dengan arah berbeda, termasuk garis vertikal dan horizontal.
15. Pada $[0,3]$, rasio $(10-1)/3=3$. Pada $[3,5]$, rasio $(26-10)/2=8$. Perubahan tidak konstan.
16. Model $P(n)=15\,000+22\,000n$, dengan $n$ integer taknegatif. Rata-rata dari 2 sampai 6 adalah $22\,000$ rupiah per barang, karena kenaikan ongkos awal saling hapus.
17. Rasio skala $\beta/\alpha=5/2$. Gradien baru $(5/2)(3/4)=15/8$.
18. $2x-1=-3x+9$ memberi $5x=10$, $x=2$ dan $y=3$. Titik $(2,3)$.
19. $f(x)=9+6(x-2)=6x-3$. Pada $x=2$ memberikan 9.
20. Sejajar dan berbeda; gradien sama $-2$, intersep berbeda.

### C. Bentuk implisit dan proyeksi

21. Ubah ke bentuk $y=2x+7/2$; gradien 2. Normal $(4,-2)$ dan arah $(2,4)$.
22. $x=4$, garis vertikal. Tidak mempunyai gradien real.
23. Persamaan pertama benar untuk seluruh pasangan real; kedua tidak pernah benar, sehingga himpunan kosong.
24. Normal $(3,4)$, arah $(-4,3)$. Karena $(4,0)$ memenuhi persamaan, parameter $(4-4t,3t)$.
25. Hasil kali gradien $2(-1/2)=-1$. Tegak lurus.
26. Normal $(1,0)$ dan $(0,1)$, dot product nol. Tegak lurus.
27. Normal $(2,3)$ dan $(3,-2)$, dot product $6-6=0$. Tegak lurus.
28. $e=4(3)-3(-1)-5=10$; norma normal 5. Jarak 2.
29. $e=2+6-4=4$, norma kuadrat 2, sehingga $t=2$. Kaki $Q=(2,6)-2(1,1)=(0,4)$. Terbukti $0+4-4=0$.
30. Garis $x+1=0$ memiliki normal $(1,0)$. Jarak $|6+1|=7$.
31. Garis $3x-y+2=0$. Rumus umum memberi $|3(1)-(-4)+2|/\sqrt{10}=9/\sqrt{10}$. Rumus khusus $|3(1)+2-(-4)|/\sqrt{1+9}$ memberikan nilai sama.
32. Jarak bertanda $v+2$. Titik pertama bernilai 7, titik kedua $-4$.
33. Normal pertama memberi $s=2/\sqrt2=\sqrt2$. Normal kedua arah kebalikan memberi $-\sqrt2$. Jarak biasa $\sqrt2$ pada kedua pilihan.
34. Ganti koefisien dengan $kA,kB,kC$, dengan $k<0$. Pembilang jarak bertanda menjadi k kali nilai lama, penyebut menjadi $|k|$ kali norma lama. Karena $k/|k|=-1$, tanda berbalik. Nilai mutlak tetap sama.

## 12. Pembahasan evaluasi

1. Dot product $-2+20=18$. Kuadratnya 324; kuadrat norma hasil kali $17\cdot29=493$. Cauchy–Schwarz ketat. Vektor tidak sejajar, sehingga ketaksamaan segitiga juga ketat.
2. Jika rasio selalu m, pilih satu masukan awal a. Untuk $x\ne a$, $[f(x)-f(a)]/(x-a)=m$. Maka $f(x)=m(x-a)+f(a)$ dan persamaan juga benar pada a. Jadi berbentuk $mx+b$ dengan $b=f(a)-ma$.
3. Gradien $(-5-7)/(2-(-4))=-2$. Persamaan $y-7=-2(x+4)$ menghasilkan $y=-2x-1$. Intersep vertikal $(0,-1)$.
4. $s(4)=33$ dan $s(1)=3$. Rasionya $30/3=10$ meter per detik.
5. $\beta/\alpha=(1/2)/3=1/6$. Gradien baru $-6/6=-1$.
6. Normal $(1,0)$, arah $(0,1)$. Ambil titik $(7,0)$ dan parametrisasikan $(7,t)$. Koordinat horizontal tetap 7 sehingga vertikal.
7. Normal $(5,2)$ dan $(2,-5)$, dot product $10-10=0$. Tegak lurus.
8. $e=3+4-1=6$ dan $A^2+B^2=5$. Jarak $6/\sqrt5$. Kaki proyeksi $(3,2)-(6/5)(1,2)=(9/5,-2/5)$. Cek $9/5-4/5-1=0$.
9. Dengan normal atas $(0,1)$, jarak bertanda $v-1=-6$. Dengan normal bawah $(0,-1)$, jarak bertanda $1-v=6$. Jarak biasa tetap 6; tanda berubah karena orientasi berlawanan.
10. Ambil titik Z sembarang di L. Vektor $P-Q$ normal terhadap L, sedangkan $Q-Z$ berada di arah L. Dot product keduanya nol. Maka $\|P-Z\|^2=\|P-Q\|^2+\|Q-Z\|^2$. Bila Z berbeda dengan Q, suku terakhir positif dan jarak P ke Z lebih besar. Karena Q berada pada L, ia merupakan satu-satunya minimizer (titik yang menghasilkan jarak minimum).

## 13. Titik berhenti dan referensi

Jangan menganggap gradien sebagai sudut yang langsung terlihat pada gambar. Coba jelaskan satuannya, bedakan garis vertikal, dan periksa setiap pembagi sebelum memakai rumus.

Jika Anda masih sering menukar vektor normal dan arah, ulangi latihan 21–27. Jika proyeksi belum jelas, gambar titik P, garis L, kaki Q dan titik lain Z, lalu turunkan kembali identitas panjang pada bagian 7.

Bagian berikutnya mengembangkan keluarga garis, interpolasi, model dan laju perubahan yang tidak konstan.

- R4 Spivak, *Calculus* (edisi keempat, 2008), Ch4 hlm. 56–60, latihan 6–9 hlm. 70–71 dan 22 hlm. 73–74; Appendix 1 hlm. 75–79. Lingkup: garis sebagai pasangan, gradien, bentuk umum, tegak lurus, ketaksamaan jarak, pembuktian jarak minimum.
- R7 Courant–Robbins/Stewart, *What Is Mathematics?* (2nd ed., 1996), II §3 hlm. 72–77 dan appendix geometri analitik hlm. 526–532 (audit sumber tim). Lingkup: koordinat terarah, orientasi normal dan jarak bertanda; perbedaan konvensi arah dinyatakan eksplisit.
- R1 Lang, *Basic Mathematics* (1971), §§10.1–10.3 hlm. 229–246; R8 Lang–Murrow, *Geometry: A High School Course*, Bab 10, prasyarat vektor dan proyeksi. R3 Thompson–Gardner (1998) Pendahuluan 1–2 hlm. 10–29 sebagai dasar melihat perubahan.
- Semua contoh, diagram, latihan dan solusi dibuat orisinal; kredit merujuk konsep dan cakupan, bukan salinan naskah. Interpolasi, berkas garis dan analisis model dilanjutkan pada bagian B.

[Kembali ke peta Precalculus](README.md).
