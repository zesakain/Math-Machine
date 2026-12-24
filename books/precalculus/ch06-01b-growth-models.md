# Bab PC 6.1 B — Model pertumbuhan, peluruhan, dan pembacaan data

> **Pertanyaan utama:** bagaimana membedakan besaran yang bertambah dengan selisih tetap dan besaran yang berubah dengan faktor tetap, lalu menguji model terhadap data?

Dalam bagian sebelumnya kita mempelajari fungsi eksponensial dan inversnya, logaritma. Kini kita gunakan keduanya untuk menulis model dari pengamatan. Model matematika adalah representasi bersyarat; ia tidak dengan sendirinya merupakan hukum yang berlaku untuk seluruh dunia nyata.

Kata *model* berhubungan dengan Latin *modulus*, ukuran kecil atau ukuran acuan. Sebuah model memilih sifat yang ingin kita pertahankan dan sengaja mengabaikan detail lain. **Parameter** berasal dari Yunani *para* (di samping) dan *metron* (ukuran): parameter mengatur bentuk model, sedangkan variabel menyatakan masukan yang dapat berubah dalam satu model yang sudah dipilih.

## 1. Selisih tetap dan faktor tetap

Bayangkan kita mengamati dua wadah bening yang berisi butiran. Pada akhir setiap hari, wadah A menerima 12 butiran dan wadah B menerima tambahan sebanyak seperempat jumlah yang sudah ada. Mula-mula keduanya berisi 48 butiran.

Untuk model pertama, jumlah pada hari berikutnya ialah jumlah sekarang ditambah 12.

```math
A_{n+1}=A_n+12,\qquad A_0=48.
```

Untuk model kedua, kita menambah seperempat jumlah sekarang.

```math
B_{n+1}=B_n+\frac14 B_n=\frac54 B_n,\qquad B_0=48.
```

Perbandingan keduanya:

| Hari | Model A | Model B |
| --- | ---: | ---: |
| 0 | 48 | 48 |
| 1 | 60 | 60 |
| 2 | 72 | 75 |
| 3 | 84 | 93,75 |
| 4 | 96 | 117,1875 |

Model bilangan real boleh menghasilkan pecahan; untuk benda yang harus dihitung dengan bilangan bulat, kita memerlukan aturan pembulatan tambahan atau menafsirkan angka itu sebagai nilai harapan. Jangan diam-diam mengganti model matematika dengan proses diskret yang lain.

### 1.1 Turunkan rumus, jangan hafalkan

Pada wadah A, setelah n langkah, suku 12 ditambahkan n kali. Maka

```math
A_n=48+12n.
```

Pada wadah B, kita mengalikan jumlah awal dengan faktor $5/4$ sebanyak n kali.

```math
B_n=48\left(\frac54\right)^n.
```

Kita dapat membuktikan rumus kedua menggunakan induksi. Pada n=0, rumus memberi 48. Andaikan benar pada n=k. Maka

```math
B_{k+1}=\frac54 B_k
=\frac54\cdot48\left(\frac54\right)^k
=48\left(\frac54\right)^{k+1}.
```

Dengan demikian rumus berlaku untuk semua bilangan bulat tak negatif. Pembuktian ini tidak otomatis membuktikan bahwa proses yang sama berlaku untuk waktu pecahan hari.

Untuk model umum, tulis

```math
Y_n=Y_0 q^n,\qquad Y_0>0,\quad q>0.
```

Besaran $q$ ialah faktor pengali per langkah waktu.

- Jika $q>1$, model tumbuh.
- Jika $0<q<1$, model meluruh.
- Jika $q=1$, model tetap.

**Pertumbuhan** mengacu pada peningkatan besaran, bukan nama khusus suatu rumus. **Peluruhan** ialah penurunan besaran dari waktu ke waktu. Dalam model ini, kata tersebut memiliki makna teknis yang lebih spesifik: faktor pengali konstan lebih kecil dari satu.

## 2. Persentase, periode, dan satuan

Misalkan suatu besaran meningkat 8% setiap periode. Persentase itu berarti tambahan 8 per 100 bagian dari nilai **awal periode tersebut**.

```math
q=1+\frac8{100}=1.08.
```

Jika suatu jumlah berkurang 8%, faktornya berbeda.

```math
q=1-\frac8{100}=0.92.
```

Perhatikan bahwa pengalian $1.08$ lalu $0.92$ tidak kembali ke nilai semula. Yang terjadi ialah

```math
1.08\cdot0.92=0.9936.
```

Untuk kembali ke nilai awal setelah pertumbuhan 8%, faktor balik adalah $1/1.08$, bukan $0.92$.

### 2.1 Dua cara menyatakan waktu

