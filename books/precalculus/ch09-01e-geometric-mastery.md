# Bab PC 9.1 E — Ekstremum geometris dan evaluasi konik

Kita telah mempelajari beberapa cara menggambarkan kurva: lokus dari kondisi jarak, persamaan Kartesius, konik hasil irisan bidang, koordinat polar, hingga lintasan parametrik.

Pada bab penutup PC09 ini, kita akan memanfaatkan geometri untuk memecahkan masalah nilai terbesar dan terkecil tanpa kalkulus. Setelah itu, satu evaluasi menyeluruh akan menguji apakah pembaca dapat berpindah antara representasi tersebut sambil menjaga semua syaratnya.

## 1. Ekstremum dengan kendala geometris

**Kredit sumber:** R7, Richard Courant dan Herbert Robbins, direvisi Ian Stewart, *What Is Mathematics?*, edisi kedua (1996), Bab VII §1 hlm. cetak 330–338 (PDF 355–363).

Ekstremum (*extremum*) berarti nilai ekstrem, yakni nilai terbesar atau terkecil. Untuk mengetahui apakah persoalan ekstremum memiliki penyelesaian, kita terlebih dahulu harus mengetahui himpunan titik yang diizinkan dan besaran yang akan dibandingkan.

Contoh: jika kita memilih titik $P$ pada garis yang melalui asal, jaraknya ke asal memiliki nilai minimum nol. Tetapi jika garis itu tidak dibatasi, jaraknya tidak memiliki nilai maksimum.

Pada garis yang sama, jika titik asal dikeluarkan, nilai jarak dapat dibuat sedekat yang diinginkan dengan nol tetapi tidak pernah sama dengan nol. Dalam situasi itu, nol adalah batas bawah terbaik, bukan minimum yang diperoleh.

Ini membedakan dua tugas: mencari batas dan membuktikan bahwa suatu titik yang diizinkan benar-benar mencapainya.

### 1.1 Maksimum luas segitiga dengan dua sisi tetap

Ambil dua sisi segitiga dengan panjang $a,b>0$ dan sudut di antaranya $\theta$, dengan $0\le\theta\le\pi$ jika kita mengizinkan kasus degenerat.

Jadikan sisi panjang $a$ sebagai alas. Tinggi segitiga adalah $b\sin\theta$, sehingga:

```math
L=\frac12 ab\sin\theta.
```

Karena $0\le\sin\theta\le1$, berlaku $L\le ab/2$. Kesamaan terjadi tepat ketika $\theta=\pi/2$.

Jadi luas maksimum dicapai jika kedua sisi tersebut tegak lurus. Kita tidak perlu menghitung turunan fungsi sinus. Batas koordinat lingkaran satuan dan keberadaan sudut siku-siku sudah menyelesaikan persoalan.

Jika dua sisi yang dipilih tidak boleh membentuk sudut siku-siku, misalnya sudut dibatasi $0<\theta<\pi/2$, luas dapat mendekati $ab/2$, tetapi tidak mencapainya. Mengubah domain dapat mengubah status maksimum.

## 2. Teorema Heron: jalan terpendek melalui sebuah garis

**Kredit sumber:** R7 VII §1, hlm. 330–332. Nama Heron di sini merujuk pada persoalan jalan terpendek dengan pantulan, bukan rumus luas segitiga dari tiga panjang sisi yang juga dikenal dengan nama Heron. Bagian sumber ini membuktikan masalah pantulan; kita tidak mengatribusikan rumus luas Heron pada halaman yang tidak membahasnya.

### 2.1 Membuka lipatan jalur

Diberikan dua titik $P,Q$ pada sisi yang sama dari sebuah garis $L$, dan keduanya tidak berada pada $L$. Kita ingin menemukan $R\in L$ yang meminimalkan:

```math
d(P,R)+d(R,Q).
```

Cerminkan titik $P$ terhadap $L$ dan namai hasilnya $P'$. Setiap titik $R\in L$ berjarak sama terhadap $P$ dan $P'$, karena garis $L$ merupakan sumbu tegak lurus ruas $PP'$.

Oleh sebab itu:

```math
d(P,R)+d(R,Q)=d(P',R)+d(R,Q).
```

Ketaksamaan segitiga memberi:

```math
d(P',R)+d(R,Q)\ge d(P',Q).
```

Kesamaan berlaku tepat ketika $R$ berada pada ruas tertutup $P'Q$. Karena $P'$ dan $Q$ berada pada sisi berlawanan dari $L$, ruas itu memotong $L$ di tepat satu titik.

Titik potong itulah kandidat yang benar-benar mencapai batas. Dengan demikian ia adalah penyelesaian minimum yang unik.

### 2.2 Contoh aljabar dengan garis mendatar

Ambil $L$ sebagai garis $y=0$, $P=(1,3)$ dan $Q=(9,1)$. Cerminan $P$ adalah $P'=(1,-3)$.

Parametrisasikan ruas $P'Q$:

```math
P'+t(Q-P')=(1+8t,-3+4t),
\qquad 0\le t\le1.
```

Untuk mencapai garis $L$, komponen kedua harus nol:

```math
-3+4t=0\quad\Longrightarrow\quad t=\frac34.
```

Maka titik peminimum adalah $R=(7,0)$.

Panjang minimum:

```math
d(P',Q)=\sqrt{8^2+4^2}=4\sqrt5.
```

Periksa menggunakan titik asli: jarak $P$ ke $R$ adalah $\sqrt{6^2+3^2}=3\sqrt5$, dan jarak $R$ ke $Q$ adalah $\sqrt{2^2+1^2}=\sqrt5$. Jumlahnya memang $4\sqrt5$.

### 2.3 Aturan sudut pantul

Pada $R$ yang ditemukan, ruas dari $P'$ menuju $R$ dan dari $R$ menuju $Q$ berada pada satu garis lurus.

Pencerminan terhadap $L$ membawa arah $RP'$ menjadi $RP$. Karena pencerminan menjaga besar sudut terhadap garis cermin, ruas $RP$ dan $RQ$ membentuk sudut yang sama terhadap $L$.

Hasil ini sejalan dengan hukum pemantulan ideal dalam geometri optik. Pembuktian kita tentang panjang lintasan berlaku untuk model garis lurus dan pantulan ideal. Ia bukan klaim bahwa setiap proses fisik dalam medium sembarang harus meminimalkan panjang geometris atau waktu dengan rumus yang sama.

### 2.4 Jika permukaan yang boleh disentuh hanya sebuah segmen

Misalkan pada contoh sebelumnya, titik pantul hanya diizinkan pada bagian $0\le x\le5$ dari garis $L$. Titik terbaik bebas $(7,0)$ tidak lagi sah.

Kita perlu mengevaluasi titik yang benar-benar dapat dipilih.

Tuliskan $R=(x,0)$ dan fungsi panjang:

```math
s(x)=\sqrt{(x-1)^2+9}+\sqrt{(x-9)^2+1}.
```

Fungsi jarak dari titik tetap bersifat konveks sepanjang suatu garis. Buktinya, untuk titik $R_t=(1-t)R_1+tR_2$, $0\le t\le1$, ketaksamaan segitiga memberi:

```math
d(P,R_t)\le (1-t)d(P,R_1)+t d(P,R_2).
```

Penjumlahan dua ketaksamaan serupa menunjukkan $s$ konveks.

Jika minimum bebas terjadi pada $x_*=7$, maka untuk $x<y\le7$, titik $y$ merupakan kombinasi konveks dari $x$ dan $7$. Karena $s(7)\le s(x)$, konveksitas menjamin $s(y)\le s(x)$. Jadi fungsi tidak menurun ketika berjalan menjauhi minimum ke kiri, atau ekuivalen, tidak menaik ketika mendekati minimum dari kiri.

Dengan demikian pada segmen $[0,5]$, nilai terkecil dicapai pada ujung kanan $x=5$. Panjangnya $\sqrt{16+9}+\sqrt{16+1}=5+\sqrt{17}$.

Argumen ini juga menjelaskan aturan segmentasi umum: jika titik pantul bebas berada di dalam segmen, gunakan titik itu. Jika berada di luar segmen tertutup, gunakan ujung yang paling dekat ke posisinya sepanjang garis. Pada segmen terbuka, ujung tersebut mungkin dilarang dan nilai minimum dapat gagal dicapai.

### 2.5 Lebih dari satu pantulan

Andaikan jalur diwajibkan dari $P$ menuju garis $L$, kemudian garis $M$, lalu menuju $Q$.

Cerminkan $Q$ terhadap $M$ untuk memperoleh $Q'$, dan cerminkan $Q'$ terhadap $L$ untuk memperoleh $Q''$. Untuk setiap kandidat $R\in L,S\in M$:

```math
\begin{aligned}
PR+RS+SQ
&=PR+RS+SQ'\\
&\ge PR+RQ'\\
&=PR+RQ''\\
&\ge PQ''.
\end{aligned}
```

Notasi $PR$ di bagian ini berarti panjang ruas, bukan koordinat.

Supaya mencapai batas, harus ada $R$ pada ruas $PQ''$ sekaligus pada $L$, dan $S$ pada ruas $RQ'$ sekaligus pada $M$. Selain itu urutan pantulan dan semua batasan segmen harus terpenuhi.

