# Bab 12.2 — Memeriksa klaim komputasi dan batas suatu metode

Kita sudah memiliki bahasa untuk mendeskripsikan mesin, bukti untuk memeriksa suatu algoritma dan model untuk membandingkan kemampuan komputasi.

Bab terakhir ini mengajak kita melakukan hal yang berbeda: menilai apakah sebuah klaim mengenai komputasi benar-benar didukung oleh jenis bukti yang sesuai.

Tujuan kita bukan menghafal bahwa suatu benda "komputer" atau "bukan komputer". Tujuannya ialah memahami apa yang perlu diketahui sebelum memilih klasifikasi dan metode.

## PCO12.05 — Evaluasi mekanisme dan batas konsep komputasi

### 1. Pertanyaan tentang model dan benda

Sebuah model komputer dapat mensimulasikan hujan, rotasi roda, gerakan bola atau proses biologis.

Dari fakta bahwa model tersebut dapat dihitung, tidak otomatis mengikuti bahwa objek yang dimodelkan menghitung menggunakan mekanisme yang sama.

Pisahkan tiga pertanyaan:

1. Apakah model matematisnya menghitung suatu fungsi dengan aturan tertentu?
2. Apakah benda konkret memiliki komponen yang menjalankan aturan tersebut menurut peran fungsionalnya?
3. Apakah deskripsi itu membantu menjelaskan perilaku benda?

Sebagai contoh, bayangkan suatu aplikasi yang memperkirakan jumlah air dalam tangki setiap detik. Aplikasi mempunyai data, memori dan transisi. Tangki mempunyai air, katup dan aliran fisik.

Model aliran dapat diprogram. Tetapi sifat bahwa aplikasi menjalankan persamaan laju aliran tidak menjadikan tangki tersebut sebuah CPU.

Sebaliknya, suatu perangkat analog yang dirancang agar besaran alirannya mewakili solusi persamaan tertentu mungkin benar-benar merupakan mekanisme komputasi analog. Perbedaannya terletak pada fungsi, organisasi, kendaraan dan kondisi operasi.

### 2. Tolok ukur evaluasi mekanistik

Piccinini dalam K17 mengusulkan pendekatan mekanistik terhadap komputasi fisik. Pada epilog hlm.274–276 ia menekankan dua karakteristik paradigma: sistem merupakan mekanisme fungsional, dan fungsi tersebut mengolah kendaraan menurut aturan yang ditentukan melalui perbedaan bagian kendaraan, bukan semata efek material spesifik.

Ini adalah posisi filosofis, bukan definisi yang diterima dengan satu suara oleh semua peneliti. Penulis sendiri memberi ruang bagi kasus perbatasan.

Kita dapat mengubah pendekatan itu menjadi daftar analisis:

| Pertanyaan | Bukti yang dibutuhkan |
|---|---|
| Fungsi | Spesifikasi, peran komponen, tujuan operasi, atau data biologis yang relevan |
| Kendaraan | Jenis input/output, keadaan internal, kelas keadaan dan cara dibedakan |
| Aturan | Tabel, persamaan atau prosedur yang menghubungkan keadaan dan input dengan hasil |
| Organisasi | Komponen dan relasi kausal, sinkronisasi atau kondisi material |
| Alternatif | Hasil ketika input atau kondisi yang relevan diubah |
| Kegagalan | Batas operasi, penyimpangan terhadap fungsi, dan perbedaan hasil aktual dari yang diharapkan |

Daftar ini bukan teorema bahwa enam kotak tercentang menjamin segala sesuatu benar. Ia adalah cara mengumpulkan bukti dan mengenali informasi yang masih kurang.

### 3. Kasus A: sebuah pengendali kipas

Bayangkan pengendali dengan dua masukan: bit S untuk suhu tinggi dan bit E untuk izin operasi.

Fungsi yang direncanakan:

```math
Y=S\land E.
```

Tabel kebenarannya:

| S | E | Y |
|---:|---:|---:|
| 0 | 0 | 0 |
| 0 | 1 | 0 |
| 1 | 0 | 0 |
| 1 | 1 | 1 |

Sistem mempunyai dua bagian yang perlu dibedakan.

Bagian sensor mengubah kondisi material (suhu) menjadi bit menurut suatu ambang. Bagian pengendali memproses bit sesuai konjungsi, dan keluaran mengendalikan kipas.

