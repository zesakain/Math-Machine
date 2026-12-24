# Bab 5.2 A — Sudut, arah putaran, busur, juring, dan konstruksi

> Prasyarat: 5.1 A–B. Kita akan membedakan dua arah, daerah, ukurannya, dan satuannya. R8 Bab 1 §3 serta R1 Bab 5 §2 dipadukan; perbedaan konvensi notasi dinyatakan eksplisit.

## 1. Satu pasangan sinar dapat menentukan dua daerah

Tarik dua sinar dari P; satu melalui Q, satu melalui M. Jika sinarnya berbeda, kedua sinar memisahkan bidang menjadi dua daerah. Contoh: sinar pertama mengarah ke kanan, sinar kedua ke atas. Satu daerah seperempat bidang, lainnya tiga perempat. Dalam pendekatan Lang–Murrow, **sudut** adalah daerah yang dipilih beserta kedua sinar pembatas. Definisi alternatif yang umum adalah hanya gabungan dua sinar; jika memakai definisi itu, diperlukan informasi tambahan untuk membedakan daerah di antara atau di luar keduanya.

*Sudut* (angle), Latin *angulus*, pojok; Yunani *gōnia* juga berarti sudut. *Vertex*, Latin untuk titik puncak atau belokan, di sini pangkal bersama kedua sinar. *Busur* (arc), Latin *arcus*, lengkung; potongan lingkaran yang kedua ujungnya berada pada sinar. *Interior* dari Latin *interior*, bagian dalam; untuk sudut terpilih, interior mengecualikan sinar batas.

Dengan lingkaran berpusat di P, gambarkan busur dalam daerah yang dimaksud. Busur itu memilih sudut, bukan menyatakan bahwa sudut berubah jika radius gambar berubah. Kedua daerah bisa memiliki ukuran berbeda; dua sudut dengan ukuran sama bahkan jika posisinya berbeda tidak harus objek yang sama.

![Dua pilihan sudut dari sepasang sinar, serta sudut lurus, nol dan penuh.](assets/angle-regions.svg)

## 2. Notasi dan orientasi: dua konvensi yang harus dibedakan

Menurut R8, \(\angle QPM\) menunjuk daerah yang dipilih menurut konteks (busur/gambar, atau sudut internal segitiga), vertex selalu huruf tengah P. Tanpa keterangan dan untuk dua sinar berbeda nonberlawanan, lazimnya yang dimaksud sudut lebih kecil dari \(180^\circ\). \(\angle P\) boleh jika hanya satu sudut relevan pada P. Jika terdapat banyak sinar, nama tunggal ambigu. 

Menurut R1, urutan eksplisit mengatasi ambiguitas: sinar pertama \(\overrightarrow{PQ}\), sinar kedua \(\overrightarrow{PM}\), lalu putar **berlawanan jarum jam** dari pertama ke kedua. Sudut berorientasi itu \(\angle QPM\); \(\angle MPQ\) menggunakan arah balik urutan dengan putaran tetap berlawanan jarum jam, sehingga umumnya daerah lainnya. Tanda panah busur menegaskan konvensi. Kita tulis kata **CCW** (*counterclockwise*) saat memakai konvensi R1. Tanpa penanda itu, ikuti konteks R8. Contoh: dari kanan ke atas secara CCW \(90^\circ\), dari atas ke kanan CCW \(270^\circ\). Dalam konteks R8 tanpa busur dan dua sinar yang sama, sudut kecil keduanya \(90^\circ\). Ini tidak kontradiktif; definisi notasi berbeda.

Jika kedua sinar berimpit, kita membedakan sudut nol (sinar itu saja sebagai batas, tanpa interior) dan sudut penuh (seluruh bidang). R1 menyimpan notasi berurutan biasa untuk sudut nol pada dua sinar berimpit; sudut penuh ditunjuk dengan busur mengelilingi satu putaran. Jika sinar berlawanan dengan P di antara Q dan M, kedua daerah terpilih menjadi dua sudut lurus yang berbeda sebagai himpunan titik namun sama ukuran.

## 3. Derajat, ukuran, dan perbandingan

*Derajat*, Latin *gradus*, langkah atau tingkat. Satu putaran penuh diberi nilai \(360^\circ\). Setengah putaran \(180^\circ\) (lurus), seperempat \(90^\circ\) (siku-siku). Tanda ° adalah simbol satuan sudut, bukan pangkat nol. Ukuran sudut dinotasikan \(m(A)\), atau \(m(\angle QPM)\). Angka \(50^\circ\) adalah ukuran, bukan sudut sebagai daerah.

| Ukuran | Nama |
|---|---|
| \(0^\circ\) | nol, sinar berimpit tanpa putaran |
| \(0^\circ<\theta<90^\circ\) | lancip (*acute*, dari Latin *acutus*, tajam) |
| \(\theta=90^\circ\) | siku-siku |
| \(90^\circ<\theta<180^\circ\) | tumpul (*obtuse*, dari Latin *obtusus*, tumpul) |
| \(180^\circ\) | lurus |
| \(180^\circ<\theta<360^\circ\) | refleks (*reflex*, dari Latin *reflectere*, membengkok kembali) |
| \(360^\circ\) | penuh |

Untuk dua daerah dari sinar berbeda, ukuran menjumlah \(360^\circ\). Jika ukuran kecil \(72^\circ\), yang lain \(288^\circ\). Jika keduanya lurus, masing-masing \(180^\circ\). Bila \(\theta=0^\circ\) dan penuh, hubungan 0+360 tetap benar. Mengatakan sudut A lebih kecil dari B berarti \(m(A)<m(B)\), bukan A harus merupakan subset B dalam bidang. 

