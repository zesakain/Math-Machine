# Bab 4.1 B — Kesetaraan teks, batas grapheme dan representasi data

Dua pesan dapat terlihat sama padahal byte penyusunnya tidak sama. Sebaliknya, dua pesan dengan jumlah byte yang sama dapat berisi jumlah karakter yang berbeda. Bab ini menjelaskan tiga masalah: menyamakan representasi dengan aturan yang jelas, menghitung satuan teks yang sesuai dengan kebutuhan pembaca, dan mengirim data biner melalui saluran bertulisan.

Kita memakai Unicode 17.0 dan RFC 4648 sebagai definisi. Semua contoh titik kode ditulis dengan awalan U+; semua daftar byte ditulis heksadesimal. Huruf pada keluaran Base-N bersifat literal, bukan angka heksadesimal kecuali skema Base16.

## RDI04.06 — Normalisasi kanonis dan kompatibilitas

*Normalisasi* berasal dari kata norma, yaitu aturan atau bentuk acuan. Dalam Unicode, normalisasi tidak berarti memperbaiki ejaan. Ia mengubah urutan skalar menjadi suatu bentuk standar untuk hubungan kesetaraan tertentu.

Pertimbangkan dua cara merepresentasikan huruf é:

- U+00E9, satu skalar yang sudah memuat aksen.
- U+0065 U+0301, huruf e diikuti aksen akut penggabung.

Urutan pertama, apabila ditulis sebagai UTF-8, menjadi C3 A9. Urutan kedua menjadi 65 CC 81. Keduanya berbeda secara numerik tetapi setara secara kanonis menurut Unicode.

*Kanonis* berarti mengikuti aturan resmi sebagai acuan. Kesetaraan kanonis menyamakan representasi alternatif dari karakter abstrak yang sama. Kesetaraan kompatibilitas lebih luas: beberapa variasi seperti bentuk ligatur, lebar aksara, atau format angka dapat disamakan walaupun perbedaannya mungkin bermakna pada konteks tertentu.

| Bentuk | Langkah |
| --- | --- |
| NFD | Dekomposisi kanonis dan pengurutan kanonis |
| NFC | NFD, lalu komposisi kanonis |
| NFKD | Dekomposisi kanonis dan kompatibilitas, lalu pengurutan kanonis |
| NFKC | NFKD, lalu komposisi kanonis |

N berarti normalization; F berarti form; D adalah decomposition; C adalah composition. K membedakan compatibility dari composition yang sudah memakai C.

Mari kita urai prosesnya. Dekomposisi adalah pemecahan; komposisi adalah penyusunan kembali. Tidak semua huruf beraksen memiliki satu titik kode gabungan. Standar menyediakan pemetaan dekomposisi, termasuk aturan algoritmis untuk suku kata Hangul. Pemecahan dapat berulang sampai tidak ada lagi pemetaan yang relevan.

Setelah pemecahan, tanda aksen yang mempunyai nilai *Canonical Combining Class* (CCC) bukan nol diurutkan. Urutan bersifat stabil, artinya dua aksen dengan nilai kelas sama tidak dipertukarkan tanpa alasan.

Misalnya urutan U+0071 U+0301 U+0323 adalah q, tanda akut, dan titik bawah. CCC dari tanda akut adalah 230; dari titik bawah adalah 220. Dalam urutan kanonis:

```math
220<230
```

Maka urutan yang berdekatan ini menjadi U+0071 U+0323 U+0301. Kita tidak memindahkan tanda ke seberang starter (nilai CCC nol). Nilai CCC bukan ukuran tinggi visual aksen dan bukan urutan numerik titik kode.

Pada NFC dan NFKC, beberapa pasangan yang sah disatukan kembali. Komposisi memperhatikan aturan blocking (penghalang komposisi) dan daftar pengecualian. Dua tanda yang telah terurut tidak otomatis mempunyai karakter gabungan. NFKC juga tidak melakukan komposisi menjadi ligatur kompatibilitas.

