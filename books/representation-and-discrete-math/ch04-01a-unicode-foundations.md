# Bab 4.1 A — Dari karakter abstrak menuju unit kode Unicode

Pernahkah kamu membuka berkas dan melihat huruf yang salah, padahal data aslinya tidak hilang? Komputer tidak menyimpan gambar huruf di setiap byte. Ia menyimpan nilai yang harus ditafsirkan menurut kesepakatan.

Kita akan memisahkan tiga lapisan: identitas simbol, representasi numerik, dan urutan byte. Ketiganya memiliki aturan yang berbeda. Setelah materi ini, kamu mampu menjelaskan bagaimana satu simbol berubah menjadi byte, mengembalikan byte menjadi simbol, dan mengenali input yang tidak sah.

**Prasyarat:** bilangan biner, heksadesimal, pembagian bulat dan sisa. Semua angka pada contoh byte di bab ini ditulis heksadesimal kecuali disebut lain. Awalan U+ digunakan khusus untuk nomor titik kode Unicode, bukan untuk alamat memori.

## RDI04.01 — Karakter abstrak, glyph, code point dan scalar value

Bayangkan huruf A pada papan tulis, pada buku, dan pada layar. Bentuknya berbeda karena alat tulis atau jenis huruf (font), tetapi kita mengenali huruf yang sama.

**Karakter abstrak** adalah unsur teks yang diberi identitas tanpa menentukan bagaimana ia digambar. Kata *character* berakar pada istilah Yunani yang berkaitan dengan tanda yang diukir. Istilah *glyph* (glif) juga berasal dari gagasan ukiran; dalam tipografi, ia merujuk pada bentuk visual yang dipakai untuk menampilkan teks.

Satu karakter dapat memiliki banyak glif. Sebaliknya, penyaji teks dapat menampilkan beberapa karakter sebagai satu glif, misalnya ligatur fi. Tidak ada pemetaan satu-ke-satu yang wajib berlaku antara karakter dan glif.

Titik kode (*code point*) adalah nomor dalam ruang kode. Unicode menggunakan rentang U+0000 sampai U+10FFFF. Nomor ini bukan gambar, bukan byte, dan belum tentu telah diberi karakter.

Ruang tersebut memiliki:

```math
17\cdot 65536=1114112
```

titik kode. Bidang (*plane*) 0 dinamakan Basic Multilingual Plane atau BMP. Bidang 1–16 merupakan bidang tambahan. Ukuran setiap bidang adalah 65.536 titik kode.

Sebagian titik kode telah ditetapkan untuk karakter, sebagian dicadangkan, sebagian untuk penggunaan privat, dan sebagian merupakan noncharacter (tidak ditetapkan sebagai karakter abstrak untuk pertukaran umum). Keanggotaan dalam ruang angka tidak menjamin adanya huruf atau glif.

Nilai skalar Unicode (*Unicode scalar value*) adalah titik kode yang bukan surrogate. Surrogate ialah rentang U+D800 sampai U+DFFF, disediakan untuk mekanisme UTF-16. Kata *scalar* menunjuk pada satu nilai, bukan daftar atau pasangan.

Kita hitung jumlah nilai skalar. Rentang surrogate mengandung:

```math
\mathrm{E000}_{16}-\mathrm{D800}_{16}=2048
```

Maka jumlah skalar adalah:

```math
1114112-2048=1112064
```

Nilai U+0378 adalah contoh titik kode yang belum dialokasikan dalam Unicode 17.0, tetapi masih skalar. U+FDD0 merupakan noncharacter sekaligus skalar. U+D800 adalah titik kode, tetapi bukan skalar. U+110000 bahkan di luar ruang kode.

**Landasan pengetahuan.** Perbedaan ini merupakan definisi standar, bukan hasil tebak bentuk gambar. Jika sebuah data memenuhi format skalar, kita baru tahu bahwa datanya dapat dipetakan menurut bentuk pengodean Unicode. Kita belum tahu apakah karakter tersebut sesuai untuk nama pengguna, dapat ditampilkan oleh font tertentu, atau diterima oleh aplikasi.

