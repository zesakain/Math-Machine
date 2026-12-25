# Bab 14.1 A — Sintesis representasi dan audit

## RDI14.01 — Spesifikasi format data dan bukti roundtrip

Semua bab sebelumnya membangun alat matematika. Sekarang gunakan alat itu untuk merancang satu format data kecil yang dapat diperiksa tanpa mengetahui bahasa C.

Kita ingin menyimpan satu pembacaan sensor: identitas sensor, satu status biner, nilai berskala tetap, dan label teks pendek. Kita akan menyebut format pembelajaran ini **R1**. Nama ini adalah penanda lokal untuk format orisinal, bukan standar industri atau klaim atas protokol yang sudah ada.

**Spesifikasi** adalah kontrak tentang data yang sah, cara merepresentasikannya, dan bagaimana hasil ditafsirkan. Kata ini berasal dari Latin *specificare*, mengkhususkan. Menulis format berarti memilih representasi tunggal untuk setiap nilai dalam domain, bukan sekadar menetapkan jumlah byte.

### Domain abstrak

Sebuah record terdiri dari empat komponen:

- ID integer dalam rentang 0 sampai 65535.
- Status s yang hanya boleh 0 atau 1.
- Integer mentah q dari −32768 sampai 32767, yang merepresentasikan nilai fisik $v=q/256$ dalam satuan yang sudah disepakati.
- Label berupa urutan Unicode scalar values (tidak termasuk surrogate), yang UTF-8 sahnya memiliki panjang L dari 0 sampai 4 **byte**.

Scalar value adalah bilangan kode Unicode yang bukan surrogate, dengan batas tertinggi U+10FFFF. Label kosong sah. Kita tidak memaksakan normalisasi Unicode; dua urutan scalar yang tampak sama secara visual tetap merupakan dua nilai abstrak berbeda jika urutannya berbeda.

Kita juga tidak mengukur panjang label dalam jumlah glyph, grapheme cluster, atau code point. Sebuah scalar dapat membutuhkan satu hingga empat byte UTF-8. Satu grapheme yang dilihat pengguna dapat tersusun dari beberapa scalar.

### Tata letak frame

**Frame** adalah satu unit yang mengelompokkan field terkait. Offset dihitung dari nol. Semua angka heksadesimal menggunakan notasi prefiks 0x.

| Offset byte | Isi | Lebar |
|---|---|---|
| 0 | Penanda format 0xA7 | 1 |
| 1 | Versi 0x01 | 1 |
| 2 | Status 0x00 atau 0x01 saja | 1 |
| 3 | L, panjang label dalam byte | 1 |
| 4–5 | ID unsigned, byte paling signifikan dahulu | 2 |
| 6–7 | q signed two's complement, byte paling signifikan dahulu | 2 |
| 8 sampai 7+L | Label UTF-8 sah; kosong bila L=0 | L |
| 8+L | Checksum | 1 |

Lebar header adalah 8 byte, trailer satu byte. Panjang frame tepat $9+L$, yaitu 9 hingga 13 byte.

**Big-endian** berarti byte berbobot paling besar muncul lebih dahulu. Istilah sejarahnya berhubungan dengan dua kelompok dalam *Gulliver's Travels* yang berselisih dari ujung mana telur dibuka. Dalam format data, maknanya ditentukan secara matematis, bukan oleh cerita itu.

Untuk bilangan unsigned u dalam 0 sampai 65535, definisikan

```math
H=\left\lfloor\frac u{256}\right\rfloor,\qquad
B=u\bmod256.
```

Decoder merekonstruksi $u=256H+B$. Pembagian Euclid memberi hasil bagi dan sisa unik, sehingga kedua byte unik.

Untuk q bertanda, internal word unsigned w adalah q jika q nonnegatif, atau q+65536 jika q negatif. Decoder mengembalikan w jika w\lt32768, atau w−65536 jika w≥32768. Ini persis invers dalam rentang signed 16-bit.

Status memiliki satu bit informasi mengingat hanya dua pilihan, tetapi disimpan dalam satu byte agar tata letak mudah dibaca. Nilai byte lain dilarang. Ruang yang tidak digunakan ini adalah akibat desain, bukan informasi tambahan.