| Input | NFC / NFD | NFKC / NFKD |
| --- | --- | --- |
| U+FB01 (ligatur fi) | U+FB01 untuk keduanya | U+0066 U+0069 untuk keduanya |
| U+2460 (angka satu dalam lingkaran) | U+2460 untuk keduanya | U+0031 untuk keduanya |
| U+00E9 | 00E9 / 0065 0301 | 00E9 / 0065 0301 |
| U+00A0 (spasi tanpa putus) | U+00A0 untuk keduanya | U+0020 untuk keduanya |
| U+AC00 (suku kata Hangul) | AC00 / 1100 1161 | AC00 / 1100 1161 |

Karena bentuk normal ditentukan oleh aturan, melakukan normalisasi yang sama dua kali tidak mengubah hasil kedua. Untuk fungsi normalisasi N:

```math
N(N(s))=N(s)
```

Sifat ini disebut idempotensi. Ia tidak membuktikan bahwa normalisasi dapat dibalik. Bahkan untuk NFC, dua urutan é berbeda tadi akan menjadi satu hasil. Jika kita membutuhkan byte awal untuk audit atau tanda tangan, simpan byte awal secara terpisah.

**Kontra contoh penting.** NFC bukan penghapus aksen: é tetap memiliki aksen. NFKC bukan konversi semua teks ke ASCII: banyak karakter di luar ASCII tetap. NFKC tidak menjamin dua nama yang tampak mirip akan sama. Huruf Latin A dan huruf Kiril А merupakan karakter berlainan; kemiripan tampilan saja bukan kesetaraan yang didefinisikan normalisasi.

**Penggabungan.** Misalkan string pertama adalah U+0065 dan string kedua adalah U+0301. Masing-masing sudah NFC. Jika digabung, urutannya dapat digabung lagi menjadi U+00E9. Maka penggabungan dua teks NFC belum tentu NFC; jika kontrak mensyaratkan NFC, periksa atau normalkan hasil gabungan.

**Landasan pengetahuan.** Kita dapat memutuskan kesetaraan kanonis dengan menormalisasi kedua urutan pada bentuk kanonis yang sama, lalu membandingkannya. Tetapi pilihan kesetaraan adalah keputusan desain aplikasi. Jangan membuang perbedaan yang belum diketahui dampaknya.

## RDI04.07 — Grapheme cluster dan batas panjang teks

*Grapheme* berasal dari akar kata Yunani yang berhubungan dengan tulisan. *Cluster* adalah kelompok. Dalam segmentasi Unicode, extended grapheme cluster adalah unit yang memperkirakan satu karakter sebagaimana dipersepsi pembaca. Ia bukan glif font, bukan kata, dan bukan selalu satu skalar.

Sebuah editor yang menghapus satu byte setiap kali tombol Backspace ditekan dapat memotong UTF-8. Editor yang menghapus satu skalar setiap kali juga masih dapat memisahkan aksen dari huruf atau bagian dari emoji gabungan.

Mari hitung teks secara berlapis.

| Urutan skalar | UTF-8 (byte) | UTF-16 (unit) | Skalar | Extended grapheme cluster default |
| --- | --- | --- | --- | --- |
| U+0042 | 1 | 1 | 1 | 1 |
| U+0065 U+0301 | 3 | 2 | 2 | 1 |
| U+00E9 | 2 | 1 | 1 | 1 |
| U+1F469 U+200D U+1F4BB | 11 | 5 | 3 | 1 |
| U+1F1EE U+1F1E9 | 8 | 4 | 2 | 1 |
| U+000D U+000A | 2 | 2 | 2 | 1 |

Contoh baris keempat melibatkan perempuan, zero width joiner (ZWJ, penggabung tanpa lebar), dan laptop. Ukuran UTF-8 diperoleh dari 4 + 3 + 4 byte. Ukuran UTF-16 diperoleh dari 2 + 1 + 2 unit. UAX #29 mendefinisikan satu cluster untuk urutan ini dengan aturan emoji ZWJ, tetapi tidak menjanjikan bagaimana semua font menggambarnya.

Cara mencari batas default menggunakan properti setiap skalar dan prioritas aturan. Berikut penjelasan kelompok aturan pada Unicode 17.0 UAX #29 §3.1.1:

- GB1 dan GB2: batas di awal dan akhir teks nonkosong.
- GB3: CR diikuti LF tidak terpisah. GB4–5: selain pasangan itu, kontrol memiliki batas sebelum dan sesudah.
- GB6–8: kombinasi kelas Hangul L, V, T, LV dan LVT tertentu tetap dalam cluster.
- GB9: tidak membelah sebelum Extend atau ZWJ. GB9a–b: pada extended cluster, tidak membelah sebelum SpacingMark atau setelah Prepend, selama aturan prioritas lebih awal tidak menetapkan batas.
- GB9c: beberapa pola konsonan dan linker dalam tulisan Indic tetap satu kelompok jika properti dan konteks memenuhi aturan.
- GB11: pola pictographic yang diikuti nol atau lebih Extend, ZWJ dan pictographic berikutnya tidak dibelah tepat setelah ZWJ.
- GB12–13: regional indicator (RI) dipasangkan dari awal rangkaian; batas dicegah apabila jumlah RI berurutan tepat sebelumnya ganjil.
- GB999: jika semua aturan sebelumnya tidak berlaku, buat batas.

Untuk tiga RI berurutan, aturan pasangan memberi satu cluster dari dua RI pertama dan satu cluster dari RI terakhir. Untuk empat, terbentuk dua pasangan. Ini adalah keputusan berdasarkan konteks, bukan pemeriksaan dua skalar secara independen.

**Contoh batas panjang.** U+0065 U+0301 U+0042 U+1F680 menghasilkan tiga cluster: e dengan aksen, B, dan roket. UTF-8 memerlukan 3 + 1 + 4 = 8 byte. Jika buffer hanya dapat memuat 7 byte, memotong pada byte ketujuh menghancurkan skalar terakhir. Jika batas pengguna adalah dua cluster, simpan bagian e beraksen serta B, sebanyak empat byte.

Tidak ada satu definisi panjang universal. Jika memesan memori, hitung byte. Jika memilih skalar, hitung nilai skalar. Jika mendesain batas masukan yang dimaksudkan mendekati karakter pengguna, gunakan segmentasi cluster dan dokumentasikan versi/aturan. Ukuran visual dalam piksel memerlukan mesin penata teks dan font.

**Epistemologi.** Segmen default bukan definisi mutlak semua bahasa; UAX #29 memberi cara menyesuaikan aturan dengan kebutuhan bahasa atau aplikasi. Untuk mengklaim segmentasi benar, perlu menyatakan versi Unicode, varian extended atau legacy, dan penyesuaian yang digunakan. Bab ini hanya memeriksa contoh berdasarkan aturan default extended.

## RDI04.08 — Base16, Base32 dan Base64 encoding data

Sering kali kita perlu mengirim data biner tanpa bergantung pada apakah byte itu adalah teks UTF-8. Misalnya byte FF tidak dapat berdiri sendiri dalam UTF-8, tetapi kita bisa menulis dua karakter ASCII F F untuk merepresentasikan data tersebut.

Base-N berarti skema representasi dengan N pilihan simbol data. Di sini simbol dihasilkan dari bit masukan, bukan dari tafsir angka bulat tunggal. Nol di awal suatu stream tetap dihitung.

Base16 menggunakan 4 bit per simbol. Kita pecah byte D3:

```math
\mathrm{D3}_{16}=13\cdot16+3=211
```

Simbol pertama D mewakili 13, simbol kedua 3 mewakili 3. Base16 memerlukan tepat dua karakter per byte, termasuk nol awal. Base16 menurut RFC 4648 tidak membedakan kapital dan nonkapital dalam penafsiran hex; bentuk acuan yang digunakan tabel RFC adalah kapital.

Base32 memakai 5 bit per simbol. Alfabet standar berisi A sampai Z (indeks 0–25) dan 2 sampai 7 (indeks 26–31). Untuk satu byte A6, bitnya 10100110. Kelompok lima bit pertama 10100 (20, U); kelompok sisa 110 ditambah dua nol menjadi 11000 (24, Y). Karena Base32 mengisi keluaran menjadi blok delapan karakter, enam tanda sama dengan ditambahkan: UY======.

Base64 memakai enam bit per simbol. Alfabetnya A sampai Z pada indeks 0–25, a sampai z pada 26–51, digit 0 sampai 9 pada 52–61, ditambah + dan / pada indeks 62–63.

