# Bab PC 2.1 D — Arah perubahan, periode, dan membaca bentuk grafik

Ketika membaca grafik, kita sering berkata bahwa kurva naik, turun, semakin datar, atau berulang. Ucapan itu membantu kita memahami gambar, tetapi belum menetapkan kondisi matematis yang harus dipenuhi.

Di bab ini kita menerjemahkan beberapa pengamatan visual menjadi pernyataan yang dapat diuji dan dibuktikan menggunakan aljabar. Kita belum memakai turunan. Di bagian akhir, kita akan membedakan sifat yang sudah bisa dibuktikan dari sifat visual yang masih memerlukan definisi tambahan.

## 1. Monotonisitas: membandingkan dua masukan

**Kredit sumber:** R4, Michael Spivak, *Calculus*, edisi keempat, 2008, Bab 4 hlm. 60–65 dan 71 (PDF 79–84 dan 90). R7, Richard Courant dan Herbert Robbins, revisi Ian Stewart, *What Is Mathematics?*, edisi kedua, 1996, Bab VI §1 hlm. 273–289 (PDF 298–314).

Misalkan $f:D\to\mathbb R$ dengan $D\subseteq\mathbb R$. Kita akan membandingkan hasil $f(u)$ dan $f(v)$ setiap kali $u<v$ dengan kedua masukan berada di $D$.

Empat definisi berikut membedakan apakah kita mengizinkan hasil yang sama.

| Nama | Syarat bagi setiap pasangan $u<v$ di $D$ |
| --- | --- |
| Naik tegas (*strictly increasing*) | $f(u)<f(v)$ |
| Tidak menurun (*nondecreasing*) | $f(u)\le f(v)$ |
| Turun tegas (*strictly decreasing*) | $f(u)>f(v)$ |
| Tidak menaik (*nonincreasing*) | $f(u)\ge f(v)$ |

Fungsi disebut **monoton** jika tidak menurun atau tidak menaik pada domain yang sedang dipelajari. Kata *monoton* berkaitan dengan Yunani *monos*, tunggal, dan *tonos*, nada atau tegangan. Dalam matematika, yang konsisten satu arah adalah urutan hasil fungsi, bukan nada sesungguhnya.

Sebagian buku memakai kata “naik” untuk versi tidak tegas dan sebagian untuk versi tegas. Dalam bab ini tanda ketaksamaan menyatakan maksud secara eksplisit.

### 1.1 Arah pada gambar dan arah yang dijamin

Pada sumbu mendatar yang berorientasi ke kanan, hubungan $u<v$ berarti titik dengan absis $u$ lebih ke kiri. Jika grafik fungsi selalu lebih tinggi ketika bergerak ke kanan, fungsi itu naik tegas.

Namun sebuah gambar hanya menunjukkan bagian terbatas dengan resolusi tertentu. Kita tidak dapat memeriksa semua pasangan masukan hanya dengan melihat piksel. Definisi monotonisitas di atas menyebut **setiap** pasangan, dan karena itu bukti umum berbeda dari pengamatan visual.

Contoh yang dapat dibuktikan langsung: ambil $f(x)=3x-5$ dan $u<v$. Hitung selisih:

```math
f(v)-f(u)=3(v-u).
```

Karena $v-u>0$, hasilnya positif. Oleh sebab itu $f(u)<f(v)$, dan $f$ naik tegas pada seluruh $\mathbb R$.

Sebaliknya, $g(x)=-2x+7$ turun tegas karena $g(v)-g(u)=-2(v-u)<0$ untuk semua $u<v$.

Fungsi konstan $h(x)=8$ sekaligus tidak menurun dan tidak menaik, karena kedua hasil selalu sama. Pada domain yang mengandung sedikitnya dua titik, fungsi konstan tidak naik tegas dan tidak turun tegas. Jika domain hanya satu titik, pernyataan universal tentang pasangan $u<v$ tidak mempunyai pasangan untuk diuji; kondisi tegas maupun tidak tegas benar secara kosong. Kita biasanya menyelidiki interval dengan lebih dari satu titik.

### 1.2 Naik tidak sama dengan bernilai positif

Fungsi $f(x)=x-10$ naik tegas pada seluruh real, tetapi bernilai negatif bagi $x<10$.

Fungsi $g(x)=20-x$ turun tegas, tetapi bernilai positif bagi $x<20$.

Jadi tanda nilai fungsi dan arah perubahan merupakan dua pertanyaan terpisah. Saat membaca grafik, tanyakan:

- Apakah setiap ordinat berada di atas, pada, atau di bawah sumbu mendatar?
- Ketika absis diperbesar, apakah ordinat bertambah, berkurang, atau bisa tetap sama?

### 1.3 Grafik naik yang memiliki bagian datar

Pertimbangkan fungsi berikut:

```math
p(x)=
\begin{cases}
x+1,& x<-1,\\
0,& -1\le x\le2,\\
x-2,& x>2.
\end{cases}
```

Untuk $x<-1$, bentuk linear pertama naik dan bernilai negatif. Pada interval tengah hasilnya nol. Untuk $x>2$, bentuk linear terakhir naik dan bernilai positif.

Jika dua masukan berada pada bagian yang sama, urutan hasil diketahui dari bentuk tiap bagian. Jika masukan berada pada dua bagian berbeda, hasil bagian kiri tidak lebih besar daripada hasil bagian kanan, berdasarkan tanda-tandanya. Jadi $p$ tidak menurun secara global.

Tetapi $p(0)=p(1)=0$ walaupun $0<1$. Ini menyangkal bahwa $p$ naik tegas.

Grafik banyak fungsi berisi bagian datar. Perbedaan tanda $<$ dan $\le$ menentukan apakah bagian demikian diperbolehkan dalam definisi.

## 2. Interval perubahan dan pembuktian tanpa turunan

Suatu fungsi mungkin bukan monoton pada seluruh domainnya, tetapi monoton ketika kita membatasi perhatian ke interval tertentu.

Kita sudah mengenal kuadrat di Basic Math. Sekarang kita membuktikan arah perubahan fungsi $f(x)=x^2$.

### 2.1 Kuadrat

Ambil $u<v$. Selisih hasilnya dapat difaktorkan:

```math
f(v)-f(u)=v^2-u^2=(v-u)(v+u).
```

Faktor $v-u$ positif. Oleh karena itu tanda selisih sepenuhnya ditentukan oleh $v+u$.