### Checksum

**Checksum** adalah jumlah pemeriksaan yang digunakan untuk mendeteksi sebagian perubahan data. Di sini pilih c sebagai negatif jumlah semua byte sebelumnya, modulo 256:

```math
c=-\sum_{j=0}^{7+L}b_j\bmod256.
```

Ambil perwakilan c dalam 0 sampai 255. Decoder memeriksa bahwa jumlah seluruh byte termasuk checksum memenuhi

```math
\sum_{j=0}^{8+L}b_j\equiv0\pmod{256}.
```

Format ini sengaja memakai pemeriksaan sederhana agar pembuktian dapat dikerjakan tangan. Ia bukan kriptografi, bukan autentikasi, dan tidak melindungi terhadap perubahan terencana.

### Contoh lengkap

Ambil ID 258, status 1, q=−384 sehingga nilai v=−1.5, label "é" dengan scalar U+00E9. UTF-8 label adalah dua byte C3 A9 (heksadesimal). ID 258 adalah word 0x0102. Word signed −384 adalah 65536−384=65152, yaitu 0xFE80.

Delapan header dan dua byte label:

```text
A7 01 01 02 01 02 FE 80 C3 A9
```

Jumlah desimal: 167+1+1+2+1+2+254+128+195+169=920. Sisa 920 modulo 256 adalah 152. Checksum 256−152=104=0x68.

```text
A7 01 01 02 01 02 FE 80 C3 A9 68
```

Total 1024, kelipatan 256. Panjang 11 tepat sama dengan 9+2.

### Pemeriksaan dan bukti roundtrip

**Roundtrip** berarti mengubah nilai menjadi representasi, kemudian membacanya kembali (atau sebaliknya). Kita menuntut dua arah dalam domain yang benar.

Definisikan encoder E hanya untuk domain abstrak yang telah disebutkan. Decoder D mengambil satu kandidat frame lengkap sebagai urutan byte. Decoder boleh menolak input di luar domain.

Urutan pemeriksaan D:

1. Pastikan tersedia sedikitnya 9 byte; jangan membaca offset yang belum tersedia.
2. Periksa penanda dan versi, status hanya 0/1, L≤4.
3. Pastikan panjang kandidat tepat 9+L. Jika lebih pendek, frame terpotong; jika lebih panjang, bukan satu frame sah bagi fungsi ini.
4. Periksa checksum.
5. Periksa label UTF-8 sah secara ketat, termasuk penolakan urutan overlong, surrogate, scalar di atas U+10FFFF dan urutan terpotong.
6. Baca ID dan q sesuai rumus byte serta signed decoding. Hasil label adalah urutan scalar tanpa normalisasi atau penggantian otomatis.

Catatan: decoder ini membaca satu kandidat yang batasnya sudah diberikan. Ia tidak diklaim dapat menemukan kembali sinkronisasi secara sempurna dalam aliran byte rusak. Penanda A7 dapat muncul di field lain, sehingga pencarian byte A7 saja tidak membuktikan awal frame.

Untuk record abstrak d yang sah, pembagian Euclid memulihkan ID, pemetaan signed word memulihkan q, status disalin utuh, dan UTF-8 well-formed merupakan pengodean yang unik bagi urutan scalar. Length dan checksum dihitung sesuai definisi. Jadi $D(E(d))=d$.

Sebaliknya, ambil frame f yang diterima D. Penanda, versi, status, panjang, word dan label sudah memenuhi format. Ketika E mengodekan hasil D(f), setiap bagian tetap sama. Checksum unik modulo 256 pada byte terakhir juga sama. Jadi $E(D(f))=f$.

Apabila decoder mengganti byte teks tidak sah dengan U+FFFD, atau menghapus BOM dengan diam-diam, identitas kedua dapat gagal. Itulah alasan spesifikasi kita menyatakan perilaku penolakan dan tidak memodifikasi label.

## RDI14.02 — Pemodelan diskret, batas keadaan dan ketepatan numerik

