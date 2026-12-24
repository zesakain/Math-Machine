# Bab 4.6 — Referensi penggunaan simbol, hukum, rumus, dan glosarium aljabar elementer

> Lampiran ini adalah register belajar yang mengikat Bab 0–4, bukan pengganti pembahasan bertahap. Setiap simbol dan rumus perlu dibaca bersama kondisi yang membuatnya sah.

## 1. Membaca simbol sebagai janji makna

*Simbol*, dari Yunani *symbolon*, tanda pengenal atau bagian yang dipadankan; *notasi*, dari Latin *notare*, menandai. Notasi adalah kesepakatan representasi, bukan objek itu sendiri. Huruf \(x\) dapat berarti peubah, konstanta, atau label sesuai konteks. Jangan membaca simbol tanpa mengetahui domain dan pernyataan yang menaunginya.

| Simbol | Cara baca dan makna | Contoh atau kondisi |
|---|---|---|
| \((\,)\), \([\,]\), \(\{\,\}\) | tanda pengelompokan | \(2[3+(4-1)]\); kurawal dapat pula menandai himpunan atau sistem |
| \(=\), \(\ne\) | sama, tidak sama | \(2+3=5,\ 2+3\ne6\) |
| \(\approx\) | mendekati, bukan persis sama | \(\sqrt2\approx1.414\) |
| \(>,<,\ge,\le\) | lebih besar/kecil, dengan atau tanpa kesamaan | \(3<5,\ 5\le5\) |
| \(x\) | bilangan yang ditetapkan atau berubah | \(x+2=7\) berarti cari \(x\) dalam domain |
| \(-x\) | invers penjumlahan \(x\) | jika \(x=-3\), \(-x=3\) |
| \(\lvert x\rvert\) | nilai mutlak, jarak ke nol untuk real | \(\lvert -3\rvert=3\) |
| \(1/x\) | invers perkalian atau resiprokal | \(x\ne0\) |
| \((a,b)\) | pasangan terurut; urutan penting | \((1,2)\ne(2,1)\) |
| \(\pi\) | konstanta irasional rasio keliling terhadap diameter dalam geometri Euclid | \(\pi\approx3.14159\), bukan 3.14 persis |
| \(\sqrt a\) | akar kuadrat utama (nonnegatif) | \(a\ge0\) dalam real |
| \(-\sqrt a\) | lawan akar utama, sering disebut akar sekunder | jika \(a>0\), negatif; jika \(a=0\), sama-sama nol |

Istilah *parenthesis* berkaitan dengan Yunani *parenthesis*, penyisipan; *bracket* ialah kurung siku; *brace* ialah kurung kurawal. Bentuk yang sama dapat punya fungsi berlainan: \((2,3)\) pasangan jika sedang membahas koordinat, interval terbuka jika sedang membahas himpunan bilangan real.

Notasi dikendalikan oleh jenis objek. Contoh \(\sqrt9=3\), bukan \(\pm3\), sedangkan persamaan \(x^2=9\) memiliki dua solusi \(\pm3\).

## 2. Sifat dasar bilangan real dan bukti nol

*Komutatif* dari Latin *commutare* (menukar); *asosiatif* terkait *associare* (menggabungkan); *distributif* terkait *distribuere* (membagikan); *invers* dari *invertere* (membalik).

| Hukum | Berlaku untuk real | Uji dan batas |
|---|---|---|
| Komutatif | \(a+b=b+a,\ ab=ba\) | \(7+3=3+7,\ 7\cdot3=3\cdot7\); tidak untuk pengurangan/pembagian |
| Asosiatif | \((a+b)+c=a+(b+c),\ (ab)c=a(bc)\) | \(2(3\cdot4)=(2\cdot3)4\) |
| Distributif kiri dan kanan | \(a(b+c)=ab+ac,\ (b+c)a=ba+ca\) | \(-4(x-3)=-4x+12\) |
| Identitas | \(a+0=a,\ a\cdot1=a\) | bukan berarti nol boleh menjadi pembagi |
| Invers | \(a+(-a)=0,\ a(1/a)=1\) jika \(a\ne0\) | invers unik |
| Nol | \(a0=0a=0,\ 0/a=0\) bila \(a\ne0\) | \(a/0\) tak terdefinisi termasuk \(0/0\) |
| Negasi ganda | \(-(-a)=a\) | \(a\) dapat negatif sendiri |

