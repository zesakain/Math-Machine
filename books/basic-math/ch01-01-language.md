# Bab 1.1 — Bahasa dan struktur aljabar

*From Mathematics to Machine & Graphics — Jilid I, Bab 1, Bagian 1 dari 3*

**Edisi mendalam.** Naskah orisinal Math-Machine. Bagian ini membahas bahasa dan objek aljabar. Bagian 2 akan membahas hukum operasi dan pembuktian ekuivalensi; Bagian 3 akan membahas penyelesaian persamaan linear, model, dan evaluasi bab utuh.

# Pendahuluan: Mengapa kita membutuhkan aljabar?

Misalkan setiap kali kamu menambahkan satu objek dekoratif ke dunia game, jumlah geometri yang harus disimpan bertambah. Kamu tahu bahwa satu objek menyumbang 120 segitiga. Bila ada 3 objek, jumlahnya 360 segitiga. Bila ada 8 objek, jumlahnya 960. Apa yang akan kamu lakukan jika jumlah objek dapat berubah setiap frame?

Kamu bisa membuat daftar tak berujung yang memasangkan setiap jumlah objek dengan jumlah segitiga. Tetapi kamu tidak perlu melakukan itu. Semua kasus memiliki satu hubungan: jumlah segitiga adalah 120 kali jumlah objek.

Berilah nama n untuk jumlah objek, dan T untuk jumlah segitiga dekoratif. Dalam notasi matematika kita menulis:

```math
T=120n
```

Sekarang satu hubungan mewakili semua nilai n yang kita izinkan. Kita tidak lagi hanya mengerjakan tiga kali seratus dua puluh atau delapan kali seratus dua puluh. Kita bisa bertanya:

- Jika jumlah objek adalah 15, berapa jumlah segitiga?
- Jika anggaran geometri adalah 2400 segitiga, berapa banyak objek maksimum?
- Jika semua objek sudah berada di dunia, lalu kita menambahkan empat lagi, berapa selisih jumlah segitiga?
- Apakah mengganti angka 120 dengan angka yang lebih kecil selalu mengurangi jumlah segitiga? Apa yang terjadi jika n nol?

Mari simpan dulu pertanyaan itu. Dalam bab ini kamu akan belajar perangkat intelektual untuk menjawabnya. Bukan secara spesifik untuk segitiga, melainkan untuk keluarga persoalan yang memiliki hubungan sejenis.

## 1.1 Tujuan pembelajaran dan prasyarat

Pada akhir bagian ini, kamu harus dapat:

1. membedakan objek matematika dari tulisan yang merepresentasikannya;
2. membedakan bilangan, tanda, variabel, nilai, konstanta, dan parameter;
3. membaca ekspresi yang mengandung kurung dan perintah operasi secara struktural;
4. membedakan suku dari faktor serta menjelaskan koefisien;
5. mengevaluasi ekspresi dengan substitusi sah;
6. membedakan ekspresi, persamaan, dan identitas;
7. menyatakan mengapa kesamaan hasil pada satu contoh tidak cukup untuk menyatakan dua ekspresi ekuivalen.

Prasyarat: [Bab 0.1 — bilangan bulat](ch00-01-numbers.md), diikuti bagian fondasi 0.2–0.3 untuk perkalian, pembagian, pecahan dan desimal. Kamu perlu mengenali operasi tambah, kurang, kali, bagi, pecahan sederhana, dan bilangan negatif. Bila belum lancar, tidak masalah: kotak remedial dan contoh dalam bab ini akan menunjukkan kembali bagian yang dipakai. Belum diperlukan koordinat dua dimensi, kalkulus, bahasa C, atau pengetahuan compiler.

**Tes prasyarat singkat.** Kerjakan tanpa kalkulator. (a) 7 + (−4); (b) 3 × 8; (c) 20 ÷ 5; (d) 1/2 + 1/4. Hasilnya masing-masing 3, 24, 4, dan 3/4. Jika ada satu yang belum dipahami, tanyakan alasannya dan gunakan latihan remedial di bagian operasi berikutnya. Ini pemeriksaan awal, bukan ujian kelulusan.

# 1.2 Objek dan representasi

