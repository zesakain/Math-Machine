# Bab PC 8.1 C — Persamaan trigonometri dan fungsi invers

Kita telah menggunakan identitas trigonometri untuk mengubah ekspresi. Sekarang kita menggunakannya untuk menyelesaikan persamaan. Ketika sebuah persamaan mempunyai solusi, kita perlu menentukan semua solusi pada domain yang diizinkan, bukan hanya satu angka yang diberikan kalkulator.

Sinus, kosinus, dan tangen mengulang nilai. Karena itu, untuk mendefinisikan fungsi inversnya dengan keluaran tunggal, kita harus memilih cabang tertentu.

**Prasyarat:** lingkaran satuan, radian, kuadran, periode trigonometrik, rumus penjumlahan dan sudut ganda, persamaan kuadrat, sifat hasil kali nol, fungsi invers dan komposisi. Seluruh sudut ditulis dalam radian kecuali secara eksplisit memakai tanda derajat.

## 1. Membedakan persamaan, identitas, dan solusi

Identitas seperti

```math
\sin^2x+\cos^2x=1
```

berlaku bagi setiap $x$ real. Sebaliknya, persamaan $\sin x=1/2$ hanya berlaku bagi masukan tertentu.

Himpunan solusi dari suatu persamaan adalah seluruh masukan di dalam domain yang membuat kedua ruas terdefinisi dan sama. Kata solusi berkaitan dengan pemecahan atau penyelesaian; dalam matematika, suatu solusi harus memenuhi kondisi yang diberikan.

Untuk fungsi periodik, pencarian satu putaran memberi petunjuk. Tetapi jika domain seluruh real, kita harus menyertakan putaran ulang di kedua arah.

Misalnya $\sin(\pi/6)=1/2$. Ini satu solusi. Dalam putaran yang sama ada juga $5\pi/6$; dan karena periode sinus $2\pi$, setiap penambahan $2k\pi$ dengan $k\in\mathbb Z$ menghasilkan solusi lagi.

Kita akan memperoleh formula yang membuktikan bahwa daftar solusi tersebut lengkap.

### Domain terlebih dahulu

Jika kita menyelesaikan $\tan x=3$, domain mengecualikan $x=\pi/2+k\pi$, karena kosinus nol.

Jika ada pecahan $1/\sin x$, domain mengecualikan $x=k\pi$. Ketentuan ini tetap berlaku meskipun setelah manipulasi rumus terlihat lebih sederhana.

Aturan kerja:

1. Tentukan domain persamaan awal.
2. Lakukan transformasi yang sah.
3. Temukan seluruh kandidat solusi.
4. Keluarkan kandidat di luar domain atau yang tidak memenuhi persamaan semula.
5. Jika diberikan interval khusus, saring lagi ke interval tersebut dan hilangkan duplikasi.

**Kredit:** R1, Serge Lang, *Basic Mathematics* (1971), Bab 11 §§3–6, hlm. 264–280, perilaku grafik dan nilai kuadran serta identitas; R4, Michael Spivak, *Calculus*, edisi keempat 2008, Bab 4 hlm. 60–74, grafik, periode, dan batas bentuk gambar. Prosedur penyelesaian sistematis dikembangkan di sini.

## 2. Semua solusi persamaan sinus, kosinus, dan tangen

Kita mulai dengan sudut acuan $\alpha$ yang diketahui memenuhi persamaan. Nanti fungsi invers akan menyediakan cara memilih sudut acuan untuk setiap nilai yang sah, termasuk nilai yang bukan sudut istimewa.

### Persamaan sinus

Jika $\sin x=\sin\alpha$, identitas selisih sinus memberi

```math
0=\sin x-\sin\alpha
=2\cos\left(\frac{x+\alpha}2\right)
\sin\left(\frac{x-\alpha}2\right).
```

Hasil kali dua faktor nol jika setidaknya salah satu nol. Jadi ada dua kemungkinan.

Jika $\sin((x-\alpha)/2)=0$, maka $(x-\alpha)/2=k\pi$. Akibatnya $x=\alpha+2k\pi$.

Jika $\cos((x+\alpha)/2)=0$, maka $(x+\alpha)/2=\pi/2+k\pi$. Akibatnya $x=\pi-\alpha+2k\pi$.

Gabungkan:

```math
\sin x=\sin\alpha
\quad\Longleftrightarrow\quad
x=\alpha+2k\pi\text{ atau }x=\pi-\alpha+2k\pi,
\quad k\in\mathbb Z.
```

Setiap sudut dalam dua keluarga memenuhi persamaan asal oleh periode dan identitas $\sin(\pi-\alpha)=\sin\alpha$. Jadi tidak hanya arah perlu, tetapi juga arah cukup telah dibuktikan.

Contoh $\sin x=-\sqrt3/2$: pilih $\alpha=-\pi/3$. Semua solusi ialah $-\pi/3+2k\pi$ atau $4\pi/3+2k\pi$. Dalam interval $[0,2\pi)$, keluarga pertama memberi $5\pi/3$, keluarga kedua $4\pi/3$.

Jika nilai target 1 atau -1, kedua keluarga sebenarnya menghasilkan himpunan yang sama. Contoh $\sin x=1$ dengan $\alpha=\pi/2$: kedua formula memberi $x=\pi/2+2k\pi$. Tidak perlu menuliskan satu solusi dua kali.

Jika nilai target 0, solusi bisa disederhanakan menjadi $x=k\pi$, karena dua keluarga $2k\pi$ dan $\pi+2k\pi$ menggabungkan genap dan ganjil.

Jika target berada di luar $[-1,1]$, tidak ada solusi real.

### Persamaan kosinus

Gunakan identitas

```math
\cos x-\cos\alpha
=-2\sin\left(\frac{x+\alpha}2\right)
\sin\left(\frac{x-\alpha}2\right).
```

Maka

```math
\cos x=\cos\alpha
\quad\Longleftrightarrow\quad
x=\alpha+2k\pi\text{ atau }x=-\alpha+2k\pi,
\quad k\in\mathbb Z.
```

Keluarga kedua berasal dari sifat genap kosinus. Contoh $\cos x=-1/2$: pilih $\alpha=2\pi/3$, sehingga dua keluarga adalah $\pm2\pi/3+2k\pi$.

Jika target kosinus 1, pilih $\alpha=0$; kedua keluarga sama. Jika target -1, pilih $\alpha=\pi$, dan keluarga $\pi+2k\pi$ serta $-\pi+2k\pi$ juga sama sebagai himpunan.

Seperti sinus, target di luar $[-1,1]$ tidak dapat dicapai oleh kosinus real.

### Persamaan tangen

Andaikan $\tan x=\tan\alpha$, dan keduanya terdefinisi, sehingga $\cos x\ne0$ serta $\cos\alpha\ne0$.

Dengan mengalikan silang secara sah,

```math
\sin x\cos\alpha-\cos x\sin\alpha=0.
```

Ruas kiri adalah $\sin(x-\alpha)$. Jadi $x-\alpha=k\pi$ dan kita memperoleh

```math
\tan x=\tan\alpha
\quad\Longleftrightarrow\quad
x=\alpha+k\pi,\quad k\in\mathbb Z.
```

Sebaliknya, setiap sudut dalam keluarga itu mempertahankan tangen, dan kosinusnya tidak nol karena $\cos(\alpha+k\pi)=(-1)^k\cos\alpha$.

Contoh $\tan x=-1$: pilih $\alpha=-\pi/4$. Semua solusi ialah $-\pi/4+k\pi$. Dalam interval $[0,2\pi)$, solusinya $3\pi/4$ dan $7\pi/4$.

Tidak ada nilai real target tangen yang berada di luar citra tangen. Kita akan membuktikan keberadaan sudut acuan melalui cabang utama arktangen.