Batasan ini penting karena sanitasi kebijakan aplikasi dan validasi bentuk pengodean merupakan dua tugas berbeda. Menolak input noncharacter berdasarkan kebijakan protokol dapat sah, tetapi jangan menyebutnya sebagai UTF yang secara struktural rusak.

## RDI04.02 — ASCII, kodifikasi dan kompatibilitas

ASCII singkatan dari *American Standard Code for Information Interchange*. Ia menentukan kode 7-bit untuk simbol dan karakter kontrol. Kodifikasi adalah penetapan tanda atau nomor berdasarkan aturan yang disepakati.

Tujuh bit menyediakan:

```math
2^7=128
```

kombinasi. Dalam octet (kelompok persis delapan bit), ASCII disimpan dengan bit paling tinggi bernilai nol.

| Nilai hex | Arti dalam ASCII |
| --- | --- |
| 00 | NUL, kontrol null |
| 09 | tab horizontal |
| 0A | line feed |
| 0D | carriage return |
| 20 | spasi |
| 30 | digit 0 |
| 41 | huruf A |
| 61 | huruf a |
| 7F | DEL, kontrol delete |

Karakter kontrol mengatur fungsi teks atau terminal menurut protokol; tidak semuanya berupa gambar huruf. Kita tidak menganggap NUL sebagai penanda akhir universal: pada beberapa antarmuka string C demikian, tetapi berkas data berbasis panjang dapat menyimpannya sebagai data.

Perhatikan bilangan ASCII untuk huruf kapital A sampai Z berurutan. Untuk menghitung huruf C tanpa tabel lengkap, mulai dari A dan tambah dua:

```math
\mathrm{41}_{16}+2=\mathrm{43}_{16}
```

Untuk karakter digit 7, mulai dari kode digit nol:

```math
\mathrm{30}_{16}+7=\mathrm{37}_{16}
```

Angka desimal 7 berbeda dari kode karakter 7 yang bernilai 55 desimal.

ASCII dan Unicode kompatibel pada 128 titik kode pertama. Dalam UTF-8, setiap nilai ini memakai satu byte dengan nilai sama. Akibatnya, byte 41 42 43 dapat dibaca sebagai ABC baik menurut ASCII maupun UTF-8.

Arah kebalikannya tidak berlaku. Teks UTF-8 dapat berisi byte bernilai lebih dari 7F; ASCII tidak mengenal kode tujuh bit sebesar itu. Istilah informal ASCII diperluas tidak menentukan satu tabel tunggal; beberapa pengodean lama menggunakan bagian atas octet secara berbeda.

**Landasan pengetahuan.** Kompatibilitas adalah hubungan yang dapat diperiksa pada tabel dan aturan pemetaan, bukan persamaan semua teks dari kedua sistem. Jika seluruh byte kurang dari 80 hex, urutan tersebut memang dapat ditafsirkan sebagai ASCII dan UTF-8. Jika tidak, informasi label pengodean menjadi penting.

## RDI04.03 — UTF-8 validasi, encode dan decode

UTF berarti Unicode Transformation Format. *Encode* (mengodekan) adalah mengubah data ke suatu representasi. *Decode* adalah mengembalikan data dari representasi itu.

UTF-8 memakai unit kode 8-bit. Satu skalar memerlukan satu sampai empat unit kode. Pada format ini, setiap unit kode sama besar dengan satu byte.

Kita gunakan tabel berikut sebagai model matematis. Huruf x adalah bit yang diisi dari nilai skalar.

| Rentang skalar hex | Pola bit per byte |
| --- | --- |
| 0000–007F | 0xxxxxxx |
| 0080–07FF | 110xxxxx 10xxxxxx |
| 0800–FFFF, kecuali surrogate | 1110xxxx 10xxxxxx 10xxxxxx |
| 10000–10FFFF | 11110xxx 10xxxxxx 10xxxxxx 10xxxxxx |

