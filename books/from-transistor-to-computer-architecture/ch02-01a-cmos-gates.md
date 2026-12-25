# Bab 2.1 A — MOSFET dan gerbang CMOS

Pada bab sebelumnya kita mendapatkan persyaratan yang agak sulit: keluaran harus mampu kembali ke daerah tegangan yang kuat, dan transisi harus mempunyai penguatan. Kita sekarang menengok komponen yang membuat hal ini mungkin.

Fokusnya bukan fabrikasi transistor atau desain layout manufaktur. Kita menggunakan model perangkat, kemudian menurunkan rangkaian gerbang statis yang dapat diuji melalui logika.

## TCA02.01 — Semikonduktor, doping dan terminal MOSFET

*Semiconductor* berarti bahan dengan sifat hantaran yang tidak sama dengan logam penghantar ideal atau isolator ideal. Dalam silikon kristalin, elektron menempati keadaan energi tertentu. Energi, suhu dan penambahan atom tertentu dapat mengubah jumlah pembawa muatan yang dapat bergerak.

*Doping* berarti penambahan pengotor yang terkontrol untuk mengubah karakter bahan. Bahan tipe n memiliki elektron sebagai pembawa mayoritas; tipe p memiliki hole (keadaan kosong efektif yang bertindak seperti muatan positif) sebagai pembawa mayoritas. Jangan mengartikan seluruh potongan sebagai bermuatan positif atau negatif neto hanya dari huruf p/n.

MOSFET adalah singkatan *metal–oxide–semiconductor field-effect transistor*. Kata *field effect* menekankan pengendalian hantaran melalui medan listrik. Nama historis tetap dipakai meskipun teknologi gate/dielektrik modern tidak harus persis material asalnya.

Empat terminal model:

- Gate (G): terminal pengendali medan.
- Source (S): terminal pembawa terkait sumber dalam model operasi.
- Drain (D): terminal terkait aliran pembawa lainnya.
- Body atau bulk (B): terminal badan bahan semikonduktor.

Pada n-channel MOSFET enhancement, gerbang dan body dipisahkan lapisan dielektrik; perubahan tegangan gate relatif terhadap source mengubah kondisi dekat permukaan body. Jika cukup kuat, kanal inversi yang dapat menghantarkan muncul antara source dan drain.

Dalam model sederhana, nMOS pada rangkaian pull-down memerlukan gate tinggi relatif source rendah agar menghantar. pMOS adalah jenis komplementer dalam rangkaian pull-up; gate rendah relatif source tinggi membuat kanal menghantar.

**Epistemologi.** Model kanal dan jenis pembawa berasal dari fisika perangkat dan karakterisasi. Kita tidak akan menebak jumlah pembawa atau parameter sebuah proses dari nama node nanometer. Rangkaian logika nanti menggunakan abstraksi yang lebih sederhana dan batasnya dinyatakan.

## TCA02.02 — VGS, tegangan threshold dan wilayah operasi

Tegangan gate-source adalah beda potensial antara gate dan source:

```math
V_{\mathrm{GS}}=V_G-V_S.
```

Tegangan drain-source:

```math
V_{\mathrm{DS}}=V_D-V_S.
```

Untuk enhancement nMOS model kanal panjang, threshold $V_T$ positif. Di bawah ambang, model sakelar ideal menganggap kanal off. Pada perangkat nyata masih ada arus subthreshold.

Perlu membedakan threshold transistor, yang berhubungan pembentukan kanal, dari VIL dan VIH sebuah gerbang. Ketiganya tidak identik.

Berikut model arus kanal panjang sangat disederhanakan, untuk nMOS dengan $V_{\mathrm{DS}}\ge0$ dan source dan body pada potensial sama, mobilitas konstan dan body effect diabaikan. Parameter $\beta>0$ bergantung dimensi dan mobilitas kanal.

```math
I_D\approx
\begin{cases}
0,&V_{\mathrm{GS}}\le V_T,\\
\beta((V_{\mathrm{GS}}-V_T)V_{\mathrm{DS}}-V_{\mathrm{DS}}^2/2),&
0\le V_{\mathrm{DS}}<V_{\mathrm{GS}}-V_T,\\
\beta(V_{\mathrm{GS}}-V_T)^2/2,&V_{\mathrm{DS}}\ge V_{\mathrm{GS}}-V_T,\quad V_{\mathrm{GS}}>V_T.
\end{cases}
```