Representasi berlebar tetap tidak bisa menyimpan semua bilangan real dengan tepat. Untuk q signed 16-bit berskala 1/256, nilai yang dapat direpresentasikan adalah

```math
\left\{\frac q{256}:q\in\mathbb Z,-32768\leq q\leq32767\right\}.
```

Jumlahnya 65536. Minimum −128, maksimum $127+255/256=127.99609375$, dan langkah antar nilai adalah 1/256.

Jika input fisik x bukan kelipatan 1/256, kita perlu aturan konversi terpisah sebelum encoding. Pilih pembulatan ke integer terdekat untuk $256x$, dengan seri tepat di tengah dipecahkan ke integer genap. Setelah pembulatan, cek rentang q. Jika di luar, tolak; jangan wrap diam-diam.

Jika konversi diterima, galat kuantisasi paling banyak 1/512 dalam satuan nilai x:

```math
\left\lvert x-\frac q{256}\right\rvert\leq\frac1{512}.
```

Kata **kuantisasi** terkait Latin *quantus*, seberapa banyak; artinya kita memetakan nilai dari himpunan yang lebih luas ke tingkat-tingkat diskret. Galat ini hanya galat representasi, bukan kalibrasi sensor, pembacaan fisik, atau efek akumulasi kalkulasi.

Konversi x=0.1 menghasilkan q=26, nilai tersimpan 26/256=0.1015625. Galat absolut 0.0015625. Pada x=128, q=32768 di luar rentang. Menyimpan hasil wrap 0x8000 akan didekode sebagai −128, bertolak belakang dengan input.

Penjumlahan q1 dan q2 harus diperiksa sebelum penyimpanan. Jika q1=30000 dan q2=4000, jumlah 34000 di luar rentang. Operasi aritmetika matematis tetap benar; hanya hasil tidak bisa direpresentasikan dalam word yang dipilih. Ini disebut overflow (hasil melampaui kapasitas), bukan bukti bahwa aljabar integer salah.

**Saturasi** adalah kebijakan alternatif yang membatasi hasil di ujung rentang. Pada contoh, saturasi menghasilkan 32767, sedangkan wrap menghasilkan 34000−65536=−31536. Penolakan, saturasi, dan wrap adalah tiga kontrak berbeda. Format R1 menggunakan penolakan pada konversi, bukan dua alternatif lain.

### Banyak keadaan dan batas format

Untuk L tetap, sebelum validasi terdapat $256^{9+L}$ pola byte mentah. Tetapi frame sah lebih sedikit karena penanda, versi, status, teks, panjang dan checksum membatasi himpunan.

Jika kita batasi label latihan ke L karakter ASCII (masing-masing 0 sampai 127), jumlah frame sah untuk L tertentu adalah

```math
N_L=2^{16}\cdot2\cdot2^{16}\cdot128^L.
```

Faktornya adalah ID, status, q dan label. Checksum bukan faktor 256, karena ditentukan oleh data. Penanda dan versi juga tidak menyumbang pilihan pada versi ini.

Dengan L=0, ada $2^{33}$ record abstrak sah. Dengan L=4 dan ASCII saja, ada $2^{61}$ record. Hasil ini tidak menghitung seluruh label UTF-8 yang sah. Untuk seluruh Unicode, pencacahan harus membedakan panjang byte dan banyak scalar.

Agar decoder formal menjadi mesin berkeadaan hingga, ia cukup menyimpan prefix kandidat sampai panjang maksimum 13 byte, atau keadaan kompak hasil pemeriksaan sementara. Karena maksimum terbatas, banyak keadaan prefix juga berhingga. Batas atas kasar jika menyimpan setiap prefix byte:

```math
1+256+256^2+\cdots+256^{13},
```

ditambah keadaan menolak atau menerima bila diperlukan oleh model. Batas ini bukan jumlah keadaan minimal. Kita dapat mengurangi penyimpanan dengan memelihara counter L, jumlah checksum modular dan keadaan validasi UTF-8; pembuktian minimalitas merupakan tugas berbeda.