Suhu itu sendiri bukan bit. Jika sensor rusak dan mengeluarkan S=0 ketika suhu tinggi, bagian pengendali masih dapat menghitung AND dengan benar terhadap bit yang diterimanya. Tetapi sistem total gagal memenuhi tugas menjaga suhu.

Sebaliknya, jika sensor dan izin memberi (1,1) namun pengendali mengeluarkan 0 padahal daya dan kondisi operasi normal, fungsi gerbang menyimpang dari spesifikasi.

Ini contoh penting tentang miskomputasi: kesalahan hasil sistem tidak selalu menunjukkan bahwa subkomponen aritmetika salah. Kita perlu menentukan batas sistem yang dinilai.

Model di atas hanya rancangan latihan. Tidak ada perangkat fisik yang dibangun atau diuji dalam bab ini.

### 4. Bukti bahwa sebuah jejak saja tidak cukup

Misalkan kita mengamati tiga input pertama pada tabel AND dan seluruh keluarannya nol. Satu kandidat implementasi adalah gerbang AND. Kandidat lain adalah perangkat yang selalu mengeluarkan nol.

Keduanya cocok dengan semua observasi yang telah dilakukan.

Jika kita menguji (1,1), kedua kandidat memprediksi hasil berbeda:

```math
\begin{aligned}
f_{\mathrm{AND}}(1,1)&=1,\\
f_{\mathrm{zero}}(1,1)&=0.
\end{aligned}
```

Satu pengamatan tambahan membedakan dua hipotesis dalam model ideal. Namun bahkan setelah semua empat pasangan input diuji, kita hanya membuktikan kebenaran tabel untuk peristiwa itu, bukan ketahanan suhu, beban atau perubahan seiring waktu.

Bukti universal tentang tabel digital yang secara matematis didefinisikan berbeda dari verifikasi empiris terhadap perangkat konkret.

Pada perangkat konkret, diperlukan juga pengetahuan organisasi kausal dan kondisi yang memungkinkan transisi. Menamai hasil setelah mengamati jejak tidak cukup untuk menunjukkan mekanisme benar-benar menjalankan aturan yang diajukan.

### 5. Kasus B: mesin penghitung berjendela

Ambil roda dengan delapan posisi, masing-masing terlihat lewat jendela. Posisi dilabeli 0 sampai 7. Setelah satu tekanan, roda bergerak ke posisi berikutnya.

Model bilangan:

```math
q_{t+1}=(q_t+1)\bmod8.
```

Jika mula-mula q=6, jejak tiga tekanan menghasilkan 7,0,1.

Perangkat ini bisa menjadi penghitung residu modulo delapan. Ia tidak memenuhi tugas menyimpan banyak tekanan tanpa batas jika hanya menggunakan posisi roda; delapan tekanan dan nol tekanan menghasilkan posisi yang sama dari keadaan awal yang sama.

Bukti:

```math
(q+8)\bmod8=q.
```

Satu perubahan interpretasi dapat membedakan penggunaan. Bila roda dipakai sebagai indikator hari dalam siklus delapan tahap, operasi cocok. Bila dipakai sebagai pencatat jumlah produk yang tidak pernah melupakan hitungan lengkap, fungsi itu tidak cukup.

Kita tidak perlu mengganti bahan roda untuk membuat perbedaan tersebut. Peran dan kondisi penggunaan penting bagi pertanyaan yang sedang dijawab.

### 6. Kasus C: program, mekanisme dan representasi

Bayangkan mesin dengan pita instruksi yang menentukan kapan cetakan digerakkan. Mesin membuat pola pada lembaran.

Keberadaan instruksi fisik menunjukkan program dapat mengarahkan tindakan. Tetapi bukan dengan sendirinya bukti bahwa mesin itu menjalankan komputasi umum atau memiliki kapasitas universal.

Pertanyaannya: apakah mesin memproses kendaraan sesuai aturan yang sensitif terhadap input dan urutan, dan dapatkah hasil dari satu bagian digunakan oleh bagian lain? Atau semua gerakan sudah ditentukan program terlepas dari isi bahan yang diolah?

