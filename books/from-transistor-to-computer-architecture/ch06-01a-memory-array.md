# Bab 6.1 A — Memori beralamat dan sel penyimpanan

Register menyimpan kata. Untuk menyimpan banyak kata, kita memerlukan identitas lokasi dan mekanisme pengaksesan. Bab ini membedakan kontrak memori logis dari teknologi nyata yang mewujudkannya.

## TCA06.01 — Address, data, read/write dan decoder memori

Address (alamat) adalah indeks lokasi memori. Data ialah informasi bit yang dibaca atau ditulis di lokasi itu.

Dalam model memori dengan $N$ lokasi, masing-masing $w$ bit, keadaan merupakan pemetaan

```math
M:\{0,\ldots,N-1\}\longrightarrow\{0,1\}^w.
```

Baca pada alamat $a$ menghasilkan $M(a)$ tanpa mengubah keadaan menurut kontrak logis. Tulis nilai $d$ pada alamat $a$ mengubah hanya lokasi tersebut:

```math
M'(i)=
\begin{cases}
d,&i=a,\\
M(i),&i\ne a.
\end{cases}
```

Asumsi $a$ valid dan operasi tulis diterima. Kontrak harus menyebut kapan hasil baca valid dan kapan tulis berkomitmen.

Pada memori register ideal Nand2Tetris, baca kombinatorial memilih isi lokasi menurut alamat sekarang; tulis berkomitmen pada pembaruan clock jika load aktif. Dalam model indeks waktu:

```math
y_k=M_k(a_k),\qquad
M_{k+1}(i)=
\begin{cases}
d_k,&L_k=1\text{ dan }i=a_k,\\
M_k(i),&\text{lainnya}.
\end{cases}
```

Ini bukan kontrak universal SRAM/DRAM fisik. Ada memori dengan port baca sinkron, latency beberapa siklus, pipeline, serta mode khusus jika baca dan tulis berbarengan.

Contoh memori empat lokasi awal $(2,4,6,8)$ dengan pembacaan alamat 1. Keluaran 4. Tulis data 9 ke alamat 3. Setelah komit, keadaan $(2,4,6,9)$. Baca alamat 1 lagi masih 4.

Untuk $N=2^a$ lokasi, tepat $a$ bit alamat dapat mewakili semua lokasi. Jika $N$ bukan pangkat dua, $\lceil\log_2N\rceil$ bit cukup, tetapi terdapat kode alamat tak valid yang perilakunya harus ditentukan. Contoh enam lokasi memerlukan tiga bit; 110 dan 111 tidak menunjuk lokasi valid.

Decoder berasal dari *decode*, menerjemahkan atau membuka makna suatu kode. Pada dekoder alamat, kode biner menjadi sinyal seleksi one-hot: tepat satu pilihan aktif untuk alamat valid.

Untuk 4 lokasi, masukan alamat $(a_1,a_0)$:

```math
s_0=\neg a_1\land\neg a_0,\quad
s_1=\neg a_1\land a_0,\quad
s_2=a_1\land\neg a_0,\quad
s_3=a_1\land a_0.
```

Bila alamat 10, hanya $s_2=1$. Buktikan: masing-masing masukan mempunyai tepat satu nilai, sehingga hanya satu minterm cocok dengan kedua bit. Dalam logika ideal, semua keluaran lain nol. Dalam mode fisik, glitch dekoder saat alamat berubah perlu ditangani dengan timing atau protokol.

Enable tulis per lokasi $W_i=W\land s_i$. Jika $W=0$, tidak ada lokasi ditulis. Jika $W=1$ dan alamat valid, hanya satu yang ditulis. Multiplexer baca memilih satu kata sesuai alamat. Ini adalah logika seleksi, bukan bukti perambatan instan.

## TCA06.02 — Register array, RAM hierarki dan port

RAM, *random-access memory*, menunjuk memori yang dapat diakses melalui alamat tanpa harus menelusuri semua alamat sebelumnya. Istilah random bukan berarti pemilihan acak. Pada model logis Nand2Tetris, semua alamat mempunyai mekanisme akses langsung. Teknologi fisik dapat menunjukkan latensi berbeda karena row buffer, bank, arah operasi, dan antrian.

Susunan register memberi realisasi logis RAM kecil. Untuk RAM $N\times w$, gunakan $N$ register lebar $w$. Distribusikan masukan kata ke register, demultiplexer/decoder menyalurkan enable ke satu register, dan multiplexer memilih output baca.