Untuk mengodekan U+00F1, yang nilainya 241 desimal, kita memerlukan dua byte.

1. Bagi nilai dengan 64. Hasil bagi bulat adalah 3, sisa 49.
2. Byte awal memiliki awalan 110; secara numerik nilai dasar awalan itu C0 hex atau 192 desimal.
3. Byte lanjutan memiliki awalan 10; nilai dasarnya 80 hex atau 128 desimal.

```math
b_1=192+3=195=\mathrm{C3}_{16}
```

```math
b_2=128+49=177=\mathrm{B1}_{16}
```

Hasil adalah C3 B1. Untuk membalik, buang kontribusi awalan masing-masing byte, lalu gabungkan payload menurut basis 64:

```math
(195-192)\cdot64+(177-128)=241
```

Pola ini dapat diperluas. Untuk format tiga byte, nilai dasarnya E0, 80, 80. Setelah memisahkan kontribusi awalan, kita memperoleh tiga digit basis 64:

```math
u=p_1\cdot64^2+p_2\cdot64+p_3
```

Contoh U+20B9 (rupee India). Dengan pembagian berulang, digit payload adalah 2, 2, dan 57. Byte akhir E2 82 B9. Jika kita kembalikan:

```math
2\cdot4096+2\cdot64+57=8377=\mathrm{20B9}_{16}
```

**Keunikan.** Pembagian bulat dan sisa oleh 64 bersifat unik. Pemilihan jumlah byte juga unik karena interval skalar tidak bertumpang tindih. Oleh karena itu satu skalar yang sah memiliki tepat satu representasi UTF-8 yang sah.

Namun pembacaan bit saja belum cukup untuk memvalidasi. Kita harus menolak bentuk terlalu panjang (*overlong*), surrogate, truncation (data terpotong), byte lanjutan tanpa pembuka, dan nilai di atas batas.

| Byte pembuka | Syarat byte kedua | Syarat lanjutan lainnya |
| --- | --- | --- |
| 00–7F | tidak ada | tidak ada |
| C2–DF | 80–BF | tidak ada |
| E0 | A0–BF | satu byte 80–BF |
| E1–EC, EE–EF | 80–BF | satu byte 80–BF |
| ED | 80–9F | satu byte 80–BF |
| F0 | 90–BF | dua byte 80–BF |
| F1–F3 | 80–BF | dua byte 80–BF |
| F4 | 80–8F | dua byte 80–BF |

Byte awal lain tidak boleh membuka skalar.

Mengapa E0 80 80 ditolak? Hitungan payload menghasilkan nol, padahal nol wajib menggunakan satu byte 00. Mengapa ED A0 80 ditolak? Hasil payload adalah D800, yaitu surrogate. Mengapa F4 90 80 80 ditolak? Payload menghasilkan 110000 hex, lebih besar dari batas Unicode.

UTF-8 mempertahankan ASCII dan dapat mencari batas pembuka karena byte lanjutan selalu berawalan 10. Itu tidak memberi izin memulai pengodean dari sembarang posisi byte: posisi tersebut mungkin berada di tengah skalar.

**Metode pemeriksaan.** Baca pembuka, tentukan panjang, periksa ketersediaan byte, lalu periksa rentang yang diizinkan. Sesudah satu skalar sah, lanjutkan dari byte berikutnya. Satu pelanggaran saja membatalkan klaim bahwa keseluruhan urutan adalah UTF-8 sah.

## RDI04.04 — UTF-16 surrogate dan UTF-32

UTF-16 menggunakan unit kode 16-bit. Skalar BMP selain surrogate menggunakan satu unit, dengan angka yang sama. Skalar tambahan memakai dua unit, dinamakan pasangan surrogate.

*Surrogate* berasal dari gagasan pengganti atau wakil. Sepasang nilai khusus ini mewakili satu skalar tambahan; masing-masing bukan skalar mandiri.

Rentang tambahan dimulai pada 10000 hex dan berakhir pada 10FFFF hex. Jumlahnya adalah:

```math
\mathrm{110000}_{16}-\mathrm{10000}_{16}=2^{20}
```

