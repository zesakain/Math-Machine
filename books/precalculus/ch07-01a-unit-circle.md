# Bab PC 7.1 A — Sudut berarah dan lingkaran satuan

Pada Basic Math kita mempelajari sudut, kesebangunan segitiga, Teorema Pythagoras, lingkaran, dan rotasi. Sekarang kita menyatukan pengetahuan itu untuk memahami fungsi sinus, kosinus, dan tangen.

Tujuan kita bukan menghafal tabel trigonometri tanpa alasan. Kita akan membangun hubungan antara sudut, panjang busur, posisi titik pada lingkaran, dan perbandingan sisi segitiga. Setelah hubungan itu terbentuk, nilai trigonometri menjadi konsekuensi dari geometri.

## 1. Sudut berarah, derajat, dan radian

**Kredit sumber:** R1, Serge Lang, *Basic Mathematics* (1971), §11.1 hlm. cetak 249–252 (PDF 265–268). R7, Courant–Robbins, revisi Ian Stewart, *What Is Mathematics?* edisi kedua (1996), Bab VI §1 hlm. 273–289 (PDF 298–314), khususnya pembahasan ukuran radian.

Trigonometri, dari akar Yunani *trigonon* (segitiga) dan *metron* (ukuran), mula-mula menghubungkan ukuran sudut dan sisi segitiga. Dalam pendekatan modern, kita dapat menggunakan lingkaran untuk memperluas hubungan itu ke sudut yang tidak terbatas pada segitiga lancip.

### 1.1 Dari besar bukaan ke rotasi

Dua sinar dengan titik pangkal sama membentuk suatu sudut. Jika kita hanya ingin menyatakan besar bukaan yang lebih kecil di antara keduanya, ukuran antara nol dan $180^\circ$ sering memadai.

Tetapi bayangkan roda yang berputar. Setelah satu putaran penuh, arahnya kembali ke arah semula. Apakah itu berarti roda tidak pernah berputar? Tidak. Sudut sebagai rotasi menyimpan informasi arah dan besar perputaran yang telah terjadi.

Kita memilih konvensi berikut ketika melihat bidang koordinat standar, dengan sumbu $x$ positif ke kanan dan sumbu $y$ positif ke atas:

- Sinar awal berada pada sumbu $x$ positif.
- Putaran berlawanan arah jarum jam diberi tanda positif.
- Putaran searah jarum jam diberi tanda negatif.

Sebagai contoh, $90^\circ$ membawa sinar awal ke sumbu $y$ positif. Sudut $-90^\circ$ membawa sinar awal ke sumbu $y$ negatif. Sudut $450^\circ$ sama dengan satu putaran penuh ditambah $90^\circ$, sehingga sinar akhirnya sama dengan sudut $90^\circ$.

Keduanya mempunyai **sudut rotasi** yang berbeda, tetapi sinar akhir yang sama. Trigonometri akan memetakan keduanya ke koordinat lingkaran yang sama.

Konvensi ini harus diperjelas ketika membaca sistem koordinat lain. Di sebagian sistem grafis, sumbu vertikal mengarah ke bawah layar; sebuah rotasi yang terlihat berlawanan orientasi di layar tidak otomatis mengubah definisi standar matematika di sini.

### 1.2 Derajat sebagai pembagian putaran

Sistem derajat membagi satu putaran penuh menjadi 360 bagian sama.

```math
1\text{ putaran}=360^\circ.
```

Dengan demikian seperempat putaran adalah $90^\circ$, setengah putaran $180^\circ$, dan tiga perempat putaran $270^\circ$.

Kata *degree* berkaitan dengan akar Latin *gradus*, langkah atau tingkatan. Riwayat historis pemilihan 360 tidak diperlukan untuk definisinya; dalam matematika kita menggunakan konvensi bahwa setiap derajat mewakili satu dari 360 bagian putaran.

### 1.3 Radian melalui panjang busur

Ambil sebuah lingkaran berpusat di titik sudut, dengan jari-jari $r>0$. Untuk suatu bukaan sudut yang tidak melebihi satu putaran, misalkan panjang busur yang dipilih adalah $s$.

Ukuran radian sudut ditentukan oleh perbandingan:

```math
\boxed{\theta=\frac{s}{r}.}
```

Kata *radian* berhubungan dengan *radius*, yang menelusuri Latin *radius*, jari-jari atau sinar. Ukuran radian berasal dari perbandingan panjang busur terhadap jari-jari, bukan langsung dari panjang busur semata.

Jika jari-jari dilipatgandakan dengan faktor $k>0$ sementara sudut dipertahankan, panjang busur juga dikalikan faktor $k$. Maka rasio tidak berubah:

```math
\frac{ks}{kr}=\frac{s}{r}.
```

Itulah alasan ukuran radian merupakan ukuran sudut yang tidak bergantung pada ukuran lingkaran.

Contoh: sebuah busur panjang enam sentimeter pada lingkaran berjari-jari empat sentimeter mewakili sudut $6/4=3/2$ radian. Jika lingkaran diperbesar tiga kali, panjang busur menjadi 18 cm dan jari-jari 12 cm. Rasio tetap $3/2$.

Radian mempunyai satuan dimensi fisik panjang dibagi panjang, sehingga tak berdimensi, meskipun simbol rad sering ditulis untuk menandai bahwa angka tersebut adalah ukuran sudut.

### 1.4 Satu putaran dan konversi satuan

Keliling lingkaran berjari-jari $r$ adalah $2\pi r$. Maka ukuran radian satu putaran penuh:

```math
\frac{2\pi r}{r}=2\pi.
```

Karena sebelumnya satu putaran didefinisikan $360^\circ$, kita memperoleh:

```math
360^\circ=2\pi\ \text{rad},\qquad
180^\circ=\pi\ \text{rad}.
```

Oleh sebab itu, konversi dilakukan dengan hubungan proporsi:

```math
\theta_{\mathrm{rad}}
=\theta_{\mathrm{deg}}\frac{\pi}{180},
\qquad
\theta_{\mathrm{deg}}
=\theta_{\mathrm{rad}}\frac{180}{\pi}.
```

Contoh konversi $-135^\circ$ ke radian:

```math
-135\frac{\pi}{180}=-\frac{3\pi}{4}.
```

Contoh konversi $7\pi/10$ radian ke derajat:

```math
\frac{7\pi}{10}\frac{180}{\pi}=126.
```

Tanda negatif tetap dipertahankan karena konversi mengubah satuan, bukan arah rotasi.

Kecuali tertulis simbol derajat, angka yang dimasukkan ke fungsi trigonometri dalam bab matematika ini dibaca sebagai radian. $\sin(30)$ tidak sama dengan $\sin(30^\circ)$. Ini bukan perbedaan rumus sinus, melainkan perbedaan besar sudut yang dimasukkan.

