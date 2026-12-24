# Bab 4.3 D — Persamaan kuadrat dalam model dan aplikasi

**Prasyarat:** Bab 4.2 B (lima langkah model), 4.3 A–C (persamaan kuadrat).

## 1. Dari angka menuju relasi, lalu kembali ke kenyataan

Tidak semua proses berbentuk kuadrat; soal berikut memberi model yang diasumsikan atau relasi geometris yang dapat diturunkan. Besaran masukan, parameter, satuan dan batas konteks harus dicatat sebelum menghitung. Gunakan lima langkah: definisikan peubah; bangun persamaan; selesaikan; cek aljabar dan konteks asli; simpulkan. 

Jika fungsi nilai target memiliki dua solusi, keduanya patut diperiksa. Jangan rutin menolak negatif: waktu masa depan atau panjang negatif tidak sah, tetapi integer negatif dapat sah. **Model** (dari Latin *modulus*, ukuran kecil) ialah representasi yang menyederhanakan sistem. **Empirical** (empiris), berakar pada Yunani *empeiria*, pengalaman: model hasil pengamatan perlu dukungan data. Kita tidak mengklaim angka hipotetis di sini adalah prediksi dunia nyata.

## 2. Nilai target: penjualan, populasi dan gerak

### 2.1 Penjualan dengan dua harga matematika

Anggap sebuah toko mempunyai model hipotetis $N(p)=40p-p^2$, dengan $p$ harga dalam satuan uang dan $N$ jumlah unit terjual. Untuk $N=300$:

1. $p\ge0$ dan model hanya digunakan bila $N\ge0$, jadi $0\le p\le40$.
2. $300=40p-p^2$.
3. $p^2-40p+300=(p-10)(p-30)=0$.
4. Cek $400-100=300$ dan $1200-900=300$.
5. Kedua harga 10 dan 30 memenuhi model.

Kedua solusi bukan berarti kita telah menentukan harga optimal; biaya, pendapatan dan validitas kurva belum diketahui. Perhatikan model ini tidak monoton pada interval; $N=400-(p-20)^2$ punya maksimum 400 pada $p=20$ sehingga target 420 mustahil. Model penjualan bisa memberi taksiran bukan hitungan integer tepat; konteks soal menyatakan nilai eksak. 

### 2.2 Populasi sekarang atau pada dua waktu

Misal suatu perkiraan hipotetis $P(t)=t^2-20t+5050$, waktu $t$ tahun sejak hari ini; domain $t\ge0$ dalam rentang model yang diizinkan.

Sekarang ($t=0$), $P=5050$. Kapan $P=4975$? Persamaan $t^2-20t+75=0=(t-5)(t-15)$, sehingga 5 dan 15 tahun. Cek substitusi 25−100+5050=4975, 225−300+5050=4975. Jika target 4900, bentuk $(t-10)^2+4950$ menunjukkan target di bawah minimum; tidak ada waktu yang memenuhi. Jangan mengekstrapolasi tanpa batas di luar periode asumsi.

### 2.3 Gerak vertikal ideal

**Velocity** (kecepatan), dari Latin *velocitas*, laju cepat, di sini besaran bertanda. Model ideal tinggi dalam kaki, waktu detik, percepatan gravitasi mendekati $-32$ kaki/detik² dan tanpa hambatan udara:

```math
h(t)=h_0+v_0t-16t^2.
```

Koefisien −16 adalah separuh percepatan dalam unit tersebut, bukan konstanta yang sama untuk meter. Model SI mendekati $-4.9t^2$ dalam meter. 

Contoh bola dengan $h(t)=64+48t-16t^2$. Tinggi awal 64 kaki; pada $t=1$, $h=96$ kaki. Tanah berarti $h=0$, bukan $t=0$: $t^2-3t-4=0=(t-4)(t+1)$, calon 4 dan −1. Domain $t\ge0$ memilih 4 detik. Cek $64+192-256=0$. Model sebelum menabrak tanah berlaku $0\le t\le4$; jangan memasukkan $t=5$ sebagai „tinggi negatif” setelah tumbukan tanpa model baru.

Benda jatuh tanpa kecepatan awal dari 100 kaki dalam model $h=100-16t^2$: tinggi awal 100; $t^2=25/4$, waktu $t=5/2$ detik. Akar −5/2 adalah waktu sebelum awal, bukan waktu jatuh yang diminta. Ini latihan membaca formula, bukan eksperimen fisik yang disarankan.

## 3. Dimensi geometri: hasil kali, bukan jumlah

### 3.1 Persegi panjang dengan relasi linear

Lebar $w>0$, panjang $3w+2$ cm, luas 65 cm². Persamaan $w(3w+2)=65$, atau $3w^2+2w-65=0$. Gunakan formula $\Delta=4+780=784$, akar $(-2\pm28)/6$: $13/3$ atau −5. Hanya $13/3$ sah. Panjang $3(13/3)+2=15$ cm; cek luas $(13/3)15=65$. Faktorisasi integer dapat ditemukan $(3w-13)(w+5)=0$; pendekatan apa pun sah.

Jika panjang adalah $2/5$ lebar, luas 18 m², $w(2w/5)=18$ memberi $w^2=45$, lebar $3\sqrt5$, panjang $6\sqrt5/5$ m. Istilah panjang/lebar mengikuti definisi soal, tidak selalu panjang harus lebih besar pada kasus abstrak. Keduanya positif dan hasil kali 18; akar negatif ditolak karena ukuran.

### 3.2 Segitiga, tinggi dan alas

Luas $A=bh/2$ dengan tinggi tegak lurus alas (bukan sisi miring). Misal alas 4 cm lebih besar dari tinggi dan luas 48 cm². Tetapkan $h>0$, $b=h+4$. Maka $h(h+4)/2=48$, $h^2+4h-96=(h-8)(h+12)=0$. Tinggi 8 cm, alas 12 cm. Cek $12\cdot8/2=48$. Relasi alas $2h+1$ juga menghasilkan kuadrat, namun akar positif bisa irasional. Jangan menganggap ketiga sisi diketahui dari alas dan tinggi saja.