**Pada interval $[0,\infty)$:** jika $0\le u<v$, maka $v+u>0$. Kedua faktor positif, sehingga selisih positif. Fungsi kuadrat naik tegas.

**Pada interval $(-\infty,0]$:** jika $u<v\le0$, maka $v+u<0$. Faktor pertama positif dan faktor kedua negatif, sehingga selisih negatif. Fungsi kuadrat turun tegas.

**Pada seluruh real:** kita sudah menemukan pasangan di satu sisi yang menunjukkan kenaikan, dan pasangan di sisi lain yang menunjukkan penurunan. Jadi fungsi kuadrat tidak monoton pada seluruh domain.

Titik $(0,0)$ adalah titik terendah karena $x^2\ge0$ untuk setiap real, dan kesamaan terjadi hanya saat $x=0$.

### 2.2 Pergeseran titik balik

Ambil $q(x)=2(x-3)^2-5$. Bentuk ini mirip kuadrat, tetapi pusatnya bergeser ke absis tiga.

```math
q(v)-q(u)=2(v-u)(v+u-6).
```

Jika $u<v\le3$, maka $v+u-6<0$. Jadi $q$ turun tegas pada $(-\infty,3]$.

Jika $3\le u<v$, maka $v+u-6>0$. Jadi $q$ naik tegas pada $[3,\infty)$.

Titik terendahnya adalah $(3,-5)$. Perhatikan bahwa grafik naik tegas pada bagian kanan walaupun hasilnya masih negatif di dekat titik tersebut.

Apabila koefisien kuadrat negatif, setiap ketaksamaan hasil berbalik. Contoh $r(x)=-4(x+2)^2+7$ naik tegas pada $(-\infty,-2]$ dan turun tegas pada $[-2,\infty)$.

### 2.3 Kebalikan perkalian dan domain terpisah

Fungsi $f(x)=1/x$ mempunyai domain $\mathbb R\setminus\{0\}$.

Untuk $u<v$ yang keduanya bukan nol:

```math
\begin{aligned}
f(v)-f(u)&=\frac1v-\frac1u\\
 &=\frac{u-v}{uv}.
\end{aligned}
```

Pembilang $u-v$ negatif.

Jika $u,v$ keduanya positif, penyebut $uv$ positif. Maka selisih negatif dan fungsi turun tegas pada $(0,\infty)$.

Jika keduanya negatif, penyebut juga positif. Fungsi turun tegas pada $(-\infty,0)$.

Namun pada domain gabungan, pilih $u=-1$, $v=1$. Maka $u<v$ tetapi $f(u)=-1<f(v)=1$. Fungsi tidak turun tegas maupun tidak menaik secara global. Ia juga tidak naik secara global karena pada interval positif fungsi turun tegas.

Kesimpulan terpenting bukan “grafik mempunyai dua cabang”, melainkan bahwa pasangan dua masukan dari cabang berbeda tetap termasuk dalam definisi monotonisitas pada domain gabungan.

### 2.4 Bukti global dan pasangan terpilih

Untuk membuktikan naik tegas, pilih sembarang $u<v$ dan buktikan $f(u)<f(v)$.

Untuk menyangkal naik tegas, cukup satu pasangan yang sah dengan $u<v$ tetapi $f(u)\ge f(v)$.

Ini juga berlaku bagi definisi lainnya, dengan penyangkalan disesuaikan terhadap tanda ketaksamaannya.

Sebagai contoh, jika seseorang mengklaim bahwa $h(x)=x^3-x$ naik tegas pada seluruh real, ambil $u=0$ dan $v=1/2$:

```math
h(0)=0,\qquad h(1/2)=-3/8.
```

Karena hasil justru berkurang, klaim tersebut salah. Kita belum menemukan semua interval perubahan $h$; menyangkal satu klaim global tidak berarti seluruh perilaku fungsi sudah diklasifikasikan.

## 3. Simetri, tanda, dan bentuk grafik akar

**Kredit sumber:** R4, Bab 4 hlm. 60–61 dan soal 11–13 hlm. 71; R7 VI §1 hlm. 273–289, khususnya hubungan grafik fungsi dan invers. Pembuktian dan contoh di bawah ditulis secara mandiri.

### 3.1 Fungsi genap dan ganjil sebagai simetri

Fungsi genap memenuhi $f(-x)=f(x)$, sedangkan fungsi ganjil memenuhi $f(-x)=-f(x)$. Kedua definisi memerlukan domain simetris terhadap nol: jika $x$ berada dalam domain, maka $-x$ juga harus berada di dalamnya.

Pada fungsi genap, titik $(x,f(x))$ mempunyai pasangan $(-x,f(x))$. Grafik simetris terhadap sumbu vertikal.

Pada fungsi ganjil, pasangan titiknya adalah $(-x,-f(x))$. Grafik simetris terhadap titik asal, setara dengan rotasi setengah putaran.

Simetri ini memungkinkan kita melakukan pembuktian atau sketsa pada satu sisi, kemudian memantulkannya untuk memperoleh sisi lain. Namun simetri saja tidak menjamin arah perubahan. Fungsi $f(x)=x^2$ genap dan $g(x)=\lvert x\rvert$ genap, sementara keduanya tidak monoton pada seluruh real. Fungsi $x^3-x$ ganjil tetapi telah terbukti tidak naik tegas pada seluruh real.

### 3.2 Grafik nonnegatif

Fungsi disebut **nonnegatif** jika $f(x)\ge0$ bagi setiap masukan yang sah. Secara geometris, seluruh grafiknya terletak pada atau di atas sumbu mendatar.

Definisi tidak mengatakan bahwa setiap titik pada sumbu mendatar ikut dalam grafik. Misalnya $f(x)=x^2+1$ tidak mempunyai titik yang berada pada sumbu mendatar. Ia tetap nonnegatif.

Istilah *nonnegatif* terdiri dari awalan negasi *non-* dan kata negatif. Ia berbeda dari positif tegas, yang menuntut $f(x)>0$ di setiap titik.

### 3.3 Membandingkan fungsi pangkat

Untuk bilangan bulat positif $m$, fungsi $P_m(x)=x^m$ disebut fungsi pangkat (*power function*). Dalam bab ini kita hanya memakai eksponen bulat positif.

Jika $m$ genap, $(-x)^m=x^m$ dan nilai tidak negatif. Jika $m$ ganjil, $(-x)^m=-x^m$ dan tanda hasil sama dengan tanda masukan yang bukan nol.