Contoh data byte 12 34 56. Ubah ke bilangan 24-bit:

```math
00010010\quad00110100\quad01010110
```

Pisahkan kembali per enam bit:

```math
000100\quad100011\quad010001\quad010110
```

Nilai setiap kelompok adalah 4, 35, 17, 22; keluaran EjRW. Dekode dengan mengganti simbol menjadi indeks, menggabungkan bit, dan memisah kembali per delapan bit.

Bagaimana menentukan ukuran?

Jika jumlah input n byte, Base16 menghasilkan:

```math
L_{16}=2n
```

Karena satu blok Base64 memuat tiga byte dan menghasilkan empat simbol termasuk padding, panjang keluaran Base64 berpadded:

```math
L_{64}=4\left\lceil\frac{n}{3}\right\rceil
```

Base32 memuat lima byte per delapan simbol:

```math
L_{32}=8\left\lceil\frac{n}{5}\right\rceil
```

Contoh n = 17, panjang masing-masing 34, 24 dan 32 karakter. Base64 tidak mengompresi: untuk data panjang, pembesaran mendekati 4/3. Jika data perlu dikompresi, gunakan skema yang terpisah sebelum representasi Base-N sesuai kebutuhan.

Base32hex adalah varian berbeda yang memakai indeks 0–9 sebagai digit 0–9 dan indeks 10–31 sebagai A–V. Contoh 00 dalam basis standar Base32 menghasilkan AA======; varian Base32hex menghasilkan 00======. Jangan menebak varian dari panjang.

## RDI04.09 — Padding, validasi, canonical dan base64url

*Padding* berarti isian untuk memenuhi bentuk suatu blok. Bedakan bit tambahan bernilai nol pada kelompok terakhir dan simbol padding = dalam teks. Tanda = bukan simbol bernilai numerik 64 dalam Base64.

Untuk dua byte 12 34, bit awal adalah 16 bit. Pisah menjadi 6, 6, dan 4 bit, lalu tambahkan dua nol pada kelompok terakhir. Hasilnya indeks 4, 35, 16, atau EjQ=. Blok keempat adalah tanda padding.

| Sisa byte setelah blok Base64 penuh | Simbol data di blok akhir | Padding |
| --- | --- | --- |
| 0 | Tidak ada blok parsial | 0 |
| 1 | 2 | 2 |
| 2 | 3 | 1 |

| Sisa byte setelah blok Base32 penuh | Simbol data di blok akhir | Padding |
| --- | --- | --- |
| 0 | Tidak ada blok parsial | 0 |
| 1 | 2 | 6 |
| 2 | 4 | 4 |
| 3 | 5 | 3 |
| 4 | 7 | 1 |

Panjang dasar keluaran tanpa padding untuk k bit per simbol adalah pembulatan ke atas jumlah bit data dibagi k:

```math
m=\left\lceil\frac{8n}{k}\right\rceil
```

Untuk Base64 dengan satu byte FF, hasilnya /w==. Huruf w memiliki indeks 48 (110000). Empat bit bawah tidak membawa data, sehingga harus nol pada pengode yang sesuai RFC. Teks /x== membawa bit padding tidak nol. Dekoder longgar yang membuangnya dapat memperoleh byte FF yang sama; hasil itu bukan pengodean kanonis.

*Canonical encoding* berarti representasi acuan unik untuk data tertentu pada profil yang ditetapkan. Jika beberapa teks berbeda diterima sebagai byte identik, sistem yang membandingkan teks mentah dapat memberi hasil berbeda dari sistem yang membandingkan byte.

RFC 4648 pada umumnya mewajibkan pad, melarang penambahan baris, dan mengharuskan dekoder menolak karakter di luar alfabet, kecuali spesifikasi yang menggunakan RFC menentukan lain. Dekoder dapat menolak bit pad bukan nol; profil yang memerlukan bentuk kanonis dapat mewajibkan penolakan tersebut.

Algoritma audit dekoder ketat:

1. Pilih alfabet dan aturan pad secara eksplisit.
2. Tolak simbol di luar alfabet yang diizinkan.
3. Dalam profil padded, periksa panjang blok penuh dan posisi tanda sama dengan.
4. Periksa bahwa kelompok terakhir berisi jumlah bit data yang mungkin berasal dari byte utuh.
5. Bila profil menuntut kanonis, pastikan bit sisa semua nol.
6. Setelah berhasil, kembalikan hanya byte data. Jangan menganggapnya otomatis teks.

Base64url mengganti + dengan - dan / dengan _. Semua indeks lainnya sama. Data FB FF dalam Base64 biasa menjadi +/8=; dalam Base64url menjadi -_8=. Apabila protokol khusus mengizinkan tanpa padding, bentuknya -_8. Base64url tidak secara universal berarti tanpa padding.

**Kontra contoh.** Teks A (satu simbol data Base64) tidak dapat menjadi satu atau lebih byte utuh; 6 bit tidak cukup bahkan untuk satu byte. Teks AA== adalah pengodean byte nol, bukan string kosong. Tanda pad di tengah seperti A=A= bukan keluaran kanonis dari data byte.

Tidak ada kerahasiaan hanya dengan Base64. Penerima yang tahu algoritma dapat membaliknya. Pengodean bukan enkripsi dan bukan autentikasi.

## RDI04.10 — Roundtrip, kegagalan decoding dan desain kontrak teks

Kata *roundtrip* mengacu pada perjalanan pergi-pulang. Jika suatu encoding E memetakan data sah ke suatu representasi dan D merupakan dekoder balik, kita mengharapkan:

```math
D(E(x))=x
```

Dalam UTF yang sah, x adalah urutan skalar; dalam Base-N, x adalah daftar byte. Perhatikan bahwa kedua domain berbeda. Jika kita memulai dengan x berupa teks, lakukan UTF-8 terlebih dahulu sebelum Base64.

Misalkan x = U+0041 U+00E9. Langkah pergi:

1. UTF-8 memberi byte 41 C3 A9.
2. Base64 memberi QcOp.

Langkah pulang:

1. Dekode QcOp menjadi 41 C3 A9.
2. Dekode UTF-8 ketat menjadi U+0041 U+00E9.

Untuk Unicode, hasil mungkin tidak identik dengan bentuk teks awal apabila di tengah perjalanan dilakukan normalisasi. Jika x awalnya U+0041 U+0065 U+0301, menerapkan NFC di antara langkah-langkah akan mengubah urutan skalar.

Membedakan persamaan byte dan persamaan kanonis adalah bagian dari rancangan kontrak.

Input byte dapat gagal didekode walaupun Base64 sah. Pengodean Base64 /w== mengembalikan FF; tidak boleh diterima sebagai teks UTF-8 sah. Sebaliknya, UTF-8 C3 A9 sah tetapi tidak berarti byte C3 dan A9 secara terpisah adalah karakter Latin.

Saat dekoder menjumpai data tidak sah, pilihan kebijakan umum adalah gagal secara eksplisit atau memulihkan dengan karakter pengganti U+FFFD (replacement character). Pemulihan tidak boleh mengartikan urutan tidak sah sebagai skalar yang seolah-olah ditujunya. Implementasi harus mempertahankan tetangga yang sah sesuai aturan pengodean. U+FFFD juga dapat merupakan isi sah semula, sehingga teks hasil pemulihan tidak cukup untuk mengetahui byte awal.

Contoh: byte C2 41 memulai urutan dua byte tetapi diikuti pembuka ASCII, bukan byte lanjutan. Kebijakan gagal melaporkan data rusak. Kebijakan penggantian sesuai batas minimal dapat mengganti byte C2, kemudian membaca 41 sebagai A. Jangan menghapus A karena juga merupakan byte sah setelah kesalahan.

Perhatikan juga streaming. Jika pembacaan jaringan pertama hanya memberi C3, pembacaan kedua memberi A9, data akhir sah. Jangan menandai urutan terpotong sebelum benar-benar diketahui stream berakhir. Dekoder streaming harus menyimpan state parsial, lalu menuntaskan atau melaporkan kesalahan.

**Contoh kontrak aplikasi.** Untuk sebuah pesan nama yang dikirim sebagai Base64url:

- Data dasar: _teks_ UTF-8, tanpa BOM; kebijakan eksplisit ini menolak BOM awal.
- Pengiriman: Base64url tanpa pad, alfabet hanya standar, bit pad sisa harus nol.
- Dekode Base64url terlebih dahulu; kemudian validasi UTF-8 tanpa penggantian.
- Normalisasi NFC untuk kunci pencarian, setelah itu tentukan batas panjang kunci. Simpan bentuk asli jika harus menampilkan atau mengaudit.
- Untuk batas penyimpanan, hitung byte; untuk batas antarmuka, hitung extended grapheme clusters Unicode 17.0. Jika persyaratan bisnis perlu keduanya, periksa keduanya.
- Jika salah satu tahap gagal, jangan menjadikan pesan sebagai objek valid dan jangan menerima sebagian sebagai satu pesan seolah utuh.

Kontrak ini merupakan contoh pilihan, bukan persyaratan universal. Bila data berupa gambar atau arsip, langkah validasi UTF-8 tidak relevan. Bila yang dibandingkan adalah tanda tangan atas byte asli, jangan normalkan dahulu kecuali algoritma tanda tangan dan kontrak mengatur transformasi tersebut.

**Landasan pengetahuan.** Klaim lossless hanya berarti terhadap domain dan fungsi yang ditentukan. Sebuah transformasi yang menyatukan dua input berbeda tidak mempunyai invers tunggal untuk seluruh domain tersebut. Tes roundtrip perlu mencakup nilai normal, data kosong, batas ukuran, input tidak sah, dan pengodean alternatif yang tidak kanonis.

## Latihan bertahap (50 soal)

Soal 1–10 membahas normalisasi, 11–20 segmentasi, 21–30 Base-N, 31–40 validasi, dan 41–50 kontrak. Kerjakan tanpa melihat kunci terlebih dahulu.

1. NFC atas U+0065 U+0301 menghasilkan apa?
2. NFD atas U+00E9 menghasilkan apa?
3. NFC atas U+2460 menjadi apa?
4. NFKC atas U+2460 menjadi apa?
5. NFKD atas U+FB01 menjadi apa?
6. Apakah NFC menghilangkan aksen pada é?
7. Urutkan U+0071 U+0301 U+0323 secara kanonis.
8. Apa hasil NFD U+AC00?
9. Apakah dua string yang masing-masing NFC selalu menghasilkan string NFC jika digabung?
10. Buktikan normalisasi tidak punya invers tunggal.
11. Hitung skalar dan cluster untuk U+0065 U+0301.
12. Hitung ukuran UTF-8 U+0065 U+0301 U+0043.
13. Hitung unit UTF-16 U+1F469 U+200D U+1F4BB.
14. Hitung skalar dan cluster U+1F1EE U+1F1E9.
15. Hitung cluster untuk lima regional indicators berurutan.
16. Hitung cluster CR LF CR LF.
17. Hitung cluster U+0065 U+0301 U+0043 U+0044.
18. Mengapa buffer 2 byte tidak dapat menyimpan U+0065 U+0301 utuh dalam UTF-8?
19. U+1100 U+1161 bersifat terpisah atau satu cluster default?
20. Apakah jumlah cluster menyatakan lebar layar dalam piksel?
21. Kodekan byte 00 E9 sebagai Base16.
22. Kodekan byte 9A FF sebagai Base16.
23. Kodekan byte 33 sebagai Base32.
24. Kodekan byte 12 34 sebagai Base32.
25. Kodekan byte DE AD BE EF 01 sebagai Base32.
26. Kodekan byte 87 sebagai Base64.
27. Kodekan byte 12 34 sebagai Base64.
28. Kodekan byte 12 34 56 sebagai Base64.
29. Berapa panjang Base16/Base32/Base64 berpadded untuk 11 byte?
30. Dekode Base64 QkM=.
31. Berapa padding Base64 untuk n=10?
32. Berapa padding Base64 untuk n=11?
33. Berapa padding Base64 untuk n=12?
34. Berapa padding Base32 untuk n=12?
35. Berapa padding Base32 untuk n=13?
36. Validasi Base64 ketat: AA==.
37. Validasi Base64 kanonis: AB==.
38. Validasi Base64 padded A===
39. Konversi +/8= ke Base64url padded.
40. Apakah Base64url selalu tanpa pad?
41. Apa hasil decode UTF-8 ketat pada byte C3 A9?
42. Apa hasil decode Base64 /w== kemudian validasi UTF-8?
43. Mengapa C3 pada chunk pertama tidak langsung ditolak?
44. Decode C3 A9 menjadi skalar lalu NFD; apakah byte hasil encode ulang identik?
45. Apa kebijakan penggantian pada C2 42 yang mempertahankan byte B?
46. Apakah U+FFFD pasti menandakan data rusak?
47. Tulis dua syarat kontrak teks yang memakai Base64url.
48. Apakah NFC wajib untuk menandatangani byte asli?
49. Jika batas 5 byte dan teks terdiri dari satu ASCII lalu emoji 4 byte, apakah cukup?
50. Apa hasil Base64 dari data kosong, dan bedanya dari AA==?

