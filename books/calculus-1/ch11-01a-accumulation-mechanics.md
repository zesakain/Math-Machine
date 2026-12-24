# Bab 11.1 A — Dari laju menuju perubahan: gerak, akumulasi, dan kerja

Pada bab sebelumnya, kita membuktikan hubungan turunan dengan integral. Sekarang hubungan tersebut menjadi alat untuk memodelkan perubahan. Angka hasil integral tetap membutuhkan interpretasi: satuan, arah, kondisi awal, dan batas validitas model.

Kita menggunakan gerak satu dimensi. Semua contoh mekanika mengandaikan bahwa lintasan berada pada suatu garis, kecuali disebutkan lain. Perubahan posisi dalam ruang dengan dua atau tiga koordinat akan diperkenalkan pada bagian berikutnya; panjang lintasan umum belum menjadi pokok bahasan.

Prasyarat: Teorema Fundamental Kalkulus, integral berorientasi, integral nilai mutlak, fungsi bagian, teorema nilai rata-rata integral, dan aturan rantai turunan.

## 1. Posisi dari kecepatan dan kondisi awal; perpindahan dan jarak

### Menentukan arah sebelum menghitung

Pilih satu sumbu posisi $x$, misalnya arah kanan dinyatakan positif. Titik asal $x=0$ dapat dipilih sesuka kita. Posisi suatu benda pada waktu $t$ dinyatakan dengan $x(t)$.

Kecepatan (*velocity*, dari Latin *velocitas*, kelajuan) adalah turunan posisi terhadap waktu:

```math
v(t)=x'(t)=\frac{dx}{dt}.
```

Dalam satu dimensi, tanda kecepatan menunjukkan arah. Kelajuan (*speed*) adalah besar kecepatan, yaitu $|v(t)|$. Satuan SI keduanya meter per detik.

Posisi negatif tidak mengharuskan kecepatan negatif. Benda di $x=-7$ meter dapat bergerak ke kanan dengan kecepatan positif.

Notasi titik Newton kadang digunakan untuk turunan terhadap waktu: $\dot x=v$ dan $\ddot x=a$. Huruf titik hanya memiliki makna jika variabel waktu telah ditentukan.

### Menggunakan Teorema Fundamental Kalkulus

Andaikan kecepatan kontinu pada $[t_0,t_1]$ dan posisi awal diketahui: $x(t_0)=x_0$. Definisikan

```math
X(t)=x_0+\int_{t_0}^{t} v(u)\,du.
```

Teorema Fundamental bagian pertama mengatakan $X'(t)=v(t)$ untuk titik interior; pada ujung terdapat turunan satu sisi yang sesuai. Juga $X(t_0)=x_0$.

Jika ada fungsi posisi lain $x$ dengan turunan $v$ dan posisi awal yang sama, maka $(x-X)'=0$. Teorema nilai rata-rata menunjukkan $x-X$ konstan di seluruh interval. Nilainya nol pada $t_0$, sehingga $x=X$.

Kita memperoleh rumus yang unik:

```math
x(t)=x_0+\int_{t_0}^{t}v(u)\,du.
```

Mengapa kondisi awal diperlukan? Turunan tidak menyimpan letak vertikal grafik. Semua posisi yang berbeda dengan konstanta mempunyai kecepatan yang sama.

### Perpindahan

Perpindahan bertanda (*displacement*) dari waktu $a$ ke $b$ adalah

```math
\Delta x=x(b)-x(a)=\int_a^b v(t)\,dt.
```

Ini bukan selalu posisi akhir itu sendiri. Posisi akhir sama dengan posisi awal ditambah perpindahan.

Jika sumbu dibalik, posisi dan kecepatan bertanda berubah. Perpindahan juga berubah tanda. Jarak yang ditempuh tidak berubah.

### Jarak

Untuk $a\lt b$, jarak total merupakan akumulasi kelajuan:

```math
D=\int_a^b |v(t)|\,dt.
```

Jika tanda kecepatan berubah pada finit banyak waktu, integral ini dapat dihitung dengan memisah interval ketika tanda berubah, lalu menjumlahkan magnitudo perpindahan bagian.

Kita mempunyai ketaksamaan

```math
|x(b)-x(a)|\le D.
```

Ini berasal dari ketaksamaan nilai mutlak integral.

Kesamaan berlaku bila $v$ kontinu dan tidak pernah mengambil kedua tanda positif dan negatif pada interval. Untuk melihatnya, tulis kontribusi positif $P=\int_a^b\max(v,0)$ dan kontribusi negatif bermagnitudo $N=\int_a^b\max(-v,0)$. Perpindahan adalah $P-N$, jarak $P+N$. Jika kedua tanda benar-benar muncul, kekontinuan memastikan $P,N\gt 0$, sehingga $|P-N|\lt P+N$.

### Mengapa rumus jarak benar untuk gerak kontinu?

Kita dapat mendefinisikan jarak sepanjang garis sebagai supremum semua jumlah perubahan posisi di antara waktu yang berturutan:

```math
D_*=\sup_P\sum_{i=1}^n
|x(t_i)-x(t_{i-1})|.
```

Setiap suku paling banyak integral $|v|$ pada subintervalnya. Jadi $D_*\le D$.

Untuk arah sebaliknya, gunakan kontinuitas seragam $v$. Untuk sembarang $\varepsilon\gt 0$, pilih mesh partisi cukup kecil sehingga osilasi $v$ pada setiap subinterval kurang dari $\varepsilon/[2(b-a)]$. Jika $\xi_i$ suatu titik dalam subinterval, maka

```math
\left|\int_{t_{i-1}}^{t_i}v(t)\,dt
-v(\xi_i)\Delta_i\right|
\le \frac{\varepsilon\Delta_i}{2(b-a)}.
```

Demikian pula,

```math
\left|\int_{t_{i-1}}^{t_i}|v(t)|\,dt
-|v(\xi_i)|\Delta_i\right|
\le \frac{\varepsilon\Delta_i}{2(b-a)}.
```

Gunakan ketaksamaan $||p|-|q||\le|p-q|$ pada integral bertanda. Penjumlahan memberikan

```math
0\le D-\sum_i |x(t_i)-x(t_{i-1})|
\le\varepsilon.
```

Karena epsilon dapat dipilih sekecil apa pun, supremum itu sama dengan integral kelajuan. Bukti ini tidak membutuhkan asumsi finit banyak titik balik. Ia berlaku untuk kecepatan kontinu, termasuk gerak yang berulang kali berganti arah.

### Contoh: robot penyortir yang bergerak bolak-balik

Robot pada rel mulai di $x(0)=2$ meter. Selama enam detik, kecepatannya $v(t)=4-2t$ meter per detik.

Posisi:

```math
x(t)=2+\int_0^t(4-2u)\,du
=2+4t-t^2.
```

Titik balik diperoleh dari $v(t)=0$, yaitu $t=2$. Kecepatan positif sebelum 2 dan negatif setelahnya.

```math
x(0)=2,\qquad x(2)=6,\qquad x(6)=-10.
```

Perpindahannya $-10-2=-12$ meter. Jaraknya

```math
D=|6-2|+|-10-6|=4+16=20\ \mathrm m.
```

Saat ia berada di sisi kiri titik asal, jarak yang sudah dilalui tetap nonnegatif.

### Gerak sudut

Untuk roda berputar, $\theta(t)$ menyatakan sudut yang telah diukur terhadap arah acuan, tidak harus direduksi modulo $2\pi$.

Kecepatan sudut $\omega=\theta'$ diukur dalam radian per detik. Perubahan sudut bersih adalah $\int_a^b\omega(t)\,dt$. Total sudut yang dilalui adalah $\int_a^b|\omega(t)|\,dt$ jika arah putaran bisa berbalik.