Kondisi wilayah kedua juga mengandaikan $V_{\mathrm{GS}}>V_T$. Rumus ini adalah bentuk pengayaan model square-law kanal panjang; bukan model teknologi silikon tertentu.

Wilayah tengah disebut linear/triode, tempat arus bergantung pada VDS dan overdrive $V_{\mathrm{GS}}-V_T$. Pada VDS kecil, suku kuadratnya lebih kecil, sehingga kemiringan kurva arus terhadap VDS mendekati $\beta(V_{\mathrm{GS}}-V_T)$.

Wilayah terakhir disebut saturasi. Ini tidak berarti sakelar pasti menghantar tanpa resistansi; arus mendekati batas ideal model untuk overdrive tetap. Batas model yang benar ialah VDS sama dengan overdrive, bukan VDS sama dengan VGS. K29 menerangkan pinch-off secara kualitatif; kita menyatakan syarat ideal lebih tepat dan tidak memakai penjelasan tunneling sebagai mekanisme umum arus setelah pinch-off.

**Contoh.** Ambil VGS=0,9 V, VT=0,4 V, beta=2 mA/V².

Untuk VDS=0,1 V, overdrive=0,5 V, sehingga triode.

```math
I_D=2(0.5(0.1)-0.1^2/2)=0.09\ \mathrm{mA}.
```

Untuk VDS=0,6 V, model saturasi:

```math
I_D=\frac{2(0.5)^2}{2}=0.25\ \mathrm{mA}.
```

Keduanya hanya keluaran model. Parameter nyata dan channel-length modulation, body effect, subthreshold, kecepatan pembawa serta efek kanal pendek memerlukan model perangkat yang lebih lengkap.

## TCA02.03 — nMOS, pMOS dan model sakelar

Untuk membangun gerbang statis, kita sederhanakan transistor menjadi sakelar yang dikendalikan bit. Ingat asumsi: terminal source/bulk ditempatkan sesuai desain, masukan sah, catu sesuai, keadaan stabil.

Dalam model saat gate mendapat bit A:

| Bit A | nMOS pull-down | pMOS pull-up |
|---|---|---|
| 0 | terbuka | tertutup |
| 1 | tertutup | terbuka |

Sakelar terbuka memutus jalur dalam model; sakelar tertutup menyediakan jalur. Sifat itu bukan pernyataan résistansi nol nyata. Dua sakelar seri baru menyediakan jalur saat keduanya tertutup. Dua paralel menyediakan jalur ketika setidaknya satu tertutup.

*Pull-down* adalah jaringan yang menarik simpul keluaran menuju GND. *Pull-up* menariknya menuju VDD. Kita akan menggunakan nMOS pada pull-down dan pMOS pada pull-up, bukan menganggap setiap transistor tunggal dapat mengirim semua level dengan kualitas sama.

Kasus jaringan yang salah:

- Kedua jaringan off: node dapat mengambang (*floating*); kapasitansi menyimpan muatan sementara, tetapi bukan keluaran logika kombinasi yang dijamin.
- Kedua jaringan on: ada jalur dari catu ke ground (*contention* atau konflik), keluaran tidak dapat dipastikan dengan model sakelar sederhana. Arus nyata dibatasi resistansi, tetapi bukan kondisi logika sah yang direncanakan.

Pada perubahan tegangan masukan, kedua jaringan bisa aktif sesaat. Kontrak gerbang stabil tidak mengatakan tidak pernah ada arus transien. Analisis energi dan delay akan membahasnya.

## TCA02.04 — Inverter CMOS dan jaringan komplementer

CMOS adalah singkatan *complementary metal-oxide-semiconductor*, penggunaan nMOS dan pMOS secara komplementer.

Inverter statis paling kecil menggunakan satu nMOS pull-down dan satu pMOS pull-up, kedua gate menerima bit yang sama. Gambarkan model sambungan:

```text
VDD
 |
pMOS (gate A)
 |
 +---- Y
 |
nMOS (gate A)
 |
GND
```

Untuk A=0, pMOS on, nMOS off. Y terhubung ke VDD, sehingga Y=1 setelah waktu stabil.

Untuk A=1, pMOS off, nMOS on. Y terhubung ke ground, sehingga Y=0.

```math
Y=\neg A.
```

Di kedua masukan sah, tepat satu jaringan aktif. Inilah sifat komplementer. Saat masukan menyapu daerah transisi, hubungan listrik nonlinier menghasilkan karakteristik alih, tetapi tabel di atas tidak menentukan tegangan detailnya.

