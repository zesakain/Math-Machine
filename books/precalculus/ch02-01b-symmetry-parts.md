# Bab PC 2.1 B — Simetri fungsi: genap, ganjil, nilai mutlak dan bagian fungsi

> **Pertanyaan utama:** bagaimana cara menggunakan simetri untuk memahami grafik, dan bagaimana satu fungsi dapat dipecah menjadi bagian-bagian yang lebih sederhana?

Dalam Basic Math kita telah mengenal simetri koordinat dan fungsi sinus, kosinus serta nilai mutlak. Dalam PC 1.1 kita juga sudah mempelajari domain, operasi fungsi, dan komposisi. Sekarang kita akan memakai semua dasar tersebut untuk memperoleh beberapa hasil yang berlaku bagi kelas fungsi yang luas.

Perhatikan baik-baik dua jenis kegiatan yang akan kita lakukan. Pertama, memeriksa apakah suatu fungsi mempunyai simetri tertentu. Kedua, membuat fungsi baru yang mempunyai simetri atau tanda tertentu, meskipun fungsi awal tidak memiliki sifat itu.

Kedua kegiatan tersebut akan berguna, misalnya ketika kelak kita menghitung integral pada interval simetris.

## 1. Simetri domain dan definisi fungsi genap atau ganjil

Bayangkan grafik sebuah fungsi yang memiliki nilai tertentu pada x=2. Untuk memeriksa simetri terhadap sumbu y, kita harus mengetahui apakah grafiknya mempunyai titik pada x=-2 dan berapa ordinat titik itu.

Jika x=-2 tidak termasuk domain, kita bahkan tidak dapat membuat perbandingan tersebut.

### 1.1 Domain simetris

Suatu himpunan $D\subseteq\mathbb R$ disebut **simetris terhadap nol** jika untuk setiap x di D, bilangan -x juga berada di D.

```math
x\in D\ \Longrightarrow\ -x\in D.
```

Contoh $[-3,3]$, $(-5,5)$, $\mathbb R$ dan $\mathbb R\setminus\{0\}$ adalah domain simetris. Himpunan $[-1,4]$ bukan domain simetris: angka 3 termasuk domain, tetapi -3 tidak termasuk.

Domain $(-2,2]$ juga bukan domain simetris. Walaupun kedua batasnya berjarak sama dari nol, titik 2 diikutsertakan dan -2 tidak. Jadi periksa tanda kurung intervalnya, bukan hanya letak kedua ujung.

Himpunan simetris tidak harus berupa satu interval. Misalnya, gabungan $[-4,-2]\cup[2,4]$ simetris dan tidak memuat nol. Himpunan kosong juga memenuhi definisi secara vakum karena tidak ada unsur yang melanggarnya.

### 1.2 Fungsi genap

Misalkan $f:D\to\mathbb R$ dan D simetris terhadap nol.

**Definisi.** f adalah fungsi genap jika

```math
f(-x)=f(x)\qquad \text{untuk semua }x\in D.
```

Contoh: $f(x)=3x^2+2$ untuk semua real.

```math
f(-x)=3(-x)^2+2=3x^2+2=f(x).
```

Karena kesetaraan itu berlaku untuk setiap x dalam domain, fungsi tersebut genap.

Secara geometris, jika $(x,f(x))$ berada pada grafik, titik $(-x,f(x))$ juga berada di grafik. Ini merupakan refleksi terhadap sumbu y.

Untuk fungsi genap dengan domain simetris, kita cukup memahami bagian grafik pada $x\ge0$ yang termasuk domain. Bagian pada x negatif dapat diperoleh dengan pencerminan.

Sebaliknya, jika grafik lengkap f simetris terhadap sumbu y, maka domainnya simetris dan $f(-x)=f(x)$. Jadi pencerminan tersebut merupakan konsekuensi sekaligus kriteria geometris dari definisi.

### 1.3 Fungsi ganjil

**Definisi.** f adalah fungsi ganjil jika domain D simetris terhadap nol dan

```math
f(-x)=-f(x)\qquad \text{untuk semua }x\in D.
```

Contoh: $g(x)=2x^3-5x$ untuk semua real.

```math
\begin{aligned}
g(-x)&=2(-x)^3-5(-x)\\
&=-2x^3+5x\\
&=-(2x^3-5x)=-g(x).
\end{aligned}
```

Grafik fungsi ganjil simetris terhadap titik asal. Titik $(x,y)$ mempunyai pasangan $(-x,-y)$, yaitu hasil rotasi 180 derajat terhadap $(0,0)$.

Jangan menukarkan simetri ini dengan pencerminan terhadap sumbu x. Titik $(x,y)$ yang dicerminkan terhadap sumbu x menjadi $(x,-y)$; absisnya tetap. Jika kedua titik berbeda itu merupakan anggota grafik fungsi, grafik akan gagal memenuhi uji garis vertikal.

Jika fungsi ganjil terdefinisi pada nol, maka

```math
f(0)=f(-0)=-f(0).
```

Jadi $2f(0)=0$ dan $f(0)=0$. Akan tetapi, fungsi ganjil tidak harus terdefinisi pada nol. Contohnya $f(x)=1/x$ pada $\mathbb R\setminus\{0\}$ adalah ganjil, karena $f(-x)=-1/x=-f(x)$.

Jika nilai fungsi pada 0 ditambahkan, kita harus menetapkan nilai 0 untuk mempertahankan sifat ganjil. Menetapkan nilai lain, misalnya $f(0)=1$, akan merusak sifat itu.

### 1.4 Bagaimana membuktikan paritas?

Istilah *paritas* (*parity*) berasal dari kata Latin *par*, yang menyatakan kesetaraan atau kesepadanan. Pada bilangan bulat, paritas biasanya membedakan genap dan ganjil. Dalam fungsi, kita memeriksa tanda keluaran ketika tanda masukan dibalik.

Kata *simetri* berasal dari Yunani *symmetria*, berkaitan dengan kesepadanan ukuran; *syn-* berarti bersama dan *metron* ukuran.

Kita menggunakan langkah yang dapat diulang untuk membuktikan paritas:

1. Tentukan domain dan periksa apakah simetris terhadap nol.
2. Hitung $f(-x)$ dengan mengganti setiap x dalam rumus dengan -x.
3. Bandingkan dengan $f(x)$ dan $-f(x)$.
4. Untuk membuktikan sifat genap atau ganjil, kesetaraan harus berlaku untuk semua x di domain. Satu nilai yang melanggarnya sudah cukup untuk membantah sifat itu.

Contoh $h(x)=2x^2+3x+4$ dengan domain real:

```math
h(-x)=2x^2-3x+4.
```

Fungsi ini bukan genap karena $h(1)=9$ dan $h(-1)=3$. Fungsi ini juga bukan ganjil karena $h(0)=4\ne0$.

Kedua sifat itu tidak saling meniadakan. Fungsi nol pada domain simetris memenuhi $f(-x)=f(x)=-f(x)=0$, sehingga sekaligus genap dan ganjil.

Sebaliknya, jika fungsi real pada domain simetris sekaligus genap dan ganjil, maka $f(x)=-f(x)$ untuk semua x. Jadi fungsi tersebut harus identik nol pada domain. Pernyataan ini juga konsisten pada domain kosong.

Pada domain yang bukan simetris, bab ini tidak menyebut fungsi genap atau ganjil. Contoh $f:[0,\infty)\to\mathbb R$ dengan $f(x)=x^2$ bukan fungsi genap menurut konvensi ini, walaupun rumus yang sama pada seluruh real mendefinisikan fungsi genap. Kita dapat mengatakan fungsi tersebut adalah restriksi dari fungsi genap, tetapi bukan menyamakan kedua fungsi.

**Dasar pengetahuan.** Grafik beberapa titik atau kemiripan visual dengan bentuk yang sudah dikenal bukan bukti universal. Paritas adalah pernyataan terhadap semua masukan domain. Bukti berasal dari identitas nilai atau dari kesamaan himpunan titik grafik yang diturunkan secara tepat.