Jika konstruksi pencerminan menghasilkan titik di luar segmen, atau urutan perpotongannya tidak cocok dengan jalur yang disyaratkan, batas tersebut belum tentu dapat dicapai. Jangan menyatakan jalur terpendek hanya karena berhasil menggambar garis hasil pencerminan.

Mengganti urutan dua pantulan juga dapat mengubah hasil. Pencerminan terhadap garis yang berbeda umumnya tidak komutatif; tidak ada aturan umum bahwa kedua urutan mempunyai panjang sama.

Kasus ketika $P$ dan $Q$ berada pada sisi berlawanan suatu garis mempunyai perlakuan berbeda: ruas langsung $PQ$ sudah memotong garis dan memberikan jarak minimum $PQ$. Pencerminan tidak selalu diperlukan.

## 3. Penerapan ekstremum pada segitiga

**Kredit sumber:** R7 VII §1 hlm. 332–333.

### 3.1 Perimeter minimum untuk alas dan luas tetap

Misalkan alas segitiga merupakan ruas dari $P=(-c/2,0)$ hingga $Q=(c/2,0)$, dengan $c>0$. Luas segitiga diberikan $A>0$.

Tinggi segitiga terhadap alas harus:

```math
h=\frac{2A}{c}>0.
```

Pilih puncak $R$ di sisi atas alas; ia harus berada pada garis $y=h$. Masalah meminimalkan perimeter setara dengan meminimalkan $PR+RQ$, karena alas tetap.

Pencerminan $P$ terhadap $y=h$ memberi $P'=(-c/2,2h)$. Ruas $P'Q$ memotong garis $y=h$ tepat pada titik tengahnya, yaitu $(0,h)$. Menurut teorema Heron, titik ini meminimalkan jumlah kedua sisi.

Maka segitiga dengan alas dan luas tetap memiliki perimeter minimum pada bentuk sama kaki, dengan kedua kaki panjang $\sqrt{(c/2)^2+h^2}$.

Jika puncak dapat berada di sisi bawah alas, pencerminan seluruh bangun memberi kandidat sama panjang di $(0,-h)$. Jadi pada gabungan dua sisi terdapat dua posisi optimal, bukan satu, walaupun bentuk segitiganya sama melalui refleksi.

### 3.2 Luas maksimum untuk alas dan jumlah kaki tetap

Sekarang alas panjangnya $c$ dan jumlah sisi lainnya $s$. Agar ada segitiga nondegenerat, kita memerlukan $s>c$.

Untuk segitiga dengan tinggi $h$, hasil bagian sebelumnya menunjukkan:

```math
s\ge2\sqrt{(c/2)^2+h^2}.
```

Kuadratkan dua ruas yang sama-sama tidak negatif, kemudian susun:

```math
h^2\le\frac{s^2-c^2}{4}.
```

Maka luasnya memenuhi:

```math
A=\frac{ch}{2}\le\frac c4\sqrt{s^2-c^2}.
```

Segitiga sama kaki dengan kedua kaki $s/2$ memang memiliki tinggi $\tfrac12\sqrt{s^2-c^2}$, sehingga mencapai batas ini.

Contoh: alas enam, jumlah kedua kaki sepuluh. Tinggi maksimum $\sqrt{25-9}=4$; luas maksimum $6(4)/2=12$ satuan persegi.

Jika $s=c$, hanya bentuk degenerat yang mungkin: puncaknya pada ruas alas dan luas nol. Jika $s<c$, tidak ada segitiga demikian, karena melanggar ketaksamaan segitiga.

## 4. Sifat pantulan elips dan hiperbola

**Kredit sumber:** R7 VII §1, hlm. 333–336; R7 IV §8, hlm. 198–214 untuk konteks konik. Bukti di bawah menghubungkan konstruksi refleksi dengan persamaan tangen aljabar, sehingga tidak membutuhkan turunan.

### 4.1 Garis singgung elips dan normal bisektor

Ambil elips standar:

```math
\frac{x^2}{a^2}+\frac{y^2}{b^2}=1,\qquad
a>b>0,\qquad c^2=a^2-b^2.
```

Untuk titik $R=(x_0,y_0)$ pada elips, definisikan vektor:

```math
N=\left(\frac{x_0}{a^2},\frac{y_0}{b^2}\right).
```

Vektor $N$ bukan nol karena titik asal tidak berada pada elips.

Pertimbangkan garis melalui $R$ dengan arah $w$ yang tegak lurus $N$. Masukkan titik $R+tw$ ke persamaan elips. Suku konstan memenuhi persamaan karena $R$ berada pada elips; koefisien $t$ adalah $2N\cdot w=0$. Sisa persamaan menjadi:

```math
t^2\left(\frac{w_1^2}{a^2}+\frac{w_2^2}{b^2}\right)=0.
```

Untuk $w\ne0$, koefisien dalam kurung positif. Maka hanya $t=0$ yang memberi perpotongan. Garis ini menyentuh elips dengan akar perpotongan ganda pada $R$. Persamaannya adalah:

```math
\frac{x_0x}{a^2}+\frac{y_0y}{b^2}=1.
```

Ini merupakan garis singgung aljabar, yang diperoleh tanpa menggunakan rumus turunan.

Sekarang ambil kedua fokus $F_L=(-c,0)$ dan $F_R=(c,0)$. Tuliskan jarak $d_L,d_R$ dari $R$ ke fokus, serta dua vektor satuan yang menunjuk dari $R$ ke fokus:

```math
u=\frac{F_L-R}{d_L},\qquad v=\frac{F_R-R}{d_R}.
```

Kedua jarak positif karena fokus tidak berada pada elips nondegenerat. Dari bukti elips sebelumnya, $d_L+d_R=2a$ dan $d_L-d_R=2cx_0/a$.

Hitung jumlah kedua vektor. Komponen mendatar:

```math
(u+v)_1=\frac{-c-x_0}{d_L}
+\frac{c-x_0}{d_R}
=\frac{-2b^2x_0/a}{d_Ld_R}.
```

Komponen vertikal:

```math
(u+v)_2
=-y_0\left(\frac1{d_L}+\frac1{d_R}\right)
=\frac{-2ay_0}{d_Ld_R}.
```

Jadi:

```math
u+v=-\frac{2ab^2}{d_Ld_R}N.
```

Dengan demikian $u+v$ adalah normal garis singgung. Jumlah dua vektor satuan bukan nol mengarah pada bisektor internal sudut di antara keduanya. Buktinya, hasil kali titik masing-masing dengan $u+v$ sama, yaitu $1+u\cdot v$, dan kedua vektor memiliki panjang sama. Jika $u+v=0$, keduanya berlawanan arah; hal itu memerlukan $R$ berada di antara kedua fokus, yang tidak mungkin untuk elips dengan jumlah jarak $2a>2c$.

Jadi normal elips membagi sudut internal dua arah menuju fokus. Garis singgung, yang tegak lurus normal, membuat besar sudut yang sama terhadap kedua garis fokus.

### 4.2 Mengapa pantulan dari satu fokus menuju fokus lain?

Cerminkan arah satuan $u$ terhadap garis singgung. Karena normal sejajarnya $u+v$, formula pencerminan vektor pada garis dengan normal $N_0\ne0$ adalah:

```math
w'=w-2\frac{w\cdot N_0}{N_0\cdot N_0}N_0.
```

Ambil $w=u$ dan $N_0=u+v$. Karena kedua vektor panjang satu:

```math
2\frac{u\cdot(u+v)}{\|u+v\|^2}
=\frac{2(1+u\cdot v)}{2+2u\cdot v}=1.
```

Pencerminan $u$ adalah $u-(u+v)=-v$.

Arah sinar datang dari fokus kiri menuju titik $R$ adalah $-u$. Arah yang tercermin adalah pencerminan dari $-u$, yaitu $v$, yang tepat menunjuk menuju fokus kanan. Itulah sifat refleksi elips.

Hasil ini berkaitan dengan teorema Heron: cerminkan fokus kiri terhadap garis singgung. Titik hasil pencerminan terletak pada perpanjangan sinar ke fokus kanan lewat $R$. Maka $R$ meminimalkan jumlah kedua jarak di sepanjang garis singgung, dan nilai minimumnya $2a$.

### 4.3 Garis singgung hiperbola dan bisektor yang berbeda

Ambil hiperbola mendatar standar:

```math
\frac{x^2}{a^2}-\frac{y^2}{b^2}=1,\qquad
c^2=a^2+b^2.
```

Untuk $R=(x_0,y_0)$ pada cabang kanan, gunakan:

```math
N=\left(\frac{x_0}{a^2},-\frac{y_0}{b^2}\right).
```

Garis melalui $R$ dengan arah tegak lurus $N$ mempunyai bentuk:

```math
\frac{x_0x}{a^2}-\frac{y_0y}{b^2}=1.
```

Buktikan sifat singgungnya dengan memilih $w=(y_0/b^2,x_0/a^2)$, yang tegak lurus $N$ dan tidak nol. Pada substitusi $R+tw$ ke persamaan hiperbola, suku linear hilang. Koefisien kuadratnya:

```math
\frac{w_1^2}{a^2}-\frac{w_2^2}{b^2}
=\frac{a^2y_0^2-b^2x_0^2}{a^4b^4}
=-\frac{1}{a^2b^2}\ne0.
```