**Mengapa perkalian dengan nol menghasilkan nol?** Karena \(0+0=0\), sifat distributif memberi

$a\cdot0=a(0+0)=a\cdot0+a\cdot0.$

Tambahkan lawan dari \(a\cdot0\) pada kedua ruas. Hasilnya \(0=a\cdot0\). Sifat komutatif juga memberi \(0a=0\).

**Mengapa pembagian dengan nol tidak didefinisikan?** Jika \(a\ne0\), hasil bagi \(0/a\) adalah bilangan \(q\) yang memenuhi \(aq=0\). Kalikan dengan invers \(1/a\); hasilnya \(q=0\).

Jika \(a=0\), setiap real \(q\) memenuhi \(0q=0\). Tidak ada satu hasil bagi unik, sehingga \(0/0\) tidak didefinisikan. Jika pembilang bukan nol, persamaan \(0q=c\ne0\) mustahil.

Catatan sumber: hlm. 869 mengulang \(0/a=0\) sebelum frasa tak terdefinisi. Pernyataan kedua yang benar harus tentang pembagian oleh nol.

Identitas dan invers bukan sinonim; identitas adalah unsur yang tidak mengubah objek di bawah operasi tertentu, invers adalah pasangan yang menghasilkan identitas. Negasi ganda mengikuti keunikan invers penjumlahan: \(a+(-a)=0\), maka \(a\) adalah invers dari \(-a\).

## 3. Katalog pangkat dan bentuk pangkat yang sah

*Eksponen* dari Latin *exponere*, meletakkan atau menyatakan; *basis* dari Yunani *basis*, dasar. Untuk eksponen integer, perkalian berulang memberi aturan berikut dengan kondisi bahwa semua bentuk awal terdefinisi:

\[
\begin{aligned}
a^na^m&=a^{n+m},& a^n/a^m&=a^{n-m},\\
(a^n)^m&=a^{nm},& (ab)^n&=a^nb^n,\\
a^{-1}&=1/a,&a^{-n}&=1/a^n,\\
a^0&=1,&(a/b)^n&=a^n/b^n.
\end{aligned}
\]

Perhatikan syarat dasar nonnol pada pembagian, pangkat negatif, dan pangkat nol. Khusus \((a/b)^n\), harus \(b\ne0\); jika \(n\le0\), juga \(a\ne0\).

Dalam perkalian pangkat dengan \(n,m>0\), dasar nol masih boleh. Pangkat rasional memiliki syarat domain real tambahan, seperti dibahas pada 2.3 D.

Aturan akar genap dan basis negatif tidak boleh diterapkan tanpa syarat. Sebagai contoh,

$((-2)^2)^{1/2}=2,$

tetapi

$(-2)^{2(1/2)}=-2.$

Jadi hukum pangkat bertingkat untuk eksponen real memerlukan basis positif atau kasus domain yang telah dibuktikan.

Contoh \(x^{-2}x^5=x^3\) pada domain \(x\ne0\), meski \(x^3\) sendiri terdefinisi pada nol. \(a^0=1\) untuk \(a\ne0\), bukan \(0^0=1\) sebagai penetapan umum dalam buku ini. \((2x/y)^3=8x^3/y^3\) untuk \(y\ne0\). Menulis ulang bentuk tidak boleh memperluas domain asal tanpa pemberitahuan.

## 4. Empat identitas faktorisasi dan produk

*Faktorisasi* terkait Latin *facere*, membuat; memecah ekspresi menjadi produk. Identitas berikut berlaku untuk semua real:

| Bentuk penjumlahan/pengurangan | Bentuk produk |
|---|---|
| \(ab+ac\) | \(a(b+c)\) |
| \(a^2+2ab+b^2\) | \((a+b)^2\) |
| \(a^2-b^2\) | \((a+b)(a-b)\) |
| \(a^2-2ab+b^2\) | \((a-b)^2\) |