Jika label tidak memiliki panjang maksimum, pembatasan lama tidak lagi berlaku untuk penyimpanan seluruh label. Mesin dapat memvalidasi sejumlah aspek format melalui keadaan terbatas, tetapi menghasilkan kembali record lengkap dapat membutuhkan penyimpanan keluaran yang tumbuh. Bedakan bahasa frame sah, penerimaan, dan fungsi dekode data.

### Bukti dan pengujian

Bukti roundtrip berlaku untuk seluruh domain matematika. Uji implementasi masa depan perlu memeriksa apakah prosedur nyata mengikuti definisi itu. Contoh uji batas minimal:

- ID 0 dan 65535; q minimum dan maksimum.
- Status yang tidak sah, misalnya byte 2.
- Label kosong, satu ASCII, batas empat byte.
- Urutan UTF-8 terpotong dan overlong.
- Panjang kandidat salah, penanda salah, versi tidak dikenal.
- Satu byte berbeda sehingga checksum gagal.
- Dua byte berbeda tetapi checksum tetap benar, untuk membuktikan keterbatasan deteksi.

Belum ada klaim bahwa implementasi bahasa tertentu, compiler tertentu, atau perangkat fisik sudah diuji. Di sini kita membuktikan dan menghitung spesifikasi abstrak serta membuat kasus uji yang dapat direproduksi.

## RDI14.03 — Audit klaim probabilitas dan representasi

Kita sering mendengar kalimat "checksum 8-bit memiliki peluang kesalahan tidak terdeteksi 1/256". Tanpa model kerusakan, kalimat itu terlalu luas.

Kita tahu satu frame sah memiliki jumlah byte kongruen nol modulo 256. Jika tepat satu byte diganti dengan nilai byte lain, definisikan delta sebagai perbedaan nilai baru dan lama modulo 256. Delta tidak nol. Jumlah baru adalah delta modulo 256, sehingga checksum pasti gagal. Peluang lolos adalah nol dalam model satu perubahan byte nontrivial.

Jika tepat dua byte berbeda diganti, dengan perubahan modular $\Delta_1,\Delta_2$, checksum lolos tepat ketika

```math
\Delta_1+\Delta_2\equiv0\pmod{256}.
```

Bila kedua delta independen dan masing-masing seragam pada 255 residu nonnol, untuk setiap delta pertama ada tepat satu dari 255 delta kedua yang meniadakannya. Potensi lolos pemeriksaan checksum adalah 1/255. Pemeriksaan panjang, versi atau UTF-8 dapat menolak sebagian kandidat itu, sehingga peluang decoder menerima frame rusak paling banyak 1/255 di bawah model ini.

Jika pemeriksaan checksum saja diuji terhadap kandidat dengan final byte independen uniform pada 0 sampai 255 relatif terhadap byte lainnya, untuk setiap prefix tepat satu nilai final byte sah. Peluang lolos tepat 1/256. Ini model ketiga, bukan ukuran universal.

Contoh deterministik menunjukkan kelemahan. Pada frame dengan byte ID 01 02, ubah menjadi 02 01. Jumlah dua byte tetap tiga. Checksum tidak berubah, tetapi ID berubah dari 258 menjadi 513. Seluruh aturan frame dapat tetap lolos. Artinya checksum bukan autentikasi dan tidak menjamin integritas adversarial.

Jika penyerang atau proses terencana bebas menentukan data dan checksum, ia dapat memilih ulang checksum yang cocok. Tidak ada probabilitas kecil yang bisa diklaim tanpa distribusi pilihan penyerang; ini adalah fakta konstruksi.

### Risiko pengulangan

Ambil model hipotetis pemeriksaan checksum final acak independen, sehingga peluang lolos per kandidat adalah $r=1/256$. Untuk m kandidat independen, peluang setidaknya satu lolos:

```math
1-(1-r)^m.
```

Batas gabungan paling banyak $\min(1,m/256)$ walaupun antar kejadian lolos tidak independen, selama masing-masing mempunyai peluang r. Jangan mencampur independensi antar kandidat dengan independensi byte dalam satu kandidat.

Untuk m=10, nilai eksak model independen sekitar 0.03838. Ini adalah peluang lolos **pemeriksaan checksum**, bukan peluang diterima seluruh decoder dan bukan tingkat kerusakan perangkat nyata.