### 1.5 Luas sektor dan kesetaraan dua pendekatan radian

Sektor adalah bagian cakram yang dibatasi dua jari-jari dan busur di antaranya. Kata *sektor* menelusuri Latin *secare*, memotong. Luas seluruh cakram adalah $\pi r^2$.

Dalam buku R1, ukuran radian diperkenalkan melalui perbandingan luas sektor terhadap luas cakram. Kita dapat menghubungkannya dengan ukuran melalui busur.

Untuk sudut biasa $0\le\theta\le2\pi$, kedua rasio berikut menyatakan bagian dari satu putaran:

```math
\frac{s}{2\pi r}=\frac{A}{\pi r^2}.
```

Alasan kesamaan ini berasal dari geometri ukuran. Bagi lingkaran menjadi $N$ sektor bersudut sama. Rotasi membawa setiap sektor ke sektor lain, sehingga panjang busurnya sama dan luas sektornya sama. Untuk $j$ bagian dari $N$ bagian, panjang busur dan luas sektor sama-sama mempunyai bagian $j/N$ dari keseluruhan.

Untuk sembarang bukaan, bagian putarannya dapat diapit dengan pembagian rasional $j/N$ dan $(j+1)/N$. Panjang busur dan luas sektor tidak menurun ketika sektor diperbesar. Maka kedua rasio ukurannya terletak di dalam interval yang sama dengan lebar $1/N$ untuk setiap $N$ yang dipilih. Jika kedua rasio berbeda sebesar suatu bilangan positif, pilih $N$ dengan $1/N$ lebih kecil dari selisih itu; kontradiksi. Di sini kita menggunakan sifat keadditifan, monotonisitas, dan invariansi rotasi dari ukuran panjang dan luas yang telah dipelajari.

Karena $s=r\theta$, rasio sektor adalah $\theta/(2\pi)$. Maka:

```math
\boxed{s=r\theta,\qquad
A=\frac12r^2\theta.}
```

Kedua rumus ini menggunakan nilai $\theta$ dalam **radian**.

Jika sudut diberi dalam derajat, gunakan konversi terlebih dahulu atau rumus ekuivalen:

```math
s=\frac{\theta_{\mathrm{deg}}}{360}\,2\pi r,
\qquad
A=\frac{\theta_{\mathrm{deg}}}{360}\,\pi r^2.
```

Contoh: untuk lingkaran berjari-jari enam meter dan sudut $150^\circ$, sudut radian adalah $5\pi/6$. Maka panjang busur $5\pi$ meter dan luas sektor $15\pi$ meter persegi.

Untuk rotasi berarah yang melampaui satu putaran, rumus $r\theta$ dapat dipakai sebagai perpindahan busur bertanda (dan $r|\theta|$ sebagai panjang lintasan total jika gerak selalu dalam arah tersebut). Tetapi sektor biasa dalam satu cakram tidak memiliki luas negatif, dan tidak menjadi lebih luas dari cakram hanya karena roda melewati tempat yang sama kembali. Rumus luas biasa di atas diterapkan pada besar bukaan sektor $0\le\theta\le2\pi$; interpretasi luas yang dihitung berulang harus dinyatakan terpisah.

## 2. Lingkaran satuan, koordinat, dan reduksi sudut

**Kredit sumber:** R1 §§11.1–11.3 hlm. 249–266 (PDF 265–282). R7 VI §1 hlm. 273–289 untuk hubungan fungsi dan representasi grafik.

Lingkaran satuan adalah himpunan semua titik yang berjarak satu dari titik asal:

```math
x^2+y^2=1.
```

Bayangkan sebuah sinar yang mula-mula mengarah ke $(1,0)$. Putar sinar itu sebesar sudut berarah $\theta$. Sinar akhirnya memotong lingkaran satuan pada tepat satu titik.

Kita menamai koordinat titik tersebut:

```math
P_\theta=(\cos\theta,\sin\theta).
```

Dengan kata lain, **kosinus** adalah koordinat mendatar dan **sinus** adalah koordinat vertikal dari titik lingkaran satuan.

Istilah *sinus* memiliki riwayat penamaan melalui penerjemahan tradisi astronomi dan geometri ke Latin; kata Latin *sinus* memiliki makna lekukan. Kata *cosine* merujuk pada sinus sudut komplemen. Riwayat kata membantu kita mengingat hubungan istilah, tetapi definisinya dalam pembahasan ini adalah koordinat tadi. Istilah *tangent* di bagian berikutnya berhubungan dengan Latin *tangere*, menyentuh.

### 2.1 Mengapa jari-jari satu memudahkan?

Ambil titik $Q=(a,b)\ne(0,0)$ pada sinar akhir dari sudut tertentu. Panjang vektor dari asal ke titik itu adalah:

```math
r=\sqrt{a^2+b^2}>0.
```

Bagi kedua koordinat dengan $r$ untuk membuat titik baru pada sinar yang sama:

```math
P=\left(\frac ar,\frac br\right).
```

Karena $(a/r)^2+(b/r)^2=1$, titik $P$ berada pada lingkaran satuan.

Dengan demikian:

```math
\cos\theta=\frac ar,\qquad
\sin\theta=\frac br.
```

Jika kita memilih titik lain pada sinar yang sama, koordinatnya adalah $(ka,kb)$ untuk suatu $k>0$. Panjang vektornya $kr$, sehingga kedua rasio tidak berubah.

Perhatikan syarat $k>0$. Faktor negatif memindahkan titik ke sinar yang berlawanan arah dan umumnya mengubah sinus serta kosinus. Panjang vektor juga selalu tidak negatif, jadi pada faktor negatif kita tidak boleh begitu saja menyederhanakan $\sqrt{k^2}$ menjadi $k$.

Contoh: sinar menuju titik $Q=(-6,8)$ mempunyai panjang sepuluh. Titik pada lingkaran satuan adalah $(-3/5,4/5)$. Jadi kosinus negatif tiga per lima, dan sinus positif empat per lima.

### 2.2 Tanda pada empat kuadran

Gunakan tanda koordinat pada bidang standar.

| Kuadran | Tanda kosinus | Tanda sinus |
| --- | --- | --- |
| I | positif | positif |
| II | negatif | positif |
| III | negatif | negatif |
| IV | positif | negatif |

Jika titik berada tepat pada salah satu sumbu, ia tidak termasuk interior kuadran. Salah satu koordinatnya nol.

Empat titik sumbu yang penting:

| Sudut dalam radian | Koordinat pada lingkaran satuan |
| --- | --- |
| $0$ | $(1,0)$ |
| $\pi/2$ | $(0,1)$ |
| $\pi$ | $(-1,0)$ |
| $3\pi/2$ | $(0,-1)$ |
| $2\pi$ | $(1,0)$ |

