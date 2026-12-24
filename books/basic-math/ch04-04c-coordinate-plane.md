# Bab 4.4 C — Bidang koordinat, plot titik dan diagram pencar

**Prasyarat:** garis bilangan Bab 2.2, pasangan solusi Bab 4.4 A. Geometri formal jarak, sudut dan transformasi akan dibuktikan lebih dalam dalam High School Geometry; di sini fokus representasi posisi.

## 1. Mengapa diperlukan dua sumbu?

Pada garis bilangan, satu angka real memilih satu titik setelah asal dan satuan panjang ditetapkan. Di permukaan datar dua dimensi, satu angka saja tidak cukup untuk memilih satu titik: semua titik yang berada pada garis vertikal tertentu mempunyai koordinat horizontal sama. Kita memerlukan dua angka.

**Plane** (bidang) berasal dari Latin *planus*, datar. Dua garis berpotongan yang berbeda menentukan satu bidang; ini fakta geometri yang akan dipelajari lebih lanjut. **Coordinate system** (sistem koordinat) berasal dari keluarga Latin *co-* (bersama) dan *ordinare* (mengatur); aturan yang menghubungkan posisi dengan angka.

**Rectangular** (persegi-siku) dari *rectus* (lurus/tepat) dan *angulus* (sudut); sistem ini memakai dua sumbu saling tegak lurus, bertemu di nol. Nama Cartesian sering dipakai karena sejarah geometri analitik René Descartes, bukan berarti hanya ada satu jenis koordinat.

Kita memilih sumbu horizontal $x$ dengan arah positif ke kanan, sumbu vertikal $y$ positif ke atas. Keduanya memiliki **origin** (asal), dari Latin *origo*, awal, pada $(0,0)$. Satuan jarak pada setiap sumbu dibaca dari skala. Pada kertas, kita biasa memakai satuan visual sama; grafik yang sengaja memakai skala berbeda tetap dapat dibaca jika label jelas, tetapi sudut dan bentuk visual dapat terdistorsi.

## 2. Pasangan terurut dan bijeksi posisi

**Abscissa** (absis, koordinat horizontal) dari Latin *abscissa*, dipotong; **ordinate** (ordinat, koordinat vertikal) dari keluarga *ordinare*. Pada setiap pasangan $(a,b)$, pilih titik berjarak bertanda $a$ dari asal pada arah $x$, lalu $b$ pada arah $y$.

Secara geometri, buat garis sejajar sumbu $y$ melalui koordinat $a$ di sumbu horizontal, dan garis sejajar sumbu $x$ melalui $b$ di sumbu vertikal. Titik perpotongannya unik. Sebaliknya setiap titik memiliki proyeksi unik pada kedua sumbu, sehingga menentukan satu pasangan real.

Ini adalah korespondensi satu-satu (bijeksi; dari Latin *bi-* dua dan *jicere* melempar melalui istilah *bijection*): pemetaan dua arah tanpa dua pasangan berbeda berbagi titik.

**Epistemologi:** korespondensi tersebut bergantung pada pilihan asal, arah dan satuan. Mengubah sistem koordinat dapat mengubah angka tanpa mengubah titik geometris. Titik bukan secara intrinsik angka $(3,5)$ sebelum sistem ditetapkan. 

Untuk $(3,-2)$, bergerak tiga satuan ke kanan, dua ke bawah. Untuk $(-4,1)$, empat ke kiri, satu ke atas. Untuk $(0,-3)$, tidak bergerak horizontal; titik berada tepat di sumbu vertikal. Koordinat bertanda bukan jarak negatif secara fisik; jarak horizontal adalah $|a|$, sedangkan tanda menunjukkan arah. 

Jangan menukar koordinat: $(2,-1)$ dan $(-1,2)$ mempunyai posisi berbeda. Bila urutan nama $(y,x)$ dipilih dalam tabel tertentu, konsisten dengan cara memetakannya, jangan otomatis memakai urutan terbalik ketika menggambar sumbu $x,y$.

## 3. Kuadran, garis batas, skala pecahan

**Quadrant** (kuadran) dari Latin *quadrans*, seperempat. Dua sumbu membagi bidang menjadi empat daerah terbuka; sumbunya sendiri tidak termasuk kuadran.

| Kuadran | Kondisi horizontal | Kondisi vertikal |
|---|---|---|
| I (kanan atas) | $x>0$ | $y>0$ |
| II (kiri atas) | $x<0$ | $y>0$ |
| III (kiri bawah) | $x<0$ | $y<0$ |
| IV (kanan bawah) | $x>0$ | $y<0$ |

Urutan I → II → III → IV berlawanan arah jarum jam. Jika $x=0$ di sumbu $y$; jika $y=0$ di sumbu $x$; keduanya nol di asal. Titik pada sumbu bukan kuadran I/II/III/IV. Jika $a=-5/2$, letaknya di tengah −2 dan −3; jika $b=7/4$, di antara 1 dan 2, tiga perempat jarak dari 1. Desimal dan irasional boleh menjadi koordinat real; jika $\sqrt2$ tak dapat ditandai eksak oleh penggaris, sketsa pendekatan ditandai sebagai aproksimasi, bukan definisi baru.

![Kisi koordinat kiri untuk contoh kuadran dan sumbu, kisi kanan sebagai latihan membaca posisi huruf.](assets/coordinate-points.svg)

Pada panel kiri:
- A $(-4,3)$ kuadran II; B $(3,4)$ I; C $(-3,-2)$ III; D $(4,-3)$ IV.
- E $(0,4)$ di sumbu $y$; F $(-4,0)$ sumbu $x$; O $(0,0)$ asal; G $(3/2,-5/2)$ IV.

Untuk panel kanan, baca P,Q,R,S,T,U tanpa melihat jawaban: P $(2,-1)$, Q $(-3,2)$, R $(0,-4)$, S $(4,0)$, T $(-5/2,-7/2)$ dan U $(1,4)$. Sumber latihan 7.38 meminta membaca banyak titik pada kisi; gambar orisinal ini melatih keluarga tersebut. 