Demultiplexer adalah kebalikan fungsi pemilihan multiplexer dalam arti sinyal input diarahkan ke satu dari beberapa keluaran. Ia bukan invers aljabar bijektif dari multiplexer, karena pemilihan MUX membuang informasi masukan yang tidak dipilih.

Secara hierarkis, misalkan RAM 64 lokasi dibuat dari delapan unit RAM8, masing-masing delapan lokasi. Alamat enam bit dipisah menjadi tiga bit atas (pemilih modul) dan tiga bit bawah (alamat lokal).

Untuk alamat bilangan bulat $j$:

```math
b=\left\lfloor\frac j8\right\rfloor,\qquad r=j\bmod8,\qquad j=8b+r.
```

Contoh alamat 43: $b=5,r=3$. Bentuk enam bit 101011; prefiks 101 memilih modul 5, sufiks 011 memilih lokasi 3. Enable global hanya diteruskan ke modul 5; alamat lokal dapat diberikan kepada semua modul karena modul yang tidak terpilih tidak boleh menulis.

Pembuktian pencakupan hierarkis: setiap $j\in\{0,\ldots,63\}$ mempunyai pembagian Euclid unik menjadi $b,r$ pada rentang 0–7. Maka setiap alamat menunjuk tepat satu pasangan modul/lokasi, dan setiap pasangan tersebut punya satu alamat. Dengan induksi, kelipatan kapasitas dapat dibangun dengan menambah tingkat seleksi.

Nand2Tetris Project 03 menetapkan RAM8, RAM64, RAM512, RAM4K dan RAM16K, masing-masing kata 16 bit dengan alamat 3,6,9,12,14 bit. Tingkat terakhir dapat menggunakan empat modul RAM4K. Ia memperlihatkan konstruksi modular logis. Tidak berarti memori produksi besar dibuat dari jutaan flip-flop identik; sel fisik khusus lebih hemat area.

Port memori adalah antarmuka permintaan dan respons yang bisa melakukan operasi tertentu secara independen menurut kontraknya. Misalnya dua port baca memungkinkan dua alamat dipilih bersamaan, satu port tulis menerima alamat dan kata tulis. Port tidak sama dengan bank: bank adalah partisi penyimpanan, port adalah jalur akses yang diekspos.

Saat dua port meminta akses lokasi sama, operasi harus mengikuti aturan yang ditentukan. Pada dua port baca ideal, keduanya boleh mendapat nilai sama. Jika satu baca dan satu tulis ke alamat sama, perangkat bisa mengembalikan lama, baru, atau memerlukan kebijakan lain. Jika dua tulis konflik, urutan prioritas atau perilaku tak terdefinisi harus ditangani kontrak, bukan diasumsikan.

Setiap port tambahan dapat memerlukan lebih banyak rangkaian dekoder, jalur, pemilih, penguat baca, dan pengendali. Pada sel SRAM multiport, jumlah jalur dapat menambah dimensi fisik dua arah; contoh model MIT menunjukkan biaya area yang dapat tumbuh kira-kira kuadrat jumlah port pada susunan tertentu. Ini bukan rumus universal semua desain karena banyak organisasi alternatif.

## TCA06.03 — SRAM cell dan operasi bitline

SRAM berarti *static random-access memory*. Static menunjuk penyimpanan yang tidak membutuhkan siklus refresh berkala selama daya dan kondisi operasi yang diperlukan tersedia. SRAM tetap volatil jika daya hilang.

Salah satu struktur sel umum menggunakan enam transistor (6T): dua inverter CMOS silang terdiri empat transistor, ditambah dua transistor akses. Kita menggambarkannya secara konseptual, bukan memberi ukuran/layout.

Dua simpul internal menyimpan nilai komplemen. *Wordline* (jalur kata) mengaktifkan transistor akses seluruh sel pada satu baris. *Bitline* (jalur bit) membawa informasi dari/ke sel. Sel biasa memiliki pasangan bitline, sering disebut BL dan BL komplemen.

Mode simpan: wordline tidak aktif, simpul internal terisolasi dari bitline dan loop inverter mempertahankan keadaan.

Mode baca konseptual:
1. Siapkan kedua bitline pada tegangan awal, disebut *precharge*.
2. Putuskan pemberi precharge sesuai prosedur.
3. Aktifkan wordline yang memilih baris.
4. Sel menyebabkan perbedaan tegangan pada pasangan bitline.
5. *Sense amplifier* (penguat pengindraan) membedakan selisih kecil itu menjadi keluaran logika.

