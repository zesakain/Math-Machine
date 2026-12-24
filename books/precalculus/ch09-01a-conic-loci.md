# Bab PC 9.1 A — Lokus lingkaran, parabola, elips, dan hiperbola

Selama ini kita sering menggunakan persamaan untuk menentukan nilai suatu fungsi. Tetapi sebuah persamaan dua koordinat tidak harus menentukan tepat satu hasil $y$ untuk setiap $x$.

Bab ini memperluas cara pandang kita. Kita mulai dari kondisi geometris yang harus dipenuhi sebuah titik, kemudian memperoleh persamaan koordinat yang menggambarkan semua titik tersebut. Empat bentuk yang akan dipelajari adalah lingkaran, parabola, elips, dan hiperbola. Mereka merupakan keluarga konik yang akan dihubungkan dengan irisan kerucut pada bagian berikutnya.

## 1. Lokus dan lingkaran

**Kredit sumber:** R7, Richard Courant dan Herbert Robbins, direvisi Ian Stewart, *What Is Mathematics?* edisi kedua (1996), Bab II §3 hlm. 72–77, Appendix hlm. 526–532 (PDF 97–102 dan 551–557). R4, Michael Spivak, *Calculus* edisi keempat (2008), Bab 4 hlm. 65–74 (PDF 84–93).

### 1.1 Lokus sebagai himpunan penyelesaian geometris

Kata **lokus** (*locus*) menelusuri Latin *locus*, tempat. Dalam matematika, lokus adalah himpunan semua titik yang memenuhi suatu kondisi.

Contoh: lokus titik yang berjarak dua dari sumbu mendatar terdiri dari dua garis, $y=2$ dan $y=-2$. Kita tidak mencari satu titik saja.

Pada contoh lain, lokus titik yang berjarak sama dari $(0,0)$ dan $(4,0)$ adalah garis $x=2$. Untuk membuktikannya, tulis persamaan jarak:

```math
\sqrt{x^2+y^2}=\sqrt{(x-4)^2+y^2}.
```

Kedua ruas tidak negatif, sehingga penguadratan merupakan langkah dua arah: hasil kuadrat sama jika dan hanya jika kedua jarak sama.

```math
x^2+y^2=(x-4)^2+y^2
\quad\Longleftrightarrow\quad x=2.
```

Garis itu merupakan garis sumbu tegak lurus ruas yang menghubungkan kedua titik tetap.

Dua arah implikasi diperlukan dalam pembuktian lokus:

- Jika suatu titik memenuhi kondisi geometris, maka koordinatnya memenuhi persamaan aljabar.
- Jika koordinatnya memenuhi persamaan aljabar, maka titik itu benar-benar memenuhi kondisi geometris.

Tanpa arah kedua, proses manipulasi persamaan mungkin memasukkan titik tambahan yang sebenarnya tidak memenuhi kondisi semula.

### 1.2 Lingkaran dari jarak terhadap pusat

Ambil pusat $C=(h,k)$ dan jari-jari $r>0$. Lingkaran adalah lokus titik $P$ dengan $d(P,C)=r$.

Gunakan rumus jarak dari Basic Math:

```math
\sqrt{(x-h)^2+(y-k)^2}=r.
```

Kedua ruas tidak negatif. Karena itu kita dapat menguadratkan dan membalik langkah tersebut secara sah:

```math
\boxed{(x-h)^2+(y-k)^2=r^2.}
```

Kondisi tersebut adalah persamaan lingkaran, bukan fungsi tunggal $y=f(x)$ pada seluruh lokus. Sebagai contoh, lingkaran berjari-jari tiga berpusat di asal mengandung $(0,3)$ dan $(0,-3)$ yang mempunyai absis sama.

Kita dapat membagi lingkaran menjadi dua grafik:

```math
y=k+\sqrt{r^2-(x-h)^2},
\qquad h-r\le x\le h+r,
```

```math
y=k-\sqrt{r^2-(x-h)^2},
\qquad h-r\le x\le h+r.
```

Akar real memaksa domain tersebut. Kedua grafik bertemu pada ujung kiri dan kanan. Tidak semua lokus yang berguna harus menjadi grafik fungsi tunggal.

Kata *circle* berkaitan dengan Latin *circulus*, lingkaran kecil. Dalam bab ini lingkaran berarti garis tepi atau himpunan titik pada jarak tetap; cakram berarti bagian dalam beserta garis tepinya jika memakai syarat jarak tidak melebihi jari-jari.

### 1.3 Mengenali lingkaran dari persamaan umum

Perhatikan bentuk:

```math
x^2+y^2+Dx+Ey+F=0.
```

Untuk menemukan pusatnya, kelompokkan suku $x$ dan $y$. Lengkapi kuadrat dengan menambah dan mengurang kuadrat setengah koefisien linear.

```math
\left(x+\frac D2\right)^2+
\left(y+\frac E2\right)^2
=\frac{D^2+E^2}{4}-F.
```

Definisikan $K=(D^2+E^2)/4-F$.

- Jika $K>0$, persamaan menyatakan lingkaran berpusat di $(-D/2,-E/2)$ dengan jari-jari $\sqrt K$.
- Jika $K=0$, kedua kuadrat harus nol, sehingga lokus hanya satu titik pusat. Ini bukan lingkaran dengan jari-jari positif.
- Jika $K<0$, tidak ada penyelesaian real karena jumlah kuadrat tidak mungkin negatif.

Contoh:

```math
x^2+y^2-6x+4y+5=0.
```

Setelah melengkapi kuadrat:

```math
(x-3)^2+(y+2)^2=8.
```

Pusat $(3,-2)$, jari-jari $2\sqrt2$.

Contoh lain:

```math
x^2+y^2+2x-8y+20=0
\quad\Longleftrightarrow\quad
(x+1)^2+(y-4)^2=-3.
```

Lokusnya kosong, walaupun ekspresi awal menyerupai persamaan lingkaran.

Jika kedua koefisien kuadrat sama dengan suatu bilangan bukan nol $A$, bagi seluruh persamaan dengan $A$ terlebih dahulu. Jika koefisien berbeda atau terdapat suku silang $xy$, bentuk umumnya dapat menjadi konik lain. Klasifikasi konik melalui translasi dan rotasi akan dipelajari setelah kita memahami masing-masing lokus.

### 1.4 Lingkaran melalui tiga titik berbeda

Dua titik berbeda menentukan satu garis, tetapi belum menentukan satu lingkaran. Berapa titik yang diperlukan?

Misalkan $P_1,P_2,P_3$ tiga titik berbeda. Jika sebuah lingkaran melewati ketiganya, pusatnya berjarak sama dari ketiga titik. Maka pusat harus berada pada dua garis sumbu tegak lurus, masing-masing untuk ruas $P_1P_2$ dan $P_1P_3$.

Jika ketiga titik tidak segaris, dua ruas tersebut mempunyai arah tidak sejajar. Garis-garis sumbu tegak lurusnya juga tidak sejajar, sehingga bertemu tepat di satu titik $C$. Karena $C$ berjarak sama dari $P_1,P_2$ dan juga dari $P_1,P_3$, ia benar-benar merupakan pusat suatu lingkaran melalui ketiga titik.

Jari-jari $d(C,P_1)$ positif, sebab jika nol maka $C=P_1$ dan jarak ke $P_2$ tidak nol, berlawanan dengan sifat pusat.

Ini membuktikan **keberadaan dan keunikan** lingkaran melalui tiga titik berbeda yang tidak segaris. Istilah *nonkolinear* berarti tidak berada pada satu garis; akar leksikal *collinear* terkait Latin *linea*, garis.

### 1.5 Menentukan pusat secara sistematis

Ambil tiga titik $(1,2),(5,2),(1,6)$. Misalkan pusat $(h,k)$.

Dari kesamaan kuadrat jarak ke dua titik pertama:

```math
(h-1)^2+(k-2)^2=(h-5)^2+(k-2)^2.
```

Batalan suku yang sama menghasilkan $h=3$. Dari kesamaan jarak ke titik pertama dan ketiga, kita memperoleh $k=4$.

Jari-jari kuadratnya $(3-1)^2+(4-2)^2=8$. Maka persamaan lingkaran:

```math
(x-3)^2+(y-4)^2=8.
```

Cara lain adalah memasukkan koordinat ketiga titik ke bentuk $x^2+y^2+Dx+Ey+F=0$ dan menyelesaikan sistem linear untuk $D,E,F$. Kedua metode ekuivalen, karena pusat adalah $(-D/2,-E/2)$.

Untuk sistem pusat yang umum, mengurangkan dua persamaan kuadrat jarak menghilangkan $h^2+k^2$ dan menghasilkan persamaan linear. Dua persamaan demikian mempunyai determinan tidak nol persis ketika vektor $P_2-P_1$ dan $P_3-P_1$ tidak sejajar. Ini adalah bentuk aljabar dari alasan geometris keunikan.

### 1.6 Tiga titik segaris dan kasus pengulangan

Jika tiga titik **berbeda** segaris, tidak ada lingkaran berjari-jari positif yang melewati ketiganya.

Mengapa? Pilih koordinat berarah sepanjang garis itu, dengan kaki tegak lurus dari kandidat pusat pada koordinat $s$. Jarak kuadrat suatu titik pada garis dengan koordinat $t$ terhadap pusat dapat ditulis $(t-s)^2+d^2$, di mana $d$ jarak pusat ke garis.

Agar titik berada pada lingkaran berjari-jari $r$, diperlukan:

```math
(t-s)^2=r^2-d^2.
```

Persamaan kuadrat ini memiliki paling banyak dua penyelesaian real berbeda. Jadi paling banyak dua titik berbeda dari garis dapat berada pada lingkaran.

Jika tiga data mengandung pengulangan, kita wajib menghitung titik **berbeda**, bukan hanya jumlah data yang ditulis. Dua titik berbeda saja memiliki tak hingga banyak kandidat pusat di garis sumbu tegak lurus. Satu titik saja memiliki tak hingga banyak lingkaran berjari-jari positif yang melewatinya.

## 2. Parabola: fokus dan direktriks

**Kredit sumber:** R4 Bab 4 soal 21–22 hlm. 73–74; R7 Appendix hlm. 526–532. Rumus jarak, sumbu tegak lurus dan rotasi menggunakan fondasi Basic Math.

Kata *parabola* berasal dari Yunani *parabolē*, berkaitan dengan perbandingan atau penempatan berdampingan. Dalam geometri klasik, ia adalah satu jenis konik.

Kita menggunakan definisi lokus yang tepat:

**Parabola** adalah himpunan titik yang berjarak sama dari sebuah titik tetap yang disebut fokus dan sebuah garis tetap yang disebut direktriks, dengan fokus tidak terletak pada direktriks.

Kata *focus* berasal dari Latin untuk tempat perapian atau pusat perhatian; *directrix* menamai garis pengarah. Kedua istilah memiliki kedudukan matematis yang spesifik dalam definisi.

### 2.1 Jarak dari titik ke sebuah garis

Misalkan garis $\ell$ dinyatakan:

```math
Ax+By+C=0,\qquad (A,B)\ne(0,0).
```

Vektor $n=(A,B)$ tegak lurus garis, karena selisih koordinat dua titik pada garis memenuhi $A\Delta x+B\Delta y=0$.

Untuk titik $P=(x,y)$, pilih sembarang titik $Q=(q_x,q_y)$ pada garis. Panjang komponen vektor $P-Q$ sepanjang unit normal $n/\|n\|$ merupakan jarak tegak lurus yang ingin kita ukur.

```math
d(P,\ell)=
\frac{|A(x-q_x)+B(y-q_y)|}{\sqrt{A^2+B^2}}.
```

Karena $Aq_x+Bq_y=-C$, kita memperoleh:

```math
\boxed{d(P,\ell)=\frac{|Ax+By+C|}{\sqrt{A^2+B^2}}.}
```

Komponen sejajar garis tidak berpengaruh terhadap jarak tegak lurus. Untuk memastikan jarak yang dimaksud memang yang terpendek, kaki proyeksi tegak lurus memberi jarak tersebut, sedangkan setiap titik garis lain membentuk segitiga siku-siku dengan jarak yang lebih besar, melalui Teorema Pythagoras.

Syarat $(A,B)\ne(0,0)$ wajib: jika normal nol, persamaan bukan garis yang sah dan pembagian di atas tidak dapat dilakukan.

### 2.2 Bentuk standar parabola vertikal

Ambil fokus $F=(0,p)$ dan direktriks $y=-p$ dengan $p\ne0$. Jarak sebuah titik $P=(x,y)$ dari fokus dan garis adalah:

```math
d(P,F)=\sqrt{x^2+(y-p)^2},
\qquad d(P,\ell)=|y+p|.
```

Kedua jarak tidak negatif, sehingga kesamaan jarak ekuivalen dengan kesamaan kuadrat:

```math
\begin{aligned}
x^2+(y-p)^2&=(y+p)^2\\
x^2&=4py.
\end{aligned}
```

Jadi persamaan standarnya:

```math
\boxed{x^2=4py,\qquad p\ne0.}
```

Sebaliknya, jika titik memenuhi $x^2=4py$, maka:

```math
x^2+(y-p)^2
=4py+(y-p)^2=(y+p)^2.
```

Ambil akar utama kedua ruas. Karena jarak tidak negatif, kita kembali memperoleh $d(P,F)=|y+p|=d(P,\ell)$. Ini membuktikan bahwa tidak ada titik tambahan yang muncul melalui penguadratan.

Titik puncak (*vertex*) adalah $(0,0)$, titik tengah antara fokus dan titik terdekat direktriks pada sumbu. Sumbu parabola adalah $x=0$. Jika $p>0$, grafik terbuka ke atas. Jika $p<0$, grafik terbuka ke bawah.

Perhatikan bahwa $p$ dapat bertanda. Jarak fokus ke puncak adalah $|p|$, bukan jarak negatif.

### 2.3 Translasi dan sumbu mendatar

Jika titik puncak $(h,k)$ dan sumbunya vertikal, ganti $x$ dengan $x-h$, dan $y$ dengan $y-k$:

```math
(x-h)^2=4p(y-k).
```

Fokus $(h,k+p)$, direktriks $y=k-p$.

Jika sumbunya mendatar, tukar peran koordinat:

```math
(y-k)^2=4p(x-h).
```

Fokus $(h+p,k)$, direktriks $x=h-p$. Untuk $p>0$ parabola terbuka ke kanan; untuk $p<0$ terbuka ke kiri.

Contoh: $y=2(x-1)^2-3$. Ubah menjadi $(x-1)^2=(1/2)(y+3)$. Maka $4p=1/2$, atau $p=1/8$. Puncaknya $(1,-3)$, fokus $(1,-23/8)$, direktriks $y=-25/8$.

Meskipun bentuk awal merupakan grafik fungsi kuadrat, interpretasi fokus dan direktriks berasal dari kesetaraan jarak yang telah dibuktikan.

### 2.4 Sumbu yang tidak sejajar sumbu koordinat

Definisi fokus dan direktriks tidak bergantung pada orientasi koordinat.

Misalkan fokus $F$ berada di luar garis $\ell$. Tentukan kaki tegak lurus $D$ dari fokus ke garis tersebut. Misalkan:

- $V=(F+D)/2$ adalah titik tengah.
- $p=\|F-D\|/2>0$ adalah jarak puncak ke fokus.
- $n=(F-D)/\|F-D\|$ adalah vektor satuan dari direktriks menuju fokus.
- $m$ adalah suatu vektor satuan yang tegak lurus $n$.