## Evaluasi mandiri (10 soal)

Masing-masing 4 poin: penetapan aturan 1, langkah 2, hasil 1. Target lulus 32/40.

1. Bandingkan NFC dan NFKC dari urutan U+2460 U+00E9.
2. Jelaskan kapan canonical equivalence tidak cukup untuk menyamakan gaya tipografi.
3. Hitung jumlah byte UTF-8, unit UTF-16, skalar dan cluster dari U+0065 U+0301 U+1F680 U+0041.
4. Tiga RI dan CRLF berada berurutan; hitung cluster menurut aturan default.
5. Kodekan 00 01 02 sebagai Base64.
6. Kodekan byte F0 sebagai Base32 dan Base16.
7. Buktikan mengapa Base64 tanpa padding untuk 2 byte memiliki tepat tiga simbol data.
8. Tolak atau terima sebagai Base64 kanonis: /w==, /x==, //8=.
9. Bangun pipeline pulang-pergi Base64 dan UTF-8 untuk U+0042 dengan aksen akut U+0301.
10. Kontrak menerima teks UTF-8 valid tanpa BOM, Base64 berpadded kanonis, batas 2 byte. Tentukan hasil untuk /w== dan w6k=.

## Solusi latihan

1. U+00E9, komposisi kanonis.
2. U+0065 U+0301.
3. U+2460; bukan dekomposisi kanonis.
4. U+0031, karena dekomposisi kompatibilitas.
5. U+0066 U+0069 (fi).
6. Tidak, komposisi kanonis mempertahankan aksen.
7. U+0071 U+0323 U+0301, CCC 220 lebih dahulu dari 230.
8. U+1100 U+1161, dekomposisi algoritmis Hangul.
9. Tidak; e dan aksen akut terpisah dapat berkomposisi setelah penggabungan.
10. NFC menyamakan U+00E9 dan U+0065 U+0301. Kedua input berbeda menghasilkan keluaran sama.
11. Dua skalar, satu cluster default.
12. 1+2+1=4 byte.
13. 2+1+2=5 unit.
14. Dua skalar, satu cluster regional indicator.
15. Tiga cluster: dua pasangan dan satu sisa.
16. Dua cluster, satu per pasangan CRLF.
17. Tiga cluster: e beraksen, C, D.
18. Gabungan memerlukan 3 byte.
19. Satu; kombinasi kelas Hangul L diikuti V.
20. Tidak; lebar memerlukan font dan penata teks.
21. 00E9; kelompok bit berukuran 4, dengan nol di akhir jika diperlukan.
22. 9AFF; kelompok bit berukuran 4, dengan nol di akhir jika diperlukan.
23. GM======; kelompok bit berukuran 5, dengan nol di akhir jika diperlukan.
24. CI2A====; kelompok bit berukuran 5, dengan nol di akhir jika diperlukan.
25. 32W353YB; kelompok bit berukuran 5, dengan nol di akhir jika diperlukan.
26. hw==; kelompok bit berukuran 6, dengan nol di akhir jika diperlukan.
27. EjQ=; kelompok bit berukuran 6, dengan nol di akhir jika diperlukan.
28. EjRW; kelompok bit berukuran 6, dengan nol di akhir jika diperlukan.
29. 22/24/16 karakter, karena 2×11, 8×ceil(11/5), 4×ceil(11/3).
30. 42 43; indeks Q=16, k=36, M=12, gabungkan payload 16 bit.
31. 2, karena sisa 1 byte.
32. 1, karena sisa 2 byte.
33. 0, karena blok utuh.
34. 4, sisa 2 byte.
35. 3, sisa 3 byte.
36. Sah dan kanonis; satu byte 00.
37. Tolak; B=1, empat bit sisa terakhir seharusnya nol.
38. Tolak; satu simbol data tidak bisa menghasilkan satu byte.
39. -_8=.
40. Tidak, aturan protokol menentukan pad.
41. U+00E9.
42. FF; gagal UTF-8.
43. Mungkin byte lanjutan datang pada chunk berikutnya; tunggu akhir stream atau karakter lanjutan.
44. Tidak; NFD menjadi 65 CC 81.
45. Ganti C2 dengan U+FFFD, lalu baca 42 sebagai B.
46. Tidak; dapat merupakan skalar asli yang sah.
47. Nyatakan apakah padding diizinkan dan bentuk UTF-8 harus divalidasi; nyatakan syarat normalisasi bila relevan.
48. Tidak; jika diubah, tanda tangan dapat berbeda. Ikuti kontrak.
49. Ya tepat 5 byte; tetap periksa unit sesuai kontrak.
50. Data kosong menghasilkan teks kosong; AA== satu byte nol.