Mari buktikan klaim monotonisitas. Untuk $0\le u<v$, identitas selisih pangkat memberi:

```math
v^m-u^m=(v-u)\sum_{j=0}^{m-1}v^{m-1-j}u^j.
```

Untuk $m=1$, jumlah di kanan berarti satu. Untuk $m>1$, semua suku jumlah tidak negatif, dan suku $v^{m-1}$ positif karena $v>0$. Maka $v^m-u^m>0$.

Jadi setiap $P_m$ naik tegas pada $[0,\infty)$.

Pada masukan negatif, tuliskan $x=-t$ dengan $t>0$ dan gunakan paritas pangkat. Ketika $x$ meningkat ke nol, $t$ berkurang.

- Untuk $m$ genap, $P_m(-t)=t^m$ berkurang ketika $x$ meningkat, sehingga cabang negatif turun tegas.
- Untuk $m$ ganjil, $P_m(-t)=-t^m$ bertambah ketika $x$ meningkat, sehingga cabang negatif naik tegas.

Jika $m$ ganjil dan $u<0<v$, hasil pertama negatif dan kedua positif. Ini melengkapi pembuktian naik tegas pada seluruh real, bukan hanya dua cabang.

### 3.4 Berbagai pangkat pada satu bidang

Tabel berikut memberi beberapa titik yang berguna untuk sketsa.

| Masukan $x$ | $P_1(x)$ | $P_2(x)$ | $P_3(x)$ | $P_4(x)$ |
| --- | --- | --- | --- | --- |
| $-2$ | $-2$ | $4$ | $-8$ | $16$ |
| $-1$ | $-1$ | $1$ | $-1$ | $1$ |
| $-1/2$ | $-1/2$ | $1/4$ | $-1/8$ | $1/16$ |
| $0$ | $0$ | $0$ | $0$ | $0$ |
| $1/2$ | $1/2$ | $1/4$ | $1/8$ | $1/16$ |
| $1$ | $1$ | $1$ | $1$ | $1$ |
| $2$ | $2$ | $4$ | $8$ | $16$ |

Untuk $0<x<1$, mengalikan bilangan positif dengan $x$ memperkecilnya. Jadi:

```math
x^4<x^3<x^2<x.
```

Untuk $x>1$, mengalikan bilangan positif dengan $x$ memperbesarnya. Urutannya berbalik:

```math
x<x^2<x^3<x^4.
```

Dengan demikian pangkat yang lebih tinggi lebih dekat ke sumbu mendatar pada $0<x<1$, tetapi lebih tinggi untuk $x>1$. Di sisi negatif, gunakan paritas masing-masing.

Kita mengetahui urutan ini dari perkalian, bukan dari bentuk kurva yang dihafalkan.

### 3.5 Akar genap dan akar ganjil

Akar tingkat $m$ ditulis $\sqrt[m]{x}$. Pada Bab 1 kita telah mempelajari fungsi invers. Sekarang terapkan hubungan invers itu pada bentuk grafik pangkat.

- Jika $m$ ganjil, $t^m=x$ mempunyai tepat satu solusi real untuk setiap $x$ real. Fungsi akar mengambil seluruh real sebagai domain dan himpunan hasil.
- Jika $m$ genap, $t^m=x$ tidak mempunyai solusi real untuk $x<0$. Untuk $x>0$ terdapat dua solusi berlawanan tanda. Simbol akar utama $\sqrt[m]{x}$ memilih solusi positif, dan pada $x=0$ hasilnya nol. Domain dan himpunan hasilnya $[0,\infty)$.

Keberadaan akar ini adalah sifat bilangan real yang telah dipelajari di Basic Math; bukti keunikan pada cabang yang dipilih mengikuti monotonisitas tegas.

Sebagai contoh, $t^4=81$ memiliki dua solusi, $3$ dan $-3$. Tetapi $\sqrt[4]{81}=3$ saja. Simbol akar bukan instruksi untuk menuliskan semua solusi persamaan.

Karena fungsi pangkat pada cabang terkait naik tegas, fungsi inversnya juga naik tegas. Jika $u<v$ pada domain akar tetapi $\sqrt[m]{u}\ge\sqrt[m]{v}$, pangkatkan kedua akar pada cabang naik. Hasilnya $u\ge v$, bertentangan dengan asumsi.

### 3.6 Sketsa akar melalui pertukaran koordinat

Untuk fungsi invers, titik $(a,b)$ dipertukarkan menjadi $(b,a)$. Secara geometris, ini pencerminan terhadap garis $y=x$. Kita tidak perlu menemukan semua titik akar dengan kalkulator; kita dapat menggunakan titik pangkat yang telah diketahui.

| Fungsi | Titik contoh yang tepat |
| --- | --- |
| $x$ | $(-2,-2),(0,0),(2,2)$ |
| $\sqrt x$ | $(0,0),(1,1),(9,3),(16,4)$ |
| $\sqrt[3]x$ | $(-27,-3),(-1,-1),(0,0),(8,2)$ |
| $\sqrt[4]x$ | $(0,0),(1,1),(16,2),(81,3)$ |

Sketsa sendiri keempatnya dengan sumbu yang berskala sama. Mulai dengan menandai domain, kemudian titik yang diketahui, dan gunakan urutan berikut untuk memeriksa bentuk di sisi positif.

Untuk $0<x<1$, pangkat lebih tinggi memberi nilai lebih kecil pada masukan yang sama. Jadi, agar hasil pangkat yang lebih tinggi kembali mencapai $x$, kita harus memilih masukan yang lebih besar:

```math
x<\sqrt{x}<\sqrt[3]{x}<\sqrt[4]{x}.
```

Untuk $x>1$, berlaku kebalikannya:

```math
x>\sqrt{x}>\sqrt[3]{x}>\sqrt[4]{x}.
```

Semua fungsi tersebut melewati titik $(1,1)$. Hanya akar ganjil yang memiliki cabang negatif dalam real. Agar sketsa kuadrat dan akar utama benar, jangan mencerminkan seluruh parabola $y=x^2$ terhadap $y=x$ lalu menganggap kedua cabangnya satu fungsi akar. Cabang negatif kuadrat harus dikeluarkan terlebih dahulu.

## 4. Periodisitas: pola yang benar-benar berulang