## 4. Prosedur menggambar dan membaca kembali

1. Nyatakan skala setiap sumbu.
2. Mulai dari asal dan pilih absis.
3. Bergerak sejajar sumbu vertikal sesuai ordinat; beri satu titik.
4. Jika banyak titik, labeli bila diperlukan. Tidak harus selalu menggambar jalur langkah atau panah; panah ilustrasi sumber digunakan hanya sebagai bantuan, bukan bagian titik.
5. Baca balik koordinat dengan memproyeksikan titik ke sumbu dan cek tanda.

Jangan menghubungkan titik secara otomatis. Jika tugas hanya memplot pasangan, setiap titik berdiri sendiri. Jika tugas memvisualisasikan grafik suatu persamaan, semua solusi termasuk titik yang belum digambar perlu dipertimbangkan. Gambar sejumlah titik memberi petunjuk, tetapi kesimpulan seluruh garis memerlukan alasan.

## 5. Sepuluh solusi pada suatu hubungan linear

Untuk $y=3x-2$, ambil sepuluh nilai $x$ antara −5 dan 4.

| $x$ | −5 | −4 | −3 | −2 | −1 | 0 | 1 | 2 | 3 | 4 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| $y$ | −17 | −14 | −11 | −8 | −5 | −2 | 1 | 4 | 7 | 10 |

Jika menggambarkan semua titik ini, pilih skala yang memuat −17 sampai 10. Tampak tersusun sepanjang garis. Untuk setiap $x$ real, $y=3x-2$; pada $x=0$ potongan vertikal −2, yang merupakan konstanta. Jika $x$ bertambah tepat 1, $y$ berubah sebanyak $3(x+1)-2-(3x-2)=3$.

Jika $x$ berubah $d$, perubahan $y$ adalah $3d$. Ini alasan aljabar atas pola tabel, bukan hanya menebak garis dari sepuluh titik. Bukti bahwa seluruh grafik merupakan garis dan klasifikasi intersep akan dikembangkan pada bab 4.4 D.

## 6. Diagram pencar: pola tidak sama dengan bukti kausal

**Scatter diagram** (diagram pencar) ialah plot pasangan pengamatan tanpa menghubungkan titik menjadi kurva yang dipaksakan. Kata *scatter* berasal dari bentuk Inggris pertengahan bermakna menyebarkan. **Correlation** (korelasi) terkait Latin *relatio* dan awalan *co-* (berhubungan bersama), ukuran/istilah mengenai keterkaitan variasi dua besaran. Di sini kita hanya mengamati pola kualitatif, belum menghitung koefisien korelasi.

Jika saat masukan bertambah keluaran cenderung bertambah, ada tren positif. Jika keluaran cenderung berkurang, tren negatif. Jika tidak terlihat pola urutan, tidak ada tren linear yang jelas pada data itu; jangan menyimpulkan pasti tidak ada hubungan. Pola melengkung atau data kurang dapat menyembunyikan relasi. Jika dua titik memiliki $x$ sama dan $y$ berbeda, diagram data tetap sah, tetapi bukan grafik fungsi deterministik tunggal. 

![Empat pola diagram pencar orisinal: tren naik, turun, tidak jelas, dan pola melengkung.](assets/scatter-patterns.svg)

Empat set data di panel:
- I: $(1,2),(2,3),(3,3),(4,5),(5,5),(6,7),(7,6),(8,9)$; kecenderungan naik walau tidak setiap nilai berurutan naik.
- II: $(1,9),(2,8),(3,8),(4,6),(5,7),(6,4),(7,3),(8,2)$; turun secara umum.
- III: $(1,7),(2,3),(3,8),(4,1),(5,6),(6,4),(7,8),(8,2)$; tren tidak jelas, variasi besar.
- IV: $(1,8),(2,5),(3,3),(4,1),(5,1),(6,3),(7,5),(8,8)$; hubungan berbentuk U, bukan monoton.

Sumber memberi empat keluarga data observasional: durasi sebelum/sesudah perlakuan, tekanan produksi dan cacat, absensi/waktu terlambat, ukuran pesanan dan biaya satuan. Kita gunakan keluarga ekuivalen orisinal tanpa data asli atau klaim kausal: durasi tugas sebelum/sesudah perubahan prosedur, intensitas proses dan jumlah cacat, jam absensi dan keterlambatan (data sintetis tanpa penilaian individu), jumlah unit dan biaya per unit.

Pola naik atau turun tidak membuktikan bahwa satu peubah menyebabkan yang lain. Faktor ketiga, pemilihan sampel dan variasi acak perlu dikendalikan dalam studi nyata.

## 7. Lima review sumber

- $\left(\frac{24x^6y^7}{8x^2y^3}\right)^4=81x^{16}y^{16}$, domain $x,y\ne0$.
- Relasi yang menyatakan dua ekspresi sama disebut persamaan, bukan identitas otomatis.
- $4xy(xy-3x+2y)-xy(5xy-7x)-8xy^2=-x^2y^2-5x^2y$.
- $x+4=x-1$ adalah kontradiksi: $4=-1$.
- Sistem beberapa sumbu yang digunakan untuk menempatkan pasangan angka disebut sistem koordinat.

Kredit: R2 Ellis–Burzynski §7.3 hlm. 419–427, jawaban 515–516. Dua SVG orisinal untuk kuadran dan posisi/fraction serta tren pencar; semua keluarga plot, baca balik, asal, kuadran ketat, tabel sepuluh pasangan, intersep dan perubahan per satu unit, tren data dan lima review. Geometri koordinat formal serta representasi titik R1 dan R8 tetap memiliki kewajiban tersendiri dalam peta.

## 8. Latihan bertingkat (79 soal)

1–32 plot tunggal, 33–44 plot banyak titik, 45–52 tabel 10 titik, 53–62 batas sumbu, 63–79 pembacaan grafik/diagram pencar/review. Gunakan kisi baru, perhatikan skala, titik pecahan, dan tanda. Untuk model pencar, tulis interpretasi kecenderungan dengan batasnya.

