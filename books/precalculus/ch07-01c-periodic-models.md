# Bab PC 7.1 C — Amplitudo, periode, fase, dan model berkala

Kita telah mempelajari sinus, kosinus, dan tangen sebagai fungsi sudut. Kini kita akan mengubah sudut menjadi fungsi suatu masukan, misalnya waktu.

Satu putaran roda, perubahan tinggi naik-turun, dan perubahan arah pandang dapat dijelaskan melalui model yang berulang. Namun tidak semua gerakan yang tampak berulang adalah sinus, dan grafik yang berosilasi terus-menerus belum tentu periodik.

**Prasyarat:** radian, lingkaran satuan, tanda dan nilai trigonometri, rumus penjumlahan sudut, transformasi grafik, fungsi eksponensial/logaritma, serta sifat nilai mutlak. Kita belum menggunakan turunan.

## 1. Model sinus dengan empat parameter

Mulailah dengan bentuk

```math
y(t)=D+A\sin(Bt+C).
```

Di sini $t$ adalah masukan, misalnya waktu. Huruf $A,B,C,D$ merupakan parameter, yakni bilangan yang dipilih dan kemudian dianggap tetap dalam satu model.

Makna masing-masing:

- $D$ adalah tinggi garis tengah atau translasi vertikal.
- $|A|$ adalah amplitudo (amplitude), simpangan maksimum dari garis tengah apabila $A\ne0$ dan $B\ne0$.
- $B$ mengendalikan kecepatan perubahan sudut per satuan masukan.
- $C$ adalah fase awal (initial phase), sudut ketika $t=0$.

Untuk sementara kita asumsikan bahwa $t$ dapat mengambil seluruh bilangan real, serta $A$ dan $B$ tidak nol. Kondisi degenerat akan dibahas pada bagian berikutnya.

Karena $-1\le\sin\theta\le1$, mengalikan dengan $A$ memberikan

```math
-|A|\le A\sin(Bt+C)\le|A|.
```

Menambahkan $D$ memberi batas tinggi

```math
D-|A|\le y(t)\le D+|A|.
```

Karena $B\ne0$, argumen $Bt+C$ mencakup seluruh real. Maka sinus dapat mencapai -1 dan 1. Batas bawah serta batas atas benar-benar tercapai untuk beberapa $t$.

Jadi nilai maksimum $y_{\max}=D+|A|$, minimum $y_{\min}=D-|A|$. Membalik hubungan ini memberi

```math
D=\frac{y_{\max}+y_{\min}}2,\qquad
|A|=\frac{y_{\max}-y_{\min}}2.
```

Amplitudo bukan nilai maksimum kecuali garis tengah berada di nol. Misalnya fungsi $10+3\sin t$ mempunyai amplitudo 3, maksimum 13, dan minimum 7.

Nilai mutlak pada $A$ penting. Fungsi $10-3\sin t$ memiliki batas tinggi yang sama; bagian positif dari grafik dipertukarkan dengan bagian negatif terhadap garis tengah.

**Kredit:** R4, Michael Spivak, *Calculus*, edisi keempat 2008, Bab 4, hlm. 60–65, problems 11 dan 14 hlm. 71–72 (transformasi grafik); R7, Richard Courant dan Herbert Robbins, revisi Ian Stewart, *What Is Mathematics?*, edisi kedua 1996, Bab VI §1, hlm. 273–289. R1 Serge Lang, *Basic Mathematics* (1971), Bab 11 §§4–6, hlm. 266–280, memberi landasan trigonometri, rumus sudut, aplikasi, dan rotasi.

## 2. Menghitung periode dan frekuensi dengan syarat yang tepat

Periode positif dari suatu fungsi $f$ adalah bilangan $T>0$ sehingga $f(t+T)=f(t)$ untuk seluruh $t$ pada domain dan translasi oleh $T$ menjaga domain. Jika ada periode positif terkecil, ia disebut periode terkecil atau periode dasar.

Untuk $y(t)=D+A\sin(Bt+C)$ dengan $A,B\ne0$ dan domain seluruh real, ambil

```math
T=\frac{2\pi}{|B|}.
```

Perubahan argumen setelah menambah $T$ adalah

```math
B(t+T)+C=Bt+C+\frac{2\pi B}{|B|}.
```

Suku tambahan ialah $2\pi$ atau $-2\pi$, keduanya kelipatan satu putaran. Maka $T$ benar-benar periode.

### Mengapa tidak ada periode yang lebih pendek?

Andaikan $P>0$ adalah sembarang periode. Karena $A\ne0$, persamaan periodisitas setara dengan

```math
\sin(Bt+C+BP)=\sin(Bt+C)
\quad\text{untuk semua }t.
```

Karena $B\ne0$, kita dapat memilih $t$ sehingga $\theta=Bt+C$ adalah sudut real apa pun.

Pilih $\theta=0$. Kita memperoleh $\sin(BP)=0$. Pilih $\theta=\pi/2$. Dengan identitas penjumlahan sudut,

```math
\sin(\pi/2+BP)=\cos(BP)=1.
```

Dari lingkaran satuan, kedua kondisi ini mengharuskan $BP=2k\pi$ untuk $k\in\mathbb Z$. Karena $P>0$ dan $B\ne0$, $k\ne0$. Periode positif terkecil ialah $2\pi/|B|$.

Pembuktian untuk kosinus serupa: jika $D+A\cos(Bt+C)$ mempunyai periode $P$, uji argumen 0 dan $\pi/2$ untuk memperoleh $\cos(BP)=1$ dan $\sin(BP)=0$.

### Frekuensi dan satuan

Frekuensi biasa ($\nu$) adalah banyak siklus per satuan masukan. Jika $T$ periode dasar, maka

```math
\nu=\frac1T,\qquad |B|=2\pi\nu.
```

Jika $t$ diukur dalam sekon, maka $\nu$ diukur dalam siklus per sekon, atau hertz (Hz). Besar $|B|$ diukur dalam radian per sekon: frekuensi sudut. Nilai bertanda $B$ menyimpan arah perubahan argumen, bukan banyak siklus negatif.

Contoh $y=2\sin(3\pi t)$ dengan $t$ dalam sekon. Periode dasar $2/3$ sekon, frekuensi $3/2$ Hz, frekuensi sudut $3\pi$ rad/sekon.

Jika sudut ditulis dalam derajat, maka satu siklus berukuran $360^\circ$, bukan $2\pi$ radian. Contoh $\sin(90^\circ t)$ mempunyai periode 4 satuan masukan. Dalam notasi radian, bentuk yang sama adalah $\sin(\pi t/2)$.

### Kasus degenerat

Jika $A=0$, fungsi $y(t)=D$ konstan. Jika $B=0$, fungsi $y(t)=D+A\sin C$ juga konstan. Dalam kedua kasus domain seluruh real, setiap $T>0$ adalah periode karena nilai tidak berubah. Tidak ada periode positif terkecil: $T/2$ selalu lebih kecil dan masih merupakan periode.

