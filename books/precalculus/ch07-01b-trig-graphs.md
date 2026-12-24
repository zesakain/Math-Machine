# Bab PC 7.1 B — Grafik enam fungsi trigonometri dan struktur periodik

> **Pertanyaan utama:** mengapa grafik sinus dan kosinus berulang secara teratur, sedangkan tangen dan fungsi kebalikan nilai dapat membesar tanpa batas dekat sudut tertentu?

Dalam Basic Math dan bagian awal PC 7.1 kita sudah mengenal lingkaran satuan, sudut berarah, serta perbandingan sisi segitiga siku-siku. Sekarang kita akan memperlakukan sinus, kosinus, tangen, kotangen, sekan dan kosekan sebagai fungsi real.

Fokus kita adalah domain, jangkauan, titik nol, simetri, interval perubahan, periode positif terkecil, dan asimtot. Kita belum menggunakan turunan. Transformasi amplitudo, skala frekuensi, fase, dan translasi vertikal akan memperoleh pembahasan tersendiri pada bagian berikutnya.

## 1. Hubungan lingkaran satuan dengan grafik sinus dan kosinus

### 1.1 Dua fungsi berasal dari satu titik

Ingat bahwa untuk sudut berarah $x$ radian, titik pada lingkaran satuan yang dicapai dengan berputar dari $(1,0)$ adalah

```math
P(x)=(\cos x,\sin x).
```

Sudut positif berputar berlawanan arah jarum jam, sedangkan sudut negatif mengikuti arah jarum jam. Satu putaran penuh adalah $2\pi$ radian.

Jika sebuah sinar dari titik asal melalui titik $(u,v)\ne(0,0)$, jaraknya dari asal adalah $\rho=\sqrt{u^2+v^2}$. Maka

```math
\cos x=\frac u{\rho},
\qquad \sin x=\frac v{\rho}.
```

Mengganti $(u,v)$ dengan $(cu,cv)$ untuk $c>0$ tidak mengubah perbandingan. Karena itulah sinar, bukan pilihan jarak tertentu, menentukan sinus dan kosinus.

Kata sinus berakar melalui Latin *sinus*, lengkungan atau lipatan, dengan sejarah transliterasi istilah India dan Arab. Kosinus diturunkan dari *complementi sinus*, sinus bagi sudut komplemen. Istilah tersebut berguna sebagai pengingat, tetapi definisi yang kita pakai tetap koordinat pada lingkaran satuan.

Grafik sinus bukan gambar lingkaran satuan. Grafik sinus adalah himpunan pasangan $(x,\sin x)$, dengan koordinat mendatar menyatakan sudut yang telah ditempuh. Lingkaran satuan merupakan alat untuk menentukan koordinat vertikal grafik.

### 1.2 Domain dan jangkauan

Setiap real $x$ dapat direduksi menjadi sudut yang berada di $[0,2\pi)$ dengan mengurangi kelipatan bulat $2\pi$. Karena setiap sudut dalam interval itu menentukan satu titik lingkaran, sinus dan kosinus terdefinisi untuk semua bilangan real.

Dari persamaan lingkaran,

```math
\cos^2 x+\sin^2 x=1.
```

Kita mengerti bahwa kedua koordinat memiliki besar paling tinggi 1. Maka jangkauan keduanya merupakan bagian dari $[-1,1]$.

Untuk membuktikan bahwa seluruh interval tersebut benar-benar tercapai, ambil sembarang $y\in[-1,1]$. Titik

```math
\left(\sqrt{1-y^2},y\right)
```

terletak di lingkaran satuan. Terdapat sudut berarah $x$ yang sesuai dengan titik itu. Maka $\sin x=y$.

Demikian pula, titik $(y,\sqrt{1-y^2})$ menunjukkan adanya sudut dengan $\cos x=y$. Dengan demikian:

```math
\operatorname{dom}(\sin)=\operatorname{dom}(\cos)=\mathbb R,
\qquad
\operatorname{range}(\sin)=\operatorname{range}(\cos)=[-1,1].
```

Pernyataan ini menggunakan fakta geometris bahwa setiap titik lingkaran satuan dapat dinyatakan oleh sudut berarah. Kita tidak hanya memperkirakan range dari sketsa.

### 1.3 Titik-titik penting dan tanda

Gunakan lingkaran satuan untuk memperoleh tabel orientasi:

| Sudut $x$ | $\sin x$ | $\cos x$ |
| ---: | ---: | ---: |
| $0$ | $0$ | $1$ |
| $\pi/6$ | $1/2$ | $\sqrt3/2$ |
| $\pi/4$ | $\sqrt2/2$ | $\sqrt2/2$ |
| $\pi/3$ | $\sqrt3/2$ | $1/2$ |
| $\pi/2$ | $1$ | $0$ |
| $2\pi/3$ | $\sqrt3/2$ | $-1/2$ |
| $\pi$ | $0$ | $-1$ |
| $3\pi/2$ | $-1$ | $0$ |
| $2\pi$ | $0$ | $1$ |

Untuk setiap kelipatan penuh $2\pi$, titik lingkaran sama. Jadi tabel dapat digeser dengan kelipatan putaran penuh untuk memperoleh sudut lain.

Di kuadran pertama kedua koordinat positif. Di kuadran kedua koordinat horizontal negatif dan vertikal positif. Di kuadran ketiga keduanya negatif. Di kuadran keempat horizontal positif, vertikal negatif.

Dengan demikian:

| Interval | Tanda sinus | Tanda kosinus |
| --- | --- | --- |
| $(0,\pi/2)$ | positif | positif |
| $(\pi/2,\pi)$ | positif | negatif |
| $(\pi,3\pi/2)$ | negatif | negatif |
| $(3\pi/2,2\pi)$ | negatif | positif |

Pada batas, periksa tabel. Misalnya di $\pi/2$ sinus bukan positif atau negatif secara sembarangan; nilainya tepat 1, dan kosinus tepat nol.

### 1.4 Seluruh titik nol dan ekstremum

Sinus bernilai nol tepat ketika titik lingkaran berada di sumbu horizontal. Itu hanya terjadi di $(1,0)$ dan $(-1,0)$ dalam satu putaran.

Maka

```math
\sin x=0 \iff x=n\pi,\quad n\in\mathbb Z.
```

Kosinus bernilai nol tepat ketika titik berada di sumbu vertikal, sehingga

```math
\cos x=0\iff x=\frac\pi2+n\pi,\quad n\in\mathbb Z.
```

Ekstremum global sinus dan kosinus adalah 1 dan $-1$. Masukan yang mencapainya:

```math
\begin{aligned}
\sin x=1 &\iff x=\pi/2+2n\pi,\\
\sin x=-1 &\iff x=3\pi/2+2n\pi,\\
\cos x=1 &\iff x=2n\pi,\\
\cos x=-1 &\iff x=\pi+2n\pi,
\end{aligned}
\qquad n\in\mathbb Z.
```

Daftar ini lengkap karena hanya empat titik kardinal lingkaran satuan memiliki salah satu koordinat bernilai $\pm1$.

### 1.5 Naik dan turun tanpa turunan

Kita dapat membuktikan perubahan monoton secara geometris. Pada busur atas lingkaran dari sudut 0 sampai $\pi$, koordinat horizontal menurun ketat ketika sudut bertambah. Salah satu penjelasannya: setiap garis vertikal melalui absis dalam $[-1,1]$ berpotongan tepat sekali dengan busur atas, dan perpindahan sudut dari titik paling kanan ke titik paling kiri melewati titik-titik tersebut secara berurutan.

Di kuadran pertama, bila absis positif berkurang, ordinat positif $\sqrt{1-u^2}$ meningkat. Di kuadran kedua, saat absis bergerak dari 0 menuju $-1$, ordinat positif $\sqrt{1-u^2}$ menurun.

Di kuadran ketiga, absis meningkat dari $-1$ menuju 0 dan ordinat negatif $-\sqrt{1-u^2}$ menurun dari 0 menuju $-1$. Di kuadran keempat, absis meningkat dari 0 menuju 1 dan ordinat negatif naik menuju 0.