Misalkan 200 satuan berubah dengan faktor 1,5 setiap 3 jam. Bila n menyatakan banyak periode tiga jam,

```math
Y_n=200(1.5)^n.
```

Bila t adalah angka yang menyatakan waktu dalam jam, hubungan keduanya adalah $n=t/3$. Dengan asumsi kita memilih interpolasi eksponensial untuk waktu real, modelnya menjadi

```math
Y(t)=200(1.5)^{t/3}.
```

Dengan pilihan ini, faktor per jam ialah $1.5^{1/3}$, bukan $1.5/3$. Bayangkan tiga langkah satu jam: ketiganya harus menghasilkan faktor total 1,5.

Eksponen harus berupa bilangan tanpa dimensi. Secara eksplisit kita dapat menulis rasio waktu $t/(3\,\text{jam})$ bila t merupakan besaran waktu, bukan sekadar angka dalam jam.

Pada t=6 jam, model memberi 450 satuan. Pada t=1,5 jam, model memberi $200\sqrt{1.5}$ satuan. Nilai di antara dua pengamatan adalah **hasil asumsi interpolasi**, bukan pengamatan baru.

### 2.2 Pertumbuhan tetap tidak berarti penambahan tetap

Jika 100 satuan tumbuh 20% per periode, perubahan pertama adalah 20 satuan. Perubahan kedua adalah 20% dari 120, yaitu 24 satuan. Kenaikan absolut berbeda, faktor $1.2$ tetap.

Sifat diagnostik model positif adalah

```math
\frac{Y_{n+1}}{Y_n}=q.
```

Sebaliknya, model linear mempunyai selisih tetap.

```math
Y_{n+1}-Y_n=d.
```

Dari dua pengamatan selalu dapat dibuat model linear dan, jika kedua nilai positif, juga model eksponensial. Pengamatan tambahan diperlukan untuk membedakannya.

## 3. Pertumbuhan majemuk dan batasan model

R3 membedakan pertumbuhan sederhana dan majemuk dalam konteks bunga. Kita fokus pada struktur matematikanya, bukan pada rekomendasi keuangan.

Misalkan sebuah indeks simulasi bernilai 100. Satu aturan sederhana menambahkan 12 satuan setiap tahun; aturan majemuk menambahkan 12% dari nilai saat tersebut setiap tahun.

Setelah t tahun bulat, kedua model adalah

```math
S(t)=100(1+0.12t),\qquad C(t)=100(1.12)^t.
```

Setelah dua tahun, $S(2)=124$, sedangkan $C(2)=125.44$. Perbedaannya berasal dari dasar penghitungan pertambahan.

Sekarang aturan lain membagi tingkat nominal tahunan r menjadi m periode yang sama panjang. Pada setiap periode faktor pengalinya adalah $1+r/m$.

```math
C_m(t)=C_0\left(1+\frac{r}{m}\right)^{mt},
```

asalkan $mt$ adalah bilangan bulat tak negatif pada skema diskret, m bilangan bulat positif, dan faktor di dalam kurung positif.

Jika r=0,12 dan m=4, satu tahun terdiri dari empat pengalian dengan 1,03.

```math
C_4(1)=100(1.03)^4=112.550881.
```

Tingkat efektif satu tahun adalah $(1+r/m)^m-1$, berbeda dari tingkat nominal r bila periode lebih dari satu dan r taknol. Di sini tingkat efektif sekitar 12,550881%.

Bila m membesar, muncul gagasan pemajemukan kontinu. Bentuk limit yang akan dijelaskan lebih lanjut di PC 10 memberi

```math
C(t)=C_0e^{rt}.
```

Pada tahap ini kita menggunakan e sebagai basis positif yang telah diperkenalkan. Bukti keberadaan limit dan ketepatan aproksimasinya bukan bagian yang disembunyikan: keduanya dibahas terpisah di bagian PC 6.1 C dan PC 10. Tidak ada alasan menganggap semua proses yang diamati mempunyai parameter pertumbuhan konstan.

## 4. Parameter kontinu, waktu paruh, dan waktu ganda

Ambil model dengan faktor q per satuan waktu. Dari definisi logaritma natural, $q=e^{\ln q}$.

```math
Y(t)=Y_0q^t=Y_0e^{kt},
\qquad k=\ln q.
```

Jika t dinyatakan dalam jam, k memiliki satuan per jam. Bentuk $kt$ harus tanpa dimensi. Jika faktor q berlaku setiap h jam, maka $k=(\ln q)/h$.

Untuk peluruhan, kita sering menulis

```math
Y(t)=Y_0e^{-at},\qquad a>0.
```

Di sini $a=-k$. Jangan menulis $a=\ln q$ sekaligus menyatakan a positif bila $0<q<1$.

### 4.1 Waktu paruh