Urutan koordinat selalu kosinus kemudian sinus. Ini dapat diingat dengan memeriksa sudut nol: titiknya $(1,0)$, jadi $\cos0=1$ dan $\sin0=0$.

### 2.3 Identitas dari persamaan lingkaran

Karena $P_\theta$ berada pada lingkaran satuan, koordinatnya memenuhi:

```math
\boxed{\cos^2\theta+\sin^2\theta=1.}
```

Notasi $\sin^2\theta$ berarti $(\sin\theta)^2$, bukan $\sin(\theta^2)$. Hal yang sama berlaku bagi kosinus.

Identitas ini berlaku bagi semua sudut real. Ia tidak muncul dari kebetulan tabel nilai, tetapi dari persamaan lingkaran satuan.

Akibatnya $|\sin\theta|\le1$ dan $|\cos\theta|\le1$. Sebagai contoh, tidak mungkin ada sudut real dengan $\sin\theta=5/4$.

Jika $\cos\theta=-4/5$, identitas memberi $\sin^2\theta=9/25$, sehingga $\sin\theta=\pm3/5$. Kedua tanda perlu dipertimbangkan. Jika sudut berada di kuadran II, pilih positif; jika berada di kuadran III, pilih negatif.

### 2.4 Reduksi sudut dan arah yang sama

Karena satu putaran penuh adalah $2\pi$, untuk setiap $\theta\in\mathbb R$ kita dapat menuliskan:

```math
\theta=2\pi k+\phi,\qquad k\in\mathbb Z,\quad
0\le\phi<2\pi.
```

Dengan sifat bagian bulat, pilih $k=\lfloor\theta/(2\pi)\rfloor$. Lalu $\phi=\theta-2\pi k$ berada di selang setengah terbuka yang ditentukan. Nilai $\phi$ tunggal: dua nilai di selang itu tidak dapat berbeda sebesar kelipatan $2\pi$ yang bukan nol.

Rotasi sebanyak $2\pi k$ tidak mengubah sinar akhir. Jadi:

```math
\cos\theta=\cos\phi,\qquad
\sin\theta=\sin\phi.
```

Contoh: $\theta=29\pi/6$. Karena $29\pi/6=4\pi+5\pi/6$, sudut sisanya $5\pi/6$.

Untuk sudut negatif, pilih kelipatan putaran dengan hati-hati. Misalnya:

```math
-\frac{7\pi}4=-2\pi+\frac\pi4.
```

Sinar akhirnya berada di kuadran I, walaupun arah rotasi awal searah jarum jam.

Ini memperkenalkan periodisitas dasar sinus dan kosinus. Pembuktian periode positif terkecil, citra lengkap dan analisis grafik fungsi akan kita dalami pada PC07.04. Di sini kita menggunakan pengulangan $2\pi$ untuk menyederhanakan sudut.

### 2.5 Pencerminan sudut negatif dan rotasi seperempat putaran

Sinar dengan sudut $-\theta$ merupakan pencerminan sinar dengan sudut $\theta$ terhadap sumbu mendatar. Jika koordinat titik pertama adalah $(a,b)$, pencerminan menghasilkan $(a,-b)$.

Maka:

```math
\cos(-\theta)=\cos\theta,\qquad
\sin(-\theta)=-\sin\theta.
```

Kosinus adalah fungsi genap dan sinus fungsi ganjil. Ini bukan dugaan dari gambar gelombang; koordinat pencerminan memberi buktinya.

Jika sinar diputar dengan tambahan $\pi/2$ berlawanan arah jarum jam, titik $(a,b)$ berubah menjadi $(-b,a)$. Ini adalah rotasi seperempat putaran yang telah dipelajari dalam Basic Math.

Akibatnya:

```math
\begin{aligned}
\cos(\theta+\pi/2)&=-\sin\theta,\\
\sin(\theta+\pi/2)&=\cos\theta.
\end{aligned}
```

Rotasi balik menghasilkan pasangan $(b,-a)$, sehingga $\cos(\theta-\pi/2)=\sin\theta$ dan $\sin(\theta-\pi/2)=-\cos\theta$.

Kita belum menurunkan rumus penjumlahan umum. Yang telah kita gunakan hanya rotasi khusus yang koordinatnya diketahui secara langsung.

### 2.6 Koordinat polar sebagai perpanjangan gagasan ini

Titik di bidang dapat dinyatakan menggunakan jarak dari asal dan arah. Inilah **koordinat polar**; kata *polar* berkaitan dengan *pole*, titik kutub atau acuan.

Untuk $r\ge0$, tuliskan:

```math
(x,y)=(r\cos\theta,r\sin\theta).
```

Jika $(x,y)\ne(0,0)$, jaraknya ditentukan secara tunggal sebagai $r=\sqrt{x^2+y^2}$, dan arahnya ditentukan sampai kelipatan $2\pi$.

Contoh: titik $(-2,2\sqrt3)$ mempunyai jarak empat. Kosinus sudutnya $-1/2$ dan sinusnya $\sqrt3/2$. Dari tanda koordinat dan nilai geometris yang akan segera kita turunkan, sudut dalam $[0,2\pi)$ adalah $2\pi/3$.

Jadi satu pilihan koordinat polar adalah $(4,2\pi/3)$. Sudutnya juga boleh ditambah atau dikurangi kelipatan $2\pi$.

Pada titik asal, $r=0$. Setiap sudut memberikan koordinat Kartesius $(0,0)$ melalui rumus di atas, tetapi arah titik asal sendiri tidak unik. Jangan membagi koordinat dengan $r$ ketika $r=0$.

## 3. Nilai eksak dari geometri segitiga

**Kredit sumber:** R1 §§11.2–11.4 hlm. 252–272 (PDF 268–288); akhir hlm. 272 memulai §11.5, yang akan dibahas bersama identitas penjumlahan di domain terkait.

Sinus dan kosinus didefinisikan untuk segala arah, tetapi beberapa nilai eksaknya mudah diperoleh dari segitiga siku-siku yang telah kita kenal.

### 3.1 Sudut lancip dan rasio sisi

Untuk sudut lancip $\theta$ di segitiga siku-siku, sebut panjang sisi yang berada di hadapan sudut sebagai $a$, kaki yang bersebelahan dengannya sebagai $b$, dan hipotenusa sebagai $c$.

Letakkan titik sudut di asal dan kaki bersebelahan pada sumbu mendatar positif. Titik ujung hipotenusa mempunyai koordinat $(b,a)$ dan jarak $c$ dari asal.

Dari definisi sebelumnya:

```math
\sin\theta=\frac ac,\qquad
\cos\theta=\frac bc.
```

