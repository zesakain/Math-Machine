# Bab 4.5 B — Pemodelan dua peubah: bilangan, nilai, laju, dan campuran

> Prasyarat: Bab 4.5 A. Dalam model, persamaan berasal dari kondisi, bukan dari rumus yang ditemukan tanpa memahami cerita. Satuan dan domain dapat menentukan apakah solusi aljabar bisa dipakai.

## 1. Lima langkah dan dua hubungan

*Model* berakar dari Latin *modulus*, ukuran kecil atau pola. Model matematis mempertahankan aspek tertentu dari keadaan yang diteliti dan mengabaikan yang lain secara eksplisit. *Asumsi* dari Latin *assumere*, mengambil atau menganggap; *validasi* terkait *validus*, kuat atau sah. Pemecahan sistem membuktikan konsekuensi dari asumsi model, bukan membuktikan model itu menggambarkan realitas dengan sempurna.

1. Definisikan dua peubah dengan satuan dan domain. Misalnya \(x\) dan \(y\) banyak tiket (integer tak negatif).
2. Temukan dua hubungan independen. Terjemahkan setiap hubungan menjadi persamaan; samakan satuan.
3. Selesaikan dengan metode yang nyaman (substitusi, penjumlahan).
4. Periksa persamaan **dan konteks**. Solusi negatif untuk volume atau setengah koin tidak dapat dipakai.
5. Jawab pertanyaan dalam kata-kata, dengan satuan dan batas model bila relevan.

Dua peubah tidak selalu perlu. Jika satu dapat segera dinyatakan melalui yang lain, satu peubah dapat cukup; metode sistem lebih terstruktur dan memudahkan pemeriksaan. Tidak boleh menciptakan hubungan kedua bila data kurang. 

## 2. Bilangan: jumlah, selisih, rasio, dan domain

Jumlah dua bilangan 48, yang lebih besar 8 lebih banyak. Definisikan \(x\) kecil, \(y\) besar, keduanya real dan \(x\le y\):

\[
x+y=48,\quad y-x=8.
\]

Jumlahkan kedua baris setelah menulis kedua sebagai \(-x+y=8\): \(2y=56\Rightarrow y=28\), \(x=20\). Cek jumlah 48, selisih 8. 

Jika selisih 15 dan satu tiga kali bilangan lain, pilih \(y=3x\) dan \(y-x=15\); \(2x=15\), \(x=15/2,y=45/2\). Jika soal menuntut integer, data justru tidak layak. Jangan mengubah angka menjadi 7 dan 22 karena keduanya melanggar rasio.

Ungkapan "tiga kali lebih besar" dapat ambigu; gunakan "tiga kali bilangan lain" untuk \(y=3x\), bukan \(y=x+3x\). Bila konteks tidak mengatakan mana yang lebih besar, deklarasikan urutan yang Anda pakai.

Separuh jumlah 21, sepertiga selisih 2: \((x+y)/2=21,\ (y-x)/3=2\). Jadi \(x+y=42,\ y-x=6\); \(x=18,y=24\). Setengah jumlah bukan \(x+y/2\), sehingga kurung sangat penting.

Jumlah 10 dan selisih nol memberi \((5,5)\), tetapi tidak memenuhi permintaan "bilangan genap". Jumlah dan selisih menentukan angka dengan formula

\[
x=(S-D)/2,\qquad y=(S+D)/2
\]

untuk \(D=y-x\). Jika \(S,D\) integer, kedua hasil integer tepat ketika paritas \(S\) dan \(D\) sama.

## 3. Banyak benda dan nilai total

Satu lembar kupon jenis A berharga Rp2.000, jenis B Rp5.000. Total 27 kupon dan nilai Rp96.000. Definisikan \(x,y\in\mathbb Z_{\ge0}\) sebagai jumlah masing-masing. Satuan semua harga rupiah.

\[
x+y=27,\qquad2000x+5000y=96000.
\]

Bagi baris kedua dengan 1000 untuk kemudahan: \(2x+5y=96\). Kurangi \(2(x+y=27)\): \(3y=42\Rightarrow y=14\), \(x=13\). Cek \(13+14=27\), \(26.000+70.000=96.000\). Kesalahan umum adalah menjumlahkan harga satu kupon dengan jumlah kupon; satuan \(2000x\) adalah rupiah, sedangkan \(x\) saja benda.

Formula umum untuk harga \(p,q\) dan jumlah \(N\), nilai total \(V\):

\[
x+y=N,\quad px+qy=V,\quad y=\frac{V-pN}{q-p},\quad x=N-y
\]

dengan \(q\ne p\). Jika \(q>p\), harus \(pN\le V\le qN\) agar hitungan nonnegatif, tetapi itu belum menjamin integer. Misal \(N=10,p=2,q=5,V=24\), \(y=4/3\), tidak layak untuk jumlah benda. Bila \(p=q\), nilai \(V=pN\) berulang dari data pertama sehingga tak menentukan komposisi; bila tidak sama, data kontradiktif.

Model nilai total berlaku pula untuk tiket anak dan dewasa, koin bernilai berbeda, atau dua paket langganan dengan tarif tetap.

**Contoh:** terjual 50 tiket dengan tarif 8 ribu dan 12 ribu rupiah. Penerimaan total 496 ribu rupiah.

$x+y=50,\qquad 8x+12y=496.$

Kurangi delapan kali persamaan jumlah dari persamaan nilai untuk menghilangkan \(x\).

$4y=96,\qquad y=24,\quad x=26.$

Jika hanya jumlah tiket dan kedua tarif diketahui tanpa penerimaan total, satu persamaan \(x+y=50\) tidak cukup untuk menentukan kedua jumlah. R2 latihan 11.116 memberikan jumlah dan dua harga tanpa penerimaan. Kita tidak boleh mengarang data yang hilang.

## 4. Nilai berdasarkan massa/volume, dan laju perjalanan

Untuk campuran dua jenis buah 20 kg, harga Rp18.000/kg dan Rp30.000/kg, nilai total Rp480.000. \(x,y\) kg tak negatif; massa boleh pecahan. \(x+y=20,\ 18x+30y=480\) dalam ribuan rupiah. \(12y=120\Rightarrow y=10,x=10\). Model mengasumsikan harga proporsional ke massa, tanpa biaya lain.

**Contoh perjalanan.** Seseorang berkendara selama 5 jam dengan jarak total 260 km. Pada ruas pertama laju rata-ratanya 80 km/jam; pada ruas kedua 40 km/jam.

Misalkan \(x\) dan \(y\) adalah lama perjalanan pada masing-masing ruas (dalam jam). Jumlahkan waktu dan jarak secara terpisah.

$x+y=5$

$80x+40y=260.$

Kurangi 40 kali persamaan waktu dari persamaan jarak.

$40x=60,\qquad x=1.5.$

$y=5-1.5=3.5.$

Pemeriksaan jaraknya: \(80(1.5)+40(3.5)=120+140=260\) km. Kedua waktu tidak negatif.

Metode satu peubah menghasilkan persamaan yang sama: substitusikan \(y=5-x\) ke persamaan jarak untuk memperoleh \(80x+40(5-x)=260\).

**Epistemologi laju.** Rumus \(d=vt\) berlaku untuk laju rata-rata pada bagian yang dimaksud, bukan bahwa setiap detik kecepatannya konstan. Laju 80 km/jam dikali jam memberi km. Jika dua bagian berlawanan arah, bedakan jarak total dengan perpindahan; soal ini menjumlahkan jarak. Angin atau arus dapat memengaruhi laju efektif; jika laju efektif sudah diketahui, metode sama. Tidak perlu menganggap data angin, arus, suhu, listrik, atau densitas sebagai pengukuran nyata; ini skenario matematika.