Untuk titik $P$, gunakan koordinat lokal:

```math
u=(P-V)\cdot n,\qquad
v=(P-V)\cdot m.
```

Karena $n,m$ ortonormal, panjang dan jarak dalam koordinat lokal sama dengan panjang dan jarak pada koordinat awal.

Fokus memiliki koordinat lokal $(u,v)=(p,0)$. Direktriks memiliki persamaan $u=-p$, sebab ia tegak lurus $n$ dan melewati titik $D=V-pn$.

Maka definisi jarak menjadi:

```math
\sqrt{(u-p)^2+v^2}=|u+p|.
```

Seperti sebelumnya, kuadrat kedua ruas memberi $v^2=4pu$, dan langkah ini dapat dibalik karena kedua ruas tidak negatif.

Jadi bentuk parabola dengan orientasi sembarang adalah:

```math
\boxed{\bigl((P-V)\cdot m\bigr)^2=4p\bigl((P-V)\cdot n\bigr).}
```

Karena $p>0$, $u\ge0$ pada parabola, sehingga arah bukaan menuju fokus.

### 2.5 Contoh sumbu miring

Ambil fokus $F=(2,2)$ dan direktriks $x+y=0$. Kaki tegak lurus dari $F$ adalah $(0,0)$, sehingga puncak $V=(1,1)$, dan $p=\sqrt2$.

Pilih unit normal dan unit vektor tegak lurus:

```math
n=\frac{(1,1)}{\sqrt2},\qquad
m=\frac{(1,-1)}{\sqrt2}.
```

Untuk $P=(x,y)$:

```math
u=\frac{x+y-2}{\sqrt2},\qquad
v=\frac{x-y}{\sqrt2}.
```

Substitusi ke $v^2=4pu$:

```math
\frac{(x-y)^2}{2}=4(x+y-2).
```

Jadi persamaan parabola adalah:

```math
(x-y)^2=8(x+y-2).
```

Periksa titik puncak $(1,1)$: kedua ruas nol. Garis sumbu parabola adalah $x=y$ dan bukaannya menuju arah $(1,1)$.

### 2.6 Jika fokus berada pada direktriks

Definisi parabola nondegenerat memerlukan fokus di luar garis. Jika fokus terletak pada direktriks, kita masih dapat memeriksa kondisi jaraknya, tetapi hasilnya bukan parabola biasa.

Pilih koordinat lokal yang menempatkan fokus di asal dan direktriks sebagai $u=0$. Kesamaan jarak:

```math
\sqrt{u^2+v^2}=|u|.
```

Kuadratkan kedua ruas. Hasil $v^2=0$, sehingga $v=0$.

Lokusnya adalah seluruh garis melalui fokus dan tegak lurus direktriks. Ini menunjukkan mengapa menghapus syarat $p\ne0$ dari parabola standar akan mengubah jenis objek geometris yang diperoleh.

## 3. Elips: jumlah jarak ke dua fokus

**Kredit sumber:** R4 Bab 4 hlm. 65–68, R7 Bab II §3 hlm. 72–77, R7 Bab IV §8 hlm. 198–201, serta Appendix hlm. 526–532. Bagian ini hanya memakai definisi metrik dan persamaan elips; pembuktian irisan kerucut serta bola Dandelin akan dibahas kemudian.

Kata *elips* berkaitan dengan Yunani *elleipsis*, kekurangan. Nama ini berkembang dalam tradisi konik klasik. Secara matematis, kita akan menetapkan elips melalui jumlah jarak.

Ambil dua fokus $F_L=(-c,0)$ dan $F_R=(c,0)$, dengan $c\ge0$. Elips nondegenerat adalah lokus titik yang jumlah jaraknya ke kedua fokus tetap, sama dengan $2a$ untuk $a>c$.

### 3.1 Mengapa jumlah jarak tidak boleh terlalu kecil?

Dari ketaksamaan segitiga:

```math
d(P,F_L)+d(P,F_R)\ge d(F_L,F_R)=2c.
```

Jika $a<c$, persyaratan jumlah jarak $2a$ mustahil: lokus kosong.

Jika $a=c>0$, jumlah jarak sama dengan jarak lurus kedua fokus. Kesamaan ketaksamaan segitiga berlaku tepat ketika $P$ berada pada ruas tertutup antara kedua fokus, termasuk kedua ujung. Lokus menjadi sebuah ruas, bukan elips nondegenerat.

Jika kedua fokus berhimpit, $c=0$, jumlah jarak adalah dua kali jarak ke pusat. Untuk $a>0$, lokusnya lingkaran berjari-jari $a$. Jika juga $a=0$, lokus satu titik pusat.

Kasus jumlah negatif tidak menghasilkan titik. Kita biasanya memilih $2a>2c\ge0$ untuk memperoleh elips yang mempunyai bagian dalam.

### 3.2 Menurunkan persamaan elips

Asumsikan $a>c>0$. Definisikan dua jarak:

```math
d_L=\sqrt{(x+c)^2+y^2},\qquad
d_R=\sqrt{(x-c)^2+y^2}.
```

Kondisi lokusnya $d_L+d_R=2a$.

Daripada dua kali menguadratkan akar tanpa mengawasi tanda, hitung selisih kuadrat kedua jarak:

```math
\begin{aligned}
d_L^2-d_R^2
&=(x+c)^2-(x-c)^2\\
&=4cx.
\end{aligned}
```

Faktorkan:

```math
(d_L-d_R)(d_L+d_R)=4cx.
```

Karena jumlah jarak $2a>0$, kita dapat membagi untuk memperoleh $d_L-d_R=2cx/a$.

Jumlah dan selisih kedua persamaan menentukan jarak masing-masing:

```math
d_L=a+\frac{cx}{a},\qquad
d_R=a-\frac{cx}{a}.
```

Kuadratkan persamaan $d_R$:

```math
(x-c)^2+y^2=\left(a-\frac{cx}{a}\right)^2.
```

Kembangkan kedua ruas:

```math
x^2-2cx+c^2+y^2
=a^2-2cx+\frac{c^2x^2}{a^2}.
```

Batalan suku linear memberi:

```math
\left(1-\frac{c^2}{a^2}\right)x^2+y^2=a^2-c^2.
```

Definisikan $b=\sqrt{a^2-c^2}>0$. Karena $b^2=a^2-c^2$, pembagian dengan $b^2$ sah. Maka:

```math
\boxed{\frac{x^2}{a^2}+\frac{y^2}{b^2}=1,\qquad b^2=a^2-c^2.}
```

### 3.3 Membuktikan arah balik

Persamaan aljabar telah diturunkan dari kondisi fokus. Kita masih harus membuktikan tidak ada titik tambahan dari proses kuadrat.

Ambil $P=(x,y)$ yang memenuhi persamaan elips. Karena kedua suku tidak negatif, $x^2/a^2\le1$, sehingga $|x|\le a$.

Dari persamaan elips, kalkulasi balik menunjukkan:

```math
(x+c)^2+y^2=\left(a+\frac{cx}{a}\right)^2,
\qquad
(x-c)^2+y^2=\left(a-\frac{cx}{a}\right)^2.
```

Sebelum mengambil akar, periksa tanda:

```math
a\pm \frac{cx}{a}\ge a-\frac{c|x|}{a}\ge a-c>0.
```

Karena kedua ekspresi positif, akar kuadrat utamanya memang masing-masing $a+cx/a$ dan $a-cx/a$. Maka:

```math
d_L+d_R
=\left(a+\frac{cx}{a}\right)
+\left(a-\frac{cx}{a}\right)=2a.
```

Jadi titik pada persamaan pasti memenuhi kondisi metrik fokus. Kedua arah telah lengkap.

Kasus $c=0$ juga sesuai dengan bentuk persamaan: $b=a$, sehingga persamaan menjadi lingkaran $x^2+y^2=a^2$. Definisi jumlah jarak langsung memberi hasil yang sama.