Untuk memperkirakan tingkat kesalahan aktual, kita harus menentukan percobaan, distribusi atau prosedur sampling, ukuran sampel dan kondisi lingkungan. Bila suatu uji statistik menghasilkan m kesalahan dari n pengujian, estimator m/n mempunyai sifat yang bergantung pada model sampling. Tidak adanya kesalahan pada sedikit sampel tidak membuktikan peluang kesalahan nol.

### Tiga pertanyaan audit

Sebelum menerbitkan klaim tentang representasi, tanyakan:

1. **Definisi** — mana yang termasuk record abstrak, frame sah, dan hasil rusak? Apakah urutan byte dan kebijakan galat ditetapkan?
2. **Teorema** — mana klaim yang dibuktikan dari spesifikasi, seperti roundtrip atau deteksi satu byte berubah? Apakah asumsi probabilitas dinyatakan sebelum rumus?
3. **Empiris** — mana yang dinilai melalui implementasi, pengukuran dan pengujian nyata? Apakah versi, data dan batas pengujian dicatat?

Representasi yang terdefinisi dilakukan melalui hubungan matematis. Kecepatan, penggunaan memori dan reliabilitas perangkat adalah pertanyaan berbeda yang membutuhkan bukti masing-masing. Curriculum ini tidak menyiratkan satu format yang tepat untuk seluruh kebutuhan.

## Latihan berjenjang

### A — Kontrak dan byte

**1.** Berapa panjang frame jika label kosong?

**2.** Berapa panjang frame maksimum?

**3.** Untuk L=3, di offset berapa checksum berada?

**4.** ID 1025: tulis dua byte big-endian desimal dan heksadesimal.

**5.** Dekode ID dari byte AB CD.

**6.** q=−1: tulis word heksadesimal.

**7.** Dekode q dari word 0x8000, lalu cari v.

**8.** Dekode q dari word 0x7FFF, lalu cari v.

**9.** Apakah byte status 0x80 diterima?

**10.** Apakah L=5 diterima?

**11.** Label UTF-8 valid C3 A9. Berapa L?

**12.** Label ASCII "ABCD". Berapa L?

**13.** Label yang terdiri dari satu scalar dengan empat byte diikuti huruf ASCII A. Sah dalam R1?

**14.** Jika frame L=2 tetapi panjang kandidat 10 byte, apa hasilnya?

**15.** Jelaskan mengapa ID big-endian 01 00 tidak sama dengan 00 01.

### B — Checksum dan kanonikalitas

**16.** Prefix A7 01 00 00 00 00 00 00. Hitung checksum.

**17.** Prefix A7 01 01 00 00 01 FF FF. Hitung checksum.

**18.** Prefix A7 01 00 01 00 01 00 00 41. Hitung checksum.

**19.** Frame 16 dengan checksum yang benar, lalu byte status diubah dari 0 menjadi 1. Apakah checksum lolos?

**20.** Frame 16 tetap seluruhnya sama, kecuali checksum diganti nilai lain. Apakah lolos?

**21.** Sebuah frame mempunyai byte ID 00 01. Ubah menjadi 01 00 dengan checksum lama. Apakah checksum lolos? Apakah ID sama?

**22.** Mengapa status selain 0/1 harus ditolak meskipun checksum benar?

**23.** Kandidat memiliki label UTF-8 overlong dengan checksum benar. Apakah R1 menerimanya?

**24.** Jika decoder menerima teks cacat dan menggantinya dengan U+FFFD, identitas roundtrip arah mana dapat gagal?

**25.** Buktikan bahwa checksum untuk prefix tetap unik.

**26.** Apakah penanda A7 menjamin bahwa setiap A7 dalam sebuah aliran adalah awal frame?

**27.** Jika dua urutan scalar berbeda terlihat sama secara visual, apakah R1 menganggapnya satu record?

### C — Rentang, pencacahan dan kuantisasi

**28.** Apa minimum dan maksimum q?

**29.** Berapa banyak nilai v unik yang dapat disimpan?