1. Plot $(- \frac{1}{2},\frac{1}{2})$ dan nyatakan posisi.

2. Plot $(\frac{2}{3},- \frac{2}{3})$ dan nyatakan posisi.

3. Plot $(-3,- \frac{3}{4})$ dan nyatakan posisi.

4. Plot $(2,4)$ dan nyatakan posisi.

5. Plot $(- \frac{5}{3},\frac{5}{2})$ dan nyatakan posisi.

6. Plot $(0,-2)$ dan nyatakan posisi.

7. Plot $(- \frac{7}{2},0)$ dan nyatakan posisi.

8. Plot $(\frac{8}{3},1)$ dan nyatakan posisi.

9. Plot $(0,0)$ dan nyatakan posisi.

10. Plot $(\frac{1}{2},-1)$ dan nyatakan posisi.

11. Plot $(- \frac{2}{3},-1)$ dan nyatakan posisi.

12. Plot $(0,5)$ dan nyatakan posisi.

13. Plot $(-2,3)$ dan nyatakan posisi.

14. Plot $(\frac{5}{3},0)$ dan nyatakan posisi.

15. Plot $(-6,- \frac{1}{4})$ dan nyatakan posisi.

16. Plot $(\frac{7}{2},2)$ dan nyatakan posisi.

17. Plot $(- \frac{8}{3},\frac{3}{2})$ dan nyatakan posisi.

18. Plot $(0,0)$ dan nyatakan posisi.

19. Plot $(- \frac{1}{2},- \frac{5}{4})$ dan nyatakan posisi.

20. Plot $(\frac{2}{3},6)$ dan nyatakan posisi.

21. Plot $(-3,0)$ dan nyatakan posisi.

22. Plot $(2,- \frac{1}{3})$ dan nyatakan posisi.

23. Plot $(- \frac{5}{3},- \frac{1}{2})$ dan nyatakan posisi.

24. Plot $(0,3)$ dan nyatakan posisi.

25. Plot $(- \frac{7}{2},2)$ dan nyatakan posisi.

26. Plot $(\frac{8}{3},- \frac{5}{3})$ dan nyatakan posisi.

27. Plot $(0,0)$ dan nyatakan posisi.

28. Plot $(\frac{1}{2},0)$ dan nyatakan posisi.

29. Plot $(- \frac{2}{3},\frac{1}{2})$ dan nyatakan posisi.

30. Plot $(0,- \frac{2}{3})$ dan nyatakan posisi.

31. Plot $(-2,- \frac{3}{4})$ dan nyatakan posisi.

32. Plot $(\frac{5}{3},4)$ dan nyatakan posisi.

33. Plot keenam titik $(-1,\frac{3}{2})$, $(1,\frac{3}{2})$, $(-1,- \frac{3}{2})$, $(1,- \frac{3}{2})$, $(0,\frac{3}{2})$, $(-1,0)$.

34. Plot keenam titik $(1,- \frac{4}{3})$, $(-1,- \frac{4}{3})$, $(1,\frac{4}{3})$, $(-1,\frac{4}{3})$, $(0,- \frac{4}{3})$, $(1,0)$.

35. Plot keenam titik $(-1,- \frac{5}{4})$, $(1,- \frac{5}{4})$, $(-1,\frac{5}{4})$, $(1,\frac{5}{4})$, $(0,- \frac{5}{4})$, $(-1,0)$.

36. Plot keenam titik $(1,6)$, $(-1,6)$, $(1,-6)$, $(-1,-6)$, $(0,6)$, $(1,0)$.

37. Plot keenam titik $(-6,\frac{7}{2})$, $(6,\frac{7}{2})$, $(-6,- \frac{7}{2})$, $(6,- \frac{7}{2})$, $(0,\frac{7}{2})$, $(-6,0)$.

38. Plot keenam titik $(\frac{7}{2},- \frac{2}{3})$, $(- \frac{7}{2},- \frac{2}{3})$, $(\frac{7}{2},\frac{2}{3})$, $(- \frac{7}{2},\frac{2}{3})$, $(0,- \frac{2}{3})$, $(\frac{7}{2},0)$.

39. Plot keenam titik $(- \frac{1}{3},- \frac{3}{4})$, $(\frac{1}{3},- \frac{3}{4})$, $(- \frac{1}{3},\frac{3}{4})$, $(\frac{1}{3},\frac{3}{4})$, $(0,- \frac{3}{4})$, $(- \frac{1}{3},0)$.

40. Plot keenam titik $(\frac{1}{2},4)$, $(- \frac{1}{2},4)$, $(\frac{1}{2},-4)$, $(- \frac{1}{2},-4)$, $(0,4)$, $(\frac{1}{2},0)$.

41. Plot keenam titik $(- \frac{3}{5},\frac{5}{2})$, $(\frac{3}{5},\frac{5}{2})$, $(- \frac{3}{5},- \frac{5}{2})$, $(\frac{3}{5},- \frac{5}{2})$, $(0,\frac{5}{2})$, $(- \frac{3}{5},0)$.

42. Plot keenam titik $(4,-2)$, $(-4,-2)$, $(4,2)$, $(-4,2)$, $(0,-2)$, $(4,0)$.

43. Plot keenam titik $(- \frac{5}{2},- \frac{7}{4})$, $(\frac{5}{2},- \frac{7}{4})$, $(- \frac{5}{2},\frac{7}{4})$, $(\frac{5}{2},\frac{7}{4})$, $(0,- \frac{7}{4})$, $(- \frac{5}{2},0)$.

44. Plot keenam titik $(2,2)$, $(-2,2)$, $(2,-2)$, $(-2,-2)$, $(0,2)$, $(2,0)$.

45. Tabel 10 titik untuk $y=-1x+(-1)$, $x=-4,-3,\ldots,5$. Plot, cari potongan y dan perubahan tiap 1 horizontal.

46. Tabel 10 titik untuk $y=1x+(0)$, $x=-4,-3,\ldots,5$. Plot, cari potongan y dan perubahan tiap 1 horizontal.