K17 membedakan eksekusi program dari komputasi. Menurut akun mekanistiknya, mesin tenun otomatis bisa menjalankan urutan instruksi tanpa memproses data input dalam arti komputasi digital yang dimaksud. Ini tidak menyangkal bahwa sistem tenun modern dapat memiliki pengendali komputer tersendiri.

Satu alat bisa memiliki fungsi material dan submekanisme komputasi sekaligus.

### 7. Kasus D: sumber acak dan proses yang memakai acak

Misalkan sumber menghasilkan simbol 0 atau 1 dengan peluang seimbang. Tidak ada input yang kita pilih untuk memperoleh nilai suatu fungsi tertentu.

Kehadiran sumber acak dalam komputer tidak menjadikan perangkat itu hiperkalkulator. Kita harus menentukan fungsi target sebelum melihat hasil.

Sebuah algoritma probabilistik, sebaliknya, memiliki aturan untuk memproses input dan bit acak, serta dapat disertai bukti batas peluang galat.

Contoh: pilih r satu kali secara seragam dari {0,1}; jika r=0, evaluasi fungsi yang diinginkan dengan jalur pertama; jika r=1, gunakan jalur kedua. Jika kedua jalur terbukti benar pada semua input, pilihan acak tidak merusak kebenaran. Jika hanya satu jalur benar pada input tertentu, peluang benar berada pada 1/2.

Sumber acak murni dan algoritma dengan bit acak bukan klaim yang identik. Piccinini epilog memberi contoh sumber acak untuk membatasi konsep komputasi, dan Bab 11 menunjukkan mengapa tidak tepat menggeneralisasi batas itu menjadi "komputasi tidak boleh menggunakan acak".

### 8. Taksonomi memiliki beberapa sumbu

Kategori yang berbeda tidak selalu saling mengecualikan. Sebuah perangkat dapat digital, terprogram, paralel dan tujuan umum sekaligus.

Perhatikan sumbu berikut:

- **Kendaraan:** diskret/digital, kontinu/analog, hibrida.
- **Kontrol:** aturan tertanam tetap, konfigurasi dapat diubah, instruksi tersimpan.
- **Kemampuan:** fungsi digit, fungsi domain terbatas, algoritma domain ideal tak terbatas.
- **Organisasi:** serial, komposisi paralel, pipeline.
- **Fungsi dan batas:** tujuan khusus, tujuan umum, universal dalam abstraksi yang ditentukan.

Taksonomi bukan urutan satu dimensi dari buruk menuju baik. Gerbang khusus dapat lebih tepat bagi suatu pekerjaan daripada komputer universal. Komputer universal adalah sifat kemampuan ideal, bukan janji lebih cepat, lebih hemat energi, atau lebih mudah dirancang.

### 9. Apa yang dapat kita simpulkan?

K17 mengajukan objektivitas, penjelasan, ketepatan kasus positif dan negatif, miskomputasi, serta taksonomi sebagai desiderata (tujuan yang diharapkan). Posisi itu juga tidak mengharuskan representasi semantik untuk setiap komputasi.

Kita telah melihat alasan mengapa klaim komputasi perlu menetapkan tingkat dan fungsi. Jika data tidak cukup untuk memutuskan, simpulan yang tepat dapat berupa "belum diketahui".

Ini bukan kegagalan berpikir. Ia merupakan bentuk disiplin epistemik: membedakan kesimpulan yang dibuktikan dari kemungkinan yang masih perlu diuji.

## PCO12.06 — Prosedur efektif, heuristik dan tesis yang bukan teorema

### 1. Dua tujuan berbeda dalam matematika

Pada awal abad kedua puluh, para matematikawan mempertanyakan dasar pembuktian dan keberadaan objek.

L. E. J. Brouwer mengembangkan pendekatan intuisionis yang menekankan konstruksi. David Hilbert mengembangkan program formalisasi serta teori bukti. Dari formalisasi itu muncul pertanyaan apakah ada prosedur yang memutuskan pernyataan logika tingkat pertama secara umum.

*Entscheidungsproblem* adalah kata Jerman untuk masalah keputusan. Ia bukan pertanyaan apakah sebuah mesin dapat memberikan jawaban bagi beberapa contoh. Ia meminta metode umum yang menangani setiap masukan yang sah.

Turing dan Church menggunakan model formal berbeda untuk menunjukkan batas metode tersebut.

