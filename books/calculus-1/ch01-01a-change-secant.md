# Bab CI 1.1 A — Perubahan, laju rata-rata, dan garis sekan

## 1.1 A.1 Mengapa kita memerlukan kalkulus?

Dalam Basic Math kita belajar mengukur. Dalam Precalculus kita belajar menghubungkan ukuran melalui fungsi dan memahami limit. Sekarang kita menggabungkan keduanya: **bagaimana mengetahui seberapa cepat suatu besaran berubah?**

Bayangkan sebuah lift. Papan indikator menunjukkan tinggi 12 meter pada detik keempat dan 25 meter pada detik ketujuh. Kita dapat mengetahui perubahan tinggi selama tiga detik tersebut. Namun, apakah lift bergerak sama cepatnya pada setiap detik? Dua pengukuran saja belum menjawabnya.

Kalkulus memperkenalkan cara mempelajari perilaku lokal suatu fungsi. Kata *calculus* berasal dari bahasa Latin untuk batu kecil yang dahulu digunakan sebagai alat berhitung. Nama itu bukan definisi matematis. Alasan sebuah metode kalkulus sah harus ditemukan melalui definisi, argumentasi, dan bukti.

**Target membaca.** Sesudah bagian ini, kamu dapat menghitung perubahan bertanda, membedakan jarak dan perpindahan, mengukur laju rata-rata berikut satuannya, menggambar garis sekan, dan menjelaskan mengapa sekannya dapat mendekati garis singgung. Kita juga akan mempersiapkan perhitungan perubahan kecil tanpa membuang suku aljabar seenaknya.

## 1.1 A.2 Memilih besaran, model, dan satuan

Besaran (*quantity*) ialah sesuatu yang dapat diberi ukuran: panjang, waktu, massa, misalnya. Angka 5 saja tidak menjelaskan apakah yang dimaksud lima meter atau lima detik.

Misalkan $t$ menyatakan waktu dalam detik, dan $s(t)$ adalah posisi suatu benda sepanjang sumbu yang berarah. Kita menentukan titik nol dan arah positif sebelum mengukur. Posisi negatif berarti berada pada sisi negatif dari titik nol. Posisi negatif tidak berarti jarak negatif.

Variabel bebas (*independent variable*) adalah argumen fungsi; variabel terikat (*dependent variable*) ditentukan oleh fungsi itu. Istilah *variable* berakar pada Latin *variabilis*, dapat berubah. Untuk $s(t)$, kita memilih $t$ sebagai argumen. Dalam model $s(t)=a+bt$, $a$ dan $b$ merupakan parameter yang dipertahankan tetap ketika $t$ berubah.

Parameter berasal dari unsur Yunani *para* (di samping) dan *metron* (ukuran). Parameter boleh berbeda antarpercobaan, tetapi tetap dalam satu perhitungan yang menganggapnya konstan. Jangan menentukan status variabel hanya dari hurufnya.

Contoh: $s(t)=7+3t$, dengan $s$ dalam meter dan $t$ dalam detik.

- $7$ menyatakan posisi awal, satuannya meter.
- $3$ menyatakan laju perubahan posisi, satuannya meter per detik.
- $3t$ menyatakan perubahan posisi setelah $t$ detik, satuannya meter.

Kita tidak boleh menjumlahkan tujuh meter dengan tiga meter per detik. Perkalian dengan waktu harus dilakukan terlebih dahulu. Pemeriksaan satuan membantu menemukan kesalahan, walaupun kesesuaian satuan saja tidak membuktikan rumus benar.

## 1.1 A.3 Perubahan bertanda dan laju rata-rata

Huruf besar Yunani $\Delta$ (delta) digunakan untuk menyatakan selisih. Misalkan $a$ dan $b$ adalah dua titik domain fungsi $f$. Perubahan argumen dan nilai didefinisikan sebagai berikut.

```math
\Delta x=b-a
```

```math
\Delta y=f(b)-f(a)
```

Jika $b\ne a$, kita membagi perubahan nilai dengan perubahan argumen.

```math
\text{laju rata-rata}=\frac{\Delta y}{\Delta x}
=\frac{f(b)-f(a)}{b-a}
```