Kita pecah nomor tambahan menjadi dua bagian 10-bit. Jika u adalah skalar tambahan, hitung:

```math
v=u-\mathrm{10000}_{16}
```

```math
q=\left\lfloor\frac{v}{1024}\right\rfloor,\qquad r=v\bmod1024
```

Unit tinggi H dan unit rendah L:

```math
H=\mathrm{D800}_{16}+q
```

```math
L=\mathrm{DC00}_{16}+r
```

Keduanya berada pada rentang D800–DBFF dan DC00–DFFF. Karena q dan r masing-masing berada antara 0 dan 1023, terdapat tepat 1024 kali 1024 pasangan. Ini sama dengan jumlah skalar tambahan.

**Contoh U+1F680 (roket).**

```math
v=\mathrm{F680}_{16}=63104
```

```math
q=61,\qquad r=640
```

Sehingga:

```math
H=\mathrm{D800}_{16}+\mathrm{3D}_{16}=\mathrm{D83D}_{16}
```

```math
L=\mathrm{DC00}_{16}+\mathrm{280}_{16}=\mathrm{DE80}_{16}
```

Dekode kedua unit memakai rumus balik:

```math
u=\mathrm{10000}_{16}+1024(H-\mathrm{D800}_{16})+(L-\mathrm{DC00}_{16})
```

D83D DE80 menghasilkan kembali U+1F680.

Jika sebuah unit C0FF berada di dalam BMP, ia direpresentasikan sendiri. Jika unit D83D berdiri sendiri, input UTF-16 tidak sah. Jika DE80 muncul sebelum D83D, pasangan itu juga tidak sah. Kita tidak boleh menganggap kedua unit sebagai dua karakter Unicode skalar.

UTF-32 menggunakan satu unit 32-bit per skalar dengan nilai numerik langsung. U+1F680 menjadi 0001F680. U+D800 atau nilai 00110000 hex tetap tidak sah walaupun masih muat dalam 32 bit.

**Batas kesimpulan.** UTF-32 memiliki panjang tetap per skalar, bukan panjang tetap per simbol yang dipersepsi pembaca. Beberapa skalar dapat membentuk satu unit teks tampak. UTF-16 dan UTF-8 juga memberi ukuran yang berbeda untuk data yang sama. Pilihan representasi sebaiknya bergantung pada kebutuhan antarmuka, memori, dan protokol, bukan klaim mutlak mana yang terbaik.

## RDI04.05 — Encoding schemes, BOM dan urutan byte

Sampai sekarang kita berbicara tentang unit kode. Berkas dan jaringan biasanya menyimpan rangkaian byte. Unit kode 16-bit dan 32-bit harus diserialisasi menjadi byte.

*Serialization* berarti menulis representasi data sebagai urutan. *Big-endian* (BE) berarti bagian byte paling signifikan dahulu. *Little-endian* (LE) berarti paling tidak signifikan dahulu.

Contoh U+6C34. Unit UTF-16 adalah 6C34 hex. Dengan BE, byte menjadi 6C 34; dengan LE, byte menjadi 34 6C.

Untuk UTF-32, unit yang sama adalah 00006C34.

| Skema | Byte |
| --- | --- |
| UTF-16BE | 6C 34 |
| UTF-16LE | 34 6C |
| UTF-32BE | 00 00 6C 34 |
| UTF-32LE | 34 6C 00 00 |

Perhatikan bahwa pergantian endian berlaku pada setiap unit kode, bukan membalik semua byte sepanjang berkas. Untuk pasangan D83D DE80, UTF-16LE menghasilkan 3D D8 80 DE, bukan 80 DE 3D D8.

UTF-8 memiliki unit 8-bit. Maka tidak ada pilihan endian bagi UTF-8. Urutan C3 B1 tidak boleh dibalik menjadi B1 C3.

BOM adalah singkatan dari *byte order mark*, tanda urutan byte. Karakter U+FEFF dapat dipakai sebagai petunjuk di awal stream tergantung skema dan kontrak protokol.