**30.** Apakah v=1/2 dapat disimpan tepat? Cari q.

**31.** Apakah v=1/3 dapat disimpan tepat?

**32.** Konversi x=0.5/256 dengan pembulatan nearest-even. Cari q.

**33.** Konversi x=1.5/256 dengan aturan yang sama.

**34.** q1=−30000,q2=−4000. Apakah hasil jumlah dapat disimpan?

**35.** Untuk hasil 34, berikan hasil alternatif saturasi dan wrap.

**36.** Berapa banyak frame sah dengan label kosong?

**37.** Berapa banyak frame sah dengan label tepat satu ASCII?

**38.** Dalam pencacahan 37, apakah checksum menambah faktor 256?

**39.** Berapa jumlah pola byte mentah untuk kandidat frame berpanjang 10 byte?

**40.** Apakah batas kasar jumlah prefix membuktikan bahwa decoder harus memiliki sebanyak itu keadaan minimal?

### D — Probabilitas dan bukti

**41.** Jika tepat satu byte berubah nontrivial, berapa peluang lolos checksum 8-bit dalam R1?

**42.** Jika dua perubahan modular independen uniform nonnol, berapa peluang checksum lolos?

**43.** Jika checksum final dipilih uniform independen dari prefix, berapa peluang lolos checksum?

**44.** Pada model 43 dengan dua kandidat independen, cari peluang setidaknya satu lolos.

**45.** Apakah tidak ada kesalahan pada seratus uji membuktikan bahwa implementasi nyata pasti bebas kesalahan? Jelaskan.

## Kunci latihan

**1.** 9 byte.

**2.** 13 byte.

**3.** 8+3=11.

**4.** $1025=4(256)+1$. Byte desimal 4,1; heksadesimal 04 01.

**5.** $171(256)+205=43981$.

**6.** FFFF, karena 65536−1=65535.

**7.** w=32768, q=−32768, v=−128.

**8.** q=32767, v=127.99609375.

**9.** Tidak, seluruh status byte harus tepat 00 atau 01.

**10.** Tidak, maksimum empat byte.

**11.** Dua byte.

**12.** Empat byte.

**13.** Tidak, lima byte.

**14.** Tolak; panjang yang benar 11 byte.

**15.** Big-endian 01 00 berarti 256, sedangkan 00 01 berarti 1.

**16.** Jumlah 167+1=168, sehingga checksum 88=0x58.

**17.** Jumlah 167+1+1+1+255+255=680. Sisa 168, sehingga checksum 88=0x58.

**18.** Jumlah 167+1+1+1+65=235. Checksum 21=0x15.

**19.** Tidak, delta total +1.

**20.** Tidak, perubahan satu byte checksum menghasilkan delta nonnol.

**21.** Checksum lolos karena jumlah ID byte tetap 1. ID berubah dari 1 menjadi 256.

**22.** Checksum hanya menguji kongruensi. Domain status merupakan syarat terpisah.

**23.** Tidak. UTF-8 tidak sah ditolak walaupun checksum benar.

**24.** $E(D(f))=f$ dapat gagal jika f diterima setelah teks diubah. Decoder baru itu juga melanggar kebijakan R1 untuk menolak input cacat.

**25.** Persamaan c≡−sum(prefix) modulo 256 memiliki tepat satu wakil integer pada 0..255.

**26.** Tidak. Byte tersebut boleh muncul pada ID, q, label yang sah sebagai byte lanjutan pada konteks tertentu, atau checksum. Satu byte penanda tidak cukup memulihkan batas.

**27.** Tidak, kesamaan record mengikuti urutan scalar, bukan tampilan visual.

**28.** −32768 dan 32767.

**29.** 65536.

**30.** Ya, q=128.

**31.** Tidak, 256/3 bukan integer.

**32.** q=0, integer genap pada seri 0 dan 1.

**33.** q=2, integer genap pada seri 1 dan 2.

**34.** Tidak, jumlah −34000 di bawah −32768.

**35.** Saturasi −32768; wrap $-34000+65536=31536$.

**36.** $2^{16}\cdot2\cdot2^{16}=2^{33}$.