Istilah *rate* berasal melalui bahasa Perancis dan Latin yang berkaitan dengan bagian yang diperhitungkan atau taksiran. Dalam bab ini arti tepat laju rata-rata ditentukan oleh definisi kuosien di atas, bukan oleh asal katanya. Satuannya ialah satuan keluaran dibagi satuan masukan.

**Contoh 1.** Suhu air berubah dari 32°C menjadi 26°C dalam 4 menit.

```math
\Delta T=26-32=-6\ ^\circ\mathrm C
```

```math
\frac{\Delta T}{\Delta t}=\frac{-6}{4}=-1{,}5\ ^\circ\mathrm C/\mathrm{menit}
```

Tanda negatif menunjukkan pendinginan bersih selama selang tersebut; tidak membuktikan suhu turun terus dengan laju tetap.

**Contoh 2.** Saldo tercatat Rp90.000 pada Senin dan Rp150.000 pada Kamis. Jika waktu diukur dalam hari dengan Senin sebagai hari nol, perubahan saldo adalah Rp60.000, dan lajunya Rp20.000 per hari. Itu bukan bukti bahwa setiap hari terdapat pemasukan Rp20.000.

**Contoh 3.** Jika $f(x)=x^2$ dengan masukan dan keluaran bilangan tanpa satuan, laju rata-rata dari $x=2$ ke $x=5$ ialah

```math
\frac{25-4}{5-2}=7.
```

Jika urutannya dibalik, pembilang dan penyebut sama-sama berganti tanda. Hasil kuosien tetap 7. Pada $a=b$ rumus tidak terdefinisi, bahkan jika kita ingin menyebut perubahan nol. Pembagian $0/0$ bukan bilangan.

## 1.1 A.4 Perpindahan, jarak tempuh, dan kelajuan

Dalam satu dimensi, perpindahan adalah $s(b)-s(a)$. Jarak tempuh merupakan jumlah panjang lintasan. Ia tidak negatif. Kata *velocity* berasal dari Latin *velocitas* (kecepatan), sedangkan *speed* berarti kelajuan. Kita menggunakan konvensi fisika: kecepatan memuat arah; kelajuan tidak.

Untuk selang waktu $b>a$:

```math
\text{kecepatan rata-rata}=\frac{s(b)-s(a)}{b-a}
```

```math
\text{kelajuan rata-rata}=\frac{\text{jarak tempuh}}{b-a}
```

Jika benda tidak membalik arah, jarak tempuh sama dengan nilai mutlak perpindahannya. Jika ia membalik arah, kedua ukuran umumnya berbeda.

Sebuah benda mulai pada posisi 2 meter. Pada detik kedua posisinya 10 meter, lalu pada detik kelima posisinya kembali ke 4 meter. Anggap arahnya tetap pada masing-masing selang. Perpindahan bersihnya 2 meter. Jarak tempuhnya $8+6=14$ meter.

```math
v_{\mathrm{rata}}=\frac{2}{5}=0{,}4\ \mathrm{m/s}
```

```math
\text{kelajuan rata-rata}=\frac{14}{5}=2{,}8\ \mathrm{m/s}
```

Jika hanya posisi awal dan akhir yang diketahui, jarak tempuh tidak dapat dipastikan tanpa informasi arah atau lintasan. Data dua titik juga tidak menentukan laju sesaat di antara keduanya.

## 1.1 A.5 Gerak tetap, gerak berubah, dan garis sekan

Perhatikan dua model tanpa satuan dahulu:

```math
u(t)=3+4t,\qquad w(t)=3+t^2
```

Pada model pertama, untuk $a\ne b$,

```math
\frac{u(b)-u(a)}{b-a}
=\frac{4(b-a)}{b-a}=4.
```

Hasil ini sama pada setiap selang yang sah. Grafiknya garis lurus. Pada model kedua,

```math
\frac{w(b)-w(a)}{b-a}
=\frac{(b-a)(b+a)}{b-a}=a+b.
```

Hasil bergantung pada kedua titik. Grafiknya bukan garis lurus. Fungsi konstan merupakan kasus khusus model linear: laju rata-ratanya nol.

**Garis sekan** (*secant*, dari Latin *secare*, memotong) ialah garis melalui dua titik grafik yang berbeda. Untuk titik $(a,f(a))$ dan $(b,f(b))$, dengan $a\ne b$, kemiringannya adalah $m=(f(b)-f(a))/(b-a)$.