Amplitudo yang diukur sebagai setengah rentang adalah 0 untuk fungsi konstan. Pada kasus $B=0,A\ne0$, koefisien $A$ tidak menunjukkan amplitudo nyata karena sinus tidak mengunjungi seluruh argumen. Rumus maksimum/minimum bagian 1 tidak boleh digunakan.

Pada fungsi yang hanya dibatasi pada satu interval waktu pengamatan yang terbatas dan tidak kosong, rumus sinus bisa mempunyai pola periodik jika diperluas ke seluruh real, tetapi fungsi terbatas itu sendiri tidak memiliki domain yang dipertahankan oleh translasi nonnol. Dalam model praktis, “periode” sering berarti periode rumus perpanjangannya.

**Kredit:** R4 Bab 4, problem 11 hlm. 71, definisi periode, dan hlm. 72, pengaruh skala masukan; R1 Bab 11 §§4–6 hlm. 266–280, sifat periodik trigonometri dan sudut. Bukti periode terkecil di sini menggunakan rumus penjumlahan.

## 3. Fase, geseran horizontal, dan bentuk yang ekuivalen

Fase adalah argumen sudut yang menggambarkan posisi dalam siklus. Pada model $D+A\sin(Bt+C)$, fase pada masukan nol ialah $C$. Fase pada waktu $t$ adalah $Bt+C$.

Untuk $B\ne0$ kita dapat menuliskan

```math
Bt+C=B(t-h),\qquad h=-C/B.
```

Dengan demikian $y(t)=D+A\sin(B(t-h))$. Besar $h$ merupakan geseran horizontal: jika $h>0$, pola dasar tergeser ke kanan; jika $h<0$, pola dasar tergeser ke kiri.

Perhatikan perbedaan tanda:

- Pada $B(t-h)$, $h$ adalah geseran.
- Pada $Bt+C$, geseran ialah $-C/B$, bukan $C/B$.
- Fase $C$ diukur dalam radian, sedangkan $h$ diukur dalam satuan yang sama dengan $t$.

Contoh:

```math
y(t)=3+2\sin(4t-\pi).
```

Amplitudo 2, garis tengah 3, periode $\pi/2$. Geseran horizontal $h=\pi/4$ ke kanan. Garis tengah tercapai pada $t=h$, karena argumen nol.

Jika kita menambahkan $2k\pi$ pada fase, fungsi tidak berubah:

```math
\sin(Bt+C+2k\pi)=\sin(Bt+C).
```

Karena itu fase awal hanya ditentukan sampai kelipatan $2\pi$. Geseran $h$ dapat ditambah atau dikurangi kelipatan periode tanpa mengubah fungsi.

### Mengganti tanda A dan B

Identitas $\sin(\theta+\pi)=-\sin\theta$ memberi

```math
-A\sin\theta=A\sin(\theta+\pi).
```

Jadi koefisien amplitudo bertanda negatif dapat diubah menjadi positif dengan menambah fase $\pi$.

Jika $B<0$, tulis $b=-B>0$. Dari sifat ganjil sinus,

```math
A\sin(-bt+C)=-A\sin(bt-C).
```

Ini memungkinkan pemilihan bentuk baku dengan $A>0,B>0$ untuk model sinus tak konstan, setelah menyesuaikan fase.

Kosinus bersifat genap. Untuk kosinus, $\cos(-bt+C)=\cos(bt-C)$; tanda amplitudo negatif juga dapat ditukar dengan tambahan fase $\pi$.

### Sinus atau kosinus: pilihan bentuk

Identitas $\sin\theta=\cos(\theta-\pi/2)$ menunjukkan dua model berikut sama:

```math
D+A\sin(Bt+C)
=
D+A\cos(Bt+C-\pi/2).
```

Dengan demikian kita boleh memilih sinus atau kosinus berdasarkan data yang hendak digunakan.

Jika kita mengetahui posisi maksimum, kosinus dengan amplitudo positif lebih nyaman karena $\cos0=1$. Jika kita mengetahui saat melintasi garis tengah dengan arah naik, sinus dengan koefisien positif dan $B>0$ lebih nyaman karena $\sin0=0$ dan sinus bernilai negatif sesaat sebelum nol, positif sesaat sesudahnya.

**Kredit:** R1 §11.5 hlm. 272–277, identitas penjumlahan dan selisih sudut; R4 Ch4 problem 14 hlm. 72, transformasi argumentasi dan skala keluaran. Pemilihan konvensi fase dijelaskan secara eksplisit di sini.

## 4. Menggambar satu siklus dengan lima titik

Ambil fungsi yang sudah dibakukan:

```math
y(t)=D+A\sin(B(t-h)),\qquad A>0,\ B>0.
```

Periode $T=2\pi/B$. Lima argumen sederhana pada satu putaran adalah $0,\pi/2,\pi,3\pi/2,2\pi$. Nilai-nilai ini terjadi saat

```math
t=h,\ h+T/4,\ h+T/2,\ h+3T/4,\ h+T.
```

Tabelnya:

| Masukan | Argumen | Nilai keluaran |
| --- | --- | --- |
| $h$ | 0 | $D$ |
| $h+T/4$ | $\pi/2$ | $D+A$ |
| $h+T/2$ | $\pi$ | $D$ |
| $h+3T/4$ | $3\pi/2$ | $D-A$ |
| $h+T$ | $2\pi$ | $D$ |

Di antara titik-titik itu, bentuk sinus ditentukan oleh fungsi lingkaran satuan. Kita tidak menggantikannya dengan ruas garis lurus. Tabel memandu gambar tetapi tidak mendefinisikan interpolasi linear.

Contoh: $y(t)=6+4\sin(\pi(t-2)/3)$. Periode $T=6$, amplitudo 4, garis tengah 6. Titik utama:

- $(2,6)$;
- $(7/2,10)$;
- $(5,6)$;
- $(13/2,2)$;
- $(8,6)$.

Untuk model kosinus baku $D+A\cos(B(t-h))$, pola nilainya ialah $D+A,D,D-A,D,D+A$ pada waktu yang sama.

### Tangen: periode lebih pendek, tetapi tidak mempunyai amplitudo seperti sinus

Tangen memenuhi $\tan\theta=\sin\theta/\cos\theta$. Dari rumus penjumlahan, sinus dan kosinus sama-sama berubah tanda setelah penambahan $\pi$, maka

```math
\tan(\theta+\pi)=\tan\theta
```

pada domain yang sesuai.

Untuk $A,B\ne0$, fungsi $g(t)=D+A\tan(Bt+C)$ mempunyai domain yang mengecualikan

```math
Bt+C=\pi/2+k\pi,\qquad k\in\mathbb Z.
```

Periode positif terkecilnya $\pi/|B|$. Kita bisa membuktikan minimalitas dari domain: himpunan titik terlarang tersusun dengan jarak $\pi/|B|$; periode harus memetakan himpunan itu ke dirinya sendiri, sehingga harus kelipatan positif dari jarak tersebut.

Tidak ada rentang maksimum/minimum berhingga untuk tangen nonkonstan. Maka $|A|$ ialah faktor skala vertikal, bukan amplitudo terukur dari setengah rentang.