47. Tabel 10 titik untuk $y=-4x+(1)$, $x=-4,-3,\ldots,5$. Plot, cari potongan y dan perubahan tiap 1 horizontal.

48. Tabel 10 titik untuk $y=\frac{1}{2}x+(2)$, $x=-4,-3,\ldots,5$. Plot, cari potongan y dan perubahan tiap 1 horizontal.

49. Tabel 10 titik untuk $y=- \frac{2}{3}x+(-2)$, $x=-4,-3,\ldots,5$. Plot, cari potongan y dan perubahan tiap 1 horizontal.

50. Tabel 10 titik untuk $y=3x+(-1)$, $x=-4,-3,\ldots,5$. Plot, cari potongan y dan perubahan tiap 1 horizontal.

51. Tabel 10 titik untuk $y=-2x+(0)$, $x=-4,-3,\ldots,5$. Plot, cari potongan y dan perubahan tiap 1 horizontal.

52. Tabel 10 titik untuk $y=\frac{1}{3}x+(1)$, $x=-4,-3,\ldots,5$. Plot, cari potongan y dan perubahan tiap 1 horizontal.

53. Nyatakan letak $(3,0)$, $(-2,0)$, $(0,3)$, $(0,-2)$, $(0,0)$.

54. Nyatakan letak $(4,0)$, $(-3,0)$, $(0,4)$, $(0,-3)$, $(0,0)$.

55. Nyatakan letak $(5,0)$, $(-4,0)$, $(0,5)$, $(0,-4)$, $(0,0)$.

56. Nyatakan letak $(6,0)$, $(-5,0)$, $(0,6)$, $(0,-5)$, $(0,0)$.

57. Nyatakan letak $(7,0)$, $(-6,0)$, $(0,7)$, $(0,-6)$, $(0,0)$.

58. Nyatakan letak $(8,0)$, $(-7,0)$, $(0,8)$, $(0,-7)$, $(0,0)$.

59. Nyatakan letak $(9,0)$, $(-8,0)$, $(0,9)$, $(0,-8)$, $(0,0)$.

60. Nyatakan letak $(10,0)$, $(-9,0)$, $(0,10)$, $(0,-9)$, $(0,0)$.

61. Nyatakan letak $(11,0)$, $(-10,0)$, $(0,11)$, $(0,-10)$, $(0,0)$.

62. Nyatakan letak $(12,0)$, $(-11,0)$, $(0,12)$, $(0,-11)$, $(0,0)$.

63. Tentukan kuadran dari titik dengan $x>0,y<0$.

64. Tentukan kuadran dari titik dengan $x<0,y>0$.

65. Apakah $(0,7)$ di kuadran I?

66. Apa koordinat titik perpotongan kedua sumbu?

67. Pada panel titik kanan, baca P,Q,R.

68. Pada panel titik kanan, baca S,T,U.

69. Plot data durasi tugas sebelum/sesudah perubahan prosedur $(3,2),(4,4),(5,4),(6,5),(7,5),(8,7)$. Apa tren dan apakah membuktikan sebab?

70. Plot data intensitas proses/cacat $(2,1),(3,1),(4,3),(5,2),(6,4),(7,5)$.

71. Plot data sintetis jam absensi dan menit terlambat $(1,5),(2,2),(3,6),(4,1),(5,5),(6,3)$.

72. Plot data jumlah item/biaya per unit $(1,22),(2,19),(3,17),(4,16),(5,14),(6,12)$.

73. Data $(1,4),(2,5),(2,8),(3,9)$. Apakah grafik fungsi tunggal?

74. Apakah tren positif saja cukup menyatakan $y=mx+b$?

75. Sederhanakan $\left(\frac{21x^7y^5}{7x^3y^2}\right)^3$.

76. Apakah setiap persamaan merupakan identitas?

77. Simplifikasi $3xy(2xy-4x+y)-xy(7xy-5x)-3xy^2$.

78. Klasifikasikan $x+9=x+11$.

79. Sebutkan nama sistem dua sumbu tegak lurus.

## 9. Pembahasan latihan

1. $\frac{1}{2}$ satuan kiri, $\frac{1}{2}$ satuan atas, kuadran II.

2. $\frac{2}{3}$ satuan kanan, $\frac{2}{3}$ satuan bawah, kuadran IV.

3. $3$ satuan kiri, $\frac{3}{4}$ satuan bawah, kuadran III.

4. $2$ satuan kanan, $4$ satuan atas, kuadran I.

5. $\frac{5}{3}$ satuan kiri, $\frac{5}{2}$ satuan atas, kuadran II.

6. tanpa perpindahan horizontal, $2$ satuan bawah, sumbu y.

7. $\frac{7}{2}$ satuan kiri, tanpa perpindahan vertikal, sumbu x.

8. $\frac{8}{3}$ satuan kanan, $1$ satuan atas, kuadran I.

9. tanpa perpindahan horizontal, tanpa perpindahan vertikal, asal.

10. $\frac{1}{2}$ satuan kanan, $1$ satuan bawah, kuadran IV.

11. $\frac{2}{3}$ satuan kiri, $1$ satuan bawah, kuadran III.

12. tanpa perpindahan horizontal, $5$ satuan atas, sumbu y.

13. $2$ satuan kiri, $3$ satuan atas, kuadran II.

14. $\frac{5}{3}$ satuan kanan, tanpa perpindahan vertikal, sumbu x.

15. $6$ satuan kiri, $\frac{1}{4}$ satuan bawah, kuadran III.

16. $\frac{7}{2}$ satuan kanan, $2$ satuan atas, kuadran I.

17. $\frac{8}{3}$ satuan kiri, $\frac{3}{2}$ satuan atas, kuadran II.

18. tanpa perpindahan horizontal, tanpa perpindahan vertikal, asal.

19. $\frac{1}{2}$ satuan kiri, $\frac{5}{4}$ satuan bawah, kuadran III.

20. $\frac{2}{3}$ satuan kanan, $6$ satuan atas, kuadran I.