**Contoh pesawat.** Dalam model hipotetis, laju 720 dan 480 km/jam pada dua kondisi angin, waktu total 4 jam, jarak 2400 km. Misalkan \(x,y\) masing-masing waktu dalam jam.

$x+y=4,\qquad 720x+480y=2400.$

Eliminasi \(y\):

$240x=480,\qquad x=2,\quad y=2.$

**Contoh perahu.** Laju efektif 18 dan 6 km/jam, waktu total 7 jam, jarak 78 km.

$x+y=7,\qquad 18x+6y=78.$

$12x=36,\qquad x=3,\quad y=4.$

Dalam kedua contoh, yang dipakai adalah laju efektif yang sudah diketahui. Laju terhadap air atau udara tidak selalu sama dengan laju terhadap daratan. Kedua keluarga model dibahas pula dalam R1.

Satu hubungan yang memuat dua peubah memerlukan data tambahan. Perhatikan empat contoh ketika salah satu peubah diketahui:

- **Laju:** \(v=12\) m/detik dan jarak 48 m. Dari \(d=vt\), diperoleh \(t=4\) detik.
- **Densitas:** \(\rho=3\) kg/liter dan massa 9 kg. Dari \(m=\rho V\), diperoleh \(V=3\) liter.
- **Suhu:** \(C=\frac59(F-32)\) dan \(C=20\). Tambahkan 32 setelah mengalikan 20 dengan \(9/5\), sehingga \(F=68\).
- **Listrik ideal:** \(E=IR\), \(I=2\) A dan \(E=12\) V. Karena \(I\ne0\), diperoleh \(R=6\) ohm.

Masing-masing menjadi hubungan linear dalam dua peubah jika pengali atau koefisien lainnya sudah diketahui. Jika kedua faktor seperti \(I\) dan \(R\) tidak diketahui, produknya tidak linear dan memerlukan metode lain.

Latihan R1 1.6 telah dibahas penuh di 4.1; di sini jalur sistem diterapkan pada keluarga masalah praktis dengan dua hubungan.

## 5. Campuran: jumlah dan kuantitas komponen

*Concentration* (konsentrasi) terkait Latin *con-* (bersama), *centrum* (pusat); di sini proporsi komponen yang dimaksud. *Dilusi* dari Latin *diluere*, mengencerkan. Gunakan model abstrak larutan ideal dengan kuantitas aditif dan proporsi diukur dalam basis sama, bukan instruksi mencampur bahan nyata. Jika memakai massa, semua variabel massa dan proporsi massa; jika volume, diasumsikan volume aditif.

Misalkan 80 mL campuran dengan kadar pewarna 25% dibuat dari larutan 10% dan 40%. \(x,y\) mL dari kedua larutan:

\[
x+y=80,\quad 0.10x+0.40y=0.25(80).
\]

Kalikan 100, \(10x+40y=2000\). Kurangkan 10 kali persamaan jumlah: \(30y=1200\Rightarrow y=40,x=40\). Cek kuantitas pewarna \(4+16=20\) mL pada model, 25% dari 80 mL.

![Diagram skematis konservasi komponen, volume dan kadar dua bagian (tidak berskala).](assets/mixture-model.svg)

Secara umum \(p,q,r\) kadar sebagai bilangan antara 0 dan 1, target total \(T>0\):

\[
x+y=T,\quad px+qy=rT.
\]

Jika \(p\ne q\), \(y=T(r-p)/(q-p)\), \(x=T(q-r)/(q-p)\). Bila \(p<q\), kedua volume tidak negatif tepat ketika \(p\le r\le q\). Bukti lain: \(r=(x/T)p+(y/T)q\) adalah rata-rata berbobot; bobot tak negatif dan berjumlah 1.

Karena itu kadar akhir tidak mungkin di luar kedua kadar awal. Jika kadar sama, hanya target sama dapat dicapai dan komposisinya tidak unik.

**Contoh yang tidak layak.** Kita membutuhkan 10 L dengan kadar 35%, tetapi sumber hanya berkadar 10% dan 20%.

$x+y=10,\qquad10x+20y=350.$

Kurangi sepuluh kali persamaan jumlah.

$10y=250,\qquad y=25,\quad x=-15.$

Solusi real ada, tetapi \(x<0\), sehingga tidak memenuhi syarat model campuran. Secara intuitif, mencampur kedua sumber itu tidak mungkin menghasilkan kadar di atas 20%.

Jika sumber 20% diganti dengan 50%, gunakan rumus sebelumnya:

$y=\frac{10(35-10)}{50-10}=\frac{25}{4},\qquad x=\frac{15}{4}.$

Kedua volume kini tidak negatif.

Contoh lain: target 5% dari sumber 12% dan 18% gagal karena target terlalu rendah. Jika sumber 18% diganti dengan 2%, untuk membuat 5 L dibutuhkan sumber 12% sebanyak

$\frac{5(5-2)}{12-2}=1.5\ \mathrm{L}.$

Sisanya 3.5 L berasal dari sumber 2%. Periksa kuantitas komponen:

$0.12(1.5)+0.02(3.5)=0.25,$

yaitu tepat 5% dari 5 L.

## 6. Air murni, penggantian sebagian cairan, kapasitas, penguapan

**Dilusi ke target total.** Butuh 250 mL kadar 12% dari larutan 30% dan pelarut murni (kadar 0%). \(x+y=250,\ 0.30x=0.12(250)=30\Rightarrow x=100,y=150\). Ini model matematika, bukan petunjuk eksperimen.

**Dilusi dari jumlah awal tetap.** Awalnya 120 g campuran 25% komponen; tambah pelarut murni \(x\), total baru \(y\). \(y=120+x,\ 0.15y=0.25(120)\Rightarrow y=200,x=80\) g. Model volume juga mengikuti pola bila aditif. Kadar akhir 0 tidak dapat dicapai dengan penambahan pelarut berhingga jika komponen awal positif.

**Penggantian dengan volume tetap.** Tangki abstrak 12 L berisi larutan merata 30%. Keluarkan \(x\) L dan ganti dengan komponen murni \(x\) L; sisa awal \(y\) L, \(x+y=12\). Target 65% memberi \(1x+0.30y=0.65(12)=7.8\). Kurangi \(0.30(x+y=12)\): \(0.70x=4.2\Rightarrow x=6,y=6\). Cek \(6+1.8=7.8\); syarat \(0\le x\le12\). Ini mengasumsikan campuran awal homogen sebelum pengeluaran; tidak mengklaim dinamika proses.

**Kapasitas.** Wadah maksimum 10 L, awal 4 L kadar 60%; tambah pelarut \(x\) agar kadar 30% pada total \(y\): \(y=4+x,0.30y=2.4\Rightarrow y=8,x=4\), muat. Target 15% memberi \(y=16,x=12\), tidak muat. Kendala kapasitas bukan bagian dari dua persamaan, melainkan syarat solusi fisik model.

**Penguapan ideal.** Campuran 200 g, komponen tak menguap 20% (40 g). Andaikan hanya pelarut hilang, sisa \(y\), kehilangan \(x\): \(x+y=200,0.50y=40\Rightarrow y=80,x=120\). Syarat target setidaknya kadar awal dan sisa massa tidak kurang dari massa komponen. Target 10% memberi \(y=400\), \(x=-200\), tidak sesuai penguapan. Ketika target 100%, model mengatakan semua pelarut hilang; perhitungan ini bukan jaminan proses fisik benar-benar demikian.