Dalam model arus konstan kecil dan kapasitor efektif $C$, hubungan $\Delta Q=C\Delta V$ dan $\Delta Q=I\Delta t$ memberi

```math
\Delta t\approx\frac{C\Delta V}{I}.
```

Jika kapasitansi jalur naik dua kali sedangkan target selisih tegangan dan arus tetap, waktu yang dibutuhkan dalam pendekatan ini naik dua kali. Ini menjelaskan motivasi untuk membagi susunan besar menjadi segmen lokal. Arus aktual tidak selalu konstan; model bukan prediksi timing presisi.

Mode tulis konseptual: penggerak tulis menetapkan pasangan bitline sesuai data yang dimaksud, wordline menghubungkannya ke simpul sel, dan sel berpindah ke keadaan stabil baru. Setelah akses ditutup, sel mempertahankan nilai. Rancangan fisik perlu menyeimbangkan kemampuan tulis terhadap kestabilan baca, noise, tegangan dan sizing. Naskah ini tidak menyatakan parameter transistor tertentu aman atau menghasilkan sel teruji.

Pada SRAM yang bekerja sesuai spesifikasi, baca tidak perlu membalik keadaan sel, berbeda dari baca DRAM yang melibatkan pembagian muatan dan pemulihan. Tetapi realisasi baca mempunyai margin terhadap gangguan; tidak berarti mustahil mengalami read disturb di kondisi tidak sah.

Contoh susunan delapan baris kata 6 bit: 48 sel penyimpanan data. Dekoder tiga bit memilih satu wordline; enam pasangan bitline membawa enam bit kata. Jumlah transistor penyimpanan ideal jika setiap sel 6T adalah 288, belum memasukkan decoder, sense amplifier, driver, jalur, redundansi, error correction atau area periferal. Jumlah transistor tidak langsung sama dengan area.

## TCA06.04 — DRAM cell, refresh dan row buffer

DRAM berarti *dynamic random-access memory*. Sel umum konseptual menggunakan satu transistor akses dan satu kapasitor (1T1C). Kapasitor menyimpan muatan yang merepresentasikan data. Kapasitas muatan berkaitan dengan tegangan melalui $Q=CV$.

Ketika transistor akses dimatikan, muatan tidak tetap sempurna karena kebocoran. Untuk model ideal muatan berkurang eksponensial:

```math
Q(t)=Q_0e^{-t/\tau},\qquad \tau>0.
```

Jika data tinggi perlu $Q(t)\ge Q_{\min}>0$, maka batas waktu model adalah

```math
t\le\tau\ln(Q_0/Q_{\min}).
```

Asumsi $Q_0\ge Q_{\min}$. Retensi nyata bervariasi antar sel, suhu, proses, tegangan dan standar perangkat. Jangan memakai konstan latihan sebagai periode refresh perangkat sebenarnya.

Refresh (penyegaran) memulihkan isi secara berkala sebelum kehilangan margin. DRAM membutuhkan daya dan aktivitas refresh yang benar untuk mempertahankan keadaan.

Baca DRAM konseptual memakai pembagian muatan. Misal kapasitor sel $C_s$ pada tegangan $V_s$ dan kapasitor bitline efektif $C_b$ pada tegangan precharge $V_p$. Saat terhubung ideal tanpa kebocoran ke sumber luar, muatan total terjaga:

```math
C_s V_s+C_bV_p=(C_s+C_b)V_f.
```

Maka

```math
V_f-V_p=\frac{C_s}{C_s+C_b}(V_s-V_p).
```

Jika $C_s$ jauh lebih kecil daripada $C_b$, perubahan tegangan bitline kecil. Sense amplifier mengindra tanda perubahan dan menguatkan menjadi level logika. Pembagian muatan mengubah keadaan sel, sehingga setelah pembacaan data harus dipulihkan (*restore*). Ini bukan sama dengan penghapusan logis yang terlihat oleh program; operasi baca normal mengembalikan isi, dengan mekanisme internal pemulihan.

Contoh model: $C_s=1$ unit, $C_b=9$ unit, $V_p=0{,}5$ V dan $V_s=1$ V. $V_f=(1+4{,}5)/10=0{,}55$ V. Selisih hanya 0,05 V. Jika $V_s=0$, $V_f=0{,}45$ V, selisih negatif 0,05 V. Nilai ini ilustratif, bukan parameter chip tertentu.