**Kredit sumber:** R4, Bab 4, soal 11(iv) hlm. 71; contoh grafik sinus pada hlm. 63–65. Konsep minimum periode dan analisis domain di bawah memperdalam syarat grafik berulang.

### 4.1 Definisi periode

Kata *periode* berasal dari Yunani *periodos*, yang menyampaikan gagasan perjalanan melingkar atau siklus. Dalam grafik fungsi, perjalanan itu berarti translasi mendatar yang membawa grafik kembali pada dirinya sendiri.

Untuk fungsi $f:D\to\mathbb R$, bilangan $T>0$ disebut **periode positif** jika:

1. $D+T=D$, yakni setiap masukan dalam domain dapat digeser sejauh $T$ ke kanan maupun ke kiri tanpa keluar dari domain.
2. $f(x+T)=f(x)$ untuk setiap $x\in D$.

Syarat pertama penting pada domain yang bukan seluruh real. Misalnya, kesamaan pada semua pasangan yang kebetulan masih sah di interval terbatas dapat benar tanpa mewakili pola berulang sungguhan.

Sebagian konvensi mengizinkan periode negatif. Dalam bab ini kita menamai periode dengan bilangan positif; jika $T$ adalah periode, translasi $-T$ juga mempertahankan grafik karena domain dan nilai tetap setelah pergeseran balik.

Bilangan nol tidak disebut periode positif, karena setiap fungsi memenuhi $f(x+0)=f(x)$.

### 4.2 Membaca dan membuktikan pengulangan

Misalkan sebuah fungsi bernilai $1$ pada bagian pertama dari setiap ruas panjang tiga, lalu bernilai $4$ pada dua satuan panjang sisanya. Tuliskan dengan bilangan bulat $n$:

```math
f(x)=
\begin{cases}
1,&3n\le x<3n+1,\\
4,&3n+1\le x<3n+3.
\end{cases}
```

Setiap bilangan real berada di tepat satu interval $[3n,3n+3)$, sehingga rumus mendefinisikan satu nilai.

Jika $x$ berada pada bagian pertama suatu ruas, $x+3$ berada pada bagian pertama ruas berikutnya; demikian pula bagian kedua. Maka $f(x+3)=f(x)$ untuk semua $x$. Domain seluruh real, sehingga $3$ adalah periode.

Jika $T$ periode, maka untuk setiap bilangan asli positif $k$, $kT$ juga periode. Buktinya dengan menerapkan hubungan pengulangan $k$ kali. Dua translasi yang masing-masing mempertahankan grafik juga mempertahankan grafik ketika digabungkan; jika $S>T$ keduanya periode, selisih $S-T$ adalah periode.

Ini tidak berarti setiap pecahan dari suatu periode juga periode. Kita harus menguji pergeseran yang lebih pendek.

### 4.3 Periode positif terkecil

**Periode dasar** adalah periode positif terkecil, jika ada. Satu bukti yang efektif adalah menemukan satu periode dan kemudian menyingkirkan semua pergeseran positif yang lebih kecil.

Untuk fungsi contoh di bagian sebelumnya, himpunan masukan yang menghasilkan nilai satu ialah kumpulan interval $[3n,3n+1)$. Tepat di titik $x=3n$, nilai berubah dari empat di sebelah kiri menjadi satu di titik itu.

Jika $T$ periode, titik perubahan dari empat ke satu harus dipetakan ke titik perubahan dengan jenis yang sama. Buktinya, pada titik $0$ nilai satu dan pada semua $x$ dalam $(-1,0)$ nilai empat. Setelah translasi $T$, pola tersebut harus sama di $T$ dan tepat di sebelah kirinya. Hanya kelipatan tiga memiliki pola demikian.

Jadi $T$ harus berupa kelipatan positif tiga. Periode dasarnya adalah tiga.

### 4.4 Periode ada tetapi tidak ada yang terkecil

Fungsi konstan $f(x)=7$ pada seluruh real mempunyai semua $T>0$ sebagai periode. Untuk setiap kandidat $T$, bilangan $T/2$ lebih kecil dan juga periode. Maka tidak ada periode positif terkecil.

Contoh yang tidak konstan adalah indikator rasional:

```math
I(x)=
\begin{cases}
1,& x\in\mathbb Q,\\
0,& x\notin\mathbb Q.
\end{cases}
```

Jika $T$ rasional, penjumlahan dengan $T$ mempertahankan apakah $x$ rasional atau irasional. Jika $x$ irasional dan $x+T$ rasional, pengurangan $T$ akan membuat $x$ rasional, kontradiksi.

Jadi semua bilangan rasional positif adalah periode. Jika $T$ irasional, $I(0)=1$ sedangkan $I(T)=0$, sehingga $T$ bukan periode.

Karena bagi setiap rasional positif $T$ terdapat rasional positif lebih kecil $T/2$, fungsi indikator ini periodik tetapi tidak mempunyai periode dasar. Grafik tidak harus mulus atau bahkan mudah digambar agar memenuhi definisi periodik.

### 4.5 Domain berlubang dan domain terbatas

Pada domain $\mathbb Z$, pertimbangkan $g(n)=(-1)^n$. Supaya domain tetap sama setelah translasi, $T$ harus bilangan bulat. Translasi bilangan bulat genap mempertahankan nilai, sedangkan translasi ganjil membalik tanda. Jadi periode dasar adalah dua satuan masukan.

Fungsi konstan pada domain $\mathbb Z$ memiliki periode dasar satu, berbeda dari fungsi konstan pada seluruh $\mathbb R$.

Pada domain $[0,12]$, tidak ada $T>0$ yang memenuhi $[0,12]+T=[0,12]$: ujung kanan akan bergeser ke luar. Walaupun grafik pada interval itu tampak seperti dua potongan pola berulang, fungsi tersebut belum periodik pada domainnya menurut definisi bab ini. Kita dapat memperluas rumus secara periodik ke seluruh real, tetapi fungsi baru memiliki domain berbeda.

### 4.6 Periode dan fase tidak sama

Jika $f$ mempunyai periode $T$ pada seluruh real, fungsi baru $g(x)=f(x-a)$ juga memenuhi:

```math
g(x+T)=f((x-a)+T)=f(x-a)=g(x).
```

Pergeseran mendatar sebesar $a$ mengubah posisi awal pola, bukan lamanya pola. Posisi dalam sebuah siklus sering disebut **fase**; asal katanya berkaitan dengan Yunani *phasis*, kemunculan. Kita akan mengembangkan makna sudut fase ketika mempelajari trigonometri.