## 4. Integer berurutan dan kondisi diskret

Dua integer berurutan ditulis $n,n+1$. Jika produknya 132, $n^2+n-132=(n-11)(n+12)=0$. Pasangan $(11,12)$ dan $(-12,-11)$ sama-sama benar. Jika soal meminta dua integer negatif, pilih hanya pasangan kedua. Kesalahan tanda pada faktorisasi contoh sumber 10.52 ditangani dengan perkalian balik; akar −13 dalam sumber tidak mungkin berasal dari faktor $x-13$.

Integer ganjil berurutan beda 2, sama untuk genap. Contoh produk 99 dari dua ganjil: $n(n+2)=99$, akar 9 dan −11, pasangan 9,11 dan −11,−9. Cek paritas. Jika produk dua genap diminta 80, $n^2+2n-80=(n-8)(n+10)$, pasangan 8,10 dan −10,−8. Jika akar bukan integer atau salah paritas, tolak.

Untuk bahasa: „Tambahkan 5 pada integer, kalikan hasilnya dengan 2, lalu kalikan dengan integer semula; hasil 28”. Persamaan $2n(n+5)=28$, $n^2+5n-14=(n-2)(n+7)=0$, $n=2,-7$. Jika bahasa berubah menjadi „tambah 5 setelah mengalikan dengan 2”, modelnya bukan bentuk yang sama. 

Contoh „enam ditambahkan pada lima kali integer, lalu dikali integer, menghasilkan −1” memiliki struktur $n(5n+6)=-1$, faktor $(5n+1)(n+1)=0$. Akar −1 dan −1/5; hanya −1 integer. Bila diskriminan nol, satu akar; nilai diskret bukan alasan memaksa calon kedua.

## 5. Kotak terbuka dari kertas persegi

Ambil karton persegi sisi $s$. Potong persegi sisi $k$ dari setiap sudut dan lipat empat sisi ke atas. Tinggi kotak $k$, alas persegi sisi $s-2k$ **karena satu potongan tiap ujung**, dan syarat $k>0,s>2k$. 

```text
             s
       +---+-------+---+
       | k |       | k |
       +---+-------+---+
       |   | alas  |   | s
       |   |s-2k   |   |
       +---+-------+---+
       | k |       | k |
       +---+-------+---+
```

Volume ideal $V=k(s-2k)^2$. Misalkan $k=3$ cm dan target $V=75$ cm³. 

```math
3(s-6)^2=75\Longleftrightarrow(s-6)^2=25.
```

Akar $s=6\pm5$, yaitu 11 atau 1. Karena $s>6$, hanya 11 cm. Cek alas $5\times5$, tinggi 3, volume 75. Target 20 cm³ dengan potongan 2 cm memberi $s=4+\sqrt{10}$ cm, menolak $4-\sqrt{10}$ karena alas negatif. Ketebalan material dan lipatan tidak diperhitungkan. Jika target volume 0, tidak ada kotak berukuran positif dengan $k>0,s>2k$.

## 6. Model konsentrasi hipotetis dan waktu

Misalkan sebuah model hipotetis konsentrasi suatu penanda inert di udara adalah $A(t)=0.4t^2+0.2t+2.0$ ppm (*parts per million*, bagian per sejuta), $t\ge0$ tahun. Saat ini $A(0)=2.0$ ppm. Untuk $A=5$:

```math
0.4t^2+0.2t-3=0,
```

kalikan 10: $4t^2+2t-30=0$, atau $2t^2+t-15=(2t-5)(t+3)=0$. Waktu positif 2.5 tahun, negatif −3 ditolak. Cek $0.4(6.25)+0.2(2.5)+2=5$. 

Untuk target 4, ambil rumus kuadrat pada $2t^2+t-10=0$ dengan akar $(-1+\sqrt{81})/4=2$ sebenarnya juga rasional. Untuk target 4.3, persamaan $4t^2+2t-23=0$, akar positif $(-1+\sqrt{93})/4\approx2.16$ tahun; ke persepuluh 2.2. Jangan membulatkan sebelum menentukan akar. Angka ini hanya data hipotetis matematika, bukan prakiraan mutu udara, ambang keselamatan, atau saran kesehatan.

## 7. Jalur mengelilingi bangun persegi panjang

Kolam panjang 18 m, lebar 10 m; jalur seragam lebar $w\ge0$ di luar semua sisi. Panjang total $18+2w$, lebar total $10+2w$. Luas jalur adalah luas total **dikurangi kolam**:

```math
J=(18+2w)(10+2w)-180=4w^2+56w.
```

Jika jalur saja 192 m², persamaan $w^2+14w-48=0$, akar $(-14\pm\sqrt{388})/2=-7\pm\sqrt{97}$. Pilih $w=-7+\sqrt{97}\approx2.85$ m; cek luas dengan bentuk eksak. Jika yang diberi luas total 240 m², persamaan berbeda: $(18+2w)(10+2w)=240$, jadi $w^2+14w-15=(w-1)(w+15)=0$. Lebar 1 m; cek total $20\cdot12=240$, jalur 60 m². Jangan menambah 2w sekali saja; setiap dimensi bertambah pada dua ujungnya. 

Jika luas jalur negatif, tidak ada lebar nonnegatif yang memenuhi. Jika nol, $w=0$ hanyalah batas tanpa jalur.

## 8. Model waktu dua peristiwa: contoh geometri astronomi

Sumber memuat persamaan untuk jarak pusat cakram dan radius kontak model gerhana. Mari turunkan bentuk aljabarnya secara umum tanpa mengklaim prediksi astronomi nyata:

```math
(a+bt)^2+(c+dt)^2=(e+ft)^2.
```

Sisi kiri dapat menggambarkan kuadrat jarak relatif dua pusat pada bidang jika koordinatnya affine dalam waktu. Sisi kanan kuadrat jarak ambang; ambang fisik perlu $e+ft\ge0$. Ekspansi memberi