### Definisi sektor dan pilihan satuan luas (R1)

*Sektor/juring* dari Latin *sector*, pemotong: irisan sudut terpilih dengan cakram berpusat pada vertex. Jika seluruh cakram D dan juring S, Lang mendefinisikan ukuran derajat melalui bagian luas:

\[
\frac{\operatorname{luas}(S)}{\operatorname{luas}(D)}=\frac{\theta}{360}.
\]

Ambil luas cakram positif. Setengah dan seperempat cakram menghasilkan \(180^\circ\) dan \(90^\circ\); setengah dari siku-siku \(45^\circ\), sepertiga \(30^\circ\). Kita mengasumsikan bahwa mengganti radius dengan faktor skala yang sama mengalikan luas kedua daerah dengan faktor kuadrat yang sama, sehingga rasio tetap. Pembuktian skala luas dan luas lingkaran akan dipelajari di bagian dilasi. Saat ini \(A_D=\pi r^2\) adalah fakta yang diasumsikan untuk latihan, bukan hasil yang baru dibuktikan.

Satuan panjang menentukan satuan luas: jika panjang diukur cm, area diukur cm². Sisi persegi 3 cm menghasilkan luas 9 cm², bukan 9 cm. Jika 3 cm ditulis 30 mm, luas 900 mm²; angka 9 berubah tetapi besaran tetap. Bila satuan tetap disepakati kita dapat menyebut angka luas saja; jangan membandingkan angka dari unit berbeda. Ini melengkapi konvensi satuan R1 Bab 5 §1.

## 4. Penjumlahan, sudut pelengkap, dan pembagi sudut

*Adjacent* terkait Latin *adjacere*, berdekatan. Dalam penggunaan R8 dua sudut bersebelahan memiliki sinar bersama; untuk menggunakan aturan penjumlahan luas/ukuran, kita juga harus memastikan kedua interior tidak bertumpang tindih dan gabungannya merupakan daerah sudut yang dimaksud. Jika satu sudut 30° sepenuhnya di dalam sudut 50° dengan satu sinar sama, menjumlah keduanya akan menghitung daerah 30° dua kali. Jika sinar kedua berada di antara dua batas luar pada daerah terpilih, diperoleh

\[
m(\angle QPR)+m(\angle RPM)=m(\angle QPM).
\]

*Suplementer* (Latin *supplementum*, tambahan penyempurna) berarti jumlah \(180^\circ\); *komplementer* (Latin *complere*, melengkapi) berarti jumlah \(90^\circ\). Tidak harus berdekatan secara posisi untuk memenuhi definisi angka. Jika dua sudut membentuk sepasang linear dengan sinar luar berlawanan dan satu sinar dalam bersama, otomatis suplementer. Contoh \(m(A)=4x+10^\circ,m(B)=2x-10^\circ\) (angka koefisien dalam derajat) dan pasangan linear: \(6x=180\) → \(x=30\), ukuran \(130^\circ,50^\circ\). Pemeriksaan jumlah 180 dan keduanya nonnegatif.

*Bisektor* dari Latin *bis* (dua kali), *secare* (memotong). Sinar pembagi sudut membelah daerah yang dipilih menjadi dua sudut bersebelahan sama ukuran. Jika sudut \(76^\circ\), masing-masing \(38^\circ\); jika sudut refleks \(250^\circ\), pembaginya berada dalam daerah besar, menghasilkan dua sudut \(125^\circ\), bukan \(55^\circ\) dari sudut kecil. Pemilihan daerah penting.

### Preview sifat tegak lurus yang dinyatakan di R1 §5.1

Dua garis yang membentuk sudut siku-siku disebut tegak lurus (\(\perp\)); *perpendicular* berakar dari Latin *perpendiculum*, alat pemberat ukur tegak. Sebagai fakta dasar bidang Euclidean yang digunakan Lang, melalui titik P ada tepat satu garis tegak lurus pada garis L; jika \(K\perp L\) dan \(L\parallel M\), maka \(K\perp M\); jika \(K\perp L\) dan \(L\perp M\), maka \(K\parallel M\) (konvensi paralel juga mengizinkan identik). Kita belum membuktikannya; bagian 5.2 C/R8 §1.5 akan menelaah tegak lurus, pembuktian dan konstruksi. Jarak/garis/sinar, ketaksamaan, SEG 1–2, satuan luas dan aksioma paralel/perp dari R1 §5.1 kini seluruhnya tercatat.

## 5. Panjang busur dan luas juring

Sudut pusat \(\theta\) memotong bagian \(\theta/360\) dari seluruh keliling lingkaran \(C\). Dengan distribusi panjang busur sebanding dengan ukurannya pada lingkaran beradius tetap:

\[
s=\frac{\theta}{360}C,\qquad
A_S=\frac{\theta}{360}A_D.
\]

\(s\) panjang (cm, m), \(A_S\) luas (cm², m²). Jika \(C=48\) cm, \(\theta=75^\circ\), maka \(s=75/360\cdot48=10\) cm. Jika \(\theta=x^\circ\), maka \(s=48x/360=2x/15\) cm untuk \(0\le x\le360\). Jika seluruh cakram luas 60 cm², sudut \(135^\circ\) memotong \(135/360\cdot60=22.5\) cm². Jika radius 4 cm, \(A_D=16\pi\) cm² (diasumsikan sementara), sudut \(75^\circ\) memotong \(10\pi/3\) cm². Pakai bentuk eksak \(\pi\) bila diminta, bukan mengganti dengan 3.14 persis.

