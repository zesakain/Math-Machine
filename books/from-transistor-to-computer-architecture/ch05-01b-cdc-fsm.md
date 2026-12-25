# Bab 5.1 B — Keadaan, sinkronisasi dan kendali

Sistem sekuensial yang seluruh komponennya memakai clock sama dapat dianalisis dengan batas waktu sebelumnya. Tetapi masukan luar kadang tidak memiliki hubungan fase yang terjamin. Sistem juga perlu memulai dari keadaan yang diketahui dan menjalankan beberapa operasi dalam urutan yang benar.

## TCA05.06 — Metastabilitas dan sinkronisasi lintas clock

Metastabilitas berasal dari *meta-* (di luar bentuk biasa) dan stabilitas. Dalam elemen bistabil, titik setimbang di antara dua keadaan logis dapat bersifat tidak stabil. Bila sinyal data tiba terlalu dekat tepi sampel, elemen penyimpan dapat memasuki daerah analog yang tidak sesuai level logika valid.

Untuk memahami mengapa waktu penyelesaian tidak mempunyai batas pasti, gunakan model lokal hipotetis simpangan tegangan $x(t)$ dari titik metastabil:

```math
\frac{dx}{dt}=\frac{x}{\tau},\qquad x(t)=x(0)e^{t/\tau},\quad\tau>0.
```

Suatu ambang magnitude $a$ menandai keluarnya simpangan dari daerah kecil ini. Jika $0<|x(0)|<a$, waktu mencapai ambang:

```math
t=\tau\ln\frac{a}{|x(0)|}.
```

Ketika $|x(0)|$ mendekati nol, waktu tersebut tumbuh tanpa batas. Model ini menjelaskan secara konseptual mengapa menambah waktu membantu, tetapi tidak memberikan waktu maksimum deterministik.

Jika distribusi simpangan awal memiliki density kira-kira konstan dekat nol, keadaan masih berada dekat titik metastabil setelah waktu $T$ hanya jika

```math
|x(0)|<ae^{-T/\tau}.
```

Untuk interval kecil, peluangnya kira-kira sebanding dengan lebar interval itu, sehingga ekor penyelesaian berperilaku eksponensial. Konstanta dan $\tau$ bergantung perangkat. Model probabilistik sederhana bukan spesifikasi universal atau bukti laju kegagalan suatu produk.

*Clock domain crossing* (CDC) ialah perpindahan informasi antar kelompok elemen penyimpan yang menggunakan clock dengan hubungan fase/waktu berbeda atau tidak terjamin. Bahkan dua clock berfrekuensi nominal sama dapat berbeda fase atau drift jika berasal dari osilator independen.

Untuk sinyal level satu bit yang cukup lama stabil, gunakan abstraksi sinkronisasi dua tahap di domain penerima. Register pertama menangkap sinyal lintas domain; register kedua menangkap keluaran pertama pada tepi berikutnya. Logika penerima menggunakan keluaran tahap kedua, bukan tahap pertama. Waktu tambahan memungkinkan keadaan analog pertama pulih.

Bukan berarti kegagalan nol. Bila periode lebih pendek, waktu yang tersedia berkurang; routing antartahap, setup tahap kedua, dan karakteristik clock-to-Q juga memengaruhi waktu pemulihan. Penambahan tahap biasanya menambah latensi sekaligus mengurangi peluang propagasi metastabilitas, dengan syarat desain dan karakterisasi benar.

**Batas: pulsa.** Pulsa singkat bisa terjadi seluruhnya di antara dua tepi clock penerima. Dua register tidak membuat peristiwa yang tidak pernah disampel menjadi terlihat. Gunakan protokol yang memang menjamin notifikasi bertahan cukup lama atau pengiriman melalui handshake.

**Batas: bus banyak bit.** Jangan menerima satu kata atomik melalui sinkronizer independen untuk tiap bit. Jika kata berubah 0111 menjadi 1000, bit-bit dapat ditangkap pada siklus berbeda dan menghasilkan kombinasi campuran, walau semua bit akhirnya valid. Metastabilitas berkurang bukan berarti konsistensi kata terjamin.