Waktu paruh adalah lama waktu yang diperlukan agar nilai model menjadi setengah nilai awalnya. Ini bukan waktu agar nilai menjadi nol.

Tetapkan $Y(T)=Y_0/2$. Divisi dengan nilai awal positif memberi

```math
e^{-aT}=\frac12.
```

Terapkan logaritma natural di kedua ruas.

```math
-aT=\ln(1/2)=-\ln2.
```

Jadi

```math
T_{1/2}=\frac{\ln2}{a}.
```

Dari bentuk pangkat, untuk faktor q per satuan waktu dan $0<q<1$,

```math
T_{1/2}=\frac{\ln(1/2)}{\ln q}.
```

Kedua pembilang dan penyebut negatif, sehingga hasil positif.

Jika model mempunyai waktu paruh 5 jam, kita dapat menulis $Y(t)=Y_0 2^{-t/5}$. Setiap tambahan lima jam mengalikan nilai dengan setengah; setelah 15 jam, tersisa seperdelapan awal.

### 4.2 Konstanta waktu tidak sama dengan waktu paruh

R3 menggunakan waktu karakteristik untuk menyatakan peluruhan. Dalam model $Y(t)=Y_0e^{-at}$, definisikan $\tau=1/a$. Maka

```math
Y(\tau)=Y_0e^{-1}\approx0.367879Y_0.
```

Waktu karakteristik ini berbeda dari waktu paruh.

```math
T_{1/2}=\tau\ln2.
```

Karena $0<\ln2<1$, waktu paruh lebih pendek daripada $\tau$. Simbol ini sering dipakai dalam model ideal pendinginan, peluruhan muatan, dan respons peralatan. Kita belum menurunkan persamaan diferensial yang menghasilkan model; kita hanya membaca konsekuensi aljabarnya.

### 4.3 Waktu ganda

Jika $k>0$ pada model $Y=Y_0e^{kt}$, kita mencari waktu D agar nilai menjadi dua kali nilai awal.

```math
e^{kD}=2,\qquad D=\frac{\ln2}{k}.
```

Nilai awal $Y_0$ tidak muncul dalam rumus waktu ganda, sebab yang diminta adalah rasio. Ini berlaku hanya selama parameter k tetap.

### 4.4 Model dengan garis dasar

Misalkan suhu ideal suatu benda menuju suhu sekitar 22°C, dan selisih suhu terhadap lingkungan meluruh dengan faktor $1/2$ setiap 10 menit. Suhu awal 70°C.

Yang meluruh secara eksponensial ialah **selisih suhu**, bukan suhu mutlak yang diukur dalam Celsius.

```math
T(t)-22=(70-22)2^{-t/10}.
```

Maka

```math
T(t)=22+48\cdot2^{-t/10}.
```

Setelah 10 menit, suhu model 46°C, bukan 35°C. Setelah 20 menit, suhu model 34°C. Pada setiap tahap, selisih dengan 22°C yang dibagi dua.

Di model ini lingkungan tetap dan faktor peluruhan tetap. Apabila lingkungan berubah, rumus yang sama belum tentu tepat. Bentuk saturasi umum ialah

```math
S(t)=L-De^{-at},\qquad D>0,\quad a>0.
```

Nilai S mendekati L dari bawah. Misalkan $L=80,D=48$; nilai awal adalah 32, dan pada waktu karakteristik tersisa jarak $48/e$ terhadap L.

## 5. Menaksir parameter dari data positif

Kita akan menggunakan dua pengamatan untuk membentuk model, kemudian menguji prediksinya pada pengamatan lain. **Estimasi** berasal dari Latin *aestimare*, menilai atau memperkirakan; hasil estimasi bergantung pada data dan asumsi model.

Misalkan pengamatan ideal menghasilkan $Y(2)=54$ dan $Y(5)=1458$, dengan waktu dalam satuan jam. Kita menduga bentuk

```math
Y(t)=Cq^t,\qquad C>0,\quad q>0.
```

**Langkah 1. Tulis persamaan dari kedua pengamatan.**

```math
Cq^2=54,\qquad Cq^5=1458.
```

**Langkah 2. Bagi persamaan kedua dengan pertama.**

```math
q^3=\frac{1458}{54}=27.
```

**Langkah 3. Ambil akar positif sesuai domain q.**

```math
q=3.
```

**Langkah 4. Masukkan kembali untuk memperoleh C.**

```math
C=\frac{54}{3^2}=6.
```

Model yang didapat adalah $Y(t)=6\cdot3^t$.

Model memprediksi $Y(3)=162$. Bila pengamatan sebenarnya pada jam ketiga adalah 158, model tidak tepat secara eksak. Selisih observasi dikurangi prediksi adalah $-4$ satuan, disebut residu.