Hipotenusa adalah sisi yang berhadapan dengan sudut siku-siku. Kata *hypotenuse* menelusuri istilah Yunani yang berarti sisi yang membentang di bawah sudut. Sisi “berhadapan” dan “bersebelahan” bergantung pada sudut lancip yang sedang ditanyakan, bukan nama tetap untuk kedua kaki.

Jika segitiga diperbesar tanpa mengubah sudut, panjang semua sisi berubah dengan faktor yang sama. Rasio tetap. Inilah hubungan langsung dengan kesebangunan yang sudah kita pelajari.

Untuk sudut di luar kuadran I, panjang sisi segitiga tetap positif, tetapi sinus dan kosinus dapat negatif. Kita menerapkan rasio sisi pada sudut acuan lancip dan mengambil tanda dari kuadran atau koordinat berarah.

### 3.2 Sudut 45 derajat

Ambil segitiga siku-siku sama kaki dengan kedua kaki panjang satu. Kedua sudut lancip sama besar; jumlahnya $90^\circ$, sehingga masing-masing $45^\circ=\pi/4$.

Teorema Pythagoras memberi hipotenusa:

```math
c=\sqrt{1^2+1^2}=\sqrt2.
```

Maka:

```math
\sin(\pi/4)=\cos(\pi/4)=\frac1{\sqrt2}
=\frac{\sqrt2}{2}.
```

Rasionalisasi penyebut terakhir hanya mengubah bentuk ekspresi, bukan nilainya.

### 3.3 Sudut 30 dan 60 derajat

Ambil segitiga sama sisi dengan panjang sisi dua. Tinggi dari satu titik sudut ke titik tengah sisi di hadapannya membaginya menjadi dua segitiga siku-siku yang kongruen. Kaki terpendek panjang satu, hipotenusa panjang dua, dan kaki yang lain:

```math
\sqrt{2^2-1^2}=\sqrt3.
```

Sudut pada puncak yang dibagi dua adalah $30^\circ=\pi/6$; sudut di kaki segitiga yang bukan siku-siku adalah $60^\circ=\pi/3$.

Untuk sudut $30^\circ$, sisi di hadapannya panjang satu dan sisi di sebelah panjang $\sqrt3$. Maka:

```math
\sin(\pi/6)=1/2,\qquad
\cos(\pi/6)=\sqrt3/2.
```

Untuk sudut $60^\circ$, peran kedua kaki bertukar.

```math
\sin(\pi/3)=\sqrt3/2,\qquad
\cos(\pi/3)=1/2.
```

### 3.4 Tabel sudut dasar

Tabel ini meringkas hasil yang telah diturunkan, ditambah nilai pada sumbu.

| Sudut (derajat) | Sudut (radian) | Sinus | Kosinus |
| --- | --- | --- | --- |
| $0^\circ$ | $0$ | $0$ | $1$ |
| $30^\circ$ | $\pi/6$ | $1/2$ | $\sqrt3/2$ |
| $45^\circ$ | $\pi/4$ | $\sqrt2/2$ | $\sqrt2/2$ |
| $60^\circ$ | $\pi/3$ | $\sqrt3/2$ | $1/2$ |
| $90^\circ$ | $\pi/2$ | $1$ | $0$ |

Jangan menghafal urutan tanpa memeriksa sumbu. Ketika sudut bergerak dari nol ke seperempat putaran pada lingkaran satuan, koordinat titik mendatar berpindah dari satu ke nol, dan koordinat vertikal dari nol ke satu. Ini menolong memeriksa apakah sinus dan kosinus tertukar.

### 3.5 Sudut acuan di kuadran lain

**Sudut acuan** adalah besar sudut lancip antara sinar akhir dengan sumbu mendatar terdekat, apabila sinar tidak tepat pada sumbu. Maksudnya, kita mengukur seberapa jauh sinar tersebut dari sumbu $x$ positif atau negatif.

Setelah mereduksi $\theta$ menjadi $\phi\in[0,2\pi)$, sudut acuan $\alpha$ dapat dibentuk sebagai berikut:

| Posisi $\phi$ | Sudut acuan |
| --- | --- |
| Kuadran I | $\phi$ |
| Kuadran II | $\pi-\phi$ |
| Kuadran III | $\phi-\pi$ |
| Kuadran IV | $2\pi-\phi$ |

Untuk sudut tepat sumbu, gunakan nilai koordinat sumbu secara langsung, bukan meminta sudut acuan lancip yang tidak ada.

Pencerminan terhadap sumbu vertikal, mendatar, atau titik asal mempertahankan besar mutlak koordinat. Oleh sebab itu, nilai mutlak sinus dan kosinus dari sudut di kuadran lain sama dengan nilai sinus dan kosinus sudut acuannya.

Contoh: cari sinus dan kosinus $7\pi/6$. Sudut itu berada di kuadran III, dan acuannya $\pi/6$. Kedua koordinat bertanda negatif:

```math
\sin(7\pi/6)=-1/2,\qquad
\cos(7\pi/6)=-\sqrt3/2.
```

Contoh sudut negatif: $-5\pi/4$ direduksi menjadi $3\pi/4$. Ini kuadran II dengan sudut acuan $\pi/4$.

```math
\sin(-5\pi/4)=\sqrt2/2,\qquad
\cos(-5\pi/4)=-\sqrt2/2.
```

Dengan cara ini, lima nilai sudut dasar dan aturan tanda cukup untuk menghasilkan seluruh nilai standar kelipatan $\pi/6$ atau $\pi/4$.

### 3.6 Tabel koordinat standar satu putaran

Berikut gabungan sudut kelipatan $30^\circ$ dan $45^\circ$. Tabel disusun dengan refleksi dari kuadran I, bukan dengan aturan hafalan baru.

| Sudut derajat | Sudut radian | Kosinus | Sinus |
| --- | --- | --- | --- |
| $0^\circ$ | $0$ | $1$ | $0$ |
| $30^\circ$ | $\pi/6$ | $\sqrt3/2$ | $1/2$ |
| $45^\circ$ | $\pi/4$ | $\sqrt2/2$ | $\sqrt2/2$ |
| $60^\circ$ | $\pi/3$ | $1/2$ | $\sqrt3/2$ |
| $90^\circ$ | $\pi/2$ | $0$ | $1$ |
| $120^\circ$ | $2\pi/3$ | $-1/2$ | $\sqrt3/2$ |
| $135^\circ$ | $3\pi/4$ | $-\sqrt2/2$ | $\sqrt2/2$ |
| $150^\circ$ | $5\pi/6$ | $-\sqrt3/2$ | $1/2$ |
| $180^\circ$ | $\pi$ | $-1$ | $0$ |
| $210^\circ$ | $7\pi/6$ | $-\sqrt3/2$ | $-1/2$ |
| $225^\circ$ | $5\pi/4$ | $-\sqrt2/2$ | $-\sqrt2/2$ |
| $240^\circ$ | $4\pi/3$ | $-1/2$ | $-\sqrt3/2$ |
| $270^\circ$ | $3\pi/2$ | $0$ | $-1$ |
| $300^\circ$ | $5\pi/3$ | $1/2$ | $-\sqrt3/2$ |
| $315^\circ$ | $7\pi/4$ | $\sqrt2/2$ | $-\sqrt2/2$ |
| $330^\circ$ | $11\pi/6$ | $\sqrt3/2$ | $-1/2$ |