| Skema yang mungkin memakai penanda | Bentuk byte awal |
| --- | --- |
| UTF-8 | EF BB BF |
| UTF-16 BE | FE FF |
| UTF-16 LE | FF FE |
| UTF-32 BE | 00 00 FE FF |
| UTF-32 LE | FF FE 00 00 |

BOM pada UTF-8 tidak menentukan endian. Sebagian protokol melarang penanda tersebut, sebagian menerimanya. Ketika U+FEFF muncul di tengah teks, jangan menganggapnya sebuah penanda pengodean baru. Unicode menggunakan U+2060 untuk fungsi penggabung kata pada teks baru, tetapi data lama mungkin tetap memiliki U+FEFF sebagai isi.

Bedakan tiga keadaan:

1. Skema UTF-16 generik atau UTF-32 generik. Jika menggunakan BOM, ia menentukan urutan. Unicode menetapkan BE sebagai default jika tidak ada BOM dan protokol tingkat atas tidak memberi urutan lain.
2. Skema eksplisit UTF-16BE, UTF-16LE, UTF-32BE, atau UTF-32LE. Endian sudah ditetapkan oleh nama skema. U+FEFF pada awal data tidak otomatis menjadi BOM menurut definisi skema eksplisit Unicode.
3. Kontrak aplikasi khusus. Aturannya mungkin menetapkan penanda tidak diizinkan, diperlukan, atau diabaikan sebagai metadata. Baca aturan tersebut.

Deteksi dengan pola byte saja ambigu. FF FE 00 00 dapat dibaca sebagai BOM UTF-32LE atau sebagai BOM UTF-16LE dan unit 0000 berikutnya. Sebuah heuristik bukan bukti tanpa informasi tambahan.

**Epistemologi.** Nilai skalar, bentuk pengodean, dan skema byte memiliki definisi resmi yang berbeda. Untuk membuktikan interpretasi yang benar, kita memerlukan kontrak pengodean dan pemeriksaan struktural. Melihat tampilan layar semata tidak cukup.

## Latihan bertahap (50 soal)

Coba kerjakan 1–10 untuk klasifikasi, 11–20 untuk ASCII, 21–30 untuk UTF-8, 31–40 untuk UTF-16/32, dan 41–50 untuk skema byte. Tuliskan alasan sebelum memeriksa solusi.

1. Sebutkan beda karakter abstrak dan glif.
2. Apakah satu glif pasti satu karakter? Beri contoh.
3. Hitung jumlah titik kode pada dua bidang penuh.
4. U+D7FF skalar atau bukan?
5. U+DFFF skalar atau bukan?
6. Apakah U+E000 skalar?
7. U+110000 merupakan titik kode Unicode?
8. Hitung banyaknya titik kode surrogate.
9. Apakah U+FDD0 dapat dikodekan secara struktural?
10. Apakah font tanpa glif untuk U+0041 membuktikan UTF rusak?
11. Berapa kombinasi kode ASCII?
12. Ubah digit 5 menjadi nilai ASCII hex.
13. Ubah huruf G menjadi nilai ASCII hex.
14. Ubah huruf z menjadi nilai ASCII hex.
15. Tafsirkan byte 48 69 dalam ASCII.
16. Apakah 80 adalah byte ASCII sah?
17. Apa perbedaan kontrol LF dan CR?
18. Apakah 00 berarti selalu akhir semua berkas?
19. Encode angka bulat 23 sebagai dua digit teks ASCII.
20. Apakah semua UTF-8 sah merupakan ASCII?
21. Kodekan U+007F ke UTF-8.
22. Kodekan U+0080 ke UTF-8.
23. Kodekan U+07FF ke UTF-8.
24. Kodekan U+0800 ke UTF-8.
25. Kodekan U+10000 ke UTF-8.
26. Kodekan U+10FFFF ke UTF-8.
27. Decode E2 98 83.
28. Validasi C0 AF.
29. Validasi ED BF BF.
30. Validasi F0 9F 9A.
31. Kodekan U+0061 sebagai unit UTF-16.
32. Kodekan U+D7FF sebagai unit UTF-16.
33. Kodekan U+E000 sebagai unit UTF-16.
34. Kodekan U+10000 sebagai unit UTF-16.
35. Kodekan U+10100 sebagai unit UTF-16.
36. Kodekan U+1F4A1 sebagai unit UTF-16.
37. Kodekan U+10FFFF sebagai unit UTF-16.
38. Decode DBFE DC00 sebagai UTF-16.
39. Validasi DC00 D800.
40. Apakah 0010FFFF dan 0000D800 sama-sama UTF-32 sah?
41. Tulis byte UTF-16BE dan UTF-16LE untuk U+0041.
42. Tulis byte UTF-32BE dan UTF-32LE untuk U+0041.
43. Tulis byte UTF-16BE dan UTF-16LE untuk U+6C34.
44. Tulis byte UTF-32BE dan UTF-32LE untuk U+6C34.
45. Tulis byte UTF-16BE dan UTF-16LE untuk U+1F4A1.
46. Tulis byte UTF-32BE dan UTF-32LE untuk U+1F4A1.
47. Tulis byte UTF-16BE dan UTF-16LE untuk U+10000.
48. Tulis byte UTF-32BE dan UTF-32LE untuk U+10000.
49. Apa arti BOM EF BB BF untuk urutan byte UTF-8?
50. Apakah FF FE 00 00 secara tunggal menentukan skema?