**Kredit:** R1 §§11.3–11.5, hlm. 264–277 (grafik, tangen dan identitas penjumlahan); R4 Ch4 hlm. 63–65, 71–72, periodisitas serta transformasi. Formula solusi lengkap dibuktikan dari identitas selisih dan sifat hasil kali nol.

## 3. Memilih solusi pada suatu interval

Bila solusi umum berbentuk $x=a+kT$ dengan $T>0$, dan kita hanya menginginkan solusi pada $[L,U)$, maka

```math
L\le a+kT<U.
```

Kurangkan $a$ lalu bagi dengan $T>0$:

```math
\frac{L-a}T\le k<\frac{U-a}T.
```

Ambil semua bilangan bulat dalam interval tersebut. Gunakan syarat ujung terbuka atau tertutup sesuai soal.

Contoh: selesaikan $\cos x=\sqrt2/2$ pada $[-\pi,3\pi]$.

Solusi umum: $x=\pi/4+2k\pi$ atau $x=-\pi/4+2k\pi$.

Untuk keluarga pertama, batas indeks ialah $-5/8\le k\le11/8$. Bilangan bulatnya 0 dan 1, memberi $\pi/4,9\pi/4$.

Untuk keluarga kedua, batas indeks ialah $-3/8\le k\le13/8$. Bilangan bulatnya 0 dan 1, memberi $-\pi/4,7\pi/4$.

Jadi solusi dalam interval tersebut adalah

```math
\{-\pi/4,\ \pi/4,\ 7\pi/4,\ 9\pi/4\}.
```

### Ujung interval: nol dan dua pi bisa berbeda sebagai bilangan real

Untuk $\sin x=0$, solusi pada $[0,2\pi)$ adalah $0,\pi$. Jika interval diganti $[0,2\pi]$, solusinya $0,\pi,2\pi$.

Walaupun sudut 0 dan $2\pi$ menunjukkan titik lingkaran yang sama, keduanya adalah masukan real berbeda. Jangan menghapus salah satunya jika kedua ujung diterima. Duplikasi yang harus dihapus adalah kemunculan angka real yang persis sama lebih dari sekali dalam daftar.

### Argumen linear yang bukan sekadar x

Untuk $\sin(3x-\pi/2)=\sqrt2/2$, pilih sudut acuan $\pi/4$. Kita menyelesaikan dua persamaan linear:

```math
3x-\pi/2=\pi/4+2k\pi
\quad\text{atau}\quad
3x-\pi/2=3\pi/4+2k\pi.
```

Maka

```math
x=\pi/4+\frac{2k\pi}{3}
\quad\text{atau}\quad
x=\frac{5\pi}{12}+\frac{2k\pi}{3}.
```

Jika diminta solusi pada $[0,\pi)$, keluarga pertama memberi $\pi/4,11\pi/12$, dan keluarga kedua hanya $5\pi/12$. Semuanya diuji melalui substitusi argumen, bukan dengan menebak periode dari bentuk dasar.

Untuk argumen $Bx+C$ dengan $B<0$, pembagian ketaksamaan untuk membatasi indeks harus membalik tanda ketika memang membagi oleh bilangan negatif. Alternatif yang lebih mudah adalah menulis keluarga akhir dengan periode positif $2\pi/|B|$ atau $\pi/|B|$, dan mengganti indeks $k\mapsto-k$.

Jika $B=0$, tidak ada persamaan sudut yang perlu diselesaikan. Nilai fungsi konstan: semua masukan dalam domain dapat menjadi solusi atau tidak ada sama sekali, tergantung kesamaan konstanta. Pada tangen, ingat bahwa konstanta argumen mungkin merupakan sudut terlarang.

**Kredit:** R4 Ch4 problem 14, hlm. 72, transformasi argumen; R1 §§11.3–11.5, hlm. 264–277. Metode pembatasan indeks dan contoh dirancang orisinal.

## 4. Persamaan yang dapat direduksi menjadi polinomial

Banyak persamaan trigonometri mengandung $\sin^2x,\cos^2x$ atau $\tan^2x$. Jika kita dapat menulis semua suku dalam satu fungsi, kita bisa menggunakan substitusi.

Contoh:

```math
2\cos^2x-\cos x-1=0.
```

Ambil $u=\cos x$. Maka

```math
2u^2-u-1=(2u+1)(u-1)=0.
```

Diperoleh $u=-1/2$ atau $u=1$. Kedua nilai berada dalam citra kosinus, sehingga keduanya sah.

Kembalikan substitusi: $\cos x=-1/2$ memberi $x=\pm2\pi/3+2k\pi$, sedangkan $\cos x=1$ memberi $x=2k\pi$.

Contoh berbeda: jika substitusi menghasilkan $u=3$ atau $u=-1/2$ dengan $u=\cos x$, akar 3 harus ditolak. Ia akar persamaan polinomial antara $u$, tetapi tidak dapat dihasilkan oleh $\cos x$.

### Menggunakan identitas sudut ganda

Selesaikan

```math
\cos(2x)=1+\sin x.
```

Gunakan $\cos(2x)=1-2\sin^2x$:

```math
1-2\sin^2x=1+\sin x.
```

Kurangkan 1, pindahkan suku:

```math
\sin x(2\sin x+1)=0.
```

Maka $\sin x=0$ atau $\sin x=-1/2$. Solusi pertama $x=k\pi$. Solusi kedua $x=-\pi/6+2k\pi$ atau $x=7\pi/6+2k\pi$.

Jika kita membagi langsung dengan $\sin x$, keluarga $\sin x=0$ hilang. Ketika suatu faktor bisa nol, metode faktorisasi lebih aman daripada pembagian.

### Jangan menghapus salah satu tanda akar

Misalkan $\sin^2x=3/4$. Mengambil akar kuadrat memberi

```math
|\sin x|=\sqrt3/2.
```

Jadi $\sin x=\sqrt3/2$ **atau** $\sin x=-\sqrt3/2$. Dalam interval $[0,2\pi)$, ada empat akar: $\pi/3,2\pi/3,4\pi/3,5\pi/3$.

Sebaliknya, apabila kita menguadratkan kedua ruas, kandidat baru bisa muncul. Persamaan $\cos x=1/2$ mempunyai solusi $x=\pm\pi/3+2k\pi$. Jika dikuadratkan sehingga $\cos^2x=1/4$, kandidat dengan $\cos x=-1/2$ ikut muncul. Kandidat tersebut harus ditolak oleh pemeriksaan persamaan asal.

### Penjumlahan fungsi sefrekuensi

Persamaan

```math
3\sin x+4\cos x=5
```

dapat diubah menjadi satu kosinus. Ambil $\phi$ yang memenuhi $\cos\phi=4/5$ dan $\sin\phi=3/5$.

Dengan rumus selisih sudut,

```math
3\sin x+4\cos x=5\cos(x-\phi).
```

Persamaan menjadi $\cos(x-\phi)=1$, dengan solusi $x=\phi+2k\pi$. Nilai $\phi$ bukan sudut istimewa yang harus kita tebak. Nanti kita dapat menulis $\phi=\arctan(3/4)$ karena $\phi$ berada di kuadran pertama.

Contoh ini juga menunjukkan bahwa target lebih besar dari 5 tidak mungkin dicapai, karena bentuk gabungan mempunyai amplitudo 5.

## 5. Fungsi resiprokal dan pemeriksaan domain

Dalam persamaan dengan pecahan, kita sering mengalikan kedua ruas dengan penyebut. Langkah ini hanya reversibel bila penyebut tidak nol.

Contoh:

```math
\frac{1-\cos^2x}{\sin x}=0.
```

Domainnya $\sin x\ne0$. Dengan identitas, pembilang adalah $\sin^2x$, sehingga ruas kiri sama dengan $\sin x$ pada domain tersebut.

Persamaan yang terlihat setelah pencoretan adalah $\sin x=0$. Semua kandidat justru melanggar syarat domain. Maka persamaan asal tidak mempunyai solusi.