Kita dapat menuliskan fakta ini secara aljabar memakai identitas selisih. Dari rumus penjumlahan sudut yang telah dibuktikan pada Basic Math (PC 8 akan memperdalam identitas ini), diperoleh:

```math
\sin v-\sin u=2\cos\frac{u+v}{2}\sin\frac{v-u}{2},
```

```math
\cos v-\cos u=-2\sin\frac{u+v}{2}\sin\frac{v-u}{2}.
```

Jika $-\pi/2\le u<v\le\pi/2$, maka $\cos((u+v)/2)>0$ dan $\sin((v-u)/2)>0$. Jadi $\sin v>\sin u$.

Jika $\pi/2\le u<v\le3\pi/2$, faktor kosinus pada ruas kanan negatif sedangkan faktor sinus positif. Maka $\sin v<\sin u$.

Untuk $0\le u<v\le\pi$, faktor-faktor sinus dalam identitas kedua positif, sehingga kosinus turun ketat. Untuk $-\pi\le u<v\le0$, faktor pertama negatif dan kedua positif, sehingga kosinus naik ketat.

Dengan periodisitas putaran penuh, kita memperoleh seluruh interval monoton utama:

| Fungsi | Naik ketat | Turun ketat |
| --- | --- | --- |
| Sinus | $[-\pi/2+2n\pi,\pi/2+2n\pi]$ | $[\pi/2+2n\pi,3\pi/2+2n\pi]$ |
| Kosinus | $[-\pi+2n\pi,2n\pi]$ | $[2n\pi,\pi+2n\pi]$ |

Di sini $n$ sembarang integer. Interval dapat dipakai tertutup karena fungsi terdefinisi pada batas dan perubahan di dalam interval tetap ketat.

### 1.6 Menggambar satu putaran dan memperluas

Buat dua sumbu berskala radian. Tandai $0,\pi/2,\pi,3\pi/2,2\pi$. Untuk grafik sinus, tandai ordinat $0,1,0,-1,0$. Untuk grafik kosinus, tandai $1,0,-1,0,1$.

Tambahkan beberapa titik antara seperti $\pi/6,\pi/4,\pi/3$. Hubungkan dengan sketsa yang menghormati interval monoton. Setelah satu putaran lengkap, ulangi pola ke kiri dan kanan.

Sinus tidak berubah menjadi fungsi kuadrat hanya karena puncaknya memiliki bentuk melengkung. Kedua grafik memiliki formula dan sifat domain yang berbeda. Sketsa tidak memberikan bukti formal tentang turunan di puncak. Kita baru mengetahui koordinat, tanda, batas dan arah perubahan berdasarkan lingkaran dan identitas.

## 2. Simetri dan periode positif terkecil

### 2.1 Genap dan ganjil

Jika $P(x)=(a,b)$, maka $P(-x)=(a,-b)$ karena refleksi terhadap sumbu horizontal. Akibatnya

```math
\cos(-x)=\cos x,
\qquad
\sin(-x)=-\sin x.
```

Kosinus adalah fungsi genap; grafiknya simetris terhadap sumbu $y$. Sinus fungsi ganjil; grafiknya simetris terhadap titik asal.

Penting membedakan sumbu pada lingkaran koordinat $P(x)$ dari sumbu pada grafik $x\mapsto\sin x$. Refleksi lingkaran menghasilkan identitas nilai; identitas nilai itulah yang membuktikan simetri grafik.

### 2.2 Putaran setengah dan seperempat

Rotasi setengah putaran mengubah $(a,b)$ menjadi $(-a,-b)$. Jadi

```math
\sin(x+\pi)=-\sin x,\qquad
\cos(x+\pi)=-\cos x.
```

Rotasi sebesar $\pi/2$ berlawanan arah jarum jam mengubah $(a,b)$ menjadi $(-b,a)$, sehingga

```math
\sin(x+\pi/2)=\cos x,\qquad
\cos(x+\pi/2)=-\sin x.
```

Dari hubungan ini, grafik kosinus dapat dipandang sebagai grafik sinus yang bergeser secara horizontal; transformasi umum fase akan dibahas pada bagian berikutnya.

Perhatikan bahwa $\pi$ tidak menjadi periode sinus maupun kosinus. Nilai setelah setengah putaran biasanya berubah tanda, bukan tetap.

### 2.3 Definisi periode

Fungsi $f:D\to\mathbb R$ dikatakan memiliki periode positif $T$ jika

1. Domain tidak berubah setelah translasi $T$: $D+T=D$.
2. Untuk setiap $x\in D$, $f(x+T)=f(x)$.

Kata *period* berasal dari Yunani *periodos*, perjalanan atau putaran lengkap. Syarat domain penting terutama pada fungsi yang memiliki masukan terlarang.

Jika $T$ periode, setiap kelipatan bulat positif $nT$ juga periode. Periode positif terkecil, bila ada, dinamakan periode fundamental. Tidak semua fungsi mempunyai periode. Fungsi konstan pada seluruh real memang mempunyai setiap $T>0$ sebagai periode, tetapi tidak memiliki periode positif terkecil.

### 2.4 Bukti periode fundamental sinus dan kosinus

Putaran penuh memberikan

```math
\sin(x+2\pi)=\sin x,\qquad
\cos(x+2\pi)=\cos x.
```

Jadi $2\pi$ periode untuk keduanya. Tetapi untuk membuktikan nilai ini paling kecil, kita harus mengesampingkan semua bilangan positif yang lebih kecil, bukan hanya beberapa kandidat.

Misalkan $T>0$ periode kosinus. Pada $x=0$,

```math
\cos T=\cos0=1.
```

Menurut daftar ekstremum, ini hanya dapat terjadi jika $T=2n\pi$ untuk suatu integer $n$. Karena $T>0$, $n\ge1$. Jadi $T\ge2\pi$. Periode positif terkecil tepat $2\pi$.

Untuk sinus, pakai $x=\pi/2$:

```math
\sin(\pi/2+T)=\sin(\pi/2)=1.
```

Ini memaksa $\pi/2+T=\pi/2+2n\pi$. Maka $T=2n\pi$ dan kesimpulannya sama.

Dengan demikian kita juga memperoleh klasifikasi semua periode positif sinus dan kosinus: kelipatan bulat positif dari $2\pi$.

### 2.5 Kuadrat dan nilai mutlak dapat memiliki periode berbeda

Walaupun $\pi$ bukan periode sinus, setengah putaran mengubah tanda:

```math
\sin(x+\pi)=-\sin x.
```

Akibatnya

```math
\sin^2(x+\pi)=\sin^2x,\qquad
|\sin(x+\pi)|=|\sin x|.
```

Keduanya berperiode $\pi$. Jika $T>0$ periode dari salah satu fungsi ini, ambil $x=0$. Nilai di $T$ harus nol, sehingga $\sin T=0$, memaksa $T=n\pi$. Jadi $\pi$ memang periode fundamental.

Dengan argumen serupa menggunakan $x=\pi/2$, fungsi $\cos^2x$ dan $|\cos x|$ berperiode fundamental $\pi$.

Perubahan bentuk fungsi dapat menghilangkan informasi tanda dan memperkecil periodenya. Namun bukan setiap operasi seperti penjumlahan otomatis memperkecil periode.

## 3. Tangen dan kotangen

### 3.1 Definisi hasil bagi dan domain

Tangen (*tangent*, dari Latin *tangere*, menyentuh) berkaitan secara geometris dengan garis tangen pada lingkaran. Definisi fungsinya:

```math
\tan x=\frac{\sin x}{\cos x}.
```

Karena penyebut harus bukan nol, domainnya

```math
D_{\tan}=\mathbb R\setminus
\{\pi/2+n\pi:n\in\mathbb Z\}.
```

Pada lingkaran satuan, ini adalah rasio ordinat terhadap absis. Jika suatu sinar melalui $(u,v)$ dengan $u\ne0$, maka $\tan x=v/u$, yaitu kemiringan garis yang melalui titik asal dan titik itu.