### 3.4 Sumbu, fokus, dan citra cabang

Pada elips standar dengan $a>b>0$, sumbu utama mendatar dan panjangnya $2a$. Titik ujungnya $(-a,0)$ dan $(a,0)$. Sumbu minor vertikal mempunyai panjang $2b$ dengan titik ujung $(0,-b)$ dan $(0,b)$.

Fokus berada pada $(-c,0),(c,0)$ dengan:

```math
c=\sqrt{a^2-b^2}.
```

Kata “sumbu utama” di sini mengacu pada diameter yang lebih panjang pada elips nonlingkaran; untuk lingkaran semua diameter sama panjang.

Untuk menggambar elips, kita dapat memakai dua cabang grafik alami:

```math
y=\pm b\sqrt{1-\frac{x^2}{a^2}},
\qquad -a\le x\le a.
```

Tanda positif memberi setengah atas; tanda negatif memberi setengah bawah. Gabungan keduanya bukan fungsi tunggal pada absis yang interior karena mempunyai dua hasil.

Tidak ada rotasi yang membuat seluruh elips nondegenerat menjadi grafik fungsi real tunggal dari satu koordinat terhadap koordinat lainnya. Alasannya, garis vertikal melalui pusat setelah rotasi memotong elips di dua titik berlawanan jarak dari pusat: setiap arah melalui pusat mempunyai dua titik batas yang berbeda. Jadi uji garis vertikal tetap gagal bagi lokus lengkap.

Dua cabang alami di atas adalah cara yang mudah dipelajari, bukan satu-satunya kemungkinan membagi elips menjadi dua himpunan yang masing-masing merupakan grafik. Kita dapat memilih cabang atas pada absis tertentu dan bawah pada absis lain, tetapi bentuk itu mungkin melompat-lompat. Definisi kontinuitas nantinya membantu membedakan pilihan cabang yang lebih alami.

### 3.5 Eksentrisitas

Eksentrisitas (*eccentricity*) dalam elips didefinisikan sebagai:

```math
e=\frac ca,\qquad 0\le e<1.
```

Riwayat katanya berkaitan dengan gagasan berada di luar pusat. Secara matematis ia adalah rasio dua panjang, bukan jarak fokus itu sendiri.

Jika $e=0$, kedua fokus berhimpit dan elips adalah lingkaran. Jika $e$ semakin mendekati satu dari bawah, perbandingan sumbu minor terhadap sumbu utama mengecil:

```math
\frac ba=\sqrt{1-e^2}.
```

Ini menjelaskan dalam arti rasio bentuk mengapa elips dengan $e$ lebih besar makin memanjang.

Contoh: elips $x^2/25+y^2/9=1$ mempunyai $a=5,b=3,c=4$, dan eksentrisitas $4/5$. Jumlah jarak dari dua fokus ke setiap titik pada elips adalah sepuluh.

Jika sumbu utama vertikal, tukar peran $x,y$. Terapkan translasi untuk pusat lain. Jangan memilih penyebut pertama sebagai $a^2$ tanpa memeriksa arah sumbu utama: dalam konvensi kita $a$ adalah semisumbu utama, maka pada elips nilainya terbesar.

### 3.6 Hubungan fokus dan direktriks

Untuk $c>0$, pilih fokus kanan $(c,0)$ dan garis $x=a^2/c$. Karena $a>c$, posisi garis itu lebih besar dari $a$, sedangkan $x\le a$ pada elips.

Jarak dari titik elips ke garis tersebut adalah $a^2/c-x$. Dari pembuktian sebelumnya, jarak ke fokus kanan ialah $d_R=a-cx/a$. Maka:

```math
d_R=\frac ca\left(\frac{a^2}{c}-x\right)
=e\,d(P,\ell).
```

Jadi rasio jarak ke fokus terhadap jarak ke direktriks konstan sebesar eksentrisitas $e$.

Untuk elips dengan fokus berhimpit ($c=0$), rumus direktriks $a^2/c$ tidak mempunyai arti berhingga. Lingkaran kita perlakukan melalui definisi jarak terhadap pusat. Kaitan fokus–direktriks umum juga akan dipakai dalam bab koordinat polar konik.

## 4. Hiperbola: selisih mutlak jarak, cabang, dan asimtot

**Kredit sumber:** R4 Bab 4 hlm. 65–74 (termasuk hubungan rotasi $xy=c$ pada soal 23 hlm. 74), R7 II §3 hlm. 72–77, IV §8 hlm. 198–201, dan Appendix hlm. 526–532.

Kata *hiperbola* berkaitan dengan Yunani *hyperbolē*, kelebihan. Dalam definisi metrik, kita beralih dari jumlah jarak menjadi selisih mutlak dua jarak.

Dengan fokus $F_L=(-c,0)$ dan $F_R=(c,0)$, $c>0$, hiperbola nondegenerat adalah lokus titik dengan:

```math
|d_L-d_R|=2a,\qquad 0<a<c.
```

Tanda mutlak penting. Jika kita hanya meminta $d_L-d_R=2a$, kita memperoleh satu cabang saja, bukan hiperbola lengkap.

### 4.1 Batas selisih jarak

Ketaksamaan segitiga terbalik memberi:

```math
|d_L-d_R|\le d(F_L,F_R)=2c.
```

Maka kondisi $a>c$ mustahil.

Jika $a=c>0$, kesamaan berarti titik segaris dengan kedua fokus dan berada pada salah satu sisi luar ruas antara fokus, termasuk titik fokus sendiri. Lokus menjadi dua sinar yang mengarah keluar dari $(-c,0)$ dan $(c,0)$.

Jika $a=0$ dengan $c>0$, kedua jarak sama. Lokus adalah sumbu tegak lurus ruas fokus, yakni garis $x=0$.

Jika $c=0$, kedua fokus sama, sehingga selisih jarak selalu nol. Untuk nilai selisih nol, lokus seluruh bidang; untuk nilai selisih positif, lokus kosong.

Kita memilih $0<a<c$ untuk menghasilkan dua cabang konik yang tidak degenerat.

### 4.2 Menurunkan persamaan untuk kedua cabang

Ambil cabang kanan terlebih dahulu, yaitu kondisi $d_L-d_R=2a$.

Seperti dalam elips:

```math
d_L^2-d_R^2=4cx.
```

Faktorkan dan gunakan selisih jarak:

```math
2a(d_L+d_R)=4cx.
```

Karena jumlah jarak positif, $x>0$. Maka:

```math
d_L=\frac{cx}{a}+a,\qquad
d_R=\frac{cx}{a}-a.
```

Kuadratkan persamaan kedua dan gunakan rumus jarak:

```math
(x-c)^2+y^2=\left(\frac{cx}{a}-a\right)^2.
```

Kembangkan kedua ruas:

```math
x^2-2cx+c^2+y^2
=\frac{c^2x^2}{a^2}-2cx+a^2.
```

Setelah membatalkan suku linear, susun:

```math
\left(\frac{c^2}{a^2}-1\right)x^2-y^2=c^2-a^2.
```

Definisikan $b=\sqrt{c^2-a^2}>0$. Maka:

```math
\boxed{\frac{x^2}{a^2}-\frac{y^2}{b^2}=1,\qquad b^2=c^2-a^2.}
```

Pada cabang kiri, kondisi $d_R-d_L=2a$ dapat diperoleh dengan pencerminan terhadap sumbu vertikal: ganti $x$ dengan $-x$. Persamaan kuadrat yang diperoleh tetap sama. Karena definisi menggunakan selisih mutlak, kedua cabang termasuk dalam lokus.

### 4.3 Arah balik dan tanda jarak

Ambil pasangan $(x,y)$ yang memenuhi persamaan hiperbola. Karena $y^2/b^2\ge0$, diperoleh $x^2/a^2\ge1$, sehingga $|x|\ge a$.