Handshake (jabat tangan) memisahkan informasi dari notifikasi. Dalam model satu transaksi, pengirim menahan kata stabil dan mengirim permintaan; penerima menunggu permintaan tersinkron dan kondisi data siap, menangkap kata lalu mengirim pengakuan. Pengirim baru boleh mengubah kata setelah pengakuan diterima sesuai protokol. Desain nyata harus memverifikasi kestabilan data, timing, reset dan kemungkinan backlog. FIFO asinkron menyediakan mekanisme penyimpanan untuk aliran kata; implementasinya perlu protokol pointer dan batas penuh/kosong yang benar.

Sebuah simulasi diskret mungkin menampilkan bit langsung sebagai 0 atau 1 tanpa pernah menunjukkan metastabilitas. Ini adalah batas model, bukan bukti fisika tidak terjadi.

## TCA05.07 — Reset sinkron/asinkron dan enable

Reset mengembalikan keadaan ke nilai awal yang ditentukan. *Assert* berarti membuat sinyal kontrol aktif, *deassert* melepaskannya. Aktif-tinggi berarti aktif pada 1, aktif-rendah aktif pada 0.

Reset sinkron diinterpretasikan oleh register pada tepi clock aktif. Untuk reset aktif-tinggi $R$, enable $E$, data $D$:

```math
Q_{k+1}=
\begin{cases}
0,&R_k=1,\\
D_k,&R_k=0,E_k=1,\\
Q_k,&R_k=0,E_k=0.
\end{cases}
```

Prioritas dinyatakan eksplisit: reset mengalahkan enable. Jika reset terjadi di antara tepi tetapi sudah dilepas sebelum tepi berikutnya, register mungkin tidak merespons. Clock perlu berjalan untuk menangkap reset sinkron, dan sinyal perlu memenuhi timing.

Reset asinkron mengaktifkan fungsi reset tanpa menunggu tepi clock reguler, sesuai spesifikasi perangkat dan pulsa minimum. Namun pelepasan reset harus memenuhi syarat *recovery* dan *removal* relatif tepi clock. Keluarnya banyak elemen dari reset pada siklus berbeda dapat menghasilkan keadaan tidak konsisten. Pola umum pada perangkat yang mendukungnya ialah assert asinkron dan deassert disinkronkan per domain tujuan. Bukan aturan untuk menyambung rangkaian sembarang; gunakan kontrak perangkat yang telah dikarakterisasi.

Enable menentukan apakah register memperbarui data pada tepi valid. Enable nol tidak berarti clock fisik berhenti. Dengan multiplexer, register tetap menerima clock namun data berikutnya sama dengan keadaan lama.

Clock gating adalah pengendalian jalur clock sendiri. Meng-AND clock dengan suatu enable kombinatorial sembarang dapat menghasilkan pulsa pendek atau tepi tambahan bila enable berubah saat clock tinggi. Penghematan daya hanya sah jika gating dibuat melalui pembangkit clock/elemen yang mendukung dan diverifikasi timing. Untuk model dasar cukup gunakan enable data.

Contoh keadaan awal 101, urutan kontrol $(R,E,D)$ pada tiga tepi: $(0,0,000)$, $(0,1,110)$, $(1,1,111)$. Hasil 101,110,000. Reset memiliki prioritas, sehingga data 111 tidak dimuat pada tepi terakhir.

Reset juga bukan penghapusan semua data memori. Menyetel PC dan status kontrol ke nol tidak otomatis menulis semua alamat RAM menjadi nol. Kontrak reset harus menyatakan elemen mana terpengaruh.

## TCA05.08 — Counter, shift register dan register file

Counter (pencacah) menyimpan bilangan yang berubah menurut operasi tertentu. Counter naik $w$ bit tanpa load/reset, setiap enable aktif:

```math
c_{k+1}=(c_k+1)\bmod 2^w.
```

Modulo menyatakan pembungkusan karena lebar tetap. Counter 3 bit berubah 110 (6) ke 111 (7) ke 000 (0). Jika aplikasi membutuhkan jumlah yang tidak membungkus, pilih lebar cukup atau deteksi overflow.