### 5.1 Rumus umum

Berikan dua pengamatan positif pada waktu $t_1<t_2$. Anggap model positif dengan q konstan.

```math
\frac{Y_2}{Y_1}=q^{t_2-t_1}.
```

Dengan mengambil akar real positif,

```math
q=\left(\frac{Y_2}{Y_1}\right)^{1/(t_2-t_1)}.
```

Jika kita memakai parameter kontinu,

```math
k=\frac{\ln(Y_2/Y_1)}{t_2-t_1}.
```

Model yang melewati kedua pengamatan dapat ditulis tanpa harus menghitung C secara terpisah:

```math
Y(t)=Y_1e^{k(t-t_1)}.
```

Logaritma dari rasio positif sah; jika salah satu nilai nol atau negatif, rumus ini tidak berlaku.

### 5.2 Melihat pola melalui grafik logaritmik

Bentuk $Y(t)=Cq^t$ memiliki kurva eksponensial pada koordinat biasa. Namun, jika $Y>0$ dan C mempunyai satuan yang sama, kita dapat memilih nilai referensi positif $Y_{\mathrm{ref}}$ dengan satuan yang sama.

```math
z(t)=\ln\left(\frac{Y(t)}{Y_{\mathrm{ref}}}\right)
=\ln\left(\frac C{Y_{\mathrm{ref}}}\right)+t\ln q.
```

Sekarang grafik z terhadap t berupa garis lurus. Transformasi ini disebut **linearisasi**, yaitu mengubah hubungan ke bentuk linear dalam variabel baru; bukan mengklaim fungsi aslinya menjadi linear.

| t | Y | Logaritma basis 2 dari Y dalam unit acuan 1 |
| --- | ---: | ---: |
| 0 | 4 | 2 |
| 1 | 8 | 3 |
| 2 | 16 | 4 |
| 3 | 32 | 5 |

Kemiringan grafik logaritma basis 2 adalah 1, sehingga faktor per satuan waktu adalah $2^1=2$.

Bila basis 10, kemiringan s berhubungan dengan faktor melalui $q=10^s$. Bila log natural, $q=e^s$ ketika waktu diukur dalam satuan yang dipilih. Kemiringan berubah ketika basis atau satuan waktu berubah, tetapi model fisik yang sama tidak berubah.

### 5.3 Pengamatan yang kurang ideal

Contoh: pada waktu 0, 1, 2, dan 3 jam, sebuah pengukuran memberi 10, 19, 41, dan 80 satuan.

Rasio berurutan adalah

```math
1.9,\qquad \frac{41}{19}\approx2.158,\qquad
\frac{80}{41}\approx1.951.
```

Tidak ada satu q yang memenuhi ketiga rasio secara persis. Model faktor 2 dengan nilai awal 10 menghasilkan 10,20,40,80. Residunya berturut-turut 0,-1,1,0.

Model berdasarkan dua titik ujung memang cocok pada kedua titik tersebut, tetapi bukan bukti bahwa ia merupakan model terbaik terhadap semua titik. Meminimalkan galat pada nilai biasa dan pada nilai log menghasilkan kriteria yang berbeda. Regresi kuadrat terkecil akan dibahas di Linear Algebra; jangan mengklaim garis yang tampak cukup rata sebagai solusi optimisasi.

## 6. Interpretasi, batas domain, dan verifikasi

Jika data memberi nol, logaritma nilai itu tidak terdefinisi. Jika data memberi nilai negatif, model positif murni tidak sesuai. Kadang-kadang kita dapat menggeser garis dasar yang diketahui. Namun, memilih garis dasar hanya agar angka menjadi positif merupakan asumsi model baru.

Dua prosedur harus dibedakan:

- **Interpolasi** memperkirakan nilai di antara waktu pengamatan. Kata ini mengandung gagasan memasukkan sesuatu di antara titik yang sudah diketahui.
- **Ekstrapolasi** memperkirakan nilai di luar interval pengamatan. Awalan *extra-* berarti di luar.

Ekstrapolasi dapat menyimpang jauh jika parameter berubah. Model eksponensial tak terbatas pada pertumbuhan misalnya tidak memperhitungkan keterbatasan ruang atau sumber daya.

Sumber R3 memberi contoh model peluruhan pada pendinginan, muatan, redaman amplitudo, transmisi dan tekanan. Kita tidak mengasumsikan bahwa data sebenarnya selalu eksponensial, atau bahwa satu parameter berlaku dalam segala kondisi. Dalam bab ini model ideal selalu dinyatakan sebelum aljabar dilakukan.

## 7. Latihan bertahap

Kerjakan tanpa mencari pembahasan terlebih dahulu. Nyatakan satuan waktu dan apakah model diskret atau interpolasi kontinu.