Kita sudah mempelajari bukti ketakterputusan dalam Bab 7. Sekarang kita menempatkan bukti itu dalam konteks pertanyaan awal.

### 2. Prosedur efektif

Piccinini Appendix §1 memberikan ciri informal prosedur efektif:

- Instruksi berhingga dan langkah elementer yang ditentukan dengan jelas.
- Tidak membutuhkan tebakan atau kreativitas manusia untuk menentukan tindakan yang semestinya.
- Aturan yang sama berlaku pada setiap input.
- Ketika menghasilkan nilai, nilai itu harus merupakan jawaban yang benar menurut spesifikasi.

Untuk sebuah masalah keputusan yang total, tambahkan kewajiban berhenti pada setiap masukan yang sah. Untuk fungsi parsial, perilaku tak berhenti dapat menjadi bagian semantiknya.

Istilah efektif pada konteks ini tidak berarti cepat menurut standar perangkat. Algoritma yang memerlukan satu miliar langkah masih dapat efektif, jika masalahnya terselesaikan dengan langkah berhingga yang terdefinisi dan benar.

### 3. Fungsi perilaku suatu program dan fungsi target

Bayangkan kita ingin menghitung fungsi target:

```math
F(n)=n^2.
```

Kita membuat prosedur P: ambil n, hasilkan $3n$.

Fungsi yang benar-benar dihitung P:

```math
G(n)=3n.
```

P sendiri memiliki definisi operasional jelas, dan G dapat dihitung. Tetapi P tidak memenuhi spesifikasi F untuk semua input.

Keduanya sama pada n=0 dan n=3.

Bukti:

```math
n^2=3n
\Longleftrightarrow
n(n-3)=0.
```

Pada bilangan asli, solusi hanya 0 atau 3.

Apabila kita menguji program pada dua nilai itu saja, ia lolos. Tetapi algoritma kuadrat yang benar harus memenuhi semua n dalam domain.

Perangkat dapat menghitung suatu fungsi dengan benar sebagai perilaku aktual namun gagal menghitung fungsi target yang kita maksudkan.

### 4. Heuristik: aturan yang berguna tanpa jaminan target

Kata *heuristik* berasal dari bahasa Yunani yang berkaitan dengan menemukan. Dalam komputasi, heuristik adalah metode pencarian, pendekatan atau keputusan praktis yang tidak selalu dijamin memenuhi target secara tepat.

Misalkan kita ingin memilih dua angka berbeda dari suatu daftar yang jumlahnya sedekat mungkin dengan 10.

Heuristik sederhana: pilih angka terbesar yang tidak melebihi 10, lalu pilih angka berikutnya yang paling mendekatkan hasil ke 10.

Contoh daftar [1,4,6,9]. Pilih 9 dan 1, hasil 10. Heuristik bekerja tepat.

Namun pada daftar [2,4,6,9], pilih 9 lalu 2, hasil 11 dengan selisih 1. Pasangan (4,6) memberi tepat 10. Heuristik gagal mendapatkan solusi optimal.

Metode itu tetap melakukan langkah-langkah deterministik dan menghasilkan pasangan. Ia efektif untuk fungsi keluarannya sendiri, yaitu "pasangan yang dipilih aturan greedy". Ia hanya heuristik terhadap masalah optimasi yang didefinisikan secara independen.

Kita dapat membuat algoritma eksak dengan memeriksa semua pasangan.

Banyak pasangan bagi daftar n angka dengan posisi berbeda:

```math
\binom n2=\frac{n(n-1)}2.
```

Untuk setiap pasangan hitung selisih absolut terhadap 10. Pertahankan pasangan dengan selisih terkecil yang sudah diperiksa.

Invarian: setelah setiap tahap, pasangan tersimpan memiliki selisih minimal di antara seluruh pasangan yang telah diperiksa.

Setelah semua pasangan diperiksa, invarian berlaku bagi semua kandidat. Jadi metode eksak selalu menemukan pasangan optimal bila n≥2.

Heuristik dapat menghemat waktu, namun perbandingan perlu menyebutkan apakah hasil harus optimal, diperbolehkan perkiraan, atau hanya memerlukan solusi yang biasanya baik.

### 5. Algoritma aproksimasi bukan sembarang heuristik

Andaikan kita ingin mengaproksimasi $\sqrt2$ dengan selisih paling banyak $\varepsilon>0$.