Untuk $A=0$, rumus $D+0\tan(Bt+C)$ hanya dapat dihitung ketika tangen di dalamnya terdefinisi, kecuali kita secara eksplisit mendefinisikan fungsi baru konstan pada seluruh real. Jangan memperluas domain dengan menghapus operasi tak sah. Jika $B=0$ dan $\cos C=0$, tidak ada masukan yang memenuhi syarat definisi tangen.

**Kredit:** R1 §11.4 hlm. 266–271, definisi, nilai dan grafik tangen; R4 Bab 4 hlm. 63–65, grafik sinus dan keterbatasan gambar; R4 problem 14 hlm. 72, skala dan geseran.

## 5. Menyusun model dari data maksimum dan minimum

Misalkan tinggi sebuah titik pada roda berputar mengikuti model sinusoidal. Kita mengamati tinggi maksimum 14 m, tinggi minimum 2 m, dan dua maksimum berturut-turut terjadi pada waktu $t=3$ sekon dan $t=11$ sekon.

**Langkah 1: garis tengah dan amplitudo.**

```math
D=\frac{14+2}2=8,\qquad A=\frac{14-2}2=6.
```

**Langkah 2: periode.** Karena kedua maksimum berturut-turut, selisih waktunya satu periode: $T=11-3=8$ sekon.

**Langkah 3: frekuensi sudut.** Pilih $B>0$:

```math
B=\frac{2\pi}{T}=\pi/4.
```

**Langkah 4: fase.** Karena model kosinus mencapai maksimum ketika argumennya nol, dan waktu maksimum pertama adalah 3, pilih $h=3$.

```math
y(t)=8+6\cos\left(\frac\pi4(t-3)\right).
```

Verifikasi: $y(3)=14$, $y(11)=14$, $y(7)=2$. Nilai minimum berada setengah periode setelah maksimum.

Kita dapat menulis model sinus ekuivalen dengan memindahkan fase $\pi/2$. Namun model tidak menjadi lebih tepat hanya karena kita menulisnya dengan fungsi berbeda.

### Jika yang diketahui arah saat melintasi garis tengah

Misalkan data memberi garis tengah 5, amplitudo 2, periode 6 detik, serta melintasi garis tengah dari bawah ke atas pada $t=1$.

Bentuk sinus baku sesuai:

```math
y(t)=5+2\sin\left(\frac\pi3(t-1)\right).
```

Tepat pada $t=1$, argumen nol. Untuk waktu cukup sedikit sebelum 1, sinus negatif; untuk waktu cukup sedikit setelah 1, sinus positif. Jadi arah lintasnya sesuai tanpa membutuhkan definisi turunan.

Jika hanya mengetahui $y(1)=5$, arah lintas belum diketahui. Model $5-2\sin(\pi(t-1)/3)$ juga memenuhi data tersebut, tetapi melintasi dari atas ke bawah. Satu titik garis tengah tidak menentukan fase unik.

### Jika puncak tidak diketahui berurutan

Dua maksimum pada $t=a$ dan $t=b$, $a<b$, belum tentu berjarak tepat satu periode. Dalam sinus nonkonstan, semua maksimum terpisah oleh kelipatan bulat periode:

```math
b-a=mT,\qquad m=1,2,\ldots.
```

Jika tidak ada informasi “berturut-turut”, kandidat periode adalah $(b-a)/m$ untuk setiap bilangan bulat positif $m$ yang tidak dikesampingkan oleh pengamatan lain.

Demikian pula, maksimum dan minimum yang berturut-turut terpisah setengah periode. Jika tidak berturut-turut, jaraknya dapat berupa $(m+1/2)T$ untuk $m\ge0$ bulat.

Pembacaan parameter dari data bukan sekadar substitusi angka: kita perlu memastikan makna pengamatan.

## 6. Dari rotasi ke model periodik

Mengapa model sinus sering muncul pada rotasi? Ambil titik pada lingkaran berjari-jari $R>0$ yang bergerak dengan sudut $\theta(t)=\omega t+\theta_0$. Jika pusatnya $(u,v)$, koordinat titik ialah

```math
x(t)=u+R\cos(\omega t+\theta_0),
\qquad
y(t)=v+R\sin(\omega t+\theta_0).
```

Kedua koordinat memiliki amplitudo $R$ dan periode $2\pi/|\omega|$ jika $\omega\ne0$. Tinggi pusat $v$ menjadi garis tengah koordinat vertikal.

Model ini berasal dari definisi sinus dan kosinus pada lingkaran satuan. Asumsi tambahan ialah sudut bertambah secara linear terhadap waktu (kecepatan sudut konstan).

Contoh roda berjari-jari 3 m, pusat pada tinggi 4 m, satu putaran setiap 10 sekon, dan titik mulai di posisi paling bawah. Tingginya dapat ditulis

```math
H(t)=4-3\cos(\pi t/5).
```

Saat $t=0$, tinggi 1 m; saat $t=5$, tinggi 7 m; saat $t=10$, kembali 1 m.

Jika roda berakselerasi, periode menjadi tidak tetap karena sudut bukan lagi $\omega t+\theta_0$. Kita masih bisa menyatakan tinggi sebagai $4-3\cos\theta(t)$, tetapi tidak boleh memakai periode $2\pi/|\omega|$ dengan satu $\omega$ konstan tanpa asumsi.

### Menggabungkan dua koordinat rotasi

Dari rumus penjumlahan sudut, proyeksi titik yang berputar ke arah tetap dapat ditulis sebagai kombinasi sinus dan kosinus.

Misalkan besaran

```math
F(t)=u\cos(Bt)+v\sin(Bt).
```

Jika $u,v$ tidak sekaligus nol, definisikan $R=\sqrt{u^2+v^2}>0$. Ada sudut $\phi$ dengan $\cos\phi=u/R$ dan $\sin\phi=v/R$ karena pasangan tersebut terletak pada lingkaran satuan.

Maka

```math
R\cos(Bt-\phi)=R\cos(Bt)\cos\phi
+R\sin(Bt)\sin\phi.
```

Substitusikan komponen sudut. Hasilnya $u\cos(Bt)+v\sin(Bt)$, tepat bentuk awal. Jadi jumlah sinus dan kosinus dengan frekuensi yang sama dapat menjadi satu kosinus bergeser fase.

Contoh $3\cos t+4\sin t$ mempunyai amplitudo 5. Pilih $\phi$ dengan $\cos\phi=3/5$ dan $\sin\phi=4/5$. Bentuk ekuivalennya $5\cos(t-\phi)$.

Jika $u=v=0$, fungsi konstan nol dan fase tidak dapat ditentukan secara unik. Jika $B=0$, fungsi juga konstan, jadi amplitudo $R$ tidak mesti menjadi setengah rentang yang nyata.

**Kredit:** R1 §11.6 hlm. 277–280, koordinat polar, penjumlahan sudut dan rotasi; §11.5 hlm. 272–277, identitas trigonometri; R7 VI §1 hlm. 273–289, peran fungsi dalam deskripsi hubungan.

## 7. Pengamatan berkala, ambiguitas, dan keterbatasan model

Model sinusoidal yang cocok dengan beberapa pengamatan tidak berarti telah ditemukan hukum fisik yang unik.