Satu putaran lengkap bersesuaian dengan $2\pi$ radian. Jika jari-jari roda tetap $r$ dan kita mengikuti suatu titik pada keliling, jarak sepanjang lintasan lingkaran adalah $r\int_a^b|\omega(t)|\,dt$.

Contoh, $\theta(0)=\pi/3$ dan $\omega(t)=2-t$ pada $[0,4]$. Integral bertanda nol, sehingga sudut akhir sama dengan sudut awal. Akan tetapi total putaran bersudut $4$ radian. Untuk roda berjari-jari $0.5$ meter, total panjang lintasan titik keliling adalah 2 meter.

Jangan membagi langsung sudut akhir dengan $2\pi$ untuk mendapatkan jumlah putaran yang telah dilakukan jika sudut awal bukan nol ataupun putaran berbalik arah.

## 2. Percepatan, kecepatan dan integral kedua

### Percepatan bertanda

Percepatan (*acceleration*, Latin *accelerare*, mempercepat) adalah turunan kecepatan:

```math
a(t)=v'(t)=x''(t).
```

Satuan SI meter per detik kuadrat. Percepatan positif berarti kecepatan bertanda meningkat, bukan otomatis kelajuan meningkat.

Jika $v\gt 0$ dan $a\lt 0$, benda melambat. Jika $v\lt 0$ dan $a\lt 0$, kelajuannya justru bertambah, sebab benda bergerak semakin cepat ke arah negatif. Lebih umum, ketika $v\ne0$,

```math
\frac{d}{dt}|v(t)|=\operatorname{sgn}(v(t))a(t).
```

Pada titik $v=0$, turunan kelajuan mungkin tidak ada.

### Rekonstruksi dari dua kondisi awal

Jika $a$ kontinu, $v(t_0)=v_0$ dan $x(t_0)=x_0$ diketahui, integrasi pertama memberi

```math
v(t)=v_0+\int_{t_0}^t a(u)\,du.
```

Integrasi kedua memberi

```math
x(t)=x_0+\int_{t_0}^t v(s)\,ds
=x_0+v_0(t-t_0)+
\int_{t_0}^{t}\left(\int_{t_0}^{s}a(u)\,du\right)ds.
```

Dua kondisi awal adalah keharusan. Tanpa $v_0$, gerak dapat berbeda melalui suku linear waktu. Tanpa $x_0$, posisi dapat berbeda melalui konstanta.

### Bentuk dengan satu integral berbobot

Terkadang lebih praktis menulis

```math
x(t)=x_0+v_0(t-t_0)+
\int_{t_0}^t(t-u)a(u)\,du.
```

Buktikan bentuk ini tanpa mengandaikan teorema pertukaran integral ganda. Tulis

```math
A(t)=\int_{t_0}^t a(u)\,du,\qquad
B(t)=\int_{t_0}^t u\,a(u)\,du.
```

Integral berbobot di atas sama dengan $tA(t)-B(t)$. Aturan hasil kali dan Teorema Fundamental memberi turunan

```math
\frac{d}{dt}[tA(t)-B(t)]
=A(t)+t\,a(t)-t\,a(t)=A(t).
```

Nilainya nol pada $t=t_0$. Maka fungsi tersebut sama dengan integral $\int_{t_0}^t A(s)\,ds$ melalui keunikan antiturunan dengan kondisi awal. Rumus terbukti.

Bobot $t-u$ menunjukkan bahwa perubahan kecepatan yang terjadi lebih awal dapat memengaruhi posisi selama lebih lama.

### Percepatan konstan sebagai kasus khusus

Untuk $a(t)=a_0$,

```math
v(t)=v_0+a_0(t-t_0),
```

```math
x(t)=x_0+v_0(t-t_0)+\frac{a_0}{2}(t-t_0)^2.
```

Rumus ini sering digunakan pada fisika dasar. Ia bukan hukum gerak universal; ia hanya konsekuensi asumsi percepatan konstan.

Pada interval $[t_0,t_1]$, kecepatan rata-rata untuk percepatan konstan sama dengan kecepatan di waktu tengah dan juga rata-rata kedua kecepatan ujung:

```math
\frac{1}{t_1-t_0}\int_{t_0}^{t_1}v(t)\,dt
=\frac{v(t_0)+v(t_1)}2
=v\left(\frac{t_0+t_1}{2}\right).
```

Jika percepatan tidak konstan, ketiga nilai tersebut tidak harus sama. Misalnya $v(t)=t^2$ pada $[0,2]$. Rata-rata integral adalah $4/3$, nilai tengah 1, rata-rata nilai ujung 2.

### Percepatan yang berubah terhadap waktu

Sebuah kereta model memiliki $a(t)=2t-3$ meter per detik kuadrat, $v(0)=2$ meter per detik, dan $x(0)=5$ meter. Koefisien 2 dan 3 di formula numerik ini mengandung satuan yang membuat setiap suku merupakan percepatan.

```math
v(t)=2+\int_0^t(2u-3)\,du
=t^2-3t+2=(t-1)(t-2).
```

```math
x(t)=5+\int_0^t(u^2-3u+2)\,du
=5+\frac{t^3}{3}-\frac{3t^2}{2}+2t.
```

Pada $[0,3]$, tanda kecepatan positif pada $(0,1)$, negatif pada $(1,2)$, positif pada $(2,3)$. Posisi di waktu penting:

```math
x(0)=5,\quad x(1)=\frac{35}{6},\quad
x(2)=\frac{17}{3},\quad x(3)=\frac{13}{2}.
```

Perpindahan $3/2$ meter. Jarak total

```math
\frac56+\frac16+\frac56=\frac{11}{6}\ \mathrm m.
```

### Laju bagian dan sambungan yang konsisten

Banyak model sederhana mempunyai beberapa fase. Misalkan benda mulai dari $x(0)=0$ dan $v(0)=1$, dengan percepatan

```math
a(t)=
\begin{cases}
2,&0\le t\lt 2,\\
-1,&2\le t\le5.
\end{cases}
```

Percepatan memiliki loncatan berhingga; integralnya masih terdefinisi. Pada fase pertama,

```math
v(t)=1+2t,\qquad x(t)=t+t^2.
```

Maka $v(2)=5$ dan $x(2)=6$. Gunakan hasil tersebut sebagai keadaan awal fase kedua:

```math
v(t)=5-(t-2),\qquad
x(t)=6+5(t-2)-\frac{(t-2)^2}{2}.
```

Pada $t=5$, $v=2$ dan $x=33/2$. Karena kecepatan kontinu dan tetap positif, jarak total juga $33/2$ meter.

Nilai percepatan tepat di waktu 2 tidak mengubah integral, tetapi turunan $v'(2)$ tidak ada karena turunan kiri dan kanan berbeda. Persamaan $a=v'$ harus dibaca pada interior setiap fase, tidak secara sembarangan di titik sambung.

Bila kecepatan sendiri dilompati secara instan, posisi yang didefinisikan dengan integral tetap kontinu tetapi mungkin tidak diferensiabel di titik tersebut. Model percepatan kontinu atau percepatan terintegral terbatas tidak dapat mereproduksi loncatan kecepatan secara tepat. Model impuls ideal merupakan topik lain, bukan alasan untuk menuliskan fungsi tak terbatas yang belum didefinisikan.

### Kecepatan nol dan waktu awal