## Evaluasi mandiri (10 soal)

Setiap soal bernilai 4: metode/definisi 2, hasil 1, alasan batas 1. Target 32/40.

1. Jelaskan mengapa 1.114.112 bukan jumlah karakter abstrak Unicode.
2. Buktikan jumlah skalar Unicode 1.112.064.
3. Petakan teks K9 ke ASCII dan nyatakan kompatibilitasnya.
4. Kodekan U+07FE lalu decode kembali.
5. Identifikasi masalah F4 A0 80 80.
6. Validasi urutan 61 E0 A0 80 80.
7. Encode U+10437 ke UTF-16 dan dekode balik.
8. Buktikan pasangan surrogate tinggi/rendah tidak dapat mewakili dua skalar berbeda.
9. Dalam UTF-16LE, 3D D8 80 DE adalah apa?
10. Kontrak menetapkan UTF-32BE tanpa BOM. Apa arti 00 00 FE FF 00 00 00 41?

## Solusi latihan

1. Karakter adalah identitas teks; glif adalah bentuk visual.
2. Tidak; ligatur fi dapat menggambar dua karakter sebagai satu glif.
3. 2 × 65.536 = 131.072.
4. Skalar; berada tepat sebelum rentang surrogate.
5. Bukan; nilai terakhir rentang surrogate.
6. Ya; tepat setelah surrogate, untuk penggunaan privat.
7. Tidak; maksimum U+10FFFF.
8. E000 hex − D800 hex = 2.048.
9. Ya, noncharacter tetapi skalar; kebijakan aplikasi dapat menolaknya.
10. Tidak; representasi dan rendering berbeda.
11. 2 pangkat 7 = 128.
12. 30 + 5 = 35.
13. 41 + 6 = 47.
14. 61 + 25 desimal = 7A.
15. H dan i, membentuk Hi.
16. Tidak, bit tertingginya satu.
17. LF adalah line feed (0A); CR carriage return (0D). Keduanya tidak sama.
18. Tidak; itu karakter kontrol, cara menangani ditetapkan oleh antarmuka.
19. 32 33, berbeda dari bilangan biner 23.
20. Tidak; misalnya C2 A2 sah UTF-8, tidak ASCII.
21. 7F; panjang 1 byte sesuai interval skalar.
22. C2 80; panjang 2 byte sesuai interval skalar.
23. DF BF; panjang 2 byte sesuai interval skalar.
24. E0 A0 80; panjang 3 byte sesuai interval skalar.
25. F0 90 80 80; panjang 4 byte sesuai interval skalar.
26. F4 8F BF BF; panjang 4 byte sesuai interval skalar.
27. Payload 2, 24, 3; 2×4096 + 24×64 + 3 = 9731 = U+2603.
28. Tolak; C0 bukan pembuka yang sah, bentuk terlalu panjang.
29. Tolak; ED harus diikuti 80–9F, bukan BF.
30. Tolak; pembuka empat byte tetapi byte keempat hilang.
31. 0061. Satu unit BMP.
32. D7FF. Satu unit BMP.
33. E000. Satu unit BMP.
34. D800 DC00. v=0, q=0, r=0.
35. D800 DD00. v=256, q=0, r=256.
36. D83D DCA1. v=62625, q=61, r=161.
37. DBFF DFFF. v=1048575, q=1023, r=1023.
38. q=1022, r=0; u=65536+1022×1024=1112064=U+10F800.
39. Tolak; surrogate rendah tidak dapat mendahului surrogate tinggi.
40. Yang pertama sah; yang kedua surrogate sehingga tidak sah.
41. BE 00 41; LE 41 00.
42. BE 00 00 00 41; LE 41 00 00 00.
43. BE 6C 34; LE 34 6C.
44. BE 00 00 6C 34; LE 34 6C 00 00.
45. BE D8 3D DC A1; LE 3D D8 A1 DC.
46. BE 00 01 F4 A1; LE A1 F4 01 00.
47. BE D8 00 DC 00; LE 00 D8 00 DC.
48. BE 00 01 00 00; LE 00 00 01 00.
49. Tidak ada; UTF-8 tidak memiliki endian. BOM dapat berfungsi sebagai tanda awal sesuai protokol.
50. Tidak; cocok dengan BOM UTF-32LE maupun BOM UTF-16LE diikuti 0000.