```math
(b^2+d^2-f^2)t^2+2(ab+cd-ef)t+(a^2+c^2-e^2)=0.
```

Bila koefisien utama nonnol, gunakan diskriminan. Jika terdapat dua waktu kontak sah $t_1\le t_2$, selang model $t_2-t_1$ memiliki unit waktu yang sama dengan parameter. Jika satu akar, kontak menyinggung dan selang nol di model sederhana; jika tidak ada akar, tidak ada kontak yang diprediksi. Bila koefisien utama nol, gunakan persamaan linear atau identitas; dua akar tidak dijamin. 

Contoh sintetis: posisi relatif $(2t-6,3)$, ambang 5 (satu unit panjang konsisten). Maka $(2t-6)^2+9=25$, $(2t-6)^2=16$, $2t-6=\pm4$, $t=1,5$. Selang 4 satuan waktu. Di antara keduanya, kiri tidak melebihi 25; sebelum dan sesudah, lebih besar.

Contoh kedua dengan ambang bergerak: $(t-3)^2+(t+1)^2=(t+4)^2$, memberi $t^2-12t-6=0$ dan $t=6\pm\sqrt{42}$. Waktu kecil sekitar −0.48, boleh berarti sebelum epoch acuan jika model mengizinkan waktu negatif; ambang $t+4>0$ pada kedua akar.

Selang $2\sqrt{42}$ unit. Model nyata memerlukan geometri, orbit, sistem waktu dan kalibrasi; angka sumber sejarah tidak direproduksi, durasi fisik tidak diklaim tanpa unit.

## 9. Lima review

- $\frac{2x+7}{(x+3)(x-1)}+\frac{x+2}{(x-1)(x-2)}=\frac{3x^2+8x-8}{(x+3)(x-1)(x-2)}$, $x\ne-3,1,2$.
- $\frac1{x-2}+\frac2{x+3}=\frac{3x-1}{(x-2)(x+3)}$; kalikan LCD, kiri $(x+3)+2(x-2)=3x-1$, identitas untuk $x\ne2,-3$. Jika bentuk kanan berubah menjadi $3x-2$, kontradiksi. Untuk kandidat semu, $\frac{x^2-9}{x-3}=4$ memberi kandidat 3 dan 1, hanya 1 sah.
- Dua inlet sendiri 72 dan 48 detik: laju $1/72+1/48=5/144$, waktu $144/5$ detik.
- $12x^2-7x-3=0$ memberi $x=(7\pm\sqrt{193})/24$.
- $5x^2-2x=0$ memberi $0,2/5$.

Kredit: R2 Ellis–Burzynski §10.7 hlm. 763–774; jawaban 805–806. Enam kelompok aplikasi, semua ragam model termasuk penjualan/populasi/gerak/dimensi/integer/karton/lingkungan/jalur dan persamaan astronomi diaudit. Data seluruh contoh di sini baru dan hipotetis; bukti aljabar dipisahkan dari validitas empiris.

## 10. Latihan bertingkat (109 soal)

Untuk semua model tulis lima langkah, unit, domain dan asumsi. Kelompok latihan: penjualan/populasi/gerak, dimensi, integer, kotak, konsentrasi, jalur dan waktu kontak, lalu review. Bila calon negatif, jangan menolaknya tanpa alasan konteks.

1. Model hipotetis penjualan $N(p)=17p-p^2$, $0\le p\le 17$. Harga untuk $N=60$?

2. Model hipotetis penjualan $N(p)=19p-p^2$, $0\le p\le 19$. Harga untuk $N=78$?

3. Model hipotetis penjualan $N(p)=21p-p^2$, $0\le p\le 21$. Harga untuk $N=98$?

4. Model hipotetis penjualan $N(p)=23p-p^2$, $0\le p\le 23$. Harga untuk $N=120$?

5. Model hipotetis penjualan $N(p)=25p-p^2$, $0\le p\le 25$. Harga untuk $N=144$?

6. Model hipotetis penjualan $N(p)=27p-p^2$, $0\le p\le 27$. Harga untuk $N=170$?

7. Model hipotetis penjualan $N(p)=29p-p^2$, $0\le p\le 29$. Harga untuk $N=198$?

8. Model hipotetis penjualan $N(p)=31p-p^2$, $0\le p\le 31$. Harga untuk $N=228$?

9. Populasi model $P(t)=t^2-13t+1931$. Sekarang berapa, dan kapan $P=1901$?

10. Populasi model $P(t)=t^2-15t+2062$. Sekarang berapa, dan kapan $P=2018$?

11. Populasi model $P(t)=t^2-17t+2193$. Sekarang berapa, dan kapan $P=2133$?

12. Populasi model $P(t)=t^2-19t+2324$. Sekarang berapa, dan kapan $P=2246$?

13. Populasi model $P(t)=t^2-21t+2455$. Sekarang berapa, dan kapan $P=2357$?

14. Populasi model $P(t)=t^2-23t+2586$. Sekarang berapa, dan kapan $P=2466$?

15. Populasi model $P(t)=t^2-25t+2717$. Sekarang berapa, dan kapan $P=2573$?

16. Populasi model $P(t)=t^2-27t+2848$. Sekarang berapa, dan kapan $P=2678$?

17. Gerak vertikal ideal $h(t)=- 16 t^{2} + 16 t + 96$ kaki, t detik. Tentukan tinggi awal, tinggi pada 1 detik dan waktu menyentuh tanah.

18. Gerak vertikal ideal $h(t)=- 16 t^{2} + 16 t + 192$ kaki, t detik. Tentukan tinggi awal, tinggi pada 1 detik dan waktu menyentuh tanah.

19. Gerak vertikal ideal $h(t)=- 16 t^{2} + 64 t + 80$ kaki, t detik. Tentukan tinggi awal, tinggi pada 1 detik dan waktu menyentuh tanah.