Contoh lain:

```math
\tan x=\sin x.
```

Syarat awal $\cos x\ne0$. Kalikan dengan $\cos x$:

```math
\sin x=\sin x\cos x
\quad\Longleftrightarrow\quad
\sin x(1-\cos x)=0.
```

Faktor pertama memberi $x=k\pi$, faktor kedua memberi $x=2k\pi$. Keluarga kedua sudah termasuk keluarga pertama. Semua $x=k\pi$ memiliki kosinus $\pm1$, jadi seluruhnya sah.

### Persamaan sekan, kosekan, dan kotangen

Dengan definisi $\sec x=1/\cos x$, persamaan $\sec x=-2$ berarti $\cos x=-1/2$, dengan domain $\cos x\ne0$ yang otomatis dipenuhi oleh solusi.

Persamaan $\csc x=0$ tidak memiliki solusi real: pembilang 1 tak pernah nol. Persamaan $\csc x=2$ berarti $\sin x=1/2$, dengan domain $\sin x\ne0$.

Untuk kotangen, gunakan definisi umum

```math
\cot x=\frac{\cos x}{\sin x},\qquad \sin x\ne0.
```

Jika kita menulis $1/\tan x$, domainnya lebih sempit: tangen harus terdefinisi dan taknol. Jadi bentuk $1/\tan x$ tidak dapat dianggap sama dengan kotangen pada titik $x=\pi/2+k\pi$, tempat kotangen 0 tetapi tangen sendiri tidak terdefinisi.

Contoh $\cot x=0$ justru mempunyai solusi $x=\pi/2+k\pi$. Jangan mengubahnya menjadi $\tan x=1/0$.

Untuk target kotangen nonnol, misalnya $\cot x=3$, kita boleh mengambil kebalikan dan memperoleh $\tan x=1/3$. Verifikasi pada domain awal tetap diperlukan.

### Strategi pemeriksaan

Syarat $\sin x\ne0$ atau $\cos x\ne0$ mudah diperiksa setelah solusi dinyatakan sebagai kelipatan sudut. Namun untuk solusi yang ditulis dengan fungsi invers atau aproksimasi desimal, periksa nilai trigonometrik melalui identitas yang sah, bukan melalui pembulatan terlalu dini.

Jika transformasi hanya memberikan implikasi satu arah (misalnya penguadratan), periksa kandidat secara langsung. Jika transformasi berupa identitas dengan domain yang sama dan operasi balik sah, pembuktian ekuivalensi dapat menjadi pemeriksaan umum bagi seluruh keluarga.

**Kredit:** R1 §11.4 hlm. 266–271, fungsi tangen/kotangen/sekan/kosekan dan identitas resiprokal; §11.5 hlm. 272–277, sudut ganda; R4 Ch4 hlm. 60–74, domain dan transformasi. Keluarga persamaan, manipulasi, dan pemeriksaan kandidat dibuat orisinal.

## 6. Mengapa invers trigonometri memerlukan cabang

Sebuah fungsi memiliki invers sebagai fungsi dari kodomain kembali ke domain bila fungsi asal bijektif: tiap keluaran yang dijanjikan dicapai oleh tepat satu masukan.

Sinus pada seluruh $\mathbb R$ tidak injektif. Contohnya $\sin0=\sin\pi=0$, meskipun 0 dan $\pi$ berbeda. Untuk suatu keluaran $u=0$, invers yang seharusnya mengembalikan kedua masukan sekaligus tidak dapat menjadi fungsi dengan satu keluaran.

Kita dapat memilih suatu interval sudut tempat sinus benar-benar mencakup $[-1,1]$ tanpa pengulangan. Sinus pada interval $[-\pi/2,\pi/2]$ melakukan hal tersebut.

Interval yang dipilih untuk menjadikan pemetaan invers bernilai tunggal disebut *cabang* (branch). Cabang utama adalah pilihan konvensional yang akan kita pakai di seluruh bab. Pemilihan cabang tidak menghapus solusi persamaan pada interval lain; ia menentukan keluaran fungsi invers.

### Arcsinus (arcsin)

Definisikan restriksi sinus:

```math
s:[-\pi/2,\pi/2]\longrightarrow[-1,1],
\qquad s(\theta)=\sin\theta.
```

Mengapa ini bijektif? Pada setengah lingkaran satuan sebelah kanan, untuk setiap tinggi $u$ di antara -1 dan 1, titiknya mempunyai koordinat

```math
(\sqrt{1-u^2},u).
```

Koordinat mendatarnya unik karena dipilih nonnegatif. Titik itu berada pada busur dari sudut $-\pi/2$ ke $\pi/2$. Setiap titik pada busur ini mempunyai tepat satu sudut dalam interval tersebut. Ini memberi keberadaan dan keunikan sudut (termasuk kedua ujung).

Inversnya didefinisikan:

```math
\arcsin:[-1,1]\longrightarrow[-\pi/2,\pi/2].
```

Bila $\theta=\arcsin u$, maka $\sin\theta=u$ dan $\theta$ berada dalam cabang utama.

Contoh $\arcsin(-1/2)=-\pi/6$, bukan $7\pi/6$, meskipun kedua sudut mempunyai sinus -1/2. Hanya yang pertama berada dalam cabang utama.

Nilai $\arcsin(1)=\pi/2$ dan $\arcsin(-1)=-\pi/2$. Kedua ujung domain sah, karena konstruksi titik lingkaran tetap berlaku ketika koordinat mendatar nol. Dalam bab ini kedua ujung dipastikan melalui geometri, bukan dugaan dari tanda ketaksamaan yang kadang tidak jelas pada transkripsi sumber.

### Arckosinus (arccos)

Pilih restriksi

```math
c:[0,\pi]\longrightarrow[-1,1],
\qquad c(\theta)=\cos\theta.
```

Pada setengah lingkaran bagian atas, untuk setiap koordinat mendatar $u\in[-1,1]$, koordinat vertikalnya $\sqrt{1-u^2}$. Titik tersebut unik dan sudutnya berada di $[0,\pi]$.

Maka

```math
\arccos:[-1,1]\longrightarrow[0,\pi].
```

Contoh $\arccos(-\sqrt2/2)=3\pi/4$. Nilai $-3\pi/4$ juga memiliki kosinus yang sama, tetapi di luar cabang utama.

Nilai $\arccos(1)=0$, $\arccos(0)=\pi/2$, dan $\arccos(-1)=\pi$.

### Arktangen (arctan)

Restriksi tangen yang kita pilih:

```math
t:(-\pi/2,\pi/2)\longrightarrow\mathbb R,
\qquad t(\theta)=\tan\theta.
```

Untuk setiap $u$ real, pertimbangkan arah dari titik $(0,0)$ menuju titik $(1,u)$. Arah tersebut berada pada sisi kanan bidang. Sudutnya unik dalam $(-\pi/2,\pi/2)$, dan rasio koordinat vertikal terhadap horizontalnya ialah $u$.

Sebaliknya, tangen suatu sudut dalam cabang ini menunjuk ke satu arah tersebut karena komponen horizontal positif. Maka tangen terbatas itu bijektif.

```math
\arctan:\mathbb R\longrightarrow(-\pi/2,\pi/2).
```

Contoh $\arctan(1)=\pi/4$; $\arctan(-\sqrt3)=-\pi/3$. Tidak ada masukan real yang menghasilkan keluaran $\pi/2$ atau $-\pi/2$, karena kedua sudut itu tidak termasuk cabang tangen.

### Tabel cabang utama

| Fungsi invers | Domain masukan | Citra sudut | Arah |
| --- | --- | --- | --- |
| $\arcsin$ | $[-1,1]$ | $[-\pi/2,\pi/2]$ | naik |
| $\arccos$ | $[-1,1]$ | $[0,\pi]$ | turun |
| $\arctan$ | $\mathbb R$ | $(-\pi/2,\pi/2)$ | naik |