Untuk $x\ge a$, kalkulasi balik dari persamaan menunjukkan:

```math
\begin{aligned}
(x+c)^2+y^2&=(cx/a+a)^2,\\
(x-c)^2+y^2&=(cx/a-a)^2.
\end{aligned}
```

Kedua ekspresi sebelum dikuadratkan positif. Ekspresi pertama jelas positif; ekspresi kedua memenuhi $cx/a-a\ge c-a>0$.

Maka akar kuadrat memberi $d_L=cx/a+a$ dan $d_R=cx/a-a$. Selisihnya $2a$.

Untuk $x\le-a$, cerminkan titik tersebut terhadap sumbu vertikal. Pencerminan menukar kedua fokus, sehingga selisih jarak berganti tanda sementara nilai mutlak tetap $2a$.

Dengan demikian seluruh titik pada persamaan memenuhi kondisi lokus tanpa tambahan titik dari penguadratan.

### 4.4 Sumbu, fokus, dan eksentrisitas

Hiperbola standar mendatar mempunyai dua puncak $(-a,0)$ dan $(a,0)$. Tidak ada titik dengan $|x|<a$, khususnya tidak ada intersep dengan sumbu vertikal.

Fokus berada di $(-c,0)$ dan $(c,0)$, dengan:

```math
c=\sqrt{a^2+b^2}.
```

Parameter $b>0$ dapat dipakai untuk membentuk persegi panjang pembantu dengan sudut $(\pm a,\pm b)$. Ia bukan panjang dari pusat ke intersep vertikal hiperbola; memang intersep tersebut tidak ada.

Berbeda dengan elips, eksentrisitas hiperbola adalah:

```math
e=\frac ca>1.
```

Untuk fokus kanan, direktriks dapat dipilih $x=a^2/c$. Pada cabang kanan $x\ge a>a^2/c$; jarak ke garis adalah $x-a^2/c$, dan jarak ke fokus kanan adalah $cx/a-a$. Maka $d_R=e(x-a^2/c)$.

Pada cabang kiri, jarak ke fokus kanan adalah $c(-x)/a+a$, sedangkan jarak ke garis adalah $a^2/c-x$. Persamaan rasio yang sama berlaku. Jadi kedua cabang memenuhi $d_R=e\,d(P,\ell)$ pada titik fokus dan direktriks yang dipilih.

### 4.5 Menurunkan asimtot dengan batas galat

Persamaan hiperbola mendatar dapat diselesaikan terhadap $y$:

```math
y=\pm\frac ba\sqrt{x^2-a^2},\qquad |x|\ge a.
```

Kita menduga garis $y=(b/a)x$ dan $y=-(b/a)x$ merupakan asimtotnya. Kata *asimtot* menelusuri Yunani *asymptōtos*, gagasan tidak bertemu. Namun definisi modern melalui perilaku pendekatan tidak melarang suatu grafik memotong asimtot pada titik berhingga.

Mari buktikan pendekatannya. Untuk $|x|\ge a$, bandingkan besar ordinat hiperbola dengan besar ordinat garis:

```math
\begin{aligned}
\frac ba|x|-\frac ba\sqrt{x^2-a^2}
&=\frac ba\,
\frac{x^2-(x^2-a^2)}
{|x|+\sqrt{x^2-a^2}}\\
&=\frac{ab}{|x|+\sqrt{x^2-a^2}}\\
&\le\frac{ab}{|x|}.
\end{aligned}
```

Kita merasionalisasi selisih dua akar dan menggunakan penyebut positif karena $|x|\ge a>0$.

Untuk setiap toleransi $\varepsilon>0$, cukup ambil $|x|>\max\{a,ab/\varepsilon\}$ agar selisih ordinat kurang dari $\varepsilon$.

Ketika $x$ besar positif, setengah atas cabang kanan mendekati garis $y=(b/a)x$, dan setengah bawah mendekati $y=-(b/a)x$. Ketika $x$ besar negatif, garis yang cocok bertukar untuk masing-masing tanda ordinat. Maka kedua garis merupakan asimtot dengan pasangan cabang yang sesuai.

Pada hiperbola standar ini, tidak ada perpotongan dengan garis asimtot: memasukkan $y=\pm(b/a)x$ ke persamaan hiperbola memberikan nol sama dengan satu. Itu hasil khusus dari persamaan, bukan aturan universal tentang asimtot.

Contoh: $x^2/9-y^2/16=1$. Parameter $a=3,b=4,c=5$; fokus $(\pm5,0)$ dan puncak $(\pm3,0)$. Asimtot $y=\pm(4/3)x$. Batas selisih besar ordinat adalah $12/|x|$, sehingga $|x|>120$ cukup menjamin selisih kurang dari $0.1$.

### 4.6 Orientasi lain dan transformasi

Untuk hiperbola dengan sumbu utama vertikal, gunakan:

```math
\frac{y^2}{a^2}-\frac{x^2}{b^2}=1.
```

Puncak $(0,\pm a)$, fokus $(0,\pm c)$, dan asimtot $y=\pm(a/b)x$. Perhatikan bahwa gradien berbeda dari bentuk mendatar karena peran $x,y$ dipertukarkan.

Jika pusat bukan asal, gunakan koordinat $X=x-h$, $Y=y-k$. Sebagai contoh:

```math
\frac{(x-2)^2}{4}-\frac{(y+1)^2}{9}=1.
```

Pusat $(2,-1)$, puncak $(0,-1)$ dan $(4,-1)$, fokus $(2\pm\sqrt{13},-1)$, serta asimtot $y+1=\pm(3/2)(x-2)$.

Syarat fokus dan selisih jaraknya tetap sama karena translasi dan rotasi adalah isometri.

### 4.7 Mengapa grafik xy=K juga hiperbola?

Kurva $xy=K$ dengan konstanta $K\ne0$ mempunyai bentuk $y=K/x$ pada domain $x\ne0$. Sekilas bentuk persamaannya berbeda dari hiperbola standar.

Gunakan perubahan koordinat rotasi:

```math
U=\frac{x+y}{\sqrt2},\qquad
V=\frac{-x+y}{\sqrt2}.
```

Ini setara menerapkan matriks rotasi $-\pi/4$ terhadap vektor koordinat titik. Perubahan koordinat inversnya adalah:

```math
x=\frac{U-V}{\sqrt2},\qquad
y=\frac{U+V}{\sqrt2}.
```

Substitusi ke $xy=K$:

```math
\frac{(U-V)(U+V)}2=K
\quad\Longleftrightarrow\quad
U^2-V^2=2K.
```

Jika $K>0$, kita dapat membagi dengan $2K$ dan memperoleh hiperbola mendatar dalam koordinat $U,V$, dengan $a=b=\sqrt{2K}$.

Jika $K<0$, kalikan dengan negatif satu dan tulis $V^2-U^2=2|K|$. Hiperbolanya vertikal dalam koordinat baru, dengan $a=b=\sqrt{2|K|}$.

Jadi kurva $xy=K$ adalah hiperbola dengan semisumbu pembantu yang sama (hiperbola siku-siku), hanya terorientasi berbeda. Panjang dan sudut tetap karena transformasi merupakan rotasi.

Membaca langsung pada koordinat awal, asimtotnya adalah sumbu $x$ dan sumbu $y$, karena $y=K/x$ mendekati nol ketika $|x|$ membesar dan besar mutlaknya membesar tanpa batas ketika $x$ mendekati nol melalui masukan bukan nol.

Jika $K=0$, persamaan $xy=0$ berarti $x=0$ atau $y=0$. Lokusnya gabungan dua sumbu. Ia bukan grafik $y=0/x$ pada domain $x\ne0$; pembagian dengan $x$ akan membuang seluruh sumbu vertikal. Kasus ini merupakan konik degenerat yang akan muncul kembali pada klasifikasi umum.

## 5. Latihan bertahap