Buktikan masing-masing lewat distribusi dari kanan ke kiri; misalnya \((a+b)(a-b)=a^2-ab+ab-b^2=a^2-b^2\). Cocokkan tanda dan suku tengah. \(a^2+b^2\) bukan pola selisih kuadrat, dan \((a+b)^2\ne a^2+b^2\) kecuali \(2ab=0\).

Saat membuat faktor gunakan bentuk produk; saat mengekspansi gunakan bentuk jumlah. Konsep lebih dalam tentang faktor nol: \(uv=0\) pada real berarti \(u=0\) atau \(v=0\), sebab jika \(u\ne0\), kalikan inversnya untuk memperoleh \(v=0\).

## 5. Register rumus dan kondisi

| Objek | Rumus | Kondisi |
|---|---|---|
| Persamaan kuadrat | \(x=(-b\pm\sqrt{b^2-4ac})/(2a)\) | \(a\ne0\); real jika diskriminan nonnegatif |
| Garis nonvertikal | \(y=mx+b\) | \(m,b\in\mathbb R\); intersep \(y\) adalah \((0,b)\) |
| Garis dari titik dan slope | \(y-y_1=m(x-x_1)\) | satu titik dan slope real |
| Slope dari dua titik | \(m=(y_2-y_1)/(x_2-x_1)\) | titik \((x_1,y_1),(x_2,y_2)\), \(x_1\ne x_2\) |

Sumber hlm. 869 mencantumkan pasangan \((x_1,x_2),(y_1,y_2)\) dalam prosa slope; label yang benar sebagaimana Bab 7 ialah \((x_1,y_1),(x_2,y_2)\). Jangan mencari slope vertikal dengan pembagian nol. Formula kuadrat diperoleh dengan melengkapkan kuadrat: \(ax^2+bx+c=0\Rightarrow(2ax+b)^2=b^2-4ac\), kemudian ekstraksi akar dan pembagian dengan \(2a\). Jika diskriminan negatif, tidak ada solusi real (Bab 4.3 membahas juga solusi kompleks).

## 6. Metode lima tahap pemodelan

1. Tetapkan peubah, satuan, rentang nilai.
2. Terjemahkan kondisi menjadi persamaan/pertidaksamaan atau sistem; nyatakan asumsi yang diperlukan.
3. Selesaikan secara ekuivalen dan catat domain.
4. Periksa hasil terhadap kondisi asal, termasuk konteks.
5. Simpulkan dengan satuan dan jelaskan bila data kurang atau tidak layak.

Contoh: wadah 9 L memuat 40% komponen; model menambah pelarut sebanyak \(x\) L agar target 30%. Asumsikan volume aditif. \(0.30(9+x)=0.40(9)\), sehingga \(9+x=12\), \(x=3\) L. Pemeriksaan: \(3.6/12=0.30\), \(x\ge0\), dan jika kapasitas wadah kurang dari 12 L hasil tidak layak. Jangan berhenti pada persamaan terakhir.

## 7. Glosarium kerja: dua metode perkalian rasional

**Bilangan rasional** (rasio, Latin *ratio*, perhitungan) ialah bilangan yang dapat dinyatakan \(p/q\) dengan \(p,q\) integer dan \(q\ne0\). **Ekspresi rasional** ialah hasil bagi dua polinomial dengan penyebut nonnol pada domain yang dipakai. Karena dua konsep memiliki struktur pecahan, perkaliannya mengikuti aturan setara dengan kondisi berbeda.

Bilangan: sederhanakan setiap faktor atau faktorkan pembilang dan penyebut secara silang. Contoh \((14/15)(25/21)=(2/3)(5/3)=10/9\) setelah pencoretan faktor 7 dan 5. Alasan: \((a/b)(c/d)=ac/(bd)\) dengan \(b,d\ne0\). Membagi pembilang dan penyebut oleh faktor sama tak nol mempertahankan nilai.

Ekspresi: catat semua titik yang menolkan penyebut asal; faktorkan setiap pembilang dan penyebut; hapus faktor identik (boleh melintasi dua pecahan) hanya sebagai pembagian faktor tak nol di domain asal; kalikan faktor tersisa di pembilang, lalu di penyebut. Contoh