Persamaan garis sekannya mengikuti persamaan garis yang sudah dipelajari dalam geometri.

```math
Y=f(a)+m(X-a)
```

Huruf $X,Y$ merupakan koordinat titik sembarang pada garis, berbeda dari $a,b$ yang dipilih tetap. Misalnya, untuk $f(x)=x^2$ dengan $a=1,b=4$, kemiringannya $(16-1)/3=5$. Garis sekannya $Y=1+5(X-1)=5X-4$.

Kemiringan numerik bergantung pada satuan kedua sumbu. Jika sumbu mendatar dari meter diubah menjadi sentimeter sementara sumbu tegak tetap meter, angka kemiringan dibagi 100. Sudut garis pada tampilan grafik juga dipengaruhi skala kertas. Jadi jangan menaksir nilai kemiringan hanya dari penampilan.

## 1.1 A.6 Mendekatkan titik kedua

Pilih titik tetap $a=2$ pada grafik $f(x)=x^2$. Tulis titik kedua sebagai $b=2+h$, dengan $h\ne0$. Huruf $h$ menyatakan perubahan masukan, bukan selalu perubahan waktu.

```math
\frac{(2+h)^2-4}{h}=4+h
```

| $h$ | Kemiringan sekan |
| --- | ---: |
| $1$ | $5$ |
| $0{,}1$ | $4{,}1$ |
| $0{,}01$ | $4{,}01$ |
| $-0{,}01$ | $3{,}99$ |
| $-0{,}1$ | $3{,}9$ |

Kedua arah memberikan kemiringan yang mendekati 4. Kita memperoleh **kandidat garis singgung** $Y=4+4(X-2)$, yakni $Y=4X-4$. Mengapa kandidat ini masuk akal? Selisih antara grafik dan garis tersebut adalah

```math
X^2-(4X-4)=(X-2)^2.
```

Ketika $X$ dekat 2, selisih tersebut mengecil secara kuadratik. Ini menunjukkan penyesuaian lokal yang lebih baik daripada garis dengan kemiringan lain.

Istilah *tangent* berasal dari Latin *tangere*, menyentuh. Arti historis ini membantu mengingat konsep, tetapi tidak cukup sebagai definisi. Garis singgung tidak harus hanya berpotongan sekali dengan sebuah kurva.

Contoh: untuk $f(x)=x^3$ di $x=1$, kemiringan sekan menuju $3$ karena kuosiennya $3+3h+h^2$. Garis kandidat $Y=3X-2$ juga berpotongan dengan kurva pada $X=-2$.

```math
X^3-3X+2=(X-1)^2(X+2)
```

Sebaliknya, garis $X=0$ hanya berpotongan sekali dengan grafik $y=x^2$, tetapi bukan garis singgung di titik asal menurut konsep kemiringan sekan tersebut: kuosien dari titik asal adalah $h$, menuju nol, bukan tak terhingga.

Pada grafik $y=\lvert x\rvert$ di titik asal, sekan dari kanan mempunyai kemiringan 1, sedangkan dari kiri mempunyai kemiringan $-1$. Mendekatkan titik kedua dari satu sisi saja dapat menyembunyikan konflik ini. Belum ada satu kemiringan berhingga yang cocok dari kedua sisi.

Di sini kita baru membangun intuisi lokal. Definisi turunan formal, syarat keberadaannya, dan pembuktiannya akan menjadi fokus bagian berikutnya. Tabel angka bukan bukti umum. Dalam contoh parabola, identitas aljabar $4+h$ memberi alasan yang lebih kuat daripada beberapa angka yang ditampilkan.

## 1.1 A.7 Perubahan luas dan volume secara tepat

Bayangkan persegi dengan sisi $a>0$ meter, kemudian sisinya menjadi $a+h>0$ meter. Untuk $h>0$, daerah tambahan dapat dipisahkan menjadi dua persegi panjang berukuran $a$ kali $h$ dan satu persegi kecil berukuran $h$ kali $h$.

```math
\Delta A=(a+h)^2-a^2=2ah+h^2
```

Dua suku $ah$ mewakili dua pita panjang. Suku $h^2$ mewakili sudut kecil. Untuk $h<0$, identitas tetap sah secara aljabar, walaupun gambar penambahan luas perlu diganti dengan pengurangan.