20. Gerak vertikal ideal $h(t)=- 16 t^{2} + 64 t + 192$ kaki, t detik. Tentukan tinggi awal, tinggi pada 1 detik dan waktu menyentuh tanah.

21. Gerak vertikal ideal $h(t)=- 16 t^{2} + 64 t + 336$ kaki, t detik. Tentukan tinggi awal, tinggi pada 1 detik dan waktu menyentuh tanah.

22. Gerak vertikal ideal $h(t)=- 16 t^{2} + 112 t + 128$ kaki, t detik. Tentukan tinggi awal, tinggi pada 1 detik dan waktu menyentuh tanah.

23. Gerak vertikal ideal $h(t)=- 16 t^{2} + 112 t + 288$ kaki, t detik. Tentukan tinggi awal, tinggi pada 1 detik dan waktu menyentuh tanah.

24. Gerak vertikal ideal $h(t)=- 16 t^{2} + 112 t + 480$ kaki, t detik. Tentukan tinggi awal, tinggi pada 1 detik dan waktu menyentuh tanah.

25. Lebar $w>0$, panjang $3w+2$ cm, luas 33 cm². Cari dimensi.

26. Lebar $w>0$, panjang $4w+3$ cm, luas 76 cm². Cari dimensi.

27. Lebar $w>0$, panjang $2w+4$ cm, luas 70 cm². Cari dimensi.

28. Lebar $w>0$, panjang $3w+1$ cm, luas 114 cm². Cari dimensi.

29. Lebar $w>0$, panjang $4w+2$ cm, luas 210 cm². Cari dimensi.

30. Lebar $w>0$, panjang $2w+3$ cm, luas 152 cm². Cari dimensi.

31. Lebar $w>0$, panjang $3w+4$ cm, luas 279 cm². Cari dimensi.

32. Lebar $w>0$, panjang $4w+1$ cm, luas 410 cm². Cari dimensi.

33. Panjang persegi panjang $\frac{1}{3}$ kali lebar, luas 12 m². Cari panjang dan lebar.

34. Panjang persegi panjang $\frac{3}{7}$ kali lebar, luas 17 m². Cari panjang dan lebar.

35. Panjang persegi panjang $\frac{1}{2}$ kali lebar, luas 22 m². Cari panjang dan lebar.

36. Panjang persegi panjang $\frac{1}{9}$ kali lebar, luas 27 m². Cari panjang dan lebar.

37. Panjang persegi panjang $\frac{2}{5}$ kali lebar, luas 32 m². Cari panjang dan lebar.

38. Panjang persegi panjang $\frac{1}{2}$ kali lebar, luas 37 m². Cari panjang dan lebar.

39. Alas segitiga $2h+3$ cm, luas $22$ cm². Cari tinggi $h$ dan alas.

40. Alas segitiga $3h+4$ cm, luas $\frac{95}{2}$ cm². Cari tinggi $h$ dan alas.

41. Alas segitiga $1h+5$ cm, luas $33$ cm². Cari tinggi $h$ dan alas.

42. Alas segitiga $2h+2$ cm, luas $56$ cm². Cari tinggi $h$ dan alas.

43. Alas segitiga $3h+3$ cm, luas $108$ cm². Cari tinggi $h$ dan alas.

44. Alas segitiga $1h+4$ cm, luas $\frac{117}{2}$ cm². Cari tinggi $h$ dan alas.

45. Alas segitiga $2h+5$ cm, luas $125$ cm². Cari tinggi $h$ dan alas.

46. Alas segitiga $3h+2$ cm, luas $\frac{385}{2}$ cm². Cari tinggi $h$ dan alas.

47. Produk dua ganjil berurutan adalah 15. Cari kedua kemungkinan pasangan.

48. Produk dua genap berurutan adalah 24. Cari kedua kemungkinan pasangan.

49. Produk dua integer berurutan adalah 30. Cari kedua kemungkinan pasangan.

50. Produk dua ganjil berurutan adalah 99. Cari kedua kemungkinan pasangan.

51. Produk dua genap berurutan adalah 120. Cari kedua kemungkinan pasangan.

52. Produk dua integer berurutan adalah 72. Cari kedua kemungkinan pasangan.

53. Produk dua ganjil berurutan adalah 255. Cari kedua kemungkinan pasangan.

54. Produk dua genap berurutan adalah 288. Cari kedua kemungkinan pasangan.

55. Produk dua integer berurutan adalah 132. Cari kedua kemungkinan pasangan.

56. Produk dua ganjil berurutan adalah 483. Cari kedua kemungkinan pasangan.

57. Produk dua genap berurutan adalah 528. Cari kedua kemungkinan pasangan.

58. Produk dua integer berurutan adalah 210. Cari kedua kemungkinan pasangan.

59. Tambahkan 4 pada suatu integer, kalikan hasilnya dengan 3, lalu kalikan dengan integer awal; hasil 36. Cari integer.

60. Tambahkan 5 pada suatu integer, kalikan hasilnya dengan 4, lalu kalikan dengan integer awal; hasil 96. Cari integer.

61. Tambahkan 6 pada suatu integer, kalikan hasilnya dengan 5, lalu kalikan dengan integer awal; hasil 200. Cari integer.

62. Tambahkan 7 pada suatu integer, kalikan hasilnya dengan 2, lalu kalikan dengan integer awal; hasil 120. Cari integer.

63. Tambahkan 3 pada suatu integer, kalikan hasilnya dengan 3, lalu kalikan dengan integer awal; hasil 162. Cari integer.

64. Tambahkan 4 pada suatu integer, kalikan hasilnya dengan 4, lalu kalikan dengan integer awal; hasil 308. Cari integer.

65. Tambahkan 5 pada suatu integer, kalikan hasilnya dengan 5, lalu kalikan dengan integer awal; hasil 520. Cari integer.

66. Tambahkan 6 pada suatu integer, kalikan hasilnya dengan 2, lalu kalikan dengan integer awal; hasil 270. Cari integer.