Arah naik/turun mengikuti gerakan tinggi atau mendatar pada busur yang dipilih, atau perubahan kemiringan sinar untuk tangen. Kita tidak memakai turunan untuk menentukan arah tersebut.

**Kredit:** R1 §11.3 hlm. 264–266 dan §11.4 hlm. 266–271, sifat garis/busur dan tangen; R1 §14.2 hlm. 351–359, definisi invers dua arah; R3, Thompson–Gardner, *Calculus Made Easy*, edisi 1998, Pendahuluan 1 hlm. 10–17, fungsi satu-ke-satu, domain, dan citra, khususnya contoh arcsinus hlm. 15; R7 VI §1 hlm. 273–289, fungsi invers. Bukti geometri memastikan batas cabang secara eksplisit.

## 7. Grafik invers melalui pencerminan

Jika fungsi $f:S\to T$ bijektif, grafiknya berisi titik $(x,f(x))$. Invers mempunyai titik $(f(x),x)$. Menukar koordinat adalah pencerminan terhadap garis $y=x$.

Artinya untuk menggambar grafik $\arcsin$, pertama gambar grafik sinus hanya pada $[-\pi/2,\pi/2]$. Cerminkan setiap titik kurva terbatas tersebut terhadap garis $y=x$. Grafik hasilnya mempunyai domain mendatar $[-1,1]$ dan rentang vertikal $[-\pi/2,\pi/2]$.

Titik sinus $(\pi/6,1/2)$ berubah menjadi $(1/2,\pi/6)$ pada grafik arcsinus. Titik ujung $(\pi/2,1)$ menjadi $(1,\pi/2)$.

Grafik $\arccos$ diperoleh dari pencerminan kosinus pada $[0,\pi]$. Kurva berawal di $(-1,\pi)$, melewati $(0,\pi/2)$ dan berakhir di $(1,0)$.

Grafik $\arctan$ diperoleh dari pencerminan tangen pada $(-\pi/2,\pi/2)$. Titik $(\pi/4,1)$ menjadi $(1,\pi/4)$. Kedua batas sudut $\pm\pi/2$ tidak pernah dicapai oleh masukan real berhingga. Kita belum menggunakan formalitas limit untuk mendeskripsikan perilaku di ujung tak terbatas.

Jika seluruh grafik sinus dicerminkan tanpa restriksi, hasilnya adalah relasi dengan banyak keluaran pada satu masukan, bukan grafik fungsi invers. Ini sebab uji garis horizontal pada fungsi asal diperlukan.

### Notasi invers bukan pangkat negatif dari nilai trig

Notasi $\arcsin x$ dan $\sin^{-1}x$ dapat digunakan untuk fungsi invers sinus pada konvensi tertentu. Namun $(\sin x)^{-1}=1/\sin x$ adalah kebalikan perkalian, yaitu kosekan ketika terdefinisi.

Agar tidak rancu, buku ini memakai $\arcsin,\arccos,\arctan$ untuk fungsi invers. Penempatan tanda kurung dan makna operasi harus dibedakan.

### Solusi umum dengan sudut bukan istimewa

Kini kita dapat menyelesaikan $\sin x=u$ bagi setiap $u\in[-1,1]$. Definisikan $\alpha=\arcsin u$ pada cabang utama. Dari bagian 2,

```math
x=\alpha+2k\pi
\quad\text{atau}\quad
x=\pi-\alpha+2k\pi.
```

Untuk $\cos x=v$ dengan $v\in[-1,1]$, ambil $\beta=\arccos v$, sehingga $x=\pm\beta+2k\pi$.

Untuk $\tan x=w$ dengan $w\in\mathbb R$, ambil $\gamma=\arctan w$, sehingga $x=\gamma+k\pi$.

Misalnya $\sin x=2/5$. Sudut $\arcsin(2/5)$ merupakan jawaban eksak walaupun bukan kelipatan sederhana dari $\pi$. Kita tidak harus menghafal nilai desimalnya. Kalkulator dalam mode radian memberi aproksimasi sekitar $0.4115$; keluarga lainnya memiliki sudut acuan sekitar $2.7301$. Jangan gunakan angka pembulatan sebagai pengganti formula eksak saat memeriksa akar.

Contoh $\tan(2x)=7/3$ mempunyai seluruh solusi $x=(1/2)\arctan(7/3)+k\pi/2$. Karena $\arctan(7/3)$ berada pada cabang yang sah, tangen pada setiap solusi terdefinisi.

**Kredit:** R1 §14.2 hlm. 351–359, invers dan tipe; R4 Ch4 hlm. 60–74, grafik dan pertukaran koordinat; R3 Pendahuluan 1 hlm. 10–17, grafik serta domain; R7 VI §1 hlm. 273–289, gagasan fungsi invers.

## 8. Dua arah komposisi: identitas dengan syarat cabang

Berdasarkan definisi invers, kita mempunyai

```math
\sin(\arcsin u)=u\quad(-1\le u\le1),
\qquad
\cos(\arccos u)=u\quad(-1\le u\le1).
```

Dan untuk setiap real $u$,

```math
\tan(\arctan u)=u.
```

Ini berlaku pada seluruh domain fungsi invers, karena keluaran invers memang dipilih di domain restriksi trig.

Arah sebaliknya berbeda:

```math
\arcsin(\sin x)=x
\quad\text{hanya jika }x\in[-\pi/2,\pi/2].
```

Di luar interval itu, komposisi masih terdefinisi pada semua real, tetapi menghasilkan sudut lain dalam cabang utama yang mempunyai nilai sinus sama.

Contoh $x=5\pi/6$. Sinusnya $1/2$. Karena $\arcsin(1/2)=\pi/6$, komposisi menghasilkan $\pi/6$, bukan $5\pi/6$.

Untuk arccos, identitas $\arccos(\cos x)=x$ hanya berlaku pada $[0,\pi]$. Untuk arctan, identitas $\arctan(\tan x)=x$ hanya berlaku pada $(-\pi/2,\pi/2)$; komposisi di luar cabang masih terdefinisi kecuali sudut tempat tangen tidak terdefinisi.

### Rumus lipatan untuk arcsinus

Pada tiap interval yang berpusat di $k\pi$ dengan $k\in\mathbb Z$, tulis $x=k\pi+u$, dengan $u\in[-\pi/2,\pi/2]$.

Karena $\sin(k\pi+u)=(-1)^k\sin u$ dan sinus ganjil, maka

```math
\arcsin(\sin x)=(-1)^k(x-k\pi)
\quad\text{jika }k\pi-\pi/2\le x\le k\pi+\pi/2.
```

Ruas kanan berada di cabang utama dan memiliki sinus yang tepat, jadi benar menurut keunikan invers.

Ujung bersama antara dua interval menghasilkan nilai sama dari kedua formula; misalnya pada $x=\pi/2$, interval $k=0$ menghasilkan $\pi/2$ dan interval $k=1$ menghasilkan $-(\pi/2-\pi)=\pi/2$.

Contoh $x=-7\pi/6$. Pilih $k=-1$ sehingga $u=x+\pi=-\pi/6$. Rumus memberi $(-1)^{-1}u=\pi/6$.

### Rumus lipatan untuk arckosinus

Pilih bilangan bulat $k$ sehingga $u=x-2k\pi$ berada di $[0,2\pi)$. Ini adalah pengurangan sudut modulo satu putaran.

Jika $0\le u\le\pi$, ia sudah berada di cabang utama. Jika $\pi<u<2\pi$, sudut $2\pi-u$ berada di $[0,\pi]$ dan mempunyai kosinus sama.

```math
\arccos(\cos x)=
\begin{cases}
u,&0\le u\le\pi,\\
2\pi-u,&\pi<u<2\pi,
\end{cases}
\quad u=x-2k\pi\in[0,2\pi).
```