Model PC Nand2Tetris mempunyai kontrol reset, load dan increment dengan urutan prioritas. Untuk lebar $w$:

```math
c_{k+1}=
\begin{cases}
0,&R=1,\\
D,&R=0,L=1,\\
(c_k+1)\bmod 2^w,&R=0,L=0,I=1,\\
c_k,&R=0,L=0,I=0.
\end{cases}
```

Implementasi logis memakai register dan logika kombinatorial: adder menghitung kandidat increment, rangkaian pemilih menerapkan prioritas, register menangkap hasil. Nand2Tetris menggunakan PC 16 bit dengan kontrak tersebut. Model ini bukan aturan semua arsitektur instruksi: PC byte-addressed pada instruksi lebar empat byte mungkin bertambah empat, dan cabang bisa memberi nilai lain.

Shift register menyimpan deretan bit dan menggesernya. Tetapkan konvensi vektor $(q_3,q_2,q_1,q_0)$, dengan $q_3$ paling kiri. Geser kiri satu bit dan masukkan bit serial $x$ di kanan:

```math
(q_3',q_2',q_1',q_0')=(q_2,q_1,q_0,x).
```

Semua ruas kanan memakai keadaan lama. Dari 1010 dengan x=1, hasil 0101. Jangan memperbarui satu per satu sambil membaca bit yang baru terubah, karena itu berbeda dari update bersama.

Jika tujuan adalah mengingat empat bit terakhir yang masuk, urutan input 1,0,1,1 dari keadaan nol memberi 0001,0010,0101,1011. Ini contoh sejarah berhingga yang diwakili keadaan.

Register file adalah kumpulan register yang bisa dipilih melalui alamat. Contoh empat register 8 bit memiliki alamat dua bit. Dengan dua port baca dan satu port tulis, dua hasil baca dapat dipilih independen; port tulis memuat data ke satu register terpilih pada tepi aktif jika write enable aktif.

Jika register $i$ memiliki enable tulis $W_i$ dan alamat tulis $a_w$, dekoder membentuk

```math
W_i=W\land[a_w=i].
```

Kurung siku bernilai satu jika pernyataan benar. Masukan data tulis dapat dibagi ke seluruh register, tetapi hanya register dengan enable aktif menangkapnya. Dua multiplexer independen memilih dua keluaran baca.

Contoh register $(R_0,R_1,R_2,R_3)=(5,9,2,12)$. Port baca alamat 0,3 menghasilkan 5,12. Bila enable tulis aktif pada alamat 1 dengan data 7, setelah tepi isi menjadi $(5,7,2,12)$. Perilaku baca alamat yang sama dengan tulis harus ditentukan oleh waktu pengamatan dan kontrak read-during-write; tidak semua perangkat sama.

## TCA05.09 — Datapath sekuensial dan kendali FSM

Datapath berarti jalur yang membawa dan mengolah data. Control path menghasilkan sinyal pemilih dan enable untuk menentukan operasi. FSM (*finite state machine*, mesin keadaan berhingga) mengatur urutan operasi.

Secara matematika, untuk keadaan $s_k$ dan input $u_k$:

```math
s_{k+1}=F(s_k,u_k),\qquad y_k=G(s_k,u_k).
```

Pada Moore machine, keluaran logis hanya fungsi keadaan $G(s_k)$. Pada Mealy machine, keluaran juga dapat bergantung input sekarang. Kedua model masih memerlukan perhatian timing; keluaran Moore melalui logika kombinatorial dapat memiliki glitch saat bit keadaan berubah.

Contoh original: sebuah akumulator 4 bit menerima dua masukan berurutan, kemudian menghasilkan jumlah modulo 16. Gunakan register A dan FSM kontrol dengan tiga keadaan:

| Keadaan | Input yang diperhatikan | Operasi pada tepi | Berikut |
| --- | --- | --- | --- |
| S0 | valid=0 | tahan A | S0 |
| S0 | valid=1 | A←d | S1 |
| S1 | valid=0 | tahan A | S1 |
| S1 | valid=1 | A←A+d (mod 16) | S2 |
| S2 | ack=0 | tahan A | S2 |
| S2 | ack=1 | tahan A | S0 |