Kotangen (cotangent, tangen komplemen) kita definisikan dengan domain alaminya:

```math
\cot x=\frac{\cos x}{\sin x},
\qquad
D_{\cot}=\mathbb R\setminus\{n\pi:n\in\mathbb Z\}.
```

R1 §11.4 Latihan 3 hlm. 270 memperkenalkan kotangen melalui $1/\tan x$. Pada domain perpotongan ketika sinus dan kosinus tidak nol, kedua rumus ini sama. Namun $1/\tan x$ sebagai komposisi asli tidak terdefinisi ketika $\tan x$ tidak terdefinisi.

Contohnya $x=\pi/2$: $\tan x$ dilarang, tetapi $\cot x=0/1=0$ sah menurut definisi hasil bagi kosinus/sinus. Maka fungsi kotangen standar adalah perluasan alami dari ekspresi kebalikan tangen pada domain bersama; kita tidak boleh melupakan perbedaan ini.

### 3.2 Jangkauan dan titik nol

Tangen bernilai nol tepat ketika sinus nol dan kosinus bukan nol; jadi akar tangen adalah $x=n\pi$.

Semua bilangan real merupakan keluaran tangen. Untuk membuktikannya, ambil $m\in\mathbb R$ dan titik $(1,m)$ pada sinar dari asal. Sudut $x$ dari sinar tersebut memberikan $\tan x=m$ karena absis 1 tidak nol.

Kotangen bernilai nol tepat ketika kosinus nol dan sinus bukan nol; jadi akar kotangen adalah $x=\pi/2+n\pi$.

Kotangen juga mencapai seluruh real: untuk setiap $m$, pilih sudut sinar melalui titik $(m,1)$, sehingga $\cot x=m/1=m$.

```math
\operatorname{range}(\tan)=\operatorname{range}(\cot)=\mathbb R.
```

### 3.3 Genap/ganjil dan periode fundamental

Dengan identitas sinus ganjil dan kosinus genap,

```math
\tan(-x)=-\tan x,\qquad
\cot(-x)=-\cot x.
```

Kedua domain simetris terhadap nol, sehingga kedua fungsi ganjil.

Setelah putaran setengah, pembilang dan penyebut sama-sama berganti tanda:

```math
\tan(x+\pi)=\tan x,\qquad
\cot(x+\pi)=\cot x.
```

Domain masing-masing juga tetap setelah penambahan $\pi$, sehingga $\pi$ periode keduanya.

Misalkan $T>0$ periode tangen. Karena 0 termasuk domain, $T$ harus termasuk domain dan $\tan T=\tan0=0$. Akar tangen tepat kelipatan $\pi$; jadi $T=n\pi$. Periode positif terkecil $\pi$.

Misalkan $T>0$ periode kotangen. Karena $\pi/2$ termasuk domain dan $\cot(\pi/2)=0$, maka $\cot(\pi/2+T)=0$. Dari klasifikasi akar, $T=n\pi$. Jadi kotangen juga berperiode fundamental $\pi$.

### 3.4 Arah perubahan pada setiap cabang

Cabang (*branch*) adalah bagian grafik pada salah satu interval domain yang dipisahkan oleh masukan terlarang.

Untuk $-\pi/2<u<v<\pi/2$, kedua kosinus positif. Dengan menyatukan penyebut:

```math
\tan v-\tan u=
\frac{\sin v\cos u-\cos v\sin u}
{\cos v\cos u}.
```

Pembilang adalah $\sin(v-u)$. Karena $0<v-u<\pi$, pembilang positif; penyebut positif. Maka $\tan v>\tan u$. Jadi tangen naik ketat pada $(-\pi/2,\pi/2)$.

Dengan periode $\pi$, tangen naik ketat pada setiap cabang

```math
(-\pi/2+n\pi,\ \pi/2+n\pi),
\qquad n\in\mathbb Z.
```

Untuk $0<u<v<\pi$, kedua sinus positif. Dengan menyatukan penyebut kotangen:

```math
\cot v-\cot u=
\frac{\cos v\sin u-\cos u\sin v}
{\sin v\sin u}
=-\frac{\sin(v-u)}{\sin v\sin u}<0.
```

Maka kotangen turun ketat pada setiap cabang $(n\pi,(n+1)\pi)$.

Jangan menyatakan bahwa tangen naik secara global pada domain terputus. Misalnya $\tan(\pi/4)=1$, tetapi $\tan(3\pi/4)=-1$ meskipun $\pi/4<3\pi/4$. Monotonisitas berlaku **pada setiap cabang**, bukan ketika melompati kutub.

### 3.5 Estimasi aljabar-geometris dekat sudut nol

Kita membutuhkan fakta dasar untuk menjelaskan asimtot trigonometri, bukan hanya menghafal bahwa rasio tertentu menjadi sangat besar.

Untuk $0<h<\pi/2$, selisih koordinat vertikal titik lingkaran $P(h)$ dan $P(0)$ adalah $\sin h$. Besarnya tidak melebihi panjang tali busur, dan panjang tali busur tidak melebihi panjang busur lingkaran satuan, yaitu $h$. Jadi

```math
0<\sin h\le h.
```

Ketaksamaan ini dapat dibuat ketat untuk $h>0$, tetapi batas tak ketat sudah cukup. Dengan identitas Pythagoras dan $\cos h>0$, untuk $0<h<1/2$:

```math
\cos h=\sqrt{1-\sin^2h}
\ge\sqrt{1-h^2}>\frac12.
```

Jadi untuk $0<h<1/2$,

```math
\frac{\cos h}{\sin h}>\frac1{2h},
\qquad
\frac1{\sin h}\ge\frac1h.
```

Ini adalah estimasi eksplisit untuk besarnya keluaran yang mendekati kutub. Bila kita memilih $0<h<1/(2M)$ untuk ambang $M>0$, maka $\cos h/\sin h>M$.

### 3.6 Asimtot vertikal tangen dan kotangen

Rotasi seperempat putaran memberikan untuk $0<h<1/2$:

```math
\tan(\pi/2-h)=\frac{\cos h}{\sin h},
\qquad
\tan(\pi/2+h)=-\frac{\cos h}{\sin h}.
```

Berdasarkan estimasi sebelumnya, ketika $h$ cukup kecil nilai di kiri $\pi/2$ melampaui ambang positif yang dipilih; dari kanan berada di bawah negatif ambang tersebut.

Dengan periodisitas, di setiap

```math
a=\pi/2+n\pi
```

tangen menuju $+\infty$ dari kiri dan $-\infty$ dari kanan. Garis $x=a$ adalah asimtot vertikal.

Untuk kotangen, dekat 0:

```math
\cot(-h)=-\frac{\cos h}{\sin h},
\qquad
\cot(h)=\frac{\cos h}{\sin h}.
```

Maka setiap $a=n\pi$ adalah asimtot vertikal: kiri menuju $-\infty$, kanan menuju $+\infty$.

Kalimat "menuju tak hingga" di sini tidak berarti fungsi mempunyai nilai real di kutub. Ia merujuk pada estimasi terhadap ambang arbitrer. Definisi limit formal menyusul pada Calculus I.

### 3.7 Menggambar cabang dan membandingkan dengan fungsi invers

Untuk tangen, buat satu cabang pada $(-\pi/2,\pi/2)$, tandai tiga titik $(-\pi/4,-1),(0,0),(\pi/4,1)$, dan garis putus-putus di kedua batas. Sketsa harus meningkat dari keluaran negatif besar menuju positif besar. Ulangi dengan periode $\pi$.

Untuk kotangen, buat satu cabang pada $(0,\pi)$, tandai $(\pi/4,1),(\pi/2,0),(3\pi/4,-1)$, lalu ulangi.