Sel disusun berbaris. Aktivasi satu baris memindahkan isi baris ke penguat pengindraan yang juga berperan sebagai row buffer (penyimpan baris terbuka). Pemilihan kolom kemudian memilih bagian baris yang dibutuhkan.

Row hit berarti akses menuju baris yang sudah terbuka di bank. Row miss dapat berarti baris tertutup atau harus menutup baris lama lalu mengaktifkan baru. Waktu layanan berbeda karena tahapan tersebut. Mengakses kolom lain dari baris yang sudah terbuka sering lebih cepat dalam model perangkat ini. Refresh juga memakai sumber daya internal dan dapat memengaruhi waktu layanan.

Jadi random access tidak berarti latensi setiap permintaan fisik sama. DRAM dioptimalkan untuk kapasitas data tinggi, tetapi mekanisme baris, penyegaran, dan antarmuka memengaruhi kinerja. SRAM menggunakan lebih banyak transistor per sel yang lazim dan tidak memerlukan refresh periodik, biasanya digunakan untuk ukuran lebih kecil dan waktu akses rendah. Pilihan bergantung desain, bukan perbandingan absolut.

## Latihan bertahap

1. Apa beda address dan data?
2. Memori 8 lokasi membutuhkan berapa bit alamat?
3. Memori 10 lokasi membutuhkan berapa bit alamat minimum?
4. Untuk memori soal 3, berapa kode alamat tak valid?
5. Memori awal $(1,2,3,4)$, tulis 7 ke alamat 2. Keadaan berikut?
6. Pada soal 5, baca alamat 0 setelah commit. Hasil?
7. Baca tidak destruktif secara logis berarti apa?
8. Dalam model N2T, apakah write berkomitmen ketika sekadar data input berubah tanpa load?
9. Dekoder dua bit untuk alamat 11: seleksi aktif mana?
10. Dekoder dua bit menghasilkan $s_0,\ldots,s_3$. Jika $W=0$, berapa enable lokasi aktif?
11. Apakah MUX merupakan fungsi bijektif dari semua bit data masuk?
12. RAM 32 lokasi tiap 8 bit: kapasitas data?
13. RAM64 dibagi delapan modul RAM8. Alamat 27 memilih modul dan lokasi mana?
14. Alamat 63 memilih modul dan lokasi mana?
15. Alamat enam bit 011101 memilih modul dan lokasi mana?
16. RAM128 dari modul RAM16: berapa jumlah modul?
17. Pada soal 16, alamat 89 memilih modul lokal mana dan offset?
18. RAM512 memerlukan berapa bit alamat?
19. RAM16K memerlukan berapa bit alamat?
20. RAM16K kata 16 bit: berapa kapasitas KiB?
21. Port dan bank berbeda dalam hal apa?
22. Apakah dua port baca pada alamat sama boleh menghasilkan nilai sama?
23. Apakah write dan read simultan pada satu alamat selalu memberi data baru?
24. Apa arti SRAM static?
25. Apakah SRAM nonvolatil?
26. Pada sel 6T, berapa transistor membentuk dua inverter silang?
27. Apa peran dua transistor lainnya?
28. Wordline aktif memilih apa?
29. Bitline membawa apa?
30. Apa fungsi precharge?
31. Apa fungsi sense amplifier?
32. Jika $C$ naik tiga kali, I dan target selisih tetap, perubahan waktu model?
33. Array 16 kata, 8 bit tiap kata, berapa sel dan transistor ideal 6T?
34. Apa beda baca SRAM normal dan baca DRAM secara internal?
35. Apa arti refresh DRAM?
36. Pada model $Q(t)=Q_0e^{-t/\tau}$, berapa fraksi Q setelah $t=\tau$?
37. Jika $Q_0/Q_{\min}=e^2$, batas waktu model?
38. Jika $C_s=2,C_b=8,V_s=1,V_p=0{,}5$, berapa $V_f$?
39. Apa yang dilakukan row buffer?
40. Mengapa row hit dapat lebih cepat daripada row miss?

## Pembahasan latihan

**1.** Address memilih lokasi; data adalah kata bit di lokasi.

**2.** Tiga.

**3.** Empat karena $2^3=8$ kurang dan $2^4=16$ cukup.

**4.** 6 kode (10–15).

**5.** $(1,2,7,4)$, indeks mulai nol.

**6.** 1.

**7.** Pembacaan mengembalikan isi tanpa perubahan keadaan memori yang terlihat oleh pemakai.

**8.** Tidak, perlu load aktif pada update yang sah.

**9.** $s_3$.

**10.** Nol.