Amplitudo terukur dari data hanya benar-benar mengukur amplitudo model jika kita telah mengamati maksimum dan minimum yang sebenarnya. Nilai tertinggi dari sampel terbatas mungkin lebih rendah daripada maksimum fungsi; nilai terendahnya mungkin lebih tinggi daripada minimum fungsi.

Sebagai contoh, jika sebuah sensor hanya mengukur $\sin t$ pada $t=k\pi$, semua sampel adalah nol. Dari data itu kita tidak bisa menyimpulkan bahwa amplitudo fisik atau matematisnya nol.

### Aliasing pada pengambilan sampel berjarak tetap

Aliasing ialah keadaan ketika sinyal yang berbeda menghasilkan nilai yang sama pada waktu pengambilan sampel tertentu. Misalkan sampel diambil pada

```math
t_k=t_0+k\Delta t,\qquad k\in\mathbb Z,\quad\Delta t>0.
```

Ambil model $y(t)=D+A\sin(B(t-t_0)+C)$. Ganti $B$ dengan

```math
B'=B+\frac{2m\pi}{\Delta t},\qquad m\in\mathbb Z.
```

Pada titik sampel, perubahan argumen adalah

```math
(B'-B)(t_k-t_0)=2m\pi k.
```

Karena ini kelipatan $2\pi$, kedua model menghasilkan semua sampel yang persis sama, sekalipun frekuensinya dapat berbeda.

Contoh pengamatan setiap satu sekon pada $t_k=k$. Fungsi $\sin(\pi t/2)$ dan $\sin(5\pi t/2)$ memberi sampel identik karena selisih fase $2\pi k$. Periode dasarnya masing-masing 4 dan $4/5$ sekon. Satu pola sampel cocok dengan dua periode yang sangat berbeda.

Ini pembuktian suatu mekanisme aliasing, bukan pembuktian teorema rekonstruksi sinyal atau aturan Nyquist yang lengkap. Untuk mengidentifikasi frekuensi secara unik, diperlukan asumsi tambahan mengenai rentang frekuensi, pola sampling, model dan data.

### Data berhingga dan fungsi yang tidak unik

Misalkan pengukuran berhingga diberikan pada waktu berbeda $t_1,\ldots,t_m$. Jika suatu fungsi $F$ cocok dengan semua data, maka fungsi

```math
G(t)=F(t)+c\prod_{j=1}^m(t-t_j)
```

dengan $c\ne0$ juga cocok pada setiap titik sampel. Penambahan itu nol ketika $t=t_j$, tetapi pada masukan lain umumnya tak nol.

Fungsi baru tidak harus tetap periodik. Contoh ini menunjukkan bahwa jika kelas model tidak dibatasi, kelompok data berhingga tidak menentukan satu fungsi yang unik. Jika kelas model dibatasi menjadi sinus dengan frekuensi yang diketahui, syarat identifikasi bisa berbeda.

### Model praktis dan batas interpretasi

Sebelum membuat model, tanyakan:

- Apakah besaran yang dimodelkan berulang tepat, atau hanya mendekati?
- Apakah periode tetap selama pengamatan?
- Apakah garis tengah dan amplitudo tetap?
- Apakah kita sudah mengamati ekstrem yang sebenarnya?
- Apakah waktu pengamatan cukup rapat untuk membedakan kandidat frekuensi?

Contoh perubahan tinggi muka air dapat dipengaruhi beberapa proses, bukan satu sinus sempurna. Menyesuaikan satu periode menjadi model sederhana berguna dalam kondisi tertentu, tetapi tidak membuktikan ketepatannya pada seluruh waktu.

**Kredit:** R7 VI §1 hlm. 273–289, peran model fungsi dan batas interpretasi; R4 Bab 4 hlm. 60–65, gambar tidak dapat menjamin bentuk fungsi yang sesungguhnya. Analisis aliasing dan contoh interpolasi berhingga adalah perluasan orisinal dari definisi periodisitas.

## 8. Komposisi sinus dan perubahan bentuk osilasi

Pertimbangkan dua ekspresi yang terlihat mirip:

```math
f(x)=\sin^2x=(\sin x)^2,\qquad
g(x)=\sin(x^2).
```

Pada $f$, kita menghitung sinus terlebih dahulu, lalu menguadratkan hasilnya. Pada $g$, kita menguadratkan masukan, lalu mengambil sinus. Ini dua urutan operasi yang berbeda.

Untuk $f$, nilainya berada dalam $[0,1]$. Dari identitas sudut ganda,

```math
\sin^2x=\frac{1-\cos2x}{2}.
```

Jadi garis tengah $1/2$, amplitudo $1/2$, periode dasar $\pi$. Informasi tersebut diperoleh dengan mengubah fungsi ke bentuk kosinus yang telah dianalisis.

Untuk $g$, nilainya berada dalam $[-1,1]$, dan $g(-x)=g(x)$. Pada $x\ge0$, titik nolnya adalah $x=\sqrt{k\pi}$ untuk $k\ge0$ bulat. Jarak antartitik nol berturut-turut

```math
\sqrt{(k+1)\pi}-\sqrt{k\pi}
=\frac{\pi}{\sqrt{(k+1)\pi}+\sqrt{k\pi}}.
```

Jarak ini mengecil saat $k$ bertambah. Jadi jarak tetap antartitik nol dari sinus biasa tidak dipertahankan oleh komposisi kuadrat.

Bahkan $g$ tidak mempunyai periode positif. Andaikan $T>0$ adalah periode. Untuk setiap $k$, titik $\sqrt{k\pi}+T$ harus merupakan nol positif, sehingga

```math
(\sqrt{k\pi}+T)^2/\pi
=k+\frac{2T\sqrt{k}}{\sqrt\pi}+\frac{T^2}{\pi}
```

merupakan bilangan bulat. Selisih dua nilai berurutan harus bulat, tetapi selisihnya

```math
1+\frac{2T}{\sqrt\pi(\sqrt{k+1}+\sqrt k)}.
```

Untuk $k$ cukup besar, ini lebih besar dari 1 dan lebih kecil dari 2, tidak mungkin merupakan bilangan bulat. Kontradiksi.

Osilasi tidak selalu sama dengan periodisitas: grafik dapat berulang bentuk secara kasar, dengan jarak antarpuncak yang berubah.

### Nilai mutlak dan penjepitan

Fungsi $|\sin x|$ memiliki periode dasar $\pi$, karena tanda sinus berubah setiap $\pi$ tetapi nilai mutlaknya sama. Nolnya tepat $k\pi$, sehingga tidak mungkin memiliki periode positif yang lebih kecil; periode harus membawa nol ke nol.

Bandingkan $|\sin x|$ dan $\sin^2x$. Keduanya berada di antara 0 dan 1, dan keduanya bernilai nol tepat pada kelipatan $\pi$.

Namun bila $0<|\sin x|<1$, kita mempunyai $\sin^2x<|\sin x|$. Misalnya pada $x=\pi/6$, nilainya masing-masing $1/2$ dan $1/4$. Bentuk kurva berbeda; pembahasan sudut tajam dan garis singgung akan lebih tepat setelah turunan.