## Solusi evaluasi

1. Itu jumlah titik kode; termasuk surrogate, noncharacter, wilayah privat dan posisi yang belum ditetapkan.
2. 17×65536 − 2048 = 1.112.064, karena hanya surrogate yang dikeluarkan dari ruang kode.
3. 4B 39; karena setiap byte di bawah 80, hasil identik UTF-8.
4. DF BE: payload 31 dan 62; 31×64+62=2046 = 07FE.
5. Byte kedua F4 hanya boleh 80–8F; nilai yang dituju melampaui batas.
6. 61 sah, E0 A0 80 sah, byte 80 terakhir bukan pembuka; seluruh urutan ditolak.
7. v=0x437=1079, q=1 r=55; D801 DC37. Rumus balik 65536+1024+55=66615=0x10437.
8. q dan r ditentukan dari kedua unit; v=1024q+r tunggal, maka u juga tunggal.
9. Unit D83D DE80, pasangan yang menghasilkan U+1F680. Jangan membalik seluruh stream.
10. Unit FEFF dan 0041; awal FEFF adalah isi menurut skema eksplisit. Kebijakan kontrak tambahan dapat menolak atau menanganinya, bukan mendeteksi endian.

## Kredit dan batas sumber

- K25, [The Unicode Standard 17.0.0, Bab 2](https://www.unicode.org/versions/Unicode17.0.0/core-spec/chapter-2/), §§2.1–2.7, serta [Bab 3](https://www.unicode.org/versions/Unicode17.0.0/core-spec/chapter-3/), §§3.4, 3.8–3.10 (terutama D90–D101): model karakter, nilai skalar, representasi dan urutan byte.
- K26, [RFC 20 (1969), §§2–3](https://www.rfc-editor.org/rfc/rfc20.html): model ASCII 7-bit dan tabel kode.
- K26, [RFC 3629 (2003), §§1, 3–4, 6](https://www.rfc-editor.org/rfc/rfc3629.html): UTF-8, validasi rentang dan BOM.

Contoh, hitungan, dan soal dikembangkan secara mandiri. Bab ini tidak menguji mesin font, rendering, locale, atau API Unicode tertentu. Normalisasi dan segmentasi dipelajari pada bagian B.
