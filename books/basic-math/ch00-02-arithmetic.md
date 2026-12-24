# Bab 0.2 — Perkalian, pembagian, faktor dan bilangan prima

*Basic Math: dari penjumlahan berulang menuju struktur bilangan bulat.*

## 1. Dari benda yang berulang menjadi sebuah operasi

Ada empat rak. Setiap rak berisi enam buku. Ketika semua buku hendak dihitung, kita dapat memulai dengan enam, menambahkan enam lagi, kemudian dua kali lagi. Tetapi apabila rak itu berjumlah seratus, cara tersebut melelahkan. Kita membutuhkan satu operasi yang menyatakan banyak kelompok dengan ukuran sama.

Perhatikan bahwa pertanyaan awalnya bukan “mengapa empat kali enam adalah dua puluh empat?” melainkan “apa yang sedang dihitung oleh operasi kali?”. Aritmetika memiliki makna sebelum memiliki prosedur.

Prasyarat bab ini adalah [Bab 0.1](ch00-01-numbers.md), terutama bilangan bulat, lawan, penjumlahan dan pengurangan. Kita akan menggunakan huruf untuk mewakili bilangan; jika belum nyaman, selalu ganti huruf tersebut dengan satu angka setelah membaca contoh. Penggunaan huruf yang lebih sistematis akan datang pada Bab 1.1 dan 1.2.

**Sasaran.** Setelah belajar, kamu dapat membangun perkalian dari penjumlahan dan menerangkan hukum operasi, menurunkan aturan tanda, membaca pangkat dengan cakupan yang tepat, membedakan pembagian tepat dan pembagian bersisa, menggunakan keterbagian dalam sebuah bukti, memahami prima dan komposit, menguraikan bilangan ke dalam faktor prima, menentukan FPB/KPK, dan menjelaskan kesetaraan sisa ketika sebuah proses berulang.