Inverter kedua dapat dipasang setelah yang pertama untuk membentuk buffer. Fungsi bit kembali menjadi A. Gerbang kedua mengonsumsi ruang dan menambah delay, bahkan jika fungsi matematikanya identitas.

**Epistemologi.** Hubungan logika dibuktikan dari model sakelar dan konektivitas. Gerbang fisik harus diuji atau dianalisis menggunakan model komponen untuk mendapatkan VTC, delay dan margin. Persamaan NOT bukan hasil karakterisasi silikon.

## TCA02.05 — NAND, NOR dan dualitas seri-paralel

NAND adalah pemendekan NOT-AND. Untuk membangun NAND dua input, pilih jalur pull-down yang hanya aktif ketika A dan B bernilai satu: dua nMOS seri.

Pull-up harus aktif pada kasus kebalikannya, yaitu ketika A=0 atau B=0. Dua pMOS paralel memenuhi tepat syarat tersebut.

```math
P_{\mathrm{down}}=A\land B,\qquad
P_{\mathrm{up}}=\neg A\lor\neg B.
```

Dengan De Morgan, kedua kondisi saling berlawanan.

```math
Y=\neg(A\land B).
```

NOR adalah NOT-OR. Pull-down memakai dua nMOS paralel, pull-up memakai dua pMOS seri.

```math
Y=\neg(A\lor B).
```

| A | B | NAND | NOR |
|---:|---:|---:|---:|
| 0 | 0 | 1 | 1 |
| 0 | 1 | 1 | 0 |
| 1 | 0 | 1 | 0 |
| 1 | 1 | 0 | 0 |

Gerbang AND dapat dibuat dari NAND diikuti inverter. Gerbang OR dapat dibuat dari NOR dan inverter. Ini membuktikan fungsi model, bukan mengatakan desain pasti optimal untuk semua teknologi.

### Dualitas jaringan

Dalam model seri-paralel, jika kondisi jalur nMOS adalah fungsi F dengan AND untuk seri dan OR untuk paralel, buat jaringan pMOS dengan bertukar seri/paralel dan menggunakan kondisi sakelar $\neg A$ untuk setiap gate A. Hasilnya $\neg F$.

Bukti induktif pada pohon struktur:

1. Satu sakelar: n aktif jika A, p aktif jika tidak A.
2. Seri dua sub-jaringan: kondisi $F_1\land F_2$. Dual paralel memberi $\neg F_1\lor\neg F_2=\neg(F_1\land F_2)$.
3. Paralel dua sub-jaringan: kondisi $F_1\lor F_2$. Dual seri memberi $\neg F_1\land\neg F_2=\neg(F_1\lor F_2)$.

Karena setiap jaringan dalam kelas ini dibangun oleh operasi tersebut, sifat komplementer berlaku untuk semua pola gate sah. Ini prinsip desain, bukan klaim semua rangkaian transistor umum merupakan pohon seri-paralel.

## Latihan berjenjang