Fungsi $\max(\sin x,0)$ mempertahankan bagian sinus yang tidak negatif dan mengganti bagian negatif dengan nol. Ia memiliki periode $2\pi$, dan periode positif terkecilnya $2\pi$ karena puncak tinggi 1 hanya muncul pada $x=\pi/2+2k\pi$.

Fungsi $\sin|x|$ berbeda: untuk $x<0$, nilainya sama dengan $-\sin x$, sedangkan untuk $x\ge0$, nilainya sama dengan $\sin x$. Ia genap, tetapi tidak sama dengan $|\sin x|$; pilih $x=3\pi/2$ untuk melihat perbedaannya. Menggunakan argumentasi nilai mutlak tidak otomatis mempertahankan periode global.

### Jumlah dan hasil kali dengan periode bersama

Jika dua fungsi dari domain seluruh real mempunyai suatu periode bersama $T>0$, jumlah dan hasil kalinya juga mempunyai periode $T$. Ini karena masing-masing nilai tidak berubah ketika masukan ditambah $T$.

Contoh $\sin(2x)$ dan $\cos(3x)$ sama-sama berperiode $2\pi$; jumlahnya dan hasil kalinya juga. Namun periode terkecil fungsi gabungan dapat lebih kecil daripada periode bersama tersebut.

Contoh $\sin x\cos x=\sin 2x/2$ memiliki periode dasar $\pi$, lebih pendek daripada periode dasar masing-masing faktor yang $2\pi$.

Jika periode dasar dua fungsi memiliki rasio rasional $m/n$ dengan bilangan bulat positif $m,n$, ada periode bersama. Jika rasio irasional, tidak ada kelipatan bulat positif dari kedua periode dasar yang sama. Dari informasi itu saja kita belum menyatakan bahwa setiap kombinasi nontrivial keduanya pasti tidak periodik; klaim tersebut memerlukan argumen mengenai bentuk kombinasi.

**Kredit:** R4 Bab 4, problems 13–14 hlm. 71–72, perbandingan nilai mutlak/pangkat sinus dan komposisi; R1 §11.5 hlm. 274–277, identitas sudut ganda dan perkalian fungsi trigonometri. Bukti nonperiodisitas $\sin(x^2)$ diuraikan orisinal.

## 9. Osilasi rapat dan selubung grafik

Sekarang pertimbangkan

```math
F(x)=\sin(1/x),\qquad x\ne0.
```

Di dekat nol, argumen $1/x$ menjadi besar magnitudonya. Fungsi dapat menyelesaikan semakin banyak putaran sudut pada interval masukan yang semakin kecil.

Untuk $k\ge1$, definisikan

```math
a_k=\frac1{2k\pi+\pi/2},\quad
b_k=\frac1{2k\pi+3\pi/2},\quad
c_k=\frac1{k\pi}.
```

Ketiga barisan masukan dapat dibuat lebih kecil daripada sebarang bilangan positif dengan memilih $k$ besar. Tetapi

```math
F(a_k)=1,\qquad F(b_k)=-1,\qquad F(c_k)=0.
```

Jadi dalam setiap lingkungan sisi kanan nol, kita menjumpai nilai 1, -1 dan 0. Tidak ada pilihan satu nilai tambahan di nol yang membuat osilasi tersebut mereda. Pembahasan limit dan diskontinuitas formal akan menyusul; argumen barisan di atas memberi bukti fenomena nilainya.

Fungsi $F$ bukan periodik pada domain real maksimal: domain $\mathbb R\setminus\{0\}$ tidak dipertahankan oleh translasi positif mana pun. Sebagai contoh, jika $T>0$, masukan $-T$ berada dalam domain, tetapi $-T+T=0$ tidak.

### Selubung dengan pengali

Ambil fungsi

```math
G(x)=D(x)+M(x)\sin(\phi(x)).
```

Pada domain bersama di mana setiap komponen terdefinisi, sifat nilai mutlak memberi

```math
D(x)-|M(x)|\le G(x)\le D(x)+|M(x)|.
```

Dua fungsi batas tersebut dinamakan selubung (*envelope*). Jika $M(x)$ berubah tanda, nilai mutlak wajib digunakan. Menulis $D-M\le G\le D+M$ ketika $M<0$ akan membalik peran batas.

Selubung dapat membatasi grafik tanpa harus operator sinus mencapai $\pm1$ pada setiap $x$. Kita tidak mengklaim bahwa batas selalu tercapai atau benar-benar merupakan batas terkecil yang mungkin.

Pada contoh $G(x)=x\sin(1/x)$ dan $H(x)=x^2\sin(1/x)$ untuk $x\ne0$,

```math
|G(x)|\le|x|,\qquad |H(x)|\le x^2.
```

Jika $0<|x|<1/10$, maka magnitudo $G(x)<0.1$ dan magnitudo $H(x)<0.01$. Ini menunjukkan osilasi kedua mereda lebih rapat. Namun kedua fungsi masih berganti tanda tak terhingga banyak kali dekat nol.

Kita dapat menambahkan nilai 0 pada masing-masing fungsi di $x=0$ untuk membentuk fungsi yang grafiknya tidak melompat tinggi di sana. Pembuktian kontinuitas formal kelak memakai batas tersebut. Perilaku pada magnitudo $x$ besar bukan bagian yang otomatis disimpulkan dari batas lokal.

### Redaman eksponensial

Sekarang masukan adalah waktu $t\ge0$. Model osilasi teredam:

```math
y(t)=D+A e^{-kt}\cos(Bt+C),\qquad k>0.
```

Sifat kosinus memberi

```math
|y(t)-D|\le |A|e^{-kt}.
```

Selubung menyempit ketika $t$ bertambah. Jika $A\ne0$ dan ingin simpangan kurang dari $\varepsilon$ dengan $0<\varepsilon<|A|$, cukup menuntut

```math
|A|e^{-kt}<\varepsilon.
```

Bagi dengan $|A|$, ambil logaritma natural pada bilangan positif, lalu perhatikan bahwa mengalikan ketaksamaan dengan -1 membalik tanda. Hasilnya

```math
t>\frac1k\ln\frac{|A|}{\varepsilon}.
```

Contoh $y(t)=2+5e^{-t/3}\cos(4t)$. Untuk simpangan kurang dari $0.1$, cukup $t>3\ln50$.

Kecepatan redaman ditentukan oleh $k$, sedangkan $B$ mengontrol perubahan fase kosinus. Periode kosinus yang berada di dalam model adalah $2\pi/|B|$ bila $B\ne0$. Tetapi model teredam secara keseluruhan tidak mengulang nilai pada setiap siklus, karena pengalinya mengecil.

Model redaman ini bukan bukti bahwa semua sistem mekanis atau elektronik mereda secara eksponensial. Kita baru menunjukkan konsekuensi matematika apabila fungsi tersebut dipakai sebagai model.

**Kredit:** R4 Bab 4 hlm. 61–65, osilasi $\sin(1/x)$ beserta selubung $x\sin(1/x)$ dan $x^2\sin(1/x)$; R7 VI §1 hlm. 273–289, grafik dan ketidakteraturan. Model redaman memanfaatkan sifat eksponensial serta logaritma yang dibahas sebelumnya.