Titik waktu ketika $v=0$ tidak otomatis berarti benda mulai bergerak pada waktu itu. Bisa jadi ia sedang berhenti sementara, membalik arah, atau sudah diam lama. Sebuah model yang berlaku untuk $t\ge0$ tidak membenarkan ekstrapolasi arbitrer ke waktu negatif.

Sebagai contoh, $v(t)=t+3$ untuk $0\le t\le2$. Akar $t=-3$ dari formula aljabar berada di luar domain yang diberikan. Tidak ada dasar dari data tersebut untuk menyatakan kapan benda sebenarnya mulai bergerak.

## 3. Akumulasi laju beragam, perubahan bersih, dan satuan

### Rumus umum

Jika $Q(t)$ adalah suatu kuantitas dan $r(t)=Q'(t)$ merupakan laju perubahan, maka

```math
Q(b)=Q(a)+\int_a^b r(t)\,dt.
```

Bukti langsung dari Teorema Fundamental bagian kedua jika $r$ kontinu. Untuk laju bagian yang memiliki finit banyak loncatan, rumus tetap dapat menjadi definisi model akumulasi kontinu. Pada titik kontinuitas laju, turunan fungsi akumulasi sama dengan laju tersebut.

Akumulasi berasal dari Latin *accumulare*, menumpuk. Dalam kalkulus, yang ditumpuk adalah kontribusi bertanda; kontribusi negatif bisa mengurangi total.

### Masukan, keluaran, dan perubahan bersih

Jika $r_{\rm in}(t)$ adalah laju masuk dan $r_{\rm out}(t)$ laju keluar, keduanya nonnegatif dengan satuan yang sama, maka

```math
Q(b)-Q(a)=\int_a^b
[r_{\rm in}(t)-r_{\rm out}(t)]\,dt.
```

Jumlah yang melintasi batas dalam kedua arah adalah

```math
\int_a^b [r_{\rm in}(t)+r_{\rm out}(t)]\,dt.
```

Ini umumnya berbeda dari $\int |r_{\rm in}-r_{\rm out}|$, karena dua arus dapat terjadi secara bersamaan. Sebagai contoh, masuk dan keluar masing-masing 2 liter per menit selama 3 menit menghasilkan perubahan bersih nol tetapi total lintasan volume 12 liter.

### Contoh tangki

Tangki memiliki 20 liter air pada awal pengamatan. Selama waktu $t\in[0,4]$ menit, laju masuk $8-t$ liter per menit dan laju keluar $2+t$ liter per menit.

Laju bersih $6-2t$, sehingga

```math
Q(t)=20+6t-t^2.
```

Pada $t=3$, laju bersih nol dan volume maksimum dalam model adalah 29 liter. Pada $t=4$, volume 28 liter, perubahan bersih 8 liter.

Volume masuk dan keluar masing-masing adalah

```math
\int_0^4(8-t)\,dt=24,\qquad
\int_0^4(2+t)\,dt=16.
```

Pemeriksaan: $20+24-16=28$. Jumlah volume melintasi dua jalur adalah 40 liter.

Bila kapasitas tangki hanya 25 liter, model tidak dapat berlaku untuk seluruh interval. Air mungkin meluap, laju keluar berubah, atau sistem dihentikan. Rumus matematika tidak mengesahkan asumsi fisika yang keliru.

### Dimensi dan perubahan unit

Dimensi adalah jenis besaran yang diukur, dari Latin *dimensio*, pengukuran. Misalnya panjang, waktu dan massa; satuan adalah standar pengukurannya seperti meter dan sekon.

Jika laju dinyatakan dalam liter per menit dan variabel integrasi dalam menit, hasil integral dalam liter. Jangan mengintegrasikan terhadap detik tanpa mengonversi laju.

Misalkan $r$ diukur liter per menit dan pengamatan berlangsung 120 detik. Tulis $s$ waktu detik, $t=s/60$ waktu menit. Laju dalam liter per detik adalah $r(s/60)/60$. Maka

```math
\int_0^{120}\frac{r(s/60)}{60}\,ds
=\int_0^2r(t)\,dt.
```

Suku-suku yang dijumlahkan harus memiliki dimensi sama. Penulisan $r(t)=6-2t$ dengan koefisien numerik biasa hanya sah setelah satuan $t$ dan $r$ dinyatakan. Koefisien 6 adalah liter per menit, koefisien 2 liter per menit kuadrat.

### Akumulasi dari sampel data

Tabel laju bukan fungsi lengkap. Misalkan sensor mencatat:

| Waktu (menit) | Laju (liter/menit) |
| ---: | ---: |
| 0 | 2 |
| 1 | 4 |
| 3 | 3 |

Jika kita **memilih** model interpolasi linear antara sampel, jumlah akumulasi adalah jumlah luas trapesium:

```math
\frac{2+4}{2}\cdot1+
\frac{4+3}{2}\cdot2=10\ \mathrm{liter}.
```

Jika laju aktual bukan linear antara pengamatan, 10 hanyalah estimasi.

Tanpa syarat tambahan seperti keterbatasan atau Lipschitz yang diketahui, finit banyak titik sampel tidak memberikan batas atas integral. Kita dapat menyisipkan sebuah fungsi segitiga kontinu yang bernilai nol di semua titik sampel dan sangat tinggi di antara dua titiknya. Integral meningkat sebesar luas segitiga tambahan.

Jika kita tahu $|r-\widetilde r|\le E$ di seluruh interval $[a,b]$, dengan $\widetilde r$ model perkiraan, maka

```math
\left|\int_a^b r-\int_a^b \widetilde r\right|
\le E(b-a).
```

Ini adalah batas yang dibuktikan, berbeda dari sekadar menduga bahwa data cukup rapat.

Untuk uang, inventori, atau peristiwa diskret, perubahan mungkin berbentuk loncatan, bukan laju kontinu. Saldo akhir yang sebenarnya harus menjumlahkan transaksi diskret; model laju dapat berguna untuk perkiraan jika asumsi itu dinyatakan.

## 4. Rata-rata integral, RMS, dan makna model

### Rata-rata kontinu

Untuk fungsi terintegral $f$ pada $[a,b]$ dengan $a\lt b$, rata-rata integral adalah

```math
\bar f=\frac1{b-a}\int_a^b f(t)\,dt.
```

Kata *mean* berarti rata-rata; gagasan tentang nilai tengah berhubungan dengan Latin *medius*, tengah. Ini bukan median dan bukan nilai yang diambil tepat pada tengah domain.

Rata-rata kontinu berasal dari konsep tinggi konstan yang akan memberikan akumulasi bertanda sama:

```math
\bar f(b-a)=\int_a^b f.
```

Jika $m\le f(x)\le M$ pada interval, maka $m\le\bar f\le M$. Bila $f$ kontinu, teorema nilai antara memastikan ada $c\in[a,b]$ sehingga $f(c)=\bar f$. Tanpa kekontinuan, rata-rata masih ada tetapi tidak mesti dicapai.

Contoh fungsi bernilai 0 pada separuh interval dan 10 pada separuh lain. Rata-rata 5, padahal tak ada titik bernilai 5 jika semua titik pemisah dipilih salah satu dari 0 atau 10.

Rata-rata kecepatan adalah perpindahan dibagi durasi. Rata-rata kelajuan adalah jarak dibagi durasi. Dalam contoh robot di bagian 1, perbedaannya

```math
\bar v=-12/6=-2\ \mathrm{m/s},\qquad
\overline{|v|}=20/6=10/3\ \mathrm{m/s}.
```

### Rata-rata berbobot

Jika $w(t)\ge0$ terintegral dan $\int_a^b w\gt 0$, definisikan

```math
\bar f_w=\frac{\int_a^b f(t)w(t)\,dt}
{\int_a^b w(t)\,dt}.
```