**37.** $2^{33}2^7=2^{40}$.

**38.** Tidak; checksum ditentukan secara unik.

**39.** $256^{10}=2^{80}$.

**40.** Tidak. Itu batas atas dari desain prefix penuh, bukan batas bawah atau bukti minimalitas.

**41.** Nol.

**42.** 1/255 untuk checksum saja; pemeriksaan field mungkin menolak sebagian frame yang lolos.

**43.** 1/256 karena tepat satu nilai final byte memenuhi kongruensi.

**44.** $1-(255/256)^2=511/65536$.

**45.** Tidak. Uji hingga hanya memberikan bukti empiris terbatas pada kondisi dan data yang dipakai. Bukti seluruh domain membutuhkan pembuktian kesesuaian implementasi terhadap spesifikasi atau enumerasi lengkap dengan batas domain yang jelas.

## Evaluasi mandiri

**E1.** Rancang frame R1 untuk ID 513, status 0, q=256, label ASCII "Z". Tulis semua byte dan checksum.

**E2.** Dekode prefix A7 01 01 00 FF FF 80 01, lalu hitung checksum dan nilai v.

**E3.** Berikan alasan formal mengapa decoding word signed 16-bit membalik encoding untuk semua q dalam domain.

**E4.** Konversi x=0.3 ke skala R1, cari q, nilai tersimpan dan galat absolut.

**E5.** Jika label hanya terdiri dari tepat empat byte ASCII, hitung jumlah record sah. Bandingkan terhadap jumlah pola byte mentah dari panjang frame yang sesuai.

**E6.** Bangun dua frame sah dengan status, label, q dan checksum sama tetapi ID berbeda. Jelaskan alasan checksum tidak mendeteksi perubahan.

**E7.** Kandidat memiliki label ED A0 80 yang menandai surrogate dalam bentuk tiga byte. Field lain sah dan checksum benar. Apakah decoder menerima? Mengapa?

**E8.** Buktikan peluang lolos checksum di model dua delta uniform independen nonnol. Sebutkan keterbatasan kesimpulan tersebut.

**E9.** Untuk 50 kandidat, tiap kandidat lolos checksum dengan peluang 1/256, tetapi independensi tidak diketahui. Beri batas atas peluang setidaknya satu lolos. Bandingkan dengan formula bila semuanya independen.

**E10.** Seseorang mengklaim "format berhasil roundtrip pada tiga contoh, artinya semua frame aman dan cepat". Pisahkan bagian yang membutuhkan teorema, bagian yang membutuhkan pengujian perangkat, dan bagian yang salah karena keterbatasan checksum.

## Pembahasan evaluasi

**E1.** ID 513=0x0201, q=256=0x0100. ASCII Z=0x5A dan L=1.

```text
A7 01 00 01 02 01 01 00 5A
```

Jumlah 167+1+1+2+1+1+90=263; sisa 7 modulo 256. Checksum 249=0xF9. Frame lengkap:

```text
A7 01 00 01 02 01 01 00 5A F9
```

**E2.** Status 1, L=0, ID=65535, word q=0x8001=32769; q=−32767. Nilai v=−127.99609375. Jumlah prefix $167+1+1+255+255+128+1=808$. Sisa 40, checksum 216=0xD8.

**E3.** Jika q≥0, word w=q berada di 0..32767 sehingga decoder memilih w. Jika q negatif, w=q+65536 berada di 32768..65535 sehingga decoder memilih w−65536=q. Dua rentang tidak tumpang tindih dan mencakup seluruh word.

**E4.** $256x=76.8$, pembulatan q=77. Nilai $77/256=0.30078125$, galat absolut 0.00078125, lebih kecil dari 1/512.

**E5.** Record sah $2^{33}\cdot128^4=2^{61}$. Panjang frame 13 byte, pola mentah $2^{104}$. Rasio untuk subset ASCII tepat empat byte adalah $2^{-43}$ dari seluruh pola panjang 13; ini bukan fraksi seluruh frame sah UTF-8.