**11.** Tidak, karena informasi masukan lain tidak muncul pada keluaran yang dipilih.

**12.** $32\cdot8=256$ bit.

**13.** $27=8(3)+3$, modul 3, lokasi 3.

**14.** $63=8(7)+7$, modul 7, lokasi 7.

**15.** Modul 3, lokasi 5.

**16.** $128/16=8$ modul.

**17.** $89=16(5)+9$, modul 5 dan offset 9.

**18.** Sembilan.

**19.** Empat belas, karena $16\ {\rm Ki}=16384=2^{14}$ lokasi.

**20.** $16384(16)=262144$ bit $=32768$ byte $=32$ KiB.

**21.** Port adalah antarmuka operasi, bank adalah partisi penyimpanan fisik/logis.

**22.** Ya dalam model multiplexer independen.

**23.** Tidak, bergantung kontrak mode baca/tulis dan waktu pengamatan.

**24.** Tidak perlu refresh periodik untuk retensi dalam kondisi daya dan operasi yang sah.

**25.** Tidak, SRAM biasa volatil.

**26.** Empat.

**27.** Transistor akses menghubungkan simpul penyimpanan dan pasangan bitline ketika wordline aktif.

**28.** Baris kata dalam organisasi model.

**29.** Informasi dari/ke simpul sel untuk pembacaan/penulisan.

**30.** Menyiapkan tegangan awal jalur sebelum akses.

**31.** Mendeteksi perubahan tegangan kecil dan mengubahnya menjadi keluaran logika.

**32.** Tiga kali lebih lama menurut pendekatan arus tetap.

**33.** $16\cdot8=128$ sel, $128(6)=768$ transistor sel ideal; periferal belum dihitung.

**34.** SRAM normal membaca keadaan loop tanpa pemulihan muatan berkala; DRAM membagi muatan pada baca dan perlu restore.

**35.** Memulihkan muatan/keadaan sel secara berkala sebelum retensi hilang.

**36.** $e^{-1}$ atau sekitar 0,368 kali muatan awal dalam model.

**37.** $2\tau$.

**38.** $(2\cdot1+8\cdot0{,}5)/(2+8)=0{,}6$ V.

**39.** Menahan data baris yang aktif, sehingga kolom dapat dipilih tanpa selalu mengaktifkan ulang sel baris tersebut.

**40.** Baris sudah aktif, sehingga dapat menghindari tahapan penutupan/aktivasi, menurut keadaan bank dan perangkat.

## Evaluasi mandiri

Empat poin tiap soal, target 32 dari 40.

1. Definisikan kontrak memori 5 lokasi lebar 3 bit. Berapa bit alamat dan kode tak valid? Beri kondisi update jika tulis diterima.
2. Turunkan dekoder 2-bit lengkap dan buktikan tepat satu output aktif untuk input valid stabil.
3. RAM 256 lokasi dibuat dari 16 modul RAM16. Tentukan modul dan offset alamat 173, dan buktikan pemetaan indeks unik.
4. Jelaskan bagaimana load dan multiplexer mewujudkan RAM register kecil tanpa merusak lokasi lain.
5. Dua baca dan dua tulis diminta ke alamat yang sama pada satu siklus. Apakah kapasitas empat port saja cukup menentukan hasil? Jelaskan kontrak yang diperlukan.
6. SRAM array 32 lokasi, 16 bit. Hitung sel dan jumlah transistor sel ideal jika 6T, serta jelaskan biaya yang belum dihitung.
7. Derivasikan pendekatan $\Delta t=C\Delta V/I$ dan jelaskan dua batasnya.
8. DRAM model $Q_0=4$ unit, $Q_{\min}=1$ unit, $\tau=10$ ms. Berapa retensi matematis? Apakah dapat langsung menjadi parameter refresh nyata?
9. DRAM $C_s=3,C_b=27,V_p=0{,}6$ V. Hitung $V_f$ jika $V_s=1{,}2$ V, lalu jika nol; jelaskan restore.
10. Bandingkan dua permintaan berturut-turut pada baris sama vs berbeda dalam bank DRAM. Apa yang dapat dan tidak dapat disimpulkan tentang latensi?

## Pembahasan evaluasi

**1.** Keadaan $M$ memetakan alamat 0–4 ke kata 3 bit. Perlu 3 bit alamat, sehingga kode 101,110,111 tak valid. Untuk tulis yang diterima ke alamat $a$ valid dengan data $d$, $M'(a)=d$ dan $M'(i)=M(i)$ untuk setiap $i\ne a$. Perilaku alamat tak valid harus didefinisikan terpisah.