67. Karton persegi dipotong sudut sisi 2 cm. Volume kotak terbuka target 20 cm³. Cari sisi awal.

68. Karton persegi dipotong sudut sisi 3 cm. Volume kotak terbuka target 23 cm³. Cari sisi awal.

69. Karton persegi dipotong sudut sisi 4 cm. Volume kotak terbuka target 26 cm³. Cari sisi awal.

70. Karton persegi dipotong sudut sisi 5 cm. Volume kotak terbuka target 29 cm³. Cari sisi awal.

71. Karton persegi dipotong sudut sisi 1 cm. Volume kotak terbuka target 32 cm³. Cari sisi awal.

72. Karton persegi dipotong sudut sisi 2 cm. Volume kotak terbuka target 35 cm³. Cari sisi awal.

73. Karton persegi dipotong sudut sisi 3 cm. Volume kotak terbuka target 38 cm³. Cari sisi awal.

74. Karton persegi dipotong sudut sisi 4 cm. Volume kotak terbuka target 41 cm³. Cari sisi awal.

75. Konsentrasi model hipotetis $A(t)=\frac{1}{5}t^2+\frac{1}{5}t+\frac{21}{10}$ ppm. Nilai sekarang dan kapan menjadi $\frac{29}{10}$ ppm? Bulatkan persepuluh.

76. Konsentrasi model hipotetis $A(t)=\frac{3}{10}t^2+\frac{3}{10}t+\frac{11}{5}$ ppm. Nilai sekarang dan kapan menjadi $\frac{16}{5}$ ppm? Bulatkan persepuluh.

77. Konsentrasi model hipotetis $A(t)=\frac{2}{5}t^2+\frac{2}{5}t+\frac{23}{10}$ ppm. Nilai sekarang dan kapan menjadi $\frac{7}{2}$ ppm? Bulatkan persepuluh.

78. Konsentrasi model hipotetis $A(t)=\frac{1}{10}t^2+\frac{1}{2}t+\frac{12}{5}$ ppm. Nilai sekarang dan kapan menjadi $\frac{19}{5}$ ppm? Bulatkan persepuluh.

79. Konsentrasi model hipotetis $A(t)=\frac{1}{5}t^2+\frac{1}{10}t+\frac{5}{2}$ ppm. Nilai sekarang dan kapan menjadi $\frac{41}{10}$ ppm? Bulatkan persepuluh.

80. Konsentrasi model hipotetis $A(t)=\frac{3}{10}t^2+\frac{1}{5}t+\frac{13}{5}$ ppm. Nilai sekarang dan kapan menjadi $\frac{22}{5}$ ppm? Bulatkan persepuluh.

81. Konsentrasi model hipotetis $A(t)=\frac{2}{5}t^2+\frac{3}{10}t+\frac{27}{10}$ ppm. Nilai sekarang dan kapan menjadi $\frac{47}{10}$ ppm? Bulatkan persepuluh.

82. Konsentrasi model hipotetis $A(t)=\frac{1}{10}t^2+\frac{2}{5}t+\frac{14}{5}$ ppm. Nilai sekarang dan kapan menjadi $5$ ppm? Bulatkan persepuluh.

83. Kolam 11 × 4 m, jalur seragam di luar; luas total kolam dan jalur 120 m². Cari lebar jalur.

84. Kolam 12 × 5 m, jalur seragam di luar; luas jalur saja 138 m². Cari lebar jalur.

85. Kolam 13 × 6 m, jalur seragam di luar; luas total kolam dan jalur 294 m². Cari lebar jalur.

86. Kolam 14 × 7 m, jalur seragam di luar; luas jalur saja 46 m². Cari lebar jalur.

87. Kolam 15 × 8 m, jalur seragam di luar; luas total kolam dan jalur 228 m². Cari lebar jalur.

88. Kolam 16 × 9 m, jalur seragam di luar; luas jalur saja 186 m². Cari lebar jalur.

89. Kolam 17 × 10 m, jalur seragam di luar; luas total kolam dan jalur 450 m². Cari lebar jalur.

90. Kolam 18 × 11 m, jalur seragam di luar; luas jalur saja 62 m². Cari lebar jalur.

91. Model kontak sintetis $(2t-5)^2+9=25$. Cari waktu kontak dan selang.

92. Model kontak sintetis $(2t-6)^2+16=36$. Cari waktu kontak dan selang.

93. Model kontak sintetis $(2t-7)^2+25=49$. Cari waktu kontak dan selang.

94. Model kontak sintetis $(2t-8)^2+4=16$. Cari waktu kontak dan selang.

95. Model kontak sintetis $(2t-9)^2+9=25$. Cari waktu kontak dan selang.

96. Model kontak sintetis $(2t-10)^2+16=36$. Cari waktu kontak dan selang.

97. Dua integer negatif berurutan mempunyai produk 90.

98. Cari semua integer $n$ sehingga $3(n+4)n=-9$.

99. Cari integer $n$ sehingga $n(4n+7)=-3$.

100. Benda jatuh dari 144 kaki: $h=144-16t^2$. Tinggi awal dan kapan tanah?

101. Model kontak $(1+t)^2+(2t)^2=(3+t)^2$; cari selang dua kontak dan cek ambang.

102. Model kontak $t^2+4=4$. Berapa lama selang di antara akar?

103. Model kontak $t^2+9=4$.

104. Model $(t+2)^2=t^2+12$; apakah tetap kuadrat?

105. Hitung $(x+6)/((x-2)(x+4))+(x+1)/((x-2)(x-3))$.

106. Selesaikan $\frac{2}{x+4}+\frac3{x-2}=\frac{5x+7}{(x+4)(x-2)}$.

107. Dua pipa mengisi tangki dalam 84 dan 126 detik. Waktu bersama?

108. Gunakan formula $8x^2-2x-5=0$.

109. Gunakan formula $7x^2+3x=0$.

## 11. Pembahasan latihan