### A. Selisih, faktor dan satuan

1. Bandingkan model awal 80 dengan tambahan 16 tetap dan model awal 80 dengan tambahan 20% tiap periode. Hitung tiga nilai pertama setelah awal.
2. Untuk barisan 30, 42, 54, 66, tentukan apakah selisih tetap atau rasio tetap. Tuliskan rumus.
3. Untuk 64, 48, 36, 27, tentukan faktor dan persentase peluruhan.
4. Suatu besaran naik 25%, kemudian turun 25%. Berapa persentase perubahan total?
5. Naik 60%. Berapa faktor dan persentase penurunan yang mengembalikan nilai asli?
6. Faktor per empat jam adalah 16. Tentukan faktor per jam pada interpolasi eksponensial.
7. Nilai awal 90 dan faktor 3 per 6 hari. Tulis fungsi waktu dalam hari; hitung nilai pada hari 12 dan 3.
8. Jelaskan perbedaan rumus $200(0.5)^t$ dengan $200(0.5)^{t/8}$ bila t adalah waktu dalam jam.
9. Nilai awal 50 dan rasio per langkah 1,04. Apakah selisih dari langkah pertama dan kedua sama? Hitung keduanya.
10. Diberi $Y_0=12$, $Y_{n+1}=0.8Y_n$. Buktikan dengan induksi bentuk eksplisit.

### B. Pertumbuhan majemuk dan model waktu

11. Dua indeks awal 200. Satu bertambah sederhana 10% dari nilai awal per periode, satu lagi tumbuh majemuk 10%. Temukan nilai setelah tiga periode.
12. Indeks awal 500, tingkat nominal per tahun 0,08, dibagi dua periode. Hitung nilai setelah setahun dan tingkat efektif.
13. Tingkat nominal 0,16 dibagi empat periode. Tentukan tingkat efektif dengan bentuk eksak dan perkiraan.
14. Tulis bentuk $C_m(t)$ untuk indeks awal 300, tingkat nominal 0,09, 12 periode setahun. Kapan pangkatnya merupakan bilangan bulat jika t dalam tahun?
15. Untuk model kontinu dengan indeks awal 120 dan $r=0.05$ per tahun, tulis nilai setelah delapan tahun. Jangan gunakan rumus majemuk diskret.
16. Model memiliki faktor 5 per tiga hari. Tentukan parameter kontinu beserta satuannya.
17. Model memiliki faktor $1/4$ per dua menit. Cari a pada bentuk $Y_0e^{-at}$.
18. Model berawal 200, waktu paruh 6 jam. Tentukan nilai setelah 18 jam, dan tulis bentuk parameter a.
19. Model peluruhan $Y=240e^{-0.3t}$ dengan t dalam detik. Tentukan waktu karakteristik dan waktu paruh.
20. Untuk $Y=15e^{0.08t}$ dengan t dalam menit, tentukan waktu ganda.

### C. Garis dasar dan pembacaan data

21. Suhu awal 90°C, lingkungan 30°C, selisih membagi dua tiap 4 menit. Tulis rumus suhu; hitung suhu pada 8 menit.
22. Model $S(t)=100-75e^{-0.2t}$ dengan t dalam detik. Tentukan nilai awal, garis dasar akhir, serta nilai pada waktu karakteristik.
23. Sebuah besaran dengan nilai dasar 80 memiliki selisih positif awal 60 dan selisih meluruh dengan faktor 1/3 setiap 5 hari. Berapa nilai pada hari ke-10?
24. Untuk $Y(t)=Cq^t$, diketahui $Y(1)=24$ dan $Y(3)=96$. Tentukan C dan q.
25. Diketahui $Y(2)=80$ dan $Y(5)=10$ pada model positif. Tentukan q, C, dan waktu paruh dalam satuan waktu.
26. Diketahui $Y(0)=4$ dan $Y(6)=108$. Tentukan faktor per dua jam dan parameter k jika t dalam jam.
27. Model eksponensial positif melewati titik $(4,81)$ dan $(8,9)$. Tulis model yang dipusatkan di t=4.
28. Diberikan data 32,16,8,4 pada empat waktu berurutan berjarak 2 jam. Hitung rasio dan parameter kontinu.
29. Diberikan data 20,41,82,160 pada waktu 0,1,2,3. Uji apakah semua rasio tepat sama; hitung residu terhadap model $20\cdot2^t$.
30. Tiga nilai positif pada jam 0,1,2 ialah 5,15,45. Gunakan dua titik pertama untuk menaksir model lalu uji pada titik ketiga.

### D. Logaritma, keputusan, dan batasan

