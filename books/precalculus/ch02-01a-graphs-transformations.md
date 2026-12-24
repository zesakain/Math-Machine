# Bab PC 2.1 A — Dari himpunan ke grafik, lalu mengubah grafik

> **Pertanyaan utama:** mengapa suatu fungsi yang rumusnya tampak berubah sedikit kadang memiliki grafik yang berubah jauh?

Dalam PC 1 kita mendefinisikan fungsi sebagai pemetaan dengan domain, hasil, dan sifat keberadaan serta keunikan. Grafik merupakan cara melihat pemetaan itu sebagai himpunan titik.

Pada Basic Math kita pernah menggambar banyak garis dan parabola. Sekarang kita memperkuat hubungan antara ketaksamaan, himpunan, koordinat, dan transformasi. Kita akan belajar membuktikan perpindahan grafik tanpa menggambar ratusan titik.

## 1. Garis bilangan dan selang

Garis bilangan adalah model geometris dari bilangan real. Pemilihan titik nol dan arah positif memungkinkan kita menafsirkan urutan bilangan melalui posisi.

Namun ilustrasi tidak sama dengan bukti. Ketika sebuah pernyataan berbicara tentang semua bilangan real, kita membuktikannya dengan sifat bilangan dan definisi, meskipun gambar membantu menemukan ide.

Kata *interval* berasal dari Latin *intervallum*, ruang antara dua hal. Dalam konteks real, selang menyatakan himpunan semua angka di antara dua batas, dengan atau tanpa menyertakan titik ujung.

Untuk $a<b$,

```math
(a,b)=\{x:a<x<b\},
```

sedangkan

```math
[a,b]=\{x:a\le x\le b\}.
```

Kita juga memiliki $[a,b)$ dan $(a,b]$ dengan tepat satu ujung disertakan.

Jika $a=b$, selang $[a,a]$ hanya berisi satu titik $\{a\}$; $(a,a)$, $[a,a)$ maupun $(a,a]$ kosong. Jika $a>b$, notasi berdasarkan ketaksamaan tersebut menghasilkan himpunan kosong.

Selang tidak terbatas seperti $[a,\infty)$ berarti $\{x:x\ge a\}$. Lambang $\infty$ bukan anggota bilangan real. Kurung biasa di batas tak hingga bukan pilihan gaya: tidak ada titik real bernama tak hingga yang dapat disertakan.