## Solusi evaluasi

1. NFC mempertahankan 2460 00E9; NFKC memberikan 0031 00E9. Kompatibilitas menghapus bentuk lingkaran, tidak menghilangkan aksen.
2. Misal U+FB01 dan fi berbeda secara kanonis tetapi setara kompatibilitas; NFC tidak menyamakan keduanya.
3. UTF-8 3+4+1=8 byte; UTF-16 2+2+1=5 unit; empat skalar; tiga cluster.
4. RI menghasilkan dua cluster; CRLF satu, total tiga.
5. AAEC; indeks 0,0,4,2.
6. 6A====== dan F0. Bit 11110 (30='6') lalu 00000 (A).
7. ceil(16/6)=3. Dua bit terakhir pada simbol ketiga tidak membawa data dan harus nol pada encoder.
8. /w== sah FF; /x== tidak kanonis; //8= sah FF FF.
9. UTF-8 42 CC 81; Base64 QsyB; decode kembali 42 CC 81 dan U+0042 U+0301. Tidak perlu perubahan normalisasi.
10. /w== gagal karena FF bukan UTF-8; w6k= sah C3 A9 (U+00E9), tepat dua byte; tanpa BOM.

## Kredit dan batas sumber

- K25, [Unicode 17.0 Bab 3, §3.11](https://www.unicode.org/versions/Unicode17.0.0/core-spec/chapter-3/) dan [UAX #15 rev. 57](https://www.unicode.org/reports/tr15/tr15-57.html), §§1.1–1.4: kesetaraan, dekomposisi, komposisi, pengurutan, dan penggabungan.
- K25, [UAX #29 rev. 47](https://www.unicode.org/reports/tr29/tr29-47.html), §§1, 3 dan 3.1.1: batas default extended grapheme, aturan dan batas penggunaan.
- K20, [RFC 4648 (2006), §§3–8](https://www.rfc-editor.org/rfc/rfc4648.html): representasi Base-N, alfabet, padding, kanonis, Base64url dan Base32hex.
- K26, [RFC 3629 §§3–4, 6](https://www.rfc-editor.org/rfc/rfc3629.html): batas UTF-8; K25 Unicode 17.0 Bab 3 §§3.9–3.11 untuk syarat interpretasi urutan yang tidak sah.

Contoh, rancangan soal, kontrak dan perhitungan dibuat secara mandiri. Pemeriksaan contoh berdasarkan skalar, ukuran unit, algoritma bit dan aturan segmentasi; tidak mengklaim conformance penuh mesin Unicode/locale/font. Implementasi pustaka lengkap, pengujian resmi Unicode dan penyesuaian bahasa berada di luar bab ini.