Notasi $\tan^{-1}x$ dapat membingungkan. Dalam banyak buku ia berarti fungsi invers tangen (arctan), **bukan** $1/\tan x$. Karena tangen global mempunyai masukan berulang dengan keluaran sama, inversnya didefinisikan pada cabang terpilih, lazimnya $(-\pi/2,\pi/2)$, dan berjangkauan interval tersebut. Kotangen, sebaliknya, adalah hasil bagi kosinus/sinus dan memiliki keluaran seluruh real. Kita akan mempelajari fungsi invers trigonometri secara sistematis kemudian.

## 4. Sekan dan kosekan sebagai kebalikan nilai

### 4.1 Nama dan definisi

Sekan (*secant*) berasal dari Latin *secare*, memotong. Kosekan (*cosecant*) berkaitan dengan sekan sudut komplemen. Keduanya didefinisikan sebagai kebalikan nilai, bukan invers komposisi:

```math
\sec x=\frac1{\cos x},
\qquad
\csc x=\frac1{\sin x}.
```

Beberapa buku memakai notasi $\operatorname{cosec}x$ untuk fungsi kedua. Kita memakai $\csc x$.

Domain sekan sama dengan domain tangen: seluruh real kecuali $\pi/2+n\pi$. Domain kosekan sama dengan domain kotangen: seluruh real kecuali $n\pi$.

Kebalikan bilangan bukan nol tidak mungkin sama dengan nol. Jadi kedua fungsi ini tidak mempunyai akar.

### 4.2 Jangkauan

Karena $0<|\cos x|\le1$ pada domain sekan,

```math
|\sec x|=\frac1{|\cos x|}\ge1.
```

Untuk setiap $y\ge1$ atau $y\le-1$, bilangan $1/y$ terletak dalam $[-1,1]$ dan bukan nol. Ada sudut $x$ dengan $\cos x=1/y$, sehingga $\sec x=y$.

Argumen yang sama berlaku bagi kosekan. Maka

```math
\operatorname{range}(\sec)=\operatorname{range}(\csc)
=(-\infty,-1]\cup[1,\infty).
```

Nilai $1$ dan $-1$ dicapai pada titik-titik ekstremum fungsi penyebut. Tidak terdapat keluaran di antara $-1$ dan 1.

### 4.3 Simetri dan periode

Sekan genap karena kosinus genap. Kosekan ganjil karena sinus ganjil. Secara eksplisit, pada domain masing-masing,

```math
\sec(-x)=\sec x,\qquad
\csc(-x)=-\csc x.
```

Putaran penuh menjaga nilai dan domain keduanya. Maka $2\pi$ merupakan periode. Setengah putaran membalik tanda nilai, bukan mempertahankannya.

Untuk membuktikan periode fundamental sekan, misalkan $T>0$ periode. Di $x=0$, $\sec0=1$, sehingga $\sec T=1$ dan $\cos T=1$. Maka $T=2n\pi$ dengan integer positif $n$.

Untuk kosekan, nilai di $x=\pi/2$ adalah 1. Jika $T>0$ periode, $\csc(\pi/2+T)=1$, berarti $\sin(\pi/2+T)=1$, sehingga $T=2n\pi$. Jadi keduanya berperiode fundamental $2\pi$.

### 4.4 Nilai di dekat kutub: tanda yang berubah tiap cabang

Ambil pusat $a_n=\pi/2+n\pi$ untuk kutub sekan. Dengan rotasi setengah dan seperempat:

```math
\cos(a_n-h)=(-1)^n\sin h,
\qquad
\cos(a_n+h)=(-1)^{n+1}\sin h,
```

untuk $0<h<1/2$.

Karena $1/\sin h\ge1/h$, besar sekan di kedua sisi dapat melampaui ambang arbitrer. Tanda kiri ialah $(-1)^n$, tanda kanan kebalikannya.

Misalnya di $\pi/2$ ($n=0$), batas kiri menuju $+\infty$ dan kanan menuju $-\infty$. Di $3\pi/2$ ($n=1$), kiri menuju $-\infty$ dan kanan menuju $+\infty$.

Untuk kosekan, pusat kutub $b_n=n\pi$:

```math
\sin(b_n-h)=(-1)^{n+1}\sin h,
\qquad
\sin(b_n+h)=(-1)^n\sin h.
```

Jadi pada $0$ kiri menuju $-\infty$, kanan menuju $+\infty$; pada $\pi$ kiri menuju $+\infty$, kanan menuju $-\infty$. Polanya berulang dengan periode $2\pi$.

Tangen dan kotangen mempunyai arah yang sama pada setiap kutub karena periode $\pi$, tetapi tanda sekan dan kosekan berubah tiap kutub berurutan karena periode $2\pi$.

### 4.5 Naik dan turun pada bagian cabang

Fungsi $y\mapsto1/y$ turun ketat pada setiap interval yang tidak melewati nol. Jika $u<v$ dan keduanya bertanda sama, maka

```math
\frac1v-\frac1u=\frac{u-v}{uv}<0.
```

Maka sekan atau kosekan membalik arah monoton fungsi penyebut pada interval yang tidak melewati kutub.

Untuk sekan pada $(-\pi/2,\pi/2)$, kosinus naik sampai 0 lalu turun. Karena kosinus positif di cabang ini, sekan turun dari positif besar menuju 1 di $x=0$, lalu naik kembali menuju positif besar.

Pada $(\pi/2,3\pi/2)$, kosinus turun menuju $-1$ di $\pi$, lalu naik menuju nol. Sekan naik dari negatif besar menuju $-1$, lalu turun kembali menuju negatif besar.

Untuk kosekan pada $(0,\pi)$, sinus naik menuju 1 di $\pi/2$ kemudian turun. Maka kosekan turun menuju 1, lalu naik. Pada $(\pi,2\pi)$, sinus turun menuju $-1$ di $3\pi/2$ lalu naik. Maka kosekan naik menuju $-1$ lalu turun.

Semua pola diulang dengan periode $2\pi$. Tabel interval utama:

| Fungsi | Naik ketat | Turun ketat |
| --- | --- | --- |
| $\sec x$ | $[0,\pi/2)$, $(\pi/2,\pi]$ | $(-\pi/2,0]$, $[\pi,3\pi/2)$ |
| $\csc x$ | $[\pi/2,\pi)$, $(\pi,3\pi/2]$ | $(0,\pi/2]$, $[3\pi/2,2\pi)$ |

Grafik sekan dapat dibangun dari kosinus: jika kosinus berada pada ordinat $1/2$, sekan berada pada ordinat 2 di absis yang sama; jika kosinus menuju nol negatif, sekan menuju negatif besar. Cara serupa dipakai untuk kosekan dari sinus.

### 4.6 Identitas Pythagoras untuk pasangan fungsi

Dari $\cos^2x+\sin^2x=1$, jika $\cos x\ne0$ kita boleh membagi oleh $\cos^2x$:

```math
1+\tan^2x=\sec^2x.
```

Pada domain $\sin x\ne0$, pembagian oleh $\sin^2x$ memberi

```math
1+\cot^2x=\csc^2x.
```

Syarat domain berasal dari operasi yang dilakukan, bukan tambahan kosmetik. Identitas pertama tidak memerlukan sinus bukan nol, dan identitas kedua tidak memerlukan kosinus bukan nol. Bila kedua identitas dipakai sekaligus, domain bersama mengecualikan $n\pi/2$ untuk seluruh integer $n$.

Contoh: jika $\tan x=-2$, maka $\sec^2x=5$, sehingga $\cos x=\pm1/\sqrt5$. Dari $\sin x=\tan x\cos x$, pasangan yang mungkin adalah

```math
(\cos x,\sin x)=
(1/\sqrt5,-2/\sqrt5)
\quad\text{atau}\quad
(-1/\sqrt5,2/\sqrt5).
```

Kedua pilihan benar karena titik-titik tersebut terletak pada lingkaran satuan dan tangen memiliki tanda negatif pada kuadran kedua dan keempat.

Jika syarat tambahan $x\in(\pi/2,\pi)$ diberikan, pilihan kedua yang benar. Tanpa informasi kuadran, memilih akar positif secara otomatis merupakan kesalahan.

## 5. Sifat sketsa yang dapat dibuktikan dan penggunaan sederhana