31. Jika $\log_{10}(Y/Y_{\mathrm{ref}})=2-0.3t$, tentukan rasio nilai awal terhadap acuan dan faktor per satuan waktu.
32. Jika $\ln(Y/Y_{\mathrm{ref}})=\ln5+t\ln3$, tulis fungsi asal dan faktor per satuan waktu.
33. Pada grafik dengan logaritma basis 2, dua titik adalah $(1,4)$ dan $(4,1)$. Tentukan kemiringan dan faktor per satuan waktu.
34. Nilai $Y$ berturut-turut 9,27,81 pada t=0,2,4. Apakah grafik $\log_3(Y)$ terhadap t merupakan garis lurus? Tentukan kemiringan dan ordinat awal dengan satuan acuan 1.
35. Dua pengamatan adalah 6 dan 0. Jelaskan mengapa tidak ada model $Cq^t$ dengan $C,q>0$ yang melewati keduanya.
36. Jelaskan mengapa data 10,20 pada t=0,1 belum membuktikan pertumbuhan eksponensial. Berikan model linear dan eksponensial yang cocok.
37. Model diskret memperkirakan 300 individu setelah dua hari. Apakah boleh mengklaim bahwa nilai pada setengah hari sudah terukur? Jelaskan.
38. Jika faktor per jam 2, apakah parameter k dalam satuan per menit sama dengan per jam? Tunjukkan hubungan.
39. Jelaskan perbedaan residu pada nilai biasa dan residu pada logaritma menggunakan observasi 12, prediksi 10.
40. Untuk model $S(t)=L-Dq^t$ dengan $L,D>0$ dan $0<q<1$, apakah logaritma S selalu menghasilkan garis lurus? Tentukan besaran positif yang tepat untuk ditransformasi bila L diketahui.

## 8. Evaluasi penguasaan

Kerjakan kembali tanpa kunci. Gunakan satuan dan nyatakan asumsi yang digunakan.

1. Data 150,180,216 pada tiga periode. Hitung faktor, tingkat persentase dan nilai periode keempat. Bandingkan dengan model selisih tetap dari dua titik pertama.
2. Suatu jumlah meluruh 36% tiap dua jam. Tentukan faktor per jam dalam model kontinu dan nilai setelah enam jam bila nilai awal 125.
3. Nilai indeks 600 dan tingkat nominal 0,12 dibagi tiga periode per tahun. Hitung nilai setahun dan tingkat efektif.
4. Model peluruhan berfaktor $1/9$ per empat hari. Tentukan parameter a, waktu karakteristik dan waktu paruh.
5. Tentukan waktu ganda untuk model berfaktor 8 setiap enam menit.
6. Suhu awal 86°C dan suhu lingkungan 18°C. Selisih meluruh dengan faktor 1/4 setiap enam menit. Temukan nilai pada waktu 3 menit dan 12 menit.
7. Diberi $Y(1)=18$ dan $Y(4)=486$ dari model eksponensial positif. Cari q, C, dan prediksi pada waktu 2.
8. Data 8,17,31,65 pada t=0,1,2,3. Taksir model $8\cdot2^t$ dan hitung residu; apakah ini model yang cocok persis? Apakah telah terbukti optimal?
9. Jika $\log_{10}(Y/Y_{\mathrm{ref}})=1.5-0.2t$, tentukan faktor pada selang lima satuan waktu; jelaskan nilai awal dibandingkan acuan.
10. Nyatakan mengapa model ideal $Y(t)=Y_0e^{kt}$ untuk t kontinu bukan konsekuensi logis dari sekumpulan pengamatan berhingga yang memiliki rasio sama. Berikan fungsi tandingan konkret yang melewati pengamatan $(0,2),(1,4),(2,8)$ tetapi berbeda di antara pengamatan.

## 9. Pembahasan latihan

### A. Selisih, faktor dan satuan

1. Model selisih tetap memberi 96,112,128. Model faktor tetap memberi 96; 115,2; dan 138,24. Keduanya sama pada langkah pertama, lalu berbeda.
2. Selisih 12 tetap; rasio $42/30\ne54/42$. Rumus $Y_n=30+12n$ dengan n mulai dari 0.
3. Rasio $48/64=36/48=27/36=3/4$. Berkurang 25% per langkah.
4. Faktor total $1.25\cdot0.75=0.9375$. Perubahan bersih turun 6,25%.
5. Faktor balik $1/1.6=0.625$. Penurunan 37,5%, sebab $1.6(0.625)=1$.
6. Faktor per jam $16^{1/4}=2$. Empat pengalian dengan 2 memberi 16.
7. $Y(t)=90\cdot3^{t/6}$. Pada hari 12, hasil 810. Pada hari 3, hasil $90\sqrt3$. Nilai hari 3 memerlukan asumsi interpolasi.
8. Rumus pertama mempunyai waktu paruh 1 jam; rumus kedua 8 jam. Pada t=8, nilai pertama $200/256$, kedua 100.
9. Nilai pertama 52, sehingga kenaikan 2. Nilai kedua $52(1.04)=54.08$, sehingga kenaikan kedua 2,08. Faktor tetap, selisih tidak.
10. Bentuk $Y_n=12(0.8)^n$. Pada n=0, hasil 12. Jika benar pada n=k, maka $Y_{k+1}=0.8\cdot12(0.8)^k=12(0.8)^{k+1}$.