1. Gate 1, source 0, drain 0.4 V. Hitung VGS dan VDS.
2. Gate 0.9, source 0.2, drain 0.8 V. Hitung VGS dan VDS.
3. Gate 0.3, source 0.1, drain 0.5 V. Hitung VGS dan VDS.
4. Gate 0.7, source 0.4, drain 0.5 V. Hitung VGS dan VDS.
5. Gate 1.2, source 0.3, drain 0.7 V. Hitung VGS dan VDS.
6. nMOS model beta=2 mA/V², VGS=0.3, VT=0.4, VDS=0.2 V. Tentukan wilayah dan arus.
7. nMOS model beta=2 mA/V², VGS=0.8, VT=0.4, VDS=0.1 V. Tentukan wilayah dan arus.
8. nMOS model beta=2 mA/V², VGS=1, VT=0.5, VDS=0.6 V. Tentukan wilayah dan arus.
9. nMOS model beta=2 mA/V², VGS=0.9, VT=0.4, VDS=0.5 V. Tentukan wilayah dan arus.
10. nMOS model beta=2 mA/V², VGS=0.7, VT=0.3, VDS=0.2 V. Tentukan wilayah dan arus.
11. nMOS model beta=2 mA/V², VGS=1.1, VT=0.5, VDS=0.2 V. Tentukan wilayah dan arus.
12. nMOS model beta=2 mA/V², VGS=0.2, VT=0.3, VDS=0.7 V. Tentukan wilayah dan arus.
13. nMOS model beta=2 mA/V², VGS=0.8, VT=0.3, VDS=0.7 V. Tentukan wilayah dan arus.
14. nMOS model beta=2 mA/V², VGS=0.9, VT=0.5, VDS=0.1 V. Tentukan wilayah dan arus.
15. nMOS model beta=2 mA/V², VGS=1.2, VT=0.4, VDS=0.4 V. Tentukan wilayah dan arus.
16. NAND dengan A=0, B=0: jaringan mana aktif dan output?
17. NOR dengan A=0, B=0: jaringan mana aktif dan output?
18. NAND dengan A=0, B=1: jaringan mana aktif dan output?
19. NOR dengan A=0, B=1: jaringan mana aktif dan output?
20. NAND dengan A=1, B=0: jaringan mana aktif dan output?
21. NOR dengan A=1, B=0: jaringan mana aktif dan output?
22. NAND dengan A=1, B=1: jaringan mana aktif dan output?
23. NOR dengan A=1, B=1: jaringan mana aktif dan output?
24. Apa arti MOSFET?
25. Apa fungsi gate?
26. Apa beda tipe n dan p?
27. Apa itu doping?
28. Apakah VT transistor sama dengan VIH gerbang?
29. Apakah transistor off selalu arus tepat nol?
30. Apa yang terjadi jika pull-up dan pull-down keduanya off?
31. Apa yang terjadi jika keduanya on?
32. Apa hubungan gate pMOS dan nMOS pada inverter?
33. Bagaimana membentuk AND dari NAND?
34. Bagaimana membentuk OR dari NOR?
35. Berapa transistor dalam inverter statis sederhana?
36. Berapa transistor NAND dua input model komplementer?
37. Berapa transistor NOR dua input model komplementer?
38. Apakah resistor ekuivalen konstan cukup untuk seluruh operasi MOSFET?
39. Jelaskan mengapa dualitas bukan jaminan timing.
40. Apakah semua fabrikasi transistor memakai struktur material yang sama?

## Pembahasan latihan

1. $V_{GS}=1$ V, $V_{DS}=0.4$ V.
2. $V_{GS}=0.7$ V, $V_{DS}=0.6$ V.
3. $V_{GS}=0.2$ V, $V_{DS}=0.4$ V.
4. $V_{GS}=0.3$ V, $V_{DS}=0.1$ V.
5. $V_{GS}=0.9$ V, $V_{DS}=0.4$ V.
6. Overdrive -0.1 V; off ideal. Arus model 0 mA.
7. Overdrive 0.4 V; triode. Arus model 0.07 mA.
8. Overdrive 0.5 V; saturasi ideal (termasuk batas). Arus model 0.25 mA.
9. Overdrive 0.5 V; saturasi ideal (termasuk batas). Arus model 0.25 mA.
10. Overdrive 0.4 V; triode. Arus model 0.12 mA.
11. Overdrive 0.6 V; triode. Arus model 0.2 mA.
12. Overdrive -0.1 V; off ideal. Arus model 0 mA.
13. Overdrive 0.5 V; saturasi ideal (termasuk batas). Arus model 0.25 mA.
14. Overdrive 0.4 V; triode. Arus model 0.07 mA.
15. Overdrive 0.8 V; triode. Arus model 0.48 mA.
16. Pull-up aktif, pull-down mati, output 1.
17. Pull-up aktif, pull-down mati, output 1.
18. Pull-up aktif, pull-down mati, output 1.
19. Pull-down aktif, pull-up mati, output 0.
20. Pull-up aktif, pull-down mati, output 1.
21. Pull-down aktif, pull-up mati, output 0.
22. Pull-down aktif, pull-up mati, output 0.
23. Pull-down aktif, pull-up mati, output 0.
24. Metal–oxide–semiconductor field-effect transistor.
25. Mengendalikan kanal melalui medan listrik; bukan terminal aliran utama kanal.
26. Mayoritas pembawa elektron vs hole pada model semikonduktor.
27. Pengotor terkontrol untuk mengubah sifat pembawa.
28. Tidak. VT terkait kanal transistor; VIH terkait jaminan decode input gerbang.
29. Tidak pada perangkat nyata; off ideal mengabaikan kebocoran.
30. Node floating, nilai mungkin bergantung muatan dan kebocoran; tidak dijamin.
31. Jalur catu ke ground, konflik dan keluaran tak terjamin oleh model.
32. Masukan sama, perilaku sakelar komplementer.
33. NAND diikuti NOT.
34. NOR diikuti NOT.
35. Dua, satu nMOS dan satu pMOS.
36. Empat: dua nMOS seri, dua pMOS paralel.
37. Empat: dua nMOS paralel, dua pMOS seri.
38. Tidak, arus bergantung VGS/VDS dan parameter lain.
39. Dualitas membuktikan konektivitas dan fungsi stabil; delay membutuhkan beban, arus dan karakterisasi.
40. Tidak. Model dasar konseptual tidak menentukan proses aktual.