## 7. Review dan audit data

- \(x^{n+5}/x^2=x^{n+3}\) bila \(x\ne0\), \(n\) integer dalam aturan ini.
- \((4x+3)^2=16x^2+24x+9\).
- \(\frac{2x-1}{(x-1)(x+2)}-\frac1{x+2}=\frac{x}{(x-1)(x+2)}\), domain \(x\ne1,-2\).
- Substitusi \(y=3x-2,\ 2x+y=8\) memberi \(5x=10\Rightarrow(2,4)\).
- Eliminasi \(\{3x+2y=8,4x-2y=6\}\) memberi \(7x=14,\ y=1\), pasangan \((2,1)\).

Untuk setiap model tulis persamaan serta domain. Solusi matematis boleh tidak layak, data kurang tidak boleh diisi dengan tebakan, satuan harus konsisten dan pernyataan akhir harus menjawab objek yang ditanya. Pada aplikasi perjalanan dan nilai R1, metode satu peubah yang lama ekuivalen dengan mengeliminasi satu baris sistem. Ini menutup jembatan dua peubah dari R1, bukan mengklaim semua model dunia linear.

## 8. Latihan bertingkat (129 soal)

Tuliskan dua hubungan, peubah dan domain; bila masalah kurang data, jangan buat angka baru. Semua contoh kimia/transport adalah model aritmetika hipotetis.