Mulai dengan interval [1,2]. Nilai kuadrat 1 lebih kecil dari 2 dan 4 lebih besar dari 2.

Belah interval di tengah. Jika kuadrat titik tengah terlalu kecil, simpan setengah kanan. Jika terlalu besar, simpan setengah kiri. Bila tepat, selesai.

Setelah k langkah, lebar interval menjadi:

```math
2^{-k}.
```

Invarian: $\sqrt2$ berada dalam interval yang disimpan. Jika kita mengembalikan titik tengah, kesalahan tidak lebih dari setengah lebar:

```math
|m-\sqrt2|\le 2^{-(k+1)}.
```

Pilih k dengan $2^{-(k+1)}\le\varepsilon$. Algoritma ini memenuhi target aproksimasi yang telah didefinisikan, walaupun tidak menghasilkan ekspansi desimal tak berhingga dari akar.

Dengan demikian "tidak memberi nilai eksak" tidak selalu berarti "heuristik tanpa jaminan". Jika kontrak target meminta aproksimasi dengan batas galat tertentu dan metode terbukti memenuhi batas itu, ia algoritma yang benar bagi kontrak tersebut.

### 6. Tesis bukan teorema formal biasa

Kita telah membuktikan atau menggunakan teorema kesetaraan beberapa model: mesin Turing, mesin register, fungsi parsial rekursif dan kalkulus lambda.

Kesetaraan ini dapat didasarkan pada pemetaan formal dan bukti preservasi hasil dan terminasi. Kedua sisi sudah didefinisikan secara matematis.

Tesis Church–Turing berbeda. Ia menghubungkan gagasan informal prosedur efektif dengan kelas fungsi yang dihitung model Turing.

Kita tidak dapat membuktikan keanggotaan informal dengan hanya menggunakan definisi formal mesin Turing. Sisi informal harus diberi isi melalui analisis prosedur, pengalaman dan argumen mengapa setiap langkah efektif dapat dimodelkan.

Ada bukti pendukung yang kuat: sejumlah model yang berbeda secara intuitif memberikan kelas fungsi yang sama, dan berbagai variasi model tidak memperluas kelas fungsi efektif yang dihitung.

Tetapi menyebut tesis sebagai hipotesis empiris tentang semua fenomena fisik juga tidak tepat. Tesis matematis dan tesis fisik mempunyai domain serta jenis bukti berbeda.

Tesis efisiensi yang diperluas adalah pertanyaan ketiga: apakah model tertentu mensimulasikan model lain dengan overhead polinomial yang sesuai. Kesetaraan komputabilitas tidak menetapkan biaya itu.

### 7. Menyusun laporan klaim

Ambil pernyataan: "Komputer kami pasti paling cepat karena model kami Turing-complete."

Ada tiga masalah.

Pertama, Turing-complete tidak menyatakan latensi. Kedua, "paling cepat" membutuhkan definisi pembanding, tugas dan model biaya. Ketiga, kata "pasti" memerlukan bukti universal atau lingkup pengukuran yang tepat.

Pernyataan yang lebih dapat diuji:

> Dalam model abstrak ini, mesin dapat menyimulasikan mesin Turing. Pada perangkat yang diuji, untuk daftar input dan konfigurasi tertentu, waktu terukur dibandingkan dengan implementasi referensi menggunakan prosedur yang disebutkan.

Kalimat pertama membutuhkan bukti konstruktif. Kalimat kedua membutuhkan eksperimen nyata. Bab ini tidak memberikan hasil benchmark karena kita belum menjalankan perangkat tersebut.

Epistemologi komputasi bukan sekadar menambahkan kata "mungkin". Ia adalah pemilihan jenis bukti yang tepat untuk klaim yang sedang diajukan.

## Latihan berjenjang

### Klasifikasi mekanisme