Keluaran ready pada S0 dan S1, done pada S2. Ketika done aktif, A memuat hasil. Tabel ini lengkap untuk input kontrol relevan; input ack dapat diabaikan pada S0/S1, dan valid pada S2, sesuai kontrak. Input yang dikirim saat ready nol tidak diterima. Reset menetapkan S0, dan dapat menetapkan A=0 jika spesifikasi menghendaki.

Walkthrough: mula-mula S0,A=0. Pada tepi valid=1,d=11, A menjadi 11 dan masuk S1. Pada tepi valid=0, tetap. Berikut valid=1,d=7, A menjadi $(11+7)\bmod16=2$ dan keadaan S2. Saat ack=0 hasil tetap. Saat ack=1, kembali S0, siap menerima transaksi baru.

Bukti invarian:
- Di S0 tidak ada transaksi parsial yang belum selesai.
- Di S1 A sama dengan operand pertama transaksi sekarang.
- Di S2 A sama dengan jumlah dua operand modulo 16 dan tidak berubah sampai ack.

Bukti induksi per tepi. Reset menetapkan S0. Tepi valid S0 menyimpan operand pertama dan masuk S1. Tepi valid S1 menerapkan penjumlahan pada A lama dan operand kedua, lalu masuk S2. Bila valid nol, keadaan dan A tetap. Di S2 setiap tepi menahan A, hanya ack mengembalikan ke S0. Maka kontrak hasil berlaku untuk semua jejak kontrol sah.

Tiga keadaan dapat dienkode dua bit, misalnya 00,01,10. Encoding 11 belum digunakan; definisikan pemulihan ke S0 (dan keluaran ready/done aman menurut kontrak), bukan membiarkan hasil tak diketahui. Encoder one-hot tiga bit memberi alternatif dengan satu bit aktif per keadaan. Penghematan bit tidak selalu meminimalkan seluruh logika; pertimbangkan luas, delay dan kebutuhan pemulihan.

FSM dapat direalisasikan menggunakan tabel ROM untuk fungsi next-state dan output atau dengan gerbang kombinatorial. Jika $k$ bit keadaan dan $m$ bit input digunakan sebagai alamat, ROM penuh membutuhkan $2^{k+m}$ lokasi. Lebar tiap lokasi adalah jumlah bit keadaan berikutnya dan keluaran yang dikodekan. Ini biaya model tabel penuh, bukan ukuran optimal seluruh implementasi.

Dua FSM berhingga yang memiliki $M,N$ keadaan, masing-masing clock sama dan digabung tanpa keadaan tambahan, mempunyai paling banyak $MN$ keadaan gabungan. Sebagian mungkin tidak dapat dicapai. Kesamaan keluaran sesaat bukan ekuivalensi: ekuivalensi memerlukan keluaran sama untuk setiap jejak lanjutan. Untuk Moore, partisi awal menurut output, lalu bagi ulang berdasarkan blok tujuan setiap input sampai stabil. Jika dua keadaan tetap dalam blok sama, induksi panjang input membuktikan jejak keluaran masa depan sama. Dengan ini mereka dapat digabung tanpa perubahan perilaku eksternal.

Contoh dua keadaan output 0: satu selalu tetap 0, lainnya menuju state output 1 bila input 1. Mereka tidak ekuivalen karena urutan input satu bit membedakan. Pengujian beberapa jejak terbatas tidak membuktikan ekuivalensi semua jejak kecuali batas dan metode cakupan yang tepat tersedia.

## Latihan bertahap