Sumber bahasa: [interval](https://www.etymonline.com/word/interval). Acuan matematika: R4 Ch4 hlm. 56–57.

### 1.1 Jarak dan selang simetris

Bila $x$ dan $a$ bilangan real, jaraknya adalah $\lvert x-a\rvert$. Seluruh bilangan yang berjarak kurang dari $d$ dari $a$ diberikan oleh

```math
|x-a|<d.
```

Jika $d>0$, definisi nilai mutlak mengizinkan kita menulis

```math
-d<x-a<d.
```

Tambah $a$ pada seluruh pertidaksamaan.

```math
a-d<x<a+d.
```

Jadi himpunan solusinya $(a-d,a+d)$.

Sebagai contoh, $\lvert x-4\rvert\le2$ memiliki solusi $[2,6]$. Jika tanda diganti menjadi $>$, solusi menjadi $(-\infty,2)\cup(6,\infty)$.

**Kasus batas:** $\lvert x-a\rvert\le0$ berarti $x=a$. Sementara $\lvert x-a\rvert<0$ maupun $\lvert x-a\rvert\le-1$ tidak memiliki solusi. Jangan menggunakan rumus selang untuk radius negatif tanpa memeriksa maknanya.

### 1.2 Ketaksamaan yang menghasilkan lebih dari satu selang

Tentukan solusi

```math
|x^2-9|<7.
```

Dari definisi nilai mutlak,

```math
-7<x^2-9<7.
```

Tambahkan 9 ke semua bagian.

```math
2<x^2<16.
```

Karena $x^2$ bergantung pada besar nilai mutlaknya, kita memperoleh $\sqrt2<|x|<4$. Ini mencakup dua daerah.

```math
x\in(-4,-\sqrt2)\cup(\sqrt2,4).
```

Dua interval tersebut bukan satu selang; angka nol yang berada di antaranya tidak memenuhi syarat.

### 1.3 Ketaksamaan dengan parameter

Tentukan semua $x$ yang memenuhi

```math
\frac{1}{x^2+4}\le a
```

untuk setiap kemungkinan real $a$.

**Langkah 1. Temukan batas nilai ruas kiri.** Karena $x^2+4\ge4$ dan selalu positif, ruas kiri berada di $(0,1/4]$. Batas atas tercapai pada nol, tetapi keluaran tidak pernah nol.

Jika $a\le0$, tidak ada solusi. Jika $a\ge1/4$, seluruh real adalah solusi.

**Langkah 2. Tangani kasus tengah.** Andaikan $0<a<1/4$. Penyebut positif, sehingga

```math
1\le a(x^2+4).
```

Bagi kedua ruas dengan $a>0$.

```math
\frac1a\le x^2+4.
```

Maka $x^2\ge \frac1a-4$, dengan ruas kanan positif. Ambil akar nilai taknegatif dan uraikan nilai mutlak.

```math
|x|\ge\sqrt{\frac1a-4}.
```

Jika $r=\sqrt{1/a-4}$, maka solusi adalah $(-\infty,-r]\cup[r,\infty)$.

**Dasar epistemologis:** pemisahan kasus memastikan kita tidak membagi oleh nol maupun membalik ketaksamaan tanpa mengetahui tanda parameter. Contoh khusus saja tidak cukup untuk menjawab pertanyaan yang mencakup setiap nilai $a$.

### 1.4 Menggambarkan solusi di garis

Bila kita memecahkan

```math
(x+3)(x-2)(x-5)>0,
```

akar-akar $-3,2,5$ membagikan real menjadi empat daerah. Uji tanda per faktor pada masing-masing daerah. Karena faktor linear tidak mempunyai akar lain di daerah yang sama, tanda faktor tidak berubah di tengah daerah itu.

| Daerah | $x+3$ | $x-2$ | $x-5$ | Produk |
|---|---|---|---|---|
| $x<-3$ | − | − | − | − |
| $-3<x<2$ | + | − | − | + |
| $2<x<5$ | + | + | − | − |
| $5<x$ | + | + | + | + |

Solusinya adalah $(-3,2)\cup(5,\infty)$. Ketiga akar tidak disertakan karena ketaksamaan ketat.

Latihan menggambar selang merupakan jembatan dari algebra menuju grafik. Di sini kita sudah melihat bahwa bentuk visual mengingatkan kita pada syarat logis yang tidak boleh hilang.

![Selang dan solusi ketaksamaan](assets/pc02-01a-intervals.svg)

## 2. Bidang koordinat sebagai himpunan pasangan

Kita mendefinisikan bidang koordinat real sebagai $\mathbb R^2$, yaitu semua pasangan terurut $(x,y)$ dengan $x,y$ bilangan real.

Kita dapat membangun geometri koordinat dengan mendefinisikan jarak dua pasangan sebagai

```math
d((x_1,y_1),(x_2,y_2))=
\sqrt{(x_2-x_1)^2+(y_2-y_1)^2}.
```

Pada geometri sekolah, rumus itu dapat dimotivasi dengan teorema Pythagoras. Pada model koordinat ini, rumus jarak merupakan bagian dari definisi. Membuktikan identitas selanjutnya memerlukan sifat bilangan real dan definisi tersebut, bukan sekadar mengukur gambar.

Kata *coordinate* berkaitan dengan akar Latin *ordinare*, mengatur atau menyusun; lihat [asal istilah coordinate](https://www.etymonline.com/word/co-ordinate). “Koordinat” bukan objek fisik; sepasang koordinat merupakan alamat matematis dari titik dalam sistem yang dipilih.

### 2.1 Kurva versus daerah

Persamaan

```math
x^2+y^2=9
```

memilih titik-titik yang berjarak tepat 3 dari asal. Hasilnya keliling lingkaran, bukan seluruh cakram.

Ketaksamaan

```math
x^2+y^2<9
```

memilih titik di dalam lingkaran tanpa batas. Jika diganti $\le$, lingkaran batas disertakan.

Misalnya titik $(2,2)$ memenuhi $4+4=8<9$ sehingga berada di dalam. Titik $(3,0)$ berada tepat pada batas, sehingga tidak memenuhi ketaksamaan ketat.

### 2.2 Membaca hubungan antara dua koordinat

Pertimbangkan $y>x+2$. Garis $y=x+2$ merupakan batas. Pada setiap $x$, ketaksamaan memilih semua $y$ yang lebih besar daripada nilai batas; karena itu daerah di atas garis dipilih dan garis tidak disertakan.

Untuk $\lvert y-x\rvert\le3$, uraikan nilai mutlak:

```math
-3\le y-x\le3.
```

Maka $x-3\le y\le x+3$. Hasilnya pita yang dibatasi dua garis sejajar, termasuk kedua garis tepi.

Untuk $\lvert x\rvert+\lvert y\rvert=4$, kita bisa membaca empat potongan berdasarkan tanda $x$ dan $y$. Di kuadran pertama, persamaan menjadi $x+y=4$; daerah itu memilih ruas garis yang menghubungkan $(4,0)$ dan $(0,4)$. Tiga kuadran lain merupakan refleksi dari ruas tersebut.

Grafik yang diperoleh berbentuk persegi berotasi, berupa batas empat ruas, bukan satu fungsi $y=f(x)$ pada seluruh domain horizontalnya.

### 2.3 Persamaan dengan nilai mutlak dan bentuk yang dipindah

Hubungan $\lvert x\rvert-\lvert y\rvert=2$ berbeda dari $\lvert x\rvert+\lvert y\rvert=2$.

Pindahkan $\lvert y\rvert$ ke ruas kanan:

```math
|x|=|y|+2.
```

Maka $|x|\ge2$. Untuk masing-masing nilai $x$ demikian, pilihan $y$ adalah $\pm(|x|-2)$. Gambar terdiri dari empat sinar, bukan persegi tertutup. Untuk $x=0$, tidak ada titik; untuk $x=2$ hanya ada $y=0$.

Jika $\lvert x-3\rvert=\lvert y+1\rvert$, kedua ruas taknegatif. Menguadratkannya setara dengan $(x-3)^2=(y+1)^2$. Karena kuadrat real sama tepat bila nilai dasarnya sama atau berlawanan, maka $y=x-4$ atau $y=-x+2$. Hasilnya dua garis yang berpotongan.

Perhatikan contoh $x^2-4x+y^2+2y=4$. Lengkapi dua kuadrat:

```math
(x-2)^2+(y+1)^2=9.
```

Lokusnya lingkaran berjari-jari 3 dengan pusat $(2,-1)$. Jika ruas kanan setelah melengkapi kuadrat justru negatif, tidak ada titik real yang memenuhi. Jika nol, hanya ada titik pusat.

### 2.4 Persamaan yang memilih titik diskret atau keluarga garis

Persamaan $x^2+y^2=0$ mempunyai satu titik solusi, yaitu $(0,0)$, karena dua bilangan kuadrat taknegatif hanya berjumlah nol jika masing-masing nol.

Persamaan $xy=0$ memilih dua sumbu koordinat: $x=0$ atau $y=0$.

Sekarang pertimbangkan kondisi $x+y\in\mathbb Z$. Untuk setiap integer $k$, garis $x+y=k$ memenuhi. Hasilnya bukan satu garis melainkan keluarga garis sejajar yang berjarak teratur.

Jika syaratnya $1/(x+y)\in\mathbb Z$, kita terlebih dahulu membutuhkan $x+y\ne0$. Angka integer hasil tidak mungkin nol, sehingga untuk suatu $k\in\mathbb Z\setminus\{0\}$,

```math
x+y=\frac1k.
```

Keluarga garis tersebut semakin rapat mendekati $x+y=0$ ketika besar $k$ meningkat, tetapi garis batas nol sendiri tidak termasuk.

### 2.5 Daerah di antara dua fungsi

Tentukan daerah yang memenuhi

```math
x^2<y<x^4.
```

Untuk sebuah $x$ yang tetap, harus ada bilangan $y$ di antara kedua batas itu. Hal itu mungkin tepat ketika $x^2<x^4$.

Faktorkan selisih:

```math
x^4-x^2=x^2(x^2-1).
```

Karena $x^2\ge0$, produk positif hanya ketika $x^2>1$, yaitu $|x|>1$.

Dengan demikian daerah hanya ada di sebelah kiri $x=-1$ atau kanan $x=1$, serta berada di antara dua kurva tanpa menyertakan batasnya.

Kita tidak boleh hanya mengarsir gambar di tempat “terlihat ada ruang”; ketaksamaan algebra menjelaskan dengan pasti bagian yang boleh dipilih.

![Persamaan, daerah dan keluarga garis](assets/pc02-01a-regions.svg)

## 3. Definisi grafik suatu fungsi

Jika $f:D\to\mathbb R$, grafiknya adalah

```math
G_f=\{(x,f(x)):x\in D\}.
```

Kata *graph* berkaitan dengan bahasa Yunani *graphein*, menulis atau menggambar ([asal istilah graph](https://www.etymonline.com/word/graph)). Dalam matematika fungsi, grafik adalah himpunan titik yang menyimpan semua pasangan sah, bukan garis tinta pada kertas.

Setiap titik pada grafik memberi satu masukan dan hasilnya. Domain adalah proyeksi seluruh titik ke sumbu horizontal; citra adalah proyeksi seluruh titik ke sumbu vertikal.

Keterangan ini tidak berarti semua grafik adalah kurva halus. Grafik fungsi diskret yang didefinisikan hanya pada bilangan bulat terdiri dari titik-titik terpisah. Grafik indikator yang dibahas pada PC 1 juga memiliki bentuk yang berbeda dari parabola, bahkan tidak dapat digambar secara tepat dengan goresan tunggal.

### 3.1 Keberadaan dan keunikan dalam gambar

Uji garis vertikal mengatakan bahwa untuk setiap $x$, tidak boleh ada dua titik berbeda pada garis vertikal dengan koordinat horizontal $x$.

Jika himpunan titik lolos uji ini, ia merupakan grafik fungsi **dengan domain yang terdiri dari proyeksi horizontal titik-titik tersebut**. Bila domain $D$ telah ditentukan terpisah, kita perlu memastikan setiap anggota $D$ benar-benar mempunyai satu titik.

Misalnya himpunan $\{(0,1),(2,6)\}$ lolos uji vertikal dan menentukan fungsi pada domain $\{0,2\}$. Namun ia tidak mendefinisikan fungsi dengan domain $[0,2]$, karena banyak masukan yang tidak memiliki titik.

Uji garis horizontal menguji injektivitas. Bila dua titik grafik memiliki nilai vertikal sama tetapi masukan berbeda, fungsi gagal injektif. Ini tidak membuatnya gagal menjadi fungsi.

### 3.2 Menukar sumbu

Menukar koordinat $(x,y)$ menjadi $(y,x)$ merupakan refleksi terhadap garis $y=x$.

Ambil grafik $y=x^2$ pada real. Setelah menukar koordinat, kita mendapatkan $x=y^2$.

Jika $x=4$, muncul $y=2$ dan $y=-2$. Himpunan pantulan tersebut bukan grafik fungsi bernilai real yang tunggal terhadap $x$, karena fungsi semula tidak injektif.

Jika domain awal direstriksi ke $x\ge0$, hasil pantulannya menjadi grafik $y=\sqrt{x}$ pada $x\ge0$. Inilah hubungan geometris fungsi invers dengan refleksi.

Menukar sumbu juga dapat dilakukan pada lokus yang awalnya bukan grafik fungsi. Misalnya $y^2/9-x^2/4=1$ diperoleh dari $x^2/9-y^2/4=1$ dengan menukar koordinat. Persamaan $x=|y|$ adalah pantulan grafik nilai mutlak, dan $x=\sin y$ adalah pantulan grafik sinus. Keduanya merupakan relasi pada bidang; tanpa memilih cabang, kita belum mendapatkan fungsi tunggal $y=f(x)$.

Kredit: R4 Ch4 hlm. 56–60, latihan 3–5 hlm. 69–70; R3 Pendahuluan 1 hlm. 10–17; R7 VI §1 hlm. 273–289.

## 4. Transformasi vertikal: mengubah hasil tanpa mengubah masukan

Transformasi berkaitan dengan Latin *transformare*, mengubah bentuk; lihat [asal istilah transform](https://www.etymonline.com/word/transform). Dalam matematika, transformasi adalah pemetaan yang mengubah objek. Transformasi grafik memungkinkan kita membangun grafik baru dari grafik lama.

Misalkan $(u,v)$ ada pada grafik $f$. Artinya $v=f(u)$. Jika

```math
g(x)=f(x)+k,
```

maka $g(u)=v+k$. Dengan demikian titik baru adalah $(u,v+k)$.

Masukan tetap sama. Semua titik bergerak naik sebanyak $k$ jika $k>0$ atau turun sebanyak $|k|$ jika $k<0$.

Transformasi tidak hanya memindahkan bentuk. Citra berubah menjadi $\{y+k:y\in f(D)\}$, sementara domain tetap $D$.

**Contoh:** $f(x)=|x|$ pada real memiliki titik terendah $(0,0)$. Fungsi $g(x)=|x|+3$ memiliki titik terendah $(0,3)$. Citra berubah dari $[0,\infty)$ menjadi $[3,\infty)$.

### 4.1 Refleksi vertikal

Jika $g(x)=-f(x)$, titik $(u,v)$ berpindah ke $(u,-v)$. Ini adalah refleksi terhadap sumbu horizontal.

Perhatikan bahwa “refleksi vertikal” di sini berarti perubahan koordinat vertikal, bukan refleksi terhadap garis vertikal.

Jika citra awal $[2,5]$, maka citra setelah refleksi vertikal menjadi $[-5,-2]$. Dua ujung bertukar karena perkalian dengan bilangan negatif membalik urutan.

## 5. Transformasi horizontal: tanda yang sering membingungkan

Bandingkan $f(x)$ dengan $g(x)=f(x-h)$.

Kita mencari masukan baru yang menghasilkan keluaran lama $f(u)$. Syaratnya $x-h=u$, sehingga $x=u+h$.

Maka titik $(u,f(u))$ berubah menjadi $(u+h,f(u))$.

Jika $h>0$, grafik bergeser **ke kanan**, walaupun di dalam rumus tertulis $x-h$. Jika $h<0$, grafik bergeser ke kiri.

Domain lama $D$ berubah menjadi

```math
D_g=\{u+h:u\in D\}.
```

Citra tidak berubah karena semua nilai lama tetap tercapai.

### 5.1 Contoh dengan domain yang terbatas

Ambil $f(x)=\sqrt{x}$ pada domain $[0,9]$.

Fungsi $g(x)=f(x-4)$ hanya menerima $x$ yang memenuhi $0\le x-4\le9$. Maka domain baru adalah $[4,13]$.

Rumusnya $g(x)=\sqrt{x-4}$ pada domain tersebut. Domain alami ekspresi akar akan lebih besar, tetapi fungsi ini didefinisikan sebagai transformasi fungsi dengan domain lama terbatas.

Citra tetap $[0,3]$. Titik-titik awal $(0,0)$ dan $(9,3)$ menjadi $(4,0)$ dan $(13,3)$.

### 5.2 Refleksi horizontal

Jika $g(x)=f(-x)$, masukan baru harus memenuhi $-x=u$, jadi $x=-u$. Titik $(u,v)$ berpindah menjadi $(-u,v)$.

Ini refleksi terhadap sumbu vertikal. Domain menjadi $\{-u:u\in D\}$, tetapi citra tetap sama.

Sebagai contoh, $f(x)=\sqrt{x+2}$ menerima $x\ge-2$. Fungsi $g(x)=f(-x)=\sqrt{2-x}$ menerima $x\le2$. Titik batas bergerak dari koordinat horizontal $-2$ ke $2$.

![Geser horizontal, vertikal dan refleksi](assets/pc02-01a-transform.svg)

## 6. Skala vertikal dan horizontal

*Scaling* berarti perubahan skala atau ukuran. Dalam konteks grafik, kita harus mengetahui koordinat mana yang diperbesar atau diperkecil.

### 6.1 Mengalikan hasil

Jika $g(x)=af(x)$, titik lama $(u,v)$ menjadi $(u,av)$.

Untuk $a>1$, besar koordinat vertikal diperbesar. Untuk $0<a<1$, besarnya diperkecil. Untuk $a<0$, kita juga merefleksikan terhadap sumbu horizontal.

Jika $a=0$, semua titik mempunyai hasil nol. Domain tetap domain lama, bukan seluruh real secara otomatis.

### 6.2 Mengalikan masukan

Jika $g(x)=f(bx)$ dengan $b\ne0$, syarat untuk memperoleh nilai lama $f(u)$ adalah $bx=u$, sehingga $x=u/b$.

Jadi transformasi titik adalah

```math
(u,v)\mapsto(u/b,v).
```

Untuk $b>1$, jarak horizontal ke sumbu vertikal mengecil dengan faktor $1/b$. Untuk $0<b<1$, jarak horizontal membesar. Jika $b<0$, ada pula refleksi sumbu vertikal.

Domain berubah menjadi $\{u/b:u\in D\}$, dan citra tetap sama. Jika $b=0$, rumus menjadi $g(x)=f(0)$ untuk semua real **hanya jika** $0\in D$. Jika $f(0)$ tidak tersedia, tak ada masukan real yang dapat diterima.

### 6.3 Contoh pengaruh skala dan domain

Misalkan $f(x)=\sqrt{x}$ pada $[0,16]$. Untuk $g(x)=f(4x)$, syarat domain adalah

```math
0\le4x\le16.
```

Domain hasil $[0,4]$; citra tetap $[0,4]$. Titik $(16,4)$ berpindah ke $(4,4)$.

Untuk $h(x)=4f(x)$, domain tetap $[0,16]$, tetapi citra menjadi $[0,16]$. Titik yang sama berpindah ke $(16,16)$.

Kedua fungsi sama-sama mengandung angka 4, tetapi mengubah koordinat yang berbeda.

## 7. Transformasi gabungan dan urutan

Misalkan

```math
g(x)=a f(b(x-h))+k,\qquad b\ne0.
```

Untuk titik asli $(u,v)$ dengan $v=f(u)$, tetapkan $b(x-h)=u$.

Bagi dengan $b$:

```math
x-h=\frac ub.
```

Tambah $h$.

```math
x=h+\frac ub.
```

Hasil pada koordinat itu adalah $a v+k$. Maka pemetaan titik dari grafik lama adalah

```math
(u,v)\mapsto\left(h+\frac ub,av+k\right).
```

Rumus ini sekaligus menangani refleksi, skala, dan translasi. Domain transformasi adalah $\{h+u/b:u\in D\}$, sedangkan citra adalah $\{av+k:v\in f(D)\}$.

### 7.1 Contoh utuh

Ambil $f(x)=\sqrt x$ pada $[0,9]$ dan

```math
g(x)=-2f(3(x-4))+5.
```

Pemetaan titik ialah

```math
(u,v)\mapsto(4+u/3,5-2v).
```

Domain $f$ adalah $[0,9]$, maka domain $g=[4,7]$. Citra $f$ adalah $[0,3]$, maka citra $g=[-1,5]$.

Titik $(0,0)$ menjadi $(4,5)$, titik $(9,3)$ menjadi $(7,-1)$, dan titik $(4,2)$ menjadi $(16/3,1)$.

Kita memperoleh tiga titik pasti serta bentuk grafik tanpa harus membangun tabel masukan baru yang besar.

### 7.2 Transformasi yang urutannya berubah

Mulai dari $f(x)=x^2$. Jika grafik digeser ke kanan 2, lalu koordinat horizontal diperbesar dua kali, hasilnya berbeda jika urutan dibalik.

Urutan pertama memberi $g(x)=f(x/2-2)$ karena setelah skala, masukan lama adalah $x/2$.

Urutan kedua memberi $h(x)=f((x-2)/2)$.

Vertex dari $g$ berada di $x=4$, sementara vertex $h$ berada di $x=2$. Dua operasi transformasi tersebut tidak komutatif.

### 7.3 Masukan kebalikan: bukan skala biasa

Untuk $g(x)=f(1/x)$, masukan baru harus memenuhi $x\ne0$ dan $1/x\in D_f$.

Setiap titik $(u,v)$ pada grafik lama dengan $u\ne0$ menghasilkan titik baru $(1/u,v)$. Titik lama pada $u=0$ tidak memiliki padanan real di grafik hasil.

Contoh: jika $f(u)=u^2$ pada $[1,4]$, maka domain $g$ adalah $[1/4,1]$ karena $1\le1/x\le4$ memaksa $x>0$.

Rumusnya $g(x)=1/x^2$ pada selang tersebut. Pemetaan $u\mapsto1/u$ menukar arah urutan bilangan positif, bukan memperbesar semua jarak dengan faktor tetap.

Kredit: R4 Ch4 latihan 14 hlm. 72, R2 §10.8 hlm. 774–787; transformasi pada konteks fungsi domain terbatas dikembangkan dalam naskah ini.

## 8. Latihan bertahap

### A. Selang, jarak dan ketaksamaan

1. Tulis $\{x:-2<x\le6\}$ dalam notasi selang, dan sebutkan apakah titik ujung disertakan.
2. Tentukan selang yang menyatakan $|x-7|<3$.
3. Tentukan solusi $|x+2|\ge5$.
4. Tentukan solusi $|x-3|\le0$.
5. Tentukan solusi $|x-3|<-2$.
6. Tentukan solusi $|x^2-5|\le4$.
7. Tentukan solusi $(x+4)(x-1)(x-6)\ge0$.
8. Untuk parameter real $a$, tentukan solusi $1/(x^2+9)>a$ dengan kasus lengkap.
9. Tentukan apakah $(4,4)$ dan $[4,4]$ kosong. Bandingkan juga dengan $[4,4)$.
10. Tentukan solusi $\sqrt{x-1}\le3$ pada real, termasuk domain.

### B. Grafik dan bidang

11. Jelaskan daerah $x^2+y^2\le16$ dan batas yang disertakan.
12. Apakah titik $(2,3)$, $(4,0)$, $(0,5)$ berada di daerah nomor 11?
13. Tuliskan bentuk dua garis yang membatasi daerah $|x+y|<2$. Apakah batas disertakan?
14. Tentukan seluruh titik untuk $x^2+y^2=0$.
15. Tentukan seluruh titik untuk $(x-2)(y+1)=0$.
16. Gambarkan secara deskriptif himpunan $x+y\in 2\mathbb Z$.
17. Gambarkan keluarga garis $1/(x-y)\in\mathbb Z$; apakah $x=y$ termasuk?
18. Tentukan kondisi pada $x$ agar terdapat $y$ dengan $x^4<y<x^2$.
19. Tuliskan empat titik sudut batas $|x|+|y|=3$.
20. Apakah himpunan $\{(1,2),(1,3),(4,2)\}$ grafik fungsi? Jika bukan, jelaskan syarat yang gagal.
21. Apakah $\{(-1,4),(0,4),(1,4)\}$ grafik fungsi? Apakah injektif?
22. Tukar sumbu grafik $y=x^3$ pada real. Tentukan fungsi hasil dan domain.

### C. Transformasi

23. Jika titik $(3,-2)$ berada pada grafik $f$, tentukan titik yang bersesuaian pada grafik $f(x)+7$.
24. Tentukan titik yang bersesuaian pada grafik $f(x-5)$ untuk titik asli $(3,-2)$.
25. Untuk titik yang sama, tentukan titik setelah $-f(x)$ dan $f(-x)$.
26. Untuk titik yang sama, tentukan titik setelah $4f(x)$ dan $f(4x)$.
27. Misalkan $f$ berdomain $[-3,4]$ dan bercitra $[-1,7]$. Tentukan domain dan citra fungsi $f(x+2)$.
28. Dengan fungsi nomor 27, tentukan domain dan citra $-2f(x)+3$.
29. Dengan fungsi nomor 27, tentukan domain hasil $f(-2x)$ dan citranya.
30. Jika $f(x)=\sqrt{x-4}$ pada domain alaminya, apakah $f(0x)$ mempunyai masukan real?
31. Jika $f(x)=x^2+3$ pada $[-2,2]$, tentukan domain dan citra $f(0x)$ serta $0f(x)$.
32. Misalkan $f(x)=\sqrt x$ pada $[0,25]$. Tentukan domain, citra, dan posisi titik asal $(4,2)$ pada grafik $g(x)=3f(5(x+1))-2$.
33. Untuk $f(x)=\sqrt x$ pada $[1,9]$, tentukan domain dan citra $f(1/x)$.
34. Untuk $f(u)=u$ pada $[-2,2]$, tentukan domain $f(1/x)$.
35. Untuk $f(x)=x^2$ pada real, tentukan lokasi vertex setelah pergeseran ke kiri 3 dan peregangan horizontal faktor 2, dibandingkan urutan sebaliknya.
36. Buktikan formula pemetaan titik untuk $g(x)=a f(b(x-h))+k$ dengan $b\ne0$.

37. Deskripsikan seluruh solusi $\lvert x\rvert-\lvert y\rvert=5$. Kapan ada dua nilai $y$ untuk satu $x$?
38. Selesaikan lokus $\lvert x+4\rvert=\lvert y-2\rvert$; nyatakan dua persamaan garis.
39. Tentukan pusat dan radius lokus $x^2+6x+y^2-4y=3$.
40. Tukar sumbu lokus $y=|x-2|$. Apakah hasilnya fungsi $y=f(x)$ terhadap semua proyeksi horizontalnya? Jelaskan.

## 9. Evaluasi penguasaan

1. Tentukan solusi $|x^2-10|<6$.
2. Untuk semua real $c$, tentukan solusi $1/(x^2+1)\ge c$.
3. Tentukan daerah $|x-y|\le4$ dan apakah titik $(1,7)$ berada di dalamnya.
4. Untuk ketaksamaan $x^2<y<2x^2-3$, tentukan syarat keberadaan nilai $y$.
5. Buktikan bahwa fungsi dengan grafik lolos uji garis vertikal pada proyeksi horizontal menghasilkan satu nilai bagi setiap anggota proyeksi. Terangkan juga mengapa uji itu tidak cukup untuk injektivitas.
6. Jika $f(x)=\sqrt{x}$ pada $[0,16]$, tentukan domain dan citra $g(x)=f(2(x-3))-1$.
7. Jika $f$ mempunyai domain $(-2,5]$ dan citra $[0,4)$, tentukan domain dan citra $g(x)=-3f(-2(x+4))+7$.
8. Misalkan $f$ hanya didefinisikan pada $[2,5]$, dengan $f(2)=10$. Apakah $f(0x)$ terdefinisi? Apa perbedaannya dengan $0f(x)$?
9. Jika $f(x)=x^2$ pada domain $[-3,3]$, tentukan domain fungsi $g(x)=f(1/x)$.
10. Jelaskan mengapa grafik $f(x-h)$ bergeser ke kanan untuk $h>0$, dan buktikan dengan persamaan koordinat titik.

## 10. Pembahasan latihan

### A. Selang, jarak dan ketaksamaan

1. $(-2,6]$. Ujung $-2$ tidak disertakan, sedangkan 6 disertakan.
2. $-3<x-7<3$ memberi $4<x<10$, yaitu $(4,10)$.
3. $x+2\le-5$ atau $x+2\ge5$. Solusinya $(-\infty,-7]\cup[3,\infty)$.
4. Nilai mutlak taknegatif, sehingga harus sama dengan nol. Hasil $\{3\}$.
5. Nilai mutlak tidak pernah negatif. Tidak ada solusi, yaitu $\varnothing$.
6. Dari $-4\le x^2-5\le4$ diperoleh $1\le x^2\le9$. Solusinya $[-3,-1]\cup[1,3]$.
7. Akar $-4,1,6$. Tanda produk dari kiri ke kanan adalah negatif, positif, negatif, positif. Karena tanda $\ge$, akar disertakan. Solusi $[-4,1]\cup[6,\infty)$.
8. Ruas kiri berada di $(0,1/9]$; jika $a\le0$, seluruh real. Jika $a\ge1/9$, tidak ada solusi karena ketaksamaan ketat. Untuk $0<a<1/9$,

   Karena $a>0$, hasilnya $x^2<1/a-9$.

   Dengan $r=\sqrt{1/a-9}$, solusi $(-r,r)$.
9. $(4,4)$ kosong; $[4,4]=\{4\}$; $[4,4)$ kosong.
10. Domain memerlukan $x\ge1$. Dari akar taknegatif $\le3$ diperoleh $x-1\le9$. Solusi $[1,10]$.

### B. Grafik dan bidang

11. Cakram berjari-jari 4 berpusat di asal, termasuk lingkaran batas.
12. $(2,3)$ memberi 13, termasuk; $(4,0)$ memberi 16, termasuk sebagai titik batas; $(0,5)$ memberi 25, tidak termasuk.
13. Dari $-2<x+y<2$, batas $y=-x-2$ dan $y=-x+2$. Pita di antaranya tanpa kedua batas.
14. Kedua kuadrat mesti nol, sehingga hanya $(0,0)$.
15. Hasil kali nol bila $x=2$ atau $y=-1$. Himpunan merupakan gabungan dua garis.
16. Untuk setiap integer $k$, garis $x+y=2k$, yakni $y=-x+2k$. Semuanya sejajar.
17. Syarat $x-y\ne0$; garis $x-y=1/k$ untuk semua integer taknol $k$. Garis $x=y$ tidak termasuk.
18. Harus $x^4<x^2$ atau $x^2(x^2-1)<0$. Ini tepat ketika $0<x^2<1$, sehingga $-1<x<0$ atau $0<x<1$.
19. Titik sudut $(3,0),(0,3),(-3,0),(0,-3)$.
20. Bukan, sebab masukan 1 mempunyai dua hasil berbeda 2 dan 3.
21. Ya, tiga masukan berbeda masing-masing mempunyai satu hasil 4. Namun bukan injektif karena keluaran sama.
22. Tukar $x$ dan $y$, sehingga $x=y^3$. Maka $y=\sqrt[3]x$. Domain real karena setiap real memiliki akar kubik real.

### C. Transformasi

23. Hasil bertambah 7: $(3,5)$.
24. Masukan bertambah 5: $(8,-2)$.
25. Untuk $-f(x)$: $(3,2)$. Untuk $f(-x)$: $(-3,-2)$.
26. Untuk $4f(x)$: $(3,-8)$. Untuk $f(4x)$: $(3/4,-2)$.
27. Syarat $x+2\in[-3,4]$ memberi $x\in[-5,2]$. Citra tetap $[-1,7]$.
28. Domain tetap $[-3,4]$. Citra dari pemetaan $v\mapsto-2v+3$ adalah $[-11,5]$.
29. Syarat $-3\le-2x\le4$ dibagi dengan angka negatif sehingga tanda berbalik. Domain $[-2,3/2]$ dan citra tetap $[-1,7]$.
30. Tidak. Domain $f=[4,\infty)$ tidak memuat 0. Setiap masukan untuk $f(0x)$ menghasilkan masukan antara 0 yang terlarang, jadi domain kosong.
31. Karena 0 berada di domain $f$, fungsi $f(0x)$ bernilai tetap 3 untuk seluruh real. Sebaliknya $0f(x)$ bernilai nol pada domain asli $[-2,2]$. Domain dan citra keduanya berbeda.
32. Pemetaan titik $(u,v)\mapsto(-1+u/5,3v-2)$. Domain $[-1,4]$, citra $[-2,13]$. Titik $(4,2)$ menjadi $(-1/5,4)$.
33. Syarat $1\le1/x\le9$ memaksa positif dan memberi $1/9\le x\le1$. Domain $[1/9,1]$, citra tetap $[1,3]$.
34. Syarat $x\ne0$ dan $-2\le1/x\le2$, atau $|x|\ge1/2$. Domain $(-\infty,-1/2]\cup[1/2,\infty)$.
35. Geser ke kiri 3 lalu skala horizontal 2: vertex awal 0 berubah menjadi $-3$, kemudian $-6$. Skala dahulu menjaga vertex 0; lalu geser menjadi $-3$. Urutan berbeda memberikan hasil berbeda.
36. Titik lama $(u,v)$ memenuhi $v=f(u)$. Agar fungsi luar memakai masukan yang sama, syarat $b(x-h)=u$ memberi $x=h+u/b$. Nilai baru $av+k$. Karena setiap titik asli mempunyai padanan demikian dan setiap titik hasil berasal dari masukan domain asli, pemetaan menggambarkan seluruh grafik.

37. $|y|=|x|-5$. Maka perlu $|x|\ge5$; untuk $|x|=5$ hanya $y=0$; untuk $|x|>5$ ada dua nilai $y=\pm(|x|-5)$. Lokusnya empat sinar.
38. Karena kedua nilai mutlak taknegatif, $y-2=x+4$ atau $y-2=-(x+4)$. Dua garisnya $y=x+6$ dan $y=-x-2$.
39. Lengkapi kuadrat: $(x+3)^2+(y-2)^2=16$. Pusat $(-3,2)$, radius 4.
40. Persamaan pantulan ialah $x=|y-2|$. Proyeksi horizontal $[0,\infty)$. Pada $x>0$ terdapat $y=2+x$ dan $y=2-x$; maka bukan grafik fungsi tunggal terhadap seluruh proyeksi tersebut.

## 11. Pembahasan evaluasi

1. Dari $-6<x^2-10<6$ didapat $4<x^2<16$. Solusi $(-4,-2)\cup(2,4)$.
2. Ruas kiri memiliki citra $(0,1]$. Untuk $c\le0$, seluruh real. Untuk $c>1$, kosong. Untuk $0<c\le1$, syarat setara dengan $x^2\le1/c-1$. Jadi selang tertutup $[-\sqrt{1/c-1},\sqrt{1/c-1}]$. Pada $c=1$ selang mereduksi menjadi $\{0\}$.
3. Pita $x-4\le y\le x+4$ termasuk batas. Titik $(1,7)$ tidak memenuhi karena $|1-7|=6>4$.
4. Agar ruang antara dua batas tidak kosong, perlu $x^2<2x^2-3$ atau $x^2>3$. Maka $x\in(-\infty,-\sqrt3)\cup(\sqrt3,\infty)$.
5. Setiap anggota proyeksi horizontal mempunyai sedikitnya satu titik, berdasarkan definisi proyeksi. Uji vertikal meniadakan kemungkinan dua titik pada masukan sama. Maka ada tepat satu hasil. Injektivitas berbeda: dua masukan dapat sama hasilnya, misalnya $x^2$ pada $x=\pm1$ walau grafik tersebut selalu lolos uji vertikal.
6. Syarat $0\le2(x-3)\le16$ memberi $3\le x\le11$. Domain $[3,11]$. Citra asli $[0,4]$ bergeser turun 1, menjadi $[-1,3]$.
7. Gunakan pemetaan $(u,v)\mapsto(-4-u/2,7-3v)$. Pada domain $(-2,5]$, ujung yang menyertakan $5$ berubah menjadi $-13/2$, sedangkan $-2$ menjadi $-3$ yang tidak disertakan. Domain $[-13/2,-3)$. Citra diperoleh dari $v\in[0,4)$, sehingga hasil berada di $(-5,7]$.
8. Nol bukan anggota $[2,5]$, jadi $f(0x)$ tidak mempunyai masukan. Sebaliknya $0f(x)$ merupakan fungsi konstan nol pada domain $[2,5]$.
9. Syarat $x\ne0$ dan $|1/x|\le3$, yaitu $|x|\ge1/3$. Domain $(-\infty,-1/3]\cup[1/3,\infty)$.
10. Untuk titik asli $(u,f(u))$, nilai sama diperoleh bila $x-h=u$. Maka $x=u+h$. Setiap koordinat horizontal bertambah sebesar $h$, yang berarti bergerak ke kanan apabila positif.

## 12. Titik berhenti dan sumber

Jika Anda masih salah tanda saat menggeser grafik secara horizontal, kembali ke persamaan $x-h=u$. Jangan menghafal “tanda minus berarti bergeser ke kanan” tanpa mengetahui sebabnya.

Bagian berikutnya memperdalam paritas, bentuk fungsi yang ditentukan oleh nilai mutlak, maksimum/minimum, serta fungsi bagian dan periodisitas.

- R4 Spivak, *Calculus* (4th ed. 2008), Bab 4 hlm. 56–60 dan latihan 1–5, 14 hlm. 68–72 (PDF 75–79, 87–91). Sumber dibaca pada bagian terkait untuk notasi interval, definisi koordinat dan jarak, grafik fungsi, lokus/daerah pada bidang, pertukaran koordinat, transformasi.
- R3 Gardner/Thompson, *Calculus Made Easy* (1998), Pendahuluan 1 hlm. 10–17 (PDF 17–24), hubungan fungsi dan grafik. R7 Courant–Robbins/Stewart (1996), Bab VI §1 hlm. 273–289, fungsi dan representasi geometris.
- R2 Ellis–Burzynski, *Elementary Algebra*, §10.8 hlm. 774–787, transformasi grafik kuadrat. R1 Lang, *Basic Mathematics* (1971), Bab 12–14, prasyarat geometri analitik dan pemetaan yang telah dipelajari.
- Contoh, gambar, latihan dan pembahasan dibuat khusus untuk Math-Machine; tidak menyalin ilustrasi sumber. Bentuk lain transformasi nilai mutlak, bagian positif/negatif, grafik rasional dan konik memiliki unit lanjutan.

[Kembali ke peta Precalculus](README.md).