Persamaan perpotongan memaksa $t=0$ dengan akar ganda. Syarat ini menghindari kesalahan menganggap setiap garis yang hanya memotong hiperbola di satu titik berhingga pasti merupakan tangen; garis sejajar asimtot dapat memiliki satu perpotongan berhingga tanpa menjadi tangen.

Untuk titik cabang kanan, kita telah membuktikan $d_L-d_R=2a$ dan $d_L+d_R=2cx_0/a$. Definisikan arah menuju fokus:

```math
u=(F_L-R)/d_L,\qquad v=(F_R-R)/d_R.
```

Hitung berbeda dari kasus elips, yaitu **selisih** arah satuan:

```math
\begin{aligned}
(u-v)_1&=\frac{-2b^2x_0/a}{d_Ld_R},\\
(u-v)_2&=\frac{2ay_0}{d_Ld_R}.
\end{aligned}
```

Karena itu $u-v=-2ab^2N/(d_Ld_R)$. Selisih arah satuan merupakan normal garis singgung.

Jumlah $u+v$ tegak lurus $u-v$, karena $(u+v)\cdot(u-v)=\|u\|^2-\|v\|^2=0$. Jika $u+v\ne0$, ia sejajar garis singgung dan membagi sudut internal antara kedua arah menuju fokus.

Pada puncak hiperbola, $u=-v$ sehingga jumlah dua arah nol. Di sini kedua sinar fokus berlawanan arah dan garis singgung tegak lurus garis fokus; ia tetap membagi sudut lurus menjadi dua siku-siku. Normal $u-v$ masih bukan nol.

Dengan pencerminan vektor terhadap garis singgung (normal $u-v$), kita memperoleh:

```math
u'=u-2\frac{u\cdot(u-v)}{\|u-v\|^2}(u-v)
=u-(u-v)=v.
```

Jadi pencerminan **arah datang** $-u$ adalah $-v$. Sinar hasil pantulan bergerak menjauh dari fokus lain sepanjang garis yang jika diperpanjang balik melalui fokus tersebut. Ini berbeda dari refleksi elips, yang mengarahkan sinar menuju fokus kedua.

Untuk cabang kiri, gunakan pencerminan bentuk hiperbola melalui sumbu vertikal; peran fokus bertukar dan hukum yang sama berlaku.

### 4.4 Contoh hukum pantul pada titik puncak

Untuk elips $x^2/25+y^2/9=1$ dan titik $(0,3)$, garis singgung adalah $y=3$. Fokus $(-4,0),(4,0)$. Arah menuju fokus kiri $u=(-4,-3)/5$, fokus kanan $v=(4,-3)/5$.

Normal $u+v=(0,-6/5)$ vertikal. Sinar datang dari fokus kiri mempunyai arah $(4,3)/5$; cerminkan terhadap garis mendatar, diperoleh $(4,-3)/5=v$. Ia menuju fokus kanan.

Untuk hiperbola $x^2/9-y^2/16=1$ pada puncak kanan $(3,0)$, fokus $(-5,0),(5,0)$. Arah ke fokus kiri $(-1,0)$ dan ke fokus kanan $(1,0)$. Garis singgung $x=3$ vertikal. Sinar datang dari fokus kiri menuju kanan; setelah dicerminkan bergerak ke kiri, yaitu menjauhi fokus kanan. Hukum kedua konik dapat diperiksa pada kasus konkret ini.

## 5. Ekstremum selisih jarak dan jarak ke kurva

**Kredit sumber:** R7 VII §1 hlm. 334–338. Pernyataan umum pada sumber diberi syarat eksplisit tentang pencapaian, posisi titik, dan keberadaan garis singgung.

### 5.1 Selisih jarak dengan titik pada sisi yang berlawanan

Misalkan $P,Q$ berada pada sisi berlawanan dari garis $L$, dan keduanya tidak berada pada $L$. Cerminkan $P$ terhadap $L$ menjadi $P'$. Sekarang $P',Q$ berada pada sisi yang sama.

Untuk setiap $R\in L$:

```math
|d(P,R)-d(Q,R)|
=|d(P',R)-d(Q,R)|
\le d(P',Q).
```

Ketaksamaan terakhir adalah ketaksamaan segitiga terbalik.

Jika $P'\ne Q$, dan garis melalui $P',Q$ tidak sejajar $L$, titik perpotongannya $R$ terletak di luar ruas $P'Q$ karena kedua ujung berada pada sisi sama dari $L$. Maka salah satu titik $P',Q$ berada di antara $R$ dan titik lainnya, dan kesamaan pada ketaksamaan segitiga terbalik tercapai.