Pada soal lokus, jelaskan kedua arah bila diminta. Dalam soal fokus, bedakan panjang yang harus positif dan parameter bertanda. Jangan mengganti bentuk selisih mutlak hiperbola dengan selisih biasa tanpa memeriksa cabang.

### A — lokus dan lingkaran

1. Tentukan lokus titik yang berjarak tiga dari sumbu vertikal.
2. Buktikan lokus titik yang sama jauhnya dari $(-2,0)$ dan $(6,0)$.
3. Tuliskan persamaan lingkaran berpusat $(4,-1)$ dan berjari-jari tiga.
4. Tentukan pusat dan jari-jari lingkaran $x^2+y^2+8x-6y+16=0$.
5. Klasifikasikan lokus $x^2+y^2-4x+2y+5=0$.
6. Klasifikasikan lokus $2x^2+2y^2+4x-8y+14=0$.
7. Nyatakan dua cabang fungsi dari lingkaran $(x-2)^2+(y+1)^2=9$ beserta domain masing-masing.
8. Tentukan lingkaran melalui $(0,0),(4,0),(0,6)$.
9. Apakah lingkaran dapat melalui tiga titik berbeda $(1,1),(2,3),(3,5)$? Berikan alasan.
10. Jelaskan berapa banyak lingkaran berjari-jari positif dapat melewati dua titik berbeda.

### B — parabola

11. Tentukan jarak titik $(3,-1)$ ke garis $3x-4y+2=0$.
12. Tentukan persamaan parabola dengan fokus $(0,2)$ dan direktriks $y=-2$.
13. Tentukan fokus, direktriks, dan arah bukaan dari $x^2=-12y$.
14. Untuk $(x+2)^2=8(y-1)$, tentukan puncak, fokus, dan direktriks.
15. Untuk $(y-4)^2=-16(x+1)$, tentukan puncak, fokus, direktriks, dan arah bukaan.
16. Ubahlah $y=3(x-2)^2+5$ ke bentuk fokus–direktriks dan tentukan kedua komponennya.
17. Buktikan titik $(4,2)$ terletak pada parabola berfokus $(0,2)$ dengan direktriks $y=-2$, menggunakan dua jarak.
18. Tentukan apakah titik $(-2,-1)$ terletak pada parabola $(x+1)^2=4(y+2)$.
19. Dalam koordinat lokal dengan fokus $(p,0)$ dan direktriks $u=-p$, buktikan arah balik dari $v^2=4pu$ ke kondisi jarak.
20. Untuk fokus $(3,3)$ dan direktriks $x+y=0$, temukan puncak, $p$, dan persamaan parabola dalam $x,y$.
21. Tentukan lokus titik yang berjarak sama dari fokus $(2,0)$ dan direktriks $y=0$. Mengapa bukan parabola biasa?

### C — elips

22. Jika fokus $(-4,0),(4,0)$ dan jumlah jarak sepuluh, tentukan persamaan elips.
23. Untuk elips $x^2/36+y^2/20=1$, tentukan fokus, puncak sumbu utama, dan eksentrisitas.
24. Untuk elips $x^2/9+y^2/25=1$, tentukan arah sumbu utama, fokus, dan eksentrisitas.
25. Jika kedua fokus $(-3,0),(3,0)$, tentukan lokus untuk jumlah jarak empat, enam dan delapan secara terpisah.
26. Untuk fokus berhimpit di $(1,2)$ dan jumlah jarak delapan, temukan persamaan lokus.
27. Tentukan dua cabang alami elips $(x+1)^2/16+(y-2)^2/9=1$ dan domain masing-masing.
28. Jika elips memiliki semisumbu utama mendatar tujuh, dan eksentrisitas $3/7$, tentukan $c,b$ dan persamaannya di asal.
29. Buktikan bahwa untuk setiap titik pada elips standar nondegenerat, $a\pm cx/a$ keduanya positif. Mengapa ini penting bagi pembuktian dua arah?
30. Untuk elips $x^2/16+y^2/7=1$, tentukan garis direktriks yang terkait dengan fokus kanan.
31. Periksa titik $(0,3)$ pada elips $x^2/25+y^2/9=1$ dengan menghitung dua jarak fokus, bukan sekadar substitusi.
32. Jelaskan mengapa lokus elips lengkap gagal menjadi grafik tunggal $y=f(x)$ setelah rotasi.

### D — hiperbola

33. Jika fokus $(-5,0),(5,0)$ dan selisih mutlak jarak enam, tentukan persamaan hiperbola.
34. Untuk hiperbola $x^2/16-y^2/9=1$, tentukan puncak, fokus, dan eksentrisitas.
35. Untuk hiperbola $y^2/9-x^2/16=1$, tentukan puncak, fokus, dan asimtot.
36. Dengan fokus $(-2,0),(2,0)$, klasifikasikan lokus jika selisih mutlak jaraknya nol, empat, atau enam.
37. Tentukan lokus selisih mutlak jarak nol jika kedua fokus berada di titik $(1,4)$ yang sama.
38. Pada hiperbola $x^2/9-y^2/16=1$, periksa titik $(3,0)$ dan $(-3,0)$ menggunakan jarak ke kedua fokus.
39. Buktikan bahwa untuk cabang kanan hiperbola dengan $0<a<c$, nilai $cx/a-a$ positif jika $x\ge a$.
40. Tentukan asimtot dan ambang $|x|$ yang cukup agar selisih ordinat terhadap garis yang cocok kurang dari $0.02$ bagi hiperbola $x^2/25-y^2/4=1$.
41. Tentukan pusat, puncak, fokus, dan asimtot dari $(x+3)^2/9-(y-2)^2/4=1$.
42. Untuk hiperbola $x^2/4-y^2/5=1$, tentukan direktriks yang terkait dengan fokus kanan.
43. Transformasikan $xy=8$ ke persamaan standar dalam koordinat $U=(x+y)/\sqrt2$, $V=(-x+y)/\sqrt2$. Tentukan semisumbu pembantu dan asimtot pada koordinat awal.
44. Lakukan hal yang sama untuk $xy=-3$, dan sebutkan arah sumbu pada koordinat baru.
45. Jelaskan mengapa $xy=0$ tidak boleh dianggap sama sebagai lokus dengan rumus $y=0/x$.

## 6. Pembahasan latihan

### A

1. Jarak dari sumbu vertikal adalah $|x|$. Jadi lokus $x=3$ atau $x=-3$.
2. Kesamaan kuadrat jarak memberi $(x+2)^2+y^2=(x-6)^2+y^2$. Batalan dan penyederhanaan memberi $16x=32$, sehingga $x=2$. Karena kedua jarak tidak negatif dan semua langkah setara, setiap titik pada garis itu juga memenuhi kondisi awal.
3. $(x-4)^2+(y+1)^2=9$.
4. Lengkapi kuadrat: $(x+4)^2+(y-3)^2=9$. Pusat $(-4,3)$, jari-jari tiga.
5. $(x-2)^2+(y+1)^2=0$. Lokus hanya satu titik $(2,-1)$.
6. Bagi dengan dua, lalu lengkapi kuadrat: $x^2+y^2+2x-4y+7=0$ menjadi $(x+1)^2+(y-2)^2=-2$. Lokus kosong.
7. $y=-1+\sqrt{9-(x-2)^2}$ dan $y=-1-\sqrt{9-(x-2)^2}$, masing-masing dengan domain $-1\le x\le5$.
8. Garis sumbu tegak lurus ruas mendatar adalah $x=2$. Untuk ruas vertikal, $y=3$. Pusat $(2,3)$ dan jari-jari kuadrat 13. Persamaannya $(x-2)^2+(y-3)^2=13$.
9. Ketiga titik berbeda berada pada garis $y=2x-1$. Lingkaran dengan jari-jari positif tidak dapat bertemu sebuah garis pada lebih dari dua titik berbeda. Jadi tidak ada lingkaran demikian.
10. Tak hingga banyak. Setiap titik pada garis sumbu tegak lurus ruas antara dua titik dapat menjadi pusat. Jari-jari adalah jarak pusat terhadap salah satu titik dan selalu positif.