Jika $f,w$ terintegral dan terbatas, hasil kali juga terintegral dari hasil CI09. Bila $m\le f\le M$, kalikan dengan bobot nonnegatif dan integrasikan:

```math
m\int_a^b w\le\int_a^b fw\le M\int_a^b w.
```

Pembagian dengan penyebut positif membuktikan batas rata-rata berbobot. Bila $f$ kontinu, rata-rata ini juga dicapai pada suatu titik.

Misalnya suatu cairan mengalir dengan konsentrasi $c(t)$ gram per liter dan debit $q(t)$ liter per menit. Konsentrasi campuran total, dengan asumsi pencampuran sempurna tanpa reaksi dan debit nonnegatif, adalah $\int cq/\int q$. Rata-rata waktu biasa tidak tepat jika debit berubah.

Untuk $c(t)=2+t$, $q(t)=1+t$ selama $0\le t\le2$, volume total 4 liter dan zat terangkut

```math
\int_0^2(2+3t+t^2)\,dt=\frac{38}{3}\ \mathrm g.
```

Konsentrasi campuran $19/6$ gram per liter, sedangkan rata-rata waktu $c$ adalah 3 gram per liter.

### RMS: akar dari rata-rata kuadrat

RMS adalah singkatan dari *root mean square*, akar rata-rata kuadrat. Untuk fungsi real terintegral $f$ pada interval positif panjang, definisikan

```math
f_{\rm RMS}=
\sqrt{\frac1{b-a}\int_a^b f(t)^2\,dt}.
```

Kuadrat membuat kontribusi tidak negatif. Akar mengembalikan satuan ke satuan $f$. RMS bukan rata-rata fungsi, bukan rata-rata nilai mutlak, dan bukan akar dari rata-rata fungsi.

Definisinya sah karena $f^2$ terintegral dan bernilai nonnegatif.

Dengan ketaksamaan Cauchy–Schwarz integral pada $|f|$ dan fungsi konstan 1,

```math
\left(\int_a^b |f|\right)^2
\le (b-a)\int_a^b f^2.
```

Gabungkan dengan ketaksamaan nilai mutlak integral:

```math
|\bar f|\le\overline{|f|}\le f_{\rm RMS}.
```

Untuk fungsi kontinu, kesamaan pada ketaksamaan terakhir berlaku tepat bila $|f|$ konstan. Sebab

```math
\int_a^b (|f|-\overline{|f|})^2
=\int_a^b f^2-(b-a)(\overline{|f|})^2.
```

Jika hasilnya nol, fungsi kontinu nonnegatif yang diintegralkan harus nol di mana-mana. Tanpa kekontinuan, perubahan nilai finit banyak titik tidak memengaruhi kesamaan integral.

Identitas lainnya adalah

```math
\frac1{b-a}\int_a^b(f-\bar f)^2
=f_{\rm RMS}^2-\bar f^2.
```

Ruas kiri mengukur rata-rata kuadrat penyimpangan dari rata-rata. Ini memberikan lagi bukti $|\bar f|\le f_{\rm RMS}$.

### Contoh sinyal periodik dan energi

Ambil $i(t)=I_0\sin(\omega t)$ ampere dengan $I_0\ge0$, $\omega\gt 0$, satu periode $T=2\pi/\omega$. Rata-rata arus pada satu periode adalah nol, tetapi

```math
\frac1T\int_0^T i(t)^2\,dt
=\frac{I_0^2}{2T}\int_0^T
[1-\cos(2\omega t)]\,dt
=\frac{I_0^2}{2}.
```

Jadi RMS arus $I_0/\sqrt2$. Rata-rata nilai mutlaknya $2I_0/\pi$, diperoleh dengan memisah periode menjadi dua setengah periode lalu memberi tanda yang tepat.

Bagi resistor ideal dengan hambatan tetap $R$, daya sesaat $p(t)=Ri(t)^2$. Daya rata-rata menjadi $RI_{\rm RMS}^2$, meskipun rata-rata arus nol. Ini adalah contoh makna fisik RMS, bukan jaminan bahwa RMS sesuai untuk setiap jenis rangkaian atau model energi.

Jika sinyal memiliki offset $m$, yaitu $f(t)=m+A\sin(\omega t)$, rata-rata adalah $m$ dan RMS adalah $\sqrt{m^2+A^2/2}$ selama satu periode. Suku silang lenyap karena integral sinus satu periode nol.

## 5. Kerja gaya sebagai akumulasi dan batas model ideal

### Dari gaya konstan ke gaya berubah

Dalam mekanika, kerja (*work*) oleh suatu gaya searah sumbu adalah hasil akumulasi gaya terhadap perpindahan.

Untuk gaya konstan $F$ dan perpindahan bertanda $\Delta x$, kerja adalah $W=F\Delta x$. Gaya dalam newton dan perpindahan dalam meter; kerja dalam joule, $1\,\mathrm J=1\,\mathrm{N\,m}=1\,\mathrm{kg\,m^2/s^2}$.

Jika gaya merupakan fungsi posisi $F(x)$, kita mendekati kerja dengan membagi lintasan posisi menjadi bagian kecil. Pada setiap bagian, gunakan gaya sampel $F(\xi_i)$ dikali perubahan posisi.

Untuk gerak dari $x=a$ ke $x=b$ dengan $a\lt b$, fungsi gaya kontinu, dan lintasan searah sumbu yang bergerak monoton maju, jumlah Riemann mendefinisikan

```math
W=\int_a^b F(x)\,dx.
```

Orientasi mundur memberi integral dari $b$ ke $a$. Gaya bertanda negatif dapat memberikan kerja negatif.

### Contoh gaya pegas

Pegas ideal mempunyai gaya pemulih $F_{\rm pegas}(x)=-kx$ dengan konstanta $k\gt 0$. Simpangan positif berarti pegas ditarik ke kanan.

Gaya eksternal yang mengimbangi pegas secara kuasistatik (gerak sangat lambat, kontribusi perubahan energi kinetik diabaikan) adalah $F_{\rm ext}(x)=kx$. Misalkan $k=60$ newton per meter dan pegas diregangkan dari $0.1$ ke $0.3$ meter.

```math
W_{\rm ext}=\int_{0.1}^{0.3}60x\,dx
=30(0.09-0.01)=2.4\ \mathrm J.
```

Kerja oleh gaya pegas pada perpindahan yang sama adalah $-2.4$ joule. Kedua kerja berbeda karena dilakukan oleh gaya yang berbeda.

Dalam model pegas ideal, energi potensial elastis dapat didefinisikan $U(x)=kx^2/2$ relatif terhadap posisi netral. Gaya pemulih adalah $-U'(x)$. Kerja pegas dari $a$ ke $b$ sama dengan $U(a)-U(b)$.

### Bila gerak berbalik

Untuk posisi diferensiabel $x(t)$, gaya sesaat sepanjang sumbu $F(t)$, dan kecepatan $v(t)$, daya (*power*) adalah laju kerja terhadap waktu:

```math
p(t)=F(t)v(t).
```

Daya dalam watt, $1\,\mathrm W=1\,\mathrm{J/s}$. Kerja dalam durasi pengamatan adalah $\int_a^b p(t)\,dt$.

Jika gaya hanya bergantung pada posisi dan kontinu, tulis $H'(x)=F(x)$. Aturan rantai memberi

```math
\frac{d}{dt}H(x(t))=F(x(t))x'(t).
```

Maka

```math
\int_a^b F(x(t))v(t)\,dt=H(x(b))-H(x(a)).
```