Contoh $x=-3\pi/4$. Ambil $u=5\pi/4$. Karena $u>\pi$, keluaran $2\pi-5\pi/4=3\pi/4$.

### Rumus lipatan untuk arktangen

Tangen berperiode $\pi$. Untuk setiap $x$ yang bukan $\pi/2+k\pi$, ada tepat satu bilangan bulat $k$ sehingga

```math
-\pi/2<x-k\pi<\pi/2.
```

Maka

```math
\arctan(\tan x)=x-k\pi.
```

Contoh $x=7\pi/6$. Dengan $k=1$, keluaran $\pi/6$. Contoh $x=-3\pi/4$, pilih $k=-1$, keluaran $\pi/4$.

Di titik $\pi/2+k\pi$, rumus lipatan tidak memberikan nilai karena tangen pada masukan tersebut memang tidak terdefinisi. Tidak seperti lipatan arcsinus, tidak ada dua ujung bercabang yang harus disatukan.

**Kredit:** R1 §14.2 hlm. 351–359, invers dua arah dan identitas bertipe; R1 §§11.3–11.5 hlm. 264–277, periode dan simetri; R7 VI §1 hlm. 273–289. Formula lipatan serta pembuktian melalui keunikan invers dikembangkan di sini.

## 9. Komposisi campuran: nilai dan tanda dari segitiga satuan

Dalam suatu komposisi seperti $\cos(\arcsin u)$, kita tidak mempunyai identitas invers langsung. Namun kita dapat menggunakan sudut cabang utama dan lingkaran satuan.

### Kosinus dari arcsinus

Ambil $\theta=\arcsin u$ dengan $u\in[-1,1]$. Maka $\sin\theta=u$ dan $\theta\in[-\pi/2,\pi/2]$. Karena kosinus nonnegatif pada cabang tersebut,

```math
\cos(\arcsin u)=\sqrt{1-u^2}.
```

Tanda positif diperoleh dari cabang, bukan hasil pengambilan akar kuadrat yang sembarang.

Contoh $\cos(\arcsin(-3/5))=\sqrt{1-9/25}=4/5$.

Jika kita hendak menghitung tangen, maka

```math
\tan(\arcsin u)=\frac{u}{\sqrt{1-u^2}},
\qquad -1<u<1.
```

Kedua ujung dikeluarkan karena kosinus sudut nol. Jadi domain komposisi ini lebih sempit daripada domain arcsinus.

### Sinus dari arckosinus

Ambil $\theta=\arccos u$. Karena $\theta\in[0,\pi]$, sinus nonnegatif. Maka

```math
\sin(\arccos u)=\sqrt{1-u^2},
\qquad -1\le u\le1.
```

Tangen dari arccos:

```math
\tan(\arccos u)=\frac{\sqrt{1-u^2}}{u},
\qquad -1\le u\le1,\ u\ne0.
```

Untuk $u<0$, hasil ini negatif, sesuai sudut kuadran kedua. Untuk $u=\pm1$, hasilnya nol dan sah. Titik $u=0$ dikeluarkan karena sudutnya $\pi/2$.

### Sinus dan kosinus dari arktangen

Ambil $\theta=\arctan u$ dengan $u$ real. Sinar menuju $(1,u)$ mempunyai panjang $\sqrt{1+u^2}$. Titik lingkaran satuannya diperoleh dengan membagi kedua koordinat dengan panjang tersebut.

Jadi

```math
\sin(\arctan u)=\frac{u}{\sqrt{1+u^2}},
\qquad
\cos(\arctan u)=\frac1{\sqrt{1+u^2}}.
```

Kosinus positif untuk semua $u$, karena cabang arktangen berada di sisi kanan lingkaran. Sinus mempunyai tanda sama dengan $u$.

Contoh untuk $u=-2$, sinus dari arktangen ialah $-2/\sqrt5$, kosinusnya $1/\sqrt5$. Kita tidak perlu mencari desimal sudut untuk mendapatkan kedua nilai ini.

### Komposisi resiprokal

Dari rumus di atas,

```math
\sec(\arcsin u)=\frac1{\sqrt{1-u^2}},
\qquad -1<u<1.
```

Dan

```math
\csc(\arccos u)=\frac1{\sqrt{1-u^2}},
\qquad -1<u<1.
```

Sebaliknya $\sec(\arctan u)=\sqrt{1+u^2}$ pada semua real karena kosinus selalu positif.

Fungsi $\csc(\arctan u)=\sqrt{1+u^2}/u$ mengecualikan $u=0$. Fungsi $\cot(\arctan u)=1/u$ juga mengecualikan nol. Setiap domain komposisi berasal dari domain fungsi luar **dan** citra tahap dalam.

**Kredit:** R1 §11.4 hlm. 266–271, rasio koordinat dan tanda kuadran; R1 §14.2 hlm. 351–353, komposisi pemetaan; R7 VI §1 hlm. 273–289, konsep fungsi dan invers. Rumus komposisi dan syarat domain diturunkan dari cabang utama secara eksplisit.

## 10. Hubungan antarfungsi invers dan penyelesaian persamaan arc

Untuk $u\in[-1,1]$, ambil $\alpha=\arcsin u$. Maka $\alpha\in[-\pi/2,\pi/2]$.

Sudut $\beta=\pi/2-\alpha$ berada di $[0,\pi]$ dan memenuhi $\cos\beta=\sin\alpha=u$. Keunikan cabang arccos memberi $\beta=\arccos u$. Jadi

```math
\arcsin u+\arccos u=\pi/2.
```

Sifat simetri juga memberi $\arcsin(-u)=-\arcsin u$ serta $\arctan(-u)=-\arctan u$. Untuk arccos, karena $\cos(\pi-\theta)=-\cos\theta$, berlaku $\arccos(-u)=\pi-\arccos u$.

### Persamaan dengan fungsi arc pada kedua ruas

Selesaikan $\arcsin(2x)=\pi/6$. Domain awal $-1\le2x\le1$, yakni $x\in[-1/2,1/2]$.

Karena ruas kanan berada dalam cabang arcsinus, kita bisa mengambil sinus kedua ruas dan memperoleh $2x=1/2$, sehingga $x=1/4$.

Kandidat berada dalam domain. Substitusi kembali memberi $\arcsin(1/2)=\pi/6$. Maka akar sah dan unik.

Sekarang ganti ruas kanan dengan $5\pi/6$. Persamaan $\arcsin(2x)=5\pi/6$ tidak memiliki solusi, karena ruas kanan di luar citra arcsinus. Mengambil sinus kedua ruas masih menghasilkan kandidat $x=1/4$, tetapi tidak mengembalikan persamaan semula.

Perhatikan: fungsi luar yang kita terapkan pada kedua ruas tidak selalu injektif pada seluruh nilai yang mungkin, sehingga transformasi dapat kehilangan ekuivalensi.

### Persamaan dengan fungsi arc campuran

Selesaikan

```math
\arcsin x=\arccos x.
```

Domain bersama $x\in[-1,1]$. Gunakan identitas penjumlahan: $2\arcsin x=\pi/2$. Maka $\arcsin x=\pi/4$. Sudut ini masuk cabang, sehingga $x=\sin(\pi/4)=\sqrt2/2$.

Contoh yang melibatkan kuadrat:

```math
\arctan(x^2-1)=\pi/4.
```

Karena ruas kanan dalam cabang arktangen, ambil tangen: $x^2-1=1$, sehingga $x=\pm\sqrt2$. Keduanya sah karena argumen arktangen boleh sembarang real.

### Perbandingan tanda dalam komposisi

Misalkan kita ingin mengevaluasi $\arcsin(\cos x)$ pada $x=7\pi/6$. Kosinus di sana $-\sqrt3/2$. Sudut cabang utama dengan sinus nilai itu adalah $-\pi/3$. Jadi keluaran $-\pi/3$.

