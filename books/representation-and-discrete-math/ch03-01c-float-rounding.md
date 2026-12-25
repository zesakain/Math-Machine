# Bab 3.1 C — Pembulatan, galat dan pengecualian floating-point

Setelah mengetahui himpunan nilai binary32 dan binary64, kita dapat bertanya: bila hasil perkalian berada di antara dua nilai yang dapat direpresentasikan, mana yang harus dipilih? Bagaimana kita mengukur kesalahan itu? Dan mengapa hasil operasi matematika yang ekuivalen dapat berbeda dalam komputer?

Bab ini membahas aturan pembulatan, ULP, galat, pengecualian, nonasosiativitas, dan fused multiply-add (FMA). Kontrak setiap contoh dinyatakan sebelum menghitung.

**Sumber.** K21 IEEE 754-2019 [metadata resmi](https://standards.ieee.org/ieee/754/6210/), [background revisi](https://grouper.ieee.org/groups/msc/ANSI_IEEE-Std-754-2019/background/) dan [exception issues](https://grouper.ieee.org/groups/msc/ANSI_IEEE-Std-754-2019/background/exceptions.txt), bukan pembacaan teks normatif 2019 lengkap. K22 [Oracle Numerical Computation Guide Bab 2](https://docs.oracle.com/cd/E19957-01/806-3568/ncg_math.html), *IEEE Arithmetic Model*, *Error Properties of Gradual Underflow*; [Bab 4](https://docs.oracle.com/cd/E19957-01/806-3568/ncg_handle.html), tabel 4-1/4-2 dan flags, serta [Goldberg Appendix D](https://docs.oracle.com/cd/E19957-01/806-3568/ncg_goldberg.html) *Relative Error and Ulps*, *Guard Digits*, *Cancellation*, *Exactly Rounded Operations*, *Exceptions*, dan bagian optimisasi yang menjelaskan nonasosiativitas. Sumber historis 754-1985. K23 [WG14 N3096, draf C 2023](https://www.open-std.org/jtc1/sc22/wg14/www/docs/n3096.pdf), Annex F.3, F.5–F.9 (hlm. 507–517), F.10 (hlm. 518), conditional IEC binding dan kontraksi; bukan teks final IEEE atau C23.

Kita tidak mengklaim flag floating-point perangkat nyata diuji dalam naskah ini. Contoh adalah pembuktian matematis dan model format dengan asumsi yang dinyatakan.

## RDI03.08 — Mode pembulatan dan ties-to-even

### Nilai eksak dan nilai tersimpan

Pembulatan adalah pemilihan representasi dari sebuah hasil yang mungkin tidak berada dalam himpunan nilai format.

Tulis fungsi pembulatan menuju format F sebagai $R_F$. Jika hasil eksak operasi adalah r, nilai terwakili $\hat r$ adalah:

```math
\hat r=R_F(r).
```

Jika r tepat terwakili dan tidak ada kondisi khusus, pembulatan tidak mengubah nilainya.

IEEE menetapkan hasil operasi dasar tertentu melalui pembulatan nilai matematika eksak ke tujuan yang ditetapkan. Ini kontrak perilaku, bukan keharusan perangkat benar-benar menyimpan bilangan eksak dengan digit tak berhingga.

### Empat arah pembulatan biner yang umum

Untuk nilai r yang diapit tetangga berhingga a<b:

- Ke terdekat memilih tetangga dengan jarak lebih kecil.
- Ke arah positif tak hingga memilih b bila r bukan a.
- Ke arah negatif tak hingga memilih a bila r bukan b.
- Menuju nol memilih tetangga dengan magnitudo lebih kecil.

Pada r positif, menuju nol sama dengan ke bawah. Pada r negatif, menuju nol sama dengan ke atas.

Jika r tepat di titik tengah, metode terdekat memerlukan aturan pemutus seri. *Ties-to-even* berarti memilih kandidat yang digit terakhir significand-nya genap pada kisi relevan.

Dalam biner, genap berarti digit terakhir 0. Jangan memakai angka desimal yang ditampilkan sebagai penentunya.

IEEE juga mengenal ties-to-away, memilih magnitudo lebih besar ketika seri. Aturan dan kewajiban dukungan mode bergantung format/standar yang berlaku. Di sini latihan mengutamakan mode biner biasa; pembahasan tidak menetapkan bahwa seluruh implementasi atau bahasa menyediakan setiap mode. Draf WG14 N3096 F.3 membedakan operasi pembulatan ke integral ties-even, ties-away, menuju nol, atas dan bawah. Operasi pembulatan integral tersebut bukan dengan sendirinya aturan global untuk setiap penjumlahan floating-point.

### Contoh format kecil

Buat format biner normal dengan p=3, e=1. Nilai pada binade: 2, 2.5, 3, 3.5.

Pertimbangkan r=2.25. Tetangganya 2.0 dan 2.5.

```math
2.25-2.0=0.25,\qquad 2.5-2.25=0.25.
```

Kedua kandidat seri. Bentuk normal 2.0 adalah $1.00_2\cdot2^1$; 2.5 adalah $1.01_2\cdot2^1$.

Bit terakhir kandidat 2.0 bernilai 0. Maka hasil nearest ties-even adalah 2.0.

Untuk r=2.75, tetangganya 2.5 dan 3.0. Significand kedua $1.10_2$ berakhir 0. Maka hasil nearest ties-even adalah 3.0.

| Nilai eksak r | Terdekat-seri-genap | Ke atas | Ke bawah | Menuju nol |
| --- | ---: | ---: | ---: | ---: |
| 2.25 | 2 | 2.5 | 2 | 2 |
| 2.75 | 3 | 3 | 2.5 | 2.5 |
| -2.25 | -2 | -2 | -2.5 | -2 |
| -2.75 | -3 | -2.5 | -3 | -2.5 |

Kandidat negatif tetap memakai genap pada significand magnitudo. Arah atas dan bawah mengikuti urutan bilangan, bukan magnitudo.

Catatan modern K21 background §4.3.1 juga memperluas penjelasan ties-to-even untuk suatu kasus pemformatan tertentu dengan kedua tetangga ganjil. K23 N3096 F.5 catatan 6 memberi contoh konversi string desimal satu digit, yang dapat memilih magnitudo lebih besar. Jangan memindahkan kasus itu ke titik tengah dua nilai pada kisi biner biasa yang sedang kita gunakan.

### Midpoint binary32 di sekitar satu

Binary32 mempunyai p=24; jarak pada binade $[1,2)$:

```math
d=2^{-23}.
```

Dua tetangga pertama adalah 1 dan $1+d$. Midpoint:

```math
r=1+\frac d2=1+2^{-24}.
```

Word nilai 1 ialah 0x3F800000, dengan bit pecahan terakhir 0. Word tetangga di atas 0x3F800001 berakhir 1.

Nearest ties-even memilih 1.

Midpoint berikutnya berada antara $1+d$ dan $1+2d$:

```math
r'=1+3\cdot2^{-24}.
```

Tetangga bawah mempunyai pecahan terakhir 1, atas 0, maka hasil $1+2d$.

Kesalahan pembulatan pada kedua kasus sama besar, yaitu $d/2$, tetapi tandanya berlawanan.

### Perubahan binade

Di sekitar tepat bilangan 2 pada format p=3, tetangga bawah adalah 1.75 dan tetangga atas 2.5.

Jarak ke bawah 0.25, ke atas 0.5. Di batas eksponen, tetangga tidak selalu mempunyai jarak yang sama.

Untuk $r=1.875$, midpoint 1.75 dan 2.0, kandidat significand pada kisi bawah masing-masing mempunyai indeks 7 (ganjil) dan 8 (genap). Ties-even memilih 2.0.

Jangan menggunakan lebar kisi atas untuk menghitung midpoint dari tetangga bawah. Selalu temukan tetangga yang benar pada sisi r.

### Pembulatan ganda

Dua pembulatan berturut-turut tidak otomatis sama dengan satu pembulatan langsung.

Contoh model: format antara p=4, format tujuan p=3, binade $[1,2)$. Ambil:

```math
r=1+\frac5{32}=1.15625.
```

Pada format p=4, jarak 1/8. Tetangga dekat r adalah 1.125 dan 1.25. Lebih dekat ke 1.125, sehingga:

```math
R_{p=4}(r)=1.125.
```

Pada format p=3, 1.125 tepat midpoint antara 1 dan 1.25. Ties-even memilih 1, karena indeks significand representasi 1 genap.

Namun, r asli lebih dari 1.125, sehingga pembulatan langsung p=3 memberi 1.25. Maka:

```math
R_{p=3}(R_{p=4}(r))=1
\ne R_{p=3}(r)=1.25.
```

Itu sebabnya kita harus menyebut format perantara dan tujuan serta titik tempat pembulatan terjadi.

**Sumber.** K21 Background 2019 §4.3.1, K22 Oracle Ch2 model IEEE dan Goldberg *Exactly Rounded Operations*, K23 N3096 F.3–F.5. Semua contoh midpoint dan pembulatan ganda adalah ilustrasi orisinal.

## RDI03.09 — ULP, galat absolut dan relatif

### Jarak representasi

ULP adalah *unit in the last place*, satu unit posisi terakhir significand. Dalam binade normal dengan p bit dan eksponen e:

```math
\operatorname{ulp}=2^{e-(p-1)}.
```

Untuk binary32 di sekitar satu, $\operatorname{ulp}(1)=2^{-23}$. Untuk binary64, $\operatorname{ulp}(1)=2^{-52}$.

Istilah ULP dapat menggunakan beberapa konvensi di batas binade. Tetapkan definisi sebelum menghitung. Di bab ini, untuk r di antara dua tetangga, kita pakai jarak g antara pasangan yang mengapit r. Jika r tepat representabel, jarak berikutnya atau sebelumnya perlu disebut jika berbeda.

Untuk model subnormal biner ideal, jarak di bagian subnormal tetap $d=2^{e_{\min}-(p-1)}$.

### Galat absolut

Definisikan galat bertanda:

```math
e_{\mathrm{abs,signed}}=\hat r-r.
```

Galat absolut adalah besarnya:

```math
E_{\mathrm{abs}}=\lvert\hat r-r\rvert.
```

Dalam contoh p=3, e=1 sebelumnya, bila r=2.25 dibulatkan menjadi 2, galat bertanda -0.25 dan absolut 0.25.

Jika dua tetangga berjarak g dan r berada di antaranya, pembulatan terdekat menjamin:

```math
E_{\mathrm{abs}}\le g/2.
```

Alasannya sama seperti pada kisi fixed-point lokal: jumlah jarak r terhadap kedua tetangga tepat g. Jarak yang lebih kecil tidak melebihi g/2.

### Galat relatif

Untuk $r\ne0$:

```math
E_{\mathrm{rel}}=\frac{\lvert\hat r-r\rvert}{\lvert r\rvert}.
```

Contoh r=2.25 dan $\hat r=2$:

```math
E_{\mathrm{rel}}=\frac{0.25}{2.25}=\frac19.
```

Galat ini sekitar 11.11 persen.

Bila galat absolut 0.25 terjadi pada nilai r=200, galat relatif hanya 0.125 persen. Ukuran relatif membantu membandingkan galat di sekitar magnitudo berbeda.

Galat relatif tidak didefinisikan dengan rumus itu untuk nilai target nol. Gunakan kontrak lain, misalnya galat absolut.

### Unit roundoff dan epsilon mesin

Unit roundoff adalah batas teoritis tertentu pada galat pembulatan relatif (dengan syarat model). Untuk pembulatan terdekat dengan presisi p pada biner, biasanya dipakai:

```math
u=2^{-p}.
```

Sementara jarak dari 1 ke bilangan terwakili berikutnya:

```math
\varepsilon=2^{1-p}.
```

Istilah machine epsilon kadang dipakai dengan definisi berbeda. Nyatakan definisinya. Jika mengikuti jarak antarnilai di atas 1, epsilon = 2u.

Binary32:

```math
u=2^{-24},\qquad \varepsilon=2^{-23}.
```

Binary64:

```math
u=2^{-53},\qquad \varepsilon=2^{-52}.
```

Mengapa muncul $u=2^{-p}$? Untuk nilai positif normal r pada binade e, jarak g=$2^{e-(p-1)}$.

```math
E_{\mathrm{rel}}\le
\frac{g/2}{r}\le
\frac{2^{e-p}}{2^e}=2^{-p}.
```

Kita menggunakan r≥$2^e$ dan keberadaan dua tetangga yang tepat. Rumus ini sesuai model pembulatan terdekat normal, tanpa overflow dan tanpa hasil kecil yang mengganggu syarat. Untuk nilai negatif gunakan magnitudo dan simetri pembulatan terdekat.

Di sekitar subnormal, galat absolut lokal masih dapat dibatasi d/2, tetapi galat relatif terhadap r dapat mendekati satu, sebagaimana pelajaran sebelumnya.

### Akumulasi galat

Jika satu operasi normal mempunyai hasil eksak r dan hasil bulat $\hat r$, dapat ditulis:

```math
\hat r=r(1+\delta),\qquad
\lvert\delta\rvert\le u.
```

Hati-hati, ini model satu operasi dengan kondisi yang sesuai. Untuk dua perkalian pada nilai nonnol, tanpa overflow/underflow serta pembulatan setiap tahap, faktor galat menjadi:

```math
(1+\delta_1)(1+\delta_2)
=1+\delta_1+\delta_2+\delta_1\delta_2.
```

Maka perbedaan relatif hasil dua perkalian terhadap hasil eksak tiga faktor dapat dibatasi:

```math
\lvert\delta_1+\delta_2+\delta_1\delta_2\rvert
\le 2u+u^2.
```

Ini bukan batas yang otomatis berlaku untuk penjumlahan atau pengurangan dengan pembatalan signifikan; struktur operasi turut menentukan bagaimana galat menyebar.

**Sumber.** K22 Oracle Ch2 Error Properties of Gradual Underflow, tabel 2-12–2-13, Goldberg Relative Error and Ulps. Derivasi unit roundoff dan model dua perkalian merupakan bahan ajar tersendiri dengan syarat eksplisit.

## RDI03.10 — Flag pengecualian, overflow dan underflow

### Pengecualian aritmetika berbeda dari kerusakan program

Exception berasal dari Latin *excipere*, mengambil keluar, menunjuk kondisi yang memerlukan aturan khusus. Flag adalah penanda keadaan.

IEEE menetapkan lima jenis pengecualian aritmetika dasar:

- Invalid operation (operasi tak sah).
- Divide by zero (pembagian nol).
- Overflow (limpahan).
- Underflow (hasil terlalu kecil menurut kriteria format).
- Inexact (hasil tidak tepat).

Penanganan default biasanya menghasilkan nilai khusus atau nilai bulat yang ditetapkan dan mencatat flag, lalu komputasi dapat berlanjut. Flag bukan sinonim exception bahasa pemrograman atau sinyal sistem operasi.

K22 Oracle Ch4 memakai contoh platform lama tentang trapping dan SIGFPE. K21 penjelasan IEEE WG memperjelas bahwa sejak 2008 kerangka alternate exception handling berbeda dari detil trapping 1985. Jangan menyatakan semua platform menggunakan penanganan trap yang sama.

### Invalid dan divide by zero

Ambil operasi default dengan tujuan floating-point biner yang menyediakan kelas khusus.

```math
0/0\longrightarrow\mathrm{qNaN}.
```

Kondisinya invalid. Kita tidak mempunyai satu hasil pembagian numerik yang sesuai.

Sebaliknya:

```math
7/(+0)\longrightarrow+\infty.
```

Untuk operand hingga bukan nol dan pembagi nol, kondisi ini divide by zero, hasil bertanda sesuai aturan tanda. Hasil +∞ saja tidak mengidentifikasi penyebab; operasi lain dapat menghasilkan tak hingga.

Contoh invalid lain: akar kuadrat bilangan negatif dalam aritmetika real floating-point, dan produk 0 dengan tak hingga. Perbandingan NaN juga mempunyai predikat quiet atau signaling yang berbeda.

### Inexact

Inexact dicatat bila operasi yang dicakup aturan ini membulatkan hasil matematis ke nilai berbeda.

Contoh $1+1/2$ dalam binary32 terwakili tepat. Penjumlahan dua operand representabel ini tidak memerlukan pembulatan inexact.

Namun, bila membagi operand binary32 1 dengan 3, hasilnya bukan pecahan dyadik, sehingga tidak dapat direpresentasikan tepat. Operasi pembagian menghasilkan aproksimasi dan kondisi inexact.

Untuk fungsi pustaka di luar operasi yang mengikat IEEE secara langsung, aturan flag dan ketepatan mungkin memiliki syarat lain. Draf WG14 N3096 F.10 membedakan fungsi yang bound oleh IEC dari fungsi lain.

### Overflow: ambang tidak selalu sama dengan nilai maksimum

Definisikan M sebagai nilai positif normal maksimum format. Untuk binary32:

```math
M=(2-2^{-23})2^{127}=2^{128}-2^{104}.
```

Jika kita membayangkan p tetap, tetapi rentang eksponen sementara diperluas, penerus M dalam kisi ekstensi itu adalah $2^{128}$.

Jaraknya $2^{104}$, midpoint:

```math
T=M+2^{103}=2^{128}-2^{103}.
```

Dalam nearest ties-even, pada nilai eksak tepat T terjadi seri antara M dengan significand berakhir 1 dan penerus $2^{128}$ dengan significand berakhir 0. Kandidat genap dalam model eksponen diperluas tidak dapat direpresentasikan pada format tujuan. Dengan aturan overflow default, hasil positif menjadi +∞.

Untuk nilai di atas M tetapi di bawah T, pembulatan nearest dapat tetap menghasilkan M. Karena itu, “lebih besar dari M” saja tidak menentukan bahwa pembulatan nearest akan menghasilkan tak hingga atau overflow flag. Analisis perlu mengikuti pembulatan dengan eksponen yang diperluas dan rentang tujuan.

Jika kondisi overflow sudah terjadi, tabel hasil default bergantung mode:

| Arah pembulatan | Hasil untuk overflow positif | Hasil untuk overflow negatif |
| --- | --- | --- |
| Terdekat | +∞ | -∞ |
| Menuju nol | M | -M |
| Ke atas | +∞ | -M |
| Ke bawah | M | -∞ |

Hasil overflow finite yang dijepit ke M bukan berarti hitungan tepat. Overflow default pada operasi dasar juga berkaitan dengan flag inexact.

### Underflow: kecil dan tidak tepat

Untuk format yang mendukung gradual underflow, nilai di bawah minimum positif normal belum tentu tidak dapat direpresentasikan.

Ambil binary32, N=$2^{-126}$, d=$2^{-149}$.

```math
N/2=2^{-127}=2^{22}d.
```

Ini subnormal tepat. Dalam default handling IEEE, flag underflow tidak otomatis ditandai untuk hasil subnormal yang tepat. K21 Background Issues with Exceptions menjelaskan perbedaan antara kondisi exception yang dikenali secara konseptual dan flag yang dinaikkan oleh default handler.

Sebaliknya:

```math
d/2=2^{-150}.
```

Hasil ini tiny dan tidak terwakili tepat. Nearest ties-even memberikan nol positif, sehingga kondisi underflow+inexact terjadi menurut model default yang dipakai.

Di sekitar batas minimum normal, definisi tininess dan urutan pendeteksian sebelum/sesudah pembulatan dapat memengaruhi penanganan tertentu. Contoh yang jauh mengarah ke subnormal atau nol seperti d/2 tidak membutuhkan penentuan kasus batas itu. K23 N3096 F.10 catatan 455 merujuk rincian tininess ke IEC 60559. Karena teks normatif 2019 penuh tidak diperiksa, kita tidak membuat klaim lengkap mengenai persyaratan implementasi dari sketsa ini.

### Flag lengket dan lingkungan pembulatan

*Sticky flag* berarti penanda dapat tetap aktif setelah pengecualian yang memicunya selesai, sampai dihapus melalui mekanisme yang ditentukan.

Misalkan urutan operasi dalam model default:

| Langkah | Operasi | Flag baru |
| --- | --- | --- |
| 1 | 1+1 | tidak ada |
| 2 | 1/3 | inexact |
| 3 | 0/0 | invalid |
| 4 | 2+2 | tidak ada |

Jika flag awal bersih dan tidak ada perintah menghapusnya, setelah langkah empat flag akumulatif mencatat inexact dan invalid. Bukan berarti langkah keempat sendiri salah.

Draf WG14 N3096 F.8 mencantumkan lingkungan floating-point yang memuat mode pembulatan dan penanda pengecualian, beserta kondisi akses ke keadaan itu. Pengikatan C sesuai Annex F memberi syarat bagi pemrograman fasilitas tersebut. Tidak setiap bahasa memberi akses langsung ke flag dan mode.

Untuk diagnosa operasi, kita perlu mengetahui:
- format operand dan format tujuan;
- mode pembulatan;
- apakah status sebelumnya dibersihkan;
- apakah operasi benar-benar dilakukan saat runtime atau dilipat oleh penerjemah;
- apakah penanganan default atau alternatif digunakan.

Dalam naskah ini tidak ada uji fenv perangkat C. Hasil yang disajikan adalah derivasi berdasarkan model default.

**Sumber.** K21 IEEE WG background exceptions (garis besar perubahan default/alternate dan exact underflow), K22 Oracle Ch4 tabel 4-1/4-2 dan flags, K23 N3096 F.8 serta F.10 §§8–9. Contoh overflow midpoint dan jejak flag adalah analisis model orisinal.

## RDI03.11 — Nonasosiativitas, cancellation, FMA dan reproduktibilitas

### Aljabar eksak dan operasi yang dibulatkan

Asosiativitas berasal dari Latin *associare*, menggabungkan. Dalam aritmetika real:

```math
(a+b)+c=a+(b+c).
```

Pada floating-point, operasi tambahan masing-masing dapat dibulatkan.

Gunakan binary32 dengan nearest ties-even. Ambil:

```math
A=2^{24},\quad B=-2^{24},\quad C=1.
```

Semua operand ini tepat terwakili.

Urutan pertama:

```math
R(R(A+B)+C)=R(0+1)=1.
```

Urutan kedua:

```math
B+C=-2^{24}+1.
```

Nilai ini terwakili karena berada sedikit di bawah magnitudo $2^{24}$, pada binade yang mempunyai jarak 1. Jadi contoh yang dipilih belum memberikan perbedaan! Ini penting: kita harus memeriksa kisi nyata, bukan hanya memakai bilangan besar tanpa alasan.

Sekarang pilih $A=2^{25}$, $B=-2^{25}$ dan $C=1$.

Urutan pertama tetap memberi 1. Di sekitar magnitudo $2^{25}$ ke arah bawah, jarak 2 dan midpoint $2^{25}-1$ berada antara $2^{25}-2$ dan $2^{25}$. Ties-even memilih $2^{25}$.

Maka:

```math
R(B+C)=-2^{25}.
```

```math
R(A+R(B+C))=0.
```

Dua urutan memberi 1 dan 0. Tidak ada pelanggaran aturan pembulatan; ketidaksetaraan muncul karena terdapat pembulatan di titik yang berbeda.

### Cancellation dan data yang sudah tidak tepat

Cancellation berarti pembatalan digit utama ketika dua nilai yang dekat dikurangkan.

Pengurangan dua bilangan yang sudah tepat terwakili bisa terjadi tepat dalam kondisi tertentu. Tetapi jika kedua operand sudah mengandung galat sebelumnya, digit utama dapat saling hapus sementara galat awal tersisa dan menjadi besar relatif terhadap selisih yang kecil.

Model presisi p=4 pada binade $[1,2)$, jarak 1/8.

Nilai eksak:

```math
x=1+\frac1{32},\qquad y=1.
```

Jika x dibulatkan ke representasi p=4, hasilnya 1. Sedangkan y tepat. Maka pengurangan setelah menyimpan keduanya menghasilkan 0, walau:

```math
x-y=\frac1{32}.
```

Galat relatif selisih terhadap target bukan nol adalah 1. Pengurangannya sendiri tepat untuk operand tersimpan; masalahnya berasal dari informasi x yang hilang sebelumnya.

Jangan mengira cancellation selalu berarti unit pengurangan rusak atau tidak dibulatkan benar.

### FMA: gabungan multiply-add

FMA singkatan *fused multiply-add*, operasi perkalian dan penjumlahan yang digabungkan dengan satu pembulatan.

Jika format tujuan dan mode pembulatan tetap, untuk a,b,c hingga yang tidak menimbulkan kondisi khusus:

```math
\operatorname{fma}(a,b,c)=R(ab+c).
```

Bandingkan dengan dua operasi terpisah:

```math
R(R(ab)+c).
```

Kedua ekspresi tidak harus sama.

Buat contoh binary32:

```math
a=1+2^{-23},\qquad b=1-2^{-23},\qquad c=-1.
```

Ketiga operand tepat terwakili.

Produk eksak:

```math
ab=(1+2^{-23})(1-2^{-23})=1-2^{-46}.
```

Jarak menuju representasi 1 jauh lebih kecil daripada setengah jarak ke tetangga bawah binary32, sehingga produk diperoleh dengan pembulatan ke 1.

Dua operasi terpisah:

```math
R(R(ab)-1)=R(1-1)=0.
```

FMA membulatkan hasil setelah penjumlahan eksak:

```math
R(ab-1)=R(-2^{-46})=-2^{-46}.
```

Nilai ini terwakili tepat pada binary32. Perbedaan bukan akibat pembulatan tidak sesuai, tetapi karena kontrak satu pembulatan berbeda dari dua pembulatan.

IEEE 754-2019 mencakup operasi yang normatif dan rekomendasi yang berbeda. K23 WG14 N3096 F.3 memetakan fusedMultiplyAdd ke fungsi fma dan F.7 membahas kontraksi ekspresi yang dibulatkan sekali dalam binding yang sesuai. Kita tidak berasumsi seluruh ekspresi a*b+c secara bahasa atau kompilator selalu dikontraksikan menjadi FMA.

### Reproduksibilitas

Reproduksibilitas berasal dari Latin *reproducere*, menghasilkan kembali. Untuk perhitungan floating-point, hasil yang identik bit per bit membutuhkan kesamaan kondisi yang relevan.

Periksa:

- format masukan dan cara konversi;
- format hasil antara dan tujuan;
- urutan operasi, termasuk susunan reduksi penjumlahan;
- mode pembulatan dan penanganan subnormal;
- kontraksi FMA dan evaluasi presisi tambahan;
- kebijakan terhadap kasus khusus dan NaN;
- definisi fungsi pustaka yang digunakan.

Implementasi conforming untuk operasi normatif, dengan operand, urutan, format dan kendali sesuai, mempunyai kontrak yang kuat. Tetapi dua program yang secara aljabar tampak setara dapat mempunyai urutan operasi atau format perantara berbeda.

Rounding string desimal juga membutuhkan aturan. Untuk roundtrip binary32 menuju desimal lalu kembali dengan cukup digit signifikan dan nearest yang tepat, jaminan umum memakai 9 digit; binary64 memakai 17 digit. Jumlah digit signifikan yang diperlukan dapat dijelaskan melalui parameter p, dan binding bahasa menyediakan makro terkait.

Dalam K23 N3096 F.5, konversi ke string dengan paling sedikit T_DECIMAL_DIG lalu kembali menggunakan pembulatan terdekat memenuhi roundtrip pada tipe IEC yang sesuai, dengan syarat spesifikasi. Ini tidak berarti saat mencetak setiap nilai kita wajib selalu memakai 9 atau 17 digit: algoritma string terpendek yang benar dapat memberikan lebih sedikit digit untuk nilai tertentu. Tidak juga berarti bahwa setiap jumlah 17 digit desimal memiliki representasi binary64 yang sama persis.

### Contoh format yang tampak akurat

Anggap nilai desimal 0.1 dibaca ke binary64. Angka 0.1 tidak memiliki bentuk biner berhingga karena penyebut 10 masih memuat faktor 5.

Kode yang menampilkan 0.1 mungkin menggunakan pembulatan format teks yang singkat. Tampilan itu bukan bukti bahwa nilai tersimpan tepat sama dengan 1/10.

Untuk evaluasi matematis, kita harus membandingkan target eksak dengan nilai yang benar-benar direpresentasikan. Untuk program ilmiah, kadang toleransi absolut/relatif dipakai sebagai kontrak; untuk operasi yang memerlukan batas exact, gunakan representasi integer/rational atau decimal yang sesuai spesifikasi.

**Sumber.** K22 Goldberg bagian Cancellation, pembulatan operasi dan diskusi compiler (nonasosiativitas, parentheses); K23 N3096 Annex F.3, F.5, F.7 dan F.9 terkait ekspresi, konversi dan optimisasi. FMA dan counterexample model di atas adalah derivasi orisinal, bukan laporan hasil instruksi hardware.


## Latihan bertahap

### A. Midpoint dan mode

Gunakan format model p=3 pada binade 2 sampai 4, kecuali bila disebut berbeda.

**1.** Tentukan tetangga yang mengapit 2.2. Pilih pembulatan terdekat.

**2.** Bulatkan 3.2 terdekat pada format tersebut.

**3.** Bulatkan 2.25 dengan ties-to-even.

**4.** Bulatkan 3.25 dengan ties-to-even.

**5.** Tentukan hasil ke atas, ke bawah dan menuju nol untuk -2.2.

**6.** Tentukan ke atas, ke bawah, menuju nol, dan nearest ties-even untuk 3.25.

**7.** Dalam binary32, midpoint 1 dan tetangga di atasnya bernilai berapa? Nearest ties-even memberi apa?

**8.** Dalam binary64, midpoint 1 dan tetangga di atasnya bernilai berapa? Bedakan nilai eksak dan nilai setelah pembulatan.

**9.** Untuk p=3, sebutkan jarak tetangga pada sisi bawah 2 dan sisi atas 2.

**10.** Ambil $r=1+11/32$, lalu bulatkan nearest ties-even mula-mula ke p=4 kemudian p=3. Bandingkan dengan pembulatan langsung ke p=3.

### B. Galat dan ULP

**11.** Hitung ULP pada binade e=4 untuk presisi p=6.

**12.** Hitung ULP binary32 pada binade e=-3.

**13.** Hitung ULP binary64 pada binade e=8.

**14.** Nilai eksak 1.3 dibulatkan menjadi 1.25. Hitung galat bertanda, absolut, dan relatif.

**15.** Nilai eksak -0.6 dibulatkan menjadi -0.625. Tentukan tiga ukuran galat tersebut.

**16.** ULP lokal 1/8. Berapa batas galat absolut nearest yang tidak overflow?

**17.** Pada binary32, tentukan unit roundoff u dan epsilon sebagai jarak di atas 1.

**18.** Pada binary64, tentukan unit roundoff dan epsilon menurut konvensi yang sama.

**19.** Jika r=0 dan $\hat r=0.1$, berapa galat absolut? Apakah rumus galat relatif dengan pembagi r dapat digunakan?

**20.** Untuk dua perkalian normal dengan batas galat relatif satu operasi u=1/16, hitung batas $2u+u^2$.

### C. Flag dan kondisi khusus

**21.** Tentukan kelas hasil dan jenis kondisi utama untuk 0/0 pada default IEEE floating-point.

**22.** Tentukan kelas hasil dan jenis kondisi utama untuk 3/(-0).

**23.** Apakah hasil +∞ saja membuktikan bahwa terjadi pembagian nol?

**24.** Apakah pembagian operand eksak 1/8 memerlukan inexact pada binary32? Bandingkan 1/7.

**25.** Untuk binary32, tulis rumus M dan gap dari M ke penerus hypothetical $2^{128}$.

**26.** Tentukan midpoint antara dua nilai pada latihan 25. Pada nearest ties-even, bagaimana hasil model overflow tepat di midpoint?

**27.** Bila overflow positif telah terjadi, tentukan hasil penanganan default untuk ke atas dan ke bawah.

**28.** Bila overflow negatif telah terjadi, tentukan hasil default untuk menuju nol dan ke bawah.

**29.** Minimum normal binary64 N. Apakah $N/2$ merupakan subnormal tepat? Apakah otomatis flag underflow default?

**30.** Minimum subnormal binary64 d. Hasil eksak d/2 dibulatkan nearest ties-even. Apa hasil dan pasangan flag yang diharapkan dalam default?

### D. Nonasosiativitas dan reproduktibilitas

**31.** Binary32, nearest-even. Ambil a=$2^{26}$, b=$-2^{26}$, c=1. Hitung dua urutan penjumlahan yang dibahas.

**32.** Binary32, nearest-even. Ambil a=$2^{24}$, b=$-2^{24}$, c=1. Mengapa contoh ini tidak menghasilkan ketidaksetaraan urutan pada kasus tersebut?

**33.** Format p=4 sekitar 1, simpan x=1+1/64 kemudian kurangkan y=1. Tentukan hasil operasi tersimpan dan galat relatif terhadap selisih eksak.

**34.** Jika kedua operand pengurangan yang berdekatan tepat terwakili dan hasil pengurangannya juga tepat terwakili, apakah pembatalan digit otomatis memberi galat pada operasi itu?

**35.** Dalam binary32, ambil a=$1+2^{-23}$, b=$1-2^{-23}$, c=-1. Tentukan produk tepat dan keluaran setelah dua pembulatan.

**36.** Dengan operand latihan 35, tentukan hasil eksak pada FMA dan periksa apakah hasil tersebut dapat terwakili.

**37.** Jika perkalian dan penjumlahan terpisah kebetulan memberi hasil sama dengan FMA untuk suatu masukan, apakah kita dapat menyimpulkan bentuk operasi selalu ekuivalen?

**38.** Flag awal bersih. Operasi 1/3 mengaktifkan inexact, kemudian 1/0 mengaktifkan divide by zero. Setelah operasi 2+2 tanpa menghapus flag, apa status akumulatif model?

**39.** Mengapa pencetakan “0.1” tidak membuktikan nilai binary64 tersimpan tepat 1/10?

**40.** Sebutkan lima hal yang harus dipastikan jika membandingkan hasil bit-demi-bit dari dua implementasi numerik.

## Pembahasan latihan

### A. Midpoint dan mode

**1.** Antara 2 dan 2.5; jarak 0.2 dan 0.3. Nearest 2.

**2.** Antara 3 dan 3.5; jarak 0.2 dan 0.3. Nearest 3.

**3.** Midpoint antara 2 dan 2.5. Significand 2 adalah $1.00_2$ (bit akhir 0), sehingga hasil 2.

**4.** Midpoint 3 dan 3.5. Significand 3 adalah $1.10_2$ (bit akhir 0), sehingga hasil 3.

**5.** Tetangga -2.5 dan -2. Ke atas -2, ke bawah -2.5, menuju nol -2.

**6.** Atas 3.5, bawah 3, menuju nol 3, nearest-even 3.

**7.** Jarak di atas 1 adalah $2^{-23}$. Midpoint $1+2^{-24}$; 1 memiliki bit pecahan akhir 0 dan dipilih.

**8.** Jarak di atas 1 adalah $2^{-52}$. Midpoint eksak $1+2^{-53}$ tidak terwakili pada binary64. Nearest-even memilih 1.

**9.** Tetangga bawah 1.75, jarak 0.25. Tetangga atas 2.5, jarak 0.5.

**10.** r=1.34375. Pada p=4, jarak 0.125. Tetangga 1.25 dan 1.375; r lebih dekat ke 1.375. Pada p=3, 1.375 berada tepat antara 1.25 dan 1.5. Significand $1.10_2$ untuk 1.5 genap, sehingga pembulatan dua tahap memberi 1.5. Langsung p=3, r lebih dekat ke 1.25. Hasil berbeda.

### B. Galat dan ULP

**11.** $2^{4-(6-1)}=2^{-1}=0.5$.

**12.** $2^{-3-23}=2^{-26}$.

**13.** $2^{8-52}=2^{-44}$.

**14.** Galat bertanda $1.25-1.3=-0.05$. Absolut 0.05. Relatif $0.05/1.3=1/26$, sekitar 3.846 persen.

**15.** Galat bertanda $-0.625-(-0.6)=-0.025$. Absolut 0.025. Relatif $0.025/0.6=1/24$, sekitar 4.167 persen.

**16.** Setengah jarak yaitu 1/16.

**17.** u=$2^{-24}$, epsilon=$2^{-23}$.

**18.** u=$2^{-53}$, epsilon=$2^{-52}$.

**19.** Galat absolut 0.1. Rumus relatif dengan pembagi nilai eksak nol tidak didefinisikan.

**20.**

```math
2u+u^2=\frac18+\frac1{256}=\frac{33}{256}.
```

Ini batas, bukan klaim galat setiap operasi mencapai nilai itu.

### C. Flag dan kondisi khusus

**21.** Quiet NaN, invalid operation (tujuan floating-point dan default).

**22.** Tak hingga negatif, divide by zero karena pembilang hingga bukan nol dan penyebut nol.

**23.** Tidak. Overflow atau operasi dengan operand tak hingga juga dapat menghasilkan +∞.

**24.** 1/8=$2^{-3}$ tepat terwakili, sehingga pembagian itu exact. 1/7 tidak dyadik dan pembulatan format berhingga menghasilkan inexact.

**25.** $M=2^{128}-2^{104}$; selisih dari penerus model $2^{128}$ adalah $2^{104}$.

**26.** Midpoint $M+2^{103}=2^{128}-2^{103}$. Kandidat atas genap pada kisi yang diperluas, tetapi eksponennya di luar rentang tujuan. Nearest ties-even pada model overflow memberi +∞.

**27.** Ke atas +∞; ke bawah +M, pada penanganan default setelah kondisi overflow positif.

**28.** Menuju nol -M; ke bawah -∞.

**29.** $N/2=2^{-1023}=2^{51}2^{-1074}$, tepat sebagai subnormal. Penanganan default tidak otomatis menaikkan flag underflow untuk subnormal yang tepat.

**30.** Midpoint antara +0 dan d. Ties-even memberi +0. Tiny dan inexact dalam contoh ini, sehingga underflow dan inexact pada default.

### D. Nonasosiativitas dan reproduktibilitas

**31.** Urutan kiri $(a+b)+c$ memberi 1. Pada urutan kanan, b+c berada sejauh 1 dari b, sedangkan tetangga berikutnya ke arah nol berjarak 4; pembulatan kembali ke b. Maka a+b memberi 0.

**32.** Di bawah magnitudo $2^{24}$, jarak binary32 adalah 1. Jadi b+c=-$2^{24}$+1 tepat terwakili. Kedua urutan memberi 1.

**33.** x terletak dekat 1 daripada 1.125 sehingga tersimpan 1. Hasil pengurangan 0, sedangkan selisih eksak 1/64. Galat relatif 1.

**34.** Tidak. Jika hasil pengurangan tepat terwakili dan operasi correctly rounded, pembatalan digit tidak menimbulkan galat pembulatan baru. Galat operand yang sudah ada dapat menjadi penting dalam perhitungan lain.

**35.** Produk eksak $(1+2^{-23})(1-2^{-23})=1-2^{-46}$. Dibulatkan ke 1, kemudian 1-1 memberi 0.

**36.** Hasil eksak $-2^{-46}$. Ini tepat terwakili (pangkat dua normal dalam rentang binary32). FMA memberi nilai tersebut.

**37.** Tidak. Kesamaan pada masukan tertentu tidak menetapkan identitas universal; latihan 35–36 merupakan contoh lawan.

**38.** Status akumulatif memuat inexact dan divide by zero. Operasi terakhir tidak menaikkan flag baru, tetapi juga tidak otomatis menghapus penanda sebelumnya.

**39.** Penampil dapat memilih string pendek yang membulatkan kembali ke representasi binary64 yang sama. Nilai eksak desimal 0.1 tidak dyadik, sehingga tidak terwakili tepat.

**40.** Misalnya format operand/tujuan, format perantara, mode pembulatan, urutan operasi, keputusan FMA, kebijakan subnormal, cara konversi, dan definisi penanganan kasus khusus. Sebutkan setidaknya lima dan nyatakan bahwa eksekusi perangkat perlu diperiksa.

## Evaluasi mandiri

**E1.** Pada format p=4 dalam binade $[2,4)$, gunakan r=2.625. Tentukan tetangga, hasil nearest-even, up, down dan toward-zero. Ulangi untuk -2.625.

**E2.** Buktikan bahwa kuantisasi terdekat di antara dua tetangga berjarak g memiliki galat absolut tidak lebih dari g/2. Tunjukkan batas galat relatif $2^{-p}$ pada binade normal dengan syarat yang relevan.

**E3.** Untuk binary64, tentukan jarak di bawah 1 dan di atas 1. Jelaskan mengapa penggunaan satu nilai ULP tanpa menentukan sisi dapat menyesatkan analisis midpoint.

**E4.** Beri contoh dari pelajaran yang menunjukkan pembulatan ganda dapat berbeda dari langsung. Tuliskan kedua jejaknya.

**E5.** Dalam arithmetic binary32 default, klasifikasikan operasi 1/0, 0/0, 1/5, dan $(2^{-126})/2$. Sebutkan flag yang relevan dengan memperhatikan eksak atau tidak.

**E6.** Derivasi ambang overflow nearest binary32 dari maksimum hingga dan penerus dalam model eksponen tidak dibatasi. Apa yang terjadi pada hasil tepat midpoint, dan apakah nilai sedikit di atas M tetapi di bawah midpoint otomatis menghasilkan tak hingga?

**E7.** Minimum subnormal d. Bandingkan hasil eksak $3d$, $d/4$, dan $d/2$ pada nearest-even, apakah terwakili, nilai hasil bulat, dan flag default untuk tiny inexact.

**E8.** Gunakan binary64 dan a=$2^{55}$, b=$-2^{55}$, c=1. Analisis dua urutan. Tunjukkan jarak dari b ke tetangga menuju nol untuk membuktikan langkah pembulatan.

**E9.** Ambil binary64 a=$1+2^{-52}$, b=$1-2^{-52}$, c=-1. Bandingkan hasil FMA dengan dua operasi terpisah dalam nearest.

**E10.** Dua implementasi numerik memberi hasil berbeda. Salah satunya memakai FMA, yang lain operasi terpisah. Salah satunya juga mengubah urutan reduksi. Apakah perbedaan otomatis membuktikan salah satu melanggar IEEE? Bagaimana menetapkan pengujian yang adil?

## Pembahasan evaluasi

**E1.** p=4, e=1, jarak $2^{1-3}=1/4$. Tetangga 2.5 dan 2.75, r tepat di tengah. Significand 2.5 adalah $1.010_2$ dengan bit akhir genap, sedangkan 2.75 $1.011_2$ ganjil. Jadi nearest 2.5, up 2.75, down 2.5, toward-zero 2.5.

Pada -2.625, nearest -2.5, up -2.5, down -2.75, toward-zero -2.5.

**E2.** Dua jarak nonnegatif dari r ke tetangga mengapit berjumlah g, sehingga jarak minimum ≤ g/2.

Pada binade positif normal e, g=$2^{e-(p-1)}$ dan r≥$2^e$. Maka:

```math
\frac{E_{\mathrm{abs}}}{r}\le
\frac{g/2}{2^e}=2^{-p}.
```

Gunakan magnitudo untuk bilangan negatif. Syarat nilai tidak nol, nearest, kondisi dalam kisi normal yang sesuai dan tidak terjadi overflow atau underflow yang membatalkan model normal.

**E3.** Di atas 1, jarak $2^{-52}$. Di bawah 1, binade e=-1 memiliki jarak $2^{-53}$. Midpoint di bawah 1 berjarak $2^{-54}$ dari 1, sedangkan di atas $2^{-53}$. Maka lebar interval perlu sesuai pasangan tetangga yang sebenarnya.

**E4.** r=1+5/32=1.15625. Pembulatan p=4 terdekat memberi 1.125. Pembulatan p=3 dari 1.125 bertemu seri antara 1 dan 1.25, memilih 1. Langsung p=3, r lebih dekat ke 1.25, sehingga memberi 1.25.

**E5.** 1/0: +∞, divide by zero. 0/0: quiet NaN, invalid. 1/5: hasil tidak dyadik, inexact. N/2 dengan N minimum normal: subnormal tepat; penanganan default tidak secara otomatis menandai underflow atau inexact.

**E6.**

```math
M=(2-2^{-23})2^{127}=2^{128}-2^{104}.
```

Penerus hypothetical $2^{128}$, gap $2^{104}$. Titik tengah $T=2^{128}-2^{103}$. Ties-even pada T memilih penerus genap, yang melampaui rentang tujuan; hasil overflow default nearest +∞. Nilai M<r<T dapat dibulatkan menjadi M hingga.

**E7.** 3d adalah subnormal tepat, hasil 3d dan tidak ada underflow flag default karena tepat. d/4 tidak representabel, lebih dekat ke nol; d/2 tidak representabel, midpoint dan ties-even memilih nol. Kedua kasus terakhir tiny dan inexact, sehingga default underflow dan inexact.

**E8.** Binade di bawah magnitudo $2^{55}$ mempunyai eksponen 54, jarak $2^{54-52}=4$. Maka b+1 berjarak satu dari b dan tiga dari tetangga menuju nol. Nearest memilih b. Jadi urutan kanan memberi 0; urutan kiri terlebih dahulu membatalkan a dan b, lalu memberi 1.

**E9.** Produk eksak $1-2^{-104}$. Dibulatkan ke 1 pada binary64, lalu dikurangkan 1 menjadi 0. FMA membulatkan hasil eksak $-2^{-104}$, yang terwakili sebagai pangkat dua normal. Hasil berbeda.

**E10.** Tidak otomatis. Satu operasi fused dan dua operasi terpisah memiliki titik pembulatan berbeda. Urutan reduksi juga dapat mengubah galat. Uji yang adil perlu menetapkan operand identik, format operand/tujuan/perantara, mode, urutan, kontraksi, penanganan kasus khusus dan fungsi yang digunakan. Jika seluruh kondisi untuk operasi normatif sama, barulah perbedaan menjadi dasar penyelidikan konformansi. Alternatif terapan ialah membandingkan kedua hasil terhadap referensi eksak atau presisi tinggi bersama batas galat yang disepakati.

## Rangkuman

Aturan pembulatan menentukan cara nilai eksak dipetakan ke format tujuan. ULP lokal, galat absolut, galat relatif dan unit roundoff mengukur aspek berbeda. Overflow dan underflow bukan sekadar nilai tak hingga atau subnormal; flag default dan kondisi khusus perlu dipahami. Pengolahan float dapat nonasosiatif. FMA membulatkan satu kali, bukan dua; reproduktibilitas menuntut kendali urutan, format, mode dan perilaku implementasi.

### Kredit sumber

K21 metadata resmi IEEE 754-2019 dan background kelompok kerja yang disebut; K22 Oracle Numerical Computation Guide Bab 2, Bab 4, serta reprint tutorial David Goldberg 1991; K23 WG14 N3096 draf C 2023, Annex F.3, F.5–F.10. Semua model, pembuktian, latihan dan solusi ditulis untuk buku ini. Tidak ada klaim membaca standar penuh yang tidak tersedia atau menguji flags dari perangkat nyata.