1. **L1.** Jumlah dua bilangan 15, selisih (besar−kecil) 1. Harus integer.
2. **L2.** Separuh jumlah dua bilangan 9 dan sepertiga selisih $\frac{2}{3}$. Temukan keduanya.
3. **L3.** Jumlah dua bilangan 21, selisih (besar−kecil) 3. Temukan keduanya.
4. **L4.** Separuh jumlah dua bilangan 12 dan sepertiga selisih $\frac{4}{3}$. Harus integer.
5. **L5.** Jumlah dua bilangan 27, selisih (besar−kecil) 5. Temukan keduanya.
6. **L6.** Separuh jumlah dua bilangan 15 dan sepertiga selisih 2. Temukan keduanya.
7. **L7.** Jumlah dua bilangan 33, selisih (besar−kecil) 7. Harus integer.
8. **L8.** Separuh jumlah dua bilangan 18 dan sepertiga selisih $\frac{8}{3}$. Temukan keduanya.
9. **L9.** Jumlah dua bilangan 39, selisih (besar−kecil) 1. Temukan keduanya.
10. **L10.** Separuh jumlah dua bilangan 21 dan sepertiga selisih $\frac{2}{3}$. Harus integer.
11. **L11.** Jumlah dua bilangan 45, selisih (besar−kecil) 3. Temukan keduanya.
12. **L12.** Separuh jumlah dua bilangan 24 dan sepertiga selisih $\frac{4}{3}$. Temukan keduanya.
13. **L13.** Jumlah dua bilangan 51, selisih (besar−kecil) 5. Harus integer.
14. **L14.** Separuh jumlah dua bilangan 27 dan sepertiga selisih 2. Temukan keduanya.
15. **L15.** Jumlah dua bilangan 57, selisih (besar−kecil) 7. Temukan keduanya.
16. **L16.** Separuh jumlah dua bilangan 30 dan sepertiga selisih $\frac{8}{3}$. Harus integer.
17. **L17.** Bilangan besar 2 kali bilangan kecil, selisih 5.
18. **L18.** Bilangan besar 3 kali bilangan kecil, selisih 7.
19. **L19.** Bilangan besar 4 kali bilangan kecil, selisih 9.
20. **L20.** Bilangan besar 5 kali bilangan kecil, selisih 11.
21. **L21.** Bilangan besar 6 kali bilangan kecil, selisih 13.
22. **L22.** Bilangan besar 7 kali bilangan kecil, selisih 15.
23. **L23.** Bilangan besar 2 kali bilangan kecil, selisih 17.
24. **L24.** Bilangan besar 3 kali bilangan kecil, selisih 19.
25. **L25.** Bilangan besar 4 kali bilangan kecil, selisih 21.
26. **L26.** Bilangan besar 5 kali bilangan kecil, selisih 23.
27. **L27.** Jumlah kupon 16, nilai masing-masing jenis 2 dan 4 satuan uang, nilai total 33. Berapa tiap jenis?
28. **L28.** Jumlah koin 17, nilai masing-masing jenis 3 dan 6 satuan uang, nilai total 54. Berapa tiap jenis?
29. **L29.** Jumlah tiket 18, nilai masing-masing jenis 4 dan 8 satuan uang, nilai total 80. Berapa tiap jenis?
30. **L30.** Jumlah paket 19, nilai masing-masing jenis 5 dan 10 satuan uang, nilai total 110. Berapa tiap jenis?
31. **L31.** Jumlah kupon 20, nilai masing-masing jenis 6 dan 12 satuan uang, nilai total 144. Berapa tiap jenis?
32. **L32.** Jumlah koin 21, nilai masing-masing jenis 7 dan 9 satuan uang, nilai total 157. Berapa tiap jenis?
33. **L33.** Jumlah tiket 22, nilai masing-masing jenis 2 dan 5 satuan uang, nilai total 63. Berapa tiap jenis?
34. **L34.** Jumlah paket 23, nilai masing-masing jenis 3 dan 7 satuan uang, nilai total 97. Berapa tiap jenis?
35. **L35.** Jumlah kupon 24, nilai masing-masing jenis 4 dan 9 satuan uang, nilai total 136. Berapa tiap jenis?
36. **L36.** Jumlah koin 25, nilai masing-masing jenis 5 dan 11 satuan uang, nilai total 179. Berapa tiap jenis?
37. **L37.** Jumlah tiket 26, nilai masing-masing jenis 6 dan 8 satuan uang, nilai total 176. Berapa tiap jenis?
38. **L38.** Jumlah paket 27, nilai masing-masing jenis 7 dan 10 satuan uang, nilai total 189. Berapa tiap jenis?
39. **L39.** Jumlah kupon 28, nilai masing-masing jenis 2 dan 6 satuan uang, nilai total 61. Berapa tiap jenis?
40. **L40.** Jumlah koin 29, nilai masing-masing jenis 3 dan 8 satuan uang, nilai total 97. Berapa tiap jenis?
41. **L41.** Jumlah tiket 30, nilai masing-masing jenis 4 dan 10 satuan uang, nilai total 138. Berapa tiap jenis?
42. **L42.** Jumlah paket 31, nilai masing-masing jenis 5 dan 7 satuan uang, nilai total 163. Berapa tiap jenis?
43. **L43.** Jumlah kupon 32, nilai masing-masing jenis 6 dan 9 satuan uang, nilai total 207. Berapa tiap jenis?
44. **L44.** Jumlah koin 33, nilai masing-masing jenis 7 dan 11 satuan uang, nilai total 255. Berapa tiap jenis?
45. **L45.** Jumlah tiket 34, nilai masing-masing jenis 2 dan 7 satuan uang, nilai total 104. Berapa tiap jenis?
46. **L46.** Jumlah paket 35, nilai masing-masing jenis 3 dan 9 satuan uang, nilai total 153. Berapa tiap jenis?
47. **L47.** Campuran total 10 kg, harga per kg 11 dan 17 ribu rupiah, nilai total 116 ribu. Massa tiap jenis?
48. **L48.** Campuran total 11 kg, harga per kg 12 dan 18 ribu rupiah, nilai total 144 ribu. Massa tiap jenis?
49. **L49.** Campuran total 12 kg, harga per kg 13 dan 19 ribu rupiah, nilai total 174 ribu. Massa tiap jenis?
50. **L50.** Campuran total 13 kg, harga per kg 14 dan 20 ribu rupiah, nilai total 206 ribu. Massa tiap jenis?
51. **L51.** Campuran total 14 kg, harga per kg 15 dan 21 ribu rupiah, nilai total 240 ribu. Massa tiap jenis?
52. **L52.** Campuran total 15 kg, harga per kg 16 dan 22 ribu rupiah, nilai total 276 ribu. Massa tiap jenis?
53. **L53.** Campuran total 16 kg, harga per kg 17 dan 23 ribu rupiah, nilai total 314 ribu. Massa tiap jenis?
54. **L54.** Campuran total 17 kg, harga per kg 18 dan 24 ribu rupiah, nilai total 354 ribu. Massa tiap jenis?
55. **L55.** Campuran total 18 kg, harga per kg 19 dan 25 ribu rupiah, nilai total 348 ribu. Massa tiap jenis?
56. **L56.** Campuran total 19 kg, harga per kg 20 dan 26 ribu rupiah, nilai total 392 ribu. Massa tiap jenis?
57. **L57.** Campuran total 20 kg, harga per kg 21 dan 27 ribu rupiah, nilai total 438 ribu. Massa tiap jenis?
58. **L58.** Campuran total 21 kg, harga per kg 22 dan 28 ribu rupiah, nilai total 486 ribu. Massa tiap jenis?
59. **L59.** Perjalanan total 4 jam dengan laju 35 dan 55 km/jam, total jarak 160 km. Waktu masing-masing?
60. **L60.** Perjalanan total 5 jam dengan laju 37 dan 57 km/jam, total jarak 225 km. Waktu masing-masing?
61. **L61.** Perjalanan total 6 jam dengan laju 39 dan 59 km/jam, total jarak 294 km. Waktu masing-masing?
62. **L62.** Perjalanan total 7 jam dengan laju 41 dan 61 km/jam, total jarak 307 km. Waktu masing-masing?
63. **L63.** Perjalanan total 8 jam dengan laju 43 dan 63 km/jam, total jarak 384 km. Waktu masing-masing?
64. **L64.** Perjalanan total 9 jam dengan laju 45 dan 65 km/jam, total jarak 465 km. Waktu masing-masing?
65. **L65.** Perjalanan total 10 jam dengan laju 47 dan 67 km/jam, total jarak 490 km. Waktu masing-masing?
66. **L66.** Perjalanan total 11 jam dengan laju 49 dan 69 km/jam, total jarak 579 km. Waktu masing-masing?
67. **L67.** Perjalanan total 12 jam dengan laju 51 dan 71 km/jam, total jarak 672 km. Waktu masing-masing?
68. **L68.** Perjalanan total 13 jam dengan laju 53 dan 73 km/jam, total jarak 709 km. Waktu masing-masing?
69. **L69.** Perjalanan total 14 jam dengan laju 55 dan 75 km/jam, total jarak 810 km. Waktu masing-masing?
70. **L70.** Perjalanan total 15 jam dengan laju 57 dan 77 km/jam, total jarak 915 km. Waktu masing-masing?
71. **L71.** Model larutan: total 20 unit, kadar 0% dan 20%, target 25%. Tentukan jumlah tiap jenis dan kelayakan.
72. **L72.** Model larutan: total 25 unit, kadar 5% dan 25%, target 3%. Tentukan jumlah tiap jenis dan kelayakan.
73. **L73.** Model larutan: total 30 unit, kadar 10% dan 30%, target 15%. Tentukan jumlah tiap jenis dan kelayakan.
74. **L74.** Model larutan: total 35 unit, kadar 15% dan 35%, target 21%. Tentukan jumlah tiap jenis dan kelayakan.
75. **L75.** Model larutan: total 40 unit, kadar 20% dan 40%, target 27%. Tentukan jumlah tiap jenis dan kelayakan.
76. **L76.** Model larutan: total 45 unit, kadar 25% dan 45%, target 33%. Tentukan jumlah tiap jenis dan kelayakan.
77. **L77.** Model larutan: total 50 unit, kadar 30% dan 50%, target 39%. Tentukan jumlah tiap jenis dan kelayakan.
78. **L78.** Model larutan: total 55 unit, kadar 0% dan 20%, target 25%. Tentukan jumlah tiap jenis dan kelayakan.
79. **L79.** Model larutan: total 60 unit, kadar 5% dan 25%, target 3%. Tentukan jumlah tiap jenis dan kelayakan.
80. **L80.** Model larutan: total 65 unit, kadar 10% dan 30%, target 22%. Tentukan jumlah tiap jenis dan kelayakan.
81. **L81.** Model larutan: total 70 unit, kadar 15% dan 35%, target 28%. Tentukan jumlah tiap jenis dan kelayakan.
82. **L82.** Model larutan: total 75 unit, kadar 20% dan 40%, target 23%. Tentukan jumlah tiap jenis dan kelayakan.
83. **L83.** Model larutan: total 80 unit, kadar 25% dan 45%, target 29%. Tentukan jumlah tiap jenis dan kelayakan.
84. **L84.** Model larutan: total 85 unit, kadar 30% dan 50%, target 35%. Tentukan jumlah tiap jenis dan kelayakan.
85. **L85.** Model larutan: total 90 unit, kadar 0% dan 20%, target 25%. Tentukan jumlah tiap jenis dan kelayakan.
86. **L86.** Model larutan: total 95 unit, kadar 5% dan 25%, target 3%. Tentukan jumlah tiap jenis dan kelayakan.
87. **L87.** Model larutan: total 100 unit, kadar 10% dan 30%, target 18%. Tentukan jumlah tiap jenis dan kelayakan.
88. **L88.** Model larutan: total 105 unit, kadar 15% dan 35%, target 24%. Tentukan jumlah tiap jenis dan kelayakan.
89. **L89.** Awal 30 unit dengan kadar 10%, target 30% dengan penambahan pelarut murni, kapasitas 80 unit. Berapa perubahan dan total akhir?
90. **L90.** Awal 35 unit dengan kadar 12%, target 6% dengan penambahan pelarut murni, kapasitas 80 unit. Berapa perubahan dan total akhir?
91. **L91.** Awal 40 unit dengan kadar 14%, target 32% dengan penambahan pelarut murni, kapasitas 80 unit. Berapa perubahan dan total akhir?
92. **L92.** Awal 45 unit dengan kadar 16%, target 8% dengan penambahan pelarut murni, kapasitas 80 unit. Berapa perubahan dan total akhir?
93. **L93.** Awal 50 unit dengan kadar 18%, target 34% dengan penambahan pelarut murni, kapasitas 80 unit. Berapa perubahan dan total akhir?
94. **L94.** Awal 55 unit dengan kadar 20%, target 10% dengan penambahan pelarut murni, kapasitas 80 unit. Berapa perubahan dan total akhir?
95. **L95.** Awal 60 unit dengan kadar 22%, target 36% dengan penambahan pelarut murni, kapasitas 80 unit. Berapa perubahan dan total akhir?
96. **L96.** Awal 65 unit dengan kadar 24%, target 12% dengan penambahan pelarut murni, kapasitas 80 unit. Berapa perubahan dan total akhir?
97. **L97.** Awal 70 unit dengan kadar 26%, target 38% dengan penambahan pelarut murni, kapasitas 80 unit. Berapa perubahan dan total akhir?
98. **L98.** Awal 75 unit dengan kadar 28%, target 14% dengan penambahan pelarut murni, kapasitas 80 unit. Berapa perubahan dan total akhir?
99. **L99.** Awal 40 unit dengan kadar 20%, target 35% dengan penguapan pelarut saja. Berapa perubahan dan total akhir?
100. **L100.** Awal 50 unit dengan kadar 21%, target 38% dengan penguapan pelarut saja. Berapa perubahan dan total akhir?
101. **L101.** Awal 60 unit dengan kadar 22%, target 41% dengan penguapan pelarut saja. Berapa perubahan dan total akhir?
102. **L102.** Awal 70 unit dengan kadar 23%, target 44% dengan penguapan pelarut saja. Berapa perubahan dan total akhir?
103. **L103.** Awal 80 unit dengan kadar 24%, target 47% dengan penguapan pelarut saja. Berapa perubahan dan total akhir?
104. **L104.** Awal 90 unit dengan kadar 25%, target 50% dengan penguapan pelarut saja. Berapa perubahan dan total akhir?
105. **L105.** Awal 100 unit dengan kadar 26%, target 53% dengan penguapan pelarut saja. Berapa perubahan dan total akhir?
106. **L106.** Awal 110 unit dengan kadar 27%, target 56% dengan penguapan pelarut saja. Berapa perubahan dan total akhir?
107. **L107.** Model penggantian: wadah total 10 unit kadar 15%; keluarkan sejumlah campuran homogen lalu ganti dengan komponen murni hingga 45%.
108. **L108.** Model penggantian: wadah total 12 unit kadar 17%; keluarkan sejumlah campuran homogen lalu ganti dengan komponen murni hingga 48%.
109. **L109.** Model penggantian: wadah total 14 unit kadar 19%; keluarkan sejumlah campuran homogen lalu ganti dengan komponen murni hingga 51%.
110. **L110.** Model penggantian: wadah total 16 unit kadar 21%; keluarkan sejumlah campuran homogen lalu ganti dengan komponen murni hingga 54%.
111. **L111.** Model penggantian: wadah total 18 unit kadar 23%; keluarkan sejumlah campuran homogen lalu ganti dengan komponen murni hingga 57%.
112. **L112.** Model penggantian: wadah total 20 unit kadar 25%; keluarkan sejumlah campuran homogen lalu ganti dengan komponen murni hingga 60%.
113. **L113.** Model penggantian: wadah total 22 unit kadar 27%; keluarkan sejumlah campuran homogen lalu ganti dengan komponen murni hingga 63%.
114. **L114.** Model penggantian: wadah total 24 unit kadar 29%; keluarkan sejumlah campuran homogen lalu ganti dengan komponen murni hingga 66%.
115. **L115.** Data dua tarif dan jumlah tiket diketahui, tanpa penerimaan. Temukan jumlah tiap jenis.
116. **L116.** Mengapa kadar campuran tidak dapat lebih tinggi dari kedua kadar asal?
117. **L117.** Jika tarif dua jenis sama dan nilai total konsisten, apakah jumlah tiap jenis unik?
118. **L118.** Perjalanan 7 jam, laju dua ruas 30 dan 45 km/jam, tetapi total 400 km. Layak?
119. **L119.** Densitas 4 kg/L, massa 14 kg; cari volume.
120. **L120.** Laju 15 m/s, jarak 90 m; tentukan waktu.
121. **L121.** Suhu model $C=5(F-32)/9$ dengan $F=86$.
122. **L122.** Pada model $E=IR$, $E=18,I=3$, cari R.
123. **L123.** Sederhanakan $x^{n+8}/x^3$.
124. **L124.** Kembangkan $(5x-4)^2$.
125. **L125.** Kurangi $\frac{3x}{(x-2)(x+1)}-\frac{1}{x+1}$.
126. **L126.** Substitusikan $y=4-x$, $3x+2y=10$.
127. **L127.** Eliminasi $x+y=8,3x-y=4$.
128. **L128.** Jika target kadar 0 dengan jumlah komponen awal positif, dapat dicapai lewat penambahan pelarut berhingga?
129. **L129.** Jika dua kadar identik dengan target identik, berapa komposisi?