Kerja gaya posisi satu dimensi ini hanya bergantung pada kedua posisi ujung, bahkan jika gerak berbalik. Ini bukan sifat semua gaya.

Jika gesekan model mempunyai magnitudo tetap $c$ dan selalu berlawanan arah gerak, maka $F(t)=-c\,\operatorname{sgn}(v(t))$ ketika benda bergerak. Ambil daya nol ketika $v=0$. Daya gesekan menjadi $-c|v(t)|$, sehingga kerja total

```math
W_{\rm gesek}=-c\int_a^b|v(t)|\,dt.
```

Meskipun benda kembali ke posisi awal, kerja gesekan negatif jika jarak positif. Tidak boleh mengganti jarak dengan perpindahan pada model ini.

### Gaya bersih, momentum dan energi kinetik

Hukum fisika tambahan diperlukan untuk menghubungkan gaya dan percepatan. Dalam mekanika Newton satu dimensi, untuk benda bermassa konstan $m\gt 0$ pada kerangka inersial,

```math
F_{\rm net}=ma=m v'.
```

Momentum berasal dari Latin *momentum*, terkait gerak; dalam model ini $p_{\rm mom}=mv$. Perubahan momentum memenuhi

```math
p_{\rm mom}(b)-p_{\rm mom}(a)
=\int_a^b F_{\rm net}(t)\,dt.
```

Integral gaya terhadap waktu memiliki satuan newton-sekon, bukan joule. Ini berbeda dari integral gaya terhadap perpindahan.

Andaikan $v$ diferensiabel dengan percepatan kontinu. Kerja bersih memenuhi

```math
W_{\rm net}=\int_a^b m v'(t)v(t)\,dt.
```

Aturan rantai dan massa konstan memberi

```math
\frac{d}{dt}\left(\frac12 m v(t)^2\right)
=m v(t)v'(t).
```

Teorema Fundamental menghasilkan teorema kerja-energi:

```math
W_{\rm net}=\frac12 m v(b)^2-\frac12m v(a)^2.
```

Energi kinetik, dari Yunani *kinetikos* (mengenai gerak), adalah $\frac12mv^2$. Ia nonnegatif, tetapi perubahan energi kinetik dapat negatif.

Untuk massa 4 kilogram yang bergerak pada rel dengan kecepatan awal 3 meter per detik dan akhir -1 meter per detik, kerja bersih adalah $2(1-9)=-16$ joule. Perubahan momentum adalah $4(-1-3)=-16$ kilogram-meter per detik. Angka kebetulan sama, tetapi satuannya berbeda dan keduanya besaran fisika berbeda.

Jika massa berubah, rumus $F_{\rm net}=mv'$ tidak dapat diterapkan tanpa memeriksa pertukaran momentum massa yang masuk atau keluar. Model Newtonian sederhana juga tidak mencakup semua situasi fisika. Kalkulus membuat konsekuensi asumsi dapat diperiksa; ia tidak membuktikan hukum fisika dari definisi integral saja.

## Ringkasan

- Kecepatan adalah turunan posisi; perpindahan adalah integral kecepatan; jarak adalah integral kelajuan.
- Untuk percepatan kontinu, integrasi dua kali dengan dua kondisi awal menghasilkan posisi secara unik.
- Percepatan bertanda berbeda dari laju perubahan kelajuan.
- Integral laju memerlukan satuan waktu atau variabel independen yang konsisten, serta interpretasi masuk/keluar.
- Rata-rata waktu, rata-rata berbobot, dan RMS mengukur hal yang berbeda.
- Kerja adalah integral gaya terhadap perpindahan; daya adalah laju kerja; integral gaya terhadap waktu mengukur perubahan momentum dalam model Newton yang sesuai.
- Hasil perhitungan yang tepat secara matematis belum tentu menggambarkan sistem nyata apabila asumsi, domain, atau data awal salah.

## Latihan bertahap

### A. Gerak dan perpindahan

1. Sebuah benda berada di $x=-6$ meter dan bergerak dengan kecepatan $+2$ meter per detik selama 4 detik. Hitung posisi akhir, perpindahan, dan jarak.
2. Jika $x(t)=t^3-3t+1$, tentukan kecepatan dan percepatan pada $t=2$.
3. Untuk $v(t)=6-2t$ pada $[0,5]$ dan $x(0)=-1$, tentukan fungsi posisi.
4. Untuk gerak pada soal 3, tentukan titik balik, perpindahan, dan jarak total.
5. Benda mempunyai kecepatan $v(t)=3\cos t$ pada $[0,2\pi]$ dan posisi awal nol. Hitung posisi akhir dan jarak.
6. Dua benda memiliki kecepatan sama pada interval, tetapi posisi awal berbeda 4 meter. Buktikan selisih posisi tetap.
7. Untuk $v(t)=t^2-4$ pada $[0,3]$, hitung perpindahan dan jarak.
8. Berikan contoh posisi negatif, kecepatan negatif, tetapi percepatan positif ketika benda melambat.
9. Sebuah roda mempunyai $\theta(0)=1$ radian dan $\omega(t)=4-2t$ pada $[0,4]$. Hitung perubahan sudut bersih dan sudut total.
10. Jika roda pada soal 9 berjari-jari 0.25 meter, hitung jarak yang dilalui titik di keliling dan jumlah putaran total (termasuk pecahan).

### B. Percepatan dan kondisi awal

11. Benda memiliki percepatan tetap 3 meter per detik kuadrat, $v(0)=-6$ dan $x(0)=4$. Tentukan $v$ dan $x$.
12. Untuk soal 11, tentukan perpindahan, jarak, dan kelajuan pada akhir interval $[0,4]$.
13. Jika $a(t)=6t$, $v(1)=2$, $x(1)=5$, tentukan kecepatan dan posisi untuk $t\ge1$.
14. Hitung $\int_0^3(3-u)2u\,du$. Interpretasikan sebagai perubahan posisi karena percepatan apabila kecepatan awal nol.
15. Untuk $a(t)=2$ dan $v(0)=7$ selama 4 detik, hitung kecepatan rata-rata dan verifikasi nilai tengah.
16. Untuk $v(t)=1+t^3$ pada $[0,2]$, tentukan rata-rata kecepatan, nilai tengah, dan rata-rata kedua ujung.
17. Sebuah percepatan 4 berlangsung sampai $t=1$, lalu -2 sampai $t=4$. Jika kecepatan awal nol dan posisi awal 2, tentukan fungsi kecepatan setiap fase.
18. Untuk soal 17, tentukan posisi akhir dan jarak total.
19. Apakah kecepatan pada soal 17 diferensiabel di $t=1$? Bagaimana dengan fungsi posisi?
20. Jelaskan mengapa satu kondisi awal posisi saja tidak menentukan gerak unik dari percepatan.

### C. Akumulasi dan satuan