21. $3$ satuan kiri, tanpa perpindahan vertikal, sumbu x.

22. $2$ satuan kanan, $\frac{1}{3}$ satuan bawah, kuadran IV.

23. $\frac{5}{3}$ satuan kiri, $\frac{1}{2}$ satuan bawah, kuadran III.

24. tanpa perpindahan horizontal, $3$ satuan atas, sumbu y.

25. $\frac{7}{2}$ satuan kiri, $2$ satuan atas, kuadran II.

26. $\frac{8}{3}$ satuan kanan, $\frac{5}{3}$ satuan bawah, kuadran IV.

27. tanpa perpindahan horizontal, tanpa perpindahan vertikal, asal.

28. $\frac{1}{2}$ satuan kanan, tanpa perpindahan vertikal, sumbu x.

29. $\frac{2}{3}$ satuan kiri, $\frac{1}{2}$ satuan atas, kuadran II.

30. tanpa perpindahan horizontal, $\frac{2}{3}$ satuan bawah, sumbu y.

31. $2$ satuan kiri, $\frac{3}{4}$ satuan bawah, kuadran III.

32. $\frac{5}{3}$ satuan kanan, $4$ satuan atas, kuadran I.

33. $(-1,\frac{3}{2})$: $1$ satuan kiri, $\frac{3}{2}$ satuan atas, kuadran II; $(1,\frac{3}{2})$: $1$ satuan kanan, $\frac{3}{2}$ satuan atas, kuadran I; $(-1,- \frac{3}{2})$: $1$ satuan kiri, $\frac{3}{2}$ satuan bawah, kuadran III; $(1,- \frac{3}{2})$: $1$ satuan kanan, $\frac{3}{2}$ satuan bawah, kuadran IV; $(0,\frac{3}{2})$: tanpa perpindahan horizontal, $\frac{3}{2}$ satuan atas, sumbu y; $(-1,0)$: $1$ satuan kiri, tanpa perpindahan vertikal, sumbu x.

34. $(1,- \frac{4}{3})$: $1$ satuan kanan, $\frac{4}{3}$ satuan bawah, kuadran IV; $(-1,- \frac{4}{3})$: $1$ satuan kiri, $\frac{4}{3}$ satuan bawah, kuadran III; $(1,\frac{4}{3})$: $1$ satuan kanan, $\frac{4}{3}$ satuan atas, kuadran I; $(-1,\frac{4}{3})$: $1$ satuan kiri, $\frac{4}{3}$ satuan atas, kuadran II; $(0,- \frac{4}{3})$: tanpa perpindahan horizontal, $\frac{4}{3}$ satuan bawah, sumbu y; $(1,0)$: $1$ satuan kanan, tanpa perpindahan vertikal, sumbu x.

35. $(-1,- \frac{5}{4})$: $1$ satuan kiri, $\frac{5}{4}$ satuan bawah, kuadran III; $(1,- \frac{5}{4})$: $1$ satuan kanan, $\frac{5}{4}$ satuan bawah, kuadran IV; $(-1,\frac{5}{4})$: $1$ satuan kiri, $\frac{5}{4}$ satuan atas, kuadran II; $(1,\frac{5}{4})$: $1$ satuan kanan, $\frac{5}{4}$ satuan atas, kuadran I; $(0,- \frac{5}{4})$: tanpa perpindahan horizontal, $\frac{5}{4}$ satuan bawah, sumbu y; $(-1,0)$: $1$ satuan kiri, tanpa perpindahan vertikal, sumbu x.

36. $(1,6)$: $1$ satuan kanan, $6$ satuan atas, kuadran I; $(-1,6)$: $1$ satuan kiri, $6$ satuan atas, kuadran II; $(1,-6)$: $1$ satuan kanan, $6$ satuan bawah, kuadran IV; $(-1,-6)$: $1$ satuan kiri, $6$ satuan bawah, kuadran III; $(0,6)$: tanpa perpindahan horizontal, $6$ satuan atas, sumbu y; $(1,0)$: $1$ satuan kanan, tanpa perpindahan vertikal, sumbu x.

37. $(-6,\frac{7}{2})$: $6$ satuan kiri, $\frac{7}{2}$ satuan atas, kuadran II; $(6,\frac{7}{2})$: $6$ satuan kanan, $\frac{7}{2}$ satuan atas, kuadran I; $(-6,- \frac{7}{2})$: $6$ satuan kiri, $\frac{7}{2}$ satuan bawah, kuadran III; $(6,- \frac{7}{2})$: $6$ satuan kanan, $\frac{7}{2}$ satuan bawah, kuadran IV; $(0,\frac{7}{2})$: tanpa perpindahan horizontal, $\frac{7}{2}$ satuan atas, sumbu y; $(-6,0)$: $6$ satuan kiri, tanpa perpindahan vertikal, sumbu x.

38. $(\frac{7}{2},- \frac{2}{3})$: $\frac{7}{2}$ satuan kanan, $\frac{2}{3}$ satuan bawah, kuadran IV; $(- \frac{7}{2},- \frac{2}{3})$: $\frac{7}{2}$ satuan kiri, $\frac{2}{3}$ satuan bawah, kuadran III; $(\frac{7}{2},\frac{2}{3})$: $\frac{7}{2}$ satuan kanan, $\frac{2}{3}$ satuan atas, kuadran I; $(- \frac{7}{2},\frac{2}{3})$: $\frac{7}{2}$ satuan kiri, $\frac{2}{3}$ satuan atas, kuadran II; $(0,- \frac{2}{3})$: tanpa perpindahan horizontal, $\frac{2}{3}$ satuan bawah, sumbu y; $(\frac{7}{2},0)$: $\frac{7}{2}$ satuan kanan, tanpa perpindahan vertikal, sumbu x.