### Juring di antara dua sudut dan cincin

*Anulus* (annulus) dari Latin *annulus*, cincin kecil; daerah di antara dua lingkaran sepusat. Jika \(0\le r_1<r_2\), luas cincin \(\pi(r_2^2-r_1^2)\), karena mengurangi luas cakram kecil dari cakram besar. Jika dibatasi dua arah berurutan \(\theta_1\le\theta_2\) (tanpa melintasi batas 0 derajat), bagian juring cincin ialah

\[
\frac{\theta_2-\theta_1}{360}\pi(r_2^2-r_1^2).
\]

Jika sudut melintas nol, ukur putaran CCW yang dipilih, misalnya dari \(330^\circ\) ke \(20^\circ\) adalah \(50^\circ\), bukan \(-310^\circ\). Untuk satu juring biasa ambil \(r_1=0\). Contoh radius 2 dan 6 cm, sudut dari \(20^\circ\) ke \(110^\circ\), luas \(90/360\cdot\pi(36-4)=8\pi\) cm². Pada radius 3, sektor di antara \(35^\circ\) dan \(95^\circ\) mempunyai luas \(60/360\cdot9\pi=3\pi/2\) cm². Hasil ini belum membuktikan formula area disk, hanya menggunakan definisi perbandingan.

![Juring, busur, cincin, dan bagian juring cincin.](assets/sector-annulus.svg)

### Model bumi: lintang, bujur dan jarak meridian

Dalam model bumi bola, lingkaran besar (great circle) merupakan perpotongan bola dengan bidang melalui pusat. *Lintang* (latitude, Latin *latitudo*, lebar) adalah sudut dari bidang ekuator ke arah lokasi; *bujur* (longitude, Latin *longitudo*, panjang) adalah beda arah meridian. Untuk model keliling lingkaran besar \(40.000\) km, satu derajat sepanjang ekuator atau meridian memberi \(40.000/360=1000/9\) km. Kota hipotetis di \(27^\circ\) lintang utara, sepanjang meridian ke ekuator \(27/360\cdot40000=3000\) km, ke Kutub Utara \((90-27)/360\cdot40000=7000\) km. Kota hipotetis di \(12^\circ\) selatan ke Kutub Utara \(102^\circ\), atau \(34000/3\) km menurut model. Jarak itu busur permukaan, bukan tali lurus di dalam bola. Satu derajat bujur pada lintang lain tidak otomatis memiliki panjang sama dengan di ekuator. Untuk latihan atlas, pilih lokasi yang Anda ketahui, baca lintang dan tandanya, lalu hitung \( (90-\varphi)/360\cdot C\); jangan menyimpulkan rute aktual mengikuti busur sempurna. Gambar bola pada kertas dapat menonjolkan ekuator dan kutub sekaligus secara skematis, bukan proyeksi perspektif eksak.

## 6. Busur derajat: mengukur dan menggambar

*Protractor* (busur derajat) terkait Latin *protrahere*, menarik ke depan. Pusat alat tepat pada vertex, garis nol sejajar sinar pertama. Baca skala yang mulai dari nol pada sinar itu, bukan skala berlawanan. Estimasi awal: apakah sudut lancip, tumpul, atau mendekati 180? Jika skala memberi 125° untuk sudut yang jelas lancip, periksa apakah Anda membaca skala salah. Untuk sudut refleks, ukur sudut kecil lalu kurangi dari 360; atau gunakan alat lingkaran penuh.

Untuk menggambar 125°, tarik satu sinar, tempatkan pusat alat di vertex, beri tanda pada 125° pada skala yang benar, dan tarik sinar kedua melewati tanda. Untuk sudut CCW 215° dari sinar horizontal kanan, gambar arah 145° searah jarum jam (ke bagian bawah kiri), kemudian tandai busur besar yang ditentukan. Untuk 270° CCW, arah akhir ke bawah. Kesalahan lazim ialah menggambar sudut kecil yang sinarnya benar tetapi menandai daerah yang salah. Lakukan pengukuran ulang sebagai pemeriksaan.

## 7. Dua konstruksi jangka

![Konstruksi bisektor dan salin sudut memakai dua jarak jangka.](assets/angle-compass.svg)

### Pembagi sudut

Untuk sudut kecil nondegenerat dari sinar OA dan OB: pilih radius tetap, gambar busur dari O memotong OA dan OB di P,Q. Pilih radius kedua yang sama untuk kedua pusat P,Q dan cukup besar sehingga dua busur berpotongan di dalam sudut yang dipilih; ambil titik M yang bukan O. Tarik sinar OM. Karena \(OP=OQ\), \(PM=QM\), dan OM sama, dua segitiga OPM dan OQM punya panjang sisi bersesuaian sama. Berdasarkan kriteria SSS (dibahas kemudian), ukuran sudut pada O sama. Jadi prosedur menghasilkan pembagi sudut kecil. Untuk sudut refleks, ambil sinar berlawanan dengan pembagi sudut kecil; kedua daerah besar menjadi setara. Sudut lurus dapat dibagi dengan garis tegak lurus ke sisi terpilih; nol/penuh memerlukan konvensi khusus. Uji dengan busur derajat, tetapi bukti SSS bukan hasil ukur.

### Menyalin sudut ke pangkal lain