1. Persamaan $p^2-17p+60=0$; harga $5,12$ keduanya di domain, hasil kali akar 60.

2. Persamaan $p^2-19p+78=0$; harga $6,13$ keduanya di domain, hasil kali akar 78.

3. Persamaan $p^2-21p+98=0$; harga $7,14$ keduanya di domain, hasil kali akar 98.

4. Persamaan $p^2-23p+120=0$; harga $8,15$ keduanya di domain, hasil kali akar 120.

5. Persamaan $p^2-25p+144=0$; harga $9,16$ keduanya di domain, hasil kali akar 144.

6. Persamaan $p^2-27p+170=0$; harga $10,17$ keduanya di domain, hasil kali akar 170.

7. Persamaan $p^2-29p+198=0$; harga $11,18$ keduanya di domain, hasil kali akar 198.

8. Persamaan $p^2-31p+228=0$; harga $12,19$ keduanya di domain, hasil kali akar 228.

9. Sekarang 1931. Persamaan target $t^2-13t+30=0$, waktu 3 dan 10 tahun; keduanya nonnegatif.

10. Sekarang 2062. Persamaan target $t^2-15t+44=0$, waktu 4 dan 11 tahun; keduanya nonnegatif.

11. Sekarang 2193. Persamaan target $t^2-17t+60=0$, waktu 5 dan 12 tahun; keduanya nonnegatif.

12. Sekarang 2324. Persamaan target $t^2-19t+78=0$, waktu 6 dan 13 tahun; keduanya nonnegatif.

13. Sekarang 2455. Persamaan target $t^2-21t+98=0$, waktu 7 dan 14 tahun; keduanya nonnegatif.

14. Sekarang 2586. Persamaan target $t^2-23t+120=0$, waktu 8 dan 15 tahun; keduanya nonnegatif.

15. Sekarang 2717. Persamaan target $t^2-25t+144=0$, waktu 9 dan 16 tahun; keduanya nonnegatif.

16. Sekarang 2848. Persamaan target $t^2-27t+170=0$, waktu 10 dan 17 tahun; keduanya nonnegatif.

17. $h(0)=96$, $h(1)=96$ kaki. Akar waktu 3,-2; pilih 3 detik.

18. $h(0)=192$, $h(1)=192$ kaki. Akar waktu 4,-3; pilih 4 detik.

19. $h(0)=80$, $h(1)=128$ kaki. Akar waktu 5,-1; pilih 5 detik.

20. $h(0)=192$, $h(1)=240$ kaki. Akar waktu 6,-2; pilih 6 detik.

21. $h(0)=336$, $h(1)=384$ kaki. Akar waktu 7,-3; pilih 7 detik.

22. $h(0)=128$, $h(1)=224$ kaki. Akar waktu 8,-1; pilih 8 detik.

23. $h(0)=288$, $h(1)=384$ kaki. Akar waktu 9,-2; pilih 9 detik.

24. $h(0)=480$, $h(1)=576$ kaki. Akar waktu 10,-3; pilih 10 detik.

25. $3w^2+2w-33=0$, akar positif 3, panjang 11 cm; cek hasil kali 33.

26. $4w^2+3w-76=0$, akar positif 4, panjang 19 cm; cek hasil kali 76.

27. $2w^2+4w-70=0$, akar positif 5, panjang 14 cm; cek hasil kali 70.

28. $3w^2+1w-114=0$, akar positif 6, panjang 19 cm; cek hasil kali 114.

29. $4w^2+2w-210=0$, akar positif 7, panjang 30 cm; cek hasil kali 210.

30. $2w^2+3w-152=0$, akar positif 8, panjang 19 cm; cek hasil kali 152.

31. $3w^2+4w-279=0$, akar positif 9, panjang 31 cm; cek hasil kali 279.

32. $4w^2+1w-410=0$, akar positif 10, panjang 41 cm; cek hasil kali 410.

33. $w^2=36$, $w=6$, panjang $2$ m. Tolak akar lebar negatif.

34. $w^2=\frac{119}{3}$, $w=\frac{\sqrt{357}}{3}$, panjang $\frac{\sqrt{357}}{7}$ m. Tolak akar lebar negatif.

35. $w^2=44$, $w=2 \sqrt{11}$, panjang $\sqrt{11}$ m. Tolak akar lebar negatif.

36. $w^2=243$, $w=9 \sqrt{3}$, panjang $\sqrt{3}$ m. Tolak akar lebar negatif.

37. $w^2=80$, $w=4 \sqrt{5}$, panjang $\frac{8 \sqrt{5}}{5}$ m. Tolak akar lebar negatif.

38. $w^2=74$, $w=\sqrt{74}$, panjang $\frac{\sqrt{74}}{2}$ m. Tolak akar lebar negatif.

39. $2h^2+3h-44=0$, tinggi 4 cm, alas 11 cm; cek setengah hasil kali.

40. $3h^2+4h-95=0$, tinggi 5 cm, alas 19 cm; cek setengah hasil kali.

41. $1h^2+5h-66=0$, tinggi 6 cm, alas 11 cm; cek setengah hasil kali.

42. $2h^2+2h-112=0$, tinggi 7 cm, alas 16 cm; cek setengah hasil kali.

43. $3h^2+3h-216=0$, tinggi 8 cm, alas 27 cm; cek setengah hasil kali.

44. $1h^2+4h-117=0$, tinggi 9 cm, alas 13 cm; cek setengah hasil kali.

45. $2h^2+5h-250=0$, tinggi 10 cm, alas 25 cm; cek setengah hasil kali.

46. $3h^2+2h-385=0$, tinggi 11 cm, alas 35 cm; cek setengah hasil kali.

47. Akar kecil 3 dan -5, pasangan (3,5) atau (-5,-3); cek produk dan paritas.

48. Akar kecil 4 dan -6, pasangan (4,6) atau (-6,-4); cek produk dan paritas.

49. Akar kecil 5 dan -6, pasangan (5,6) atau (-6,-5); cek produk dan paritas.