39. $(- \frac{1}{3},- \frac{3}{4})$: $\frac{1}{3}$ satuan kiri, $\frac{3}{4}$ satuan bawah, kuadran III; $(\frac{1}{3},- \frac{3}{4})$: $\frac{1}{3}$ satuan kanan, $\frac{3}{4}$ satuan bawah, kuadran IV; $(- \frac{1}{3},\frac{3}{4})$: $\frac{1}{3}$ satuan kiri, $\frac{3}{4}$ satuan atas, kuadran II; $(\frac{1}{3},\frac{3}{4})$: $\frac{1}{3}$ satuan kanan, $\frac{3}{4}$ satuan atas, kuadran I; $(0,- \frac{3}{4})$: tanpa perpindahan horizontal, $\frac{3}{4}$ satuan bawah, sumbu y; $(- \frac{1}{3},0)$: $\frac{1}{3}$ satuan kiri, tanpa perpindahan vertikal, sumbu x.

40. $(\frac{1}{2},4)$: $\frac{1}{2}$ satuan kanan, $4$ satuan atas, kuadran I; $(- \frac{1}{2},4)$: $\frac{1}{2}$ satuan kiri, $4$ satuan atas, kuadran II; $(\frac{1}{2},-4)$: $\frac{1}{2}$ satuan kanan, $4$ satuan bawah, kuadran IV; $(- \frac{1}{2},-4)$: $\frac{1}{2}$ satuan kiri, $4$ satuan bawah, kuadran III; $(0,4)$: tanpa perpindahan horizontal, $4$ satuan atas, sumbu y; $(\frac{1}{2},0)$: $\frac{1}{2}$ satuan kanan, tanpa perpindahan vertikal, sumbu x.

41. $(- \frac{3}{5},\frac{5}{2})$: $\frac{3}{5}$ satuan kiri, $\frac{5}{2}$ satuan atas, kuadran II; $(\frac{3}{5},\frac{5}{2})$: $\frac{3}{5}$ satuan kanan, $\frac{5}{2}$ satuan atas, kuadran I; $(- \frac{3}{5},- \frac{5}{2})$: $\frac{3}{5}$ satuan kiri, $\frac{5}{2}$ satuan bawah, kuadran III; $(\frac{3}{5},- \frac{5}{2})$: $\frac{3}{5}$ satuan kanan, $\frac{5}{2}$ satuan bawah, kuadran IV; $(0,\frac{5}{2})$: tanpa perpindahan horizontal, $\frac{5}{2}$ satuan atas, sumbu y; $(- \frac{3}{5},0)$: $\frac{3}{5}$ satuan kiri, tanpa perpindahan vertikal, sumbu x.

42. $(4,-2)$: $4$ satuan kanan, $2$ satuan bawah, kuadran IV; $(-4,-2)$: $4$ satuan kiri, $2$ satuan bawah, kuadran III; $(4,2)$: $4$ satuan kanan, $2$ satuan atas, kuadran I; $(-4,2)$: $4$ satuan kiri, $2$ satuan atas, kuadran II; $(0,-2)$: tanpa perpindahan horizontal, $2$ satuan bawah, sumbu y; $(4,0)$: $4$ satuan kanan, tanpa perpindahan vertikal, sumbu x.

43. $(- \frac{5}{2},- \frac{7}{4})$: $\frac{5}{2}$ satuan kiri, $\frac{7}{4}$ satuan bawah, kuadran III; $(\frac{5}{2},- \frac{7}{4})$: $\frac{5}{2}$ satuan kanan, $\frac{7}{4}$ satuan bawah, kuadran IV; $(- \frac{5}{2},\frac{7}{4})$: $\frac{5}{2}$ satuan kiri, $\frac{7}{4}$ satuan atas, kuadran II; $(\frac{5}{2},\frac{7}{4})$: $\frac{5}{2}$ satuan kanan, $\frac{7}{4}$ satuan atas, kuadran I; $(0,- \frac{7}{4})$: tanpa perpindahan horizontal, $\frac{7}{4}$ satuan bawah, sumbu y; $(- \frac{5}{2},0)$: $\frac{5}{2}$ satuan kiri, tanpa perpindahan vertikal, sumbu x.

44. $(2,2)$: $2$ satuan kanan, $2$ satuan atas, kuadran I; $(-2,2)$: $2$ satuan kiri, $2$ satuan atas, kuadran II; $(2,-2)$: $2$ satuan kanan, $2$ satuan bawah, kuadran IV; $(-2,-2)$: $2$ satuan kiri, $2$ satuan bawah, kuadran III; $(0,2)$: tanpa perpindahan horizontal, $2$ satuan atas, sumbu y; $(2,0)$: $2$ satuan kanan, tanpa perpindahan vertikal, sumbu x.

45. Titik $(-4,3), (-3,2), (-2,1), (-1,0), (0,-1), (1,-2), (2,-3), (3,-4), (4,-5), (5,-6)$. Intersep $-1$, perubahan vertikal $-1$.

46. Titik $(-4,-4), (-3,-3), (-2,-2), (-1,-1), (0,0), (1,1), (2,2), (3,3), (4,4), (5,5)$. Intersep $0$, perubahan vertikal $1$.

47. Titik $(-4,17), (-3,13), (-2,9), (-1,5), (0,1), (1,-3), (2,-7), (3,-11), (4,-15), (5,-19)$. Intersep $1$, perubahan vertikal $-4$.

48. Titik $(-4,0), (-3,\frac{1}{2}), (-2,1), (-1,\frac{3}{2}), (0,2), (1,\frac{5}{2}), (2,3), (3,\frac{7}{2}), (4,4), (5,\frac{9}{2})$. Intersep $2$, perubahan vertikal $\frac{1}{2}$.

49. Titik $(-4,\frac{2}{3}), (-3,0), (-2,- \frac{2}{3}), (-1,- \frac{4}{3}), (0,-2), (1,- \frac{8}{3}), (2,- \frac{10}{3}), (3,-4), (4,- \frac{14}{3}), (5,- \frac{16}{3})$. Intersep $-2$, perubahan vertikal $- \frac{2}{3}$.

50. Titik $(-4,-13), (-3,-10), (-2,-7), (-1,-4), (0,-1), (1,2), (2,5), (3,8), (4,11), (5,14)$. Intersep $-1$, perubahan vertikal $3$.