Sumber bahasa: [Etymonline: parity](https://www.etymonline.com/word/parity), [symmetry](https://www.etymonline.com/word/symmetry). Acuan matematika: R1 §13.1 latihan 8–12, hlm. 317–318; R4 Bab 3 latihan 12 dan Bab 4 latihan 11, hlm. 51 dan 71.

## 2. Paritas hasil operasi fungsi

Kita sudah mengetahui bahwa fungsi genap atau ganjil mempunyai aturan tanda yang sederhana. Sekarang kita akan memeriksa bagaimana aturan ini berpindah ke fungsi hasil.

Untuk bagian 2.1 dan 2.2, misalkan f memiliki domain simetris $D_f$ dan g memiliki domain simetris $D_g$. Jumlah dan hasil kali keduanya terdefinisi pada domain irisan

```math
D=D_f\cap D_g.
```

Irisan dua himpunan simetris juga simetris: jika x berada dalam keduanya, -x juga berada dalam keduanya. Jadi definisi paritas dapat diterapkan pada hasil operasi.

Untuk meringkas bukti, tulis $\varepsilon_f=1$ bila f genap, dan $\varepsilon_f=-1$ bila f ganjil. Definisi yang terkait ialah

```math
f(-x)=\varepsilon_f f(x).
```

Demikian pula untuk g. Notasi tanda ini hanyalah singkatan pembuktian, bukan jenis fungsi baru. Jika fungsi nol, salah satu tanda dapat dipilih karena kedua kesamaan benar.

### 2.1 Penjumlahan dan pengurangan

Jika f dan g sama-sama genap, maka

```math
(f+g)(-x)=f(-x)+g(-x)=f(x)+g(x)=(f+g)(x).
```

Jika keduanya ganjil, maka

```math
(f+g)(-x)=-f(x)-g(x)=-(f+g)(x).
```

Bagaimana jika satu fungsi genap dan lainnya ganjil? Secara umum, hasilnya tidak harus berupa fungsi genap maupun fungsi ganjil. Ambil $f(x)=x^2+2$ (genap) dan $g(x)=x$ (ganjil).

```math
(f+g)(x)=x^2+x+2,\qquad (f+g)(-x)=x^2-x+2.
```

Keduanya tidak sama untuk semua x, dan yang kedua juga bukan lawan yang pertama untuk semua x. Karena itu hasilnya bukan genap maupun ganjil.

Namun kesimpulan tersebut tidak berarti bahwa jumlah satu fungsi genap dan satu fungsi ganjil **selalu** bukan keduanya. Jika salah satu dari komponen adalah fungsi nol pada domain irisan, hasilnya dapat mempunyai paritas komponen lain.

Lebih tepatnya, apabila E genap dan O ganjil pada D simetris, serta E+O genap, maka

```math
E(x)+O(x)=E(-x)+O(-x)=E(x)-O(x).
```

Jadi $2O(x)=0$ untuk semua x; O identik nol pada D. Dengan cara serupa, E+O ganjil hanya jika E identik nol pada D.

Tabel berikut merangkum jaminan yang berlaku umum.

| f | g genap | g ganjil |
|---|---|---|
| Genap | Genap | Tidak terjamin |
| Ganjil | Tidak terjamin | Ganjil |

Kata “tidak terjamin” berarti informasi paritas f dan g saja belum cukup untuk menjamin satu jenis tertentu. Karena fungsi nol sekaligus genap dan ganjil, sel tabel dapat berlaku dengan lebih dari satu label bagi fungsi tertentu.

Pengurangan mengikuti tabel yang sama: mengalikan g dengan -1 mempertahankan sifat genap atau ganjil, dan $f-g=f+(-g)$.

### 2.2 Hasil kali

Untuk h=fg, pada setiap x di domain irisan:

```math
\begin{aligned}
h(-x)&=f(-x)g(-x)\\
&=\varepsilon_f\varepsilon_g f(x)g(x)\\
&=\varepsilon_f\varepsilon_g h(x).
\end{aligned}
```

Apabila kedua tanda sama, hasil kali tanda adalah +1 dan h genap. Jika kedua tanda berbeda, hasil kali tanda adalah -1 dan h ganjil.

| f | g genap | g ganjil |
|---|---|---|
| Genap | Genap | Ganjil |
| Ganjil | Ganjil | Genap |

Contoh:

- $(x^2+1)(x^4-3)$ genap, karena kedua faktor genap.
- $(x^2+1)(x^3-2x)$ ganjil, karena satu faktor genap dan lainnya ganjil.
- $(x-4x^3)(2x)$ genap, karena kedua faktor ganjil.

Pola ini mengikuti perkalian tanda, bukan banyaknya suku atau bentuk yang tampak pada sketsa grafik.

Jika kita membentuk hasil bagi $f/g$, domainnya harus membuang semua x dengan $g(x)=0$. Karena g memiliki salah satu paritas, $g(-x)=\pm g(x)$; x merupakan titik nol tepat ketika -x juga titik nol. Oleh sebab itu domain hasil bagi tetap simetris.

Pada domain yang sah,

```math
\frac{f(-x)}{g(-x)}
=\frac{\varepsilon_f}{\varepsilon_g}\frac{f(x)}{g(x)}
=\varepsilon_f\varepsilon_g\frac{f(x)}{g(x)}.
```

Jadi tabel jaminannya sama dengan tabel hasil kali. Ini pengembangan langsung dari teorema tersebut.

### 2.3 Komposisi: urutan fungsi menentukan hasil

Komposisi tidak sama dengan hasil kali. Notasi $(f\circ g)(x)=f(g(x))$ berarti bahwa g dilakukan lebih dahulu, kemudian f menerima hasil g.

Domain alaminya adalah

```math
D=\{x\in D_g:g(x)\in D_f\}.
```

Misalkan $D_f$ dan $D_g$ simetris, dan masing-masing fungsi mempunyai paritas. Apakah D juga simetris?

Ambil $x\in D$. Jika g genap, $g(-x)=g(x)\in D_f$ sehingga -x termasuk D. Jika g ganjil, $g(-x)=-g(x)$; karena $D_f$ simetris dan $g(x)\in D_f$, maka $-g(x)\in D_f$. Jadi -x termasuk D juga.

Dengan demikian domain alami komposisinya simetris. Jika kita membatasi komposisi ke subdomain tambahan, batas tersebut harus simetris untuk mempertahankan pembahasan ini.

Sekarang periksa sifat nilai fungsi hasil.

**Kasus 1: g genap.** Masukan ke f pada x dan -x sama.

```math
(f\circ g)(-x)=f(g(-x))=f(g(x))=(f\circ g)(x).
```

Komposisi tersebut genap, tanpa harus mengetahui sifat f, selama semua nilai yang diperlukan terdefinisi. Misalnya $f(t)=t^3+7$ tidak genap maupun ganjil, tetapi $f(x^2)=x^6+7$ genap.

**Kasus 2: g ganjil dan f genap.** Masukan ke f berubah tanda, tetapi f memberikan keluaran yang sama.

```math
(f\circ g)(-x)=f(-g(x))=f(g(x)).
```

Maka komposisi genap.

**Kasus 3: g ganjil dan f ganjil.** Masukan ke f berubah tanda dan f juga membalik tanda keluaran.

```math
(f\circ g)(-x)=f(-g(x))=-f(g(x)).
```

Maka komposisi ganjil.

Tabel berikut memakai **f sebagai fungsi luar**, g sebagai fungsi dalam.

| f (luar) | g genap (dalam) | g ganjil (dalam) |
|---|---|---|
| Genap | Genap | Genap |
| Ganjil | Genap | Ganjil |

Berbeda dari tabel perkalian, dua fungsi ganjil yang dikomposisikan menghasilkan fungsi ganjil, bukan genap.

Periksa dengan contoh $f(x)=x^3$ (ganjil), $g(x)=2x$ (ganjil). Hasil kali keduanya $2x^4$ genap. Sementara komposisinya $f(g(x))=8x^3$ ganjil.

Contoh dengan pembatasan domain: $f(t)=\sqrt{4-t^2}$ pada $[-2,2]$ genap; $g(x)=3x$ pada seluruh real ganjil. Komposisi $f(g(x))=\sqrt{4-9x^2}$ memiliki domain $[-2/3,2/3]$, simetris, dan genap. Kita tidak boleh mengatakan fungsi hasil terdefinisi untuk seluruh real.

Contoh jebakan: $f(t)=\sqrt t$ memiliki domain $[0,\infty)$, tidak simetris. Jika $g(x)=x$ ganjil, komposisinya adalah $\sqrt x$ dengan domain $[0,\infty)$; tabel di atas tidak dapat dipakai untuk menyatakan paritas. Namun jika $g(x)=x^2$ genap, komposisi $\sqrt{x^2}=|x|$ terdefinisi untuk semua real dan genap. Bukti Kasus 1 membutuhkan g genap dan domain komposisi yang sah, bukan paritas f.

Acuan matematika: R4 Bab 3 latihan 12(a)–(c), hlm. 51; R1 §13.1 latihan 11–12, hlm. 318. Syarat domain umum dan tabel hasil bagi dijelaskan sebagai perincian berdasarkan definisi.

## 3. Menguraikan fungsi menjadi bagian genap dan ganjil

Pada fungsi $f(x)=2x^2+3x+4$, suku $2x^2+4$ membentuk fungsi genap dan $3x$ membentuk fungsi ganjil. Kita dapat menulis f sebagai jumlah keduanya.

Tetapi bagaimana jika fungsi tidak diberikan sebagai polinomial, melainkan tabel, fungsi trigonometri, atau rumus yang rumit? Apakah kita selalu dapat memisahkan komponen genap dan ganjil?

Kata *dekomposisi* berarti menguraikan suatu objek menjadi komponen. Akar kata *compose* berkaitan dengan Latin *componere*, menyusun bersama; awalan *de-* dapat menunjukkan tindakan pembalikan atau pemisahan. Dalam matematika, dekomposisi menuntut hubungan yang tepat antara objek awal dan komponennya.

### 3.1 Menemukan rumus, bukan sekadar menghafalnya

Misalkan $f:D\to\mathbb R$ dengan D simetris. Andaikan kita menemukan fungsi E genap dan O ganjil, keduanya dengan domain D, sehingga

```math
f(x)=E(x)+O(x).
```

Karena E genap dan O ganjil, mengganti x menjadi -x memberi

```math
f(-x)=E(-x)+O(-x)=E(x)-O(x).
```

Sekarang kita memiliki dua persamaan dengan dua nilai yang belum diketahui, E(x) dan O(x).

Jumlahkan kedua persamaan:

```math
f(x)+f(-x)=2E(x).
```

Kurangkan persamaan kedua dari yang pertama:

```math
f(x)-f(-x)=2O(x).
```

Karena bilangan real 2 tidak nol, rumus yang diinginkan harus berbentuk

```math
\boxed{E(x)=\frac{f(x)+f(-x)}2,\qquad
O(x)=\frac{f(x)-f(-x)}2}.
```

Di sini kita belum membuktikan bahwa E serta O benar-benar mempunyai sifat yang diinginkan. Kita baru menemukan calon yang **harus** dipenuhi jika dekomposisi demikian ada.

### 3.2 Bukti keberadaan

Definisikan E dan O menggunakan rumus di atas. Karena D simetris, $f(-x)$ tersedia bagi setiap x dalam D. Jadi keduanya merupakan fungsi real pada D.

Periksa sifat E:

```math
E(-x)=\frac{f(-x)+f(x)}2
=\frac{f(x)+f(-x)}2=E(x).
```

Maka E genap.

Periksa sifat O:

```math
O(-x)=\frac{f(-x)-f(x)}2
=-\frac{f(x)-f(-x)}2=-O(x).
```

Maka O ganjil.

Periksa bahwa keduanya memang menyusun kembali f:

```math
E(x)+O(x)
=\frac{f(x)+f(-x)+f(x)-f(-x)}2=f(x).
```

Jadi dekomposisi tersebut selalu ada untuk fungsi bernilai real dengan domain simetris.

### 3.3 Bukti keunikan

Jika $f=E_1+O_1$ serta $f=E_2+O_2$ dengan kedua E genap dan kedua O ganjil pada D, maka masing-masing dekomposisi harus memenuhi sistem dua persamaan pada §3.1.

Rumus yang diperoleh untuk komponen genap selalu $(f(x)+f(-x))/2$. Maka $E_1(x)=E_2(x)$ untuk setiap x. Demikian pula rumus komponen ganjil selalu $(f(x)-f(-x))/2$, sehingga $O_1(x)=O_2(x)$.

Karena domainnya sama dan nilai-nilainya sama, fungsi-fungsinya sama. Jadi dekomposisi genap–ganjil unik pada domain simetris yang dipilih.

Keunikan ini berbeda dari dekomposisi bilangan menjadi dua suku sembarang, yang umumnya memiliki tak berhingga pilihan. Sifat genap dan ganjil merupakan kendala tambahan yang menentukan komponen.

### 3.4 Contoh polinomial, rasional, dan fungsi dengan nilai mutlak

**Polinomial.** Untuk $f(x)=5x^3-4x^2+2x-7$, hitung

```math
f(-x)=-5x^3-4x^2-2x-7.
```

Komponen genap diperoleh dengan menjumlahkan kedua rumus dan membagi 2. Komponen ganjil diperoleh dengan mengurangkan dan membagi 2.

```math
E(x)=-4x^2-7,\qquad O(x)=5x^3+2x.
```

Jumlah keduanya adalah f. Kita juga dapat mengecek paritas masing-masing langsung. Untuk polinomial, suku berpangkat genap termasuk suku konstanta masuk ke E; suku berpangkat ganjil masuk ke O.

**Fungsi rasional.** Ambil $f(x)=1/(1-x)$ pada $\mathbb R\setminus\{1\}$. Domain tersebut tidak simetris karena -1 masih ada sedangkan 1 tidak.

Untuk membicarakan dekomposisi, ambil domain simetris terbesar yang terkandung dalam domain awal, yaitu $D=\mathbb R\setminus\{-1,1\}$. Restriksikan f ke D. Maka

```math
f(-x)=\frac1{1+x}.
```

```math
\begin{aligned}
E(x)&=\frac12\left(\frac1{1-x}+\frac1{1+x}\right)=\frac1{1-x^2},\\
O(x)&=\frac12\left(\frac1{1-x}-\frac1{1+x}\right)=\frac{x}{1-x^2}.
\end{aligned}
```

Domain kedua komponen tetap D. Jangan menyatakan hasil dekomposisi pada domain awal, karena rumus untuk f(-x) tidak tersedia pada semua masukan di domain awal.

Secara umum, bagi domain tak simetris A, himpunan

```math
D=\{x\in A:-x\in A\}
```

adalah domain simetris terbesar yang terkandung dalam A. Untuk setiap domain simetris di dalam A, setiap x dan -x pasti ada di A; karena itu domain tersebut merupakan bagian dari D.

**Nilai mutlak.** Ambil $f(x)=|x-2|$ untuk semua real. Nilai cerminnya $f(-x)=|-x-2|=|x+2|$. Maka

```math
E(x)=\frac{|x-2|+|x+2|}{2},\qquad
O(x)=\frac{|x-2|-|x+2|}{2}.
```

Untuk x=3, didapat $f(3)=1$ dan $f(-3)=5$, sehingga E(3)=3, O(3)=-2. Pada x=-3, E(-3)=3 dan O(-3)=2. Penjumlahan kedua komponen mengembalikan 1 pada x=3 dan 5 pada x=-3, seperti fungsi awal.

Jika x=0 ada di domain, rumus E memberi $E(0)=f(0)$, sedangkan O(0)=0. Hal ini konsisten dengan sifat fungsi ganjil.

**Dasar pengetahuan.** Rumus diperoleh dengan menyelesaikan persamaan yang wajib dipenuhi oleh calon komponen, kemudian dibuktikan keberadaannya dan keunikannya. Menemukan sebuah calon belum sama dengan membuktikan teorema.

Sumber bahasa: [Etymonline: decomposition](https://www.etymonline.com/word/decomposition). Acuan matematika: R4 Bab 3 latihan 13 hlm. 51; R1 §13.1 latihan 9 hlm. 317.

## 4. Setiap fungsi genap dapat dibentuk melalui nilai mutlak

Kita telah melihat bahwa fungsi genap mempunyai nilai sama untuk kedua tanda suatu masukan. Maka hasilnya hanya membutuhkan besar masukan, bukan tandanya.

Misalkan f genap pada domain simetris D. Definisikan himpunan

```math
D_+=D\cap[0,\infty).
```

Karena D simetris, $D_+=\{|x|:x\in D\}$.

Definisikan $g_0:D_+\to\mathbb R$ dengan $g_0(t)=f(t)$ untuk setiap t di D+. Untuk setiap x di D:

- Jika $x\ge0$, maka $|x|=x$ dan $g_0(|x|)=f(x)$.
- Jika $x<0$, maka $|x|=-x$ dan $g_0(|x|)=f(-x)=f(x)$.

Oleh karena itu

```math
f(x)=g_0(|x|)\qquad(x\in D).
```

Sebaliknya, jika f dapat ditulis $f(x)=g(|x|)$ pada domain D simetris dan rumus itu terdefinisi di sana, maka

```math
f(-x)=g(|-x|)=g(|x|)=f(x),
```

sehingga f genap.

Inilah sifat serat dari PC 1.1 C dalam bentuk khusus: pemetaan $x\mapsto|x|$ menggabungkan x dan -x, dan fungsi genap tepat tidak membedakan anggota serat tersebut.

### 4.1 Unik pada bagian yang dipakai, bebas di luar

Jika kita meminta g terdefinisi **hanya pada D+**, fungsi g unik. Untuk setiap $t\in D_+$, kita dapat memasukkan x=t sehingga $g(|t|)=g(t)=f(t)$.

Tetapi jika kita meminta g terdefinisi pada seluruh real, nilainya hanya terikat pada D+. Nilai g pada bilangan negatif tidak pernah digunakan oleh komposisi dengan nilai mutlak. Untuk domain D yang tidak mencakup seluruh real, nilai g pada unsur taknegatif di luar D+ juga bebas.

Contoh: f(x)=x^2+1 untuk seluruh real. Fungsi $g_0(t)=t^2+1$ pada $t\ge0$ adalah satu-satunya pilihan di bagian yang dipakai.

Dua perluasan ke seluruh real ialah

```math
g_1(t)=t^2+1,
```

```math
g_2(t)=
\begin{cases}
t^2+1,&t\ge0,\\
5,&t<0.
\end{cases}
```

Keduanya memenuhi $f(x)=g_i(|x|)$ untuk setiap real x, tetapi nilainya berbeda pada banyak t negatif. Dengan mengganti 5 menjadi sebarang konstanta real c, kita memperoleh tak berhingga banyak perluasan yang berbeda.

Karena itu pernyataan bahwa setiap fungsi genap dapat ditulis $g(|x|)$ dengan tak berhingga fungsi g tidak bertentangan dengan keunikan $g_0$ pada domain $D_+$. Yang bebas ialah nilai g di luar himpunan masukan yang sungguh digunakan.

### 4.2 Grafik melalui nilai mutlak pada masukan

Ambil suatu fungsi f yang belum tentu genap, dengan domain A. Definisikan

```math
h(x)=f(|x|).
```

Domain h adalah $\{x:|x|\in A\}$. Untuk menggambar h:

1. Pertahankan bagian grafik asli f dari x taknegatif yang terdefinisi.
2. Cerminkan bagian tersebut ke sisi x negatif.
3. Buang bagian asli f pada x negatif; bagian itu tidak menentukan h.

Contoh: $f(x)=x-2$ pada seluruh real. Maka

```math
h(x)=f(|x|)=|x|-2.
```

Pada x=3 dan x=-3, hasilnya sama, yaitu 1. Pada x=0, hasilnya -2. Titik puncak bawah grafik berbentuk V adalah $(0,-2)$, dan titik potong sumbu x adalah $(-2,0)$ dan $(2,0)$.

Jika f hanya tersedia pada $[1,3]$, maka domain $f(|x|)$ adalah $[-3,-1]\cup[1,3]$. Grafiknya tidak mempunyai titik pada x=0. Sekali lagi, simetri tidak mensyaratkan bahwa domain harus memuat nol.

Jika f hanya terdefinisi pada interval negatif, misalnya $[-4,-1]$, fungsi $f(|x|)$ memiliki domain kosong karena nilai mutlak tidak pernah negatif.

Acuan matematika: R4 Bab 3 latihan 12(d), hlm. 51; Bab 4 latihan 14(vi), hlm. 72. Penjelasan domain dan keunikan pada citra memperjelas kondisi dari PC 1.1 C.

## 5. Nilai mutlak pada keluaran dan bentuk grafik

Berlawanan dengan §4, sekarang kita mempertahankan masukan x dan mengubah keluaran f(x):

```math
k(x)=|f(x)|.
```

Domain k tetap sama dengan domain f. Jika f(x) taknegatif, k(x)=f(x); jika f(x) negatif, k(x)=-f(x).

Untuk menggambar grafik k, pertahankan titik-titik grafik f yang berada di atas atau tepat pada sumbu x. Cerminkan bagian di bawah sumbu x ke atas mengenai sumbu x. Tidak ada titik dari grafik asal yang dibuang karena masukan negatif; yang dilihat di sini ialah tanda **keluaran**.

Gunakan lagi $f(x)=x-2$, dengan domain real.

```math
h(x)=f(|x|)=|x|-2,\qquad k(x)=|f(x)|=|x-2|.
```

| x | $f(x)$ | $f(\lvert x\rvert)$ | $\lvert f(x)\rvert$ |
|---:|---:|---:|---:|
| -3 | -5 | 1 | 5 |
| 0 | -2 | -2 | 2 |
| 2 | 0 | 0 | 0 |
| 3 | 1 | 1 | 1 |

Grafik h simetris terhadap sumbu y tetapi tidak selalu berada di atas sumbu x. Grafik k selalu taknegatif, tetapi tidak simetris terhadap sumbu y: misalnya ordinat pada x=-3 dan x=3 berbeda.

Jangan menyamakan $f(|x|)$ dengan $|f(x)|$. Keduanya memang sama bagi fungsi tertentu, misalnya $f(x)=x$, tetapi argumen tersebut tidak berlaku umum.

Jika f genap, maka $|f(x)|$ genap:

```math
|f(-x)|=|f(x)|.
```

Jika f ganjil, kesamaan yang sama berlaku karena $|-f(x)|=|f(x)|$. Jadi nilai mutlak keluaran dari fungsi dengan salah satu paritas selalu merupakan fungsi genap pada domain simetris yang sama. Untuk fungsi sembarang, belum tentu.

Sebaliknya, $f(|x|)$ genap karena nilai masukannya sama pada x dan -x, walaupun f semula tidak mempunyai paritas — selama domain komposisi tidak diubah dengan batas tambahan yang tidak simetris.

### 5.1 Membandingkan grafik nilai mutlak dengan kuadrat

Ambil $p(x)=|x|$ dan $q(x)=x^2$ pada domain real. Keduanya genap dan taknegatif. Kedua grafik melalui (0,0), (1,1) serta (-1,1). Namun bentuknya berbeda.

Tetapkan $t=|x|\ge0$. Maka $q(x)=t^2$ dan $p(x)=t$. Bandingkan melalui

```math
q(x)-p(x)=t^2-t=t(t-1).
```

- Jika $0<t<1$, hasil kali negatif; berarti $x^2<|x|$.
- Jika $t>1$, hasil kali positif; berarti $x^2>|x|$.
- Jika t=0 atau t=1, kedua fungsi sama.

Maka kedua grafik berpotongan tepat pada x=-1, 0, 1. Sketsa nilai mutlak berupa dua sinar garis lurus yang bertemu di titik asal, sedangkan grafik kuadrat merupakan parabola.

Tabel kecil berikut menunjukkan bentuk di sekitar nol:

| x | $\lvert x\rvert$ | $x^2$ |
|---:|---:|---:|
| -1/2 | 1/2 | 1/4 |
| -1/10 | 1/10 | 1/100 |
| 0 | 0 | 0 |
| 1/10 | 1/10 | 1/100 |
| 1/2 | 1/2 | 1/4 |

Ketika x sangat kecil tetapi tidak nol, perbandingan $x^2/|x|=|x|$ juga kecil. Ini menjelaskan mengapa bagian parabola dekat titik asal terlihat lebih mendatar daripada grafik nilai mutlak.

Kita belum menggunakan turunan atau mendefinisikan garis singgung. Pernyataan yang telah dibuktikan di sini adalah urutan kedua keluaran pada interval tertentu dan hubungan perbandingannya, bukan teorema tentang keberadaan turunan.

### 5.2 Membandingkan nilai mutlak sinus dengan kuadrat sinus

Sekarang bandingkan $u(x)=|\sin x|$ dengan $v(x)=\sin^2x$. Keduanya genap, taknegatif, dan mempunyai nilai dari 0 sampai 1.

Karena $\sin(x+\pi)=-\sin x$, berlaku

```math
u(x+\pi)=u(x),\qquad v(x+\pi)=v(x).
```

Jadi $\pi$ adalah periode bagi kedua fungsi. Perhatikan bahwa keduanya mempunyai periode ini walaupun sinus dasar mempunyai periode $2\pi$. Bahkan $\pi$ merupakan periode positif terkecil: jika T adalah periode, $u(T)=u(0)=0$ atau $v(T)=v(0)=0$ memaksa $\sin T=0$, sehingga T kelipatan $\pi$.

Tetapkan $t=|\sin x|$, yang berada di interval [0,1]. Maka $t^2\le t$:

```math
0\le\sin^2x\le|\sin x|\le1.
```

Kesamaan terjadi tepat ketika t=0 atau t=1. Artinya, kedua grafik bertemu ketika $\sin x=0$ atau $\sin x=\pm1$, yaitu pada x kelipatan $\pi/2$.

| x | $\lvert\sin x\rvert$ | $\sin^2x$ |
|---|---|---|
| 0 | 0 | 0 |
| $\pi/6$ | $1/2$ | $1/4$ |
| $\pi/4$ | $\sqrt2/2$ | $1/2$ |
| $\pi/2$ | 1 | 1 |
| $\pi$ | 0 | 0 |
| $7\pi/6$ | $1/2$ | $1/4$ |

Untuk menyusun sketsa pada $[0,\pi]$, gunakan grafik sinus dasar. Nilai mutlak sinus membalik bagian negatif dari grafik sinus ke atas. Kuadrat sinus menyimpan tanda nonnegatif, tetapi menekan setiap nilai antara 0 dan 1 ke bawah.

Di dekat nol sinus, bila $\sin x\ne0$, perbandingan

```math
\frac{\sin^2x}{|\sin x|}=|\sin x|
```

memberitahu bahwa kuadrat sinus sangat kecil bila besar sinus kecil. Ini analog dengan perbandingan $x^2/|x|$. Pada sketsa, lembah kedua grafik berbeda bentuknya; kita akan dapat membahas perbedaan ketajaman dan kemulusan secara rigor dengan turunan kelak. Jangan memakai sketsa tersebut sebagai pembuktian bahwa salah satunya memiliki turunan di titik tertentu.

Acuan matematika: R4 Bab 4 latihan 13 dan 14(vii), hlm. 71–72. Perbandingan urutan nilai dan pembuktian periode terkecil dikembangkan langsung dari identitas prasyarat trigonometri R1 serta Basic Math.

## 6. Fungsi maksimum dan minimum dari dua fungsi

Untuk dua bilangan real a dan b, $\max(a,b)$ adalah bilangan yang lebih besar atau sama dengan keduanya, sedangkan $\min(a,b)$ yang lebih kecil atau sama. Jika a=b, keduanya menghasilkan nilai a.

Kata *maksimum* berkaitan dengan Latin *maximus*, terbesar; *minimum* dengan *minimus*, terkecil. Dalam bab ini kita membentuk maksimum atau minimum **titik demi titik**, bukan mencari nilai terbesar f di seluruh domain.

Ambil fungsi f dan g bernilai real pada domain masing-masing. Definisikan

```math
M(x)=\max(f(x),g(x)),\qquad
m(x)=\min(f(x),g(x)),
```

pada $D=D_f\cap D_g$. Pada setiap masukan dalam D, kita membandingkan dua ordinat yang tersedia.

Contoh: $f(x)=x+1$ serta $g(x)=3-x$ untuk semua real.

- Pada x=0, f=1 dan g=3. Maka M(0)=3, m(0)=1.
- Pada x=1, keduanya 2. Maka M(1)=m(1)=2.
- Pada x=2, f=3 dan g=1. Maka M(2)=3, m(2)=1.

Untuk sketsa grafik M, pilih ordinat paling atas dari kedua kurva pada setiap x. Untuk grafik m, pilih ordinat paling bawah. Titik peralihan dapat ditemukan dengan menyelesaikan $f(x)=g(x)$, lalu memeriksa tanda selisih f-g pada bagian domain yang tersisa.

Dalam contoh tadi, $f(x)\ge g(x)$ tepat ketika $x\ge1$. Maka

```math
M(x)=
\begin{cases}
3-x,&x<1,\\
x+1,&x\ge1,
\end{cases}
\qquad
m(x)=
\begin{cases}
x+1,&x<1,\\
3-x,&x\ge1.
\end{cases}
```

Pada x=1, kita dapat memasukkan titik batas ke cabang mana pun karena kedua nilai sama. Apabila ada batas domain, pastikan satu titik memang terdefinisi dahulu, kemudian tentukan cabang yang dipilih.

### 6.1 Rumus maksimum dan minimum memakai nilai mutlak

Mari cari cara menuliskan maksimum dan minimum tanpa membuat daftar kasus pada setiap contoh.

Untuk dua bilangan a,b, bila $a\ge b$, nilai $|a-b|$ adalah a-b dan

```math
\frac{a+b+|a-b|}{2}
=\frac{a+b+a-b}{2}=a.
```

Jika $a<b$, maka $|a-b|=b-a$; rumus yang sama menghasilkan b. Jadi pada kedua kasus, rumus itu menghasilkan bilangan terbesar.

Dengan tanda minus sebagai ganti plus, rumus menghasilkan bilangan terkecil. Secara umum:

```math
\max(a,b)=\frac{a+b+|a-b|}{2},\qquad
\min(a,b)=\frac{a+b-|a-b|}{2}.
```

Identitas ini hanya menyatakan hubungan untuk setiap pasangan bilangan real. Kita dapat menerapkannya pada bilangan f(x) dan g(x).

```math
\boxed{\max(f,g)=\frac{f+g+|f-g|}{2}}
```

```math
\boxed{\min(f,g)=\frac{f+g-|f-g|}{2}}
```

Kedua ruas pada tiap identitas merupakan fungsi pada domain irisan D. Kesamaan nilai pada setiap titik domain membuktikan kesamaan fungsi.

Untuk $f(x)=x+1$ dan $g(x)=3-x$, jumlah f+g selalu 4, selisih f-g adalah $2x-2$. Maka

```math
M(x)=2+|x-1|,\qquad m(x)=2-|x-1|.
```

Perhatikan: M tidak memiliki nilai maksimum global pada seluruh real, walaupun ia disebut fungsi maksimum dari dua fungsi. Istilah “maksimum” di sini membandingkan dua nilai pada x yang sama, bukan mencari titik tertinggi seluruh grafik.

### 6.2 Memotong grafik dengan garis horizontal

Sebagai kasus penting, pilih g(x)=c dengan c konstanta. Grafik $\max(f,c)$ mengangkat semua bagian f yang berada di bawah tinggi c ke garis $y=c$, sedangkan bagian yang sudah di atasnya dibiarkan. Grafik $\min(f,c)$ menurunkan bagian di atas c ke garis tersebut dan mempertahankan bagian yang sudah di bawahnya.

Jika $c=1$ dan $f(x)=x^2$, fungsi $\max(x^2,1)$ mempunyai bagian datar bernilai 1 pada $[-1,1]$, lalu mengikuti parabola di luar interval tersebut. Domain tetap seluruh real.

Jika domain f tidak seluruh real, garis horizontal pengganti hanya berlaku pada titik yang memang berada dalam domain f; maksimum dengan fungsi konstan tidak mengisi lubang domain f.

Acuan matematika: R4 Bab 3 latihan 14, hlm. 51; Bab 4 latihan 14(viii)–(x), hlm. 72.

## 7. Bagian positif, bagian negatif, dan dua fungsi taknegatif

Maksimum dan minimum dengan nol muncul begitu sering sehingga kita perlu nama dan notasi khusus.

Misalnya, $f(x)$ dapat menyatakan saldo perubahan bersih dalam suatu model. Pada nilai positif, terjadi kenaikan; pada nilai negatif, terjadi penurunan. Kita ingin membedakan kenaikan dan besar penurunan tanpa membuang informasi asli.

### 7.1 Dua konvensi bagian negatif

Definisikan bagian positif f sebagai

```math
f_+(x)=\max(f(x),0).
```

Bagian ini selalu taknegatif. Untuk bagian negatif, ada dua notasi yang berbeda.

**Konvensi bertanda.** Spivak menyebut $\min(f,0)$ sebagai bagian negatif. Kita tulis $N(x)=\min(f(x),0)$, sehingga N tidak pernah positif. Dalam konvensi ini,

```math
f=f_++N.
```

**Konvensi besar bagian negatif.** Buku-buku tertentu mendefinisikan bagian negatif sebagai besarnya penurunan (taknegatif):

```math
f_-(x)=\max(-f(x),0)=-\min(f(x),0).
```

Dengan konvensi ini,

```math
\boxed{f=f_+-f_-},\qquad
\boxed{|f|=f_++f_-}.
```

Kita memakai konvensi kedua untuk simbol $f_-$ dalam bab ini, tetapi tidak menyebut konvensi pertama salah. Perbedaan konvensi hanya terletak pada apakah tanda negatif disimpan di dalam fungsi atau di luar fungsi sebagai pengurangan.

Periksa pada suatu titik x:

- Jika $f(x)>0$, bagian positif adalah f(x), bagian negatif bertanda adalah nol, dan besar bagian negatif juga nol.
- Jika $f(x)<0$, bagian positif nol, bagian negatif bertanda adalah f(x), dan besar bagian negatif adalah -f(x).
- Jika $f(x)=0$, semua bagian bernilai nol.

Contoh: untuk nilai fungsi -5, bagian positif 0. Bagian negatif bertanda adalah -5, sedangkan besar bagian negatif adalah 5. Keduanya dapat dipakai untuk merekonstruksi nilai -5, melalui $0+(-5)$ atau $0-5$.

### 7.2 Rumus bagian positif dan negatif

Terapkan identitas maksimum dan minimum dari §6 pada pasangan f(x) dan 0.

```math
f_+=\frac{f+|f|}{2},\qquad
N=\frac{f-|f|}{2}.
```

Karena $f_-=-N$, kita juga mempunyai

```math
f_-=\frac{|f|-f}{2}.
```

Kedua fungsi $f_+$ dan $f_-$ tidak negatif, dan hasil kali titik demi titiknya selalu nol:

```math
f_+(x)f_-(x)=0\qquad(x\in D).
```

Mengapa? Karena pada setiap x, jika f(x) positif maka $f_-(x)=0$; jika f(x) negatif, $f_+(x)=0$; jika f(x)=0, keduanya nol. Jadi kedua bagian tidak pernah sama-sama positif pada titik yang sama.

Contoh: ambil $f(x)=x-3$.

```math
f_+(x)=
\begin{cases}
0,&x<3,\\
x-3,&x\ge3,
\end{cases}
\qquad
f_-(x)=
\begin{cases}
3-x,&x<3,\\
0,&x\ge3.
\end{cases}
```

Pada x=1, f(1)=-2, dengan bagian positif 0 dan bagian negatif taknegatif 2. Pada x=5, f(5)=2, dengan bagian positif 2 dan bagian negatif taknegatif 0. Pada x=3, semua nilai nol.

Untuk menggambar bagian positif, ikuti grafik f yang berada di atas sumbu x dan gantikan bagian negatif dengan ordinat 0. Bagian negatif bertanda N mempertahankan cabang bawah dan mengganti bagian positif dengan nol. Besar bagian negatif $f_-$ kemudian mencerminkan grafik N ke atas mengenai sumbu x.

### 7.3 Tak berhingga dekomposisi sebagai selisih dua fungsi taknegatif

Kita telah membuktikan $f=f_+-f_-$. Jadi setiap fungsi real dapat ditulis sebagai selisih dua fungsi taknegatif pada domain yang sama.

Apakah cara menulisnya unik?

Ambil fungsi taknegatif t pada domain f. Definisikan

```math
g=f_++t,\qquad h=f_-+t.
```

Karena masing-masing suku penjumlahan taknegatif, g dan h taknegatif. Selisihnya tetap f:

```math
g-h=f_++t-(f_-+t)=f_+-f_-=f.
```

Bila domain tak kosong, kita dapat mengambil t sebagai fungsi konstan 0,1,2,3, dan seterusnya; semua pasangan yang dihasilkan berbeda. Jadi representasi tersebut tidak unik dan terdapat tak berhingga banyak pilihan. Untuk domain kosong hanya ada satu fungsi kosong bertipe tertentu; pernyataan “tak berhingga banyak” tidak berlaku pada kasus itu.

Contoh: untuk $f(x)=x-3$, ambil t(x)=4. Maka $g(x)=\max(x-3,0)+4$ dan $h(x)=\max(3-x,0)+4$. Keduanya selalu minimal 4, tetapi selisihnya masih x-3.

Kita bahkan dapat mengenali **semua** kemungkinan pasangan. Misalkan $f=g-h$ dengan g,h taknegatif pada domain yang sama. Definisikan

```math
t(x)=\min(g(x),h(x)).
```

Untuk x dengan $f(x)\ge0$, berlaku $g(x)\ge h(x)$, jadi t=h(x); akibatnya $g(x)=f(x)+t(x)=f_+(x)+t(x)$ dan $h(x)=f_-(x)+t(x)$ karena bagian negatif nol.

Pada x dengan $f(x)<0$, $g(x)<h(x)$, sehingga t=g(x). Di sini $f_+(x)=0$ dan $h(x)=-f(x)+t(x)=f_-(x)+t(x)$. Maka kedua rumus berjalan juga dalam kasus ini.

Jadi setiap pasangan nonnegatif yang memenuhi $f=g-h$ mempunyai bentuk

```math
g=f_++t,\qquad h=f_-+t,\qquad t\ge0.
```

Pasangan alami $(f_+,f_-)$ unik jika kita menambahkan syarat $g(x)h(x)=0$ untuk setiap x. Sebab pada kondisi ini, $\min(g(x),h(x))=0$, sehingga t identik nol.

Bandingkan dengan dekomposisi genap–ganjil: keduanya menghasilkan dua fungsi yang menyusun f, tetapi syarat dekomposisinya berbeda. Dekomposisi genap–ganjil unik pada domain simetris. Selisih dua fungsi taknegatif umumnya tidak unik, kecuali kita melarang kedua bagian positif bersamaan pada titik yang sama.

### 7.4 Hubungan bagian fungsi dengan paritas

Jika f genap, maka $|f|$ juga genap. Rumus $f_+=(f+|f|)/2$ dan $f_-=(|f|-f)/2$ memperlihatkan bahwa kedua bagian taknegatif tersebut genap.

Jika f ganjil, bagian positif dan besar bagian negatif saling dipertukarkan oleh pencerminan masukan:

```math
\begin{aligned}
f_+(-x)&=\max(f(-x),0)\\
&=\max(-f(x),0)=f_-(x).
\end{aligned}
```

Serupa, $f_-(-x)=f_+(x)$. Keduanya tidak harus genap atau ganjil secara terpisah. Contohnya f(x)=x: bagian positif adalah $\max(x,0)$, sedangkan besar bagian negatif $\max(-x,0)$. Keduanya saling tercermin terhadap sumbu y.

**Dasar pengetahuan.** Perumusan bagian positif dan negatif tidak memerlukan gambar, asumsi tentang kontinuitas, atau turunan. Semua identitas telah diperoleh dari definisi maksimum, minimum, dan nilai mutlak pada bilangan real, lalu dipindahkan ke fungsi melalui operasi titik demi titik.

Acuan matematika: R4 Bab 3 latihan 14–15, hlm. 51, dan Bab 4 latihan 14(viii)–(x), hlm. 72. Karakterisasi semua pasangan nonnegatif dan catatan domain kosong merupakan pengembangan asli untuk memperjelas batas teorema.

## 8. Ringkasan teknik dan syarat

- Periksa dahulu apakah domain simetris terhadap nol. Baru gunakan pengujian $f(-x)=f(x)$ atau $f(-x)=-f(x)$.
- Untuk operasi titik demi titik, periksa domain irisan. Jumlah fungsi sejenis mempertahankan paritas; hasil kali mengikuti aturan perkalian tanda.
- Untuk komposisi, tentukan fungsi dalam dan luar serta domain alami. Komposisi fungsi dalam genap selalu genap jika terdefinisi; jika fungsi dalam ganjil, paritas fungsi luar menentukan hasil.
- Dekomposisi $f=E+O$ diperoleh dari f(x) dan f(-x) melalui rumus rata-rata serta setengah selisih. Kedua komponennya unik pada domain simetris.
- $f(|x|)$ membangun simetri dengan membalik **masukan** negatif; $|f(x)|$ membalik **keluaran** negatif.
- Maksimum/minimum fungsi membandingkan nilai pada titik yang sama, bukan mencari maksimum global.
- Dengan konvensi taknegatif untuk kedua bagian, $f=f_+-f_-$ dan $|f|=f_++f_-$. Jika tidak menambahkan syarat kedua bagian tidak boleh positif bersamaan, selisih dua fungsi taknegatif dapat mempunyai tak berhingga representasi pada domain tak kosong.


## 9. Latihan bertahap

Jangan membuka pembahasan sebelum mencoba. Pada soal klasifikasi, selalu mulai dari domain. Untuk klaim yang tidak benar, carilah penyangkal yang jelas.

### Kelompok A — Definisi, domain dan simetri

1. Tentukan mana domain berikut yang simetris terhadap nol: $[-4,4]$, $[-4,4)$, $[-5,-2]\cup[2,5]$, $[1,5]$, dan $\{0\}$.

2. Klasifikasikan $f(x)=4x^4-3x^2+6$ pada seluruh real. Buktikan dengan definisi.

3. Klasifikasikan $g(x)=x^5+7x^3-2x$ pada seluruh real. Tentukan g(-2) dari g(2), tanpa menghitung pangkat lagi.

4. Apakah $h(x)=x^2-2x+3$ pada seluruh real genap, ganjil, sekaligus keduanya, atau bukan keduanya? Beri contoh penyangkal bila perlu.

5. Klasifikasikan fungsi $f(x)=x^2$ jika domainnya $[0,\infty)$, dengan konvensi domain simetris dalam bab ini.

6. Misalkan $f(x)=3/x$ untuk x tak nol, dan $f(0)=c$. Cari nilai c agar fungsi ganjil pada seluruh real. Adakah nilai c yang membuat fungsi genap?

7. Jika f sekaligus genap dan ganjil pada D simetris, buktikan bahwa f identik nol pada D.

8. Cari paritas dari $\sin x$, $\cos x$, $\tan x$, dan $\tan^2x$ pada domain alamiah masing-masing. Periksa domain yang tidak memuat beberapa titik.

### Kelompok B — Operasi dan komposisi

9. Diberi $f(x)=x^2+5$ serta $g(x)=2x^4-3x^2$. Tanpa menguraikan semua suku, klasifikasikan f+g dan fg.

10. Diberi f(x)=x^3-2x serta g(x)=4x. Klasifikasikan f-g dan fg.

11. Berikan contoh jumlah fungsi genap tak nol dan fungsi ganjil tak nol yang bukan genap maupun ganjil pada seluruh real.

12. Buktikan bahwa bila E genap dan O ganjil pada D simetris, E+O ganjil hanya jika E identik nol pada D.

13. $f(x)=\sqrt{16-x^2}$ dan $g(x)=x^3$ mempunyai domain alamiah. Cari domain fg dan paritasnya.

14. $f(x)=x^2+1$ serta $g(x)=x^3$ pada seluruh real. Klasifikasikan $f/g$ pada domain alamiahnya.

15. f(t)=t^3-2t ganjil dan g(x)=x^2+1 genap. Klasifikasikan $f\circ g$ dan $g\circ f$, beserta alasannya.

16. $f(t)=\sqrt{9-t^2}$ dan $g(x)=2x$. Cari domain $f(g(x))$ dan klasifikasikan paritasnya. Jelaskan apakah $f(g(x))$ tetap genap jika domainnya dibatasi lagi menjadi $[0,1]$.

### Kelompok C — Dekomposisi genap dan ganjil

17. Uraikan $f(x)=3x^4-5x^3+2x-8$ menjadi bagian genap E dan ganjil O.

18. Uraikan $f(x)=\cos x+2\sin x+3$ menjadi E dan O tanpa menghitung nilai sudut istimewa.

19. Ambil f(x)=|x+1| untuk semua real. Hitung E(2), O(2), E(-2) dan O(-2) dari rumus dekomposisi.

20. Restriksikan $f(x)=1/(2-x)$ ke domain simetris terbesar yang termasuk domain alami. Hitung E(x) dan O(x).

21. Misalkan f diberikan oleh tabel berikut pada domain $\{-2,-1,0,1,2\}$: f(-2)=4, f(-1)=8, f(0)=5, f(1)=2, f(2)=10. Lengkapi tabel E dan O pada kelima titik.

22. Buktikan bahwa bila $D$ simetris, setiap f bernilai real pada D mempunyai dekomposisi $f=E+O$ yang unik.

23. Untuk f(x)=4x^2-1 pada domain real, tuliskan fungsi $g_0:[0,\infty)\to\mathbb R$ yang memenuhi $f(x)=g_0(|x|)$. Berikan dua perluasan g ke seluruh real yang berbeda.

24. Jika $f:\mathbb R\to\mathbb R$ dapat ditulis sebagai $f(x)=g(|x|)$, buktikan f genap meskipun g tidak genap. Mengapa nilai g pada masukan negatif tidak ditentukan oleh f?

### Kelompok D — Transformasi nilai mutlak dan grafik

25. Untuk $f(x)=x+3$ pada seluruh real, tuliskan $f(|x|)$ dan $|f(x)|$; cari nilai keduanya pada x=-5 dan x=0.

26. Fungsi f hanya terdefinisi pada interval $[2,6]$. Tentukan domain $f(|x|)$ dan $|f(x)|$. Jelaskan perbedaan aturan grafiknya.

27. Misalkan f hanya terdefinisi pada $(-5,-1]$. Apa domain $f(|x|)$? Apa domain $|f(x)|$?

28. Carilah semua x real yang memenuhi $x^2=|x|$. Pada interval mana $x^2<|x|$?

29. Untuk $p(x)=|x|$ dan $q(x)=x^2$, hitung p serta q pada x=1/4 dan x=2. Jelaskan perbandingan besar nilai di sekitar titik asal dan jauh darinya dengan menggunakan $q(x)/p(x)$.

30. Tentukan kapan $\sin^2x=|\sin x|$. Mana yang lebih besar pada x=$\pi/3$? Nyatakan periode positif terkecil dari kedua fungsi.

31. Jika f adalah fungsi ganjil pada domain simetris, buktikan bahwa $|f(x)|$ genap. Berikan contoh fungsi asal yang tidak genap maupun ganjil dan yang nilai mutlak keluarannya juga tidak genap.

### Kelompok E — Maksimum, minimum dan bagian positif/negatif

32. Ambil f(x)=2x+3 dan g(x)=7-x. Cari absis perpotongan keduanya, lalu tulis $\max(f,g)$ dan $\min(f,g)$ sebagai fungsi per bagian.

33. Gunakan rumus nilai mutlak untuk mendapatkan maksimum dan minimum f(x)=3x-1 dan g(x)=x+5 pada domain real.

34. Tentukan rumus per bagian $h(x)=\max(x^2,4)$ dan $k(x)=\min(x^2,4)$. Tentukan bagian grafik yang datar.

35. $f(x)=5/x$ dengan domain $x\ne0$. Tentukan domain $\max(f,1)$ dan tulis rumus per bagian. Bedakan kasus x positif dan negatif.

36. Untuk $f(x)=2x-6$, cari $f_+(x)$, bagian negatif bertanda N(x), serta besar bagian negatif $f_-(x)$ menurut konvensi buku ini. Evaluasi ketiganya pada x=1 dan x=5.

37. Buktikan dari kasus f(x) positif, negatif, dan nol bahwa $f=f_+-f_-$, $|f|=f_++f_-$, dan $f_+f_-=0$.

38. Tulis fungsi f(x)=x^2-4 sebagai selisih dua fungsi taknegatif dengan dua cara berbeda. Tunjukkan bahwa syarat hasil kali kedua fungsi nol memilih satu pasangan tertentu.

39. Misalkan f=g-h dengan g,h taknegatif pada D. Definisikan $t=\min(g,h)$. Buktikan $g=f_++t$ dan $h=f_-+t$. Jelaskan kapan representasi tersebut unik dan kapan terdapat tak berhingga banyak representasi.

40. Ambil $f(x)=x^3-x$ pada seluruh real. Buktikan $f_+(-x)=f_-(x)$. Identifikasi hubungan grafik kedua bagian terhadap sumbu y.

## 10. Evaluasi penguasaan

Kerjakan tanpa membuka solusi. Target 8/10 disertai alasan, dengan perhatian khusus pada syarat domain.

1. Fungsi $f(x)=x^4$ diberi domain $[-2,3]$. Apakah genap menurut definisi bab ini? Tuliskan domain simetris terbesar di dalam domain awal dan klasifikasikan restriksinya.

2. $u(x)=5x^2+1$ genap dan $v(x)=x^3+2x$ ganjil. Klasifikasikan u+v, uv, $u\circ v$, dan $v\circ u$. Jelaskan perbedaan hasil kali dan komposisi dengan contoh.

3. Tentukan bagian genap dan ganjil dari $f(x)=7x^5-3x^2+2x+4$ pada real. Buktikan bahwa pasangan yang kamu peroleh memang memenuhi definisi.

4. Buktikan keunikan dekomposisi genap–ganjil dari kondisi $f=E+O$, tanpa menggunakan klaim intuitif bahwa suku genap dan ganjil “terlihat berbeda”.

5. Ambil f(x)=|x|+2. Berikan dua fungsi g dari real ke real yang berbeda, tetapi keduanya memenuhi $f(x)=g(|x|)$. Jelaskan mengapa nilai g pada bagian yang dipakai tetap unik.

6. $f(x)=x-4$. Bandingkan grafik $f(|x|)$ dan $|f(x)|$. Tentukan titik terendah dan titik potong sumbu x untuk masing-masing.

7. Buktikan bahwa $\sin^2x\le|\sin x|$ untuk semua real x dan nyatakan nilai x yang menghasilkan kesamaan. Gunakan fakta tentang nilai sinus, bukan turunan.

8. Untuk $f(x)=4-x$ dan $g(x)=x+2$, cari maksimum dan minimum sebagai rumus nilai mutlak. Tentukan titik peralihannya.

9. $f(x)=3-2x$. Tuliskan $f_+$, bagian negatif bertanda N dan besar bagian negatif $f_-$; hitung ketiganya pada x=3.

10. Tunjukkan bahwa $f(x)=x^2-9$ memiliki tak berhingga cara sebagai selisih dua fungsi taknegatif. Nyatakan syarat tambahan yang menjadikan pasangan unik, dan buktikan mengapa.

## 11. Pembahasan latihan

### Kelompok A

**1.** Simetris: $[-4,4]$, $[-5,-2]\cup[2,5]$, serta $\{0\}$. Pada tiap himpunan tersebut, jika x termasuk, -x juga termasuk. Himpunan $[-4,4)$ tidak simetris karena memuat -4 tetapi tidak 4. Himpunan $[1,5]$ tidak simetris karena memuat 1 tetapi tidak -1.

**2.** Domain real simetris. Karena pangkat 4 dan 2 genap,

```math
f(-x)=4(-x)^4-3(-x)^2+6=4x^4-3x^2+6=f(x).
```

Jadi f genap.

**3.** $g(-x)=-x^5-7x^3+2x=-g(x)$, sehingga g ganjil. Pada x=2, $g(2)=32+56-4=84$. Karena ganjil, $g(-2)=-84$.

**4.** Domain real simetris, tetapi h(1)=2 dan h(-1)=6, berbeda; jadi bukan genap. h(0)=3, bukan nol, sehingga bukan ganjil. Kesimpulannya bukan keduanya.

**5.** Domain $[0,\infty)$ tidak simetris karena memiliki 1 tetapi tidak -1. Jadi dengan konvensi bab ini fungsi tidak disebut genap maupun ganjil. Ia merupakan restriksi fungsi genap $x^2$ yang terdefinisi pada seluruh real.

**6.** Untuk x tak nol, $f(-x)=-f(x)$ berlaku. Agar juga benar pada x=0, harus c=-c, sehingga c=0. Fungsi tidak genap untuk nilai c apa pun karena pada x=1, f(1)=3 dan f(-1)=-3.

**7.** Untuk setiap x dalam D, kedua sifat memberi $f(x)=f(-x)=-f(x)$. Maka $2f(x)=0$ dan $f(x)=0$. Jadi f identik nol pada domain.

**8.** Sinus ganjil dan kosinus genap pada seluruh real. Tangen didefinisikan pada real kecuali $\pi/2+k\pi$ untuk k bulat. Domain itu simetris karena lawan setiap titik yang dikeluarkan juga merupakan titik yang dikeluarkan. Dari $\tan(-x)=-\tan x$, tangen ganjil dan kuadrat tangen genap pada domain tersebut.

### Kelompok B

**9.** Kedua fungsi genap, sehingga f+g genap dan fg genap. Hasil kali tanda paritas +1·+1 adalah +1.

**10.** Kedua fungsi ganjil. Karena -g juga ganjil, f-g ganjil. Hasil kali dua fungsi ganjil genap.

**11.** Contoh $E(x)=x^2$, $O(x)=2x$. Jumlah $s(x)=x^2+2x$. Pada 1, s(1)=3; pada -1, s(-1)=-1. Kedua nilai bukan sama dan bukan saling berlawanan: -1 bukan 3 dan bukan -3. Maka s bukan genap maupun ganjil.

**12.** Jika E+O ganjil, maka

```math
E(-x)+O(-x)=-(E(x)+O(x)).
```

Dengan sifat kedua komponen, ruas kiri $E(x)-O(x)$ dan ruas kanan $-E(x)-O(x)$. Tambahkan O(x) pada kedua ruas: $E(x)=-E(x)$. Jadi E(x)=0 pada seluruh D.

**13.** Domain f adalah [-4,4] dan f genap; domain g real dan g ganjil. Domain produk adalah [-4,4], simetris. Produk adalah ganjil.

**14.** Domain hasil bagi adalah $\mathbb R\setminus\{0\}$, sebab $x^3=0$ tepat ketika x=0. Fungsi pembilang genap, penyebut ganjil. Pada domain hasil bagi,

```math
\frac{f(-x)}{g(-x)}=\frac{f(x)}{-g(x)}=-\frac{f(x)}{g(x)}.
```

Jadi ganjil.

**15.** Dalam $f\circ g$, fungsi dalam g genap; hasilnya genap. Dalam $g\circ f$, fungsi luar g genap dan dalam f ganjil, sehingga juga genap. Periksa: $f(g(-x))=f(g(x))$ dan $g(f(-x))=g(-f(x))=g(f(x))$.

**16.** Komposisi $\sqrt{9-4x^2}$ membutuhkan $9-4x^2\ge0$, ekuivalen dengan $|x|\le3/2$. Domainnya $[-3/2,3/2]$. Fungsi luar genap, dalam ganjil, sehingga komposisi genap pada domain tersebut. Jika direstriksikan lagi ke [0,1], domain tidak simetris; restriksi itu tidak disebut genap menurut konvensi bab ini.

### Kelompok C

**17.** Hitung $f(-x)=3x^4+5x^3-2x-8$. Jumlah dan selisih yang dibagi 2 memberi

```math
E(x)=3x^4-8,\qquad O(x)=-5x^3+2x.
```

Jumlahnya kembali sama dengan f; E hanya memiliki pangkat genap/konstanta dan O hanya pangkat ganjil.

**18.** Kosinus dan konstanta genap, sinus ganjil. Maka

```math
E(x)=\cos x+3,\qquad O(x)=2\sin x.
```

Kedua fungsi merupakan komponen unik berdasarkan teorema dekomposisi.

**19.** f(2)=3 dan f(-2)=1, sehingga

```math
E(2)=\frac{3+1}2=2,\qquad O(2)=\frac{3-1}2=1.
```

Karena E genap, E(-2)=2. Karena O ganjil, O(-2)=-1.

**20.** Domain awal $\mathbb R\setminus\{2\}$. Domain simetris terbesar adalah $D=\mathbb R\setminus\{-2,2\}$. Pada D, $f(-x)=1/(2+x)$. Maka

```math
E(x)=\frac2{4-x^2},\qquad O(x)=\frac{x}{4-x^2}.
```

Periksa dengan menambahkan dua pecahan, hasil $(2+x)/(4-x^2)=1/(2-x)$ pada D. Rumus komponen mempertahankan domain yang telah ditetapkan.

**21.** Gunakan E sebagai setengah jumlah nilai yang saling berhadapan dan O sebagai setengah selisihnya.

| x | f(x) | E(x) | O(x) |
|---:|---:|---:|---:|
| -2 | 4 | 7 | -3 |
| -1 | 8 | 5 | 3 |
| 0 | 5 | 5 | 0 |
| 1 | 2 | 5 | -3 |
| 2 | 10 | 7 | 3 |

Setiap baris memenuhi E(x)+O(x)=f(x). Baris yang berlawanan x menunjukkan E genap dan O ganjil.

**22.** Definisikan $E(x)=(f(x)+f(-x))/2$ dan $O(x)=(f(x)-f(-x))/2$. Domain D simetris, sehingga kedua fungsi terdefinisi. Mengganti x dengan -x menunjukkan $E(-x)=E(x)$ dan $O(-x)=-O(x)$. Jumlahnya f. Bila ada pasangan lain $\widetilde E,\widetilde O$, dari $f(x)=\widetilde E(x)+\widetilde O(x)$ dan $f(-x)=\widetilde E(x)-\widetilde O(x)$, penjumlahan dan pengurangan menghasilkan rumus yang persis sama. Maka pasangan unik.

**23.** Pada $t\ge0$, harus $g_0(t)=4t^2-1$. Dua perluasan misalnya

```math
g_1(t)=4t^2-1,\qquad
g_2(t)=
\begin{cases}
4t^2-1,&t\ge0,\\
0,&t<0.
\end{cases}
```

Keduanya memenuhi $g_i(|x|)=4|x|^2-1=4x^2-1$ untuk setiap real x, tetapi berbeda pada t=-1.

**24.** Karena $|-x|=|x|$, berlaku $f(-x)=g(|-x|)=g(|x|)=f(x)$. Jadi f genap. Pada setiap x, masukan g selalu taknegatif. Nilai g pada bilangan negatif tidak ikut menentukan f; kita dapat mengubahnya tanpa mengubah komposisi.

### Kelompok D

**25.** Bentuk pertama $h(x)=|x|+3$; bentuk kedua $k(x)=|x+3|$. Pada x=-5, h=8 dan k=2. Pada x=0, h=k=3. Jadi kedua transformasi berbeda walaupun kebetulan bertemu pada beberapa masukan.

**26.** Domain $f(|x|)$ adalah $\{x:2\le|x|\le6\}=[-6,-2]\cup[2,6]$. Grafiknya dibuat dari bagian asli [2,6] dan pencerminannya ke sisi kiri. Domain $|f(x)|$ tetap [2,6]; ordinat negatif pada interval itu dicerminkan ke atas tanpa menambah titik pada x negatif.

**27.** Karena $|x|\ge0$ untuk setiap real x, tidak satu pun hasil nilai mutlak berada dalam interval $(-5,-1]$. Maka domain $f(|x|)$ kosong. Domain $|f(x)|$ adalah $(-5,-1]$, sama dengan f.

**28.** Tetapkan $t=|x|\ge0$. Persamaan menjadi $t^2=t$, atau $t(t-1)=0$. Jadi t=0 atau t=1; x=0,1,-1. Ketaksamaan $t^2<t$ berlaku untuk $0<t<1$, sehingga intervalnya $(-1,0)\cup(0,1)$.

**29.** Pada x=1/4, p=1/4 dan q=1/16. Pada x=2, p=2 dan q=4. Untuk x bukan nol, $q(x)/p(x)=|x|$. Rasio kurang dari 1 saat $0<|x|<1$, sama dengan 1 saat |x|=1, dan lebih besar dari 1 saat |x|>1.

**30.** Karena $t=|\sin x|\in[0,1]$, persamaan $\sin^2x=|\sin x|$ menjadi $t^2=t$, sehingga t=0 atau t=1. Ini terjadi tepat ketika x kelipatan $\pi/2$. Pada $x=\pi/3$, nilai mutlak sinus $\sqrt3/2$ dan kuadrat sinus 3/4; $\sqrt3/2>3/4$. Kedua fungsi mempunyai periode $\pi$ karena $\sin(x+\pi)=-\sin x$. Periode positif yang lebih kecil dari $\pi$ tidak mungkin karena dengan periode T, nilai pada T harus sama dengan 0, sehingga $\sin T=0$ dan T kelipatan $\pi$. Jadi periode positif terkecil $\pi$.

**31.** Jika f ganjil, $|f(-x)|=|-f(x)|=|f(x)|$. Jadi nilai mutlak keluarannya genap. Contoh fungsi tanpa paritas adalah $f(x)=x+2$ pada real. $|f(1)|=3$ dan $|f(-1)|=1$; nilai mutlak keluarannya bukan genap. Fungsi asal juga bukan ganjil karena f(0)=2.

### Kelompok E

**32.** Samakan $2x+3=7-x$, sehingga $3x=4$ atau $x=4/3$. Selisih f-g adalah $3x-4$; f lebih tinggi jika $x\ge4/3$. Maka

```math
\max(f,g)=
\begin{cases}
7-x,&x<4/3,\\
2x+3,&x\ge4/3,
\end{cases}
\qquad
\min(f,g)=
\begin{cases}
2x+3,&x<4/3,\\
7-x,&x\ge4/3.
\end{cases}
```

Pada x=4/3, kedua nilai sama dengan 17/3.

**33.** Jumlah f+g adalah $4x+4$ dan selisih f-g adalah $2x-6=2(x-3)$. Maka

```math
\max(f,g)=2x+2+|x-3|,\qquad
\min(f,g)=2x+2-|x-3|.
```

Untuk x di bawah 3, g lebih tinggi, dan untuk x di atas 3, f lebih tinggi.

**34.** $x^2\le4$ tepat ketika $-2\le x\le2$. Jadi

```math
h(x)=
\begin{cases}
4,&|x|\le2,\\
x^2,&|x|>2,
\end{cases}
\qquad
k(x)=
\begin{cases}
x^2,&|x|\le2,\\
4,&|x|>2.
\end{cases}
```

Grafik h datar pada [-2,2]. Grafik k datar pada $(-\infty,-2]$ dan $[2,\infty)$ (nilai batas tepat 4 pada kedua rumus).

**35.** Domain tetap $\mathbb R\setminus\{0\}$. Pada x negatif, $5/x<0<1$ sehingga maksimum 1. Pada x positif, $5/x\ge1$ tepat ketika $x\le5$. Maka

```math
\max(f(x),1)=
\begin{cases}
1,&x<0,\\
5/x,&0<x\le5,\\
1,&x>5.
\end{cases}
```

Nilai x=0 tetap tidak terdefinisi.

**36.** $f(x)=2x-6$ tidak negatif tepat jika $x\ge3$. Dengan notasi maksimum dan minimum,

```math
f_+=\max(2x-6,0),\quad N=\min(2x-6,0),\quad
f_-=\max(6-2x,0).
```

Untuk x=1, f=-4, jadi $f_+=0$, N=-4, $f_-=4$. Untuk x=5, f=4, jadi $f_+=4$, N=0, $f_-=0$.

**37.** Jika f(x)>0, maka $(f_+,f_-)=(f(x),0)$. Selisihnya f(x), jumlahnya |f(x)|, dan hasil kalinya 0. Jika f(x)<0, pasangan menjadi $(0,-f(x))$; selisihnya f(x) dan jumlahnya -f(x)=|f(x)|, hasil kalinya tetap 0. Jika f(x)=0, kedua bagian nol. Dengan demikian ketiga identitas berlaku pada setiap titik domain.

**38.** Pasangan alami adalah

```math
g_0=\max(x^2-4,0),\qquad h_0=\max(4-x^2,0).
```

Keduanya taknegatif dan selisihnya $x^2-4$. Pasangan kedua dapat dipilih $g_1=g_0+2,\ h_1=h_0+2$. Selisihnya sama, walaupun kedua anggota pasangan kedua positif pada setiap x. Pada pasangan alami, salah satu bagian selalu nol. Jika diperlukan gh=0 untuk seluruh x, maka pada setiap titik dengan f(x)>0 harus g=f(x), h=0; ketika f(x)<0 harus g=0, h=-f(x); ketika f(x)=0 keduanya nol. Jadi pasangan alami satu-satunya.

**39.** Bila f(x)=g(x)-h(x) taknegatif, g(x)≥h(x), sehingga t=h(x), $f_+(x)=g(x)-h(x)$, dan $f_-(x)=0$. Jadi $g(x)=f_+(x)+t(x)$ dan $h(x)=f_-(x)+t(x)$.

Bila f(x)<0, g(x)<h(x), sehingga t=g(x), $f_+(x)=0$ dan $f_-(x)=h(x)-g(x)$. Kedua rumus tetap berlaku. Sebaliknya, setiap t taknegatif memberi pasangan taknegatif dengan selisih f. Untuk D tak kosong, pilihan t=0,1,2,... memberi tak berhingga pasangan. Tambahkan syarat gh identik nol, maka t identik nol dan pasangan unik. Pada domain kosong, hanya satu pasangan fungsi kosong yang mungkin untuk kodomain real.

**40.** Fungsi f ganjil karena $f(-x)=-x^3+x=-f(x)$. Maka

```math
f_+(-x)=\max(f(-x),0)=\max(-f(x),0)=f_-(x).
```

Jadi grafik $f_-$ merupakan pencerminan grafik $f_+$ mengenai sumbu y.

## 12. Pembahasan evaluasi

**1.** Domain [-2,3] tidak simetris karena memuat 3 tetapi bukan -3. Fungsi tersebut tidak disebut genap menurut definisi bab ini. Domain simetris terbesar ialah [-2,2]. Restriksi pada domain ini genap karena $(-x)^4=x^4$ untuk semua masukan yang sah.

**2.** Pada real, u+v bukan genap maupun ganjil, sebab komponen u genap tak nol dan v ganjil tak nol. Hasil kali uv ganjil. Komposisi $u\circ v$ genap karena u genap dan v ganjil. Komposisi $v\circ u$ genap karena fungsi dalam u genap. Sebagai contoh, untuk dua fungsi ganjil $x^3$ dan $2x$, hasil kali $2x^4$ genap, tetapi komposisi $8x^3$ ganjil. Maka aturan hasil kali berbeda dari komposisi.

**3.** Hitung $f(-x)=-7x^5-3x^2-2x+4$. Maka

```math
E(x)=\frac{f(x)+f(-x)}2=-3x^2+4,\qquad
O(x)=\frac{f(x)-f(-x)}2=7x^5+2x.
```

E genap karena mengganti x dengan -x mempertahankan nilainya, O ganjil karena tanda hasil terbalik. Jumlahnya adalah f.

**4.** Misalkan f=E+O dengan E genap dan O ganjil. Mengganti x dengan -x menghasilkan $f(-x)=E(x)-O(x)$. Dua persamaan menentukan $E(x)=(f(x)+f(-x))/2$ dan $O(x)=(f(x)-f(-x))/2$. Setiap pasangan yang memenuhi syarat harus mempunyai nilai yang sama pada setiap x dalam domain bersama, sehingga pasangan fungsi unik.

**5.** Misalnya

```math
g_1(t)=|t|+2,\qquad
g_2(t)=
\begin{cases}
t+2,&t\ge0,\\
-5,&t<0.
\end{cases}
```

Pada masukan $|x|\ge0$, kedua fungsi memberi $|x|+2=f(x)$. Jika t≥0, substitusi x=t memberi g(t)=f(t)=t+2. Karena itu nilai kedua fungsi di bagian taknegatif terpaksa sama. Nilai pada bagian negatif bebas.

**6.** $h(x)=f(|x|)=|x|-4$ mempunyai titik terendah $(0,-4)$ dan titik potong sumbu x $(-4,0),(4,0)$. $k(x)=|f(x)|=|x-4|$ mempunyai titik terendah $(4,0)$, sekaligus satu titik potong sumbu x. Yang pertama mencerminkan sisi grafik masukan taknegatif terhadap sumbu y, sedangkan yang kedua mencerminkan ordinat negatif terhadap sumbu x.

**7.** Tetapkan $t=|\sin x|$. Karena sinus berada antara -1 dan 1, t berada antara 0 dan 1. Maka $t^2\le t$; persamaan terjadi hanya ketika t=0 atau t=1. Jadi $\sin^2x\le|\sin x|$, dengan kesamaan tepat pada x kelipatan $\pi/2$.

**8.** Jumlah f+g adalah 6, selisih f-g adalah $2-2x=2(1-x)$. Maka

```math
\max(f,g)=3+|1-x|,\qquad
\min(f,g)=3-|1-x|.
```

Titik peralihan terjadi saat $|1-x|=0$, yaitu x=1. Kedua nilai pada peralihan adalah 3.

**9.** $f_+=\max(3-2x,0)$, $N=\min(3-2x,0)$, dan $f_-=\max(2x-3,0)$. Pada x=3, f=-3 sehingga bagian positif 0, bagian negatif bertanda -3, dan besarnya 3.

**10.** Pasangan dasar ialah $g_0=\max(x^2-9,0)$ dan $h_0=\max(9-x^2,0)$. Untuk setiap c≥0, pasangan $g=g_0+c$ serta $h=h_0+c$ taknegatif dengan selisih f. Pasangan berbeda ketika c berbeda, sehingga tak berhingga pilihan. Bila disyaratkan gh identik nol, pada titik f positif pasangan terpaksa (f,0), pada f negatif pasangan terpaksa (0,-f), dan pada f nol keduanya nol. Maka pasangan dasar unik.

## 13. Titik berhenti dan kredit akademik

Setelah membaca bagian ini, kamu seharusnya dapat membuktikan dan membantah paritas fungsi dengan definisi, menyusun tabel hukum operasi dengan syarat domain yang tepat, memperoleh dekomposisi genap–ganjil secara unik, dan membentuk bagian fungsi memakai nilai mutlak.

Membaca dan mengerjakan beberapa contoh belum menunjukkan penguasaan otomatis. Jika latihan tentang domain, urutan komposisi, atau dua konvensi bagian negatif masih keliru, ulangi bagian tersebut sebelum melanjutkan.

### Atribusi sumber dan batas cakupan

- **R1:** Serge Lang, _Basic Mathematics_, Addison-Wesley, 1971, §13.1 latihan 8–12 hlm. 317–318 (PDF 333–334). Sumber tersebut membahas definisi fungsi genap/ganjil, dekomposisi, beberapa fungsi trigonometri dan sifat penjumlahan serta perkalian. Definisi pada domain simetris selain seluruh real dan koreksi syarat domain dijelaskan eksplisit di sini.
- **R4:** Michael Spivak, _Calculus_, edisi keempat, Publish or Perish, 2008, Bab 3 latihan 12–15 hlm. 51 (PDF 70; halaman berikutnya diperiksa untuk memastikan batas keluarga latihan); Bab 4 latihan 11 dan 13 hlm. 71 (PDF 90), latihan 14(vi)–(x) hlm. 72 (PDF 91). Penjelasan mencakup keunikan dekomposisi, representasi melalui nilai mutlak, perbedaan konvensi bagian negatif, dan tak berhingga representasi selisih nonnegatif. Bagian periodik, translasi, dan skala yang lebih umum dicatat kembali sesuai unit lain kurikulum; di sini pembahasan periode dibatasi pada dua contoh grafik trigonometri.
- Etimologi simetri, paritas dan dekomposisi dikreditkan dekat definisinya. Asal istilah maksimum/minimum merujuk [maximum](https://www.etymonline.com/word/maximum) dan [minimum](https://www.etymonline.com/word/minimum), Online Etymology Dictionary.
- Seluruh narasi, contoh, 40 latihan, 10 evaluasi, dan pembahasan di atas disusun secara mandiri. Pembacaan sumber dipakai untuk menelusuri konsep dan tujuan, bukan menyalin urutan soal asli.

Tidak ada teorema turunan yang digunakan pada perbandingan grafik nilai mutlak dan kuadrat. Penjelasan itu mempersiapkan pertanyaan tentang kemulusan grafik yang akan dijawab rigor di Kalkulus I.