Pada $360^\circ=2\pi$, hasil kembali ke baris nol. Untuk melatih ingatan, sembunyikan tabel dan rekonstruksi tiap kuadran dari aturan pencerminan.

## 4. Tangen, kemiringan, dan penerapan rasio

**Kredit sumber:** R1 §11.4 hlm. 266–272 (PDF 282–288). Pembahasan seluruh fungsi trigonometri resiprokal dan asimtot tangen akan dilanjutkan pada PC07.05.

### 4.1 Definisi dan masukan yang dilarang

Untuk sudut yang kosinusnya tidak nol:

```math
\boxed{\tan\theta=\frac{\sin\theta}{\cos\theta}.}
```

Jika titik pada sinar akhir adalah $(a,b)$ dengan $a\ne0$, definisi ini menjadi:

```math
\tan\theta=\frac{b/r}{a/r}=\frac ba.
```

Jadi tangen menyatakan rasio antara perpindahan vertikal dan mendatar pada sinar itu.

Ada juga gambaran yang menerangkan nama tangen. Garis vertikal $x=1$ menyentuh lingkaran satuan di $(1,0)$. Jika kita memperpanjang garis melalui asal dengan arah $\theta$ dan kosinusnya tidak nol, garis itu memotong $x=1$ pada titik $(1,\sin\theta/\cos\theta)$. Ordinat titik potong tersebut adalah $\tan\theta$. Pada kuadran dengan kosinus negatif, kita menggunakan garis yang diperpanjang, bukan sinar akhir saja.

Jika $a=0$, sinar akhirnya vertikal dan pembagian oleh koordinat mendatar tidak dapat dilakukan. Pada lingkaran satuan, kosinus nol persis pada sudut $\pi/2$ dan $3\pi/2$ dalam satu putaran. Setelah memperhitungkan semua rotasi penuh, masukan yang dilarang adalah:

```math
\theta=\frac\pi2+k\pi,\qquad k\in\mathbb Z.
```

Tangen tidak bernilai tak hingga pada sudut yang dilarang itu; tangen **tidak terdefinisi** di sana. Perilaku tak terbatas di sekitar sudut tersebut akan dianalisis pada bab grafik.

### 4.2 Rasio pada segitiga dan nilai eksak

Dalam segitiga siku-siku untuk sudut lancip:

```math
\tan\theta=\frac{\text{sisi di hadapan}}{\text{sisi bersebelahan}}.
```

Faktor hipotenusa saling membatalkan ketika sinus dibagi dengan kosinus.

Untuk sudut dasar yang telah kita turunkan:

| $\theta$ | $\tan\theta$ |
| --- | --- |
| $0$ | $0$ |
| $\pi/6$ | $1/\sqrt3=\sqrt3/3$ |
| $\pi/4$ | $1$ |
| $\pi/3$ | $\sqrt3$ |
| $\pi/2$ | tidak terdefinisi |

Di kuadran I dan III, sinus dan kosinus memiliki tanda sama, sehingga tangen positif. Di kuadran II dan IV tandanya berlainan, sehingga tangen negatif.

Contoh: $\tan(5\pi/6)$ berada di kuadran II dengan sudut acuan $\pi/6$, sehingga hasilnya $-\sqrt3/3$.

Rotasi setengah putaran membawa titik $(a,b)$ menjadi $(-a,-b)$. Jika $a\ne0$, rasio $b/a$ tidak berubah. Maka $\tan(\theta+\pi)=\tan\theta$ pada domain yang sah. Ini membantu reduksi sudut tangen; pembuktian periode dasar secara umum akan dilakukan kemudian.

### 4.3 Menentukan sinus dan kosinus dari tangen

Misalkan $\tan\theta=-3/4$. Rasio ini dapat berasal dari titik pada sinar $(4,-3)$ atau titik pada sinar yang berlawanan, $(-4,3)$.

Kedua vektor panjang lima. Maka dua pasangan koordinat satuan yang mungkin:

```math
(\cos\theta,\sin\theta)
=(4/5,-3/5)\quad\text{atau}\quad(-4/5,3/5).
```

Mengapa hanya dua kemungkinan? Tangen menentukan hubungan $\sin\theta=(-3/4)\cos\theta$. Masukkan ke identitas lingkaran satuan:

```math
\cos^2\theta+(9/16)\cos^2\theta=1.
```

Diperoleh $\cos^2\theta=16/25$, sehingga kosinus $\pm4/5$. Untuk setiap pilihannya, sinus dipaksa oleh hubungan rasio.

Jika diketahui sudut berada di kuadran IV, hanya pasangan pertama sah. Informasi kuadran menghilangkan ambiguitas tanda.

### 4.4 Hubungan dengan gradien garis

Sebuah garis tidak vertikal melalui asal mempunyai persamaan $y=mx$. Untuk titik $(a,b)$ di garis dengan $a\ne0$:

```math
m=\frac ba=\tan\theta
```

jika $\theta$ adalah sudut yang dibentuk sinar garis terhadap sumbu mendatar positif.

Kedua sinar yang berlawanan pada garis yang sama memberikan gradien sama, karena kedua koordinat berubah tanda bersama. Garis vertikal tidak memiliki gradien real berhingga dan tangen sudut arahnya tidak terdefinisi.

Untuk garis yang tidak melalui asal, gradien masih dapat dihitung menggunakan perpindahan antara dua titiknya:

```math
m=\frac{y_2-y_1}{x_2-x_1}
```

selama $x_1\ne x_2$. Gunakan vektor perpindahannya sebagai sinar dari asal. Hubungan tangen dan gradien tetap berlaku karena translasi tidak mengubah arah garis.

### 4.5 Menggunakan rasio untuk mengukur jarak

Misalkan pengamat berada 18 meter secara mendatar dari kaki tiang vertikal. Ia mengukur sudut elevasi sebesar $60^\circ$ terhadap puncak tiang. Sudut elevasi adalah besar sudut dari garis mendatar ke arah pandang ke atas.