51. Titik $(-4,8), (-3,6), (-2,4), (-1,2), (0,0), (1,-2), (2,-4), (3,-6), (4,-8), (5,-10)$. Intersep $0$, perubahan vertikal $-2$.

52. Titik $(-4,- \frac{1}{3}), (-3,0), (-2,\frac{1}{3}), (-1,\frac{2}{3}), (0,1), (1,\frac{4}{3}), (2,\frac{5}{3}), (3,2), (4,\frac{7}{3}), (5,\frac{8}{3})$. Intersep $1$, perubahan vertikal $\frac{1}{3}$.

53. $(3,0)$: $3$ satuan kanan, tanpa perpindahan vertikal, sumbu x; $(-2,0)$: $2$ satuan kiri, tanpa perpindahan vertikal, sumbu x; $(0,3)$: tanpa perpindahan horizontal, $3$ satuan atas, sumbu y; $(0,-2)$: tanpa perpindahan horizontal, $2$ satuan bawah, sumbu y; $(0,0)$: tanpa perpindahan horizontal, tanpa perpindahan vertikal, asal.

54. $(4,0)$: $4$ satuan kanan, tanpa perpindahan vertikal, sumbu x; $(-3,0)$: $3$ satuan kiri, tanpa perpindahan vertikal, sumbu x; $(0,4)$: tanpa perpindahan horizontal, $4$ satuan atas, sumbu y; $(0,-3)$: tanpa perpindahan horizontal, $3$ satuan bawah, sumbu y; $(0,0)$: tanpa perpindahan horizontal, tanpa perpindahan vertikal, asal.

55. $(5,0)$: $5$ satuan kanan, tanpa perpindahan vertikal, sumbu x; $(-4,0)$: $4$ satuan kiri, tanpa perpindahan vertikal, sumbu x; $(0,5)$: tanpa perpindahan horizontal, $5$ satuan atas, sumbu y; $(0,-4)$: tanpa perpindahan horizontal, $4$ satuan bawah, sumbu y; $(0,0)$: tanpa perpindahan horizontal, tanpa perpindahan vertikal, asal.

56. $(6,0)$: $6$ satuan kanan, tanpa perpindahan vertikal, sumbu x; $(-5,0)$: $5$ satuan kiri, tanpa perpindahan vertikal, sumbu x; $(0,6)$: tanpa perpindahan horizontal, $6$ satuan atas, sumbu y; $(0,-5)$: tanpa perpindahan horizontal, $5$ satuan bawah, sumbu y; $(0,0)$: tanpa perpindahan horizontal, tanpa perpindahan vertikal, asal.

57. $(7,0)$: $7$ satuan kanan, tanpa perpindahan vertikal, sumbu x; $(-6,0)$: $6$ satuan kiri, tanpa perpindahan vertikal, sumbu x; $(0,7)$: tanpa perpindahan horizontal, $7$ satuan atas, sumbu y; $(0,-6)$: tanpa perpindahan horizontal, $6$ satuan bawah, sumbu y; $(0,0)$: tanpa perpindahan horizontal, tanpa perpindahan vertikal, asal.

58. $(8,0)$: $8$ satuan kanan, tanpa perpindahan vertikal, sumbu x; $(-7,0)$: $7$ satuan kiri, tanpa perpindahan vertikal, sumbu x; $(0,8)$: tanpa perpindahan horizontal, $8$ satuan atas, sumbu y; $(0,-7)$: tanpa perpindahan horizontal, $7$ satuan bawah, sumbu y; $(0,0)$: tanpa perpindahan horizontal, tanpa perpindahan vertikal, asal.

59. $(9,0)$: $9$ satuan kanan, tanpa perpindahan vertikal, sumbu x; $(-8,0)$: $8$ satuan kiri, tanpa perpindahan vertikal, sumbu x; $(0,9)$: tanpa perpindahan horizontal, $9$ satuan atas, sumbu y; $(0,-8)$: tanpa perpindahan horizontal, $8$ satuan bawah, sumbu y; $(0,0)$: tanpa perpindahan horizontal, tanpa perpindahan vertikal, asal.

60. $(10,0)$: $10$ satuan kanan, tanpa perpindahan vertikal, sumbu x; $(-9,0)$: $9$ satuan kiri, tanpa perpindahan vertikal, sumbu x; $(0,10)$: tanpa perpindahan horizontal, $10$ satuan atas, sumbu y; $(0,-9)$: tanpa perpindahan horizontal, $9$ satuan bawah, sumbu y; $(0,0)$: tanpa perpindahan horizontal, tanpa perpindahan vertikal, asal.

61. $(11,0)$: $11$ satuan kanan, tanpa perpindahan vertikal, sumbu x; $(-10,0)$: $10$ satuan kiri, tanpa perpindahan vertikal, sumbu x; $(0,11)$: tanpa perpindahan horizontal, $11$ satuan atas, sumbu y; $(0,-10)$: tanpa perpindahan horizontal, $10$ satuan bawah, sumbu y; $(0,0)$: tanpa perpindahan horizontal, tanpa perpindahan vertikal, asal.

62. $(12,0)$: $12$ satuan kanan, tanpa perpindahan vertikal, sumbu x; $(-11,0)$: $11$ satuan kiri, tanpa perpindahan vertikal, sumbu x; $(0,12)$: tanpa perpindahan horizontal, $12$ satuan atas, sumbu y; $(0,-11)$: tanpa perpindahan horizontal, $11$ satuan bawah, sumbu y; $(0,0)$: tanpa perpindahan horizontal, tanpa perpindahan vertikal, asal.

63. IV.

64. II.

65. Tidak; tepat di sumbu y.

66. $(0,0)$, asal.

67. P $(2,-1)$, Q $(-3,2)$, R $(0,-4)$.

68. S $(4,0)$, T $(-5/2,-7/2)$, U $(1,4)$.

69. Tren naik umum; titik dapat digambar tanpa garis. Tidak membuktikan sebab karena faktor dan variasi lain.