50. Akar kecil 9 dan -11, pasangan (9,11) atau (-11,-9); cek produk dan paritas.

51. Akar kecil 10 dan -12, pasangan (10,12) atau (-12,-10); cek produk dan paritas.

52. Akar kecil 8 dan -9, pasangan (8,9) atau (-9,-8); cek produk dan paritas.

53. Akar kecil 15 dan -17, pasangan (15,17) atau (-17,-15); cek produk dan paritas.

54. Akar kecil 16 dan -18, pasangan (16,18) atau (-18,-16); cek produk dan paritas.

55. Akar kecil 11 dan -12, pasangan (11,12) atau (-12,-11); cek produk dan paritas.

56. Akar kecil 21 dan -23, pasangan (21,23) atau (-23,-21); cek produk dan paritas.

57. Akar kecil 22 dan -24, pasangan (22,24) atau (-24,-22); cek produk dan paritas.

58. Akar kecil 14 dan -15, pasangan (14,15) atau (-15,-14); cek produk dan paritas.

59. Persamaan $3n(n+4)=36$; akar 2,-6, keduanya integer.

60. Persamaan $4n(n+5)=96$; akar 3,-8, keduanya integer.

61. Persamaan $5n(n+6)=200$; akar 4,-10, keduanya integer.

62. Persamaan $2n(n+7)=120$; akar 5,-12, keduanya integer.

63. Persamaan $3n(n+3)=162$; akar 6,-9, keduanya integer.

64. Persamaan $4n(n+4)=308$; akar 7,-11, keduanya integer.

65. Persamaan $5n(n+5)=520$; akar 8,-13, keduanya integer.

66. Persamaan $2n(n+6)=270$; akar 9,-15, keduanya integer.

67. $2(s-4)^2=20$, pilih $s=\sqrt{10} + 4$ cm karena $s>4$.

68. $3(s-6)^2=23$, pilih $s=\frac{\sqrt{69}}{3} + 6$ cm karena $s>6$.

69. $4(s-8)^2=26$, pilih $s=\frac{\sqrt{26}}{2} + 8$ cm karena $s>8$.

70. $5(s-10)^2=29$, pilih $s=\frac{\sqrt{145}}{5} + 10$ cm karena $s>10$.

71. $1(s-2)^2=32$, pilih $s=2 + 4 \sqrt{2}$ cm karena $s>2$.

72. $2(s-4)^2=35$, pilih $s=4 + \frac{\sqrt{70}}{2}$ cm karena $s>4$.

73. $3(s-6)^2=38$, pilih $s=\frac{\sqrt{114}}{3} + 6$ cm karena $s>6$.

74. $4(s-8)^2=41$, pilih $s=\frac{\sqrt{41}}{2} + 8$ cm karena $s>8$.

75. Sekarang $\frac{21}{10}$ ppm. Akar sah $- \frac{1}{2} + \frac{\sqrt{17}}{2}$ tahun, sekitar 1.6 tahun; akar negatif di luar domain.

76. Sekarang $\frac{11}{5}$ ppm. Akar sah $- \frac{1}{2} + \frac{\sqrt{129}}{6}$ tahun, sekitar 1.4 tahun; akar negatif di luar domain.

77. Sekarang $\frac{23}{10}$ ppm. Akar sah $- \frac{1}{2} + \frac{\sqrt{13}}{2}$ tahun, sekitar 1.3 tahun; akar negatif di luar domain.

78. Sekarang $\frac{12}{5}$ ppm. Akar sah $2$ tahun, sekitar 2.0 tahun; akar negatif di luar domain.

79. Sekarang $\frac{5}{2}$ ppm. Akar sah $- \frac{1}{4} + \frac{\sqrt{129}}{4}$ tahun, sekitar 2.6 tahun; akar negatif di luar domain.

80. Sekarang $\frac{13}{5}$ ppm. Akar sah $- \frac{1}{3} + \frac{\sqrt{55}}{3}$ tahun, sekitar 2.1 tahun; akar negatif di luar domain.

81. Sekarang $\frac{27}{10}$ ppm. Akar sah $- \frac{3}{8} + \frac{\sqrt{329}}{8}$ tahun, sekitar 1.9 tahun; akar negatif di luar domain.

82. Sekarang $\frac{14}{5}$ ppm. Akar sah $-2 + \sqrt{26}$ tahun, sekitar 3.1 tahun; akar negatif di luar domain.

83. Luas total $( 11+2d)(4+2d)=120$; satu akar positif $d=2$ m. Cek luas target 120.

84. Luas total $( 12+2d)(5+2d)=198$; satu akar positif $d=3$ m. Cek luas target 138.

85. Luas total $( 13+2d)(6+2d)=294$; satu akar positif $d=4$ m. Cek luas target 294.

86. Luas total $( 14+2d)(7+2d)=144$; satu akar positif $d=1$ m. Cek luas target 46.

87. Luas total $( 15+2d)(8+2d)=228$; satu akar positif $d=2$ m. Cek luas target 228.

88. Luas total $( 16+2d)(9+2d)=330$; satu akar positif $d=3$ m. Cek luas target 186.

89. Luas total $( 17+2d)(10+2d)=450$; satu akar positif $d=4$ m. Cek luas target 450.

90. Luas total $( 18+2d)(11+2d)=260$; satu akar positif $d=1$ m. Cek luas target 62.

91. Akar $\frac{1}{2},\frac{9}{2}$, selang $4$ satuan waktu; syarat ambang positif terpenuhi.

92. Akar $3 - \sqrt{5},\sqrt{5} + 3$, selang $2 \sqrt{5}$ satuan waktu; syarat ambang positif terpenuhi.

93. Akar $\frac{7}{2} - \sqrt{6},\sqrt{6} + \frac{7}{2}$, selang $2 \sqrt{6}$ satuan waktu; syarat ambang positif terpenuhi.