Kredit pendekatan: [R1, Bab 1 §3–4, hlm. 14–26 sebelum judul §5](../../REFERENCES.md#r1) menyusun sifat perkalian dan keterbagian secara deduktif; [R2, §1.2–1.4, hlm. 7–18 sebelum §1.5](../../REFERENCES.md#r2) menyediakan urutan pengenalan faktor, pangkat, prima dan KPK. Kita memperlambat fase yang di R2 merupakan pengulangan aritmetika, dan membuat model, contoh, dan latihan baru.

### 1.1 Kamus dasar

| Istilah Indonesia / Inggris | Akar leksikal | Makna teknis |
|---|---|---|
| Perkalian / multiplication | Latin multiplicare, melalui keluarga multiplex (berlipat). | Operasi yang dilambangkan dengan ×, titik tengah · atau penjajaran huruf; menghasilkan hasil kali. |
| Faktor / factor | Latin facere, membuat; factor, pembuat. | Komponen yang dikalikan; dalam keterbagian berarti bilangan positif yang membagi tepat bilangan tertentu. |
| Hasil kali / product | Latin productum, sesuatu yang dihasilkan. | Nilai dari operasi perkalian, bukan jumlah faktor. |
| Pangkat / power | Melalui Prancis lama poer, dari keluarga Latin posse (mampu). | Hasil mengalikan basis dengan dirinya sesuai eksponen bulat positif pada bab ini. |
| Basis / base | Yunani basis melalui Latin, sesuatu yang menjadi tumpuan. | Ekspresi yang diulang sebagai faktor. |
| Eksponen / exponent | Latin exponere, menyatakan atau mengemukakan, dari ponere, menempatkan. | Bilangan pada posisi atas yang menentukan banyak faktor basis, dalam kasus eksponen positif. |

Kredit etimologi: [H6, Merriam-Webster, entri multiply, factor, product, base, exponent](../../REFERENCES.md#h6). Asal kata membantu mengingat, bukan membuktikan definisi. Istilah pangkat/power di sini diberi makna matematis; riwayat penerjemahan istilah ke bahasa Indonesia tidak diasumsikan.

### 1.2 Menggambar perkalian

Susun 3 baris, masing-masing ada 5 titik:

```text
● ● ● ● ●
● ● ● ● ●
● ● ● ● ●
```

Setiap baris berisi lima. Menambahkan setiap baris menghasilkan 5 + 5 + 5 = 15. Kita menulis 3 × 5 = 15 dan dalam bab ini membaca “tiga kelompok berukuran lima”. Lima merupakan ukuran kelompok, tiga banyak kelompok. Sudut pandang berbeda dapat memisahkan gambar menjadi 5 kolom, masing-masing tiga titik. Maka 5 × 3 = 15 juga. Jumlah benda sama; peran angka dalam cerita tidak sama.

**Definisi rekursif untuk jumlah kelompok tak negatif** (rekursif dari Latin recurrere, kembali; artinya aturan yang mengaitkan nilai pada satu tahap dengan tahap sebelumnya, H6): untuk suatu bilangan bulat a, tetapkan 0 · a = 0, dan, untuk n cacah,

```math
(n+1)a=na+a.
```

Mulai dari n = 0. Jika a = 7, kita memperoleh berturut-turut 0 · 7 = 0, 1 · 7 = 7, 2 · 7 = 14, 3 · 7 = 21. Inilah penjumlahan berulang. Kita belum mengatakan “minus dua kelompok” karena banyak kelompok bukan besaran negatif dalam gambar fisik. Makna pengali negatif dibangun sesudah ini dengan aturan yang konsisten.

Pada 3 · 5, kedua bilangan merupakan faktor. 15 adalah produk. Pada cerita tadi, 15 tidak berarti banyak kelompok; ia menghitung semua benda. Kesalahan awal yang perlu dihindari adalah menyamakan faktor dengan produk, atau menyamakan 4 + 6 dengan 4 · 6. Penjumlahan menggabung dua jumlah, sedangkan perkalian dalam model ini mengulang satu jumlah menurut jumlah lain.

**Uji cepat.** Jika ada dua baris kosong, berapa banyak titik? Dua kali nol = nol. Jika ada nol baris, meskipun ukuran baris direncanakan tujuh, tidak ada titik. Ini memotivasi hukum nol. Model bukan pembuktian semua kasus; pembuktiannya mengikuti.

Kredit: R2 §1.2 hlm. 7–10 (operasi berulang dan terminologi); R1 §3 hlm. 14–15 (penjajaran dan sifat).

## 2. Mengapa hukum perkalian bekerja?

Pada bilangan bulat kita bekerja dengan sistem sifat aritmetika. Untuk a, b, c bilangan bulat, sifat berikut berlaku. Sifat mana yang boleh kita gunakan tanpa pembuktian pada tahap model ini disebut aturan dasar; pernyataan baru yang diturunkan darinya disebut teorema.

| Nama | Pernyataan | Peran |
|---|---|---|
| Ketertutupan | ab adalah bilangan bulat | Hasil operasi tetap di sistem yang sama. |
| Komutatif | ab = ba | Boleh menukar urutan faktor. |
| Asosiatif | (ab)c = a(bc) | Boleh memindah pengelompokan, tanpa mengubah urutan. |
| Identitas perkalian | 1a = a | Faktor satu tidak mengubah nilai. |
| Distributif | a(b + c) = ab + ac | Operasi kali berkaitan dengan operasi tambah. |

Komutatif berasal dari keluarga Latin commutare (menukar), asosiatif dari associare (menghubungkan), distributif dari distribuere (membagikan); hubungan historis istilah serta pembuktian lengkap dikembangkan di [Bab 1.2](ch01-02-operation-laws.md). **Identitas** di sini unsur yang tidak mengubah hasil operasi pada anggota mana pun; berbeda dari identitas sebagai persamaan selalu benar. Ketertutupan bukan klaim bahwa setiap persamaan mempunyai solusi bulat.

Contoh: 6 · 17. Kita dapat menulis 17 = 10 + 7. Menggunakan distribusi,

```math
6(10+7)=6\cdot10+6\cdot7=60+42=102.
```

Cara ini bukan perkiraan; kesetaraan dijaga oleh hukum distribusi. Untuk perkalian angka yang lebih besar, pemecahan berdasarkan nilai tempat bekerja dengan prinsip yang sama.

Contoh aljabar sederhana: (4a)(-3b). Asosiatif memungkinkan kita membaca seluruh urutan empat faktor. Komutatif memungkinkan menggeser -3 melewati a. Lalu kumpulkan 4 · (-3) menjadi -12 dan sisakan ab. Jadi hasilnya -12ab. Kita tidak menambah a dengan b, karena yang terhubung adalah faktor. Jika a = 2 dan b = 5, produk asli adalah 8 · (-15) = -120, dan bentuk baru -12 · 2 · 5 juga -120. Pemeriksaan ini menegaskan satu kasus; hukumlah yang menjamin kesetaraan untuk semua a,b.

Distributif kanan dapat diturunkan dari distributif kiri: (b+c)a = a(b+c) = ab+ac = ba+ca. Baris pertama komutativitas, berikutnya distributivitas, terakhir komutativitas pada tiap produk. Menuliskan langkah seperti ini mencegah memakai “pindah ruas” sebagai mantra.

### 2.1 Mengapa kali nol selalu nol?

Gunakan 0+0=0. Dari distribusi:

```math
a(0+0)=a0+a0.
```

Sisi kiri sama dengan a0, jadi a0 = a0 + a0. Tambahkan lawan dari a0 pada kedua sisi. Menggunakan sifat penjumlahan dari Bab 0.1, didapat 0 = a0. Kita telah **menurunkan** sifat nol dari identitas penjumlahan, distribusi, dan lawan, bukan menghafal daftar contoh. Dengan komutativitas 0a = a0 juga nol.

Catatan: persamaan a0 = 0 tidak mengatakan “a pasti nol”. Ambil a = 900; tetap benar. Arah kesimpulan penting dalam setiap bukti.

### 2.2 Mengapa dua tanda negatif menghasilkan positif?

Kita harus mengetahui apakah operasi yang kita perkenalkan dapat menerima faktor negatif tanpa bertentangan dengan aturan sebelumnya. Misalkan a dan b sembarang bilangan bulat, bukan harus positif.

Mulai dari b + (-b) = 0. Kalikan kedua sisi dengan a:

```math
ab+a(-b)=a[b+(-b)]=a0=0.
```

Maka a(-b) adalah lawan dari ab. Definisi lawan menyatakan hanya ada satu bilangan yang jika ditambahkan pada ab menghasilkan nol, sehingga a(-b) = -(ab). Dengan komutativitas juga (-a)b = -(ab). Akibat khususnya, (-1)a = -a sebab 1a = a.

Sekarang gunakan hasil ini dua kali:

```math
(-a)(-b)=-[a(-b)]=-[-(ab)]=ab.
```

Perhatikan urutan: kita tidak memakai aturan tanda yang sedang dibuktikan sebagai premis. Kita memakai distribusi, sifat nol, definisi lawan, dan lawan dari lawan. Ini juga memberi alasan mengapa (-1)(-1) = 1.

Jika a dan b kini dipilih positif, hasil dua faktor negatif adalah positif. Satu negatif memberikan negatif. Untuk faktor tak nol yang lebih banyak, setiap pasangan tanda negatif saling membatalkan. Jika ada faktor nol, hasilnya nol terlepas dari tanda faktor lainnya.

| Contoh | Langkah |
|---|---|
| 8 · 9 | 72; keduanya positif |
| (-8) · 9 | -(8 · 9) = -72 |
| 8 · (-9) | -(8 · 9) = -72 |
| (-8) · (-9) | 8 · 9 = 72 |
| (-2)(-3)(-4) | 6(-4) = -24 |
| (-6)(0)(-2) | 0(-2) = 0 |

Jangan gunakan kata “negatif” untuk -a tanpa tahu a. Misalkan a = -4; -a = 4. Minus di depan ekspresi adalah operasi mengambil lawan. Sifat sign rules berlaku juga di bilangan real dan akan diperiksa lagi pada 2.1.

Kredit: R1 §3 hlm. 14–17, aturan distribusi dan derivasi tanda; R2 §3.6 hlm. 144–146, empat kombinasi tanda dan nilai mutlak. Penjelasan deduktif, angka, dan tabel di sini dibuat baru.

## 3. Pangkat: menghitung berapa kali kita mengalikan

Dalam 5 + 5 + 5 ada tiga suku. Dalam 5 · 5 · 5 ada tiga faktor. Kedua pengulangan berbeda: pertama adalah 3 · 5 = 15, kedua 5³ = 125.

**Definisi.** Bila a bulat dan n bulat positif, aⁿ didefinisikan sebagai hasil kali n buah faktor a. n = 1 memberi a; eksponen 2 disebut kuadrat (square), eksponen 3 kubik (cube). Mengapa nama geometris? Persegi dengan sisi a positif memiliki a² unit persegi sebagai luas, kubus bersisi a memiliki a³ unit kubik sebagai volume apabila a diukur dalam satuan panjang.

Persegi dan kubus bukan pangkat itu sendiri; model geometris memotivasi nama. Etimologi: square berakar pada Latin quadrare (membuat persegi), melalui Prancis; cube dari Latin cubus, yang berasal dari Yunani kybos (dadu/kubus). Lihat H6. Konsep luas dan volume akan diperinci dalam geometri 6.2/9.1.

### 3.1 Basis menentukan batas operasi

Bandingkan:

- (-4)² = (-4)(-4) = 16.
- -4² = -(4²) = -16. Basis pangkatnya hanya 4; minus di luar pangkat.
- (3a)² = (3a)(3a) = 3 · 3 · a · a = 9a².
- 3a² = 3 · a · a, koefisien 3 tidak terulang.

Pangkat melekat pada ekspresi yang menjadi basis. Tanda kurung menjadikan seluruh isi sebagai satu basis. Jangan mengubah 3a² menjadi (3a)² tanpa alasan. Contoh penyangkal: untuk a = 2, bentuk kiri 12 dan bentuk kanan 36. Kedua ekspresi kebetulan sama ketika a = 0, tetapi tidak menjadi identitas.

Untuk menyingkat hasil kali 4 · 4 · 7 · 7 · 7 · x · x, tulis 4² · 7³ · x². Sebaliknya, ketika ingin mengembangkan (2x)³ tanpa pangkat, tulis (2x)(2x)(2x). Mengembangkan di sini berarti menampilkan setiap faktor agar cakupan terbaca, bukan menjumlahkan suku.

### 3.2 Tiga hukum dari definisi

Jika m dan n bulat positif, maka:

```math
a^m a^n=a^{m+n},\qquad (a^m)^n=a^{mn},\qquad (ab)^n=a^nb^n.
```

Bukti pertama: aᵐ adalah m faktor a; aⁿ adalah n faktor a. Saat dikalikan, gabungan daftar faktor mempunyai m+n faktor. Asosiativitas memungkinkan kita mengabaikan pengelompokan. Contoh 2³ · 2⁴ = (2·2·2)(2·2·2·2) = 2⁷ = 128.

Bukti kedua: tulis (aᵐ)ⁿ sebagai n kelompok, setiap kelompok berisi m faktor a. Total banyak faktor adalah mn. Contoh (3²)³ = (3·3)(3·3)(3·3) = 3⁶ = 729. Menambahkan eksponen akan menghasilkan 3⁵, yang salah, karena yang diulang seluruh kelompok aᵐ.

Bukti ketiga: (ab)ⁿ berisi n pasangan ab. Dengan komutativitas, pindahkan semua a menjadi satu kelompok, semua b ke kelompok lain; dengan asosiativitas, masing-masing adalah aⁿ dan bⁿ. Contoh (2 · 5)³ = 2³ · 5³ = 8 · 125 = 1000.

Bandingkan dengan penjumlahan: (2+5)³ = 7³ = 343, sedangkan 2³+5³ = 133. Perkalian dan pangkat dapat diatur oleh hukum ketiga, tetapi penjumlahan tidak. Satu contoh berbeda sudah cukup membatalkan klaim umum.

Contoh pengumpulan faktor: 12x² · (6x y²)³ · 2y. Uraikan 12 = 2² · 3 dan 6 = 2 · 3. Pangkat tiga mengulang 6, x dan y² bersamaan. Maka 6³ = 2³ · 3³, x³, y⁶. Kumpulkan faktor:

```math
(2^2\cdot3)x^2(2^3\cdot3^3x^3y^6)(2y)
=2^6\cdot3^4x^5y^7.
```

Tidak perlu mengalikan 64 · 81 karena bentuk pangkat lebih informatif untuk struktur faktor. Sebagai latihan paralel, kelompokkan (18ab²)²(4a³b) menjadi produk 2 berpangkat, 3 berpangkat dan huruf. Uraikan 18=2·3² dan 4=2², lalu hasilnya 2⁴·3⁴a⁵b⁵.

Eksponen nol, negatif dan pecahan tidak didefinisikan sebagai “ulang sebanyak bilangan tersebut”. Kita akan **memperluas definisi**, dengan syarat basis yang tepat, pada Bab 2.3 dan 3.3. Untuk pembukuan faktor prima positif saja, nanti digunakan 1 sebagai hasil kali tanpa faktor; itu bukan izin menetapkan 0⁰ dalam semua konteks.

### 3.3 Dari kuadrat ke pangkat tiga dan empat

Distribusi mengatakan kita dapat mengalikan jumlah dengan mengalikan setiap suku. Tiga identitas dasar yang akan dibuktikan lengkap lagi di Bab 1.2 bagian 7 adalah

```math
(a+b)^2=a^2+2ab+b^2,\qquad
(a-b)^2=a^2-2ab+b^2,\qquad
(a+b)(a-b)=a^2-b^2.
```

Buktikan yang pertama dengan memandang setiap (a+b) sebagai dua pilihan: (a+b)(a+b)=aa+ab+ba+bb. Karena ab=ba, dua suku silang menjadi 2ab. Untuk minus, ganti b dengan -b. Identitas terakhir berasal dari dua suku silang yang berlawan dan menjadi nol.

Sekarang naik satu tingkat. Karena (a+b)³ = (a+b)²(a+b), masukkan hasil sebelumnya:

```math
\begin{aligned}
(a+b)^3&=(a^2+2ab+b^2)(a+b)\\
&=a^3+2a^2b+ab^2+a^2b+2ab^2+b^3\\
&=a^3+3a^2b+3ab^2+b^3.
\end{aligned}
```

Koefisien 3 tidak ajaib: ada tiga cara memperoleh suku dengan dua a dan satu b dari tiga kurung. Mengganti b dengan -b memberi a³-3a²b+3ab²-b³. Sekarang kalikan hasil pangkat tiga dengan (a+b) sekali lagi. Suku a³b berasal dari a³·b dan 3a²b·a, jadi koefisien 4; suku a²b² berasal dari 3a²b·b dan 3ab²·a, jadi koefisien 6. Seluruh hasil:

```math
(a+b)^4=a^4+4a^3b+6a^2b^2+4ab^3+b^4.
```

Untuk (a-b)⁴, tanda suku ganjil dalam b menjadi negatif dan tanda suku genap tetap positif. Kita akan mengembangkan teori polinomial pada Bab 3.1, bukan menghafal semua ekspansi hari ini.

Contoh tiga faktor berbeda. Cari ekspansi (x+2)(x-3)(2x+1). Pertama, (x+2)(x-3)=x²-x-6. Kalikan setiap komponennya dengan 2x dan 1:

```math
(x^2-x-6)(2x+1)=2x^3-2x^2-12x+x^2-x-6
=2x^3-x^2-13x-6.
```

Cek x=1: bentuk asli 3·(-2)·3=-18, bentuk akhir 2-1-13-6=-18. Lagi-lagi cek bukan bukti umum; langkah distribusilah buktinya.

### 3.4 Perubahan yang berulang

Bayangkan ada 7 kartu di meja, dan setiap ronde mekanisme menggandakan jumlah kartu menjadi tiga kali semula. Pada ronde awal (belum ada perubahan), 7. Ronde 1: 7 · 3 = 21. Ronde 2: 7 · 3 · 3 = 63. Ronde 3: 189.

Untuk n ronde positif, N = 7 · 3ⁿ. Ini **model**: asumsi pengali tepat tiga tiap ronde. Dunia nyata tidak otomatis mematuhi asumsi itu. Jangan mengganti n ronde dengan n kali penambahan 3. Pada ronde 4, jumlah 567, bukan 7 + 12. Untuk n=0, kita tahu N=7 dari keadaan awal, belum perlu hukum pangkat nol.

Kredit §3: R1 §3 hlm. 18–22 sampai sebelum §4 (ketiga hukum, identitas tingkat dua, perkalian tiga ekspresi, latihan ekspansi kubik/tingkat empat, pertumbuhan berulang); R2 §1.2 hlm. 8–10 dan §2.5 hlm. 71–79 (cakupan basis, mengembangkan produk, kontra-contoh dan urutan operasi). Semua derivasi dan angka latihan merupakan pengembangan orisinal.

## 4. Pembagian bukan sekadar tanda ÷

Sebuah toko memiliki 35 kelereng yang ingin dimasukkan ke kantong dengan masing-masing 7. Berapa kantong penuh? Lima, karena 7 · 5 = 35. Jika sudah diketahui ada lima kantong berisi sama, pembagian 35 ÷ 5 = 7 menjawab pertanyaan ukuran setiap kantong. Cerita berbeda, tapi relasi perkalian yang sama.

### 4.1 Pembagian tepat dan batas di bilangan bulat

**Definisi:** jika b ≠ 0 dan ada c sehingga bc = a, c disebut hasil bagi a oleh b. Dalam sistem bilangan bulat, hasil bagi tepat ada hanya bila c bulat. Kita menulis a ÷ b = c.

| Istilah | Akar leksikal | Makna |
|---|---|---|
| Pembagian / division | Latin dividere, memisahkan. | Menemukan faktor yang hilang dari hasil dan faktor yang diketahui. |
| Bilangan yang dibagi / dividend | Latin dividendus, yang harus dibagi, dari dividere. | a dalam a ÷ b. |
| Pembagi / divisor | Keluarga kata divide; sejarah leksikal khusus divisor tidak diverifikasi terpisah. | b, bilangan yang membagi, dengan b bukan nol saat operasi pembagian. |
| Hasil bagi / quotient | Latin quotiens, berapa kali. | c jika bc=a; atau q pada pembagian dengan sisa. |
| Sisa / remainder | Kata Inggris dari remain, tinggal atau tersisa. | Banyak yang belum masuk ke kelompok lengkap; r pada a=bq+r. |

Kredit asal istilah: [H6](../../REFERENCES.md#h6), entri divide, dividend, divisor, quotient, remainder. Periksa tanda operasi melalui relasi perkalian, bukan dengan mencari posisi tanda minus secara visual.

Untuk -45 ÷ (-9), tanyakan: bilangan c apa yang membuat (-9)c=-45? Jika c=5 maka benar. Jika c=-5 maka hasil +45, salah. Maka quotient positif.

Untuk 54 ÷ (-6), hasil -9, karena (-6)(-9)=54. Untuk 0 ÷ (-8), hasil 0. Jika b nol ada dua kegagalan: apabila a ≠ 0 semua produk 0c selalu nol, sehingga tidak ada c; apabila a = 0 semua c memenuhi, sehingga hasil tidak unik. "Tak terdefinisi" bukan artinya hasil nol, bukan juga “tak hingga”. Operasi harus mempunyai nilai tunggal di domain yang dimaksud.

Apakah 19 ÷ 4 = 4? Tidak, sebab 4 · 4 = 16, bukan 19. Tidak ada solusi bulat untuk 4c = 19. Pada bab 0.3 kita mengizinkan c sebagai bilangan rasional; pembagian akan menjadi operasi pada domain yang lebih luas. Di sini, kita boleh membagi dengan sisa sebagai operasi lain yang berbeda.

Kapan tanda hasil bagi diketahui? Jika keduanya nonnol, tanda sama menghasilkan positif, tanda berbeda menghasilkan negatif: karena c harus memiliki tanda yang ketika dikalikan tanda b menghasilkan tanda a. Ketika a=0, quotient 0 tanpa tanda positif atau negatif. Syarat b bukan nol tetap berlaku.

### 4.2 Pembagian dengan sisa dan alasan keunikan

Untuk setiap bilangan bulat a dan pembagi bulat positif d ada pasangan bulat q dan r yang unik sehingga

```math
a=dq+r,\qquad 0\le r<d.
```

q adalah hasil bagi bulat, r sisa. Ini teorema pembagian Euclidean. Kata Euclidean merujuk Euclid; relasi pembagi dan sisa menjadi dasar algoritme Euclid. Istilah pembagian Euclidean di sini tidak mengklaim notasi modern ini ditulis persis seperti itu oleh Euclid. Untuk contoh 19 dan 4: 19=4·4+3, q=4, r=3. Mengapa tidak q=3, r=7? Karena 7 masih dapat dibuat satu kelompok 4; sisa yang sah harus lebih kecil dari d.

**Alasan keberadaan.** Pada garis bilangan, tandai semua kelipatan d: …,-2d,-d,0,d,2d,…. Jarak antara kelipatan berurutan tepat d. Karena d positif, semua bilangan bulat terletak di tepat satu interval dari dq sampai sebelum d(q+1). a-dq adalah jarak bilangan bulat dalam interval itu.

Ketika a negatif, aturan yang sama tetap ada: -19=4(-5)+1. Perhatikan -19 bukan 4(-4)-3 dalam konvensi sisa nonnegatif, meskipun persamaan terakhir benar. Kita sengaja menetapkan batas sisa agar representasi tunggal.

Dasar keberadaan interval ini ialah bahwa kelipatan positif dan negatif berkembang tanpa batas, sifat garis bilangan bulat yang telah dibangun pada Bab 0.1.

**Alasan keunikan.** Andaikan a=dq+r=dq'+r' dengan r dan r' keduanya di antara nol dan d-1. Kurangkan:

```math
d(q-q')=r'-r.
```

Sisi kanan bernilai di antara -d dan d secara ketat. Kelipatan d satu-satunya di interval tersebut adalah nol. Maka r'-r=0; karena d positif, q-q'=0. Jadi pasangan sama. Inilah mengapa kita tidak menetapkan sisa secara sembarang.

Kredit §4: R1 §4 hlm. 24–26 untuk keterbagian pada semua bilangan bulat; R2 §3.6 hlm. 147–152 untuk pembagian tanda, penggantian nilai dan evaluasi ekspresi. Teorema dengan sisa dan penjelasan keunikan adalah perluasan orisinal, dengan dasar sejarah [H7](../../REFERENCES.md#h7).

### 4.3 Urutan operasi

Mengapa 12-2·3 = 6, bukan 30? Notasi konvensional memberi perkalian prioritas lebih tinggi daripada penjumlahan/pengurangan. Tanpa konvensi, tulisan itu ambigu. Kurung membuat makna eksplisit. Urutan praktis untuk ekspresi bab ini:

1. Baca kelompok dalam tanda kurung, termasuk pembilang dan penyebut masing-masing.
2. Evaluasi pangkat dengan basis yang telah ditentukan.
3. Kerjakan perkalian dan pembagian pada tingkat yang sama dari kiri ke kanan apabila tidak ada pengelompokan lain.
4. Kerjakan penjumlahan dan pengurangan pada tingkat yang sama dari kiri ke kanan.

Contoh: 28 ÷ 7 · 2 = (28 ÷ 7) · 2 = 8, bukan 28 ÷ (7·2). Pembagian tidak asosiatif. Jika pembagian dipilih sehingga tidak menghasilkan bulat, biarkan dalam bentuk pecahan sampai bab berikutnya.

Sekarang contoh evaluasi bertanda:

```math
\frac{(-3)(2-8)+4(1-4)}{-2}
=\frac{(-3)(-6)+4(-3)}{-2}
=\frac{18-12}{-2}=-3.
```

Ambil rumus T=(u-v)/w, u=-11, v=1, w=-3. Ganti huruf dengan nilai lengkap dalam kurung, sehingga ((-11)-1)/(-3)=(-12)/(-3)=4. Jika w=0, rumus tidak terdefinisi. Ganti nilai terlebih dahulu, baru hitung; tidak boleh membatalkan tanda negatif dengan tanda yang berasal dari penjumlahan.

Kredit: R2 §2.5 hlm. 76–79 dan §3.6 hlm. 148–152. Latihan dengan pembagian rasional yang tidak bulat diselesaikan setelah 0.3, serta review real lengkap di 2.1 dan 2.3, sehingga seksi tersebut belum ditandai seluruhnya selesai.

## 5. Faktor, kelipatan, dan keterbagian

Perhatikan 42 = 6 · 7. Dari satu persamaan ini kita bisa mengatakan 6 adalah faktor 42; 42 adalah kelipatan 6; 6 membagi 42. Ketiga kalimat memiliki arah hubungan yang perlu dijaga.

**Definisi.** Untuk d bulat positif dan n bulat, d membagi n apabila ada k bulat sehingga n=dk. Notasi: d | n. Jika tidak, tulis d ∤ n. Garis vertikal di tengah bukan tanda pembagian biasa dan bukan nilai mutlak. Pernyataan d | n bernilai benar atau salah, bukan hasil bagi.

Contoh n=-42: 7 | -42 benar karena -42=7(-6). 4 ∤ 42, karena 42=4·10+2. Setiap d positif membagi nol (0=d·0), 1 membagi setiap bilangan bulat, dan setiap n positif membagi dirinya. Ini tidak menyatakan 0 membagi bilangan, sebab pembagi d telah disyaratkan positif. Kelipatan dalam konvensi umum kita boleh negatif dan nol; daftar kelipatan positif digunakan bila masalah memerlukan waktu atau banyak objek positif.

### 5.1 Daftar faktor yang lengkap

Untuk 48, mulai dari d=1, cari pasangan faktor hingga dua faktor saling mendekat.

| Faktor pertama | Pasangan | Produk |
|---:|---:|---:|
| 1 | 48 | 48 |
| 2 | 24 | 48 |
| 3 | 16 | 48 |
| 4 | 12 | 48 |
| 6 | 8 | 48 |

5 tidak membagi 48; 7 tidak membagi 48. Berhenti sebelum d mencapai 7 karena 7·7=49>48. Bila kedua faktor lebih dari akar kuadrat 48, produk akan lebih dari 48. Maka setiap pasangan mesti memiliki sedikitnya satu faktor tidak melebihi akar kuadratnya. Daftar lengkap ialah 1,2,3,4,6,8,12,16,24,48. Keterbagian diuji dengan hasil bagi dan sisa, bukan dengan menebak pola angka.

### 5.2 Tiga sifat keterbagian

Jika d | u dan d | v, tulis u=dk, v=dl dengan k,l bulat. Maka u+v=d(k+l) dan u-v=d(k-l); keduanya kelipatan d. Jika d | u dan t bulat, tu=d(tk), sehingga d | tu. Ini alasan mengapa faktor persekutuan dapat bertahan setelah kombinasi penjumlahan dan pengurangan.

Jika d | e dan e | n (d,e positif), maka e=dh dan n=ek, sehingga n=d(hk); dengan demikian d | n. Ini sifat transitif (Latin transire, melintas; hubungan d→e→n, H6). Secara teknis ia adalah akibat perkalian, bukan hukum bahwa setiap relasi pasti transitif.

Kredit §5: R1 §4 hlm. 24–26; R2 §1.2 hlm. 8–10. Keluarga kata divisible berasal dari divide (H6). Istilah kelipatan dibentuk dari lipat; yang dimaksud adalah hasil dari bilangan tersebut dikalikan bilangan bulat.

## 6. Genap, ganjil, dan bukti tentang kelas sisa

Untuk sebuah bilangan bulat n, sisa pembagian oleh 2 hanya mungkin 0 atau 1. Jika sisa 0, n disebut **genap** (even): n=2k. Jika sisa 1, ia **ganjil** (odd): n=2k+1. Dua kelas ini menutup semua bilangan bulat, termasuk negatif dan nol. Paritas (parity, Latin paritas dari par, sama) adalah keterangan apakah bilangan bulat genap atau ganjil. 0 genap karena 0=2·0; -7 ganjil karena -7=2(-4)+1. Genap atau ganjil tidak menjelaskan tanda.

### 6.1 Penjumlahan berdasarkan paritas

Misalkan u dan v genap, u=2k dan v=2l. Jumlah u+v=2(k+l), sehingga genap. Jika u genap v ganjil, u+v=2k+2l+1=2(k+l)+1, ganjil. Jika keduanya ganjil, u+v=(2k+1)+(2l+1)=2(k+l+1), genap. Penjumlahan bersifat komutatif sehingga kasus ganjil + genap sama dengan genap + ganjil. Ringkasannya:

| + | Genap | Ganjil |
|---|---|---|
| Genap | Genap | Ganjil |
| Ganjil | Ganjil | Genap |

Produk genap dengan bilangan apa pun genap, karena jika u=2k, maka uv=2(kv). Produk dua ganjil adalah (2k+1)(2l+1)=4kl+2k+2l+1=2(2kl+k+l)+1, jadi ganjil. Tabel perkalian berbeda dari tabel penjumlahan.

### 6.2 Kuadrat dan kebalikan pernyataan

Jika n genap, n=2k, maka n²=4k²=2(2k²) genap. Jika n ganjil, n²=(2k+1)²=4k²+4k+1=2(2k²+2k)+1 ganjil.

Ini dua implikasi. Apakah kebalikannya juga benar? Misalkan n² genap. Andaikan n ganjil, maka hasil yang baru dibuktikan mengatakan n² ganjil. Ini bertentangan dengan sisa pembagian n² yang unik. Karena setiap n hanya genap atau ganjil, n genap. Dengan alasan serupa n² ganjil mengharuskan n ganjil. Kita boleh mengatakan n genap **jika dan hanya jika** n² genap. Tidak semua teorema boleh dibalik otomatis; keberhasilan di sini bertumpu pada kedua kasus yang lengkap.

Untuk kubik dan pangkat positif lain, jika n genap maka satu faktor 2 sudah cukup membuat produknya genap; jika n ganjil, ulangi fakta produk dua ganjil hingga semua faktor digabung (induksi formal pada Bab 14.1). Karena (-1)²=1, jika eksponen positif m genap, kelompokkan semua -1 berpasangan menghasilkan 1. Bila m ganjil, tinggal satu -1, hasil -1.

Kredit §6.1–6.2: R1 §4 hlm. 22–25, definisi paritas, teorema penjumlahan, kuadrat, konvers, produk dan pangkat. Kita memperluas cakupan dari contoh positif ke semua bilangan bulat memakai teorema pembagian. Paritas: H6.

### 6.3 Kongruensi modulo sebagai keterbagian selisih

Sebuah pola lampu berganti melalui empat posisi bernomor 0,1,2,3. Setelah posisi 3, kembali ke 0. Pada langkah 11, posisi 3 (11=4·2+3); pada langkah 23 juga posisi 3 (23=4·5+3). Keduanya tidak sama sebagai bilangan, tetapi memiliki posisi siklus sama.

**Definisi:** untuk bilangan bulat a,b dan modulus d positif,

```math
a\equiv b\pmod d\quad\text{jika dan hanya jika}\quad d\mid(a-b).
```

Kongruen (congruent, Latin congruere, bersesuaian) berarti cocok menurut hubungan tertentu; modulo adalah bentuk Latin baru dari modulus, ukuran. Modulus di sini adalah d yang menentukan satu siklus, bukan nilai mutlak. H6 memuat rujukan leksikal untuk congruent/modulo. Contoh 23≡11 (mod 4), karena selisih 12=4·3. Sebaliknya 23 tidak kongruen dengan 10 modulo 4, karena selisih 13 tidak habis dibagi 4. Jangan mengganti simbol ≡ dengan = tanpa keterangan modulo.

Mengapa selisih habis dibagi setara dengan sisa sama? Tulis a=dq+r dan b=dq'+r'. Jika r=r', a-b=d(q-q'). Sebaliknya, jika d membagi a-b, maka d membagi r-r'; karena -d<r-r'<d, harus r-r'=0. Artinya kedua sisa sama.

**Hukum yang dipertahankan.** Misalkan a≡b dan x≡y modulo d. Ada bilangan bulat h,k sehingga a-b=dh, x-y=dk. Selisih dari jumlah adalah (a+x)-(b+y)=d(h+k), jadi

```math
a+x\equiv b+y\pmod d.
```

Untuk produk, kita sengaja menambah lalu mengurangi bx:

```math
ax-by=(a-b)x+b(x-y)=dhx+bdk=d(hx+bk).
```

Maka ax≡by (mod d). Ini bukan kebetulan pola lampu, melainkan bukti umum. Sebagai aplikasi ambil 19≡1 dan 14≡2 modulo 6. Hasil 19·14=266 mempunyai sisa 2, sama dengan 1·2; tidak perlu mengalikan seluruh bilangan untuk mengetahuinya.

Kontra-contoh pembatalan: 2·1≡2·4 (mod 6) karena 2 dan 8 berselisih kelipatan 6. Tetapi 1 tidak kongruen 4 modulo 6. Hukum pembatalan biasa tidak otomatis berlaku, karena kelipatan 6 yang terbentuk dapat berasal dari faktor 2. Ini persiapan penalaran aljabar yang lebih teliti.

**Bukti dengan semua kasus sisa.** Jika 3 membagi n², tunjukkan bahwa 3 membagi n. Ada tepat tiga kemungkinan sisa n modulo 3, yaitu 0,1,2. Mengkuadratkan sisa menghasilkan 0,1,4, dengan sisa modulo 3 masing-masing 0,1,1.

Hanya kasus pertama dapat menghasilkan sisa 0. Jadi n≡0 (mod 3), sehingga 3 | n. Kita tidak menguji banyak angka; tiga kasus menutupi semua bilangan, termasuk bilangan negatif. Contoh ini mengembangkan jenis pembuktian yang sama untuk modulus lain, misalnya apakah 4 dapat membagi n² bila n ganjil.

Kredit §6.3: R1 §4, latihan terakhir hlm. 26 sebelum §5 (kongruensi, pelestarian jumlah/produk, bukti dengan sisa). Model siklus, bukti aljabar dan contoh pembatalan ditulis ulang sebagai penurunan orisinal, tidak mengulang soal sumber.

## 7. Bilangan prima dan komposit: atom dalam perkalian

Setiap bilangan positif mempunyai faktor 1 dan dirinya. Sebagian bilangan tidak dapat diuraikan sebagai produk dua bilangan positif yang keduanya lebih dari 1.

- Bilangan prima (prime number): bulat p>1 yang faktor positifnya hanya 1 dan p.
- Bilangan komposit (composite number): bulat n>1 yang mempunyai faktor positif lain selain 1 dan n.
- 1 bukan prima dan bukan komposit. Nol serta bilangan negatif berada di luar klasifikasi ini.

Etimologi prime dari Latin primus (pertama), composite dari compositus/componere (menyatukan bagian). Kredit [H6](../../REFERENCES.md#h6). Ini tidak berarti prima harus kecil atau merupakan bilangan yang paling pertama. 97 prima; 9 tidak prima. Ada tepat dua faktor positif pada prima. Contoh n=2 faktornya 1,2; karena setiap genap yang lebih dari 2 dapat ditulis 2k dengan k>1, 2 satu-satunya prima genap.

### 7.1 Menguji prima dengan alasan berhenti

Apakah 101 prima? Jika komposit, ia memiliki pasangan faktor, dengan salah satu faktor paling kecil tidak lebih dari akar 101 (sedikit lebih besar dari 10 karena 10²=100 dan 11²=121). Faktor itu sendiri memiliki pembagi prima yang tidak lebih besar darinya, karena menguraikan faktor komposit terus menurunkan bilangan positif (lihat bukti keberadaan pada §7.3). Cukup uji prima 2,3,5,7; keempatnya tidak membagi 101 (sisa masing-masing 1,2,1,3). Maka 101 prima.

Apakah 143 prima? 12²=144, jadi batasnya kurang dari 12. Tidak habis oleh 2,3,5,7, tetapi 143=11·13; komposit. Kita tidak perlu memeriksa sampai 142. Alasan penghentian merupakan bagian penting prosedur, bukan hanya efisiensi.

### 7.2 Dekomposisi prima

Faktorisasi (factorization) berarti menyatakan objek sebagai produk faktor. Faktorisasi prima berhenti ketika semua faktor yang tersisa adalah prima. Contoh 420. Mulai dengan membagi oleh prima terkecil bila tepat, lalu ulangi:

| Bilangan saat itu | Pembagi prima | Hasil tepat |
|---:|---:|---:|
| 420 | 2 | 210 |
| 210 | 2 | 105 |
| 105 | 3 | 35 |
| 35 | 5 | 7 |
| 7 | 7 | 1 |

Jadi 420 = 2²·3·5·7. Cek 4·3·5·7=420. Pohon faktor lain dapat mulai 420=21·20, dengan 21=3·7 dan 20=2·2·5. Hasil sama setelah pengelompokan. Sebagai bentuk latihan, faktorkan 195 mulai dengan 3 atau 5: 195=3·65=3·5·13; cara lain 195=5·39=5·3·13. Di kedua jalur, semua ujung prima.

Untuk bilangan lebih panjang, misalnya 417316, pembagian tepat oleh 2 memberi 208658, lalu 104329. Bilangan 104329=289·361=17²·19²; untuk menemukannya dengan prosedur, uji prima berurutan: 3,5,7,11,13 tidak membagi 104329, lalu 17 membagi dan quotient 6137=17·361. Setelah dua kali bagi 17, lanjutkan dengan 19 dua kali sampai 1. Jadi 417316=2²·17²·19² (cek 4·289·361=417316). Prinsip tidak berubah ketika angka membesar.

Untuk 360, 360=2·180=2²·90=2³·45=2³·3·15=2³·3²·5. Diperoleh tiga faktor 2, dua faktor 3 dan satu faktor 5. Pangkat terbesar dari 2 yang membagi 360 adalah 2³=8, karena sisa quotient 45 ganjil. Pangkat terbesar dari 3 adalah 3²=9, karena quotient 40 tak terbagi 3.

Untuk 1, tidak ada faktor prima yang perlu dikalikan. Dalam pembukuan dekomposisi, hasil kali tanpa faktor ditetapkan 1, identitas perkalian. Ini bukan faktorisasi prima dua atau lebih faktor; 1 bukan anggota daftar prima.

### 7.3 Mengapa cara memfaktorkan tidak boleh menghasilkan struktur berbeda?

**Teorema fundamental aritmetika:** setiap bilangan bulat n>1 dapat dinyatakan sebagai hasil kali bilangan prima dan multiset faktor prima itu unik, terlepas dari urutan faktor. Multiset terbentuk dari multi (banyak) dan set (himpunan); di sini berarti kumpulan yang juga mencatat banyak kemunculan; misalnya dua faktor 2 tidak boleh dihitung sebagai satu.

Bagian keberadaan bisa kita pahami sekarang. Jika n prima, daftar terdiri dari n saja. Jika komposit, n=ab dengan 1<a<n dan 1<b<n. Lakukan hal yang sama untuk faktor komposit. Setiap cabang turun ke bilangan positif yang lebih kecil, sehingga tidak dapat berlanjut selamanya. Pada akhirnya semua ujung berupa prima.

Keunikan tidak terbukti oleh contoh 420. Ia secara umum memerlukan **lema Euclid**: prima yang membagi produk dua bilangan bulat pasti membagi sedikitnya satu faktor. Lema (lemma, dari Yunani lēmma, sesuatu yang diambil sebagai premis, H6) adalah hasil pendukung untuk teorema lain.

Kita memberi bukti setelah mempelajari FPB di §8.4. Bila p merupakan faktor prima dari dekomposisi pertama n, p membagi produk di dekomposisi kedua, jadi p membagi salah satu faktor prima di sana. Karena faktor itu prima pula, ia harus sama dengan p. Batalkan pasangan faktor p yang tak nol; terus ulangi.

Semua faktor harus cocok, karena jika satu sisi habis sementara sisi lain masih mempunyai prima, 1 akan sama dengan produk yang lebih besar dari 1. Itulah keunikan, bersyarat pada lema yang akan dibuktikan.

Kredit §7: R2 §1.3 hlm. 11–14 sebelum §1.4, definisi prima, komposit, teorema fundamental dan pembagian berulang. R2 memakai prosedur kelas untuk komposit; kita menggunakan definisi teorema umum untuk n>1, termasuk prima sebagai produk satu faktor, dan mengecualikan nol. Lihat [H7, Euclid Buku VII, Proposisi 30](../../REFERENCES.md#h7) untuk lema klasik.

## 8. FPB dan KPK: dua pertanyaan yang hampir berlawanan

Ada 84 ubin biru dan 126 ubin putih. Kita hendak membuat sebanyak mungkin paket identik berisi kedua warna, tanpa ubin tersisa. Jika dibuat g paket, maka g membagi 84 dan 126. Kita mencari g yang terbesar.

Di sisi lain ada dua lampu, yang pertama menyala setiap 84 detik, kedua setiap 126 detik. Keduanya menyala sekarang. Pada waktu positif t berikutnya keduanya menyala bersama, waktu t harus kelipatan kedua periode. Kali ini kita mencari t positif yang terkecil. Kedua persoalan sama-sama memakai 84 dan 126, tetapi arah relasi keterbagiannya terbalik.

### 8.1 Definisi

FPB (faktor persekutuan terbesar; greatest common divisor/GCD): untuk dua bilangan bulat positif a,b, cari pembagi positif bersama terbesar. KPK (kelipatan persekutuan terkecil; least common multiple/LCM): cari bilangan bulat positif paling kecil yang merupakan kelipatan a dan b.

Kata persekutuan berarti milik bersama; greatest/least menyatakan ekstrem secara urutan; divisor dan multiple berasal dari divide dan multiply (H6). FPB disebut juga greatest common factor (GCF) ketika dipakai untuk faktor.

Perhatikan kata **positif** dalam KPK. Jika nol diperbolehkan sebagai kelipatan umum, nol memenuhi kedua keterbagian dan selalu lebih kecil dari semua kelipatan positif. KPK sengaja melarang nol sebagai kandidat. Kita membatasi kedua input positif pada bab ini; generalisasi dengan nol atau tanda diberikan kelak jika diperlukan.

Keberadaan FPB: 1 membagi kedua input, dan pembagi positif tidak dapat melebihi input positifnya. Daftar kandidat berhingga dan tidak kosong, sehingga ada maksimum. KPK juga ada karena ab adalah kelipatan positif bersama; di antara 1 sampai ab yang memenuhi syarat, ada yang terendah. Kedua definisi memberi hasil unik karena maksimum/minimum pada bilangan terurut adalah unik.

### 8.2 Cara pertama: daftar kecil

Untuk 18 dan 24:

- Pembagi 18: 1,2,3,6,9,18.
- Pembagi 24: 1,2,3,4,6,8,12,24.
- Pembagi bersama: 1,2,3,6; yang terbesar 6.

Kelipatan positif 18: 18,36,54,72,…; kelipatan positif 24: 24,48,72,… . KPK=72. Untuk memvisualisasikan, bayangkan dua baris tanda pada garis 0–72 pada posisi 18,36,54,72 dan 24,48,72: tumpukan pertama setelah nol terjadi tepat di 72. Daftar ini menjadi metode praktis pada bilangan kecil, tetapi daftar kelipatan tidak efisien jika angka sangat besar. Gagasan yang akan dipakai berikutnya adalah informasi banyaknya setiap faktor prima.

### 8.3 Mengapa FPB mengambil minimum, KPK maksimum?

Untuk 84 dan 126, tulis faktorisasi:

```math
84=2^2\cdot3\cdot7,\qquad126=2\cdot3^2\cdot7.
```

| Prima | Jumlah faktor pada 84 | Jumlah faktor pada 126 | Batas FPB | Syarat KPK |
|---:|---:|---:|---:|---:|
| 2 | 2 | 1 | paling banyak 1 | paling sedikit 2 |
| 3 | 1 | 2 | paling banyak 1 | paling sedikit 2 |
| 7 | 1 | 1 | paling banyak 1 | paling sedikit 1 |

Pembagi bersama harus dapat diambil dari kedua bilangan: tidak boleh memiliki 2 sebanyak dua jika salah satunya cuma punya satu faktor 2. Maka untuk setiap prima ambil jumlah yang paling rendah. Produk 2·3·7=42 membagi keduanya dan tidak ada pembagi bersama yang mempunyai faktor lebih banyak tanpa melanggar batas. Secara umum setiap pembagi bersama membagi produk minimum tersebut, dengan keunikan faktorisasi. Produk minimum menjadi FPB.

Kelipatan bersama harus **memuat** semua faktor yang diperlukan oleh kedua input. Maka untuk setiap prima minimal harus sebanyak nilai maksimum. Produk 2²·3²·7=252 sudah cukup, dan setiap kelipatan bersama positif harus merupakan kelipatan dari produk itu; berarti ia tidak bisa lebih kecil. KPK=252.

Hasil model awal: 42 paket, masing-masing berisi 2 ubin biru dan 3 putih. Lampu akan bersamaan lagi setelah 252 detik, yaitu setelah 3 periode pertama dan 2 periode kedua. Angka 42 bukan waktu pertemuan lampu, angka 252 bukan jumlah paket. Metode yang benar dipilih dari relasi yang hendak dipenuhi, bukan dari kata kunci saja.

Jika salah satu bilangan tidak memiliki suatu prima, catat jumlah faktor tersebut nol. FPB tidak memuat prima itu, KPK tetap memuat jumlah yang diperlukan input lain. Misalkan 50=2·5² dan 72=2³·3², FPB=2, KPK=2³·3²·5²=1800. Bilangan dengan FPB 1 disebut relatif prima atau koprima (coprime, istilah yang menyatakan prima satu terhadap yang lain): keduanya tidak harus prima sendiri, contoh 8 dan 15.

Untuk tiga bilangan 16=2⁴, 54=2·3³, 75=3·5², tidak ada prima yang dimiliki semua input, FPB=1. KPK=2⁴·3³·5²=10800. Metode sama untuk lebih banyak input positif, bukan hanya dua. Tambahkan 40=2³·5 sebagai input ke contoh tiga tadi: batas minimum masih tak memuat prima apa pun, maksimum masih 2⁴·3³·5², sehingga FPB dan KPK tetap 1 dan 10800. Bandingkan dengan menambahkan 11 yang prima baru: maksimum juga memuat faktor 11, KPK menjadi 118800.

Kasus khusus yang berguna: jika a | b dengan kedua input positif, FPB(a,b)=a dan KPK(a,b)=b. Untuk dua input positif terdapat identitas

```math
\operatorname{FPB}(a,b)\operatorname{KPK}(a,b)=ab.
```

Sebab untuk setiap prima, jumlah eksponen minimum ditambah maksimum sama dengan jumlah kedua eksponen asli. Jangan mengasumsikan rumus ini berlaku tanpa perubahan untuk tiga input: contoh tiga bilangan 2,4,8 memberi FPB=2, KPK=8, produk 16, sementara 2·4·8=64.

Kredit: R2 §1.4 hlm. 14–18 sebelum §1.5 (kelipatan positif, metode daftar, maksimum eksponen dan soal beberapa input); penurunan FPB dari minimum eksponen serta kedua model merupakan pengembangan orisinal yang berlandaskan teorema fundamental aritmetika.

### 8.4 Cara kedua: algoritme Euclid dan bukti lema

Algoritme adalah prosedur langkah terhingga untuk menghasilkan jawaban; istilah algorithm berhubungan dengan bentuk Latin nama al-Khwarizmi, lihat [H2](../../REFERENCES.md#h2). Algoritme ini tidak membutuhkan faktorisasi prima.

Jika a=bq+r, pembagi bersama a dan b juga membagi r=a-bq menurut §5.2. Sebaliknya pembagi bersama b dan r juga membagi a=bq+r. Maka pasangan (a,b) dan (b,r) memiliki **himpunan pembagi bersama yang sama**, sehingga FPB keduanya sama.

Ulangi pembagian dengan sisa sampai sisanya nol. Sisa positif menurun ketat setiap langkah, jadi prosedur berhenti. Pembagi positif terakhir adalah FPB, sebab FPB(d,0)=d untuk d positif: d membagi keduanya dan tidak ada pembagi d yang melebihi d.

Contoh: cari FPB(252,198).

```math
252=198\cdot1+54,\quad
198=54\cdot3+36,\quad
54=36\cdot1+18,\quad
36=18\cdot2+0.
```

Hasil 18. Kita dapat cek 252=18·14 dan 198=18·11. Untuk bukti bahwa tidak ada yang lebih besar, jejak kesetaraan himpunan pembagi bersama tadi sudah cukup. Tidak diperlukan dugaan tentang prima.

**Sisipan rigor (boleh istirahat sebelum membacanya).** Setiap sisa dapat dinyatakan sebagai kombinasi bulat dua bilangan awal. Contohnya, 18=54-36, dan 36=198-3·54. Maka 18=4·54-198. Karena 54=252-198, didapat 18=4·252-5·198.

Pola aljabarnya selalu sama: sisa baru = bilangan sebelumnya dikurangi hasil kali bilangan lainnya dengan quotient bulat. Mulai dari dua bilangan awal, setiap operasi mempertahankan bentuk sa+tb dengan s,t bulat.

Jadi FPB(a,b) dapat dinyatakan sebagai sa+tb (identitas Bézout, nama matematikawan Étienne Bézout; lihat H7). Tanda dan besar s,t boleh berbeda.

Sekarang buktikan lema Euclid yang dipakai dalam §7.3. Misal p prima dan p | ab, dengan a,b positif. Jika p membagi a, kesimpulan sudah tercapai. Jika tidak, pembagi bersama positif a dan p hanya 1, sebab p prima.

Maka ada bilangan bulat s,t dengan sa+tp=1. Kalikan b: sab+tpb=b. Kedua suku sisi kiri kelipatan p: yang pertama karena p|ab, yang kedua karena ada p. Maka b juga kelipatan p. Ini membuktikan lema. Dengan demikian alasan keunikan faktorisasi di §7.3 tidak lagi sekadar pernyataan yang dipinjam dari sumber. Untuk faktor negatif, ambil nilai mutlak; kasus faktor nol langsung memenuhi karena p|0.

Kredit sejarah: [H7, Euclid, Elements Buku VII Proposisi 2 dan 30](../../REFERENCES.md#h7). Versi yang memakai pembagian bersisa dan kombinasi bulat adalah presentasi modern dengan derivasi sendiri.

## 9. Lokakarya pemahaman: sebelum beralih ke pecahan

Seseorang punya 105 lembar kuning dan 140 lembar hijau. Mereka ingin membuat paket identik sebanyak mungkin yang menghabiskan semuanya. Ada pula proses pembaruan dua berkas setiap 105 dan 140 menit. Tentukan dua hasil dengan alasan lengkap.

Langkah 1: tentukan objek yang ditanya. Paket = pembagi bersama, momen pembaruan = kelipatan bersama positif.
Langkah 2: faktorkan 105=3·5·7, 140=2²·5·7.
Langkah 3: irisan hitungan faktor untuk FPB=5·7=35. Maka per paket 3 kuning, 4 hijau.
Langkah 4: gabungan hitungan maksimum untuk KPK=2²·3·5·7=420. Maka 420/105=4, 420/140=3.
Langkah 5: cek. 35·420=14700 dan 105·140=14700. Ini bukan pengganti argumen minimum/maksimum, melainkan pemeriksaan hasil.

Di pecahan, kita akan menggunakan FPB untuk mereduksi dua bagian yang berbagi faktor dan KPK untuk menyelaraskan penyebut. Kedua prosedur lahir dari struktur keterbagian yang baru kita bangun.

## 10. Latihan bertingkat

Kerjakan tanpa melihat bagian berikutnya. Tuliskan alasan, setidaknya satu persamaan yang memeriksa tiap jawaban. Soal seluruhnya orisinal.

### A. Operasi dan tanda

1. Sebuah lemari mempunyai 8 laci berisi masing-masing 6 kartu. Tulis bentuk penjumlahan berulang dan perkalian.
2. Hitung 9·23 dengan membagi 23 menjadi puluhan dan satuan; beri nama sifatnya.
3. Hitung (-7)·12, (-7)(-12), 7(-12), (-7)·0.
4. Tentukan tanda dan nilai (-2)(-5)(-6)(-1).
5. Dari distribusi dan lawan, jelaskan mengapa (-a)b=-(ab) tanpa mengambil a=bilangan tertentu.
6. Sederhanakan (5x)(-4y)(3x) dengan menjelaskan hukum mana yang dipakai.

### B. Pangkat dan cakupan

7. Tulis 6·6·6·11·11·t·t·t sebagai produk berpangkat.
8. Kembangkan (3xy²)² tanpa eksponen, lalu kumpulkan.
9. Sederhanakan 2⁵·2² dan (2²)⁵. Mengapa hasil berbeda?
10. Hitung -5², (-5)², (-5)³.
11. Beri satu kontra-contoh terhadap (x+y)²=x²+y² dan tentukan syarat kesetaraan tersebut pada bilangan bulat.
12. Ekspansikan (x-4)(x+2)(x+3).
13. Turunkan ekspansi (a-b)⁴ dari (a+b)⁴; hitung (2-1)⁴ untuk cek.
14. Suatu populasi model awal 12 berlipat dua tiap ronde. Tulis jumlah ronde 1,2,3 dan rumus ronde n positif.

### C. Pembagian, keterbagian dan paritas

15. Hitung -72 ÷ 9, -72 ÷ (-9), 72 ÷ (-9), 0 ÷ 9; verifikasi dengan produk.
16. Apa perbedaan solusi terhadap 0c=13 dan 0c=0?
17. Tentukan q,r pada pembagian 47 oleh 6 dan -47 oleh 6, dengan 0≤r<6.
18. Hitung 40 ÷ 5 · 2 - 3².
19. Hitung [(-4)(1-6)+2(-7)] ÷ (-3).
20. Daftar seluruh faktor positif 54; jelaskan alasan berhenti.
21. Apakah 7 | -63? Apakah 8 | 70? Apakah 9 | 0?
22. Buktikan selisih dua ganjil selalu genap dengan definisi.
23. Buktikan jika n ganjil maka n³ ganjil; buktikan kebalikannya.
24. Tentukan (-1)²⁵ dan (-1)³⁸ dengan alasan paritas.
25. Dengan pembagian bersisa, jelaskan mengapa 31≡-4 (mod 5).
26. Jika a≡3 dan b≡4 modulo 7, cari sisa a+b dan ab modulo 7. Beri alasan.
27. Buktikan bila n² habis dibagi 4, maka n genap. Jangan memakai daftar angka tanpa batas.

### D. Prima, FPB, dan KPK

28. Klasifikasikan 1,2,25,89,91,0 sebagai prima/komposit/bukan keduanya. Jelaskan.
29. Temukan faktorisasi prima 540 dan pangkat terbesar dari 2 dan dari 3 yang membaginya.
30. Dengan faktor prima, tentukan FPB dan KPK dari 72 dan 108.
31. Tentukan FPB dan KPK dari 20, 28, 42.
32. Gunakan pembagian bersisa untuk FPB(462,330); berikan representasi hasil sebagai kombinasi dua input.
33. Kamu memiliki 96 kartu merah dan 144 biru. Berapa paket campuran identik maksimum dan isi setiap paket?
34. Dua tanda berbunyi pada interval 28 detik dan 42 detik. Bila keduanya berbunyi serentak pada t=0, kapan kembali serentak? Apa yang salah jika menggunakan FPB?
35. Dua input positif memiliki FPB 12. Yang pertama 36, yang kedua 60. Apakah data konsisten? Tentukan KPK dan verifikasi.
36. Empat pita memiliki panjang 18, 30, 44, 66 cm. Cari panjang kelipatan bersama positif terkecil dan faktor panjang bersama terbesar dengan alasan eksponen.

## 11. Pembahasan latihan

**A1.** 6+6+6+6+6+6+6+6=8·6=48, karena jumlah laci delapan dan tiap laci enam. 6·8 sama nilai tetapi model kelompoknya berbeda.

**A2.** 9(20+3)=180+27=207, distribusi diikuti penjumlahan.

**A3.** 7·12=84. Tanda berbeda memberi -84, tanda sama memberi 84, tanda berbeda -84, terakhir nol.

**A4.** (-2)(-5)=10 dan (-6)(-1)=6. Jadi 60 positif; jumlah faktor negatif genap.

**A5.** ab+(-a)b=(a+(-a))b=0b=0. Bilangan kedua merupakan lawan unik dari ab, jadi (-a)b=-(ab).

**A6.** Gunakan asosiativitas untuk meratakan faktor, komutativitas untuk mengumpul (5)(-4)(3)= -60, dan xx=x². Hasil -60x²y.

**B7.** 6³·11²·t³. Menghitung faktor tiap basis secara terpisah menghindari menambah basis yang berbeda.

**B8.** (3xyy)(3xyy)=3·3·x·x·y·y·y·y=9x²y⁴.

**B9.** 2⁵·2²=2⁷=128; (2²)⁵=2¹⁰=1024. Yang kedua lima kelompok dua faktor, yang pertama gabungan 5+2 faktor.

**B10.** -25, 25, -125. Pada ekspresi pertama minus berada di luar pangkat. Pada kedua/ketiga basisnya -5 dan tanda ditentukan paritas eksponen.

**B11.** Ambil x=2, y=3. Kiri 25, kanan 13. Kesetaraan hanya jika 2xy=0 (kurangkan x²+y²), yaitu x=0 atau y=0 di bilangan bulat. Sifat hasil kali nol: dua bilangan bulat nonnol memiliki magnitudo positif sehingga produknya nonnol.

**B12.** (x-4)(x+2)=x²-2x-8. Kali dengan x+3: x³-2x²-8x+3x²-6x-24=x³+x²-14x-24.

**B13.** Substitusi -b: a⁴-4a³b+6a²b²-4ab³+b⁴. Untuk a=2,b=1: 16-32+24-8+1=1, benar sama dengan 1⁴.

**B14.** 24,48,96, dan 12·2ⁿ untuk n positif. Setiap ronde mengalikan dua, bukan menambah dua.

**C15.** -8,8,-8,0. Cek 9(-8)=-72; (-9)8=-72; (-9)(-8)=72; 9·0=0.

**C16.** Tidak ada solusi untuk 0c=13 sebab semua 0c=0. Semua c adalah solusi untuk 0c=0, tetapi tidak ada hasil bagi tunggal. Tidak satu pun mengizinkan pembagian nol.

**C17.** 47=6·7+5; -47=6(-8)+1. Kedua sisa memenuhi interval yang sama.

**C18.** 40÷5=8; 8·2=16; 3²=9. Kurangkan: 7.

**C19.** 1-6=-5; (-4)(-5)=20; 2(-7)=-14; pembilang 6; 6÷(-3)=-2.

**C20.** Pasangan (1,54),(2,27),(3,18),(6,9). Coba angka 4,5,7 tak membagi; 8²>54, jadi berhenti. Daftar 1,2,3,6,9,18,27,54.

**C21.** Benar, -63=7(-9); salah, 70=8·8+6; benar, 0=9·0.

**C22.** Jika u=2k+1 dan v=2l+1, u-v=2(k-l), dengan k-l bulat. Definisi genap terpenuhi.

**C23.** Jika n ganjil, n² ganjil dan hasil kali dengan n juga ganjil. Sebaliknya, bila n genap, n³ genap; jadi n³ ganjil memaksa n ganjil karena kedua kelas saling lepas.

**C24.** 25 ganjil: 12 pasangan -1 dan satu tersisa memberi -1. 38 genap: 19 pasangan memberi 1.

**C25.** 31=5·6+1; -4=5(-1)+1; keduanya sisa 1. Selisih 35=5·7 juga memverifikasi definisi.

**C26.** Jumlah kongruen dengan 3+4=7 sehingga sisa 0. Produk kongruen dengan 3·4=12 sehingga sisa 5. Hukum pelestarian berlaku karena modulus sama.

**C27.** Jika n ganjil, n=2k+1 dan n²=4(k²+k)+1. Sisa 1, tidak habis dibagi 4. Karena n hanya bisa genap atau ganjil, jika 4|n² maka n genap.

**D28.** 1 dan 0 bukan keduanya; 2 prima; 25=5² komposit; 89 prima karena pembagi prima yang perlu diuji hanya 2,3,5,7 (9²<89<10²), semuanya tidak membagi; 91=7·13 komposit.

**D29.** 540=54·10=(2·3³)(2·5)=2²·3³·5. Pangkat terbesar 2²=4 dan 3³=27; quotient masing-masing 135 (ganjil) dan 20 (tidak habis dibagi 3).

**D30.** 72=2³·3² dan 108=2²·3³. FPB=2²·3²=36, KPK=2³·3³=216. Cek 36·216=7776=72·108.

**D31.** 20=2²·5, 28=2²·7, 42=2·3·7. Faktor yang dimiliki ketiganya hanya 2 sekali, FPB=2. Maksimum: 2²·3·5·7=420, KPK=420.

**D32.** 462=330+132; 330=2·132+66; 132=2·66. FPB=66. Mundur: 66=330-2·132=330-2(462-330)=3·330-2·462. Cek 990-924=66.

**D33.** 96=2⁵·3; 144=2⁴·3². FPB=2⁴·3=48. Isi 96/48=2 merah dan 144/48=3 biru. Tidak bisa membuat lebih dari 48 karena jumlah paket harus membagi kedua stok.

**D34.** 28=2²·7, 42=2·3·7. KPK=2²·3·7=84 detik. FPB=14 detik, tetapi 14 bukan kelipatan 28 maupun 42, sehingga tidak mungkin momen serentak.

**D35.** 36=2²·3² dan 60=2²·3·5, minimum 2²·3=12, konsisten. KPK=2²·3²·5=180; 12·180=2160=36·60.

**D36.** 18=2·3², 30=2·3·5, 44=2²·11, 66=2·3·11. Hanya 2 ada di semua dengan minimum satu, FPB=2 cm. KPK=2²·3²·5·11=1980 cm. Uji quotient 110,66,45,30; semuanya bulat.

## 12. Evaluasi penguasaan tanpa kunci

Kerjakan dalam sesi lain. Jika dapat menghitung namun tidak dapat menjelaskan alasan, gunakan kembali bagian yang dirujuk sebelum mengulang. Dua jawaban angka sama dari metode salah tidak dihitung sebagai penguasaan.

1. Susun situasi perkalian 7·13 dan jelaskan urutan faktor, produk, serta cara menghitung dengan distribusi.
2. Buktikan a0=0 dari distribusi dan invers aditif. Jangan menjawab "karena semua angka dikali nol nol".
3. Sederhanakan (-2a²b)³(3ab²) dan jelaskan cakupan pangkat.
4. Tentukan ekspansi (2x-1)³ dan cek dengan satu nilai x.
5. Tentukan nilai [(-8)(3-6)-4(2+1)]/(-2) dan jelaskan syarat pembagian.
6. Cari pasangan unik q,r untuk -82 oleh 9 dan jelaskan mengapa kandidat dengan sisa negatif bukan representasi yang ditetapkan.
7. Beri bukti bahwa n² ganjil mengharuskan n ganjil, dan bahwa hasil kali tiga bilangan ganjil juga ganjil.
8. Buktikan jika a≡b modulo 8, maka a²≡b² modulo 8. Berikan kontra-contoh terhadap kebalikannya.
9. Faktorisasikan 756 dan tentukan bilangan prima yang dapat membaginya. Jelaskan kapan proses berakhir.
10. Hitung FPB dan KPK(90,126,210) dan jelaskan alasan minimum/maksimum.
11. Temukan FPB(391,299) menggunakan sisa; tunjukkan bahwa hasil membagi masing-masing angka.
12. Buat dua cerita berbeda yang memakai 45 dan 75: yang pertama menerima FPB sebagai jawaban, yang kedua menerima KPK. Selesaikan keduanya dan jelaskan perbedaan objek yang ditanya.

**Gerbang penguasaan:** coba selesaikan minimal 10 dari 12 dengan benar, dengan syarat butir 2, 6, 7, 8 dan 10 memiliki alasan yang bisa diperiksa. Kesalahan konsep pada pembagi nol, cakupan pangkat atau pemilihan FPB/KPK harus diperbaiki meski skor total tinggi.

## 13. Apa yang kita ketahui sekarang?

| Gagasan | Dasar pengetahuan |
|---|---|
| Perkalian kelompok sama | Definisi rekursif dan ilustrasi, dilanjutkan dengan hukum sistem bilangan bulat |
| Tanda dan kali nol | Teorema dari distribusi, lawan dan penjumlahan |
| Pangkat bulat positif | Definisi produk berulang; hukum diturunkan dengan menghitung faktor |
| Pembagian dengan sisa | Teorema representasi unik dengan pembagi positif |
| Paritas dan kongruensi | Definisi keterbagian/sisa; hasil deduktif dengan kasus yang lengkap |
| Faktorisasi prima | Teorema keberadaan melalui penurunan dan keunikan memakai lema Euclid |
| FPB, KPK | Definisi ekstrem atas pembagi dan kelipatan bersama; metode eksponen dibenarkan oleh keunikan faktorisasi |
| Algoritme Euclid | Pembagi bersama tidak berubah ketika diganti pasangan pembagi dan sisa |

Kamu telah bergerak dari operasi pada kumpulan benda ke alasan tentang struktur bilangan bulat. Bab berikutnya membangun rasional, bukan karena bilangan bulat salah, melainkan karena hasil pembagian tepat tidak selalu tersedia di sistem bulat. Di sana kita akan memperluas makna pecahan, desimal dan persen, memanfaatkan FPB/KPK, kemudian kembali ke sifat real, eksponen umum, dan aljabar.

Kredit keseluruhan: [R1 Lang, Basic Mathematics, 1971, Bab 1 §3–4, hlm. 14–26 pada batas heading](../../REFERENCES.md#r1); [R2 Ellis–Burzynski, Elementary Algebra, koleksi revisi 2009, PDF 2010, §1.2–1.4 hlm. 7–18, §2.5 hlm. 71–79 dan §3.6 hlm. 144–152](../../REFERENCES.md#r2); [H2, H6 dan H7](../../REFERENCES.md).

Seluruh latihan, penurunan, skenario dan tabel naskah ini disusun orisinal; bagian R2 2.5 dan 3.6 dikembangkan lebih lanjut di 0.3/2.1/2.3, tidak dinyatakan lengkap pada tahap ini.