## 9. Pembahasan latihan

1. **L1.** $x+y=15, y-x=1$, maka $x=7,y=8$. Cek jumlah serta selisih.
2. **L2.** $x+y=18, y-x=2$, maka $x=8,y=10$. Cek jumlah serta selisih.
3. **L3.** $x+y=21, y-x=3$, maka $x=9,y=12$. Cek jumlah serta selisih.
4. **L4.** $x+y=24, y-x=4$, maka $x=10,y=14$. Cek jumlah serta selisih.
5. **L5.** $x+y=27, y-x=5$, maka $x=11,y=16$. Cek jumlah serta selisih.
6. **L6.** $x+y=30, y-x=6$, maka $x=12,y=18$. Cek jumlah serta selisih.
7. **L7.** $x+y=33, y-x=7$, maka $x=13,y=20$. Cek jumlah serta selisih.
8. **L8.** $x+y=36, y-x=8$, maka $x=14,y=22$. Cek jumlah serta selisih.
9. **L9.** $x+y=39, y-x=1$, maka $x=19,y=20$. Cek jumlah serta selisih.
10. **L10.** $x+y=42, y-x=2$, maka $x=20,y=22$. Cek jumlah serta selisih.
11. **L11.** $x+y=45, y-x=3$, maka $x=21,y=24$. Cek jumlah serta selisih.
12. **L12.** $x+y=48, y-x=4$, maka $x=22,y=26$. Cek jumlah serta selisih.
13. **L13.** $x+y=51, y-x=5$, maka $x=23,y=28$. Cek jumlah serta selisih.
14. **L14.** $x+y=54, y-x=6$, maka $x=24,y=30$. Cek jumlah serta selisih.
15. **L15.** $x+y=57, y-x=7$, maka $x=25,y=32$. Cek jumlah serta selisih.
16. **L16.** $x+y=60, y-x=8$, maka $x=26,y=34$. Cek jumlah serta selisih.
17. **L17.** $y=2x,y-x=5$, jadi $x=5,y=10$.
18. **L18.** $y=3x,y-x=7$, jadi $x=\frac{7}{2},y=\frac{21}{2}$.
19. **L19.** $y=4x,y-x=9$, jadi $x=3,y=12$.
20. **L20.** $y=5x,y-x=11$, jadi $x=\frac{11}{4},y=\frac{55}{4}$.
21. **L21.** $y=6x,y-x=13$, jadi $x=\frac{13}{5},y=\frac{78}{5}$.
22. **L22.** $y=7x,y-x=15$, jadi $x=\frac{5}{2},y=\frac{35}{2}$.
23. **L23.** $y=2x,y-x=17$, jadi $x=17,y=34$.
24. **L24.** $y=3x,y-x=19$, jadi $x=\frac{19}{2},y=\frac{57}{2}$.
25. **L25.** $y=4x,y-x=21$, jadi $x=7,y=28$.
26. **L26.** $y=5x,y-x=23$, jadi $x=\frac{23}{4},y=\frac{115}{4}$.
27. **L27.** $x+y=16,2x+4y=33$; $y=\frac{1}{2},x=\frac{31}{2}$. Tidak layak sebagai jumlah benda integer.
28. **L28.** $x+y=17,3x+6y=54$; $y=1,x=16$. Masing-masing 16 dan 1 benda; cek total dan nilai.
29. **L29.** $x+y=18,4x+8y=80$; $y=2,x=16$. Masing-masing 16 dan 2 benda; cek total dan nilai.
30. **L30.** $x+y=19,5x+10y=110$; $y=3,x=16$. Masing-masing 16 dan 3 benda; cek total dan nilai.
31. **L31.** $x+y=20,6x+12y=144$; $y=4,x=16$. Masing-masing 16 dan 4 benda; cek total dan nilai.
32. **L32.** $x+y=21,7x+9y=157$; $y=5,x=16$. Masing-masing 16 dan 5 benda; cek total dan nilai.
33. **L33.** $x+y=22,2x+5y=63$; $y=\frac{19}{3},x=\frac{47}{3}$. Tidak layak sebagai jumlah benda integer.
34. **L34.** $x+y=23,3x+7y=97$; $y=7,x=16$. Masing-masing 16 dan 7 benda; cek total dan nilai.
35. **L35.** $x+y=24,4x+9y=136$; $y=8,x=16$. Masing-masing 16 dan 8 benda; cek total dan nilai.
36. **L36.** $x+y=25,5x+11y=179$; $y=9,x=16$. Masing-masing 16 dan 9 benda; cek total dan nilai.
37. **L37.** $x+y=26,6x+8y=176$; $y=10,x=16$. Masing-masing 16 dan 10 benda; cek total dan nilai.
38. **L38.** $x+y=27,7x+10y=189$; $y=0,x=27$. Masing-masing 27 dan 0 benda; cek total dan nilai.
39. **L39.** $x+y=28,2x+6y=61$; $y=\frac{5}{4},x=\frac{107}{4}$. Tidak layak sebagai jumlah benda integer.
40. **L40.** $x+y=29,3x+8y=97$; $y=2,x=27$. Masing-masing 27 dan 2 benda; cek total dan nilai.
41. **L41.** $x+y=30,4x+10y=138$; $y=3,x=27$. Masing-masing 27 dan 3 benda; cek total dan nilai.
42. **L42.** $x+y=31,5x+7y=163$; $y=4,x=27$. Masing-masing 27 dan 4 benda; cek total dan nilai.
43. **L43.** $x+y=32,6x+9y=207$; $y=5,x=27$. Masing-masing 27 dan 5 benda; cek total dan nilai.
44. **L44.** $x+y=33,7x+11y=255$; $y=6,x=27$. Masing-masing 27 dan 6 benda; cek total dan nilai.
45. **L45.** $x+y=34,2x+7y=104$; $y=\frac{36}{5},x=\frac{134}{5}$. Tidak layak sebagai jumlah benda integer.
46. **L46.** $x+y=35,3x+9y=153$; $y=8,x=27$. Masing-masing 27 dan 8 benda; cek total dan nilai.
47. **L47.** $x+y=10,11x+17y=116$; $y=1,x=9$. Masing-masing 9 dan 1 kg; cek total dan nilai.
48. **L48.** $x+y=11,12x+18y=144$; $y=2,x=9$. Masing-masing 9 dan 2 kg; cek total dan nilai.
49. **L49.** $x+y=12,13x+19y=174$; $y=3,x=9$. Masing-masing 9 dan 3 kg; cek total dan nilai.
50. **L50.** $x+y=13,14x+20y=206$; $y=4,x=9$. Masing-masing 9 dan 4 kg; cek total dan nilai.
51. **L51.** $x+y=14,15x+21y=240$; $y=5,x=9$. Masing-masing 9 dan 5 kg; cek total dan nilai.
52. **L52.** $x+y=15,16x+22y=276$; $y=6,x=9$. Masing-masing 9 dan 6 kg; cek total dan nilai.
53. **L53.** $x+y=16,17x+23y=314$; $y=7,x=9$. Masing-masing 9 dan 7 kg; cek total dan nilai.
54. **L54.** $x+y=17,18x+24y=354$; $y=8,x=9$. Masing-masing 9 dan 8 kg; cek total dan nilai.
55. **L55.** $x+y=18,19x+25y=348$; $y=1,x=17$. Masing-masing 17 dan 1 kg; cek total dan nilai.
56. **L56.** $x+y=19,20x+26y=392$; $y=2,x=17$. Masing-masing 17 dan 2 kg; cek total dan nilai.
57. **L57.** $x+y=20,21x+27y=438$; $y=3,x=17$. Masing-masing 17 dan 3 kg; cek total dan nilai.
58. **L58.** $x+y=21,22x+28y=486$; $y=4,x=17$. Masing-masing 17 dan 4 kg; cek total dan nilai.
59. **L59.** $x+y=4,35x+55y=160$; $y=1,x=3$. Masing-masing 3 dan 1 jam; cek total dan nilai.
60. **L60.** $x+y=5,37x+57y=225$; $y=2,x=3$. Masing-masing 3 dan 2 jam; cek total dan nilai.
61. **L61.** $x+y=6,39x+59y=294$; $y=3,x=3$. Masing-masing 3 dan 3 jam; cek total dan nilai.
62. **L62.** $x+y=7,41x+61y=307$; $y=1,x=6$. Masing-masing 6 dan 1 jam; cek total dan nilai.
63. **L63.** $x+y=8,43x+63y=384$; $y=2,x=6$. Masing-masing 6 dan 2 jam; cek total dan nilai.
64. **L64.** $x+y=9,45x+65y=465$; $y=3,x=6$. Masing-masing 6 dan 3 jam; cek total dan nilai.
65. **L65.** $x+y=10,47x+67y=490$; $y=1,x=9$. Masing-masing 9 dan 1 jam; cek total dan nilai.
66. **L66.** $x+y=11,49x+69y=579$; $y=2,x=9$. Masing-masing 9 dan 2 jam; cek total dan nilai.
67. **L67.** $x+y=12,51x+71y=672$; $y=3,x=9$. Masing-masing 9 dan 3 jam; cek total dan nilai.
68. **L68.** $x+y=13,53x+73y=709$; $y=1,x=12$. Masing-masing 12 dan 1 jam; cek total dan nilai.
69. **L69.** $x+y=14,55x+75y=810$; $y=2,x=12$. Masing-masing 12 dan 2 jam; cek total dan nilai.
70. **L70.** $x+y=15,57x+77y=915$; $y=3,x=12$. Masing-masing 12 dan 3 jam; cek total dan nilai.
71. **L71.** $x+y=20,0x+20y=500$, maka $x=-5,y=25$. Tidak layak karena salah satu negatif.
72. **L72.** $x+y=25,5x+25y=75$, maka $x=\frac{55}{2},y=\frac{-5}{2}$. Tidak layak karena salah satu negatif.
73. **L73.** $x+y=30,10x+30y=450$, maka $x=\frac{45}{2},y=\frac{15}{2}$. Keduanya layak pada model ideal.
74. **L74.** $x+y=35,15x+35y=735$, maka $x=\frac{49}{2},y=\frac{21}{2}$. Keduanya layak pada model ideal.
75. **L75.** $x+y=40,20x+40y=1080$, maka $x=26,y=14$. Keduanya layak pada model ideal.
76. **L76.** $x+y=45,25x+45y=1485$, maka $x=27,y=18$. Keduanya layak pada model ideal.
77. **L77.** $x+y=50,30x+50y=1950$, maka $x=\frac{55}{2},y=\frac{45}{2}$. Keduanya layak pada model ideal.
78. **L78.** $x+y=55,0x+20y=1375$, maka $x=\frac{-55}{4},y=\frac{275}{4}$. Tidak layak karena salah satu negatif.
79. **L79.** $x+y=60,5x+25y=180$, maka $x=66,y=-6$. Tidak layak karena salah satu negatif.
80. **L80.** $x+y=65,10x+30y=1430$, maka $x=26,y=39$. Keduanya layak pada model ideal.
81. **L81.** $x+y=70,15x+35y=1960$, maka $x=\frac{49}{2},y=\frac{91}{2}$. Keduanya layak pada model ideal.
82. **L82.** $x+y=75,20x+40y=1725$, maka $x=\frac{255}{4},y=\frac{45}{4}$. Keduanya layak pada model ideal.
83. **L83.** $x+y=80,25x+45y=2320$, maka $x=64,y=16$. Keduanya layak pada model ideal.
84. **L84.** $x+y=85,30x+50y=2975$, maka $x=\frac{255}{4},y=\frac{85}{4}$. Keduanya layak pada model ideal.
85. **L85.** $x+y=90,0x+20y=2250$, maka $x=\frac{-45}{2},y=\frac{225}{2}$. Tidak layak karena salah satu negatif.
86. **L86.** $x+y=95,5x+25y=285$, maka $x=\frac{209}{2},y=\frac{-19}{2}$. Tidak layak karena salah satu negatif.
87. **L87.** $x+y=100,10x+30y=1800$, maka $x=60,y=40$. Keduanya layak pada model ideal.
88. **L88.** $x+y=105,15x+35y=2520$, maka $x=\frac{231}{4},y=\frac{189}{4}$. Keduanya layak pada model ideal.
89. **L89.** $30y=300$, total akhir $y=10$. $x=y-30=-20$. Tidak layak bagi proses atau kapasitas tersebut.
90. **L90.** $6y=420$, total akhir $y=70$. $x=y-35=35$. Layak dalam model ideal.
91. **L91.** $32y=560$, total akhir $y=\frac{35}{2}$. $x=y-40=\frac{-45}{2}$. Tidak layak bagi proses atau kapasitas tersebut.
92. **L92.** $8y=720$, total akhir $y=90$. $x=y-45=45$. Tidak layak bagi proses atau kapasitas tersebut.
93. **L93.** $34y=900$, total akhir $y=\frac{450}{17}$. $x=y-50=\frac{-400}{17}$. Tidak layak bagi proses atau kapasitas tersebut.
94. **L94.** $10y=1100$, total akhir $y=110$. $x=y-55=55$. Tidak layak bagi proses atau kapasitas tersebut.
95. **L95.** $36y=1320$, total akhir $y=\frac{110}{3}$. $x=y-60=\frac{-70}{3}$. Tidak layak bagi proses atau kapasitas tersebut.
96. **L96.** $12y=1560$, total akhir $y=130$. $x=y-65=65$. Tidak layak bagi proses atau kapasitas tersebut.
97. **L97.** $38y=1820$, total akhir $y=\frac{910}{19}$. $x=y-70=\frac{-420}{19}$. Tidak layak bagi proses atau kapasitas tersebut.
98. **L98.** $14y=2100$, total akhir $y=150$. $x=y-75=75$. Tidak layak bagi proses atau kapasitas tersebut.
99. **L99.** $35y=800$, total akhir $y=\frac{160}{7}$. $x=40-y=\frac{120}{7}$. Layak dalam model ideal.
100. **L100.** $38y=1050$, total akhir $y=\frac{525}{19}$. $x=50-y=\frac{425}{19}$. Layak dalam model ideal.
101. **L101.** $41y=1320$, total akhir $y=\frac{1320}{41}$. $x=60-y=\frac{1140}{41}$. Layak dalam model ideal.
102. **L102.** $44y=1610$, total akhir $y=\frac{805}{22}$. $x=70-y=\frac{735}{22}$. Layak dalam model ideal.
103. **L103.** $47y=1920$, total akhir $y=\frac{1920}{47}$. $x=80-y=\frac{1840}{47}$. Layak dalam model ideal.
104. **L104.** $50y=2250$, total akhir $y=45$. $x=90-y=45$. Layak dalam model ideal.
105. **L105.** $53y=2600$, total akhir $y=\frac{2600}{53}$. $x=100-y=\frac{2700}{53}$. Layak dalam model ideal.
106. **L106.** $56y=2970$, total akhir $y=\frac{1485}{28}$. $x=110-y=\frac{1595}{28}$. Layak dalam model ideal.
107. **L107.** $x+y=10,100x+15y=450$; ganti $x=\frac{60}{17}$ unit, sisa awal $y=\frac{110}{17}$. Layak pada asumsi model.
108. **L108.** $x+y=12,100x+17y=576$; ganti $x=\frac{372}{83}$ unit, sisa awal $y=\frac{624}{83}$. Layak pada asumsi model.
109. **L109.** $x+y=14,100x+19y=714$; ganti $x=\frac{448}{81}$ unit, sisa awal $y=\frac{686}{81}$. Layak pada asumsi model.
110. **L110.** $x+y=16,100x+21y=864$; ganti $x=\frac{528}{79}$ unit, sisa awal $y=\frac{736}{79}$. Layak pada asumsi model.
111. **L111.** $x+y=18,100x+23y=1026$; ganti $x=\frac{612}{77}$ unit, sisa awal $y=\frac{774}{77}$. Layak pada asumsi model.
112. **L112.** $x+y=20,100x+25y=1200$; ganti $x=\frac{28}{3}$ unit, sisa awal $y=\frac{32}{3}$. Layak pada asumsi model.
113. **L113.** $x+y=22,100x+27y=1386$; ganti $x=\frac{792}{73}$ unit, sisa awal $y=\frac{814}{73}$. Layak pada asumsi model.
114. **L114.** $x+y=24,100x+29y=1584$; ganti $x=\frac{888}{71}$ unit, sisa awal $y=\frac{816}{71}$. Layak pada asumsi model.
115. **L115.** Tidak dapat ditentukan: hanya persamaan jumlah, perlu nilai total/relasi independen.
116. **L116.** Rata-rata berbobot dengan bobot nonnegatif dan jumlah satu berada dalam interval sumber.
117. **L117.** Tidak; hubungan nilai tidak independen.
118. **L118.** Tidak: maksimum 315 km; satu durasi akan negatif.
119. **L119.** $V=14/4=7/2$ L.
120. **L120.** $t=90/15=6$ s.
121. **L121.** $C=30$.
122. **L122.** $R=6$, dalam satuan ohm jika V dan A dipakai.
123. **L123.** $x^{n+5}$, $x\ne0$.
124. **L124.** $25x^2-40x+16$.
125. **L125.** $(2x+2)/[(x-2)(x+1)]=2/(x-2)$, domain $x\ne2,-1$.
126. **L126.** $x=2,y=2$.
127. **L127.** $x=3,y=5$.
128. **L128.** Tidak karena komponen tetap positif dengan total berhingga.
129. **L129.** Semua pasangan nonnegatif dengan jumlah target, tidak unik.