**E6.** Gunakan record kosong, status 0, q=0, ID 1 atau 256. Prefix masing-masing A7 01 00 00 00 01 00 00 dan A7 01 00 00 01 00 00 00. Jumlah keduanya 169, checksum 87=0x57. Keduanya frame sah dengan ID berbeda. Perubahan menukar dua byte dan mempertahankan checksum.

**E7.** Tolak. UTF-8 well-formed tidak boleh mengodekan surrogate U+D800..U+DFFF. Checksum adalah pengujian terpisah; checksum benar tidak memperbaiki teks yang tidak sah.

**E8.** Ada 255 kemungkinan delta pertama. Untuk setiap delta pertama, tepat satu delta kedua nonnol yang meniadakannya modulo 256. Dari $255^2$ pasangan seragam independen, 255 lolos; peluang 1/255. Ini hanya model perubahan dua byte nontrivial dengan delta seragam independen dan pemeriksaan checksum saja; tidak menyatakan laju kerusakan nyata.

**E9.** Union bound memberi paling banyak 50/256=25/128. Bila independen, peluang eksak setidaknya satu lolos $1-(255/256)^{50}$. Formula eksak independen tidak dibenarkan dari marginal saja.

**E10.** Tiga contoh bukan bukti roundtrip untuk semua record; teorema invers harus menggunakan definisi domain dan byte. Kecepatan memerlukan implementasi aktual, perangkat, beban dan metode pengukuran. Keamanan universal justru salah karena perubahan dua byte dapat lolos checksum dan checksum bisa dihitung ulang.

## Sumber dan catatan pengujian

- Lehman, Leighton, Meyer, *Mathematics for Computer Science*, revisi Mei 2015 (K6), Bab 14 §§14.1–14.5/14.8–14.9 hlm. 551–564, 572–587 (pencacahan dan pigeonhole), Bab 16–19 hlm. 667–817 (model peluang, independensi, estimator), dengan materi yang sudah diaudit dalam bab RDI sebelumnya. [PDF resmi MIT OCW](https://ocw.mit.edu/courses/6-042j-mathematics-for-computer-science-spring-2015/mit6_042js15_textbook.pdf).
- [RISC-V Unprivileged ISA](https://docs.riscv.org/reference/isa/v20240411/unpriv/rv32.html), §1.1 (K19); [RFC 4648](https://www.rfc-editor.org/rfc/rfc4648.html), §§4,6,8 (K20); dasar bit dan konversi dibahas pada Bab 1–2. Frame R1 bukan encoding standar dari dokumen tersebut.
- [WG14 N1275 draft TR](https://www.open-std.org/jtc1/sc22/wg14/www/docs/n1275.pdf), §4 (K23); [ARM CMSIS-DSP Fixed Point](https://arm-software.github.io/CMSIS-DSP/latest/group__FIXED.html) (K24), sebagai dasar model skala, pembulatan dan pembatasan. Bukan klaim bahwa format R1 mengikuti ABI tertentu.
- [RFC 3629](https://www.rfc-editor.org/rfc/rfc3629.html), §§3–4 dan 10; [Unicode 16.0.0 Core Specification, Chapter 3](https://www.unicode.org/versions/Unicode16.0.0/core-spec/chapter-3/), §§3.8–3.11. Syarat format UTF-8, scalar dan normalisasi dibaca dari sumber resmi; R1 sendiri memilih untuk tidak menormalisasi atau mengganti urutan rusak.
- Frame R1, contoh byte, model perubahan modular, pembuktian, latihan dan pembahasan adalah rancangan orisinal untuk sintesis. Tidak ada klaim benchmark runtime, kepatuhan kontrak implementasi tertentu, atau pengujian perangkat nyata. Perhitungan spesifikasi dapat diperiksa ulang dengan aritmetika yang ditulis. Pemeriksaan silang kalkulasi terpisah mencakup 65.536 word signed (nol ketidaksesuaian invers), 12.495 substitusi satu byte pada lima frame contoh (nol checksum lolos), dan seluruh 65.025 pasangan delta nonnol (255 lolos, tepat 1/255). Pemeriksaan ini bukan pengujian decoder UTF-8 lengkap atau implementasi produksi.