### 5.1 Ringkasan enam fungsi dalam satu tabel

Pada tabel berikut, $n$ selalu integer. Untuk masukan terlarang, tanda $D^c$ berarti komplemen domain terhadap $\mathbb R$.

| Fungsi | $D^c$ | Range | Akar | Periode minimum | Paritas |
| --- | --- | --- | --- | --- | --- |
| $\sin x$ | $\varnothing$ | $[-1,1]$ | $n\pi$ | $2\pi$ | ganjil |
| $\cos x$ | $\varnothing$ | $[-1,1]$ | $\pi/2+n\pi$ | $2\pi$ | genap |
| $\tan x$ | $\{\pi/2+n\pi\}$ | $\mathbb R$ | $n\pi$ | $\pi$ | ganjil |
| $\cot x$ | $\{n\pi\}$ | $\mathbb R$ | $\pi/2+n\pi$ | $\pi$ | ganjil |
| $\sec x$ | $\{\pi/2+n\pi\}$ | $(-\infty,-1]\cup[1,\infty)$ | tidak ada | $2\pi$ | genap |
| $\csc x$ | $\{n\pi\}$ | $(-\infty,-1]\cup[1,\infty)$ | tidak ada | $2\pi$ | ganjil |

Sinus dan kosinus terbatas, dan tidak memiliki asimtot vertikal. Tidak ada satu pun dari enam fungsi memiliki asimtot horizontal ketika $x$ menuju positif atau negatif tak hingga dalam domain penuh: pola nonkonstan yang periodik akan terulang terus. Secara konkret, kita dapat memilih dua masukan sah dengan keluaran berbeda, lalu menambahkan kelipatan periode sehingga keduanya bergerak jauh ke kanan (atau kiri) sambil mempertahankan dua nilai berbeda.

### 5.2 Menentukan tinggi dan kemiringan

Seorang pengamat berada 12 meter secara horizontal dari dinding tegak pada tanah datar. Mata pengamat setinggi 1,6 meter dari tanah. Sudut elevasi puncak dinding dari mata adalah $\pi/3$.

Perhatikan segitiga yang terbentuk: sisi mendatar 12 m, sisi vertikal dari garis mata menuju puncak adalah $H-1{,}6$. Maka

```math
\tan(\pi/3)=\frac{H-1{,}6}{12}.
```

Jadi tinggi dinding $H=1{,}6+12\sqrt3$ meter. Kita menambahkan tinggi mata karena sudut diukur dari garis mata, bukan dari permukaan tanah.

Untuk garis lurus nonvertikal $y=mx+b$, arah sinus/kosinus terhadap sumbu horizontal memberi kemiringan $m=\tan\theta$. Jika garis vertikal, kemiringan tidak berupa bilangan real terhingga dan tangen sudut $\pi/2$ tidak terdefinisi. Ini konsisten dengan domain tangen.

### 5.3 Contoh koordinat dan pantulan

Dalam permainan geometri pada meja datar ideal, lintasan titik bergerak mengikuti sinar yang membentuk sudut $\theta$ terhadap sumbu horizontal. Jika titik bergerak sejauh $d$, perubahan koordinatnya adalah

```math
(\Delta x,\Delta y)=d(\cos\theta,\sin\theta).
```

Misalkan titik mulai dari $(2,1)$, bergerak ke kanan atas dengan sudut $\pi/4$, lalu memantul pada garis horizontal $y=5$. Untuk lintasan awal, kemiringan $\tan(\pi/4)=1$. Dibutuhkan kenaikan vertikal 4 satuan, maka perubahan horizontal juga 4 satuan. Titik tumbukan $(6,5)$ dan panjang lintasan $4\sqrt2$.

Ideal refleksi terhadap garis horizontal membalik komponen vertikal arah gerak, mempertahankan komponen horizontal. Maka arah sesudah tumbukan memiliki sudut $-\pi/4$ dan kemiringan $-1$. Jika bergerak lagi sejauh $2\sqrt2$, perubahan koordinat $(2,-2)$, sehingga titik akhir $(8,3)$.

Perhitungan memakai identitas sinus ganjil dan kosinus genap. Ini model matematika refleksi ideal, bukan klaim tentang gesekan, putaran bola atau mekanika material nyata.

### 5.4 Keterbatasan gambar numerik

R4 Spivak menunjukkan bagaimana $\sin(1/x)$ dapat berosilasi tak berhingga dekat nol. Kita sudah membuktikan fenomena serupa di PC 5 dengan deret masukan yang memberi keluaran 1 dan $-1$.

Perbandingan itu menegaskan peran domain dan fase: fungsi sinus dasarnya teratur dan periodik terhadap sudut. Jika sudut menjadi $1/x$, perubahan sudut masukan tak lagi seragam terhadap $x$. Tampilan grafik dapat jauh berbeda.

Pada enam fungsi dasar di sini, titik nol, ekstremum, arah monoton dan kutub didapat dengan membuktikan sifat koordinat dan identitas. Skala tampilan hanya membantu kita mengamati, bukan menentukan kebenaran sifat tersebut. Bentuk gelombang yang digeser/diperbesar dipelajari berikutnya.

**Kredit sumber.** R1 Serge Lang, *Basic Mathematics* (1971), §§11.2–11.3 hlm. 252–266: definisi melalui sinar, lingkaran satuan, tanda, identitas paritas, pergeseran seperempat putaran, dan grafik. §§11.4–11.5 hlm. 266–277: tangen, kotangen/sekan/kosekan, identitas Pythagoras, kemiringan, aplikasi geometri, dan rumus sudut/selisih sebagai dasar bukti monotonisitas. Rumus penjumlahan, sudut ganda, setengah sudut dan produk-ke-jumlah dirujuk sebagai fondasi yang diperdalam pada unit identitas; transformasi grafik latihan §11.3 juga diteruskan pada PC07.06. R4 Michael Spivak, *Calculus*, edisi 4 (2008), Bab 4 hlm. 60–65, terutama hlm. 63–65: grafik trig, batas gambar dan osilasi. R7 Courant, Robbins dan Stewart, *What Is Mathematics?*, edisi 2, VI §1 hlm. 273–289 (sebelumnya diaudit tim): fungsi dan grafik. Perbedaan domain $1/\tan x$ dan $\cot x$ diperjelas dari R1 Latihan 3 hlm. 270. Bukti periode positif terkecil, estimasi sisi kutub dan latihan berikut dikembangkan secara orisinal.