Jika $f$ memiliki periode dasar $T_0$, maka $g$ mempunyai periode dasar yang sama: setiap periode bagi $g$ juga merupakan periode bagi $f$, karena $x-a$ menyapu seluruh real.

Jika $h(x)=f(bx)$ dengan $b\ne0$, semua periode positif berubah skala sebesar $1/\lvert b\rvert$. Untuk membuktikan, ambil sembarang periode $T$ dari $f$ dan pilih $S=T/\lvert b\rvert$. Maka $bS=T$ jika $b>0$, atau $bS=-T$ jika $b<0$. Kedua translasi mempertahankan nilai $f$, sehingga $h(x+S)=f(bx+bS)=f(bx)=h(x)$.

Sebaliknya, jika $S>0$ periode $h$, kesamaan $f(bx+bS)=f(bx)$ berlaku untuk seluruh real. Karena $bx$ menyapu seluruh real, dan pergeseran balik juga menjaga nilai fungsi, $\lvert b\rvert S$ adalah periode $f$. Dengan hubungan dua arah ini, bila periode dasar $f$ ada, periode dasar $h$ tepat $T_0/\lvert b\rvert$.

Contoh konkret: lampu berkedip mengikuti pola yang mengulang diri setiap enam detik. Menggeser waktu awal pengamatan dua detik tidak mengubah periode enam detik. Mempercepat pola tiga kali mengubah periode menjadi dua detik.

Periode memiliki satuan yang sama dengan masukan. Jika masukan adalah waktu dalam detik, periode juga dalam detik. Tinggi grafik dapat memiliki satuan lain, misalnya volt atau meter. Tinggi bukan lamanya satu siklus.

### 4.7 Fungsi periodik dan monoton pada seluruh real

Bisakah sebuah fungsi nonkonstan tidak menurun pada seluruh real sekaligus periodik?

Andaikan $f$ tidak menurun dan mempunyai periode $T>0$. Pilih sembarang $x<y$. Ada bilangan asli $n$ dengan $x+nT>y$. Dari monotonisitas dan periodisitas:

```math
f(x)\le f(y)\le f(x+nT)=f(x).
```

Jadi $f(y)=f(x)$ untuk setiap pasangan. Fungsi harus konstan.

Untuk fungsi tidak menaik, arah tanda ketaksamaan berbalik tetapi kesimpulan tetap sama. Maka fungsi periodik nonkonstan tidak mungkin monoton secara global pada seluruh real. Akan tetapi, fungsi tersebut dapat naik atau turun pada bagian dari setiap periode.

### 4.8 Mengapa beberapa grafik berbeda walau simetris dan berulang sama

Fungsi sinus akan dipelajari menyeluruh pada bab trigonometri. Dari lingkaran satuan kita sudah mengenal beberapa nilainya: $\sin0=0$, $\sin(\pi/2)=1$, $\sin\pi=0$, dan $\sin(3\pi/2)=-1$.

Dua contoh yang berguna untuk membandingkan bentuk adalah $\lvert\sin x\rvert$ dan $(\sin x)^2$.

Keduanya nonnegatif, genap, dan mempunyai periode $\pi$, karena $\sin(x+\pi)=-\sin x$.

Periode dasar keduanya memang $\pi$. Jika ada $T$ dengan $0<T<\pi$ yang merupakan periode, nilai pada $T$ harus sama dengan nilai di nol, yaitu nol. Tetapi sinus tidak nol pada interval $(0,\pi)$, sehingga mustahil.

Namun kedua grafik bukan identik. Karena $0\le\lvert\sin x\rvert\le1$, berlaku:

```math
(\sin x)^2\le\lvert\sin x\rvert.
```

Kesamaan terjadi ketika besar sinus nol atau satu. Di titik lain, kuadrat lebih rendah.

Bandingkan dengan $y=\lvert x\rvert$ dan $y=x^2$ di sekitar nol: keduanya nonnegatif dan genap, tetapi bentuknya berbeda. Fungsi nilai mutlak terdiri dari segmen garis dengan perubahan arah mendadak; kuadrat mempunyai bentuk melengkung. Demikian pula grafik nilai mutlak sinus membentuk ujung tajam di titik nol sinus, sementara grafik sinus kuadrat memiliki dasar yang tampak lebih datar. Klaim visual ini memotivasi definisi kehalusan yang akan dipelajari melalui kalkulus; kita tidak menganggap gambar sebagai bukti keberadaan atau ketiadaan turunan.

## 5. Mengenali batas kesimpulan dari suatu gambar

**Kredit sumber:** R4, Bab 4 hlm. 60–65 dan soal 13 hlm. 71; R7 VI §1 hlm. 273–289. Kedua sumber membedakan representasi grafik dari definisi yang membutuhkan ketelitian tambahan.

Grafik parabola yang digambar oleh komputer biasanya terlihat sebagai garis tak terputus. Namun garis itu mempunyai ketebalan piksel. Sebuah lubang tunggal dapat saja tidak terlihat di antara piksel tersebut.

Pertimbangkan fungsi $f(x)=x^2$ dan:

```math
g(x)=
\begin{cases}
x^2,& x\ne2,\\
10,& x=2.
\end{cases}
```

Pada banyak titik, grafik keduanya identik. Jika sketsa tidak memuat titik tepat $2$, perubahan tersebut bisa terlewat.

Walau demikian kita dapat membuktikan $g$ tidak naik tegas pada $[0,\infty)$. Pilih $u=2$ dan $v=3$: $g(2)=10>9=g(3)$. Jadi sifat monoton tidak diwarisi hanya karena dua grafik tampak sama pada hampir semua titik yang sempat digambar.

### 5.1 Mengukur kemiringan garis penghubung

Untuk dua masukan berbeda, kemiringan garis penghubung antara dua titik grafik adalah:

```math
\frac{f(v)-f(u)}{v-u}.
```

Garis penghubung ini disebut **sekan** (*secant*), dari Latin *secare*, memotong. Jika masukan $u<v$, penyebut positif sehingga tanda kemiringan sama dengan tanda perubahan nilai.

Sebagai contoh, pilih $u=0$, $v=h>0$. Untuk nilai mutlak, kemiringannya satu. Untuk kuadrat, kemiringannya $h$.