## 10. Catatan istilah dan cara mengetahui hasil

- **Amplitudo** berasal dari akar Latin *amplus*, yang mengacu pada besar atau luas. Pada sinus nonkonstan, amplitudo ialah setengah rentang.
- **Periode** berkaitan dengan Yunani *periodos*, perjalanan mengelilingi sesuatu. Periode adalah perpindahan masukan yang mengulang fungsi.
- **Frekuensi** berkaitan dengan Latin *frequens*, berulang atau banyak. Di sini ia banyak siklus per satuan waktu atau masukan.
- **Fase** berasal dari kata Yunani yang berkaitan dengan penampilan. Dalam model sinus, ia menunjukkan posisi sudut suatu siklus.
- **Osilasi** berasal dari akar Latin yang berarti berayun, yakni variasi nilai naik-turun.
- **Aliasing** berasal dari *alias*, nama lain. Sinyal berbeda dapat menyamar sebagai sinyal yang sama pada titik sampel.
- **Redaman** (*damping*) mengacu pada pengurangan intensitas osilasi; kita memakai batas simpangan yang mengecil.
- **Selubung** (*envelope*) berkaitan dengan sesuatu yang membungkus. Fungsinya memberi batas atas dan bawah, tidak harus selalu tercapai.

Sumber leksikal: [amplitude](https://www.merriam-webster.com/dictionary/amplitude), [period](https://www.merriam-webster.com/dictionary/period), [frequency](https://www.merriam-webster.com/dictionary/frequency), [phase](https://www.merriam-webster.com/dictionary/phase), [oscillate](https://www.merriam-webster.com/dictionary/oscillate), [alias](https://www.merriam-webster.com/dictionary/alias), [damp](https://www.merriam-webster.com/dictionary/damp), [envelope](https://www.merriam-webster.com/dictionary/envelope). Sebutan Hz menggunakan nama Heinrich Hertz sebagai satuan frekuensi; [NIST SP 330 §2](https://www.nist.gov/pml/special-publication-330/sp-330-section-2) membedakan hertz untuk frekuensi dan radian per sekon untuk frekuensi sudut.

Cara mengetahui hasil:

- Definisi periode mengharuskan fungsi dan domain berulang. Bukti minimalitas menguji semua periode positif yang mungkin.
- Parameter model diperoleh dari data hanya setelah asumsi model dan status pengamatan ekstrem diperjelas.
- Identitas fase menunjukkan bentuk tulisan berbeda dapat mewakili fungsi yang sama.
- Aliasing dibuktikan dengan substitusi titik sampel; ia menegaskan keterbatasan data, bukan meniadakan kemungkinan estimasi dengan informasi tambahan.
- Selubung berasal dari ketaksamaan nilai mutlak, bukan tebakan gambar.
- Sebuah pola yang berosilasi rapat tidak otomatis periodik atau memiliki limit; klaim formal akan memerlukan definisi yang sesuai.

## 11. Latihan bertingkat

**Tingkat A — parameter, periode dan fase.**

1. Tentukan garis tengah, amplitudo, maksimum dan minimum $y=7-4\sin t$.

2. Tentukan amplitudo dan rentang $y=-3+5\cos(2t+1)$.

3. Tentukan $D,|A|$ jika maksimum 18 dan minimum 4.

4. Tentukan rentang nyata $y=6+3\sin(0t+\pi/6)$.

5. Cari periode terkecil dan frekuensi $y=2\sin(4\pi t)$, $t$ dalam sekon.

6. Cari periode terkecil $y=4\cos(-3t+2)$.

7. Sebutkan mengapa $\pi/3$ bukan periode fungsi $y=4\cos(-3t+2)$.

8. Jika $y=4+0\sin(5t)$, berapa periode positif terkecilnya?

9. Jika sudut $60^\circ t$ diukur dalam derajat, berapa periode $\sin(60^\circ t)$?

10. Tentukan geseran horizontal pada $y=5+2\sin(3t+\pi)$.

11. Tentukan fase awal dan geseran horizontal $y=4\cos(2t-\pi/3)$.

12. Tuliskan $-3\sin(2t-\pi/4)$ dengan koefisien amplitudo positif.

13. Ubah $2\sin(-t+\pi/6)$ menjadi bentuk dengan $A,B>0$.

14. Ubah $4\cos(3t+\pi/2)$ menjadi fungsi sinus dengan $A>0$.

15. Cari lima titik dasar satu siklus $y=2+3\sin(\pi(t-1))$, mulai $t=1$.

16. Cari lima titik dasar $y=6+2\cos(\pi(t+1)/2)$, mulai $t=-1$.

17. Tentukan periode dan titik terlarang $g(t)=2+3\tan(2t-\pi/4)$.

18. Apakah $g(t)=0\tan(2t)$ identik dengan fungsi nol pada seluruh real?

**Tingkat B — model dan pemulihan parameter.**

19. Sebuah model sinus mempunyai maksimum 20, minimum 8, dan maksimum berturut-turut pada $t=2,8$. Bentuk model kosinus baku.

20. Untuk latihan 19, hitung tinggi pada $t=5$ dan $t=3.5$.

21. Buat model sinus dengan garis tengah 2, amplitudo 5, periode 12, dan lintasan naik melalui garis tengah pada $t=4$.

22. Maksimum muncul pada $t=1$ dan $t=9$, tanpa informasi apakah berurutan. Daftar tiga periode yang mungkin.

23. Maksimum dan minimum berturut-turut terpisah 3 sekon. Berapa periode?

24. Titik roda berjari-jari 2 m, pusat pada tinggi 3 m, berputar satu kali tiap 8 sekon, mula-mula di puncak. Bentuk fungsi tinggi.

25. Dalam latihan 24, tentukan tinggi pada $t=2$ dan $t=12$.

26. Nyatakan $5\cos t+12\sin t$ sebagai satu kosinus bergeser.

27. Tuliskan kesimpulan jika $u\cos(Bt)+v\sin(Bt)$ memiliki $u=v=0$.

**Tingkat C — keterbatasan sampel dan komposisi.**

28. Sampel setiap dua sekon pada $t_k=2k$. Apakah $\sin(\pi t/4)$ dan $\sin(5\pi t/4)$ memberi sampel sama?

29. Pada latihan 28, apakah kedua model sama untuk semua real? Beri satu masukan pembeda.

30. Jika fungsi $F$ cocok dengan data pada $t=0,2,4$, bentuk fungsi lain yang pasti cocok tetapi tidak identik.

31. Mengapa sampel suatu sinus pada semua kelipatan setengah periode tidak cukup mengukur amplitudo?

32. Cari periode dasar serta rentang $\sin^2(3t)$.

33. Cari periode dasar $|\sin(2t)|$.

34. Bandingkan $|\sin t|$ dan $\sin^2t$ pada $t=\pi/4$.

35. Beri satu contoh yang menunjukkan $\sin|t|$ tidak sama dengan $|\sin t|$.

36. Tentukan periode dasar $\sin(3t)\cos(3t)$.

37. Carikan periode bersama $\sin(3t)$ dan $\cos(4t)$, lalu jelaskan konsekuensi untuk jumlahnya.

38. Tentukan tiga nol nonnegatif pertama $\sin(2t^2)$.

**Tingkat D — osilasi serta selubung.**

39. Untuk $\sin(3/x)$, beri masukan positif yang menghasilkan nilai 1 dan -1 sedekat yang diinginkan ke nol.

40. Mengapa $\sin(3/x)$ tidak periodik pada domain real maksimal?

41. Tentukan selubung $F(x)=2-3x\sin(1/x)$ pada $x\ne0$.

42. Berikan jarak dari 0 yang cukup agar $|x^2\cos(2/x)|<1/400$.

43. Untuk $y=4+6e^{-t/2}\sin(3t)$, beri waktu cukup agar simpangan terhadap 4 kurang dari $0.2$.

44. Apakah periode $2\pi/3$ pada faktor sinus latihan 43 merupakan periode model seluruhnya?

45. Berikan selubung $M(t)\cos(2t)+D(t)$ untuk $M(t)=-2t+1$ dan $D(t)=t^2$.

## 12. Pembahasan latihan

1. $D=7,|A|=4$. Maksimum 11, minimum 3.

2. Amplitudo 5. Rentang $[-8,2]$ karena garis tengah -3.

3. $D=(18+4)/2=11$, amplitudo $(18-4)/2=7$.

4. Karena argumen tetap $\pi/6$, fungsi konstan $6+3/2=15/2$. Rentangnya singleton $\{15/2\}$ dan amplitudo terukur nol, bukan 3.

5. Periode $T=2\pi/(4\pi)=1/2$ sekon. Frekuensi $2$ Hz.

6. $T=2\pi/|-3|=2\pi/3$.

7. Penambahan $\pi/3$ mengurangi argumen sebesar $\pi$; kosinus berubah tanda. Ambil masukan $t=2/3$ yang membuat argumen 0, lalu nilai berubah dari 4 ke -4.

8. Tidak ada. Fungsi konstan 4, setiap perpindahan positif adalah periode, sehingga tidak ada yang terkecil.

9. Satu siklus $360^\circ$, sehingga $T=360/60=6$. Bentuk radian $\sin(\pi t/3)$.

10. Tuliskan $3(t+\pi/3)$; jadi $h=-\pi/3$, geser kiri sejauh $\pi/3$ satuan masukan.

11. Fase awal $-\pi/3$ rad. Geseran $h=\pi/6$ ke kanan.

12. Tambahkan fase $\pi$: $3\sin(2t+3\pi/4)$.

13. Dari ganjil sinus, $-2\sin(t-\pi/6)=2\sin(t+5\pi/6)$.

14. $\cos\theta=\sin(\theta+\pi/2)$, sehingga $4\sin(3t+\pi)$.

15. $T=2$. Masukan $1,3/2,2,5/2,3$; tinggi berturut $2,5,2,-1,2$.

16. $T=4$. Masukan $-1,0,1,2,3$; tinggi $8,6,4,6,8$.

17. $T=\pi/2$. Syarat larangan $2t-\pi/4=\pi/2+k\pi$ memberi $t=3\pi/8+k\pi/2$.

18. Tidak sebagai ekspresi awal. Tangen tidak terdefinisi pada $t=\pi/4+k\pi/2$. Pada domain sisanya nilai nol. Perluasan ke seluruh real mendefinisikan fungsi lain.

19. $D=14,A=6,T=6,B=\pi/3,h=2$. Model $14+6\cos(\pi(t-2)/3)$.

20. Pada 5 argumen $\pi$, nilai 8. Pada 3.5 argumen $\pi/2$, nilai 14.

21. $2+5\sin(\pi(t-4)/6)$. Argumen 0 pada 4; sebelum dan sesudahnya tanda sinus berubah dari negatif ke positif.

22. $T=8/m$ untuk bilangan bulat positif $m$. Tiga kandidat $8,4,8/3$; pengamatan tambahan diperlukan untuk memilih.

23. Jarak setengah siklus adalah 3, maka $T=6$.

24. $H(t)=3+2\cos(\pi t/4)$. Tinggi awal 5 m, minimum 1 m pada $t=4$.

25. Pada 2 argumen $\pi/2$ sehingga tinggi 3. Pada 12 argumen $3\pi$, tinggi 1.

26. Amplitudo $R=\sqrt{25+144}=13$. Ambil $\phi$ dengan $\cos\phi=5/13,\sin\phi=12/13$. Bentuk $13\cos(t-\phi)$.

27. Fungsi nol, amplitudo terukur nol, setiap $T>0$ adalah periode pada domain real. Fase tidak dapat dipulihkan secara unik.

28. Ya. Selisih argumen $\pi t=2\pi k$ pada titik sampel. Walaupun demikian periode dasar masing-masing 8 dan $8/5$ sekon.

29. Pada $t=1$, model pertama $\sin(\pi/4)=\sqrt2/2$, model kedua $\sin(5\pi/4)=-\sqrt2/2$. Berbeda.

30. Misalnya $G(t)=F(t)+t(t-2)(t-4)$. Tambahan nol di tiga waktu, tetapi pada 1 bernilai 3.

31. Jika sampel dimulai pada titik nol, semua argumen berupa kelipatan $\pi$ dan nilai sinus nol, apa pun koefisien amplitudonya.

32. Identitas $(1-\cos6t)/2$ menunjukkan periode $\pi/3$ dan rentang $[0,1]$.

33. Nol tepat pada $t=k\pi/2$. Pergeseran $\pi/2$ mengubah tanda sinus tetapi mempertahankan nilai mutlak. Periode terkecil $\pi/2$.

34. Nilai mutlak adalah $\sqrt2/2$, kuadrat adalah $1/2$. Keduanya tidak sama.

35. Pada $t=-3\pi/2$, $\sin|t|=\sin(3\pi/2)=-1$, sedangkan $|\sin t|=1$.

36. Identitas sudut ganda memberi $\sin(6t)/2$, periode dasar $\pi/3$.

37. $T=2\pi$ adalah periode bersama karena argumen masing-masing bertambah $6\pi$ dan $8\pi$. Jumlah juga memiliki periode $2\pi$. Ini tidak sendiri membuktikan minimalitas.

38. Argumen $2t^2=k\pi$. Untuk $k=0,1,2$ diperoleh $0,\sqrt{\pi/2},\sqrt\pi$.

39. Ambil $a_n=3/(2n\pi+\pi/2)$, $b_n=3/(2n\pi+3\pi/2)$ dengan $n$ besar. Argumen masing-masing memberi 1 dan -1.

40. Domain mengecualikan nol. Jika $T>0$, masukan $-T$ sah tetapi masukan $-T+T=0$ tidak, sehingga translasi tidak mempertahankan domain.

41. $2-3|x|\le F(x)\le2+3|x|$. Nilai mutlak perlu karena $x$ dapat bertanda negatif.

42. Karena magnitudo kosinus paling besar 1, cukup $0<|x|<1/20$.

43. $|y-4|\le6e^{-t/2}$. Cukup $6e^{-t/2}<0.2$, yakni $t>2\ln30$.

44. Tidak. Ambil suatu waktu dengan sinus bukan nol, misalnya $t=\pi/6$. Selepas satu periode faktor sinus sama, tetapi faktor $e^{-t/2}$ berkurang, sehingga keluaran berubah.

45. $t^2-|1-2t|\le M(t)\cos(2t)+D(t)\le t^2+|1-2t|$. Tidak perlu menentukan tanda $M$ secara terpisah.

## 13. Evaluasi mandiri

Kerjakan tanpa kunci. Hitung periode terkecil, bukan sekadar satu periode; nyatakan domain, satuan fase, dan asumsi model. Untuk ketaksamaan selubung, tulis langkah pembuktiannya.

1. Analisis $y(t)=8-5\sin(3\pi t+\pi/2)$: amplitudo, rentang, periode dasar, frekuensi jika t sekon, dan garis tengah.

2. Ubah model evaluasi 1 menjadi sinus dengan amplitudo positif dan temukan geseran horizontal dari bentuk itu.

3. Buktikan tidak ada periode positif lebih kecil daripada $2\pi/5$ untuk $f(t)=3\cos(5t-2)$.

4. Model sinus mempunyai minimum -4, maksimum 10, maksimum berturut-turut pada 1 dan 9. Temukan model dan nilai pada t=3,5.

5. Data nilai tengah 0, amplitudo 2, periode 10, dan nilai pada waktu 4 adalah 0. Berikan dua model berbeda yang sesuai, dan informasi tambahan yang diperlukan untuk memilih.

6. Sebuah roda berjari-jari 4, pusat tinggi 6, satu siklus setiap 14 sekon. Titik mulai paling bawah. Bentuk model tinggi serta nilai pada seperempat dan setengah periode.

7. Ambil sampel pada $t=1+3k$. Buktikan $\sin(\pi(t-1)/6)$ dan $\sin(5\pi(t-1)/6)$ memberi data sama, tetapi bukan fungsi identik.

8. Buktikan fungsi $\sin(t^2)$ tidak memiliki periode positif, tanpa memakai turunan atau hanya menggambar.

9. Bandingkan perilaku $\cos(1/t)$ dan $t^2\cos(1/t)$ dekat nol menggunakan dua barisan masukan dan selubung.

10. Untuk $F(t)=10-8e^{-2t}\cos(5t+1)$, sebutkan selubung, periode faktor kosinus, dan waktu cukup agar simpangan kurang dari 0.05.

## 14. Pembahasan evaluasi dan audit sumber

1. Garis tengah 8, amplitudo 5, rentang $[3,13]$. Periode $2\pi/(3\pi)=2/3$ sekon, frekuensi $3/2$ Hz.

2. Tambahkan fase $\pi$ sehingga $8+5\sin(3\pi t+3\pi/2)$. Geseran $h=-(3\pi/2)/(3\pi)=-1/2$ sekon. Menambah kelipatan periode pada geseran memberi model yang sama.

3. Jika $P$ periode, karena $5t-2$ mencakup seluruh real, $\cos(\theta+5P)=\cos\theta$ bagi setiap $\theta$. Pada $\theta=0$ diperoleh $\cos(5P)=1$. Maka $5P=2k\pi$, sehingga $P$ positif terkecil $2\pi/5$.

4. $D=3,A=7,T=8,B=\pi/4$. Model $3+7\cos(\pi(t-1)/4)$. Nilai pada 3 ialah 3; pada 5 ialah -4.

5. Kandidat $2\sin(\pi(t-4)/5)$ dan $-2\sin(\pi(t-4)/5)$. Pengamatan apakah melintasi nol dari bawah ke atas atau sebaliknya membedakan kedua model.

6. $H(t)=6-4\cos(\pi t/7)$. Pada $t=7/2$ tinggi 6, pada $t=7$ tinggi 10.

7. Pada sampel, selisih argumen $(4\pi/6)(3k)=2k\pi$. Jadi nilai sama. Pada $t=3$, nilai pertama $\sin(\pi/3)=\sqrt3/2$, kedua $\sin(5\pi/3)=-\sqrt3/2$. Ini memisahkan kedua model.

8. Andaikan $T>0$ periode. Karena $\sqrt{k\pi}$ nol, $z_k=(\sqrt{k\pi}+T)^2/\pi$ mesti bulat. Selisih $z_{k+1}-z_k=1+2T/[\sqrt\pi(\sqrt{k+1}+\sqrt k)]$ berada antara 1 dan 2 ketika $k$ cukup besar. Kontradiksi dengan selisih dua bilangan bulat.

9. Ambil $t_n=1/(2n\pi)$ dan $s_n=1/((2n+1)\pi)$. Kedua barisan mengarah ke nol; kosinusnya masing-masing 1 dan -1. Pada fungsi kedua, nilai mutlak paling besar $t^2$; jadi untuk $0<|t|<\delta$ simpangan kurang dari $\delta^2$. Osilasi mereda pada tinggi meskipun fase tetap berputar tak terbatas.

10. Selubung $10-8e^{-2t}$ dan $10+8e^{-2t}$. Periode faktor kosinus $2\pi/5$, bukan periode fungsi teredam. Perlu $8e^{-2t}<0.05$, jadi cukup $t>(\ln160)/2$.

### Audit cakupan dan sumber

- **PC07.06:** Bagian 1–4 memuat amplitudo dengan nilai mutlak dan syarat nondegenerasi, rentang dan garis tengah, bukti periode positif terkecil, frekuensi biasa/sudut, konversi derajat/radian, ambiguitas fase, tanda amplitudo/frekuensi sudut, titik acuan satu siklus, serta pembanding tangen dan domain.
- **PC07.07:** Bagian 5–7 memuat pemulihan parameter dari ekstrem berturut-turut atau arah lintasan garis tengah, kasus pengamatan ambigu, rotasi dan proyeksi, kombinasi sinus-kosinus dengan frekuensi sama, asumsi model, aliasing, dan ketidakunikan model dari data berhingga.
- **PC07.08:** Bagian 8–9 memuat komposisi trigonometri, nilai mutlak/kuadrat, periode bersama, contoh osilasi nonperiodik dengan bukti $\sin(x^2)$, osilasi resiprokal, selubung nilai mutlak, serta redaman eksponensial dengan estimasi toleransi.
- **Bukti sumber:** R1 §§11.4–11.6 hlm. 266–280 (PDF Library 282–296) dan R4 Bab 4 hlm. 60–74 (PDF 79–93) dibaca ulang. R7 VI §1 hlm. 273–289 telah diaudit penuh melalui OCR oleh tim pada pemetaan sebelumnya. Materi R1 tentang identitas, tangen, dan rotasi mendasari model; keluarga latihan lain tidak dihitung ulang sebagai unit baru dari Basic Math. Bukti parameter, aliasing, nonperiodisitas, dan selubung teredam disusun orisinal.
- Terdapat 45 latihan dan 10 soal evaluasi, semuanya dengan pembahasan terpisah. Definisi limit dan turunan, rekonstruksi sinyal, serta persamaan diferensial gerak teredam tidak diklaim telah dibuktikan.