1. Sebuah simulator komputer menampilkan posisi planet. Apakah dari output itu planet terbukti menghitung orbitnya?
2. Sebutkan bukti yang membedakan gerbang AND dari keluaran selalu nol setelah diuji tiga pasangan yang tidak sama dengan (1,1).
3. Pada pengendali kipas, sensor memberi S=0 secara keliru dan E=1. Pengendali memberi 0. Apakah AND salah terhadap input aktualnya?
4. Jika sensor benar S=1 dan E=1 tetapi output pengendali 0 pada kondisi normal, fungsi apa yang dilanggar?
5. Hitung posisi roda modulo delapan setelah lima tekanan dari posisi 6.
6. Hitung posisi setelah delapan belas tekanan dari posisi 2.
7. Berapa jumlah keadaan pada dua roda modulo delapan jika keduanya dapat diatur secara independen?
8. Apakah jumlah keadaan itu berarti dua roda selalu menyimpan hitungan lengkap sampai 63?
9. Berikan satu alasan menjalankan instruksi tidak otomatis membuktikan universalitas.
10. Apakah generator acak murni menjawab fungsi halting yang dipilih?
11. Bila dua jalur khusus sama-sama benar, bagaimana pilihan acak antarjalur mempengaruhi benar/salah?
12. Apa yang perlu diperiksa sebelum menganggap jaringan analog dapat menghitung nilai dengan presisi arbitrer?
13. Sebuah pencampur mengolah bahan material menjadi produk. Apakah ini otomatis berarti komputasi digital?
14. Mengapa satu alat dapat memiliki submekanisme komputasi dan bagian fisik yang tidak menghitung?
15. Beri contoh klaim kategori yang membutuhkan bukti empiris, bukan tabel model saja.

### Prosedur, heuristik dan epistemologi

16. Apakah $3n=n^2$ benar untuk n=1?
17. Untuk n=3, apakah pengujian P(n)=3n terhadap target kuadrat mendeteksi kesalahan?
18. Temukan seluruh n asli dengan $3n=n^2$.
19. Untuk daftar [3,4,6,8], heuristik memilih terbesar 8 lalu kandidat terdekat. Berapa selisih hasil? Apakah optimal?
20. Untuk daftar [1,4,6,12], aturan heuristik memilih angka terbesar tidak melebihi 10 lalu yang mendekatkan. Berapa hasil? Apakah optimal?
21. Berapa pasangan berbeda dari 6 posisi daftar?
22. Berapa pasangan dari 2 posisi? Dari 1 posisi?
23. Berapa lebar interval bisection [1,2] setelah 5 langkah?
24. Berapa batas galat jika mengembalikan titik tengah saat lebar $1/32$?
25. Minimal k berapa agar $2^{-(k+1)}\le1/100$?
26. Apa beda hasil eksak dan algoritma dengan kontrak galat?
27. Apakah algoritma Turing dengan 100 juta langkah masih bisa efektif?
28. Apa yang kurang pada klaim "program ini optimal" ketika hanya tiga input diuji?
29. Apakah ekuivalensi model Turing dengan register merupakan teorema matematika?
30. Apakah dari teorema itu terbukti semua proses fisik Turing-computable?
31. Apakah universalitas menyiratkan overhead polinomial untuk semua simulasi?
32. Bedakan tidak ditemukan bukti dengan terbukti tidak ada prosedur.

## Evaluasi

E1. Sebuah mesin mempunyai dua kandidat fungsi $f(A,B)=A$ dan $g(A,B)=A\lor B$. Rancang pengujian yang membedakannya dan sebutkan batas empiris pengujian tersebut.

E2. Sistem penghitung satu roda modulo delapan mengaku menyimpan jumlah input dari awal tanpa batas. Berikan kontra-contoh formal dan perubahan spesifikasi yang membuat roda cocok.

E3. Beri analisis mekanistik hipotesis pengendali kipas: kendaraan, aturan, fungsi, kondisi operasi, miskomputasi dan bukti tambahan yang diperlukan. Jangan mengklaim perangkat dibangun.

E4. Buktikan bahwa prosedur P(n)=3n benar untuk tepat dua input asli terhadap target kuadrat, dan jelaskan perbedaan fungsi perilaku dan target.

E5. Untuk daftar [2,4,6,9], tunjukkan kegagalan heuristik dan buktikan metode pemeriksaan seluruh pasangan menemukan selisih minimal.

E6. Berapa langkah bisection diperlukan agar batas galat titik tengah ≤1/1000 untuk interval awal lebar 1? Tuliskan invarian.

E7. Jelaskan mengapa klasifikasi "algoritma" atau "heuristik" bergantung pada target. Beri contoh satu program yang algoritma untuk satu fungsi dan heuristik untuk fungsi lain.