### B

11. Jarak $|3(3)-4(-1)+2|/\sqrt{9+16}=15/5=3$.
12. $p=2$, sehingga $x^2=8y$.
13. $4p=-12$, jadi $p=-3$. Fokus $(0,-3)$, direktriks $y=3$, terbuka ke bawah.
14. Puncak $(-2,1)$, $p=2$, fokus $(-2,3)$, direktriks $y=-1$.
15. Puncak $(-1,4)$, $p=-4$, fokus $(-5,4)$, direktriks $x=3$, terbuka ke kiri.
16. $(x-2)^2=(y-5)/3$, sehingga $4p=1/3$ dan $p=1/12$. Fokus $(2,61/12)$, direktriks $y=59/12$.
17. Jarak ke fokus $(0,2)$ adalah empat. Jarak ke garis $y=-2$ juga $|2+2|=4$. Kedua jarak sama.
18. Substitusi memberi ruas kiri $(-2+1)^2=1$, ruas kanan $4(-1+2)=4$. Tidak berada pada parabola.
19. Dari $v^2=4pu$, kita memperoleh $(u-p)^2+v^2=(u+p)^2$. Ambil akar utama: jarak fokus $\sqrt{(u-p)^2+v^2}=|u+p|$, sama dengan jarak ke garis $u=-p$.
20. Kaki tegak lurus $(0,0)$, puncak $(3/2,3/2)$ dan $p=3\sqrt2/2$. Koordinat lokal $u=(x+y-3)/\sqrt2$, $v=(x-y)/\sqrt2$. Persamaan $v^2=4pu$ menjadi $(x-y)^2=12(x+y-3)$.
21. Kesamaan jarak $\sqrt{(x-2)^2+y^2}=|y|$ memberi $(x-2)^2=0$. Lokus $x=2$. Fokus berada pada direktriks, sehingga kondisi degenerat, bukan parabola dengan fokus di luar direktriks.

### C

22. Jumlah jarak sepuluh berarti $a=5$. Dengan $c=4$, $b^2=25-16=9$. Persamaan $x^2/25+y^2/9=1$.
23. $a=6,b^2=20,c=\sqrt{36-20}=4$. Fokus $(\pm4,0)$, puncak utama $(\pm6,0)$, eksentrisitas $2/3$.
24. Penyebut lebih besar adalah 25 pada komponen $y$, sehingga sumbu utama vertikal. $a=5,b=3,c=4$, fokus $(0,\pm4)$, eksentrisitas $4/5$.
25. Jarak antar fokus enam. Jumlah empat lebih kecil, sehingga lokus kosong. Jumlah enam memberi ruas sumbu mendatar antara $(-3,0)$ dan $(3,0)$. Jumlah delapan memberi $a=4,c=3,b^2=7$; elips $x^2/16+y^2/7=1$.
26. Kedua fokus berhimpit, sehingga dua kali jarak ke pusat sama dengan delapan. Jari-jari empat; lokus $(x-1)^2+(y-2)^2=16$.
27. $y=2\pm3\sqrt{1-(x+1)^2/16}$, dengan $-5\le x\le3$.
28. $c=ae=7(3/7)=3$, lalu $b=\sqrt{49-9}=2\sqrt{10}$. Persamaan $x^2/49+y^2/40=1$.
29. Persamaan elips memberi $|x|\le a$. Jadi $a\pm cx/a\ge a-c|x|/a\ge a-c>0$. Ketika mengambil akar kuadrat dari kuadrat kedua ekspresi, kita dapat mempertahankan tanda positif dan kembali memperoleh jarak yang benar.
30. $a=4,b^2=7,c=\sqrt{16-7}=3$. Direktriks kanan $x=a^2/c=16/3$.
31. Fokusnya $(-4,0),(4,0)$. Jarak titik $(0,3)$ ke setiap fokus $\sqrt{4^2+3^2}=5$. Jumlah sepuluh, sama dengan $2a$, sehingga titik berada pada elips.
32. Setelah rotasi, pusat tetap berada di bagian dalam elips. Setiap garis melalui pusat memotong batas elips pada dua titik berlawanan yang berbeda. Garis vertikal melalui pusat karenanya memiliki dua titik lokus pada absis sama. Uji garis vertikal gagal.

### D

33. $c=5$, selisih enam berarti $a=3$. Maka $b^2=25-9=16$. Persamaan $x^2/9-y^2/16=1$.
34. $a=4,b=3,c=5$. Puncak $(\pm4,0)$, fokus $(\pm5,0)$, eksentrisitas $5/4$.
35. Sumbu utama vertikal, $a=3,b=4,c=5$. Puncak $(0,\pm3)$, fokus $(0,\pm5)$, asimtot $y=\pm(3/4)x$.
36. Jarak kedua fokus empat. Selisih nol memberi garis sumbu tegak lurus $x=0$. Selisih empat memberi dua sinar luar pada sumbu mendatar, yakni $x\le-2,y=0$ dan $x\ge2,y=0$. Selisih enam mustahil karena ketaksamaan segitiga terbalik.
37. Kedua jarak sama pada setiap titik bidang karena fokus berhimpit. Lokus seluruh bidang real.
38. Fokus $(\pm5,0)$. Pada $(3,0)$, jarak ke kiri delapan dan ke kanan dua; selisih mutlak enam. Pada $(-3,0)$, kedua jarak ditukar. Maka kedua titik memenuhi $2a=6$.
39. Karena $x\ge a>0$, $cx/a\ge c$. Jadi $cx/a-a\ge c-a>0$. Ini memastikan bahwa ketika mengambil akar kuadrat dari $(cx/a-a)^2$, hasilnya memang $cx/a-a$.
40. $a=5,b=2$, asimtot $y=\pm(2/5)x$. Batas selisih besar ordinat $ab/|x|=10/|x|$. Maka $|x|>500$ cukup agar kurang dari $0.02$.
41. Pusat $(-3,2)$; $a=3,b=2,c=\sqrt{13}$. Puncak $(-6,2),(0,2)$; fokus $(-3\pm\sqrt{13},2)$; asimtot $y-2=\pm(2/3)(x+3)$.
42. $a=2,b^2=5,c=3$. Direktriks untuk fokus kanan adalah $x=4/3$.
43. $xy=(U^2-V^2)/2$, maka $U^2-V^2=16$. Bentuk standar $U^2/16-V^2/16=1$, sehingga $a=b=4$. Dalam koordinat awal, asimtot $x=0$ dan $y=0$.
44. $U^2-V^2=-6$, sehingga $V^2/6-U^2/6=1$. Sumbu utama mengarah sepanjang koordinat $V$ dan $a=b=\sqrt6$. Dalam koordinat awal, kedua sumbu menjadi asimtot.
45. Pada setiap titik sumbu vertikal, $x=0$ dan produk $xy=0$ untuk sembarang $y$. Membagi dengan $x$ hanya diperbolehkan pada domain $x\ne0$, sehingga rumus $y=0/x$ membuang seluruh sumbu vertikal dan titik asal. Kedua himpunan titik berbeda.

## 7. Evaluasi mandiri PC 9.1 A

