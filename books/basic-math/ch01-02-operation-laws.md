# Bab 1.2 — Hukum operasi, kesetaraan, dan pembuktian aljabar

*Jilid I: Aljabar Dasar & Precalculus. Bab 1, bagian 2 dari 3.*

[Baca bagian sebelumnya](ch01-01-language.md) · [Kembali ke kurikulum](../../CURRICULUM.md)

## Pendahuluan

Pada bagian pertama, kita belajar bahwa 2(x + 3) dan 2x + 3 memiliki struktur berbeda. Kita juga belajar bahwa ekspresi yang memiliki tulisan berbeda dapat memiliki nilai sama untuk seluruh domain yang diizinkan.

Sekarang kita berhadapan dengan pertanyaan yang lebih mendalam: bagaimana kita dapat mengetahui bahwa

```math
2(x+3)=2x+6
```

berlaku untuk setiap x real? Mengapa hukum yang sama tidak memberi izin menyatakan bahwa

```math
(x+3)^2=x^2+9?
```

Di sekolah, mungkin kamu pernah diberi instruksi semacam “kalikan angka di luar kurung ke dalam kurung”, “pindah ruas”, atau “minus bertemu minus jadi plus”. Instruksi-instruksi itu dapat menghasilkan jawaban yang benar pada jenis soal tertentu. Masalahnya muncul ketika kamu mencoba menerapkannya pada kasus baru. Kamu belum tentu mengetahui kapan aturan tersebut sah, dan kapan operasi yang terlihat serupa justru mengubah makna.

Kita akan mempelajari hukum dasar dari sudut pandang yang berbeda: aljabar sebagai **sistem transformasi yang menjaga nilai berdasarkan aturan yang dinyatakan**.

Akhirnya kamu bukan hanya akan mampu membuka kurung dan menggabungkan suku sejenis. Kamu akan mampu menjelaskan alasan sah di balik setiap langkah, menemukan kesalahan dalam derivasi orang lain, serta mengidentifikasi kondisi yang diperlukan agar transformasi tidak mengubah domain.

## 1. Tujuan penguasaan dan pemeriksaan awal

Setelah bagian ini, kamu dapat:

1. Memahami sifat tertutup, komutatif, asosiatif, distributif, identitas, dan invers.
2. Membedakan aturan yang diterima sebagai fondasi dari teorema yang diturunkan.
3. Membuktikan bahwa nol kali bilangan adalah nol, bahwa lawan dari lawan suatu bilangan adalah bilangan itu sendiri, dan bahwa hasil kali dua bilangan negatif adalah positif.
4. Menyusun, mengembangkan, dan memfaktorkan ekspresi tanpa mengubah nilainya.
5. Menggunakan pembatalan secara sah dengan syarat nonnol serta menjelaskan kapan pecahan tidak terdefinisi.
6. Membedakan identitas untuk setiap bilangan real dari persamaan yang hanya dipenuhi oleh sebagian nilai.
7. Menghubungkan penalaran aljabar dengan korektness optimisasi compiler dan perhitungan dalam game engine.

Cek singkat dari bagian sebelumnya. Tanpa kalkulator, bedakan:

- 5(x + 2) dan 5x + 2.
- 4x dan x⁴.
- a − b sebagai ekspresi, dan a − b = 2 sebagai syarat.
- x/x dengan domain semua bilangan real kecuali nol, dibanding 1 dengan domain semua bilangan real.

Jika kamu tidak bisa menjelaskan perbedaan salah satu pasangan, baca kembali bagian 1.1 tentang struktur ekspresi, persamaan, dan domain. Jangan menghafal langkah ekspansi sebelum memahami struktur ungkapan yang akan diubah.

## 2. Dari aturan permainan ke teorema