Dari sisi kiri, pilih $u=-h$, $v=0$. Kemiringan nilai mutlak adalah $-1$, sedangkan kemiringan kuadrat adalah $-h$.

| $h$ | Sekan nilai mutlak kiri | Sekan nilai mutlak kanan | Sekan kuadrat kiri | Sekan kuadrat kanan |
| --- | --- | --- | --- | --- |
| $1/2$ | $-1$ | $1$ | $-1/2$ | $1/2$ |
| $1/10$ | $-1$ | $1$ | $-1/10$ | $1/10$ |
| $1/100$ | $-1$ | $1$ | $-1/100$ | $1/100$ |

Pada nilai mutlak, kemiringan kedua sisi tetap berlainan. Pada kuadrat, kedua kemiringan mendekati nol ketika $h$ diperkecil.

Ini adalah hasil aritmetika dan perbandingan yang dapat kita lihat sekarang. Definisi formal tentang apa arti “mendekati”, garis singgung, dan turunan akan dikembangkan pada bagian limit dan Calculus I. Jangan menyimpulkan seluruh sifat kehalusan fungsi dari tiga sampel sekan semata.

## 6. Latihan bertahap

Semua domain adalah seluruh real kecuali dinyatakan atau dipaksa oleh rumus. Nyatakan jika kesimpulan tentang perubahan hanya berlaku pada interval tertentu.

### A — arah perubahan dan tanda

1. Buktikan $f(x)=5x-9$ naik tegas.
2. Buktikan $f(x)=4-3x$ turun tegas.
3. Apakah fungsi konstan $f(x)=-6$ tidak menurun? Apakah juga turun tegas?
4. Berikan contoh fungsi naik tegas yang mempunyai hasil negatif pada beberapa masukan.
5. Tentukan arah perubahan $f(x)=x^2$ pada $[-8,-2]$ dan $[1,5]$.
6. Buktikan arah perubahan $f(x)=3(x+4)^2+2$ di kiri dan kanan absis titik terendah.
7. Buktikan arah perubahan $g(x)=5-(x-2)^2$ di kedua sisi absis dua.
8. Temukan pasangan yang membantah klaim bahwa $f(x)=1/x$ turun tegas pada seluruh domain.
9. Fungsi $f(x)=\max\{0,x-2\}$ tidak menurun atau naik tegas? Buktikan.
10. Berikan satu pasangan yang menyangkal $f(x)=x^3-4x$ naik tegas pada seluruh real.

### B — simetri, pangkat, dan akar

11. Tentukan paritas $f(x)=x^6+2x^2$ dan apakah grafiknya nonnegatif.
12. Tentukan paritas $f(x)=x^5-3x$. Apakah ganjil menjamin naik tegas?
13. Tentukan orientasi kurva $x^6$ pada dua setengah garis, dengan alasan.
14. Buktikan $x^5$ naik tegas pada seluruh real.
15. Urutkan dari terkecil: $(2/3)^2$, $(2/3)^4$, $2/3$, $(2/3)^3$.
16. Hitung $\sqrt[4]{256}$, $\sqrt[3]{-64}$, dan seluruh solusi real $t^4=256$.
17. Sebutkan tiga titik eksak pada grafik $y=\sqrt[3]{x}$ yang asalnya dari grafik pangkat tiga.
18. Urutkan $4,\sqrt4,\sqrt[3]4,\sqrt[4]4$ dari terkecil.
19. Tentukan apakah $\sqrt x$ dan $\sqrt[3]x$ genap, ganjil, atau bukan keduanya. Jelaskan menggunakan domain.

### C — periodisitas

20. Buktikan bahwa jika $T$ periode, maka $5T$ juga periode.
21. Fungsi $f(x)=9$ pada $\mathbb R$ periodik? Apakah memiliki periode dasar?
22. Fungsi $f(x)=9$ pada domain $\mathbb Z$ periodik? Berapa periode dasarnya?
23. Apakah bilangan $2/7$ dan $\sqrt2$ merupakan periode bagi indikator rasional? Buktikan masing-masing.
24. Pada domain $\mathbb Z$, fungsi bernilai dua jika masukan kelipatan empat, dan satu selainnya. Tentukan periode dasar.
25. Jika fungsi real mempunyai periode dasar delapan, tentukan periode dasar $g(x)=f(x-5)$ dan $h(x)=f(-2x)$.
26. Fungsi pada interval $[0,10]$ bernilai konstan. Apakah periodik menurut definisi bab ini?
27. Buktikan bahwa fungsi naik tegas pada seluruh real tidak mempunyai periode positif.
28. Buktikan bahwa fungsi tidak menaik dan periodik pada seluruh real adalah konstan.

### D — interpretasi grafik

29. Bandingkan nilai $\lvert x\rvert$ dan $x^2$ untuk $0<\lvert x\rvert<1$ serta $\lvert x\rvert>1$.
30. Bandingkan nilai $\lvert\sin x\rvert$ dan $(\sin x)^2$ pada $x=\pi/6$. Apakah kedua grafik identik?
31. Untuk $h=1/20$, hitung kemiringan sekan dari $0$ ke $h$ dan dari $-h$ ke $0$ bagi $f(x)=x^2$ dan $g(x)=\lvert x\rvert$.
32. Fungsi $q(x)=x$ di semua titik kecuali $q(4)=100$. Apakah satu sketsa yang menggambar hanya masukan $0,1,2,3,5,6$ membuktikan naik tegas? Tunjukkan pasangan penyangkal.

## 7. Pembahasan latihan

### A

1. Untuk $u<v$, $f(v)-f(u)=5(v-u)>0$. Maka naik tegas.
2. Selisih $-3(v-u)<0$, sehingga turun tegas.
3. Tidak menurun, karena setiap pasangan mempunyai hasil sama. Tidak turun tegas, karena ada pasangan masukan berbeda dengan hasil sama.
4. Contohnya $f(x)=x-7$. Selisih hasil $v-u>0$, tetapi $f(0)=-7$.
5. Selisih kuadrat adalah $(v-u)(v+u)$. Pada interval pertama faktor kedua negatif, sehingga turun tegas. Pada interval kedua faktor kedua positif, sehingga naik tegas.
6. Selisihnya $3(v-u)(v+u+8)$. Untuk $u<v\le-4$, faktor kedua negatif; untuk $-4\le u<v$, positif. Jadi turun tegas di kiri dan naik tegas di kanan. Titik terendah $(-4,2)$.
7. $g(v)-g(u)=-(v-u)(v+u-4)$. Jika $u<v\le2$, tanda keseluruhan positif. Jika $2\le u<v$, negatif. Jadi naik tegas di kiri dan turun tegas di kanan.
8. Pilih $u=-2,v=2$. Hasilnya $-1/2<1/2$, walaupun $u<v$. Turun tegas seharusnya menuntut urutan sebaliknya.
9. Jika kedua masukan $\le2$, hasil keduanya nol. Jika kedua masukan $>2$, fungsi linear naik. Jika $u\le2<v$, hasil di $u$ nol dan di $v$ positif. Maka tidak menurun. Karena $f(0)=f(1)=0$, bukan naik tegas.
10. Ambil $u=0,v=1$. Hasil $0$ dan $-3$ bertentangan dengan klaim naik tegas.