### B. Pertumbuhan majemuk dan model waktu

11. Model sederhana: $200(1+3\cdot0.1)=260$. Model majemuk: $200(1.1)^3=266.2$.
12. Faktor per periode 1,04. Setahun: $500(1.04)^2=540.8$. Tingkat efektif $1.04^2-1=0.0816$, yaitu 8,16%.
13. Faktor per periode 1,04. Tingkat efektif $(1.04)^4-1=0.16985856$, atau sekitar 16,985856%.
14. $C_{12}(t)=300(1+0.09/12)^{12t}$. Pada skema diskret tahun nonnegatif, $12t$ harus bilangan bulat tak negatif.
15. $120e^{0.05(8)}=120e^{0.4}$, sekitar 179,019.
16. $e^{3k}=5$ sehingga $k=(\ln5)/3$ per hari.
17. $e^{-2a}=1/4$ memberi $a=(\ln4)/2=\ln2$ per menit.
18. Tiga waktu paruh: $200(1/2)^3=25$. Parameter $a=(\ln2)/6$ per jam.
19. $\tau=1/0.3=10/3$ detik. Waktu paruh $(\ln2)/0.3$ detik.
20. Dari $e^{0.08D}=2$, waktu ganda $D=12.5\ln2$ menit.

### C. Garis dasar dan pembacaan data

21. $T(t)=30+60\cdot2^{-t/4}$. Pada t=8, selisih 15°C, suhu 45°C.
22. $S(0)=25$. Garis mendatar yang didekati adalah 100. Waktu karakteristik 5 detik, dengan nilai $100-75/e$.
23. $Y(t)=80+60(1/3)^{t/5}$. Pada hari 10, hasil $80+60/9=260/3$.
24. Divisi $96/24=q^2=4$ memberi q=2. Lalu $C=24/2=12$.
25. $q^3=10/80=1/8$, jadi q=1/2. $C=80/(1/2)^2=320$. Waktu paruh satu satuan waktu.
26. $q^6=108/4=27$, sehingga faktor dua jam $q^2=3$. Parameter $k=(\ln3)/2$ per jam.
27. $q^4=9/81=1/9$. Karena q positif, $q=1/\sqrt3$. Model $Y(t)=81(1/\sqrt3)^{t-4}$.
28. Rasio per dua jam 1/2. Dengan $k=\ln(1/2)/2$, model $32e^{kt}$ jika pengamatan pertama t=0.
29. Rasio $41/20,2,160/82$ tidak seluruhnya sama. Prediksi 20,40,80,160; residu observasi dikurangi prediksi ialah 0,1,2,0.
30. Dari dua titik pertama, q=3 dan C=5. Prediksi pada t=2 adalah 45, sama dengan pengamatan ketiga. Ini mendukung model untuk tiga data tersebut, tidak membuktikan perilaku pada seluruh waktu.

### D. Logaritma, keputusan, dan batasan

31. $Y/Y_{\mathrm{ref}}=10^2(10^{-0.3})^t$. Rasio awal 100 dan faktor per satuan waktu $10^{-0.3}$.
32. Eksponensial kedua ruas memberi $Y=5Y_{\mathrm{ref}}3^t$. Faktor 3.
33. Kemiringan $(1-4)/(4-1)=-1$. Faktor basis 2 ialah $2^{-1}=1/2$.
34. Nilai log basis 3 adalah 2,3,4. Dengan jarak waktu 2, kemiringan 1/2, ordinat awal 2. Grafik transformasinya garis $z=2+t/2$.
35. Karena q positif, $q^t>0$. Perkalian C positif dengan nilai tersebut selalu positif. Nilai nol tidak bisa dicapai pada waktu real berhingga.
36. Model linear $Y=10+10t$ dan eksponensial $Y=10\cdot2^t$ sama pada 0 dan 1. Pada t=2, nilai masing-masing 30 dan 40. Pengamatan tambahan membedakan model.
37. Tidak. Bentuk kontinu untuk t pecahan merupakan pilihan interpolasi. Ia membutuhkan asumsi yang lebih kuat daripada aturan diskret dan tidak menghasilkan pengamatan baru.
38. Dalam jam, $k_h=\ln2$ per jam. Jika u menyatakan menit, $t=u/60$, sehingga eksponen $k_ht=k_hu/60$. Parameter numerik per menit ialah $(\ln2)/60$.
39. Residu biasa 12-10=2. Residu log ialah $\ln12-\ln10=\ln(12/10)=\ln1.2$, yaitu ukuran faktor kesalahan, bukan selisih dua satuan. Gunakan unit acuan sama agar log sah.
40. Tidak selalu; S mempunyai penambahan garis dasar sehingga log S tidak harus berupa garis. Karena $L-S(t)=Dq^t>0$, transformasikan selisih positif itu, dengan unit referensi yang sesuai. Hasilnya garis $\ln(D/Y_{\mathrm{ref}})+t\ln q$.