*Kredit akademik:* [R1, Bab 1 §2, hlm. 8–11](../../REFERENCES.md#r1) dan [R2, §2.4.1–2.4.2, hlm. 63](../../REFERENCES.md#r2), tentang dasar penalaran operasi dan ketertutupan.

### 2.1 Kamus istilah sebelum abstraksi

**Aksioma (axiom).** Dari Yunani axiōma, sesuatu yang dianggap patut atau diterima. Dalam pembahasan matematika, aksioma adalah pernyataan dasar yang diterima dalam sistem yang sedang digunakan. Aksioma bukan dugaan yang boleh diabaikan sesuka hati; ia menentukan struktur yang ingin kita pelajari.

**Definisi (definition).** Berhubungan dengan Latin definire, menetapkan batas. Definisi menyatakan apa yang dimaksud dengan suatu objek atau istilah. Misalnya kita mendefinisikan pembagian bilangan real dengan bilangan nonnol sebagai perkalian dengan invers perkalian pembagi.

**Teorema (theorem).** Berkaitan dengan Yunani theōrēma, sesuatu yang ditinjau atau direnungkan. Di sini teorema adalah klaim matematis yang dibuktikan mengikuti definisi, asumsi, dan hasil sebelumnya. Tidak setiap teorema harus sulit.

**Bukti (proof).** Istilah Inggris proof berhubungan dengan prove, yang pada akhirnya berkaitan dengan Latin probare, menguji atau menunjukkan kebenaran. Bukti matematika adalah rantai alasan yang memaksa kesimpulan jika premisnya benar. Ia berbeda dari daftar hasil percobaan.

**Derivasi (derivation).** Dari keluarga Latin derivare, mengalirkan dari suatu sumber. Dalam matematika, derivasi ialah urutan langkah penalaran yang memperoleh bentuk atau hasil dari dasar yang sudah diterima. Istilah ini tidak sama dengan derivative, turunan dalam kalkulus.

**Himpunan (set).** Dalam arti dasar, set adalah kumpulan objek yang ditentukan dengan jelas. Kata Inggris set mempunyai banyak arti dan riwayat yang berbeda; asal teknis historis penggunaannya sebagai istilah teori himpunan belum ditelusuri di bagian ini. Kita hanya memerlukan gagasan kumpulan nilai.

**Tertutup (closure).** Dari keluarga kata close, menutup. Suatu kumpulan tertutup terhadap operasi tertentu jika setiap masukan yang sah dari kumpulan itu menghasilkan objek yang tetap berada dalam kumpulan tersebut. Ini bukan closure pada bahasa pemrograman, yang akan kita pelajari kemudian.

Bila kita menggunakan kata “sistem bilangan real” dalam bagian ini, kita membicarakan kumpulan bilangan yang mencakup bilangan bulat, pecahan, dan bilangan seperti akar 2. Konstruksi rinci bilangan real, sifat urutannya, dan notasi himpunan akan dikembangkan dalam Bab 2. Untuk saat ini, kita menerima aturan penjumlahan dan perkalian real sebagai landasan kerja.

### 2.2 Mengapa matematika memerlukan titik awal?

Jika seorang siswa diminta membuktikan setiap klaim, ia dapat terus bertanya: apa alasan dari alasan itu? Dan apa alasan dari alasan sebelumnya?

Sebuah sistem pembuktian memerlukan titik awal. Dalam bagian ini, beberapa hukum penjumlahan dan perkalian diterima sebagai sifat dasar bilangan real. Kita tidak akan berpura-pura membuktikan semua hukum itu dari nol dengan satu gambar kotak atau beberapa angka.

Kita akan melakukan tiga jenis pekerjaan:

1. **Definisi:** menetapkan arti suatu istilah. Misalnya lawan dari a ditulis −a dan memenuhi a + (−a) = 0.
2. **Aturan dasar:** menyatakan sifat yang kita terima untuk operasi bilangan real, misalnya komutativitas penjumlahan.
3. **Teorema:** menunjukkan hasil lain dengan menggunakan definisi dan sifat dasar, misalnya −(−a) = a.

Bila kamu melihat gambar dua kotak berisi benda-benda yang berbeda, kamu sedang memperoleh intuisi tentang penjumlahan. Gambar tertentu membantu pemahaman, tetapi tidak membuktikan hukum untuk semua bilangan real, terutama bilangan negatif atau bilangan yang tak bisa dihitung sebagai jumlah benda utuh.

Yang akan menjadi bukti adalah rangkaian alasan sesuai sistem yang kita tetapkan. Dalam kalkulus nanti, perbedaan ini akan menjadi jauh lebih penting: grafik yang terlihat mulus tidak membuktikan kekontinuan atau adanya turunan di setiap titik.

### 2.3 Ketertutupan: apakah hasil masih berasal dari sistem yang sama?

Ambil bilangan bulat 4 dan −7. Hasil penjumlahannya −3, dan hasil perkaliannya −28. Keduanya juga bilangan bulat.

Tetapi hasil pembagian 4 dengan 7 adalah 4/7, bukan bilangan bulat. Maka kumpulan bilangan bulat tertutup terhadap penjumlahan dan perkalian, tetapi tidak tertutup terhadap pembagian biasa.

Bilangan cacah 0, 1, 2, dan seterusnya tertutup terhadap tambah dan kali. Namun 3 − 8 = −5 tidak termasuk bilangan cacah. Kita harus memperluas sistem bilangan bila ingin menampung hasil itu.

Dalam bilangan real:

- Penjumlahan dan perkalian dua bilangan real memberi bilangan real.
- Pengurangan dua bilangan real memberi bilangan real.
- Pembagian a/b memberi bilangan real bila a dan b real serta b bukan nol. Pembagian dengan nol tidak termasuk operasi yang sah pada bilangan real.

Jadi ketertutupan selalu ditanyakan relatif terhadap suatu kumpulan dan suatu operasi.

**Jembatan komputasional.** Jika sebuah bahasa pemrograman memakai bilangan bulat dengan lebar bit tertentu, ia tidak otomatis mempunyai seluruh sifat bilangan bulat tak terbatas yang kita pelajari. Ada batas representasi dan aturan overflow tertentu. Notasi x + y di buku matematika tidak sama dengan semua implementasi operator + di komputer. Jangan mengambil teorema dari satu sistem lalu menggunakannya di sistem lain tanpa menyatakan kesesuaiannya.

## 3. Komutativitas: urutan operand

*Kredit akademik:* [R1, Bab 1 §2–3, hlm. 8–9, 14](../../REFERENCES.md#r1); [R2, §2.4.3–2.4.5, hlm. 63–64](../../REFERENCES.md#r2); [H3](../../REFERENCES.md#h3) untuk terminologi historis.

### 3.1 Istilah dan definisi

**Komutatif (commutative).** Berkaitan dengan Latin commutare, mengubah atau menukar. Dalam matematika, suatu operasi biner komutatif bila menukar urutan kedua operand tidak mengubah hasil operasi itu.

**Operasi biner (binary operation).** Binary berasal dari keluarga Latin bini, dua pada satu kelompok. Operasi biner menerima dua operand. Ini berbeda dengan pembicaraan “bilangan biner” sebagai notasi basis dua, walaupun kedua istilah berkaitan dengan angka dua.

MacTutor mencatat bahwa François-Joseph Servois memakai istilah komutatif dan distributif dalam kajian operator pada 1814. Jadi istilah ini bukan sekadar nama trik berhitung, melainkan konsep yang juga berlaku pada struktur matematika yang lebih abstrak. [Riwayat Servois](https://mathshistory.st-andrews.ac.uk/Biographies/Servois/).

Untuk penjumlahan bilangan real, aturan dasarnya adalah:

```math
a+b=b+a.
```

Untuk perkalian bilangan real:

```math
ab=ba.
```

Huruf a dan b menyatakan sembarang bilangan real. Rumus tidak hanya untuk a = 2 dan b = 3.

### 3.2 Intuisi

Kamu punya dua kelompok objek. Kelompok pertama berisi 6 dan kelompok kedua berisi 11. Jika setiap kelompok dihitung sekali, menjumlahkan kelompok pertama lalu kedua memberi 17. Menjumlahkan kelompok kedua lalu pertama juga memberi 17.

Pada perkalian bilangan cacah, bayangkan persegi panjang dengan 3 baris dan 5 benda setiap baris. Jumlah keseluruhannya 15. Bila kamu menukar orientasi cara menghitungnya, menjadi 5 kelompok masing-masing 3 benda, jumlahnya tetap 15.

Intuisi ini memudahkan kita menerima komutativitas aritmetika. Tetapi pernyataan umum pada real kita gunakan sebagai sifat dasar sistem itu, bukan hanya sebagai kesimpulan dari gambar dengan jumlah benda utuh.

### 3.3 Apa yang boleh ditukar?

Pertimbangkan bentuk

```math
7x+4.
```

Komutativitas tambah mengizinkan

```math
4+7x.
```

Perhatikan kita memindahkan suku 7x secara utuh. Kita tidak memindahkan hanya angka 7 sambil meninggalkan x di tempat semula.

Pertimbangkan perkalian

```math
(5x)(2y).
```

Karena tiap bagian merupakan faktor perkalian bilangan real, kita boleh menukarnya menjadi (2y)(5x). Untuk memperoleh 10xy, kita juga perlu mengelompokkan ulang faktor. Itulah tugas hukum asosiatif yang akan kita pelajari sebentar lagi.

### 3.4 Operasi yang tidak komutatif

Pengurangan bukan operasi komutatif pada real.

Ambil a = 9 dan b = 2.

```math
a-b=7,\qquad b-a=-7.
```

Hasil berbeda. Satu contoh penyangkal membuktikan bahwa klaim universal a − b = b − a salah.

Pembagian juga bukan operasi komutatif pada real nonnol.

```math
12/3=4,\qquad 3/12=1/4.
```

Akan ada pula operasi dalam linear algebra yang tidak komutatif. Contoh intuitif: mengubah posisi sebuah objek dengan menggesernya kemudian memutarnya biasanya berbeda dari memutar kemudian menggesernya. Nanti kita akan menyatakannya secara formal melalui komposisi dan matriks transformasi. Untuk sementara cukup pahami bahwa komutativitas merupakan sifat operasi tertentu, bukan hak umum untuk menukar semua hal.

### 3.5 Kesalahan yang sering muncul

“Karena a + b sama dengan b + a, maka a + b − c sama dengan c + b − a.”

Salah. Dalam bentuk asal, c dikurangkan sedangkan a ditambah. Kita boleh menukar suku jika tanda tetap melekat pada sukunya. Menukar posisi simbol tidak boleh mengubah fungsi tanda.

Bentuk yang benar misalnya

```math
a+b-c=b+a-c=-c+a+b.
```

Kita akan membenarkan secara lengkap bentuk terakhir setelah mendefinisikan pengurangan sebagai penambahan invers.

## 4. Asosiativitas: pengelompokan tanpa menukar urutan

*Kredit akademik:* [R1, Bab 1 §2–3, hlm. 8–10, 14–15](../../REFERENCES.md#r1); [R2, §2.4.6–2.4.10, hlm. 65–66](../../REFERENCES.md#r2).

### 4.1 Etimologi dan definisi

**Asosiatif (associative).** Dari keluarga kata associate, berkaitan dengan Latin associare, menggabungkan atau menghubungkan. Operasi biner disebut asosiatif ketika pengelompokan tiga operand dapat diubah tanpa mengubah hasil maupun urutan operand.

Penjumlahan bilangan real memenuhi:

```math
(a+b)+c=a+(b+c).
```

Perkalian bilangan real memenuhi:

```math
(ab)c=a(bc).
```

Perbedaannya dengan komutativitas penting. Komutativitas menukar urutan. Asosiativitas mengubah kurung atau pengelompokan. Keduanya adalah sifat berbeda; suatu operasi dapat asosiatif tanpa komutatif.

### 4.2 Melihat perbedaannya

Ambil angka 2, 3, dan 8.

Pengelompokan pertama:

```math
(2+3)+8=5+8=13.
```

Pengelompokan kedua:

```math
2+(3+8)=2+11=13.
```

Urutan tetap 2, 3, 8. Kita hanya mengubah kelompok yang dihitung terlebih dahulu.

Pada perkalian, (4 × 5) × 2 = 20 × 2 = 40; sedangkan 4 × (5 × 2) = 4 × 10 = 40. Itulah sebabnya kita dapat menulis 4 × 5 × 2 tanpa menyebut kurung pada setiap operasi.

Kontras: (10 − 4) − 3 = 3. Sebaliknya, 10 − (4 − 3) = 9. Pengurangan tidak asosiatif.

Pembagian pun tidak asosiatif. (24/6)/2 = 2, sedangkan 24/(6/2) = 8.

Ketika kamu menghilangkan tanda kurung, kamu tidak boleh hanya beranggapan seluruh operasi sama sifatnya. Tentukan operasi yang terjadi di tingkat tersebut.

### 4.3 Derivasi: mengumpulkan faktor sejenis

Sederhanakan (5a)(4b). Semua a dan b bilangan real.

Kita mulai dari struktur:

```math
(5a)(4b).
```

Dengan asosiativitas perkalian, kelompokkan faktor a dengan produk 4b.

```math
(5a)(4b)=5[a(4b)].
```

Gunakan asosiativitas di bagian a(4b) untuk memperoleh (a4)b; gunakan komutativitas untuk menukar a dan 4.

```math
5[a(4b)]=5[(4a)b].
```

Dengan asosiativitas, susun pengali numerik 5 dan 4 sebagai satu kelompok.

```math
5[(4a)b]=(5\cdot4)(ab).
```

Hitung 5 × 4 = 20.

```math
(5\cdot4)(ab)=20ab.
```

Kesimpulan: (5a)(4b) = 20ab.

Mungkin kamu sudah mengetahui cara cepat mengalikannya. Tujuan derivasi panjang ini adalah memastikan kamu tahu **mengapa** itu boleh dilakukan. Dalam latihan selanjutnya kamu dapat menulis secara lebih ringkas, tetapi tetap harus mampu mengembalikan setiap langkah ke hukum yang sah.

### 4.4 Waspada pada komputasi pendekatan

Asosiativitas penjumlahan pada bilangan real matematis tidak melibatkan pembulatan. Pada representasi floating point komputer, hasil penjumlahan umumnya dibulatkan ke representasi yang tersedia setiap kali suatu operasi dilakukan.

Misalkan kita mempunyai model perhitungan pendekatan yang menyimpan hanya tiga angka signifikan dan membulatkan setelah setiap operasi. Pakai 10000, −10000, dan 1. Nilai −9999 dibulatkan menjadi −10000 pada tiga angka signifikan. Maka:

- (10000 − 10000) + 1 = 1.
- 10000 + round(−10000 + 1) = 10000 − 10000 = 0.

Ini contoh model pendidikan tentang pembulatan pada setiap tahap, bukan klaim tentang hasil jenis floating point tertentu pada komputer. Kita akan meneliti representasi IEEE dan aturan compiler pada jilid berikutnya.

Kesimpulan epistemologis: asosiativitas adalah teorema/sifat dalam model real eksak. Klaim bahwa pengelompokan dapat diubah pada program yang memakai format terbatas memerlukan kontrak semantik dan analisis pembulatan lain. Jangan mencampur dua sistem.

## 5. Identitas dan invers: operasi yang tidak mengubah, atau membatalkan

*Kredit akademik:* [R1, Bab 1 §1–2, hlm. 7–10](../../REFERENCES.md#r1); [R2, §2.4.14–2.4.15, hlm. 68](../../REFERENCES.md#r2).

### 5.1 Definisi

**Elemen identitas (identity element).** Kata identity terkait Latin idem, yang sama. Untuk suatu operasi, elemen identitas mempertahankan nilai operand lain ketika digunakan dalam operasi tersebut.

Nol adalah identitas penjumlahan:

```math
a+0=0+a=a.
```

Satu adalah identitas perkalian:

```math
a\cdot1=1\cdot a=a.
```

Nol tidak secara umum menjadi identitas perkalian; 8 × 0 = 0 bukan 8. Satu juga bukan identitas penjumlahan; 8 + 1 = 9.

**Invers (inverse).** Berhubungan dengan Latin invertere, membalikkan. Invers suatu elemen terhadap operasi adalah elemen lain yang dikombinasikan dengannya menghasilkan identitas operasi tersebut.

**Invers aditif (additive inverse).** Dari addere, menambahkan. Invers aditif a ditulis −a dan didefinisikan melalui:

```math
a+(-a)=0.
```

**Invers multiplikatif (multiplicative inverse).** Dari keluarga kata multiply, mengalikan. Untuk a real bukan nol, invers multiplikatif a ditulis 1/a dan memenuhi:

```math
a\cdot\frac1a=1.
```

Istilah **resiprokal (reciprocal)** juga digunakan untuk invers perkalian; akar kata berkaitan dengan gerakan atau hubungan timbal balik. Ingat: negatif a dan resiprokal a adalah dua objek berbeda.

| a | Invers aditif | Invers multiplikatif |
|---:|---:|---:|
| 4 | −4 | 1/4 |
| −5 | 5 | −1/5 |
| 1/3 | −1/3 | 3 |
| 0 | 0 | Tidak ada |

### 5.2 Mengapa tanda −a tidak selalu negatif?

Tanda minus di depan a berarti lawan aditif dari a. Ia bukan perintah “buat a menjadi bilangan negatif” tanpa mempertimbangkan nilai awal.

Jika a = 8, maka −a = −8.

Jika a = −8, maka −a = −(−8) = 8.

Jika a = 0, maka −a = 0.

Pada garis bilangan, pikirkan lawan aditif sebagai posisi berjarak sama dari nol ke arah berlawanan. Nol adalah titik yang menjadi lawannya sendiri.

### 5.3 Bukti pembatalan penjumlahan

**Hukum pembatalan (cancellation law).** Kata cancel berhubungan dengan praktik lama menandai atau mencoret tulisan. Dalam aljabar, pembatalan bukan sekadar mencoret simbol; ia merupakan kesimpulan yang diperoleh dengan menerapkan invers secara sah.

Klaim: jika a + b = a + c, maka b = c untuk a, b, dan c real.

Bukti:

1. Mulai dari persamaan a + b = a + c.
2. Tambahkan −a ke kedua sisi. Karena kita melakukan operasi yang sama pada nilai yang sama, kesamaannya dipertahankan.

```math
(-a)+(a+b)=(-a)+(a+c).
```

3. Gunakan asosiativitas penjumlahan.

```math
[(-a)+a]+b=[(-a)+a]+c.
```

4. Karena −a adalah invers aditif a, pasangan itu bernilai nol.

```math
0+b=0+c.
```

5. Gunakan identitas penjumlahan.

```math
b=c.
```

Bukti selesai. Kita tidak menebak bahwa a dapat dicoret. Kita menunjukkan operasi yang menghasilkan pembatalan tersebut.

### 5.4 Bukti keunikan invers aditif

Andaikan b dan c sama-sama invers aditif a. Maka a + b = 0 dan a + c = 0. Dengan transitivitas kesamaan, a + b = a + c. Hukum pembatalan di atas memberi b = c.

Artinya, invers aditif dari satu bilangan hanya satu. Ini diperlukan agar notasi −a mempunyai makna tunggal.

### 5.5 Menurunkan lawan dari lawan suatu bilangan

Kita tahu bahwa a + (−a) = 0. Komutativitas memberi (−a) + a = 0.

Pertanyaan: apakah a merupakan invers aditif dari −a? Ya, karena jumlahnya 0.

Tetapi invers aditif dari −a menurut notasi kita ialah −(−a). Keunikan invers kemudian memberikan

```math
-(-a)=a.
```

Ini teorema yang kita turunkan dari definisi invers, komutativitas, dan keunikannya. Ia berlaku apakah a positif, negatif, atau nol.

Contoh: jika a = −6, sisi kiri menjadi −(−(−6)), yang sama dengan −6; sisi kanan juga −6. Banyaknya tanda minus bukan alasan bukti; definisi dan keunikanlah yang membenarkannya.

## 6. Distributivitas: jembatan penjumlahan dan perkalian

*Kredit akademik:* [R1, Bab 1 §3, hlm. 15–17](../../REFERENCES.md#r1); [R2, §2.4.11–2.4.13, hlm. 66–67](../../REFERENCES.md#r2). Pembuktian konsekuensi hukum ditulis ulang dengan langkah tersendiri.

### 6.1 Istilah dan intuisi

**Distributif (distributive).** Dari keluarga Latin distribuere, membagi atau mengalokasikan ke beberapa bagian. Dalam aljabar, sifat distributif menyatakan bagaimana perkalian menyebar ke setiap suku penjumlahan.

Pertimbangkan lima baki, masing-masing berisi dua benda A dan tiga benda B. Kamu dapat melihat satu baki sebagai satu kelompok berisi lima benda. Lima baki berarti 25 benda.

Atau hitung seluruh benda A dulu: 5 × 2 = 10. Hitung seluruh benda B: 5 × 3 = 15. Jumlahnya 25.

Dua cara menghitung yang berbeda memperlihatkan bentuk:

```math
5(2+3)=5\cdot2+5\cdot3.
```

Hukum distribusi yang berlaku pada bilangan real:

```math
a(b+c)=ab+ac.
```

Karena perkalian real komutatif, kita juga bisa membuktikan bentuk dengan faktor di kanan:

```math
(b+c)a=a(b+c)=ab+ac=ba+ca.
```

Perhatikan langkah pertama dan terakhir memakai komutativitas. Langkah tengah memakai distributivitas. Dengan demikian tidak setiap bentuk harus diterima sebagai aturan terpisah.

### 6.2 Hukum distribusi pada perkalian sebagai penjumlahan berulang

Untuk tiga kelompok, bila b dan c adalah bilangan apa pun yang bisa kita jumlahkan:

```math
3(b+c)=(b+c)+(b+c)+(b+c).
```

Karena pada penjumlahan real kita boleh mengubah kelompok dan urutan, bentuk tersebut sama dengan

```math
b+b+b+c+c+c=3b+3c.
```

Ini menunjukkan secara konkret mengapa distribusi masuk akal ketika pengali 3 dimengerti sebagai penjumlahan berulang. Namun argumen ini tidak sendiri membangun perkalian untuk pengali irasional, misalnya akar 2. Dalam pembahasan real, hukum distribusi umum adalah sifat dasar yang kita nyatakan secara eksplisit.

### 6.3 Teorema: mengapa nol kali bilangan adalah nol?

Sangat mudah menghafal a × 0 = 0. Mari membuktikannya dari hukum operasi.

Ambil sembarang a real. Karena 0 + 0 = 0, maka

```math
a\cdot0=a(0+0).
```

Distribusikan a:

```math
a\cdot0=a\cdot0+a\cdot0.
```

Sebut z = a × 0, supaya strukturnya terlihat. Persamaan menjadi z = z + z.

Kurangi z dari kedua sisi, atau tambahkan lawan aditif −z:

```math
(-z)+z=(-z)+(z+z).
```

Dengan hukum asosiatif dan invers aditif, sisi kiri menjadi 0, sisi kanan menjadi 0 + z = z. Maka 0 = z. Karena z adalah a × 0:

```math
a\cdot0=0.
```

Dengan komutativitas, 0 × a = 0 juga.

Bukti ini mengapa kita tidak perlu mengatakan “nol kali bilangan hasilnya nol karena sudah aturan dari dulu”. Kita dapat menurunkannya dari sifat operasi yang lebih mendasar.

### 6.4 Teorema: mengapa (−1)a = −a?

Karena 1 + (−1) = 0, distribusikan a:

```math
[1+(-1)]a=1a+(-1)a.
```

Sisi kiri adalah 0a = 0. Dari identitas perkalian, 1a = a. Jadi

```math
0=a+(-1)a.
```

Menurut definisi invers aditif, −a adalah satu-satunya bilangan yang ketika ditambahkan pada a memberi nol. Karena (−1)a memiliki sifat tersebut,

```math
(-1)a=-a.
```

Ini membenarkan cara memperlakukan tanda negatif di depan suatu kelompok sebagai perkalian dengan −1.

### 6.5 Teorema: minus dikali minus

Tujuan kita membuktikan (−a)(−b) = ab untuk a,b real. Telah diketahui 0 kali bilangan adalah nol.

Pertama, b + (−b)=0. Kalikan a pada kedua sisi:

```math
a[b+(-b)]=a\cdot0=0.
```

Distribusi memberi

```math
ab+a(-b)=0.
```

Dengan keunikan invers aditif, a(−b)=−(ab). Dengan cara yang sama, (−a)b=−(ab).

Sekarang gunakan hasil itu dua kali:

```math
(-a)(-b)
=-[a(-b)]
=-[-(ab)]
=ab.
```

Langkah terakhir sah karena kita sudah membuktikan lawan dari lawan suatu bilangan sama dengan bilangan itu sendiri.

Jika a dan b positif, ab positif berdasarkan aturan urutan real (dibahas lanjut pada Bab 2). Maka produk dua bilangan negatif juga positif.

Catatan penting: dalam identitas (−a)(−b)=ab, simbol a dan b tidak wajib positif. Apabila keduanya mewakili bilangan negatif, −a dan −b justru positif; identitas umum tetap berlaku.

### 6.6 Menurunkan pengurangan

Kita mendefinisikan pengurangan a − b = a + (−b). Maka

```math
k(a-b)=k[a+(-b)].
```

Dengan distribusi:

```math
k[a+(-b)]=ka+k(-b).
```

Kita baru membuktikan k(−b)=−(kb). Karena itu

```math
ka+k(-b)=ka-(kb).
```

Kesimpulan:

```math
k(a-b)=ka-kb.
```

Cara ini membenarkan pengembangan kurung berisi pengurangan tanpa perlu memperkenalkan aturan tambahan yang tidak dijelaskan.

Contoh:

```math
-4(3x-2)=(-4)(3x)-(-4)(2)=-12x+8.
```

Tanda +8 muncul karena mengurangi produk yang bernilai −8 sama dengan menambahkan 8.

### 6.7 Lawan dari jumlah dan lawan dari selisih

Untuk menemukan −(a+b), kita gunakan hasil (−1)c=−c:

```math
-(a+b)=(-1)(a+b)=-a-b.
```

Demikian pula:

```math
-(a-b)=(-1)(a-b)=-a+b.
```

Contoh: −(4−9)=−4+9=5. Pemeriksaan langsung: 4−9=−5, lawannya 5. Kedua representasi cocok karena aturan telah membenarkan transformasinya.

Kesalahan yang biasa terjadi adalah mengubah tanda suku pertama saja: −(a−b) = −a−b. Bila a=4 dan b=9, versi salah menghasilkan −13 bukan 5. Kita dapat menolaknya dengan contoh penyangkal, tetapi penyebabnya adalah distribusi yang tidak diterapkan dengan benar.

## 7. Mengembangkan dan memfaktorkan ekspresi

*Kredit akademik:* [R2, §2.4.16 dan daftar isi Bab 4 §4.5–4.7, Bab 6](../../REFERENCES.md#r2) sebagai peta lingkup; definisi ekspansi terdapat pada hlm. 68. Contoh turunan dan latihan di bawah orisinal.

### 7.1 Kosakata

**Ekspansi (expansion).** Dari keluarga Latin expandere, membuka atau membentangkan. Dalam aljabar, ekspansi menuliskan suatu produk atau bentuk berkelompok menjadi bentuk yang lebih terbuka, misalnya 3(x+2)=3x+6.

**Faktorisasi (factorization).** Dari factor dengan akhiran yang menyatakan proses pembentukan. Faktorisasi menuliskan ekspresi sebagai suatu produk faktor, misalnya 3x+6=3(x+2). Kita tidak mengubah nilai; kita mengubah bentuk.

**Suku sejenis (like terms).** Istilah Inggris like terms secara harfiah menunjuk suku yang sejenis. Pada bentuk polinomial yang akan kita pelajari, suku sejenis memiliki bagian variabel berpangkat sama. Mereka dapat digabung dengan menambahkan koefisien melalui distribusi terbalik.

**Polinomial (polynomial).** Berasal dari gabungan unsur poly- yang berarti banyak dan keluarga -nomial terkait nama/suku. Istilah historisnya akan diperinci di Bab 3. Untuk konteks sekarang, polinomial dalam x merupakan bentuk jumlah berhingga suku dengan pangkat bulat tidak negatif dari x, misalnya 2x²−x+4.

### 7.2 Dua arah hukum yang sama

Hukum distribusi adalah sebuah kesamaan. Kita dapat membaca dari kiri ke kanan atau kanan ke kiri karena kesamaan bersifat simetris.

Kiri ke kanan:

```math
5(x+7)=5x+35.
```

Kanan ke kiri:

```math
5x+35=5x+5\cdot7=5(x+7).
```

Arah pertama sering disebut ekspansi; arah kedua faktorisasi.

Tidak ada pertentangan antara kedua metode. Kita memilih bentuk yang lebih berguna bagi persoalan tertentu. Jika ingin mengevaluasi x+7 terlebih dahulu, bentuk faktor mungkin lebih praktis. Jika ingin menggabungkan 5x dengan suku lain, ekspansi bisa membantu.

### 7.3 Menggabungkan suku sejenis

```math
7x+4x=(7+4)x=11x.
```

Langkah pertama memakai distribusi dari kanan ke kiri. Suku 7x dan 4x memiliki faktor x yang sama. Kita menggabungkan koefisien 7 dan 4.

Berbeda dengan:

```math
7x+4x^2.
```

x dan x² bukan bagian variabel yang sama. Tidak sah menulis 11x atau 11x². Namun x adalah faktor persekutuan:

```math
7x+4x^2=x(7+4x).
```

Perhatikan perbedaan menggabungkan suku sejenis dengan mengambil faktor persekutuan. Keduanya memakai distribusi terbalik. Yang pertama menghasilkan satu suku dengan bagian variabel sama; yang kedua dapat menghasilkan ekspresi dalam kurung yang masih berbentuk jumlah.

### 7.4 Contoh bertahap: ekspansi bersarang

Sederhanakan:

```math
4(2x-3)-2(x+5)+7.
```

Langkah 1. Buka kelompok pertama dengan distribusi.

```math
4(2x-3)=8x-12.
```

Langkah 2. Buka kelompok kedua, sambil menganggap tanda minus sebagai bagian dari pengali.

```math
-2(x+5)=-2x-10.
```

Langkah 3. Tuliskan ulang keseluruhan ekspresi.

```math
8x-12-2x-10+7.
```

Langkah 4. Dengan pengurangan sebagai penambahan invers, serta sifat komutatif dan asosiatif, kelompokkan suku variabel dan konstanta.

```math
(8x-2x)+(-12-10+7).
```

Langkah 5. Gabungkan faktor x menggunakan distribusi terbalik.

```math
(8-2)x+(-15)=6x-15.
```

Pemeriksaan independen untuk x=3: bentuk awal 4(6−3)−2(3+5)+7 = 12−16+7 = 3. Bentuk akhir 6(3)−15 = 3. Pemeriksaan satu nilai membantu mendeteksi kesalahan hitung, tetapi seluruh identitas telah dibenarkan oleh hukum langkah 1–5.

### 7.5 Mengalikan dua kelompok

Perhatikan (x+4)(x+2). Kita dapat memandang (x+4) sebagai satu faktor utuh dan mendistribusikannya pada x+2:

```math
(x+4)(x+2)=(x+4)x+(x+4)2.
```

Masing-masing produk kembali didistribusikan.

```math
(x+4)x+(x+4)2=x^2+4x+2x+8.
```

Gabungkan dua suku sejenis:

```math
x^2+6x+8.
```

Cara visual untuk a,b,c,d tidak negatif: persegi panjang dengan lebar a+b dan tinggi c+d dapat dibagi menjadi empat persegi panjang, berluas ac, ad, bc, bd. Dengan hukum distribusi, identitas

```math
(a+b)(c+d)=ac+ad+bc+bd
```

juga sah ketika sebagian nilai real negatif, walaupun analogi area berukuran negatif tidak lagi merupakan gambaran fisik literal.

### 7.6 Kuadrat jumlah bukan jumlah kuadrat

Karena (x+3)² didefinisikan sebagai (x+3)(x+3), hasil ekspansinya adalah

```math
(x+3)^2=x^2+3x+3x+9=x^2+6x+9.
```

Suku 6x berasal dari dua perkalian silang: x × 3 dan 3 × x. Ia tidak hilang kecuali x=0.

Klaim (x+3)² = x²+9 tidak berlaku untuk semua x. Coba x=2: kiri 25, kanan 13. Perbedaan 12 cocok dengan suku yang dihilangkan 6x=12.

Dalam bentuk umum:

```math
(a+b)^2=a^2+2ab+b^2.
```

```math
(a-b)^2=a^2-2ab+b^2.
```

```math
(a+b)(a-b)=a^2-b^2.
```

Masing-masing diperoleh menggunakan distribusi, lalu penggabungan suku. Rumus terakhir memberi contoh bahwa beberapa suku silang bisa saling menghilangkan karena lawan aditif; pada kuadrat jumlah, kedua suku silang justru sejenis dan bertanda sama.

Jangan belajar ini sebagai tiga rumus terpisah yang wajib dihafal tanpa makna. Jika lupa, bangun kembali dari operasi yang telah kita pahami.

### 7.7 Memfaktorkan dengan menentukan faktor persekutuan

Misalnya

```math
12x^2-8x.
```

Tulis masing-masing suku sebagai produk yang memuat 4x.

```math
12x^2=(4x)(3x),\qquad -8x=(4x)(-2).
```

Karena keduanya memiliki faktor 4x, distribusi terbalik memberi

```math
12x^2-8x=4x(3x-2).
```

Periksa dengan membuka kembali kurung:

```math
4x\cdot3x+4x\cdot(-2)=12x^2-8x.
```

Ini faktorisasi, bukan pembagian kedua sisi persamaan. Ia sah juga ketika x=0. Kita hanya menyatakan dua bentuk dari hasil yang sama; tidak ada operasi 1/x yang dilakukan.

Perbedaan ini akan menjadi krusial ketika memecahkan persamaan. Jika kamu menulis 4x(3x−2)=0 lalu membagi kedua sisi dengan x tanpa syarat, kamu dapat membuang solusi x=0. Kita akan membahas analisis pilihan kasus sesaat lagi.

## 8. Pembagian, nonnol, dan kesetaraan bersyarat

*Kredit akademik:* [R1, Bab 1 §6, tercantum hlm. 42 dalam daftar isi](../../REFERENCES.md#r1); [R2, §2.3.3, hlm. 57, §2.4.15, hlm. 68](../../REFERENCES.md#r2), khususnya syarat pembagian dan invers. Bukti domain/hasil kali nol ditulis orisinal.

### 8.1 Pembagian sebagai invers perkalian

Untuk bilangan real a dan b dengan b ≠ 0, definisikan:

```math
\frac ab=a\cdot\frac1b.
```

Maka perkalian hasil pembagian dengan b mengembalikan a.

```math
\left(a\cdot\frac1b\right)b
=a\left(\frac1b b\right)
=a\cdot1=a.
```

Langkah pertama memakai asosiativitas. Langkah kedua memakai sifat invers multiplikatif. Langkah ketiga memakai identitas perkalian.

**Pembilang (numerator)** dan **penyebut (denominator)** berkaitan dengan akar Latin yang merujuk pada hitungan dan penamaan. Dalam pecahan a/b, a ialah pembilang dan b penyebut. Penyebut harus bukan nol pada definisi pembagian real.

### 8.2 Mengapa nol tidak memiliki invers perkalian?

Jika 0 mempunyai invers perkalian r, maka 0r = 1 menurut definisi invers.

Namun kita telah membuktikan 0r = 0 untuk semua r real. Karena 0 ≠ 1, tidak ada r yang memenuhi definisi tersebut.

Karena itu, tidak ada 1/0 di dalam sistem bilangan real. Kita tidak hanya mengingat larangan; kita memahami bahwa invers yang diperlukan tidak mungkin ada.

Bagaimana dengan 0/0? Jika kita menganggap pembagian 0/0 sebagai mencari q yang memenuhi 0q=0, setiap q real akan memenuhi. Pembagian real membutuhkan nilai hasil tunggal. Tidak ada cara menentukan satu q yang memenuhi definisi invers perkalian nol. Maka 0/0 juga tidak terdefinisi.

“Tidak terdefinisi” bukan sinonim dari “tak hingga”. Bab limit nanti membahas perilaku ketika penyebut mendekati nol; itu persoalan berbeda dari membagi dengan nol pada satu titik.

### 8.3 Pembatalan perkalian dan syaratnya

Andaikan ab=ac. Apakah b=c? Jika a≠0, ya. Kita bisa mengalikan kedua sisi dengan 1/a:

```math
\frac1a(ab)=\frac1a(ac).
```

Asosiativitas dan sifat invers memberi

```math
(\tfrac1a a)b=(\tfrac1a a)c
\quad\Rightarrow\quad
b=c.
```

Jika a=0, kedua sisi 0b=0c selalu benar untuk semua b dan c. Kita tidak dapat menyimpulkan b=c. Contoh: 0×2=0×9, tetapi 2≠9.

Inilah alasan hukum pembatalan perkalian mensyaratkan faktor yang dibatalkan bukan nol.

### 8.4 Sifat hasil kali nol

Klaim: jika ab=0 untuk a,b real, maka setidaknya salah satu dari a atau b adalah nol.

Bukti dengan membagi dua kasus:

- Jika a=0, klaim langsung terpenuhi.
- Jika a≠0, kita boleh mengalikan ab=0 dengan 1/a. Hasilnya b=(1/a)0=0.

Seluruh kemungkinan a sudah tercakup: a=0 atau a≠0. Jadi klaim benar.

Kebalikannya juga benar. Jika a=0 atau b=0, hasil kali ab adalah nol sesuai teorema nol kali bilangan.

Inilah dasar algebra untuk mencari akar persamaan yang telah difaktorkan, yang kelak kita gunakan pada polinomial. Ia bergantung pada sistem bilangan real dan sifat invers bagi elemen tak nol. Jangan menganggap sifat itu otomatis berlaku untuk setiap struktur matematika.

### 8.5 Membatalkan faktor tanpa memperluas domain diam-diam

Sederhanakan:

```math
\frac{3x(x+2)}{x}.
```

Domain asal: x real kecuali 0.

Untuk setiap x yang memenuhi syarat, x mempunyai invers perkalian. Ubah urutan dan kelompok faktor secara sah:

```math
\frac{3x(x+2)}x
=3(x+2)\left(x\cdot\frac1x\right)
=3(x+2).
```

Hasil akhir dapat ditulis sebagai 3(x+2), **dengan syarat x≠0** bila kita sedang menggantikan ekspresi asal.

Mengapa syarat tetap perlu? Saat x=0, bentuk akhir mempunyai nilai 6; bentuk asal tidak memiliki nilai. Jika kita membuang pembatasan semula, kita bukan hanya menyederhanakan bentuk; kita memperluas domain.

Sekarang bandingkan (x+2)/x. Di sini kita tidak dapat membatalkan x dengan seluruh pembilang. Kita bisa memisahkan pecahan:

```math
\frac{x+2}x=x\cdot\frac1x+2\cdot\frac1x
=1+\frac2x,\quad x\ne0.
```

Identitas ini mengikuti sifat distributivitas perkalian terhadap penjumlahan. Pembagian tidak “mencoret huruf”, melainkan menggunakan invers pembagi.

## 9. Bagaimana sebuah transformasi menjadi pembuktian?

### 9.1 Menyusun alasan yang dapat diperiksa

Bila kita menulis E₁=E₂=E₃, setiap kesamaan di dalam rantai harus dapat dijelaskan. Ada tiga pertanyaan:

1. Apa bagian yang diubah?
2. Hukum apa yang membolehkan perubahan itu?
3. Pada domain apa kesamaan tersebut berlaku?

Pertimbangkan klaim:

```math
2(3x-4)+5(x+1)=11x-3.
```

Buktikan dari kiri.

| Bentuk | Alasan |
|---|---|
| 2(3x−4)+5(x+1) | Ekspresi awal |
| 6x−8+5x+5 | Distribusi kedua produk |
| (6x+5x)+(−8+5) | Asosiativitas dan komutativitas tambah |
| (6+5)x−3 | Distribusi terbalik serta aritmetika |
| 11x−3 | Hitung koefisien |

Semua operasi terdefinisi untuk x real dan tidak melibatkan pembagian. Maka identitas sah pada semua bilangan real.

Jika sebuah langkah melibatkan invers suatu variabel, catat kondisi nonnol saat itu juga. Jangan berharap kondisi akan muncul sendiri di akhir.

### 9.2 Batas penggunaan contoh

Untuk menguji teori yang baru, kamu dapat memilih beberapa nilai mudah: nol, satu, nilai negatif, dan pecahan jika domain memungkinkan. Uji numerik bagus untuk menemukan kesalahan, tetapi tidak membuktikan identitas pada semua x.

Contoh klaim salah:

```math
x(x-1)=0\quad\text{untuk semua x real.}
```

x=0 dan x=1 cocok. Tetapi x=2 memberi 2, bukan 0. Jadi klaim umum salah, walaupun dua nilai pertama berhasil.

Perluasan ini akan berguna ketika mengembangkan tes software. Satu tes yang lulus menunjukkan contoh yang diperiksa berhasil dalam kondisi itu. Tidak berarti semua input, keadaan, atau hardware telah diverifikasi.

### 9.3 Jembatan ke compiler secara konseptual

Bayangkan sebuah compiler ingin menyederhanakan program yang secara matematis menghitung 5n+0. Pada bilangan real eksak, identitas penjumlahan memberi 5n+0=5n.

Bila program memakai operasi aritmetika komputer, apakah transformasi tersebut aman? Kita harus memeriksa kontrak bahasa atau IR (intermediate representation, representasi perantara program). Jenis nilai dan aturan semantik bisa memengaruhi jawabannya. Sebagai contoh, signed zero pada floating point dan pembulatan pada operasi lain memerlukan perhatian khusus.

Bahasa C/C++, LLVM IR, dan shader memiliki aturan berbeda. Kita tidak akan mengklaim suatu transformasi kode aman hanya berdasarkan identitas real. Kita akan menurunkan syaratnya dari spesifikasi yang bersangkutan pada jilid compiler.

Ini penting: kekuatan matematika bukan memberikan izin untuk menyederhanakan apa pun, melainkan memberikan **cara menentukan kapan penyederhanaan sah**.

## 10. Laboratorium tanpa kode: anggaran memori

Kamu merancang sistem yang perlu menyimpan data objek. Kita buat model ideal:

- Setiap objek memiliki 24 byte data posisi dan orientasi yang disederhanakan.
- Setiap objek memiliki 16 byte data tambahan.
- Ada header tetap sebesar 128 byte.
- Jumlah objek disebut n, bilangan cacah.

Byte adalah satuan penyimpanan digital. Definisi representasi data riil, bit, alignment, dan padding akan kita pelajari dalam jilid C. Angka dalam contoh ini sengaja merupakan model ideal, bukan klaim ukuran struct yang sebenarnya.

Rumus awal:

```math
M=128+24n+16n.
```

Dengan distribusi terbalik:

```math
M=128+(24+16)n=128+40n.
```

Sekarang anggap kita menambahkan fitur yang membutuhkan 8 byte per objek, sekaligus mengurangi 4 byte dari blok tambahan. Model baru:

```math
M'=128+24n+16n+8n-4n.
```

Kelompokkan seluruh suku yang memiliki faktor n:

```math
M'=128+(24+16+8-4)n=128+44n.
```

Selisih M'−M:

```math
\begin{aligned}
M'-M&=(128+44n)-(128+40n)\\
&=128+44n-128-40n\\
&=4n.
\end{aligned}
```

Header tetap saling meniadakan karena lawan aditif. Perubahan bersih adalah tambahan empat byte per objek.

| n | M sebelum (byte) | M' sesudah (byte) | Selisih (byte) |
|---:|---:|---:|---:|
| 0 | 128 | 128 | 0 |
| 1 | 168 | 172 | 4 |
| 12 | 608 | 656 | 48 |
| 100 | 4128 | 4528 | 400 |

Di sini kita mempertahankan satuan byte. Koefisien 24 dan 16 memiliki penafsiran byte per objek, sehingga ketika dikalikan jumlah objek, hasilnya byte.

Model ini mengasumsikan setiap objek berukuran sama, tidak ada fragmentasi memori, tidak ada padding tambahan, dan header hanya dihitung sekali. Jika kita benar-benar mengimplementasikan struct atau allocator, hipotesis model harus diuji terhadap layout dan pengukuran yang tepat. Jika hasil program berbeda, pertanyaan pertama adalah apakah modelnya sesuai implementasi, bukan apakah distributivitas gagal.

## 11. Latihan bertingkat

Jangan baca kunci sebelum mencoba. Pada soal bertanda **alasan**, sebutkan hukum yang digunakan.

### A. Hukum dasar

1. Beri nama hukum yang membenarkan 19+z=z+19.
2. Beri nama hukum untuk 2(3a)=(2·3)a.
3. Apakah pengurangan komutatif? Berikan contoh penyangkal lain dari contoh dalam materi.
4. Apakah pembagian asosiatif? Berikan contoh dengan ketiga penyebut yang diperlukan tidak nol.
5. Bilangan apakah yang menjadi identitas penjumlahan dan identitas perkalian? Mengapa keduanya berbeda?
6. Temukan invers aditif dan invers multiplikatif dari −7.
7. Mengapa bilangan bulat tidak tertutup terhadap pembagian? Beri contoh.
8. Jika −a=−5, tentukan a dengan menggunakan lawan dari lawan bilangan.

### B. Ekspansi dan penyederhanaan

9. Sederhanakan (6x)(−3y).
10. Sederhanakan 9x−4x+11−16.
11. Sederhanakan −(2y−9).
12. Kembangkan −5(3t+4).
13. Sederhanakan 3(2z−1)−4(z+2)+6.
14. Sederhanakan 2(a−3)+4(2−a).
15. Kembangkan (m+5)(m+1).
16. Kembangkan (2x−3)².
17. Kembangkan (p+7)(p−7) dan jelaskan suku yang saling meniadakan.
18. Faktorkan 15u²+10u dengan faktor 5u.
19. Faktorkan 8x²−18 dengan mengambil faktor numerik 2, kemudian gunakan selisih dua kuadrat bila bisa.
20. Jelaskan mengapa 4x+4x² tidak sama dengan 8x² secara umum.

### C. Alasan, sign rules, dan pembatalan

21. Jelaskan tanpa menghafal aturan tanda mengapa −(−a)=a.
22. Buktikan hukum pembatalan penjumlahan dari b+k=c+k.
23. Buktikan bahwa (−a)b=−ab dengan menunjukkan jumlah yang cocok bernilai nol.
24. Apakah ab=ac cukup untuk menyimpulkan b=c? Berikan syarat dan kontra-contoh.
25. Jika xy=0 dan x≠0, jelaskan mengapa y harus nol.
26. Sederhanakan 6t(t−4)/t; nyatakan domain asal.
27. Tunjukkan hasil yang benar dari (3x+6)/x untuk x≠0.
28. Apakah 0/0=1 karena a/a=1? Gunakan definisi invers untuk menjawab.

### D. Aplikasi

29. Sebuah model memiliki biaya tetap 500 unit, dan dua jenis data yang masing-masing membutuhkan 20n dan 35n unit. Sederhanakan model dan hitung untuk 8 objek.
30. Dalam model 128+40n, pengaruh fitur baru adalah menambah 12n dan mengurangi 7n. Tuliskan model baru dan selisih untuk n=64.
31. Suatu eksperimen menemukan dua output program berbeda setelah pengelompokan floating point diubah. Apakah ini menyangkal sifat asosiatif penjumlahan bilangan real? Jelaskan.
32. Seorang teman menyatakan (a+b)^2=a²+b². Temukan sebuah contoh penyangkal dan turunkan bentuk yang benar tanpa menghafal rumus.

## 12. Pembahasan latihan

1. Komutativitas penjumlahan: pertukaran kedua operand.
2. Asosiativitas perkalian: urutan 2,3,a sama; kelompok berubah.
3. Tidak. Misalnya 8−1=7, sedangkan 1−8=−7.
4. Tidak. (18/3)/2=3, sedangkan 18/(3/2)=12. Semua pembagian sah.
5. Nol untuk tambah, satu untuk kali. Menambah 0 atau mengalikan dengan 1 menjaga nilai asal; menambah 1 atau mengalikan 0 tidak demikian secara umum.
6. Invers aditif 7; invers multiplikatif −1/7.
7. Misalnya 3/2 bukan bilangan bulat.
8. a=−(−5)=5; ambil lawan aditif kedua sisi.
9. (6·−3)xy=−18xy.
10. (9−4)x+(11−16)=5x−5.
11. −2y+9, distribusi dengan faktor −1.
12. −15t−20.
13. 6z−3−4z−8+6=2z−5.
14. 2a−6+8−4a=−2a+2.
15. m²+5m+m+5=m²+6m+5.
16. (2x−3)(2x−3)=4x²−6x−6x+9=4x²−12x+9.
17. p²−7p+7p−49=p²−49. Suku −7p dan +7p merupakan invers aditif.
18. 5u(3u+2); ekspansi kembali memberi 15u²+10u.
19. 8x²−18=2(4x²−9)=2(2x−3)(2x+3). Gunakan (A−B)(A+B)=A²−B² dengan A=2x dan B=3.
20. x dan x² merupakan bagian variabel berbeda. Pada x=2, sisi pertama 8+16=24; 8x²=32. Bentuk faktor yang sah ialah 4x(1+x).
21. (−a)+a=0, sehingga a adalah invers aditif dari −a. Keunikan invers memberi −(−a)=a.
22. Tambahkan −k di kedua sisi. Dengan asosiativitas dan invers, b+(k−k)=c+(k−k), sehingga b=c.
23. ab+(−a)b=[a+(−a)]b=0b=0. Oleh keunikan invers aditif, (−a)b=−ab.
24. Syarat a≠0. Jika a=0, b=3 dan c=4 memberi 0=0 tetapi b dan c berbeda.
25. Kalikan kedua sisi dengan 1/x. Hasil y=(1/x)0=0.
26. 6(t−4), dengan domain t real kecuali 0.
27. 3+6/x, dengan x≠0. Distribusikan 1/x pada kedua suku pembilang.
28. Tidak. a/a=1 membutuhkan a≠0. Tidak ada r real yang memenuhi 0r=1, jadi nol tidak mempunyai invers perkalian.
29. 500+(20+35)n=500+55n. Pada n=8, 500+440=940 unit.
30. Model baru 128+45n. Selisih 5n; pada n=64 selisih 320 byte.
31. Tidak. Sifat real menyangkut operasi eksak. Pembulatan atau kontrak representasi komputer merupakan bagian sistem lain; kita perlu meneliti kondisi dan semantiknya secara terpisah.
32. Contoh a=b=1: sisi kiri 4 dan sisi kanan 2. Dengan distribusi, (a+b)(a+b)=a²+ab+ba+b²=a²+2ab+b² karena perkalian real komutatif.

## 13. Evaluasi penguasaan

Pertanyaan berikut sengaja tidak disertai jawaban dalam bagian ini. Kerjakan tanpa menyalin pembahasan sebelumnya; tulis alasan setiap langkah.

1. Definisikan komutativitas dan asosiativitas, lalu buat satu noncontoh untuk masing-masing sifat. Mengapa satu contoh numerik yang benar tidak membuktikan sifat umum?
2. Turunkan 0a=0 dari sifat operasi dasar; nyatakan hukum yang digunakan, bukan “sudah diketahui”.
3. Buktikan (−x)(−y)=xy menggunakan invers aditif dan distributivitas.
4. Sederhanakan 5(3p−2)−3(p+4)+2, lalu verifikasi dengan p=−2.
5. Turunkan ekspansi (3x+4)² dan gunakan hasilnya untuk menemukan kesalahan jika seseorang menulis 9x²+16.
6. Faktorkan 18v²−12v, lalu terangkan mengapa langkah ini sah bahkan saat v=0. Jelaskan mengapa membagi persamaan dengan v umumnya berbeda.
7. Sederhanakan (8n²−4n)/n sambil menyatakan domain asal dan membandingkannya dengan domain ekspresi hasil tanpa pembatasan.
8. Sebuah sistem menyimpan 64 byte data tetap dan 14n+22n byte data objek. Fitur optimisasi menghapus 6n byte tetapi menambah 2n byte metadata. Bentuk dua model, turunkan selisih, hitung untuk 120 objek dan sebutkan asumsi.
9. Bayangkan suatu operasi abstrak memenuhi asosiativitas tetapi tidak komutativitas. Apakah kamu boleh mengubah kurung? Apakah kamu boleh menukar operand? Jelaskan tanpa mengasumsikan operasi tersebut adalah penjumlahan real.
10. Jelaskan perbedaan antara definisi, sifat dasar yang diterima, teorema turunan, dan tes numerik. Berikan satu contoh dari bagian ini untuk masing-masing.

Target: minimal 8 dari 10 soal benar, termasuk soal 2, 6 dan 7. Jika salah pada syarat pembatalan, ulangi contoh 0a=0, invers perkalian, dan domain sebelum masuk persamaan linear. Jika perhitungan benar tetapi alasan kabur, berarti pemahaman konseptual belum benar-benar dikuasai; ulangi dengan contoh baru.

## 14. Ringkasan hukum

Untuk a,b,c real:

| Hukum | Bentuk dan syarat |
|---|---|
| Komutatif | a+b=b+a; ab=ba |
| Asosiatif | (a+b)+c=a+(b+c); (ab)c=a(bc) |
| Distributif | a(b+c)=ab+ac |
| Identitas | a+0=a; a·1=a |
| Invers aditif | a+(−a)=0 |
| Invers multiplikatif | a(1/a)=1 jika a≠0 |
| Pembatalan penjumlahan | a+b=a+c ⇒ b=c |
| Pembatalan perkalian | ab=ac dan a≠0 ⇒ b=c |
| Hasil kali nol | ab=0 ⇒ a=0 atau b=0 |

Perhatikan hierarki pengetahuan: beberapa hukum adalah dasar yang kita nyatakan, sedangkan pembatalan, hasil kali nol, dan tanda hasil kali telah kita turunkan. Ini cara kita menjaga penalaran tetap transparan.

## 15. Catatan akhir dan jembatan ke Bab 1.3

Aljabar bukan permainan memindahkan simbol. Kita memperlakukan ekspresi sebagai representasi, menyatakan hukum yang menjaga nilai, dan membuktikan transformasi berdasarkan hukum tersebut. Distributivitas membuat ekspansi dan faktorisasi mungkin. Identitas dan invers memberi dasar pembatalan. Domain menentukan kapan invers perkalian ada.

Di bagian berikutnya kita memakai semua perangkat ini untuk menyelesaikan persamaan linear. Fokusnya bukan menghafal “pindah ruas ganti tanda”, melainkan membangun algoritma yang mempertahankan himpunan solusi langkah demi langkah. Kita akan menangani kasus koefisien nol, persamaan dengan pecahan, persamaan yang tidak memiliki solusi, identitas, model cerita dan verifikasi hasil.

## Referensi dan catatan editorial

- Serge Lang, *Basic Mathematics*, Addison-Wesley, 1971, Bab 1 §2–§3, hlm. 8–18 (halaman PDF 24–34 pada edisi pindaian yang diperiksa). Panduan ruang lingkup: aturan operasi, konsekuensi dari invers dan distributivitas, serta bukti tanda negatif. Lang juga membedakan asumsi dasar dan identitas yang diturunkan darinya.
- Wade Ellis dan Denny Burzynski, *Elementary Algebra*, Connexions, 2010, §2.4 hlm. 63–68 (halaman PDF 71–76), tentang closure, hukum operasi, identitas, dan invers. Bagian §4.5–4.7 relevan sebagai bacaan lanjutan ketika mengembangkan polinomial; naskah ini memakai contoh dan latihan sendiri.
- [MacTutor, riwayat François-Joseph Servois](https://mathshistory.st-andrews.ac.uk/Biographies/Servois/) dan [sejarah terminologi matematika](https://mathshistory.st-andrews.ac.uk/Miller/mathword/), khususnya komutatif/distributif, untuk konteks perkembangan istilah.
- Etimologi leksikal lain dituliskan sebagai akar kata dan makna asal; penyebutan orang atau tahun pemakaian istilah diberikan hanya ketika dapat didukung sumber sejarah. Definisi teknis dan derivasi tidak bergantung pada asal kata.

Naskah Math-Machine merupakan buku ajar orisinal; contoh, pembuktian yang dipaparkan dengan urutan pedagogis ini, latihan dan penerapan engineering ditulis untuk pembelajaran, bukan salinan dari buku referensi.



## Audit perluasan R1 §1.2 — Pembuktian memakai hanya penjumlahan

R1 Bab 1 §2 hlm.8–14 sampai heading §3 (PDF 24–30), termasuk 23 latihan, dibaca utuh. Bab ini sudah mengembangkan aturan umum dan pembuktian melalui multiplikasi (−1); pendekatan sumber juga dapat dibuktikan **tanpa perkalian**, sehingga kita sengaja menulis deduksi minimal ini. Ini menjaga urutan logis jika perkalian belum tersedia.

Mulai aksioma addition: closure, associativity (a+b)+c=a+(b+c), commutativity a+b=b+a, N1 identitas 0 dan N2 lawan. Asumsikan juga dua integer positif dijumlahkan menghasilkan positif, fakta sesuai model bilangan positif. Tidak menurunkan positivity dari commutativity/asociativity saja.

N3. Jika a+b=0, maka tambahkan (−a) di kedua ruas: (−a)+(a+b)=(−a)+0 ⇒ ((−a)+a)+b=−a ⇒ b=−a. Dengan menukar a,b, diperoleh a=−b. Jadi additive inverse tunggal. N4: dari a+(−a)=0, N3 memberi a=−(−a) untuk setiap a, tidak mengharuskan a positive. Jika unary minus diterapkan k kali, N4 pasangan berurutan saling membatalkan; k genap hasil a, k ganjil −a (k nonnegative integer).

Subtraction didefinisikan a−b=a+(−b). Maka

```math
(a+b)+((-a)+(-b))=(a+(-a))+(b+(-b))=0+0=0.
```

N3 applied to a+b dan (−a)+(−b) memberi N5:

```math
-(a+b)=(-a)+(-b)=-a-b.
```

Perluasan ke tiga: −(a+b+c)=−((a+b)+c)=−(a+b)−c=−a−b−c. Untuk minus:

```math
-(a-b)=-(a+(-b))=-a+(-(-b))=-a+b=b-a.
```

Demikian pula, $-(a-b-c)=-a+b+c$. Penurunan ini hanya menggunakan N1–N5 dan aturan penjumlahan, bukan sifat distributif terhadap perkalian atau perkalian dengan $-1$.

Jika $a,b$ negatif, ada bilangan positif $m,n$ sehingga $a=-m$ dan $b=-n$.

Menurut N5,

$a+b=-m-n=-(m+n).$

Jumlah $m+n$ positif, sehingga lawannya negatif. Kepositifan jumlah dua bilangan bulat positif adalah dasar dari aturan urutan, bukan kesimpulan yang diperoleh hanya dari beberapa contoh.

Jika tandanya berbeda, hasil tidak selalu positif atau negatif. Bandingkan nilai mutlaknya:

- $8+(-10)=-2$.
- $10+(-8)=2$.
- $8+(-8)=0$.

Susun ulang suku bertanda dengan mengubah pengurangan menjadi penjumlahan lawan.

$(a-b)+(c-d)=a+(-b)+c+(-d).$

Kini kita boleh menukar dan mengelompokkan keempat suku melalui sifat asosiatif dan komutatif penjumlahan. Beberapa bentuk ekuivalennya ialah:

- $(a+c)-(b+d)$
- $(a-d)+(c-b)$
- $-(b+d)+(a+c)$
- $-(b+d)-(-a-c)$

Untuk pengurangan bertingkat, ubah tanda setiap suku yang ada di dalam kurung kedua, lalu susun ulang.

$(x-y)-(z-w)=x-y-z+w$

$=(x+w)-y-z=(x-z)+(w-y).$

Tanda negatif melekat pada setiap operand yang telah diubah menjadi suku penjumlahan. Ini bukan sifat komutatif pengurangan. Pada R1 hlm. 13 latihan 9, hasil pengelompokan menggunakan $x+w$, sesuai pemeriksaan visual.

Untuk menyelesaikan $a+b=c$, tambahkan lawan $b$ pada kedua ruas untuk memperoleh $a=c-b$. Jika kita menambah lawan $a$, kita memperoleh $b=c-a$.

Dengan cara serupa, dari $a-b=c$ diperoleh $a=c+b$ dan $b=a-c$.

**Pencoretan pada penjumlahan.** Jika $a+b=a+c$, tambahkan lawan $a$ pada kedua ruas.

$(-a)+(a+b)=(-a)+(a+c)$

$b=c.$

Jika $a+b=a$, tulis $a=a+0$. Dengan pencoretan, diperoleh $b=0$. Pencoretan penjumlahan ini tidak memerlukan $a\ne0$, berbeda dari pencoretan perkalian.

### Latihan derivasi tambahan (orisinal)

Berikan alasan tiap perubahan tanda atau pengelompokan.
1. (u+v)+(w+t)=(u+t)+(v+w).
2. (u+v)+(w+t)=(u+w)+(v+t).
3. (u−v)+(w−t)=(u+w)+(−v−t).
4. (u−v)+(w−t)=(u+w)−(v+t).
5. (u−v)+(w−t)=(u−t)+(w−v).
6. (u−v)+(w−t)=−(v+t)+(u+w).
7. (u−v)+(w−t)=−(v+t)−(−u−w).
8. ((p+q)+r)+s=(p+r)+(q+s).
9. (p−q)−(r−s)=(p+s)−q−r.
10. (p−q)−(r−s)=(p−r)+(s−q).
11. −(k+l+m+n)=−k−l−m−n.
12. −(k−l−m+n)=−k+l+m−n.
13. −(u−v)=v−u.
14. −8+x=11.
15. 3−x=−5.
16. x−9=−15.
17. −x+12=−4.
18. −7−x=−19.
19. −9+x=−4.
20. 13−x=13.
21. −11−x=3.
22. Jika a+b=a+c, buktikan b=c tanpa syarat a nonzero.
23. Jika a+b=a, b=0.
24. Buktikan a−b=0 iff a=b.
25. Buktikan jika a,b negatif maka a+b negatif tanpa contoh numerik.
26. Kelompok nested: −[(u−v)−(w+t)].
27. Kelompok nested: (u+v)−[w−(t−u)].
28. Jika x−y=8 dan y−z=−3, hitung x−z (gunakan only addition).

**Pembahasan latihan 1–21**

- Nomor 1–2: gunakan sifat asosiatif untuk menulis daftar empat suku u,v,w,t. Tukarkan posisi suku dengan sifat komutatif sesuai bentuk tujuan; sesudah itu kelompokkan kembali.
- Nomor 3: daftar suku bertanda adalah $u,-v,w,-t$. Susun u dan w terlebih dahulu.
- Nomor 4: N5 memberi $-v-t=-(v+t)$.
- Nomor 5: kelompokkan kembali suku $u,-t,w,-v$.
- Nomor 6: gunakan N5 untuk mengubah pasangan suku negatif, kemudian susun ulang.
- Nomor 7: $-(-u-w)=u+w$ menggunakan N4, N5 dan sifat komutatif.
- Nomor 8: hilangkan pengelompokan sementara dengan sifat asosiatif, tukarkan q dan r menggunakan sifat komutatif, lalu kelompokkan lagi.
- Nomor 9–10: N5 memberi lawan bentuk luar $-r+s$; setelah itu susun dan kelompokkan suku.
- Nomor 11: terapkan N5 berulang kali. Bab 14.1 membahas bagaimana membuktikan pola ini dengan induksi.
- Nomor 12: gunakan N5 pada urutan suku bertanda dan N4 pada $-l,-m$.
- Nomor 13: gunakan N5, N4, lalu sifat komutatif.
- Jawaban 14–21 berturut-turut: 19, 8, −6, 16, 12, 5, 0, −14.

**Pembahasan latihan 22–28**

Untuk setiap persamaan, tambahkan lawan konstanta pada kedua ruas. Jika koefisien variabel adalah −1, gunakan sifat lawan pada kedua ruas.

- 22. Tambahkan $-a$ pada kedua ruas.
- 23. Tulis $a=a+0$, lalu gunakan hukum pembatalan.
- 24. Dari $a+(-b)=0$, N3 dan N4 memberi $a=b$. Sebaliknya, jika $a=b$, maka $a+(-a)=0$.
- 25. Tulis $a=-m,b=-n$ dengan m,n positif. Maka $a+b=-(m+n)<0$.
- 26. Distribusikan lawan dengan N5 untuk memperoleh $-u+v+w+t$.
- 27. Susun $u+v-w+t-u=v-w+t$ setelah u dan lawannya saling meniadakan.
- 28. $(x-y)+(y-z)=x-z=8-3=5$.