### B

11. Kedua pangkat genap, maka $f(-x)=f(x)$. Keduanya tidak negatif, sehingga jumlah juga tidak negatif.
12. Pangkat lima dan satu sama-sama ganjil, maka $f(-x)=-f(x)$. Tetapi $f(0)=0>f(1)=-2$. Jadi ganjil tidak menjamin naik tegas.
13. Pada $[0,\infty)$, selisih pangkat $v^6-u^6$ positif jika $u<v$. Pada $(-\infty,0]$, paritas genap membuat hasil berkurang ketika besar mutlak masukan berkurang. Jadi naik tegas di kanan dan turun tegas di kiri.
14. Pada masukan nonnegatif, gunakan faktorisasi selisih pangkat dengan semua suku tidak negatif dan satu positif. Pada masukan nonpositif, gunakan tanda ganjil untuk membalik hubungan besar mutlak. Untuk masukan yang berada di sisi berlainan nol, tanda hasil mengikuti tanda masukan. Ini meliputi setiap pasangan.
15. Untuk bilangan positif kurang dari satu, pangkat yang lebih tinggi lebih kecil. Urutan: $(2/3)^4<(2/3)^3<(2/3)^2<2/3$.
16. Akar utama keempat adalah empat. Akar kubik negatif adalah $-4$. Persamaan pangkat empat memiliki dua solusi real, $-4$ dan $4$.
17. Misalnya $(-8,-2),(0,0),(27,3)$. Tukar koordinatnya untuk memeriksa bahwa $(-2,-8),(0,0),(3,27)$ terletak pada grafik pangkat tiga.
18. Karena $4>1$, berlaku $\sqrt[4]4<\sqrt[3]4<\sqrt4<4$.
19. Domain $\sqrt x$ tidak simetris terhadap nol, jadi fungsi itu bukan genap dan bukan ganjil menurut definisi. Akar kubik berdomain seluruh real dan memenuhi $\sqrt[3]{-x}=-\sqrt[3]x$, sehingga ganjil.

### C

20. Terapkan $f(x+T)=f(x)$ lima kali; setiap masukan baru sah oleh invariansi domain. Diperoleh $f(x+5T)=f(x)$, dan domain tetap sama.
21. Ya, semua $T>0$ periode. Karena $T/2$ selalu lebih kecil dan juga periode, tidak ada periode dasar.
22. Domain bulat harus kembali pada dirinya sendiri setelah translasi, sehingga pergeseran positif yang mungkin adalah bilangan bulat positif. Semua pergeseran itu mempertahankan nilai. Periode dasar satu.
23. Pergeseran $2/7$ mempertahankan status rasional atau irasional karena rasional tertutup terhadap penjumlahan dan pengurangan. Pergeseran $\sqrt2$ tidak: nilai di nol satu, nilai di $\sqrt2$ nol.
24. Translasi empat mempertahankan kelas kelipatan empat dan domain bulat. Periode positif yang lebih kecil hanya satu, dua, tiga; semuanya mengubah nilai di nol dari dua menjadi satu. Periode dasar empat.
25. Pergeseran fase tidak mengubah periode dasar, jadi delapan. Skala masukan $-2$ memampatkan periode dengan faktor dua, jadi empat.
26. Tidak. Untuk setiap $T>0$, titik $10$ bergeser keluar domain. Syarat domain gagal.
27. Jika $T>0$, selalu $x<x+T$. Naik tegas memberi $f(x)<f(x+T)$, bertentangan dengan kesamaan periodik.
28. Pilih $x<y$ lalu bilangan asli $n$ sehingga $y<x+nT$. Tidak menaik memberi $f(x)\ge f(y)\ge f(x+nT)=f(x)$. Maka dua hasil sama, sehingga fungsi konstan.

### D

29. Jika $0<|x|<1$, mengalikan $|x|$ dengan dirinya memperkecil hasil, sehingga $x^2<|x|$. Jika $|x|>1$, perkalian memperbesar hasil, sehingga $x^2>|x|$.
30. $\sin(\pi/6)=1/2$. Nilai mutlak sinus $1/2$, sementara kuadratnya $1/4$. Kedua grafik berbeda.
31. Untuk kuadrat, kemiringan kanan $h=1/20$ dan kiri $-h=-1/20$. Untuk nilai mutlak, kanan satu dan kiri negatif satu, terlepas dari ukuran langkah.
32. Tidak. Sketsa tidak menyertakan titik yang diubah. Pasangan $4<5$ memberi $q(4)=100>5=q(5)$, sehingga fungsi tidak naik tegas.

## 8. Evaluasi mandiri PC 2.1 D

Gunakan definisi dan bukti aljabar. Jangan menganggap bentuk grafik yang biasa terlihat sebagai fakta yang telah terbukti.