## 10. Evaluasi penguasaan (25 soal)

1. **U1.** Jumlah dua bilangan 20, selisih (besar−kecil) 3. Harus integer.
2. **U2.** Separuh jumlah dua bilangan $\frac{23}{2}$ dan sepertiga selisih $\frac{4}{3}$. Temukan keduanya.
3. **U3.** Jumlah dua bilangan 26, selisih (besar−kecil) 5. Harus integer.
4. **U4.** Separuh jumlah dua bilangan $\frac{29}{2}$ dan sepertiga selisih 2. Temukan keduanya.
5. **U5.** Jumlah dua bilangan 32, selisih (besar−kecil) 7. Harus integer.
6. **U6.** Jumlah tiket 30, nilai masing-masing jenis 3 dan 8 satuan uang, nilai total 140. Berapa tiap jenis?
7. **U7.** Jumlah tiket 31, nilai masing-masing jenis 3 dan 8 satuan uang, nilai total 144. Berapa tiap jenis?
8. **U8.** Jumlah tiket 32, nilai masing-masing jenis 3 dan 8 satuan uang, nilai total 146. Berapa tiap jenis?
9. **U9.** Jumlah tiket 33, nilai masing-masing jenis 3 dan 8 satuan uang, nilai total 150. Berapa tiap jenis?
10. **U10.** Perjalanan total 6 jam dengan laju 40 dan 70 km/jam, total jarak 300 km. Waktu masing-masing?
11. **U11.** Perjalanan total 7 jam dengan laju 40 dan 70 km/jam, total jarak 340 km. Waktu masing-masing?
12. **U12.** Perjalanan total 8 jam dengan laju 40 dan 70 km/jam, total jarak 380 km. Waktu masing-masing?
13. **U13.** Model larutan: total 50 unit, kadar 10% dan 40%, target 8%. Tentukan jumlah tiap jenis dan kelayakan.
14. **U14.** Model larutan: total 55 unit, kadar 10% dan 40%, target 15%. Tentukan jumlah tiap jenis dan kelayakan.
15. **U15.** Model larutan: total 60 unit, kadar 10% dan 40%, target 22%. Tentukan jumlah tiap jenis dan kelayakan.
16. **U16.** Model larutan: total 65 unit, kadar 10% dan 40%, target 29%. Tentukan jumlah tiap jenis dan kelayakan.
17. **U17.** Model larutan: total 70 unit, kadar 10% dan 40%, target 36%. Tentukan jumlah tiap jenis dan kelayakan.
18. **U18.** Awal 100 unit dengan kadar 20%, target 10% dengan penambahan pelarut murni. Berapa perubahan dan total akhir?
19. **U19.** Awal 100 unit dengan kadar 20%, target 55% dengan penguapan pelarut saja. Berapa perubahan dan total akhir?
20. **U20.** Model penggantian: wadah total 12 unit kadar 30%; keluarkan sejumlah campuran homogen lalu ganti dengan komponen murni hingga 65%.
21. **U21.** Awal 10 unit dengan kadar 60%, target 20% dengan penambahan pelarut murni, kapasitas 20 unit. Berapa perubahan dan total akhir?
22. **U22.** Data dua tarif dan jumlah tiket diketahui, tanpa penerimaan. Temukan jumlah tiap jenis.
23. **U23.** Mengapa kadar campuran tidak dapat lebih tinggi dari kedua kadar asal?
24. **U24.** Jika tarif dua jenis sama dan nilai total konsisten, apakah jumlah tiap jenis unik?
25. **U25.** Perjalanan 7 jam, laju dua ruas 30 dan 45 km/jam, tetapi total 400 km. Layak?