## 10. Pembahasan evaluasi

1. Rasio $180/150=216/180=1.2$, pertumbuhan 20%. Nilai berikutnya $216(1.2)=259.2$. Model selisih tetap dari dua titik pertama bertambah 30; prediksi periode ketiga 210 dan keempat 240, berbeda.
2. Faktor dua jam $1-0.36=0.64$. Faktor per jam $\sqrt{0.64}=0.8$. Enam jam: $125(0.64)^3=32.768$.
3. Satu periode $1+0.12/3=1.04$. Setahun $600(1.04)^3=674.9184$. Tingkat efektif $1.04^3-1=0.124864$, yaitu 12,4864%.
4. $e^{-4a}=1/9$ sehingga $a=\ln9/4$ per hari. $\tau=4/\ln9$ hari dan $T_{1/2}=4\ln2/\ln9$ hari.
5. Karena $8=2^3$, faktor per dua menit adalah 2. Waktu ganda 2 menit, atau $6\ln2/\ln8=2$.
6. $T(t)=18+68(1/4)^{t/6}$. Pada t=3, selisih 34, suhu 52°C. Pada t=12, selisih $68/16=4.25$, suhu 22,25°C.
7. $q^3=486/18=27$, jadi q=3 dan C=6. Prediksi pada t=2 adalah 54.
8. Prediksi 8,16,32,64. Residu 0,1,-1,1. Model tidak cocok eksak dan belum terbukti optimal; kriteria optimasi dan perbandingan dengan kandidat lain belum diterapkan.
9. Perubahan log selama lima satuan waktu adalah $-0.2(5)=-1$. Faktor $10^{-1}=1/10$. Nilai awal $10^{1.5}Y_{\mathrm{ref}}$.
10. Misalkan $F(t)=2\cdot2^t+ t(t-1)(t-2)$. Suku tambahan nol pada 0,1,2, sehingga F melewati semua titik. Pada t=1/2, suku tambahan $(1/2)(-1/2)(-3/2)=3/8$ taknol. Bahkan pada interval $[0,2]$ F tetap positif: $|t(t-1)(t-2)|=t(2-t)|t-1|\le1$ karena $t(2-t)=1-(t-1)^2\le1$ dan $|t-1|\le1$. Suku utama $2\cdot2^t\ge2$, sehingga $F(t)\ge1$. Contoh ini menunjukkan data berhingga tidak menentukan fungsi unik tanpa asumsi struktural.

## 11. Kredit, audit dan titik berhenti

R1 Serge Lang, *Basic Mathematics*, §13.4 hlm. 333–338 dan §13.5 hlm. 338–343 (PDF 349–359) memberi dasar sifat eksponensial, faktor tetap, model pertumbuhan dan logaritma. R3 Silvanus P. Thompson dengan materi tambahan Martin Gardner, *Calculus Made Easy* (1998), Bab XIV hlm. 150–174 (PDF 157–181), sudah dibaca penuh. Hlm. 150–156 mendasari perbedaan pertumbuhan sederhana dan majemuk, peran jumlah periode dan bentuk limit; hlm. 158–160 memperkenalkan log natural; hlm. 167–174 mengembangkan grafik log, peluruhan, waktu karakteristik serta model dengan garis dasar. Hlm. 161–167 membahas diferensiasi dan ekstremum, yang belum menjadi klaim cakupan bagian ini.

Naskah ini menggunakan contoh baru, parameter yang dinyatakan lengkap, pembuktian rekurensi, verifikasi satuan, serta pemisahan antara model, data dan kesimpulan. Tidak ada klaim bahwa model historis dalam R3 berlaku tanpa kondisi fisik yang sesuai.

Sebelum lanjut, pastikan Anda mampu menjelaskan mengapa rasio tetap berbeda dari selisih tetap, mengubah periode waktu, membedakan waktu paruh dari waktu karakteristik, memperkirakan parameter dari dua titik positif, dan menguji residu dengan data tambahan.

[Kembali ke peta Precalculus](README.md).