Jika garis mendatar pengukuran berada 1.5 meter di atas tanah, selisih tinggi antara puncak tiang dan garis mendatar pengamat adalah:

```math
h=18\tan60^\circ=18\sqrt3\,\mathrm m.
```

Maka tinggi tiang terhadap tanah adalah $1.5+18\sqrt3$ meter, dengan asumsi medan mendatar, tiang tegak, dan posisi mata benar.

Perhatikan mengapa kita memakai tangen, bukan sinus. Data 18 meter adalah kaki mendatar, bukan hipotenusa. Jika data yang diberikan justru panjang garis pandang ke puncak, sinus akan langsung menghubungkan hipotenusa tersebut dengan selisih tinggi.

Ini adalah penggunaan penalaran dalam pengukuran: teorema geometri memberi hubungan eksak dalam model, sedangkan hasil nyata tetap bergantung pada akurasi jarak, sudut, dan asumsi bentuk medan.

### 4.6 Pantulan sederhana dan kemiringan

Misalkan titik bergerak dari $(1,2)$ menuju dinding vertikal $x=5$ dengan arah vektor $(2,1)$, lalu memantul secara ideal. Rasio perubahan vertikal terhadap mendatar sebelum pantulan adalah $1/2$.

Selisih mendatar ke dinding empat, sehingga perpindahan vertikal sebelum mencapai dinding dua. Titik pantulnya $(5,4)$.

Pada pantulan ideal terhadap dinding vertikal, komponen arah horizontal membalik tanda, sedangkan komponen vertikal dipertahankan. Arah setelah pantulan dapat ditulis $(-2,1)$. Gradien berubah menjadi $-1/2$.

Sudut datang dan sudut pantul terhadap normal dinding mempunyai besar sama, sesuai geometri refleksi yang telah dipelajari. Contoh ini menunjukkan bahwa tanda tangen membawa informasi arah, bukan hanya perbandingan panjang positif.

## 5. Latihan bertahap

Gunakan nilai eksak bila mungkin. Sudut tanpa simbol derajat dibaca sebagai radian.

### A — ukuran sudut dan sektor

1. Ubah $72^\circ$ ke radian.
2. Ubah $-225^\circ$ ke radian.
3. Ubah $11\pi/9$ radian ke derajat.
4. Ubah $-7\pi/12$ radian ke derajat.
5. Lingkaran berjari-jari delapan sentimeter memiliki busur panjang dua belas sentimeter. Tentukan ukuran sudut radian.
6. Tentukan panjang busur dan luas sektor dari lingkaran berjari-jari enam meter dengan sudut $75^\circ$.
7. Sektor berjari-jari empat meter memiliki luas $8\pi/3$ meter persegi. Tentukan sudut radian dan panjang busurnya.
8. Roda berjari-jari 0.3 meter berotasi searah jarum jam sebesar dua putaran penuh ditambah seperempat putaran. Tentukan rotasi bertanda dalam radian dan panjang lintasan suatu titik di tepinya.
9. Reduksi sudut $17\pi/4$ dan $-13\pi/3$ ke interval $[0,2\pi)$.
10. Jelaskan mengapa perbandingan $s/r$ tidak berubah ketika lingkaran diperbesar dengan faktor positif.

### B — koordinat, tanda, dan sudut acuan

11. Tentukan sinus dan kosinus dari sinar yang melewati $(8,-15)$.
12. Tentukan sinus dan kosinus dari sinar yang melewati $(-5,-12)$.
13. Tentukan kuadran dari sudut $23\pi/6$.
14. Tentukan sudut acuan dan kuadran bagi $-19\pi/6$.
15. Jika $\sin\theta=-5/13$ dan sudut berada di kuadran IV, tentukan $\cos\theta$.
16. Jika $\cos\theta=3/5$ tanpa informasi kuadran, tentukan seluruh kemungkinan sinus.
17. Buktikan $\sin(-\theta)=-\sin\theta$ dari pencerminan titik lingkaran satuan.
18. Jika $\cos\theta=4/7$ dan $\sin\theta=\sqrt{33}/7$, tentukan pasangan $(\cos(\theta+\pi/2),\sin(\theta+\pi/2))$.
19. Ubah koordinat polar $(6,5\pi/6)$ menjadi koordinat Kartesius.
20. Tentukan koordinat polar dari titik $(-3,-3\sqrt3)$ dengan $0\le\theta<2\pi$. Mengapa koordinat polar titik asal tidak menentukan satu arah tunggal?

### C — nilai eksak dan tangen

21. Tentukan $(\cos\theta,\sin\theta)$ untuk $\theta=2\pi/3$.
22. Tentukan sinus dan kosinus $-11\pi/6$.
23. Tentukan sinus dan kosinus $15\pi/4$.
24. Tentukan nilai tangen $7\pi/6$.
25. Tentukan nilai tangen $-3\pi/4$.
26. Apakah $\tan(5\pi/2)$ terdefinisi? Jelaskan.
27. Jika $\tan\theta=2/5$ dan sudut kuadran III, tentukan sinus dan kosinus.
28. Jika $\tan\theta=-1/\sqrt3$ tanpa informasi kuadran, tentukan seluruh kemungkinan pasangan kosinus dan sinus.
29. Buktikan $\tan(\theta+\pi)=\tan\theta$ menggunakan rotasi setengah putaran dan sebutkan syarat domainnya.
30. Buktikan bahwa $\tan(-\theta)=-\tan\theta$ pada masukan yang sah.

### D — penerapan

31. Segitiga siku-siku memiliki hipotenusa 26 dan sisi berhadapan suatu sudut lancip sepanjang sepuluh. Tentukan sisi lain serta sinus, kosinus, dan tangen sudut tersebut.
32. Seorang pengamat berada sejauh 24 meter mendatar dari kaki pohon, dengan tinggi mata 1.6 meter. Sudut elevasi ke pucuk adalah $45^\circ$. Tentukan tinggi pohon dalam asumsi medan mendatar.
33. Jarak mendatar sebuah kamera ke titik tepat di bawah benda di udara adalah 12 meter. Sudut elevasinya $30^\circ$. Tentukan tinggi benda di atas kamera dan panjang garis pandangnya.
34. Garis melalui $(2,5)$ dan $(8,2)$. Tentukan gradien dan tangen sudut arah garis dari titik pertama ke kedua. Sudut itu termasuk kuadran apa?
35. Titik bergerak dari $(0,1)$ menuju dinding vertikal $x=6$ dengan arah $(3,2)$. Tentukan titik pantul dan gradien arah sebelum serta setelah pantulan ideal.
36. Seorang teman menyatakan $\sin\theta=0.8$ maka pasti $\cos\theta=0.6$. Jelaskan apa yang salah dan beri kuadran untuk setiap kemungkinan yang benar.

## 6. Pembahasan latihan