E8. Pisahkan tiga klaim: kesetaraan model formal, tesis Church–Turing matematis, dan tesis fisik. Sebutkan jenis bukti yang diperlukan untuk masing-masing.

## Pembahasan latihan

1. Tidak. Simulator menghitung model; orbit planet sendiri membutuhkan analisis mekanisme terpisah.
2. Uji (1,1): AND memberi 1, konstanta nol memberi 0.
3. Tidak terhadap bit aktual (0,1); pengendali memberi AND=0. Sistem sensor atau spesifikasi total gagal.
4. Konjungsi: AND(1,1)=1.
5. $(6+5)\bmod8=3$.
6. $(2+18)\bmod8=4$.
7. $8^2=64$.
8. Tidak. Dibutuhkan aturan carry dan mapping keadaan yang benar; bahkan dengan basis 64, hitungan tanpa batas masih tidak dapat ditampung.
9. Instruksi dapat hanya mengatur urutan kegiatan terbatas. Universalitas membutuhkan simulasi seluruh kelas program formal yang dimaksud, berikut memori ideal dan kontrol yang cukup.
10. Tidak. Keluaran acak bukan jawaban fungsi halting yang ditentukan, tanpa konstruksi perhitungan yang sah.
11. Tidak mengubah benar/salah; setiap jalur benar.
12. Input, output, noise, rentang, sensitivitas, akurasi baca dan kondisi terminasi/galat; model real ideal bukan bukti presisi fisik.
13. Tidak. Perubahan material bisa menjadi fungsi utama tanpa transformasi kendaraan yang medium-independent.
14. Bagian pengendali mengolah informasi sementara pompa, motor, sensor atau komponen lain mempunyai peran material yang berbeda.
15. Misal pengendali nyata memenuhi fungsi tabel untuk tegangan/panas tertentu. Dibutuhkan pengujian kondisi dan pengetahuan struktur, bukan logika tabel saja.
16. Tidak: 3 bukan 1.
17. Tidak. 9=9, contoh itu kebetulan benar.
18. 0 dan 3.
19. Pilih 8 dan 3, jumlah 11, selisih 1. (4,6) tepat 10, jadi tidak optimal.
20. Pilih 6 dan 4, jumlah 10 dan optimal. 12 di luar pilihan awal karena melebihi 10; aturan berikutnya di antara semua kandidat tersisa.
21. $\binom62=15$.
22. Satu dan nol.
23. $2^{-5}=1/32$.
24. Paling banyak $1/64$.
25. k=6 karena $2^{-7}=1/128\le1/100$, sedangkan $2^{-6}=1/64>1/100$.
26. Kontrak eksak meminta nilai sebenarnya; kontrak aproksimasi meminta nilai dalam batas tertentu. Keduanya dapat memiliki algoritma dengan bukti.
27. Ya bila aturan jelas, benar, dan selesai pada setiap masukan yang termasuk kontrak.
28. Definisi optimal, pembanding, domain masukan, bukti seluruh kandidat atau bukti batas kualitas. Uji terbatas saja tidak menjamin optimalitas universal.
29. Ya, kesetaraan antara dua model yang didefinisikan formal.
30. Tidak. Klaim fisik membutuhkan asumsi dan bukti tambahan.
31. Tidak. Komputabilitas tidak menetapkan biaya simulasi.
32. Belum ditemukan bukti bisa terjadi karena usaha pencarian terbatas. Terbukti tidak ada prosedur memerlukan teorema yang mengecualikan seluruh prosedur dari kelas model tertentu.

## Pembahasan evaluasi

E1. Uji A=0,B=1. f memberi 0 dan g memberi 1. Ini memisahkan dua kandidat pada model yang ditentukan. Pengujian nyata harus memastikan masukan dapat disetel, keluaran dibaca, dan kondisi operasi sah. Satu pengujian tidak memisahkan semua fungsi lain yang mungkin, bahkan bila dua kandidat telah dibedakan.

E2. Ambil keadaan awal q. Nol input memberi q. Delapan input memberi $(q+8)\bmod8=q$. Dua riwayat berbeda menghasilkan keadaan sama. Dari satu keadaan roda, decoder tidak dapat menentukan jumlah mana yang benar tanpa informasi tambahan. Spesifikasi yang cocok adalah menyimpan jumlah input modulo delapan, bukan jumlah penuh tanpa batas.