Kita juga dapat menulis $\cos x=\sin(\pi/2-x)$, sehingga $\arcsin(\cos x)=\arcsin(\sin(\pi/2-x))$. Namun ekspresi di dalam sinus mungkin berada di luar cabang; kita harus menerapkan lipatan. Tidak boleh langsung menulis $\pi/2-x$ pada semua real.

Untuk mengingat prinsip umum, tanyakan setiap kali:

1. Operasi mana yang dijalankan dahulu?
2. Apa domain operasi pertama?
3. Apa citra atau keluaran yang mungkin, termasuk tanda yang menentukan kuadran?
4. Apakah keluaran tersebut berada dalam domain operasi kedua?
5. Bila fungsi invers muncul setelah fungsi asal, apakah masukan sudah berada di cabang yang dipilih?

**Kredit:** R1 §11.5 hlm. 272–277, identitas selisih dan simetri; R1 §14.2 hlm. 351–359, invers serta komposisi; R7 VI §1 hlm. 273–289. Contoh persamaan dengan fungsi arc dan penolakan kandidat dibuat orisinal.

## 11. Catatan istilah dan cara mengetahui hasil

- **Persamaan** berkaitan dengan *equation*, dari Latin mengenai menyamakan. Ia memberi kondisi yang harus dipenuhi oleh solusi.
- **Identitas** (*identity*) berkaitan dengan kesamaan. Pada matematika, identitas menyatakan kesamaan pada seluruh domain yang ditetapkan.
- **Restriksi** berarti pembatasan domain. Restriksi sinus ke satu busur berbeda dari sinus pada seluruh real.
- **Cabang** (*branch*) merupakan istilah untuk salah satu pilihan bagian yang memberikan pemetaan terbalik tunggal.
- **Arc** berkaitan dengan Latin *arcus*, busur. Arcsinus, arckosinus dan arktangen mengembalikan sudut utama yang dipilih, bukan nilai resiprokal trigonometrik.
- **Principal** atau utama berarti yang dipilih sebagai konvensi dasar. Pilihan interval bukan satu-satunya restriksi yang mungkin, tetapi digunakan konsisten.
- **Kuadran** berasal dari akar yang bermakna bagian keempat. Tanda koordinat pada kuadran menentukan tanda fungsi trigonometrik.
- **Resiprokal** berkaitan dengan pembalikan atau hubungan timbal balik; kebalikan perkalian $1/y$ berbeda dari invers pemetaan.
- **Kandidat** adalah masukan yang diperoleh dalam proses penyelesaian tetapi belum tentu solusi; verifikasi menentukan penerimaannya.