### A

1. $72\pi/180=2\pi/5$ radian.
2. $-225\pi/180=-5\pi/4$ radian.
3. $(11\pi/9)(180/\pi)=220^\circ$.
4. $(-7\pi/12)(180/\pi)=-105^\circ$.
5. $\theta=s/r=12/8=3/2$ radian.
6. Sudut radian $75\pi/180=5\pi/12$. Busur $6(5\pi/12)=5\pi/2$ meter. Luas sektor $(1/2)6^2(5\pi/12)=15\pi/2$ meter persegi.
7. Dari $A=r^2\theta/2$, $8\pi/3=8\theta$, sehingga $\theta=\pi/3$. Panjang busur $4\pi/3$ meter.
8. Rotasi sebesar $-(4\pi+\pi/2)=-9\pi/2$ radian. Panjang lintasan $0.3(9\pi/2)=1.35\pi$ meter. Besar lintasan tidak negatif, walaupun orientasi rotasi negatif.
9. $17\pi/4=4\pi+\pi/4$. Untuk sudut kedua, $-13\pi/3=-6\pi+5\pi/3$, sehingga sisa $5\pi/3$.
10. Jika faktor pembesaran $k>0$, panjang busur dan jari-jari sama-sama dikalikan $k$. Rasio baru $ks/(kr)=s/r$, karena $kr>0$.

### B

11. Panjang vektor $\sqrt{64+225}=17$. Kosinus $8/17$, sinus $-15/17$.
12. Panjang vektor 13. Kosinus $-5/13$ dan sinus $-12/13$.
13. $23\pi/6=2\pi+11\pi/6$. Sudut sisanya di kuadran IV.
14. $-19\pi/6=-4\pi+5\pi/6$. Kuadran II; sudut acuan $\pi-5\pi/6=\pi/6$.
15. Dari identitas, $\cos^2\theta=1-25/169=144/169$. Kuadran IV memberi kosinus positif, sehingga $\cos\theta=12/13$.
16. $\sin^2\theta=1-9/25=16/25$, sehingga $\sin\theta=\pm4/5$. Kosinus positif memungkinkan kuadran I atau IV.
17. Titik dengan sudut $-\theta$ adalah hasil pencerminan $(\cos\theta,\sin\theta)$ pada sumbu mendatar. Koordinat vertikal menjadi $-\sin\theta$. Itu tepat definisi sinus sudut baru.
18. Rotasi seperempat putaran mengubah pasangan $(a,b)$ menjadi $(-b,a)$. Hasil $(-\sqrt{33}/7,4/7)$.
19. $x=6(-\sqrt3/2)=-3\sqrt3$, $y=6(1/2)=3$. Jadi $(-3\sqrt3,3)$.
20. Jarak $r=\sqrt{9+27}=6$. Koordinat satuannya $(-1/2,-\sqrt3/2)$, sehingga $\theta=4\pi/3$. Koordinat polar yang diminta $(6,4\pi/3)$. Titik asal mempunyai $r=0$; setiap $\theta$ menghasilkan titik yang sama, sehingga tidak ada arah tunggal.

### C

21. Kuadran II dengan acuan $\pi/3$. Pasangan kosinus, sinus adalah $(-1/2,\sqrt3/2)$.
22. $-11\pi/6=-2\pi+\pi/6$. Sinus $1/2$ dan kosinus $\sqrt3/2$.
23. $15\pi/4=2\pi+7\pi/4$. Sudut sisa di kuadran IV, sehingga sinus $-\sqrt2/2$ dan kosinus $\sqrt2/2$.
24. Sudut acuan $\pi/6$ dan kuadran III memberi tangen positif, sehingga $\sqrt3/3$.
25. $-3\pi/4=-\pi+\pi/4$; tangen sama dengan tangen $\pi/4$, yaitu satu.
26. $5\pi/2=\pi/2+2\pi$. Pada sinar vertikal tersebut kosinus nol, sehingga tangen tidak terdefinisi.
27. Pada kuadran III, kedua koordinat negatif dengan rasio sinus terhadap kosinus $2/5$. Gunakan arah $(-5,-2)$ yang panjangnya $\sqrt{29}$. Kosinus $-5/\sqrt{29}$ dan sinus $-2/\sqrt{29}$.
28. Rasio negatif memberi kuadran II atau IV. Arah yang dapat dipakai adalah $(-\sqrt3,1)$ dan $(\sqrt3,-1)$, dengan panjang dua. Pasangannya $(-\sqrt3/2,1/2)$ atau $(\sqrt3/2,-1/2)$.
29. Rotasi $\pi$ membawa $(a,b)$ ke $(-a,-b)$. Rasio $(-b)/(-a)=b/a$. Syaratnya $a\ne0$, yakni $\theta\ne\pi/2+k\pi$; setelah rotasi penyebut juga tidak nol.
30. Pencerminan sudut negatif memberi sinus berlawanan tanda dan kosinus sama. Maka $\tan(-\theta)=(-\sin\theta)/\cos\theta=-\tan\theta$ selama $\cos\theta\ne0$.

### D

31. Sisi kaki lain $\sqrt{26^2-10^2}=24$. Sinus $10/26=5/13$, kosinus $24/26=12/13$, tangen $10/24=5/12$.
32. Selisih vertikal antara pucuk dan garis mendatar mata $24\tan45^\circ=24$ meter. Tambahkan tinggi mata: tinggi pohon $25.6$ meter.
33. Tinggi di atas kamera $12\tan30^\circ=4\sqrt3$ meter. Jika garis pandang panjang $d$, maka $\cos30^\circ=12/d$, sehingga $d=24/\sqrt3=8\sqrt3$ meter.
34. Perpindahan $(6,-3)$ berada di kuadran IV. Gradien $-3/6=-1/2$, yang sama dengan tangen sudut arahnya.
35. Perpindahan mendatar menuju dinding enam. Dengan gradien $2/3$, perpindahan vertikal empat, sehingga titik pantul $(6,5)$. Arah sebelum pantulan $(3,2)$ memberi gradien $2/3$; setelah pantulan vertikal, arah $(-3,2)$ memberi $-2/3$.
36. Identitas memberi $\cos^2\theta=1-0.64=0.36$, jadi $\cos\theta=\pm0.6$. Sinus positif memungkinkan kuadran I, ketika kosinus positif, atau kuadran II, ketika kosinus negatif. Tanpa informasi sisi sumbu vertikal, kedua kemungkinan sah.

## 7. Evaluasi mandiri PC 7.1 A