```math
\frac{\Delta A}{h}=2a+h,\qquad h\ne0
```

Satuan kuosien adalah meter persegi per meter, yaitu meter. Ini bukan kelajuan dalam meter per detik. Jika sisi berubah terhadap waktu, kita memerlukan laju sisi terhadap waktu untuk mengetahui laju luas terhadap waktu.

Sekarang kubus dengan rusuk $a$. Perluasan ketiga arah memberikan

```math
\Delta V=(a+h)^3-a^3=3a^2h+3ah^2+h^3.
```

Ada tiga lapisan muka, tiga prisma di sepanjang rusuk, dan satu kubus sudut. Rumus ini **tepat**, bukan perkiraan.

```math
\frac{\Delta V}{h}=3a^2+3ah+h^2.
```

Jika $a=5\ \mathrm{cm}$ dan $h=0{,}1\ \mathrm{cm}$, perubahan volume tepat adalah $7{,}651\ \mathrm{cm}^3$. Bagian linear $3a^2h$ bernilai $7{,}5\ \mathrm{cm}^3$; sisanya $0{,}151\ \mathrm{cm}^3$.

**Hubungan dengan waktu.** Misalkan panjang sisi persegi $a(t)=2+3t$ meter. Pada $t=1$ detik, sisi 5 meter. Setelah selang $\tau$, perubahan sisi $h=3\tau$. Maka perubahan luas tepat

```math
\Delta A=2(5)(3\tau)+(3\tau)^2=30\tau+9\tau^2.
```

Membagi dengan $\tau\ne0$ memberi $30+9\tau$ meter persegi per detik. Kandidat laju luas sesaat pada detik pertama adalah $30\ \mathrm{m}^2/\mathrm{s}$. Ini berbeda dari kandidat laju luas terhadap panjang sisi, yakni $10\ \mathrm{m}$.

## 1.1 A.8 Orde kekecilan dan galat pendekatan

Kata *order* (orde) berakar pada Latin *ordo*, susunan. Di sini yang dibandingkan adalah cara beberapa suku mengecil ketika $h$ mendekati nol. Untuk bilangan tanpa satuan dengan $0<\lvert h\rvert<1$,

```math
\lvert h\rvert^3<\lvert h\rvert^2<\lvert h\rvert.
```

Jika $h$ mempunyai satuan, bandingkan dahulu dengan skala acuan yang bersatuan sama, sehingga rasio menjadi tanpa satuan. Dalam contoh persegi, ukuran relatif suku kuadratik dibanding suku linear adalah

```math
\frac{\lvert h^2\rvert}{\lvert 2ah\rvert}
=\frac{\lvert h\rvert}{2a}
\quad (a>0,\ h\ne0).
```

Kecilnya sebuah suku bersifat relatif. Satu milimeter kecil dibanding panjang gedung, tetapi besar dibanding tebal film tipis. Kesamaan satuan penting.

Contoh aljabar: pada $a=4$, $h=0{,}2$, perubahan luas tepat $1{,}64$; perkiraan linear $1{,}6$; galat bertanda tepat dikurangi perkiraan adalah $0{,}04$. Pada $h=-0{,}2$, perubahan tepat $-1{,}56$, perkiraan $-1{,}6$, dan galat masih $0{,}04$.

Galat absolut adalah nilai mutlak selisih. Galat relatif dapat diukur dengan membagi galat absolut dengan nilai mutlak perubahan tepat, asalkan perubahan tepat tidak nol. Untuk perubahan positif tadi, galat relatif $0{,}04/1{,}64\approx0{,}02439$, sekitar 2,44%.

Tidak boleh mengatakan $h^2=0$ ketika $h=0{,}2$. Yang sah ialah mempertahankan identitas, membagi oleh $h\ne0$, lalu memahami perilaku sisa ketika $h$ menuju nol. Bila kita memakai pendekatan pada $h$ tetap, laporkan galatnya.

Untuk persegi, galat absolut pendekatan $2ah$ adalah $h^2$. Jika ingin galat kurang dari $0{,}01$ dalam satuan luas yang dipilih, syaratnya $\lvert h\rvert<0{,}1$ dalam satuan panjang.