Diberikan sudut dengan vertex O dan sinar pertama, serta sinar awal baru dari O'. Ambil radius r>0, potong kedua sinar lama di P,Q, dan sinar awal baru di P'. Pertahankan \(O'P'=OP=OQ=r\). Ukur panjang tali busur \(PQ\) dengan jangka, gambar busur berpusat di P' sejauh \(PQ\). Potong dengan lingkaran beradius r dari O'; pilih Q' pada sisi sesuai orientasi. Tarik sinar O'Q'. Segitiga \(OPQ\), \(O'P'Q'\) sama panjang sisi \(r,r,PQ\). SSS menjamin ukuran sudut kecil sama; jika sudut awal refleks, tandai daerah refleks yang sama. Jika sudut nol, sinar akhir berimpit; jika lurus, arah berlawanan. Pemilihan sisi menentukan orientasi, bukan ukuran kecil.

## 8. Laboratorium sudut bertolak belakang dan busur keliling

Dua garis berbeda yang berpotongan membentuk empat sudut. Ukur pasangan yang berhadapan pada dua atau tiga konfigurasi. Prediksi: sudut bertolak belakang (*vertical angles*, dari *vertex*) sama ukuran. Bukti sederhana: jika sudut berhadapan A,A' dan sudut tetangga B, keduanya membentuk pasangan linear dengan B. Maka \(m(A)+m(B)=180\) dan \(m(A')+m(B)=180\). Kurangkan \(m(B)\), diperoleh \(m(A)=m(A')\). Pasangan lainnya sama dengan alasan identik. 

Bagi dua sudut bersebelahan yang bersama-sama membentuk lurus. Misal ukurannya \(\alpha\) dan \(180^\circ-\alpha\). Jumlah separuh masing-masing \(\alpha/2+(180-\alpha)/2=90^\circ\). Jadi sudut di antara kedua bisektor dalam setengah bidang adalah siku-siku; eksperimen ulang menguji gambar, bukti berlaku umum. Bagian pembuktian formal dilanjutkan ke §1.4 R8.

Eksperimen lain: buat lingkaran besar dengan jangka, tandai A,B dan pilih satu busur AB. Pilih titik X pada busur komplemennya, gambar XA dan XB, ukur sudut AXB. Pindahkan X beberapa kali tetapi tetap di busur komplemen (hindari A dan B). Dugaan yang diuji: sudut-sudut keliling yang menghadap busur tetap itu mempunyai ukuran sama. Jangan memilih X pada busur tetap lalu mengharapkan ukuran sama. Bukti umum menunggu teorema lingkaran pada R8 Bab 5. Catat hasil ukur sebagai observasi, bukan pembuktian.

## 9. Latihan visual dan latihan hitung

Untuk latihan penamaan multipel, bayangkan empat sinar berawal di P: PQ ke kanan, PR ke atas-kanan membentuk 40°, PS ke atas, dan PT ke kiri. Sudut internal QPR dinamai dari Q melalui vertex P ke R, ukuran 40°. RPS adalah 50°; QPS adalah 90°; QPT lurus. Jika busur memutar dari S ke Q secara CCW, namanya SPQ dan ukurannya 270°. Nama ∠P saja ambigu karena empat sinar memberi banyak daerah. Jika diperlukan, gambar dua sinar tambahan dan namai tiga sudut dengan huruf vertex di tengah.


![Delapan diagram untuk estimasi sudut dan pembacaan busur.](assets/angle-reading.svg)

1. **L1.** Tanpa busur derajat, cocokkan arah dan jenis sudut panel A pada gambar di bawah. Kemudian ukur.
2. **L2.** Tanpa busur derajat, cocokkan arah dan jenis sudut panel B pada gambar di bawah. Kemudian ukur.
3. **L3.** Tanpa busur derajat, cocokkan arah dan jenis sudut panel C pada gambar di bawah. Kemudian ukur.
4. **L4.** Tanpa busur derajat, cocokkan arah dan jenis sudut panel D pada gambar di bawah. Kemudian ukur.
5. **L5.** Tanpa busur derajat, cocokkan arah dan jenis sudut panel E pada gambar di bawah. Kemudian ukur.
6. **L6.** Tanpa busur derajat, cocokkan arah dan jenis sudut panel F pada gambar di bawah. Kemudian ukur.
7. **L7.** Tanpa busur derajat, cocokkan arah dan jenis sudut panel G pada gambar di bawah. Kemudian ukur.
8. **L8.** Tanpa busur derajat, cocokkan arah dan jenis sudut panel H pada gambar di bawah. Kemudian ukur.
9. **L9.** Gambar sudut 35° CCW mulai dari sinar horizontal kanan, tandai daerah.
10. **L10.** Gambar sudut 90° CCW mulai dari sinar horizontal kanan, tandai daerah.
11. **L11.** Gambar sudut 124° CCW mulai dari sinar horizontal kanan, tandai daerah.
12. **L12.** Gambar sudut 205° CCW mulai dari sinar horizontal kanan, tandai daerah.
13. **L13.** Gambar sudut 275° CCW mulai dari sinar horizontal kanan, tandai daerah.
14. **L14.** Gambar sudut 62° CCW mulai dari sinar horizontal kanan, tandai daerah.
15. **L15.** Gambar sudut 135° CCW mulai dari sinar horizontal kanan, tandai daerah.
16. **L16.** Gambar sudut 165° CCW mulai dari sinar horizontal kanan, tandai daerah.
17. **L17.** Gambar sudut 225° CCW mulai dari sinar horizontal kanan, tandai daerah.
18. **L18.** Gambar sudut 240° CCW mulai dari sinar horizontal kanan, tandai daerah.
19. **L19.** Keliling lingkaran 30 cm, sudut pusat 30°. Panjang busur?
20. **L20.** Keliling lingkaran 36 cm, sudut pusat 45°. Panjang busur?
21. **L21.** Keliling lingkaran 42 cm, sudut pusat 60°. Panjang busur?
22. **L22.** Keliling lingkaran 48 cm, sudut pusat 75°. Panjang busur?
23. **L23.** Keliling lingkaran 54 cm, sudut pusat 90°. Panjang busur?
24. **L24.** Keliling lingkaran 60 cm, sudut pusat 120°. Panjang busur?
25. **L25.** Keliling lingkaran 66 cm, sudut pusat 150°. Panjang busur?
26. **L26.** Keliling lingkaran 72 cm, sudut pusat 180°. Panjang busur?
27. **L27.** Keliling lingkaran 78 cm, sudut pusat 225°. Panjang busur?
28. **L28.** Keliling lingkaran 84 cm, sudut pusat 240°. Panjang busur?
29. **L29.** Keliling lingkaran 90 cm, sudut pusat 270°. Panjang busur?
30. **L30.** Keliling lingkaran 96 cm, sudut pusat 330°. Panjang busur?
31. **L31.** Radius luar 2 cm, radius dalam 1 cm, juring dari 0° ke 25° CCW. Luas eksak?
32. **L32.** Radius luar 3 cm, juring dari 30° ke 65° CCW. Luas eksak?
33. **L33.** Radius luar 4 cm, juring dari 60° ke 105° CCW. Luas eksak?
34. **L34.** Radius luar 5 cm, radius dalam 1 cm, juring dari 90° ke 145° CCW. Luas eksak?
35. **L35.** Radius luar 6 cm, juring dari 120° ke 185° CCW. Luas eksak?
36. **L36.** Radius luar 7 cm, juring dari 0° ke 75° CCW. Luas eksak?
37. **L37.** Radius luar 2 cm, radius dalam 1 cm, juring dari 30° ke 115° CCW. Luas eksak?
38. **L38.** Radius luar 3 cm, juring dari 60° ke 155° CCW. Luas eksak?
39. **L39.** Radius luar 4 cm, juring dari 90° ke 195° CCW. Luas eksak?
40. **L40.** Radius luar 5 cm, radius dalam 1 cm, juring dari 120° ke 235° CCW. Luas eksak?
41. **L41.** Radius luar 6 cm, juring dari 0° ke 125° CCW. Luas eksak?
42. **L42.** Radius luar 7 cm, juring dari 30° ke 165° CCW. Luas eksak?
43. **L43.** Radius luar 2 cm, radius dalam 1 cm, juring dari 60° ke 205° CCW. Luas eksak?
44. **L44.** Radius luar 3 cm, juring dari 90° ke 245° CCW. Luas eksak?
45. **L45.** Radius luar 4 cm, juring dari 120° ke 285° CCW. Luas eksak?
46. **L46.** Radius luar 5 cm, radius dalam 1 cm, juring dari 0° ke 175° CCW. Luas eksak?
47. **L47.** Luas cincin sepusat beradius 1 dan 4 cm?
48. **L48.** Luas cincin sepusat beradius 2 dan 6 cm?
49. **L49.** Luas cincin sepusat beradius 3 dan 6 cm?
50. **L50.** Luas cincin sepusat beradius 1 dan 5 cm?
51. **L51.** Luas cincin sepusat beradius 2 dan 5 cm?
52. **L52.** Luas cincin sepusat beradius 3 dan 7 cm?
53. **L53.** Model bola dengan keliling besar 40000 km, lintang -18° (utara positif); jarak sepanjang meridian ke ekuator?
54. **L54.** Model bola dengan keliling besar 40000 km, lintang 28° (utara positif); jarak sepanjang meridian ke Kutub Utara?
55. **L55.** Model bola dengan keliling besar 40000 km, lintang 41° (utara positif); jarak sepanjang meridian ke ekuator?
56. **L56.** Model bola dengan keliling besar 40000 km, lintang -12° (utara positif); jarak sepanjang meridian ke Kutub Utara?
57. **L57.** Model bola dengan keliling besar 40000 km, lintang 60° (utara positif); jarak sepanjang meridian ke ekuator?
58. **L58.** Model bola dengan keliling besar 40000 km, lintang 7° (utara positif); jarak sepanjang meridian ke Kutub Utara?
59. **L59.** Sepasang sudut linear berukuran $(2x+3)^\circ$ dan 173°. Cari x serta sudut pertama.
60. **L60.** Sepasang sudut linear berukuran $(3x+4)^\circ$ dan 167°. Cari x serta sudut pertama.
61. **L61.** Sepasang sudut linear berukuran $(4x+5)^\circ$ dan 159°. Cari x serta sudut pertama.
62. **L62.** Sepasang sudut linear berukuran $(5x+6)^\circ$ dan 149°. Cari x serta sudut pertama.
63. **L63.** Sepasang sudut linear berukuran $(2x+7)^\circ$ dan 161°. Cari x serta sudut pertama.
64. **L64.** Sepasang sudut linear berukuran $(3x+3)^\circ$ dan 156°. Cari x serta sudut pertama.
65. **L65.** Sepasang sudut linear berukuran $(4x+4)^\circ$ dan 144°. Cari x serta sudut pertama.
66. **L66.** Sepasang sudut linear berukuran $(5x+5)^\circ$ dan 130°. Cari x serta sudut pertama.
67. **L67.** Luas cakram 60 cm²; gambar sudut 45° CCW dan hitung luas juring.
68. **L68.** Luas cakram 60 cm²; gambar sudut 90° CCW dan hitung luas juring.
69. **L69.** Luas cakram 60 cm²; gambar sudut 130° CCW dan hitung luas juring.
70. **L70.** Luas cakram 60 cm²; gambar sudut 215° CCW dan hitung luas juring.
71. **L71.** Luas cakram 60 cm²; gambar sudut 300° CCW dan hitung luas juring.
72. **L72.** Apa beda notasi R8 dan R1 untuk dua sinar yang sama?
73. **L73.** Dari kanan ke atas CCW 90°, berapa dari atas ke kanan CCW?
74. **L74.** Sinar berimpit: apakah hanya ada sudut nol?
75. **L75.** Dua sinar berlawanan: dua sudut sebagai objek sama?
76. **L76.** Sudut A=30° dan B=50°, apakah A subset B?
77. **L77.** Sudut yang bersebelahan dengan interior bertumpuk boleh dijumlahkan langsung?
78. **L78.** Berapa masing-masing hasil pembagian 254°?
79. **L79.** Jika A dan B suplementer, A=65°, B?
80. **L80.** Jika A dan B komplementer, B=37°, A?
81. **L81.** Sudut 37° dan 143° berhadapan dalam dua garis. Mungkinkah keduanya vertikal?
82. **L82.** Sudut 84° dan 96° merupakan pasangan linear. Sudut antara bisektor?
83. **L83.** Tulis konvers dari 'jika sudut nol maka Q,P,M segaris' dan uji.
84. **L84.** Mengapa pusat alat busur derajat harus tepat di vertex?
85. **L85.** Gambar bisektor dengan jangka untuk sudut lancip (contoh 64°).
86. **L86.** Salin sudut 130° dari sinar lama ke sinar baru memakai jangka.
87. **L87.** Eksperimen pilih X pada lingkaran menghadap busur AB tetap. Bagaimana uji?
88. **L88.** Apa satuan luas bila jari-jari dalam mm?
89. **L89.** Dua sudut punya ukuran 45°. Apakah identik sebagai objek?
90. **L90.** Apakah 1° bujur di semua lintang sama panjang?
91. **L91.** Jelaskan status asumsi area disk $\pi r^2$ dan kesamaan rasio sektor saat radius berubah.

## 10. Pembahasan latihan

1. **L1.** Sekitar 25°, lancip; nama $\angle QPM$ dengan P vertex, busur terpilih.
2. **L2.** Sekitar 65°, lancip; nama $\angle QPM$ dengan P vertex, busur terpilih.
3. **L3.** Sekitar 220°, refleks; nama $\angle QPM$ dengan P vertex, busur terpilih.
4. **L4.** Sekitar 42°, lancip; nama $\angle QPM$ dengan P vertex, busur terpilih.
5. **L5.** Sekitar 140°, tumpul; nama $\angle QPM$ dengan P vertex, busur terpilih.
6. **L6.** Sekitar 90°, siku; nama $\angle QPM$ dengan P vertex, busur terpilih.
7. **L7.** Sekitar 165°, tumpul; nama $\angle QPM$ dengan P vertex, busur terpilih.
8. **L8.** Sekitar 310°, refleks; nama $\angle QPM$ dengan P vertex, busur terpilih.
9. **L9.** Ukur 35° dari kanan berlawanan jarum jam, tarik sinar dan busur tersebut.
10. **L10.** Ukur 90° dari kanan berlawanan jarum jam, tarik sinar dan busur tersebut.
11. **L11.** Ukur 124° dari kanan berlawanan jarum jam, tarik sinar dan busur tersebut.
12. **L12.** Arah akhir 155° searah jarum jam, tetapi tandai busur besar 205° CCW.
13. **L13.** Arah akhir 85° searah jarum jam, tetapi tandai busur besar 275° CCW.
14. **L14.** Ukur 62° dari kanan berlawanan jarum jam, tarik sinar dan busur tersebut.
15. **L15.** Ukur 135° dari kanan berlawanan jarum jam, tarik sinar dan busur tersebut.
16. **L16.** Ukur 165° dari kanan berlawanan jarum jam, tarik sinar dan busur tersebut.
17. **L17.** Arah akhir 135° searah jarum jam, tetapi tandai busur besar 225° CCW.
18. **L18.** Arah akhir 120° searah jarum jam, tetapi tandai busur besar 240° CCW.
19. **L19.** $s=30/360\cdot30=\frac{5}{2}$ cm.
20. **L20.** $s=45/360\cdot36=\frac{9}{2}$ cm.
21. **L21.** $s=60/360\cdot42=7$ cm.
22. **L22.** $s=75/360\cdot48=10$ cm.
23. **L23.** $s=90/360\cdot54=\frac{27}{2}$ cm.
24. **L24.** $s=120/360\cdot60=20$ cm.
25. **L25.** $s=150/360\cdot66=\frac{55}{2}$ cm.
26. **L26.** $s=180/360\cdot72=36$ cm.
27. **L27.** $s=225/360\cdot78=\frac{195}{4}$ cm.
28. **L28.** $s=240/360\cdot84=56$ cm.
29. **L29.** $s=270/360\cdot90=\frac{135}{2}$ cm.
30. **L30.** $s=330/360\cdot96=88$ cm.
31. **L31.** Sudut 25°. Luas $\frac{5}{24}\pi$ cm².
32. **L32.** Sudut 35°. Luas $\frac{7}{8}\pi$ cm².
33. **L33.** Sudut 45°. Luas $2\pi$ cm².
34. **L34.** Sudut 55°. Luas $\frac{11}{3}\pi$ cm².
35. **L35.** Sudut 65°. Luas $\frac{13}{2}\pi$ cm².
36. **L36.** Sudut 75°. Luas $\frac{245}{24}\pi$ cm².
37. **L37.** Sudut 85°. Luas $\frac{17}{24}\pi$ cm².
38. **L38.** Sudut 95°. Luas $\frac{19}{8}\pi$ cm².
39. **L39.** Sudut 105°. Luas $\frac{14}{3}\pi$ cm².
40. **L40.** Sudut 115°. Luas $\frac{23}{3}\pi$ cm².
41. **L41.** Sudut 125°. Luas $\frac{25}{2}\pi$ cm².
42. **L42.** Sudut 135°. Luas $\frac{147}{8}\pi$ cm².
43. **L43.** Sudut 145°. Luas $\frac{29}{24}\pi$ cm².
44. **L44.** Sudut 155°. Luas $\frac{31}{8}\pi$ cm².
45. **L45.** Sudut 165°. Luas $\frac{22}{3}\pi$ cm².
46. **L46.** Sudut 175°. Luas $\frac{35}{3}\pi$ cm².
47. **L47.** $\pi(4^2-1^2)=15\pi$ cm².
48. **L48.** $\pi(6^2-2^2)=32\pi$ cm².
49. **L49.** $\pi(6^2-3^2)=27\pi$ cm².
50. **L50.** $\pi(5^2-1^2)=24\pi$ cm².
51. **L51.** $\pi(5^2-2^2)=21\pi$ cm².
52. **L52.** $\pi(7^2-3^2)=40\pi$ cm².
53. **L53.** Sudut lintasan 18°; jarak $2000$ km.
54. **L54.** Sudut lintasan 62°; jarak $\frac{62000}{9}$ km.
55. **L55.** Sudut lintasan 41°; jarak $\frac{41000}{9}$ km.
56. **L56.** Sudut lintasan 102°; jarak $\frac{34000}{3}$ km.
57. **L57.** Sudut lintasan 60°; jarak $\frac{20000}{3}$ km.
58. **L58.** Sudut lintasan 83°; jarak $\frac{83000}{9}$ km.
59. **L59.** $2x+3+173=180$, jadi $x=2$, ukuran 7°.
60. **L60.** $3x+4+167=180$, jadi $x=3$, ukuran 13°.
61. **L61.** $4x+5+159=180$, jadi $x=4$, ukuran 21°.
62. **L62.** $5x+6+149=180$, jadi $x=5$, ukuran 31°.
63. **L63.** $2x+7+161=180$, jadi $x=6$, ukuran 19°.
64. **L64.** $3x+3+156=180$, jadi $x=7$, ukuran 24°.
65. **L65.** $4x+4+144=180$, jadi $x=8$, ukuran 36°.
66. **L66.** $5x+5+130=180$, jadi $x=9$, ukuran 50°.
67. **L67.** Luas $(45/360)60=\frac{15}{2}$ cm²; daerah terpilih.
68. **L68.** Luas $(90/360)60=15$ cm²; daerah terpilih.
69. **L69.** Luas $(130/360)60=\frac{65}{3}$ cm²; daerah terpilih.
70. **L70.** Luas $(215/360)60=\frac{215}{6}$ cm²; daerah refleks.
71. **L71.** Luas $(300/360)60=50$ cm²; daerah refleks.
72. **L72.** R8 memilih lewat konteks dan busur; R1 dengan urutan CCW eksplisit menentukan daerah.
73. **L73.** 270°.
74. **L74.** Ada pilihan nol dan penuh 360°, notasi R1 biasa untuk nol.
75. **L75.** Tidak, dua setengah bidang berbeda, keduanya ukuran 180°.
76. **L76.** Belum tentu; perbandingan ukuran tidak menentukan posisi.
77. **L77.** Tidak, bagian irisan dihitung dua kali.
78. **L78.** 127°,127°; bisektor berada pada daerah refleks.
79. **L79.** 115°.
80. **L80.** 53°.
81. **L81.** Bukan pasangan vertikal karena ukuran berbeda; keduanya mungkin tetangga suplementer.
82. **L82.** 42°+48°=90°.
83. **L83.** Jika Q,P,M segaris maka sudut nol. Salah, sinar berlawanan memberi 180°.
84. **L84.** Skala mengukur arah sinar dari satu pusat yang sama; translasi alat dapat mengubah perpotongan.
85. **L85.** Busur dari vertex memotong sinar; busur dengan radius sama dari dua potong mencapai titik interior; hubungkan. Tiap bagian 32°.
86. **L86.** Salin radius dua sisi, jarak tali busur, pilih sisi orientasi; SSS menjamin ukuran.
87. **L87.** Pilih beberapa X pada busur komplemen, ukur AXB dan catat variasi; dugaan sama, bukti menyusul.
88. **L88.** mm², bukan mm.
89. **L89.** Tidak; vertex, sinar dan daerah bisa berbeda.
90. **L90.** Tidak; formula 1000/9 km per derajat memakai keliling besar model dan berlaku pada ekuator atau meridian, bukan semua paralel lintang.
91. **L91.** Di sini diasumsikan; pembuktian dilasi/area menyusul.

## 11. Evaluasi penguasaan (25 soal)

1. **U1.** Keliling lingkaran 24 cm, sudut pusat 45°. Panjang busur?
2. **U2.** Keliling lingkaran 36 cm, sudut pusat 90°. Panjang busur?
3. **U3.** Keliling lingkaran 48 cm, sudut pusat 135°. Panjang busur?
4. **U4.** Keliling lingkaran 60 cm, sudut pusat 180°. Panjang busur?
5. **U5.** Keliling lingkaran 72 cm, sudut pusat 225°. Panjang busur?
6. **U6.** Radius luar 3 cm, juring dari 15° ke 80° CCW. Luas eksak?
7. **U7.** Radius luar 4 cm, radius dalam 1 cm, juring dari 35° ke 105° CCW. Luas eksak?
8. **U8.** Radius luar 5 cm, juring dari 55° ke 130° CCW. Luas eksak?
9. **U9.** Radius luar 6 cm, radius dalam 1 cm, juring dari 75° ke 155° CCW. Luas eksak?
10. **U10.** Radius luar 7 cm, juring dari 95° ke 180° CCW. Luas eksak?
11. **U11.** Model bola dengan keliling besar 40000 km, lintang 35° (utara positif); jarak sepanjang meridian ke ekuator?
12. **U12.** Model bola dengan keliling besar 40000 km, lintang -17° (utara positif); jarak sepanjang meridian ke Kutub Utara?
13. **U13.** Model bola dengan keliling besar 40000 km, lintang 52° (utara positif); jarak sepanjang meridian ke ekuator?
14. **U14.** Apa beda notasi R8 dan R1 untuk dua sinar yang sama?
15. **U15.** Dari kanan ke atas CCW 90°, berapa dari atas ke kanan CCW?
16. **U16.** Sinar berimpit: apakah hanya ada sudut nol?
17. **U17.** Dua sinar berlawanan: dua sudut sebagai objek sama?
18. **U18.** Sudut A=30° dan B=50°, apakah A subset B?
19. **U19.** Sudut yang bersebelahan dengan interior bertumpuk boleh dijumlahkan langsung?
20. **U20.** Berapa masing-masing hasil pembagian 254°?
21. **U21.** Jika A dan B suplementer, A=65°, B?
22. **U22.** Jika A dan B komplementer, B=37°, A?
23. **U23.** Sudut 37° dan 143° berhadapan dalam dua garis. Mungkinkah keduanya vertikal?
24. **U24.** Sudut 84° dan 96° merupakan pasangan linear. Sudut antara bisektor?
25. **U25.** Tulis konvers dari 'jika sudut nol maka Q,P,M segaris' dan uji.

## 12. Pembahasan evaluasi (buka sesudah selesai)

1. **U1.** $s=45/360\cdot24=3$ cm.
2. **U2.** $s=90/360\cdot36=9$ cm.
3. **U3.** $s=135/360\cdot48=18$ cm.
4. **U4.** $s=180/360\cdot60=30$ cm.
5. **U5.** $s=225/360\cdot72=45$ cm.
6. **U6.** Sudut 65°. Luas $\frac{13}{8}\pi$ cm².
7. **U7.** Sudut 70°. Luas $\frac{35}{12}\pi$ cm².
8. **U8.** Sudut 75°. Luas $\frac{125}{24}\pi$ cm².
9. **U9.** Sudut 80°. Luas $\frac{70}{9}\pi$ cm².
10. **U10.** Sudut 85°. Luas $\frac{833}{72}\pi$ cm².
11. **U11.** Sudut lintasan 35°; jarak $\frac{35000}{9}$ km.
12. **U12.** Sudut lintasan 107°; jarak $\frac{107000}{9}$ km.
13. **U13.** Sudut lintasan 52°; jarak $\frac{52000}{9}$ km.
14. **U14.** R8 memilih lewat konteks dan busur; R1 dengan urutan CCW eksplisit menentukan daerah.
15. **U15.** 270°.
16. **U16.** Ada pilihan nol dan penuh 360°, notasi R1 biasa untuk nol.
17. **U17.** Tidak, dua setengah bidang berbeda, keduanya ukuran 180°.
18. **U18.** Belum tentu; perbandingan ukuran tidak menentukan posisi.
19. **U19.** Tidak, bagian irisan dihitung dua kali.
20. **U20.** 127°,127°; bisektor berada pada daerah refleks.
21. **U21.** 115°.
22. **U22.** 53°.
23. **U23.** Bukan pasangan vertikal karena ukuran berbeda; keduanya mungkin tetangga suplementer.
24. **U24.** 42°+48°=90°.
25. **U25.** Jika Q,P,M segaris maka sudut nol. Salah, sinar berlawanan memberi 180°.

## 13. Remediasi dan batas materi

Jika sudut refleks tertukar dengan sudut kecil, tandai busur dahulu. Jika penjumlahan sudut gagal, periksa interior dan sinar bersama. Jika busur/juring tertukar, lihat satuan. Gunakan eksperimen jangka sebagai intuisi dan alasan SSS sebagai prasyarat yang akan dibuktikan, bukan klaim telah dibuktikan di sini. Selanjutnya R8 §1.4 pembuktian.

**Kredit:** Lang–Murrow, *Geometry: A High School Course*, R8 Bab 1 §3 hlm. 13–29 hingga heading §4. Serge Lang, *Basic Mathematics*, R1 Bab 5 §§1–2 hlm. 107–120 hingga heading §3. Definisi sudut daerah dalam dua sumber dan konvensi CCW R1 vs kontekstual R8 diperjelas; penjumlahan mensyaratkan interior tidak bertumpang tindih, kasus nol/penuh, model bumi, juring dan annulus, eksperimen serta konstruksi ditulis secara orisinal. Fakta luas lingkaran dan skala, SSS, geometri lingkaran dan tegak lurus dinyatakan sebagai asumsi/jembatan sejauh belum dibuktikan di bagian khusus.