\[
\frac{x^2-4}{x^2-9}\frac{x+3}{x+2}
=\frac{(x-2)(x+2)(x+3)}{(x-3)(x+3)(x+2)}
=\frac{x-2}{x-3},\quad x\ne-3,3,-2.
\]

Tidak boleh "mencoret \(x\)" dari \((x+2)/(x+3)\), karena \(x\) bukan faktor dari seluruh pembilang. Hasil akhir boleh dalam bentuk faktor, asalkan ekuivalen dan domain disebut. Jika penyebut atau pembilang mengandung nol sebagai faktor konstan, periksa apakah pecahan asal terdefinisi; pembilang nol sah jika penyebut tidak nol.

### Indeks istilah orisinal (peta untuk membaca kembali)

| Kelompok | Istilah yang dicari dan tempat |
|---|---|
| Aritmetika | bilangan asli/cacah/bulat, nilai tempat, pecahan/desimal, persen, bilangan prima/komposit, FPB/KPK — Bab 0.1–0.4 |
| Bahasa aljabar | variabel/konstanta, operasi biner, urutan operasi, bentuk aljabar, identitas, invers, persamaan ekuivalen, kontradiksi, evaluasi numerik — Bab 1.1–1.4 |
| Sistem real | real/rasional/irasional, absis pada garis bilangan, tanda, mutlak, urutan, interval terbuka/tertutup, ketertutupan, pertidaksamaan majemuk, eksponen, bentuk ilmiah — Bab 2.1–2.4 |
| Polinomial | monomial/binomial/trinomial, koefisien, derajat, suku sejenis, distribusi/FOIL, faktor sekutu, pengelompokan, pola khusus, kuadrat sempurna — Bab 3.1–3.2 |
| Radikal | radikan, tanda akar, akar utama/sekunder, konjugat, merasionalkan pembilang/penyebut, solusi semu (extraneous solution) — Bab 3.3–3.4 |
| Rasional | reduksi, perluasan, KPK/LCD, domain, operasi, pecahan kompleks, metode gabung–bagi dan KPK–kali–bagi, pembagian polinomial — Bab 4.1–4.2 |
| Kuadrat | bentuk baku, ekstraksi akar, melengkapkan kuadrat, rumus kuadrat, diskriminan, parabola dan puncak — Bab 4.3 |
| Grafik | sumbu, dimensi, asal, koordinat, kuadran, pasangan terurut, plot, bidang Kartesius, intersep, slope, bentuk umum/titik-slope/slope-intercept, setengah bidang dan batas — Bab 4.4 |
| Sistem | independen/dependen/inkonsisten, eliminasi substitusi/penjumlahan, tiga peubah, nilai/laju × kuantitas, model dan pemeriksaan — Bab 4.5 |

Referensi indeks R2 hlm. 871–874 menunjuk lokasi topik; kata kunci dapat muncul dalam daftar berdasarkan asosiasi seksi, bukan selalu kata yang benar-benar tercetak di halaman itu. Karena itu indeks sumber dipakai untuk navigasi silang dan audit variasi istilah, bukan disalin. Definisi, pembuktian, latihan dan etimologi terletak dalam bab-bab yang ditunjuk. 

## 8. Latihan referensi (70 soal)