21. Suatu tangki berisi 30 liter; laju masuk $5+t$ dan laju keluar 4 liter per menit selama 3 menit. Hitung volume akhir.
22. Tangki berkapasitas 35 liter memiliki model yang sama seperti soal 21. Kapan pertama kali model volume mencapai kapasitas? Berikan akar yang sesuai domain.
23. Laju masuk dan keluar masing-masing 3 dan 5 liter per menit selama dua menit. Hitung perubahan volume bersih, total lintasan volume kedua arus, dan total magnitudo laju bersih.
24. Kecepatan 72 kilometer per jam berlangsung 15 menit. Hitung perpindahan dalam kilometer dan meter.
25. Laju $r(t)=2t$ liter per menit dengan $t$ dalam menit. Tulis laju ekuivalen dalam liter per detik sebagai fungsi waktu detik $s$. Hitung akumulasi selama 180 detik.
26. Sebuah sensor mencatat laju pada waktu 0,2,5 menit sebesar 1,5,2 liter per menit. Hitung integral model interpolasi linear.
27. Jika selisih laju aktual dan model soal 26 dibatasi 0.4 liter per menit, beri batas kesalahan integral.
28. Jelaskan mengapa tabel dalam soal 26 saja tidak menentukan integral secara unik. Berikan fungsi tambahan segitiga di interval $[0,2]$ yang bernilai nol di semua titik sampel tetapi mengubah integral sebesar 6 liter.
29. Jika laju dinyatakan $Q'(t)=c_0+c_1t^2$ dalam kilogram per sekon, tentukan dimensi koefisien $c_0,c_1$.
30. Saldo awal 500 ribu rupiah, kemudian ada transaksi masuk 120 ribu dan keluar 70 ribu. Apakah diperlukan integral kontinu untuk menentukan saldo akhir? Hitung hasil dan jelaskan bentuk model yang tepat.

### D. Rata-rata dan RMS

31. Hitung rata-rata integral dari $f(t)=3t^2$ pada $[0,2]$ dan tentukan satu titik yang mencapai rata-rata.
32. Fungsi langkah bernilai 2 selama satu menit dan 8 selama tiga menit. Hitung rata-rata berbobot durasi.
33. Fungsi bernilai -5 selama satu detik dan 5 selama satu detik. Hitung rata-rata bertanda, rata-rata mutlak, RMS.
34. Untuk $f(t)=t$ pada $[-2,2]$, hitung ketiga rata-rata pada soal 33.
35. Untuk $f(t)=4\cos(3t)$ selama satu periode, hitung rata-rata dan RMS.
36. Untuk $f(t)=3+2\sin t$ selama satu periode, hitung RMS.
37. Suatu zat memiliki konsentrasi $c(t)=1+2t$ gram per liter dan debit $q(t)=2$ liter per menit pada $[0,3]$. Tentukan konsentrasi campuran total.
38. Debit $q(t)=t$ dan konsentrasi $c(t)=2+t$ pada $[0,2]$. Tentukan konsentrasi campuran total.
39. Buktikan identitas rata-rata kuadrat penyimpangan dari rata-rata.
40. Berikan contoh fungsi tak kontinu yang memenuhi $|\bar f|=f_{\rm RMS}$ walaupun tidak konstan titik demi titik.

### E. Kerja, daya, momentum

41. Gaya konstan 8 newton bekerja searah gerak dari 1 hingga 4 meter. Hitung kerja. Jika benda kemudian bergerak kembali di bawah gaya yang sama, hitung kerja pada perjalanan balik dan totalnya.
42. Gaya $F(x)=2x+3$ newton bekerja pada perpindahan dari 0 hingga 4 meter. Hitung kerja.
43. Pegas ideal dengan $k=80$ newton per meter diregangkan dari 0.05 hingga 0.2 meter. Hitung kerja gaya eksternal kuasistatik dan kerja gaya pegas.
44. Gesekan bermagnitudo 4 newton melawan benda yang bergerak maju 3 meter lalu kembali 2 meter. Hitung kerja gesekan.
45. Gaya konstan 6 newton pada benda dengan $v(t)=2-t$, $0\le t\le4$. Hitung daya sesaat dan kerja total.
46. Gaya bersih $F(t)=3t$ newton bekerja selama 2 detik pada massa konstan 2 kilogram. Jika kecepatan awal 1 meter per detik, hitung perubahan momentum dan kecepatan akhir.
47. Untuk soal 46, hitung kerja bersih memakai teorema kerja-energi. Verifikasi dengan integral daya.
48. Massa 3 kilogram bergerak pada rel, kecepatan berubah dari -2 menjadi 4 meter per detik. Hitung perubahan momentum dan energi kinetik, termasuk satuan.
49. Gaya posisi $F(x)=-5x$ bekerja ketika benda mulai di $x=1$, mencapai $x=3$, lalu kembali ke $x=1$. Hitung kerja tiap bagian dan total. Bandingkan dengan gesekan.
50. Jelaskan mengapa $\int F(t)\,dt$ dan $\int F(t)v(t)\,dt$ tidak dapat dipertukarkan meskipun keduanya memakai gaya yang sama.

## Pembahasan latihan

### A. Gerak dan perpindahan

1. Perpindahan $2\cdot4=8$ meter. Posisi akhir $-6+8=2$ meter. Karena kecepatan positif, jarak 8 meter.

2. $v(t)=3t^2-3$ dan $a(t)=6t$. Pada $t=2$, kecepatan 9 dan percepatan 12 dalam satuan SI.

3. Integrasi memberikan $x(t)=-1+6t-t^2$. Pemeriksaan: turunan $6-2t$, nilai awal -1.

4. Titik balik $t=3$. $x(3)=8$, $x(5)=4$. Perpindahan $4-(-1)=5$ meter. Jarak $9+4=13$ meter.

5. $x(t)=3\sin t$. Posisi akhir nol. Pecah interval pada $\pi/2$ dan $3\pi/2$; posisi berturutan $0,3,-3,0$. Jarak $3+6+3=12$ meter.

6. Jika $x_1'=x_2'$, turunan $x_1-x_2$ nol. Teorema nilai rata-rata menyatakan selisih konstan, sehingga tetap 4 meter (dengan urutan awal yang sesuai).

7. Antiturunan kecepatan $H(t)=t^3/3-4t$. Nilai $H(0)=0$, $H(2)=-16/3$, $H(3)=-3$. Perpindahan -3 meter dan jarak $16/3+7/3=23/3$ meter.

8. Ambil $x(t)=-6-3t+t^2/2$ pada $[0,1]$. Posisi negatif, $v=-3+t\lt 0$, $a=1\gt 0$. Kelajuan turun dari 3 ke 2.

9. Perubahan sudut $\int_0^4(4-2t)\,dt=0$. Integral mutlak dipecah pada $t=2$: luas positif 4 dan magnitudo negatif 4, total 8 radian.

10. Panjang lintasan $0.25\cdot8=2$ meter. Jumlah putaran tanpa tanda $8/(2\pi)=4/\pi$ putaran.

### B. Percepatan dan kondisi awal

11. $v(t)=-6+3t$. Maka $x(t)=4-6t+3t^2/2$.

12. Titik balik di 2. Posisi $x(0)=4$, $x(2)=-2$, $x(4)=4$. Perpindahan nol, jarak 12 meter, kelajuan akhir $|-6+12|=6$ meter per detik.

13. $v(t)=2+3(t^2-1)=3t^2-1$. Posisi $x(t)=5+(t^3-t)-(1-1)=5+t^3-t$.

14. $\int_0^3(6u-2u^2)\,du=[3u^2-2u^3/3]_0^3=27-18=9$. Perubahan posisi 9 meter dalam model satuan SI.

15. $v(t)=7+2t$. Rata-rata $\frac14[7t+t^2]_0^4=11$. Nilai tengah $v(2)=11$, sama karena fungsi affine.

16. Rata-rata $\frac12[t+t^4/4]_0^2=3$. Nilai tengah $v(1)=2$. Rata-rata kedua ujung $(1+9)/2=5$. Ketiganya berbeda.

17. Fase pertama $v(t)=4t$ untuk $0\le t\le1$. Kecepatan di 1 adalah 4. Fase kedua $v(t)=4-2(t-1)=6-2t$ untuk $1\le t\le4$.

18. Fase pertama $x(t)=2+2t^2$, sehingga $x(1)=4$. Fase kedua $x(t)=4+4(t-1)-(t-1)^2$. Maka $x(4)=7$. Titik balik fase kedua pada $t=3$, posisi 8. Jarak $|4-2|+|8-4|+|7-8|=2+4+1=7$ meter.