1. Apa arti metastabil dalam penyimpanan fisik?
2. Pada model $x'=x/\tau$, jika x awal positif, ke arah mana simpangan bergerak?
3. Jika $\tau=1$ ns dan $a/|x(0)|=e^3$, berapa waktu keluar model?
4. Apakah ada batas penyelesaian deterministik jika x awal dapat mendekati nol?
5. Jika waktu tambahan $2\tau$, berapa faktor pengurangan peluang dalam model eksponensial?
6. Apakah dua clock nominal sama pasti sinkron?
7. Register mana pada sinkronizer dua tahap yang boleh menyediakan sinyal bagi konsumen?
8. Apakah dua tahap meniadakan probabilitas metastabil?
9. Mengapa pulsa singkat dapat hilang?
10. Mengapa sinkronizer independen per bit tidak menjamin konsistensi kata?
11. Di handshake, kapan pengirim boleh mengganti kata menurut model?
12. Sebut peran FIFO dibanding handshake satu transaksi.
13. Apa arti assert aktif-rendah?
14. Reset sinkron aktif hanya di tengah antara tepi lalu dilepas. Apakah pasti ditangkap?
15. Apa yang memicu reset asinkron?
16. Mengapa pelepasan reset asinkron perlu diperhatikan?
17. Reset prioritas, $R=1,E=1,D=1$. Hasil?
18. $R=0,E=0,Q=1,D=0$. Hasil setelah tepi?
19. Enable data nol: apakah clock fisik pasti berhenti?
20. Mengapa AND sembarang pada clock berpotensi berbahaya bagi timing?
21. Counter 4 bit bernilai 15, increment aktif. Nilai berikut?
22. Counter 5 bit bernilai 22, increment aktif. Nilai berikut?
23. PC model N2T, reset=1,load=1,inc=1,data=7. Hasil?
24. PC reset=0,load=1,inc=1,data=7. Hasil?
25. PC reset=0,load=0,inc=0, keadaan 9. Hasil?
26. Shift kiri 4 bit 1101 dengan bit masuk 0. Hasil?
27. Shift kiri 1011 dengan bit masuk 1. Hasil?
28. Dari nol, masukkan bit 1,1,0,1 melalui shift kiri 4 bit. Jejak?
29. Mengapa update shift harus memakai keadaan lama semua bit?
30. Register file 8 register membutuhkan berapa bit alamat?
31. Register file 16 register, 8 bit tiap register: kapasitas data?
32. Pada alamat tulis 2, enable=1, register mana yang mendapat load?
33. Apakah dua port baca dengan alamat sama wajib konflik?
34. Apa perbedaan Moore dan Mealy dari fungsi output?
35. FSM berhingga tujuh state membutuhkan paling sedikit berapa bit encoding biner biasa?
36. Dua FSM 3 dan 4 state, batas keadaan gabungan?
37. FSM 3 bit keadaan dan 2 input, ROM tabel penuh mempunyai berapa alamat?
38. Jika output kontrol 5 bit pada soal 37, berapa lebar ROM termasuk next-state?
39. Akumulator 4 bit menerima operand 14 dan 5, hasil?
40. Apakah output sama sekarang membuktikan dua keadaan FSM ekuivalen?

## Pembahasan latihan

**1.** Keadaan analog dekat titik setimbang tidak stabil, belum mewakili level logika valid dengan waktu penyelesaian terjamin.

**2.** Menjauh ke arah positif; $x(t)=x(0)e^{t/\tau}$.

**3.** $\tau\ln(e^3)=3$ ns.

**4.** Tidak, waktu logaritmik tumbuh tak terbatas.

**5.** $e^{-2}$ dalam model tersebut, bukan nilai universal produk.

**6.** Tidak. Fase dapat berbeda atau drift tanpa hubungan timing terjamin.

**7.** Keluaran tahap kedua, bukan pertama yang masih berpotensi metastabil.

**8.** Tidak, hanya mengurangi peluang propagasi.

**9.** Pulsa dapat terjadi di antara seluruh tepi sampel.

**10.** Bit-bit dapat tertangkap pada siklus berbeda sehingga campuran kata lama dan baru tampak.

**11.** Setelah pengakuan transaksi diterima dan kontrak protokol mengizinkan penggantian.

**12.** FIFO menyimpan beberapa kata sambil memisahkan laju pengirim dan penerima; handshake satu transaksi menunggu pengakuan sebelum mengganti kata.

**13.** Kontrol menjadi aktif ketika sinyal bernilai nol.

**14.** Tidak.