1. **L1.** Baca $\{1,2\}$ dan $(1,2)$ pada konteks himpunan dan koordinat.
2. **L2.** Apakah $\sqrt{16}=\pm4$?
3. **L3.** Apakah $0/7$ dan $7/0$ sama-sama nol?
4. **L4.** Mengapa $0/0$ tidak ditetapkan melalui aturan pembagian?
5. **L5.** Jika $x=-8$, nilai $-x$ dan $|x|$?
6. **L6.** Buktikan $a0=0$.
7. **L7.** Sebut hukum pada $3(5+7)=3\cdot5+3\cdot7$.
8. **L8.** Apakah pengurangan komutatif? Beri contoh tandingan.
9. **L9.** Nyatakan syarat $x^0=1$.
10. **L10.** Apakah $\pi=3.14$ persis?
11. **L11.** Apakah $x/x=1$ untuk semua real?
12. **L12.** Faktorkan $4x^2-25$.
13. **L13.** Faktorkan $9x^2+12x+4$.
14. **L14.** Faktorkan $16x^2-8x+1$.
15. **L15.** Faktorkan $6x^2+9x$.
16. **L16.** Selesaikan $2x^2+x-3=0$.
17. **L17.** Apa diskriminan $2x^2+3x+4=0$?
18. **L18.** Slope melalui $(2,3),(5,9)$?
19. **L19.** Slope melalui $(2,3),(2,9)$?
20. **L20.** Persamaan dengan slope 2 melalui $(3,4)$?
21. **L21.** Apakah intersep-$y$ dari $y=-3x+4$ nilai 4 atau titik (0,4)?
22. **L22.** Nilai pecahan $\frac{x+1}{x+2}$ dapat disederhanakan dengan mencoret x?
23. **L23.** Model jumlah 20 dan perbedaan 4, dua bilangan?
24. **L24.** Jika data hanya jumlah dua benda dan dua harga, cukup?
25. **L25.** Model wadah 8 L kadar 25%, tambah pelarut hingga 20%; kapasitas 9 L. Layak?
26. **L26.** Hitung $\frac{3}{9}\cdot\frac{12}{5}$.
27. **L27.** Hitung $\frac{4}{10}\cdot\frac{13}{6}$.
28. **L28.** Hitung $\frac{5}{11}\cdot\frac{14}{7}$.
29. **L29.** Hitung $\frac{6}{12}\cdot\frac{15}{8}$.
30. **L30.** Hitung $\frac{7}{13}\cdot\frac{16}{9}$.
31. **L31.** Hitung $\frac{8}{14}\cdot\frac{17}{10}$.
32. **L32.** Hitung $\frac{9}{15}\cdot\frac{18}{11}$.
33. **L33.** Hitung $\frac{10}{16}\cdot\frac{19}{12}$.
34. **L34.** Hitung $\frac{11}{17}\cdot\frac{20}{13}$.
35. **L35.** Hitung $\frac{12}{18}\cdot\frac{21}{14}$.
36. **L36.** Hitung $\frac{13}{19}\cdot\frac{22}{15}$.
37. **L37.** Hitung $\frac{14}{20}\cdot\frac{23}{16}$.
38. **L38.** Hitung $\frac{15}{21}\cdot\frac{24}{17}$.
39. **L39.** Hitung $\frac{16}{22}\cdot\frac{25}{18}$.
40. **L40.** Hitung $\frac{17}{23}\cdot\frac{26}{19}$.
41. **L41.** Sederhanakan dan beri domain $\frac{(x-2)(x-5)}{(x-10)(x-5)}\cdot\frac{x-10}{x+2}$.
42. **L42.** Sederhanakan dan beri domain $\frac{(x-3)(x-6)}{(x-11)(x-6)}\cdot\frac{x-11}{x+3}$.
43. **L43.** Sederhanakan dan beri domain $\frac{(x-4)(x-7)}{(x-12)(x-7)}\cdot\frac{x-12}{x+4}$.
44. **L44.** Sederhanakan dan beri domain $\frac{(x-5)(x-8)}{(x-13)(x-8)}\cdot\frac{x-13}{x+5}$.
45. **L45.** Sederhanakan dan beri domain $\frac{(x-6)(x-9)}{(x-14)(x-9)}\cdot\frac{x-14}{x+6}$.
46. **L46.** Sederhanakan dan beri domain $\frac{(x-7)(x-10)}{(x-15)(x-10)}\cdot\frac{x-15}{x+7}$.
47. **L47.** Sederhanakan dan beri domain $\frac{(x-8)(x-11)}{(x-16)(x-11)}\cdot\frac{x-16}{x+8}$.
48. **L48.** Sederhanakan dan beri domain $\frac{(x-9)(x-12)}{(x-17)(x-12)}\cdot\frac{x-17}{x+9}$.
49. **L49.** Sederhanakan dan beri domain $\frac{(x-10)(x-13)}{(x-18)(x-13)}\cdot\frac{x-18}{x+10}$.
50. **L50.** Sederhanakan dan beri domain $\frac{(x-11)(x-14)}{(x-19)(x-14)}\cdot\frac{x-19}{x+11}$.
51. **L51.** Sederhanakan $x^{-6}x^{-2}$, nyatakan syarat.
52. **L52.** Sederhanakan $x^{-5}x^{-1}$, nyatakan syarat.
53. **L53.** Sederhanakan $x^{-4}x^{0}$, nyatakan syarat.
54. **L54.** Sederhanakan $x^{-3}x^{1}$, nyatakan syarat.
55. **L55.** Sederhanakan $x^{-2}x^{2}$, nyatakan syarat.
56. **L56.** Sederhanakan $x^{-1}x^{-2}$, nyatakan syarat.
57. **L57.** Sederhanakan $x^{0}x^{-1}$, nyatakan syarat.
58. **L58.** Sederhanakan $x^{1}x^{0}$, nyatakan syarat.
59. **L59.** Sederhanakan $x^{2}x^{1}$, nyatakan syarat.
60. **L60.** Sederhanakan $x^{3}x^{2}$, nyatakan syarat.
61. **L61.** Sederhanakan $x^{4}x^{-2}$, nyatakan syarat.
62. **L62.** Sederhanakan $x^{5}x^{-1}$, nyatakan syarat.
63. **L63.** Ekspansi $(2x-5)^2$.
64. **L64.** Ekspansi $(3x-4)^2$.
65. **L65.** Ekspansi $(4x-3)^2$.
66. **L66.** Ekspansi $(5x-2)^2$.
67. **L67.** Ekspansi $(2x-1)^2$.
68. **L68.** Ekspansi $(3x+0)^2$.
69. **L69.** Ekspansi $(4x+1)^2$.
70. **L70.** Ekspansi $(5x+2)^2$.