**Noncontoh penting.** Pada fungsi $g(x)=x^2$ di $a=0$, perubahan tepat $h^2$ dan bagian linear nol. Meskipun galat absolut dapat sangat kecil, galat relatif terhadap perubahan tepat bernilai 100% untuk $h\ne0$. Kecil secara absolut tidak selalu kecil secara relatif.

## 1.1 A.9 Notasi perubahan dan cara membaca

$\Delta x$ merupakan perubahan berhingga; ia dapat ditulis sebagai bilangan positif atau negatif. Jika $\Delta x\ne0$, $\Delta y/\Delta x$ merupakan kuosien berhingga yang biasa.

Notasi Leibniz $dx$, $dy$ dan $dy/dx$ secara historis berhubungan dengan perubahan yang sangat kecil. Thompson memanfaatkannya sebagai intuisi yang mudah diingat, sementara Gardner menyoroti hubungan dengan limit. Dalam buku ini, kita tidak menganggap $d$ adalah faktor yang dapat dibatalkan. Notasi dan aturan formal turunan akan ditetapkan pada bagian berikutnya.

Simbol $\int$ menyerupai huruf S panjang, berkaitan dengan gagasan penjumlahan. Integrasi belum didefinisikan di sini. Nama simbol atau gambaran sejarah bukan pembuktian perhitungan.

Cara membaca $\Delta y/\Delta x$ adalah “perubahan y dibagi perubahan x”. Nanti $dy/dx$ dibaca “turunan y terhadap x”. Keduanya jangan dipertukarkan tanpa alasan.

## 1.1 A.10 Landasan pengetahuan dan kesalahan umum

- **Definisi:** perubahan, laju rata-rata, serta kemiringan sekan ditetapkan melalui selisih dan kuosien.
- **Bukti:** faktorisasi $b^2-a^2=(b-a)(b+a)$ membuktikan rumus sekan parabola bagi semua $a\ne b$.
- **Model:** gerak $s(t)=3+4t$ menganggap laju tetap pada domain yang dipilih. Data fisik mungkin hanya mendekati model.
- **Pengukuran:** dua observasi memberi laju rata-rata, dengan keterbatasan ketelitian alat.
- **Pendekatan:** mengganti perubahan tepat dengan bagian linear diperbolehkan bila galat diterangkan.
- **Intuisi:** garis singgung dibayangkan sebagai batas sekan. Definisi analitis akan menyusul.

Sebelum maju, periksa kembali bahwa pembagi tidak nol, urutan pengurangan konsisten, tanda dan satuan benar, serta asumsi arah dan model tertulis.

## 1.1 A.11 Latihan bertingkat

Coba kerjakan sendiri sebelum membaca solusi. Gunakan model yang diberikan saja, dan tandai jika data tidak cukup.


### A — mengenali besaran dan perubahan

1. Posisi berubah dari $-3$ m menjadi 9 m. Tentukan perpindahan.
2. Suhu 18°C menjadi 11°C dalam 2 menit. Hitung laju rata-rata.
3. Sebuah tangki berisi 80 liter lalu 110 liter setelah 6 menit. Hitung laju rata-rata.
4. Benda pada posisi 14 m bergerak ke 5 m selama 3 s tanpa balik arah. Hitung kecepatan dan kelajuan rata-rata.
5. Untuk $p(t)=11-2t$ meter, identifikasi kondisi awal dan satuan angka 2.
6. Tuliskan perubahan keluaran dari $x=-1$ ke $x=3$ jika $f(x)=2x+4$.
7. Hitung laju rata-rata untuk fungsi konstan $f(x)=8$ pada $[-2,7]$.
8. Apakah laju rata-rata dari $a=4$ ke $b=4$ terdefinisi?
9. Fungsi debit keluaran mencatat liter terhadap detik. Apa satuan kemiringan?
10. Benda bergerak 6 m maju lalu 6 m mundur selama 4 s. Bandingkan dua rata-rata.

### B — laju rata-rata dan sekan