E3. Kendaraan adalah bit S dan E, keluaran Y. Aturan $S\land E$ menentukan fungsi abstrak. Bagian sensor dan pengendali mempunyai fungsi berbeda, dan kondisi operasi misalnya sinyal input valid serta daya stabil harus dipastikan. Sensor keliru bisa membuat sistem tujuan gagal tanpa kesalahan gerbang. Gerbang memberi 0 pada (1,1) dalam kondisi normal menunjukkan penyimpangan gerbang. Bukti tambahan meliputi seluruh pasangan input, respons ulang, intervensi kondisi dan struktur kausal. Ini rancangan, bukan hasil eksperimen nyata.

E4. Persamaan $3n=n^2$ memberi $n(n-3)=0$. Karena bilangan asli bagian dari integral domain, hasil kali nol mengharuskan n=0 atau n=3. Pemeriksaan kedua nilai memberi kesamaan. Fungsi perilaku G=3n total dan deterministik, tetapi target F adalah kuadrat dan berbeda pada seluruh nilai lain.

E5. Aturan memilih 9 lalu 2, hasil 11 dan selisih 1. Pasangan (4,6) menghasilkan 10 dan selisih 0. Karena selisih absolut tidak negatif, 0 adalah minimum global. Secara umum metode semua pasangan menyimpan kandidat dengan selisih minimal atas pasangan yang telah diperiksa; setelah kandidat baru, bandingkan dan perbarui bila lebih kecil. Invarian berlaku dari pasangan pertama. Setelah semua pasangan selesai, minimumnya global.

E6. Butuh $2^{-(k+1)}\le1/1000$. $2^{10}=1024\ge1000$, sedangkan $2^9=512<1000$. Jadi k=9, berdasarkan batas galat titik tengah. Invarian: akar berada di interval dan lebar setelah k langkah ialah $2^{-k}$; nilai kuadrat titik tengah menentukan setengah interval yang masih memiliki akar.

E7. Pada greedily memilih angka, program menentukan pasangan melalui aturan yang dapat dijalankan, sehingga algoritma bagi fungsi "pasangan greedy dengan aturan tersebut". Tetapi jika target adalah pasangan yang meminimalkan selisih dari 10, program tidak selalu benar (contoh E5). Ia heuristik terhadap target kedua. Menamai output sebagai solusi tidak membuktikan optimalitas sesuai target independen.

E8. Kesetaraan formal dibuktikan melalui simulasi, representasi dan preservasi hasil. Tesis matematis mengidentifikasi prosedur efektif informal dengan model formal; argumen teoretis dan konvergensi beberapa definisi mendukungnya, tetapi ia bukan teorema tanpa formalisasi sisi informal. Tesis fisik menyangkut kapasitas mekanisme yang dapat direalisasikan; memerlukan asumsi fisik, analisis usability dan bukti empiris. Tidak ada satu bukti simulasi abstrak yang otomatis menyelesaikan seluruh pertanyaan fisik.

## Daftar periksa

- Saya bisa membedakan model komputasi dari mekanisme fisik.
- Saya mengerti mengapa kontrol program, representasi, universalitas dan fungsi adalah sumbu yang berbeda.
- Saya bisa menguraikan klaim berdasarkan jenis bukti yang diperlukan.
- Saya dapat membedakan fungsi perilaku program dan target independen.
- Saya mengerti tesis Church–Turing, teorema kesetaraan model dan pertanyaan fisik/efisiensi tidak identik.

## Rujukan dan batas cakupan

- K17 Gualtiero Piccinini, *Physical Computation: A Mechanistic Account* (2015), Ch7 pp141–151, Epilogue pp274–276, Appendix §§1 dan 3 pp277–278,286 (PDF unggahan +11) actual. Pendekatan mekanistik, desiderata dan batas paradigma; sejarah efektif kalkulabilitas; kontras prosedur dan heuristik relatif target; status epistemik tesis. Posisi filosofis penulis diberi atribusi secara eksplisit.
- Seluruh kasus kipas, roda, program kuadrat palsu, pencarian pasangan serta bukti bisection dan evaluasi merupakan konstruksi pedagogis orisinal. Contoh hipotetis tidak dilaporkan sebagai desain yang sudah dibuat atau perangkat yang sudah diuji.