## Evaluasi mandiri

1. Jelaskan prinsip MOSFET dari gate ke kanal, tanpa menyamakan gate dengan sakelar mekanik.
2. Untuk VGS=0,8 V, VT=0,3 V, beta=1 mA/V², hitung arus pada VDS 0,2 V dan 0,7 V.
3. Buktikan kontinuitas square-law di batas VDS=VGS-VT.
4. Berikan tabel inverter dan jaringan komplementer.
5. Tunjukkan mengapa dua nMOS seri dan dua pMOS seri bukan NAND yang sah.
6. Buktikan komplementaritas NAND dua input dengan De Morgan.
7. Buktikan dualitas paralel dua sub-jaringan.
8. Gambar secara deskriptif NOR tiga input.
9. Beri contoh alasan mengapa dua inverter tidak setara secara fisik dengan satu kawat.
10. Apa yang harus diketahui sebelum mengklaim gate nyata valid?

## Pembahasan evaluasi

1. Perubahan beda potensial gate terhadap source/body membentuk medan, memodulasi pembawa di permukaan sehingga jalur menghantar atau tidak. Sakelar adalah abstraksi kondisi operasi.
2. Overdrive 0,5. Triode $0.5(0.2)-0.2^2/2=0.08$ mA; saturasi 0,125 mA.
3. Misalkan overdrive k. Triode di d=k menjadi $\beta(k^2-k^2/2)=\beta k^2/2$, sama dengan saturasi.
4. A=0: pMOS on, nMOS off, Y=1. A=1: pMOS off, nMOS on, Y=0.
5. Saat A≠B, nMOS seri tidak aktif dan pMOS seri juga tidak aktif; keluaran floating.
6. Kondisi down $A\land B$, up $\neg A\lor\neg B=\neg(A\land B)$; tepat satu aktif.
7. Kondisi down $F_1\lor F_2$. Dual seri up $\neg F_1\land\neg F_2$, sama dengan negasinya.
8. Tiga nMOS paralel ke ground, tiga pMOS seri ke VDD; keluaran satu hanya jika ketiga input nol.
9. Fungsi bit mungkin sama, tetapi inverter menambah delay, kapasitansi, energi, regenerasi dan batas keluaran.
10. Spesifikasi karakteristik input/output, operasi PVT, beban, timing dan pengujian/karakterisasi model perangkat.

Skor 0–3 per soal, target 24/30. Pisahkan alasan fisik, model dan bukti fungsi logika.

## Kredit sumber dan batas

- K29 Chris Terman, MIT 6.004 S17 [Lecture 3: CMOS](https://ocw.mit.edu/courses/6-004-computation-structures-spring-2017/pages/c3/c3s1/), bagian actual cross-section, terminal, NMOS/PMOS, complementary pull-up/down, inverter, NAND/NOR dan duality. Model square-law merupakan pengayaan kanal panjang, threshold overdrive diperjelas; tidak mengklaim parameter teknologi atau pembuatan chip. Persamaan dan contoh orisinal. Petzold 2000 scan, Weste/Harris CMOS dan Harris/Harris DDCA belum diperiksa penuh.

- K32, MIT 6.012 Spring 2009 [Lecture 8](https://ocw.mit.edu/courses/6-012-microelectronic-devices-and-circuits-spring-2009/1aadf127cb5e71ec1577aa244e2b3773_MIT6_012S09_lec08.pdf) pp8–14 dan [Lecture 9](https://ocw.mit.edu/courses/6-012-microelectronic-devices-and-circuits-spring-2009/4dd0f37dcb3a9617b66b82a33894ef73_MIT6_012S09_lec09.pdf) pp2–5,8 actual, square-law dan pinch-off dengan body-source nol. Bentuk beta = W/L kali mobilitas dan kapasitansi oxide per luas. Tidak menganggap mekanisme tunneling sebagai syarat arus kanal setelah pinch-off.