70. Tren naik umum meski titik pada x=5 turun; tidak membuktikan sebab.

71. Tren linear tidak jelas; tidak menyatakan pasti tidak ada hubungan.

72. Tren turun; tiap titik merupakan pengamatan, bukan bukti formula exact.

73. Tidak jika x sebagai masukan deterministik, karena x=2 memiliki dua keluaran; diagram pencar tetap sah.

74. Tidak; perlu model yang diuji, tren bisa nonlinier dan memiliki variasi.

75. $27x^{12}y^9$, $x,y\ne0$.

76. Tidak, persamaan menyatakan kesetaraan. Identitas benar untuk semua domain, kontradiksi tidak pernah, bersyarat untuk sebagian.

77. $-x^2y^2-7x^2y$.

78. Kontradiksi, 9≠11.

79. Sistem koordinat persegi-siku atau Kartesius.

## 10. Evaluasi penguasaan (25 soal)

1. Plot $(-1,\frac{2}{3})$ dan tentukan kuadran/sumbu.

2. Plot $(\frac{3}{2},-1)$ dan tentukan kuadran/sumbu.

3. Plot $(-2,- \frac{4}{3})$ dan tentukan kuadran/sumbu.

4. Plot $(\frac{5}{2},\frac{5}{3})$ dan tentukan kuadran/sumbu.

5. Plot $(0,2)$ dan tentukan kuadran/sumbu.

6. Plot $(1,0)$ dan tentukan kuadran/sumbu.

7. Plot $(- \frac{3}{2},- \frac{1}{3})$ dan tentukan kuadran/sumbu.

8. Plot $(2,\frac{2}{3})$ dan tentukan kuadran/sumbu.

9. Plot $(- \frac{5}{2},1)$ dan tentukan kuadran/sumbu.

10. Plot $(0,- \frac{4}{3})$ dan tentukan kuadran/sumbu.

11. Plot $(-1,- \frac{5}{3})$ dan tentukan kuadran/sumbu.

12. Plot $(\frac{3}{2},0)$ dan tentukan kuadran/sumbu.

13. Plot $(-2,\frac{7}{3})$ dan tentukan kuadran/sumbu.

14. Plot $(\frac{5}{2},- \frac{1}{3})$ dan tentukan kuadran/sumbu.

15. Plot $(0,- \frac{2}{3})$ dan tentukan kuadran/sumbu.

16. Titik $(2,-3)$ dan $(-3,2)$ sama?

17. Jika titik $x=0$ dan $y<0$, letak?

18. Pada grafik $y=-2x+5$, potong vertikal dan perubahan per 1 ke kanan?

19. Nyatakan semua pasangan $y=4x+1$.

20. Data $(1,8),(2,6),(3,6),(4,3)$ menunjukkan tren apa?

21. Data $(1,4),(2,1),(3,0),(4,1),(5,4)$; tidak monoton. Apakah berarti tidak ada hubungan?

22. Mengapa diagram pencar tidak selalu grafik fungsi?

23. Jika skala y dua kali skala visual x, apakah koordinat berubah?

24. Buktikan secara informal satu pasangan menentukan satu titik pada kisi tegak lurus.

25. Mengapa tidak menghubungkan setiap titik data otomatis?

## 11. Pembahasan evaluasi (buka sesudah selesai)

1. $1$ satuan kiri, $\frac{2}{3}$ satuan atas, kuadran II.

2. $\frac{3}{2}$ satuan kanan, $1$ satuan bawah, kuadran IV.

3. $2$ satuan kiri, $\frac{4}{3}$ satuan bawah, kuadran III.

4. $\frac{5}{2}$ satuan kanan, $\frac{5}{3}$ satuan atas, kuadran I.

5. tanpa perpindahan horizontal, $2$ satuan atas, sumbu y.

6. $1$ satuan kanan, tanpa perpindahan vertikal, sumbu x.

7. $\frac{3}{2}$ satuan kiri, $\frac{1}{3}$ satuan bawah, kuadran III.

8. $2$ satuan kanan, $\frac{2}{3}$ satuan atas, kuadran I.

9. $\frac{5}{2}$ satuan kiri, $1$ satuan atas, kuadran II.

10. tanpa perpindahan horizontal, $\frac{4}{3}$ satuan bawah, sumbu y.

11. $1$ satuan kiri, $\frac{5}{3}$ satuan bawah, kuadran III.

12. $\frac{3}{2}$ satuan kanan, tanpa perpindahan vertikal, sumbu x.

13. $2$ satuan kiri, $\frac{7}{3}$ satuan atas, kuadran II.

14. $\frac{5}{2}$ satuan kanan, $\frac{1}{3}$ satuan bawah, kuadran IV.

15. tanpa perpindahan horizontal, $\frac{2}{3}$ satuan bawah, sumbu y.

16. Tidak, urutannya berbeda.

17. Sumbu y di bawah asal, bukan kuadran.

18. $(0,5)$ dan perubahan −2 vertikal.

19. $(r,4r+1)$ untuk setiap real r.

20. Tren turun; tidak menjamin hubungan linear atau kausal.

21. Tidak, ada pola berbentuk U, cocok dengan contoh relasi nonlinier.

22. Masukan yang sama dapat punya pengamatan keluaran berbeda.

23. Koordinat numerik sesuai label tetap; tampilan geometris bisa terdistorsi, jangan ukur sudut langsung dari gambar.

24. Garis vertikal melalui absis dan horizontal melalui ordinat berpotongan unik; titik tersebut memiliki proyeksi yang diminta.

25. Hubungan garis/kurva memerlukan model atau bukti; titik data diskret tidak menentukan semua titik di antaranya.

## 12. Remediasi dan arah berikutnya

Target 22 dari 25, semua butir tentang sumbu, urutan, skala dan data harus benar. Jika salah tanda atau posisi, ulangi §2–3. Jika salah membaca keterkaitan data, ulangi §6 dan pisahkan pengamatan dari penjelasan sebab. Berikutnya grafik garis lengkap dengan metode dua titik dan intersep.