1. Klasifikasikan lokus $x^2+y^2-10x+4y+13=0$. Tentukan pusat, jari-jari, dan intersep vertikal jika ada.
2. Tentukan persamaan lingkaran melalui tiga titik $(2,1),(6,1),(2,7)$. Jelaskan mengapa pusat unik.
3. Buktikan melalui persamaan jarak bahwa parabola berfokus $(p,0)$ dengan direktriks $x=-p$, $p\ne0$, mempunyai persamaan $y^2=4px$, dan buktikan arah baliknya.
4. Tentukan puncak, fokus, direktriks dan arah bukaan parabola $(y+2)^2=20(x-3)$.
5. Untuk fokus elips $(-6,0),(6,0)$ dengan jumlah jarak 20, turunkan persamaan dan hitung eksentrisitas.
6. Buktikan arah balik dari persamaan elips standar kepada jumlah jarak $2a$, dengan menjelaskan mengapa tidak ada masalah tanda setelah mengambil akar.
7. Klasifikasikan lokus elips dengan dua fokus berjarak enam ketika jumlah jaraknya lima, enam, dan sepuluh.
8. Untuk hiperbola $x^2/36-y^2/64=1$, tentukan fokus, puncak, eksentrisitas, asimtot, serta ambang $|x|$ yang cukup agar selisih ordinat terhadap garis yang sesuai kurang dari $0.1$.
9. Buktikan bahwa titik yang memenuhi hiperbola standar dengan $x\ge a$ mempunyai selisih jarak fokus $2a$, dengan memeriksa tanda sebelum mengambil akar.
10. Ubah kurva $xy=18$ ke koordinat hasil rotasi $-\pi/4$. Tentukan bentuk standar, lokasi puncak dalam koordinat baru dan koordinat awal. Jelaskan perbedaan kasus $xy=0$.

## 8. Kunci evaluasi dan gerbang penguasaan

1. Lengkapi kuadrat: $(x-5)^2+(y+2)^2=16$. Ini lingkaran dengan pusat $(5,-2)$ dan jari-jari empat. Untuk intersep vertikal, $x=0$ menuntut $25+(y+2)^2=16$, mustahil. Tidak ada intersep vertikal.
2. Sumbu tegak lurus dua ruas awal memberi $h=4$ dan $k=4$. Jari-jari kuadrat terhadap $(2,1)$ adalah $4+9=13$. Lingkaran $(x-4)^2+(y-4)^2=13$. Kedua sumbu tegak lurus bertemu di satu titik karena ketiga titik tidak segaris; tidak ada kandidat pusat lain.
3. Jarak fokus $\sqrt{(x-p)^2+y^2}$, jarak direktriks $|x+p|$. Keduanya tidak negatif, jadi kesamaan jarak setara dengan $(x-p)^2+y^2=(x+p)^2$. Sederhanakan menjadi $y^2=4px$. Untuk arah balik, masukkan $4px$ menggantikan $y^2$; didapat $(x-p)^2+y^2=(x+p)^2$. Ambil akar utama kedua ruas, kembali ke kesamaan jarak.
4. Puncak $(3,-2)$, $p=5$, fokus $(8,-2)$, direktriks $x=-2$, terbuka ke kanan.
5. $a=10,c=6,b^2=100-36=64$. Dari jumlah jarak, selisih kuadrat jarak menghasilkan $d_L-d_R=2cx/a$. Maka $d_R=a-cx/a$. Kuadratkan, sederhanakan dan bagi dengan $b^2>0$ untuk memperoleh $x^2/100+y^2/64=1$. Eksentrisitas $6/10=3/5$.
6. Dari $x^2/a^2+y^2/b^2=1$ dan $b^2=a^2-c^2>0$, kita memperoleh $|x|\le a$. Hitungan balik memberi kuadrat jarak $(a\pm cx/a)^2$. Karena $a\pm cx/a\ge a-c>0$, akar utama memiliki tanda positif yang benar. Maka jumlah dua jarak $(a+cx/a)+(a-cx/a)=2a$.
7. Jumlah lima lebih kecil daripada jarak kedua fokus, jadi lokus kosong. Jumlah enam sama dengan jarak fokus dan lokusnya ruas tertutup di antara fokus. Jumlah sepuluh memberi elips nondegenerat dengan $a=5,c=3,b=4$ dalam koordinat yang pusatnya titik tengah dan sumbu utama melalui kedua fokus.
8. $a=6,b=8,c=10$. Fokus $(\pm10,0)$, puncak $(\pm6,0)$, eksentrisitas $5/3$, asimtot $y=\pm(4/3)x$. Selisih besar ordinat dibatasi $48/|x|$, sehingga $|x|>480$ cukup agar kurang dari $0.1$.
9. Dari persamaan hiperbola, $c^2=a^2+b^2$ dan hitungan balik memberi $d_L^2=(cx/a+a)^2$, $d_R^2=(cx/a-a)^2$. Karena $x\ge a$ dan $c>a$, ekspresi kedua minimal $c-a>0$, sedangkan pertama jelas positif. Maka $d_L=cx/a+a$, $d_R=cx/a-a$, sehingga $d_L-d_R=2a$.
10. Dengan $U=(x+y)/\sqrt2$, $V=(-x+y)/\sqrt2$, produk $xy=(U^2-V^2)/2$. Maka $U^2-V^2=36$, atau $U^2/36-V^2/36=1$. Puncaknya $(U,V)=(6,0)$ dan $(-6,0)$. Transformasi invers memberi pasangan koordinat awal $(3\sqrt2,3\sqrt2)$ serta $(-3\sqrt2,-3\sqrt2)$. Jika $xy=0$, lokus gabungan dua garis sumbu, bukan hiperbola dengan dua puncak dan fokus yang berbeda.

Gerbang penguasaan:

- Dapat menerjemahkan kondisi lokus ke persamaan dan membuktikan arah balik.
- Dapat membedakan lingkaran positif, titik, dan lokus kosong; menjelaskan keunikan lingkaran tiga titik tidak segaris.
- Dapat memakai jarak titik ke garis dan parameter fokus/direktriks pada orientasi yang tepat.
- Dapat menurunkan persamaan elips serta hiperbola, termasuk pemeriksaan tanda akar dan kasus degenerat.
- Dapat membedakan parameter $a,b,c$, eksentrisitas, sumbu utama, dan lokasi fokus.
- Dapat memperoleh asimtot dengan batas selisih aljabar dan menggunakan rotasi untuk mengubah bentuk $xy=K$.

## 9. Atribusi dan batas cakupan

- **R4:** Michael Spivak, *Calculus*, edisi keempat, Publish or Perish, 2008. Bab 4 hlm. cetak 65–74 (PDF 84–93) dibaca langsung, khususnya definisi lingkaran, elips dan hiperbola pada hlm. 65–68, soal fokus/direktriks dan jarak titik ke garis hlm. 73–74, serta soal rotasi kurva $xy=c$ hlm. 74. Bukti dua arah dan penanganan kasus degenerat diperdalam secara orisinal.
- **R7:** Richard Courant dan Herbert Robbins, revisi Ian Stewart, *What Is Mathematics?*, edisi kedua, Oxford University Press, 1996. Bab II §3 hlm. 72–77, Bab IV §8 hlm. 198–201, dan Appendix hlm. 526–532 telah dibaca melalui OCR dan audit visual (masing-masing PDF 97–102, 223–226, 551–557). Materi metrik fokus, klasifikasi bentuk standar, persamaan garis, lingkaran tiga titik dan hubungan kurva dengan koordinat menjadi landasan. Pembahasan tidak mengklaim seluruh Bab IV §8 selesai: konik projektif dan teorema dual jauh melampaui lingkup bab ini.
- Geometri jarak, Teorema Pythagoras, garis sumbu tegak lurus, status kesamaan pada ketaksamaan segitiga, dan rotasi dari Basic Math serta PC08 dipakai sebagai prasyarat. Tidak ada locator Basic Math baru yang diklaim.

Latihan, contoh koordinat, penurunan persamaan, dan pembahasan disusun orisinal. Istilah lokus, fokus, direktriks, eksentrisitas dan asimtot diperjelas menurut fungsi matematisnya; riwayat leksikal bukan pengganti pembuktian.

Klasifikasi persamaan konik kuadrat umum, irisan permukaan kerucut dengan bidang, bola Dandelin, koordinat polar bertanda dan persamaan polar konik akan dibahas pada PC09.05 dan seterusnya.