19. Turunan kiri kecepatan di 1 adalah 4 dan kanan -2. Maka $v$ tidak diferensiabel di sana. Posisi diferensiabel karena kecepatan kontinu di 1 dan berasal dari integral; turunan kedua posisi di 1 tidak ada.

20. Tambahkan suku $ct$ pada posisi dengan titik awal $t=0$. Posisi awal tidak berubah dan percepatan tetap sama, tetapi kecepatan berubah sebesar $c$. Untuk awal $t_0$, gunakan $c(t-t_0)$.

### C. Akumulasi dan satuan

21. Laju bersih $1+t$. Kenaikan volume $\int_0^3(1+t)\,dt=3+4.5=7.5$ liter. Akhir 37.5 liter.

22. $30+t+t^2/2=35$. Maka $t^2+2t-10=0$, dengan akar $-1\pm\sqrt{11}$. Akar positif $-1+\sqrt{11}$ berada dalam $[0,3]$. Model tidak dapat diteruskan begitu saja setelah waktu ini karena kapasitas terbatas.

23. Perubahan bersih $(3-5)\cdot2=-4$ liter. Total lintasan dua arus $(3+5)\cdot2=16$ liter. Integral magnitudo laju bersih $|3-5|\cdot2=4$ liter.

24. Lima belas menit seperempat jam. Perpindahan $72/4=18$ kilometer, yaitu 18.000 meter.

25. Dengan $t=s/60$, laju dalam liter per detik adalah $2(s/60)/60=s/1800$. Akumulasi $\int_0^{180}s/1800\,ds=9$ liter. Sama dengan $\int_0^3 2t\,dt=9$.

26. Luas trapesium pertama $(1+5)2/2=6$, kedua $(5+2)3/2=10.5$. Total 16.5 liter.

27. Kesalahan integral paling banyak $0.4\cdot5=2$ liter.

28. Tambahkan fungsi $h(t)=6t$ pada $[0,1]$, $h(t)=6(2-t)$ pada $[1,2]$, dan nol pada $[2,5]$. Fungsi kontinu, nol pada titik sampel, luas segitiganya $2\cdot6/2=6$ liter. Model data sama pada sampel tetapi integral berubah.

29. $c_0$ memiliki satuan kilogram per sekon. Karena $c_1t^2$ juga harus kilogram per sekon, $c_1$ kilogram per sekon kubik.

30. Saldo akhir $500+120-70=550$ ribu rupiah. Perubahan diskret dihitung melalui penjumlahan transaksi; model laju kontinu tidak diperlukan.

### D. Rata-rata dan RMS

31. Rata-rata $\frac12[t^3]_0^2=4$. Selesaikan $3c^2=4$: $c=2/\sqrt3$ berada di interval.

32. $(2\cdot1+8\cdot3)/4=26/4=6.5$.

33. Rata-rata bertanda nol, rata-rata mutlak 5, RMS $\sqrt{25}=5$.

34. Integral $t$ pada interval simetris nol. Rata-rata mutlak $\frac14\cdot2\int_0^2t\,dt=1$. RMS $\sqrt{\frac14\cdot2\int_0^2t^2\,dt}=\sqrt{4/3}=2/\sqrt3$.

35. Satu periode panjang $2\pi/3$. Integral kosinus pada satu periode nol. Rata-rata kuadrat $16/2=8$, RMS $2\sqrt2$.

36. Kuadrat mempunyai rata-rata $9+4/2=11$, karena suku silang integral sinus lenyap. RMS $\sqrt{11}$.

37. Debit tetap, sehingga rata-rata berbobot sama dengan rata-rata waktu. $\frac13\int_0^3(1+2t)\,dt=4$ gram per liter. Volume total 6 liter dan massa zat 24 gram.

38. Volume $\int_0^2t\,dt=2$ liter. Massa zat $\int_0^2(2t+t^2)\,dt=4+8/3=20/3$ gram. Konsentrasi $10/3$ gram per liter.

39. Ekspansi dan linearitas memberi

```math
\frac1{b-a}\int_a^b(f-\bar f)^2
=\frac1{b-a}\int_a^b f^2
-2\bar f\frac1{b-a}\int_a^b f+\bar f^2
=f_{\rm RMS}^2-\bar f^2.
```

40. Ambil $f=3$ pada $[0,1]$ kecuali $f(1/2)=-10$. Perubahan finit banyak titik tidak mengubah integral $f$ maupun $f^2$. Maka $\bar f=3$ dan RMS 3, walau fungsi tidak konstan.

### E. Kerja, daya, momentum

41. Kerja maju $8(4-1)=24$ joule. Kerja balik -24 joule. Total nol, karena gaya konstan memiliki arah tetap.

42. $W=\int_0^4(2x+3)\,dx=[x^2+3x]_0^4=28$ joule.

43. Kerja eksternal $\int_{0.05}^{0.2}80x\,dx=40(0.04-0.0025)=1.5$ joule. Kerja pegas -1.5 joule.

44. Gesekan selalu melawan gerak. Total jarak 5 meter, sehingga kerja -20 joule.

45. $p(t)=6(2-t)=12-6t$ watt. Kerja $\int_0^4(12-6t)\,dt=48-48=0$ joule.

46. Perubahan momentum $\int_0^2 3t\,dt=6$ newton-sekon. Perubahan kecepatan $6/2=3$ meter per detik, sehingga kecepatan akhir 4 meter per detik.

47. Kerja bersih $\frac12(2)(4^2-1^2)=15$ joule. Percepatan $3t/2$ sehingga $v=1+3t^2/4$. Integral daya

```math
\int_0^2 3t(1+3t^2/4)\,dt
=\left[\frac32t^2+\frac9{16}t^4\right]_0^2
=6+9=15.
```

48. Perubahan momentum $3(4-(-2))=18\,\mathrm{kg\,m/s}$. Perubahan energi kinetik $\frac32(16-4)=18\,\mathrm J$. Nilai numeriknya kebetulan sama tetapi tidak dapat disamakan secara fisika.

49. Antiturunan $-5x^2/2$. Kerja maju $-5(9-1)/2=-20$ joule, kerja balik +20 joule, total nol. Gesekan yang selalu melawan gerak akan melakukan kerja negatif pada kedua bagian.

50. Integral pertama adalah gaya dikali waktu, berdimensi $\mathrm{N\,s}$, dan dalam model Newton massa konstan merupakan perubahan momentum. Integral kedua adalah daya dikali waktu, berdimensi joule, dan merupakan kerja. Mereka menjawab pertanyaan berbeda.

## Evaluasi mandiri

Masing-masing soal bernilai 4 poin, maksimum 40. Target penguasaan 32/40. Cantumkan satuan, tanda, asumsi model, dan domain.