**15.** Aktivasi kontrol reset, tanpa harus menunggu tepi clock reguler, dalam batas spesifikasi perangkat.

**16.** Pelepasan dekat tepi dapat melanggar recovery/removal dan menimbulkan metastabilitas atau ketidakkonsistenan keadaan.

**17.** Nol.

**18.** Tetap satu.

**19.** Tidak, MUX enable dapat menahan nilai walau clock tetap berjalan.

**20.** Perubahan enable saat clock tinggi dapat menciptakan pulsa pendek atau tepi tambahan.

**21.** 0 karena modulo 16.

**22.** 23.

**23.** 0; reset tertinggi.

**24.** 7; load mendahului increment.

**25.** 9, tahan.

**26.** 1010.

**27.** 0111.

**28.** 0001,0011,0110,1101.

**29.** Semua elemen menangkap masukan dari keadaan lama pada tepi bersama menurut model; membaca bit yang sudah berubah mencampur waktu.

**30.** Tiga.

**31.** $16\cdot8=128$ bit.

**32.** Register 2 saja.

**33.** Tidak dalam model dua multiplexer baca independen; keduanya dapat membaca nilai sama.

**34.** Moore hanya keadaan, Mealy keadaan dan input sekarang.

**35.** Tiga, karena empat encoding dua bit tidak cukup dan delapan encoding tiga bit cukup.

**36.** Maksimum $3\cdot4=12$.

**37.** $2^{3+2}=32$ lokasi.

**38.** $3+5=8$ bit.

**39.** $(14+5)\bmod16=3$.

**40.** Tidak. Jejak input lanjutan dapat membedakan.

## Evaluasi mandiri

Empat poin tiap soal, target 32 dari 40.

1. Turunkan waktu sampai ambang a dari model $dx/dt=x/\tau$, kemudian jelaskan batas klaim probabilistik.
2. Dua clock masing-masing 100 MHz nominal tanpa sinkronisasi fase. Jelaskan apakah aman memperlakukannya sebagai satu domain sinkron.
3. Sinyal satu-bit berupa pulsa 2 ns melewati domain dengan periode sampel 10 ns. Apakah dua register menjamin event terlihat? Beri alternatif konseptual.
4. Bus data berubah dari 0000 ke 1111. Jelaskan bagaimana sinkronizer terpisah dapat menghasilkan kata yang tak pernah dikirim; nyatakan syarat handshake model.
5. Bedakan reset sinkron dan asinkron serta risiko pelepasan asinkron.
6. Counter 3 bit mulai 6. Kontrol $(R,L,I,D)$ berurutan $(0,0,1,0),(0,0,1,0),(0,1,1,5),(1,1,1,7),(0,0,0,2)$. Hitung jejak.
7. Shift register empat bit mulai 0101, bit masuk 0,1,1. Hitung semua keadaan.
8. Register file empat register awal $(2,4,6,8)$, baca alamat 0 dan 2, sekaligus tulis 9 ke alamat 2 pada tepi. Beri isi sebelum dan setelah tepi pada model baca kombinatorial, serta caveat.
9. FSM akumulator dalam bab, input valid/data 1/9,0/3,1/12,0/8 dan ack seluruhnya 0. Tulis jejak state,A,done.
10. Moore FSM memiliki keadaan A dan B output 0; A pada input 0 tetap A, input 1 menuju C output 1. B pada input apapun tetap B. Apakah A dan B ekuivalen? Jelaskan dengan jejak pembeda.

## Pembahasan evaluasi

**1.** Solusi $x(t)=x(0)e^{t/\tau}$. Magnitude mencapai a jika $t=\tau\ln(a/|x(0)|)$. Ketika simpangan awal mendekati nol, t membesar. Dengan asumsi density lokal mendekati konstan, peluang simpangan awal berada di interval sangat kecil proporsional terhadap lebar interval; memberi ekor kira-kira eksponensial. Konstanta, distribusi, gain dan kondisi perangkat tidak diketahui dari model, jadi tidak boleh mengklaim MTBF numerik universal.