1. Ubah $-315^\circ$ ke radian, kemudian reduksi ke interval $[0,2\pi)$.
2. Lingkaran berjari-jari sembilan sentimeter mempunyai sektor $2\pi/3$ radian. Hitung panjang busur dan luas sektor.
3. Buktikan bahwa konversi radian ke panjang busur tidak bergantung pada ukuran lingkaran apabila sudut dipertahankan. Jelaskan satuan ukuran radian.
4. Dari titik $(-9,12)$ pada sinar akhir, hitung sinus dan kosinus. Buktikan jika titik tersebut diperbesar tiga kali hasil rasio tetap.
5. Tentukan nilai sinus, kosinus, dan tangen untuk $-7\pi/6$.
6. Tentukan pasangan kosinus dan sinus bagi $23\pi/4$. Tunjukkan reduksi sudut.
7. Jika $\tan\theta=4/3$ dan $\sin\theta<0$, tentukan sinus dan kosinus. Jelaskan mengapa hanya satu pasangan sah.
8. Ubah $(r,\theta)=(8,7\pi/6)$ menjadi koordinat Kartesius.
9. Suatu garis menuju titik yang lebih tinggi 15 meter dan berpindah mendatar 20 meter ke kanan. Jika panjang awal posisi ke titik akhir diketahui hanya dari dua perpindahan ini, hitung panjang vektor, sinus, kosinus dan tangen sudut arah.
10. Sebuah tiang berdiri di medan mendatar. Pengamat berada 10 meter dari kaki tiang, dengan mata satu meter di atas tanah. Sudut elevasi ke puncak $60^\circ$. Tentukan tinggi tiang dan sebutkan asumsi geometris yang diperlukan.

## 8. Kunci evaluasi dan gerbang penguasaan

1. $-315\pi/180=-7\pi/4$ radian. Tambahkan $2\pi$, sehingga sisa $\pi/4$.
2. Panjang busur $9(2\pi/3)=6\pi$ sentimeter. Luas sektor $(1/2)81(2\pi/3)=27\pi$ sentimeter persegi.
3. Perbesar lingkaran dengan faktor $k>0$. Panjang busur menjadi $ks$, jari-jari $kr$. Karena $ks/(kr)=s/r$, ukuran sudut tidak berubah. Radian adalah rasio panjang terhadap panjang, sehingga tak berdimensi; simbol rad menunjukkan jenis besaran sudut.
4. Panjang vektor $\sqrt{81+144}=15$. Kosinus $-9/15=-3/5$, sinus $12/15=4/5$. Setelah pembesaran, koordinat $(-27,36)$ dan panjang 45, sehingga rasio tetap $-3/5,4/5$.
5. $-7\pi/6=-2\pi+5\pi/6$. Kuadran II, acuan $\pi/6$. Sinus $1/2$, kosinus $-\sqrt3/2$, dan tangen $-\sqrt3/3$.
6. $23\pi/4=4\pi+7\pi/4$. Kuadran IV dengan acuan $\pi/4$, sehingga pasangan kosinus, sinus $(\sqrt2/2,-\sqrt2/2)$.
7. Tangen positif membuat tanda sinus dan kosinus sama. Karena sinus negatif, keduanya negatif dan sudut di kuadran III. Gunakan vektor $(-3,-4)$ yang panjang lima: kosinus $-3/5$, sinus $-4/5$. Pasangan berlawanan tanda bersama akan mempunyai sinus positif dan gagal memenuhi syarat.
8. Koordinat $x=8(-\sqrt3/2)=-4\sqrt3$, $y=8(-1/2)=-4$. Jadi $(-4\sqrt3,-4)$.
9. Vektor $(20,15)$ panjangnya $\sqrt{400+225}=25$ meter. Sinus $15/25=3/5$, kosinus $20/25=4/5$, tangen $15/20=3/4$.
10. Selisih tinggi dari mata adalah $10\tan60^\circ=10\sqrt3$ meter. Tinggi tiang $1+10\sqrt3$ meter. Perlu asumsi tiang vertikal, garis dari mata sejajar tanah mendatar, jarak 10 meter diukur secara mendatar, dan sudut diukur dari garis horizontal mata.

Gerbang penguasaan:

- Dapat membedakan sudut rotasi dari sinar akhir serta menjelaskan tanda arah.
- Dapat mengubah derajat menjadi radian dan menggunakan rumus busur serta luas sektor dengan satuan yang benar.
- Dapat menjelaskan mengapa koordinat dinormalisasi untuk membuat lingkaran satuan, serta membuktikan identitas dasar.
- Dapat mereduksi sudut negatif dan sudut besar, menentukan tanda kuadran, dan memperoleh nilai eksak tanpa kalkulator.
- Dapat mengenali kapan tangen tidak terdefinisi atau kapan informasi kuadran masih diperlukan.
- Dapat memilih rasio segitiga yang sesuai dengan jenis pengukuran dan menyebut asumsi geometrisnya.

Jika belum dapat menjelaskan alasan tersebut meskipun jawaban numerik benar, ulangi bagian terkait. Bab selanjutnya akan meneliti grafik fungsi trigonometri dan sifat periodisitasnya secara lebih sistematis.

## 9. Atribusi dan batas cakupan

- **R1:** Serge Lang, *Basic Mathematics*, Addison-Wesley, 1971. Bab 11 §§1–4, hlm. cetak 249–272 (PDF 265–288), dibaca langsung. Dasar radian, sektor, lingkaran satuan, normalisasi, sudut negatif, koordinat polar, nilai eksak, dan tangen menjadi rujukan. Penjelasan, contoh pengukuran, latihan, tabel nilai turunan, dan pembuktiannya disusun orisinal. Hlm. 272 juga memuat awal §11.5 tentang rumus penjumlahan, yang tetap memiliki checkpoint terpisah.
- **R7:** Richard Courant dan Herbert Robbins, revisi Ian Stewart, *What Is Mathematics?*, edisi kedua, Oxford University Press, 1996. VI §1 hlm. cetak 273–289 (PDF 298–314), telah dibaca melalui OCR dan pemeriksaan visual. Ukuran radian dan pemahaman representasi fungsi menjadi sumber tambahan.
- Fondasi Basic Math mengenai sudut, panjang dan luas lingkaran, kesebangunan, jarak koordinat, rotasi serta refleksi digunakan sebagai pengetahuan prasyarat. Bab ini tidak menyatakan adanya locator Basic Math baru.
- Riwayat istilah geometri dan ukuran merujuk register etimologi yang telah dibangun pada Basic Math. Definisi teknis dan bukti matematis tetap dipisahkan dari asal leksikal.

Grafik sinus dan kosinus, periode dasar, fungsi resiprokal, asimtot tangen, serta rumus penjumlahan dan selisih umum tidak diselesaikan oleh bab ini. Kita telah membangun landasan koordinat dan nilai yang akan diperlukan untuk menurunkannya pada bagian-bagian berikutnya.