## 9. Pembahasan latihan

1. **L1.** Kurawal menandai himpunan; pasangan terurut mempunyai urutan.
2. **L2.** Tidak. Akar utama 4; solusi $x^2=16$ ialah ±4.
3. **L3.** Tidak. Yang pertama nol, kedua tak terdefinisi.
4. **L4.** Setiap q memenuhi $0q=0$, sehingga tidak ada hasil unik.
5. **L5.** Keduanya 8.
6. **L6.** $a0=a(0+0)=a0+a0$, tambah invers $-a0$ pada kedua ruas.
7. **L7.** Distributif.
8. **L8.** Tidak, $5-2=3$ namun $2-5=-3$.
9. **L9.** $x\ne0$.
10. **L10.** Tidak, $\pi\approx3.14$.
11. **L11.** Hanya untuk $x\ne0$.
12. **L12.** $(2x-5)(2x+5)$.
13. **L13.** $(3x+2)^2$.
14. **L14.** $(4x-1)^2$.
15. **L15.** $3x(2x+3)$.
16. **L16.** $x=(-1\pm5)/4$, yakni 1 dan -3/2.
17. **L17.** $9-32=-23$, tiada akar real.
18. **L18.** $(9-3)/(5-2)=2$.
19. **L19.** Tak terdefinisi, garis vertikal.
20. **L20.** $y-4=2(x-3)$ atau $y=2x-2$.
21. **L21.** Keduanya terkait: nilai 4, titik (0,4).
22. **L22.** Tidak, x bukan faktor keseluruhan pembilang maupun penyebut.
23. **L23.** $(8,12)$, cek jumlah/selisih.
24. **L24.** Tidak. Perlu nilai total atau hubungan independen.
25. **L25.** Total akhir 10 L, tambah 2 L; tidak muat.
26. **L26.** $\frac{36}{45}=\frac{4}{5}$.
27. **L27.** $\frac{52}{60}=\frac{13}{15}$.
28. **L28.** $\frac{70}{77}=\frac{10}{11}$.
29. **L29.** $\frac{90}{96}=\frac{15}{16}$.
30. **L30.** $\frac{112}{117}=\frac{112}{117}$.
31. **L31.** $\frac{136}{140}=\frac{34}{35}$.
32. **L32.** $\frac{162}{165}=\frac{54}{55}$.
33. **L33.** $\frac{190}{192}=\frac{95}{96}$.
34. **L34.** $\frac{220}{221}=\frac{220}{221}$.
35. **L35.** $\frac{252}{252}=1$.
36. **L36.** $\frac{286}{285}=\frac{286}{285}$.
37. **L37.** $\frac{322}{320}=\frac{161}{160}$.
38. **L38.** $\frac{360}{357}=\frac{120}{119}$.
39. **L39.** $\frac{400}{396}=\frac{100}{99}$.
40. **L40.** $\frac{442}{437}=\frac{442}{437}$.
41. **L41.** $\frac{x-2}{x+2}$, dengan $x\ne5,10,-2$.
42. **L42.** $\frac{x-3}{x+3}$, dengan $x\ne6,11,-3$.
43. **L43.** $\frac{x-4}{x+4}$, dengan $x\ne7,12,-4$.
44. **L44.** $\frac{x-5}{x+5}$, dengan $x\ne8,13,-5$.
45. **L45.** $\frac{x-6}{x+6}$, dengan $x\ne9,14,-6$.
46. **L46.** $\frac{x-7}{x+7}$, dengan $x\ne10,15,-7$.
47. **L47.** $\frac{x-8}{x+8}$, dengan $x\ne11,16,-8$.
48. **L48.** $\frac{x-9}{x+9}$, dengan $x\ne12,17,-9$.
49. **L49.** $\frac{x-10}{x+10}$, dengan $x\ne13,18,-10$.
50. **L50.** $\frac{x-11}{x+11}$, dengan $x\ne14,19,-11$.
51. **L51.** $x^{-8}$, domain $x\ne0$.
52. **L52.** $x^{-6}$, domain $x\ne0$.
53. **L53.** $x^{-4}$, domain $x\ne0$.
54. **L54.** $x^{-2}$, domain $x\ne0$.
55. **L55.** $x^{0}$, domain $x\ne0$.
56. **L56.** $x^{-3}$, domain $x\ne0$.
57. **L57.** $x^{-1}$, domain $x\ne0$.
58. **L58.** $x^{1}$, domain $x\ne0$.
59. **L59.** $x^{3}$, semua real.
60. **L60.** $x^{5}$, semua real.
61. **L61.** $x^{2}$, domain $x\ne0$.
62. **L62.** $x^{4}$, domain $x\ne0$.
63. **L63.** $4x^2-20x+25$.
64. **L64.** $9x^2-24x+16$.
65. **L65.** $16x^2-24x+9$.
66. **L66.** $25x^2-20x+4$.
67. **L67.** $4x^2-4x+1$.
68. **L68.** $9x^2+0x+0$.
69. **L69.** $16x^2+8x+1$.
70. **L70.** $25x^2+20x+4$.