Rujukan leksikal: [equation](https://www.merriam-webster.com/dictionary/equation), [identity](https://www.merriam-webster.com/dictionary/identity), [restrict](https://www.merriam-webster.com/dictionary/restrict), [branch](https://www.merriam-webster.com/dictionary/branch), [arc](https://www.merriam-webster.com/dictionary/arc), [principal](https://www.merriam-webster.com/dictionary/principal), [quadrant](https://www.merriam-webster.com/dictionary/quadrant), [reciprocal](https://www.merriam-webster.com/dictionary/reciprocal).

Cara mengetahui hasil:

- Identitas selisih dan sifat hasil kali nol membuktikan seluruh solusi, tidak hanya satu contoh.
- Restriksi domain dan syarat faktor taknol menjaga keabsahan transformasi. Penguadratan dapat memperbesar himpunan kandidat.
- Cabang ditentukan oleh pilihan interval, tetapi keberadaan dan keunikan sudut dibuktikan dari geometri.
- Komposisi dua arah hanya menjadi identitas pada tipe yang sesuai; hasil lain merupakan lipatan akibat periodisitas.
- Aproksimasi sudut dari kalkulator membantu penafsiran, sedangkan ekspresi arc dan batas cabang menentukan solusi eksak.
- Estimasi limit trigonometrik dan kalkulus belum digunakan dalam bab ini.

## 12. Latihan bertingkat

**Tingkat A — keluarga solusi dan pembatasan interval.**

1. Tentukan seluruh solusi real $\sin x=\sqrt2/2$.

2. Tentukan seluruh solusi real $\sin x=-1$.

3. Selesaikan $\sin x=3/2$.

4. Tentukan semua $x$ dengan $\cos x=\sqrt3/2$.

5. Tentukan semua $x$ dengan $\cos x=1$.

6. Selesaikan $\cos x=-1$ pada $[-2\pi,2\pi]$.

7. Selesaikan $\tan x=\sqrt3$ pada $[-\pi,\pi]$.

8. Selesaikan $\tan x=0$ pada $[0,2\pi]$.

9. Selesaikan $\sin x=0$ pada $(-\pi,\pi]$.

10. Selesaikan $\sin x=-1/2$ pada $[0,4\pi)$.

11. Selesaikan $\cos(2x)=0$ pada $[0,\pi]$.

12. Tentukan semua solusi $\sin(2x+\pi/3)=1$.

13. Tentukan semua solusi $\cos(-3x+\pi/6)=1/2$.

14. Selesaikan $\tan(3x-\pi/4)=1$ pada $[0,\pi/2]$.

15. Selesaikan $\sin(0x+\pi/3)=\sqrt3/2$ dan jelaskan kasusnya.

**Tingkat B — persamaan aljabar trigonometri serta domain.**

16. Selesaikan $2\sin^2x-3\sin x+1=0$ pada $[0,2\pi)$.

17. Selesaikan $\cos^2x-\cos x-2=0$ pada $[0,2\pi)$.

18. Selesaikan $\tan^2x-3=0$ pada $[0,2\pi)$.

19. Selesaikan $\sin^2x=1/4$ pada $[-\pi,\pi]$.

20. Selesaikan $\sin(2x)=\sin x$ pada $[0,2\pi)$ tanpa membagi dengan $\sin x$.

21. Selesaikan $1-2\cos^2x=0$ pada $[0,2\pi]$.

22. Selesaikan $\sin x/\cos x=0$ pada $[0,2\pi]$.

23. Selesaikan $(1-\sin^2x)/\cos x=0$.

24. Selesaikan $\sec x=2$ dan nyatakan domain awal.

25. Selesaikan $\csc x=-\sqrt2$ pada $[0,2\pi)$.

26. Selesaikan $\cot x=0$ pada $[0,2\pi]$ menggunakan definisi $\cos x/\sin x$.

27. Mengapa $\cos x=1/2$ tidak ekuivalen dengan $\cos^2x=1/4$?

**Tingkat C — cabang, nilai utama dan sudut nonistimewa.**

28. Hitung $\arcsin(1)$, $\arcsin(-1)$, dan $\arcsin(0)$.

29. Hitung $\arccos(-1)$, $\arccos(0)$, dan $\arccos(1)$.

30. Hitung $\arcsin(-\sqrt2/2)$ dan $\arccos(-\sqrt2/2)$.

31. Hitung $\arctan(-1)$ dan $\arctan(\sqrt3)$.

32. Tentukan domain dan citra $\arcsin(3x)$.

33. Tentukan domain dan citra $\arccos(1-2x)$.

34. Tentukan domain dan citra $\arctan(5x-1)$.

35. Selesaikan $\sin x=0.3$ untuk semua real tanpa pembulatan sudut.

36. Selesaikan $\cos x=-2/7$ untuk semua real.

37. Selesaikan $\tan(4x)=5$ untuk semua real.

**Tingkat D — lipatan dan komposisi invers.**

38. Hitung $\arcsin(\sin(7\pi/6))$.

39. Hitung $\arcsin(\sin(-5\pi/6))$.

40. Hitung $\arccos(\cos(7\pi/4))$.

41. Hitung $\arccos(\cos(-4\pi/3))$.

42. Hitung $\arctan(\tan(11\pi/6))$.

43. Apakah $\arctan(\tan(3\pi/2))$ mempunyai nilai?

44. Hitung $\cos(\arcsin(-5/13))$ dan $\tan(\arcsin(-5/13))$.

45. Hitung $\sin(\arccos(-8/17))$ dan $\tan(\arccos(-8/17))$.

46. Hitung $\sin(\arctan(-3/4))$ dan $\cos(\arctan(-3/4))$.

47. Tentukan domain $\tan(\arcsin x)$ dan $\tan(\arccos x)$.

48. Hitung $\sec(\arctan 2)$ dan tentukan domain $\csc(\arctan x)$.

49. Selesaikan $\arcsin(3x)=\pi/3$.

50. Selesaikan $\arccos(2x)=3\pi/2$.

51. Selesaikan $\arctan(x^2-3)=\pi/4$.

52. Selesaikan $\arcsin x+\arccos x=\pi/2$.

53. Hitung $\arcsin(\cos(5\pi/3))$ dan jelaskan mengapa bukan langsung $\pi/2-5\pi/3$.

54. Jika $\cos(\arcsin u)=1/2$, temukan seluruh u real yang sah.

## 13. Pembahasan latihan

1. Pilih $\alpha=\pi/4$. Solusi $x=\pi/4+2k\pi$ atau $3\pi/4+2k\pi$, $k\in\mathbb Z$.

2. Cabang utama $-\pi/2$. Kedua keluarga berimpit; solusi $x=-\pi/2+2k\pi$.

3. Tidak ada solusi real karena citra sinus $[-1,1]$.

4. $x=\pm\pi/6+2k\pi$, $k\in\mathbb Z$.

5. $x=2k\pi$, karena dua keluarga acuan nol berimpit.

6. Keluarga $x=\pi+2k\pi$. Dalam interval, hanya $-\pi,\pi$.

7. Keluarga $x=\pi/3+k\pi$. Solusi dalam interval $-2\pi/3,\pi/3$.

8. Keluarga $k\pi$. Solusi $0,\pi,2\pi$, semua mempunyai kosinus nonnol.

9. Keluarga $k\pi$. Ujung $-\pi$ tidak termasuk, ujung $\pi$ termasuk. Solusi $0,\pi$.

10. Dua keluarga $-\pi/6+2k\pi$ dan $7\pi/6+2k\pi$. Solusi $7\pi/6,11\pi/6,19\pi/6,23\pi/6$.

11. $2x=\pi/2+k\pi$, sehingga $x=\pi/4+k\pi/2$. Solusi $\pi/4,3\pi/4$.

12. $2x+\pi/3=\pi/2+2k\pi$. Maka $x=\pi/12+k\pi$.

13. Argumen $\pm\pi/3+2k\pi$. Pecahkan: $x=-\pi/18-2k\pi/3$ atau $\pi/6-2k\pi/3$. Dengan mengganti indeks, periode antarsolusi dapat ditulis positif $2\pi/3$.

14. $3x-\pi/4=\pi/4+k\pi$ memberi $x=\pi/6+k\pi/3$. Solusi $\pi/6,\pi/2$, keduanya membuat tangen argumen terdefinisi.

15. Ruas kiri konstan dan sama dengan target. Seluruh real merupakan solusi; tidak ada satu keluarga periode dasar yang perlu ditentukan.

16. Substitusi $u=\sin x$. Faktor $(2u-1)(u-1)=0$. Jadi sinus $1/2$ atau 1. Solusi $\pi/6,\pi/2,5\pi/6$.

17. Faktor $(u-2)(u+1)=0$ dengan $u=\cos x$. Akar 2 tidak berada dalam citra; $u=-1$ memberi $x=\pi$.

18. Tangen $\pm\sqrt3$. Solusi $\pi/3,2\pi/3,4\pi/3,5\pi/3$, dengan kosinus nonnol.

19. $\sin x=\pm1/2$. Solusi $-5\pi/6,-\pi/6,\pi/6,5\pi/6$.

20. $2\sin x\cos x=\sin x$ memberi $\sin x(2\cos x-1)=0$. Solusi $0,\pi$ atau $\pi/3,5\pi/3$.

21. $\cos x=\pm1/\sqrt2$. Solusi $\pi/4,3\pi/4,5\pi/4,7\pi/4$.

22. Domain $\cos x\ne0$. Karena pecahan nol iff pembilang nol, solusi $0,\pi,2\pi$.

23. Domain $\cos x\ne0$. Pembilang $\cos^2x$, sehingga ekspresi sama dengan $\cos x$ hanya pada domain tersebut. Akar $\cos x=0$ terlarang; tidak ada solusi.

24. Domain $\cos x\ne0$. Persamaan setara $\cos x=1/2$; semua solusi $x=\pm\pi/3+2k\pi$ sah.

25. Domain $\sin x\ne0$. Persamaan setara $\sin x=-1/\sqrt2$, memberi $5\pi/4,7\pi/4$.

26. Domain $\sin x\ne0$; pembilang nol pada $\pi/2,3\pi/2$. Keduanya sah, walaupun tangen tidak terdefinisi di sana.

27. Penguadratan menghilangkan tanda. Misalnya $x=2\pi/3$ memenuhi persamaan kuadrat tetapi kosinusnya -1/2, bukan 1/2.

28. $\pi/2,-\pi/2,0$. Kedua ujung domain arcsinus termasuk.

29. $\pi,\pi/2,0$.

30. Arcsinus $-\pi/4$ pada cabang kanan, arccos $3\pi/4$ pada cabang atas.

31. $-\pi/4$ dan $\pi/3$, keduanya dalam $(-\pi/2,\pi/2)$.

32. Syarat $-1\le3x\le1$ memberi domain $[-1/3,1/3]$. Argumen mencakup $[-1,1]$, sehingga citra sudut $[-\pi/2,\pi/2]$.

33. Syarat $-1\le1-2x\le1$ memberi $0\le x\le1$. Citra $[0,\pi]$.

34. Argumen afin mencakup semua real, jadi domain $\mathbb R$, citra $(-\pi/2,\pi/2)$.

35. Ambil $\alpha=\arcsin(3/10)$. Solusi $\alpha+2k\pi$ atau $\pi-\alpha+2k\pi$.

36. Ambil $\beta=\arccos(-2/7)$. Solusi $x=\pm\beta+2k\pi$.

37. $4x=\arctan5+k\pi$ memberi $x=(\arctan5)/4+k\pi/4$.

38. Sinus $-1/2$, maka hasil $-\pi/6$ pada cabang utama.

39. Sinus $-1/2$, keluaran $-\pi/6$. Sudut asal di luar cabang.

40. Kurangi putaran: $u=7\pi/4>\pi$, sehingga hasil $2\pi-u=\pi/4$.

41. Tambah satu putaran untuk mendapat $u=2\pi/3$ dalam cabang. Hasil $2\pi/3$.

42. Kurangi $2\pi$ sehingga sudut $-\pi/6$ berada dalam cabang. Hasil $-\pi/6$.

43. Tidak. Sudut adalah larangan tangen; komposisi berhenti di langkah pertama.

44. Kosinus positif $\sqrt{1-25/169}=12/13$. Tangen $(-5/13)/(12/13)=-5/12$.

45. Sinus nonnegatif $\sqrt{1-64/289}=15/17$. Tangen $-15/8$.

46. Normalisasi sinar $(1,-3/4)$ berpanjang $5/4$. Sinus $-3/5$, kosinus $4/5$.

47. Pertama $(-1,1)$ karena kosinus nol pada ujung arcsinus. Kedua $[-1,1]\setminus\{0\}$ karena arccos 0 adalah $\pi/2$.

48. Secan $\sqrt{1+2^2}=\sqrt5$. Cosekan $\sqrt{1+x^2}/x$ memiliki domain $\mathbb R\setminus\{0\}$.

49. Domain $[-1/3,1/3]$. Ambil sinus secara ekuivalen karena target dalam cabang: $3x=\sqrt3/2$. Solusi $x=\sqrt3/6$.

50. Tidak ada solusi: citra arccos $[0,\pi]$, sehingga target di luar cabang.

51. Target dalam cabang; $x^2-3=1$, sehingga $x=\pm2$. Domain awal seluruh real, keduanya sah.

52. Identitas berlaku untuk semua $x\in[-1,1]$. Di luar interval kedua fungsi tidak terdefinisi. Jadi solusi tepat $[-1,1]$.

53. Kosinus $1/2$, jadi keluaran $\pi/6$. Rumus langsung akan memberi $-7\pi/6$, di luar cabang arcsinus; perlu lipatan.

54. Domain $[-1,1]$. Persamaan $\sqrt{1-u^2}=1/2$ setara dengan $u^2=3/4$ karena kedua ruas nonnegatif. Solusi $u=\pm\sqrt3/2$; keduanya sah.

## 14. Evaluasi mandiri

Kerjakan tanpa membaca pembahasan. Untuk setiap persamaan, tulis domain, metode, himpunan solusi, pembatasan interval apabila ada, dan alasan pemeriksaan kandidat. Untuk invers, nyatakan cabang yang dipakai.

1. Selesaikan $\sin(2x-\pi/6)=-1/2$ pada $[0,2\pi)$.

2. Selesaikan $\cos^2x+\cos x=0$ pada $[-\pi,\pi]$. Jelaskan duplikasi ujungnya.

3. Selesaikan $\sin(2x)=2\cos x$ pada $[0,2\pi)$.

4. Selesaikan $\frac{\sin x\cos x}{\sin x}=1$ pada domain semula.

5. Buktikan $\tan x=\tan\alpha$ iff $x=\alpha+k\pi$ jika kedua tangen terdefinisi.

6. Tentukan domain/citra $\arcsin x$, $\arccos x$, dan $\arctan x$. Jelaskan mengapa restriksi domain trig dan pemilihan kodomain yang sama dengan citra menghasilkan invers yang unik.

7. Hitung $\arcsin(\sin(13\pi/6))$, $\arccos(\cos(-7\pi/6))$, serta $\arctan(\tan(-5\pi/6))$.

8. Cari $\sin(\arccos(-12/13))$ dan $\tan(\arccos(-12/13))$. Terangkan pilihan tanda.

9. Selesaikan $\cos(\arctan x)=1/3$ pada real. Tunjukkan bahwa penguadratan tidak memperkenalkan akar palsu di sini.

10. Selesaikan $\sin(3x+\pi/4)=1/5$ pada seluruh real dan nyatakan bentuk eksaknya.

## 15. Pembahasan evaluasi dan audit sumber

1. Argumen $-\pi/6+2k\pi$ atau $7\pi/6+2k\pi$. Maka $x=k\pi$ atau $2\pi/3+k\pi$. Di interval: $0,2\pi/3,\pi,5\pi/3$.

2. Faktorkan $\cos x(\cos x+1)=0$. Untuk kosinus 0, solusi $-\pi/2,\pi/2$; untuk kosinus -1, solusi $-\pi,\pi$. Kedua ujung adalah masukan berbeda dan keduanya termasuk interval.

3. Bentuk $2\sin x\cos x-2\cos x=2\cos x(\sin x-1)=0$. Kosinus nol memberi $\pi/2,3\pi/2$, sedangkan sinus 1 memberi $\pi/2$ yang sudah ada. Himpunan akhir $\{\pi/2,3\pi/2\}$.

4. Domain $\sin x\ne0$. Sederhanakan menjadi $\cos x=1$ hanya pada domain tersebut. Kandidat $2k\pi$ membuat sinus nol, sehingga semua ditolak. Tidak ada solusi.

5. Kalikan silang dengan dua kosinus yang nonnol: $\sin x\cos\alpha-\cos x\sin\alpha=0$. Maka $\sin(x-\alpha)=0$, sehingga $x-\alpha=k\pi$. Sebaliknya, penambahan kelipatan $\pi$ mengubah sinus dan kosinus dengan faktor tanda sama dan mempertahankan kosinus nonnol.

6. Sinus dibatasi ke $[-\pi/2,\pi/2]$ dan kosinus ke $[0,\pi]$. Keduanya bijektif ke $[-1,1]$, sehingga invers berdomain $[-1,1]$ dan bercitra interval asal masing-masing. Tangen dibatasi ke $(-\pi/2,\pi/2)$, bijektif ke real; invers berdomain real dan bercitra interval terbuka. Keunikan diperoleh karena satu titik/arah untuk tiap nilai pada setengah lingkaran atau arah kanan.

7. Pertama sudut ekuivalen $\pi/6$ dalam cabang. Kedua kurangi modulo $2\pi$ menjadi $5\pi/6$ dalam cabang. Ketiga tambahkan $\pi$ menjadi $\pi/6$ dalam cabang. Jadi hasil berturut-turut $\pi/6,5\pi/6,\pi/6$.

8. Arccos negatif berada di kuadran kedua; sinus nonnegatif. Nilai $\sqrt{1-144/169}=5/13$. Tangen $(5/13)/(-12/13)=-5/12$.

9. Gunakan $1/\sqrt{1+x^2}=1/3$. Kedua ruas positif, sehingga $\sqrt{1+x^2}=3$ ekuivalen dengan $1+x^2=9$. Maka $x=\pm2\sqrt2$. Substitusi memberi penyebut 3, sehingga keduanya sah.

10. Ambil $\alpha=\arcsin(1/5)$, maka $3x+\pi/4=\alpha+2k\pi$ atau $\pi-\alpha+2k\pi$. Hasil $x=(\alpha-\pi/4)/3+2k\pi/3$ atau $x=(3\pi/4-\alpha)/3+2k\pi/3$. Tidak perlu membulatkan $\alpha$.

### Audit cakupan dan sumber

- **PC08.05:** Bagian 1–5 mencakup domain persamaan, bukti semua solusi sinus/kosinus/tangen, pembatasan interval melalui indeks dan ujung, argumen linear, kasus konstanta, substitusi polinomial, faktor nol tanpa pembagian yang menghilangkan akar, penguadratan dan pemeriksaan kandidat, fungsi resiprokal dan perbedaan domain kotangen.
- **PC08.06:** Bagian 6–7 mencakup cabang utama arcsin/arccos/arctan, bijektivitas cabang melalui geometri lingkaran, domain/citra terseleksi, refleksi grafik, notasi invers berbeda dari resiprokal, serta penyelesaian dengan sudut nonistimewa.
- **PC08.07:** Bagian 8–10 mencakup komposisi dua arah dengan tipe yang benar, formula lipatan untuk ketiga invers, titik ujung dan larangan tangen, rumus campuran sinus/kosinus/tangen dan resiprokal, tanda cabang, hubungan antarinvers serta persamaan yang melibatkan fungsi arc dan verifikasi kandidat.
- **Bukti sumber:** R1 §§11.3–11.6 hlm. 264–280 (PDF Library 280–296), §14.2 hlm. 351–359 (PDF 367–375); R4 Bab 4 hlm. 60–74 (PDF 79–93); R3 Pendahuluan 1 hlm. 10–17 (PDF 17–24) dibaca ulang. R7 VI §1 hlm. 273–289 telah diaudit melalui OCR penuh oleh tim pada fase pemetaan. Transkripsi R3 hlm. 15 tentang ujung domain arcsinus kurang jelas; cabang dan kedua ujungnya ditetapkan dengan bukti lingkaran satuan, bukan dugaan berdasarkan OCR. Identitas rumus, contoh dan latihan merupakan pengembangan orisinal.
- Ada 54 latihan bertingkat dan 10 evaluasi, semua dengan pembahasan terpisah. Limit trigonometri, estimasi menuju kalkulus, dan turunan invers tidak diklaim telah diselesaikan.