11. Untuk $f(x)=x^2$, cari laju rata-rata dari $-2$ ke $3$.
12. Untuk $f(x)=x^2$, cari laju rata-rata dari $-3$ ke $3$. Apakah grafik konstan?
13. Untuk $f(x)=x^3$, hitung sekan dari $0$ ke $-2$.
14. Temukan persamaan sekan $f(x)=x^2+1$ dari $1$ ke $3$.
15. Garis sekan $f(x)=2/x$ antara $1$ dan $2$: persamaan garis dan domain fungsi asal.
16. Hitung sekan fungsi $p(t)=7-5t$ pada dua selang $[1,3]$ dan $[4,8]$.
17. Jika sekan dua titik berkemiringan 0, apakah benda pasti diam sepanjang selang?
18. Untuk $f(x)=x^2-3x$, sederhanakan kemiringan dari $a$ ke $b$, $a\ne b$.
19. Tetapkan $a=3$ dalam soal sebelumnya dan $b=3+h$. Berapa kandidat kemiringan lokal?
20. Jika koordinat keluaran dikalikan 1000 karena km→m sedangkan masukan detik tetap, apa akibatnya pada kemiringan numerik?

### C — perilaku lokal

21. Sederhanakan kuosien sekan $f(x)=x^2$ dari $a=7$ ke $a+h$.
22. Untuk $f(x)=x^3$ di $a=2$, cari kemiringan sekan dalam $h$.
23. Untuk $f(x)=1/x$ di $a=4$, turunkan kuosien sekan dalam $h$ dan kandidat kemiringannya.
24. Untuk $f(x)=\lvert x-2\rvert$ di $a=2$, bandingkan sekan kanan dan kiri.
25. Cari garis kandidat singgung $f(x)=x^2+2$ di $x=3$ dengan kuosien.
26. Tunjukkan garis pada soal sebelumnya memiliki galat grafik kuadratik.
27. Untuk $f(x)=x^3$ di $x=2$, garis kandidat $Y=12X-16$. Carilah semua titik perpotongan.
28. Tentukan sekan fungsi $f(x)=\sqrt{x}$ dari $4$ ke $4+h$ dengan merasionalkan; kandidat kemiringan?
29. Apakah sekan dari $x=0$ untuk $\sqrt{x}$ memiliki kandidat berhingga dari kanan?
30. Fungsi diskret hanya terdefinisi untuk bilangan bulat. Apakah kuosien dengan $h=0{,}01$ dari 2 sah?

### D — perubahan kecil dan model

31. Persegi sisi 6 cm ditambah 0,2 cm. Hitung perubahan luas tepat dan pendekatan linear.
32. Persegi sisi 6 cm dikurangi 0,2 cm. Tentukan perubahan tepat dan galat bertanda terhadap pendekatan linear.
33. Rusuk kubus 3 cm ditambah 0,1 cm. Tentukan perubahan volume tepat dan sisa terhadap bagian linear.
34. Untuk persegi sisi 10 cm, berapakah rasio mutlak suku kuadratik/linear jika $h=0{,}4$ cm?
35. Tentukan batas $\lvert h\rvert$ agar galat luas linear kurang dari $0{,}0025$ cm².
36. Untuk $g(x)=x^3$ di 0, bandingkan galat absolut dan relatif apabila diperkirakan perubahan nol untuk $h=0{,}01$.
37. Sisi persegi $a(t)=8+2t$ cm. Pada $t=2$ s, hitung rata-rata perubahan luas dari $t=2$ ke $t=2+\tau$.
38. Kubus berawal rusuk 4 cm dengan pertambahan rusuk $2\tau$ cm setelah $\tau$ s. Hitung kuosien perubahan volume/waktu dan kandidat ketika $\tau\to0$.
39. Untuk tangga panjang 13 m yang bersandar pada dinding vertikal, kaki bergeser dari 5 m menjadi 12 m dari dinding. Berapakah laju rata-rata tinggi terhadap jarak kaki?
40. Dua posisi diukur tepat $s(0)=0$, $s(2)=4$. Beri dua model berbeda yang cocok namun laju rata-rata di $[0,1]$ berbeda.

## 1.1 A.12 Solusi latihan