## 10. Evaluasi penguasaan (25 soal)

1. **U1.** Hitung $\frac{7}{13}\cdot\frac{9}{5}$.
2. **U2.** Hitung $\frac{8}{14}\cdot\frac{10}{6}$.
3. **U3.** Hitung $\frac{9}{15}\cdot\frac{11}{7}$.
4. **U4.** Hitung $\frac{10}{16}\cdot\frac{12}{8}$.
5. **U5.** Hitung $\frac{11}{17}\cdot\frac{13}{9}$.
6. **U6.** Sederhanakan dan beri domain $\frac{(x-3)(x-6)}{(x-11)(x-6)}\cdot\frac{x-11}{x+3}$.
7. **U7.** Sederhanakan dan beri domain $\frac{(x-4)(x-7)}{(x-12)(x-7)}\cdot\frac{x-12}{x+4}$.
8. **U8.** Sederhanakan dan beri domain $\frac{(x-5)(x-8)}{(x-13)(x-8)}\cdot\frac{x-13}{x+5}$.
9. **U9.** Sederhanakan dan beri domain $\frac{(x-6)(x-9)}{(x-14)(x-9)}\cdot\frac{x-14}{x+6}$.
10. **U10.** Sederhanakan $x^{-2}x^{4}$, nyatakan syarat.
11. **U11.** Sederhanakan $x^{-1}x^{5}$, nyatakan syarat.
12. **U12.** Sederhanakan $x^{0}x^{6}$, nyatakan syarat.
13. **U13.** Ekspansi $(2x-4)^2$.
14. **U14.** Ekspansi $(3x-3)^2$.
15. **U15.** Ekspansi $(4x-2)^2$.
16. **U16.** Baca $\{1,2\}$ dan $(1,2)$ pada konteks himpunan dan koordinat.
17. **U17.** Apakah $\sqrt{16}=\pm4$?
18. **U18.** Apakah $0/7$ dan $7/0$ sama-sama nol?
19. **U19.** Mengapa $0/0$ tidak ditetapkan melalui aturan pembagian?
20. **U20.** Jika $x=-8$, nilai $-x$ dan $|x|$?
21. **U21.** Buktikan $a0=0$.
22. **U22.** Sebut hukum pada $3(5+7)=3\cdot5+3\cdot7$.
23. **U23.** Apakah pengurangan komutatif? Beri contoh tandingan.
24. **U24.** Nyatakan syarat $x^0=1$.
25. **U25.** Apakah $\pi=3.14$ persis?