**2.** Tidak. Nominal frekuensi sama tidak memberi batas fase/skew. Kedua sinyal bisa drift, sehingga data dapat tiba pada interval setup/hold tujuan. Perlu mekanisme CDC atau hubungan timing yang secara eksplisit dijamin dan dianalisis.

**3.** Tidak. Pulsa dua ns dapat sepenuhnya berada di sela dua tepi sepuluh ns; tahap pertama tidak pernah melihat satu. Alternatif berupa notifikasi level yang ditahan sampai pengakuan tersinkron, atau protokol transfer event yang memenuhi kebutuhan frekuensi dan timing.

**4.** Jika sebagian bit menangkap nilai baru lebih dahulu, kata sementara bisa 1010, tidak pernah dikirim oleh sumber. Dalam handshake model, sumber mempertahankan satu kata stabil sampai penerima menangkapnya dengan syarat timing sah dan pengakuan kembali; kontrol request/ack disinkronkan. Verifikasi fisik tetap diperlukan.

**5.** Reset sinkron hanya diambil pada tepi clock aktif jika memenuhi timing. Reset asinkron mengaktifkan reset tanpa menunggu tepi menurut kontrak perangkat. Pelepasannya dapat terjadi terlalu dekat clock sehingga melanggar recovery/removal. Sinkronisasi pelepasan per domain merupakan pola yang digunakan untuk mengelola risiko.

**6.** Keadaan 7,0,5,0,0. Dua increment membungkus; load mengalahkan increment; reset mengalahkan load dan increment; terakhir hold.

**7.** 1010,0101,1011. Tiap langkah menggeser semua bit lama satu posisi ke kiri, menyisipkan bit baru dari kanan.

**8.** Sebelum tepi isi $(2,4,6,8)$, keluaran baca (2,6). Sesudah tulis dan perambatan selesai isi $(2,4,9,8)$, keluaran baca (2,9), jika alamat tetap. Selama transisi tidak diklaim valid seketika. Register file lain dapat memiliki kontrak read-during-write berbeda, misalnya port baca sinkron.

**9.** Setelah valid 9: S1,A=9,done=0. Setelah valid 0: S1,A=9,done=0. Setelah valid 12: S2,A=$(9+12)\bmod16=5$,done=1. Setelah valid 0 dan ack 0: S2,A=5,done=1. Input terakhir tidak diterima karena menunggu ack.

**10.** Tidak. Input tunggal 1 membawa A ke C output 1, tetapi B tetap B output 0. Jejak pembeda membatalkan kesamaan keluaran masa depan.

## Kredit dan batas cakupan sumber

Chris Terman, MIT 6.004 Computation Structures Spring 2017, [§6.1 Annotated Slides](https://ocw.mit.edu/courses/6-004-computation-structures-spring-2017/pages/c6/c6s1/) (FSM, reset, encoding, ekuivalensi state dan metastabilitas), [§5.1](https://ocw.mit.edu/courses/6-004-computation-structures-spring-2017/pages/c5/c5s1/) (register), [§13.1](https://ocw.mit.edu/courses/6-004-computation-structures-spring-2017/pages/c13/c13s1/) (port register file). Nisan dan Schocken, *The Elements of Computing Systems*, Bab 3 §§3.2.2–3.3, halaman cetak 48–52, [Project 03](https://www.nand2tetris.org/project03), kontrak register dan PC.

Pengayaan primer mengenai CDC: Altera, *HardCopy Series Handbook*, Vol. 1 Bab 11 (September 2008), [bagian transferring data, pp.11–4–11–6](https://cdrdv2-public.intel.com/654051/hc_h51011.pdf), dan AMD/Xilinx [UG1387 versi 2022.2: synchronous vs asynchronous reset](https://docs.amd.com/r/2022.2-English/ug1387-acap-hardware-ip-platform-dev-methodology/Synchronous-Reset-vs.-Asynchronous-Reset). Rekomendasi platform spesifik bukan hukum universal semua perangkat. Model ODE lokal dan contoh akumulator adalah pengayaan original. Bukti kelayakan logis tidak mengklaim analisis analog, implementasi FPGA/ASIC, hasil timing, ataupun MTBF terverifikasi perangkat nyata.