1. Benda bergerak dengan $v(t)=8-4t$ pada $[0,5]$, $x(0)=3$. Tentukan posisi akhir, perpindahan, total jarak, serta waktu balik arah.
2. Diberikan $a(t)=4t-2$, $v(0)=-1$, dan $x(0)=2$. Hitung fungsi kecepatan dan posisi. Verifikasi dua kondisi awal dan turunan kedua.
3. Benda mengalami percepatan 2 selama 3 detik pertama lalu -3 selama 2 detik berikutnya. Kecepatan awal -1 meter per detik dan posisi awal 0. Temukan posisi akhir dan jarak total.
4. Buktikan bentuk integral berbobot $\int_{t_0}^t(t-u)a(u)\,du$ untuk kontribusi percepatan terhadap posisi tanpa teorema pertukaran integral ganda.
5. Sebuah wadah menyimpan 12 liter. Laju masuk $6+t$ dan keluar $2t$ liter per menit selama 5 menit. Hitung volume akhir dan total volume masuk/keluar. Jika kapasitas wadah 25 liter, apakah model masuk akal sepanjang interval?
6. Laju dicatat pada waktu 0,1,4 menit sebesar 4,2,6 liter per menit. Dengan interpolasi linear, hitung estimasi integral dan batas kesalahan jika selisih model dengan laju aktual tidak lebih dari 0.3 liter per menit.
7. Pada $[0,2]$, kecepatan $v(t)=2t-2$. Hitung kecepatan rata-rata, kelajuan rata-rata, dan RMS kecepatan.
8. Untuk suatu sinyal $f(t)=5+3\sin(2t)$ selama satu periode, hitung rata-rata, RMS, dan rata-rata kuadrat simpangan.
9. Gaya pegas $F(x)=-40x$ bekerja saat benda bergerak dari 0.1 ke 0.4 lalu ke 0.2 meter. Hitung kerja tiap fase dan total. Jelaskan mengapa total dapat diperoleh hanya dari posisi ujung.
10. Massa 5 kilogram mula-mula bergerak dengan kecepatan 2 meter per detik. Gaya bersih konstan -10 newton bekerja selama dua detik. Hitung kecepatan akhir, perubahan momentum, kerja bersih, serta jarak yang dilalui. Jelaskan mengapa kerja berbeda dari perubahan momentum.

## Pembahasan evaluasi

1. $x(t)=3+8t-2t^2$. Akar kecepatan di $t=2$. Posisi awal 3, titik balik 11, akhir $x(5)=-7$ meter. Perpindahan -10 meter; jarak $8+18=26$ meter.

2. $v(t)=-1+2t^2-2t$. Posisi $x(t)=2-t+2t^3/3-t^2$. Kedua kondisi awal tepat, $x'=v$ dan $x''=4t-2=a$.

3. Fase pertama $v=-1+2t$, $x=-t+t^2$. Akar kecepatan pada $t=1/2$, posisi $-1/4$. Di $t=3$, $v=5$, $x=6$. Fase kedua dengan $u=t-3$ memberi $v=5-3u$ dan $x=6+5u-3u^2/2$. Akar $u=5/3$ memberi posisi $6+25/6=61/6$. Posisi akhir $6+10-6=10$ meter.

   Jarak:

```math
\frac14+\left(\frac{61}{6}+\frac14\right)
+\left(\frac{61}{6}-10\right)=\frac{65}{6}\ \mathrm m.
```

4. Tuliskan $A(t)=\int_{t_0}^ta(u)\,du$ dan $B(t)=\int_{t_0}^tu a(u)\,du$. Untuk $a$ kontinu, turunan $tA(t)-B(t)$ sama dengan $A(t)$, karena $tA'(t)-B'(t)=0$. Nilai awalnya nol, sehingga sama dengan $\int_{t_0}^t A(s)\,ds$. Itulah integral ganda berturut-turut dari percepatan, yang telah dibuktikan memberi kontribusi posisi.

5. Volume masuk $30+25/2=42.5$ liter, keluar $25$ liter. Akhir $12+17.5=29.5$ liter. Laju bersih $6-t\gt 0$ di seluruh interval. Volume melampaui kapasitas 25; model penuh lima menit tidak valid tanpa tambahan mekanisme.

6. Model linear memberi $(4+2)/2\cdot1+(2+6)/2\cdot3=3+12=15$ liter. Batas kesalahan $0.3\cdot4=1.2$ liter.

7. Kecepatan rata-rata nol karena kontribusi negatif dan positif sama. Integral nilai mutlak 2, sehingga kelajuan rata-rata 1 meter per detik. Integral kuadrat $\int_0^2(4t^2-8t+4)\,dt=8/3$. RMS $\sqrt{(8/3)/2}=2/\sqrt3$ meter per detik.

8. Selama satu periode panjang $\pi$, rata-rata sinus 0 dan kuadrat sinus $1/2$. Rata-rata 5; rata-rata kuadrat fungsi $25+9/2=59/2$; RMS $\sqrt{59/2}$. Rata-rata kuadrat simpangan $9/2$.

9. Antiturunan $-20x^2$. Fase pertama $-20(0.16-0.01)=-3$ joule. Fase kedua $-20(0.04-0.16)=2.4$ joule. Total -0.6 joule, sama dengan $-20(0.04-0.01)$. Karena gaya hanya fungsi posisi satu dimensi dan kontinu, aturan rantai memastikan kerja bergantung pada posisi ujung.

10. Percepatan $-10/5=-2$ meter per detik kuadrat. Kecepatan akhir $2-2(2)=-2$ meter per detik; perubahan momentum $5(-2-2)=-20$ newton-sekon. Energi kinetik awal dan akhir sama, jadi kerja bersih nol. Kecepatan nol pada $t=1$; benda bergerak satu meter maju dan satu meter mundur, total jarak 2 meter. Kerja mengintegralkan daya terhadap waktu, sedangkan perubahan momentum mengintegralkan gaya terhadap waktu.

### Remediasi

- Soal 1–4: ulangi tanda kecepatan, integrasi berurutan, kondisi awal dan penyambungan fase.
- Soal 5–6: periksa volume awal, domain fisik, dan batas kesalahan berdasarkan data.
- Soal 7–8: bedakan rata-rata bertanda, rata-rata mutlak, dan akar rata-rata kuadrat.
- Soal 9–10: periksa perbedaan integral terhadap waktu dan terhadap perpindahan, serta gaya tetap versus gesekan.

## Kredit sumber dan batas cakupan

- R3 Silvanus P. Thompson, diperluas Martin Gardner, *Calculus Made Easy* (1998), Bab VIII, hlm. cetak 83–93: laju, kecepatan, percepatan, gaya, momentum, kerja, notasi titik Newton, gerak sudut dan perbedaan rata-rata ketika percepatan berubah. Bab XVII–XIX, hlm. 191–226: pemulihan fungsi dari turunan dan kondisi awal, integral tentu, akumulasi dan rata-rata. Pembahasan di sini memperbaiki kemungkinan kebingungan antara posisi dan jarak, kecepatan bertanda dan kelajuan, serta sudut awal dan jumlah putaran pada contoh historis.
- R4 Michael Spivak, *Calculus*, edisi keempat (2008), Bab 13 hlm. cetak 253–281 dan Bab 14 hlm. 285–302: definisi integral, ketaksamaan integral, rata-rata berbobot, Cauchy–Schwarz, Teorema Fundamental Kalkulus dan konsekuensi antiturunan. Bab 17 hlm. 330–333 ditelaah untuk konteks pemodelan gerak melalui turunan dan integral, bukan sebagai klaim penyelesaian teori orbit atau mekanika vektor.
- R7 Richard Courant dan Herbert Robbins, *What Is Mathematics?*, edisi kedua (1996), Bab VIII Supplement §3, hlm. cetak 465–466: kerja gaya sebagai jumlah kontribusi pada perpindahan pendek dan limit integral. Panjang lengkung umum dari kelanjutan suplemen tidak diklaim selesai di sini.

Seluruh ilustrasi, angka, soal, dan penjelasan disusun secara orisinal. CI11.01–CI11.05 dibahas di bagian ini. CI11.06–CI11.11 masih memuat luas irisan, model pertumbuhan dan peluruhan lanjutan, estimasi integral, pengantar jalur parametrik, audit teorema, serta evaluasi akhir Calculus I.