94. Akar $4 - \sqrt{3},\sqrt{3} + 4$, selang $2 \sqrt{3}$ satuan waktu; syarat ambang positif terpenuhi.

95. Akar $\frac{5}{2},\frac{13}{2}$, selang $4$ satuan waktu; syarat ambang positif terpenuhi.

96. Akar $5 - \sqrt{5},\sqrt{5} + 5$, selang $2 \sqrt{5}$ satuan waktu; syarat ambang positif terpenuhi.

97. $n(n+1)=90$ memberi $n=9,-10$; hanya pasangan −10,−9 memenuhi negatif.

98. $n^2+4n+3=(n+1)(n+3)=0$; −1,−3.

99. $(4n+3)(n+1)=0$; calon −3/4,−1, hanya −1 integer.

100. 144 kaki, $t=3$ detik, akar −3 bukan waktu sesudah awal.

101. $4t^2-4t-8=0$ memberi $t=-1,2$, ambang $3+t$ positif keduanya. Selang 3 unit.

102. Satu akar 0; dua waktu tidak berbeda, selang 0 pada model tangensi.

103. Tidak ada akar real; model tidak memiliki kontak.

104. Ekspansi $4t+4=12$, linear, $t=2$.

105. $(2x^2+8x-14)/((x-2)(x+4)(x-3))$, $x\ne2,-4,3$.

106. Kalikan LCD: $2x-4+3x+12=5x+7$, yaitu $8=7$, kontradiksi; domain $x\ne-4,2$.

107. $1/84+1/126=5/252$, waktu $252/5$ detik.

108. $\Delta=164$, $x=(1\pm\sqrt{41})/8$.

109. $\Delta=9$, $x=0,-3/7$.

## 12. Evaluasi penguasaan (25 soal)

1. Model $N(p)=28p-p^2$; harga untuk menjual 180 unit?

2. Apakah target 220 mungkin dalam model $28p-p^2$?

3. Model $P(t)=t^2-18t+8000$. Sekarang dan kapan 7928?

4. Bola $h=80+64t-16t^2$. Cari tinggi awal, saat 1 detik, tanah.

5. Benda jatuh $h=196-16t^2$.

6. Lebar $w$, panjang $2w+5$ cm, luas 52.

7. Panjang 3/5 lebar, luas 60.

8. Segitiga alas 5 cm lebih daripada tinggi, luas 33 cm².

9. Dua integer berurutan produk 306.

10. Dua integer ganjil berurutan produk 195.

11. Dua integer genap berurutan produk 224.

12. Integer negatif berurutan produk 56.

13. $n(2n+7)=-3$ dengan $n$ integer.

14. Karton persegi dipotong sudut 4 cm, volume 144 cm³.

15. Karton sisi potong 3 cm, volume 54 cm³.

16. Model udara hipotetis $A=0.5t^2+0.5t+1$. Kapan $A=4$?

17. Model udara hipotetis $A=0.2t^2+0.1t+3$. Sekarang dan kapan 3.8?

18. Kolam 9 × 13 m, jalur luas 104 m². Lebar?

19. Kolam 6 × 12 m, luas total 112 m². Lebar?

20. Kontak model $(3t-9)^2+16=25$. Selang?

21. Jika persamaan kontak punya satu akar, apakah ada dua waktu berbeda?

22. Mengapa model kuadrat gerak tidak dipakai setelah tumbukan?

23. Selesaikan $1/(x-1)+1/(x+2)=(2x+1)/(x^2+x-2)$.

24. Pipa 45 dan 60 detik. Waktu bersama?

25. Selesaikan $4x^2-4x-3=0$.

## 13. Pembahasan evaluasi (buka sesudah selesai)

1. $p^2-28p+180=(p-10)(p-18)=0$; 10 dan 18.

2. Tidak, maksimum $14^2=196$.

3. 8000; $t^2-18t+72=(t-6)(t-12)$; 6 dan 12 tahun.

4. 80 dan 128 kaki; akar $t=5,-1$, pilih 5 detik.

5. 196 kaki awal; $t=7/2$ detik ke tanah.

6. $2w^2+5w-52=(w-4)(2w+13)$; $w=4$, panjang 13 cm.

7. Lebar 10, panjang 6 unit.

8. $h(h+5)=66$ memberi tinggi 6 cm, alas 11 cm.

9. 17,18 atau −18,−17.

10. 13,15 atau −15,−13.

11. 14,16 atau −16,−14.

12. −8,−7.

13. $(2n+1)(n+3)=0$; hanya −3 integer.

14. $4(s-8)^2=144$, $s=8\pm6$, pilih 14 cm.

15. $s=6+3\sqrt2$ cm; akar lain tidak dapat membentuk alas positif.

16. $t^2+t-6=0$, pilih 2 tahun.

17. 3 ppm; $2t^2+t-8=0$, pilih $(-1+\sqrt{65})/4\approx1.8$ tahun.

18. $(9+2d)(13+2d)-117=104$, $d^2+11d-26=(d-2)(d+13)$; 2 m.

19. $(6+2d)(12+2d)=112$, $d^2+9d-10=0$, pilih 1 m.

20. $3t-9=\pm3$, $t=2,4$, selang 2 unit.

21. Tidak; akar ulang berarti selang nol pada model tangensi.

22. Asumsi gerak tanpa kontak tidak berlaku setelah tumbukan; perlu model dinamika baru.

23. Identitas pada $x\ne1,-2$; LCD memberi $(x+2)+(x-1)=2x+1$.

24. $1/45+1/60=7/180$, waktu $180/7$ detik.

25. $\Delta=64$, akar $12/8=3/2$ dan $-4/8=-1/2$.

## 14. Remediasi dan arah berikutnya

Target 22 dari 25. Soal 2,12,13,14,21 dan 22 harus menjelaskan batas atau alasan menerima/menolak kandidat. Kesalahan model diulang dari definisi peubah dan relasi, bukan sekadar formula. Berikutnya grafik kuadrat dan pembacaan titik puncak.