Jadi batas maksimum $d(P',Q)$ dicapai tepat pada perpotongan itu. Pada kasus tersebut, jumlah jarak biasanya tidak mempunyai batas atas di sepanjang garis tak berhingga; tetapi **besar selisih** jarak dapat mempunyai maksimum.

Contoh: $L$ adalah $y=0$, $P=(0,2)$, $Q=(3,-5)$. Cerminan $P'=(0,-2)$. Garis melalui $P',Q$ dapat ditulis $(0,-2)+t(3,-3)$. Saat koordinat vertikal nol, $t=-2/3$, sehingga $R=(-2,0)$.

Besar selisih maksimum adalah $d(P',Q)=3\sqrt2$.

### 5.2 Batas yang tidak dicapai dan kasus konstan

Ada pengecualian penting.

Jika $P'$ dan $Q$ berhimpit, dua jarak asli sama untuk setiap $R\in L$. Selisih bertanda dan besar selisih selalu nol. Semua titik memberikan maksimum dan minimum yang sama.

Jika $P',Q$ berbeda namun garis penghubungnya sejajar $L$, perpotongan berhingga tidak ada. Misalkan, setelah mengambil $L$ sebagai $y=0$, kedua titik hasil pembandingan adalah $P'=(p,-h)$ dan $Q=(q,-h)$, dengan $h>0$, $p\ne q$.

Batas dari ketaksamaan segitiga terbalik adalah $|p-q|$. Kesamaan tidak mungkin pada titik berhingga di $L$, karena $L$ sejajar garis $P'Q$ dan berbeda darinya.

Apakah batas itu benar-benar batas atas terbaik? Ambil $R=(x,0)$. Rasionalisasi selisih jarak:

```math
\begin{aligned}
d(P',R)-d(Q,R)
=\frac{(x-p)^2-(x-q)^2}
{\sqrt{(x-p)^2+h^2}+\sqrt{(x-q)^2+h^2}}.
\end{aligned}
```

Pembilangnya $2(q-p)x+p^2-q^2$. Bagi pembilang dan penyebut dengan $|x|$ untuk $x\ne0$. Ketika $x$ semakin besar secara positif, penyebut hasil pembagian mendekati dua, dan pembilang hasil pembagian mendekati $2(q-p)$. Maka besar selisih mendekati $|q-p|$.

Dengan demikian batas atas itu dapat didekati, tetapi tidak dicapai. Ia adalah supremum, bukan maksimum.

Titik dengan selisih nol juga tidak selalu ada. Kondisi $d(P,R)=d(Q,R)$ mengharuskan $R$ berada pada garis sumbu tegak lurus $PQ$. Jika garis tersebut sejajar dan berbeda dari $L$, tidak ada titik nol. Contohnya $P=(0,2),Q=(0,-3)$ dan $L:y=0$. Pada $R=(x,0)$, jaraknya $\sqrt{x^2+4}$ serta $\sqrt{x^2+9}$, yang tidak pernah sama.

### 5.3 Selisih bertanda dan besar selisih

Masalah memaksimumkan $|p-q|$ berbeda dari mencari maksimum dan minimum $p-q$.

Jika pada suatu titik $p<q$, besar selisih ialah $q-p$, sedangkan selisih bertanda $p-q$ negatif. Titik ekstrem absolut dapat berupa titik minimum selisih bertanda, bukan maksimum.

Titik tempat kedua jarak sama meminimalkan besar selisih menjadi nol, jika titik itu ada. Tetapi apabila tanda selisih berubah ketika berpindah melewati titik itu, ia bukan maksimum atau minimum selisih bertanda.

Dalam R7 hlm. 335–336, kasus ini dianalisis dalam hubungan dengan posisi kedua titik terhadap garis. Kita mempertahankan syarat keberadaan perpotongan sumbu tegak lurus, karena tidak semua konfigurasi mempunyai titik selisih nol.

### 5.4 Jarak ekstrem ke kurva yang memiliki garis singgung

Untuk sebuah kurva sederhana tertutup yang merupakan jejak fungsi kontinu pada interval tertutup berhingga, fungsi jarak kontinu akan memiliki nilai minimum dan maksimum. Pembuktian formal keberadaan melalui kekompakan akan dibahas pada materi limit dan kontinuitas.

Misalkan sekarang titik ekstrem $R$ telah ada, $P\ne R$, dan kurva mempunyai garis singgung reguler di $R$. Lingkaran berpusat $P$ dengan jari-jari $PR$:

- tidak mempunyai titik kurva di bagian dalam apabila $R$ adalah titik jarak minimum;
- tidak mempunyai titik kurva di bagian luar apabila $R$ adalah titik jarak maksimum.

Jika kontak tersebut mempunyai garis singgung bersama (yang perlu dijamin oleh regularitas kurva), garis $PR$ tegak lurus garis singgung lingkaran dan juga garis singgung kurva.

Ini merupakan **kondisi perlu**, bukan jaminan bahwa setiap garis normal menghasilkan ekstrem global. Kurva dapat memiliki beberapa titik normal, yang tidak semuanya merupakan titik terdekat atau terjauh.

Jika $P=R$, jarak minimum nol tetapi vektor $PR$ nol, sehingga arah normal tidak dapat ditentukan melalui ruas itu. Pada kurva dengan titik sudut atau singularitas, garis singgung tunggal mungkin juga tidak ada. Jangan memaksakan kondisi normal pada kasus tersebut.

### 5.5 Diameter dan jarak ekstrem antara dua kurva

Jika dua ujung $R,S$ merupakan diameter (ruas terpanjang) dari kurva tertutup yang reguler, maka untuk titik $S$ tetap, titik $R$ harus memaksimumkan jarak ke $S$; jika tidak, mengganti $R$ akan menghasilkan ruas yang lebih panjang.

Dengan alasan dari bagian sebelumnya, ruas diameter tegak lurus garis singgung pada $R$. Pertukarkan peran $R,S$ untuk memperoleh kondisi di ujung lain.

Demikian pula, jika ruas menghubungkan dua kurva tertutup yang terpisah, dan pasangan ujungnya benar-benar mencapai jarak minimum atau maksimum, setiap ujung dapat dipandang sebagai titik ekstrem jarak ke ujung lainnya. Pada kontak yang reguler dan jarak bukan nol, ruas tersebut normal terhadap kedua kurva.

Sifat ini tidak membuktikan bahwa setiap pasangan normal bersama mencapai nilai ekstrem. Ketika ada beberapa pasangan, bandingkan jarak aktual dan periksa kendala.

### 5.6 Jumlah dan selisih jarak pada kurva: konik sebagai kurva level

Untuk dua fokus $P,Q$ tetap, fungsi $S(R)=PR+QR$ mempunyai kurva level berupa elips nondegenerat jika levelnya lebih besar dari $PQ$. Fungsi $D(R)=PR-QR$ mempunyai level berupa cabang hiperbola nondegenerat jika besar level berada ketat antara nol dan $PQ$.

Jika $R$ mencapai ekstrem pada kurva kendala $C$, kurva kendala tidak menyeberang dari nilai yang lebih rendah ke lebih tinggi melalui titik tersebut. Bila kurva level nondegenerat dan keduanya reguler dengan garis singgung bersama, garis singgung konik di $R$ juga merupakan garis singgung $C$. Sifat refleksi konik kemudian memberi kesamaan besar sudut garis fokus terhadap tangen $C$.

Ini menjelaskan metode geometris ekstremum dengan kurva level. Tetapi kita tidak mengklaim bahwa kondisi kontak selalu berlaku tanpa regularitas, tidak mengklaim semua kontak adalah ekstrem, dan tidak memaksakannya pada level degenerat.

Contoh kegagalan kasus fokus berbeda sisi: ambil kurva lingkaran satuan, fokus $P=(0,0)$ di dalam dan $Q=(3,0)$ di luar. Titik $R=(1,0)$ pada lingkaran memberi $PR+RQ=1+2=3=PQ$, minimum yang mungkin menurut ketaksamaan segitiga. Level ini adalah ruas garis antara fokus, bukan elips nondegenerat. Maka pembuktian garis singgung elips sebelumnya tidak dapat dipakai begitu saja.

Bagian ini menyiapkan cara berpikir optimasi dengan kendala; pembuktian umum tentang kontak melalui turunan dan regularitas tetap merupakan materi lanjutan.

## 6. Evaluasi menyeluruh PC09 (28 soal utama)

Evaluasi berikut mencakup PC09.01–16. Kerjakan dengan representasi yang paling tepat, dan nyatakan syarat saat menggunakan kuadrat, pembagian, transformasi, atau invers.

### Kelompok A — konik metrik dan klasifikasi

**1. Lingkaran melalui tiga titik.**  
Tentukan persamaan lingkaran melalui $(-1,0),(5,0),(-1,8)$, serta pusat dan jari-jarinya. Jelaskan mengapa unik.

**2. Degenerasi lingkaran.**  
Klasifikasikan ketiga himpunan penyelesaian:

```math
x^2+y^2+4x-2y+4=0,\quad
x^2+y^2+4x-2y+5=0,\quad
x^2+y^2+4x-2y+6=0.
```

**3. Parabola fokus–direktriks miring.**  
Temukan persamaan lokus yang berjarak sama dari $(1,1)$ dan garis $x+y=-2$. Gunakan jarak titik ke garis dan buktikan penguadratan sah. Tentukan puncak.

**4. Elips dan fokus.**  
Dua fokus ada di $(0,\pm3)$ dan jumlah jaraknya sepuluh. Tentukan persamaan elips, semisumbu utama dan minor, serta eksentrisitas. Buktikan arah balik bahwa titik yang memenuhi persamaan memang mempunyai jumlah jarak sepuluh.

**5. Hiperbola dan asimtot.**  
Untuk $x^2/16-y^2/25=1$, tentukan fokus, eksentrisitas, dan asimtot. Berikan ambang yang cukup agar beda ordinat terhadap garis asimtot yang cocok kurang dari $0.05$.

**6. Klasifikasi dengan rotasi.**  
Dengan transformasi $U=(x+y)/\sqrt2$, $V=(-x+y)/\sqrt2$, klasifikasikan $4x^2+4y^2-6xy=14$. Tentukan persamaan dalam koordinat baru dan jelaskan bahwa ukuran sumbu harus dibaca di koordinat setelah rotasi.

**7. Klasifikasi degenerat.**  
Klasifikasikan $x^2-y^2=0$, $x^2+y^2=0$, $x^2+y^2=-4$, dan $(x-2)^2=9$. Jelaskan mengapa semuanya bukan konik nondegenerat meskipun merupakan persamaan kuadrat.

### Kelompok B — kerucut dan bola Dandelin

**8. Irisan kerucut dan bidang sederhana.**  
Ambil kerucut ganda $z^2=4(x^2+y^2)$. Klasifikasikan irisan dengan $z=6$, $z=2x+4$, $z=3x+4$, dan $z=0$. Untuk kasus miring, sebutkan bahwa koordinat intrinsik pada bidang perlu memakai arah ortonormal, walaupun tanda kuadrat dapat dibaca dari eliminasi.

**9. Fokus dari dua bola Dandelin.**  
Jelaskan mengapa untuk bidang yang memotong hanya satu bagian kerucut ganda dan menghasilkan elips, jumlah jarak titik irisan ke kedua titik singgung bola Dandelin tetap. Sebutkan alasan ruas garis singgung dari satu titik ke satu bola sama panjang.

**10. Hiperbola dan Dandelin.**  
Untuk bidang yang memotong kedua bagian kerucut, jelaskan perbedaan hubungan panjang ruas generator yang menyebabkan selisih, bukan jumlah, jarak fokus menjadi tetap. Nyatakan mengapa selisih mutlak diperlukan untuk dua cabang.

### Kelompok C — polar dan parameter

**11. Koordinat polar bertanda.**  
Ubah $(r,\theta)=(-6,\pi/3)$ menjadi koordinat Kartesius. Berikan representasi dengan jari-jari positif dan sudut dalam $[0,2\pi)$. Apa yang terjadi pada sudut ketika $r=0$?

**12. Jarak polar.**  
Hitung jarak antara titik berkoordinat polar $(3,\pi/6)$ dan $(5,2\pi/3)$ menggunakan identitas kosinus selisih. Periksa syarat jika jari-jari bertanda dipakai.

**13. Persamaan polar fokus–direktriks.**  
Fokus di asal, direktriks $x=4$, dan eksentrisitas $e=1/2$. Turunkan bentuk $r(\theta)$ dengan $r\ge0$, lalu klasifikasikan koniknya.

**14. Denominator kurva polar dan cabang hiperbola.**  
Pertimbangkan $r=3/(1+2\cos\theta)$ dengan jari-jari bertanda. Tentukan sudut yang harus dilarang. Jelaskan mengapa negatifnya penyebut tidak selalu berarti tidak ada titik jika konvensi jari-jari bertanda dipakai. Apakah koniknya elips, parabola atau hiperbola?

**15. Spiral dan jejak jari-jari bertanda.**  
Untuk $r=\theta$, bandingkan titik pada $\theta=\pi/2$ dan $\theta=-\pi/2$. Apakah keduanya titik yang sama? Apakah kurva memiliki satu periode parameter berhingga? Berikan alasan.

**16. Lingkaran polar dan arah balik.**  
Buktikan $r=4\sin\theta$ ekuivalen sebagai jejak titik dengan lingkaran Kartesius $x^2+y^2=4y$, termasuk titik asal.

**17. Mawar polar.**  
Bandingkan jejak $r=\cos(3\theta)$ dengan $r=\cos(2\theta)$ pada konvensi jari-jari bertanda. Tentukan banyak kelopak masing-masing dan jelaskan bagaimana tanda $r$ memengaruhi pengulangan.

**18. Cardioid dan limaçon.**  
Untuk $r=2+2\cos\theta$ dan $r=1+2\cos\theta$, tentukan nilai minimum serta maksimum jari-jari bertanda, apakah kurva mencapai asal, dan apakah ada bagian dengan $r<0$.

**19. Lemniscate dan Cassini.**  
Untuk dua fokus $(-1,0),(1,0)$, kurva Cassini mensyaratkan hasil kali jarak ke dua fokus sama dengan $b^2$. Turunkan persamaan Kartesius untuk $b=1$ dan jelaskan mengapa penguadratan tidak menciptakan titik tambahan.

**20. Jejak yang sama, traversal berbeda.**  
Bandingkan $\gamma(t)=(\cos t,\sin t)$ pada $[0,2\pi]$ dan $\eta(t)=(\cos2t,\sin2t)$ pada $[0,2\pi]$. Apakah jejak sama? Apakah jumlah putaran, arah dan perubahan posisi terhadap parameter sama?

**21. Menghilangkan parameter tanpa kehilangan batasan.**  
Untuk $\gamma(t)=(t^2,t)$ dengan $-2\le t\le1$, hilangkan parameter dan deskripsikan jejak lengkap serta arah ketika $t$ membesar.

### Kelompok D — beberapa variabel, proyeksi, dan ekstremum

**22. Permukaan dan kurva level.**  
Untuk $f(x,y)=x^2+4y^2$, deskripsikan kurva level $f=0$, $f=4$, dan $f=-1$. Bedakan kurva level dari grafik $z=f(x,y)$.

**23. Lintasan mendekati satu titik.**  
Untuk:

```math
f(x,y)=\frac{xy}{x^2+y^2},\qquad (x,y)\ne(0,0),
```

bandingkan nilai sepanjang lintasan $(t,0)$ dan $(t,t)$ untuk $t\ne0$. Apa yang dapat disimpulkan tentang dugaan nilai pendekatan tunggal di asal?

**24. Pemetaan proyektif 2D.**  
Untuk pemetaan $(x,y)\mapsto(X,Y)$ dengan:

```math
X=\frac{x}{1+x},\qquad Y=\frac{y}{1+x},
```

tentukan domain, citra, dan invers. Beri contoh bahwa garis yang domainnya terputus dapat dipetakan menjadi bagian garis pada bidang tujuan, bukan seluruh garis.

**25. Inversi lingkaran.**  
Gunakan inversi terhadap lingkaran satuan $I(x,y)=(x,y)/(x^2+y^2)$. Buktikan bahwa garis $x=2$ dipetakan menjadi lingkaran berpusat $(1/4,0)$ berjari-jari $1/4$, dengan satu titik dikeluarkan. Periksa arah balik.

**26. Refleksi dengan segmen terbatas.**  
Ambil $P=(0,2)$, $Q=(6,4)$, serta garis pantul $y=0$. Temukan titik minimum bebas dan panjang minimumnya. Jika pantulan hanya diizinkan pada segmen $3\le x\le5$, tentukan titik terbaik dan panjang jalurnya.

**27. Ekstremum luas dan perimeter.**  
Sebuah segitiga mempunyai alas delapan dan jumlah dua kaki sepuluh. Tentukan tinggi dan luas maksimum, lalu perimeter minimum bila luas dipatok pada nilai maksimum itu dan alas tetap. Berikan alasan bentuk optimalnya.

**28. Refleksi fokus dan ekstremum selisih.**  
a. Untuk elips $x^2/16+y^2/7=1$ pada titik $(0,\sqrt7)$, tentukan fokus, garis singgung, dan verifikasi arah pantul dari fokus kiri menuju fokus kanan.  
b. Dua titik $P=(0,1)$ dan $Q=(4,-1)$ berada pada sisi berbeda dari $L:y=0$. Tentukan batas atas terbaik bagi $|PR-QR|$ di sepanjang $L$ dan jelaskan apakah ada maksimum berhingga.

## 7. Empat tantangan opsional

**T1. Irisan silinder dan bola Dandelin.**  
Silinder $x^2+y^2=9$ dipotong bidang $z=x$. Gunakan basis ortonormal pada bidang untuk memperoleh persamaan elips intrinsik, dan jelaskan secara geometris mengapa dua bola dalam silinder yang menyinggung bidang menunjukkan sifat jumlah jarak yang tetap.

**T2. Polar dan asal yang hilang setelah pembagian.**  
Untuk $r=1+\cos\theta$, turunkan persamaan Kartesius berpangkat tanpa akar. Tunjukkan bahwa setiap penyelesaian Kartesius yang dihasilkan memang berada pada jejak polar, termasuk titik asal. Hindari menerima tanda akar yang salah.

**T3. Proyeksi dan sifat metrik.**  
Perlihatkan bahwa pemetaan proyektif yang sah dapat mengubah lingkaran satuan menjadi elips. Jelaskan mengapa sifat persamaan garis atau insidensi tidak cukup untuk menyatakan bahwa fokus, sudut, dan jarak tetap dipertahankan. Bedakan hasil ini dari pembuktian lengkap teorema projektif Pascal/Brianchon.

**T4. Ekstremum jarak ke kurva.**  
Untuk elips $x^2/25+y^2/9=1$, cari jarak minimum dan maksimum terhadap titik asal tanpa kalkulus. Tunjukkan ruas ekstrem normal terhadap elips di titik yang bersesuaian. Kemudian berikan satu contoh kendala yang tidak tertutup di mana batas jarak terdekat tidak tercapai.

## 8. Kunci Kelompok A

### 1. Lingkaran tiga titik

Ruas antara dua titik pertama mendatar, sehingga garis sumbu tegak lurusnya $x=2$. Ruas antara titik pertama dan ketiga vertikal, sehingga garis sumbunya $y=4$. Pusat harus berada di $(2,4)$.

Jari-jari kuadrat $(2-(-1))^2+(4-0)^2=9+16=25$. Jadi:

```math
(x-2)^2+(y-4)^2=25.
```

Ketiga jarak dari pusat sama, dan dua garis sumbu bertemu tepat pada satu titik karena titik awal tidak segaris. Lingkaran unik.

### 2. Tiga kondisi lingkaran

Melengkapi kuadrat pada kedua koordinat memberi $(x+2)^2+(y-1)^2$ dengan ruas kanan satu, nol, dan negatif satu, berturut-turut.

Maka persamaan pertama lingkaran berpusat $(-2,1)$ berjari-jari satu; persamaan kedua satu titik $(-2,1)$; persamaan ketiga lokus kosong.

### 3. Parabola miring

Kesamaan jarak:

```math
\sqrt{(x-1)^2+(y-1)^2}
=\frac{|x+y+2|}{\sqrt2}.
```

Kedua ruas tidak negatif, sehingga penguadratan setara dengan kesamaan awal:

```math
2\bigl((x-1)^2+(y-1)^2\bigr)=(x+y+2)^2.
```

Sederhanakan menjadi $(x-y)^2=8(x+y)$. Dengan membalik langkah aljabar dan mengambil akar utama, setiap penyelesaian ini memenuhi kesamaan jarak.

Kaki fokus pada direktriks adalah $D=(-1,-1)$, sebab perpindahan dari $(1,1)$ menuju titik itu tegak lurus garis $x+y=-2$. Puncak adalah titik tengah $F,D$, yaitu $(0,0)$.

### 4. Elips vertikal

$a=5$, $c=3$, sehingga $b=4$. Persamaan:

```math
\frac{x^2}{16}+\frac{y^2}{25}=1.
```

Sumbu utama vertikal, semisumbu utama lima, minor empat, eksentrisitas $3/5$.

Dari persamaan $|y|\le5$. Hitungan balik jarak menghasilkan kuadrat masing-masing $(5+3y/5)^2$ dan $(5-3y/5)^2$. Kedua bagian sebelum dikuadratkan minimal $5-3=2>0$. Maka jarak sebenarnya adalah $5+3y/5$ dan $5-3y/5$, dengan jumlah sepuluh. Ini membuktikan arah balik tanpa mengambil tanda akar yang salah.

### 5. Hiperbola

Parameter $a=4,b=5$, dan $c=\sqrt{41}$. Fokus $(\pm\sqrt{41},0)$ serta eksentrisitas $\sqrt{41}/4$. Asimtot $y=\pm(5/4)x$.

Batas selisih besar ordinat $ab/|x|=20/|x|$. Supaya kurang dari $0.05$, cukup pilih $|x|>400$.

### 6. Rotasi konik

Dari $x=(U-V)/\sqrt2$, $y=(U+V)/\sqrt2$, diperoleh $x^2+y^2=U^2+V^2$ dan $xy=(U^2-V^2)/2$.

Substitusi:

```math
4(U^2+V^2)-3(U^2-V^2)=14
\quad\Longrightarrow\quad U^2+7V^2=14.
```

Bentuk standarnya $U^2/14+V^2/2=1$. Ini elips, dengan semisumbu $\sqrt{14}$ dan $\sqrt2$ pada arah sumbu $U,V$. Kedua arah adalah koordinat ortonormal hasil rotasi; tidak boleh langsung membaca panjang sumbu dari koefisien $x^2,y^2$ semula yang masih bercampur suku $xy$.

### 7. Kasus degenerat

- $x^2-y^2=0$ ekuivalen dengan $(x-y)(x+y)=0$, dua garis berpotongan $y=x$ dan $y=-x$.
- $x^2+y^2=0$ hanya titik asal.
- $x^2+y^2=-4$ tidak mempunyai titik real.
- $(x-2)^2=9$ memberi $x=5$ atau $x=-1$, tanpa batasan pada $y$: dua garis vertikal sejajar.

Mereka merupakan kasus degenerat dari persamaan kuadrat. Derajat aljabar dua tidak menjamin terbentuk konik mulus nondegenerat.

## 9. Kunci Kelompok B

### 8. Irisan bidang

- $z=6$ memberi $x^2+y^2=9$ di bidang horizontal itu: lingkaran berjari-jari tiga.
- $z=2x+4$ memberi $(2x+4)^2=4(x^2+y^2)$, sehingga $y^2=4x+4$. Suku kuadrat $x$ hilang, dan hasilnya parabola.
- $z=3x+4$ memberi $5x^2+24x+16-4y^2=0$. Setelah melengkapi kuadrat, dua koefisien kuadrat berbeda tanda dan ruas konstan tidak nol, sehingga hiperbola.
- $z=0$ memberi $x^2+y^2=0$, sehingga hanya puncak $(0,0,0)$.

Pada bidang miring $z=mx+B$, parameter $x$ global tidak mengukur jarak sepanjang arah miring secara langsung. Koordinat intrinsik sepanjang arah tersebut dapat menggunakan $u=\sqrt{1+m^2}\,x$ relatif pada titik acuan $(0,0,B)$, sementara koordinat $y$ tetap. Perubahan skala positif itu tidak mengubah tanda koefisien kuadrat, tetapi diperlukan untuk mengukur panjang sumbu yang sesungguhnya.

### 9. Dandelin dan elips

Bola Dandelin masing-masing menyinggung bidang irisan pada fokus $F_1,F_2$ dan permukaan kerucut sepanjang satu lingkaran. Generator melalui titik irisan $P$ menyinggung kedua bola pada titik $Q_1,Q_2$.

Ruas $PF_1$ dan $PQ_1$ adalah dua garis singgung dari titik luar yang sama ke bola pertama. Jika pusat bola $C_1$ dan jari-jarinya $r_1$, kedua segitiga siku-siku dengan hipotenusa $PC_1$ memiliki sisi tegak $r_1$, sehingga panjang ruas tangennya sama. Begitu pula untuk bola kedua.

Pada irisan elips, $P$ berada di antara titik singgung generator $Q_1,Q_2$. Maka:

```math
PF_1+PF_2=PQ_1+PQ_2=Q_1Q_2.
```

Dua lingkaran singgung terletak pada ketinggian tetap di kerucut; panjang antara keduanya di sepanjang generator tetap karena semua generator mempunyai sudut yang sama terhadap sumbu. Jadi jumlah jarak fokus konstan.

### 10. Dandelin dan hiperbola

Untuk bidang yang memotong kedua bagian kerucut, satu bola ditempatkan pada tiap bagian. Pada generator melalui titik irisan di salah satu cabang, titik-titik kontak kedua bola terletak dengan susunan yang membuat $P$ berada di luar ruas penghubung kontak tersebut, bukan di dalam.

Karena panjang dua ruas garis singgung dari $P$ ke satu bola tetap sama, jarak ke fokus setara dengan jarak dari $P$ menuju titik kontak generator yang bersangkutan.

Selisih besar jarak itu menjadi panjang tetap antara kedua kontak generator:

```math
|PF_1-PF_2|=|PQ_1-PQ_2|=Q_1Q_2.
```

Panjang tersebut tidak bergantung pada generator karena ketinggian lingkaran kontak dan kemiringan generator tetap. Pada cabang lain, tanda selisih bertukar karena peran fokus yang lebih dekat bertukar. Nilai mutlak mencakup keduanya.

## 10. Kunci Kelompok C

### 11. Polar bertanda

$x=-6\cos(\pi/3)=-3$ dan $y=-6\sin(\pi/3)=-3\sqrt3$. Untuk radius positif, ganti tanda radius dan tambah sudut $\pi$, sehingga representasi $(6,4\pi/3)$.

Pada $r=0$, semua sudut memberikan titik asal. Maka tidak ada sudut tunggal yang ditentukan oleh titik tersebut.

### 12. Jarak dua titik

Gunakan:

```math
d^2=r_1^2+r_2^2-2r_1r_2\cos(\theta_1-\theta_2).
```

Sudut selisih $\pi/6-2\pi/3=-\pi/2$, kosinus nol. Maka $d^2=9+25=34$ dan $d=\sqrt{34}$.

Formula tetap berlaku untuk radius bertanda apabila $r_i,\theta_i$ benar-benar merupakan pasangan polar dalam konvensi tersebut. Bukti dari koordinat Kartesius menggunakan $x_i=r_i\cos\theta_i$ dan $y_i=r_i\sin\theta_i$ tanpa asumsi $r_i>0$.

### 13. Konik polar

Dengan $r\ge0$, jarak ke fokus asal adalah $r$. Jarak ke garis $x=4$ adalah $|4-r\cos\theta|$. Maka:

```math
r=\frac12|4-r\cos\theta|.
```

Jika $r\cos\theta\ge4$, ruas kanan $(r\cos\theta-4)/2\le(r-4)/2<r$, mustahil. Jadi $4-r\cos\theta>0$. Hilangkan nilai mutlak dengan tanda yang telah diperiksa:

```math
2r=4-r\cos\theta,
\qquad r=\frac{2}{1+\frac12\cos\theta}.
```

Penyebut selalu positif. Eksentrisitas $1/2<1$, sehingga koniknya elips. Arah balik sah karena hasil radius positif dan dengan rumus tersebut $4-r\cos\theta=2r>0$.

### 14. Cabang hiperbola

Penyebut nol ketika $\cos\theta=-1/2$, yaitu $\theta=2\pi/3$ atau $4\pi/3$ modulo $2\pi$. Sudut tersebut dilarang.

Jika penyebut negatif, nilai $r$ negatif. Dalam konvensi bertanda, pasangan itu tetap menunjukkan suatu titik, yaitu pada arah $\theta+\pi$ dengan jarak $|r|$. Menghapus seluruh radius negatif dapat menghapus satu cabang yang seharusnya ada.

Parameter eksentrisitas dua lebih besar dari satu, sehingga bentuknya hiperbola. Untuk verifikasi bahwa kedua cabang benar, ambil $x=r\cos\theta$. Rumus memberi $r+2x=3$, yaitu $r=3-2x$. Karena jarak real ke asal adalah $|r|$, hubungan metriknya $|r|=2|x-3/2|$. Ini syarat fokus–direktriks hiperbola; penyebut nol hanya titik arah tanpa anggota berhingga, bukan bilangan real yang dapat digunakan pada rumus.

### 15. Spiral

Pada $\theta=\pi/2$, $r=\pi/2$ dan koordinat $(0,\pi/2)$. Pada $\theta=-\pi/2$, nilai $r=-\pi/2$ dan sinus sudut negatif satu, sehingga koordinat juga $(0,\pi/2)$.

Jadi dua parameter berbeda dapat menghasilkan titik sama.

Tidak ada periode parameter positif $T$ yang mempertahankan seluruh pemetaan. Jika periodik, khususnya titik pada $\theta=0$ dan $\theta=T$ harus sama. Titik pertama asal, sedangkan jarak hasil pada $T>0$ adalah $|r|=T>0$. Kontradiksi.

### 16. Lingkaran polar

Dari $r=4\sin\theta$, kalikan dengan $r$:

```math
r^2=4r\sin\theta.
```

Maka $x^2+y^2=4y$.

Sebaliknya, ambil titik bukan asal yang memenuhi persamaan Kartesius. Gunakan radius positif $r=\sqrt{x^2+y^2}>0$ dan arah yang sesuai. Persamaan memberi $r^2=4r\sin\theta$; bagi dengan $r$ untuk memperoleh $r=4\sin\theta$.

Pada titik asal, pembagian dengan $r$ tidak sah, tetapi titik itu dipetakan dari $r=0,\theta=0$ yang memenuhi persamaan polar. Jadi kesetaraan jejak lengkap.

### 17. Mawar polar

Untuk $r=\cos3\theta$, radius bertukar tanda jika $\theta$ ditambah $\pi$, sebab $\cos(3\theta+3\pi)=-\cos3\theta$. Arah sinar juga terbalik, sehingga titik Kartesius yang dihasilkan sama. Pola tiga kelopak dapat ditelusuri dari parameter sepanjang interval $\pi$.

Untuk $r=\cos2\theta$, penambahan $\pi$ mempertahankan radius, tetapi membalik arah sinar. Ini menghasilkan titik di kelopak berlawanan, bukan pengulangan titik yang sama secara umum. Empat kelopak diperlukan untuk jejak lengkap pada interval $2\pi$.

Jumlah tiga dan empat juga dapat dilihat dari arah ketika besar radius mencapai satu. Radius negatif memetakan puncak ke arah yang berlawanan.

### 18. Cardioid dan limaçon

Untuk $r=2+2\cos\theta$, nilai radius berada di antara nol dan empat. Nol dicapai saat $\theta=\pi$ modulo $2\pi$, dan tidak ada radius negatif. Ini cardioid dengan cusp pada asal.

Untuk $r=1+2\cos\theta$, radius berada di antara negatif satu dan tiga. Radius nol saat $\cos\theta=-1/2$, dan negatif saat $\cos\theta<-1/2$. Ini limaçon yang memiliki loop dalam karena bagian radius negatif membentangkan titik ke arah berlawanan.

### 19. Lemniscate Cassini

Misalkan $d_-,d_+$ jarak ke $(-1,0),(1,0)$. Kondisi $d_-d_+=1$. Kedua jarak tidak negatif, sehingga penguadratan sah dua arah.

```math
((x+1)^2+y^2)((x-1)^2+y^2)=1.
```

Dengan $s=x^2+y^2$, ruas kiri $(s+1+2x)(s+1-2x)=(s+1)^2-4x^2$.

Maka:

```math
(x^2+y^2)^2=2(x^2-y^2).
```

Ini lemniscate pada kasus Cassini khusus. Untuk arah balik, persamaan terakhir ekuivalen dengan hasil kali kuadrat jarak sama dengan satu. Karena hasil kali jarak sendiri tidak negatif, akar utamanya satu, bukan negatif satu. Tidak ada titik tambahan.

### 20. Jejak dan traversal

Kedua pemetaan mempunyai jejak lingkaran satuan. Pada interval tersebut, $\gamma$ mengelilinginya sekali berlawanan arah jarum jam. $\eta$ mempunyai sudut dari nol sampai $4\pi$, sehingga mengelilinginya dua kali dalam arah sama.

Pada setiap peningkatan parameter yang sama, perubahan sudut $\eta$ dua kali perubahan sudut $\gamma$. Mereka bukan pemetaan identik sebagai fungsi parameter, walaupun jejaknya sama. Jika parameter menandai waktu, jadwal pergerakannya berbeda.

### 21. Eliminasi parameter

Karena $y=t$, maka $x=t^2=y^2$. Batas parameter menjadi $-2\le y\le1$.

Jejaknya hanyalah bagian parabola mendatar $x=y^2$ dengan pembatasan itu. Ketika $t$ meningkat dari $-2$ menuju nol, titik bergerak dari $(4,-2)$ ke asal. Ketika $t$ meningkat dari nol ke satu, titik bergerak ke $(1,1)$. Seluruh parabola tidak ditelusuri.

## 11. Kunci Kelompok D

### 22. Level versus permukaan

Untuk level nol, $x^2+4y^2=0$ memaksa $(0,0)$. Level empat adalah elips $x^2/4+y^2=1$.

Level negatif satu tidak mempunyai titik karena jumlah kuadrat tidak negatif.

Grafik $z=x^2+4y^2$ adalah himpunan titik tiga dimensi dengan tinggi $z$ sesuai masukan $(x,y)$. Kurva level adalah himpunan pasangan masukan pada nilai keluaran tetap. Kurva level empat, misalnya, dapat dipandang sebagai proyeksi irisan grafik dengan bidang horizontal $z=4$.

### 23. Lintasan berbeda

Pada $f(t,0)$, pembilang nol dan penyebut $t^2\ne0$, sehingga nilai nol.

Pada $f(t,t)$, pembilang $t^2$ dan penyebut $2t^2$, sehingga nilai $1/2$.

Kedua lintasan mendekati asal ketika $t$ mendekati nol, tetapi kedua nilai berbeda dan tetap. Karena itu tidak ada satu nilai pendekatan yang dapat memenuhi syarat untuk semua lintasan. Memeriksa hanya satu arah tidak membuktikan keberadaan nilai pendekatan unik dalam beberapa variabel.

### 24. Pemetaan proyektif 2D

Domain adalah semua $(x,y)$ dengan $x\ne-1$. Dari $X=x/(1+x)$:

```math
x=\frac X{1-X}.
```

Penyebut invers harus tidak nol, sehingga $X\ne1$. Kemudian $1+x=1/(1-X)$ dan $Y=y(1-X)$, sehingga $y=Y/(1-X)$.

Inversnya:

```math
(x,y)=\left(\frac X{1-X},\frac Y{1-X}\right),
\qquad X\ne1.
```

Citra tepat seluruh bidang tujuan kecuali garis $X=1$, karena setiap pasangan dengan $X\ne1$ memberikan masukan sah.

Pada garis asal $y=0$, domain mengeluarkan titik $(-1,0)$. Gambar garis tersebut berada pada $Y=0$, tetapi titik $(1,0)$ tidak termasuk citra. Jadi seluruh garis pada bidang tujuan tidak diperoleh dalam chart afin terbatas yang sedang dipakai.

### 25. Inversi lingkaran

Inversi satuan adalah involusi pada bidang tanpa asal: jika $P=(x,y)\ne O$ dan $I(P)=(X,Y)$, maka:

```math
x=\frac X{X^2+Y^2},\qquad
y=\frac Y{X^2+Y^2}.
```

Untuk garis $x=2$, kita mendapat $X=2(X^2+Y^2)$. Susun:

```math
(X-1/4)^2+Y^2=1/16.
```

Ini lingkaran pusat $(1/4,0)$ dan jari-jari $1/4$.

Sebaliknya, setiap titik pada lingkaran yang bukan asal memenuhi $X/(X^2+Y^2)=2$. Inversinya sah dan berada pada garis awal. Titik asal memang terletak pada lingkaran hasil aljabar, tetapi tidak termasuk citra inversi karena tidak ada masukan real sah yang dipetakan ke asal.

### 26. Heron dengan segmen

Refleksi $P$ memberi $P'=(0,-2)$. Ruas menuju $Q=(6,4)$ adalah $(6t,-2+6t)$. Pada garis pantul $y=0$, parameter $t=1/3$ sehingga titik minimum bebas $(2,0)$.

Panjang minimumnya:

```math
d(P',Q)=\sqrt{36+36}=6\sqrt2.
```

Jika segmen hanya mengizinkan $3\le x\le5$, titik minimum bebas di sebelah kiri segmen. Dari konveksitas fungsi jumlah jarak, nilai terkecil pada segmen diperoleh di ujung terdekat, yakni $R=(3,0)$.

Panjang jalur:

```math
PR+RQ=\sqrt{3^2+2^2}+\sqrt{3^2+4^2}
=\sqrt{13}+5.
```

### 27. Ekstremum segitiga

Suku alas $c=8$ dan jumlah kaki $s=10$. Tinggi maksimum:

```math
h=\frac12\sqrt{10^2-8^2}=3.
```

Luas maksimum $A=8(3)/2=12$. Batas diperoleh dari ketaksamaan $s\ge2\sqrt{(c/2)^2+h^2}$, dan kesamaan dicapai segitiga sama kaki.

Jika luas dipatok 12 dan alas delapan, tinggi tetap tiga. Perimeter terkecil diperoleh dengan puncak di sumbu alas, sehingga masing-masing kaki $\sqrt{4^2+3^2}=5$. Perimeter minimum $8+5+5=18$.

### 28. Refleksi fokus dan supremum

a. Pada elips, $a=4,b=\sqrt7,c=3$. Fokus $(-3,0)$ dan $(3,0)$. Titik $R=(0,\sqrt7)$ mempunyai jarak empat ke setiap fokus.

Garis singgung dari rumus aljabar $x_0x/a^2+y_0y/b^2=1$ adalah $y=\sqrt7$. Arah dari fokus kiri ke $R$ adalah $(3,\sqrt7)/4$. Pencerminan terhadap garis mendatar membalik komponen vertikal, memberi $(3,-\sqrt7)/4$, tepat arah dari $R$ menuju fokus kanan.

b. Refleksi $P$ adalah $P'=(0,-1)$, sedangkan $Q=(4,-1)$. Jarak antara $P',Q$ empat. Ketaksamaan segitiga terbalik memberi $|PR-QR|\le4$.

Garis melalui $P',Q$ sejajar dengan $L$ dan berbeda darinya, sehingga tidak ada titik berhingga yang mencapai kesamaan. Dengan rasionalisasi selisih jarak, atau dengan argumen pada bagian 5.2, besar selisih mendekati empat ketika $|x|$ membesar. Jadi supremum empat dan tidak ada maksimum berhingga.

## 12. Pembahasan tantangan

### T1. Elips intrinsik pada bidang

Pada bidang $z=x$, pilih basis satuan $(1,0,1)/\sqrt2$ dan $(0,1,0)$. Titik memiliki bentuk $(u/\sqrt2,v,u/\sqrt2)$. Substitusi ke silinder $x^2+y^2=9$:

```math
\frac{u^2}{2}+v^2=9
\quad\Longleftrightarrow\quad
\frac{u^2}{18}+\frac{v^2}{9}=1.
```

Semisumbu utama $3\sqrt2$, semisumbu minor tiga; panjang diukur di bidang potongan, bukan pada proyeksi horizontal.

Dua bola berjari-jari tiga dapat ditempatkan dalam silinder sehingga menyinggung bidang dari dua sisi. Pusat keduanya berada di sumbu silinder. Untuk titik potong $P$, generator vertikal yang melewati $P$ menyinggung masing-masing bola pada lingkaran horizontal tertentu. Ruas dari $P$ ke fokus pada bidang sama panjang dengan ruas dari $P$ ke titik kontak generator bola yang sama, berdasarkan kesamaan panjang tangen dari satu titik luar.

Karena $P$ berada di antara kedua lingkaran singgung dalam generator tersebut, jumlah dua jarak fokus sama dengan jarak vertikal kedua lingkaran, yang tetap. Maka irisan memenuhi sifat metrik elips.

### T2. Cardioid dan pemeriksaan balik

Untuk $r=1+\cos\theta$, radius tidak negatif. Pada $r>0$, gunakan $\cos\theta=x/r$ lalu kalikan dengan $r$:

```math
r^2=r+x.
```

Dengan $s=x^2+y^2=r^2$, diperoleh $s-x=r\ge0$. Kuadratkan:

```math
\boxed{(x^2+y^2-x)^2=x^2+y^2.}
```

Apakah ada titik yang muncul dari tanda salah?

Ambil titik Kartesius yang memenuhi persamaan kuadrat itu. Jika titik asal, pilih $\theta=\pi$, sehingga $r=1+\cos\pi=0$; titik memang sah.

Jika bukan asal, ambil $r=\sqrt{x^2+y^2}>0$. Persamaan hasil kuadrat memberi $r^2-x=\pm r$. Jika tandanya negatif, maka $x=r^2+r>r$. Ini mustahil karena $|x|\le r$. Jadi harus berlaku $r^2-x=r$.

Bagi dengan $r>0$. Hasilnya $r=1+x/r=1+\cos\theta$, sehingga titik berasal dari kurva polar. Dengan memeriksa tanda, kita membuktikan arah balik lengkap.

### T3. Proyeksi, insidensi, dan jarak

Pilih transformasi linear invertibel $(x,y)\mapsto(X,Y)=(2x,y)$. Ini kasus khusus transformasi proyektif dengan matriks homogen diagonal $(2,1,1)$ dan penyebut satu.

Lingkaran satuan $x^2+y^2=1$ berubah menjadi:

```math
\frac{X^2}{4}+Y^2=1.
```

Bentuknya elips. Transformasi mempertahankan garis dan insidensi karena linear invertibel, tetapi tidak menjaga panjang: perpindahan mendatar sepanjang satu menjadi dua, sementara perpindahan vertikal satu tetap satu. Sudut juga dapat berubah akibat skala anisotropik.

Lingkaran awal memiliki fokus yang berhimpit di pusat menurut interpretasi sebagai elips dengan eksentrisitas nol. Citra pusat tetap pusat, tetapi fokus elips hasil berada di $(\pm\sqrt3,0)$. Jadi sifat metrik fokus tidak dipertahankan secara umum.

Teorema projektif Pascal/Brianchon dan dualitas merupakan sifat insidensi yang jauh lebih khusus daripada kesimpulan contoh ini. Kita tidak memperoleh pembuktiannya hanya dari satu contoh transformasi linear. R7 IV §8 hlm. 201–214 membahas teori tersebut sebagai perluasan projektif; kajian lengkapnya tetap terpisah dari penilaian Precalculus saat ini.

### T4. Jarak ekstrem

Pada elips:

```math
y^2=9\left(1-\frac{x^2}{25}\right).
```

Jarak kuadrat titik ke asal adalah:

```math
x^2+y^2=9+\frac{16}{25}x^2.
```

Karena $0\le x^2\le25$, jarak kuadrat berada antara sembilan dan 25.

Minimum jarak tiga dicapai pada $(0,\pm3)$; maksimum jarak lima dicapai pada $(\pm5,0)$.

Garis singgung pada $(0,\pm3)$ adalah $y=\pm3$, mendatar, sedangkan ruas dari asal vertikal dan normal terhadap garis itu. Pada $(\pm5,0)$ garis singgungnya vertikal $x=\pm5$, sementara ruas dari asal mendatar. Kedua kondisi normal sesuai teori.

Untuk contoh batas yang tidak tercapai, ambil kendala segmen terbuka $(x,0)$ dengan $0<x<1$. Jarak ke asal adalah $x$, yang dapat dibuat positif sekecil apa pun, tetapi tidak pernah nol. Infimumnya nol dan tidak ada minimum.

## 13. Penilaian dan pemulihan

Setiap soal utama bernilai maksimal empat poin. Berikan masing-masing satu poin untuk:

- Menyebut syarat domain, kendala titik, atau konfigurasi geometris secara benar.
- Memilih metode atau representasi yang tepat.
- Memberikan perhitungan atau konstruksi yang benar.
- Memeriksa arah balik, menyatakan kondisi pencapaian, atau menjelaskan alasan geometris yang ditanyakan.

Ada 28 soal utama, sehingga skor maksimal 112. Target penguasaan keseluruhan adalah sedikitnya 90/112 (sekitar 80 persen), disertai kemampuan yang memadai di setiap kelompok.

| Kelompok | Rentang soal | Target minimum |
| --- | --- | --- |
| Konik metrik dan klasifikasi | 1–7 | 21/28 |
| Kerucut dan Dandelin | 8–10 | 9/12 |
| Polar dan parameter | 11–21 | 33/44 |
| Beberapa variabel, proyeksi, ekstremum | 22–28 | 21/28 |

Soal tantangan bukan bagian skor utama.

Jika soal 1–7 masih sulit, ulangi persamaan lokus dua arah, pemeriksaan tanda akar, fokus, dan klasifikasi konik. Untuk soal 8–10, gambar kerucut dengan dua bagian yang jelas, serta ikuti posisi kontak generator sebelum menjumlahkan atau mengurangkan ruas.

Jika soal 11–21 belum dikuasai, lakukan beberapa konversi radius negatif dan teliti asal sebelum membagi dengan $r$. Bedakan fungsi parameter dari jejak yang dihasilkan.

Jika soal 22–28 masih lemah, ulangi batas domain pemetaan, perbedaan lintasan, dan konstruksi pantulan dengan kendala. Khusus ekstremum, jangan menyatakan suatu batas sebagai maksimum atau minimum sebelum menunjukkan titik sah yang mencapainya.

Jangan melanjutkan hanya berdasarkan skor total apabila masih mengulangi kesalahan mendasar berikut:

- mengkuadratkan persamaan tanpa memeriksa arah balik;
- menghapus titik asal atau menambahkannya secara keliru ketika membagi radius;
- memperlakukan semua representasi polar titik sebagai tunggal;
- menyamakan jejak dengan urutan dan jumlah traversal;
- memakai transformasi projektif seolah-olah menjaga metrik Euclidean;
- menyebut supremum atau infimum yang tidak tercapai sebagai maksimum atau minimum;
- menyatakan semua normal atau semua kontak sebagai ekstrem global.

## 14. Atribusi dan batas cakupan

- **R7:** Richard Courant dan Herbert Robbins, direvisi Ian Stewart, *What Is Mathematics?*, edisi kedua, Oxford University Press, 1996. Bab VII §1 hlm. cetak 330–338 (PDF 355–363) telah dibaca melalui OCR dan pemeriksaan visual pada audit sumber, kemudian teks audit diperiksa kembali untuk paket ini. Seluruh keluarga soal maksimum luas dua sisi, refleksi Heron tunggal dan ganda, masalah perimeter/luas segitiga, refleksi fokus, selisih jarak dan kondisi ekstrem jarak pada kurva menjadi dasar bagian 1–5. Syarat pencapaian, segmen terbatas, kasus refleksi berhimpit, dan ketaktercapaian titik nol diberi keterangan eksplisit.
- **R7 IV §8:** hlm. cetak 198–214 (PDF 223–239) telah diperiksa pada audit sumber termasuk Dandelin, konik projektif, dualitas, Pascal/Brianchon dan hiperboloid. Evaluasi ini memakai konsep metrik, irisan konik dan batas sifat metrik pemetaan projektif sesuai lingkup PC09. Materi projektif lanjut dan hiperboloid bergaris ganda **tidak** diklaim selesai oleh evaluasi ini; pendalaman khusus tetap diperlukan.
- **R4:** Michael Spivak, *Calculus*, edisi keempat, Publish or Perish, 2008. Bab 4 Appendices 1–3 hlm. 75–89 (PDF 94–108), dibaca langsung; terutama vektor/determinan, irisan kerucut dan silinder, bola Dandelin, koordinat polar bertanda, persamaan konik polar dan kurva polar. Soal utama dan tantangan dikembangkan kembali dengan data dan pembuktian orisinal.
- **R8:** Serge Lang dan Gene Murrow, *Geometry: A High School Course*, edisi kedua, Springer, 1988. Bab 1–12 telah diaudit lengkap di Basic Math. Ketaksamaan segitiga dengan kasus kesamaan, kongruensi, luas, lingkaran, refleksi, vektor, rotasi dan isometri menjadi prasyarat. Tidak ada klaim locator Basic Math baru.

Istilah ekstremum, minimum, maksimum, refleksi, garis singgung, orientasi dan kurva level dijelaskan sesuai fungsi matematisnya. Definisi turunan, teorema nilai ekstrem formal, bukti regularitas garis singgung umum dan metode optimasi kalkulus tetap berada pada bagian yang relevan. Paket ini menutup evaluasi PC09 tanpa mengklaim penuntasan teori projektif atau diferensial yang lebih lanjut.