## 11. Pembahasan evaluasi (buka sesudah selesai)

1. **U1.** $x+y=20, y-x=3$, maka $x=\frac{17}{2},y=\frac{23}{2}$. Tidak layak sebagai integer.
2. **U2.** $x+y=23, y-x=4$, maka $x=\frac{19}{2},y=\frac{27}{2}$. Cek jumlah serta selisih.
3. **U3.** $x+y=26, y-x=5$, maka $x=\frac{21}{2},y=\frac{31}{2}$. Tidak layak sebagai integer.
4. **U4.** $x+y=29, y-x=6$, maka $x=\frac{23}{2},y=\frac{35}{2}$. Cek jumlah serta selisih.
5. **U5.** $x+y=32, y-x=7$, maka $x=\frac{25}{2},y=\frac{39}{2}$. Tidak layak sebagai integer.
6. **U6.** $x+y=30,3x+8y=140$; $y=10,x=20$. Masing-masing 20 dan 10 benda; cek total dan nilai.
7. **U7.** $x+y=31,3x+8y=144$; $y=\frac{51}{5},x=\frac{104}{5}$. Tidak layak sebagai jumlah benda integer.
8. **U8.** $x+y=32,3x+8y=146$; $y=10,x=22$. Masing-masing 22 dan 10 benda; cek total dan nilai.
9. **U9.** $x+y=33,3x+8y=150$; $y=\frac{51}{5},x=\frac{114}{5}$. Tidak layak sebagai jumlah benda integer.
10. **U10.** $x+y=6,40x+70y=300$; $y=2,x=4$. Masing-masing 4 dan 2 jam; cek total dan nilai.
11. **U11.** $x+y=7,40x+70y=340$; $y=2,x=5$. Masing-masing 5 dan 2 jam; cek total dan nilai.
12. **U12.** $x+y=8,40x+70y=380$; $y=2,x=6$. Masing-masing 6 dan 2 jam; cek total dan nilai.
13. **U13.** $x+y=50,10x+40y=400$, maka $x=\frac{160}{3},y=\frac{-10}{3}$. Tidak layak karena salah satu negatif.
14. **U14.** $x+y=55,10x+40y=825$, maka $x=\frac{275}{6},y=\frac{55}{6}$. Keduanya layak pada model ideal.
15. **U15.** $x+y=60,10x+40y=1320$, maka $x=36,y=24$. Keduanya layak pada model ideal.
16. **U16.** $x+y=65,10x+40y=1885$, maka $x=\frac{143}{6},y=\frac{247}{6}$. Keduanya layak pada model ideal.
17. **U17.** $x+y=70,10x+40y=2520$, maka $x=\frac{28}{3},y=\frac{182}{3}$. Keduanya layak pada model ideal.
18. **U18.** $10y=2000$, total akhir $y=200$. $x=y-100=100$. Layak dalam model ideal.
19. **U19.** $55y=2000$, total akhir $y=\frac{400}{11}$. $x=100-y=\frac{700}{11}$. Layak dalam model ideal.
20. **U20.** $x+y=12,100x+30y=780$; ganti $x=6$ unit, sisa awal $y=6$. Layak pada asumsi model.
21. **U21.** $20y=600$, total akhir $y=30$. $x=y-10=20$. Tidak layak bagi proses atau kapasitas tersebut.
22. **U22.** Tidak dapat ditentukan: hanya persamaan jumlah, perlu nilai total/relasi independen.
23. **U23.** Rata-rata berbobot dengan bobot nonnegatif dan jumlah satu berada dalam interval sumber.
24. **U24.** Tidak; hubungan nilai tidak independen.
25. **U25.** Tidak: maksimum 315 km; satu durasi akan negatif.

## 12. Remediasi

Bila salah memilih hubungan, buat tabel satuan dan cek jumlah serta kuantitas berbobot. Bila hasil negatif atau noninteger dalam model benda, jangan membulatkan untuk memaksakan jawaban. Periksa independensi dua hubungan. Selanjutnya paket E11.

**Kredit:** Ellis–Burzynski, *Elementary Algebra*, R2 §11.5, hlm. 845–851 dan jawaban 862–863. Serge Lang, *Basic Mathematics*, R1 §2.1 hlm. 53–57, rujukan silang §1.6 hlm. 47–51 (audit sebelumnya meliputi hlm. 42–51); seluruh teknik simbolik dan dua peubah R1 dibahas pada 4.5 A. Latihan R2 11.116 tidak memberi penerimaan total, sehingga data tidak cukup. Seluruh model, angka, gambar, dan latihan orisinal; tidak mengklaim data empiris atau memberikan petunjuk praktik kimia. 