1. Buktikan $p(x)=-2(x+1)^2+8$ naik tegas pada $(-\infty,-1]$ dan turun tegas pada $[-1,\infty)$.
2. Buktikan $f(x)=2/x$ turun tegas pada masing-masing cabang, lalu tunjukkan bahwa ia bukan monoton pada domain gabungan.
3. Klasifikasikan paritas, tanda, dan interval perubahan $f(x)=x^8$.
4. Tentukan domain, himpunan hasil dan arah perubahan akar kelima. Jelaskan mengapa bukan dua cabang invers.
5. Fungsi $f:D\to\mathbb R$ diberikan oleh $f(x)=x$ untuk $x\le0$ dan $f(x)=0$ untuk $x>0$, dengan $D=\mathbb R$. Apakah tidak menurun atau naik tegas?
6. Pada domain $\mathbb Z$, fungsi $P(n)$ bernilai satu untuk $n$ kelipatan lima dan nol untuk masukan lainnya. Tentukan seluruh periode positif dan periode dasar.
7. Jika $F$ berperiode dasar 12 menit, tentukan periode dasar $F(3x-2)$ ketika satuan $x$ tetap menit. Jelaskan efek faktor dan pergeseran.
8. Fungsi $G$ periodik pada seluruh real dan tidak menurun. Jelaskan mengapa hasilnya sama pada sembarang $a<b$ tanpa memilih $b-a$ yang merupakan kelipatan periode.
9. Buktikan bahwa $\lvert\sin x\rvert$ dan $(\sin x)^2$ mempunyai periode dasar yang sama, tetapi berbeda pada $x=\pi/4$.
10. Dua fungsi mempunyai hasil yang sama pada seribu titik yang digambar. Apakah ini membuktikan keduanya mempunyai arah perubahan global yang sama? Berikan contoh yang menyanggah.

## 9. Kunci evaluasi dan gerbang penguasaan

1. $p(v)-p(u)=-2(v-u)(v+u+2)$. Untuk $u<v\le-1$, faktor kedua negatif, sehingga hasil positif. Untuk $-1\le u<v$, faktor kedua positif, sehingga hasil negatif.
2. Selisih $2(u-v)/(uv)$ negatif pada pasangan dengan tanda sama. Pada pasangan $-1<1$, hasil $-2<2$, sehingga gagal tidak menaik pada domain gabungan. Di cabang positif ia turun tegas, sehingga juga gagal tidak menurun secara global.
3. Pangkat delapan genap, maka refleksi pada sumbu vertikal mempertahankan grafik. Hasil tidak negatif dan nol hanya di nol. Dari faktorisasi selisih pangkat, naik tegas pada $[0,\infty)$, dan dari simetri turun tegas pada $(-\infty,0]$. Bukan monoton secara global.
4. Domain dan himpunan hasil keduanya seluruh real. Pangkat lima naik tegas di seluruh real; tiap hasil mempunyai tepat satu akar real. Maka inversnya juga naik tegas, tanpa pembatasan menjadi dua cabang.
5. Jika $u<v\le0$, hasil meningkat; jika $0<u<v$, keduanya nol; jika $u\le0<v$, hasil pertama tidak melebihi nol dan hasil kedua nol. Jadi tidak menurun. Bukan naik tegas karena $f(1)=f(2)=0$.
6. Domain bulat memaksa periode berupa bilangan bulat. Karena $P(0)=1$, periode harus memindahkan nol ke kelipatan lima. Semua kelipatan lima positif juga cukup, sebab penambahan kelipatan lima menjaga kelas kelipatan lima. Periode dasar lima.
7. Skala masukan faktor tiga mengubah periode dasar menjadi $12/3=4$ menit. Pergeseran dalam masukan tidak mengubah periode dasar; ia hanya memindahkan posisi pola.
8. Pilih bilangan asli $n$ begitu besar sehingga $a+nT>b$. Tidak menurun memberi $G(a)\le G(b)\le G(a+nT)=G(a)$. Jadi sama tanpa harus mengasumsikan jarak kelipatan periode.
9. Identitas $\sin(x+\pi)=-\sin x$ memberi periode $\pi$ pada kedua fungsi. Periode yang lebih kecil harus membawa nilai nol di nol ke nilai nol di $(0,\pi)$, padahal sinus tidak nol di sana. Pada $\pi/4$, hasilnya $\sqrt2/2$ dan $1/2$, berbeda.
10. Tidak. Misalnya pilih fungsi identitas dan fungsi yang identik dengannya kecuali pada titik $c$ yang tidak termasuk dalam sampel, ketika nilainya dinaikkan menjadi $c+10$. Keduanya sama pada seribu titik sampel, tetapi fungsi kedua gagal naik tegas pada pasangan $c<c+1$.

Kriteria penguasaan:

- Dapat menyatakan empat definisi monoton dan menjelaskan kuantornya.
- Dapat membuktikan arah perubahan melalui tanda selisih, dengan domain yang benar.
- Dapat membaca simetri, tanda, pangkat, dan akar tanpa merekonstruksi invers yang belum mempunyai cabang tepat.
- Dapat membedakan periode, periode dasar, fase, dan satuan; serta memberi contoh periodik tanpa periode dasar.
- Dapat memisahkan pengamatan gambar dari bukti dan menjelaskan alasan limit diperlukan untuk menilai bentuk lokal.

## 10. Atribusi dan batas cakupan

- **R4:** Michael Spivak, *Calculus*, edisi keempat, Publish or Perish, 2008. Bab 4 hlm. cetak 60–74 (PDF 79–93) diperiksa. Bab ini berfokus pada hlm. 60–65 dan soal 11–13 pada hlm. 71 (paritas, tanda, periodisitas, akar, pangkat dan perbandingan bentuk lokal). Materi grafik lainnya pada bab sumber ditempatkan di bagian PC 2 yang terkait, bukan dinyatakan selesai oleh satu bab ini.
- **R7:** Richard Courant dan Herbert Robbins, direvisi Ian Stewart, *What Is Mathematics?*, edisi kedua, Oxford University Press, 1996. Bab VI §1 hlm. cetak 273–289 (PDF 298–314) telah dibaca melalui OCR dan pemeriksaan visual pada audit Precalculus. Digunakan untuk hubungan fungsi, arah perubahan, invers dan pembacaan grafik. Kontinuitas formal tetap ditempatkan pada bab limit.
- **R1:** Serge Lang, *Basic Mathematics*, 1971. Dasar aljabar untuk faktorisasi selisih pangkat, urutan bilangan, akar, fungsi dan simetri telah dicakup pada Basic Math. Tidak ada locator R1 baru yang diklaim pada bab ini.
- Kredit leksikal berkaitan dengan register H4/H6/H8/H10/H11. Penjelasan, pembuktian, contoh, tabel titik dan soal disusun orisinal. Tidak ada klaim bahwa definisi historis semua istilah berasal dari satu buku.

Pembuktian formal tentang kontinuitas, titik tajam dan garis singgung akan dilakukan pada bagian limit dan turunan. Identitas serta sifat dasar sinus yang digunakan sebagai ilustrasi akan diturunkan secara lebih lengkap dalam bab trigonometri; bab ini bukan pengganti pendalaman tersebut.