1. $9-(-3)=12$ m.
2. $-7/2=-3{,}5$ °C/menit.
3. $30/6=5$ liter/menit.
4. Kecepatan $-9/3=-3$ m/s; kelajuan 3 m/s.
5. Posisi awal 11 m. Besar laju 2 m/s, tanda negatif adalah arah.
6. $f(3)=10$, $f(-1)=2$; selisih 8.
7. $0/9=0$.
8. Tidak. Penyebut nol.
9. Liter per detik.
10. Perpindahan nol sehingga kecepatan rata-rata nol; jarak 12 m sehingga kelajuan rata-rata 3 m/s.
11. $(9-4)/5=1$.
12. Kuosien $0/6=0$. Grafik tidak konstan; misalnya $f(0)=0$.
13. $(-8-0)/(-2)=4$.
14. Titik $(1,2),(3,10)$, kemiringan 4; $Y=4X-2$.
15. Kemiringan $-1$, garis $Y=3-X$; domain asal $x\ne0$.
16. Keduanya $-5$, karena perubahan posisi $-5(b-a)$.
17. Tidak. Contoh $s(t)=t(2-t)$ pada $[0,2]$ memiliki ujung sama tetapi berubah.
18. Faktorkan pembilang menjadi $(b-a)(b+a-3)$; hasil $a+b-3$.
19. Hasil $3+h$; menuju 3.
20. Dikalikan 1000. Besaran fisik yang diwakili tetap sama.
21. $[(7+h)^2-49]/h=14+h$ untuk $h\ne0$.
22. $[(2+h)^3-8]/h=12+6h+h^2$.
23. $[1/(4+h)-1/4]/h=-1/[4(4+h)]$, $h\ne0,-4$. Menuju $-1/16$.
24. $\lvert h\rvert/h=1$ bila $h>0$ dan $-1$ bila $h<0$. Tidak ada satu kandidat dua arah.
25. Kuosien $6+h$ menuju 6; titik $(3,11)$ sehingga $Y=6X-7$.
26. $(X^2+2)-(6X-7)=X^2-6X+9=(X-3)^2$.
27. $X^3-12X+16=(X-2)^2(X+4)$. Titik $(2,8)$ dan $(-4,-64)$.
28. Kuosien $1/(\sqrt{4+h}+2)$, $h\ge-4$, $h\ne0$. Menuju $1/4$.
29. $\sqrt h/h=1/\sqrt h$ bagi $h>0$, tak terbatas ketika $h\to0^+$.
30. Tidak; 2,01 bukan anggota domain. Jangan menggambar kesimpulan lokal seolah domain kontinu.
31. Tepat $2(6)(0{,}2)+0{,}04=2{,}44$ cm²; linear $2{,}4$ cm².
32. Tepat $-2{,}4+0{,}04=-2{,}36$ cm². Galat tepat−linear $+0{,}04$ cm².
33. $2{,}7+0{,}09+0{,}001=2{,}791$ cm³; sisa $0{,}091$ cm³.
34. $0{,}4/(2\cdot10)=0{,}02$, yakni 2%.
35. Karena galat $h^2$, diperlukan $\lvert h\rvert<0{,}05$ cm; tetap syarat sisi baru positif.
36. Perubahan $10^{-6}$; galat absolut $10^{-6}$; galat relatif terhadap perubahan tepat 100%.
37. Sisi awal 12 cm; $h=2\tau$. $\Delta A=48\tau+4\tau^2$; kuosien $48+4\tau$ cm²/s (selang sah).
38. $\Delta V=96\tau+48\tau^2+8\tau^3$ cm³; kuosien $96+48\tau+8\tau^2$ cm³/s, menuju 96.
39. Tinggi berubah dari 12 m ke 5 m. Kuosien $(5-12)/(12-5)=-1$ m/m; bukan laju terhadap waktu.
40. $s_1(t)=2t$, $s_2(t)=t^2$. Pada $[0,1]$, lajunya 2 dan 1; data ujung tidak menentukan gerak lokal.

## 1.1 A.13 Evaluasi penguasaan

Kerjakan tanpa melihat kunci. Tulis alasan, syarat, dan satuan; tidak cukup menebak angka.