*Kredit akademik bagian ini:* [R1, Foreword hlm. ix–xii](../../REFERENCES.md#r1), tentang penalaran dari dasar dan hubungan aplikasi; contoh representasi adalah pengembangan orisinal.

## Kartu istilah — bilangan, numeralia, simbol, representasi, abstraksi

- **Bilangan (number):** objek matematika yang dapat menyatakan jumlah, ukuran, atau posisi; kata *number* sampai ke bahasa Inggris melalui bahasa Prancis dan Latin *numerus*. Bilangan tiga bukan bantalan fisik di meja dan bukan tinta berbentuk “3”. Kita bisa menyatakan jumlah tiga benda berbeda dengan bilangan yang sama.
- **Numeralia atau lambang bilangan (numeral):** tulisan yang menyatakan bilangan. Berasal dari keluarga kata Latin *numerus*; “3”, “III”, dan “tiga” adalah representasi berbeda dari bilangan yang sama dalam konteks ini.
- **Simbol (symbol):** tanda yang dipakai untuk menyatakan sesuatu; terkait kata Yunani *symbolon*, tanda atau pengenal. Simbol belum bermakna tanpa kesepakatan penafsiran.
- **Representasi (representation):** cara menyatakan objek dalam bentuk yang dapat kita gunakan. Kata ini berhubungan dengan *represent*, menghadirkan atau menyatakan kembali. Representasi 1/2 dan 0,5 menunjuk nilai yang sama tetapi mempunyai bentuk berbeda.
- **Abstraksi (abstraction):** berasal dari Latin *abstrahere*, dengan gagasan menarik atau memisahkan sesuatu. Dalam matematika, kita mengambil sifat relevan dari berbagai objek sambil mengabaikan detail yang tidak diperlukan. Abstraksi bukan berarti kabur; ia justru membatasi apa yang sedang kita bahas.

Bayangkan tiga buah apel, tiga lampu, dan tiga karakter. Tidak ada kesamaan material, bentuk, atau tujuan di antara benda-benda itu. Tetapi jika kita hanya tertarik pada jumlah, ketiganya memiliki sifat yang sama: banyaknya adalah tiga.

Di sini kita melakukan abstraksi. Kita tidak mengatakan apel identik dengan lampu. Kita hanya mengatakan jumlahnya sama. Kita mengambil satu aspek tertentu dari situasi dan menanggalkan aspek lain.

Inilah mengapa matematika dapat digunakan pada banyak bidang. Operasi 3 + 2 tidak memerlukan benda yang sama, selama penafsiran jumlahnya sesuai. Tiga apel ditambah dua apel menjadi lima apel. Tiga apel ditambah dua lampu menjadi lima benda, tetapi bukan lima apel. Kita perlu mengatakan jenis objek yang sedang dihitung.

Konsep ini penting bagi engineer. Tiga meter ditambah dua meter menjadi lima meter. Tiga meter ditambah dua detik tidak menghasilkan “lima meter”. Walaupun tulisannya menggunakan angka, objek dengan satuan berbeda tidak otomatis dapat dijumlahkan.

## Perbedaan antara nama dan objek

Tulislah empat bentuk berikut:

```math
4,\qquad 2+2,\qquad 8/2,\qquad 3+1
```

Empat bentuknya berbeda. Nilai matematis masing-masing adalah bilangan 4. Bila kita hanya tertarik pada nilai, bentuknya bisa saling menggantikan tanpa mengubah hasil perhitungan.

Namun bentuknya tetap penting. Misalnya kita ingin mengetahui apakah suatu tulisan memuat pembagian. “8/2” memuat pembagian; “4” tidak. Jadi pertanyaan tentang bentuk berbeda dari pertanyaan tentang nilai.

Ini akan muncul kembali ketika kita membuat compiler: ada perbedaan antara struktur teks program dan makna programnya. Untuk sekarang, jangan menghafal tahap-tahap compiler. Ingat satu ide ini: **dua representasi yang berbeda dapat memiliki makna yang sama**.

## Bagaimana kita mengetahui dua bentuk itu sama?

Kita dapat menggunakan arti penjumlahan dan pembagian yang sudah ditetapkan di dalam sistem bilangan. Dari definisi operasi, 2 + 2 menghasilkan 4 dan pembagian 8 dengan 2 juga menghasilkan 4. Kita tidak memerlukan observasi tentang dunia fisik untuk membuktikan kesamaan itu.

Tetapi kalimat “adegan game memiliki 4 karakter” berbeda. Itu adalah klaim tentang keadaan dunia game. Kita harus memeriksa state yang sebenarnya. Matematika memberi cara menalar jumlah; ia tidak dengan sendirinya memberi tahu berapa banyak karakter yang ada.

Pisahkan sejak sekarang:

- Klaim matematis: 2 + 2 = 4.
- Klaim observasi: empat karakter benar-benar ada dalam suatu adegan.
- Asumsi pemodelan: masing-masing objek dekoratif terdiri dari 120 segitiga.

Jika model matematis menghasilkan angka yang salah karena asumsi tentang objek salah, bukan berarti hukum penjumlahannya salah.

### Latihan pikir 1

Apakah tanda “1”, “I” (angka Romawi), dan “satu” merupakan tiga bilangan berbeda? Tidak. Pada penafsiran normal yang disebutkan, ketiganya menyatakan bilangan yang sama. Tetapi tiga tulisan itu merupakan tiga representasi berbeda. Mengubah tulisan belum tentu mengubah objek yang ditulis.

# 1.3 Dari satu nilai ke keluarga nilai

*Kredit akademik:* [R2, §4.2–4.3, hlm. 198–210](../../REFERENCES.md#r2), dari hubungan simbol, nilai, dan evaluasi. Pembahasan parameter/domain dan konteks engineering dikembangkan di naskah ini.

## Kartu istilah — variabel, konstanta, unknown, parameter, nilai, domain

**Variabel (variable).** Berasal dari Latin *variābilis*, sesuatu yang dapat berubah, berhubungan dengan *variāre*. [Merriam-Webster](https://www.merriam-webster.com/dictionary/variable). Pada aljabar, simbol seperti x dapat mewakili salah satu nilai dari kumpulan yang diizinkan. “Dapat berubah” bukan berarti ia harus bergerak terhadap waktu. Ia bisa mewakili satu bilangan yang belum diketahui.

**Konstanta (constant).** Berasal dari Latin *constare*, berdiri teguh atau tetap. [Merriam-Webster](https://www.merriam-webster.com/dictionary/constant). Konstanta adalah kuantitas yang diperlakukan tetap selama pembahasan tertentu. Angka 5 jelas tetap. Huruf c juga dapat menjadi konstanta jika kita telah menetapkan c = 5.

**Besaran yang tidak diketahui (unknown).** Istilah Inggris merupakan negasi “known”, yang diketahui. Unknown adalah peran simbol yang nilainya ingin kita temukan dengan syarat tertentu. Simbol x dalam x + 4 = 10 merupakan unknown.

**Parameter (parameter).** Unsur *para-* berkaitan dengan “di samping” dan *metron* dengan ukuran dalam bahasa Yunani; arti teknis modern adalah nilai yang mengatur suatu keluarga ekspresi atau model. Parameter boleh berubah antar kasus, tetapi diperlakukan tetap ketika satu kasus sedang dibahas. Makna matematis ini tidak selalu identik dengan parameter fungsi di pemrograman.

**Nilai (value).** Berhubungan dengan Latin *valere*, mempunyai kekuatan atau nilai. Dalam bab ini nilai adalah objek hasil penafsiran suatu simbol atau ekspresi; bukan besaran kebermanfaatan ekonomi.

**Domain.** Kata domain berhubungan dengan gagasan wilayah kekuasaan, melalui Prancis/Latin *dominium*. Domain suatu ekspresi adalah kumpulan nilai yang diizinkan untuk masuk sehingga semua operasi yang dinyatakan mempunyai makna; definisi fungsi yang lebih formal dipelajari dalam Bab 5. Domain bukan nama folder atau alamat internet dalam konteks matematika.

## Variabel bukan kotak ajaib yang berubah sesuka hati

Perhatikan pernyataan berikut.

```math
x+7=12
```

Mari kita artikan x sebagai bilangan real yang belum diketahui. Persamaan ini mengatur nilai apa yang mungkin diwakili x. Jika x = 2, sisi kiri bernilai 9 sehingga syarat tidak terpenuhi. Jika x = 5, sisi kiri bernilai 12 sehingga terpenuhi.

Kita tidak boleh memilih nilai berbeda untuk dua kemunculan simbol x dalam persamaan yang sama, kecuali konteks secara eksplisit mengatakan bahwa notasi mewakili objek berbeda.

Contoh:

```math
x+x=8
```

Jika kemunculan pertama x = 3 dan kemunculan kedua x = 5, hasilnya memang 8. Tetapi itu tidak menyelesaikan persamaan tersebut: kamu telah memakai dua nilai berbeda untuk simbol yang sama. Bila ingin menyatakan dua nilai yang independen, tulislah x + y = 8.

Kita belum mencari metode paling cepat menyelesaikan persamaan. Kita sedang menyepakati bagaimana kalimat matematika dibaca.

## Variabel mempunyai beberapa peran

| Situasi | Penulisan | Peran simbol |
|---|---|---|
| Nilai tertentu belum diketahui | x + 7 = 12 | x adalah unknown |
| Keluarga perhitungan | 2n + 1 | n adalah masukan yang dapat dipilih |
| Hubungan dua kuantitas | d = 3t | t dan d saling terkait sesuai model |
| Rumus dengan faktor tetap | d = vt, v ditetapkan 3 | t berubah, v parameter tetap |
| Klaim umum | a + b = b + a | a dan b mewakili sembarang bilangan pada domain yang disepakati |

Huruf tidak menentukan peran. Kita bisa memilih t sebagai unknown, x sebagai konstanta, atau n sebagai parameter. Konvensi nama membantu komunikasi, tetapi definisi menentukan arti.

## Apa yang diizinkan sebagai nilai?

Kembali ke contoh jumlah objek n. Apakah n = 2,5 diizinkan? Biasanya tidak jika kita menghitung objek utuh. Apakah n = −4 diizinkan? Tidak sebagai banyaknya objek fisik. Maka domain yang wajar adalah bilangan cacah: 0, 1, 2, 3, dan seterusnya.

Jika variabel menyatakan jarak relatif terhadap titik asal, −4 justru mungkin: ia dapat menunjukkan lokasi empat meter ke arah yang dinyatakan negatif. Jika variabel menyatakan waktu yang berlalu sejak permainan mulai, waktu negatif biasanya tidak masuk model tersebut.

Angka yang sama dapat masuk dalam model tertentu dan tidak dalam model lain. Kita tidak menentukan domain hanya dari bentuk huruf.

Ekspresi berikut mempunyai batas matematis tambahan:

```math
\frac{12}{x}
```

Jika x = 0, kita harus membagi 12 dengan nol. Pembagian menanyakan bilangan q yang memenuhi 0 × q = 12. Tetapi 0 kali bilangan apa pun adalah 0. Tidak ada q yang memenuhi persamaan itu. Karena itu x = 0 tidak termasuk domain ekspresi tersebut jika kita bekerja dengan bilangan real.

Satu peringatan: kalkulator atau komputer mungkin mengembalikan error, infinity, atau bentuk lain untuk pembagian tertentu tergantung aturan implementasi. Itu tidak mengubah definisi pembagian pada bilangan real yang sedang kita gunakan.

### Contoh lengkap 1 — anggaran segitiga

Jumlah dekorasi n, anggaran 1700 segitiga, dan biaya geometri 120 segitiga per objek. Untuk n = 12:

```math
T=120\times 12=1440
```

Untuk n = 14:

```math
T=120\times14=1680
```

Untuk n = 15:

```math
T=120\times15=1800
```

Empat belas objek muat dalam anggaran; lima belas tidak. Karena setiap penambahan tepat satu objek menambah 120 segitiga, semua jumlah lebih besar dari lima belas juga melewati anggaran. Maksimum adalah 14. Angka 1700/120 kira-kira 14,1667 bukan jumlah objek utuh yang sah. Kita akan belajar aturan pertidaksamaan pada Bab 2; di sini argumen kasus kecil dan pertumbuhan tetap sudah cukup.

Ini contoh pertama mengapa domain merupakan bagian dari persoalan, bukan detail tambahan yang dapat diabaikan.

# 1.4 Ekspresi dan struktur operasinya

*Kredit akademik:* [R2, §4.2.2, hlm. 198](../../REFERENCES.md#r2), definisi ekspresi. Uraian struktur terluar dan pohon operasi adalah tambahan orisinal.

## Kartu istilah — ekspresi, operasi, operand, evaluasi, notasi

**Ekspresi (expression).** Berasal dari keluarga kata *express*, menyatakan atau mengeluarkan makna dalam bentuk tertentu. Dalam aljabar awal, ekspresi adalah bilangan, simbol variabel, atau gabungan bermakna dengan operasi yang dapat dievaluasi pada masukan yang sah. Misalnya 5, x, x + 5, dan 2(x + 5). Suatu ekspresi tidak wajib mempunyai tanda sama dengan.

**Operasi (operation).** Berhubungan dengan Latin *operari*, bekerja. Operasi adalah aturan yang menerima objek masukan lalu menentukan objek keluaran. Penjumlahan dan perkalian adalah dua contoh.

**Operand.** Bentukan teknis dari *operate* dengan akhiran yang menunjuk sesuatu yang dikenai operasi. Pada a + b, a dan b adalah operand penjumlahan. Arti etimologis lengkap lintas bahasa akan ditelusuri lebih jauh pada jilid compiler; arti teknis ini yang kita perlukan sekarang.

**Evaluasi (evaluation).** Dari keluarga kata *value*: menentukan nilai. Dalam konteks ini, evaluasi mengganti variabel dengan nilai yang diperbolehkan lalu menghitung operasi sesuai struktur ekspresi.

**Notasi (notation).** Berhubungan dengan Latin *nota*, tanda. Notasi adalah sistem penulisan yang memungkinkan ide dinyatakan secara ringkas. Tanda kurung dan tanda operasi adalah bagian dari notasi; tidak semua tanda memiliki arti universal.

## Ekspresi tidak sama dengan instruksi yang harus langsung diselesaikan

Bentuk 2x + 3 belum mempunyai satu hasil numerik jika x belum ditetapkan. Tetapi ekspresi ini tetap bermakna: pilih x yang sah, kalikan dengan 2, lalu tambahkan 3.

Jika x = 10, evaluasinya 23. Jika x = 0, evaluasinya 3. Jika x = −4, evaluasinya −5.

Perhatikan dua ekspresi:

```math
2(x+3)\qquad\text{dan}\qquad 2x+3
```

Keduanya memiliki angka 2, x, dan 3. Tetapi pengelompokannya berbeda. Yang pertama berarti kalikan hasil penjumlahan x + 3 dengan 2. Yang kedua berarti kalikan x dengan 2 terlebih dahulu, kemudian tambahkan 3.

Dengan x = 4:

```math
2(4+3)=2(7)=14
```

```math
2(4)+3=8+3=11
```

Kesimpulan: huruf dan angka yang sama tidak menjamin ekspresi menyatakan operasi yang sama. Kita harus membaca hubungan antarbagiannya.

## Membaca dari struktur terluar

Coba baca 4(2x − 1) + 3. Operasi terluar adalah penjumlahan. Di sebelah kiri penjumlahan ada perkalian 4 dengan (2x − 1); di sebelah kanan ada bilangan 3. Di dalam kurung ada pengurangan; di sebelah kiri pengurangan ada perkalian 2 dengan x.

Kita dapat menggambar struktur tersebut.

```text
             TAMBAH
            /      \
         KALI        3
        /    \
       4    KURANG
            /     \
          KALI     1
          /  \
         2    x
```

Semua cabang memiliki makna. Daun terakhir berisi bilangan atau variabel. Cabang yang lebih tinggi menyatakan operasi atas hasil di bawahnya.

Dalam compiler theory, cara mewakili struktur ekspresi seperti ini kelak menjadi dasar pohon sintaks abstrak (abstract syntax tree, AST). Kita belum perlu mempelajari compiler; cukup perhatikan bahwa pengelompokan menentukan apa yang dilakukan terlebih dahulu. Istilah AST akan mendapat definisi formal dan sejarah pada Jilid IX.

Evaluasi untuk x = 5:

1. Mengganti x dengan 5, kita memperoleh 4(2 × 5 − 1) + 3.
2. Di dalam kurung, 2 × 5 = 10.
3. Masih di dalam kurung, 10 − 1 = 9.
4. Perkalian luar: 4 × 9 = 36.
5. Penjumlahan terluar: 36 + 3 = 39.

Tidak ada langkah yang melompati struktur operasi.

## Tanda kurung dan urutan operasi

Tanda kurung memberi tahu bahwa isi kurung harus dianggap satu bagian ekspresi. Tanpa tanda kurung, gunakan konvensi prioritas berikut untuk operasi yang kita kenal:

1. Kurung menentukan kelompok.
2. Pangkat (kali berulang untuk eksponen bulat positif) biasanya lebih kuat daripada perkalian/pembagian.
3. Perkalian dan pembagian berada pada prioritas yang sama; jika tidak ada kelompok lain, baca dari kiri ke kanan.
4. Penjumlahan dan pengurangan juga berada pada prioritas yang sama dan dibaca dari kiri ke kanan.

Prioritas adalah kesepakatan penulisan untuk membuat struktur jelas. Tanda kurung memungkinkan kita mengubah pilihan struktur. Ia bukan hukum yang mengatakan perkalian harus selalu terjadi lebih dahulu dalam semua bentuk.

**Contoh 2.** 18 ÷ 3 × 2. Jika kita memproses 18 ÷ 3 dahulu, hasilnya 6; kemudian 6 × 2 = 12. Membaca 18 ÷ (3 × 2) memberi 3, yaitu ekspresi berbeda.

**Contoh 3.** 7 − 3 − 2. Secara konvensi, (7 − 3) − 2 = 2. Jika kita mengelompokkan 7 − (3 − 2), hasilnya 6.

**Contoh 4.** 2 + 4 × 3 = 2 + 12 = 14. Sedangkan (2 + 4) × 3 = 18.

Kesalahan membaca konvensi bukan karena angka “berbohong”. Kita salah menguraikan struktur yang diwakili tulisan.

# 1.5 Suku, faktor, koefisien, dan eksponen

*Kredit akademik:* [R2, §4.2.3–4.2.14, hlm. 198–202](../../REFERENCES.md#r2), khususnya pembedaan suku dan faktor, koefisien, serta pangkat.

## Kartu istilah — suku, faktor, produk, koefisien, eksponen

- **Suku (term):** dari hubungan kata historis *terminus*, batas. Dalam bentuk penjumlahan aljabar, suku adalah bagian yang dijumlahkan; tanda negatif termasuk dalam nilainya bila pengurangan dipandang sebagai penambahan lawan. Suku ditentukan oleh struktur dan tingkat pengelompokannya.
- **Faktor (factor):** dari keluarga Latin *facere*, membuat; secara teknis, bagian-bagian yang dikalikan untuk membentuk hasil perkalian.
- **Produk (product):** dari akar Latin *producere*, membawa keluar atau menghasilkan; hasil suatu perkalian, bukan hanya produk barang komersial.
- **Koefisien (coefficient):** terbentuk dari gabungan *co-* (bersama) dan unsur terkait *efficient* (menghasilkan atau memengaruhi hasil). Dalam bentuk polinomial, koefisien numerik adalah pengali bilangan untuk suatu bagian variabel; secara lebih luas dapat berupa ekspresi lain yang diperlakukan tetap terhadap variabel yang menjadi fokus. Riwayat pemakaian istilah matematis ditelusuri di [MacTutor](https://mathshistory.st-andrews.ac.uk/Miller/mathword/c/).
- **Eksponen (exponent):** terkait keluarga Latin *exponere*, meletakkan atau menyatakan keluar. Pada pangkat bilangan bulat positif, eksponen menyatakan jumlah faktor berulang dari bilangan yang dipangkatkan. Pangkat nol, negatif, dan pecahan membutuhkan definisi perluasan yang akan kita bangun pada Bab 3.

Sekarang bedakan dua operasi yang sering tercampur.

```math
x+x+x=3x
```

Kiri adalah penjumlahan tiga suku x. Kanan adalah perkalian 3 dengan x. Sebagai penjumlahan berulang, 3x berarti menjumlahkan tiga salinan x.

```math
x\cdot x\cdot x=x^3
```

Kiri adalah perkalian tiga faktor x. Kanan menyatakan pangkat tiga. Jadi 3x tidak sama secara umum dengan x³.

Misalnya x = 2: 3x = 6, sedangkan x³ = 8.

Tetapi pada x = 0 keduanya bernilai 0. Mengapa contoh nol tidak membuktikan keduanya identik? Karena klaim bahwa dua ekspresi sama untuk semua x mensyaratkan kesamaan untuk setiap x yang sah. Kita sudah menemukan satu x yang membedakannya: x = 2. Satu contoh penyangkal sudah cukup untuk menolak klaim universal.

## Menentukan suku

Lihat ekspresi:

```math
6x^2-4xy+9
```

Tulislah pengurangan sebagai penjumlahan nilai negatif:

```math
6x^2+(-4xy)+9
```

Pada tingkat atas, ada tiga suku.

- Suku pertama: 6x².
- Suku kedua: −4xy.
- Suku ketiga: 9.

Mengapa −4xy, bukan 4xy? Karena ekspresi asli mengurangi 4xy. Nilai negatif adalah bagian dari suku sehingga tanda harus dibawa ketika mengelompokkan ulang.

Sebagian faktor masing-masing suku adalah:

| Suku | Salah satu pemecahan menjadi faktor |
|---|---|
| 6x² | 6 × x × x |
| −4xy | (−4) × x × y |
| 9 | 9 × 1 |

Faktorisasi tidak unik: 6 juga 2 × 3, dan 9 juga 3 × 3. Kita tidak bermaksud mencantumkan semua kemungkinan faktor hari ini. Kita ingin mengenali bagian perkalian yang relevan.

Perhatikan ekspresi berikut.

```math
2(x+6)-y
```

Pada tingkat terluar terdapat dua suku: 2(x + 6) dan −y. Di dalam faktor (x + 6), terdapat dua suku lagi, x dan 6. Dengan demikian “berapa suku?” memerlukan kejelasan tentang bagian ekspresi yang ditanyakan.

Setelah kita mengembangkan 2(x + 6) menjadi 2x + 12, bentuk teratas memuat tiga suku; nilai ekspresinya tidak berubah. **Jumlah suku adalah sifat bentuk, bukan nilai semata-mata.**

## Koefisien relatif terhadap fokus

Ekspresi 7ax dapat dibaca sebagai 7 × a × x. Jika kita memilih ax sebagai bagian yang dipelajari, koefisien numeriknya 7. Jika kita mempelajari perubahan terhadap x sambil menganggap a tetap, koefisien x adalah 7a. Jika kita mempelajari a dengan x tetap, koefisien a adalah 7x.

Dalam bentuk 7x² + 4x − 1, bila x adalah variabel utama, koefisien x² adalah 7, koefisien x adalah 4, dan suku konstan adalah −1.

Mengapa kita peduli? Karena informasi koefisien suatu bentuk akan memberi kita cara membaca hubungan. Nanti dalam y = mx + b, angka m akan berkaitan dengan perubahan y per satu perubahan x. Tapi untuk saat ini cukup pahami bahwa pengali menentukan berapa banyak kontribusi dari bagian lain.

## Kesalahan khas: pembatalan suku seperti pembatalan faktor

Misalnya seseorang menulis:

```math
\frac{x+6}{x}=6
```

Ia mengira x di pembilang dapat langsung dibatalkan dengan x di penyebut. Namun x + 6 adalah penjumlahan. x bukan faktor persekutuan seluruh pembilang dalam penulisan tersebut.

Untuk x = 2, bentuk kiri adalah (2 + 6)/2 = 8/2 = 4, bukan 6. Jadi transformasi itu salah.

Pada ekspresi berbeda, (6x)/x, x memang merupakan faktor dari pembilang. Untuk x ≠ 0, kita dapat menggunakan invers perkalian dan memperoleh 6. Namun pengecualian x = 0 tetap ada pada ekspresi asal. Ini akan menjadi pembahasan penting pada bab pecahan aljabar.

> [!CALLOUT] 💡
>
> Jangan membatalkan sesuatu karena bentuknya tampak mirip. Tanyakan dulu apakah objek itu faktor utuh dalam perkalian, apakah inversnya ada, dan apa yang terjadi pada domainnya.

# 1.6 Substitusi: memberikan nilai pada simbol

*Kredit akademik:* [R2, §4.3.3–4.3.5, hlm. 207–209](../../REFERENCES.md#r2), penilaian numerik melalui substitusi; semua soal di sini ditulis ulang secara mandiri.

## Kartu istilah — substitusi dan tanda negatif

**Substitusi (substitution).** Berhubungan dengan Latin *substituere*, menempatkan sesuatu sebagai pengganti. Dalam evaluasi, substitusi berarti menggantikan setiap kemunculan simbol dengan nilai yang telah ditetapkan sesuai penafsirannya. Penggantian tidak boleh berubah-ubah di tengah ekspresi.

Tanda minus mempunyai dua pemakaian yang perlu dibedakan. Dalam 7 − 3, tanda minus menyatakan operasi pengurangan. Dalam −3, tanda minus menyatakan lawan penjumlahan dari 3. Istilah *minus* berasal dari Latin yang berkaitan dengan “kurang” atau “lebih sedikit”. Kurung membantu menentukan apakah tanda negatif melekat pada suatu nilai atau apakah operasi pengurangan dilakukan di tingkat lain.

### Contoh 5 — substitusi dengan nilai negatif

Evaluasi 2x² − 3y + 5 ketika x = −3 dan y = 4.

Langkah 1: ganti semua x dengan (−3), y dengan (4).

```math
2(-3)^2-3(4)+5
```

Langkah 2: kuadrat dari −3 adalah hasil perkalian (−3) dengan (−3), yaitu 9.

```math
2(9)-3(4)+5
```

Langkah 3: hitung kedua perkalian.

```math
18-12+5
```

Langkah 4: hitung operasi tambah/kurang dari kiri ke kanan. 18 − 12 = 6, lalu 6 + 5 = 11.

```math
11
```

Mengapa kita menulis (−3)²? Supaya tanda negatif menjadi bagian dari nilai yang dipangkatkan. Bentuk −3², tanpa kurung, lazimnya berarti −(3²) = −9; bentuk (−3)² memiliki arti berbeda.

### Contoh 6 — dua simbol, nilai yang sama

Evaluasi xy + x ketika x = 2 dan y = 2.

```math
(2)(2)+2=4+2=6
```

Tidak ada larangan bahwa dua variabel berbeda kebetulan memperoleh nilai sama. Simbol berbeda hanya berarti kita tidak memaksakan nilainya sama dalam semua kasus.

### Contoh 7 — mengevaluasi dengan pecahan

Evaluasi (3/2)a − 1/4 ketika a = 1/2.

```math
\frac32\cdot\frac12-\frac14
=\frac34-\frac14
=\frac24=\frac12
```

Alasannya: perkalian pecahan dapat dihitung dengan mengalikan pembilang dan penyebut, lalu pengurangan pecahan dengan penyebut sama dilakukan pada pembilang. Jika aturan pecahan belum lancar, ulangi operasi ini dengan gambar satu persegi yang dibagi menjadi empat bagian. Tiga bagian dikurangi satu bagian menyisakan dua dari empat, yaitu setengah.

### Contoh 8 — kapan substitusi tidak menghasilkan nilai

Evaluasi 5/(x − 2) dengan x = 2.

Setelah substitusi, penyebutnya 2 − 2 = 0. Kita tidak dapat membagi 5 dengan 0 dalam bilangan real. Maka jawaban yang benar bukan 0 atau 5, melainkan **tidak terdefinisi untuk x = 2**.

# 1.7 Tanda sama dengan sebagai hubungan

*Kredit akademik:* [R2, §4.3.2, hlm. 207](../../REFERENCES.md#r2), definisi persamaan. [H2, MacTutor](../../REFERENCES.md#h2) memberi sumber riwayat simbol kesamaan.

## Kartu istilah — kesamaan, persamaan, identitas, ekuivalensi, proposisi

**Kesamaan (equality).** Berkaitan dengan Latin *aequalis*, sama. Dalam matematika, tanda = menyatakan bahwa kedua sisi menunjukkan nilai atau objek yang sama dalam konteks yang ditetapkan. Robert Recorde memperkenalkan notasi itu dalam bukunya tahun 1557; dua garis sejajar dengan panjang sama menggambarkan gagasan kesamaan. [Sejarah simbol](https://mathshistory.st-andrews.ac.uk/Miller/mathsym/relation/).

**Persamaan (equation).** Berhubungan dengan Latin *aequatio*, tindakan menyamakan. Persamaan adalah pernyataan bahwa dua ekspresi mempunyai nilai sama. Persamaan yang mengandung variabel adalah suatu syarat yang dapat terpenuhi atau tidak untuk nilai tertentu. [Riwayat istilah](https://mathshistory.st-andrews.ac.uk/Miller/mathword/e/).

**Identitas (identity).** Akar Latin terkait *idem*, yang sama. Dalam aljabar, identitas merupakan kesamaan yang berlaku untuk seluruh nilai yang diizinkan dalam domain yang sedang dibahas. Contoh: x + 0 = x untuk semua bilangan real.

**Ekuivalensi (equivalence).** Gabungan akar Latin mengenai kesamaan dan nilai (*aequus* dan *valere*). Dalam bagian ini, dua ekspresi ekuivalen bila mereka bermakna sama pada domain yang telah disepakati. Dua persamaan ekuivalen sebagai masalah penyelesaian bila memiliki himpunan solusi yang sama dalam domain tersebut. Ini dua penerapan berbeda dari gagasan kesetaraan.

**Proposisi (proposition).** Berhubungan dengan Latin *proponere*, mengajukan atau meletakkan di hadapan. Dalam logika dasar, sebuah proposisi adalah pernyataan yang mempunyai nilai kebenaran (benar atau salah) setelah konteks atau interpretasinya ditetapkan. Persamaan dengan variabel bebas belum menentukan satu nilai kebenaran sebelum nilai variabel diberikan atau pembatasannya dinyatakan.

Pertama, hilangkan kebiasaan melihat tanda sama dengan sebagai tombol kalkulator. 4 + 3 = 7 dapat dibaca dari kedua arah. 7 = 4 + 3 juga benar. Simbol = tidak berarti “hitung apa yang ada di kiri lalu keluarkan jawaban di kanan”. Ia menyatakan kesamaan.

Sekarang bandingkan:

| Tulisan | Apa yang sedang dilakukan? |
|---|---|
| 3x + 2 | Menyatakan ekspresi numerik |
| 3x + 2 = 14 | Mengajukan syarat kesamaan |
| 3x + 2 = 2 + 3x | Menyatakan identitas pada bilangan real |
| 3x + 2 > 14 | Mengajukan syarat nilai kiri lebih besar |

Tanda > adalah hubungan urutan, bukan operasi yang mengeluarkan bilangan sebagaimana +. Bab 2 akan menguraikan syarat urutan dan pertidaksamaan secara formal.

## Relasi kesamaan yang dapat diandalkan

Untuk bilangan real, kesamaan memiliki tiga sifat mendasar. Kita namai dan artikan satu per satu.

- **Refleksif (reflexive),** dari keluarga kata yang bermakna membengkok kembali: a = a.
- **Simetris (symmetric),** berakar pada Yunani mengenai ukuran sepadan: jika a = b, maka b = a.
- **Transitif (transitive),** berakar pada Latin *transire*, melintasi: jika a = b dan b = c, maka a = c.

Contoh transitif: jika 12/3 = 4 dan 4 = 2 + 2, maka 12/3 = 2 + 2.

Dari sifat transitif kita boleh menulis rantai 2 + 3 = 5 = 10/2. Semuanya menyatakan nilai yang sama.

Tulisan 4 + 2 = 6 × 3 = 18 justru salah. Sisi tengah 6 × 3 bernilai 18, sedangkan awal 4 + 2 bernilai 6. Tanda = dalam rantai harus benar bagi setiap pasangan yang disambungkan. Jika maksudnya menambahkan operasi lanjutan, tulis dua kalimat: 4 + 2 = 6, kemudian hasil 6 dikalikan 3 menjadi 18. Jangan jadikan tanda = sebagai tanda “lanjut ke langkah berikut”.

## Identitas versus persamaan kondisi

Pertimbangkan dua klaim:

1. x + 7 = 12.
2. x + 7 = 7 + x.

Untuk x = 5, kedua klaim benar. Untuk x = 0, klaim pertama salah, sedangkan klaim kedua benar.

Klaim pertama tidak berlaku untuk semua x; ia memiliki kondisi tertentu. Klaim kedua berlaku untuk semua x real karena hukum penjumlahan membolehkan kedua operand dipertukarkan. Hukum itu akan dijelaskan pada Bagian 2.

Kita belum membuktikan semua hukum aritmetika dari aksioma bilangan real. Di tingkat ini, kita menyatakan dengan jelas aturan aritmetika yang dipakai, memeriksa makna dan konsekuensinya, kemudian baru membangun pembuktian yang menggabungkannya.

## Bentuk berbeda, nilai sama, domain sama?

Bandingkan E = x/x dan F = 1. Untuk x = 3, E dan F sama-sama 1. Untuk x = −8, keduanya juga 1. Untuk x = 0, E tidak mempunyai nilai sedangkan F mempunyai nilai 1.

Kesimpulannya harus spesifik: keduanya setara pada domain bilangan real selain nol. Kita tidak berhak menyatakan bahwa keduanya identik sebagai ekspresi pada semua bilangan real tanpa menyebut batas domain. Ini bentuk pertama ketelitian yang kelak diperlukan ketika compiler menyederhanakan operasi.

# 1.8 Catatan epistemologi: mengapa contoh dan bukti berbeda?

*Kredit inspirasi pedagogis:* [R1, Foreword hlm. xi](../../REFERENCES.md#r1) membedakan penguasaan komputasi dari pemahaman bukti. Argumen dan contoh di sini dikembangkan orisinal.

Ada dua cara memperoleh keyakinan yang sering tercampur saat belajar matematika.

Cara pertama adalah mencoba nilai. Misalnya kamu ingin mengetahui apakah 2(x + 4) = 2x + 8. Coba x = 0, x = 1, x = −3. Ketiga hasilnya sama. Ini memberi alasan yang bagus untuk memeriksa lebih lanjut; belum membuktikan bahwa hasilnya sama untuk seluruh bilangan real.

Cara kedua adalah menggunakan aturan yang berlaku secara umum. Kita akan belajar bahwa perkalian 2 terhadap penjumlahan x + 4 dapat dibagikan kepada kedua suku. Karena 2 × 4 = 8, kedua bentuk mewakili nilai sama untuk setiap x real. Ini memberi argumen yang meliputi semua kasus yang dinyatakan oleh domain.

Jika kamu menemukan satu x sah yang jelas menyebabkan dua sisi berbeda, klaim universal sudah runtuh. Kita menyebutnya **contoh penyangkal (counterexample)**: gabungan kata *counter-* (melawan) dan *example* (contoh). Contoh penyangkal bukan contoh kesalahan pengukuran atau kasus di luar definisi; ia harus benar-benar memenuhi kondisi klaim yang ditolak.

Misalnya klaim “x² = 2x untuk setiap x real”. Dengan x = 3, x² = 9 dan 2x = 6. x = 3 termasuk domain. Karena 9 ≠ 6, klaim universal salah.

Klaim lainnya berbunyi “x/x = 1 untuk setiap x real selain nol”. Mengambil x = 0 bukan counterexample: nol dikeluarkan secara eksplisit dari domain. Syarat adalah bagian dari klaim.

Sikap ini akan kita bawa sepanjang seri ini: jangan bertanya hanya apakah sebuah jawaban terlihat benar. Tanyakan jenis klaimnya, kondisi yang diasumsikan, bukti yang diperlukan, dan kasus yang bisa menyangkalnya.

# 1.9 Laboratorium tanpa kode: membaca model sebuah scene

Kita belum memerlukan bahasa C. Pakai kertas atau spreadsheet sebagai tabel biasa.

Sebuah adegan memiliki 300 segitiga latar tetap. Setiap objek tipe A menyumbang 80 segitiga, sedangkan setiap objek tipe B menyumbang 50. Misalkan n menyatakan jumlah objek A, m menyatakan jumlah objek B, dan T jumlah segitiga total. Model hitung ideal:

```math
T=300+80n+50m
```

Jelaskan setiap tanda:

- 300 adalah suku konstan: bagian tetap.
- 80 dan 50 adalah koefisien untuk masing-masing jumlah objek.
- n dan m tidak harus sama; masing-masing bilangan cacah.
- tanda penjumlahan menggabungkan kontribusi yang diukur dalam satuan sama.

Hitung empat keadaan:

| n | m | T (segitiga) |
|---:|---:|---:|
| 0 | 0 | 300 |
| 1 | 2 | 480 |
| 4 | 3 | 770 |
| 5 | 0 | 700 |

Pemeriksaan untuk baris ketiga: 300 + 80(4) + 50(3) = 300 + 320 + 150 = 770.

Sekarang pertanyaan baru: dua konfigurasi berbeda menghasilkan T sama. Apakah n dan m harus sama? Tidak. Misalnya n = 0, m = 8 memberikan T = 700, sama dengan n = 5, m = 0. Dari T saja kita tidak selalu dapat mengetahui jumlah objek setiap jenis.

Inilah awal intuisi bahwa informasi keluaran dapat kehilangan informasi tentang masukan. Kita akan membahas fungsi yang dapat dibalik pada Bab 5, dan sistem persamaan pada bab koordinat.

Model ini tidak menyatakan biaya render secara akurat pada perangkat nyata. Jumlah segitiga bukan satu-satunya faktor yang menentukan waktu frame. Kita sedang belajar hubungan hitungan yang ideal, bukan mengklaim benchmark GPU. Itu adalah contoh batas pemodelan yang wajib dinyatakan.

# 1.10 Latihan bertingkat

Kerjakan dengan menulis alasan, bukan hanya angka. Semua soal merupakan latihan orisinal untuk naskah ini. Pertanyaan penilaian terpisah di akhir.

## A — Membaca objek, simbol, dan perannya

1. Apakah tulisan 6, 2 × 3, dan 12/2 harus dianggap bilangan berbeda? Jelaskan.
2. Dalam model P = 40 + 12n, dengan n jumlah objek, identifikasi variabel, konstanta, koefisien, dan domain n yang wajar.
3. Dalam q = ab, jika a ditetapkan 2 pada satu percobaan dan b berubah, manakah parameter dan variabel masukan?
4. Jelaskan mengapa x+x tidak boleh dievaluasi dengan x pertama 2 dan x kedua 5 dalam satu konteks biasa.
5. Mana yang benar untuk jumlah objek utuh: n boleh bernilai −3, 0, 2,5, dan 4? Jelaskan pilihanmu.

## B — Struktur ekspresi

6. Hitung 24 ÷ 6 × 3. Tuliskan pengelompokan yang membuat hasil itu benar.
7. Bandingkan 9 − 5 − 2 dengan 9 − (5 − 2).
8. Pada 4a - 7b + 3, tentukan suku-suku pada tingkat terluar.
9. Pada −6x²y, tulis salah satu pemecahan faktor. Tentukan koefisien x²y.
10. Pada 5(x − 7) + 2, sebutkan suku terluar dan suku dalam kurung.
11. Untuk 9ab, tentukan koefisien ab dan koefisien b bila a diperlakukan tetap.
12. Dengan x = 3, bandingkan 4x dan x⁴. Apakah keduanya identitas?

## C — Evaluasi

13. Hitung 7u − 2 jika u = −3.
14. Hitung −2(x + 5) + 3 jika x = 1.
15. Hitung 3a² − 4b ketika a = −2, b = −1.
16. Hitung (1/2)x + 3/4 untuk x = 1/2.
17. Evaluasi 9/(t − 3) ketika t = 5 dan ketika t = 3.
18. Hitung 2(3z + 1) − 5 ketika z = 4. Beri tanda kurung pada struktur operasi.

## D — Alasan dan penerapan

19. Tentukan apakah x² = 3x berlaku untuk semua x real. Jika tidak, berikan contoh penyangkal.
20. Apakah x/x = 1 identitas pada seluruh bilangan real? Nyatakan domain yang tepat.
21. Perbaiki rantai 8 − 3 = 5 + 4 = 9 tanpa mengubah urutan operasi yang dimaksud.
22. Model T = 200 + 75n menyatakan jumlah segitiga. Hitung T untuk n = 0, 3, dan 10.
23. Jika anggaran T adalah 760 segitiga pada model soal 22, tentukan n maksimum dengan memeriksa dua nilai berurutan pada batas.
24. Jelaskan dengan contoh mengapa mengetahui jumlah segitiga tidak selalu cukup untuk menyimpulkan jumlah objek bila objek memiliki koefisien geometri berbeda.

# 1.11 Pembahasan latihan

Pisahkan bagian ini dari upaya pertamamu. Jangan gunakan pembahasan untuk menghindari proses berpikir.

1. Ketiganya menyatakan bilangan 6. Yang berbeda adalah representasi atau operasinya.
2. n adalah jumlah objek, P jumlah total, 40 suku konstan, 12 koefisien n. Domain n bilangan cacah.
3. a parameter tetap untuk percobaan, b masukan yang berubah, q hasil yang terkait. Bisa berbeda pada percobaan lain.
4. Simbol yang sama harus memiliki nilai konsisten dalam satu penafsiran. x = 2 membuat x + x = 4, bukan 7.
5. 0 dan 4; jumlah objek utuh tidak negatif atau pecahan (dengan asumsi benda utuh yang dihitung).
6. (24 ÷ 6) × 3 = 4 × 3 = 12.
7. (9 − 5) − 2 = 2, sedangkan 9 − (5 − 2) = 9 − 3 = 6.
8. 4a, −7b, 3. Tanda negatif menjadi bagian dari suku kedua.
9. (−6) × x × x × y; koefisiennya −6.
10. Suku luar: 5(x − 7), 2. Di dalam kurung: x, −7.
11. Koefisien ab adalah 9; koefisien b adalah 9a.
12. 4x = 12; x⁴ = 81; berbeda. Jadi tidak merupakan identitas.
13. 7(−3) − 2 = −21 − 2 = −23.
14. −2(1 + 5) + 3 = −2(6) + 3 = −12 + 3 = −9.
15. 3(−2)² − 4(−1) = 3(4) + 4 = 16.
16. (1/2)(1/2) + 3/4 = 1/4 + 3/4 = 1.
17. Saat t = 5: 9/(5 − 3) = 9/2. Saat t = 3: penyebut nol, tidak terdefinisi.
18. 2((3 × 4) + 1) − 5 = 2(13) − 5 = 26 − 5 = 21.
19. Tidak; x = 2 memberi 4 di kiri dan 6 di kanan. Satu contoh sah yang berbeda menolak klaim umum.
20. Tidak; domainnya semua bilangan real kecuali 0.
21. 8 − 3 = 5; kemudian 5 + 4 = 9. Atau tulis (8 − 3) + 4 = 9.
22. T = 200, 425, 950.
23. n = 7: 200 + 525 = 725 ≤ 760. n = 8: 200 + 600 = 800 > 760. Karena koefisiennya 75 positif, semua n lebih besar juga melampaui batas. Maksimum 7.
24. Contoh: 2 objek dengan 60 segitiga masing-masing dan 3 objek dengan 40 segitiga masing-masing sama-sama menghasilkan 120 segitiga. Jumlah segitiganya sama tetapi jumlah objeknya berbeda.

# 1.12 Evaluasi penguasaan bagian pertama

Evaluasi berikut tidak mempunyai kunci pada bagian ini; jawaban dapat diperiksa dengan tutor. Tulis langkah dan alasan.

1. Jelaskan perbedaan antara bilangan 9 dan tulisan 3². Apakah pertanyaan tentang bentuk selalu dapat dijawab hanya dengan mengetahui nilai?
2. Sebuah ekspresi mempunyai bentuk 2(a − 3) + 5b − 8. Identifikasi dua tingkat struktur: suku terluar dan suku dalam kurung. Jelaskan mana yang faktor dan mana yang suku.
3. Evaluasi −3(2p − 4) + q² untuk p = −1 dan q = −2. Tunjukkan setiap operasi.
4. Apakah 5x = x⁵ untuk setiap x real? Berikan pembenaran atau counterexample yang sah.
5. Jelaskan mengapa (x + 3)/x tidak bisa disederhanakan menjadi 3. Sebutkan contoh sah dan batas domain.
6. Sebuah adegan memiliki 250 segitiga tetap. Tiap objek X menyumbang 45 segitiga dan tiap objek Y menyumbang 70. Buat model, hitung jika terdapat 4 X dan 3 Y, lalu jelaskan semua asumsi dan satuannya.
7. Buat ekspresi yang memiliki dua suku luar, tetapi di dalam salah satu faktor terdapat tiga suku. Evaluasi untuk nilai yang kamu tentukan sendiri.
8. Jelaskan secara runtut: apa perbedaan klaim matematis, asumsi model, dan pengamatan terhadap perangkat lunak nyata?

Syarat penguasaan bagian ini: minimal 6 dari 8 jawaban tepat, termasuk soal 4 dan 5; tidak ada miskonsepsi mendasar tentang kesamaan, variabel dan domain. Bila belum, ulangi contoh dengan nilai berbeda. Jangan menghafalkan jawaban.

# Ringkasan dan jembatan

- Satu objek matematis dapat memiliki banyak representasi.
- Variabel mewakili nilai yang diizinkan, bukan huruf yang bebas diganti secara tidak konsisten.
- Struktur ekspresi menentukan operasi mana yang mengikat bagian tertentu.
- Suku dijumlahkan; faktor dikalikan. Koefisien mengalikan bagian tertentu.
- Substitusi mengevaluasi ekspresi; persamaan menyatakan hubungan.
- Kesamaan harus dibaca sebagai hubungan dua nilai; identitas harus berlaku pada setiap anggota domain yang dinyatakan.
- Contoh dapat membangun intuisi dan menolak klaim universal yang keliru; bukti umum memerlukan dasar yang lebih kuat.
- Model matematis membutuhkan penafsiran, asumsi, domain, dan satuan yang jelas.

Bagian 2 akan menjawab pertanyaan yang sekarang muncul: kapan dua ekspresi benar-benar boleh diubah tanpa mengubah nilai? Kita akan membangun komutativitas, asosiativitas, distributivitas, identitas dan invers, penyederhanaan serta faktorisasi dari alasan yang eksplisit. Bagian 3 membawa kita ke persamaan ekuivalen dan penyelesaian linear lengkap.

# Rujukan dan catatan metode

Bacaan utama yang diperiksa dari buku referensi:

- Serge Lang, *Basic Mathematics*, Addison-Wesley, 1971, Foreword hlm. ix–xii dan daftar isi hlm. xiii–xv (PDF halaman 9–15). Penerapan pedagogis di sini: satukan komputasi dan penalaran, perkenalkan aplikasi geometri/engineering sejak awal, dan bedakan teknik dari alasan mengapa teknik benar.
- Wade Ellis dan Denny Burzynski, *Elementary Algebra*, Connexions, 2010; §4.2 hlm. 198–202 dan §4.3 hlm. 206–210 (PDF halaman 206–210 dan 214–218). Rujukan untuk ruang lingkup ekspresi, perbedaan suku-faktor, koefisien, dan evaluasi persamaan. Koleksi menyatakan lisensi CC BY 2.0 pada halaman hak cipta; naskah ini tetap terdiri dari uraian dan latihan orisinal, bukan reproduksi bab referensi.
- MacTutor History of Mathematics, [Al-Khwarizmi](https://mathshistory.st-andrews.ac.uk/Biographies/Al-Khwarizmi/), [sejarah notasi operasi](https://mathshistory.st-andrews.ac.uk/Miller/mathsym/operation/), [sejarah simbol relasi](https://mathshistory.st-andrews.ac.uk/Miller/mathsym/relation/) dan [sejarah matematika secara umum](https://mathshistory.st-andrews.ac.uk/HistTopics/History_overview/).
- Merriam-Webster, entri [variable](https://www.merriam-webster.com/dictionary/variable), [constant](https://www.merriam-webster.com/dictionary/constant), [expression](https://www.merriam-webster.com/dictionary/expression), dan [equation](https://www.merriam-webster.com/dictionary/equation); asal leksikal lain dibahas sebagai akar kata dan bukan atribusi tentang siapa yang menciptakan istilah teknis pertama.

Catatan editorial: Lang dan Ellis/Burzynski dipakai untuk menilai kelengkapan materi dan urutan pedagogis; skenario rendering, contoh hitung, pemaparan epistemologi, latihan, dan evaluasi dikembangkan baru untuk kurikulum Math-Machine.

[Lanjut ke Bab 1.2](ch01-02-operation-laws.md) · [Kurikulum induk](../../CURRICULUM.md)