Asal istilah: [sine](https://www.etymonline.com/word/sine), [cosine](https://www.etymonline.com/word/cosine), [period](https://www.etymonline.com/word/period), [tangent](https://www.etymonline.com/word/tangent), [secant](https://www.etymonline.com/word/secant). Etymologi menjelaskan sejarah kata, bukan menggantikan definisi matematis.

## 6. Latihan bertingkat

Gunakan radian kecuali jika tertera tanda derajat. Jawab secara eksak dengan kelipatan $\pi$ atau akar, tidak hanya desimal. Pada soal yang meminta seluruh sudut, tuliskan juga kelipatan periode yang diperlukan.

### A. Sinus, kosinus dan domain

1. Tentukan $\sin x,\cos x$ untuk $x=5\pi/6,5\pi/4,7\pi/6,7\pi/4,11\pi/6$.
2. Tentukan $\sin x,\cos x$ untuk $x=-\pi/6,-2\pi/3,-5\pi/4$.
3. Tentukan pasangan $\sin x,\cos x$ jika sinar sudut $x$ melalui $(-8,15)$.
4. Tentukan pasangan tersebut jika titik pada sinar adalah $(24,-7)$.
5. Beri satu koordinat lingkaran satuan yang menunjukkan bahwa $-3/5$ berada dalam range sinus, dan satu lagi yang menunjukkan bahwa $3/5$ berada pada range kosinus.
6. Tentukan semua titik nol sinus dan kosinus dalam $[-\pi,3\pi]$.
7. Tentukan semua masukan dalam $[0,4\pi]$ ketika sinus mencapai 1 dan $-1$.
8. Tentukan semua masukan dalam $[-2\pi,2\pi]$ ketika kosinus mencapai 1 dan $-1$.
9. Tentukan tanda $\sin x,\cos x$ pada $x=17\pi/6$; kurangi satu atau lebih putaran penuh dahulu.
10. Gunakan identitas Pythagoras untuk menemukan semua kemungkinan $\cos x$ ketika $\sin x=-5/13$. Apa yang berubah jika $x$ berada pada kuadran ketiga?

### B. Periode dan perubahan monoton

11. Lengkapi tabel sinus pada $x=-\pi/2,-\pi/4,0,\pi/4,\pi/2,3\pi/4,\pi$ dan buat sketsa yang sesuai.
12. Buat tabel kosinus pada $x=0,\pi/4,\pi/2,3\pi/4,\pi,3\pi/2,2\pi$; tentukan interval naik dan turun pada putaran itu.
13. Bandingkan $\sin(5\pi/8)$ dengan $\sin(3\pi/4)$ tanpa menghitung nilai akar atau desimal.
14. Bandingkan $\cos(7\pi/6)$ dengan $\cos(4\pi/3)$ menggunakan arah monoton.
15. Buktikan bahwa sinus naik ketat pada $[-\pi/2,\pi/2]$ menggunakan identitas selisih.
16. Buktikan bahwa kosinus turun ketat pada $[0,\pi]$ menggunakan identitas selisih.
17. Tentukan paritas $\sin x-\cos x$; berikan alasan.
18. Tentukan $\sin(x+5\pi)$ dan $\cos(x-7\pi)$ menggunakan putaran penuh dan setengah.
19. Buktikan bahwa $\pi$ bukan periode kosinus tetapi $2\pi$ merupakan periode.
20. Buktikan bahwa tidak ada periode sinus positif lebih kecil dari $2\pi$.
21. Tentukan periode fundamental $\sin^2x$ serta semua akar fungsi ini.
22. Buktikan bahwa $|\cos x|$ mempunyai periode fundamental $\pi$.
23. Apakah setiap fungsi periodik memiliki periode positif terkecil? Berikan contoh yang menjawab pertanyaan ini.

### C. Tangen dan kotangen

24. Buat tabel $\tan x$ pada $x=-\pi/3,-\pi/4,-\pi/6,0,\pi/6,\pi/4,\pi/3$.
25. Tentukan $\tan x$ dan $\cot x$ pada $x=0,\pi/2,\pi,3\pi/2$ jika terdefinisi.
26. Jelaskan perbedaan domain $\cot x$ dan ekspresi $1/\tan x$.
27. Temukan semua kemungkinan pasangan $(\cos x,\sin x)$ jika $\tan x=5/12$.
28. Temukan pasangan yang sesuai jika $\tan x=-7/24$ dan $x\in(\pi/2,\pi)$.
29. Untuk $u=-\pi/6,v=\pi/3$, tunjukkan bahwa $\tan v-\tan u>0$ menggunakan identitas selisih dan nilai sudut tepat.
30. Beri contoh $u<v$ di domain tangen tetapi $\tan u>\tan v$. Apa yang hal ini tunjukkan?
31. Buktikan bahwa $\pi$ adalah periode positif terkecil kotangen.
32. Untuk setiap ambang $M>0$, pilih syarat $h>0$ yang menjamin $\tan(\pi/2-h)>M$.
33. Tentukan arah perilaku dari kiri dan kanan tangen pada $x=-3\pi/2$.
34. Tentukan arah perilaku dari kiri dan kanan kotangen pada $x=2\pi$.
35. Garis melalui $(3,2)$ dan $(7,8)$. Hitung kemiringan dan nilai tangen sudut arahnya terhadap sumbu horizontal.

### D. Sekan, kosekan dan aplikasi

36. Tentukan $\sec x,\csc x$ untuk $x=\pi/6,\pi/3,2\pi/3,5\pi/4$.
37. Tentukan $\sec x,\csc x$ pada $x=0,\pi/2,\pi,3\pi/2$ jika sah.
38. Buktikan bahwa sekan tidak pernah bernilai $1/2$. Apakah sekan dapat bernilai $-2$? Beri satu sudut yang tepat.
39. Tentukan paritas sekan dan kosekan serta periode positif terkecil keduanya.
40. Tentukan arah perilaku satu sisi sekan pada $x=5\pi/2$ dan $x=7\pi/2$.
41. Tentukan arah perilaku satu sisi kosekan pada $x=-\pi$ dan $x=-2\pi$.
42. Tentukan interval naik dan turun sekan pada cabang $(-\pi/2,\pi/2)$ dan kosekan pada $(\pi,2\pi)$.
43. Jika $\cot x=-3/4$ dan $x$ berada pada kuadran keempat, tentukan $\sin x,\cos x$ dan $\csc x$.
44. Buktikan $1+\cot^2x=\csc^2x$ dan tentukan domain identitas.
45. Sebuah tiang berdiri di tanah datar. Pengamat berada 9 meter dari kaki tiang, mata pengamat 1,5 meter, sudut elevasi $\pi/4$. Hitung tinggi tiang.
46. Sebuah sinar membentuk sudut $2\pi/3$ dengan sumbu horizontal positif. Dari $(4,-1)$ suatu titik bergerak sejauh 6 satuan mengikuti sinar. Tentukan koordinat akhir.
47. Dari titik $(1,2)$, sebuah titik bergerak dengan sudut $\pi/4$ sampai mengenai garis horizontal $y=6$, lalu memantul ideal terhadap garis tersebut. Tentukan titik tumbukan, jarak awal dan titik akhir setelah menempuh tambahan $3\sqrt2$ satuan.

## 7. Pembahasan latihan

### A. Sinus, kosinus dan domain

**1.** Gunakan sudut acuan dan tanda kuadran. Pasangan $(\sin x,\cos x)$ berturut-turut ialah

```math
(1/2,-\sqrt3/2),\
(-\sqrt2/2,-\sqrt2/2),\
(-1/2,-\sqrt3/2),\
(-\sqrt2/2,\sqrt2/2),\
(-1/2,\sqrt3/2).
```

**2.** Gunakan paritas. Pasangan berturut-turut $(-1/2,\sqrt3/2)$, $(-\sqrt3/2,-1/2)$, dan $(\sqrt2/2,-\sqrt2/2)$. Sudut negatif terakhir setara dengan $3\pi/4$.

**3.** Jarak titik dari asal $\sqrt{64+225}=17$. Maka sinus $15/17$, kosinus $-8/17$.

**4.** Jarak dari asal $\sqrt{576+49}=25$. Maka sinus $-7/25$, kosinus $24/25$.

**5.** Titik $(4/5,-3/5)$ menunjukkan ordinat yang ada di range sinus. Titik $(3/5,4/5)$ menunjukkan absis yang ada di range kosinus. Kedua titik memenuhi persamaan lingkaran satuan.

**6.** Akar sinus adalah $-\pi,0,\pi,2\pi,3\pi$. Akar kosinus ialah $-\pi/2,\pi/2,3\pi/2,5\pi/2$.

**7.** Sinus 1 pada $\pi/2,5\pi/2$. Sinus $-1$ pada $3\pi/2,7\pi/2$.

**8.** Kosinus 1 di $-2\pi,0,2\pi$. Kosinus $-1$ di $-\pi,\pi$.

**9.** $17\pi/6-2\pi=5\pi/6$, sudut di kuadran kedua. Sinus positif, kosinus negatif.

**10.** Dari identitas Pythagoras:

```math
\cos^2x=1-25/169=144/169.
```

Maka $\cos x=\pm12/13$. Jika sudut di kuadran ketiga, kosinus negatif, sehingga pilih $-12/13$.

### B. Periode dan perubahan monoton

**11.** Ordinatnya $-1,-\sqrt2/2,0,\sqrt2/2,1,\sqrt2/2,0$. Sketsa naik ketat dari $-\pi/2$ sampai $\pi/2$, kemudian turun sampai $\pi$.

**12.** Ordinatnya $1,\sqrt2/2,0,-\sqrt2/2,-1,0,1$. Kosinus turun ketat pada $[0,\pi]$ dan naik ketat pada $[\pi,2\pi]$.

**13.** Kedua sudut berada dalam interval turun sinus $[\pi/2,3\pi/2]$. Karena $5\pi/8<3\pi/4$, sinus sudut pertama lebih besar.

**14.** Kedua sudut terletak pada $[\pi,2\pi]$, tempat kosinus naik ketat. Karena $7\pi/6<4\pi/3$, maka $\cos(7\pi/6)<\cos(4\pi/3)$.

**15.** Untuk $-\pi/2\le u<v\le\pi/2$, kita punya $-\pi/2<(u+v)/2<\pi/2$ dan $0<(v-u)/2\le\pi/2$. Maka kedua faktor dalam

```math
\sin v-\sin u=2\cos((u+v)/2)\sin((v-u)/2)
```

positif. Jadi selisih positif.

**16.** Untuk $0\le u<v\le\pi$, kedua bilangan $(u+v)/2$ dan $(v-u)/2$ berada di $(0,\pi)$, sehingga kedua sinus positif. Identitas selisih kosinus memberi hasil negatif karena tanda minus.

**17.** Fungsi tidak genap dan tidak ganjil. Pada $\pi/2$ nilainya 1 dan pada $-\pi/2$ nilainya $-1$, jadi bukan genap. Pada 0 nilainya $-1$, sedangkan fungsi ganjil dengan 0 dalam domain harus bernilai nol di 0.

**18.** Lima kali $\pi$ adalah dua putaran penuh ditambah $\pi$; maka $\sin(x+5\pi)=-\sin x$. Tujuh kali $\pi$ juga ganjil, sehingga $\cos(x-7\pi)=-\cos x$.

**19.** Kosinus di 0 adalah 1, tetapi di $\pi$ adalah $-1$. Jadi $\pi$ bukan periode. Rotasi $2\pi$ mengembalikan setiap titik lingkaran ke posisi semula, sehingga $\cos(x+2\pi)=\cos x$ untuk setiap real.

**20.** Bila $T>0$ adalah periode, maka $\sin(\pi/2+T)=1$. Ini mensyaratkan $\pi/2+T=\pi/2+2n\pi$. Karena $T>0$, $n\ge1$ dan $T\ge2\pi$. Karena $2\pi$ periode, itulah periode fundamental.

**21.** Setengah putaran membalik tanda sinus tetapi kuadratnya sama, sehingga $\pi$ periode. Jika positif $T$ periode, $\sin^2T=\sin^20=0$, maka $T=n\pi$. Periode minimum $\pi$, akar $n\pi$.

**22.** $|\cos(x+\pi)|=|-\cos x|=|\cos x|$. Jika $T>0$ periode, $|\cos(\pi/2+T)|=0$, sehingga $\pi/2+T=\pi/2+n\pi$. Maka $T=n\pi$, periode terkecil $\pi$.

**23.** Tidak. Fungsi konstan pada seluruh $\mathbb R$ mempunyai setiap bilangan real positif sebagai periode. Untuk setiap kandidat $T>0$, $T/2$ juga periode yang lebih kecil.

### C. Tangen dan kotangen

**24.** Ordinat berturut-turut $-\sqrt3,-1,-1/\sqrt3,0,1/\sqrt3,1,\sqrt3$.

**25.** Tangen di 0 dan $\pi$ bernilai 0; di $\pi/2$ dan $3\pi/2$ tidak terdefinisi. Kotangen di $\pi/2$ dan $3\pi/2$ bernilai 0; di 0 dan $\pi$ tidak terdefinisi.

**26.** Kotangen standar terdefinisi ketika $\sin x\ne0$. Ekspresi $1/\tan x$ memerlukan $\tan x$ terdefinisi dan bukan nol, sehingga $\sin x\ne0$ dan $\cos x\ne0$. Pada domain keduanya sama, tetapi kotangen juga terdefinisi di $\pi/2+n\pi$.

**27.** $\tan x=5/12$ berarti $\sin x=(5/12)\cos x$. Identitas Pythagoras memberikan

```math
\cos^2x+\frac{25}{144}\cos^2x=1.
```

Maka $\cos x=\pm12/13$, dengan sinus bertanda sama yaitu $\pm5/13$. Pasangan lengkap $(12/13,5/13)$ dan $(-12/13,-5/13)$.

**28.** Besar kosinus $24/25$ dan besar sinus $7/25$. Di kuadran kedua, kosinus negatif dan sinus positif. Pasangan $(-24/25,7/25)$.

**29.** Selisih sudutnya $\pi/2$, sehingga pembilang $\sin(v-u)=1$. Penyebut $\cos v\cos u=(1/2)(\sqrt3/2)=\sqrt3/4$. Maka

```math
\tan v-\tan u=4/\sqrt3>0.
```

**30.** Ambil $u=\pi/4,v=3\pi/4$. Tangen masing-masing 1 dan $-1$. Tangen tidak meningkat secara global ketika interval melintasi kutub; monotonnya hanya pada setiap cabang.

**31.** Setengah putaran mengubah tanda pembilang dan penyebut sehingga $\pi$ periode. Jika $T>0$ periode, $\cot(\pi/2+T)=0$ memaksa $\pi/2+T=\pi/2+n\pi$. Maka $T=n\pi$ dengan integer positif $n$. Periode minimum $\pi$.

**32.** Dari §3.5 dan §3.6, $\tan(\pi/2-h)>1/(2h)$ untuk $0<h<1/2$. Pilih $0<h<\min(1/2,1/(2M))$. Lalu nilai lebih besar dari $M$.

**33.** $-3\pi/2=\pi/2-2\pi$ adalah kutub tangen. Periode $\pi$ menjaga orientasi: kiri menuju $+\infty$, kanan menuju $-\infty$.

**34.** $2\pi$ adalah kutub kotangen, dengan pola semua kutub yang sama: kiri menuju $-\infty$, kanan menuju $+\infty$.

**35.** Kemiringan $(8-2)/(7-3)=6/4=3/2$. Maka tangen sudut arah garis nonvertikal sama dengan $3/2$.

### D. Sekan, kosekan dan aplikasi

**36.** Pasangan $(\sec x,\csc x)$ berturut-turut:

```math
(2/\sqrt3,2),\
(2,2/\sqrt3),\
(-2,2/\sqrt3),\
(-\sqrt2,-\sqrt2).
```

**37.** Sekan pada 0 dan $\pi$ bernilai 1 dan $-1$; di kedua sudut lainnya tidak terdefinisi. Kosekan pada $\pi/2$ dan $3\pi/2$ bernilai 1 dan $-1$; di 0 dan $\pi$ tidak terdefinisi.

**38.** Jika $\sec x=1/2$, maka $\cos x=2$, bertentangan dengan $|\cos x|\le1$. Nilai $-2$ dapat dicapai, misalnya pada $2\pi/3$ karena kosinusnya $-1/2$.

**39.** Sekan genap karena kosinus genap. Kosekan ganjil karena sinus ganjil. Putaran penuh $2\pi$ menjaga keduanya. Untuk sekan, periode positif $T$ menuntut $\sec T=1$ sehingga $T=2n\pi$; untuk kosekan, gunakan $\csc(\pi/2+T)=1$ dengan kesimpulan sama. Jadi periode fundamental keduanya $2\pi$.

**40.** $5\pi/2=\pi/2+2\pi$ memiliki pola kiri positif menuju $+\infty$, kanan negatif menuju $-\infty$. $7\pi/2=3\pi/2+2\pi$ berpola kiri negatif menuju $-\infty$, kanan positif menuju $+\infty$.

**41.** Di $-\pi$, integer $n=-1$ ganjil. Dari rumus tanda §4.4, kiri positif menuju $+\infty$, kanan negatif menuju $-\infty$. Di $-2\pi$, $n=-2$ genap; kiri negatif menuju $-\infty$, kanan positif menuju $+\infty$.

**42.** Sekan turun ketat pada $(-\pi/2,0]$ dan naik ketat pada $[0,\pi/2)$. Kosekan naik ketat pada $(\pi,3\pi/2]$ dan turun ketat pada $[3\pi/2,2\pi)$.

**43.** $\cot x=-3/4$ berarti $\cos x/\sin x=-3/4$. Kuadran keempat mengharuskan kosinus positif dan sinus negatif. Dengan perbandingan sisi $3,4,5$, kosinus $3/5$, sinus $-4/5$ dan $\csc x=-5/4$.

**44.** Bagi $\cos^2x+\sin^2x=1$ dengan $\sin^2x$ pada domain $\sin x\ne0$:

```math
\frac{\cos^2x}{\sin^2x}+1=\frac1{\sin^2x}.
```

Hasilnya $\cot^2x+1=\csc^2x$. Domain mengecualikan semua $n\pi$.

**45.** $\tan(\pi/4)=1$, sehingga $(H-1{,}5)/9=1$. Tinggi tiang $10{,}5$ meter.

**46.** Perubahan koordinat $(6\cos(2\pi/3),6\sin(2\pi/3))=(-3,3\sqrt3)$. Titik akhir $(1,-1+3\sqrt3)$.

**47.** Untuk mencapai $y=6$, ordinat meningkat 4. Kemiringan awal 1, maka absis meningkat 4. Titik tumbukan $(5,6)$, jarak $\sqrt{4^2+4^2}=4\sqrt2$. Setelah pantulan, arahnya $-\pi/4$; perjalanan tambahan $3\sqrt2$ memberi perubahan $(3,-3)$. Titik akhir $(8,3)$.

## 8. Evaluasi penguasaan

1. Sinar sudut $x$ melewati titik $(-5,-12)$. Tentukan keenam fungsi trig pada $x$.
2. Tentukan seluruh akar sinus dan kosinus dalam $[-2\pi,\pi]$. Tentukan pula semua titik ekstremum sinus pada interval yang sama.
3. Buktikan jangkauan kosinus adalah seluruh $[-1,1]$ berdasarkan lingkaran satuan, tidak berdasarkan tabel.
4. Buktikan bahwa $2\pi$ adalah periode fundamental kosinus, dan $\pi$ periode fundamental $|\cos x|$.
5. Tentukan paritas fungsi $\sec x+\csc x$ pada domain bersama, lalu berikan contoh yang mendukung kesimpulan.
6. Untuk $\tan x=3/4$, temukan semua pasangan yang mungkin untuk sinus dan kosinus. Pilih pasangan yang tepat bila $x$ di kuadran ketiga.
7. Jelaskan mengapa $\cot(\pi/2)$ dapat dihitung tetapi $1/\tan(\pi/2)$ tidak. Apakah kotangen invers komposisi tangen?
8. Dengan estimasi $\sin h\le h$ dan $\cos h>1/2$ ketika $0<h<1/2$, tunjukkan bahwa $\cot h>10^6$ untuk jarak $h$ yang cukup kecil. Tulis syarat eksplisit.
9. Tentukan arah perubahan tangen di $(-3\pi/2,-\pi/2)$ dan arah perilaku kiri serta kanan sekan di $x=-\pi/2$.
10. Seorang pengamat dengan tinggi mata 1,7 meter berdiri 15 meter dari bangunan pada tanah datar. Sudut elevasi puncak bangunan adalah $\pi/6$. Tentukan tinggi bangunan. Jelaskan asumsi geometris yang dibutuhkan.

## 9. Solusi evaluasi dan diagnosis

**1.** Jarak titik dari asal 13. Maka

```math
\sin x=-12/13,\quad
\cos x=-5/13,\quad
\tan x=12/5,\quad
\cot x=5/12,\quad
\sec x=-13/5,\quad
\csc x=-13/12.
```

Kedua fungsi hasil bagi pertama bertanda positif; kedua fungsi kebalikan koordinat bertanda negatif. Ini cocok dengan kuadran ketiga.

**2.** Akar sinus $-2\pi,-\pi,0,\pi$. Akar kosinus $-3\pi/2,-\pi/2,\pi/2$. Maksimum sinus di $-3\pi/2,\pi/2$ (nilai 1), minimum di $-\pi/2$ (nilai $-1$).

**3.** Semua koordinat horizontal lingkaran satuan berada dalam $[-1,1]$. Sebaliknya untuk setiap $c$ dalam interval tersebut, titik $(c,\sqrt{1-c^2})$ terletak pada lingkaran satuan dan mempunyai sudut berarah tertentu. Maka $\cos x=c$ dapat dicapai. Kedua arah sudah dibuktikan.

**4.** Rotasi penuh menjaga kosinus. Jika $T>0$ periode, $\cos T=\cos0=1$ sehingga $T=2n\pi$. Periode minimum $2\pi$.

Untuk nilai mutlak, rotasi setengah membalik tanda kosinus tetapi tidak mengubah besar: $|\cos(x+\pi)|=|\cos x|$. Jika $T>0$ periode, nilai mutlak kosinus di $\pi/2+T$ harus nol, memaksa $T=n\pi$. Periode minimum $\pi$.

**5.** Pada domain bersama, sekan genap dan kosekan ganjil. Jumlahnya bukan genap atau ganjil, sebab kedua komponen bukan fungsi nol. Contoh di $\pi/4$ nilainya $2\sqrt2$, sedangkan di $-\pi/4$ nilainya 0. Nol tidak sama dengan $2\sqrt2$ atau $-2\sqrt2$.

**6.** Pasangan $(\sin x,\cos x)=(3/5,4/5)$ atau $(-3/5,-4/5)$. Di kuadran ketiga keduanya negatif, sehingga pilih pasangan kedua.

**7.** Kotangen standar adalah $\cos x/\sin x$. Di $\pi/2$, hasilnya $0/1=0$. Tangen pada sudut itu meminta pembagian dengan nol, sehingga ekspresi kebalikannya tidak sah. Invers komposisi tangen (arctan pada cabang yang dipilih) menerima keluaran tangen dan mengembalikan sudut; kotangen tidak melakukan itu.

**8.** Dari estimasi, $\cot h=\cos h/\sin h>1/(2h)$. Pilih

```math
0<h<\frac1{2\cdot10^6}.
```

Syarat ini otomatis memenuhi $h<1/2$ dan menghasilkan $\cot h>10^6$.

**9.** Interval $(-3\pi/2,-\pi/2)$ diperoleh dengan translasi $-\pi$ dari cabang utama tangen; fungsi naik ketat. Untuk sekan di $-\pi/2$, kita memiliki $n=-1$ pada bentuk $\pi/2+n\pi$. Kiri menuju $-\infty$, kanan menuju $+\infty$.

**10.** $\tan(\pi/6)=1/\sqrt3$. Maka

```math
H=1{,}7+\frac{15}{\sqrt3}=1{,}7+5\sqrt3
```

meter. Asumsi: tanah datar, bangunan tegak lurus tanah, jarak diukur horizontal dari posisi pengamat ke kaki bangunan, dan sudut diukur dari garis mendatar pada tinggi mata.

### Gerbang kesiapan

Anda siap menuju transformasi gelombang apabila mampu:

- Menjelaskan perbedaan lingkaran satuan dan grafik fungsi trig.
- Memperoleh domain dan range setiap fungsi, bukan menebak dari gambar.
- Membuktikan periode positif terkecil, bukan hanya menunjukkan satu periode.
- Menentukan arah monoton pada interval yang tepat tanpa melewati masukan terlarang.
- Membuktikan arah perilaku satu sisi di dekat kutub dengan estimasi.
- Membedakan kebalikan nilai, invers komposisi, dan perluasan domain.

Jika kesulitan muncul pada tanda di kuadran, ulangi tabel titik orientasi dan bayangkan koordinat horizontal/vertikal titik lingkaran. Jika muncul pada asimtot, tulis dahulu tanda pembilang serta penyebut dari setiap sisi sebelum memutuskan arah tak hingga.