1. Posisi mula-mula $-4$ m, lalu $2$ m, dan akhirnya $-1$ m dalam 3 s. Asumsikan tidak balik arah selain di tengah pengukuran. Tentukan perpindahan, jarak dan dua laju rata-rata.
2. Untuk $f(x)=3x^2-2$, tentukan sekan $a=1,b=5$, kemudian perkirakan garis kandidat lokal di $x=1$.
3. Sederhanakan kuosien sekan $f(x)=x^3-2x$ dari $a$ ke $a+h$, serta jelaskan kondisi pembagian.
4. Untuk $f(x)=\lvert 2x+6\rvert$ di $a=-3$, apakah satu kemiringan lokal dua arah dapat dipilih?
5. Persegi sisi 4 m berubah sebesar $h=-0{,}05$ m. Hitung perubahan tepat, perkiraan linear, dan galat absolut.
6. Kubus rusuk 2 m bertambah 0,3 m. Berapa perubahan volume tepat? Apakah mengabaikan suku kuadrat dan kubik tepat?
7. Sisi persegi $a(t)=1+t/2$ m. Pada $t=4$ s tentukan kuosien perubahan luas terhadap selang waktu $\tau$ dan kandidat lokal.
8. Sebuah garis hanya berpotongan sekali dengan suatu kurva. Apakah itu membuktikannya garis singgung? Beri noncontoh.
9. Jika $h=0{,}02$ dan suku linear $0,0001h$, bandingkan besarnya suku $h^2$. Apakah orde saja menjamin pengabaian layak?
10. Jelaskan perbedaan antara $\Delta y/\Delta x$ dan $dy/dx$ serta kedudukan simbol $d$.

## 1.1 A.14 Kunci evaluasi

1. Perpindahan 3 m; jarak $6+3=9$ m; kecepatan 1 m/s; kelajuan 3 m/s.
2. Sekan kemiringan $3(1+5)=18$, garis melalui $(1,1)$ menjadi $Y=18X-17$. Kuosien lokal $6+3h$ menuju 6, garis kandidat $Y=6X-5$.
3. $3a^2+3ah+h^2-2$, hanya untuk $h\ne0$. Kandidat menuju $3a^2-2$.
4. $\lvert2h\rvert/h$ bernilai 2 di kanan dan $-2$ di kiri, tidak.
5. $-0{,}4+0{,}0025=-0{,}3975$ m²; linear $-0{,}4$ m²; galat absolut $0{,}0025$ m².
6. $3{,}6+0{,}54+0{,}027=4{,}167$ m³. Linear 3,6 m³ bukan nilai tepat; galat 0,567 m³.
7. Sisi 3 m, $h=\tau/2$. $\Delta A=3\tau+\tau^2/4$. Kuosien $3+\tau/4$ m²/s menuju 3.
8. Tidak. Garis vertikal $X=0$ pada $Y=X^2$ hanya bertemu di asal, sedangkan sekan di asal mempunyai kemiringan $h$ menuju nol; garis kandidat singgung justru horizontal.
9. Linear $0{,}000002$, kuadrat $0{,}0004$, yakni 200 kali linear. Orde asimtotik tidak otomatis menjamin galat kecil pada selang berhingga.
10. Kuosien pertama perubahan berhingga dengan penyebut nonnol. Notasi kedua akan ditetapkan via konsep turunan dan limit; $d$ bukan faktor bilangan yang bebas dicoret.

**Gerbang pribadi:** targetkan minimal 8/10 dengan jawaban beralasan, dan jangan lanjut sebelum dapat menjelaskan kembali mengapa pembagian oleh $h=0$ tidak sah, dan mengapa suku kuadratik tidak sama dengan nol. Jika gagal, ulangi contoh geometri dan sekan.

## 1.1 A.15 Kredit dan batas sumber

- R3: Silvanus P. Thompson, diperbarui Martin Gardner, *Calculus Made Easy* (1998), Preliminary Chapter 3, pp. 30–34 (gerak konstan, perubahan persegi dan kubus, limit rasio, hubungan grafik); Chapters I–III, pp. 39–50 (notasi historis, kekecilan relatif, pertumbuhan, variabel/konstanta, segitiga/tangga, satuan dan pembacaan turunan). Teks halaman tersebut diperiksa; contoh, soal dan penjelasan di sini dibuat baru. Narasi infinitesimal buku sumber ditafsirkan dengan perubahan berhingga dan sisa aljabar yang tepat.
- R4: Michael Spivak, *Calculus*, edisi keempat (2008), Chapter 9, pp. 149–155 (garis singgung, kuosien sekan, kecepatan, contoh dasar, notasi). Bagian ini hanya mengantar intuisi dan contoh; definisi turunan dan teorema yang lebih luas serta soal lengkap bab tersebut masih dilanjutkan dalam unit berikutnya. Tidak mengklaim seluruh Chapter 9 tertutup di sini.