**2.** $s_0=\neg a_1\land\neg a_0$, $s_1=\neg a_1\land a_0$, $s_2=a_1\land\neg a_0$, $s_3=a_1\land a_0$. Setiap kombinasi dua bit cocok satu minterm. Dua minterm berbeda memerlukan sedikitnya satu bit dengan nilai berlawanan, sehingga tidak dapat keduanya benar.

**3.** $173=16(10)+13$. Modul 10, offset 13. Pembagian Euclid memberi tepat satu hasil bagi dan sisa pada rentang $0\le r<16$. Karena $0\le j<256$, hasil bagi juga dalam 0–15. Setiap pasangan membentuk alamat unik $16b+r$.

**4.** Decoder mengaktifkan satu enable lokasi ketika alamat valid dan write enable aktif. Hanya register itu menangkap data pada tepi. Register lain memiliki enable nol dan mempertahankan nilai melalui umpan balik. MUX baca hanya memilih salah satu keluaran; dalam model tidak mengubah register.

**5.** Tidak. Perlu definisi konflik antara dua tulis (prioritas, larangan, atau mekanisme arbitrasi), hasil baca terhadap data lama/baru, latency dan timing komit. Jumlah port menunjukkan jalur akses potensial, bukan menentukan semantik akses simultan.

**6.** $32(16)=512$ sel. Ideal 6T memberi $512(6)=3072$ transistor sel. Belum decoder, sense amplifier, driver, jalur, I/O, kontrol, redundansi atau ECC. Area juga tidak hanya ditentukan hitungan transistor.

**7.** Kapasitor memenuhi $\Delta Q=C\Delta V$. Jika arus konstan, $\Delta Q=I\Delta t$, sehingga $\Delta t=C\Delta V/I$. Batas: arus/kapasitansi efektif dapat berubah selama transisi; target selisih dan pengindraan dipengaruhi noise/sense amplifier. Model bukan hasil pengukuran delay SRAM.

**8.** $t\le10\ln4\ {\rm ms}\approx13{,}86$ ms. Tidak boleh langsung digunakan pada chip karena parameter hipotetis; retensi sel terburuk, suhu, variasi dan spesifikasi refresh harus dipertimbangkan.

**9.** Bila $V_s=1{,}2$ V:

```math
V_f=\frac{3(1{,}2)+27(0{,}6)}{30}
=\frac{19{,}8}{30}=0{,}66\ {\rm V}.
```

Bila $V_s=0$:

```math
V_f=\frac{27(0{,}6)}{30}=0{,}54\ {\rm V}.
```

Perubahan sekitar $+0{,}06$ V atau $-0{,}06$ V dapat dibedakan oleh penguat dalam model. Tegangan kapasitor sel ikut berubah akibat pembagian muatan. Restore menuliskan kembali nilai yang diindra supaya retensi logis dipertahankan.

**10.** Permintaan baris sama dapat menggunakan row buffer yang sudah aktif, menghindari aktivasi ulang, sedangkan baris berbeda mungkin memerlukan precharge dan aktivasi. Ini memberi alasan struktural perbedaan latensi. Waktu aktual tetap bergantung timing perangkat, keadaan bank, penjadwalan controller, refresh serta antrian; tidak dapat mengklaim angka universal atau semua akses baris sama pasti lebih cepat pada sistem penuh.

## Kredit dan batas cakupan sumber

Nisan dan Schocken, *The Elements of Computing Systems*, Bab 3 §§3.1–3.3, halaman cetak 43–52, [PDF bab resmi](https://www.nand2tetris.org/_files/ugd/44046b_1801b5682e4d4a67bd05e14235665d8b.pdf), [Project 03](https://www.nand2tetris.org/project03). Chris Terman, MIT 6.004 Computation Structures, Spring 2017, [§14.1 Annotated Slides](https://ocw.mit.edu/courses/6-004-computation-structures-spring-2017/pages/c14/c14s1/), bagian memory technologies: SRAM array, bit cell/read/write, multiport, DRAM cell/read/write dan refresh.

Model matematis pembagian muatan, retensi eksponensial, dan pendekatan arus konstan dipakai sebagai pengayaan asli untuk menerangkan konsep, bukan parameter rancangan terverifikasi. Tidak ada klaim implementasi silikon, ukuran transistor, layout, refresh numerik atau performa produk. Semua latihan disusun orisinal.