## 11. Pembahasan evaluasi (buka sesudah selesai)

1. **U1.** $\frac{63}{65}=\frac{63}{65}$.
2. **U2.** $\frac{80}{84}=\frac{20}{21}$.
3. **U3.** $\frac{99}{105}=\frac{33}{35}$.
4. **U4.** $\frac{120}{128}=\frac{15}{16}$.
5. **U5.** $\frac{143}{153}=\frac{143}{153}$.
6. **U6.** $\frac{x-3}{x+3}$, dengan $x\ne6,11,-3$.
7. **U7.** $\frac{x-4}{x+4}$, dengan $x\ne7,12,-4$.
8. **U8.** $\frac{x-5}{x+5}$, dengan $x\ne8,13,-5$.
9. **U9.** $\frac{x-6}{x+6}$, dengan $x\ne9,14,-6$.
10. **U10.** $x^{2}$, domain $x\ne0$.
11. **U11.** $x^{4}$, domain $x\ne0$.
12. **U12.** $x^{6}$, domain $x\ne0$.
13. **U13.** $4x^2-16x+16$.
14. **U14.** $9x^2-18x+9$.
15. **U15.** $16x^2-16x+4$.
16. **U16.** Kurawal menandai himpunan; pasangan terurut mempunyai urutan.
17. **U17.** Tidak. Akar utama 4; solusi $x^2=16$ ialah ±4.
18. **U18.** Tidak. Yang pertama nol, kedua tak terdefinisi.
19. **U19.** Setiap q memenuhi $0q=0$, sehingga tidak ada hasil unik.
20. **U20.** Keduanya 8.
21. **U21.** $a0=a(0+0)=a0+a0$, tambah invers $-a0$ pada kedua ruas.
22. **U22.** Distributif.
23. **U23.** Tidak, $5-2=3$ namun $2-5=-3$.
24. **U24.** $x\ne0$.
25. **U25.** Tidak, $\pi\approx3.14$.

## 12. Penutup sumber R2

Jika Anda masih membalik hukum, memakai rumus tanpa domain, atau bingung membedakan simbol dari objek, kembali ke bab terkait pada indeks. Register bukan pengganti kemampuan membuktikan. Setelah ini, geometri sekolah dan fondasi Lang yang masih terbuka perlu diselesaikan sebelum Precalculus; penutupan R2 tidak berarti Basic Math secara keseluruhan selesai.

**Kredit:** Ellis–Burzynski, *Elementary Algebra*, R2 §§12.1–12.4 hlm. 867–869, glosarium hlm. 870, indeks hlm. 871–874. Dua kesalahan notasi sumber pada hlm. 869 diverifikasi visual dan diperbaiki. Contoh, definisi, pengelompokan kamus, pembuktian, latihan dan tabel disusun orisinal; sumber dipakai sebagai cakupan, bukan disalin.
